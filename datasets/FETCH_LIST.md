# Manual download list — DOL OFLC LCA quarterly files

**Why this exists:** DOL hosts the files at predictable URLs but Akamai-blocks automated downloads. You'll need to open each URL in a browser and save the file to `datasets/raw/` with the exact filename below.

**The minimum viable set** for Layer 1 (descriptive) is just **FY2025 Q1** and **FY2026 Q1**. Start with those two and run the inspector. The remaining files extend the ITS (Layer 2) window.

---

## Click these in a browser; save to `datasets/raw/` with the exact filename

### Critical (Layer 1 minimum — fetch these first)

| FY | Q | Filename to save | URL |
|---|---|---|---|
| 2025 | 1 | `LCA_Disclosure_Data_FY2025_Q1.xlsx` | https://www.dol.gov/sites/dolgov/files/ETA/oflc/pdfs/LCA_Disclosure_Data_FY2025_Q1.xlsx |
| 2026 | 1 | `LCA_Disclosure_Data_FY2026_Q1.xlsx` | https://www.dol.gov/sites/dolgov/files/ETA/oflc/pdfs/LCA_Disclosure_Data_FY2026_Q1.xlsx |

### For the full ITS time series (Layer 2)

| FY | Q | Filename | URL |
|---|---|---|---|
| 2024 | 1 | `LCA_Disclosure_Data_FY2024_Q1.xlsx` | https://www.dol.gov/sites/dolgov/files/ETA/oflc/pdfs/LCA_Disclosure_Data_FY2024_Q1.xlsx |
| 2024 | 2 | `LCA_Disclosure_Data_FY2024_Q2.xlsx` | https://www.dol.gov/sites/dolgov/files/ETA/oflc/pdfs/LCA_Disclosure_Data_FY2024_Q2.xlsx |
| 2024 | 3 | `LCA_Disclosure_Data_FY2024_Q3.xlsx` | https://www.dol.gov/sites/dolgov/files/ETA/oflc/pdfs/LCA_Disclosure_Data_FY2024_Q3.xlsx |
| 2024 | 4 | `LCA_Disclosure_Data_FY2024_Q4.xlsx` | https://www.dol.gov/sites/dolgov/files/ETA/oflc/pdfs/LCA_Disclosure_Data_FY2024_Q4.xlsx |
| 2025 | 2 | `LCA_Disclosure_Data_FY2025_Q2.xlsx` | https://www.dol.gov/sites/dolgov/files/ETA/oflc/pdfs/LCA_Disclosure_Data_FY2025_Q2.xlsx |
| 2025 | 3 | `LCA_Disclosure_Data_FY2025_Q3.xlsx` | https://www.dol.gov/sites/dolgov/files/ETA/oflc/pdfs/LCA_Disclosure_Data_FY2025_Q3.xlsx |
| 2025 | 4 | `LCA_Disclosure_Data_FY2025_Q4.xlsx` | https://www.dol.gov/sites/dolgov/files/ETA/oflc/pdfs/LCA_Disclosure_Data_FY2025_Q4.xlsx |

### Likely available next week (Layer 1 sample-size boost)

| FY | Q | Filename | URL |
|---|---|---|---|
| 2026 | 2 | `LCA_Disclosure_Data_FY2026_Q2.xlsx` | https://www.dol.gov/sites/dolgov/files/ETA/oflc/pdfs/LCA_Disclosure_Data_FY2026_Q2.xlsx |

(Q2 FY26 likely drops mid-to-late May 2026 based on the Q1 release cadence. Try the URL; if it 404s, it isn't out yet.)

---

## After downloading

Run the schema inspector to confirm the file is readable and the columns we need are present:

```bash
cd ~/Desktop/projects/job_applier/h1b_fee_analysis
python3 -m src.inspect_lca 2026 1   # for FY2026 Q1
python3 -m src.inspect_lca 2025 1   # for FY2025 Q1
```

The inspector tells us whether the schema matches what `clean_lca.py` expects. If a column is missing, we update the cleaning script before proceeding.

---

## File sizes (approximate)

Each quarterly xlsx is ~150–250 MB. Total disk for all listed files: ~1.5 GB.

## If a URL 404s

DOL occasionally renames files. The pattern has been stable for several years, but if Q2 FY26 isn't at the URL above when it's released, check the DOL performance page (https://www.dol.gov/agencies/eta/foreign-labor/performance) in a browser for the actual link.

---

## For Layer 3 (OEWS-percentile recalibration) — one more file

BLS OEWS national-level data. Save with the exact filename and path below.

| Save to | Source page (browse for "May 2024 National" file) |
|---|---|
| `datasets/raw/oews/oes_national_M2024.xlsx` | https://www.bls.gov/oes/tables.htm |

Direct download URL pattern (try first, BLS sometimes works directly):

```
https://www.bls.gov/oes/special-requests/oesm24nat.zip
```

If that downloads a zip, unzip and rename the inner xlsx to `oes_national_M2024.xlsx`.

**Layer 3 is optional.** The memo can ship with Layers 1+2 only (`python3 -m src.run_all --skip-oews`). Layer 3 adds the direct extension of EPI's 36% Level-1 discount metric to the post-fee period — the most pointed empirical engagement with the proclamation's stated rationale.
