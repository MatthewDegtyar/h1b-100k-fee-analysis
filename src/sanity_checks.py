"""Sanity checks on the cleaned LCA data.

These verify assumptions that I've been making without actually testing:
  - Are the top-5 IT services patterns actually matching?
  - Are the top employers by volume what we expect?
  - Is the wage-level distribution consistent with the literature?
  - Is the YoY decline really concentrated in Q1, or might it be spurious?
  - Where are post-fee LCAs distributed within Q1?
  - Are decision_date and received_date materially different?
  - How does our LCA volume reconcile against USCIS approval counts?
"""

from __future__ import annotations

import pandas as pd

from src import config


def main() -> int:
    df = pd.read_parquet(config.PROCESSED_DIR / "lca_h1b.parquet")
    cert = df[df["CASE_STATUS"].isin(["Certified", "Certified - Withdrawn"])]
    print(f"Total H-1B rows: {len(df):,}")
    print(f"Certified subset: {len(cert):,} ({len(cert)/len(df):.1%})")
    print()

    # --- 1. Top employers by LCA volume ---
    print("=" * 72)
    print("1. Top 20 employers by H-1B LCA volume (Q1 FY25 + Q1 FY26)")
    print("=" * 72)
    sub = cert[cert["fee_period"].isin(["pre", "post"])]
    top_emp = (sub.groupby("EMPLOYER_NAME").size()
               .sort_values(ascending=False)
               .head(20))
    for emp, n in top_emp.items():
        print(f"  {n:>6,}  {emp}")
    print()

    # --- 2. Top-5 IT services pattern match rate ---
    print("=" * 72)
    print("2. Top-5 IT services pattern match")
    print("=" * 72)
    import re
    pattern = "|".join(p.replace("^", "") for p in config.TOP5_IT_SERVICES_PATTERNS)
    s = sub["EMPLOYER_NAME"].astype(str).str.upper().str.strip()
    mask = s.str.match(pattern, na=False)
    print(f"  Pattern: {pattern}")
    print(f"  Matched: {mask.sum():,} of {len(sub):,} LCAs ({mask.mean():.1%})")
    print()
    print("  Top distinct matched employer strings:")
    for emp, n in s[mask].value_counts().head(15).items():
        print(f"    {n:>5,}  {emp}")
    print()

    # --- 3. Wage-level distribution by period ---
    print("=" * 72)
    print("3. Wage-level distribution: pre-fee vs post-fee (certified H-1B)")
    print("=" * 72)
    wl = (sub.groupby(["fee_period", "wage_level"]).size().unstack("wage_level", fill_value=0))
    wl_pct = wl.div(wl.sum(axis=1), axis=0) * 100
    print("Counts:")
    print(wl.to_string())
    print()
    print("Shares (%):")
    print(wl_pct.round(1).to_string())
    print()
    print("Costa/Hira (EPI 2020) FY19 baseline: 60% at L1+L2 (14% L1, 46% L2)")
    pre_l12 = wl_pct.loc["pre", "Level I"] + wl_pct.loc["pre", "Level II"]
    post_l12 = wl_pct.loc["post", "Level I"] + wl_pct.loc["post", "Level II"]
    print(f"Our finding: pre-fee L1+L2 = {pre_l12:.1f}%, post-fee L1+L2 = {post_l12:.1f}%")
    print()

    # --- 4. LCA decision_date distribution within Q1 FY26 ---
    print("=" * 72)
    print("4. Where are post-fee LCAs concentrated within Q1 FY26?")
    print("=" * 72)
    post = cert[cert["fee_period"] == "post"]
    post_by_month = post.groupby(post["decision_date"].dt.to_period("M")).size()
    print(post_by_month.to_string())
    print()

    # --- 5. Pre-fee decision dates: any anticipatory pull-forward? ---
    print("=" * 72)
    print("5. Anticipatory window check: LCAs decided Aug-Sept 2025")
    print("=" * 72)
    pre_aug = cert[(cert["decision_date"] >= "2025-08-01") &
                   (cert["decision_date"] <= "2025-09-30")]
    pre_aug_by_week = pre_aug.groupby(pre_aug["decision_date"].dt.to_period("W")).size()
    print("Weekly LCAs Aug-Sept 2025 (real fee announcement Sept 19, effective Sept 21):")
    print(pre_aug_by_week.to_string())
    print()

    # --- 6. Reconcile against USCIS FY24 totals ---
    print("=" * 72)
    print("6. Volume reconciliation against USCIS FY24 approvals")
    print("=" * 72)
    fy24_h1b = cert[cert["source_fy"] == 2024]
    print(f"  Our certified H-1B LCAs FY24: {len(fy24_h1b):,}")
    print(f"  USCIS approved petitions FY24: 399,395")
    print(f"  Ratio (LCAs / approvals): {len(fy24_h1b) / 399395:.2f}")
    print()
    print("  Note: an LCA is upstream of a petition. Not every LCA results in a petition.")
    print("  An LCA can cover multiple positions; one approval = one beneficiary.")
    print()

    # --- 7. Multi-position LCAs ---
    print("=" * 72)
    print("7. Position counts per LCA (multi-position frequency)")
    print("=" * 72)
    if "TOTAL_WORKER_POSITIONS" in cert.columns:
        positions = pd.to_numeric(cert["TOTAL_WORKER_POSITIONS"], errors="coerce")
        positions = positions.dropna()
        print(f"  rows with valid TOTAL_WORKER_POSITIONS: {len(positions):,}")
        print(f"  median: {positions.median()}")
        print(f"  95th percentile: {positions.quantile(0.95)}")
        print(f"  max: {positions.max()}")
        share_multi = (positions > 1).mean()
        print(f"  share with >1 position: {share_multi:.1%}")
    print()

    # --- 8. NAICS distribution (verify IT services concentration) ---
    print("=" * 72)
    print("8. Top NAICS codes in our Q1 sample")
    print("=" * 72)
    if "NAICS_CODE" in cert.columns:
        naics_sub = cert[cert["fee_period"].isin(["pre", "post"])]
        naics_top = naics_sub.groupby("NAICS_CODE").size().sort_values(ascending=False).head(10)
        for naics, n in naics_top.items():
            print(f"  {n:>6,}  NAICS {naics}")
    print()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
