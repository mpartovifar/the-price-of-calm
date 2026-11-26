"""
inference.py
============
STEP C-ter of the pipeline: inference that survives a hostile reviewer.

The v1 tests in analysis.py treat every trading day as an independent draw.
They are not: volatility clusters, busy volume weeks stay busy, and the real
unit of replication for a seasonal claim is the SEASON (there are four), not
the ~250 days inside them. This module re-tests the three hypotheses with
methods that respect that, and records what changes.

    1. HAC STANDARD ERRORS (Newey-West)
        Same estimands as v1, but standard errors robust to autocorrelation and
        heteroskedasticity. Daily returns use the Newey-West rule-of-thumb
        bandwidth; log volume, which is far more persistent, uses a one-month
        bandwidth (cfg.HAC_LAGS_VOLUME).

    2. H1 MARKET MODEL
        "Excess over the IBEX" in v1 is r_ITX - r_IBEX, which silently assumes
        Inditex has a beta of exactly 1. The market model estimates the beta
        and measures the BBC-season abnormal return on top of it. Weekly
        returns are also tested for the PDD leg, because Madrid closes six
        hours before Nasdaq and same-date daily returns are not synchronous.

    3. H2 AS A HAC TEST ON SQUARED RETURNS
        Levene's test assumes independent observations. The squared-return
        differential  d_t = r_PDD^2 - r_ITX^2  has a positive mean exactly when
        PDD is more volatile, and its mean can be tested with HAC errors.

    4. H3 WITH THE CORPORATE CALENDAR AS CONTROLS
        Inditex goes ex-dividend in late April and late October, and its
        volume is 2-4x normal for about ten sessions either side. It also
        reports results in March, June, September and December. A log-volume
        regression with year effects and dummies for those windows asks
        whether ANY Apr-Jun uplift is left once the corporate calendar is
        accounted for.

    5. SEASON-LEVEL POWER
        With four seasons, what is the smallest effect the data could ever
        detect, and how many seasons would the observed effect need?

    6. MULTIPLE TESTING (Holm)
        Four confirmatory tests are run, one per hypothesis leg. Holm's
        step-down correction keeps the family-wise error rate at 5%.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats
from statsmodels.stats.multitest import multipletests
from statsmodels.stats.power import TTestPower

from . import config as cfg

MONTH_NAMES = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec",
]


# =============================================================================
# HELPERS
# =============================================================================
def newey_west_lags(n: int) -> int:
    """Newey-West (1994) rule-of-thumb bandwidth: floor(4 * (n/100)^(2/9))."""
    return int(np.floor(4 * (n / 100) ** (2 / 9)))


def _season_flag(index: pd.Index, months: tuple[int, ...] = cfg.BBC_MONTHS) -> np.ndarray:
    return np.asarray(pd.DatetimeIndex(index).month.isin(months), dtype=float)


def _ols_hac(y: np.ndarray, X: np.ndarray, maxlags: int):
    return sm.OLS(y, X).fit(cov_type="HAC", cov_kwds={"maxlags": maxlags})


def _one_sided_greater(z: float) -> float:
    """One-sided p-value for H1: parameter > 0, from an asymptotic z statistic."""
    return float(stats.norm.sf(z))


def hac_mean_test(values: pd.Series | np.ndarray, maxlags: int | None = None) -> dict:
    """
    HAC test of H0: mean = 0 against H1: mean > 0.

    Returned alongside: the classic iid t-test p-value on the same sample, so
    every table shows how much of the v1 significance was the iid assumption.
    """
    x = np.asarray(pd.Series(values).dropna(), dtype=float)
    lags = newey_west_lags(len(x)) if maxlags is None else maxlags
    fit = _ols_hac(x, np.ones((len(x), 1)), lags)
    t_iid, p_iid_two = stats.ttest_1samp(x, 0.0)
    return {
        "N": len(x),
        "Estimate": float(fit.params[0]),
        "SE_HAC": float(fit.bse[0]),
        "z_HAC": float(fit.tvalues[0]),
        "p_HAC": _one_sided_greater(float(fit.tvalues[0])),
        "p_iid": float(p_iid_two / 2 if t_iid > 0 else 1 - p_iid_two / 2),
        "HAC_lags": lags,
    }


def _coef_test(fit, column: int, contrast: np.ndarray | None = None) -> tuple[float, float, float]:
    """(estimate, se, z) for one coefficient, or for a linear contrast c'b."""
    if contrast is None:
        return float(fit.params[column]), float(fit.bse[column]), float(fit.tvalues[column])
    test = fit.t_test(contrast)
    est = float(np.squeeze(test.effect))
    se = float(np.squeeze(test.sd))
    return est, se, est / se


