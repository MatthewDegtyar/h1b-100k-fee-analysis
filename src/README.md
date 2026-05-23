# `src/` — H-1B fee decomposition analysis pipeline

See `../decisions/04_analysis_design.md` for the methodology rationale.

## Module overview (run order)

| Module | Purpose | Status |
|---|---|---|
| `config.py` | paths, period constants, employer lists | ✓ ready |
| `download_lca.py` | idempotent LCA download (Akamai-blocked; manual fetch needed) | ✓ ready |
| `inspect_lca.py` | schema verification on a downloaded file | ✓ ready |
| `clean_lca.py` | H-1B filter, SOC harmonization, wage-level normalization | to write |
| `descriptive.py` | Layer 1: cross-section by SOC × wage level, YoY | to write |
| `its.py` | Layer 2: interrupted time series at Sept 21, 2025 | to write |
| `oews.py` | Layer 3: OEWS-percentile recalibration of EPI's 36% claim | to write |
| `figures.py` | final figure rendering | to write |
| `run_all.py` | end-to-end pipeline | to write |

## Run order

```bash
# 1. Download data (will print URLs for manual fetch if Akamai blocks)
python3 -m src.download_lca

# 2. After saving the xlsx files manually to datasets/raw/, verify schema
python3 -m src.inspect_lca 2026 1
python3 -m src.inspect_lca 2025 1

# 3. Clean (writes parquet to datasets/processed/)
python3 -m src.clean_lca

# 4. Run each analysis layer
python3 -m src.descriptive
python3 -m src.its
python3 -m src.oews

# 5. Render figures
python3 -m src.figures
```

## Dependencies

- pandas, numpy (data)
- openpyxl (xlsx reader)
- pyarrow (parquet write/read)
- statsmodels (Newey-West for ITS)
- matplotlib (figures)

All available in the project env as of 2026-05-11.

## Reproducibility note

Every figure and number in the memo is regenerated from `datasets/raw/`. The
processed parquet files in `datasets/processed/` are derived artifacts — safe
to delete and regenerate. The raw xlsx files in `datasets/raw/` are the only
non-regenerable input.
