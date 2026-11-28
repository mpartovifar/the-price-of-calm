# Kanban: what is done and what is next

An ongoing project; updated 2026-11-28. Move a card when its state changes, and keep one line per card.

## Now

- [ ] **Push and merge the branches.** One pull request per branch, each based on the previous one;
  merge from the bottom up. `main` still holds only the original commit.
- [ ] **Outside reader for the novelty claim.** Send the one-sentence claim in
  [`thesis/proposal/PROPOSAL.md`](thesis/proposal/PROPOSAL.md) and
  [`NOVELTY_CHECK.md`](thesis/proposal/NOVELTY_CHECK.md) to someone in finance or operations.

## Next

- [ ] **Archive on Zenodo** (free, permanent DOI): after pushing, connect the GitHub repository at
  zenodo.org, turn it on, and publish a GitHub release from the tag `v0.1.0-working-draft`. The metadata
  is in [`.zenodo.json`](.zenodo.json). Add the DOI to `CITATION.cff` and the READMEs afterwards.
- [ ] **Post the thesis PDF on SSRN or OSF Preprints** (no endorsement needed) once an outside reader has seen it.

- [ ] **Check the draft sample list** ([`SAMPLE_LIST_DRAFT.md`](thesis/proposal/SAMPLE_LIST_DRAFT.md)):
  verify the tickers, add near-shored firms, freeze it.
- [ ] **Sourcing evidence for the new firms** in [`src/data/sourcing/`](src/data/sourcing/README.md),
  one 2025 annual-report statement per firm.
- [ ] **Close the two open sourcing rows** (Primark proximity, Zalando proximity).
- [ ] **Review and tag the v4 protocol** ([`PREREGISTRATION_V4.md`](PREREGISTRATION_V4.md)) before any
  data for the cross-section is downloaded.
- [ ] **Generalise the holdout runner to a second window**, in its own commit, before any 2027 data
  ([`PREREGISTRATION_EXTENSION.md`](PREREGISTRATION_EXTENSION.md), section 5).

## Later

- [ ] Run the v4 cross-section and report it whatever the result.
- [ ] Consider arXiv (q-fin or econ.GN) after the cross-section is run and an outside reader has seen it; a first-time submitter needs an endorsement.
- [ ] Test the 2027 season in July 2027 and the 2028 season in July 2028.
- [ ] Obtain the five unread papers (library or authors) and read them in full.
- [ ] Finish the reference check ([`thesis/references.md`](thesis/references.md)): four entries are manual.
- [ ] Re-read the thesis chapters against the final tables and rebuild the PDF (`make thesis-pdf`).
- [ ] Translate `DEFENSE.md` and the thesis into Spanish and German if a committee needs them.

## Blocked (needs someone or something outside the repo)

- [ ] Primark's factory list, for a regional share.
- [ ] A librarian or finance reader to rerun the novelty search in Google Scholar, SSRN and EconLit.
- [ ] July 2027 and July 2028, for the extension data.

## Done

- [x] Four rounds: first pass, stricter tests, pre-registered holdout, pre-registered panel.
- [x] Literature notes from ten papers and a novelty check ([`thesis/proposal/`](thesis/proposal/PROPOSAL.md)).
- [x] Sourcing log: ten of twelve rows, machine-reviewed and author-checked.
- [x] Author's decisions adopted ([`DECISIONS.md`](thesis/proposal/DECISIONS.md)).
- [x] v4 power calculation: the 15% equivalence margin is not testable; 40% proposed.
- [x] Extension to the 2027 and 2028 seasons pre-registered (tag `prereg-extension-2027`).
- [x] READMEs, deck and infographic in English, Spanish and German.
- [x] Dashboard rebuilt for business teams, with language buttons (English, Spanish, German, Dutch).
- [x] Final conclusion adopted in the READMEs and thesis chapter 8.
- [x] Thesis manuscript as one PDF ([`thesis/The_Price_of_Calm_thesis.pdf`](thesis/The_Price_of_Calm_thesis.pdf)).
