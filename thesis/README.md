# Thesis manuscript (working draft)

**The price of calm: supply-chain proximity, seasonality and risk in listed fashion retail. A pre-registered test of a business narrative.**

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
| [09_appendix.md](09_appendix.md) | Appendix: reproducibility and pre-registration trail |
| [The_Price_of_Calm_thesis.pdf](The_Price_of_Calm_thesis.pdf) | All chapters as one PDF (`make thesis-pdf`) |
| [references.md](references.md), [references.bib](references.bib) | References, with the verification status of each |
| [proposal/](proposal/PROPOSAL.md) | Proposal folder: [proposal](proposal/PROPOSAL.md), [novelty check](proposal/NOVELTY_CHECK.md), [literature notes](proposal/LITERATURE_NOTES.md), [adopted decisions](proposal/DECISIONS.md), [draft sample list](proposal/SAMPLE_LIST_DRAFT.md) |

## What this draft is

A complete, honest write-up of what the project **found**, with every number traceable to a committed table. It is **not** a finished doctoral thesis. What only the author can still do:

1. **Finish the reference check.** Every entry is matched against Crossref or the publisher except the four marked manual in `references.md` (Holm, MacKinlay, Politis and Romano, and the French data library); JSTOR's free reading account or a library catalogue settles them. Then read each cited paper to confirm it supports the claim made about it. Five paywalled papers are named in section 2.4 as not read and are used for no claim.
2. **Have the novelty claim read** by someone outside the project (chapter 1 states it modestly).
3. **Decide the scope extension** (section 7.4): a 30-50 firm cross-section, a credible natural experiment, a theory of why proximity matters for equity risk. A draft protocol is in `../PREREGISTRATION_V4.md`.
4. **Complete the sourcing evidence** in `../src/data/sourcing/` (10 of 12 rows filled, machine-reviewed and author-checked; Primark and Zalando proximity rows are open). `make sourcing` checks it.

Everything else regenerates from the repository: `make analysis`, `make holdout`, `make panel`, `make test`.
