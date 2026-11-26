"""
external.py
===========
STEP C-quinquies of the pipeline: does the real economy have a BBC season?

The study fixed the BBC window to April-June from cultural knowledge. The
market tests can say whether Apr-Jun is special IN PRICES; they cannot say
whether Apr-Jun is when Spaniards actually marry or buy clothes. Two official
INE series can:

    * Marriages by month of celebration (Estadística de Matrimonios, table
      cfg.INE_TABLE_MARRIAGES): the wedding half of "Bodas, Bautizos y
      Comuniones". There is no official monthly series for communions or
      baptisms, so that part of the season stays a cultural assumption.

    * Retail sales of personal equipment - textiles, clothing and footwear,
      CNAE 4751 + 4771 + 4772 (Índices de Comercio al por Menor, table
      cfg.INE_TABLE_RETAIL), original series, not seasonally adjusted.

Both are reduced to a 12-month seasonal profile (each year normalised by its
own total, so growth and inflation cancel out) and every rolling three-month
window is ranked, exactly like the market placebo tests. Google Trends was
considered and rejected: it has no official API, its samples are re-drawn on
every request, and a result that cannot be re-downloaded cannot be frozen.
"""

from __future__ import annotations

import json
import urllib.request
from pathlib import Path

import pandas as pd

from . import config as cfg

INE_API = "https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/{table}?nult={n}"
RAW_MARRIAGES_CSV: Path = cfg.RAW_DIR / "ine_marriages_by_month.csv"
RAW_RETAIL_CSV: Path = cfg.RAW_DIR / "ine_retail_personal_equipment.csv"

MESES = [
    "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio",
    "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre",
]
MONTH_NAMES = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
               "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MARRIAGES_PREFIX = (
    "Total Nacional. Matrimonio; mismo y distinto sexo. Dato base. "
    "Lugar de residencia."
)


# =============================================================================
# DATA
# =============================================================================
def _fetch(table: int, n_periods: int) -> list[dict]:
    with urllib.request.urlopen(INE_API.format(table=table, n=n_periods), timeout=120) as r:
        return json.load(r)


def download_marriages(n_years: int = 12) -> pd.DataFrame:
    """National marriages by month of celebration, all forms of ceremony."""
    rows = []
    for series in _fetch(cfg.INE_TABLE_MARRIAGES, n_years):
        name = series["Nombre"]
        if not name.startswith(MARRIAGES_PREFIX):
            continue
        parts = [p.strip() for p in name.split(".")]
        month, form = parts[4], parts[5]
        if month in MESES and form == "Total":
            for point in series["Data"]:
                rows.append((int(point["Anyo"]), MESES.index(month) + 1, point["Valor"]))
    frame = pd.DataFrame(rows, columns=["Year", "Month", "Value"]).sort_values(["Year", "Month"])
    frame["Source"] = f"INE table {cfg.INE_TABLE_MARRIAGES}"
    frame.to_csv(RAW_MARRIAGES_CSV, index=False)
    print(f"  INE marriages cached -> {RAW_MARRIAGES_CSV.name} ({len(frame)} months)")
    return frame


def download_retail(n_months: int = 150) -> pd.DataFrame:
    """Turnover index, personal equipment, current prices, original series."""
    matches = [s for s in _fetch(cfg.INE_TABLE_RETAIL, n_months)
               if s["Nombre"].strip().endswith(cfg.INE_RETAIL_SERIES)]
    if len(matches) != 1:
        raise RuntimeError(f"Expected one INE retail series, found {len(matches)}")
    frame = pd.DataFrame(
        [(int(p["Anyo"]), int(p["FK_Periodo"]), p["Valor"]) for p in matches[0]["Data"]],
        columns=["Year", "Month", "Value"],
    ).sort_values(["Year", "Month"])
    frame["Source"] = f"INE table {cfg.INE_TABLE_RETAIL}: {matches[0]['Nombre'].strip()}"
    frame.to_csv(RAW_RETAIL_CSV, index=False)
    print(f"  INE retail cached -> {RAW_RETAIL_CSV.name} ({len(frame)} months)")
    return frame


def load_external(refresh: bool = False) -> tuple[pd.DataFrame, pd.DataFrame]:
    if refresh:
        try:
            download_marriages()
            download_retail()
        except Exception as error:  # noqa: BLE001 - any INE failure -> cache
            print(f"  [WARN] INE download failed ({error}); using the cache.")
    return pd.read_csv(RAW_MARRIAGES_CSV), pd.read_csv(RAW_RETAIL_CSV)


