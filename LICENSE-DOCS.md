# Licence for documents, slides and figures

Unless a file says otherwise, the **text, slides, infographics and figures** of this repository are
licensed under the **Creative Commons Attribution 4.0 International licence (CC BY 4.0)**.
You may share and adapt them for any purpose, including commercial use, **if you credit the author**
(Michael Arman Partovifar), link to the licence and say whether you made changes.

Full legal text: <https://creativecommons.org/licenses/by/4.0/legalcode>

**What it covers:** `thesis/` (chapters, proposal folder, PDF), `presentation/` (slide text, infographics),
`reports/figures/`, `reports/tables/`, the READMEs, `DEFENSE.md`, the pre-registrations, `KANBAN.md`
and `CHANGELOG.md`.

**Repository architecture, workflow and configuration.** The design of this repository is also
CC BY 4.0: the written description of its architecture (how `src/`, `tests/`, `thesis/`,
`presentation/`, `reports/` and `refrences/` fit together), the research workflow (pre-registrations,
`KANBAN.md`, `DEFENSE.md`, the `Makefile` targets, CI in `.github/workflows/`, changelog and Zenodo
setup) and the configuration conventions that shape structure and code (`ruff.toml`, requirements
files, `.zenodo.json`, `CITATION.cff`). If you build your own project on this architecture, workflow
or configuration, or adapt it as a template, you must credit Michael Arman Partovifar, link to
<https://github.com/mpartovifar/the-price-of-calm>, link to the CC BY 4.0 licence and say what you
changed. For the `Makefile`, `ruff.toml` and workflow files, which are also code, the MIT notice in
[`LICENSE`](LICENSE) must be kept as well.

**What it does not cover:**
* The **source code** (`src/`, `tests/`, `Makefile`, build scripts): MIT, see [`LICENSE`](LICENSE).
  Where a file is both code and part of the architecture, workflow or configuration above, both apply.
* The **data** in `src/data/`: it belongs to its providers, see [`DATA_NOTICE.md`](DATA_NOTICE.md).
* **Quotations** from companies' annual reports, which stay the property of those companies and are
  reproduced briefly with their source in the sourcing log.

**If the two licences seem to overlap.** The MIT text in [`LICENSE`](LICENSE) mentions "associated
documentation files". For this repository the split above decides: the files listed under "What it
covers" are CC BY 4.0, and the MIT licence applies to the source code and build scripts. Files that
carry their own licence statement follow that statement.