def weekly_returns(returns: pd.DataFrame) -> pd.DataFrame:
    """Compound daily returns into Friday-ending weekly returns."""
    return (1.0 + returns).resample("W-FRI").prod() - 1.0


# =============================================================================
# H1. SEASONAL ALPHA WITH HAC ERRORS AND A MARKET MODEL
# =============================================================================
def h1_hac_tests(returns: pd.DataFrame) -> pd.DataFrame:
    """
    One row per (rival, estimand). Estimates in bps per day (or per week).

    Estimands:
        BBC mean spread        mean of r_ITX - r_rival on BBC days (= v1 H1.3)
        BBC minus off-season   is the spread larger IN season than out of it?
                               Without this, a positive BBC mean could just be
                               a year-round Inditex premium.
        Market-model BBC alpha r_ITX = a + g*BBC + b*r_IBEX: BBC abnormal
                               return a + g, beta estimated, not assumed = 1.
        Market-model BBC - off g alone.
        Weekly BBC mean spread PDD leg on synchronous weekly returns.
    """
    bbc = _season_flag(returns.index)
    n_full = len(returns)
    lags_full = newey_west_lags(n_full)
    rows: list[dict] = []

    def add(rival: str, estimand: str, unit: str, n: int, est: float, se: float,
            z: float, p_iid: float, lags: int, extra: str = "") -> None:
        rows.append(
            {
                "Leg": f"{cfg.TARGET} vs {rival}",
                "Estimand": estimand,
                "Unit": unit,
                "N": n,
                "Estimate_bps": 1e4 * est,
                "SE_HAC_bps": 1e4 * se,
                "z_HAC": z,
                "p_HAC_one_sided": _one_sided_greater(z),
                "p_iid_one_sided": p_iid,
                "HAC_lags": lags,
                "Note": extra,
            }
        )

    for rival in (cfg.BENCHMARK, cfg.COMPETITOR):
        spread = (returns[cfg.TARGET] - returns[rival]).to_numpy()

        # (a) BBC-season mean spread - the v1 estimand with HAC errors.
        res = hac_mean_test(spread[bbc == 1])
        add(rival, "BBC mean spread", "bps/day", res["N"], res["Estimate"],
            res["SE_HAC"], res["z_HAC"], res["p_iid"], res["HAC_lags"])

        # (b) BBC minus off-season: spread_t = c + d*BBC_t.
        X = sm.add_constant(bbc)
        fit = _ols_hac(spread, X, lags_full)
        est, se, z = _coef_test(fit, 1)
        t_iid = sm.OLS(spread, X).fit()
        p_iid = _one_sided_greater(float(t_iid.tvalues[1]))
        add(rival, "BBC minus off-season", "bps/day", n_full, est, se, z, p_iid,
            lags_full)

    # (c, d) Market model against the IBEX.
    y = returns[cfg.TARGET].to_numpy()
    X = np.column_stack([np.ones(n_full), bbc, returns[cfg.BENCHMARK].to_numpy()])
    fit = _ols_hac(y, X, lags_full)
    iid = sm.OLS(y, X).fit()
    beta = float(fit.params[2])
    contrast = np.array([[1.0, 1.0, 0.0]])
    est, se, z = _coef_test(fit, 0, contrast)
    iid_c = iid.t_test(contrast)
    p_iid = _one_sided_greater(float(np.squeeze(iid_c.effect) / np.squeeze(iid_c.sd)))
    add(cfg.BENCHMARK, "Market-model BBC alpha", "bps/day", n_full, est, se, z,
        p_iid, lags_full, f"beta = {beta:.3f}")
    est, se, z = _coef_test(fit, 1)
    add(cfg.BENCHMARK, "Market-model BBC minus off", "bps/day", n_full, est, se, z,
        _one_sided_greater(float(iid.tvalues[1])), lags_full, f"beta = {beta:.3f}")

    # (e) Weekly returns for the PDD leg (Madrid and Nasdaq are not synchronous).
    weekly = weekly_returns(returns)
    w_spread = weekly[cfg.TARGET] - weekly[cfg.COMPETITOR]
    w_bbc = _season_flag(weekly.index) == 1
    res = hac_mean_test(w_spread[w_bbc])
    add(cfg.COMPETITOR, "Weekly BBC mean spread", "bps/week", res["N"],
        res["Estimate"], res["SE_HAC"], res["z_HAC"], res["p_iid"], res["HAC_lags"],
        "Friday-to-Friday returns")

    return pd.DataFrame(rows).set_index(["Leg", "Estimand"])


