"""
utils
=====
Reusable building blocks of the Zara vs Temu EDA.

    config      parameters, paths, palette      (every knob lives here)
    audit       shape ledger and NaN guards     (data-hygiene evidence)
    ingestion   download, cache, calendar align (STEP A)
    features    returns, base-100, event mask   (STEP B)
    analysis    H1/H2/H3 tables and tests       (STEP C)
    robustness  placebo windows, per-season, CI (STEP C-bis)
    inference   HAC, calendar controls, Holm    (STEP C-ter)
    peers       H&M as a same-model control     (STEP C-quater)
    external    INE weddings and clothing sales (STEP C-quinquies)
    holdout     pre-registered out-of-sample    (STEP F)
    factors     Fama-French factors and GSCPI   (STEP G)
    panel       panel prices and returns        (STEP G)
    panel_tests panel studies A, B and C        (STEP G)
    sourcing    sourcing-evidence log validator (author input)
    i18n        dashboard text in en, es, de, nl
    viz         the four 300-DPI charts         (STEP D)

The package deliberately contains NO analysis logic of its own: `main.py`
orchestrates, these modules do the work, and the notebook imports the exact
same functions, so the memoria can never drift away from the executed code.
"""

from . import (  # noqa: F401
    analysis,
    audit,
    config,
    external,
    factors,
    features,
    holdout,
    i18n,
    inference,
    ingestion,
    panel,
    panel_tests,
    peers,
    robustness,
    sourcing,
)

__all__ = [
    "config", "audit", "ingestion", "features", "analysis", "robustness", "inference",
    "peers", "external", "holdout", "factors", "panel", "panel_tests", "sourcing", "i18n", "viz",
]


def __getattr__(name: str):
    """Import `viz` (and with it matplotlib) only when it is first used."""
    if name == "viz":
        import importlib

        return importlib.import_module(".viz", __name__)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
