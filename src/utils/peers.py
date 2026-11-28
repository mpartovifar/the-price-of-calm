"""
peers.py
========
STEP C-quater of the pipeline: a same-model peer as a control group.

THE QUESTION:
    The BBC season is a Spanish social calendar. If Inditex's Apr-Jun pattern
    is really about Spanish weddings and communions, a fast-fashion company
    with the SAME business model and the SAME spring/summer collection cycle,
    but no Spanish season, should NOT show it. H&M is that company: Swedish,
    listed in Stockholm, benchmarked against the OMX Stockholm 30.

THE DESIGN:
    1. H&M's own Apr-Jun excess over the OMXS30, tested exactly like H1
       (HAC errors), and ranked among the 12 rolling three-month windows.
    2. A difference-in-differences spread
           DiD_t = (r_ITX - r_IBEX) - (r_HM - r_OMX)
       on days both Madrid and Stockholm traded (the two markets close at
       the same time, so the returns are synchronous). Its Apr-Jun mean is
       the part of Zara's seasonal excess that is NOT shared with its peer.
    3. H&M volume through the same H3 model ladder with H&M's OWN corporate
       calendar. H&M goes ex-dividend in early May and early November: if its
       volume shows the same ex-dividend spike, the H3 confounder is a general
       mechanism, not an Inditex quirk.
"""

from __future__ import annotations

import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
import yfinance as yf

from . import config as cfg, inference
from .ingestion import load_corporate_calendar

RAW_PEER_CSV: Path = cfg.RAW_DIR / "peer_hm_raw.csv"
RAW_PEER_CALENDAR_CSV: Path = cfg.RAW_DIR / "hm_corporate_calendar.csv"
PEER_TICKERS = [cfg.PEER, cfg.PEER_BENCHMARK]


