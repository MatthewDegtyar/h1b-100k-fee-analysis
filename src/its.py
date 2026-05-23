"""Layer 2: Interrupted time series at Sept 21, 2025, with seasonal controls.

Tests whether the change in LCA filing volume by wage level is sharp at the
fee's effective date or part of a longer secular trend.

Specification (seasonally-adjusted ITS):

    y_t = beta0 + beta1*t + beta2*D_t + beta3*D_t*(t - tau)
              + alpha_2*Q2_t + alpha_3*Q3_t + alpha_4*Q4_t + epsilon_t

where:
    y_t = weekly count of certified H-1B LCAs at wage level L
    t   = weeks since ITS_START
    D_t = 1 if decision_date >= fee_effective_date else 0
    tau = week index of fee_effective_date
    Q2_t, Q3_t, Q4_t = calendar-quarter dummies (Q1 Jan-Mar is reference).
        These absorb the H-1B cap-lottery filing spike in calendar Q2/Q3
        (Apr-Sep), which would otherwise inflate the apparent pre-trend
        and bias the level-break estimate downward.

beta2 is the level discontinuity at the cutoff (immediate jump), net of
seasonality. beta3 is the post-cutoff slope change.

Estimated with Newey-West HAC standard errors (lag = 4 weeks) to handle
residual serial correlation.

We run the regression separately for each wage level and report:
  - point estimate and 95% CI for beta2 (level break)
  - point estimate and 95% CI for beta3 (slope change)

Output:
  - tables/its_estimates_by_wagelevel.csv
  - figures/its_break_by_wagelevel.png
"""

from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm

from src import config


def _load_h1b_certified() -> pd.DataFrame:
    path = config.PROCESSED_DIR / "lca_h1b.parquet"
    if not path.exists():
        raise SystemExit(f"Run clean_lca first; expected {path}")
    df = pd.read_parquet(path)
    if "CASE_STATUS" in df.columns:
        df = df[df["CASE_STATUS"].isin(["Certified", "Certified - Withdrawn"])]
    df = df.dropna(subset=["decision_date", "wage_level"])
    return df


def _weekly_panel(df: pd.DataFrame, level: str) -> pd.DataFrame:
    """Weekly count of LCAs at a given wage level over the ITS window.

    Excludes the 2025 government shutdown window (Oct 1, 2025 - Nov 2, 2025)
    because DOL processing was mechanically zero during that period; including
    those weeks would bias the post-cutoff slope estimate downward by an
    amount unrelated to the fee.
    """
    sub = df[(df["wage_level"] == level)
             & (df["decision_date"] >= config.ITS_START)
             & (df["decision_date"] <= config.ITS_END)].copy()
    sub["week"] = sub["decision_date"].dt.to_period("W").dt.start_time
    counts = sub.groupby("week").size().rename("y")
    all_weeks = pd.date_range(config.ITS_START, config.ITS_END, freq="W-MON")
    panel = counts.reindex(all_weeks, fill_value=0).rename_axis("week").reset_index()
    panel = panel.rename(columns={"index": "week"})

    # Drop weeks within the shutdown window.
    shutdown_mask = ((panel["week"] >= config.SHUTDOWN_START)
                     & (panel["week"] <= config.SHUTDOWN_END))
    panel = panel[~shutdown_mask].reset_index(drop=True)
    return panel


def _fit_its(panel: pd.DataFrame) -> dict:
    """Fit the ITS regression to a weekly panel; return point estimates + CIs."""
    panel = panel.copy()
    panel["t"] = (panel["week"] - panel["week"].min()).dt.days / 7.0
    cutoff_idx = float(
        (config.FEE_EFFECTIVE_DATE - panel["week"].min()).days / 7.0
    )
    panel["D"] = (panel["t"] >= cutoff_idx).astype(int)
    panel["post_t"] = panel["D"] * (panel["t"] - cutoff_idx)

    # Calendar-quarter dummies. Q1 (Jan-Mar) is the reference category.
    # H-1B LCA filings spike in calendar Q2 (Apr-Jun) following the March
    # H-1B cap lottery; the secondary spike in Q3 reflects late-summer
    # filings for October fiscal-year starts. Q4 is the dominant pre-fee
    # tail. Including these absorbs seasonality so the level break beta2
    # reflects the policy step, not the season at the cutoff date.
    quarter = panel["week"].dt.quarter
    panel["Q2"] = (quarter == 2).astype(int)
    panel["Q3"] = (quarter == 3).astype(int)
    panel["Q4"] = (quarter == 4).astype(int)

    X = sm.add_constant(panel[["t", "D", "post_t", "Q2", "Q3", "Q4"]])
    model = sm.OLS(panel["y"], X).fit(
        cov_type="HAC", cov_kwds={"maxlags": 4}
    )
    return {
        "n_weeks": len(panel),
        "cutoff_week": cutoff_idx,
        "beta0_intercept": model.params["const"],
        "beta1_pre_trend":  model.params["t"],
        "beta2_level_break": model.params["D"],
        "beta2_se": model.bse["D"],
        "beta2_ci_lo": model.conf_int().loc["D", 0],
        "beta2_ci_hi": model.conf_int().loc["D", 1],
        "beta3_slope_change": model.params["post_t"],
        "beta3_se": model.bse["post_t"],
        "beta3_ci_lo": model.conf_int().loc["post_t", 0],
        "beta3_ci_hi": model.conf_int().loc["post_t", 1],
        "alpha_Q2": model.params["Q2"],
        "alpha_Q3": model.params["Q3"],
        "alpha_Q4": model.params["Q4"],
        "panel": panel,
        "model": model,
    }


