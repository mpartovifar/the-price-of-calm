"""
Crossref check of the thesis references (thesis/references.bib).

Queries the public Crossref API (https://api.crossref.org) for each entry and
prints the best match with its DOI, so a human can compare it with the entry.
It sends a generic client name and no personal details. Entries Crossref does
not hold (older JSTOR articles, book chapters, working-paper series) must be
checked by hand. Usage: python thesis/tools/check_references.py out.json
"""
import difflib
import json
import sys
import time
import urllib.parse
import urllib.request

REFS = [
 ("ang2006", "Ang Hodrick Xing Zhang", 2006, "The cross-section of volatility and expected returns", "Journal of Finance"),
 ("benigno2022", "Benigno Di Giovanni Groen Noble", 2022, "A new barometer of global supply chain pressures", "Federal Reserve Bank of New York"),
 ("bouman2002", "Bouman Jacobsen", 2002, "The Halloween indicator, Sell in May and go away: another puzzle", "American Economic Review"),
 ("campbell2001", "Campbell Lettau Malkiel Xu", 2001, "Have individual stocks become more volatile? An empirical exploration of idiosyncratic risk", "Journal of Finance"),
 ("carhart1997", "Carhart", 1997, "On persistence in mutual fund performance", "Journal of Finance"),
 ("caro2015", "Caro Martinez-de-Albeniz", 2015, "Fast fashion: business model overview and research opportunities", "Retail Supply Chain Management"),
 ("fama1993", "Fama French", 1993, "Common risk factors in the returns on stocks and bonds", "Journal of Financial Economics"),
 ("fama2015", "Fama French", 2015, "A five-factor asset pricing model", "Journal of Financial Economics"),
 ("ferdows2004", "Ferdows Lewis Machuca", 2004, "Rapid-fire fulfillment", "Harvard Business Review"),
 ("fisher1997", "Fisher", 1997, "What is the right supply chain for your product?", "Harvard Business Review"),
 ("harvey2017", "Harvey", 2017, "Presidential address: the scientific outlook in financial economics", "Journal of Finance"),
 ("harvey2016", "Harvey Liu Zhu", 2016, "... and the cross-section of expected returns", "Review of Financial Studies"),
 ("hendricks2003", "Hendricks Singhal", 2003, "The effect of supply chain glitches on shareholder wealth", "Journal of Operations Management"),
 ("hendricks2005", "Hendricks Singhal", 2005, "An empirical analysis of the effect of supply chain disruptions on long-run stock price performance and equity risk of the firm", "Production and Operations Management"),
 ("holm1979", "Holm", 1979, "A simple sequentially rejective multiple test procedure", "Scandinavian Journal of Statistics"),
 ("hou2020", "Hou Xue Zhang", 2020, "Replicating anomalies", "Review of Financial Studies"),
 ("kunsch1989", "Kunsch", 1989, "The jackknife and the bootstrap for general stationary observations", "Annals of Statistics"),
 ("mackinlay1997", "MacKinlay", 1997, "Event studies in economics and finance", "Journal of Economic Literature"),
 ("newey1987", "Newey West", 1987, "A simple, positive semi-definite, heteroskedasticity and autocorrelation consistent covariance matrix", "Econometrica"),
 ("nosek2018", "Nosek Ebersole DeHaven Mellor", 2018, "The preregistration revolution", "Proceedings of the National Academy of Sciences"),
 ("politis1992", "Politis Romano", 1992, "A circular block-resampling procedure for stationary data", "Exploring the Limits of Bootstrap"),
 ("rozeff1976", "Rozeff Kinney", 1976, "Capital market seasonality: the case of stock returns", "Journal of Financial Economics"),
]
def q(title, authors):
    url = "https://api.crossref.org/works?" + urllib.parse.urlencode({"query.bibliographic": f"{title} {authors}", "rows": 5})
    req = urllib.request.Request(url, headers={"User-Agent": "reference-check-script"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)["message"]["items"]
def sim(a, b):
    return difflib.SequenceMatcher(None, a.lower(), b.lower()).ratio()
out = {}
for key, au, yr, title, jr in REFS:
    try:
        items = q(title, au)
    except Exception as e:
        out[key] = {"error": str(e)}
        print(key, "ERR", e)
        continue
    best = None
    for it in items:
        t = (it.get("title") or [""])[0]
        year = (it.get("issued", {}).get("date-parts") or [[None]])[0][0]
        s = sim(title, t) + (0.15 if year == yr else 0)
        if best is None or s > best[0]:
            best = (s, it, t, year)
    s, it, t, year = best
    out[key] = {"score": round(s, 2), "doi": it.get("DOI"), "title": t, "year": year,
                "container": (it.get("container-title") or [""])[0], "volume": it.get("volume"), "issue": it.get("issue"),
                "page": it.get("page"), "type": it.get("type"),
                "authors": [f"{a.get('family','')}, {a.get('given','')}" for a in it.get("author", [])],
                "asked": {"year": yr, "title": title, "journal": jr}}
    print(f"{key:14s} score={s:.2f} {year} {t[:70]!r} | {(it.get('container-title') or [''])[0][:30]}")
    time.sleep(0.4)
json.dump(out, open(sys.argv[1], "w"), indent=1, ensure_ascii=False)
