# Draft sample list for the 30-50 firm cross-section

**Status: draft, written before any return data for these firms were downloaded.** Tickers are
Yahoo Finance style and **not yet checked** (some may be delisted, renamed or unavailable).
Nothing here says anything about a firm's sourcing: that comes from its annual report
(`src/data/sourcing/`), firm by firm. This list feeds `PREREGISTRATION_V4.md`; it must be frozen
and committed before the download.

## Inclusion rules (fixed now)

1. Listed on a major exchange for the whole of 2022-2026 (at least four years of daily data).
2. Core business is apparel, footwear or home soft-goods retail, or a retailer-brand with its own
   stores or webshop. Conglomerates only where a retail segment is reported separately (as for
   Primark inside ABF).
3. Annual report in English, Spanish or German, or a translation the author can read.
4. **Excluded and counted:** firms with no usable statement on where production happens, firms
   acquired or delisted during the window, and penny stocks. The exclusion count and the list of
   excluded firms are reported, because disclosure itself may correlate with risk.

## Candidates (37)

| # | Firm | Ticker | Country | Segment | Note |
|---|---|---|---|---|---|
| 1 | Inditex | ITX.MC | Spain | Apparel | In the panel study |
| 2 | H&M | HM-B.ST | Sweden | Apparel | In the panel study |
| 3 | Next | NXT.L | UK | Apparel | In the panel study |
| 4 | Associated British Foods (Primark) | ABF.L | UK | Apparel segment | In the panel study; segment only |
| 5 | Zalando | ZAL.DE | Germany | Platform | In the panel study |
| 6 | ASOS | ASC.L | UK | Platform, own brands | In the panel study; class disputed |
| 7 | Marks and Spencer | MKS.L | UK | Apparel and food | Food share to check |
| 8 | Frasers Group | FRAS.L | UK | Apparel, sports | |
| 9 | JD Sports | JD.L | UK | Footwear, apparel | |
| 10 | Dunelm | DNLM.L | UK | Home | |
| 11 | Boohoo | BOO.L | UK | Online apparel | |
| 12 | Pepco Group | PCO.WA | Poland | Value retail | Mixed range |
| 13 | LPP | LPP.WA | Poland | Apparel | |
| 14 | CCC | CCC.WA | Poland | Footwear | |
| 15 | Maisons du Monde | MDM.PA | France | Home | |
| 16 | Hugo Boss | BOSS.DE | Germany | Apparel brand with retail | |
| 17 | Gap | GAP | US | Apparel | |
| 18 | American Eagle Outfitters | AEO | US | Apparel | |
| 19 | Abercrombie and Fitch | ANF | US | Apparel | |
| 20 | Urban Outfitters | URBN | US | Apparel, home | |
| 21 | TJX | TJX | US | Off-price | |
| 22 | Ross Stores | ROST | US | Off-price | |
| 23 | Burlington | BURL | US | Off-price | |
| 24 | Williams-Sonoma | WSM | US | Home | |
| 25 | RH | RH | US | Home | |
| 26 | Lululemon | LULU | US | Apparel brand with retail | |
| 27 | Levi Strauss | LEVI | US | Apparel brand with retail | |
| 28 | Victoria's Secret | VSCO | US | Apparel | Listed 2021: check the four-year rule |
| 29 | Aritzia | ATZ.TO | Canada | Apparel | |
| 30 | Roots | ROOT.TO | Canada | Apparel | |
| 31 | Fast Retailing | 9983.T | Japan | Apparel | |
| 32 | Shimamura | 8227.T | Japan | Apparel | |
| 33 | Ryohin Keikaku (Muji) | 7453.T | Japan | Apparel, home | |
| 34 | Trent | TRENT.NS | India | Apparel | |
| 35 | Aditya Birla Fashion | ABFRL.NS | India | Apparel | |
| 36 | Premier Investments | PMV.AX | Australia | Apparel | |
| 37 | Myer | MYR.AX | Australia | Department store | May fail the core-business rule |

## Known weaknesses of the list

* It is built from the author's and the assistant's general knowledge, not from a screen of a
  database. A proper screen (country by country, by industry code) should replace it.
* It leans towards US and UK firms, which may over-represent firms that publish sourcing
  information. Chinese and Korean firms are absent for lack of English reports.
* Only a minority will be near-shored: that group's size drives the power
  (`PREREGISTRATION_V4.md`, section 6), so check it early and add near-shored firms
  (Spain, Portugal, Turkey, Morocco, Eastern Europe) before freezing.

## Next steps

1. Check each ticker on Yahoo Finance and drop dead ones.
2. For each firm, find the sourcing statement in its latest annual report and log it.
3. Count how many firms fall in each class; widen the list if the near-shored group is under ten.
4. Freeze, commit and tag the list, then download.
