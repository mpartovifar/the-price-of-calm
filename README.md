# Zara vs Temu: can a Chinese plane make it to a Spanish wedding on time?

> 🌍 **English** · [Español](README.es.md)

## ▶ Quick overview

![The Price of Calm: Zara vs Temu, the final results at a glance](presentation/Price_of_Calm_infographic.png)

*The final results on one page. The walkthrough video and slides in the
[v1.0-bootcamp release](https://github.com/mpartovifar/the-price-of-calm/releases/tag/v1.0-bootcamp)
show the **first** version of the study, before the stricter re-test below.*

**Exploratory Data Analysis — Data Analysis module | Data Science Bootcamp, The Bridge**

An exploratory analysis of Western agile *near-shoring* (Inditex / Zara) against
Chinese cross-border *ultra-fast fashion* (PDD Holdings / Temu), tested against
a cultural window that cannot be air-freighted: **the BBC Season** — *Bodas,
Bautizos y Comuniones* (weddings, christenings and first communions), April to
June in Spain.

<p align="center">
  <img src="reports/figures/01_H1_cumulative_returns.png" width="820">
</p>

---

## The business case

From April to June, Spain runs its season of weddings, christenings and first
communions. This is not just another retail campaign: it is a social event with
a dress code, photographs that last decades, and **zero** tolerance for three
things a cross-border shipment cannot guarantee — that the parcel arrives
before the ceremony, that the size is right, and that the fabric isn't
see-through in the photos.

The result: the shopper walks into a physical store for the *colección de
invitada* (guest collection), tries the outfit on, and collects it within 24
hours — **at full price**. That is the advantage near-shoring monetises. This
project goes looking for it in market data.

| | Ticker | Role |
|---|---|---|
| **Target** | `ITX.MC` | Inditex — agile manufacturing in Spain, Portugal, Morocco and Turkey (~15 days from design to rack) |
| **Competitor** | `PDD` | PDD Holdings (Temu) — the listed proxy for the Shein model: air freight direct from Chinese factories |
| **Benchmark** | `^IBEX` | IBEX 35 — Spanish market baseline |

**Data:** Yahoo Finance via `yfinance` · 2021-01-01 → 2024-11-01 · 991 sessions

---

## Hypotheses and results

All three hypotheses were stated **before** looking at the data, and all three
are falsifiable. One of them fails — and it is the most interesting one.

| # | Hypothesis | Verdict | Evidence |
|---|---|---|---|
| **H1** | Zara generates alpha in BBC season over the IBEX **and** over Temu | ❌ **Not supported** | Beats the IBEX (+13.5 bps/day, p=0.026) but **not** PDD (−10.7 bps/day, n.s.) |
| **H2** | Zara shows lower volatility and fewer crash days than Temu | ✅ **Supported** | 24.9% vs 75.6% annualised (3.0×) · Levene p<0.001 · 5 vs 87 days below −5% |
| **H3** | Zara's trading volume builds up consistently in Q2 | ✅ **Supported, with a caveat** | +38.3% vs the rest of the year · 4/4 years · p<0.001 — but concentrated in **April** |

> **v2 re-test:** with dependence-robust errors, the corporate calendar as a
> control and a Holm correction, **only H2 survives**. H3's Q2 volume
> uplift is mostly Inditex's ex-dividend date, and H1's IBEX leg is no longer
> significant. See [Inference v2](#inference-v2-the-stricter-re-test).
> A **pre-registered out-of-sample test** on the 2025 and 2026 seasons
> confirms H2 and nothing else — the IBEX leg of H1 reverses sign. See
> [Out-of-sample test](#out-of-sample-test-pre-registered-then-run).
>
> **Facing a reviewer?** [`DEFENSE.md`](DEFENSE.md) has the final v1 → v2 →
> holdout scorecard, the threats to validity and answers to the twelve hardest
> questions, each linked to its evidence.

### The conclusion

**Near-shoring isn't paid for in returns, it's paid for in the absence of
shocks.** Zara did not beat Temu during the wedding season (H1 rejected), but
it delivered **+131.8%** total return at **24.9%** volatility, against PDD's
**−27.7%** at **75.6%**. And during the BBC season, Inditex had **not a single**
session below −5%; PDD's worst day over the whole period was **−28.5%**.

---

## Project structure

```
my-eda-project/
├── README.md                    # English (primary) — this file
├── README.es.md                 # Spanish mirror
├── SETUP.md / SETUP.en.md       # step-by-step install guide (ES / EN)
├── DEFENSE.md                   # final scorecard, threats to validity, hard questions
├── PREREGISTRATION.md           # the out-of-sample test, fixed before its data
├── PREREGISTRATION_PANEL.md     # the 10-ticker panel study, fixed before its data
├── PREREGISTRATION_V4.md        # DRAFT protocol for a 30-50 firm cross-section; not registered
├── thesis/                      # manuscript draft, chapter by chapter
├── CHANGELOG.md                 # generated from commit messages: make changelog
├── requirements.txt             # flexible version ranges
├── requirements-lock.txt        # exact pinned versions of a verified environment
├── Makefile                     # common tasks: `make help`
├── ruff.toml                    # lint rules
├── tests/
│   └── test_project.py          # 197 verification tests
├── presentation/                # the presentation deliverable
└── src/
    ├── main.py                  # end-to-end pipeline (CLI)
    ├── app.py                   # interactive demo (Streamlit)
    ├── memoria.ipynb            # THE REPORT: full write-up, already executed
    ├── data/
    │   ├── raw/                 # untouched yfinance payload (cache)
    │   └── processed/           # analysis-ready tables
    ├── notebooks/
    │   └── 01_sandbox.ipynb     # scratch work and prior exploration
    └── utils/
        ├── config.py            # parameters, paths, palette
        ├── audit.py             # shape ledger and NaN guards
        ├── ingestion.py         # download, cache, calendar alignment
        ├── features.py          # returns, base 100, event mask
        ├── analysis.py          # H1 / H2 / H3 tables and tests
        ├── robustness.py        # placebo windows, per-season, bootstrap CI
        ├── inference.py         # v2: HAC errors, calendar controls, power, Holm
        ├── peers.py             # H&M as a same-model control group
        ├── external.py          # INE weddings and clothing sales by month
        ├── holdout.py           # pre-registered out-of-sample test
        ├── factors.py           # Fama-French factors and the NY Fed GSCPI
        ├── panel.py             # panel prices, returns, synchronous-day rule
        ├── panel_tests.py       # panel studies A, B and C, Holm, eras
        └── viz.py               # the four 300-DPI charts
└── reports/
    ├── figures/                 # 4 PNGs at 300 DPI for the presentation
    └── tables/                  # 55 markdown tables + the audit ledger
```

> **Note on language:** the report (`memoria.ipynb`) and the app UI are in Spanish,
> because the evaluation panel is Spanish-speaking, and all **code, comments and
> docstrings are in English**. This README is the English version;
> [`README.es.md`](README.es.md) is the Spanish mirror.

---

## How to run it

> 📖 **First time?** [**SETUP.en.md**](SETUP.en.md) walks through everything
> step by step, from installing Python to launching the app — assuming nothing.

```bash
# 1. Virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1      # Windows PowerShell
source .venv/Scripts/activate     # Windows Git Bash
source .venv/bin/activate         # macOS / Linux
python -m pip install -r requirements.txt

# 2. Full analysis
python src/main.py                # downloads fresh data from Yahoo Finance
python src/main.py --offline      # re-runs from the cache in src/data/raw/
python src/main.py --no-charts    # tables only (fast iteration)

# 3. Interactive demo
streamlit run src/app.py

# 4. The report
jupyter lab src/memoria.ipynb

# 5. Verify everything works (197 tests, ~1 min)
python -m pytest tests/ -v
```

**Reproducibility.** On Linux/macOS, `make help` lists the shortcuts (`make install-locked`, `make analysis`, `make test`, `make lint`). `requirements-lock.txt` pins the exact versions the results were verified with, and `src/data/raw/SHA256SUMS` fingerprints the frozen Yahoo Finance snapshot: a test fails if the raw data ever changes (Yahoo does revise history), so the numbers in this README can always be traced to the exact bytes they came from.

The report **ships already executed** (readable on GitHub with nothing
installed) and re-runs end to end offline, because it reuses the cache.

---

## Interactive demo

`streamlit run src/app.py` launches a seven-tab dashboard (`make app`) built as
presentation support: each hypothesis pairs its final 300-DPI chart with
controls that recompute the numbers **live** in front of the audience. The
seventh tab, **v2 and out-of-sample**, shows the stricter re-test and the
pre-registered holdout from the committed report tables.

Two moments prepared for the defence:

* **"What if your data cleaning is creating the result?"** → tick *"Solo
  sesiones reales"* (real sessions only): it drops every forward-filled day and
  H2's conclusion doesn't move.
* **The crash threshold** → drag it to −10%: Zara stays at **0 sessions**,
  Temu at **12**.

---

## Tests

```bash
python -m pytest tests/ -v
```

**197 tests** in [`tests/test_project.py`](tests/test_project.py), no network
required. Sixteen blocks: repo structure, ingestion, **data hygiene**, feature
engineering, statistics, **the three hypothesis verdicts**, charts, dashboard,
notebooks, documentation links, **robustness of the BBC window**, the
**v2 inference re-test**, the **H&M peer control**, the
**INE external evidence**, the **pre-registered holdout** and the
**panel study** (checked on simulated markets with known effects).

The most valuable ones pin the conclusions down: if the data ever stopped
supporting what the report and the slides claim, the tests say so **before**
the defence rather than during it.

---

## Robustness: is the BBC window actually special?

The window was fixed to April–June from cultural knowledge, not derived from
market data. That is an assumption, so it gets tested
([`src/utils/robustness.py`](src/utils/robustness.py), tables
`reports/tables/robustness_*.md`):

* **Placebo windows.** The same statistics are run on all 12 rolling
  three-month windows of the calendar. Against the IBEX, Apr–Jun is the
  **best of the 12** (+13.5 bps/day). That is consistent with a seasonal effect,
  but the honest permutation p-value is 1/12 ≈ 0.08: with month-level
  structure, the choice of window alone cannot be shown significant at 5%.
  Against PDD, Apr–Jun ranks **11th of 12**.
* **Volume peaks earlier than the weddings.** Inditex's largest volume uplift
  is in **Mar–May** (+52%), not Apr–Jun (+39%). March is when Inditex reports
  full-year results, so H3's "Q2 buildup" may be partly a corporate-calendar
  effect rather than a wedding-season one.
* **Season by season.** Zara beat the IBEX in **4 of 4** seasons, but beat PDD
  in only **2 of 4**, and the pooled result is dominated by a single season: PDD out-ran Zara by ~43 points in spring 2022.
* **Temu era.** Temu launched in September 2022, so only the 2023 and 2024
  seasons are a real Zara-vs-Temu test, and they split 1–1.
* **Block bootstrap.** Within-season returns are autocorrelated, so a circular
  block bootstrap (10-day blocks, 5,000 reps) gives a more honest 95% interval
  for the BBC-season alpha than the t-test.

The window is then checked against official INE data: see
[External evidence](#external-evidence-when-does-spain-actually-marry-and-buy-clothes).

---

## Inference v2: the stricter re-test

The v1 tests treat every trading day as an independent draw. They are not:
volatility clusters, a busy volume week stays busy, and the real unit of a
seasonal claim is the **season** (there are four). The re-test in
[`src/utils/inference.py`](src/utils/inference.py) keeps the v1 estimands and
changes only what a sceptical quant would attack (tables
`reports/tables/inference_*.md`, scorecard
[`verdicts_v2.md`](reports/tables/verdicts_v2.md)):

| Attack on v1 | Fix in v2 | What changed |
|---|---|---|
| Daily returns are not independent | Newey-West (HAC) standard errors | H1 vs IBEX p 0.026 → 0.021, essentially unchanged |
| "Excess over IBEX" assumes beta = 1 | Market model, beta estimated (1.09) | BBC alpha +13.4 bps/day, unchanged |
| A positive BBC mean could be a year-round premium | Test BBC **minus** off-season | +10.8 bps/day, p=0.08: **not clearly seasonal** |
| Madrid and Nasdaq close 6 h apart | Weekly returns for the PDD leg | H1 vs PDD still negative; H2 still holds (z=6.9) |
| Levene assumes independent days | HAC test on squared-return differential | H2 still overwhelming (z=4.5) |
| **Q2 volume coincides with the dividend** | Log-volume model with ex-dividend, results and index-expiry dummies | **H3 falls from +29% to +10% [−2%, +24%]** |
| ~15 p-values reported | Holm correction over one test per hypothesis leg | Only **H2** survives; H1 vs IBEX → p=0.063, H3 → p=0.10 |
| ~250 "observations" | Season-level power analysis | 4 seasons can only detect > 11% per season; the observed 8.8% needs ~6 |

**The H3 confounder.** Inditex goes ex-dividend in late April and late
October, and its volume runs at 2–4× normal for about ten sessions either side
of every ex-date — the same spike appears in October, when there is no wedding
season. Once those windows (plus results days and quarterly index expiry) are
controlled, the Apr–Jun uplift is no longer significant, and Apr–Jun drops to
4th of the 12 placebo windows. The ±10-session window was chosen after looking
at the volume profile, so
[the sensitivity table](reports/tables/inference_h3_dividend_window_sensitivity.md)
shows every width from 0 to ±15: the narrower the window, the more uplift is
left (+21% at ±5, still significant), which is why the verdict is "not
established" rather than "rejected".

## Peer control: does H&M have a "BBC season" too?

H&M runs the same fast-fashion model and the same spring/summer collection
cycle as Inditex, but Sweden has no wedding-and-communion season. If Zara's
Apr–Jun excess were really the BBC season, H&M should not show it
([`src/utils/peers.py`](src/utils/peers.py), tables `reports/tables/peer_*.md`):

* **H&M beats the OMX Stockholm 30 in Apr–Jun by +13.3 bps/day** — almost
  exactly Zara's +13.5 bps/day over the IBEX — and Apr–Jun is H&M's best
  window of the 12 as well.
* **No Spain-specific component.** The difference-in-differences
  (ITX − IBEX) − (HM − OMX) in Apr–Jun is −1.5 bps/day (p=0.55). Madrid and
  Stockholm close at the same time, so the two spreads are synchronous.
* **H&M's volume shows no Q2 buildup and no ex-dividend spike** (+7% in its
  dividend window vs +96% for Inditex). The ex-dividend volume effect that
  explains most of H3 is specific to Inditex, not a general mechanism.

**Reading:** the spring outperformance is consistent with fashion-sector
seasonality, which Zara shares with its closest peer. There is no evidence that
the Spanish BBC season adds anything on top of it.

## External evidence: when does Spain actually marry and buy clothes?

The market tests can only say whether Apr–Jun is special **in prices**. Two
official INE series say whether it is special **in the real economy**
([`src/utils/external.py`](src/utils/external.py), tables
`reports/tables/external_*.md`; pandemic years 2020–2021 excluded):

| Series (each 3-month window ranked of 12) | Apr–Jun rank | Peak window |
|---|---|---|
| Spanish marriages by month of celebration (INE) | **6/12** (29.9% of the year) | **May–Jul** (35.0%) |
| Retail sales of clothing, footwear and textiles (INE, CNAE 4751+4771+4772) | **5/12** | **Nov–Jan** (Christmas + January sales) |
| Inditex excess over IBEX | 1/12 | Apr–Jun |
| H&M excess over OMXS30 | 1/12 | Apr–Jun |

Spanish weddings peak in **June and September**; April holds only 7% of them.
The real wedding season is wider and later than the Apr–Jun window the study
assumed, and neither official series puts Apr–Jun first — while the stock
market puts Apr–Jun first for **both** fashion companies, Spanish or not.
There is no official monthly series for communions or baptisms, so that part
of "BBC" remains a cultural assumption. Google Trends was considered and
rejected: no official API, and its samples are re-drawn on every request, so a
result could not be frozen and re-checked.

## Out-of-sample test: pre-registered, then run

Every v2 choice (dividend window, HAC bandwidth, the peer) was made while
looking at 2021–2024, so those p-values are optimistic. The fix is a sample
that played no part in any choice. [`PREREGISTRATION.md`](PREREGISTRATION.md)
fixed the tests, the decision rule and the expected outcomes, and was committed
and tagged `v2-preregistered` **before** any price after 2024-10-31 was
downloaded (`git log --oneline -- src/data/holdout/ PREREGISTRATION.md` shows
the order). The holdout covers the **2025 and 2026 BBC seasons**, both in the
Temu era, and runs the same functions with no new choices
([`src/utils/holdout.py`](src/utils/holdout.py), `make holdout`).

| Test | Expected | Holdout 2025–2026 | Verdict |
|---|---|---|---|
| H1a Inditex beats IBEX in Apr–Jun | positive, n.s. | **−6.3 bps/day** (Holm p=0.73) | ❌ Not confirmed — wrong direction |
| H1b Inditex beats PDD in Apr–Jun | not confirmed | +38.3 bps/day (Holm p=0.17) | ❌ Not confirmed |
| H2 PDD more volatile than Inditex | confirmed | 1.5× (Holm p<0.001) | ✅ **Confirmed** |
| H3 Apr–Jun volume net of calendar | not confirmed | +12.6% (Holm p=0.067) | ❌ Not confirmed |
| Spain-specific DiD vs H&M (Apr–Jun / May–Jul) | null | −2.4 / −12.5 bps/day | no effect |

**H2 is the only hypothesis confirmed out of sample.** The IBEX half of H1 —
the one that looked good in 2021–2024 — goes the other way in both holdout
seasons; over all six seasons Inditex's mean Apr–Jun excess is +4.4% per
season (p=0.14). With six seasons the reviewer's "short sample" point is now
answered with data: there is no reliable Apr–Jun alpha to explain.

## Panel study: is this about Zara, or about the sector? (pre-registered)

One company pair over six seasons cannot support a general claim, so
[`PREREGISTRATION_PANEL.md`](PREREGISTRATION_PANEL.md) extends the study to **ten
tickers and up to 16 seasons**: Inditex, five European fashion retailers (H&M,
Next, Associated British Foods, Zalando, ASOS), Temu's owner and three Chinese
e-commerce ADRs (Alibaba, JD, Vipshop), with Fama-French factors and the NY Fed
supply-chain pressure index. The tests, decision rules and my expected outcomes
were committed and tagged `v3-preregistered` **before** any new data was
downloaded (`git log --oneline -- src/data/panel/ PREREGISTRATION_PANEL.md`).
Era 1 (2010-2020) was unseen for every ticker; a result counts only if its sign
holds in both eras. Code: [`src/utils/panel_tests.py`](src/utils/panel_tests.py),
`make panel`.

| Question | Result | Verdict |
|---|---|---|
| **A1** Is Apr-Jun a sector-wide premium? | +1.6 bps/day (p = 0.37); sign flips between eras | No |
| **A2** Is it specific to Inditex? | +3.4 bps/day (p = 0.27) | No |
| **B1** Is Inditex less hurt by supply-chain pressure? | +173 per unit of the index (p = 0.067, Holm 0.20); first of six firms; positive in both eras and every leave-one-out | Suggestive, **not confirmed** |
| **C2** Is Inditex calmer than European peers? | 0.61x their idiosyncratic volatility [0.57, 0.64] | **Yes** |
| **C1** Is Temu's volatility just a Chinese-ADR effect? | 1.36x its Chinese peers [1.26, 1.45] | Inconclusive. **Not what I expected** |

I expected four of five outcomes correctly; the miss is C1. Exploratory split of
the 2.8x Zara-Temu volatility gap: **48% Inditex-specific**, 27% Temu's owner,
25% region or sector.

A written-up manuscript draft with literature, design, results and limits is in [`thesis/`](thesis/README.md).

**What it adds.** The Apr-Jun story gets no support from 16 seasons, in the sector
or in Inditex. The calm is real and goes beyond "Western vs Chinese": Inditex is
calmer than comparable European retailers too. And Inditex does look less exposed to
global supply-chain pressure, but not significantly so. **It still cannot say that
near-shoring is the reason:** Inditex is the only large near-shored listed
retailer, so anything specific to Inditex (vertical integration, inventory model,
scale) is confounded with it.

---

## Data hygiene: the decisions holding the analysis up

The fastest way to kill a data project is to lose rows without noticing. Every
transformation here is audited:

**1. `Adj Close`, not `Close`.** Inditex pays a large ordinary plus
extraordinary dividend every year. On the raw close, each *ex-dividend* date
shows up as a ~3% crash that never happened — artificially inflating Inditex's
measured risk, which is exactly what H2 measures. Downloaded with
`auto_adjust=False`, with an explicit, loudly announced fallback in case a
future `yfinance` version removes the column.

**2. Forward-fill, never `.dropna()`.** Madrid and New York don't share
holidays. A blanket `.dropna()` would have destroyed **35 rows (3.5% of the
sample)**: every day on which *either* market was closed. And the bias wouldn't
be random — Semana Santa always falls in March/April, right on the edge of the
window being studied. We apply `.ffill()` (a closed market has published no new
information) and remove only the boundary `NaN`s.

**3. Volume is NOT filled.** A closed market traded zero shares. Carrying the
previous session into a bank holiday would invent liquidity — precisely the
quantity H3 measures. Holidays stay `NaN` and monthly averages use real
sessions only.

**4. Forward-fill robustness check.** Every filled day produces a 0.00% return,
and zeros pull a standard deviation down. Since H2 claims Zara is *less*
volatile, H2 is computed **twice**: on the full panel and on genuine sessions
only. The conclusion is unchanged — the result is a property of the companies,
not of the cleaning.

**5. Audit ledger.** `reports/tables/audit_ledger.md` records rows and columns
at every step. The only two size changes are justified: −1 row in the returns
(the first day has no `t−1`) and +1 in the cumulative series (the base-100
anchor).

---

## Tech stack

`Python` · `pandas` · `numpy` · `scipy` (Welch, Mann-Whitney, Wilcoxon, Levene /
Brown-Forsythe, F-test) · `matplotlib` · `seaborn` · `yfinance` · `Streamlit` ·
`Jupyter`

---

## Stated limitations

Correlation is not causation: we measured that the pattern exists, not that
weddings cause it. PDD is an imperfect proxy for Shein (it includes Pinduoduo,
which does not compete with Zara). Series are in local currency — converting to
a single currency would have blended EUR/USD volatility into PDD's risk
profile. There are only 4 BBC seasons in the window (only 2 of them after Temu's launch), and the period covers both
the post-COVID reopening and the 2022 inflation shock. Section 8.3 of the
report develops this.
