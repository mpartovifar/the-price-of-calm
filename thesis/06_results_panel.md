# 6. Results II: the pre-registered panel

Ten tickers, 2010-01-04 to 2026-09-29. Tables are in `reports/tables/panel_*.md` and
are recomputed from the frozen data by a test.

## 6.1 The confirmatory family

| ID | Expected | Result | SE | MDE | Holm p | Era 1 / Era 2 | Verdict |
|---|---|---|---|---|---|---|---|
| A1 | positive, n.s. | +1.6 bps/day | 4.9 | 12.2 | 0.55 | +7.1 / -6.1 | Not confirmed |
| A2 | n.s. | +3.4 bps/day | 5.7 | 14.1 | 0.55 | -4.1 / +15.8 | Not confirmed |
| B1 | n.s., sign unknown | +173 per unit of ΔGSCPI | 115 | 287 | 0.20 | +27 / +265 | Not confirmed |

Nothing in the family is confirmed.

## 6.2 Study A: no April-June premium

April-June ranks 5th of 12 windows for the peer portfolio and 4th for Inditex minus
peers. The signs of A1 and A2 reverse between eras. With minimum detectable effects of
12-14 bps/day the study cannot exclude a small effect, but it excludes the +13 bps/day
that looked like one in 2021-2024. Per firm, Inditex's own April-June premium is +4.2
bps/day (p = 0.17); H&M's is +6.8 (p = 0.12), not the +13 seen in the shorter sample.

## 6.3 Study B: supply-chain pressure

Inditex has the least negative exposure to the change in the GSCPI of the six European
firms (rank 1 of 6, rank p-value floor 1/6 = 0.17). B1 is positive in all seven
robustness variants (leave one peer out: +150 to +194; sourcing-based subset: +114) and
in both eras, but never significant after correction, and the estimate is smaller than
the minimum detectable effect. Era 1 is nearly flat because the index barely moved
before 2020, so exposure is identified almost entirely in 2021-2026. The finding is
**suggestive, not confirmed**.

## 6.4 Study C: business model or region?

| Ratio | Value | 90% interval | Common sample | Registered decision |
|---|---|---|---|---|
| C1 PDD / mean(BABA, JD, VIPS) | 1.36 | [1.26, 1.45] | 1,975 days, 2018-07 to 2026-09 | **Inconclusive** |
| C2 Inditex / mean(European peers) | 0.61 | [0.57, 0.64] | 2,833 days, 2014-10 to 2026-09 | Calmer than its peers |

Idiosyncratic volatility (%, annualised): PDD 63.0, BABA 42.0, JD 45.2, VIPS 51.6;
Inditex 20.4, H&M 27.9, Next 25.9, Associated British Foods 23.6, Zalando 37.6, ASOS 52.9.

![Idiosyncratic volatility by firm, in the two peer groups of Study C.](figures/fig_volatility_by_firm.png)

**C1 is the expectation I got wrong.** I expected the interval to fall inside [0.75,
1.33], so that region would explain the gap. Temu's owner is instead about 36% more
volatile than its Chinese e-commerce peers; the interval crosses the band's upper edge,
so the registered rule gives no verdict.

## 6.5 Exploratory decomposition (added after the data were seen)

On the dates common to all ten firms, the log gap in idiosyncratic volatility between
Temu's owner and Inditex (total 2.80x) splits as:

| Component | Ratio | Share of the gap |
|---|---|---|
| Inditex-specific (vs European peers) | 1.63x | **47.6%** |
| PDD-specific (vs Chinese e-commerce ADRs) | 1.33x | 27.5% |
| Region or sector (Chinese ADRs vs European peers) | 1.29x | 24.9% |

![Split of the Zara-Temu volatility gap into Inditex-specific, PDD-specific and region or sector parts.](figures/fig_gap_decomposition.png)

It is descriptive, has no standard errors, uses a single common sample, and is not part
of the registered family (`PREREGISTRATION_PANEL.md`, section 14).

## 6.6 Expectations scorecard

Four of five registered expectations were right (A1, A2, B1, C2); C1 was wrong.
