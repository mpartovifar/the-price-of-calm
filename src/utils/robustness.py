"""
robustness.py
=============
STEP C-bis of the pipeline: is the BBC window actually special?

The original study fixed the BBC season to April-June from cultural knowledge
and tested H1/H3 inside it. A fair reviewer's objection is that this is an
ASSUMED market mechanism: any three-month window could show some excess return
or a volume bump. This module answers that objection with the data itself:

    1. PLACEBO WINDOWS
        Run the same H1 and H3 statistics on all twelve rolling three-month
        windows of the calendar (Jan-Mar, Feb-Apr, ..., Dec-Feb) and report
        where Apr-Jun ranks. If the BBC season is a real driver, Apr-Jun should
        sit at or near the top. The rank also gives an honest permutation-style
        p-value: rank / 12. Its floor is 1/12 = 0.083, which is the point -
        with calendar-month structure, the data CANNOT deliver p < 0.05 on the
        choice of window alone, and we say so instead of hiding it.

    2. SEASON-BY-SEASON TABLE
        A single p-value pools every BBC day together and hides whether one
        year carries the whole result. One row per season makes consistency
        (or the lack of it) visible at a glance.

    3. TEMU ERA SPLIT
        Temu launched in September 2022 (US) and reached Spain in 2023. BBC
        seasons before that are not a "Zara vs Temu" test at all - they are
        Zara vs Pinduoduo. Each season is tagged with its era.

    4. BLOCK BOOTSTRAP CONFIDENCE INTERVALS
        Daily returns inside a season are autocorrelated (volatility clusters),
        so the ~250 BBC days are not 250 independent draws and the t-test
        p-values in analysis.h1_alpha_tests are over-confident. A circular
        block bootstrap keeps that dependence and gives a wider, more honest
        interval for the mean BBC-season excess return.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from . import config as cfg

MONTH_NAMES = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec",
]


# =============================================================================
# HELPERS
# =============================================================================
def window_months(start_month: int, length: int = 3) -> tuple[int, ...]:
    """Calendar months of a window starting at `start_month`, wrapping Dec->Jan."""
    return tuple(((start_month - 1 + k) % 12) + 1 for k in range(length))


def window_label(months: tuple[int, ...]) -> str:
    """'Apr-Jun' style label for a tuple of calendar months."""
    return f"{MONTH_NAMES[months[0] - 1]}-{MONTH_NAMES[months[-1] - 1]}"


def _month_mask(index: pd.Index, months: tuple[int, ...]) -> np.ndarray:
    return np.asarray(pd.DatetimeIndex(index).month.isin(months))


def _compound(series: pd.Series) -> float:
    return float((1.0 + series).prod() - 1.0)


# =============================================================================
# 1. PLACEBO WINDOWS
# =============================================================================
def placebo_windows(returns: pd.DataFrame, volume: pd.DataFrame) -> pd.DataFrame:
    """
    H1 and H3 statistics for every rolling three-month calendar window.

    Columns:
        Excess_vs_IBEX_bps   mean daily r_ITX - r_IBEX inside the window
        Excess_vs_PDD_bps    mean daily r_ITX - r_PDD  inside the window
        ITX_volume_uplift_%  ITX mean daily volume inside vs outside the window
        Rank_*               1 = highest of the 12 windows for that statistic
        Is_BBC_window        1 for the window equal to cfg.BBC_MONTHS
    """
    bbc = tuple(cfg.BBC_MONTHS)
    spread_ibex = returns[cfg.TARGET] - returns[cfg.BENCHMARK]
    spread_pdd = returns[cfg.TARGET] - returns[cfg.COMPETITOR]
    itx_volume = volume[cfg.TARGET]

    rows = []
    for start in range(1, 13):
        months = window_months(start, len(bbc))
        r_mask = _month_mask(returns.index, months)
        v_mask = _month_mask(volume.index, months)
        inside = itx_volume[v_mask].dropna()
        outside = itx_volume[~v_mask].dropna()
        rows.append(
            {
                "Window": window_label(months),
                "Start_month": start,
                "Is_BBC_window": int(months == bbc),
                "N_days": int(r_mask.sum()),
                "Excess_vs_IBEX_bps": 1e4 * float(spread_ibex[r_mask].mean()),
                "Excess_vs_PDD_bps": 1e4 * float(spread_pdd[r_mask].mean()),
                "ITX_volume_uplift_%": 100 * (inside.mean() / outside.mean() - 1.0),
            }
        )

    table = pd.DataFrame(rows).set_index("Window")
    for column in ("Excess_vs_IBEX_bps", "Excess_vs_PDD_bps", "ITX_volume_uplift_%"):
        rank_col = "Rank_" + column.split("_bps")[0].split("_%")[0]
        table[rank_col] = (
            table[column].rank(ascending=False, method="min").astype(int)
        )
    return table


def placebo_summary(placebo: pd.DataFrame) -> pd.DataFrame:
    """
    Where does the BBC window rank, and which window actually wins?

    `Placebo_p` = rank / number of windows: the share of calendar windows that
    do at least as well as Apr-Jun. It is the honest answer to "could any
    three-month window have produced this?".
    """
    bbc_row = placebo.loc[placebo["Is_BBC_window"] == 1].iloc[0]
    n_windows = len(placebo)
    rows = []
    for column, rank_col, meaning in (
        ("Excess_vs_IBEX_bps", "Rank_Excess_vs_IBEX", "H1: ITX alpha over IBEX"),
        ("Excess_vs_PDD_bps", "Rank_Excess_vs_PDD", "H1: ITX alpha over PDD"),
        ("ITX_volume_uplift_%", "Rank_ITX_volume_uplift", "H3: ITX volume uplift"),
    ):
        best = placebo[column].idxmax()
        rank = int(bbc_row[rank_col])
        rows.append(
            {
                "Statistic": meaning,
                "BBC_value": float(bbc_row[column]),
                "BBC_rank": f"{rank}/{n_windows}",
                "Placebo_p": rank / n_windows,
                "Best_window": best,
                "Best_value": float(placebo.loc[best, column]),
            }
        )
    return pd.DataFrame(rows).set_index("Statistic")


# =============================================================================
# 2 + 3. SEASON BY SEASON, WITH TEMU ERA
# =============================================================================
def per_season_table(returns: pd.DataFrame, volume: pd.DataFrame) -> pd.DataFrame:
    """
    One row per BBC season: compounded excess return vs each rival, Inditex's
    volume uplift over the rest of that calendar year, and the Temu era.
    """
    launch = pd.Timestamp(cfg.TEMU_LAUNCH_DATE)
    r_years = pd.DatetimeIndex(returns.index).year
    v_years = pd.DatetimeIndex(volume.index).year
    r_bbc = _month_mask(returns.index, tuple(cfg.BBC_MONTHS))
    v_bbc = _month_mask(volume.index, tuple(cfg.BBC_MONTHS))

    rows = []
    for year in sorted(set(r_years[r_bbc])):
        r_sel = r_bbc & (r_years == year)
        season = returns.loc[r_sel]
        itx_vol = volume[cfg.TARGET]
        vol_in = itx_vol[v_bbc & (v_years == year)].dropna()
        vol_out = itx_vol[~v_bbc & (v_years == year)].dropna()
        season_start = pd.Timestamp(year=int(year), month=min(cfg.BBC_MONTHS), day=1)
        rows.append(
            {
                "Season": int(year),
                "Era": "Temu era" if season_start >= launch else "Pre-Temu",
                "N_days": len(season),
                "ITX_minus_IBEX_%": 100 * _compound(
                    season[cfg.TARGET] - season[cfg.BENCHMARK]
                ),
                "ITX_minus_PDD_%": 100 * _compound(
                    season[cfg.TARGET] - season[cfg.COMPETITOR]
                ),
                "ITX_volume_uplift_%": (
                    100 * (vol_in.mean() / vol_out.mean() - 1.0)
                    if len(vol_in) and len(vol_out) else np.nan
                ),
            }
        )
    return pd.DataFrame(rows).set_index("Season")


def era_summary(per_season: pd.DataFrame) -> pd.DataFrame:
    """How many seasons Zara won against each rival, split by Temu era."""
    rows = []
    for era, chunk in [("All seasons", per_season)] + list(per_season.groupby("Era")):
        rows.append(
            {
                "Era": era,
                "Seasons": len(chunk),
                "Seasons_ITX_beat_IBEX": f"{int((chunk['ITX_minus_IBEX_%'] > 0).sum())}/{len(chunk)}",
                "Seasons_ITX_beat_PDD": f"{int((chunk['ITX_minus_PDD_%'] > 0).sum())}/{len(chunk)}",
                "Mean_ITX_minus_PDD_%": float(chunk["ITX_minus_PDD_%"].mean()),
            }
        )
    return pd.DataFrame(rows).set_index("Era")


# =============================================================================
# 4. BLOCK BOOTSTRAP
# =============================================================================
def _circular_block_bootstrap_means(
    values: np.ndarray, block: int, n_boot: int, rng: np.random.Generator
) -> np.ndarray:
    n = len(values)
    n_blocks = int(np.ceil(n / block))
    starts = rng.integers(0, n, size=(n_boot, n_blocks))
    offsets = np.arange(block)
    idx = (starts[:, :, None] + offsets[None, None, :]) % n
    samples = values[idx.reshape(n_boot, -1)[:, :n]]
    return samples.mean(axis=1)


def bootstrap_alpha_ci(
    returns: pd.DataFrame,
    block: int = cfg.BOOTSTRAP_BLOCK_DAYS,
    n_boot: int = cfg.BOOTSTRAP_REPS,
    seed: int = cfg.RANDOM_SEED,
) -> pd.DataFrame:
    """
    95% circular-block-bootstrap interval for the mean BBC-season daily excess
    return of Inditex over each rival.

    If the interval contains zero, the H1 leg is not established once
    within-season dependence is respected - regardless of the t-test.
    """
    rng = np.random.default_rng(seed)
    bbc = _month_mask(returns.index, tuple(cfg.BBC_MONTHS))
    rows = []
    for rival in (cfg.BENCHMARK, cfg.COMPETITOR):
        spread = (returns[cfg.TARGET] - returns[rival])[bbc].dropna().to_numpy()
        means = _circular_block_bootstrap_means(spread, block, n_boot, rng)
        low, high = np.percentile(means, [2.5, 97.5])
        rows.append(
            {
                "Spread": f"{cfg.TARGET} - {rival}",
                "N_days": len(spread),
                "Mean_bps": 1e4 * float(spread.mean()),
                "CI95_low_bps": 1e4 * float(low),
                "CI95_high_bps": 1e4 * float(high),
                "Share_boot_means_above_0": float((means > 0).mean()),
                "CI_excludes_zero": bool(low > 0 or high < 0),
            }
        )
    return pd.DataFrame(rows).set_index("Spread")
