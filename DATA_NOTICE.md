# Data notice

The frozen CSV files in `src/data/` come from third parties. They are kept in the repository so results
can be reproduced byte for byte (`make verify-data`). **The repository's PolyForm Noncommercial and CC BY-NC licences do
not cover them**, and each provider's own terms apply.

| Data | Where | Source | Notes |
|---|---|---|---|
| Daily prices and volumes | `src/data/raw/`, `src/data/holdout/`, `src/data/panel/panel_prices.csv` | Yahoo Finance, through the `yfinance` library | **Check Yahoo's terms before making the repository public.** They generally restrict redistribution of its data, and this repository stores frozen copies. If that is a problem, keep these files out of the public repository and let `make download` fetch them; reproducibility and the data-integrity tests then depend on a local download. |
| Fama-French factors (Europe, North America) | `src/data/panel/ff_*_daily.csv` | Kenneth R. French Data Library | Free for research; cite Fama and French (see `thesis/references.md`). |
| Global Supply Chain Pressure Index | `src/data/panel/gscpi_monthly.csv` | Federal Reserve Bank of New York | Public; cite Benigno, Di Giovanni, Groen and Noble (2022), Staff Report 1017. |
| Weddings and clothing sales | `src/data/raw/ine_*.csv` | Instituto Nacional de Estadística (Spain), public API | Public statistics; cite INE as the source. |
| Corporate calendars | `src/data/raw/*_corporate_calendar.csv` | Company-published results and dividend dates | Dates only, published in advance by the companies. |
| Sourcing quotations | `src/data/sourcing/sourcing_evidence.csv` | 2025 annual reports of six companies | Short quotations with their source; the reports remain the companies' property. |

This notice states what the author knows and is **not legal advice**. When in doubt, read each provider's
current terms.
