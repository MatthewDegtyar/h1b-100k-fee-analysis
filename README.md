# h1b-100k-fee-analysis

Empirical decomposition of the September 21, 2025 $100,000 H-1B fee proclamation, using U.S. Department of Labor Labor Condition Application (LCA) microdata for the eight months following the effective date.

Issue brief PDF: [`memo/h1b_fee_memo.pdf`](memo/h1b_fee_memo.pdf).

## Headline finding

At the upstream LCA filing stage, the compositional shift the fee's stated rationale predicted is not detectable in the first eight months of post-fee data. Three independent measurements (aggregate volume, wage-level share composition, within-tier OEWS percentile rank) all return essentially null results. The fee's documented downstream effects (the 85 fees actually paid through Feb 15, 2026; the 87-percent decline in fee-exposed cap-exempt applications reported in the *Global Nurse Force v. Trump* Selby Declaration; the AHA member survey showing 64 percent of H-1B-using hospitals paused or limited recruitment) are real but operate at petition and consular stages the LCA data cannot directly observe. The narrowest defensible claim is that wherever the fee's effects live, they do not yet appear in the wage-level composition of employer hiring intent at the stage where DOL LCA microdata makes them visible.

A donut-specification interrupted time series (excluding ±2 weeks around the cutoff to absorb anticipatory pull-forward) produces positive level breaks at Levels II–IV, but the within-tier OEWS percentile analysis finds no upward shift in real wages at those same tiers, and a quadratic pre-trend test shows part of the apparent break is attributable to linear extrapolation across pre-trend curvature. The descriptive pattern is robust; the causal interpretation is not.

Largest measurement limitation: only ~6 percent of the Nov–Dec analysis window is plausibly fee-exposed (the cap-lottery filing season concentrates April–September), so the aggregate composition test is mechanically biased toward "no effect." FY 2026 Q2 LCA data (releasing mid-to-late May 2026) will roughly double the clean sample.

## Repo layout

```
src/        Pipeline: download → clean → descriptive → interrupted time series → OEWS robustness → render
memo/       Issue brief (Markdown + rendered PDF + LaTeX preamble)
figures/    Four published figures (headline cross-section + ITS break + placebo + no-top-5)
tables/     Result CSVs (cross-section, ITS estimates, OEWS percentile shifts, robustness)
datasets/   FETCH_LIST.md — fetch instructions for the raw LCA, OEWS, NIV, and USCIS Hub inputs
```

## Pipeline (high level)

1. **`download_lca.py`** — pull DOL LCA disclosure files (FY 2023 – FY 2026 Q1) from the public DOL OFLC performance archive.
2. **`clean_lca.py`** — normalize the LCA columns across vintages (DOL changes the schema annually); apply received-date and decision-date views.
3. **`descriptive.py`** — aggregate filing volume, SOC × wage-level share composition, and within-tier offered-wage-to-OEWS percentile distributions.
4. **`its.py`** + **`its_placebo.py`** + **`its_robustness.py`** + **`its_received_vs_decision.py`** — interrupted time series specifications at the Sept 21, 2025 cutoff and at the Sept 21, 2024 placebo cutoff, with calendar-quarter seasonal dummies and Newey-West HAC errors; donut, quadratic pre-trend, and date-attribution robustness checks.
5. **`oews.py`** + **`oews_robustness.py`** — within-tier offered-wage percentile rank against the May 2024 OEWS reference, deflated to the cutoff date via four BLS Employment Cost Index variants and two interpolation methods.
6. **`load_dos_niv.py`** + **`load_uscis_hub.py`** + **`downstream_evidence.py`** + **`industry_cuts.py`** — State Department NIV consular-issuance counterfactual, USCIS Hub annual issuance baseline, downstream healthcare-employer and big-tech cuts.
7. **`render_memo_pdf.py`** — pandoc + tectonic rendering of the issue brief.

`run_all.py` orchestrates the dependency-ordered pipeline.

## Reproducibility

The repo intentionally does not bundle the raw LCA disclosure files (817 MB) or the processed `parquet` artifacts (184 MB). To reproduce:

- Follow [`datasets/FETCH_LIST.md`](datasets/FETCH_LIST.md) — direct URLs for DOL OFLC LCA disclosure files, BLS OEWS data, BLS ECI series, State Department NIV detail data, and USCIS Selby Declaration.
- Run `src/run_all.py` to rebuild every table, figure, and the memo PDF from raw inputs.

## Sources cited in the brief

- *Global Nurse Force, et al. v. Trump et al.*, Selby Declaration (March 5, 2026; USCIS Director of Service Center Operations) — 85 paid fees, $8.5M revenue, $19.5M net USCIS revenue loss.
- DOL Office of Foreign Labor Certification LCA Performance Data archive — <https://www.dol.gov/agencies/eta/foreign-labor/performance>.
- BLS OEWS Annual Estimates — <https://www.bls.gov/oes/tables.htm>.
- BLS Employment Cost Index — <https://www.bls.gov/eci/>.
- State Department Nonimmigrant Visa Issuances — <https://travel.state.gov/content/travel/en/legal/visa-law0/visa-statistics/nonimmigrant-visa-statistics.html>.
- USCIS H-1B Employer Data Hub — <https://www.uscis.gov/tools/reports-and-studies/h-1b-employer-data-hub>.
- AHA H-1B Member Survey, December 2025.
- Costa, D. and Hira, R. (2020). *H-1B Visas and Prevailing Wage Levels: A Majority of H-1B Employers — Including Major U.S. Tech Firms — Use the Program to Pay Migrant Workers Well Below Market Wages.* Economic Policy Institute.

## License

MIT.
