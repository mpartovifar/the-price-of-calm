# 7. Discussion and limitations

## 7.1 What the evidence says

1. **Seasonality fails in every round.** The first-pass April-June alpha did not survive
   stricter inference, reversed out of sample, appears equally in a non-Spanish
   comparator, and disappears in a 16-season panel with factor adjustment. The
   narrative's seasonal implication is not supported.
2. **The volume buildup is mostly a corporate-calendar artefact.** The dividend window
   explains most of April's volume, and the same spike occurs in October.
3. **Calm is the finding that held, and it is Inditex's.** The volatility gap to Temu's
   owner survives every round, and the panel shows Inditex is also calmer than European
   peers. Roughly half the gap is Inditex-specific; a quarter is region or sector; a
   quarter is specific to PDD.
4. **There is a suggestive exposure difference.** Inditex ranks first of six on supply-chain
   pressure, with the right sign in both eras, but not significantly so.

## 7.2 Relation to the literature

The seasonal result is consistent with the replication literature (Harvey, Liu and Zhu,
2016; Hou, Xue and Zhang, 2020): a plausible, hand-picked window did not survive
correction. The volatility result is consistent with the idea that firm-level risk
reflects the firm's operating model, but this study cannot say through which channel.
The supply-chain exposure result points in the direction of the operations literature
(Hendricks and Singhal, 2003, 2005) without confirming it.

## 7.3 Limitations

| Limitation | Consequence |
|---|---|
| **One near-shored firm** | No result can be attributed to near-shoring (section 3.3) |
| **Few peers, heterogeneous** | Peers include a conglomerate and two platforms; the peer mean is noisy |
| **Low power** | MDEs of 12-14 bps/day (A) and 287 (B) exceed several estimates; nulls are weak evidence |
| **Idiosyncratic volatility from a four-factor model** | Mis-specification of factors for ADRs (North American factors for Chinese firms) |
| **Bootstrap ignores factor-loading error** | Intervals for C1 and C2 are slightly too narrow |
| **GSCPI revisions** | The frozen vintage is the one used; later revisions could differ |
| **Data from Yahoo Finance** | Checked against published factors and event dates, but a vendor series. The files are not redistributed, so reproducing the numbers needs a fresh download, which may differ slightly because Yahoo revises history |
| **Researcher degrees of freedom** | Universe and sourcing classification are the author's judgement; exploratory work is labelled |
| **Git shows order, not time** | The pre-registration proves sequence, not the gap between commits |
| **Literature read in part** | Ten papers were read through abstracts, introductions, measures and main results, not line by line; five more were never obtained (paywalled). Their findings are as stated there |
| **Shallow novelty search** | A US-only web search, not Google Scholar, SSRN or EconLit; absence of a paper is not evidence it does not exist, so no novelty claim is made beyond the draft in the proposal |
| **No outside reader** | Nobody outside this project has read the question, the design or the claims; the author's decisions were adopted after the sources had been read (see `thesis/proposal/DECISIONS.md`) |
| **Sourcing log: no outside check** | The classification of each firm's sourcing rests on qualitative statements in 2025 annual reports; none gives a regional percentage. Ten of twelve log rows carry a quote taken from the page text, which the author then reported checking; the author's check is their statement, not independently verified, and nobody outside the project has reviewed it. ASOS is disputed, and the Primark and Zalando proximity rows are still open |
| **Use of an AI assistant** | An AI assistant helped draft text and read source documents; the author made the decisions and reports checking the quotes |

## 7.4 What it would take to reach doctoral level

1. **A real cross-section.** Replace ten tickers by 30-50 listed apparel and consumer
   retailers across several countries, with a documented, source-based measure of
   sourcing proximity, so near-shoring varies across many firms and not just one.
2. **Identification.** A natural experiment or event set with a proper control group,
   for instance supply-chain shocks with differential exposure, with a design chosen
   and pre-registered before estimation.
3. **Theory.** A model linking sourcing proximity, inventory and lead times to the
   distribution of returns, giving signed predictions to test.
4. **Literature.** A full review of operations and finance on supply-chain risk, and an
   explicit statement of the contribution relative to it.
5. **Power.** Design the sample to detect effects of the size that matter economically.
6. **Review.** Have the novelty claim and the scope read by someone outside this project.
