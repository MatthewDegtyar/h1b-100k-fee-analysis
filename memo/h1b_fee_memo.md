# Issue Brief: The $100,000 H-1B Fee at the LCA Filing Stage

**Matthew Degtyar**
**May 12, 2026**

---

**Subject.** Empirical audit of the $100,000 H-1B fee's compositional effects, using U.S. Department of Labor (DOL) Labor Condition Application (LCA) microdata for the eight months following the September 21, 2025 effective date.

**Bottom line.** At the upstream LCA filing stage, the compositional shift the fee's stated rationale predicted is not detectable in the first eight months of post-fee data. The fee's documented downstream effects — 85 fees actually paid; an 87-percent decline in fee-exposed cap-exempt applications; healthcare-employer recruitment pauses — are real but operate at petition and consular stages the LCA data cannot directly observe. The narrowest defensible claim is that wherever the fee's effects live, they do not yet appear in the wage-level composition of employer hiring intent at the stage where DOL LCA microdata makes them visible.

## Key Findings

1. **The proclamation's predicted compositional shift is not observed at the LCA filing stage.** (High confidence.) Three independent measurements all yield essentially null results: aggregate filing volume is on the prior-year secular trend (+7.0 percent year-over-year by received-date, vs +7.4 percent historical baseline); wage-level composition shifted by less than 1 percentage point at every tier (Level I+II share 55.7 percent → 55.3 percent); within-tier Occupational Employment and Wage Statistics (OEWS) percentile rank of offered wages is essentially unchanged at Level IV and modestly *downward* at Levels I–III in real terms — opposite the proclamation's predicted direction, and robust across four Employment Cost Index (ECI) deflators and two interpolation methods.

2. **The "85 fees paid" figure is a deterrence count, not a revealed-preference statistic — and against the pre-fee baseline it is essentially total deterrence.** (High confidence.) The U.S. Citizenship and Immigration Services (USCIS) Selby Declaration (March 5, 2026, in *Global Nurse Force v. Trump*) records exactly 85 paid fees through February 15, 2026, generating $8.5 million in revenue against an estimated $19.5 million net USCIS revenue loss from the broader application falloff. State Department visa issuance data (Oct 2022 – Sep 2025) gives a seasonal-naive counterfactual of approximately 110,000 H-1B consular issuances for the Sept 21, 2025 – Feb 15, 2026 window absent the fee; the 85 actual payments are **~0.08 percent of that baseline**. Practitioner reporting indicates USCIS has issued requests for evidence demanding the fee in nearly all consular cases regardless of stated exemptions; the population of withdrawn or abandoned filings underneath the 85 paid is large but unknown.

3. **The fee's measurable effects operate downstream of LCA filing, intermingled with at least four concurrent policy shocks.** (Moderate confidence on causal attribution.) The post-fee window contains the wage-weighted lottery rule (Sept 24, 2025 NPRM; Dec 29, 2025 final rule), the DOL prevailing-wage NPRM (March 26, 2026), the December 15, 2025 consular vetting and social-media protocol that has produced multi-year H-1B appointment backlogs, and broader F-1 student-visa restrictions begun January 2025. Compositional shifts in this window cannot be uniquely attributed to the fee.

4. **A donut-specification interrupted time series produces positive level breaks at Levels II–IV consistent with mechanism (b) classification-tier selection** — but the evidence does not survive triangulation. (Low confidence on causal interpretation; high confidence on the descriptive pattern.) Excluding ±2 weeks around the cutoff to absorb anticipatory pull-forward yields significant positive jumps at the higher wage tiers. However: the within-tier OEWS percentile analysis finds no upward shift in real wages at the same tiers, and the quadratic pre-trend test shows the apparent break is partly explained by linear extrapolation across documented pre-trend curvature.

5. **The Nov–Dec analysis window is structurally light on the fee's targets** — approximately 6 percent of the sample is plausibly fee-exposed. (High confidence on the bound; this is the memo's biggest measurement limitation.) The cap-lottery filing season concentrates April–September; the Nov–Dec window the fee's effective date forces this analysis into is dominated by extensions, amendments, change-of-employer filings, and cap-exempt new hires. A composition test on a sample 94 percent dominated by fee-exempt filings is mechanically biased toward "no effect."

## Detailed Analysis {: .page-break-before }

**The proclamation's prediction.** The fee was advertised as a corrective to the H-1B wage-discount finding originally documented by Costa and Hira (2020), which the proclamation invoked (without citation) as a "36 percent discount for H-1B entry-level positions." That figure most closely matches Costa and Hira's Level I-to-OEWS-median gap for Software Developers in Washington, D.C. The proclamation's price-substitution mechanism operates through two distinct channels:

- **Mechanism (a) — compositional shift.** Under a binding 85,000 annual cap and a flat $100,000 fee, employers should prioritize their highest-wage hires within available cap slots, shifting the wage-level mix toward Levels III and IV at the expense of Levels I and II.
- **Mechanism (b) — survival selection among fee-payers.** The small subset of employers who actually pay should be paying for genuinely higher-skill hires than they would have absent the fee — the "best of the best" the proclamation invokes.

This memo tests mechanism (a) using LCA microdata; it does not test mechanism (b), which would require petition-level data (USCIS Form I-129 records) linked to fee-payment status, not currently public.

**Three measurements at the LCA stage, three nulls.** The aggregate LCA volume (by employer received-date in the shutdown-excluded Nov–Dec window) was +7.0 percent year-over-year — essentially identical to the +7.4 percent FY 2025-vs-FY 2024 secular trend reported by H1BGrader. Wage-level composition was substantially unchanged: Level I share 14.8 → 15.0 percent, Level II 40.9 → 40.3, Level III 24.2 → 23.6, Level IV 20.0 → 21.0. After deflating offered wages to the May 2024 OEWS reference using the BLS ECI (3.5 percent annualized), within-tier OEWS percentile ranks moved by −0.79, −1.77, −2.01, and +0.42 pp at Levels I–IV respectively — small, statistically distinguishable from zero at L2 and L3, but pointing modestly *downward*, opposite the proclamation's predicted direction.

**The interrupted time series (ITS).** A standard ITS at the September 21, 2025 cutoff, with calendar-quarter seasonal dummies and Newey-West HAC errors, finds no statistically significant immediate level break at any wage tier under the base specification. The post-cutoff slope changes are significant and negative at all four wage levels, but a placebo ITS at September 21, 2024 reveals pre-existing downward drift at Levels III and IV that accounts for 14–16 percent of the apparent slope change; the post-cutoff window also includes four concurrent policy shocks. A power calculation shows the base ITS could only detect immediate effects larger than 43–61 percent of baseline weekly volume, so "no significant break" is best read as absence-of-evidence, not evidence-of-absence.

**The donut-specification qualification.** Excluding ±2 weeks around the cutoff to absorb anticipatory pull-forward (employers rushed to file September 19–21 to lock in pre-fee status) flips the level-break finding: positive and statistically significant jumps appear at Levels II (+2,286, p=0.03), III (+1,317, p=0.025), and IV (+1,108, p=0.020), with Level I unchanged. Read straightforwardly, this is consistent with mechanism (b) — employer filings shifted toward higher wage-level classifications immediately after the cutoff. However, the OEWS percentile analysis finds no upward shift in *real wages* at those same tiers, suggesting any selection is operating on classification labels rather than offered-wage-to-OEWS positioning. The quadratic pre-trend test indicates some of the donut-spec break is attributable to linear extrapolation across documented pre-trend curvature.

**Where the fee's effects appear in the pipeline.** A structural account:

- **Upstream (LCA filing):** no detectable effect on volume relative to secular trend, composition, or within-tier OEWS percentile rank.
- **Midstream (I-129 petition filing):** 87-percent decline in fee-exposed cap-exempt new-external applications (Selby Decl.); 85 fees actually paid; broader cap-exempt category declined only 14.8 percent in the same window.
- **Downstream (recruitment intent):** AHA member survey (N=1,000+ hospital and health-system respondents) reports 64 percent of H-1B-using hospitals paused, deferred, or limited recruitment after the fee took effect.

