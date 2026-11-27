# Thesis manuscript (working draft)

Title (working): **The price of calm: supply-chain proximity, seasonality and risk in listed fashion retail. A pre-registered test of a business narrative.**

| File | Chapter |
|---|---|
| [00_abstract.md](00_abstract.md) | Abstract |
| [01_introduction.md](01_introduction.md) | 1. Introduction |
| [02_literature_review.md](02_literature_review.md) | 2. Literature and positioning |
| [03_research_design.md](03_research_design.md) | 3. Research design and identification |
| [04_data_and_methods.md](04_data_and_methods.md) | 4. Data and methods |
| [05_results_case_study.md](05_results_case_study.md) | 5. Results I: the Zara-Temu case, v1 to holdout |
| [06_results_panel.md](06_results_panel.md) | 6. Results II: the pre-registered panel |
| [07_discussion.md](07_discussion.md) | 7. Discussion and limitations |
| [08_conclusion.md](08_conclusion.md) | 8. Conclusion |
| [09_appendix.md](09_appendix.md) | Appendix: reproducibility and the pre-registration trail |
| [references.md](references.md), [references.bib](references.bib) | References, with the verification status of each |
| [proposal/](proposal/PROPOSAL.md) | Two-page research proposal, [novelty check](proposal/NOVELTY_CHECK.md), [literature notes](proposal/LITERATURE_NOTES.md) and [adopted decisions](proposal/DECISIONS.md) |

## What this draft is, and is not

It is a complete, honest write-up of what the project **found**, with every number
traceable to a committed table. It is **not** a finished PhD thesis. Four things
only the author can do:

1. **Finish the reference check.** 16 of 23 entries were matched against Crossref and 3
   against the publisher's page; 4 are marked manual in `references.md` and need a JSTOR or
   library check. Then read each cited paper to confirm it supports the claim made about it.
   Anything marked `[citation needed]` still needs a source.
2. **Have the novelty claim read** by someone outside this project. Chapter 1 states the contribution
   modestly; a doctoral committee will want it sharper, or a larger scope.
3. **Decide the scope extension.** The honest routes to a doctoral contribution are in
   section 7.4: a 30-50 firm cross-section, a credible natural experiment, and a
   theory of why proximity should matter for equity risk.
4. **Check the qualitative inputs** that no code can verify: the sourcing
   classification of each firm (section 3.4) and the description of Inditex's
   production footprint. The evidence log is
   [`src/data/sourcing/sourcing_evidence.csv`](../src/data/sourcing/sourcing_evidence.csv),
   with a [guide](../src/data/sourcing/README.md); `make sourcing` checks it and
   `make sourcing-strict` fails until every row is verified. It ships empty.

Everything else regenerates from the repository: `make analysis`, `make holdout`,
`make panel`, `make test`.
