# Pre-registration: the panel study (v3)

**Status:** registered before any price or volume of the new tickers, or any
pre-2021 price of Inditex, H&M or PDD, was downloaded. The git tag
`v3-preregistered` marks the commit that holds this document **and** the code
that will run it (`src/utils/panel.py`, `factors.py`, `panel_tests.py`). The
data is added in a later commit; check the order with
`git log --oneline -- src/data/panel/ PREREGISTRATION_PANEL.md`.

It continues [`PREREGISTRATION.md`](PREREGISTRATION.md) (v2), which tested the
original Zara-vs-Temu hypotheses out of sample. The answer there was narrow: only
H2 (Zara is calmer than Temu's owner) survived. This study asks the questions
that answer leaves open.

## 1. Why a second study

A single company pair over six seasons cannot support a general claim, cannot
separate near-shoring from anything else that differs between two companies, and
cannot say whether "Apr-Jun" is a Spanish effect or a fashion-sector effect.
Three weaknesses, three designs:

| Weakness | Design in this study |
|---|---|
| One pair, six seasons | A panel of listed fashion retailers and Chinese e-commerce ADRs, 2010-2026: up to 16 seasons for the long-listed firms |
| Is Apr-Jun Spanish, or sector-wide? | Calendar-time portfolios and a factor model (Study A) |
| Is the Zara-Temu volatility gap about the supply chain, or about being a Chinese ADR? | Compare Temu's owner with other Chinese e-commerce ADRs, and Inditex with other European fashion retailers (Study C) |
| No mechanism for "near-shoring" | Test the exposure it implies: sensitivity of returns to global supply-chain pressure (Study B) |

**What this study cannot do, in advance.** Inditex is the only listed large
European fashion retailer with mainly near-shored production. Any contrast
between Inditex and its peers therefore confounds near-shoring with everything
else that is specific to Inditex (vertical integration, inventory model,
management, size). The study tests *whether the exposure differences exist* and
whether alternative explanations (region, sector seasonality) are sufficient.
It does **not** claim that near-shoring causes any difference it finds.

## 2. What has and has not been seen

| Seen before registration | Not seen |
|---|---|
| ITX.MC, PDD, HM-B.ST prices and volumes, 2021-01-01 to 2026-10-30 (v1, v2 and the v2 holdout) | **Any** price or volume of NXT.L, ABF.L, ZAL.DE, ASC.L, BABA, JD, VIPS, at any date |
| | ITX.MC, HM-B.ST and PDD **before** 2021-01-01 |
| Fama-French factor files and the NY Fed GSCPI: only that they exist and their first and last rows | The relationship between any firm's return and any factor or the GSCPI |

Because of the first row, the sample is split into two eras (section 5) and a
result counts as confirmed only if it holds in both.

## 3. Universe (fixed now, from public knowledge, not from returns)

| Group | Tickers | Region factors | Note |
|---|---|---|---|
| **Target** | `ITX.MC` | Europe | Production mainly in Spain, Portugal, Morocco and Turkey (company annual reports) |
| **European fashion peers** | `HM-B.ST`, `NXT.L`, `ABF.L`, `ZAL.DE`, `ASC.L` | Europe | H&M, Next, Associated British Foods (owner of Primark; a conglomerate, flagged), Zalando and ASOS (online platforms, sourcing proximity not applicable). H&M, Next and Primark source mainly from Asia. |
| **Temu's owner** | `PDD` | North America | Nasdaq-listed |
| **Chinese e-commerce ADRs** | `BABA`, `JD`, `VIPS` | North America | Alibaba, JD.com, Vipshop |

The primary peer set is all five European peers, so no primary test depends on
my sourcing classification. Sensitivity runs use the sourcing-based subset
`HM-B.ST`, `NXT.L`, `ABF.L`, and leave one peer out at a time.

Excluded in advance and why: Burberry, Moncler and Richemont (luxury brands, a
different business); Primark on its own (not listed); Shein (not listed); Mango
(not listed); LPP (Poland is not in the Fama-French Europe region).

## 4. Data and processing

* **Window:** 2010-01-01 to 2026-09-30 (the Fama-French files end 2026-09-30).
* **Prices:** Yahoo Finance via `yfinance`, `auto_adjust=False`, `Adj Close`,
  exactly as in `ingestion.py`. Stored in `src/data/panel/`, never in
  `src/data/raw/` or `src/data/holdout/`, with SHA-256 sums.
* **Returns:** simple daily returns on each ticker's own exchange calendar. No
  forward-fill.
* **Synchronous-day rule:** a return on date *t* is used only if the ticker's
  previous price date equals the previous date in its region's factor calendar,
  so that a multi-day return is never regressed on a one-day factor.
* **Factors:** Kenneth French Data Library, daily, `Europe` for European tickers
  and `North_America` for the ADRs: Mkt-RF, SMB, HML, RF and the momentum factor
  (WML). Percent converted to decimals.
* **Supply-chain pressure:** NY Fed Global Supply Chain Pressure Index (GSCPI),
  monthly, frozen as downloaded on the download date. The index is revised over
  time, so this vintage is the one the study uses.
* **Factor model M:** `e_it = a_i + b1*MktRF + b2*SMB + b3*HML + b4*WML + eps`,
  with `e = r - RF`.

## 5. Eras and the confirmation rule

* **Era 1:** 2010-01-01 to 2020-12-31. Unseen for every ticker.
* **Era 2:** 2021-01-01 to 2026-09-30. Seen for ITX, HM and PDD.
* A test is **confirmed** only if it is significant after Holm on the full
  sample **and** its estimate has the same sign in both eras.

## 6. Study A: is Apr-Jun a sector effect or an Inditex effect?

Let `AJ_t = 1` on days in April, May or June. Let `P_t` be the equal-weighted
mean return of the European peers on days when at least three peers have a
valid return, and `D_t = r_ITX,t - P_t`.

| ID | Claim | Regression (Newey-West HAC, lags floor(4(n/100)^(2/9))) | Confirmed if |
|---|---|---|---|
| **A1** | European fashion retail has an Apr-Jun premium (sector seasonality) | `P - RF = a + g*AJ + factors` | `g > 0`, Holm p < 0.05, same sign in both eras |
| **A2** | Inditex has an Apr-Jun premium **over** its peers (the Spain / BBC claim) | `D = a + g*AJ + factors` | same |

All one-sided. Reported alongside: per-firm `g_i`; all 12 rolling three-month
windows (rank of Apr-Jun); the minimum detectable effect `MDE = 2.49 * SE`
(one-sided 5%, 80% power).

## 7. Study B: does near-shoring show up as lower exposure to supply-chain pressure?

Monthly data. `dG_t = GSCPI_t - GSCPI_{t-1}` (standard deviations). A firm's
monthly return is its month-end `Adj Close` over the previous month-end `Adj
Close`; a month with fewer than 15 price observations, for that firm or the
previous month, is dropped. Factors are compounded daily to months. `D_t` is
Inditex minus the equal-weighted mean of the European peers with a valid month
(at least three).

| ID | Claim | Regression (HAC, 3 lags) | Confirmed if |
|---|---|---|---|
| **B1** | Inditex's return is less hurt by rising supply-chain pressure than its peers' | `D = a + b*dG + factors` | `b > 0`, Holm p < 0.05, same sign in both eras |

Reported alongside: each firm's own `b_i` and the rank of Inditex among the six
European firms (the rank p-value floor is 1/6, which is the point); the
leave-one-peer-out and sourcing-subset versions.

## 8. Study C: is the Zara-Temu volatility gap about the business model or the region?

Idiosyncratic volatility `iv_i` is the annualised standard deviation of the
residual of model M, on the **common sample** (all dates on which every firm
in the comparison has a valid return).

| ID | Ratio | Decision rule (90% circular block-bootstrap interval, block 20 days, 2,000 draws, seed 42) |
|---|---|---|
| **C1** | `R1 = iv(PDD) / mean(iv(BABA), iv(JD), iv(VIPS))` | CI inside [0.75, 1.33]: **region explains the gap**. CI above 1.33: **Temu's owner is specifically more volatile**. Otherwise inconclusive. |
| **C2** | `R2 = iv(ITX) / mean(iv of the five European peers)` | CI below 1: **Inditex is calmer than its own peer group**. CI above 1: **more volatile**. Otherwise **no difference**. |

C1 and C2 are decision rules, not p-values, and are not in the Holm family.
The bootstrap resamples whole dates, so cross-firm correlation is kept; it does
not propagate error from estimating the factor loadings (a stated limitation).

## 9. Multiple testing

The confirmatory family is **{A1, A2, B1}**, Holm-corrected at 5%.
Everything else is secondary or descriptive and is labelled that way.

## 10. Expected outcomes, written now

* **A1:** positive, probably not significant after Holm (H&M showed +13 bps/day in 2021-2026).
* **A2:** not significant.
* **B1:** not significant. I do not know the sign.
* **C1:** CI inside [0.75, 1.33], so region explains most of the gap. This is the
  outcome that would weaken the near-shoring reading of H2.
* **C2:** `R2` below 1, but the interval may include 1.

If the data disagree, the data win.

## 11. What would change the conclusions

* A2 and B1 both confirmed: there **is** something specific to Inditex, in seasonality
  and in supply-chain exposure, that peers lack.
* C1 "region explains": H2 should be read as "Chinese e-commerce ADRs are volatile",
  not "cross-border logistics is volatile".
* C1 "Temu's owner is specifically more volatile": the original reading survives.

## 12. Not run, and why

An event study around the US de minimis tariff changes of 2025 was considered and
rejected: the announcements coincide with broad tariff news, there are two or
three treated firms, and the events cluster in time. Credible identification
would need an event set and a control group that this data does not provide. It
is listed as future work.

## 13. Deviations

Any change to the tests above after the panel data is downloaded must be listed
here, in a separate commit, with the reason. Results under the registered
specification are reported regardless.

No registered test, sample, control or decision rule was changed. One
exploratory analysis was **added** after the data were seen (section 14).

**2026-11-27, sourcing log.** The evidence log (`src/data/sourcing/`) was reviewed by
Claude (machine review) and then reviewed and verified by the author, by the author's statement. For **ASOS**
(ASC.L) the 2025 annual report names suppliers in the UK, Turkey, China, India and
Bangladesh and describes in-house own brands, so the class assumed in section 3,
`platform-not-applicable`, is **disputed** (assessed `mixed`). The registered tests do not
depend on this class: the primary peer set is unchanged, and `current_assumption` was not
edited. The Primark and Zalando proximity rows have no usable evidence and stay `todo`.
The sourcing-subset and leave-one-out checks (`panel_b_robustness.md`) were not re-run
because no class used in them changed.

## 14. Added after the data were seen (exploratory, outside the registered family)

C1 did not come out as expected (section 15), so one descriptive question was
added: *how much of the Zara-Temu volatility gap is specific to Temu's owner, how
much is shared with other Chinese e-commerce ADRs, and how much is Inditex being
calmer than comparable European retailers?* `volatility_decomposition` splits the
log gap in idiosyncratic volatility into those three parts on the dates common to
all ten firms. It has no standard errors and is not used for any verdict. It sits
in `panel_c_decomposition.md`, labelled exploratory.

## 15. Results (added after the panel ran)

Tables: [`panel_verdicts.md`](reports/tables/panel_verdicts.md),
[`panel_by_era.md`](reports/tables/panel_by_era.md),
[`panel_c.md`](reports/tables/panel_c.md),
[`panel_b_robustness.md`](reports/tables/panel_b_robustness.md),
[`panel_a_windows.md`](reports/tables/panel_a_windows.md),
[`panel_c_decomposition.md`](reports/tables/panel_c_decomposition.md).
Ten tickers, 2010-01-04 to 2026-09-29; Era 1 is 2010-2020 (unseen), Era 2 is 2021 on.

| ID | Expected | Result | Holm p | Era 1 / Era 2 | Verdict |
|---|---|---|---|---|---|
| A1 sector Apr-Jun premium | positive, not significant | +1.6 bps/day (SE 4.9) | 0.55 | +7.1 / -6.1 | Not confirmed |
| A2 Inditex Apr-Jun premium over peers | not significant | +3.4 bps/day (SE 5.7) | 0.55 | -4.1 / +15.8 | Not confirmed |
| B1 less exposed to supply-chain pressure | not significant, sign unknown | +173 bps per unit of dGSCPI (p = 0.067) | 0.20 | +27 / +265 | Not confirmed (right direction) |

| ID | Expected | Result | Decision |
|---|---|---|---|
| C1 Temu's owner vs Chinese e-commerce ADRs | CI inside [0.75, 1.33]: region explains | 1.36 [1.26, 1.45] | **Inconclusive**: not what I expected |
| C2 Inditex vs European peers | ratio below 1 | 0.61 [0.57, 0.64] | Calmer than its peer group |

Four of five expectations were right. The miss is C1.

**What it means.**

* **There is no Apr-Jun premium** in European fashion retail or specific to
  Inditex across 16 seasons. The estimates change sign between eras. With
  minimum detectable effects of 12-14 bps/day, the test cannot rule out a small
  effect, but it excludes the +13 bps/day that looked like an effect in 2021-2024.
* **Inditex is the least hurt of the six firms by rising supply-chain pressure**
  (rank 1 of 6; the rank p-value floor is 1/6). B1 is positive in every one of
  seven variants (+114 to +194) and in both eras, but never significant after
  correction, and the minimum detectable effect (287) is larger than the estimate.
  It is **suggestive, not confirmed**. Era 1 is nearly flat because the index barely
  moved before 2020.
* **The calm is Inditex's, not just Western.** Its idiosyncratic volatility is
  about 40% below its European peers'. So H2 is not only "Chinese ADRs are volatile".
* **Region does not explain the whole gap.** Temu's owner is about 36% more volatile
  than Alibaba, JD and Vipshop, with an interval that includes the registered
  equivalence band's edge but not its centre.
* **Exploratory split of the 2.8x gap:** 48% Inditex-specific, 27% PDD-specific, 25%
  region or sector.
* **No result identifies near-shoring.** Inditex is the only large near-shored listed
  retailer, so "Inditex-specific" covers near-shoring, vertical integration,
  inventory model and everything else about the company.

