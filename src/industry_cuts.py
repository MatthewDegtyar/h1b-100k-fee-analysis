"""Industry-specific cuts requested by the industry-context red-team:

1. Healthcare SOC cut (SOC 29-1xxx) — does the aggregate null hold inside
   the healthcare slice the AHA flagged?
2. Top-30 employer composition cross-tab — replicates Costa & Hira (2020)
   Table 5/6 (FY 2019) for our Nov-Dec 2024 and Nov-Dec 2025 windows.
3. Big-tech employer-level YoY — Amazon, Microsoft, Google, Meta, Apple,
   etc. Reported by VisaVerge as 30-50% YoY declines; check whether our
   aggregate +7% masks this.

Output:
  tables/healthcare_cut.csv
  tables/top30_employer_composition.csv
  tables/bigtech_yoy.csv
"""

from __future__ import annotations

import re

import pandas as pd

from src import config

# --- Healthcare SOC families (Standard Occupational Classification major 29) ---
HEALTHCARE_SOC_PREFIX = "29-"  # all 29-xxxx (Healthcare practitioners & technical)


def _load_cert() -> pd.DataFrame:
    df = pd.read_parquet(config.PROCESSED_DIR / "lca_h1b.parquet")
    df = df[df["CASE_STATUS"].isin(["Certified", "Certified - Withdrawn"])]
    df = df[df["fee_period"].isin(["pre", "post"])]
    df["employer_clean"] = df["EMPLOYER_NAME"].astype(str).str.upper().str.strip()
    return df


# ---------------------------------------------------------------------------
# 1. Healthcare SOC cut
# ---------------------------------------------------------------------------

def healthcare_cut(df: pd.DataFrame) -> pd.DataFrame:
    """Pre vs post by wage level for healthcare SOCs (29-1xxx and 29-2xxx)."""
    is_health = df["soc"].astype(str).str.startswith("29-")
    health = df[is_health].copy()
    print(f"  Healthcare SOC 29-xxx LCAs in pre+post: {len(health):,}")
    print(f"    of which 29-1xxx (Healthcare Practitioners): "
          f"{df['soc'].astype(str).str.startswith('29-1').sum():,}")
    print()

    # Wage-level composition pre/post, healthcare only
    counts = (health.groupby(["wage_level", "fee_period"]).size()
              .unstack("fee_period", fill_value=0))
    counts["pct_change"] = ((counts.get("post", 0) - counts.get("pre", 0))
                             / counts.get("pre", 1).replace(0, pd.NA) * 100)

    # Volume YoY
    by_period = health.groupby("fee_period").size()
    pre = by_period.get("pre", 0)
    post = by_period.get("post", 0)
    yoy = (post - pre) / max(pre, 1) * 100
    print(f"  Healthcare LCA volume: pre={pre:,}, post={post:,}, YoY={yoy:+.1f}%")
    print()

    # Composition shares
    health = health.assign(wage_level=health["wage_level"].fillna("Unknown"))
    by_pp = health.groupby(["fee_period", "wage_level"]).size().rename("n")
    totals = by_pp.groupby(level=0).sum()
    shares = (by_pp / totals * 100).rename("share_pct").reset_index()
    print("  Healthcare wage-level share by period:")
    print(shares.to_string(index=False))
    return counts.reset_index()


# ---------------------------------------------------------------------------
# 2. Top-30 employer composition (Costa/Hira replication post-fee)
# ---------------------------------------------------------------------------

def top30_employer_composition(df: pd.DataFrame) -> pd.DataFrame:
    """Replicate Costa/Hira (2020) Table 5/6: top-30 employers by approval
    count, then % at L1/L2/L3/L4 pre and post."""
    # Rank by total Nov-Dec 2024+2025 LCAs (proxy for FY scale)
    top30 = (df.groupby("employer_clean").size()
             .sort_values(ascending=False)
             .head(30).index.tolist())
    sub = df[df["employer_clean"].isin(top30)].copy()
    print(f"  Top-30 employers in our Nov-Dec sample: {len(top30)} firms, "
          f"{len(sub):,} LCAs ({len(sub)/len(df):.1%} of sample)")

    rows = []
    for emp in top30:
        e = sub[sub["employer_clean"] == emp]
        total = len(e)
        for period in ["pre", "post"]:
            ep = e[e["fee_period"] == period]
            n = len(ep)
            l1 = (ep["wage_level"] == "Level I").sum()
            l2 = (ep["wage_level"] == "Level II").sum()
            l3 = (ep["wage_level"] == "Level III").sum()
            l4 = (ep["wage_level"] == "Level IV").sum()
            rows.append({
                "employer": emp,
                "period": period,
                "n": n,
                "l1_pct": l1 / max(n, 1) * 100,
                "l2_pct": l2 / max(n, 1) * 100,
                "l3_pct": l3 / max(n, 1) * 100,
                "l4_pct": l4 / max(n, 1) * 100,
                "l1_l2_pct": (l1 + l2) / max(n, 1) * 100,
            })
    return pd.DataFrame(rows)


