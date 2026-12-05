# Workflow

How research moves from a question to a reported result. The structure it runs on is in [ARCHITECTURE.md](ARCHITECTURE.md).

## Local commands

```bash
make install-locked   # exact pinned versions (or `make install` for ranges)
make verify-data      # input files still match their recorded sums
make analysis         # full pipeline offline from the frozen CSVs
make test             # test suite
make lint             # ruff
make help             # every target
```

Other targets: `make holdout` and `make panel` (pre-registered runs), `make download` (refreshes the raw data, so sums change), `make deck`, `make thesis-pdf`, `make sourcing`, `make changelog`.

## Research cycle

1. **Write the question and the tests** in a `PREREGISTRATION*.md` file: hypotheses, windows, statistics, correction, and the expected outcome.
2. **Commit and tag it** before any data it applies to are downloaded.
3. **Download the data**, record checksums (`make checksums`), commit them.
4. **Run the registered tests** exactly as written (`make holdout`, `make panel`). If the code must change, change it in its own commit first.
5. **Report every verdict**, including failures, in `reports/tables/verdicts.md` and `DEFENSE.md`.
6. **Narrow the claim**: update the README, the thesis and the decks from the generated tables, not by hand.
7. **Open the next round** as a new pre-registration file. Never edit a past one.

## Change flow

1. Branch from the previous branch or `main`; one pull request per branch.
2. Commit with Conventional Commit messages (`feat`, `fix`, `docs`, `test`, `ci`, `chore`...). They feed `CHANGELOG.md`.
3. CI (`tests.yml`) runs lint and the tests on the locked environment, and the tests again on newest versions as a non-blocking warning.
4. Merge from the bottom of the branch stack up.
5. Update `KANBAN.md` when a card changes state.

## Releasing and citing

1. Update `CITATION.cff` and `.zenodo.json` (version, date).
2. Publish a GitHub release; Zenodo archives the code and gives a DOI.
3. The preprint and the code archive have separate DOIs, listed in the README and `KANBAN.md`.

## Reuse and credit

This workflow and its configuration are covered by the CC BY 4.0 clause in [LICENSE-DOCS.md](LICENSE-DOCS.md). If you adapt them, credit Michael Arman Partovifar, link to <https://github.com/mpartovifar/the-price-of-calm>, and say what you changed.
