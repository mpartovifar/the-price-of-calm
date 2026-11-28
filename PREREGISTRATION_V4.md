# Pre-registration v4 (draft protocol): sourcing proximity and equity risk, cross-section

**Status: DRAFT, not registered.** It becomes a pre-registration only when it is committed
and tagged **before** any return data for the new sample is downloaded. No data for this
sample has been downloaded. Three inputs are still open (section 10), so no tag has been
created. Written 2026-11-27 by the assistant on the author's instruction, from the
author's adopted decisions (`thesis/proposal/DECISIONS.md`). The author has not reviewed
it line by line.

## 1. Question

Among listed apparel, footwear and home retailers, is **sourcing proximity** associated
with lower **idiosyncratic volatility**? The design cannot show that proximity *causes*
lower risk (section 9).

## 2. Measure of proximity (from the adopted decisions)

Share of production volume made in Europe (including the UK), Turkey, Morocco, Tunisia,
Egypt and Algeria. Fallbacks, in order: share of units or purchase value; share of tier-1
factories; a qualitative class with no number reported. Tier-1 production only. Latest
fiscal year. Classes: `near-shored` at 50% or more, `mixed` from 20% to under 50%,
`asia-dominant` under 20%; a platform class where third-party brands or marketplace sales
are the majority. A continuous share is kept next to the class wherever one exists.

**Known problem.** The six 2025 annual reports checked so far publish **no** regional
percentage, only qualitative statements. If that holds for most of the sample, only the
class (ordered 0, 1, 2) can be used, not a continuous share.

## 3. Sample

30 to 50 listed apparel, footwear and home retailers in several countries, fixed **before**
return data are downloaded, from a list written from public sources. Firms with no usable
sourcing disclosure are excluded and counted. The exclusion count and a table of excluded
firms are reported, because disclosure itself may correlate with risk.

## 4. Outcome

Annualised idiosyncratic volatility: the standard deviation of daily residuals from the
panel study's four-factor model (`PREREGISTRATION_PANEL.md`, section 4), over the most
recent four years of daily returns, in log. Secondary: exposure to the Global Supply Chain
Pressure Index, as in the panel study. Returns are not an outcome.

## 5. Primary test and controls

Regress log idiosyncratic volatility on the proximity class (or share) with controls: log
market value, leverage, firm age, listing country fixed effects, and a business-model
indicator. Standard errors clustered by country. One primary hypothesis: the proximity
coefficient is negative. Secondary tests are labelled as such and corrected with Holm.

## 6. Equivalence test and power (computed, not assumed)

The adopted decisions left a placeholder of 15% as the margin for "no meaningful effect".
**That margin is not testable with this design.** For a two-group comparison of near-shored
against other firms, with a cross-sectional standard deviation of log volatility of 0.35
(an assumption, not a measured value) and 8 to 12 near-shored firms out of 40:

| Firms (near-shored) | Smallest difference detectable at 80% power | Power to show equivalence within 15% | Power to show equivalence within 40% |
|---|---|---|---|
| 30 (8) | about 50% | 0% | 51% |
| 40 (8) | about 47% | 0% | 57% |
| 40 (12) | about 40% | 0% | 75% |
| 50 (12) | about 38% | 3% | 79% |

Calculation: normal approximation, 5% two-sided test, 90% interval for the two one-sided
tests, true difference zero. With a standard deviation of 0.25 the power at 40% is 98% for
40 firms (12 near-shored); with 0.5 it is 5% for 40 firms (8 near-shored). **The result
depends heavily on a standard deviation that must be measured from the sample.**

**Registered rule.** The equivalence margin is **40%** (log 1.4). It is the smallest margin
that this design can plausibly test, and it is large: the panel study found Inditex's
volatility roughly 40% below its European peers, so the margin is the size of the effect
the author hopes to find. Before analysis, compute the sample standard deviation and the
realised power. If power to show equivalence within 40% is below 50%, the null is reported
as **inconclusive**, not as evidence of no effect.

## 7. Registered decision rules

1. Proximity coefficient negative and significant at 5%: *supported in this sample*, with
   the causal caveat.
2. 90% interval inside plus or minus 40% and realised power at least 50%: *no effect larger
   than 40% in this sample*.
3. Neither: *inconclusive*.

## 8. Robustness (reported whatever the result)

Class versus share where both exist; dropping each country; dropping Inditex; a
leave-one-out check of the near-shored group; the four-factor model against a market model.

## 9. What this cannot show

Causality. Ersahin, Giannetti and Huang (NBER w31134) report that firms facing more
supply-chain risk move to closer suppliers, so proximity is chosen and may reflect risk,
not cause it. Also: self-reported sourcing, disclosure selection, a small group of
near-shored firms, and one classification judged by one person.

## 10. Open before this can be registered

* The sourcing log (`src/data/sourcing/`) has ten of twelve rows, machine-reviewed and then reviewed by the author (by the author's statement);
  ASOS is disputed and the Primark and Zalando proximity rows are open. See the limits in
  `thesis/07_discussion.md`.
* The sample list and the cross-sectional standard deviation are not set.
* The author has not reviewed this protocol. When they have, commit it unchanged and tag it
  (for example `prereg-v4`) before downloading any data.

## 11. Deviations

None yet. After tagging, any change is listed here, in a separate commit, with the reason.
