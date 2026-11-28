# 3. Research design and identification

## 3.1 Hypotheses

The three case hypotheses were stated before the first analysis (chapter 5):

* **H1** Inditex earns a positive excess return in the BBC season over the IBEX 35 and
  over PDD.
* **H2** Inditex has lower volatility and fewer crash days than PDD.
* **H3** Inditex's trading volume builds up consistently in April to June.

The panel study (chapter 6) adds five registered claims:

| ID | Claim |
|---|---|
| A1 | European fashion retailers earn an April-June premium after factor adjustment |
| A2 | Inditex earns an April-June premium over those peers |
| B1 | Inditex's return falls less than its peers' when global supply-chain pressure rises |
| C1 | Temu's owner is not more volatile than other Chinese e-commerce ADRs (a region effect) |
| C2 | Inditex is calmer than its European peers |

## 3.2 Design principles

1. **Each round stricter than the last.** The same question is asked with weaker, then
   stronger, methods and the results are reported side by side.
2. **Fix before you look.** The out-of-sample test (v2) and the panel (v3) were
   registered, with code, before their data were downloaded.
3. **Report the misses.** Expected outcomes are written down; the ones that were
   wrong are reported as such.
4. **Separate registered from exploratory.** Anything added after seeing data is
   labelled and kept out of the confirmatory family.

## 3.3 Identification, and what it cannot do

Identification is the main limit of this design. Inditex is the **only** firm in the study's peer set that the
sourcing log classifies as mainly near-shored (annual reports, `src/data/sourcing/`; no
report gives a regional percentage, so the classification is qualitative, and the Primark and Zalando rows are still open). Any contrast between Inditex and its peers therefore
confounds near-shoring with everything else specific to Inditex: vertical
integration, inventory model, scale, management, profitability. With one treated
unit, no cross-sectional estimator can separate them.

The study therefore asks questions that **are** testable with this data:

* whether the *exposure* implied by near-shoring (lower sensitivity to supply-chain
  pressure) exists (B1);
* whether *alternative* explanations, sector seasonality and region, are enough to
  explain the patterns (A1, A2, C1);
* how much of the volatility gap is Inditex-specific (C2 and the decomposition).

It does **not** estimate the causal effect of near-shoring. An event study around the
2025 changes to the US de minimis tariff exemption was considered as a source of
identifying variation and rejected in advance: announcements coincide with broad
tariff news, there are two or three treated firms, and events cluster in time.

## 3.4 Universe and sourcing classification

| Group | Tickers |
|---|---|
| Target | ITX.MC |
| European fashion peers | HM-B.ST, NXT.L, ABF.L, ZAL.DE, ASC.L |
| Temu's owner | PDD |
| Chinese e-commerce ADRs | BABA, JD, VIPS |

The universe was fixed from public knowledge before any new data. H&M, Next and
Associated British Foods (Primark) source mainly from Asia; Zalando and ASOS are
online platforms, and Associated British Foods is a conglomerate. The **primary peer
set is all five**, so no primary test depends on the sourcing classification; a
sourcing-based subset and leave-one-out runs are robustness checks. Each piece of
evidence from the 2025 annual reports is recorded in the log at
`src/data/sourcing/sourcing_evidence.csv` (ten of twelve rows filled, machine-reviewed
and then checked by the author; ASOS is disputed and two proximity rows are open; see its
README).

## 3.5 Pre-registration trail

| Study | Document | Tag | Data downloaded after |
|---|---|---|---|
| Out-of-sample (2025-2026) | `PREREGISTRATION.md` | `v2-preregistered` | the tag |
| Panel (2010-2026) | `PREREGISTRATION_PANEL.md` | `v3-preregistered` | the tag |

The order is verifiable with `git log --oneline -- <data folder> <document>`. Git shows
the *order* of commits, not the clock time between them.
