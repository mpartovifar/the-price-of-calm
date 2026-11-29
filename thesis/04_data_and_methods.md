# 4. Data and methods

## 4.1 Data

| Data | Source | Frozen in |
|---|---|---|
| Case study prices and volume (ITX.MC, PDD, ^IBEX), 2021-01-01 to 2024-10-31 | Yahoo Finance via `yfinance`, `auto_adjust=False` | `src/data/raw/` |
| Out-of-sample prices (same tickers, H&M, OMXS30), 2024-11-01 to 2026-10-31 | same | `src/data/holdout/` |
| Panel prices, 10 tickers, 2010-01-04 to 2026-09-29 | same | `src/data/panel/` |
| Fama-French daily factors, Europe and North America | Kenneth French Data Library | `src/data/panel/` |
| Global Supply Chain Pressure Index (monthly) | Federal Reserve Bank of New York | `src/data/panel/` |
| Spanish marriages by month; clothing retail turnover index | INE (Spain), public API | `src/data/raw/` |
| Inditex results and ex-dividend dates | Yahoo Finance | `src/data/raw/` |

The Yahoo Finance price files (the first three rows) are not redistributed with the repository,
because Yahoo's terms restrict it; `make download` recreates them, and the SHA-256 sums of the
versions used here are recorded so that a download can be compared. Yahoo revises history, so a
fresh download may differ slightly. The other inputs are included as CSV with SHA-256 checksums,
and a test fails if any of them changes. Adjusted close is used, because Inditex's ex-dividend dates would otherwise
appear as spurious falls in price.

## 4.2 Returns and calendars

Daily simple returns are computed on each ticker's own exchange calendar. In the case
study, Madrid and New York calendars are aligned by forward-filling, with a mask that
repeats the volatility tests on genuine trading sessions only. In the panel, nothing
is forward-filled: a return is used only if it spans exactly one step of its region's
factor calendar (the *synchronous-day rule*), so a multi-day return across a local
holiday is never regressed on a one-day factor.

## 4.3 Models

**Case study (v1).** Welch and Wilcoxon tests on daily spreads; Levene's test for
variance equality; Welch and Mann-Whitney tests on volume.

**Case study (v2).** For firm *i* and the BBC dummy *AJ*:

> spread_t = a + g · AJ_t + e_t

with Newey-West (HAC) standard errors; a market model `r_ITX = a + g·AJ + b·r_IBEX`
with beta estimated; a log-volume regression

> log V_t = a + b · AJ_t + year effects + results-day, index-expiry and ex-dividend
> dummies + e_t

with a 21-lag HAC; and the squared-return differential `r_PDD² − r_ITX²` for H2.

**Panel (v3).** With the four-factor model *M*,

> e_it = a_i + b1·MktRF_t + b2·SMB_t + b3·HML_t + b4·WML_t + eps_it,  e = r − RF,

* **A1:** `(P_t − RF_t) = a + g·AJ_t + factors` where *P* is the equal-weighted
  European-peer portfolio; **A2:** `(r_ITX,t − P_t) = a + g·AJ_t + factors`.
* **B1:** monthly, `(r_ITX − mean peers) = a + b·ΔGSCPI + factors`, 3-lag HAC.
* **C1, C2:** the ratio of idiosyncratic volatilities (annualised residual standard
  deviation of *M*) on the dates common to every firm in the comparison, with a 90%
  circular block-bootstrap interval (blocks of 20 days, 2,000 draws, fixed seed).

Decision bands for C1 and C2 were registered in advance.

## 4.4 Inference

* **HAC errors** (Newey and West, 1987), lags `floor(4·(n/100)^(2/9))` for daily data.
* **Holm correction** over the confirmatory family: {H1a, H1b, H2, H3} in the
  out-of-sample test and {A1, A2, B1} in the panel, at 5%, one-sided.
* **Eras.** A panel result counts as confirmed only if it is significant after Holm
  **and** has the same sign in Era 1 (2010-2020, unseen) and Era 2 (2021 on).
* **Power.** The minimum detectable effect is `2.49 × SE` (one-sided 5% test, 80%
  power), reported next to every estimate.

## 4.5 Validation of the machinery

Before any real panel data was touched, each test was run on simulated markets with
effects of known size (an injected April-June premium, a sensitivity to the supply-chain
index, volatility scales). The tests check that each estimator recovers the true effect
within three standard errors, stays quiet when there is none, and that the full pipeline
runs from files on disk in the real formats (`tests/test_project.py`, class `TestPanel`).
