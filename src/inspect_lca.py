"""Inspect a downloaded LCA quarterly file.

Run once the user has manually saved an xlsx to datasets/raw/. Verifies:
  - the file opens
  - VISA_CLASS, DECISION_DATE, CASE_STATUS, SOC_CODE/SOC_TITLE present
  - PW_WAGE_LEVEL (the I-IV tier) present and populated
  - WAGE_RATE_OF_PAY_FROM (offered wage) present and populated
  - EMPLOYER_NAME present
  - Date range is plausibly within the fiscal quarter

If any of those fail, the analysis pipeline cannot run on this file as-is
and the cleaning step (clean_lca.py) will need adjustment.

Usage:
    python -m src.inspect_lca 2026 1
"""

from __future__ import annotations

import sys

import pandas as pd

from src import config

EXPECTED_COLS = [
    "CASE_NUMBER",
    "VISA_CLASS",
    "DECISION_DATE",
    "CASE_STATUS",
    "EMPLOYER_NAME",
    "SOC_CODE",
    "SOC_TITLE",
    "JOB_TITLE",
    "PW_WAGE_LEVEL",
    "PREVAILING_WAGE",
    "WAGE_RATE_OF_PAY_FROM",
    "WAGE_UNIT_OF_PAY",
    "WORKSITE_STATE",
    "EMPLOYMENT_START_DATE",
]


def inspect(fy: int, q: int) -> None:
    path = config.lca_local_path(fy, q)
    if not path.exists():
        print(f"[error] file not found: {path}")
        print(f"        Download from: {config.lca_url(fy, q)}")
        sys.exit(1)

    print(f"Inspecting {path.name} ({path.stat().st_size / 1e6:.1f} MB)")
    print()

    # Read just the first 5 rows to inspect schema without loading the whole file
    df_head = pd.read_excel(path, nrows=5, engine="openpyxl")
    print(f"Columns ({len(df_head.columns)}):")
    for col in df_head.columns:
        marker = "  " if col in EXPECTED_COLS else "??"
        print(f"  [{marker}] {col}")
    missing = [c for c in EXPECTED_COLS if c not in df_head.columns]
    if missing:
        print()
        print(f"[warn] Expected columns NOT FOUND: {missing}")
        print("       Schema may have changed; update clean_lca.py.")
    print()

    # Full read for distributional summary
    print("Loading full file ...")
    df = pd.read_excel(path, engine="openpyxl")
    print(f"  rows: {len(df):,}")
    print()

    # VISA_CLASS distribution
    if "VISA_CLASS" in df.columns:
        vc = df["VISA_CLASS"].value_counts(dropna=False)
        print("VISA_CLASS distribution:")
        for cls, n in vc.head(10).items():
            print(f"  {cls!r:35s}  {n:>10,}")
        print()

    # H-1B subset
    if "VISA_CLASS" in df.columns:
        h1b = df[df["VISA_CLASS"] == "H-1B"]
        print(f"H-1B rows: {len(h1b):,} ({len(h1b) / len(df):.1%} of total)")
        print()

    # PW_WAGE_LEVEL distribution within H-1B
    if "PW_WAGE_LEVEL" in df.columns:
        h1b = df[df["VISA_CLASS"] == "H-1B"] if "VISA_CLASS" in df.columns else df
        wl = h1b["PW_WAGE_LEVEL"].value_counts(dropna=False)
        print("PW_WAGE_LEVEL distribution (H-1B subset):")
        for lvl, n in wl.items():
            print(f"  {lvl!r:25s}  {n:>10,}  ({n / len(h1b):.1%})")
        print()

    # DECISION_DATE range
    if "DECISION_DATE" in df.columns:
        dd = pd.to_datetime(df["DECISION_DATE"], errors="coerce")
        print(f"DECISION_DATE range: {dd.min()} to {dd.max()}")
        print(f"  null:               {dd.isna().sum():,}")
        print()

    # CASE_STATUS distribution
    if "CASE_STATUS" in df.columns:
        cs = df["CASE_STATUS"].value_counts(dropna=False)
        print("CASE_STATUS distribution:")
        for status, n in cs.items():
            print(f"  {status!r:30s}  {n:>10,}")
        print()

    # WAGE_RATE_OF_PAY_FROM populated
    if "WAGE_RATE_OF_PAY_FROM" in df.columns:
        h1b = df[df["VISA_CLASS"] == "H-1B"] if "VISA_CLASS" in df.columns else df
        n_offered = h1b["WAGE_RATE_OF_PAY_FROM"].notna().sum()
        print(
            "WAGE_RATE_OF_PAY_FROM populated: "
            f"{n_offered:,} of {len(h1b):,} H-1B rows "
            f"({n_offered / max(len(h1b), 1):.1%})"
        )
        if "WAGE_UNIT_OF_PAY" in df.columns:
            wu = h1b["WAGE_UNIT_OF_PAY"].value_counts(dropna=False)
            print("WAGE_UNIT_OF_PAY distribution:")
            for unit, n in wu.items():
                print(f"  {unit!r:15s}  {n:>10,}")


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print(__doc__)
        return 2
    inspect(int(argv[1]), int(argv[2]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
