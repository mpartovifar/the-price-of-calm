# 2. Literature and positioning

> **Scope of this review.** It rests on sources that anyone can read without payment:
> journal articles and working papers in open full text, and the abstracts of papers
> whose full text is behind a paywall. The ten recent papers in section 2.4 were read in
> open versions (introductions, measures and main results, not every appendix). Papers
> known only from an abstract or a title are named as such and **nothing is claimed about
> their methods or results**. Claims about what the literature has not done are limited to
> the papers listed here and are not a claim about the whole literature.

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
proximity model should be less exposed to global supply-chain pressure, is plausible. Among
the open-access papers read for this thesis (section 2.4), none tests it for fashion retailers
with a market-wide pressure index: the closest ones measure exposure firm by firm from
import records or earnings calls. The NY Fed Global Supply Chain Pressure Index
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
Nosek, Ebersole, DeHaven and Mellor (2018). In finance it is offered by few outlets: the
*Journal of Behavioral and Experimental Finance* publishes a registered-reports track in
which "the methods and proposed analyses are preregistered and reviewed prior to research
being conducted" (journal guidelines), and Chai, Ali, Brosnan and Hasso (2024) report the
first such study at the *Pacific-Basin Finance Journal*. That is evidence that the format
exists in finance, not a count of how rare it is.

## 2.3 Where this thesis sits, and what it lacks

* It **applies** established tools; it does not develop new econometrics.
* Its main feature is procedural: a committed, tagged pre-registration with
  code, tests on simulated markets with known effects, frozen and checksummed data,
  and a full account of results that fail. Each of these practices exists elsewhere.
* What it **lacks** is what a doctoral committee would press on: the
  narrow universe (section 3.4), the absence of a causal design (section 3.3), no
  theoretical model linking proximity to risk, and a literature review that is
  shorter than a thesis would need. Section 7.4 lists how to close each.

## 2.4 Closest existing work

Ten recent papers were read in open versions (list and quotations in
[proposal/LITERATURE_NOTES.md](proposal/LITERATURE_NOTES.md)). None of the ten studies exactly this question (supplier proximity and equity risk in listed
fashion retail), but several are close, and the search was limited (see the end of this section). Three come closest.

* **Jain and Wu (2023)** build sourcing measures from import records, including lead time,
  for US-listed firms and find that they predict returns. This is the nearest design to a
  cross-section of proximity and returns. This thesis differs in its universe (a named
  European and Chinese fashion and e-commerce set), its risk outcome (idiosyncratic
  volatility, not average return) and its pre-registered, fully reported tests.
* **Ersahin, Giannetti and Huang (2023)** show that firms whose supply-chain risk rises move
  towards closer and domestic suppliers, while keeping some distant ones. Proximity is
  therefore partly chosen, so a link between proximity and risk may reflect who chose it:
  a reverse-causality problem for any design, this one included (section 3.3).
* **Wang et al. (2025)** find that US firms that exited Russia have lower idiosyncratic
  risk afterwards, more so with geographically diversified supply chains. It links supply
  chains to idiosyncratic risk, the outcome used here, but for a geopolitical exit and
  US firms.

The other seven are adjacent. Liu, Liu, Smirnyagin and Tsyvinski (2025) and Smirnyagin and
Tsyvinski (2022) tie supply-chain disruptions, measured from seaborne imports, to returns;
García and Norli (2012) show a local-firm premium where "local" means few US states, not
short supply lines; Cheng et al. (2025) and Zhang et al. (2025) are event studies of
reshoring announcements, for the announcing firms and for their domestic suppliers.

**Not read.** Five papers found by search are behind paywalls or have no open version and
are **not used for any claim**: a nearshoring paper in *Manufacturing & Service Operations
Management* (2024), Mihov and Naranjo (2017), Huang and Fan (2022), a paper on supply-chain
risk and supplier geography in *Accounting & Finance* (2024), and a comparison of fast-fashion
and other retailers' accounting ratios. Their titles suggest neighbouring topics (customer
concentration and idiosyncratic volatility; supplier-customer proximity and risk taking),
so they may bear on the question. Whoever reads them should check this section against them.

**What can and cannot be said.** Within these ten papers, the combination of fashion retail,
supplier proximity and equity risk was not found. The search behind this is described in
[proposal/NOVELTY_CHECK.md](proposal/NOVELTY_CHECK.md); it was shallow and US-only, so the
statement is limited to what was read. The contribution claimed in chapter 1 is correspondingly
narrow, and it is mainly procedural (section 2.3).
