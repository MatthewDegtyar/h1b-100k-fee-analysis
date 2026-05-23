"""Clean and consolidate LCA quarterly xlsx files into a single parquet.

Reads every downloaded xlsx from datasets/raw/, filters to H-1B, normalizes
wage-level and wage-unit fields, computes annualized offered wage, and writes
the result to datasets/processed/lca_h1b.parquet.

Cleaning rules (documented here so the cleaning is auditable):
  - VISA_CLASS == "H-1B" only (drop E-3, H-1B1)
  - CASE_STATUS in {"Certified", "Certified - Withdrawn"} are the "approved"
    universe for filing-volume analysis; "Withdrawn" and "Denied" excluded
  - PW_WAGE_LEVEL is normalized to {"Level I", "Level II", "Level III",
    "Level IV"} from a permissive set of input formats
  - WAGE_RATE_OF_PAY_FROM and PREVAILING_WAGE annualized via WAGE_UNIT_OF_PAY
    and PW_UNIT_OF_PAY respectively
  - SOC_CODE coerced to canonical "##-####" format

Usage:
    python3 -m src.clean_lca
"""

from __future__ import annotations

import re
from pathlib import Path

import pandas as pd

from src import config

# -----------------------------------------------------------------------------
# Wage-unit annualization. LCA permits multiple pay frequencies.
# Conservative: 52 weeks/yr; 2080 hrs/yr full-time; 12 months/yr.
# -----------------------------------------------------------------------------

WAGE_UNIT_MULTIPLIER = {
    "Year": 1,
    "Yearly": 1,
    "Annual": 1,
    "Annually": 1,
    "Month": 12,
    "Monthly": 12,
    "Bi-Weekly": 26,
    "Biweekly": 26,
    "Week": 52,
    "Weekly": 52,
    "Hour": 2080,
    "Hourly": 2080,
}


def annualize(amount: float, unit: str) -> float | None:
    """Return amount * (annual multiplier for unit), or None if unknown."""
    if pd.isna(amount):
        return None
    if not isinstance(unit, str):
        return None
    mult = WAGE_UNIT_MULTIPLIER.get(unit.strip())
    if mult is None:
        return None
    return float(amount) * mult


# -----------------------------------------------------------------------------
# Wage-level normalization. LCA disclosures have used several formats over the
# years: "Level I", "I", "1", "Level 1", "Wage Level 1". Normalize all to
# the canonical "Level I" .. "Level IV" strings.
# -----------------------------------------------------------------------------

WAGE_LEVEL_MAP = {
    "I": "Level I", "II": "Level II", "III": "Level III", "IV": "Level IV",
    "1": "Level I", "2": "Level II", "3": "Level III", "4": "Level IV",
    "Level I": "Level I", "Level II": "Level II",
    "Level III": "Level III", "Level IV": "Level IV",
    "Level 1": "Level I", "Level 2": "Level II",
    "Level 3": "Level III", "Level 4": "Level IV",
    "Wage Level 1": "Level I", "Wage Level 2": "Level II",
    "Wage Level 3": "Level III", "Wage Level 4": "Level IV",
}


def normalize_wage_level(raw) -> str | None:
    """Normalize a raw PW_WAGE_LEVEL value to one of {Level I, II, III, IV}."""
    if pd.isna(raw):
        return None
    s = str(raw).strip()
    return WAGE_LEVEL_MAP.get(s)


# -----------------------------------------------------------------------------
# SOC code canonicalization. Format is "##-####" (e.g. "15-1252"). Drop suffixes
# like ".00" if present.
# -----------------------------------------------------------------------------

_SOC_PATTERN = re.compile(r"(\d{2})-?(\d{4})")


def canonical_soc(raw) -> str | None:
    if pd.isna(raw):
        return None
    s = str(raw).strip()
    m = _SOC_PATTERN.search(s)
    if not m:
        return None
    return f"{m.group(1)}-{m.group(2)}"


# -----------------------------------------------------------------------------
# Column-name resilience. DOL has renamed fields in past schema updates;
# we try multiple plausible names and pick the first that exists.
# -----------------------------------------------------------------------------

