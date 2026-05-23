"""Cross-walk: USCIS top-100 H-1B approved employers (FY2026 via Tableau Hub)
with their certified LCA filings pre- vs post-fee.

The USCIS H-1B Employer Data Hub at the bigdataanalyticspub-sb.uscis.dhs.gov
Tableau Server publishes the top-100 employer-approval CSV in its default
view, which is filtered to the current fiscal year (FY2026, data as of
3/31/2026). FY24 and FY25 employer-level approvals cannot be extracted
because the Tableau filter is server-side and URL filter parameters are
ignored. The pre-fee comparison therefore comes from LCA microdata.

Goal: for each top-100 USCIS-approved employer in FY2026, compute their
certified LCA filing count in the matched pre-fee (Nov-Dec 2024) and
post-fee (Nov-Dec 2025) windows, and the implied conversion shift.

Usage:
    python3 -m src.uscis_lca_crosswalk
"""
from __future__ import annotations

import re
import pandas as pd

from src import config

USCIS_CSV = config.RAW_DIR / "uscis_hub" / "h1b_datahub_2026_top100_via_tableau.csv"
LCA_CLEAN = config.PROCESSED_DIR / "lca_h1b.parquet"


def normalize_name(name: str) -> str:
    """Normalize employer name for fuzzy matching."""
    if pd.isna(name):
        return ""
    s = str(name).upper()
    s = re.sub(r"[,.&'`]", " ", s)
    s = re.sub(r"\b(INC|LLC|LTD|LIMITED|CORPORATION|CORP|LLP|LP|COMPANY|CO|TECHNOLOGIES|TECHNOLOGY|SERVICES|SOLUTIONS|AMERICAS|AMERICA|US|USA)\b", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def main() -> int:
    uscis = pd.read_csv(USCIS_CSV, thousands=",")
    uscis = uscis.rename(columns={
        "Employer (Petitioner) Name": "employer_uscis",
        "Total Approvals": "fy2026_approvals_post",
    })
    uscis["norm"] = uscis["employer_uscis"].apply(normalize_name)
    print(f"USCIS top-100 employers FY2026 (post-fee): {len(uscis)} rows, total approvals "
          f"{uscis['fy2026_approvals_post'].sum():,}")

    if not LCA_CLEAN.exists():
        print(f"LCA clean parquet missing at {LCA_CLEAN}; run src.clean_lca first.")
        return 1

    lca = pd.read_parquet(LCA_CLEAN)
    # Filter to certified
    lca = lca[lca["CASE_STATUS"] == "Certified"].copy()
    lca["norm"] = lca["EMPLOYER_NAME"].apply(normalize_name)

    # Pre-fee window: Nov-Dec 2024; Post-fee: Nov-Dec 2025
    pre = lca[(lca["DECISION_DATE"] >= config.PRE_FEE_START) &
              (lca["DECISION_DATE"] <= config.PRE_FEE_END)]
    post = lca[(lca["DECISION_DATE"] >= config.POST_FEE_START) &
               (lca["DECISION_DATE"] <= config.POST_FEE_END)]

    pre_counts = pre.groupby("norm").size().rename("lca_pre")
    post_counts = post.groupby("norm").size().rename("lca_post")

    merged = uscis.merge(pre_counts, on="norm", how="left")
    merged = merged.merge(post_counts, on="norm", how="left")
    merged["lca_pre"] = merged["lca_pre"].fillna(0).astype(int)
    merged["lca_post"] = merged["lca_post"].fillna(0).astype(int)
    import numpy as np
    merged["lca_yoy_pct"] = np.where(
        merged["lca_pre"] > 0,
        ((merged["lca_post"] - merged["lca_pre"]) / merged["lca_pre"] * 100).round(1),
        np.nan,
    )
    merged["uscis_to_lca_ratio_post"] = np.where(
        merged["lca_post"] > 0,
        (merged["fy2026_approvals_post"] / merged["lca_post"]).round(2),
        np.nan,
    )

    matched = merged[merged["lca_pre"] + merged["lca_post"] > 0].copy()
    print(f"\nMatched {len(matched)} / 100 USCIS top-100 employers to LCA records "
          f"(name-normalization based)")

    summary = matched[[
        "Rank", "employer_uscis", "lca_pre", "lca_post", "lca_yoy_pct",
        "fy2026_approvals_post", "uscis_to_lca_ratio_post",
    ]].sort_values("Rank").head(30)
    print("\nTop-30 USCIS-approved employers (FY2026 post-fee) with LCA crosswalk:")
    print(summary.to_string(index=False))

    out = config.TABLES_DIR / "layer4_uscis_lca_crosswalk.csv"
    matched.to_csv(out, index=False)
    print(f"\nWrote full crosswalk to {out}")

    # Aggregate
    print("\n=== Top-100 USCIS-approved employer aggregate ===")
    agg_pre = matched["lca_pre"].sum()
    agg_post = matched["lca_post"].sum()
    agg_uscis = matched["fy2026_approvals_post"].sum()
    print(f"Pre-fee LCAs (Nov-Dec 2024):  {agg_pre:,}")
    print(f"Post-fee LCAs (Nov-Dec 2025): {agg_post:,}")
    print(f"LCA YoY change: {(agg_post-agg_pre)/agg_pre*100:+.1f}%")
    print(f"FY2026 H-1B approvals (Oct 2025 - Mar 2026): {agg_uscis:,}")
    print(f"Implied USCIS-approval / LCA-post ratio: {agg_uscis/agg_post:.2f}")
    print()
    print("(LCA window is 2 months; approval window is 6 months; ratios are")
    print(" descriptive, not directly comparable. Confirms that USCIS approvals")
    print(" are flowing post-fee for the top-100 firms despite the fee.)")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
