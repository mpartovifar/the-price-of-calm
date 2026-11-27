# Appendix: reproducibility and the pre-registration trail

## A. Reproduce everything

```bash
make install-locked   # exact pinned versions
make analysis         # case study v1 and v2, from frozen data, no network
make holdout          # the pre-registered out-of-sample test
make panel            # the pre-registered panel study
make test             # 239 tests, including simulated-market checks
make verify-data      # SHA-256 sums of every frozen input
```

## B. Audit the order of events

```bash
git log --oneline -- src/data/holdout/ PREREGISTRATION.md
git log --oneline -- src/data/panel/ PREREGISTRATION_PANEL.md
git tag -n1 v2-preregistered v3-preregistered
```

## C. Map from claim to evidence

| Claim | Table |
|---|---|
| v1 scorecard | `reports/tables/verdicts.md` |
| v2 scorecard | `reports/tables/verdicts_v2.md`, `inference_*.md` |
| H&M and INE controls | `peer_*.md`, `external_*.md` |
| Out-of-sample | `holdout_*.md` |
| Panel confirmatory family | `panel_verdicts.md`, `panel_by_era.md` |
| Panel robustness | `panel_b_robustness.md`, `panel_a_windows.md`, `panel_a_firms.md` |
| Volatility ratios and decomposition | `panel_c.md`, `panel_c_vols.md`, `panel_c_decomposition.md` |

## D. Deviations log

* v2: none to the registered tests (a reproduction command in `PREREGISTRATION.md`
  was corrected).
* v3: no registered test changed. One exploratory analysis (the volatility
  decomposition) was added after the data were seen and is labelled as such.