# =============================================================================
# H2. VOLATILITY GAP AS A HAC TEST ON SQUARED RETURNS
# =============================================================================
def h2_hac_tests(returns: pd.DataFrame, genuine: pd.DataFrame) -> pd.DataFrame:
    """
    d_t = r_PDD^2 - r_ITX^2 on sessions where BOTH markets genuinely traded.
    Mean d > 0  <=>  PDD has the larger second moment (is more volatile).
    """
    both = genuine[cfg.TARGET] & genuine[cfg.COMPETITOR]
    r = returns.loc[both, [cfg.TARGET, cfg.COMPETITOR]]
    d = (r[cfg.COMPETITOR] ** 2 - r[cfg.TARGET] ** 2)
    bbc = _season_flag(d.index)

    def vol_ratio(frame: pd.DataFrame) -> float:
        return float(frame[cfg.COMPETITOR].std() / frame[cfg.TARGET].std())

    rows = []
    for label, mask in (
        ("Full period", np.ones(len(d), dtype=bool)),
        (cfg.BBC_LABEL, bbc == 1),
        (cfg.OFF_LABEL, bbc == 0),
    ):
        res = hac_mean_test(d[mask])
        rows.append(
            {
                "Sample": label,
                "Returns": "daily",
                "N": res["N"],
                "Vol_ratio_PDD_over_ITX": vol_ratio(r[mask]),
                "z_HAC": res["z_HAC"],
                "p_HAC_one_sided": res["p_HAC"],
                "p_iid_one_sided": res["p_iid"],
            }
        )

    # Is the volatility gap WIDER in BBC season? d_t = c + k*BBC_t.
    fit = _ols_hac(d.to_numpy(), sm.add_constant(bbc), newey_west_lags(len(d)))
    rows.append(
        {
            "Sample": "BBC minus off-season (gap widens in season?)",
            "Returns": "daily",
            "N": len(d),
            "Vol_ratio_PDD_over_ITX": vol_ratio(r[bbc == 1]) - vol_ratio(r[bbc == 0]),
            "z_HAC": float(fit.tvalues[1]),
            "p_HAC_one_sided": _one_sided_greater(float(fit.tvalues[1])),
            "p_iid_one_sided": np.nan,
        }
    )

    # Weekly returns: immune to the Madrid / Nasdaq closing-time mismatch.
    weekly = weekly_returns(returns[[cfg.TARGET, cfg.COMPETITOR]])
    wd = weekly[cfg.COMPETITOR] ** 2 - weekly[cfg.TARGET] ** 2
    res = hac_mean_test(wd)
    rows.append(
        {
            "Sample": "Full period",
            "Returns": "weekly",
            "N": res["N"],
            "Vol_ratio_PDD_over_ITX": vol_ratio(weekly),
            "z_HAC": res["z_HAC"],
            "p_HAC_one_sided": res["p_HAC"],
            "p_iid_one_sided": res["p_iid"],
        }
    )
    return pd.DataFrame(rows).set_index(["Sample", "Returns"])


# =============================================================================
# H3. VOLUME WITH THE CORPORATE CALENDAR AS CONTROLS
# =============================================================================
def itx_log_volume(volume: pd.DataFrame) -> pd.Series:
    """Log Inditex volume on the sessions BME actually traded."""
    v = volume[cfg.TARGET].dropna()
    return np.log(v[v > 0])


