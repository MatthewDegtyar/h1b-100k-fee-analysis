"""Layer 1: Descriptive cross-section.

Produces:
  - tables/cross_section_pct_change_by_soc_x_wagelevel.csv -- the heatmap data
  - tables/cross_section_top5_excluded.csv                 -- sensitivity drop
  - tables/uscis_hub_style_initial_vs_continuing.csv       -- (if USCIS data
        loaded; otherwise produces filing-volume-only equivalent from LCA)
  - figures/headline_pct_change_by_soc_x_wagelevel.png     -- the headline figure

Year-over-year comparison per decisions/03_year_over_year_comparison_rule.md:
post-fee Q1+Q2 FY26 vs pre-fee Q1+Q2 FY25, same calendar quarters.
"""

from __future__ import annotations

import re

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from src import config

# SOC major groups we care about (per the proclamation's IT focus + Bier's beat)
SOC_MAJOR_LABELS = {
    "11": "Management",
    "13": "Business & Financial",
    "15": "Computer & Mathematical",
    "17": "Architecture & Engineering",
    "19": "Life, Physical, Social Sci",
    "23": "Legal",
    "25": "Education",
    "27": "Arts, Design, Media",
    "29": "Healthcare Practitioner",
}


def _load() -> pd.DataFrame:
    path = config.PROCESSED_DIR / "lca_h1b.parquet"
    if not path.exists():
        raise SystemExit(f"Run clean_lca first; expected {path}")
    return pd.read_parquet(path)


def _certified(df: pd.DataFrame) -> pd.DataFrame:
    """Keep only certified case statuses (approved universe)."""
    if "CASE_STATUS" not in df.columns:
        return df
    return df[df["CASE_STATUS"].isin(["Certified", "Certified - Withdrawn"])].copy()


def _label_soc_major(code: str | float) -> str:
    if not isinstance(code, str):
        return "Other / Unknown"
    return SOC_MAJOR_LABELS.get(code, f"SOC {code} (Other)")


def _top5_mask(employer_series: pd.Series) -> pd.Series:
    """Boolean mask for filings at any of the top-5 IT services employers."""
    s = employer_series.astype(str).str.upper().str.strip()
    pattern = "|".join(p.replace("^", "") for p in config.TOP5_IT_SERVICES_PATTERNS)
    return s.str.match(pattern, na=False)


def cross_section(df: pd.DataFrame, *, drop_top5: bool = False) -> pd.DataFrame:
    """Filings by SOC major × wage level, pre/post, with % change."""
    df = _certified(df)
    df = df.dropna(subset=["wage_level", "soc_major", "fee_period"])
    df = df[df["fee_period"].isin(["pre", "post"])]
    if drop_top5 and "EMPLOYER_NAME" in df.columns:
        df = df[~_top5_mask(df["EMPLOYER_NAME"])]

    df = df.assign(soc_label=df["soc_major"].map(_label_soc_major))

    counts = (
        df.groupby(["soc_label", "wage_level", "fee_period"])
        .size()
        .unstack("fee_period", fill_value=0)
    )

    # YoY % change. Guard against divide-by-zero in cells with no pre-fee rows.
    counts["pct_change"] = np.where(
        counts.get("pre", 0) > 0,
        (counts.get("post", 0) - counts.get("pre", 0)) / counts.get("pre", 1) * 100,
        np.nan,
    )
    return counts.reset_index()


def heatmap(cross: pd.DataFrame, out_path, *, title: str) -> None:
    pivot = cross.pivot(index="soc_label", columns="wage_level", values="pct_change")
    pivot = pivot.reindex(columns=config.WAGE_LEVELS)

    fig, ax = plt.subplots(figsize=(10, 8))
    vmax = max(abs(pivot.min().min()), abs(pivot.max().max()), 50)
    im = ax.imshow(pivot.values, cmap="RdBu", vmin=-vmax, vmax=vmax, aspect="auto")
    ax.set_xticks(range(len(pivot.columns)))
    ax.set_xticklabels(pivot.columns)
    ax.set_yticks(range(len(pivot.index)))
    ax.set_yticklabels(pivot.index)
    ax.set_xlabel("Prevailing wage level")
    ax.set_ylabel("Occupational major group")
    ax.set_title(title)

    for i in range(pivot.shape[0]):
        for j in range(pivot.shape[1]):
            v = pivot.iat[i, j]
            if pd.notna(v):
                ax.text(j, i, f"{v:+.0f}%", ha="center", va="center", fontsize=9,
                        color="white" if abs(v) > vmax / 2 else "black")

    cbar = fig.colorbar(im, ax=ax)
    cbar.set_label("YoY % change in certified H-1B LCAs")
    plt.tight_layout()
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f"  wrote {out_path}")


def headline_volume(df: pd.DataFrame) -> pd.DataFrame:
    """Top-line summary table: total certified filings pre vs post, with the
    Initial-vs-Continuing analog. LCAs don't carry an initial/continuing flag
    so we proxy with EMPLOYMENT_START_DATE > DECISION_DATE (new hires)."""
    df = _certified(df)
    df = df[df["fee_period"].isin(["pre", "post"])]
    overall = df.groupby("fee_period").size().rename("filings")
    pct_change = (overall.get("post", 0) - overall.get("pre", 0)) / max(overall.get("pre", 1), 1) * 100
    return pd.DataFrame({
        "metric": ["LCA filings (pre)", "LCA filings (post)", "% change YoY"],
        "value": [overall.get("pre", 0), overall.get("post", 0), f"{pct_change:+.1f}%"],
    })


def main() -> int:
    df = _load()
    print(f"loaded {len(df):,} H-1B rows")
    print()

    # Headline volume
    hv = headline_volume(df)
    hv_path = config.TABLES_DIR / "headline_filing_volume_yoy.csv"
    hv.to_csv(hv_path, index=False)
    print("Headline filing volume:")
    print(hv.to_string(index=False))
    print(f"  -> {hv_path}")
    print()

    # Cross-section, including top-5
    cs = cross_section(df, drop_top5=False)
    cs_path = config.TABLES_DIR / "cross_section_pct_change_by_soc_x_wagelevel.csv"
    cs.to_csv(cs_path, index=False)
    heatmap(
        cs,
        config.FIGURES_DIR / "headline_pct_change_by_soc_x_wagelevel.png",
        title="YoY % change in H-1B LCA filings, by SOC and wage level\n"
              "Pre-fee FY25 Q1+Q2 vs post-fee FY26 Q1+Q2",
    )

    # Cross-section, top-5 IT services excluded
    cs2 = cross_section(df, drop_top5=True)
    cs2_path = config.TABLES_DIR / "cross_section_top5_excluded.csv"
    cs2.to_csv(cs2_path, index=False)
    heatmap(
        cs2,
        config.FIGURES_DIR / "headline_pct_change_by_soc_x_wagelevel_no_top5.png",
        title="YoY % change in H-1B LCA filings (top-5 IT services excluded)\n"
              "Infosys / TCS / Cognizant / Wipro / HCL Technologies",
    )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
