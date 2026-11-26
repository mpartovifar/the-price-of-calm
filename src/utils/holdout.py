"""
holdout.py
==========
STEP F of the pipeline: the out-of-sample test pre-registered in
PREREGISTRATION.md.

Everything in the exploration sample (2021-01 to 2024-10) was looked at many
times while the v2 tests were built, so its p-values cannot be fully trusted:
the analyst chose windows, controls and bandwidths after seeing the data. The
holdout fixes that. Its tests, decision rules and code were committed and
tagged BEFORE its prices were downloaded, and it runs the exact same functions
as the exploration sample with no new choices.

Data lives in src/data/holdout/, never in src/data/raw/, so running the
holdout can never alter the frozen exploration snapshot.
"""

from __future__ import annotations

import warnings
from pathlib import Path

import pandas as pd
import yfinance as yf

from . import config as cfg, features, inference, ingestion, peers, robustness

HOLDOUT_DIR: Path = cfg.DATA_DIR / "holdout"
PAYLOAD_NAME = "yfinance_full_payload.csv"
PEER_NAME = "peer_hm_raw.csv"


# =============================================================================
# DATA (own folder, same Yahoo parameters as ingestion.download_raw)
# =============================================================================
def _download(tickers: list[str], start: str, end: str) -> pd.DataFrame:
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", FutureWarning)
        raw = yf.download(
            tickers=tickers, start=start, end=end, interval="1d",
            auto_adjust=False, actions=False, group_by="column",
            progress=False, threads=False,
        )
    if raw is None or raw.empty:
        raise RuntimeError(f"yfinance returned no data for {tickers}")
    return raw


def download_holdout(start: str, end: str, out_dir: Path) -> None:
    """Main universe and H&M peer for [start, end), written to out_dir."""
    out_dir.mkdir(parents=True, exist_ok=True)
    _download(cfg.TICKERS, start, end).to_csv(out_dir / PAYLOAD_NAME)
    peer = _download(peers.PEER_TICKERS, start, end)
    (
        peer[["Adj Close", "Volume"]]
        .stack(level=1, future_stack=True)
        .rename_axis(["Date", "Ticker"])
        .reset_index()
        .rename(columns={"Adj Close": "Adj_Close"})
        .sort_values(["Ticker", "Date"])
        .to_csv(out_dir / PEER_NAME, index=False, date_format="%Y-%m-%d")
    )
    print(f"  Holdout data written to {out_dir}")


def build_panel(out_dir: Path) -> dict[str, pd.DataFrame]:
    """Same alignment and features as the exploration pipeline (STEPS A-B)."""
    raw = pd.read_csv(out_dir / PAYLOAD_NAME, header=[0, 1], index_col=0, parse_dates=True)
    raw_prices = ingestion._extract_field(raw, "Adj Close", cfg.TICKERS)
    raw_volume = ingestion._extract_field(raw, "Volume", cfg.TICKERS)
    for frame in (raw_prices, raw_volume):
        frame.index = pd.to_datetime(frame.index)
        frame.index.name = "Date"
    prices, synthetic = ingestion.align_calendar(raw_prices, name="Adj Close (holdout)")
    volume = ingestion.align_volume(raw_volume, prices.index)
    returns = features.compute_daily_returns(prices)
    genuine = features.genuine_trading_mask(returns, synthetic)

    tidy = pd.read_csv(out_dir / PEER_NAME, parse_dates=["Date"])
    peer_prices = tidy.pivot(index="Date", columns="Ticker", values="Adj_Close")
    peer_returns = peer_prices[peers.PEER_TICKERS].dropna().pct_change().dropna()
    return {"returns": returns, "volume": volume, "genuine": genuine,
            "peer_returns": peer_returns}