def corporate_event_flags(
    index: pd.Index,
    calendar: pd.DataFrame,
    dividend_window: tuple[int, int] = cfg.DIVIDEND_WINDOW,
    results_window: tuple[int, int] = cfg.RESULTS_WINDOW,
) -> pd.DataFrame:
    """
    Boolean dummies on a trading-session index. Windows are in SESSIONS of that
    index (offset 0 = the first session on or after the event date), so a
    Semana Santa closure does not stretch a window over extra calendar days.
    """
    idx = pd.DatetimeIndex(index)
    flags = pd.DataFrame(False, index=idx,
                         columns=["Dividend_window", "Results_window", "Index_expiry"])
    for event, (lo, hi), column in (
        ("ex_dividend", dividend_window, "Dividend_window"),
        ("results", results_window, "Results_window"),
    ):
        col = flags.columns.get_loc(column)
        for date in calendar.loc[calendar["Event"] == event, "Date"]:
            pos = idx.searchsorted(pd.Timestamp(date))
            if pos >= len(idx) or (idx[pos] - pd.Timestamp(date)).days > 7:
                continue  # event outside the sample
            flags.iloc[max(0, pos + lo): min(len(idx), pos + hi + 1), col] = True

    third_friday = (idx.day_of_week == 4) & (idx.day >= 15) & (idx.day <= 21)
    flags["Index_expiry"] = third_friday & idx.month.isin(cfg.EXPIRY_MONTHS)
    return flags


def _volume_design(
    log_volume: pd.Series,
    flags: pd.DataFrame,
    window_months: tuple[int, ...],
    controls: list[str],
) -> tuple[np.ndarray, list[str]]:
    idx = pd.DatetimeIndex(log_volume.index)
    years = pd.get_dummies(idx.year, prefix="Y", drop_first=True, dtype=float)
    parts = [
        pd.Series(1.0, index=idx, name="const"),
        pd.Series(_season_flag(idx, window_months), index=idx, name="Window"),
    ]
    parts += [flags[c].astype(float).rename(c) for c in controls]
    design = pd.concat(parts + [years.set_index(idx)], axis=1)
    return design.to_numpy(), list(design.columns)


def _volume_fit(log_volume, flags, window_months, controls):
    X, names = _volume_design(log_volume, flags, window_months, controls)
    fit = _ols_hac(log_volume.to_numpy(), X, cfg.HAC_LAGS_VOLUME)
    return fit, names


def _uplift(coef: float) -> float:
    """Log-point coefficient -> % uplift in the (geometric-mean) volume."""
    return 100 * (np.exp(coef) - 1.0)


H3_MODELS: dict[str, list[str]] = {
    "M0: BBC + year effects": [],
    "M1: + results days, index expiry": ["Results_window", "Index_expiry"],
    "M2: + ex-dividend window": ["Results_window", "Index_expiry", "Dividend_window"],
}


def h3_volume_models(volume: pd.DataFrame, calendar: pd.DataFrame) -> pd.DataFrame:
    """
    log V_t = a + b*BBC_t + year effects + calendar controls + e_t,  HAC errors.

    b is the Apr-Jun uplift that is NOT explained by the year's overall level
    or by the controls. Reported as a % uplift with a 95% HAC interval.
    """
    return volume_window_models(itx_log_volume(volume), calendar)


def volume_window_models(lv: pd.Series, calendar: pd.DataFrame) -> pd.DataFrame:
    """The H3 model ladder for any log-volume series and its own calendar."""
    flags = corporate_event_flags(lv.index, calendar)
    rows = []
    for name, controls in H3_MODELS.items():
        fit, names = _volume_fit(lv, flags, tuple(cfg.BBC_MONTHS), controls)
        b, se = float(fit.params[1]), float(fit.bse[1])
        row = {
            "Model": name,
            "N": int(fit.nobs),
            "BBC_uplift_%": _uplift(b),
            "CI95_low_%": _uplift(b - 1.96 * se),
            "CI95_high_%": _uplift(b + 1.96 * se),
            "z_HAC": float(fit.tvalues[1]),
            "p_HAC_one_sided": _one_sided_greater(float(fit.tvalues[1])),
        }
        for control in ("Results_window", "Index_expiry", "Dividend_window"):
            row[f"{control}_uplift_%"] = (
                _uplift(float(fit.params[names.index(control)]))
                if control in names else np.nan
            )
        rows.append(row)
    return pd.DataFrame(rows).set_index("Model")


