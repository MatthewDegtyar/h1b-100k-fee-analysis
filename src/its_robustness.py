"""Robustness checks for the ITS estimates.

Three additions:
  1. Donut specification — drop weeks within +/- DONUT_WEEKS around Sept 21,
     2025 to absorb the documented Sept 19-21 anticipatory pull-forward.
  2. Quadratic pre-trend — add t^2 to the regression to test whether the
     apparent post-cutoff slope change is really linear curvature.
  3. Power calculation — minimum detectable effect (MDE) at alpha=0.05
     and 80% power, derived from the standard error of the level-break
     coefficient.

Output:
  tables/its_robustness.csv -- a side-by-side comparison of base / donut /
    quadratic estimates per wage level.
  tables/its_power_mde.csv -- the level-break MDE table at 80% power.
"""

from __future__ import annotations

import pandas as pd
import statsmodels.api as sm

from src import config

DONUT_WEEKS = 2  # drop weeks within +/- 2 of Sept 21, 2025


def _load_h1b_certified() -> pd.DataFrame:
    df = pd.read_parquet(config.PROCESSED_DIR / "lca_h1b.parquet")
    df = df[df["CASE_STATUS"].isin(["Certified", "Certified - Withdrawn"])]
    return df.dropna(subset=["decision_date", "wage_level"])


def _weekly_panel(df: pd.DataFrame, level: str, *, donut: bool = False) -> pd.DataFrame:
    sub = df[(df["wage_level"] == level)
             & (df["decision_date"] >= config.ITS_START)
             & (df["decision_date"] <= config.ITS_END)].copy()
    sub["week"] = sub["decision_date"].dt.to_period("W").dt.start_time
    counts = sub.groupby("week").size().rename("y")
    all_weeks = pd.date_range(config.ITS_START, config.ITS_END, freq="W-MON")
    panel = counts.reindex(all_weeks, fill_value=0).rename_axis("week").reset_index()
    panel = panel.rename(columns={"index": "week"})
    # Always exclude the shutdown window
    shutdown_mask = ((panel["week"] >= config.SHUTDOWN_START)
                     & (panel["week"] <= config.SHUTDOWN_END))
    panel = panel[~shutdown_mask].reset_index(drop=True)
    # Optionally exclude a donut around the fee effective date
    if donut:
        donut_lo = config.FEE_EFFECTIVE_DATE - pd.Timedelta(weeks=DONUT_WEEKS)
        donut_hi = config.FEE_EFFECTIVE_DATE + pd.Timedelta(weeks=DONUT_WEEKS)
        donut_mask = (panel["week"] >= donut_lo) & (panel["week"] <= donut_hi)
        panel = panel[~donut_mask].reset_index(drop=True)
    return panel


def _fit(panel: pd.DataFrame, *, quadratic: bool = False) -> dict:
    panel = panel.copy()
    panel["t"] = (panel["week"] - panel["week"].min()).dt.days / 7.0
    cutoff = float((config.FEE_EFFECTIVE_DATE - panel["week"].min()).days / 7.0)
    panel["D"] = (panel["t"] >= cutoff).astype(int)
    panel["post_t"] = panel["D"] * (panel["t"] - cutoff)
    q = panel["week"].dt.quarter
    panel["Q2"] = (q == 2).astype(int)
    panel["Q3"] = (q == 3).astype(int)
    panel["Q4"] = (q == 4).astype(int)
    cols = ["t", "D", "post_t", "Q2", "Q3", "Q4"]
    if quadratic:
        panel["t2"] = panel["t"] ** 2
        cols.insert(1, "t2")
    X = sm.add_constant(panel[cols])
    m = sm.OLS(panel["y"], X).fit(cov_type="HAC", cov_kwds={"maxlags": 4})
    out = {
        "n_weeks": len(panel),
        "level_break": m.params["D"],
        "level_break_se": m.bse["D"],
        "level_break_p": m.pvalues["D"],
        "level_break_ci_lo": m.conf_int().loc["D", 0],
        "level_break_ci_hi": m.conf_int().loc["D", 1],
        "slope_change": m.params["post_t"],
        "slope_change_se": m.bse["post_t"],
        "slope_change_p": m.pvalues["post_t"],
    }
    if quadratic:
        out["quad_coef"] = m.params["t2"]
        out["quad_p"] = m.pvalues["t2"]
    return out


def main() -> int:
    df = _load_h1b_certified()
    print(f"loaded {len(df):,} H-1B certified rows")
    print(f"shutdown window: {config.SHUTDOWN_START.date()} to {config.SHUTDOWN_END.date()}")
    print(f"donut window: +/- {DONUT_WEEKS} weeks around {config.FEE_EFFECTIVE_DATE.date()}")
    print()

    rows = []
    for level in config.WAGE_LEVELS:
        # Base spec
        p_base = _weekly_panel(df, level, donut=False)
        r_base = _fit(p_base, quadratic=False)
        rows.append({**r_base, "wage_level": level, "spec": "base"})
        # Donut spec
        p_donut = _weekly_panel(df, level, donut=True)
        r_donut = _fit(p_donut, quadratic=False)
        rows.append({**r_donut, "wage_level": level, "spec": "donut"})
        # Quadratic spec (no donut, to isolate the quadratic effect)
        r_quad = _fit(p_base, quadratic=True)
        rows.append({**r_quad, "wage_level": level, "spec": "quadratic"})

    out = pd.DataFrame(rows)
    # Reorder columns
    cols = ["wage_level", "spec", "n_weeks",
            "level_break", "level_break_se", "level_break_p",
            "level_break_ci_lo", "level_break_ci_hi",
            "slope_change", "slope_change_se", "slope_change_p",
            "quad_coef", "quad_p"]
    out = out[[c for c in cols if c in out.columns]]
    out_path = config.TABLES_DIR / "its_robustness.csv"
    out.to_csv(out_path, index=False)
    print(out.to_string(index=False))
    print()
    print(f"wrote {out_path}")

    # Power / MDE table at alpha=0.05, two-sided, 80% power.
    # For Wald test in OLS, MDE ~= (z_{1-alpha/2} + z_{0.8}) * SE = 2.802 * SE.
    print()
    print("=" * 72)
    print("Minimum detectable effect (MDE) on level break, alpha=0.05, 80% power")
    print("MDE = 2.802 * SE  (Wald approximation)")
    print("=" * 72)
    pwr_rows = []
    for level in config.WAGE_LEVELS:
        base = out[(out["wage_level"] == level) & (out["spec"] == "base")].iloc[0]
        # Baseline weekly volume = mean over pre-cutoff weeks
        p = _weekly_panel(df, level, donut=False)
        p["t"] = (p["week"] - p["week"].min()).dt.days / 7.0
        cutoff = float((config.FEE_EFFECTIVE_DATE - p["week"].min()).days / 7.0)
        baseline = p.loc[p["t"] < cutoff, "y"].mean()
        mde = 2.802 * base["level_break_se"]
        pwr_rows.append({
            "wage_level": level,
            "baseline_weekly_LCAs": int(baseline),
            "level_break_SE": int(base["level_break_se"]),
            "MDE_80pct_power": int(mde),
            "MDE_as_pct_baseline": mde / baseline * 100,
        })
    pwr = pd.DataFrame(pwr_rows)
    pwr_path = config.TABLES_DIR / "its_power_mde.csv"
    pwr.to_csv(pwr_path, index=False)
    print(pwr.to_string(index=False))
    print()
    print(f"wrote {pwr_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
