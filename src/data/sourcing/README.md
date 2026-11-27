# Sourcing evidence log

**What it is.** The panel study classifies each European firm by where it makes its
garments (`PREREGISTRATION_PANEL.md`, section 3): Inditex as near-shored, H&M, Next and
Primark's parent as Asia-dominant, Zalando and ASOS as online platforms. That
classification comes from public knowledge, not from the data. This log is where the
author records the **primary-source evidence** for it, so a committee can check each
claim in a minute.

**What it is not.** A source of facts. Every row ships as `todo` with empty evidence.
The validator (`make sourcing`) checks structure only; it cannot tell whether a quote
is real, so each entry has to be read from the source by a person.

## How to fill it in

1. Pick a row (a firm and a claim) and find the primary source (see below).
2. Copy a **short verbatim quote** (at most 300 characters) or a **number**, with its
   unit and the fiscal period it refers to.
3. Fill the source fields: type, title, URL, page or section, publication date and the
   date **you** accessed it. Put your name in `reviewer`.
4. For `proximity_share` rows, set `assessed_class` to one of `near-shored`, `mixed`,
   `asia-dominant`, `platform-not-applicable`.
5. Set `status` to `verified`, or to `disputed` if the evidence contradicts the
   assumption in `current_assumption`.
6. Run `make sourcing`. Fix every problem it lists.

## Columns

| Column | Meaning |
|---|---|
| `ticker`, `firm`, `claim_type`, `claim_to_verify` | Pre-filled. One row per firm and claim. |
| `current_assumption` | The class fixed in the pre-registration. Do not edit it. |
| `status` | `todo`, `verified` or `disputed` |
| `assessed_class` | Your reading of the evidence (`proximity_share` rows only) |
| `value`, `unit`, `period` | A number such as a percentage, its unit and the fiscal year |
| `source_type` | `annual_report`, `sustainability_report`, `supplier_list`, `regulatory_filing` or `other` |
| `source_title`, `source_url`, `page_or_section` | Where exactly the evidence is |
| `publication_date`, `access_date` | ISO dates, `YYYY-MM-DD`; access cannot precede publication or be in the future |
| `quote` | Short verbatim text, at most 300 characters |
| `reviewer`, `notes` | Who checked it, and anything the next reader should know |

## Where to look

These are the usual places, **not verified here**; names and addresses change.

| Firm | Document types to look for |
|---|---|
| Inditex | Annual or integrated annual report; the published supplier and factory list on its sustainability pages |
| H&M | Annual and sustainability report; the published supplier list |
| Next | Annual report; its ethical-trading or supplier disclosures |
| Associated British Foods (Primark) | Annual report; Primark's ethical-trading report and factory list. ABF is a conglomerate, so use the Primark segment. |
| Zalando | Annual report (it describes the platform and any own-label business) |
| ASOS | Annual report, including its own-brand versus third-party split |

Cross-checks: Open Supply Hub (factory locations by brand) and the Fashion Revolution
Transparency Index are public. Paid datasets (Bloomberg supply-chain data, customs
records) are stronger if you have access.

## A definition to adopt before you collect

"Proximity" needs one definition, written down **before** you read the sources, so the
data cannot suggest it. A reasonable proposal: *share of production volume made in
Europe, Turkey and North Africa; if volume is not published, share of supplier factories
in those countries.* Record it in the pre-registration, not here.

## If the evidence disagrees with the pre-registered class

Mark the row `disputed`. Do **not** edit `current_assumption` or the registered tests.
Record the change in `PREREGISTRATION_PANEL.md`, section 13 (deviations), and re-run the
sourcing-subset and leave-one-out checks (`panel_b_robustness.md`). The primary peer set
does not depend on the classification, so the registered tests are unaffected.

## Strict mode

`make sourcing-strict` exits with an error until every row is `verified`. Use it as the
last check before submitting.
