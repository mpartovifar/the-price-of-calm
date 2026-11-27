"""
config.py
=========
Single source of truth for every parameter of the EDA pipeline.

WHY A CONFIG MODULE AT ALL (bootcamp defence):
    An EDA is only credible if it is reproducible. Hard-coding tickers, dates or
    colours inside the analysis functions makes the study impossible to re-run
    with a different window ("what happens if we exclude the 2022 bear market?").
    Every knob a reviewer might want to turn lives here and nowhere else.
"""

from __future__ import annotations

from pathlib import Path

# ----------------------------------------------------------------------------- 
# 1. PATHS  (resolved relative to this file, so the pipeline runs from anywhere)
# -----------------------------------------------------------------------------
UTILS_DIR: Path = Path(__file__).resolve().parent      # .../src/utils
SRC_DIR: Path = UTILS_DIR.parent                       # .../src
PROJECT_DIR: Path = SRC_DIR.parent                     # .../my-eda-project

DATA_DIR: Path = SRC_DIR / "data"
RAW_DIR: Path = DATA_DIR / "raw"                       # untouched API payloads
PROCESSED_DIR: Path = DATA_DIR / "processed"           # analysis-ready tables
REPORTS_DIR: Path = PROJECT_DIR / "reports"
FIGURES_DIR: Path = REPORTS_DIR / "figures"            # 300-DPI presentation PNGs
TABLES_DIR: Path = REPORTS_DIR / "tables"              # markdown summary tables

for _directory in (RAW_DIR, PROCESSED_DIR, FIGURES_DIR, TABLES_DIR):
    _directory.mkdir(parents=True, exist_ok=True)

# -----------------------------------------------------------------------------
# 2. UNIVERSE UNDER STUDY
# -----------------------------------------------------------------------------
TARGET: str = "ITX.MC"        # Inditex (Zara) - agile near-shoring, BME Madrid
COMPETITOR: str = "PDD"       # PDD Holdings (Temu) - listed proxy for the
                              # privately held Shein ultra-fast model, Nasdaq
BENCHMARK: str = "^IBEX"      # IBEX 35 - Spanish market baseline, BME Madrid

TICKERS: list[str] = [TARGET, COMPETITOR, BENCHMARK]

# Human-readable labels used in every chart title and summary table.
LABELS: dict[str, str] = {
    TARGET: "Inditex (Zara)",
    COMPETITOR: "PDD Holdings (Temu)",
    BENCHMARK: "IBEX 35 (benchmark)",
}

# Tickers that carry a meaningful traded-share volume.
# An *index* such as ^IBEX reports either 0 or a synthetic aggregate, so it is
# deliberately excluded from the liquidity hypothesis (H3).
VOLUME_TICKERS: list[str] = [TARGET, COMPETITOR]

# -----------------------------------------------------------------------------
# 3. STUDY WINDOW
# -----------------------------------------------------------------------------
START_DATE: str = "2021-01-01"
END_DATE: str = "2024-11-01"

# Out-of-sample holdout (src/utils/holdout.py, PREREGISTRATION.md). Starts
# where the exploration sample ends and covers the 2025 and 2026 BBC seasons,
# both in the Temu era. Its prices are downloaded into their own folder ONLY
# after the pre-registration commit, so the exploration snapshot is never
# touched and the order can be checked in the git history.
HOLDOUT_START: str = "2024-11-01"
HOLDOUT_END: str = "2026-11-01"
# Secondary window for the holdout: the INE wedding peak (May-Jul), chosen
# from official marriage statistics, NOT from any price series.
SECONDARY_WINDOW: tuple[int, int, int] = (5, 6, 7)

# -----------------------------------------------------------------------------
# 4. THE CULTURAL EVENT WINDOW  ("La Temporada de BBC")
# -----------------------------------------------------------------------------
# Bodas, Bautizos y Comuniones: the Spanish spring social season. April to June
# is when the "coleccion de invitada" (guest-outfit) demand peaks, in-store
# fitting and 24h click-and-collect matter most, and cheap see-through
# cross-border polyester is socially unacceptable.
BBC_MONTHS: tuple[int, int, int] = (4, 5, 6)
BBC_LABEL: str = "BBC Season (Weddings/Communions)"
OFF_LABEL: str = "Off-Season"

# Same-model peer control (src/utils/peers.py). H&M runs the same fast-fashion
# model as Inditex and has the same spring/summer collection cycle, but no
# Spanish wedding-and-communion season. If H&M shows the same Apr-Jun pattern
# against its own home index, the pattern is fashion-sector seasonality, not
# BBC season. Kept OUT of TICKERS so the v1 study is untouched.
PEER: str = "HM-B.ST"            # H&M class B, Nasdaq Stockholm
PEER_BENCHMARK: str = "^OMX"     # OMX Stockholm 30
PEER_LABELS: dict[str, str] = {
    PEER: "H&M (peer control)",
    PEER_BENCHMARK: "OMX Stockholm 30",
}

# Real-economy evidence for the season (src/utils/external.py), from INE's
# public API (servicios.ine.es/wstempus). Monthly, not seasonally adjusted.
INE_TABLE_MARRIAGES: int = 77171   # Matrimonios por CCAA, mes y forma de celebración
INE_TABLE_RETAIL: int = 59787      # ICM especiales agregados: Equipo personal (4751+4771+4772)
INE_RETAIL_SERIES: str = "Equipo personal (4751+4771+4772). Índice."
# Pandemic years distort both series (weddings postponed, shops closed).
EXTERNAL_EXCLUDE_YEARS: tuple[int, ...] = (2020, 2021)

