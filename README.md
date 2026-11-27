# The Price of Calm

**English** · [Español](README.es.md) · [Deutsch](README.de.md)

![The Price of Calm: key results](presentation/infographic.en.png)

> **An ongoing project, not a finished one.** Four rounds are done; the open work is in
> [`KANBAN.md`](KANBAN.md). Read the [limits](#status-and-limits) before citing any number.

A pre-registered test of a business story: *does near-shoring (Inditex/Zara) pay off in
returns or in calm, against cross-border ultra-fast fashion (Temu's owner, PDD)?*
Decision-science portfolio project: data pipeline, inference, pre-registration, tests, dashboard,
thesis draft. Exploratory Data Analysis project, Data Science Bootcamp, The Bridge.

## The answer

**One claim survives every round: Inditex is far calmer than Temu's owner (3.0x less volatile
in 2021-2024, 1.5x on unseen 2025-2026 data) and about 40% less idiosyncratically volatile
than comparable European fashion retailers.** There is no seasonal return premium (16 seasons),
the April volume spike is mostly Inditex's ex-dividend date, and Inditex is the only large
near-shored listed retailer, so the data **cannot say that near-shoring is the reason**.

## How the claim was narrowed

| Round | What it did | Result |
|---|---|---|
| 1. First pass | Three hypotheses, 2021-2024, event windows | Calm and volume held; no alpha against Temu |
| 2. Stricter tests | HAC errors, market model, calendar controls, Holm correction | Alpha against the IBEX no longer significant (p = 0.063); April volume mostly the dividend date |
| 3. Holdout | 2025-2026 seasons, tests and expected outcomes committed before the data were downloaded | Only volatility confirmed (1.5x, p < 0.001) |
| 4. Panel | Ten firms, 2010-2026, Fama-French factors, two eras, supply-chain-pressure index | No seasonal premium; Inditex about 40% calmer than European peers |

Open work is in [`PREREGISTRATION_V4.md`](PREREGISTRATION_V4.md): a draft protocol for a 30-50
firm cross-section. Its power calculation shows that the 15% equivalence margin first proposed
cannot be tested at that size.

## Where to read next

| File | Content |
|---|---|
| [`KANBAN.md`](KANBAN.md) | What is done and what is next |
| [`DEFENSE.md`](DEFENSE.md) | Scorecard, threats to validity, hard questions |
| [`thesis/The_Price_of_Calm_thesis.pdf`](thesis/The_Price_of_Calm_thesis.pdf) | The manuscript so far, as one PDF |
| [`thesis/`](thesis/README.md) | Manuscript chapters, literature notes, novelty check, adopted decisions, [draft sample list](thesis/proposal/SAMPLE_LIST_DRAFT.md) |
| [`PREREGISTRATION.md`](PREREGISTRATION.md), [`PREREGISTRATION_PANEL.md`](PREREGISTRATION_PANEL.md), [`PREREGISTRATION_EXTENSION.md`](PREREGISTRATION_EXTENSION.md) | Holdout, panel and the 2027-2028 extension, fixed before their data |
| [`reports/`](reports/) | Every table and figure behind the numbers above, e.g. [`verdicts.md`](reports/tables/verdicts.md) |
| [`presentation/`](presentation/) | Slide decks (English, Spanish, German), built from `content.py` |
| [`src/data/sourcing/`](src/data/sourcing/README.md) | Evidence log for each firm's sourcing model |
| [`CHANGELOG.md`](CHANGELOG.md), [`Makefile`](Makefile), [`requirements.txt`](requirements.txt), [`tests/`](tests/), [`.github/workflows/`](.github/workflows/tests.yml) | History, commands, dependencies, tests and CI |

## Repository map

Every file and folder is reachable from here (data, reports and thesis chapters through their folders).

| Path | Content |
|---|---|
| [`src/main.py`](src/main.py) | Pipeline (CLI): ingest, features, tests, charts, verdicts |
| [`src/app.py`](src/app.py) | Streamlit dashboard for business teams (English): the answer, calm, seasonality, evidence, limits |
| [`src/memoria.ipynb`](src/memoria.ipynb) | Executed report notebook (Spanish) |
| [`src/notebooks/01_sandbox.ipynb`](src/notebooks/01_sandbox.ipynb) | Sandbox notebook |
| [`src/data/`](src/data/) | Frozen, checksummed CSVs: raw, holdout, panel, processed, sourcing |
| [`tests/`](tests/) | Test suite, no network needed |
| [`reports/`](reports/) | Generated tables and figures |
| [`thesis/`](thesis/) | Manuscript chapters, proposal folder, references, PDF builder |
| [`thesis/tools/check_references.py`](thesis/tools/check_references.py) | Checks the references against Crossref |
| [`presentation/`](presentation/) | Deck and infographic builders and the three infographics |
| [`Makefile`](Makefile) | Shortcuts: `make help` |
| [`requirements.txt`](requirements.txt) | Dependency ranges |
| [`requirements-lock.txt`](requirements-lock.txt) | Exact verified versions |
| [`ruff.toml`](ruff.toml) | Lint rules |
| [`.github/workflows/tests.yml`](.github/workflows/tests.yml) | CI: lint and tests on every push |
| [`.changelog.cjs`](.changelog.cjs) | Changelog generator settings |
| [`.changelog-package.json`](.changelog-package.json) | Changelog generator package file |
| [`.gitignore`](.gitignore) | Files kept out of git |
| [`LICENSE`](LICENSE) | MIT licence |
| **Modules in `src/utils/`** | [`__init__.py`](src/utils/__init__.py); [`config`](src/utils/config.py) parameters, paths, palette; [`audit`](src/utils/audit.py) shape ledger and NaN guards; [`ingestion`](src/utils/ingestion.py) download, cache, calendar alignment; [`features`](src/utils/features.py) returns, base-100, event mask; [`analysis`](src/utils/analysis.py) H1, H2 and H3 tables and tests; [`robustness`](src/utils/robustness.py) placebo windows, per-season, intervals; [`inference`](src/utils/inference.py) HAC errors, calendar controls, Holm; [`peers`](src/utils/peers.py) H&M as a same-model control; [`external`](src/utils/external.py) INE weddings and clothing sales; [`holdout`](src/utils/holdout.py) pre-registered out-of-sample test; [`factors`](src/utils/factors.py) Fama-French factors and supply-chain index; [`panel`](src/utils/panel.py) panel prices and returns; [`panel_tests`](src/utils/panel_tests.py) panel studies A, B and C; [`sourcing`](src/utils/sourcing.py) sourcing-evidence log validator; [`viz`](src/utils/viz.py) the four 300-DPI charts |

## Reproduce

```bash
python -m venv .venv
source .venv/bin/activate            # Windows Git Bash: source .venv/Scripts/activate
python -m pip install -r requirements.txt     # exact versions: requirements-lock.txt
python src/main.py --offline         # full pipeline from the frozen data (no network)
python -m pytest tests/ -q           # the test suite, about one minute
streamlit run src/app.py             # dashboard
python presentation/build.py         # decks and infographics in en, es, de
python thesis/build_pdf.py           # the thesis manuscript as one PDF (needs LibreOffice)
```

`make help` lists the shortcuts (`make analysis`, `make panel`, `make holdout`, `make test`,
`make lint`, `make deck`, `make verify-data`). A test fails if any frozen CSV changes, because
Yahoo Finance revises history; the numbers above trace to the exact bytes in the repository.

## Status and limits

* Six seasons are few: against the IBEX a test can detect only a mean excess above about 10.5% per
  season (about 36% against PDD), and the observed +4.4% would need about 26 seasons. A null here
  rules out only larger effects. PDD is an imperfect Temu proxy.
* Near-shoring cannot be isolated with one near-shored firm. The sourcing log rests on
  qualitative statements in 2025 annual reports and was checked by the author and by Claude;
  nobody outside the project has reviewed the novelty claim.
* The thesis is a working draft, not a finished doctorate. See [`thesis/`](thesis/README.md).

## Conclusions

1. **What holds.** Inditex is far calmer than Temu's owner (3.0x in 2021-2024, 1.5x on unseen data) and about 40% less idiosyncratically volatile than European peers. It survived four rounds of stricter testing. It is largely a difference between kinds of company: only about 48% of the Zara-Temu gap is specific to Inditex.
2. **What does not.** The business story that near-shoring is rewarded in the Spanish wedding season fails: no seasonal return premium in 16 seasons, and April's volume spike is mostly a dividend date.
3. **What the data cannot say.** Why Inditex is calm. It is the only large near-shored listed retailer, so near-shoring cannot be separated from everything else about the company.
4. **How far to trust it.** Six seasons detect only effects above about 10.5% per season against the IBEX, so the nulls are weak evidence; the sourcing log and the novelty claim have had no outside review.
5. **What would settle it.** A pre-registered cross-section of 30-50 listed retailers with a documented sourcing measure ([`PREREGISTRATION_V4.md`](PREREGISTRATION_V4.md)), after an outside reader has seen the claim. Progress is in [`KANBAN.md`](KANBAN.md).
6. **What it is worth.** As new knowledge, little: the main result is descriptive and close to what one would expect, and the closest published work (Jain and Wu, 2023) already links import-based sourcing measures to returns. As a demonstration of method it is strong: pre-registered, narrowed round by round, failures reported, with two useful by-products, namely that a 30-50 firm study cannot test a 15% equivalence margin and that firms choose proximity when risk rises.

The contribution is a transparent, reproducible test of a business story, not a proof about near-shoring.

MIT licence · Author: Michael Arman Partovifar
