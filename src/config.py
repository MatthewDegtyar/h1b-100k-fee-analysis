"""Project configuration: paths, periods, constants.

All analysis modules import from here. Edit ONLY this file when changing
periods, paths, or top-employer lists -- no module should hardcode them.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

# -----------------------------------------------------------------------------
# Paths
# -----------------------------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATASETS_DIR = PROJECT_ROOT / "datasets"
RAW_DIR = DATASETS_DIR / "raw"
PROCESSED_DIR = DATASETS_DIR / "processed"
FIGURES_DIR = PROJECT_ROOT / "figures"
TABLES_DIR = PROJECT_ROOT / "tables"

for _dir in (RAW_DIR, PROCESSED_DIR, FIGURES_DIR, TABLES_DIR):
    _dir.mkdir(parents=True, exist_ok=True)

# -----------------------------------------------------------------------------
# Period definitions -- binding per decisions/03_year_over_year_comparison_rule.md
# Year-over-year comparisons only. Never quarter-on-quarter.
# -----------------------------------------------------------------------------

FEE_EFFECTIVE_DATE = pd.Timestamp("2025-09-21")
FEE_ANNOUNCEMENT_DATE = pd.Timestamp("2025-09-19")

# Pre-fee / post-fee windows. Per decisions/03_year_over_year_comparison_rule.md
# these must be symmetric (same calendar months in both years).
#
# IMPORTANT: The 2025 federal government shutdown closed DOL from
# Oct 1, 2025 through Oct 30, 2025. The FLAG system was unavailable
# during that window; both LCA filings and decisions collapsed to
# near-zero. To compare clean processing periods, we restrict pre/post
# to Nov 1 - Dec 31 on both sides. This excludes 31 calendar days from
# what would otherwise be Q1 of the relevant fiscal year.
#
# When FY26 Q2 (Jan-Mar 2026) is released by DOL OFLC, EXTEND BOTH
# ends to 2025-03-31 and 2026-03-31 simultaneously -- never one only.
PRE_FEE_START = pd.Timestamp("2024-11-01")
PRE_FEE_END = pd.Timestamp("2024-12-31")

POST_FEE_START = pd.Timestamp("2025-11-01")
POST_FEE_END = pd.Timestamp("2025-12-31")

# Shutdown window (for ITS exclusion in Layer 2 -- see its.py)
SHUTDOWN_START = pd.Timestamp("2025-10-01")
SHUTDOWN_END = pd.Timestamp("2025-11-02")  # DOL recalled staff Nov 3, 2025

# Anticipatory window: between announcement and effective date. Filings in this
# 2-day window should be flagged but not pooled into either side.
ANTICIPATORY_START = FEE_ANNOUNCEMENT_DATE
ANTICIPATORY_END = FEE_EFFECTIVE_DATE

# Time-series window for the Layer-2 ITS regression.
# Long enough to estimate a pre-cutoff trend; ends at latest available data.
ITS_START = pd.Timestamp("2023-10-01")  # FY24 Q1 start
ITS_END = pd.Timestamp("2026-03-31")    # FY26 Q2 end (or latest available)

# -----------------------------------------------------------------------------
# LCA download URLs (DOL OFLC publishes one xlsx per fiscal quarter)
# -----------------------------------------------------------------------------

DOL_LCA_BASE = "https://www.dol.gov/sites/dolgov/files/ETA/oflc/pdfs"

LCA_FILES = {
    # (fiscal_year, quarter): (filename, url)
    (2024, 1): "LCA_Disclosure_Data_FY2024_Q1.xlsx",
    (2024, 2): "LCA_Disclosure_Data_FY2024_Q2.xlsx",
    (2024, 3): "LCA_Disclosure_Data_FY2024_Q3.xlsx",
    (2024, 4): "LCA_Disclosure_Data_FY2024_Q4.xlsx",
    (2025, 1): "LCA_Disclosure_Data_FY2025_Q1.xlsx",
    (2025, 2): "LCA_Disclosure_Data_FY2025_Q2.xlsx",
    (2025, 3): "LCA_Disclosure_Data_FY2025_Q3.xlsx",
    (2025, 4): "LCA_Disclosure_Data_FY2025_Q4.xlsx",
    (2026, 1): "LCA_Disclosure_Data_FY2026_Q1.xlsx",
    # (2026, 2): "LCA_Disclosure_Data_FY2026_Q2.xlsx",  # not yet released as of 2026-05-11
}


def lca_url(fy: int, q: int) -> str:
    """Return DOL download URL for an LCA quarterly file."""
    return f"{DOL_LCA_BASE}/{LCA_FILES[(fy, q)]}"


def lca_local_path(fy: int, q: int) -> Path:
    """Return local path where the quarterly LCA xlsx should live."""
    return RAW_DIR / LCA_FILES[(fy, q)]

# -----------------------------------------------------------------------------
# Top-5 IT services employers (for the sensitivity drop per decision 01)
# Names as they appear in LCA EMPLOYER_NAME field will vary by FY -- normalize
# with `top5_match` rather than exact equality.
# -----------------------------------------------------------------------------

TOP5_IT_SERVICES_PATTERNS = [
    r"^INFOSYS\b",
    r"^TATA CONSULTANCY\b",       # TCS official name on LCAs
    r"^COGNIZANT\b",
    r"^WIPRO\b",
    r"^HCL (TECHNOLOGIES|AMERICA)\b",
]

# Cap-binding context: H-1B annual cap (regular + advanced-degree exemption)
H1B_CAP_REGULAR = 65_000
H1B_CAP_ADV_DEGREE = 20_000
H1B_CAP_TOTAL = H1B_CAP_REGULAR + H1B_CAP_ADV_DEGREE  # 85,000

# -----------------------------------------------------------------------------
# Wage-level labels (4-tier prevailing wage system)
# -----------------------------------------------------------------------------

WAGE_LEVELS = ["Level I", "Level II", "Level III", "Level IV"]
WAGE_LEVEL_PERCENTILES = {  # pre-2026 NPRM OEWS percentile mapping
    "Level I": 17,
    "Level II": 34,
    "Level III": 50,
    "Level IV": 67,
}

# -----------------------------------------------------------------------------
# Computer-Related SOC codes (the 65% IT concentration the proclamation cites)
# 2-digit SOC 15 = Computer & Mathematical Occupations
# -----------------------------------------------------------------------------

SOC_COMPUTER_PREFIX = "15-"  # any SOC starting with "15-" is Computer & Math


def is_computer_related(soc_code: str) -> bool:
    """True if SOC code falls in the Computer & Mathematical major group."""
    if not isinstance(soc_code, str):
        return False
    return soc_code.startswith(SOC_COMPUTER_PREFIX)


if __name__ == "__main__":
    print(f"PROJECT_ROOT: {PROJECT_ROOT}")
    print(f"Pre-fee window:  {PRE_FEE_START.date()} -> {PRE_FEE_END.date()}")
    print(f"Post-fee window: {POST_FEE_START.date()} -> {POST_FEE_END.date()}")
    print(f"Fee effective:   {FEE_EFFECTIVE_DATE.date()}")
    print()
    print("LCA files expected at:")
    for (fy, q), fname in LCA_FILES.items():
        path = lca_local_path(fy, q)
        present = "OK" if path.exists() else "MISSING"
        print(f"  [{present}] FY{fy} Q{q}: {fname}")