# ---------------------------------------------------------------------------
# 3. Big-tech YoY
# ---------------------------------------------------------------------------

BIG_TECH_PATTERNS = {
    "Amazon": r"^AMAZON",
    "Microsoft": r"^MICROSOFT",
    "Google": r"^GOOGLE\b",
    "Meta": r"^META PLATFORMS",
    "Apple": r"^APPLE INC",
    "Tesla": r"^TESLA",
    "Nvidia": r"^NVIDIA",
    "Oracle": r"^ORACLE",
    "Salesforce": r"^SALESFORCE",
    "Netflix": r"^NETFLIX",
    "Adobe": r"^ADOBE",
    "Uber": r"^UBER ",
    "Intel": r"^INTEL CORP",
    "IBM": r"^IBM ",
    "JPMorgan": r"^JPMORGAN",
    "Goldman": r"^GOLDMAN SACHS",
}


def bigtech_yoy(df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for label, pat in BIG_TECH_PATTERNS.items():
        m = df["employer_clean"].str.match(pat, na=False)
        sub = df[m]
        pre = (sub["fee_period"] == "pre").sum()
        post = (sub["fee_period"] == "post").sum()
        yoy = (post - pre) / max(pre, 1) * 100 if pre > 0 else float("nan")
        rows.append({
            "employer_group": label,
            "pre_LCAs": pre,
            "post_LCAs": post,
            "YoY_pct_change": yoy,
        })
    return pd.DataFrame(rows).sort_values("pre_LCAs", ascending=False)


def main() -> int:
    df = _load_cert()
    print(f"Loaded {len(df):,} certified H-1B LCAs in pre+post Nov-Dec windows")
    print()

    print("=" * 72)
    print("1. Healthcare SOC cut (SOC 29-xxxx)")
    print("=" * 72)
    h = healthcare_cut(df)
    h.to_csv(config.TABLES_DIR / "healthcare_cut.csv", index=False)
    print()

    print("=" * 72)
    print("2. Top-30 employer composition (Costa & Hira 2020 replication)")
    print("=" * 72)
    t = top30_employer_composition(df)
    t.to_csv(config.TABLES_DIR / "top30_employer_composition.csv", index=False)

    # Aggregate top-30 vs not-top-30
    top30_set = set(t["employer"].unique())
    df["is_top30"] = df["employer_clean"].isin(top30_set)
    agg = (df.groupby(["is_top30", "fee_period"]).size()
           .unstack("fee_period", fill_value=0))
    agg["pct_change_yoy"] = (agg.get("post", 0) - agg.get("pre", 0)) / agg.get("pre", 1) * 100
    print()
    print("  Top-30 vs rest, YoY change:")
    print(agg.to_string())
    print()

    # Pre vs post L1+L2 share, top-30 aggregate
    top30_data = df[df["is_top30"]]
    for period in ["pre", "post"]:
        sub = top30_data[top30_data["fee_period"] == period]
        n = len(sub)
        l12 = ((sub["wage_level"] == "Level I") | (sub["wage_level"] == "Level II")).sum()
        print(f"  Top-30 aggregate L1+L2 share, {period}: {l12/max(n,1)*100:.1f}% (n={n:,})")
    print()

    print("=" * 72)
    print("3. Big-tech employer-level YoY")
    print("=" * 72)
    b = bigtech_yoy(df)
    b.to_csv(config.TABLES_DIR / "bigtech_yoy.csv", index=False)
    print(b.to_string(index=False))
    print()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
