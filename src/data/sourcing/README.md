# Sourcing evidence log

The panel study classifies each European firm by where it makes its garments (`PREREGISTRATION_PANEL.md`, section 3): Inditex near-shored; H&M, Next and Primark's parent Asia-dominant; Zalando and ASOS online platforms. This log holds the **primary-source evidence** for each class, so a reader can check a claim in a minute.

**Status.** Ten of twelve rows carry a verbatim quote, a PDF page and dates from the 2025 annual reports. They were read in context by Claude and then checked by the author (the `reviewer` field says so); nobody outside the project has reviewed them. ASOS is `disputed` (assessed `mixed`), and the Primark and Zalando proximity rows are still `todo`. None of the reports gives a regional percentage.

## Rules

1. Quote briefly (at most 300 characters) or give a number with its unit and fiscal period.
2. Record source type, title, URL, page, publication date and the date you accessed it; name the reviewer.
3. For `proximity_share` rows set `assessed_class` to `near-shored` (50% or more of production in Europe, Turkey and North Africa), `mixed` (20% to under 50%), `asia-dominant` (under 20%) or `platform-not-applicable`. If only qualitative text exists, classify without inventing a number.
4. If the evidence contradicts `current_assumption`, mark the row `disputed`, do not edit the assumption, and record a deviation in `PREREGISTRATION_PANEL.md`, section 13.
5. Run `make sourcing`. `make sourcing-strict` fails until every row is `verified`.

## Columns

| Column | Meaning |
|---|---|
| `ticker`, `firm`, `claim_type`, `claim_to_verify` | Pre-filled: one row per firm and claim |
| `current_assumption` | The class fixed in the pre-registration; never edit |
| `status` | `todo`, `verified`, `disputed`; set after checking the source |
| `assessed_class` | Your reading of the evidence (`proximity_share` rows only) |
| `value`, `unit`, `period` | A number such as a share, with its unit and fiscal year |
| `source_type`, `source_title`, `source_url`, `page_or_section` | Where exactly the evidence is |
| `publication_date`, `access_date` | ISO dates; access cannot precede publication |
| `quote` | Short verbatim text |
| `reviewer`, `notes` | Who checked it, and what the next reader should know |
