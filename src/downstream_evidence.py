"""Layer 4 — downstream evidence on actual H-1B outcomes.

LCA microdata measures hiring INTENT at the upstream DOL filing stage. This
module triangulates with the two public datasets that measure ACTUAL outcomes:

  - State Dept Nonimmigrant Visa Issuances by Post & Visa Class
    (monthly, Oct 2022–Sep 2025, all consular posts globally)

  - USCIS H-1B Employer Data Hub annual approval/denial counts
    (annual, FY2018–FY2023, employer-level for Initial + Continuing)

Neither dataset covers the actual post-fee window in machine-readable form:

  - State Dept Oct 2025+ has not yet been published as of 2026-05-16
    (typical 6+ month publication lag)
  - USCIS FY2024–FY2026 is locked in a Tableau Server embed and rejects
    headless/scripted access; only the Selby Declaration (USCIS officer
    sworn testimony in Global Nurse Force v. Trump) provides a post-fee
    figure (−87% on fee-exposed cap-exempt new-external applications)

What this layer can still establish:
  1. The pre-fee secular trend in consular visa issuance
  2. Geographic concentration (India share — context for India consular bite)
  3. A counterfactual projection for what Oct 2025–Feb 2026 issuance would
     have looked like absent the fee, against which the Selby figure can
     be sized

Usage:
    python3 -m src.downstream_evidence
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from src import config

PROCESSED = config.PROCESSED_DIR
FIGURES = config.FIGURES_DIR
TABLES = config.TABLES_DIR

# India consular posts (handle ~70% of all H-1B visa issuances)
INDIA_POSTS = {"Chennai", "Mumbai", "Hyderabad", "New Delhi", "Kolkata"}


def load_data() -> tuple[pd.DataFrame, pd.DataFrame]:
    """Load both downstream datasets from processed parquet."""
    niv = pd.read_parquet(PROCESSED / "dos_niv_h1b.parquet")
    hub = pd.read_parquet(PROCESSED / "uscis_hub_combined.parquet")
    return niv, hub


def monthly_h1b_series(niv: pd.DataFrame) -> pd.DataFrame:
    """Monthly H-1B visa issuance totals, with India and Rest-of-world split."""
    niv = niv.copy()
    niv["is_india"] = niv["post"].isin(INDIA_POSTS)

    monthly = (
        niv.groupby(["date", "is_india"])["issuances"].sum().unstack()
        .rename(columns={True: "india", False: "row"})
        .fillna(0).astype(int)
    )
    monthly["total"] = monthly["india"] + monthly["row"]
    monthly["india_share"] = monthly["india"] / monthly["total"]
    return monthly


def annual_h1b_summary(monthly: pd.DataFrame) -> pd.DataFrame:
    """Sum monthly series to fiscal years (Oct-Sep)."""
    df = monthly.copy()
    df.index = pd.to_datetime(df.index)
    df["fy"] = df.index.where(df.index.month < 10, df.index + pd.DateOffset(years=1)).month
    # Recompute correctly: fiscal year of date d is d.year if month >= Oct else d.year
    # (i.e., FY2023 = Oct 2022 – Sep 2023)
    fy_label = df.index.year + (df.index.month >= 10).astype(int)
    df["fy"] = fy_label
    return df.groupby("fy")[["india", "row", "total"]].sum()


def counterfactual_projection(monthly: pd.DataFrame) -> pd.DataFrame:
    """Linear-trend + seasonal-naive projection of H-1B issuance for
    Oct 2025 – Mar 2026, using Oct 2022 – Sep 2025 as fit window."""
    df = monthly.reset_index().copy()
    df = df.sort_values("date").reset_index(drop=True)
    df["t"] = np.arange(len(df))
    df["month"] = df["date"].dt.month

    # Seasonal-naive: pick the same calendar month from each prior year.
    # For Oct 2025: average of Oct 2022, Oct 2023, Oct 2024.
    proj_dates = pd.date_range("2025-10-01", "2026-02-01", freq="MS")
    rows = []
    for d in proj_dates:
        same_month = df[df["month"] == d.month]
        rows.append({
            "date": d,
            "counterfactual_h1b_issuances": int(same_month["total"].mean()),
            "n_historical_obs": len(same_month),
        })
    return pd.DataFrame(rows)


def main() -> int:
    niv, hub = load_data()

    monthly = monthly_h1b_series(niv)
    annual = annual_h1b_summary(monthly)
    proj = counterfactual_projection(monthly)

    print("=== H-1B visa issuance — monthly totals (State Dept, by post) ===")
    print(monthly.tail(12).to_string())
    print()

    print("=== Fiscal-year totals (Oct-Sep) ===")
    print(annual.to_string())
    print()

    print("=== Counterfactual projection (seasonal-naive) ===")
    print("What H-1B visa issuance WOULD have been Oct 2025 – Feb 2026 absent")
    print("the fee, based on average of same calendar months in FY23–FY25:")
    print(proj.to_string(index=False))
    print()

    cf_total = proj["counterfactual_h1b_issuances"].sum()
    print(f"Counterfactual total Oct 2025 – Feb 2026: {cf_total:,} H-1B visas")
    print(f"Selby Declaration: 85 fees paid through Feb 15, 2026 (4.8 months)")
    print(f"Implied counterfactual at 4.8/5 = {int(cf_total * 4.8/5):,} consular issuances")
    print(f"The 85 fees paid figure is ~{85/(cf_total*4.8/5)*100:.2f}% of pre-fee baseline")
    print()

    # USCIS Hub summary
    print("=== USCIS H-1B Employer Hub — annual approvals (FY2018–FY2023) ===")
    annual_hub = hub.groupby("Fiscal Year").agg(
        unique_employers=("Employer", "nunique"),
        initial_approval=("Initial Approval", "sum"),
        continuing_approval=("Continuing Approval", "sum"),
    ).assign(
        total_approvals=lambda d: d.initial_approval + d.continuing_approval
    )
    print(annual_hub.to_string())

    # Save tables
    TABLES.mkdir(parents=True, exist_ok=True)
    monthly.to_csv(TABLES / "layer4_monthly_h1b_issuance.csv")
    annual.to_csv(TABLES / "layer4_annual_h1b_issuance.csv")
    proj.to_csv(TABLES / "layer4_counterfactual.csv", index=False)
    annual_hub.to_csv(TABLES / "layer4_uscis_hub_annual.csv")
    print()
    print(f"Wrote 4 tables to {TABLES}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