def h3_dividend_window_sensitivity(
    volume: pd.DataFrame, calendar: pd.DataFrame
) -> pd.DataFrame:
    """M2 re-estimated with dividend windows of several half-widths."""
    lv = itx_log_volume(volume)
    rows = []
    for half in cfg.DIVIDEND_WINDOW_SENSITIVITY:
        flags = corporate_event_flags(lv.index, calendar, dividend_window=(-half, half))
        fit, _ = _volume_fit(lv, flags, tuple(cfg.BBC_MONTHS), H3_MODELS["M2: + ex-dividend window"])
        b, se = float(fit.params[1]), float(fit.bse[1])
        rows.append(
            {
                "Dividend_window_sessions": f"-{half}..+{half}",
                "Share_of_sessions_flagged_%": 100 * float(flags["Dividend_window"].mean()),
                "BBC_uplift_%": _uplift(b),
                "CI95_low_%": _uplift(b - 1.96 * se),
                "CI95_high_%": _uplift(b + 1.96 * se),
                "p_HAC_one_sided": _one_sided_greater(float(fit.tvalues[1])),
            }
        )
    return pd.DataFrame(rows).set_index("Dividend_window_sessions")


def h3_hac_bandwidth_sensitivity(
    volume: pd.DataFrame, calendar: pd.DataFrame, lags: tuple[int, ...] = (6, 10, 21, 42)
) -> pd.DataFrame:
    """
    M2 with different HAC bandwidths, plus the residual autocorrelation that
    justifies the default (it should have died out by the chosen lag).
    """
    lv = itx_log_volume(volume)
    flags = corporate_event_flags(lv.index, calendar)
    X, _ = _volume_design(lv, flags, tuple(cfg.BBC_MONTHS),
                          H3_MODELS["M2: + ex-dividend window"])
    resid = pd.Series(sm.OLS(lv.to_numpy(), X).fit().resid)
    rows = []
    for lag in lags:
        fit = _ols_hac(lv.to_numpy(), X, lag)
        rows.append(
            {
                "HAC_lags": lag,
                "Is_default": int(lag == cfg.HAC_LAGS_VOLUME),
                "Residual_autocorr_at_lag": float(resid.autocorr(lag)),
                "z_HAC": float(fit.tvalues[1]),
                "p_HAC_one_sided": _one_sided_greater(float(fit.tvalues[1])),
            }
        )
    return pd.DataFrame(rows).set_index("HAC_lags")


def h3_controlled_placebo(volume: pd.DataFrame, calendar: pd.DataFrame) -> pd.DataFrame:
    """
    The robustness module's placebo test, repeated AFTER the calendar controls:
    the controlled uplift for every rolling three-month window.
    """
    lv = itx_log_volume(volume)
    flags = corporate_event_flags(lv.index, calendar)
    rows = []
    for start in range(1, 13):
        months = tuple(((start - 1 + k) % 12) + 1 for k in range(3))
        label = f"{MONTH_NAMES[months[0] - 1]}-{MONTH_NAMES[months[-1] - 1]}"
        raw_fit, _ = _volume_fit(lv, flags, months, [])
        ctl_fit, _ = _volume_fit(lv, flags, months, H3_MODELS["M2: + ex-dividend window"])
        rows.append(
            {
                "Window": label,
                "Is_BBC_window": int(months == tuple(cfg.BBC_MONTHS)),
                "Uplift_uncontrolled_%": _uplift(float(raw_fit.params[1])),
                "Uplift_controlled_%": _uplift(float(ctl_fit.params[1])),
                "p_HAC_controlled": _one_sided_greater(float(ctl_fit.tvalues[1])),
            }
        )
    table = pd.DataFrame(rows).set_index("Window")
    for column in ("Uplift_uncontrolled_%", "Uplift_controlled_%"):
        table["Rank_" + column.replace("Uplift_", "").replace("_%", "")] = (
            table[column].rank(ascending=False, method="min").astype(int)
        )
    return table


