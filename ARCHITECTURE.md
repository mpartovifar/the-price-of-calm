# Architecture

How this repository is built and why. The design is documented so that it can be understood, reused and credited: see [Reuse and credit](#reuse-and-credit). The way work is run is in [WORKFLOW.md](WORKFLOW.md).

## Design principles

1. **Frozen inputs, scripted outputs.** Every table and figure is produced by `src/main.py` from CSVs whose SHA-256 sums are recorded. The Yahoo Finance price files are not redistributed; `make verify-data` checks the files you have against the recorded sums.
2. **Pre-register, then look.** Tests and expected outcomes are written down and committed before the data they apply to are downloaded (holdout, panel, extension). The pre-registration files are not edited afterwards; changes go into a new file.
3. **Narrow the claim, do not defend it.** Each round adds stricter tests (HAC errors, Holm correction, holdout, panel). What fails is kept and reported in `DEFENSE.md`.
4. **One place for every number.** Tables are in `reports/tables/`, figures in `reports/figures/`, and the thesis, README and decks quote them from there.
5. **Say what the evidence cannot show.** Limits, threats to validity and the novelty check are documents in the repository, not footnotes.

## Data and analysis flow

```
src/data/raw, holdout, panel   (CSV + SHA256SUMS; Yahoo files fetched by `make download`)
        │
        ▼
src/main.py  (CLI: --offline, --holdout, --panel, --no-charts)
        │   uses src/utils/*  (ingestion → features → analysis / inference / robustness
        │                      → holdout / panel / panel_tests → viz)
        ▼
reports/tables, reports/figures ──► thesis/  ·  presentation/  ·  src/app.py  ·  README
        ▲
tests/test_project.py  (runs the pipeline offline and checks the results)
```

## Folder map

| Path | Role |
|---|---|
| `src/main.py` | Pipeline entry point |
| `src/utils/` | Modules, one per concern: `config`, `audit`, `ingestion`, `features`, `analysis`, `robustness`, `inference`, `peers`, `external`, `holdout`, `factors`, `panel`, `panel_tests`, `sourcing`, `i18n`, `viz` |
| `src/data/` | `raw`, `holdout`, `panel`, `processed`, `sourcing` (evidence log), each with recorded checksums where files are committed |
| `src/app.py` | Streamlit dashboard (English, Spanish, German, Dutch) |
| `src/memoria.ipynb`, `src/notebooks/` | Executed report notebook and sandbox |
| `tests/` | Test suite; tests that need the Yahoo files are skipped without them |
| `reports/` | Generated tables and figures |
| `thesis/` | Manuscript chapters, proposal folder, references, figure and PDF builders |
| `presentation/` | Deck and infographic builder (`build.py`, `content.py`) and outputs in en, es, de |
| `refrences/` | Literature notes, adopted decisions, conventions |
| `.github/workflows/` | CI |

Governance and research files at the top level: `PREREGISTRATION.md`, `PREREGISTRATION_PANEL.md`, `PREREGISTRATION_EXTENSION.md`, `PREREGISTRATION_V4.md`, `DEFENSE.md`, `KANBAN.md`, `CHANGELOG.md`, `CITATION.cff`, `.zenodo.json`, `CONTACT.md`, `DATA_NOTICE.md`, `LICENSE`, `LICENSE-DOCS.md`.

## Guards

| Guard | Where | What it stops |
|---|---|---|
| Recorded checksums | `SHA256SUMS` in each data folder, `make verify-data` | Silent changes to the input data |
| Offline mode | `--offline` | Results that depend on a live download |
| Shape and NaN checks | `src/utils/audit.py` | Rows lost or filled without notice |
| Pre-registration files | root `PREREGISTRATION*.md` | Choosing tests after seeing results |
| Multiple-testing control | `src/utils/inference.py` (HAC errors, Holm) | Spurious significance |
| Sourcing evidence log | `src/utils/sourcing.py`, `make sourcing-strict` | Unverified claims about where firms source |
| Locked environment | `requirements-lock.txt`, `make install-locked` | Results that change with library versions |
| CI | `.github/workflows/tests.yml` | Lint and tests on the locked environment (blocking) and on newest versions (warning only) |

## Configuration that shapes the structure

| File | Decision it encodes |
|---|---|
| `requirements.txt`, `requirements-lock.txt` | Ranges for use, exact versions for reproduction |
| `ruff.toml` | Lint rules for `src`, `tests`, `presentation`, `thesis` |
| `Makefile` | The public command set |
| `.changelog.cjs`, `.changelog-package.json` | Changelog sections from commit types |
| `CITATION.cff`, `.zenodo.json` | How to cite, and what Zenodo archives |

## Reuse and credit

The written architecture, workflow and configuration conventions are licensed under CC BY 4.0 (see [LICENSE-DOCS.md](LICENSE-DOCS.md)). If you base your own project on this design, credit Michael Arman Partovifar, link to <https://github.com/mpartovifar/the-price-of-calm>, and say what you changed. Code stays under MIT, see [LICENSE](LICENSE).
