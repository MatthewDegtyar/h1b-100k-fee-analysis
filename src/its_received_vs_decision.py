"""Sanity check: does the ITS slope-change finding hold if we use
received_date (employer filing intent) instead of decision_date (DOL
processing)?

Background: the 2025 shutdown depressed both received_date and decision_date
counts in Oct 2025, but the post-shutdown rebound looks different by the two
measures (decision_date has a sharper Nov spike from backlog clearance).
The slope-change interpretation should be roughly independent of which
clock we use; if it isn't, the finding is fragile.

Both specifications exclude the shutdown window (Oct 1 - Nov 2, 2025).
"""

from __future__ import annotations

import pandas as pd
import statsmodels.api as sm

from src import config


def _load_h1b() -> pd.DataFrame:
    df = pd.read_parquet(config.PROCESSED_DIR / "lca_h1b.parquet")
    df = df[df["CASE_STATUS"].isin(["Certified", "Certified - Withdrawn"])]
    df["received_date"] = pd.to_datetime(df.get("RECEIVED_DATE"), errors="coerce")
    return df.dropna(subset=["wage_level"])


def _weekly_panel(df: pd.DataFrame, level: str, date_col: str) -> pd.DataFrame:
    sub = df[(df["wage_level"] == level)
             & (df[date_col].notna())
             & (df[date_col] >= config.ITS_START)
             & (df[date_col] <= config.ITS_END)].copy()
    sub["week"] = sub[date_col].dt.to_period("W").dt.start_time
    counts = sub.groupby("week").size().rename("y")
    all_weeks = pd.date_range(config.ITS_START, config.ITS_END, freq="W-MON")
    panel = counts.reindex(all_weeks, fill_value=0).rename_axis("week").reset_index()
    panel = panel.rename(columns={"index": "week"})
    shutdown_mask = ((panel["week"] >= config.SHUTDOWN_START)
                     & (panel["week"] <= config.SHUTDOWN_END))
    return panel[~shutdown_mask].reset_index(drop=True)


def _fit(panel: pd.DataFrame) -> dict:
    panel = panel.copy()
    panel["t"] = (panel["week"] - panel["week"].min()).dt.days / 7.0
    cutoff = float((config.FEE_EFFECTIVE_DATE - panel["week"].min()).days / 7.0)
    panel["D"] = (panel["t"] >= cutoff).astype(int)
    panel["post_t"] = panel["D"] * (panel["t"] - cutoff)
    q = panel["week"].dt.quarter
    panel["Q2"] = (q == 2).astype(int)
    panel["Q3"] = (q == 3).astype(int)
    panel["Q4"] = (q == 4).astype(int)
    X = sm.add_constant(panel[["t", "D", "post_t", "Q2", "Q3", "Q4"]])
    m = sm.OLS(panel["y"], X).fit(cov_type="HAC", cov_kwds={"maxlags": 4})
    return {
        "n_weeks": len(panel),
        "level_break": m.params["D"],
        "level_break_p": m.pvalues["D"],
        "level_break_ci": m.conf_int().loc["D"].tolist(),
        "slope_change": m.params["post_t"],
        "slope_change_p": m.pvalues["post_t"],
        "slope_change_ci": m.conf_int().loc["post_t"].tolist(),
    }


def main() -> int:
    df = _load_h1b()
    print(f"loaded {len(df):,} certified H-1B LCAs")
    print(f"shutdown window excluded: {config.SHUTDOWN_START.date()} to {config.SHUTDOWN_END.date()}")
    print()

    rows = []
    for level in config.WAGE_LEVELS:
        for date_col, label in [("decision_date", "decision"), ("received_date", "received")]:
            panel = _weekly_panel(df, level, date_col)
            if panel["y"].sum() == 0:
                continue
            res = _fit(panel)
            rows.append({
                "wage_level": level,
                "date_clock": label,
                "n_weeks": res["n_weeks"],
                "slope_change": res["slope_change"],
                "slope_p": res["slope_change_p"],
                "slope_ci_lo": res["slope_change_ci"][0],
                "slope_ci_hi": res["slope_change_ci"][1],
                "level_break": res["level_break"],
                "level_p": res["level_break_p"],
            })

    out = pd.DataFrame(rows)
    print("Side-by-side: ITS slope change (LCAs/week^2), shutdown-excluded")
    print()
    for level in config.WAGE_LEVELS:
        sub = out[out["wage_level"] == level]
        for _, r in sub.iterrows():
            star = "*" if r["slope_p"] < 0.05 else " "
            print(f"  {level:<10} via {r['date_clock']:>8}_date: "
                  f"slope chg = {r['slope_change']:+8.1f}/wk^2  "
                  f"[{r['slope_ci_lo']:+7.1f}, {r['slope_ci_hi']:+7.1f}]  "
                  f"p={r['slope_p']:.4f}{star}")
        print()

    out.to_csv(config.TABLES_DIR / "its_received_vs_decision.csv", index=False)
    print(f"\nwrote {config.TABLES_DIR}/its_received_vs_decision.csv")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