def h3_per_year_clean(volume: pd.DataFrame, calendar: pd.DataFrame) -> pd.DataFrame:
    """
    Year by year, Apr-Jun vs the rest of the year on CLEAN sessions only
    (no dividend window, results day or index expiry). Geometric-mean uplift.
    """
    lv = itx_log_volume(volume)
    flags = corporate_event_flags(lv.index, calendar)
    clean = ~flags.any(axis=1)
    bbc = _season_flag(lv.index) == 1
    years = pd.DatetimeIndex(lv.index).year
    rows = []
    for year in sorted(set(years)):
        in_year = years == year
        inside = lv[in_year & bbc & clean.to_numpy()]
        outside = lv[in_year & ~bbc & clean.to_numpy()]
        if inside.empty or outside.empty:
            continue
        rows.append(
            {
                "Year": int(year),
                "Clean_BBC_sessions": len(inside),
                "Clean_off_sessions": len(outside),
                "BBC_uplift_clean_%": _uplift(float(inside.mean() - outside.mean())),
            }
        )
    return pd.DataFrame(rows).set_index("Year")


# =============================================================================
# SEASON-LEVEL POWER
# =============================================================================
def season_level_power(per_season: pd.DataFrame) -> pd.DataFrame:
    """
    Treat each BBC season as ONE observation (its compounded excess return)
    and ask what four seasons can and cannot show.

    MDE_%: the smallest true mean seasonal excess a one-sided t-test on these
    seasons would detect with cfg.TARGET_POWER, given their observed spread.
    Seasons_needed: how many seasons the OBSERVED mean would need to reach
    that power (None when the observed mean has the wrong sign).
    """
    power = TTestPower()
    rows = []
    for column, label in (
        ("ITX_minus_IBEX_%", f"{cfg.TARGET} vs {cfg.BENCHMARK}"),
        ("ITX_minus_PDD_%", f"{cfg.TARGET} vs {cfg.COMPETITOR}"),
    ):
        x = per_season[column].dropna().to_numpy()
        n, mean, sd = len(x), float(x.mean()), float(x.std(ddof=1))
        t_stat, p = stats.ttest_1samp(x, 0.0, alternative="greater")
        d_min = power.solve_power(effect_size=None, nobs=n, alpha=cfg.SIGNIFICANCE_LEVEL,
                                  power=cfg.TARGET_POWER, alternative="larger")
        if mean > 0:
            needed = power.solve_power(effect_size=mean / sd, nobs=None,
                                       alpha=cfg.SIGNIFICANCE_LEVEL,
                                       power=cfg.TARGET_POWER, alternative="larger")
            needed = int(np.ceil(needed))
        else:
            needed = None
        rows.append(
            {
                "Leg": label,
                "Seasons": n,
                "Mean_season_excess_%": mean,
                "SD_across_seasons_%": sd,
                "t_seasons": float(t_stat),
                "p_seasons_one_sided": float(p),
                "MDE_%": float(d_min * sd),
                "Seasons_needed_for_observed_mean": needed,
            }
        )
    return pd.DataFrame(rows).set_index("Leg")


# =============================================================================
# MULTIPLE TESTING AND THE V2 SCORECARD
# =============================================================================
def confirmatory_family(
    h1_hac: pd.DataFrame, h2_hac: pd.DataFrame, h3_models: pd.DataFrame
) -> pd.DataFrame:
    """
    One confirmatory test per hypothesis leg, as each was stated in v1, with
    Holm-adjusted p-values across the family.
    """
    tests = [
        ("H1a", "Inditex beats IBEX in BBC season (mean spread, HAC)",
         h1_hac.loc[(f"{cfg.TARGET} vs {cfg.BENCHMARK}", "BBC mean spread")]),
        ("H1b", "Inditex beats PDD in BBC season (mean spread, HAC)",
         h1_hac.loc[(f"{cfg.TARGET} vs {cfg.COMPETITOR}", "BBC mean spread")]),
        ("H2", "PDD more volatile than Inditex (squared returns, HAC)",
         h2_hac.loc[("Full period", "daily")]),
        ("H3", "Apr-Jun volume uplift net of corporate calendar (HAC)",
         h3_models.loc["M2: + ex-dividend window"]),
    ]
    p_raw = [float(row["p_HAC_one_sided"]) for _, _, row in tests]
    reject, p_holm, _, _ = multipletests(p_raw, alpha=cfg.SIGNIFICANCE_LEVEL, method="holm")
    return pd.DataFrame(
        {
            "Test": [t[1] for t in tests],
            "p_HAC_one_sided": p_raw,
            "p_Holm": p_holm,
            "Significant_after_Holm": reject,
        },
        index=pd.Index([t[0] for t in tests], name="ID"),
    )


