"""Layer 3 robustness checks.

Two additions to the OEWS analysis:
  1. Log-linear interpolation between OEWS percentile breakpoints (instead of
     linear). BLS's own Handbook of Methods fits a lognormal distribution
     within OEWS intervals; linear is an approximation that biases toward the
     median in the right-skewed segments.
  2. Tech-weighted ECI deflator sensitivity. BLS ECI for civilian
     "Professional and related" occupations (Q3 2025 release) is 3.6%;
     private-industry Professional and related is 3.8%; Information sector
     wages decelerated to 2.2%. Run Layer 3 under deflators of
     {3.0%, 3.5%, 3.8%, 4.1%} to bound the result.

Output: tables/oews_robustness.csv -- pre/post median OEWS-percentile shift
for each (wage_level, deflator_rate, interpolation_method) combination.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from src import config
from src.oews import (
    OEWS_REFERENCE_DATE,
    OEWS_COLS,
    OEWS_PERCENTILES,
    load_oews_national,
)

DEFLATOR_RATES = {
    "3.0_baseline_low":  0.030,
    "3.5_eci_civilian":  0.035,
    "3.8_eci_pro_priv":  0.038,
    "4.1_atlanta_fed":   0.041,
}


def percentile_of_wage_log(wage: float, oews_row: pd.Series) -> float | None:
    """Log-linear interpolation between OEWS breakpoints."""
    if pd.isna(wage) or wage <= 0:
        return None
    bp = oews_row[OEWS_COLS].to_numpy(dtype=float)
    if np.any(np.isnan(bp)) or np.any(bp <= 0):
        return None
    log_w = np.log(wage)
    log_bp = np.log(bp)
    if wage < bp[0]:
        slope = (log_bp[1] - log_bp[0]) / 15.0
        if slope <= 0:
            return 0.0
        return max(0.0, 10.0 - (log_bp[0] - log_w) / slope)
    if wage > bp[-1]:
        slope = (log_bp[-1] - log_bp[-2]) / 15.0
        if slope <= 0:
            return 100.0
        return min(100.0, 90.0 + (log_w - log_bp[-1]) / slope)
    return float(np.interp(log_w, log_bp, OEWS_PERCENTILES))


def percentile_of_wage_linear(wage: float, oews_row: pd.Series) -> float | None:
    """Linear interpolation -- as in src.oews."""
    if pd.isna(wage) or wage <= 0:
        return None
    bp = oews_row[OEWS_COLS].to_numpy(dtype=float)
    if np.any(np.isnan(bp)):
        return None
    if wage < bp[0]:
        slope = (bp[1] - bp[0]) / 15.0
        if slope <= 0:
            return 0.0
        return max(0.0, 10.0 - (bp[0] - wage) / slope)
    if wage > bp[-1]:
        slope = (bp[-1] - bp[-2]) / 15.0
        if slope <= 0:
            return 100.0
        return min(100.0, 90.0 + (wage - bp[-1]) / slope)
    return float(np.interp(wage, bp, OEWS_PERCENTILES))


def deflate(wage: float, decision_date: pd.Timestamp, annual_rate: float) -> float | None:
    if pd.isna(wage) or pd.isna(decision_date):
        return None
    months = (decision_date.year - OEWS_REFERENCE_DATE.year) * 12 + (
        decision_date.month - OEWS_REFERENCE_DATE.month
    )
    return float(wage) / (1.0 + annual_rate) ** (months / 12.0)


def run(lca: pd.DataFrame, oews: pd.DataFrame,
        rate: float, method: str) -> pd.DataFrame:
    """Compute pre/post median OEWS percentile by wage level for one
    (deflator, interpolation) combination."""
    merged = lca.merge(oews, on="soc", how="left")
    merged = merged[merged[OEWS_COLS].notna().all(axis=1)].copy()
    merged["w_real"] = [
        deflate(w, d, rate)
        for w, d in zip(merged["offered_wage_annual"], merged["decision_date"])
    ]
    interp = percentile_of_wage_log if method == "log" else percentile_of_wage_linear
    merged["pct_rank"] = merged.apply(lambda r: interp(r["w_real"], r), axis=1)
    merged = merged.dropna(subset=["pct_rank"])
    merged = merged[merged["fee_period"].isin(["pre", "post"])]
    g = (merged.groupby(["wage_level", "fee_period"])["pct_rank"]
         .median().unstack("fee_period"))
    g["shift_pp"] = g.get("post", np.nan) - g.get("pre", np.nan)
    return g.reset_index()


def main() -> int:
    lca = pd.read_parquet(config.PROCESSED_DIR / "lca_h1b.parquet")
    lca = lca[lca["CASE_STATUS"].isin(["Certified", "Certified - Withdrawn"])]
    lca = lca.dropna(subset=["soc", "wage_level", "offered_wage_annual",
                             "fee_period", "decision_date"])
    oews = load_oews_national()
    print(f"loaded {len(lca):,} certified H-1B LCAs with offered wage")
    print()

    all_rows = []
    for rate_label, rate in DEFLATOR_RATES.items():
        for method in ["linear", "log"]:
            g = run(lca, oews, rate, method)
            g["deflator"] = rate_label
            g["interp"] = method
            all_rows.append(g)

    out = pd.concat(all_rows, ignore_index=True)
    out = out[["deflator", "interp", "wage_level", "pre", "post", "shift_pp"]]
    out_path = config.TABLES_DIR / "oews_robustness.csv"
    out.to_csv(out_path, index=False)

    # Pivot to a readable form
    print("Median OEWS percentile shift (post - pre), by wage_level and (deflator, method)")
    print()
    pivot = out.pivot_table(index="wage_level",
                            columns=["deflator", "interp"],
                            values="shift_pp")
    print(pivot.round(2).to_string())
    print()
    print(f"wrote {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