# =============================================================================
# DATA
# =============================================================================
def download_peer_raw() -> pd.DataFrame:
    """Adjusted close and volume for H&M and the OMXS30, same window as v1."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", FutureWarning)
        raw = yf.download(
            tickers=PEER_TICKERS, start=cfg.START_DATE, end=cfg.END_DATE,
            interval="1d", auto_adjust=False, actions=False,
            group_by="column", progress=False, threads=False,
        )
    if raw is None or raw.empty:
        raise RuntimeError("yfinance returned no peer data")
    tidy = (
        raw[["Adj Close", "Volume"]]
        .stack(level=1, future_stack=True)
        .rename_axis(["Date", "Ticker"])
        .reset_index()
        .rename(columns={"Adj Close": "Adj_Close"})
        .sort_values(["Ticker", "Date"])
    )
    tidy.to_csv(RAW_PEER_CSV, index=False, date_format="%Y-%m-%d")
    print(f"  Peer payload cached -> {RAW_PEER_CSV.name} ({len(tidy)} rows)")
    return tidy


def load_peer(refresh: bool = False) -> tuple[pd.DataFrame, pd.Series, pd.DataFrame]:
    """
    (returns, peer_volume, peer_calendar) on Stockholm sessions where both the
    stock and the index printed a price. Returns are NOT forward-filled: this
    is a single-exchange panel, so there is no cross-market calendar to fix.
    """
    if refresh:
        try:
            download_peer_raw()
        except Exception as error:  # noqa: BLE001 - any Yahoo failure -> cache
            print(f"  [WARN] peer download failed ({error}); using the cache.")
    tidy = pd.read_csv(RAW_PEER_CSV, parse_dates=["Date"])
    prices = tidy.pivot(index="Date", columns="Ticker", values="Adj_Close")[PEER_TICKERS]
    prices = prices.dropna()
    returns = prices.pct_change().dropna()
    volume = tidy.pivot(index="Date", columns="Ticker", values="Volume")[cfg.PEER]
    calendar = load_corporate_calendar(refresh, cfg.PEER, RAW_PEER_CALENDAR_CSV)
    return returns, volume, calendar


# =============================================================================
# 1 + 2. RETURNS: H&M'S OWN SEASON, AND THE SPAIN-SPECIFIC DiD
# =============================================================================
def did_spread(returns: pd.DataFrame, genuine: pd.DataFrame,
               peer_returns: pd.DataFrame) -> pd.Series:
    """(r_ITX - r_IBEX) - (r_HM - r_OMX) on days both exchanges really traded."""
    madrid_open = genuine[cfg.TARGET] & genuine[cfg.BENCHMARK]
    itx = (returns[cfg.TARGET] - returns[cfg.BENCHMARK])[madrid_open]
    hm = peer_returns[cfg.PEER] - peer_returns[cfg.PEER_BENCHMARK]
    both = itx.index.intersection(hm.index)
    return (itx.loc[both] - hm.loc[both]).rename("DiD")


def peer_hac_tests(returns: pd.DataFrame, genuine: pd.DataFrame,
                   peer_returns: pd.DataFrame) -> pd.DataFrame:
    hm = peer_returns[cfg.PEER] - peer_returns[cfg.PEER_BENCHMARK]
    did = did_spread(returns, genuine, peer_returns)
    rows = []
    for label, spread in (
        (f"{cfg.PEER} vs {cfg.PEER_BENCHMARK}", hm),
        ("Spain-specific DiD: (ITX-IBEX) - (HM-OMX)", did),
    ):
        bbc = inference._season_flag(spread.index)
        res = inference.hac_mean_test(spread[bbc == 1])
        rows.append(
            {"Spread": label, "Estimand": "BBC mean", "N": res["N"],
             "Estimate_bps": 1e4 * res["Estimate"], "z_HAC": res["z_HAC"],
             "p_HAC_one_sided": res["p_HAC"]}
        )
        fit = inference._ols_hac(spread.to_numpy(), sm.add_constant(bbc),
                                 inference.newey_west_lags(len(spread)))
        rows.append(
            {"Spread": label, "Estimand": "BBC minus off-season", "N": len(spread),
             "Estimate_bps": 1e4 * float(fit.params[1]),
             "z_HAC": float(fit.tvalues[1]),
             "p_HAC_one_sided": inference._one_sided_greater(float(fit.tvalues[1]))}
        )
    return pd.DataFrame(rows).set_index(["Spread", "Estimand"])


def peer_placebo(returns: pd.DataFrame, peer_returns: pd.DataFrame) -> pd.DataFrame:
    """Mean daily excess for every rolling three-month window, Zara next to H&M."""
    itx = returns[cfg.TARGET] - returns[cfg.BENCHMARK]
    hm = peer_returns[cfg.PEER] - peer_returns[cfg.PEER_BENCHMARK]
    rows = []
    for start in range(1, 13):
        months = tuple(((start - 1 + k) % 12) + 1 for k in range(3))
        label = f"{inference.MONTH_NAMES[months[0] - 1]}-{inference.MONTH_NAMES[months[-1] - 1]}"
        rows.append(
            {
                "Window": label,
                "Is_BBC_window": int(months == tuple(cfg.BBC_MONTHS)),
                "ITX_vs_IBEX_bps": 1e4 * float(itx[inference._season_flag(itx.index, months) == 1].mean()),
                "HM_vs_OMX_bps": 1e4 * float(hm[inference._season_flag(hm.index, months) == 1].mean()),
            }
        )
    table = pd.DataFrame(rows).set_index("Window")
    table["Rank_ITX"] = table["ITX_vs_IBEX_bps"].rank(ascending=False, method="min").astype(int)
    table["Rank_HM"] = table["HM_vs_OMX_bps"].rank(ascending=False, method="min").astype(int)
    return table


def peer_per_season(returns: pd.DataFrame, peer_returns: pd.DataFrame) -> pd.DataFrame:
    """Compounded Apr-Jun excess per season: Zara, H&M, and the gap."""
    def compound(x: pd.Series) -> float:
        return float((1.0 + x).prod() - 1.0)

    itx = returns[cfg.TARGET] - returns[cfg.BENCHMARK]
    hm = peer_returns[cfg.PEER] - peer_returns[cfg.PEER_BENCHMARK]
    rows = []
    for year in sorted(set(pd.DatetimeIndex(itx.index).year)):
        sel_i = (inference._season_flag(itx.index) == 1) & (itx.index.year == year)
        sel_h = (inference._season_flag(hm.index) == 1) & (hm.index.year == year)
        if not sel_i.any() or not sel_h.any():
            continue
        i, h = 100 * compound(itx[sel_i]), 100 * compound(hm[sel_h])
        rows.append({"Season": int(year), "ITX_minus_IBEX_%": i,
                     "HM_minus_OMX_%": h, "Gap_%": i - h})
    return pd.DataFrame(rows).set_index("Season")


# =============================================================================
# 3. VOLUME: DOES H&M SHOW THE SAME EX-DIVIDEND SPIKE?
# =============================================================================
def peer_volume_models(peer_volume: pd.Series, peer_calendar: pd.DataFrame) -> pd.DataFrame:
    v = peer_volume.dropna()
    lv = np.log(v[v > 0])
    return inference.volume_window_models(lv, peer_calendar)
