# Data notice

The CSV files in `src/data/` come from third parties. **The repository's MIT and CC BY licences do not
cover them**, and each provider's own terms apply. The Yahoo Finance price files are **not redistributed**
(see the first row); their SHA-256 sums stay in the `SHA256SUMS` files so a download can be compared.

| Data | Where | Source | Notes |
|---|---|---|---|
| Daily prices and volumes | `src/data/raw/`, `src/data/holdout/`, `src/data/panel/panel_prices.csv`, and the files derived from them in `src/data/processed/` | Yahoo Finance, through the `yfinance` library | **Not included in the repository.** Yahoo's terms restrict reproducing and distributing its content and collecting data by automated means without permission, and they offer no research exception that this repository could rely on. `make download` fetches the files for your own use under Yahoo's terms. A fresh download may differ from the numbers in the paper, because Yahoo revises history. Earlier versions of this repository contained these files; on 2026-11-28 they were removed from every commit (see the history note in the thesis appendix). |
| Fama-French factors (Europe, North America) | `src/data/panel/ff_*_daily.csv` | Kenneth R. French Data Library | Free for research; cite Fama and French (see `thesis/references.md`). |
| Global Supply Chain Pressure Index | `src/data/panel/gscpi_monthly.csv` | Federal Reserve Bank of New York | Public; cite Benigno, Di Giovanni, Groen and Noble (2022), Staff Report 1017. |
| Weddings and clothing sales | `src/data/raw/ine_*.csv` | Instituto Nacional de Estadística (Spain), public API | Public statistics; cite INE as the source. |
| Corporate calendars | `src/data/raw/*_corporate_calendar.csv` | Company-published results and dividend dates | Dates only, published in advance by the companies. |
| Sourcing quotations | `src/data/sourcing/sourcing_evidence.csv` | 2025 annual reports of six companies | Short quotations with their source; the reports remain the companies' property. |

**About `yfinance`.** The library is open source (Apache 2.0) and covers the code only, not the data it fetches. Its own notice says it "uses Yahoo's publicly available APIs, and is intended for research and educational purposes", tells users to read Yahoo's terms "for details on your rights to use the actual data downloaded", and adds that "the Yahoo! finance API is intended for personal use only". That is why `make download` is meant for your own use and the files are not redistributed here.

This notice states what the author knows and is **not legal advice**. When in doubt, read each provider's
current terms.