def _plot_its(results: dict[str, dict], out_path) -> None:
    fig, axes = plt.subplots(2, 2, figsize=(13, 10), sharex=True)
    for ax, (level, res) in zip(axes.flat, results.items()):
        panel = res["panel"]
        ax.plot(panel["week"], panel["y"], lw=0.8, color="steelblue", label="Weekly LCAs")
        # Pre-trend extrapolation includes seasonal dummies so we see the
        # underlying trend with seasonality preserved.
        seasonality = (
            res["alpha_Q2"] * panel["Q2"]
            + res["alpha_Q3"] * panel["Q3"]
            + res["alpha_Q4"] * panel["Q4"]
        )
        pre_pred = (res["beta0_intercept"]
                    + res["beta1_pre_trend"] * panel["t"]
                    + seasonality)
        ax.plot(panel["week"], pre_pred, color="black", ls="--", lw=1.2,
                label="Pre-fee seasonal trend")
        # Full ITS fit (pre-trend + step + post-slope + seasonality)
        D = panel["D"]
        post_t = D * (panel["t"] - res["cutoff_week"])
        full_pred = (res["beta0_intercept"]
                     + res["beta1_pre_trend"] * panel["t"]
                     + res["beta2_level_break"] * D
                     + res["beta3_slope_change"] * post_t
                     + seasonality)
        ax.plot(panel["week"], full_pred, color="firebrick", lw=1.4,
                label="ITS fit (with seasonality)")
        ax.axvline(config.FEE_EFFECTIVE_DATE, color="gray", ls=":", lw=1)
        ax.set_title(
            f"{level}: level break = {res['beta2_level_break']:+.0f} "
            f"[{res['beta2_ci_lo']:+.0f}, {res['beta2_ci_hi']:+.0f}]"
        )
        ax.set_ylabel("Weekly certified LCAs")
        ax.legend(fontsize=8, loc="upper right")
    fig.suptitle(
        "Interrupted time series: LCA filings by wage level around Sept 21, 2025",
        y=0.99,
    )
    plt.tight_layout()
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    print(f"  wrote {out_path}")


def main() -> int:
    df = _load_h1b_certified()
    print(f"loaded {len(df):,} H-1B certified rows")
    print()

    results = {}
    rows = []
    for level in config.WAGE_LEVELS:
        panel = _weekly_panel(df, level)
        if panel["y"].sum() == 0:
            print(f"  [skip] {level}: no rows in ITS window")
            continue
        res = _fit_its(panel)
        results[level] = res
        rows.append({
            "wage_level": level,
            "n_weeks": res["n_weeks"],
            "pre_trend_per_week": res["beta1_pre_trend"],
            "level_break_at_cutoff": res["beta2_level_break"],
            "level_break_se": res["beta2_se"],
            "level_break_ci_lo": res["beta2_ci_lo"],
            "level_break_ci_hi": res["beta2_ci_hi"],
            "slope_change_per_week_post": res["beta3_slope_change"],
            "slope_change_ci_lo": res["beta3_ci_lo"],
            "slope_change_ci_hi": res["beta3_ci_hi"],
        })
        print(f"  {level}: level break = {res['beta2_level_break']:+.0f} "
              f"[{res['beta2_ci_lo']:+.0f}, {res['beta2_ci_hi']:+.0f}]")

    out_table = pd.DataFrame(rows)
    out_table.to_csv(config.TABLES_DIR / "its_estimates_by_wagelevel.csv", index=False)
    _plot_its(results, config.FIGURES_DIR / "its_break_by_wagelevel.png")
    print()
    print(out_table.to_string(index=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
