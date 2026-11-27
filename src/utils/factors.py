"""
factors.py
==========
Risk factors and the supply-chain pressure index for the panel study
(PREREGISTRATION_PANEL.md, sections 4, 6 and 7).

    * Kenneth French Data Library, daily: Mkt-RF, SMB, HML, RF and the momentum
      factor (WML), for the `Europe` and `North_America` regions.
    * NY Fed Global Supply Chain Pressure Index (GSCPI), monthly.

Both are downloaded once, frozen as CSV in src/data/panel/ with SHA-256 sums,
and read back from there. The GSCPI is revised by the NY Fed over time, so the
frozen file is the vintage the study uses.
"""

from __future__ import annotations

import io
import re
import urllib.request
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

FF_BASE = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp"
FF_FILES: dict[str, tuple[str, str]] = {
    "Europe": ("Europe_3_Factors_Daily_CSV.zip", "Europe_MOM_Factor_Daily_CSV.zip"),
    "North_America": (
        "North_America_3_Factors_Daily_CSV.zip",
        "North_America_MOM_Factor_Daily_CSV.zip",
    ),
}
GSCPI_URL = (
    "https://www.newyorkfed.org/medialibrary/research/interactives/gscpi/"
    "downloads/gscpi_data.xlsx"
)
FACTOR_COLUMNS = ["Mkt-RF", "SMB", "HML", "WML"]


# =============================================================================
# KENNETH FRENCH
# =============================================================================
def parse_french_csv(text: str) -> pd.DataFrame:
    """
    Parse one Data Library CSV into a frame indexed by date (values in PERCENT,
    as published). The files start with free text, then a header line such as
    ',Mkt-RF,SMB,HML,RF', then one row per day beginning with YYYYMMDD, then
    free text again. Missing values (-99.99) become NaN.
    """
    names: list[str] | None = None
    rows: list[list[str]] = []
    started = False
    for line in text.splitlines():
        stripped = line.strip()
        if re.match(r"^\d{8}\s*,", stripped):
            started = True
            rows.append([cell.strip() for cell in stripped.split(",")])
        elif started:
            break  # first non-data line after the table ends it
        elif stripped.startswith(",") and re.search(r"[A-Za-z]", stripped):
            names = [cell.strip() for cell in stripped.split(",")][1:]
    if not rows or not names:
        raise ValueError("Could not find a daily table in the French CSV")
    width = len(names)
    frame = pd.DataFrame(
        [[r[0], *r[1 : 1 + width]] for r in rows], columns=["Date", *names]
    )
    frame["Date"] = pd.to_datetime(frame["Date"], format="%Y%m%d")
    frame = frame.set_index("Date").astype(float)
    return frame.replace(-99.99, np.nan)


def _fetch(url: str) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": "research-script"})
    with urllib.request.urlopen(request, timeout=120) as response:
        return response.read()


def _read_zipped_csv(payload: bytes) -> str:
    with zipfile.ZipFile(io.BytesIO(payload)) as archive:
        name = next(n for n in archive.namelist() if n.lower().endswith(".csv"))
        return archive.read(name).decode("latin-1")


def download_factors(out_dir: Path) -> None:
    """Fetch both regions, join the momentum factor as WML, freeze as CSV."""
    out_dir.mkdir(parents=True, exist_ok=True)
    for region, (three, momentum) in FF_FILES.items():
        base = parse_french_csv(_read_zipped_csv(_fetch(f"{FF_BASE}/{three}")))
        mom = parse_french_csv(_read_zipped_csv(_fetch(f"{FF_BASE}/{momentum}")))
        mom.columns = ["WML"]
        joined = base.join(mom, how="inner")
        joined.to_csv(out_dir / f"ff_{region}_daily.csv", index_label="Date")
        print(f"  Factors cached -> ff_{region}_daily.csv ({len(joined)} days)")


def load_factors(region: str, directory: Path) -> pd.DataFrame:
    """Daily factors for a region as decimals (not percent), complete rows only."""
    frame = pd.read_csv(directory / f"ff_{region}_daily.csv", index_col="Date",
                        parse_dates=True)
    return (frame / 100.0).dropna()


# =============================================================================
# NY FED GSCPI
# =============================================================================
def download_gscpi(out_dir: Path) -> pd.Series:
    """Fetch the monthly GSCPI workbook and freeze it as Date,GSCPI."""
    out_dir.mkdir(parents=True, exist_ok=True)
    raw = pd.read_excel(io.BytesIO(_fetch(GSCPI_URL)), engine="calamine", header=None)
    frame = raw.iloc[:, :2].copy()
    frame.columns = ["Date", "GSCPI"]
    frame["Date"] = pd.to_datetime(frame["Date"], format="%d-%b-%Y", errors="coerce")
    frame["GSCPI"] = pd.to_numeric(frame["GSCPI"], errors="coerce")
    frame = frame.dropna().sort_values("Date")
    frame.to_csv(out_dir / "gscpi_monthly.csv", index=False, date_format="%Y-%m-%d")
    print(f"  GSCPI cached -> gscpi_monthly.csv ({len(frame)} months)")
    return frame.set_index("Date")["GSCPI"]


def load_gscpi(directory: Path) -> pd.Series:
    """GSCPI indexed by calendar month (PeriodIndex 'M')."""
    frame = pd.read_csv(directory / "gscpi_monthly.csv", parse_dates=["Date"])
    series = frame.set_index(frame["Date"].dt.to_period("M"))["GSCPI"]
    series.name = "GSCPI"
    return series