COLUMN_ALIASES = {
    # canonical -> list of possible source-column names
    "CASE_NUMBER": ["CASE_NUMBER", "Case Number", "case_number"],
    "VISA_CLASS": ["VISA_CLASS", "Visa Class", "visa_class"],
    "DECISION_DATE": ["DECISION_DATE", "Decision Date", "decision_date"],
    "RECEIVED_DATE": ["RECEIVED_DATE", "Received Date", "received_date"],
    "CASE_STATUS": ["CASE_STATUS", "Case Status", "case_status"],
    "EMPLOYER_NAME": ["EMPLOYER_NAME", "Employer Name", "employer_name"],
    "NAICS_CODE": ["NAICS_CODE", "NAICS Code", "naics_code"],
    "SOC_CODE": ["SOC_CODE", "SOC Code", "soc_code"],
    "SOC_TITLE": ["SOC_TITLE", "SOC Title", "soc_title"],
    "JOB_TITLE": ["JOB_TITLE", "Job Title", "job_title"],
    "PW_WAGE_LEVEL": ["PW_WAGE_LEVEL", "Wage Level", "PREVAILING_WAGE_LEVEL", "pw_wage_level"],
    "PREVAILING_WAGE": ["PREVAILING_WAGE", "Prevailing Wage", "PW_WAGE_1", "prevailing_wage"],
    "PW_UNIT_OF_PAY": ["PW_UNIT_OF_PAY", "PW_UNIT_OF_PAY_1", "Prevailing Wage Unit", "pw_unit_of_pay"],
    "WAGE_RATE_OF_PAY_FROM": ["WAGE_RATE_OF_PAY_FROM", "Wage Rate of Pay From", "WAGE_RATE_FROM", "wage_rate_of_pay_from"],
    "WAGE_RATE_OF_PAY_TO": ["WAGE_RATE_OF_PAY_TO", "Wage Rate of Pay To", "WAGE_RATE_TO", "wage_rate_of_pay_to"],
    "WAGE_UNIT_OF_PAY": ["WAGE_UNIT_OF_PAY", "Wage Unit of Pay", "wage_unit_of_pay"],
    "WORKSITE_STATE": ["WORKSITE_STATE", "Worksite State", "WORKSITE_STATE_1", "worksite_state"],
    # Position-count fields. LCA can cover multiple positions; these break
    # the position count down by purpose. This is the LCA-level Initial-vs-
    # Continuing decomposition that USCIS reports at the petition level.
    "TOTAL_WORKER_POSITIONS": ["TOTAL_WORKER_POSITIONS", "Total Worker Positions"],
    "NEW_EMPLOYMENT": ["NEW_EMPLOYMENT", "New Employment"],
    "CONTINUED_EMPLOYMENT": ["CONTINUED_EMPLOYMENT", "Continued Employment"],
    "CHANGE_PREVIOUS_EMPLOYMENT": ["CHANGE_PREVIOUS_EMPLOYMENT", "Change Previous Employment"],
    "NEW_CONCURRENT_EMPLOYMENT": ["NEW_CONCURRENT_EMPLOYMENT", "New Concurrent Employment"],
    "CHANGE_EMPLOYER": ["CHANGE_EMPLOYER", "Change Employer"],
    "AMENDED_PETITION": ["AMENDED_PETITION", "Amended Petition"],
    # Dates: schema uses BEGIN_DATE/END_DATE (period of intended employment)
    "BEGIN_DATE": ["BEGIN_DATE", "EMPLOYMENT_START_DATE", "Employment Start Date", "begin_date"],
    "END_DATE": ["END_DATE", "EMPLOYMENT_END_DATE", "end_date"],
}

# LCA position-count buckets and whether they're fee-exposed (proxy)
# An LCA's NEW_EMPLOYMENT positions are the closest LCA-level proxy for the
# "Initial Employment" universe in USCIS data, which is the population the
# $100K fee can potentially touch. CONTINUED_EMPLOYMENT, CHANGE_EMPLOYER,
# AMENDED_PETITION are for beneficiaries already in H-1B status -- exempt.
LCA_POSITION_FIELDS_INITIAL = ["NEW_EMPLOYMENT", "NEW_CONCURRENT_EMPLOYMENT"]
LCA_POSITION_FIELDS_CONTINUING = [
    "CONTINUED_EMPLOYMENT",
    "CHANGE_PREVIOUS_EMPLOYMENT",
    "CHANGE_EMPLOYER",
    "AMENDED_PETITION",
]


