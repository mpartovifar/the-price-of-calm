# Pre-registration: out-of-sample test of H1–H3

**Status:** registered before any holdout price or volume was downloaded.
The git tag `v2-preregistered` marks the commit that contains this document
and the code that will run it (`src/utils/holdout.py`). The holdout data is
added in a **later** commit, so the order can be checked with
`git log --follow src/data/holdout/`.

## 1. Why a holdout

Every test in the exploration sample (2021-01-01 to 2024-10-31) was built
while looking at that same data. The ex-dividend window width, the HAC
bandwidth for volume, the controls in the H3 model and the choice of H&M as a
peer were all chosen after seeing it. Even with honest reporting, p-values from
a sample that informed the choices are optimistic. A sample that played no part
in any choice is the only clean test.

## 2. What has and has not been seen

| Seen before registration | Not seen |
|---|---|
| All prices and volumes for ITX.MC, PDD, ^IBEX, HM-B.ST, ^OMX up to 2024-10-31 | **Any** price or volume for these tickers on or after 2024-11-01 |
| Inditex results and ex-dividend **dates** through 2026 (published in advance, already in `itx_corporate_calendar.csv`) | Any market reaction to those events after 2024-10-31 |
| INE marriages through 2025 and INE clothing sales through 2026-09 (real-economy data, not market data) | |

## 3. Holdout sample

* **Dates:** 2024-11-01 to 2026-10-31 (`cfg.HOLDOUT_START`, `cfg.HOLDOUT_END`).
* **BBC seasons:** Apr–Jun 2025 and Apr–Jun 2026. Both are in the Temu era.
* **Data:** same five tickers, same `yf.download` parameters
  (`auto_adjust=False`), stored in `src/data/holdout/`, never in `src/data/raw/`.
* **Processing:** same calendar alignment, returns and genuine-session mask as
  the exploration pipeline. No new cleaning rules.
* **Calendar controls:** the cached `itx_corporate_calendar.csv`, unchanged.

## 4. Primary tests (one confirmatory family, Holm-corrected)

All one-sided, α = 0.05, Holm step-down across the four tests, computed by the
same functions as v2 (`inference.confirmatory_family`).

| ID | Claim | Test | Confirmed if |
|---|---|---|---|
| H1a | Inditex beats the IBEX in Apr–Jun | Mean of r_ITX − r_IBEX on Apr–Jun days, Newey-West HAC | estimate > 0 and Holm p < 0.05 |
| H1b | Inditex beats PDD in Apr–Jun | Mean of r_ITX − r_PDD on Apr–Jun days, Newey-West HAC | estimate > 0 and Holm p < 0.05 |
| H2 | PDD is more volatile than Inditex | Mean of r_PDD² − r_ITX² on sessions both genuinely traded, HAC | vol ratio > 1 and Holm p < 0.05 |
| H3 | Inditex volume is higher in Apr–Jun net of its corporate calendar | Log volume on Apr–Jun dummy + year effects + results (0..+2), index expiry, ex-dividend (−10..+10) dummies, HAC 21 lags | uplift > 0 and Holm p < 0.05 |

Any other outcome is reported as **NOT CONFIRMED**, with the direction stated.

## 5. Secondary tests (reported, not in the family, no correction)

| ID | Question | Test |
|---|---|---|
| S1 | Is there a Spain-specific Apr–Jun component? | Mean of (r_ITX − r_IBEX) − (r_HM − r_OMX) on Apr–Jun days both exchanges traded, HAC |
| S2 | Does the INE wedding peak (May–Jul) show excess return? | Mean of r_ITX − r_IBEX on May–Jul days, HAC |
| S3 | Is there a Spain-specific May–Jul component? | As S1, on May–Jul days |

May–Jul comes from INE marriage statistics (the 3-month window with the most
weddings), not from any price series.

Season-level analysis: per-season compounded excess for 2025 and 2026, then a
one-sample t-test and power calculation over all six seasons (2021–2026) and
over the four Temu-era seasons (2023–2026).

## 6. Expected outcomes, written down now

Based on the exploration sample, the analyst expects:

* **H1a:** positive, probably **not** significant after Holm (exploration Holm p = 0.063).
* **H1b:** **not** confirmed (exploration estimate negative).
* **H2:** **confirmed** (exploration z = 4.5, also on weekly returns).
* **H3:** **not** confirmed (exploration +10%, Holm p = 0.10).
* **S1, S3:** no Spain-specific component (exploration DiD −1.5 bps/day).

If the holdout disagrees with these expectations, the holdout wins.

## 7. What would change the project's conclusions

* H1a and S1 both confirmed → there **is** a Spain-specific spring effect, and
  the "fashion-sector seasonality" reading must be revised.
* H3 confirmed → the Apr–Jun volume buildup survives the dividend control
  out of sample, and "not established" becomes "supported".
* H2 not confirmed → the project's main conclusion ("near-shoring is paid for
  in the absence of shocks") loses its only robust support.

## 8. Deviations

Any change to the tests above after the holdout data is downloaded must be
listed here, in a separate commit, with the reason. Results under the original
specification are reported regardless.

*None so far.*

## 9. How to run

```bash
make holdout                                   # from the frozen CSVs
python src/main.py --offline --download-holdout  # first time only: downloads src/data/holdout/
```
