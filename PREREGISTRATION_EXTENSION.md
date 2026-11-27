# Pre-registration: extension of the out-of-sample test to the 2027 and 2028 seasons

**Status:** registered before any price or volume after 2026-10-31 exists or has been downloaded.
The git tag `prereg-extension-2027` marks the commit that contains this document. Drafted by the
assistant from the rules of `PREREGISTRATION.md`; it takes effect when the author tags it.

## 1. Why

Six seasons detect only a mean seasonal excess above about 10.5% per season against the IBEX
(about 36% against PDD); the observed +4.4% would need about 26 seasons. Two more seasons lower
the detectable size only to about 8.7% (IBEX) and 29.6% (PDD), so this extension **cannot settle**
the seasonal question. It is cheap, it adds data nobody has seen, and it is registered so that
the rules cannot change after the data arrive.

## 2. What is fixed

* **Sample:** the same five tickers (ITX.MC, PDD, ^IBEX, HM-B.ST, ^OMX), same download
  parameters (`auto_adjust=False`), same alignment, returns and genuine-session mask.
* **Window:** 2026-11-01 to 2028-10-31; seasons April to June 2027 and April to June 2028.
  Nothing after 2026-10-31 has been seen.
* **Tests:** the four confirmatory tests of `PREREGISTRATION.md` section 4 (H1a, H1b, H2, H3),
  one-sided, alpha = 0.05, Holm across the four, computed by the same functions
  (`inference.confirmatory_family`) with the calendar controls unchanged.
* **Pooled test:** after the extension, the season-level test on all eight seasons, reported next to
  its minimum detectable effect from `inference_season_power`.

## 3. Expected outcomes (written before the data)

H1a and H1b: not confirmed. H3: not confirmed. H2: confirmed. These repeat the outcomes of the
2025-2026 holdout, so a different result would be informative.

## 4. Decision rules

As in `PREREGISTRATION.md`: a hypothesis is *confirmed* only if its Holm-adjusted p-value is below
0.05; otherwise it is *not confirmed*, and the pooled estimate and its interval are reported either
way. A null result is described as ruling out only effects larger than the stated minimum detectable
size.

## 5. Not yet done

* The holdout runner takes its dates from `cfg.HOLDOUT_START` and `cfg.HOLDOUT_END`. It must be
  generalised to a second window **in a separate commit before any new data are downloaded**.
* The 2027 data cannot be downloaded before July 2027, and the 2028 data not before July 2028.

## 6. Deviations

None yet. Any change after tagging is listed here, in a separate commit, with the reason.
