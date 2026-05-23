"""Layer 2 robustness: placebo ITS at Sept 21, 2024 (one year pre-fee).

Standard falsification check for ITS designs: fit the same specification at
a date when no policy intervention occurred. A significant level break or
slope change at the placebo cutoff would suggest the methodology produces
spurious findings (e.g., from unmodeled seasonal patterns that coincide with
the calendar position of the real cutoff).

If the placebo runs clean (no significant breaks), it validates that the
methodology is detecting a real signal at Sept 21, 2025 -- not an artifact.

We use a one-year-back placebo so the seasonal position (late Sept) is the
same as the real cutoff. We truncate the sample at Sept 20, 2025 so the
"post-placebo" window does not bleed into the real-fee period.

Output:
  - tables/its_placebo_estimates.csv  (mirror of its_estimates_by_wagelevel.csv)
  - figures/its_placebo_at_2024_09_21.png
"""

from __future__ import annotations

import matplotlib.pyplot as plt
import pandas as pd
import statsmodels.api as sm

from src import config

PLACEBO_DATE = pd.Timestamp("2024-09-21")  # exactly one year before the real fee
PLACEBO_SAMPLE_END = pd.Timestamp("2025-09-20")  # day before real fee


def _load() -> pd.DataFrame:
    path = config.PROCESSED_DIR / "lca_h1b.parquet"
    df = pd.read_parquet(path)
    if "CASE_STATUS" in df.columns:
        df = df[df["CASE_STATUS"].isin(["Certified", "Certified - Withdrawn"])]
    df = df.dropna(subset=["decision_date", "wage_level"])
    # Truncate the sample so post-placebo doesn't bleed into the real fee period
    df = df[df["decision_date"] <= PLACEBO_SAMPLE_END]
    return df


def _weekly_panel(df: pd.DataFrame, level: str) -> pd.DataFrame:
    sub = df[(df["wage_level"] == level)
             & (df["decision_date"] >= config.ITS_START)].copy()
    sub["week"] = sub["decision_date"].dt.to_period("W").dt.start_time
    counts = sub.groupby("week").size().rename("y")
    all_weeks = pd.date_range(config.ITS_START, PLACEBO_SAMPLE_END, freq="W-MON")
    panel = counts.reindex(all_weeks, fill_value=0).rename_axis("week").reset_index()
    panel = panel.rename(columns={"index": "week"})
    return panel


def _fit(panel: pd.DataFrame) -> dict:
    panel = panel.copy()
    panel["t"] = (panel["week"] - panel["week"].min()).dt.days / 7.0
    cutoff_idx = float((PLACEBO_DATE - panel["week"].min()).days / 7.0)
    panel["D"] = (panel["t"] >= cutoff_idx).astype(int)
    panel["post_t"] = panel["D"] * (panel["t"] - cutoff_idx)
    q = panel["week"].dt.quarter
    panel["Q2"] = (q == 2).astype(int)
    panel["Q3"] = (q == 3).astype(int)
    panel["Q4"] = (q == 4).astype(int)
    X = sm.add_constant(panel[["t", "D", "post_t", "Q2", "Q3", "Q4"]])
    m = sm.OLS(panel["y"], X).fit(cov_type="HAC", cov_kwds={"maxlags": 4})
    return {
        "panel": panel, "model": m, "cutoff_week": cutoff_idx,
        "beta2": m.params["D"],
        "beta2_se": m.bse["D"],
        "beta2_ci_lo": m.conf_int().loc["D", 0],
        "beta2_ci_hi": m.conf_int().loc["D", 1],
        "beta2_pvalue": m.pvalues["D"],
        "beta3": m.params["post_t"],
        "beta3_se": m.bse["post_t"],
        "beta3_ci_lo": m.conf_int().loc["post_t", 0],
        "beta3_ci_hi": m.conf_int().loc["post_t", 1],
        "beta3_pvalue": m.pvalues["post_t"],
    }


def main() -> int:
    df = _load()
    print(f"loaded {len(df):,} pre-fee LCAs (truncated at {PLACEBO_SAMPLE_END.date()})")
    print(f"placebo cutoff: {PLACEBO_DATE.date()}")
    print()

    rows = []
    fig, axes = plt.subplots(2, 2, figsize=(13, 10), sharex=True)
    for ax, level in zip(axes.flat, config.WAGE_LEVELS):
        panel = _weekly_panel(df, level)
        if panel["y"].sum() == 0:
            continue
        res = _fit(panel)
        rows.append({
            "wage_level": level,
            "placebo_date": PLACEBO_DATE.date(),
            "level_break": res["beta2"],
            "level_break_ci_lo": res["beta2_ci_lo"],
            "level_break_ci_hi": res["beta2_ci_hi"],
            "level_break_p": res["beta2_pvalue"],
            "slope_change": res["beta3"],
            "slope_change_ci_lo": res["beta3_ci_lo"],
            "slope_change_ci_hi": res["beta3_ci_hi"],
            "slope_change_p": res["beta3_pvalue"],
        })
        sig_break = "*" if res["beta2_pvalue"] < 0.05 else ""
        sig_slope = "*" if res["beta3_pvalue"] < 0.05 else ""
        print(f"  {level}: level break = {res['beta2']:+.0f} "
              f"[{res['beta2_ci_lo']:+.0f}, {res['beta2_ci_hi']:+.0f}] "
              f"p={res['beta2_pvalue']:.3f}{sig_break}    "
              f"slope chg = {res['beta3']:+.1f}/wk "
              f"p={res['beta3_pvalue']:.3f}{sig_slope}")

        # Plot
        panel = res["panel"]
        ax.plot(panel["week"], panel["y"], lw=0.8, color="steelblue")
        ax.axvline(PLACEBO_DATE, color="red", ls=":", lw=1, label="Placebo cutoff (Sept 21, 2024)")
        ax.set_title(f"{level}: placebo level break = {res['beta2']:+.0f} "
                     f"(p={res['beta2_pvalue']:.2f})")
        ax.set_ylabel("Weekly certified LCAs")
        ax.legend(fontsize=8, loc="upper right")
    fig.suptitle(
        "Placebo ITS at Sept 21, 2024 -- one year before the real fee\n"
        "(sample truncated at Sept 20, 2025; pre-fee data only)",
        y=0.99,
    )
    plt.tight_layout()
    fig.savefig(config.FIGURES_DIR / "its_placebo_at_2024_09_21.png", dpi=150)
    plt.close(fig)

    out = pd.DataFrame(rows)
    out.to_csv(config.TABLES_DIR / "its_placebo_estimates.csv", index=False)
    print()
    print(out.to_string(index=False))
    print()
    print("Interpretation:")
    n_sig_break = (out["level_break_p"] < 0.05).sum()
    n_sig_slope = (out["slope_change_p"] < 0.05).sum()
    print(f"  Significant level breaks at placebo (p<0.05): {n_sig_break} of 4")
    print(f"  Significant slope changes at placebo (p<0.05): {n_sig_slope} of 4")
    if n_sig_break == 0 and n_sig_slope == 0:
        print("  --> No spurious findings at the placebo date. Methodology validated.")
    else:
        print("  --> Spurious findings at placebo. Investigate before reporting "
              "the real-fee result.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