def verdicts_v2(
    verdicts_v1: pd.DataFrame,
    family: pd.DataFrame,
    h1_hac: pd.DataFrame,
    h2_hac: pd.DataFrame,
    h3_models: pd.DataFrame,
    power: pd.DataFrame,
) -> pd.DataFrame:
    """v1 verdict next to the v2 verdict and the evidence that moved it."""
    def label(direction_ok: bool, significant: bool) -> str:
        if direction_ok and significant:
            return "SUPPORTED (direction + significant after HAC and Holm)"
        if direction_ok:
            return "NOT ESTABLISHED (right direction, not significant after HAC and Holm)"
        return "NOT SUPPORTED (data points the other way)"

    ibex = h1_hac.loc[(f"{cfg.TARGET} vs {cfg.BENCHMARK}", "BBC mean spread")]
    pdd = h1_hac.loc[(f"{cfg.TARGET} vs {cfg.COMPETITOR}", "BBC mean spread")]
    seasonal = h1_hac.loc[(f"{cfg.TARGET} vs {cfg.BENCHMARK}", "BBC minus off-season")]
    mm = h1_hac.loc[(f"{cfg.TARGET} vs {cfg.BENCHMARK}", "Market-model BBC alpha")]
    h2 = h2_hac.loc[("Full period", "daily")]
    h3_raw = h3_models.loc["M0: BBC + year effects"]
    h3 = h3_models.loc["M2: + ex-dividend window"]
    pw_ibex = power.loc[f"{cfg.TARGET} vs {cfg.BENCHMARK}"]

    h1_dir = ibex["Estimate_bps"] > 0 and pdd["Estimate_bps"] > 0
    h1_sig = bool(family.loc["H1a", "Significant_after_Holm"]
                  and family.loc["H1b", "Significant_after_Holm"])

    rows = [
        {
            "Hypothesis": "H1 - Seasonal alpha vs IBEX and PDD",
            "v1 verdict": verdicts_v1.iloc[0]["Verdict"],
            "v2 key evidence": (
                f"vs IBEX {ibex['Estimate_bps']:+.1f} bps/day, Holm p="
                f"{family.loc['H1a', 'p_Holm']:.3f}; market-model alpha "
                f"{mm['Estimate_bps']:+.1f} bps/day ({mm['Note']}); BBC minus "
                f"off-season {seasonal['Estimate_bps']:+.1f} bps/day "
                f"(p={seasonal['p_HAC_one_sided']:.3f}); vs PDD "
                f"{pdd['Estimate_bps']:+.1f} bps/day, Holm p="
                f"{family.loc['H1b', 'p_Holm']:.3f}; 4 seasons detect only "
                f"> {pw_ibex['MDE_%']:.1f}% per season vs IBEX"
            ),
            "v2 verdict": label(bool(h1_dir), h1_sig),
        },
        {
            "Hypothesis": "H2 - Lower volatility than PDD",
            "v1 verdict": verdicts_v1.iloc[1]["Verdict"],
            "v2 key evidence": (
                f"vol ratio {h2['Vol_ratio_PDD_over_ITX']:.2f}x, squared-return "
                f"HAC z={h2['z_HAC']:.1f}, Holm p={family.loc['H2', 'p_Holm']:.1e}"
            ),
            "v2 verdict": label(
                bool(h2["Vol_ratio_PDD_over_ITX"] > 1),
                bool(family.loc["H2", "Significant_after_Holm"]),
            ),
        },
        {
            "Hypothesis": "H3 - Apr-Jun volume buildup for Inditex",
            "v1 verdict": verdicts_v1.iloc[2]["Verdict"],
            "v2 key evidence": (
                f"uplift {h3_raw['BBC_uplift_%']:+.1f}% with year effects only, "
                f"{h3['BBC_uplift_%']:+.1f}% "
                f"[{h3['CI95_low_%']:+.1f}%, {h3['CI95_high_%']:+.1f}%] net of "
                f"ex-dividend, results and expiry windows; Holm p="
                f"{family.loc['H3', 'p_Holm']:.3f}"
            ),
            "v2 verdict": label(
                bool(h3["BBC_uplift_%"] > 0),
                bool(family.loc["H3", "Significant_after_Holm"]),
            ),
        },
    ]
    return pd.DataFrame(rows).set_index("Hypothesis")
