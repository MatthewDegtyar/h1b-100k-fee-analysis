"""Load USCIS H-1B Employer Data Hub annual CSVs into a unified DataFrame.

The Hub publishes one CSV per fiscal year (FY2009-FY2023 in the public archive
as of 2026-05; FY2024+ is locked behind a Tableau Server embed and not
accessible without browser instrumentation that the USCIS Tableau Server
deployment actively blocks).

Schema:
    Fiscal Year | Employer | Initial Approval | Initial Denial |
    Continuing Approval | Continuing Denial | NAICS | Tax ID | State | City | ZIP

`Initial` = first-time petitions for a beneficiary; `Continuing` = extensions /
renewals. The fee operates on consular-processed Initial Approval cases.

Usage:
    python3 -m src.load_uscis_hub
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from src import config

USCIS_HUB_DIR = config.RAW_DIR / "uscis_hub"
PROCESSED = config.PROCESSED_DIR / "uscis_hub_combined.parquet"

NUMERIC_COLS = [
    "Initial Approval", "Initial Denial",
    "Continuing Approval", "Continuing Denial",
]


def load_year(fy: int) -> pd.DataFrame:
    path = USCIS_HUB_DIR / f"h1b_datahub_{fy}.csv"
    if not path.exists():
        raise FileNotFoundError(path)
    df = pd.read_csv(path, dtype={"Tax ID": str, "ZIP": str})
    df["Fiscal Year"] = fy
    return df


def load_all() -> pd.DataFrame:
    frames = []
    for path in sorted(USCIS_HUB_DIR.glob("h1b_datahub_*.csv")):
        fy = int(path.stem.split("_")[-1])
        frames.append(load_year(fy))
    df = pd.concat(frames, ignore_index=True)
    df = df.dropna(subset=["Employer"])
    for col in NUMERIC_COLS:
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0).astype(int)
    df["Total Initial"] = df["Initial Approval"] + df["Initial Denial"]
    df["Total Continuing"] = df["Continuing Approval"] + df["Continuing Denial"]
    df["Initial Approval Rate"] = df["Initial Approval"] / df["Total Initial"].replace(0, pd.NA)
    df["Total Decisions"] = df["Total Initial"] + df["Total Continuing"]
    return df


def main() -> int:
    df = load_all()
    PROCESSED.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(PROCESSED, index=False)

    annual = df.groupby("Fiscal Year").agg(
        employers=("Employer", "nunique"),
        initial_approval=("Initial Approval", "sum"),
        initial_denial=("Initial Denial", "sum"),
        continuing_approval=("Continuing Approval", "sum"),
        continuing_denial=("Continuing Denial", "sum"),
    ).assign(
        initial_approval_rate=lambda d: d.initial_approval / (d.initial_approval + d.initial_denial),
        total_approvals=lambda d: d.initial_approval + d.continuing_approval,
    )
    print(f"USCIS H-1B Employer Data Hub: {len(df):,} employer-year rows")
    print(f"Years covered: {df['Fiscal Year'].min()}–{df['Fiscal Year'].max()}")
    print()
    print(annual.to_string())
    print()
    print(f"Wrote {PROCESSED}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
