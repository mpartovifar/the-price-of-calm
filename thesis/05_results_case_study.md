# 5. Results I: the Zara-Temu case, from v1 to the holdout

## 5.1 Round one: the first-pass result (2021-2024)

| Hypothesis | Result | Verdict |
|---|---|---|
| H1 seasonal alpha | +13.5 bps/day over the IBEX (p = 0.026); -10.7 over PDD | Failed (not both) |
| H2 volatility | 24.9% vs 75.6% annualised (3.0x), Levene p < 0.001 | Supported |
| H3 Q2 volume | +38.3% vs the rest of the year, 4 of 4 years | Supported |

Over the period a hundred invested in Inditex became 232, in the IBEX 144 and in PDD 72.

## 5.2 Round two: stricter tests on the same data

| Change | Effect |
|---|---|
| HAC errors | H1 vs IBEX: p 0.026 to 0.021 |
| Holm correction over the family of four | H1 vs IBEX: p = 0.063, no longer significant |
| Estimated beta (1.09 instead of 1) | alpha +13.4 bps/day, unchanged |
| In-season minus off-season contrast | +10.8 bps/day, p = 0.08: not clearly seasonal |
| Corporate calendar as control | H3 from +29.4% to **+10.3%** [-1.9%, +24.1%], Holm p = 0.10 |
| Weekly returns (Madrid and Nasdaq close six hours apart) | H1 vs PDD still negative; H2 z = 6.9 |
| Season-level power with 4 seasons | detects only effects above 11.0% per season |

Inditex goes ex-dividend in late April and late October; volume runs two to four times
normal for about ten sessions around each date, including October, when there is no
wedding season. With the dividend window narrowed to ±5 sessions the uplift is +21.5%
(p = 0.004), so H3 is **not established**, and not rejected. The ±10-session window was
chosen after seeing the data, which is why the sensitivity table is reported.

## 5.3 Controls for the season itself

* **Placebo windows.** April-June ranks first of 12 windows against the IBEX
  (permutation p floor 1/12 = 0.083) but 11th against PDD.
* **H&M.** With no Spanish wedding season, it beats its own index in April-June by
  +13.3 bps/day against Inditex's +13.5; the Spain-specific difference is -1.5
  bps/day (p = 0.55).
* **Official INE data.** Spanish weddings peak in June and September (April holds 7.1%
  of them); April-June ranks 6th of 12 windows for weddings and 5th for clothing sales.

## 5.4 Round three: the pre-registered holdout (2025-2026)

| Test | Expected in advance | Result | Holm p | Verdict |
|---|---|---|---|---|
| H1a vs IBEX | positive, n.s. | **-6.3 bps/day** | 0.73 | Not confirmed, wrong direction |
| H1b vs PDD | not confirmed | +38.3 bps/day | 0.17 | Not confirmed |
| **H2** | confirmed | **1.5x** | < 0.001 | **Confirmed** |
| H3 | not confirmed | +12.6% | 0.067 | Not confirmed |

No Spain-specific effect against H&M: -2.4 bps/day (April-June) and -12.5 (May-July,
the INE wedding peak). Over six seasons Inditex's mean April-June excess over the IBEX
is +4.4% (p = 0.14). Four of five written expectations were right; the miss (H1a) went
against the hypothesis.

## 5.5 Summary

H2 is the only claim confirmed in all three rounds. H1 and H3 do not survive.
