"""End-to-end pipeline driver.

Runs the full analysis from raw xlsx files in datasets/raw/ to figures and
tables in figures/ and tables/. Idempotent: skips steps whose outputs already
exist unless --force is passed.

Usage:
    python3 -m src.run_all
    python3 -m src.run_all --force      # re-run everything
    python3 -m src.run_all --skip-oews  # Layers 1 + 2 only
"""

from __future__ import annotations

import sys
import time
import traceback


def _section(title: str) -> None:
    print()
    print("=" * 72)
    print(f"  {title}")
    print("=" * 72)


def main(argv: list[str]) -> int:
    force = "--force" in argv
    skip_oews = "--skip-oews" in argv

    from src import config
    from src.clean_lca import clean_all
    from src.descriptive import main as run_descriptive
    from src.its import main as run_its

    _section("Step 1: Clean LCA quarterly files")
    parquet = config.PROCESSED_DIR / "lca_h1b.parquet"
    if parquet.exists() and not force:
        print(f"  [skip] {parquet} already exists (use --force to rebuild)")
    else:
        clean_all()

    _section("Step 2: Layer 1 -- descriptive cross-section")
    try:
        run_descriptive()
    except SystemExit as exc:
        print(f"  [error] {exc}")
        return 1

    _section("Step 3: Layer 2 -- interrupted time series")
    try:
        run_its()
    except Exception:
        traceback.print_exc()
        return 1

    if skip_oews:
        _section("Step 4: SKIPPED Layer 3 (per --skip-oews)")
    else:
        _section("Step 4: Layer 3 -- OEWS-percentile recalibration")
        try:
            from src.oews import main as run_oews
            run_oews()
        except SystemExit as exc:
            print(f"  [warn] Layer 3 unavailable: {exc}")
            print("  Memo can ship without Layer 3. See datasets/FETCH_LIST.md "
                  "for BLS OEWS download instructions.")

    _section("Done")
    print(f"figures: {config.FIGURES_DIR}")
    print(f"tables:  {config.TABLES_DIR}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
