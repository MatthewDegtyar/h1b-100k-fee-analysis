"""Layer 3: OEWS-percentile recalibration of EPI's 36% wage-discount claim.

The proclamation cites Costa & Hira (EPI, 2020): "one study of tech workers
showed a 36 percent discount for H-1B entry-level positions." That number is
the Level-1 prevailing wage (17th OEWS percentile) divided by Level-3 (50th
percentile, the OEWS median), for Software Developers in Washington DC.

This module replicates that methodology and extends it to the post-fee period:

  For each certified H-1B LCA:
    1. Look up the national OEWS wage distribution for the SOC code
       (10th, 25th, 50th, 75th, 90th percentiles, annual)
    2. Compute the OEWS percentile rank of the offered wage by linear
       interpolation between the OEWS breakpoints
    3. Group by prevailing-wage level (I-IV) and fee period (pre/post)
    4. Report the distribution of OEWS-percentile ranks

The headline finding is the single number: the median OEWS-percentile rank of
Level-I offered wages, pre-fee vs post-fee. If the post-fee median rose
materially (e.g., 17th -> 30th), the fee selected for higher-paid hires
within the same nominal wage-level tier. If it didn't, the fee was a flat
tax with no within-tier composition effect.

Methodology notes:

1. We use NATIONAL OEWS distributions, not MSA-level. EPI's 36% example was
   MSA-specific (DC Software Devs). National-level percentile shifts lose
   regional wage variation.

2. We deflate offered wages to the OEWS reference date (May 2024) using BLS
   Employment Cost Index for wages and salaries. May 2025 OEWS releases
   2026-05-15 (BLS schedule) -- not yet available as of 2026-05-11, so May
   2024 OEWS is the only reference distribution. Without deflation, a
   post-fee LCA dated Oct 2025 has a nominal wage ~5% higher than the same
   real wage in May 2024 reference; failing to deflate makes post-fee
   wages appear at higher OEWS percentiles than they really are (in real
   terms). 12-month ECI wages+salaries through Q3 2025: 3.5% (BLS).
   See BLS_ECI_RATE_ANNUAL below.

OEWS download:
  Save the national-level OEWS Excel file to:
      datasets/raw/oews/oes_national_M2024.xlsx
  Source: https://www.bls.gov/oes/tables.htm (look for "May 2024, National")
  See datasets/FETCH_LIST.md for the BLS URL.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from src import config

OEWS_DIR = config.RAW_DIR / "oews"
OEWS_NATIONAL_FILE = OEWS_DIR / "oes_national_M2024.xlsx"
OEWS_REFERENCE_DATE = pd.Timestamp("2024-05-01")  # OEWS May 2024 reference

# BLS Employment Cost Index, wages and salaries, civilian workers,
# 12-month change through Sept 2025: 3.5%. Source:
# https://www.bls.gov/news.release/eci.t02.htm (Q3 2025 release)
# This is the deflator applied to offered wages to bring them into OEWS
# reference-date dollars before percentile-rank lookup.
BLS_ECI_RATE_ANNUAL = 0.035


def _ensure_oews_present() -> Path:
    if not OEWS_NATIONAL_FILE.exists():
        raise SystemExit(
            f"OEWS national file not found at {OEWS_NATIONAL_FILE}\n"
            "Download from https://www.bls.gov/oes/tables.htm (look for the\n"
            "May 2024 'National' Excel file) and save with that exact name.\n"
            "See datasets/FETCH_LIST.md for details."
        )
    return OEWS_NATIONAL_FILE


def load_oews_national() -> pd.DataFrame:
    """Return per-SOC national-level cross-industry OEWS distribution.

    The BLS file ships with multiple AREA levels (national/state/MSA) and
    multiple NAICS levels (cross-industry/sector-level/detailed). We want
    the national cross-industry row for each SOC -- that's the canonical
    distribution against which the wage-level system is calibrated.

    Columns returned: soc, A_PCT10, A_PCT25, A_MEDIAN, A_PCT75, A_PCT90.
    """
    path = _ensure_oews_present()
    df = pd.read_excel(path)
    df.columns = [c.upper().strip().replace(" ", "_") for c in df.columns]

    # Filter to national-level cross-industry rows.
    # AREA_TYPE 1 = National.
    # I_GROUP "cross-industry" or NAICS == "000000" (varies by file year).
    if "AREA_TYPE" in df.columns:
        df = df[df["AREA_TYPE"].astype(str).str.strip() == "1"]
    if "I_GROUP" in df.columns:
        df = df[df["I_GROUP"].astype(str).str.lower().str.contains("cross-industry", na=False)]

    # Also restrict to detailed-occupation rows (vs major-group aggregates)
    if "O_GROUP" in df.columns:
        df = df[df["O_GROUP"].astype(str).str.lower() == "detailed"]

    pct_cols = ["A_PCT10", "A_PCT25", "A_MEDIAN", "A_PCT75", "A_PCT90"]
    for c in pct_cols:
        if c not in df.columns:
            raise SystemExit(f"Expected column {c} not in {path}; columns: {list(df.columns)}")
        df[c] = pd.to_numeric(df[c], errors="coerce")

    df = df.rename(columns={"OCC_CODE": "soc"})
    df["soc"] = df["soc"].astype(str).str.strip()
    return df[["soc"] + pct_cols].drop_duplicates(subset=["soc"], keep="first")


# OEWS percentile breakpoints (the columns above correspond to these percentiles)
OEWS_PERCENTILES = np.array([10, 25, 50, 75, 90])
OEWS_COLS = ["A_PCT10", "A_PCT25", "A_MEDIAN", "A_PCT75", "A_PCT90"]


def percentile_of_wage(wage: float, oews_row: pd.Series) -> float | None:
    """Linear interpolation: where does `wage` fall in the OEWS distribution?

    Returns a percentile in [0, 100]. Linear within the OEWS breakpoints;
    extrapolated linearly using the closest two breakpoints below 10th or
    above 90th.
    """
    if pd.isna(wage) or wage <= 0:
        return None
    breakpoints = oews_row[OEWS_COLS].to_numpy(dtype=float)
    if np.any(np.isnan(breakpoints)):
        return None
    # If wage is below P10, extrapolate using P10-P25 slope
    if wage < breakpoints[0]:
        # slope = (P25 - P10) / (25 - 10)
        slope = (breakpoints[1] - breakpoints[0]) / 15.0
        if slope <= 0:
            return 0.0
        return max(0.0, 10.0 - (breakpoints[0] - wage) / slope)
    # If wage is above P90, extrapolate using P75-P90 slope
    if wage > breakpoints[-1]:
        slope = (breakpoints[-1] - breakpoints[-2]) / 15.0
        if slope <= 0:
            return 100.0
        return min(100.0, 90.0 + (wage - breakpoints[-1]) / slope)
    # Interpolate within the segment
    return float(np.interp(wage, breakpoints, OEWS_PERCENTILES))


def _load_lca_h1b() -> pd.DataFrame:
    path = config.PROCESSED_DIR / "lca_h1b.parquet"
    if not path.exists():
        raise SystemExit(f"Run clean_lca first; expected {path}")
    df = pd.read_parquet(path)
    if "CASE_STATUS" in df.columns:
        df = df[df["CASE_STATUS"].isin(["Certified", "Certified - Withdrawn"])]
    return df.dropna(subset=["soc", "wage_level", "offered_wage_annual", "fee_period"])


def _deflate_to_oews_ref(wage: float, decision_date: pd.Timestamp) -> float | None:
    """Bring nominal `wage` (at `decision_date`) back to OEWS reference dollars.

    Uses BLS ECI annual rate compounded over the months elapsed since the OEWS
    reference. Returns None if either input is missing.
    """
    if pd.isna(wage) or pd.isna(decision_date):
        return None
    months = (decision_date.year - OEWS_REFERENCE_DATE.year) * 12 + (
        decision_date.month - OEWS_REFERENCE_DATE.month
    )
    return float(wage) / (1.0 + BLS_ECI_RATE_ANNUAL) ** (months / 12.0)


def compute_percentile_ranks(
    lca: pd.DataFrame, oews: pd.DataFrame, *, deflate: bool = True
) -> pd.DataFrame:
    """For each LCA, compute OEWS-percentile rank of its offered wage.

    If `deflate=True` (default), the offered wage is deflated to OEWS-
    reference-date dollars using BLS_ECI_RATE_ANNUAL before the percentile
    interpolation. Set deflate=False to reproduce the inflation-contaminated
    result for sensitivity comparison.
    """
    merged = lca.merge(oews, on="soc", how="left")
    has_oews = merged[OEWS_COLS].notna().all(axis=1)
    print(f"  OEWS match rate: {has_oews.mean():.1%} "
          f"({has_oews.sum():,} of {len(merged):,} LCAs)")

    merged = merged[has_oews].copy()

    if deflate:
        merged["offered_wage_real"] = [
            _deflate_to_oews_ref(w, d)
            for w, d in zip(merged["offered_wage_annual"], merged["decision_date"])
        ]
        wage_col = "offered_wage_real"
        print(f"  applying ECI deflator (annual rate {BLS_ECI_RATE_ANNUAL:.1%}) "
              "to bring offered wages into OEWS reference dollars")
    else:
        wage_col = "offered_wage_annual"
        print("  NOT deflating offered wages (inflation-contaminated)")

    merged["oews_pct_rank"] = merged.apply(
        lambda r: percentile_of_wage(r[wage_col], r), axis=1
    )
    merged = merged.dropna(subset=["oews_pct_rank"])
    return merged


def summarize_shift(merged: pd.DataFrame) -> pd.DataFrame:
    """Median + IQR OEWS percentile of offered wage, by wage level x period."""
    sub = merged[merged["fee_period"].isin(["pre", "post"])]
    g = (sub.groupby(["wage_level", "fee_period"])["oews_pct_rank"]
            .agg(["count", "mean", "median",
                  lambda s: s.quantile(0.25), lambda s: s.quantile(0.75)])
            .rename(columns={"<lambda_0>": "q25", "<lambda_1>": "q75"})
            .reset_index())
    pivot = g.pivot(index="wage_level", columns="fee_period",
                    values=["median", "mean", "count", "q25", "q75"])
    return pivot


def main() -> int:
    lca = _load_lca_h1b()
    oews = load_oews_national()
    print(f"loaded {len(lca):,} certified H-1B LCAs with offered wage")
    print(f"loaded {len(oews):,} SOC-level OEWS distributions")
    print()

    # Main result: inflation-adjusted
    print("=== INFLATION-ADJUSTED (preferred) ===")
    merged = compute_percentile_ranks(lca, oews, deflate=True)
    summary = summarize_shift(merged)
    out_path = config.TABLES_DIR / "oews_percentile_shift_by_wagelevel.csv"
    summary.to_csv(out_path)
    print(summary.to_string())
    print(f"\nwrote {out_path}")

    # Sensitivity: without deflation (the inflation-contaminated version,
    # for comparison)
    print()
    print("=== UNADJUSTED (sensitivity, do NOT use) ===")
    merged_raw = compute_percentile_ranks(lca, oews, deflate=False)
    summary_raw = summarize_shift(merged_raw)
    out_path_raw = config.TABLES_DIR / "oews_percentile_shift_unadjusted.csv"
    summary_raw.to_csv(out_path_raw)
    print(summary_raw.to_string())
    print(f"\nwrote {out_path_raw}")

    # Headline comparison
    print()
    print("HEADLINE: median OEWS percentile shift, pre-fee -> post-fee")
    print(f"  (deflator: BLS ECI {BLS_ECI_RATE_ANNUAL:.1%}/yr)")
    print()
    print(f"{'Level':<10} {'Adjusted shift':>16} {'Unadjusted shift':>18}")
    for lvl in ["Level I", "Level II", "Level III", "Level IV"]:
        try:
            adj = summary.loc[lvl, ("median", "post")] - summary.loc[lvl, ("median", "pre")]
            raw = summary_raw.loc[lvl, ("median", "post")] - summary_raw.loc[lvl, ("median", "pre")]
            print(f"{lvl:<10} {adj:+15.2f}pp {raw:+17.2f}pp")
        except KeyError:
            pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