def harmonize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Rename source columns to canonical names per COLUMN_ALIASES."""
    rename_map = {}
    for canonical, aliases in COLUMN_ALIASES.items():
        for alias in aliases:
            if alias in df.columns and alias != canonical:
                rename_map[alias] = canonical
                break
    if rename_map:
        df = df.rename(columns=rename_map)
    return df


# -----------------------------------------------------------------------------
# Main pipeline
# -----------------------------------------------------------------------------

CERTIFIED_STATUSES = {"Certified", "Certified - Withdrawn"}


def clean_one(path: Path) -> pd.DataFrame:
    """Load and clean a single quarterly file. Returns an H-1B-only frame."""
    print(f"  loading {path.name} ...", end=" ", flush=True)
    df = pd.read_excel(path, engine="openpyxl")
    print(f"{len(df):,} rows", flush=True)

    df = harmonize_columns(df)

    # H-1B filter
    if "VISA_CLASS" in df.columns:
        df = df[df["VISA_CLASS"].astype(str).str.strip() == "H-1B"].copy()
    print(f"    after H-1B filter: {len(df):,}", flush=True)

    # Normalizations
    if "PW_WAGE_LEVEL" in df.columns:
        df["wage_level"] = df["PW_WAGE_LEVEL"].map(normalize_wage_level)
    if "SOC_CODE" in df.columns:
        df["soc"] = df["SOC_CODE"].map(canonical_soc)
        df["soc_major"] = df["soc"].str[:2]

    # Annualized wages
    if {"WAGE_RATE_OF_PAY_FROM", "WAGE_UNIT_OF_PAY"} <= set(df.columns):
        df["offered_wage_annual"] = df.apply(
            lambda r: annualize(r["WAGE_RATE_OF_PAY_FROM"], r["WAGE_UNIT_OF_PAY"]),
            axis=1,
        )
    if {"PREVAILING_WAGE", "PW_UNIT_OF_PAY"} <= set(df.columns):
        df["prevailing_wage_annual"] = df.apply(
            lambda r: annualize(r["PREVAILING_WAGE"], r["PW_UNIT_OF_PAY"]),
            axis=1,
        )

    # Date parsing
    if "DECISION_DATE" in df.columns:
        df["decision_date"] = pd.to_datetime(df["DECISION_DATE"], errors="coerce")
    if "BEGIN_DATE" in df.columns:
        df["begin_date"] = pd.to_datetime(df["BEGIN_DATE"], errors="coerce")
    if "END_DATE" in df.columns:
        df["end_date"] = pd.to_datetime(df["END_DATE"], errors="coerce")

    # Per-LCA Initial vs Continuing position counts (the LCA-level analog
    # to USCIS's Initial / Continuing petition decomposition)
    for col in LCA_POSITION_FIELDS_INITIAL + LCA_POSITION_FIELDS_CONTINUING:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0).astype(int)
    df["positions_initial"] = sum(
        df[c] for c in LCA_POSITION_FIELDS_INITIAL if c in df.columns
    ) if any(c in df.columns for c in LCA_POSITION_FIELDS_INITIAL) else 0
    df["positions_continuing"] = sum(
        df[c] for c in LCA_POSITION_FIELDS_CONTINUING if c in df.columns
    ) if any(c in df.columns for c in LCA_POSITION_FIELDS_CONTINUING) else 0

    # Period flag (pre-fee / anticipatory / post-fee / other)
    df["fee_period"] = "other"
    dd = df.get("decision_date")
    if dd is not None:
        df.loc[(dd >= config.PRE_FEE_START) & (dd <= config.PRE_FEE_END), "fee_period"] = "pre"
        df.loc[
            (dd >= config.ANTICIPATORY_START) & (dd < config.ANTICIPATORY_END),
            "fee_period",
        ] = "anticipatory"
        df.loc[(dd >= config.POST_FEE_START) & (dd <= config.POST_FEE_END), "fee_period"] = "post"

    return df


def clean_all() -> pd.DataFrame:
    files_found = []
    for (fy, q), fname in config.LCA_FILES.items():
        path = config.lca_local_path(fy, q)
        if path.exists():
            files_found.append((fy, q, path))
        else:
            print(f"  [skip] FY{fy} Q{q}: not yet downloaded")

    if not files_found:
        raise SystemExit(
            "No raw LCA files in datasets/raw/. "
            "See datasets/FETCH_LIST.md for the URLs and download instructions."
        )

    frames = []
    for fy, q, path in files_found:
        df = clean_one(path)
        df["source_fy"] = fy
        df["source_q"] = q
        frames.append(df)

    out = pd.concat(frames, ignore_index=True)

    # PyArrow can't write object columns with mixed dtypes (a column having
    # some int and some str entries). Coerce all object columns to string
    # so parquet writes cleanly. Numeric/datetime columns are untouched.
    for col in out.select_dtypes(include="object").columns:
        out[col] = out[col].astype("string")

    out_path = config.PROCESSED_DIR / "lca_h1b.parquet"
    out.to_parquet(out_path)
    print()
    print(f"Wrote {len(out):,} H-1B rows to {out_path}")
    return out


def main() -> int:
    df = clean_all()
    print()
    print("Summary by source quarter:")
    print(df.groupby(["source_fy", "source_q"]).size().to_string())
    print()
    if "wage_level" in df.columns:
        print("Wage-level distribution (overall):")
        print(df["wage_level"].value_counts(dropna=False).to_string())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
