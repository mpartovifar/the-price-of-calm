# My decisions (written before reading any source)

> **STATUS: ADOPTED on 2026-11-27, with the disclosure in section 4.**
> This draft was written by the assistant as a set of sensible defaults. It only becomes
> *my* decision when I read it, change what I disagree with, and fill in the two fields
> below. Its value is that it is fixed **before** I read the annual reports and papers,
> so the sources cannot shape it.
>
> Adopted on: `2026-11-27`     Adopted by: `Michael Arman Partovifar`
>
> Author details for the proposal: name **Michael Arman Partovifar**,
> affiliation `[AFFILIATION]`, date `2026-11-27`.

## 1. Definition of proximity (proposed)

* **Measure.** The share of a firm's production **volume** made in *Europe (including the
  UK), Turkey, Morocco, Tunisia, Egypt and Algeria*, against all other countries.
* **Fallbacks, in this order.** (a) the published share of units or purchase value;
  (b) if only factory counts are published, the share of **tier-1 factories** in those
  countries; (c) if only a qualitative statement exists, classify but do not report a number.
* **Scope.** Tier-1 production only (cut, make, trim and final assembly). The origin of
  fabric and raw materials is out of scope.
* **Period.** The most recent fiscal year. Earlier years are recorded when available, to
  allow within-firm comparison later.
* **Conglomerates.** Associated British Foods: use the Primark segment only.
* **If a firm does not publish enough:** leave the row `todo` with a note. Do not guess.

### Classes (thresholds are proposals, fixed now, before reading)

| Class | Rule |
|---|---|
| `near-shored` | proximity share of 50% or more |
| `mixed` | 20% to under 50% |
| `asia-dominant` | under 20% |
| `platform-not-applicable` | the majority of sales are third-party brands or marketplace sales, so own-production sourcing is not the main model |

The thresholds are round numbers chosen only for being round. A continuous share is kept
alongside the class, so the results never depend on the cut-offs alone.

## 2. The claim I hope to make

**Primary (draft).** *Among listed fashion retailers, greater sourcing proximity is
associated with lower idiosyncratic volatility and lower sensitivity to global
supply-chain pressure, after accounting for size and business model. If the data show no
association, or the opposite sign, I will report that.*

**More cautious alternative.** *I aim to estimate, with a pre-registered design that can
detect effects of a stated size, whether sourcing proximity relates to equity risk in
fashion retail, and to report an informative null if it does not.*

**What I will not claim.** That sourcing proximity *causes* lower risk, or that
near-shoring explains the Zara-Temu volatility gap. The design cannot identify either.

**Counter-hypothesis I must keep open.** One paper found in the novelty check reports
*higher* measured supply-chain risk for firms with nearby suppliers. The design must
allow either sign.

## 3. Other defaults

| Decision | Proposed default | Confirm? |
|---|---|---|
| Field | Finance, drawing on the operations literature | `[x]` |
| Main outcome | Idiosyncratic volatility (primary), GSCPI exposure (secondary); returns not primary | `[x]` |
| Sample | 30-50 listed apparel, footwear and home retailers, several countries | `[x]` |
| Data route | Public supplier lists first; Open Supply Hub as a cross-check; a paid database only if the department has access | `[x]` |
| Equivalence margin | **Placeholder:** a 15% difference in idiosyncratic volatility counts as "no meaningful effect". To be set in the v4 pre-registration, with a justification | `[x]` |
| Venue | Undecided; ask whether a registered-report route is worth it | `[x]` |

## 4. Changes after reading sources

Record any change to sections 1-3 here, with the date and the reason. Do not edit the text
above after adopting it.

| Date | Change | Reason |
|---|---|---|
| 2026-11-27 | Adopted sections 1-3 without edits | The defaults were drafted by the assistant before the papers and reports were read. **Disclosure:** adoption came after the assistant had read ten papers and the six 2025 reports and shown the author the results, so the order is not as clean as section 5 intends |
| 2026-11-27 | Section 2, "Counter-hypothesis": the premise is withdrawn | It came from a misread search snippet. Ersahin, Giannetti and Huang (NBER w31134) find that firms facing higher supply-chain risk move to closer and domestic suppliers. The design still allows either sign of the effect, and must now treat reverse causality: risky firms choose proximity |
| 2026-11-27 | Section 3 "Confirm?" boxes ticked by the author alone | No one else reviewed them |
| 2026-11-27 | Wording only: the heading of section 3 and the row above were reworded | No decision changed |
| 2026-11-27 | ASOS and Primark classes left open | The 2025 reports do not settle `platform-not-applicable` for ASOS or give a regional share for Primark; see `refrences/sourcing_candidates.md` |

## 5. How to make the order auditable

This folder is gitignored, so this file has no timestamp in git. Once you have adopted it
(filled in the fields above, **before** reading the sources), copy it into the repository
as `thesis/proposal/DECISIONS.md` and commit it on a branch. The commit then proves the
decisions came first. I can do that for you when you say it is adopted.