# Temu's first market launch (United States). It reached Spain in 2023, so
# every BBC season that starts before this date is NOT a Zara-vs-Temu test:
# PDD was still essentially Pinduoduo, a domestic Chinese marketplace.
TEMU_LAUNCH_DATE: str = "2022-09-01"

# Robustness checks (src/utils/robustness.py).
BOOTSTRAP_BLOCK_DAYS: int = 10     # ~two trading weeks: keeps vol clustering
BOOTSTRAP_REPS: int = 5000
RANDOM_SEED: int = 42              # fixed so every re-run prints the same CI

# Inference that respects dependence (src/utils/inference.py).
# Daily returns: Newey-West rule-of-thumb bandwidth, floor(4 * (n/100)^(2/9)).
# Log volume is far more persistent (a busy week stays busy), so it gets a
# fixed one-month bandwidth instead of the returns rule.
HAC_LAGS_VOLUME: int = 21
SIGNIFICANCE_LEVEL: float = 0.05
TARGET_POWER: float = 0.80

# Inditex corporate calendar used as H3 controls. Windows are in TRADING
# days relative to the event (0 = event day). The dividend window was chosen
# AFTER looking at the event-time volume profile (elevated from ~-10 to ~+10
# sessions around every ex-date), so the results report a sensitivity check
# over several widths rather than relying on this one choice.
DIVIDEND_WINDOW: tuple[int, int] = (-10, 10)
DIVIDEND_WINDOW_SENSITIVITY: tuple[int, ...] = (0, 5, 10, 15)
RESULTS_WINDOW: tuple[int, int] = (0, 2)
# Quarterly index expiry / rebalancing: third Friday of these months.
EXPIRY_MONTHS: tuple[int, ...] = (3, 6, 9, 12)

TRADING_DAYS_PER_YEAR: int = 252   # annualisation constant for vol and returns

# Threshold used to count "extreme negative-return days" in H2.
CRASH_THRESHOLD: float = -0.05     # a -5% day = a one-session reputational shock

# -----------------------------------------------------------------------------
# 5. VISUAL DESIGN SYSTEM
# -----------------------------------------------------------------------------
# Colours are taken from a pre-validated categorical palette (colour-blind-safe
# adjacent pairs). Rules applied throughout:
#   * colour follows the ENTITY, never its rank -> Inditex is always blue,
#     PDD is always orange, in every single chart.
#   * the benchmark is deliberately recessive (muted grey): it is context,
#     not a protagonist.
#   * gold/amber is reserved for ONE meaning only: "this is BBC season".
COLORS: dict[str, str] = {
    "itx": "#2a78d6",          # categorical slot 1 - blue   (Inditex)
    "pdd": "#eb6834",          # categorical slot 2 - orange (PDD / Temu)
    "ibex": "#898781",         # muted ink            - grey  (benchmark)
    "season": "#eda100",       # categorical slot 4 - gold   (BBC season)
    "season_band": "#eda100",  # same gold, drawn at low alpha as a background
    "neutral_bar": "#c3c2b7",  # recessive bar fill for non-BBC months
    "surface": "#fcfcfb",      # chart surface
    "ink": "#0b0b0b",          # primary text
    "ink_soft": "#52514e",     # secondary text
    "ink_muted": "#898781",    # axis labels / captions
    "grid": "#e1e0d9",         # hairline gridlines (solid, never dashed)
    "axis": "#c3c2b7",         # baseline / spine
    "pos": "#2a78d6",          # diverging pole: positive correlation
    "neg": "#e34948",          # diverging pole: negative correlation
    "mid": "#f0efec",          # diverging neutral midpoint (grey, not a hue)
}

TICKER_COLORS: dict[str, str] = {
    TARGET: COLORS["itx"],
    COMPETITOR: COLORS["pdd"],
    BENCHMARK: COLORS["ibex"],
}

FIG_DPI: int = 300             # presentation / print quality
FIG_FORMAT: str = "png"

# -----------------------------------------------------------------------------
# 6. PANEL STUDY  (PREREGISTRATION_PANEL.md: every choice below is fixed there)
# -----------------------------------------------------------------------------
PANEL_START: str = "2010-01-01"
PANEL_END: str = "2026-09-30"          # the Fama-French files end here
ERA_SPLIT: str = "2021-01-01"          # Era 1 < ERA_SPLIT <= Era 2

PANEL_TARGET: str = "ITX.MC"
# European listed fashion retailers other than Inditex. H&M, Next and
# Associated British Foods (Primark) source mainly from Asia; Zalando and ASOS
# are online platforms (sourcing proximity not applicable).
PANEL_PEERS: list[str] = ["HM-B.ST", "NXT.L", "ABF.L", "ZAL.DE", "ASC.L"]
PANEL_PEERS_SOURCING: list[str] = ["HM-B.ST", "NXT.L", "ABF.L"]
PANEL_PDD: str = "PDD"
PANEL_CHINA_ADRS: list[str] = ["BABA", "JD", "VIPS"]
PANEL_REGION: dict[str, str] = {
    **{t: "Europe" for t in [PANEL_TARGET, *PANEL_PEERS]},
    **{t: "North_America" for t in [PANEL_PDD, *PANEL_CHINA_ADRS]},
}
PANEL_MIN_PEERS: int = 3               # peers needed for a valid portfolio day / month
PANEL_MIN_MONTH_OBS: int = 15          # price observations needed in a valid month
MDE_MULTIPLIER: float = 2.49           # one-sided 5% test, 80% power: 1.645 + 0.842

# Study C: 90% circular block-bootstrap interval, decision band for C1.
C_BLOCK_DAYS: int = 20
C_BOOT_REPS: int = 2000
C_CI_LEVEL: float = 0.90
C1_EQUIVALENCE_BAND: tuple[float, float] = (0.75, 1.33)

