# Zenodo upload sheet: the preprint

What to enter on <https://zenodo.org/uploads/new> for the **paper** (a separate record from the
code archive in [`.zenodo.json`](../.zenodo.json), which the GitHub release creates). Zenodo's
fields and rules change, so compare each line with the form on the day. Publishing cannot be
undone: the DOI and the file stay public, so read the whole record in the preview first.

## Why two records

| Record | Made by | What it holds | Why |
|---|---|---|---|
| **1. Preprint** | You, by hand (this sheet) | `The_Price_of_Calm_thesis.pdf` only | Search engines and Google Scholar treat a record typed as a publication with a PDF, title and abstract as a paper. A record typed as software is not read as one. |
| **2. Code archive** | The GitHub release (`v0.3.1-preprint`) | Code, non-Yahoo data, pre-registrations | Lets people cite and reproduce the code; links back to the paper. |

Publish the preprint first, then cite its DOI in the code record and the other way round.

## Fields for record 1

| Zenodo field | Enter |
|---|---|
| Files | `thesis/The_Price_of_Calm_thesis.pdf` (the PDF whose first page carries the title and author) |
| Resource type | Publication, then **Preprint** (or "Working paper" if offered) |
| Title | The Price of Calm: supply-chain proximity, seasonality and risk in listed fashion retail. A pre-registered test of a business narrative. |
| Authors | Partovifar, Michael Arman. Affiliation: Independent researcher. ORCID: 0009-0009-3267-8565 |
| Publication date | The day you publish |
| Description | The abstract below, then the status line |
| Keywords | pre-registration; near-shoring; equity risk; fashion retail; idiosyncratic volatility; reproducible research |
| Licence | Creative Commons Attribution 4.0 International (the PDF says so; matches [`LICENSE-DOCS.md`](../LICENSE-DOCS.md)) |
| Version | 0.1 |
| Language | English |
| Related works | "is supplemented by" the GitHub repository `https://github.com/mpartovifar/the-price-of-calm`; later add the code record's DOI |
| Access | Open |

### Description (paste)

> **Status: preprint, not peer reviewed. Read by no one outside the project.** Limits and open points
> are in chapter 7 and section 2.4 of the paper.
>
> A popular business narrative says that a near-shored supply chain, as run by Inditex (Zara), pays off in calmer share-price behaviour than a cross-border logistics model, as run by the owner of Temu, and that the pay-off is visible in a particular Spanish social season, the *temporada BBC* (weddings, baptisms and communions, April to June). This thesis tests that narrative in four rounds, each stricter than the last, and reports what survives.
>
> Round one is a conventional event-window study of three hypotheses on 2021-2024 data. Round two re-tests the same data with dependence-robust standard errors, an estimated market model, corporate-calendar controls and a Holm correction. Round three is an out-of-sample test on the 2025 and 2026 seasons whose tests, decision rules and expected outcomes were committed to version control before the data were downloaded. Round four is a second pre-registered study on ten listed firms over 2010-2026, using Fama-French factors, two non-overlapping eras and a measure of global supply-chain pressure.
>
> Only one claim survives every round: Inditex's returns are far less volatile than those of Temu's owner (3.0 times in 2021-2024, 1.5 times out of sample), and also about 40% less idiosyncratically volatile than comparable European fashion retailers. No seasonal return premium is found, in the sector or in Inditex, across 16 seasons. The April volume buildup is largely Inditex's ex-dividend date. Inditex is the least exposed of six European firms to global supply-chain pressure, but not significantly so. An exploratory decomposition attributes 48% of the volatility gap to Inditex-specific calm, 27% to Temu's owner and 25% to region or sector.
>
> Because Inditex is the only firm in the peer set classified as mainly near-shored, the study cannot attribute any Inditex-specific difference to near-shoring. Its contribution is a transparent, reproducible test of a business narrative, an honest account of which parts fail, and a template for pre-registered empirical work in finance.

## Fields to change in record 2 (before the GitHub release)

[`.zenodo.json`](../.zenodo.json) currently says "Working draft of an ongoing project", and the
licence field says MIT for the whole record, while the paper is CC BY 4.0 and the code MIT. Zenodo
allows one licence per record, so keep MIT there (it is software) and say in the description that the
paper is CC BY 4.0. Add the preprint DOI as a related identifier once you have it.

## Published

Paper: <https://doi.org/10.5281/zenodo.24635861> (all versions). Version 0.1: 10.5281/zenodo.24635862;
version 0.2: 10.5281/zenodo.24636515 (adds the DOI to the first page). Version 0.3 is the next upload.

Code and data archive: <https://doi.org/10.5281/zenodo.24642247> (all versions). The first code record
(v0.2.0-preprint, 2026-11-28) contained the Yahoo Finance price files and was deleted the same day; its
DOI shows a tombstone page. Release v0.3.0-preprint is the first without those files (10.5281/zenodo.24642248).

## After publishing

1. Put the DOI in `CITATION.cff` and the READMEs.
2. Create your Google Scholar profile (any Google account) and add the paper.
3. If Scholar has not found the paper after a few weeks, add it to the profile by hand.
4. Optional second copy for readers in the field: SSRN or MPRA, the same PDF, "preprint" on the first page.