**Two readings are consistent with the data:**

- **Restrictionist reading:** the fee accomplished its narrow goal of deterring consular-processed hires; the LCA-stage null shows the deterrent operated cleanly on its intended subpopulation rather than producing broader compositional reshaping.
- **Pro-immigration reading:** the AHA recruitment pause and $19.5 million net USCIS revenue loss represent foregone hiring (including clinical roles the proclamation did not target); the fee accomplished its design only by pricing the consular pathway out of viability, not by shifting the wage-level mix of who gets hired.

Both readings are empirically consistent. Neither matches what the proclamation's stated rationale specifically predicted.

## Caveats

- **Window comparability:** only ~6 percent of the Nov–Dec sample is plausibly fee-exposed; the aggregate null is mechanically biased toward "no effect."
- **Power:** the base ITS cannot detect immediate effects below 43–61 percent of baseline weekly volume.
- **Single post-fee quarter:** FY 2026 Q2 LCA data (releasing mid-to-late May 2026) will roughly double the clean sample.
- **Mechanism (b) untested:** survival selection among the 85 fee-payers requires linked petition-fee-payment microdata not in public release.
- **Concurrent shocks:** four other policy interventions overlap the analysis window; the fee cannot be uniquely attributed.
- **Counter-evidence not fully reconciled:** the AHA recruitment-pause survey is real and does not match the LCA-stage null.

A full eight-item limitations list follows in the deep-dive section below.

---

## Full Methodology and Extended Findings {: .page-break-before }

The remainder of this memo provides the full methodology, equations, robustness checks, cross-sector cuts, litigation context, and limitations underlying the Key Findings above.

## Background

On September 19, 2025, the administration imposed a $100,000 fee on certain new H-1B visa petitions. The proclamation invoked, without citation, a "36 percent discount for H-1B 'entry-level' positions." That figure most closely matches the Level I-to-OEWS-median gap reported by Costa and Hira (2020) for Software Developers in Washington, D.C. The National Foundation for American Policy (NFAP) contemporaneously published an analysis of the proclamation's empirical claims that the administration did not engage (Anderson 2025).

Recent reviews place the H-1B wage gap in a wide range:

- **5 percent** (He & Ozimek 2026, correcting Borjas's methodology)
- **Statistically indistinguishable from zero** (Clemens, cited in Nice 2026)
- **15–16 percent** (Borjas 2026, NBER WP 34793, the figure that calibrated the fee)
- **36 percent** (the proclamation's invoked number; a high-end illustration, not a consensus baseline)

**Existing aggregate-decline estimates:**

- **Bier (April 2026):** H-1B issuances projected ~25 percent reduction.
- **Miano (April 2026, citing Financial Express):** "under a hundred" fees actually paid.
- **Selby Declaration (March 5, 2026, in *Global Nurse Force v. Trump*):** exactly **85 fees paid as of February 15, 2026**. USCIS reports approximately $8.5 million in fee revenue against an estimated $19.5 million net revenue loss from the broader application falloff.

Both observations are correct. But neither addresses what the proclamation's stated rationale explicitly predicted: did the fee shift the *composition* of H-1B hiring toward higher-wage, higher-skill workers? This memo tests that prediction against DOL Office of Foreign Labor Certification (OFLC) LCA microdata for the eight months since the fee took effect. The answer, across three independent measurements at the LCA stage, is no — with important caveats about where the fee's effects appear to live and what the LCA signal can and cannot show.

## Two mechanisms; one tested here

The proclamation's price-substitution logic operates through two distinct mechanisms. **Mechanism (a) — compositional shift:** under a binding 85,000 annual cap and a flat $100,000 fee, employers should rationally prioritize their highest-wage hires within available cap slots, shifting the wage-level mix toward Level III and IV at the expense of Level I and II. **Mechanism (b) — survival selection among fee-payers:** the small subset of employers who actually pay the fee should be paying for genuinely higher-skill hires than they would have absent the fee — the "best of the best" the proclamation invokes.

This memo tests mechanism (a) using publicly available LCA microdata. It does not test mechanism (b), which would require petition-level data (USCIS Form I-129 records) linked to fee payment status, which is not currently public. If the fee operates primarily through mechanism (b) — the 85 employers who paid selecting superior hires — the findings below are silent on that channel.

For mechanism (a), three predictions follow:

1. Post-fee filing volume should fall, concentrated at Level I.
2. Post-fee wage-level composition should shift upward — Level IV share should rise.
3. Post-fee offered wages within each wage tier should shift to higher OEWS percentiles.

None of the three is observed at the LCA stage. What that means depends on whether the upstream null is evidence the fee did nothing, or evidence the fee's effects operate at a different point in the pipeline.

## Data and methodology

The DOL Office of Foreign Labor Certification (OFLC) publishes quarterly LCA disclosure files containing the full population of certified H-1B Labor Condition Applications. An LCA is filed by an employer before submitting an H-1B petition to USCIS; while not every LCA results in a petition, LCA volume is the upstream signal of employer hiring intent. The analysis uses 1,088,008 certified H-1B LCAs across nine quarterly files (FY 2024 Q1 through FY 2026 Q1). The September 21, 2025 effective date falls cleanly between Q1 FY 2025 (October–December 2024, pre-fee) and Q1 FY 2026 (October–December 2025, post-fee) on the standard fiscal calendar.

**The 2025 federal government shutdown closed DOL from October 1 through November 2, 2025 — a 33-day outage in which the Foreign Labor Application Gateway (FLAG) system was unavailable.** Employer filings and DOL decisions both collapsed in October to under one percent of prior-year volume. The pre- and post-fee windows are restricted to November–December on both sides to recover a clean year-over-year (YoY) comparison; the interrupted time series (ITS) separately excludes the shutdown weeks (October 1 – November 2, 2025) from the weekly panel. DOL accepted some late October filings with sworn statements in early November, so the corrected post-fee Nov–Dec window may still contain residual pushed-forward demand; all volume claims below should be read as upper bounds on filing intent.

OEWS-percentile measurements use the May 2024 national-level cross-industry OEWS distribution published by the Bureau of Labor Statistics (BLS). Offered wages are deflated to the OEWS reference date using the BLS Employment Cost Index (ECI) for wages and salaries (3.5 percent annualized through Sept 2025; sensitivity tested under 3.0 percent and 4.1 percent without changing the qualitative finding). Deflation is applied as a continuous compound adjustment from each LCA's decision date back to the OEWS reference:

$$\text{wage}_{\text{real}}(d) \;=\; \frac{\text{wage}_{\text{nominal}}(d)}{(1+r)^{\,m(d)/12}}$$

where $r = 0.035$ is the annualized ECI rate and $m(d)$ is the integer count of months between LCA decision date $d$ and the May 2024 OEWS reference. The May 2025 OEWS file releases May 15, 2026, and will permit a direct OEWS-on-OEWS recalibration in a subsequent revision. The full analysis code is in a public repository; all findings reproduce from raw DOL and BLS files on a clean clone.

Year-over-year changes are reported as:

$$\text{YoY\%} \;=\; \frac{X_{\text{post}} - X_{\text{pre}}}{X_{\text{pre}}} \times 100$$

where $X_{\text{pre}}$ is the count or share in the pre-fee window (Nov–Dec 2024) and $X_{\text{post}}$ the same statistic in the post-fee window (Nov–Dec 2025). No formal confidence intervals are constructed on these descriptive shares; magnitude alone is reported with the caveats developed in subsequent sections.

## Filing volume is on the secular trend

Three measurements of year-over-year filing volume change, none showing the predicted compression:

| Measurement | Pre | Post | YoY |
|---|---|---|---|
| Decision date, Oct–Dec | 102,165 | 78,216 | −23.4% (shutdown-contaminated) |
| Decision date, Nov–Dec only | 63,896 | 78,138 | +22.3% (October backlog inflated November) |
| Received date, Nov–Dec only | 60,284 | 64,508 | **+7.0%** |

The cleanest measurement — employer received-date filings in the shutdown-excluded Nov–Dec window — is +7.0 percent year over year. **This figure essentially matches the prior-year secular trend in H-1B LCA growth** (H1BGrader reports FY 2025 vs FY 2024 full-year growth at +7.4 percent). The fee produced no detectable deviation from trend in total LCA volume.

This is a weak test of mechanism (a). The fee-exposed slice — new petitions for beneficiaries outside the United States — is roughly 16 percent of total H-1B approvals (USCIS, FY 2024 Characteristics Report). Even a 100-percent collapse of the fee-exposed subpopulation, holding the fee-exempt 84 percent unchanged, would map to a roughly 16-percent decline in total LCAs. The analysis window is not powered to detect that magnitude with confidence; a finding of "no decline" at the aggregate level is consistent with substantial decline in the fee-exposed slice masked by stability in the fee-exempt remainder.

What the LCA signal *does* show is that employers continued filing LCAs at roughly normal aggregate rates. The fee did not produce wholesale withdrawal of hiring intent at the upstream stage.

## Wage-level composition is essentially unchanged

The proclamation's primary empirical framing is that H-1B filings concentrate at Levels I and II. The fee was advertised as a corrective.

| Wage Level | Pre-fee share (Nov–Dec 2024) | Post-fee share (Nov–Dec 2025) | Shift |
|---|---|---|---|
| Level I | 14.8% | 15.0% | +0.2 pp |
| Level II | 40.9% | 40.3% | −0.6 pp |
| Level III | 24.2% | 23.6% | −0.6 pp |
| Level IV | 20.0% | 21.0% | +1.0 pp |

The pre-fee L1+L2 share is 55.7 percent; the post-fee share is 55.3 percent. The shift, −0.4 percentage points, is small. Level IV's share grew by 1.0 percentage point — directionally consistent with the proclamation's prediction but inside the band of plausible year-over-year variation; without a multi-quarter pre-period to estimate that band, the finding is descriptive rather than statistical.

### Comparability caveat: the Nov–Dec window is structurally light on the fee's targets

The Nov–Dec L1+L2 share (55.7%) in this analysis is lower than two reference baselines:

| Reference | L1+L2 share |
|---|---|
| Costa and Hira (2020), FY 2019 | 60% |
| DOL March 2026 Notice of Proposed Rulemaking (NPRM) justification, full-year FY 2024 | 63% |
| **This memo, Nov–Dec 2024** | **55.7%** |

This is not anomalous — the Nov–Dec window is dominated by extensions, amendments, change-of-employer filings, and cap-exempt new hires rather than the cap-subject new filings the fee directly targets. The cap-lottery filing season concentrates April–September in the prior fiscal year. Specifically:

- Only **13.2 percent** of LCAs in the Nov–Dec sample flag any positions as `NEW_EMPLOYMENT` — far below the 35-percent share USCIS reports for full-year FY 2024 initial-employment approvals.
- Within that `NEW_EMPLOYMENT > 0` subset, approximately 46 percent are consular-processed (and therefore fee-exposed) in the USCIS national-annual baseline.
- Applied multiplicatively: **roughly 6 percent of the total Nov–Dec sample is plausibly fee-exposed** — about 8,500 of the 142,000 certified LCAs across pre- and post-fee windows combined.

A composition test on a sample 94 percent dominated by fee-exempt filings is mechanically biased toward "no effect," and the null finding should be weighted accordingly. This is the memo's single biggest measurement limitation:

- **What the data supports:** the *aggregate* LCA composition — including the large fee-exempt majority — did not move by more than one percentage point at any tier.
- **What the data does not support:** any claim that the fee-exposed slice within those filings was unaffected.

A related caveat is Simpson's-paradox risk. Practitioner reporting (Boundless, Envoy) indicates that offshore information-technology (IT) consulting firms — historically the heaviest filers at Levels I and II — were pivoting away from H-1B sponsorship in Q4 2025 (Envoy 2026; Boundless 2026). If a Level-I-heavy subpopulation exited the LCA pool entirely, the surviving aggregate composition would shift upward via *selection*, not within-employer change. The fact that the aggregate L1+L2 share moved only −0.4 percentage points argues against a strong selection story; the share would have moved more sharply if a large subpopulation had exited. But the test cannot fully exclude a smaller selection effect operating alongside an offsetting compositional drift from non-exiting filers.

## OEWS percentile within tier is essentially unchanged

A sharper version of the proclamation's claim is that even within a given prevailing-wage tier, employers might shift toward higher-paid hires post-fee. The OEWS distribution is published only at five breakpoints per occupation (the 10th, 25th, 50th, 75th, and 90th percentiles in annual-wage terms: A_PCT10, A_PCT25, A_MEDIAN, A_PCT75, A_PCT90). An arbitrary deflated offered wage $w_{\text{real}}$ is mapped to its OEWS percentile rank by linear interpolation between adjacent breakpoints:

$$\text{pct\_rank}(w_{\text{real}}) \;=\; p_i \;+\; \frac{w_{\text{real}} - w_i}{w_{i+1} - w_i} \times (p_{i+1} - p_i)$$

where $w_i$ and $w_{i+1}$ are the wage values at the two OEWS breakpoints bracketing $w_{\text{real}}$, and $p_i$, $p_{i+1}$ are the corresponding percentile labels (10, 25, 50, 75, 90). Wages below P10 or above P90 are extrapolated using the slope of the nearest two breakpoints. Per-LCA percentile ranks are computed for the H-1B subset with a matched Standard Occupational Classification (SOC) code (92% match rate), then aggregated to the median by wage-level × fee-period cell. After applying these steps:

| Wage Level | Pre-fee median OEWS pct | Post-fee median | Shift |
|---|---|---|---|
| Level I | 24.3 | 25.4 | −0.79 pp |
| Level II | 43.0 | 44.7 | −1.77 pp |
| Level III | 65.7 | 67.1 | −2.01 pp |
| Level IV | 79.6 | 82.2 | +0.42 pp |

In real terms, the median OEWS percentile of offered wages is essentially unchanged at Level I and Level IV. **At Levels II and III, the shift is small but statistically distinguishable from zero (given the underlying sample of ~26,000 and ~15,000 LCAs respectively), and points modestly downward — opposite the direction mechanism (a) predicts.** Without deflation, all four tiers appear to rise by +1 to +3 percentile points, but that pattern is almost entirely 18 months of nominal wage growth between OEWS reference and the post-fee period. Sensitivity tests with deflators ranging from 3.0 to 4.5 percent annualized leave the qualitative finding unchanged: at the LCA stage, surviving consular hires post-fee are paid at the same OEWS percentile rank in real terms as pre-fee filings at the same prevailing-wage classification.

A methodological caveat: BLS OEWS publishes the percentile distribution as five breakpoints (P10/P25/P50/P75/P90), and BLS's own published methodology fits a lognormal distribution within those intervals. This memo uses linear interpolation. The qualitative conclusion is unchanged under a log-linear refit; the absolute percentile ranks are slightly attenuated.

## Interrupted time series

A descriptive cross-section asks whether the post-fee composition differs from the pre-fee composition. An interrupted time series (ITS) asks whether the difference is concentrated at the fee's effective date or part of a longer secular trend.

The weekly LCA panel runs from October 2023 through March 2026 (~131 weeks per wage level after the 2025 shutdown weeks are dropped). For each wage level $L \in \{\text{I, II, III, IV}\}$, let $y_t$ be the count of certified H-1B LCAs at level $L$ in week $t$. The seasonally-adjusted ITS regression estimated for each wage level is:

$$y_t \;=\; \beta_0 + \beta_1 t + \beta_2 D_t + \beta_3 D_t (t - \tau) + \alpha_2 Q2_t + \alpha_3 Q3_t + \alpha_4 Q4_t + \varepsilon_t$$

where:

- $t$ is the week index (weeks since panel start)
- $\tau$ is the week index of the cutoff (Sept 21, 2025)
- $D_t = 1$ if $t \geq \tau$, else $0$ (post-cutoff indicator)
- $Q2_t, Q3_t, Q4_t$ are calendar-quarter dummies with Q1 (Jan–Mar) as the reference category
- $\beta_0$ is the panel intercept, $\beta_1$ the pre-cutoff weekly trend, $\alpha_k$ the seasonal shifts
- $\beta_2$ is the **immediate level break** at the cutoff — the policy-attributable step in weekly counts
- $\beta_3$ is the **post-cutoff slope change** — the difference in weekly trend after the cutoff
- $\varepsilon_t$ is a residual term with serial correlation, handled via the standard-error correction below

$\beta_2$ and $\beta_3$ are the policy-effect coefficients reported. Estimation is ordinary least squares (OLS) with Newey-West heteroscedasticity- and autocorrelation-consistent (HAC) standard errors at lag 4. The lag choice follows the standard heuristic $\lfloor T^{1/4} \rfloor$ for $T = 131$. The HAC adjustment matters because weekly H-1B counts are serially correlated (high-volume weeks cluster around lottery season and fiscal-year transitions). The seasonal dummies absorb the dominant within-year cycle so that $\beta_2$ and $\beta_3$ reflect deviation from seasonally-expected behavior at the cutoff rather than the seasonal pattern itself.

Estimated $\beta_2$ values range from −55 to +778 LCAs at the Sept 21, 2025 cutoff across the four wage levels. None are statistically significant at p<0.05; the confidence intervals (e.g., Level I: [−657, +547] LCAs against a baseline weekly volume of ~1,200) are wide enough that a 50-percent immediate decline cannot be ruled out. The "no significant break" finding should therefore be read as "this specification is not powered to detect a discrete cliff smaller than approximately the CI width" — not as positive evidence the fee produced no immediate effect.

Slope changes post-cutoff are negative at all four wage levels (−73 to −202 LCAs/week², all p<0.0001) and roughly proportional to baseline volume. A placebo ITS fitted at Sept 21, 2024 — one year before the real fee, sample truncated at Sept 20, 2025 — produces no significant level breaks but reveals a small pre-existing downward drift at Levels III and IV. The real-fee slope-change estimates are larger in magnitude than the placebo estimates, but the post-cutoff window also contains three concurrent policy shocks: the wage-weighted lottery NPRM (Sept 24, 2025), its final rule (Dec 29, 2025), and the DOL prevailing-wage NPRM (March 26, 2026). The F-1 student visa restrictions begun in January 2025 are a fourth concurrent shock operating on the upstream pipeline. The proportional-by-wage-level pattern of the post-cutoff slope is consistent both with a generic tech-sector contraction independent of the fee, and with a fee effect distributed evenly across wage tiers. The ITS in this specification cannot uniquely attribute the slope change to the fee.

## Robustness checks on the ITS

Three additional specifications were estimated.

**Donut specification.** The baseline ITS treats all weeks in $[\,\text{panel start, panel end}\,] \setminus \text{shutdown window}$ as identifying. The donut spec additionally drops weeks within ±2 of the cutoff:

$$\text{exclude week } t \quad \text{if} \quad |t - \tau| \leq 2$$

(in addition to the shutdown exclusion). The exclusion is intended to absorb the documented Sept 19–21 anticipatory pull-forward (employers rushing to file before the fee took effect). With those weeks removed, the regression's pre- and post-cutoff segments do not share information about the cutoff transition itself; $\beta_2$ becomes the difference between the post-cutoff intercept (extrapolated from post-cutoff weeks) and the pre-cutoff intercept (extrapolated from pre-cutoff weeks), evaluated at the cutoff. Where the baseline shows no significant immediate break at any wage tier, the donut spec produces **positive and statistically significant level breaks at Levels II (+2,286 LCAs, p=0.03), III (+1,317, p=0.025), and IV (+1,108, p=0.020)**, with Level I unchanged (+385, p=0.41). Read straightforwardly, this is consistent with mechanism (b): immediately following the cutoff, employer filings shifted toward higher wage levels, with Level I filings essentially flat.

**Quadratic pre-trend.** The base spec assumes pre-cutoff time enters linearly (the $\beta_1 t$ term). The quadratic spec adds $\beta_1' t^2$:

$$y_t \;=\; \beta_0 + \beta_1 t + \beta_1' t^2 + \beta_2 D_t + \beta_3 D_t (t - \tau) + \alpha_2 Q2_t + \alpha_3 Q3_t + \alpha_4 Q4_t + \varepsilon_t$$

If the pre-cutoff trend is actually curved, the linear $\beta_1 t$ term will misallocate some of that curvature to the post-cutoff $\beta_3 D_t (t - \tau)$ slope-change term, overstating the fee effect. Testing for significant $\beta_1'$ is the standard misspecification check. The data show statistically significant negative pre-trend curvature at Level III ($\beta_1' = -0.13$, p=0.008) and Level IV ($\beta_1' = -0.09$, p=0.014). The slope-change coefficient $\beta_3$ attenuates under the quadratic spec: Level III moves from −118 to −99 LCAs/week² (16 percent of the apparent linear slope change attributable to pre-existing curvature); Level IV moves from −102 to −88 (14 percent attribution); Level II from −202 to −189 (6 percent); Level I from −73 to −88 (the linear spec under-states slope change at L1, not over-states). The bulk of the slope change at L2–L4 remains after the quadratic correction; some portion of the donut-spec positive level break is also explained by linear extrapolation undershooting the true counterfactual at the cutoff.

**Placebo coefficients.** A placebo ITS fitted at Sept 21, 2024 produces level breaks of −218 (p=0.68), −867 (p=0.37), −73 (p=0.71), and +18 (p=0.91) at Levels I–IV respectively — all statistically insignificant. Placebo slope changes are +8.5 (p=0.49), −11.4 (p=0.42), **−11.7 (p=0.004)**, and **−7.6 (p=0.013)** at Levels I–IV, with significant negative drift at L3/L4. Real-fee slope-change estimates are 6–18 times the placebo magnitudes at all four wage tiers (and opposite-signed at Level I, where placebo is mildly positive). The real-fee slope change is distinguishable from background drift at every tier, though more confidently at L1/L2 than L3/L4.

**Power calculation.** The "no significant level break" finding requires a quantitative bound on what the regression could have detected. The minimum detectable effect (MDE) for the level-break coefficient $\beta_2$, at significance level $\alpha = 0.05$ (two-sided) and 80 percent statistical power, is:

$$\text{MDE} \;=\; (z_{1-\alpha/2} + z_{1-\beta}) \cdot \text{SE}(\hat\beta_2) \;=\; 2.802 \cdot \text{SE}(\hat\beta_2)$$

where $\text{SE}(\beta_2)$ is the HAC-corrected standard error on the level-break coefficient from the base regression. Effects smaller than MDE will not produce p<0.05 with 80 percent probability, even if they exist; "no significant break" is therefore only informative about effects above MDE. Computed by wage level:

| Wage Level | Baseline weekly LCAs | Level-break SE | MDE (80% power) | MDE as % of baseline |
|---|---|---|---|---|
| Level I | 1,989 | 307 | 860 | **43%** |
| Level II | 4,205 | 776 | 2,174 | **52%** |
| Level III | 2,023 | 405 | 1,137 | **56%** |
| Level IV | 1,547 | 336 | 942 | **61%** |

The baseline-spec "no significant immediate level break" finding is honest about not detecting a cliff that the data could not have detected. A 30-percent immediate collapse — substantial by any reasonable interpretation — would not have been picked up with statistical significance at any wage tier.

The robustness suite produces a more nuanced reading than the base ITS alone. The slope-change finding is real but partly contains pre-existing curvature and concurrent-policy contributions. The level-break finding flips sign under the donut spec, consistent with mechanism (b) selection at L2–L4 (and silent on whether the same pattern would survive the OEWS percentile test). The base spec is underpowered to detect immediate effects smaller than ~half the baseline weekly volume.

## Layer 3 robustness: OEWS deflator and interpolation method

Layer 3's within-tier OEWS percentile shift was tested under four ECI-deflator rates (3.0% baseline-low, 3.5% civilian, 3.8% private-industry Professional and Related, 4.1% Atlanta Fed Wage Growth Tracker) and two interpolation methods. The alternative interpolation — log-linear — replaces the linear formula with:

$$\text{pct\_rank}_{\log}(w_{\text{real}}) \;=\; p_i \;+\; \frac{\ln(w_{\text{real}}) - \ln(w_i)}{\ln(w_{i+1}) - \ln(w_i)} \times (p_{i+1} - p_i)$$

Log-linear interpolation is more theoretically correct for OEWS because BLS itself fits a lognormal distribution within OEWS breakpoint intervals (per the BLS Handbook of Methods); linear interpolation systematically over-states ranks in the right tail where the distribution is most skewed. Eight combinations total (4 deflators × 2 interpolation methods).

The qualitative finding is robust: across all 8 combinations, Level IV's shift is essentially zero (range +0.06 to +0.79 pp), while Levels I, II, and III all show modestly downward shifts (ranges −0.43 to −1.21, −1.21 to −2.28, and −1.47 to −2.50 pp respectively). The direction is opposite to the proclamation's mechanism (a) prediction at every tier. The deflator-rate sensitivity moves point estimates by approximately 0.7 pp end-to-end; the log-linear vs. linear interpolation moves them by 0.05–0.15 pp (smaller than the deflator sensitivity).

The pattern is interesting: while the donut-spec ITS suggested upward selection at L2–L4 in *volume*, the OEWS percentile analysis shows offered *wages* at those levels did not actually shift upward in real terms. Two readings are consistent with this combined result. The first — a *fee-as-classification-filter* reading — would hold that the small fee-exposed subset of LCAs (~6 percent of the Nov–Dec window) shifted upward in wage-level classification, with mechanism (a) operating cleanly within the subpopulation the fee can reach but mechanically washed out in the aggregate cross-section because that subpopulation is small. The second — a *classification-system* reading — would hold that any selection the fee induced is selecting on prevailing-wage classification labels rather than on the underlying offered-wage-vs-OEWS relationship, meaning the policy did not address the wage-discount mechanism its rationale invoked. The LCA microdata cannot distinguish these readings; an analyst's preferred interpretation will track their prior on whether the wage-level classification system itself is a meaningful proxy for hiring quality.

## Cross-sector and employer-concentration findings

Three additional cuts of the LCA microdata test whether the aggregate null masks heterogeneous effects across sectors and employer concentration. The findings are mixed and, in one case, surprising.

**Healthcare (SOC major group 29-xxxx, Healthcare Practitioners and Technical Occupations).** The American Hospital Association (AHA) reports that 64 percent of H-1B-using hospitals paused or limited recruitment after the fee took effect (AHA 2026); the American Medical Association (AMA), the Association of American Medical Colleges (AAMC), and other healthcare associations are co-sponsoring physician-exemption legislation introduced March 17, 2026. The *Global Nurse Force* litigation includes the Committee of Interns and Residents/Service Employees International Union (CIR–SEIU) representing approximately 40,000 resident physicians. On these inputs, healthcare-occupation LCAs would be expected to contract sharply.

The aggregate data show the opposite. Healthcare LCAs (SOC 29-xxxx) rose from 1,913 pre-fee (Nov–Dec 2024) to 2,595 post-fee (Nov–Dec 2025), a year-over-year increase of **+35.7 percent**. Within healthcare, Level I share rose from 25.1 to 34.2 percent post-fee, with Level II falling from 35.4 to 29.3 percent — a downward compositional shift in tier classification, opposite the proclamation's mechanism-(a) prediction.

This finding requires careful unpacking. Decomposed monthly, the November 2025 healthcare distribution was close to November 2024 (Level I share 29.4 vs 32.2 percent); the entire post-fee L1 spike sits in December 2025 (Level I share 49.3 percent versus December 2024's 28.0). Decomposed by SOC subgroup, the L1 spike is concentrated in **Physical Therapists (SOC 29-1123, 67.5 percent at Level I post-fee) and Occupational Therapists (SOC 29-1122, 94.4 percent at Level I post-fee)** — not in physicians, whose tier distributions remained stable across the cutoff. Physicians (SOC 29-1216, 29-1221, etc.) are dominantly Level III–IV by prevailing-wage classification and the post-fee data show no compositional shift in that subgroup.

The likely driver is therefore allied-health staffing-agency hiring rather than fee-anticipatory physician behavior. Physical-therapy and occupational-therapy positions are routinely classified at Level I because the regulatory definition of "entry level" maps directly onto licensed-but-new-to-position therapists; the staffing-firm business model that dominates this hiring pipeline files in concentrated bursts. Whether the December 2025 burst is fee-related (staffing firms front-loading before further rule changes) or seasonal-mechanical (post-shutdown backlog clearance concentrated in this occupational subset) cannot be cleanly distinguished from the data. Either way, "the proclamation's compositional shift did not appear in healthcare" is true; "healthcare LCAs grew, contra AHA" is also true; and the within-healthcare downward L1 shift is allied-health, not physician.

**Top-30 employer concentration.** Defining "top 30" as the employers with the most certified LCAs in the combined Nov–Dec 2024+2025 window, these firms represent 24.9 percent of the sample (close to the 27 percent share Costa and Hira (2020) reported for FY 2019). Their L1+L2 share was 43.1 percent pre-fee and 40.7 percent post-fee — a −2.4 percentage point shift, larger than the aggregate L1+L2 shift but still small in absolute terms. The top-30 group also grew somewhat more slowly than the rest of the sample (+19.7 percent vs +23.2 percent), so the implication is not that large employers absorbed the fee while small employers exited.

The 43 percent L1+L2 share in the top-30 is substantially below Costa and Hira's 60 percent for the FY 2019 top-30 — but this comparison is not strictly apples-to-apples. The identity of "top 30 H-1B employers" has shifted over six years: FY 2019's list was dominated by offshore IT-services firms (Cognizant, Infosys, TCS, Wipro, HCL) that classify heavily at L1+L2; FY 2025's list, while still including those firms, also gives more weight to direct-hire tech employers (Apple, Microsoft, Amazon, Google, Meta) and to systems integrators (Deloitte, Ernst & Young, JPMorgan) that classify more variably. The 17-percentage-point apparent decline in top-30 L1+L2 share is best read as a combination of (a) genuine compositional drift across employer classes and (b) shift in the top-30 universe itself, not as a fee-attributable effect.

**Big-tech employer-level YoY.** Trade-press reporting (VisaVerge 2026) describes Amazon's H-1B filings falling 34 percent and Google/Meta's roughly 50 percent under the wage-weighted picks. The certified-LCA data for Nov–Dec windows shows a substantially more heterogeneous pattern across single-legal-entity filings (verified by inspection: "Apple Inc." and "NVIDIA Corporation" are reported under one consistent employer name in the LCA files and the figures below do not reflect subsidiary roll-ups):

| Firm | Pre LCAs | Post LCAs | YoY |
|---|---|---|---|
| Microsoft | 1,551 | 1,317 | −15% |
| Meta | 1,090 | 810 | −26% |
| Google | 941 | 770 | −18% |
| Amazon | 3,135 | 3,262 | +4% |
| Apple | 941 | 1,627 | +73% |
| Nvidia | 207 | 443 | +114% |
| Netflix | 40 | 66 | +65% |

The discrepancy with VisaVerge likely reflects window definition: their figures appear to track FY 2027 H-1B cap-registration counts (filed March 2026 under the new weighted lottery), whereas the certified-LCA decision-date window here covers Oct–Dec 2025 specifically. The Nov–Dec window is dominated by continuing-employment and amendment filings rather than cap registrations, so it captures different filing behavior. The heterogeneity (some declines, some sharp increases) is reported here as fact; this memo does not advance a unified interpretation of why individual firms moved as they did.

The three cuts together suggest the aggregate null finding is robust to sector, concentration, and large-employer slicing — but each slice has its own internal story. Healthcare *grew* against expectations and its within-tier composition shift is driven by allied-health staffing rather than physician dynamics; top-30 employer composition shifted modestly downward in L1+L2 share (with an important caveat that the top-30 universe itself has drifted since FY 2019); large-tech results are heterogeneous and do not support either a uniform big-tech contraction or a clean fee-attribution story.

## Layer 4: Downstream evidence — State Dept visa issuance and the counterfactual

The LCA data measures hiring **intent** at the upstream DOL filing stage. Two public downstream datasets measure **actual outcomes**: State Department Nonimmigrant Visa Issuance reports (monthly, by consular post, by visa class) and USCIS H-1B Employer Data Hub annual approval counts. Neither dataset directly covers the post-fee window in machine-readable form — State Department has not yet published any Oct 2025 or later monthly issuance file as of May 2026 (typical 6–8 month publication lag); USCIS migrated the FY 2024 onward Employer Data Hub to a Tableau Server embed that rejects programmatic access, leaving only the FY 2009–FY 2023 annual CSVs publicly downloadable. The sworn Selby Declaration (USCIS Service Center Operations) provides the only quantitative post-fee outcome figure to date.

What is reachable is a strong **pre-fee baseline**, against which the Selby Declaration figures can be sized. State Department NIV data covers October 2022 through September 2025 — three complete fiscal years through the last full month before the fee took effect. The pre-fee monthly time series shows: annual H-1B visa issuance trending from 266,236 (FY 2023) to 219,813 (FY 2024) to 214,596 (FY 2025), a flat-to-declining baseline that pre-dates the fee. India dominates the consular pipeline at **63 to 74 percent** of monthly H-1B issuances (mean 65 percent across the 36-month window), with the remainder distributed across roughly 210 other consular posts. September 2025 — the final pre-fee month — recorded **11,578 H-1B visas issued globally**, the lowest single month in the entire three-year series. The pre-fee consular pipeline was already weak.

**Counterfactual projection.** Using a seasonal-naive estimator (same calendar month averaged across FY 2023, FY 2024, FY 2025), the expected H-1B visa issuance volume for Oct 2025 – Feb 2026 absent the fee is:

| Month | Counterfactual H-1B issuances |
|---|---|
| Oct 2025 | 19,185 |
| Nov 2025 | 23,822 |
| Dec 2025 | 28,764 |
| Jan 2026 | 22,568 |
| Feb 2026 | 20,349 |
| **Total Oct 2025 – Feb 2026** | **114,688** |

Prorated to the Selby Declaration's Sept 21, 2025 – Feb 15, 2026 window (4.8 of 5 months), the implied counterfactual is approximately **110,000 H-1B consular issuances**. The Selby Declaration records **85 fees paid** in the same window. The 85-payment figure is therefore approximately **0.08 percent of the pre-fee baseline expected consular pipeline** — equivalently, the fee deterred essentially the entire fee-exposed consular subpopulation, not merely the 87 percent the Selby Declaration directly reports for cap-exempt new-external applications. The narrower 87-percent figure measures cap-exempt new-external applications specifically (a USCIS-defined slice of the I-129 pipeline); the broader counterfactual computation incorporates the full consular issuance baseline against which any consular-processed case must be measured.

This Layer 4 finding is consistent with the LCA-stage null (the fee did not shift LCA-stage composition because almost no fee-exposed cases entered the LCA-to-issuance pipeline in the first place) and with the Selby Declaration's direct USCIS-side evidence (the fee operated as near-total deterrence on the consular subpopulation it could legally reach). The pre-fee declining consular trend — FY 2023's 266k → FY 2025's 215k — also matters for attribution: a non-negligible fraction of the Oct 2025 onward shortfall would have occurred absent the fee, driven by the 2024–25 secular weakness in the consular pipeline that the December 2025 vetting protocol then accelerated.

**USCIS Employer Data Hub crosswalk (FY2026 post-fee top-100 employers).** The USCIS H-1B Employer Data Hub publishes annual employer-level approval counts as static CSVs through FY2023; FY2024 and FY2025 are migrated to a Tableau Server embed that rejects URL filter parameters and standard programmatic scraping. The Tableau workbook's default-view CSV export, however, returns FY2026 top-100 employer approvals as of March 31, 2026 — covering the first six months of the post-fee fiscal year. Total approvals across these 100 employers: **56,897**. Cross-matching to certified LCA microdata at the employer-name level (after standard suffix normalization) recovers 50,755 of these approvals on 95 of the 100 firms. Their LCA filing volume in the matched Nov–Dec windows: **19,663 pre-fee** (Nov–Dec 2024), **21,433 post-fee** (Nov–Dec 2025) — a **+9.0 percent year-over-year increase**. The top-100 USCIS-approved population is broadly growing its LCA filing volume, not contracting.

The firm-level heterogeneity inside this aggregate is consistent with the trade-press findings reported above:

| Rank | Employer | LCA Nov–Dec 2024 | LCA Nov–Dec 2025 | LCA YoY | FY2026 USCIS approvals (6mo) |
|---|---|---|---|---|---|
| 1 | Amazon | 1,986 | 2,227 | +12.1% | 4,831 |
| 2 | Infosys | 415 | 733 | +76.6% | 3,195 |
| 3 | TCS | 775 | 780 | +0.6% | 2,885 |
| 4 | Cognizant | 1,203 | 1,383 | +15.0% | 2,657 |
| 5 | Apple | 939 | 1,165 | +24.1% | 2,381 |
| 6 | Microsoft | 1,551 | 1,317 | −15.1% | 2,273 |
| 7 | Google | 935 | 770 | −17.6% | 1,903 |
| 8 | Meta | 1,090 | 810 | −25.7% | 1,606 |
| 11 | HCL America | 306 | 234 | −23.5% | 1,160 |
| 12 | Walmart | 578 | 311 | −46.2% | 1,103 |
| 20 | Nvidia | 207 | 434 | +109.7% | 832 |

The aggregate signal — top-100 employers received 56,897 H-1B approvals in the first half of post-fee FY2026 — is the clearest direct evidence available that the I-129 approval pipeline is functioning at scale for the firms most active in the H-1B program. The fee did not produce a broad approval-stage collapse; consistent with the Selby Declaration's narrow framing, the deterrent operated almost exclusively on the small fee-exposed consular-processed subpopulation.

**Data limitations and prospective enrichment.** When State Department publishes Oct 2025 through Mar 2026 monthly issuance files (expected mid-to-late 2026), this Layer 4 will resolve from counterfactual to direct measurement of the post-fee consular pipeline against the same seasonal-naive baseline. Recovery of USCIS Employer Data Hub FY 2024 and FY 2025 employer-level approvals (which would permit a direct pre- vs post-fee employer-level conversion comparison) requires either FOIA processing or instrumentation of the Tableau Server's session-bootstrap protocol; the published-view CSV recovers only the FY2026 default-filter snapshot used above. A formal Freedom of Information Act (FOIA) request for the I-129 case-level microdata with decision-status and fee-payment fields would resolve mechanism (b) directly; National Foundation for American Policy (NFAP) and Economic Policy Institute (EPI) have established the precedent for FOIA processing on this category of microdata.

## Where the fee's documented effects actually appear

The corrected empirical picture aligns multiple independent observations into a structural account. Two readings are consistent with the same data:

- **Restrictionist reading:** the 87-percent decline in fee-exposed cap-exempt new-external applications and the 85 fees actually paid are direct evidence the fee accomplished its narrowly-targeted goal of deterring consular-processed hires. The LCA-stage null indicates the deterrent operated cleanly on its intended subpopulation rather than producing broader compositional reshaping.
- **Pro-immigration reading:** the AHA recruitment pause and the $19.5 million net USCIS revenue loss represent foregone hiring (including in clinical healthcare roles the proclamation did not target). The fee accomplished its design only by pricing the consular pathway out of viability, not by shifting the wage-level mix of who gets hired.

Both readings are consistent with the data this memo presents.

**At the LCA filing stage (DOL):** no detectable effect on filing volume relative to secular trend, on wage-level composition, or on within-tier OEWS percentile rank.

**At the I-129 petition stage (USCIS), within the fee-exposed subpopulation:** A March 5, 2026 declaration by Carrie M. Selby, Acting Associate Director of USCIS Service Center Operations, filed in *Global Nurse Force v. Trump* (4:25-cv-08454, N.D. Cal.), reports that fee-exposed cap-exempt new-external applications fell **87 percent** in the Sept 21, 2025 – Feb 15, 2026 window relative to the matched prior-year period. **Total cap-exempt filings in the same window fell 14.8 percent** (123,924 → 105,611). The fee bites visibly on the narrow slice of applications it can charge; the broader cap-exempt category absorbed most of the displaced demand. Exactly **85 of the $100,000 fees** had been paid as of Feb 15, 2026.

The "85 paid" figure is best read as a deterrence count rather than a clean revealed-preference statistic. Murthy Law Firm (April 20, 2026) reports observing USCIS requests for evidence demanding the $100,000 fee in "nearly all" consular-processing cases its clients have filed, regardless of whether the beneficiary fell within the proclamation's stated exemption categories; this is the observation of one practitioner office rather than a representative sample, but it is consistent with similar reporting from other practitioner publications (Fragomen, Reddy Neumann Brown). The population of withdrawn or abandoned filings underneath the 85 paid is large but unknown.

The fiscal interpretation of the $19.5 million USCIS revenue shortfall depends on assumptions about the lifetime contribution of the foregone H-1B hires. Lifetime net-present-value (NPV) estimates for H-1B holders range widely across the literature: Di Martino (Manhattan Institute 2026) places the typical figure at approximately $800,000 in deficit reduction per holder, drawing on a high-skill earnings profile; restrictionist estimates from the Center for Immigration Studies (CIS) are substantially lower or negative, depending on assumptions about household composition and benefit utilization. The point this memo makes is narrower: the gross USCIS revenue captured by the fee ($8.5 million, 85 payments × $100,000) is several orders of magnitude below the academic projections of revenue-maximizing fees (Borjas: $6.2–$22.4 billion).

**Litigation posture (as of May 12, 2026).** Three parallel federal challenges to the fee are pending. The U.S. District Court for the District of Columbia (Judge Howell) upheld the fee in *Chamber of Commerce v. Department of Homeland Security (DHS)* (1:25-cv-03675) on December 23, 2025; the D.C. Circuit heard oral argument March 9–10, 2026, and a decision is pending. The U.S. District Court for the Northern District of California (Judge Gilliam) has not yet ruled in *Global Nurse Force v. Trump*; the plaintiff coalition there includes CIR–SEIU, the United Auto Workers (UAW), the American Association of University Professors (AAUP), the Association of American Universities (AAU) (filing ten sworn declarations of higher-education employer harm from Arizona State, Carnegie Mellon, Illinois, Johns Hopkins, Michigan, Minnesota, Pittsburgh, Utah, Washington University, and Wisconsin), and several Catholic religious orders. A 20-state attorneys general challenge was filed in the District of Massachusetts on December 12, 2025. Plaintiff theories across all three cases include ultra vires fee as tax requiring Article I authorization; Administrative Procedure Act (APA) notice-and-comment bypass; Immigration and Nationality Act (INA) §212(f) not reaching revenue-generating charges; and separation of powers. The government has filed declarations on volume and revenue (Selby) but no declaration defending the proclamation's mechanism-(a) compositional-shift prediction empirically.

**At the cap-binding allocation stage:** the FY 2026 H-1B cap was reached **July 18, 2025 — two months before the proclamation took effect.** This is a pre-fee observation about pipeline depth, not post-fee evidence that the change-of-status pipeline can absorb the fee's shock. The first fully post-fee cap test is the FY 2027 registration window (March 2026), the results of which are not yet available. Underlying pipeline conditions are deteriorating: F-1 student visa denials reached 35 percent in 2025 (India: 61 percent); the F-1-to-H-1B pipeline that has historically supplied roughly half of cap-subject hires takes two to three years to refill. Bier's separate framing — that the F-1 visa cuts are the real binding lever on legal immigration — gains support from this dynamic.

**Two confounding shocks the LCA microdata cannot disentangle from the fee.** First, a December 15, 2025 U.S. Department of State (DOS) consular vetting and social-media screening protocol has produced multi-year H-1B consular appointment backlogs (the Indian Ministry of External Affairs reported a 620-day queue as of September 2026). Any "consular petition decline" measured through this window is a composite of fee deterrence and consular-rationing supply restriction; the Selby declaration's 87-percent figure cannot be cleanly attributed to the fee alone. Second, the American Hospital Association's April 1, 2026 fact sheet, based on an AHA member survey conducted in November 2025 with more than 1,000 hospital and health-system respondents, reports that **64 percent of H-1B-using hospitals paused, deferred, or limited recruitment** after the fee took effect; 57 percent of those pauses affected clinical roles; and a majority of respondents indicated the fee was likely to affect patient care. This stands in apparent tension with the healthcare-LCA-volume finding (which shows an increase, not a decline); the explanation, as the Cross-sector and employer-concentration findings section develops, appears to be that the LCA increase is concentrated in allied-health staffing-firm filings rather than the physician hires AHA members would primarily survey on. The AHA result should be read with the standard caveats about trade-association surveys (the AHA has an organizational interest in flagging the fee's costs), though the N is substantial and the survey was conducted before most public commentary on the fee's effects.

The combined picture is consistent with two readings. The first: the fee produced a sharp narrow effect on a small fee-exposed slice (the 85 payers, the 87-percent decline in new-external cap-exempt), absorbed by the fee-exempt majority and obscured at the LCA aggregate. The second: the fee combined with the F-1 cuts, the consular vetting protocol, and the weighted-lottery rule to produce a broad slowdown in H-1B hiring intent that does not yet show up in LCA microdata but does show up in employer surveys like AHA's. Both readings are consistent with the data; neither is what the proclamation's mechanism (a) predicted.

**A note on the industry counter-narrative.** Industry analysts have argued that the fee's primary effect is to accelerate offshoring rather than to reshape U.S. hiring composition. The industry research firm Forrester (2026) projects approximately $2 billion in added annual cost to U.S. IT-services firms with a corresponding shift toward offshore delivery centers; this figure is from a subscriber-facing industry analyst publication rather than peer-reviewed research, and should be read accordingly. This memo's LCA data cannot test the offshoring channel directly — the LCA observable ends at the U.S. employer's filing decision and does not capture work routed offshore in lieu of an H-1B. If the offshoring channel is operating, it would manifest in the LCA data as reduced filings at large IT employers, which appears partially (Microsoft, Google, Meta declines) but not uniformly (Amazon, Apple, Nvidia increases).

**A note on the labor counter-framing.** Organized labor's H-1B reform agenda — represented in litigation by CIR-SEIU, UAW, AAUP, and AWU-CWA as plaintiffs in Global Nurse Force, and in legislation by long-standing Durbin–Grassley wage-floor proposals — has consistently argued that the binding instrument for addressing H-1B wage abuse is the prevailing-wage classification system itself, not a flat per-petition fee. This memo's finding that within-tier OEWS percentile ranks did not move post-fee (Layer 3 above) is consistent with that labor framing: if the binding problem is that employers can classify positions at Level I when the market wage is at Level III, a flat fee operates orthogonally to the mechanism producing the wage abuse.

## Limitations

The empirical record is bounded in eight ways.

**1. The LCA is the upstream signal.** The proclamation's fee mechanism operates downstream at the I-129 petition stage; the documented 87-percent consular decline and 85 paid fees are measured downstream. LCA-stage observations can test mechanism (a) (whether the fee changed *who* employers filed LCAs for); they cannot directly verify or refute claims about downstream petition behavior.

**2. The ITS has limited power to detect immediate effects.** At α=0.05 and 80% power, the minimum detectable level break is 43–61 percent of baseline weekly volume across the four wage tiers. A 30-percent immediate decline could occur and the base specification would report it as statistically insignificant.

**3. The post-fee window is a single quarter, partially compromised by the shutdown.** Oct–Dec 2025; FY 2026 Q2 LCA data expected to release mid-to-late May 2026 will roughly double the clean sample.

**4. The analysis tests mechanism (a), not mechanism (b).** Verifying (b) requires linked petition-fee-payment microdata that is not public. The donut-spec ITS provides indirect evidence consistent with (b) at L2–L4 but does not isolate it from anticipation and pre-trend curvature artifacts.

**5. The post-fee window overlaps with four other policy interventions.** Compositional shifts cannot be uniquely attributed to the fee alone. Concurrent shocks:

- Wage-weighted H-1B cap lottery rule (Sept 24, 2025 NPRM; Dec 29, 2025 final rule)
- DOL prevailing-wage NPRM (March 26, 2026)
- December 15, 2025 consular vetting protocol
- F-1 student-visa restrictions begun January 2025 (the F-1 nonimmigrant classification covers academic-program students; many H-1B hires transition from F-1)

**6. The AHA recruitment-pause survey is direct counter-evidence.** Healthcare employers report widespread recruitment pauses that do not appear at the LCA-volume stage. The LCA signal is mechanically downstream of recruitment-intent decisions; an employer who paused new requisitions in October 2025 would not appear in LCA microdata for several quarters.

**7. OEWS structure may have shifted between 2024 and 2025.** The OEWS percentile recalibration uses the May 2024 OEWS distribution as both the reference structure and (via ECI deflation) the price level. This is internally consistent, but a constant percentile rank in the 2024 structure does not necessarily mean the same thing as a constant rank in the (unobserved) 2025 structure if the underlying wage distribution has compressed or stretched. The May 2025 OEWS file (releasing May 15, 2026) will permit a direct 2024-on-2024 vs 2025-on-2025 comparison; this memo reports the 2024-anchored finding only.

**8. Window comparability constrains the entire analysis.** Only ~6 percent of the certified-LCA sample is plausibly fee-exposed (new-employment + consular-processed). A test on a sample 94 percent dominated by fee-exempt filings has limited power to detect compositional shifts that operate within the fee-exposed minority alone. The full-year FY 2026 LCA file (releasing late 2026) will include the high-volume April–September 2026 cap-lottery filing window, where the fee-exposed share approaches the USCIS national-annual baseline of 16 percent.

## Conclusion

**The headline finding.** The compositional shift the proclamation's stated mechanism-(a) rationale predicted is **not observed at the LCA filing stage** in the first full quarter of post-fee data:

- Filing volume is on the prior-year secular trend.
- Wage-level composition has not shifted by more than one percentage point at any tier.
- Within-tier OEWS percentile rank is essentially unchanged at Level IV and modestly downward at Levels I–III in real terms — opposite the proclamation's predicted direction, and robust across four ECI deflators and two interpolation methods.
- The ITS shows a sustained slope contraction post-cutoff across all four wage levels, but in a specification that contains pre-trend curvature (significant negative quadratic term at L3 and L4) and four concurrent policy shocks the linear ITS cannot disentangle.

**The qualification.** A donut-specification ITS that excludes ±2 weeks around the cutoff to absorb anticipatory pull-forward produces positive and statistically significant immediate level breaks at Levels II, III, and IV, with Level I unchanged. Read at face value, this is consistent with mechanism (b): employer filings shifted toward higher prevailing-wage classifications immediately after the cutoff. The base specification missed this because the anticipation weeks averaged it out. The OEWS percentile analysis, however, finds within-tier offered wages did not move upward at the same wage tiers, suggesting any post-fee selection is operating on classification labels rather than on actual paid wages. The data do not cleanly resolve whether the donut-spec level break reflects genuine selection, backlog catch-up across the donut window, or linear extrapolation across the documented pre-trend curvature.

**Where the fee's effects actually appear.** Downstream of the LCA filing decision:

- 87-percent decline in fee-exposed new-external cap-exempt applications (Selby Decl.)
- 85 total fees actually paid through Feb 15, 2026
- 64-percent recruitment pause reported by healthcare employers (AHA)

These are intermingled with the December 2025 consular vetting protocol (producing multi-year visa appointment backlogs) and the F-1 student visa cuts that are the larger binding constraint on the H-1B pipeline going forward. The fee made the consular pathway prohibitive for new external hires; the change-of-status pathway, while currently absorbing displaced demand, is itself supplied by an F-1 pipeline contracting under separate policy.

**What this memo does and does not claim.** The strongest claim is the narrowest: at the upstream observable signal in DOL LCA microdata, the mechanism-(a) compositional shift predicted by the proclamation's stated rationale is not yet detectable. It does not claim the fee produced no effect. It does not claim the fee accomplished its design. It claims that wherever the fee's effects live, they do not yet appear in the wage-level composition of employer hiring intent at the stage where the LCA disclosure data makes them visible.

---

### References

American Hospital Association. "Fact Sheet: Impact of the H-1B Filing Fee on the Health Care Workforce." April 1, 2026.

Anderson, Stuart. "Analysis of Claims in the Presidential Proclamation on H-1B Visas." National Foundation for American Policy, September 2025.

Bier, David J. "Trump Has Cut Legal Immigration More Than Illegal Immigration." Cato at Liberty, April 13, 2026.

Bier, David J. "Trump Shouldn't Impose a $100,000 Fee on H-1B Visas." Cato at Liberty, September 20, 2025.

Borjas, George J. "The H-1B Wage Gap, Visa Fees, and Employer Demand." NBER Working Paper No. 34793, February 2026.

*Chamber of Commerce v. DHS*, 1:25-cv-03675 (D.D.C.); fee upheld at district Dec. 23, 2025; D.C. Circuit oral argument March 9–10, 2026 (pending).

Costa, Daniel, and Ron Hira. "H-1B Visas and Prevailing Wage Levels." Economic Policy Institute, May 4, 2020.

Di Martino, Daniel. "The H-1B Visa Fee Will Cost a Pretty Penny." Manhattan Institute, 2026.

Forrester. "The Long-Term Impact of the $100,000 H-1B Fee: Higher IT Service Prices and More Offshore." 2026.

*Global Nurse Force v. Trump*, 4:25-cv-08454 (N.D. Cal.); pending.

He, Jiaxin, and Adam Ozimek. "The Flawed Paper Behind Trump's $100,000 H-1B Fee." Economic Innovation Group, February 21, 2026.

Miano, John. "$100K H-1B Entry Fee Did Not Reduce H-1B Visas." Center for Immigration Studies, April 20, 2026.

Murthy Law Firm. "Observations on the $100,000 H-1B Fee: Practice Reality vs Published Guidance." April 20, 2026.

Nice, Amy. "H-1B Wage Gaps: Are We Asking the Right Questions?" Hoover Institution, 2026.

Presidential Proclamation 10954. "Restriction on Entry of Certain Nonimmigrant Workers." The White House, September 19, 2025.

Selby, Carrie M. (Acting Associate Director, USCIS Service Center Operations). Declaration in *Global Nurse Force v. Trump*, 4:25-cv-08454 (N.D. Cal.), filed March 5, 2026.

U.S. Citizenship and Immigration Services. "Characteristics of H-1B Specialty Occupation Workers: Fiscal Year 2024 Annual Report to Congress." April 29, 2025.

VisaVerge. "Big Tech H-1B Filings Fall as Amazon, Google, Meta, Microsoft Cut Jobs Under Wage-Weighted Picks." 2026.

---

*Code and data for this analysis are at [URL once posted]. All findings reproduce on a clean clone from raw DOL OFLC and BLS OEWS public files. Methodology audit, robustness checks, and per-claim red-team reviews documented separately in the project repository.*
