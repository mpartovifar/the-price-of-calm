# 2. Literature and positioning

> **Draft note.** The references were checked against Crossref on 2026-11-27: 16 of 23
> match fully, 3 are confirmed on the publisher's page and 4 still need a manual check
> (see [references.md](references.md)). The check confirms that the papers exist and are
> cited correctly, **not** that each claim below is supported by them; that reading is the
> author's. Claims that need a source are marked `[citation needed]`.

## 2.1 Four literatures this work touches

### Event windows, factor models and abnormal returns

The standard way to ask whether a return is unusual is to estimate a benchmark model
and measure abnormal returns against it (MacKinlay, 1997). Benchmarks range from the
market model to the three-factor model of Fama and French (1993), the five-factor
model (Fama and French, 2015) and the addition of momentum (Carhart, 1997). This
thesis uses a four-factor model (market, size, value, momentum) with regional factors
from the Kenneth French Data Library, and reports where the simpler market model gives
a different answer.

### Calendar effects and the replication problem

Seasonal return patterns have a long history, from the January effect (Rozeff and
Kinney, 1976) to the "sell in May" or Halloween indicator (Bouman and Jacobsen,
2002). Two strands of later work matter here. Harvey, Liu and Zhu (2016) and Harvey
(2017) argue that, after correcting for the number of patterns researchers have tried,
many published return predictors are not statistically distinguishable from chance.
Hou, Xue and Zhang (2020) find that a large share of anomalies fail to replicate under
standard procedures. A pattern tied to a hand-picked three-month window and a handful
of seasons is the kind of finding this literature warns about, which is why the BBC
window is tested against all other windows, a sector control and official data.

### Supply chains and the value and risk of the firm

Operations research documents that supply-chain disruptions are associated with
negative abnormal returns and higher equity risk (Hendricks and Singhal, 2003, 2005).
Fisher (1997) argues that the right supply chain depends on the product, and the
fast-fashion literature describes how Zara pairs short lead times with
near-shore production (Ferdows, Lewis and Machuca, 2004; Caro and
Martinez-de-Albeniz, 2015). The prediction that follows for equity markets, that a
proximity model should be less exposed to global supply-chain pressure, is
plausible but has, to my knowledge, rarely been tested directly with a market-wide
pressure index `[citation needed]` (see section 2.4). The NY Fed Global Supply Chain Pressure Index
(Benigno, Di Giovanni, Groen and Noble, 2022) makes such a test possible.

### Idiosyncratic volatility

Campbell, Lettau, Malkiel and Xu (2001) document the behaviour of idiosyncratic
risk, and Ang, Hodrick, Xing and Zhang (2006) relate it to expected returns. This
thesis uses idiosyncratic volatility, the residual volatility after the four
factors, as the measure of "calm", which separates a firm's own risk from market
movements shared with its region.

## 2.2 Methods literature

Newey and West (1987) give heteroskedasticity- and autocorrelation-consistent
(HAC) standard errors. Holm (1979) gives a step-down correction for multiple tests
that controls the family-wise error rate. The circular block bootstrap
(Politis and Romano, 1992; building on Kunsch, 1989) resamples blocks of dates to
preserve dependence. Pre-registration, committing hypotheses and analysis to a
time-stamped record before seeing the data, is argued for in the social sciences by
Nosek, Ebersole, DeHaven and Mellor (2018) and is rare in empirical finance
`[citation needed]`.

## 2.3 Where this thesis sits, and its gap to the frontier

* It **applies** established tools; it does not develop new econometrics.
* Its **distinctive element** is procedural: a committed, tagged pre-registration with
  code, tests on simulated markets with known effects, frozen and checksummed data,
  and a full account of results that fail.
* Its **gap to the frontier** is what a doctoral committee would press on: the
  narrow universe (section 3.4), the absence of a causal design (section 3.3), no
  theoretical model linking proximity to risk, and a literature review that is
  shorter than a thesis would need. Section 7.4 lists how to close each.

## 2.4 Closest existing work (found by web search, **not yet read**)

A search on 2026-11-27 ([proposal/NOVELTY_CHECK.md](proposal/NOVELTY_CHECK.md)) found work
that this thesis must engage with before any novelty claim:

* **Supply-chain disruptions and returns** at firm level, including a disruption index built
  from seaborne import data, and asset-pricing effects of supply-chain disasters.
* **Global sourcing and returns**, with a finding that sourcing measures may predict returns.
* **Reshoring announcements** and shareholder wealth (event studies), with mixed results.
* **Supplier geography and risk**, including Ersahin, Giannetti and Huang (NBER w31134), whose abstract says firms facing
  higher supply-chain risk move to closer and domestic suppliers (so proximity may be
  chosen, not random: a reverse-causality issue for the design). An earlier draft of this
  line misread a snippet as the opposite.
* **Fast-fashion finance**, where the closest item compared accounting ratios, not returns.

These were located through search snippets only. Their findings are described as the
snippets stated them and must be checked by reading the papers. The search suggests that
the niche of fashion retail, sourcing proximity and equity risk is thin, but that is a
search result and not proof.

