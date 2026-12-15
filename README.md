# The Price of Calm

**English** · [Español](README.es.md) · [Deutsch](README.de.md)

![The Price of Calm: key results](presentation/infographic.en.png)

> **An ongoing project, not a finished one.** Four rounds are done; the open work is in
> [`KANBAN.md`](KANBAN.md). Read the [limits](#status-and-limits) before citing any number.
>
> **Cite.** Paper (preprint, not peer reviewed): <https://doi.org/10.5281/zenodo.24635861>. Code and data archive: <https://doi.org/10.5281/zenodo.24642247>. See [`CITATION.cff`](CITATION.cff).
>
> **External write-up.** [AI Quant Forge](https://aiquantforge.com/articles/the-price-of-calm-supply-chain-proximity-seasonality-and-risk-in-listed-fashion): automated summary with reviewer notes, not peer review.
> This is research, not investment advice. Nothing here is a recommendation to buy or sell any security.

A pre-registered test of a business story: *does near-shoring (Inditex/Zara) pay off in
returns or in calm, against cross-border ultra-fast fashion (Temu's owner, PDD)?*
Decision-science portfolio project: data pipeline, inference, pre-registration, tests, dashboard,
thesis draft. Exploratory Data Analysis project, Data Science Bootcamp, The Bridge.

## The answer

**One claim survives every round: Inditex is far calmer than Temu's owner (3.0x less volatile
in 2021-2024, 1.5x on unseen 2025-2026 data) and about 40% less idiosyncratically volatile
than comparable European fashion retailers.** There is no seasonal return premium (16 seasons),
the April volume spike is mostly Inditex's ex-dividend date, and Inditex is the only firm in the peer
set classified as mainly near-shored, so the data **cannot say that near-shoring is the reason**.

## How the claim was narrowed

| Round | What it did | Result |
|---|---|---|
| 1. First pass | Three hypotheses, 2021-2024, event windows | Calm and volume held; no alpha against Temu |
| 2. Stricter tests | HAC errors, market model, calendar controls, Holm correction | Alpha against the IBEX no longer significant (p = 0.063); April volume mostly the dividend date |
| 3. Holdout | 2025-2026 seasons, tests and expected outcomes committed before the data were downloaded | Only volatility confirmed (1.5x, p < 0.001) |
| 4. Panel | Ten firms, 2010-2026, Fama-French factors, two eras, supply-chain-pressure index | No seasonal premium; Inditex about 40% calmer than European peers |

**What did not hold.** The April-June return premium against the IBEX lost its significance in round 2 (Holm p = 0.063) and came out with the opposite sign in the holdout (-6.3 bps/day); the premium against Temu's owner was not supported; the panel finds no premium in the sector or in Inditex, and the signs flip between eras. Lower sensitivity to supply-chain pressure is suggestive (Holm p = 0.20), not confirmed, and the expectation that region explains the Temu gap (C1) was wrong. The full verdict table is in [`DEFENSE.md`](DEFENSE.md).

Open work is in [`PREREGISTRATION_V4.md`](PREREGISTRATION_V4.md): a draft protocol for a 30-50
firm cross-section. Its power calculation shows that the 15% equivalence margin first proposed
cannot be tested at that size.

## Where to read next

| File | Content |
|---|---|
| [`KANBAN.md`](KANBAN.md) | What is done and what is next |
| [`ARCHITECTURE.md`](ARCHITECTURE.md), [`WORKFLOW.md`](WORKFLOW.md) | How the repository is built and how a research round runs (CC BY 4.0, credit required for reuse) |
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
| [`src/app.py`](src/app.py) | Streamlit dashboard for business teams (English, Spanish, German, Dutch): the answer, calm, seasonality, evidence, limits |
| [`src/memoria.ipynb`](src/memoria.ipynb) | Executed report notebook (Spanish) |
| [`src/notebooks/01_sandbox.ipynb`](src/notebooks/01_sandbox.ipynb) | Sandbox notebook |
| [`src/data/`](src/data/) | CSVs with SHA-256 sums: factors, supply-chain index, INE, calendars, sourcing. The Yahoo Finance price files are **not** included; `make download` fetches them |
| [`tests/`](tests/) | Test suite; tests that need the Yahoo price files are skipped without them |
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
| [`CITATION.cff`](CITATION.cff), [`.zenodo.json`](.zenodo.json), [`LICENSE`](LICENSE), [`LICENSE-DOCS.md`](LICENSE-DOCS.md), [`DATA_NOTICE.md`](DATA_NOTICE.md) | MIT for code, CC BY 4.0 for documents, third-party data notice; [`CONTACT.md`](CONTACT.md): credit and how to reach the author |
| **Modules in `src/utils/`** | [`__init__.py`](src/utils/__init__.py); [`config`](src/utils/config.py) parameters, paths, palette; [`audit`](src/utils/audit.py) shape ledger and NaN guards; [`ingestion`](src/utils/ingestion.py) download, cache, calendar alignment; [`features`](src/utils/features.py) returns, base-100, event mask; [`analysis`](src/utils/analysis.py) H1, H2 and H3 tables and tests; [`robustness`](src/utils/robustness.py) placebo windows, per-season, intervals; [`inference`](src/utils/inference.py) HAC errors, calendar controls, Holm; [`peers`](src/utils/peers.py) H&M as a same-model control; [`external`](src/utils/external.py) INE weddings and clothing sales; [`holdout`](src/utils/holdout.py) pre-registered out-of-sample test; [`factors`](src/utils/factors.py) Fama-French factors and supply-chain index; [`panel`](src/utils/panel.py) panel prices and returns; [`panel_tests`](src/utils/panel_tests.py) panel studies A, B and C; [`sourcing`](src/utils/sourcing.py) sourcing-evidence log validator; [`i18n`](src/utils/i18n.py) dashboard text in four languages; [`viz`](src/utils/viz.py) the four 300-DPI charts |

## Reproduce

```bash
python -m venv .venv
source .venv/bin/activate            # Windows Git Bash: source .venv/Scripts/activate
python -m pip install -r requirements.txt     # exact versions: requirements-lock.txt
python src/main.py                   # downloads the Yahoo prices once (not in the repo), then runs
python src/main.py --offline         # later runs from the downloaded files (no network)
python -m pytest tests/ -q           # the test suite, about one minute
streamlit run src/app.py             # dashboard
python presentation/build.py         # decks and infographics in en, es, de
python thesis/build_pdf.py           # the thesis manuscript as one PDF (needs LibreOffice)
```

`make help` lists the shortcuts (`make analysis`, `make panel`, `make holdout`, `make test`,
`make lint`, `make deck`, `make verify-data`). The Yahoo Finance price files are not redistributed
(see [`DATA_NOTICE.md`](DATA_NOTICE.md)): `make download` fetches them, and `make verify-data` compares the files you have with the
recorded sums. Yahoo revises history, so a fresh download may differ slightly from the numbers above. Without the files, the tests
that need them are skipped.

## Status and limits

* Six seasons are few: against the IBEX a test can detect only a mean excess above about 10.5% per
  season (about 36% against PDD), and the observed +4.4% would need about 26 seasons. A null here
  rules out only larger effects. PDD is an imperfect Temu proxy.
* Near-shoring cannot be isolated with one near-shored firm. The sourcing log rests on
  qualitative statements in 2025 annual reports and was checked by the author and by Claude;
  nobody outside the project has reviewed the novelty claim.
* An AI assistant helped draft text and read source documents; the author made the decisions and reports checking the quotes.
* The thesis is a working draft, not a finished doctorate. See [`thesis/`](thesis/README.md).

## Conclusions

This study finds that Inditex exhibits substantially lower stock-return volatility than PDD Holdings, the owner of Temu. The difference is approximately threefold during 2021–2024 and remains at around 1.5 times in the unseen 2025–2026 data. Inditex also displays approximately 40% lower idiosyncratic volatility than comparable European fashion retailers. The persistence of these results across four rounds of increasingly stringent testing is consistent with Inditex's lower volatility being a real descriptive pattern, not an artefact of one specification. It does not show why.

However, the findings do not establish that near-shoring causes this greater stability. In an exploratory split made after seeing the data (not one of the registered tests), only approximately 48% of the volatility difference between Inditex and PDD appears specific to Inditex, suggesting that differences between the two types of businesses account for a substantial part of the observed gap. Furthermore, Inditex is the only firm in the comparison classified as mainly near-shored, preventing the independent effect of sourcing geography from being isolated.

The study also finds no evidence of a seasonal stock-return premium associated with the Spanish wedding season across the 16 seasons examined. The observed April trading-volume increase is largely explained by Inditex's ex-dividend date rather than a seasonal business effect. Nevertheless, the statistical power of the seasonal tests is limited, meaning that the absence of a detected premium should not be interpreted as definitive evidence that no such effect exists.

Overall, the evidence suggests that Inditex's financial-market profile is characterised more clearly by relative stability than by superior returns or a detectable seasonal advantage. This provides a useful starting point for examining whether geographically closer sourcing is associated with financial resilience, but it does not demonstrate that near-shoring itself creates shareholder value.

A more conclusive test would require a pre-registered cross-sectional study of approximately 30–50 listed retailers, incorporating a documented and comparable measure of sourcing proximity. Such research would help distinguish the effects of sourcing strategy from company-specific characteristics and industry differences.

The central conclusion is therefore that Inditex has been calmer than Temu's owner in this data, but whether near-shoring makes it calmer remains an open empirical question.

**What it is worth.** As new knowledge, little: the main result is descriptive, and the closest published work (Jain and Wu, 2023) already links import-based sourcing measures to returns. As a demonstration of method it is careful: two of the four rounds pre-registered, narrowed round by round, failures reported. Round one was not pre-registered.

The full current state of the thesis is in [`thesis/The_Price_of_Calm_thesis.pdf`](thesis/The_Price_of_Calm_thesis.pdf) (English, rebuilt with `make thesis-pdf`); open work is in [`KANBAN.md`](KANBAN.md).

MIT licence for the code ([`LICENSE`](LICENSE)), CC BY 4.0 for documents, slides and figures ([`LICENSE-DOCS.md`](LICENSE-DOCS.md)); credit the author and say hello ([`CONTACT.md`](CONTACT.md)); third-party data stays under its providers' terms ([`DATA_NOTICE.md`](DATA_NOTICE.md)) · Author: Michael Arman Partovifar