# =============================================================================
# PRE-REGISTERED TESTS
# =============================================================================
def primary_family(panel: dict, calendar: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """The four confirmatory tests, Holm-corrected, exactly as in v2."""
    h1 = inference.h1_hac_tests(panel["returns"])
    h2 = inference.h2_hac_tests(panel["returns"], panel["genuine"])
    h3 = inference.h3_volume_models(panel["volume"], calendar)
    family = inference.confirmatory_family(h1, h2, h3)
    estimates = {
        "H1a": h1.loc[(f"{cfg.TARGET} vs {cfg.BENCHMARK}", "BBC mean spread"), "Estimate_bps"],
        "H1b": h1.loc[(f"{cfg.TARGET} vs {cfg.COMPETITOR}", "BBC mean spread"), "Estimate_bps"],
        "H2": h2.loc[("Full period", "daily"), "Vol_ratio_PDD_over_ITX"],
        "H3": h3.loc["M2: + ex-dividend window", "BBC_uplift_%"],
    }
    family.insert(1, "Estimate", [estimates[k] for k in family.index])
    family.insert(2, "Unit", ["bps/day", "bps/day", "vol ratio", "% uplift"])
    return family, {"h1": h1, "h2": h2, "h3": h3}


def secondary_tests(panel: dict) -> pd.DataFrame:
    """S1-S3 from PREREGISTRATION.md: reported, not part of the Holm family."""
    r = panel["returns"]
    itx = r[cfg.TARGET] - r[cfg.BENCHMARK]
    did = peers.did_spread(r, panel["genuine"], panel["peer_returns"])
    rows = []
    for test_id, label, series, months in (
        ("S1", "Spain-specific DiD vs H&M, Apr-Jun", did, tuple(cfg.BBC_MONTHS)),
        ("S2", "Inditex vs IBEX, May-Jul (INE wedding peak)", itx, cfg.SECONDARY_WINDOW),
        ("S3", "Spain-specific DiD vs H&M, May-Jul", did, cfg.SECONDARY_WINDOW),
    ):
        mask = inference._season_flag(series.index, months) == 1
        res = inference.hac_mean_test(series[mask])
        rows.append({"ID": test_id, "Test": label, "N": res["N"],
                     "Estimate_bps": 1e4 * res["Estimate"], "z_HAC": res["z_HAC"],
                     "p_HAC_one_sided": res["p_HAC"]})
    return pd.DataFrame(rows).set_index("ID")


def pooled_seasons(explore: pd.DataFrame, holdout: pd.DataFrame) -> pd.DataFrame:
    """Season-level tests on every season, and on Temu-era seasons only."""
    seasons = pd.concat([explore, holdout])
    seasons = seasons[~seasons.index.duplicated(keep="last")].sort_index()
    out = []
    for label, chunk in (("All seasons", seasons),
                         ("Temu-era seasons", seasons[seasons["Era"] == "Temu era"])):
        table = inference.season_level_power(chunk).reset_index()
        table.insert(0, "Sample", f"{label} ({', '.join(map(str, chunk.index))})")
        out.append(table)
    return pd.concat(out).set_index(["Sample", "Leg"])


def holdout_verdicts(family: pd.DataFrame) -> pd.DataFrame:
    """Decision rule from PREREGISTRATION.md section 4."""
    def verdict(row) -> str:
        positive = row["Estimate"] > (1.0 if row["Unit"] == "vol ratio" else 0.0)
        if positive and row["Significant_after_Holm"]:
            return "CONFIRMED out of sample"
        if positive:
            return "NOT CONFIRMED (right direction, not significant after Holm)"
        return "NOT CONFIRMED (wrong direction)"

    table = family[["Test", "Estimate", "Unit", "p_Holm"]].copy()
    table["Holdout verdict"] = [verdict(row) for _, row in family.iterrows()]
    return table


# =============================================================================
# DRIVER
# =============================================================================
def run_holdout(
    start: str = cfg.HOLDOUT_START,
    end: str = cfg.HOLDOUT_END,
    out_dir: Path = HOLDOUT_DIR,
    tables_dir: Path = cfg.TABLES_DIR,
    download: bool = False,
    explore_per_season: pd.DataFrame | None = None,
) -> dict[str, pd.DataFrame]:
    """
    Run every pre-registered holdout test. `download=True` fetches the data
    first; otherwise the frozen CSVs in out_dir are used.
    """
    if download:
        download_holdout(start, end, out_dir)
    panel = build_panel(out_dir)
    calendar = ingestion.load_corporate_calendar()

    family, detail = primary_family(panel, calendar)
    secondary = secondary_tests(panel)
    per_season = robustness.per_season_table(panel["returns"], panel["volume"])
    results = {
        "family": family,
        "verdicts": holdout_verdicts(family),
        "secondary": secondary,
        "per_season": per_season,
        **detail,
    }
    if explore_per_season is not None:
        results["pooled"] = pooled_seasons(explore_per_season, per_season)

    tables_dir.mkdir(parents=True, exist_ok=True)
    for key, title in (
        ("verdicts", "Holdout - pre-registered verdicts"),
        ("family", "Holdout - confirmatory family, Holm-adjusted"),
        ("secondary", "Holdout - secondary tests"),
        ("per_season", "Holdout - season by season"),
        ("pooled", "Holdout - season-level tests, exploration + holdout"),
        ("h1", "Holdout - H1 detail"),
        ("h2", "Holdout - H2 detail"),
        ("h3", "Holdout - H3 detail"),
    ):
        if key in results:
            path = tables_dir / f"holdout_{key}.md"
            frame = results[key]
            path.write_text(f"# {title}\n\n{frame.to_markdown(floatfmt='.4f')}\n",
                            encoding="utf-8")
    results["n_sessions"] = pd.DataFrame(
        {"Sessions": [len(panel["returns"])],
         "First": [panel["returns"].index.min()], "Last": [panel["returns"].index.max()]}
    )
    return results
