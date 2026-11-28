# Literature notes (read from the PDFs)

Written 2026-11-27 from the PDFs in `refrences/papers/` (local, gitignored). Quotes are
copied from the text of each PDF, with ligature characters normalised and nothing else
changed; **check each against the PDF before citing**. Page numbers are not recorded
here, so look them up when you cite. These notes are not the sourcing log: that log
(`src/data/sourcing/`) holds firm-level evidence from annual reports, not papers.

Reading depth: abstracts, introductions and the passages on measures and main results.
The models, robustness tables and appendices were not read line by line.

**Class** is how close the paper is to the thesis question (supplier proximity and
equity risk in fashion retail): *closer*, *adjacent* or *irrelevant*.

| Paper (file in `refrences/papers/`) | Class | What it does | Quote |
|---|---|---|---|
| Ersahin, Giannetti, Huang, NBER w31134 (`ersahin-2023-...`) | closer | Text-based supply-chain risk from earnings calls; links it to supplier choice | "firms that experience an increase in supply chain risk establish relationships with closer and domestic suppliers and with suppliers that are industry leaders, but also continue to work with suppliers in other continents." |
| Wang et al. (Lam is the last author), Transportation Research Part E, 2025 (`lam-2025-...`; accepted-manuscript draft) | closer | Difference-in-differences on US firms exiting Russia; idiosyncratic risk | "treated firms have lower idiosyncratic risk after announcing their exit decisions" and "the decline in idiosyncratic risk is more pronounced for firms with efficient and geographically diversified supply chains." |
| Jain and Wu, MSOM, 2023 (`jain-wu-2023-...`) | closer | Panjiva import data (2008-2019); sourcing measures predict returns | "information concerning firms' GSS strongly predicts their future stock returns." Its lead-time measure has a four-factor alpha of "SL -0.77% (-1.09%)" (value-weighted; equal-weighted). |
| García and Norli, JFE, 2012 (`garcia-norli-2012-...`; May 2012 working-paper version) | adjacent | "Local" means operations in few US states (10-K state counts), not supplier distance | "stocks of truly local firms have returns that exceed the return on stocks of geographically dispersed firms by 70 basis points per month." |
| Liu, Liu, Smirnyagin, Tsyvinski, Cowles 2402R1 (`liu-2025-...`) | adjacent | Seaborne-import disruption index and a supplier-capital model | "supply chain disruptions are associated with lower stock returns and revenue." |
| Smirnyagin and Tsyvinski, 2022 (`smirnyagin-tsyvinski-2022-...`) | adjacent | Asset-pricing model plus US seaborne import data | "disruptions, especially large ones, reduce returns of value stocks more strongly than those of growth stocks." |
| Cheng et al., Management Science, 2025 (`cheng-2025-...`; a second copy is the journal-submission version) | adjacent | Event study of 281 reshoring announcements | "the market reacts more positively to a firm's reshoring announcement when the firm reshores under a high-currency-fluctuation environment or from countries with weak IP protection." |
| Yudaruddin et al., Peace Economics, 2025 (`yudaruddin-2025-...`) | adjacent | Event study of 3,239 financial-sector firms around 11 Jan 2024 | "significant market vulnerability to the US-Houthi conflict" (financial sector, not retailers). |
| Dunn and Leibovici, VoxEU, 2024 (`dunn-leibovici-2024-...`) | adjacent | Short column with a model of Red Sea rerouting; compares model with shipping-stock changes | "global shipping dynamics can be a key channel through which local shocks affect global economic outcomes." |
| Zhang et al., International Journal of Production Economics, 2025 (`zhang-2025-...`) | adjacent | Event study of reshoring's effect on US domestic suppliers' shareholder wealth | "reshoring leads to negative financial outcomes for domestic suppliers due to increased transaction costs, heightened asset specificity, and vulnerability to opportunism." |
| JBEF registered-reports guidelines (`jbef-...`) | irrelevant (method) | Journal format for pre-registered finance studies | "the methods and proposed analyses are preregistered and reviewed prior to research being conducted" |
| Chai et al., Pacific-Basin Finance Journal, 2024 (`chai-2024-...`) | irrelevant (method) | Survey of finance researchers on replication, itself a pre-registered report | "the first of its kind" is how it describes the journal's pre-registration process. |

## What this changes

* **Contribution claim.** Jain and Wu already use import records to build sourcing
  measures, including lead time, and relate them to returns, across all US-listed firms.
  A fashion-retail study needs to say how it differs: a named peer set, European firms,
  a documented proximity classification and pre-registered tests.
* **Reverse causality.** Ersahin et al. show firms move closer when risk rises, so a
  proximity-return link may reflect which firms chose proximity.
* **Different "geography".** García and Norli measure where a firm operates inside the
  US, not where it sources, so treat it as background on local bias, not as a close test.
* **Direction is not uniform.** Jain and Wu report positive alphas for some measures and
  a negative one for lead time; check the sign convention in their Table before using it.

## Not yet read

Five items from NOVELTY_CHECK.md have no PDF yet (the nearshoring paper, Mihov and
Naranjo, Huang and Fan, the Accounting & Finance paper and the Emerald fast-fashion
article).
