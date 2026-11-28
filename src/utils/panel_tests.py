"""
panel_tests.py
==============
The three studies of PREREGISTRATION_PANEL.md. Every specification here is the
registered one; nothing is tuned.

    Study A  Is Apr-Jun a sector effect or an Inditex effect?
             Calendar-time portfolios and a four-factor model, HAC errors.
    Study B  Is Inditex less exposed to global supply-chain pressure?
             Monthly regression on the change in the NY Fed GSCPI.
    Study C  Is the Zara-Temu volatility gap about the business model or the
             region? Idiosyncratic-volatility ratios with block-bootstrap CIs.

Functions take plain DataFrames (returns, factors, prices), so the whole
machinery is tested on simulated data in which the true effects are known.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats
from statsmodels.stats.multitest import multipletests

from . import config as cfg, factors as ff, inference, panel as pn

FACTORS = ["Mkt-RF", "SMB", "HML", "WML"]
MONTH_NAMES = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
               "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


# =============================================================================
# HELPERS
# =============================================================================
def _flag(index: pd.Index, months: tuple[int, ...]) -> np.ndarray:
    return np.asarray(pd.DatetimeIndex(index).month.isin(months), dtype=float)


def _slice(frame, start: str | None, end: str | None):
    return frame.loc[start:end] if (start or end) else frame


def _regress(y: pd.Series, X: pd.DataFrame, lags: int | None = None):
    """OLS with Newey-West errors on the rows where y and every regressor exist."""
    data = pd.concat([y.rename("__y"), X], axis=1, join="inner").dropna()
    if len(data) < 30:
        raise ValueError(f"Only {len(data)} usable observations; the sample or era is too short")
    n_lags = inference.newey_west_lags(len(data)) if lags is None else lags
    design = sm.add_constant(data.drop(columns="__y"), has_constant="add")
    fit = sm.OLS(data["__y"].to_numpy(), design.to_numpy()).fit(
        cov_type="HAC", cov_kwds={"maxlags": n_lags}
    )
    return fit, ["const", *data.columns.drop("__y")], n_lags


def _coefficient(fit, names: list[str], key: str, scale: float = 1e4) -> dict:
    i = names.index(key)
    est, se, z = float(fit.params[i]), float(fit.bse[i]), float(fit.tvalues[i])
    return {
        "Estimate": scale * est,
        "SE_HAC": scale * se,
        "z_HAC": z,
        "p_one_sided": float(stats.norm.sf(z)),
        "N": int(fit.nobs),
        "MDE": cfg.MDE_MULTIPLIER * scale * se,
    }


def peer_portfolio(returns: pd.DataFrame, peers: list[str],
                   min_n: int = cfg.PANEL_MIN_PEERS) -> pd.Series:
    """Equal-weighted mean of the peers, only on days with at least `min_n` valid."""
    sub = returns[peers]
    return sub.mean(axis=1).where(sub.notna().sum(axis=1) >= min_n)


def _window_months(start: int) -> tuple[int, ...]:
    return tuple(((start - 1 + k) % 12) + 1 for k in range(3))


# =============================================================================
# STUDY A  -  SECTOR SEASONALITY OR INDITEX?
# =============================================================================
def study_a(returns: pd.DataFrame, factors: pd.DataFrame, target: str,
            peers: list[str], start: str | None = None, end: str | None = None,
            months: tuple[int, ...] = tuple(cfg.BBC_MONTHS)) -> pd.DataFrame:
    """
    A1: (peer portfolio - RF) on the Apr-Jun dummy and four factors.
    A2: (target - peer portfolio) on the same. One-sided, HAC.
    """
    r, f = _slice(returns, start, end), _slice(factors, start, end)
    portfolio = peer_portfolio(r, peers)
    diff = r[target] - portfolio
    X = f[FACTORS].copy()
    X["AJ"] = _flag(X.index, months)
    rows = []
    for test_id, label, y in (
        ("A1", "European fashion peers: Apr-Jun premium", portfolio - f["RF"]),
        ("A2", f"{target} minus peers: Apr-Jun premium", diff),
    ):
        fit, names, lags = _regress(y, X)
        rows.append({"ID": test_id, "Test": label, "HAC_lags": lags,
                     **_coefficient(fit, names, "AJ")})
    return pd.DataFrame(rows).set_index("ID")


def study_a_firms(returns: pd.DataFrame, factors: pd.DataFrame, tickers: list[str],
                  start: str | None = None, end: str | None = None) -> pd.DataFrame:
    """The Apr-Jun premium of each firm separately (descriptive, not in the family)."""
    r, f = _slice(returns, start, end), _slice(factors, start, end)
    X = f[FACTORS].copy()
    X["AJ"] = _flag(X.index, tuple(cfg.BBC_MONTHS))
    rows = []
    for ticker in tickers:
        if ticker not in r:
            continue
        fit, names, _ = _regress(r[ticker] - f["RF"], X)
        rows.append({"Ticker": ticker, **_coefficient(fit, names, "AJ")})
    return pd.DataFrame(rows).set_index("Ticker")


def study_a_windows(returns: pd.DataFrame, factors: pd.DataFrame, target: str,
                    peers: list[str], start: str | None = None,
                    end: str | None = None) -> pd.DataFrame:
    """The same two regressions for all 12 rolling three-month windows, with ranks."""
    r, f = _slice(returns, start, end), _slice(factors, start, end)
    portfolio = peer_portfolio(r, peers)
    ys = {"Peers": portfolio - f["RF"], "Target_minus_peers": r[target] - portfolio}
    rows = []
    for start_month in range(1, 13):
        months = _window_months(start_month)
        X = f[FACTORS].copy()
        X["W"] = _flag(X.index, months)
        row = {"Window": f"{MONTH_NAMES[months[0] - 1]}-{MONTH_NAMES[months[-1] - 1]}",
               "Is_Apr_Jun": int(months == tuple(cfg.BBC_MONTHS))}
        for name, y in ys.items():
            fit, names, _ = _regress(y, X)
            row[f"{name}_bps"] = _coefficient(fit, names, "W")["Estimate"]
        rows.append(row)
    table = pd.DataFrame(rows).set_index("Window")
    for col in ("Peers_bps", "Target_minus_peers_bps"):
        table["Rank_" + col.replace("_bps", "")] = (
            table[col].rank(ascending=False, method="min").astype(int)
        )
    return table


# =============================================================================
# STUDY B  -  EXPOSURE TO GLOBAL SUPPLY-CHAIN PRESSURE
# =============================================================================
def monthly_returns(prices: pd.DataFrame,
                    min_obs: int = cfg.PANEL_MIN_MONTH_OBS) -> pd.DataFrame:
    """
    Month-end to month-end simple returns, indexed by calendar month (Period 'M').
    A month is valid for a ticker if it, and the previous month, each have at
    least `min_obs` price observations.
    """
    last = prices.resample("ME").last()
    count = prices.resample("ME").count()
    ret = last.pct_change(fill_method=None)
    valid = (count >= min_obs) & (count.shift(1) >= min_obs)
    ret = ret.where(valid)
    ret.index = ret.index.to_period("M")
    return ret


def monthly_factors(factors: pd.DataFrame) -> pd.DataFrame:
    """Daily factors compounded to calendar months (decimals)."""
    monthly = (1.0 + factors[[*FACTORS, "RF"]]).resample("ME").prod() - 1.0
    monthly.index = monthly.index.to_period("M")
    return monthly


def study_b(prices: pd.DataFrame, factors: pd.DataFrame, gscpi: pd.Series,
            target: str, peers: list[str], start: str | None = None,
            end: str | None = None) -> pd.Series | pd.DataFrame:
    """
    B1: (target - peer mean) monthly return on the change in GSCPI and four
    monthly factors. Positive = the target is hurt less by rising pressure.
    """
    mret = monthly_returns(prices[[target, *peers]])
    fm = monthly_factors(factors)
    if start or end:
        lo = pd.Period(start[:7], "M") if start else None
        hi = pd.Period(end[:7], "M") if end else None
        mret = mret.loc[lo:hi]
    peer_mean = mret[peers].mean(axis=1).where(
        mret[peers].notna().sum(axis=1) >= cfg.PANEL_MIN_PEERS)
    X = fm[FACTORS].copy()
    X["dGSCPI"] = gscpi.diff()
    fit, names, lags = _regress(mret[target] - peer_mean, X, lags=3)
    return pd.DataFrame([{"ID": "B1", "Test": f"{target} minus peers: exposure to dGSCPI",
                          "HAC_lags": lags, **_coefficient(fit, names, "dGSCPI")}]
                        ).set_index("ID")


def study_b_firms(prices: pd.DataFrame, factors: pd.DataFrame, gscpi: pd.Series,
                  tickers: list[str], target: str, start: str | None = None,
                  end: str | None = None) -> pd.DataFrame:
    """Each firm's own exposure to dGSCPI, and the target's rank among them."""
    mret = monthly_returns(prices[tickers])
    fm = monthly_factors(factors)
    if start or end:
        lo = pd.Period(start[:7], "M") if start else None
        hi = pd.Period(end[:7], "M") if end else None
        mret = mret.loc[lo:hi]
    X = fm[FACTORS].copy()
    X["dGSCPI"] = gscpi.diff()
    rows = []
    for ticker in tickers:
        fit, names, _ = _regress(mret[ticker] - fm["RF"], X, lags=3)
        rows.append({"Ticker": ticker, **_coefficient(fit, names, "dGSCPI")})
    table = pd.DataFrame(rows).set_index("Ticker")
    table["Rank_of_Estimate"] = table["Estimate"].rank(ascending=False, method="min").astype(int)
    table.attrs["target_rank_p"] = float(table.loc[target, "Rank_of_Estimate"]) / len(table)
    return table


def study_b_robustness(prices: pd.DataFrame, factors: pd.DataFrame, gscpi: pd.Series,
                       target: str, peers: list[str],
                       sourcing_subset: list[str]) -> pd.DataFrame:
    """B1 re-run leaving each peer out, and on the sourcing-based subset."""
    rows = [{"Variant": "All peers", **study_b(prices, factors, gscpi, target, peers).iloc[0]}]
    for dropped in peers:
        rest = [p for p in peers if p != dropped]
        rows.append({"Variant": f"Without {dropped}",
                     **study_b(prices, factors, gscpi, target, rest).iloc[0]})
    rows.append({"Variant": "Sourcing subset (" + ", ".join(sourcing_subset) + ")",
                 **study_b(prices, factors, gscpi, target, sourcing_subset).iloc[0]})
    return pd.DataFrame(rows).set_index("Variant")[
        ["Estimate", "SE_HAC", "z_HAC", "p_one_sided", "N"]]


# =============================================================================
# STUDY C  -  BUSINESS MODEL OR REGION?
# =============================================================================
def idiosyncratic_residuals(returns: pd.DataFrame, factors: pd.DataFrame) -> pd.DataFrame:
    """Residuals of the four-factor model for each column, on the COMMON sample."""
    common = returns.dropna()
    f = factors.reindex(common.index).dropna()
    common = common.loc[f.index]
    X = sm.add_constant(f[FACTORS])
    resid = {}
    for column in common.columns:
        excess = common[column] - f["RF"]
        resid[column] = sm.OLS(excess.to_numpy(), X.to_numpy()).fit().resid
    return pd.DataFrame(resid, index=common.index)


def _annual_vol(matrix: np.ndarray) -> np.ndarray:
    return matrix.std(axis=-2, ddof=len(FACTORS) + 1) * np.sqrt(cfg.TRADING_DAYS_PER_YEAR)


def _block_ratio_draws(resid: np.ndarray, target_idx: int, group_idx: list[int],
                       block: int, reps: int, rng: np.random.Generator,
                       chunk: int = 200) -> np.ndarray:
    """Circular block bootstrap of whole dates; ratio of target vol to the group mean."""
    n = len(resid)
    n_blocks = int(np.ceil(n / block))
    offsets = np.arange(block)
    out = []
    for lo in range(0, reps, chunk):
        size = min(chunk, reps - lo)
        starts = rng.integers(0, n, size=(size, n_blocks))
        idx = ((starts[:, :, None] + offsets[None, None, :]) % n).reshape(size, -1)[:, :n]
        vol = _annual_vol(resid[idx])                  # (size, k)
        out.append(vol[:, target_idx] / vol[:, group_idx].mean(axis=1))
    return np.concatenate(out)


def _decision(low: float, high: float, test: str) -> str:
    if test == "C1":
        band_lo, band_hi = cfg.C1_EQUIVALENCE_BAND
        if low >= band_lo and high <= band_hi:
            return "Region explains the gap"
        if low > band_hi:
            return "Temu's owner is specifically more volatile"
        return "Inconclusive"
    if high < 1.0:
        return "Calmer than its peer group"
    if low > 1.0:
        return "More volatile than its peer group"
    return "No difference from its peer group"


def study_c(returns_eu: pd.DataFrame, factors_eu: pd.DataFrame,
            returns_na: pd.DataFrame, factors_na: pd.DataFrame,
            seed: int = cfg.RANDOM_SEED, reps: int = cfg.C_BOOT_REPS,
            start: str | None = None, end: str | None = None
            ) -> tuple[pd.DataFrame, pd.DataFrame]:
    """C1 (Temu's owner vs Chinese e-commerce ADRs) and C2 (Inditex vs European peers)."""
    rng = np.random.default_rng(seed)
    alpha = (1 - cfg.C_CI_LEVEL) / 2
    rows, vols = [], []
    specs = (
        ("C1", f"{cfg.PANEL_PDD} / mean({', '.join(cfg.PANEL_CHINA_ADRS)})",
         _slice(returns_na, start, end)[[cfg.PANEL_PDD, *cfg.PANEL_CHINA_ADRS]],
         _slice(factors_na, start, end), cfg.PANEL_PDD, list(cfg.PANEL_CHINA_ADRS)),
        ("C2", f"{cfg.PANEL_TARGET} / mean(European peers)",
         _slice(returns_eu, start, end)[[cfg.PANEL_TARGET, *cfg.PANEL_PEERS]],
         _slice(factors_eu, start, end), cfg.PANEL_TARGET, list(cfg.PANEL_PEERS)),
    )
    for test_id, label, ret, fac, target, group in specs:
        resid = idiosyncratic_residuals(ret, fac)
        columns = list(resid.columns)
        matrix = resid.to_numpy()
        iv = _annual_vol(matrix)
        t_idx, g_idx = columns.index(target), [columns.index(g) for g in group]
        ratio = float(iv[t_idx] / iv[g_idx].mean())
        draws = _block_ratio_draws(matrix, t_idx, g_idx, cfg.C_BLOCK_DAYS, reps, rng)
        low, high = np.percentile(draws, [100 * alpha, 100 * (1 - alpha)])
        rows.append({"ID": test_id, "Ratio": label, "N_days": len(resid),
                     "From": resid.index.min().date(), "To": resid.index.max().date(),
                     "Value": ratio, "CI_low": float(low), "CI_high": float(high),
                     "Decision": _decision(float(low), float(high), test_id)})
        for column, value in zip(columns, iv):
            vols.append({"Test": test_id, "Ticker": column, "Idio_vol_%": 100 * float(value)})
    return pd.DataFrame(rows).set_index("ID"), pd.DataFrame(vols).set_index(["Test", "Ticker"])


def volatility_decomposition(returns_eu: pd.DataFrame, factors_eu: pd.DataFrame,
                             returns_na: pd.DataFrame, factors_na: pd.DataFrame) -> pd.DataFrame:
    """
    EXPLORATORY, added after the data were seen (see PREREGISTRATION_PANEL.md,
    section 14). Splits the log gap between Temu's owner and Inditex into three
    parts, on the dates common to ALL ten firms:

        PDD-specific   ln( iv(PDD)  / mean iv(Chinese e-commerce ADRs) )
        Region/sector  ln( mean iv(Chinese ADRs) / mean iv(European peers) )
        Inditex-specific  ln( mean iv(European peers) / iv(Inditex) )

    The three sum to ln( iv(PDD) / iv(Inditex) ). It is descriptive: no standard
    errors, and a single common sample, unlike C1 and C2 which each use their own.
    """
    dates = returns_eu.dropna().index.intersection(returns_na.dropna().index)
    iv = {}
    for ret, fac in ((returns_eu.loc[dates], factors_eu), (returns_na.loc[dates], factors_na)):
        resid = idiosyncratic_residuals(ret, fac)
        iv.update(dict(zip(resid.columns, _annual_vol(resid.to_numpy()), strict=True)))
    iv = pd.Series(iv)
    adrs = iv[list(cfg.PANEL_CHINA_ADRS)].mean()
    peers = iv[list(cfg.PANEL_PEERS)].mean()
    parts = {
        "PDD-specific (vs Chinese e-commerce ADRs)": np.log(iv[cfg.PANEL_PDD] / adrs),
        "Region / sector (Chinese ADRs vs European peers)": np.log(adrs / peers),
        "Inditex-specific (vs European peers)": np.log(peers / iv[cfg.PANEL_TARGET]),
    }
    total = float(np.log(iv[cfg.PANEL_PDD] / iv[cfg.PANEL_TARGET]))
    table = pd.DataFrame(
        {"Log_gap": list(parts.values()), "Ratio": [float(np.exp(v)) for v in parts.values()],
         "Share_of_total_%": [100 * float(v) / total for v in parts.values()]},
        index=pd.Index(list(parts), name="Component"),
    )
    table.loc["Total: Temu's owner vs Inditex"] = [total, float(np.exp(total)), 100.0]
    table.attrs["n_days"] = len(dates)
    table.attrs["iv"] = iv
    return table


# =============================================================================
# FAMILY, ERAS AND VERDICTS
# =============================================================================
def holm_family(rows: dict[str, pd.Series]) -> pd.DataFrame:
    """Holm correction over the confirmatory family {A1, A2, B1}, at 5%."""
    ids = list(rows)
    p = [float(rows[i]["p_one_sided"]) for i in ids]
    reject, p_holm, _, _ = multipletests(p, alpha=cfg.SIGNIFICANCE_LEVEL, method="holm")
    return pd.DataFrame(
        {
            "Test": [rows[i]["Test"] for i in ids],
            "Estimate": [float(rows[i]["Estimate"]) for i in ids],
            "p_one_sided": p,
            "p_Holm": p_holm,
            "Significant_after_Holm": reject,
            "MDE": [float(rows[i]["MDE"]) for i in ids],
        },
        index=pd.Index(ids, name="ID"),
    )


def confirm(family: pd.DataFrame, era1: dict[str, float], era2: dict[str, float]) -> pd.DataFrame:
    """Confirmed only if significant after Holm AND the estimate has the same sign in both eras."""
    out = family.copy()
    out["Era1_estimate"] = [era1[i] for i in out.index]
    out["Era2_estimate"] = [era2[i] for i in out.index]
    same_sign = np.sign(out["Era1_estimate"]) == np.sign(out["Era2_estimate"])
    positive = out["Estimate"] > 0
    out["Verdict"] = np.where(
        out["Significant_after_Holm"] & positive & same_sign, "CONFIRMED",
        np.where(positive, "NOT CONFIRMED (right direction)", "NOT CONFIRMED (wrong direction)"))
    return out


def eras() -> tuple[tuple[str | None, str | None], tuple[str | None, str | None]]:
    """(Era 1, Era 2) as (start, end) pairs."""
    cut = pd.Timestamp(cfg.ERA_SPLIT)
    return ((cfg.PANEL_START, str((cut - pd.Timedelta(days=1)).date())),
            (cfg.ERA_SPLIT, cfg.PANEL_END))


# =============================================================================
# DRIVER
# =============================================================================
def _write(frame: pd.DataFrame, tables_dir, name: str, title: str) -> None:
    (tables_dir / name).write_text(
        f"# {title}\n\n{frame.to_markdown(floatfmt=',.4f')}\n", encoding="utf-8")


def run_panel(panel_dir=None, tables_dir=None, reps: int = cfg.C_BOOT_REPS,
              download: bool = False) -> dict[str, pd.DataFrame]:
    """
    Run every registered test on the frozen panel files, on the full sample and on
    both eras, and write the panel_*.md tables. `download=True` fetches the data first.
    """
    panel_dir = panel_dir or pn.PANEL_DIR
    tables_dir = tables_dir or cfg.TABLES_DIR
    if download:
        pn.download_panel(panel_dir)
        ff.download_factors(panel_dir)
        ff.download_gscpi(panel_dir)
    prices = pn.load_prices(panel_dir)
    fac = {region: ff.load_factors(region, panel_dir) for region in ("Europe", "North_America")}
    rets = pn.region_returns(prices, fac)
    eu, na, f_eu, f_na = rets["Europe"], rets["North_America"], fac["Europe"], fac["North_America"]
    gscpi = ff.load_gscpi(panel_dir)
    target, peers = cfg.PANEL_TARGET, list(cfg.PANEL_PEERS)
    eu_prices = prices[[target, *peers]]
    (s1, e1), (s2, e2) = eras()
    full = (cfg.PANEL_START, cfg.PANEL_END)

    def a_and_b(start, end):
        a = study_a(eu, f_eu, target, peers, start, end)
        b = study_b(eu_prices, f_eu, gscpi, target, peers, start, end)
        return a, b

    a_full, b_full = a_and_b(*full)
    a_1, b_1 = a_and_b(s1, e1)
    a_2, b_2 = a_and_b(s2, e2)
    family = holm_family({"A1": a_full.loc["A1"], "A2": a_full.loc["A2"], "B1": b_full.loc["B1"]})
    est = lambda a, b: {"A1": a.loc["A1", "Estimate"], "A2": a.loc["A2", "Estimate"],  # noqa: E731
                        "B1": b.loc["B1", "Estimate"]}
    verdicts = confirm(family, est(a_1, b_1), est(a_2, b_2))

    by_era = pd.concat(
        {"Full sample": pd.concat([a_full, b_full]), "Era 1 (to 2020)": pd.concat([a_1, b_1]),
         "Era 2 (2021 on)": pd.concat([a_2, b_2])}, names=["Sample"])
    c, c_vols = study_c(eu, f_eu, na, f_na, reps=reps)
    firms_a = study_a_firms(eu, f_eu, [target, *peers], *full)
    firms_b = study_b_firms(eu_prices, f_eu, gscpi, [target, *peers], target, *full)
    results = {
        "coverage": pn.coverage(prices), "verdicts": verdicts, "by_era": by_era,
        "a_firms": firms_a, "a_windows": study_a_windows(eu, f_eu, target, peers, *full),
        "b_firms": firms_b,
        "b_robustness": study_b_robustness(eu_prices, f_eu, gscpi, target, peers,
                                           list(cfg.PANEL_PEERS_SOURCING)),
        "c": c, "c_vols": c_vols,
    }
    results["b_rank_p"] = pd.DataFrame({"Target_rank_p": [firms_b.attrs["target_rank_p"]]})
    results["c_decomposition"] = volatility_decomposition(eu, f_eu, na, f_na)

    tables_dir.mkdir(parents=True, exist_ok=True)
    for key, title in (
        ("coverage", "Panel - data coverage"),
        ("verdicts", "Panel - confirmatory family, Holm-adjusted, with era check"),
        ("by_era", "Panel - A1, A2, B1 on the full sample and each era"),
        ("a_firms", "Panel - Apr-Jun premium of each firm (descriptive)"),
        ("a_windows", "Panel - all 12 three-month windows, peers and Inditex minus peers"),
        ("b_firms", "Panel - each firm's exposure to the change in the GSCPI"),
        ("b_robustness", "Panel - B1 leaving each peer out, and on the sourcing subset"),
        ("c", "Panel - volatility ratios and decisions (C1, C2)"),
        ("c_vols", "Panel - idiosyncratic volatility by firm, common samples"),
        ("c_decomposition", "Panel - EXPLORATORY: where the Zara-Temu volatility gap comes from"),
    ):
        _write(results[key], tables_dir, f"panel_{key}.md", title)
    return results

