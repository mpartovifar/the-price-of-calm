# Research proposal (draft for a supervisor)

**Working title.** Does sourcing proximity show up in the equity risk of fashion retailers?
A pre-registered cross-section.

**Author.** Michael Arman Partovifar   **Affiliation.** [AUTHOR TO FILL]   **Date.** [AUTHOR TO FILL]

## 1. The problem

A common business story says that producing close to your markets makes a retailer more
resilient: Zara's near-shored model, against long-distance Asian sourcing, is the usual
example. Whether that resilience is visible in **share-price risk** is an empirical
question with little direct evidence for fashion retail.

## 2. Where it sits in the literature, and the gap

A web search (see [NOVELTY_CHECK.md](NOVELTY_CHECK.md); results not yet read) found an
active literature on supply-chain disruptions and returns, on global sourcing and returns,
and on reshoring announcements. It also found a paper reporting that firms with
**nearby** suppliers show **higher** measured supply-chain risk, which cuts against the
naive prediction. I found no study that relates **a documented proximity measure** to
**return risk across a set of fashion retailers**, but that is a search result, not proof.

**Contribution claim.** [AUTHOR TO WRITE, AFTER THE LITERATURE CHECK AND WITH THE
SUPERVISOR. Keep it narrower than the evidence allows.]

## 3. Research questions

1. Is a retailer's sourcing proximity associated with lower **idiosyncratic volatility**?
2. Is it associated with lower **sensitivity to global supply-chain pressure** (NY Fed GSCPI)?
3. Do shocks that hit long supply chains (for example the 2021 Asian lockdowns or the
   Red Sea disruption) hurt distant sourcers more, **conditional on proximity**?

## 4. Design and identification

* **Sample.** 30-50 listed apparel, footwear and home retailers across several countries,
  replacing the current ten tickers, so that proximity varies across many firms and not one.
* **Proximity measure.** A score from primary sources (annual reports, supplier lists),
  logged with page references in an evidence file that a validator checks. The definition
  is fixed before any source is read.
* **Estimation.** Factor-adjusted idiosyncratic volatility and exposure to the GSCPI,
  with exposure to specific shocks interacted with proximity. Dependence-robust errors,
  two non-overlapping eras, a Holm-corrected confirmatory family.
* **Identification, honestly.** Cross-sectional variation in proximity is not randomised.
  Size, vertical integration and business model are confounders; shocks with differential
  exposure and within-firm changes in sourcing mix are the best available variation. I do
  not expect to claim causality.
* **Power.** Minimum detectable effects are computed before downloading, and equivalence
  tests with a pre-registered smallest effect of interest make a null informative.
* **Pre-registration.** Tests, universe, decision rules and expected outcomes are committed
  and tagged before the data, as in the pilot.

## 5. What already exists

A pilot, fully reproducible (197 tests, frozen checksummed data, tagged pre-registrations):

* One firm pair, then a ten-ticker panel over 2010-2026 with two eras.
* **No April-June return premium**, in the sector or in Inditex, across 16 seasons.
* Inditex is about 40% less idiosyncratically volatile than European fashion peers, and
  the least exposed of six to supply-chain pressure, but **not significantly** (Holm p = 0.20).
* Of the 2.8x Zara-Temu volatility gap, an exploratory split gives 48% Inditex-specific,
  27% Temu's owner and 25% region or sector.
* **One expectation was wrong** (a region effect for Temu's owner), and is reported.

The pilot also shows what the design cannot do: with one near-shored firm, nothing can be
attributed to near-shoring. That is the reason for the wider sample.

## 6. Risks

| Risk | Mitigation |
|---|---|
| The literature check finds the question is already answered | Narrow to the fashion niche, or change the outcome (risk, not returns) |
| Proximity data is hard to collect | Start with firms that publish supplier lists; use Open Supply Hub as a cross-check |
| Low power persists | Equivalence tests, more firms, a longer window, a pooled design |
| Proximity raises measured risk, not lowers it | That is a finding; the design should allow either sign |
| No causal design is credible | Frame as a pre-registered descriptive study with an honest limits section |

## 7. Timeline (months, indicative)

| Months | Work |
|---|---|
| 1-2 | Literature search and reading; refine the question with the supervisor |
| 2-4 | Sample and proximity data; evidence log |
| 4-5 | Pre-registration (v4) with power and equivalence tests; commit and tag |
| 5-6 | Download and run; robustness |
| 6-9 | Write up; seek feedback and a venue |

## 8. What I am asking

1. Is the question worth a thesis, or a chapter? In which field does it belong?
2. Which literature am I missing?
3. Which identification route is credible enough?
4. What data access is realistic (supply-chain databases)?
5. Is a registered-report route worth considering?
