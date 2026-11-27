"""
panel.py
========
Data layer of the panel study (PREREGISTRATION_PANEL.md, section 4).

Prices for the target, the European peers, Temu's owner and the Chinese
e-commerce ADRs are downloaded with the same Yahoo parameters as the main
pipeline, frozen under src/data/panel/, and turned into daily returns on each
ticker's own exchange calendar. There is no forward-fill: a closed exchange
produces no return.

THE SYNCHRONOUS-DAY RULE
    A return on date t is used only if the ticker's previous price date is the
    previous date in its region's factor calendar. Otherwise a return that
    spans a local holiday (two days) would be regressed on a one-day factor.
"""

from __future__ import annotations

import warnings
from pathlib import Path

import pandas as pd
import yfinance as yf

from . import config as cfg

PANEL_DIR: Path = cfg.DATA_DIR / "panel"
PRICES_CSV = "panel_prices.csv"


def panel_tickers() -> list[str]:
    return [cfg.PANEL_TARGET, *cfg.PANEL_PEERS, cfg.PANEL_PDD, *cfg.PANEL_CHINA_ADRS]


# =============================================================================
# DOWNLOAD AND LOAD
# =============================================================================
def download_panel(out_dir: Path = PANEL_DIR, start: str = cfg.PANEL_START,
                   end: str = cfg.PANEL_END) -> pd.DataFrame:
    """Adjusted close and volume for the whole panel, frozen as one tidy CSV."""
    out_dir.mkdir(parents=True, exist_ok=True)
    tickers = panel_tickers()
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", FutureWarning)
        raw = yf.download(
            tickers=tickers, start=start, end=end, interval="1d",
            auto_adjust=False, actions=False, group_by="column",
            progress=False, threads=False,
        )
    if raw is None or raw.empty:
        raise RuntimeError("yfinance returned no panel data")
    tidy = (
        raw[["Adj Close", "Volume"]]
        .stack(level=1, future_stack=True)
        .rename_axis(["Date", "Ticker"])
        .reset_index()
        .rename(columns={"Adj Close": "Adj_Close"})
        .dropna(subset=["Adj_Close"])
        .sort_values(["Ticker", "Date"])
    )
    missing = sorted(set(tickers) - set(tidy["Ticker"]))
    if missing:
        raise RuntimeError(f"No data returned for: {missing}")
    tidy.to_csv(out_dir / PRICES_CSV, index=False, date_format="%Y-%m-%d")
    print(f"  Panel prices cached -> {PRICES_CSV} ({len(tidy)} rows, "
          f"{tidy['Ticker'].nunique()} tickers)")
    return tidy


def load_prices(directory: Path = PANEL_DIR) -> pd.DataFrame:
    """Wide Adj Close frame (one column per ticker, own calendars, NaN elsewhere)."""
    tidy = pd.read_csv(directory / PRICES_CSV, parse_dates=["Date"])
    wide = tidy.pivot(index="Date", columns="Ticker", values="Adj_Close")
    wide = wide.where(wide > 0)
    return wide[[t for t in panel_tickers() if t in wide.columns]]


# =============================================================================
# RETURNS
# =============================================================================
def synchronous_returns(prices: pd.Series, factor_index: pd.DatetimeIndex) -> pd.Series:
    """
    Simple daily returns of one ticker, kept only where the return spans exactly
    one step of the factor calendar (see the module docstring).
    """
    p = prices.dropna()
    if len(p) < 2:
        return pd.Series(dtype=float, name=prices.name)
    position = pd.DatetimeIndex(factor_index).get_indexer(p.index)
    now, before = position[1:], position[:-1]
    valid = (now >= 1) & (before >= 0) & (now - before == 1)
    returns = pd.Series(p.to_numpy()[1:] / p.to_numpy()[:-1] - 1.0, index=p.index[1:],
                        name=prices.name)
    return returns[valid]


def region_returns(prices: pd.DataFrame,
                   factors: dict[str, pd.DataFrame]) -> dict[str, pd.DataFrame]:
    """One returns frame per region, columns = the tickers of that region."""
    out: dict[str, pd.DataFrame] = {}
    for region, frame in factors.items():
        columns = [t for t in prices.columns if cfg.PANEL_REGION.get(t) == region]
        series = [synchronous_returns(prices[t], frame.index) for t in columns]
        out[region] = pd.concat(series, axis=1, sort=True) if series else pd.DataFrame()
    return out


def coverage(prices: pd.DataFrame) -> pd.DataFrame:
    """First date, last date and number of price days per ticker."""
    rows = []
    for ticker in prices.columns:
        s = prices[ticker].dropna()
        rows.append({"Ticker": ticker, "First": s.index.min().date(),
                     "Last": s.index.max().date(), "Price_days": len(s),
                     "Region": cfg.PANEL_REGION.get(ticker, "")})
    return pd.DataFrame(rows).set_index("Ticker")