# =============================================================================
# SEASONAL PROFILES AND WINDOW RANKING
# =============================================================================
def seasonal_profile(
    frame: pd.DataFrame, exclude: tuple[int, ...] = cfg.EXTERNAL_EXCLUDE_YEARS
) -> pd.Series:
    """
    Average share of the year's total that falls in each calendar month (%),
    over complete years not in `exclude`. 100/12 = 8.3% would be flat.
    """
    wide = frame.pivot(index="Year", columns="Month", values="Value")
    wide = wide.loc[wide.notna().sum(axis=1) == 12]
    wide = wide.loc[~wide.index.isin(exclude)]
    share = 100 * wide.div(wide.sum(axis=1), axis=0)
    profile = share.mean()
    profile.attrs["years"] = list(wide.index)
    return profile


def _windows() -> list[tuple[str, tuple[int, ...]]]:
    out = []
    for start in range(1, 13):
        months = tuple(((start - 1 + k) % 12) + 1 for k in range(3))
        out.append((f"{MONTH_NAMES[months[0] - 1]}-{MONTH_NAMES[months[-1] - 1]}", months))
    return out


def monthly_table(marriages: pd.DataFrame, retail: pd.DataFrame) -> pd.DataFrame:
    """Month-by-month profile of both series, BBC months flagged."""
    m, r = seasonal_profile(marriages), seasonal_profile(retail)
    table = pd.DataFrame(
        {
            "Month_name": MONTH_NAMES,
            "Is_BBC_month": [int(k in cfg.BBC_MONTHS) for k in range(1, 13)],
            "Marriages_share_%": m.reindex(range(1, 13)).to_numpy(),
            "Clothing_sales_share_%": r.reindex(range(1, 13)).to_numpy(),
        },
        index=pd.Index(range(1, 13), name="Month"),
    )
    table.attrs["years"] = {"marriages": m.attrs["years"], "retail": r.attrs["years"]}
    return table


def window_ranking(
    monthly: pd.DataFrame,
    peer_windows: pd.DataFrame | None = None,
    volume_windows: pd.DataFrame | None = None,
) -> pd.DataFrame:
    """
    Every rolling three-month window ranked by each series. Market columns
    (from peers.peer_placebo and inference.h3_controlled_placebo) are joined
    when given, so one table answers "which window is special, by whose data?".
    """
    rows = []
    for label, months in _windows():
        rows.append(
            {
                "Window": label,
                "Is_BBC_window": int(months == tuple(cfg.BBC_MONTHS)),
                "Marriages_share_%": float(monthly.loc[list(months), "Marriages_share_%"].sum()),
                "Clothing_sales_share_%": float(
                    monthly.loc[list(months), "Clothing_sales_share_%"].sum()
                ),
            }
        )
    table = pd.DataFrame(rows).set_index("Window")
    if peer_windows is not None:
        table["ITX_vs_IBEX_bps"] = peer_windows["ITX_vs_IBEX_bps"]
        table["HM_vs_OMX_bps"] = peer_windows["HM_vs_OMX_bps"]
    if volume_windows is not None:
        table["ITX_volume_uplift_controlled_%"] = volume_windows["Uplift_controlled_%"]
    for column in [c for c in table.columns if c != "Is_BBC_window"]:
        table["Rank_" + column.split("_%")[0].split("_bps")[0]] = (
            table[column].rank(ascending=False, method="min").astype(int)
        )
    return table


def window_summary(ranking: pd.DataFrame) -> pd.DataFrame:
    """For each series: where Apr-Jun ranks, and which window actually wins."""
    bbc = ranking.loc[ranking["Is_BBC_window"] == 1].index[0]
    rows = []
    for column in [c for c in ranking.columns
                   if c != "Is_BBC_window" and not c.startswith("Rank_")]:
        rank_col = "Rank_" + column.split("_%")[0].split("_bps")[0]
        rows.append(
            {
                "Series": column,
                "Apr_Jun_value": float(ranking.loc[bbc, column]),
                "Apr_Jun_rank": f"{int(ranking.loc[bbc, rank_col])}/{len(ranking)}",
                "Best_window": ranking[column].idxmax(),
                "Best_value": float(ranking[column].max()),
            }
        )
    return pd.DataFrame(rows).set_index("Series")
