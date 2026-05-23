"""Parse State Dept monthly Nonimmigrant Visa Issuance xlsx files into a
unified time series. Filters to H-1B visa class.

Each file is structured as:
    row 0: title (contains month + FY)
    row 1: header (Post, Visa Class, Issuances)
    rows 2+: data

Files cover Oct 2022 – Sep 2025 (36 months). State Dept hasn't published any
post-fee data (FY26 = Oct 2025+) as of 2026-05-16.

Usage:
    python3 -m src.load_dos_niv
"""

from __future__ import annotations

import re
from pathlib import Path

import pandas as pd
import openpyxl

from src import config

DOS_DIR = config.RAW_DIR / "dos_niv"
PROCESSED = config.PROCESSED_DIR / "dos_niv_h1b.parquet"

MONTHS = {
    "JANUARY": 1, "FEBRUARY": 2, "MARCH": 3, "APRIL": 4,
    "MAY": 5, "JUNE": 6, "JULY": 7, "AUGUST": 8,
    "SEPTEMBER": 9, "OCTOBER": 10, "NOVEMBER": 11, "DECEMBER": 12,
}


def parse_filename(fname: str) -> tuple[int, int]:
    """Extract (year, month) from a filename like 'OCTOBER_2022_-_NIV_...'."""
    m = re.match(r"([A-Z]+)_(\d{4})", fname)
    if not m:
        raise ValueError(f"Unparseable filename: {fname}")
    return int(m.group(2)), MONTHS[m.group(1)]


def load_file(path: Path) -> pd.DataFrame:
    year, month = parse_filename(path.name)
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    ws = wb[wb.sheetnames[0]]

    rows = []
    seen_header = False
    for row in ws.iter_rows(values_only=True):
        if not row or all(v is None for v in row):
            continue
        if not seen_header:
            if row[0] == "Post":
                seen_header = True
            continue
        # data row: Post, Visa Class, Issuances
        if row[0] is None or row[1] is None:
            continue
        if row[2] is None:
            continue
        try:
            issuances = int(row[2])
        except (ValueError, TypeError):
            continue
        rows.append({
            "year": year,
            "month": month,
            "post": str(row[0]).strip(),
            "visa_class": str(row[1]).strip(),
            "issuances": issuances,
        })
    wb.close()
    return pd.DataFrame(rows)


def load_all() -> pd.DataFrame:
    frames = []
    for path in sorted(DOS_DIR.glob("*_NIV_Issuances_by_Post_and_Visa_Class.xlsx")):
        frames.append(load_file(path))
    df = pd.concat(frames, ignore_index=True)
    df["date"] = pd.to_datetime(df.assign(day=1)[["year", "month", "day"]])
    return df


def main() -> int:
    df = load_all()

    # Filter to H-1B class (Tableau column "Visa Class" is the
    # 2-character DOS code; "H1B" is what appears here)
    h1b = df[df["visa_class"] == "H1B"].copy()

    PROCESSED.parent.mkdir(parents=True, exist_ok=True)
    h1b.to_parquet(PROCESSED, index=False)

    monthly_total = (
        h1b.groupby(["year", "month"])["issuances"]
        .sum().reset_index()
        .assign(date=lambda d: pd.to_datetime(d.assign(day=1)[["year", "month", "day"]]))
        .sort_values("date")
    )

    print(f"State Dept NIV: {len(df):,} rows across all visa classes")
    print(f"H-1B subset:    {len(h1b):,} rows ({h1b['post'].nunique()} unique posts)")
    print(f"Date range:     {df['date'].min().date()}–{df['date'].max().date()}")
    print()
    print("Monthly H-1B visa issuance totals (all posts):")
    print(monthly_total[["date", "issuances"]].to_string(index=False))
    print()
    print(f"Wrote {PROCESSED}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
