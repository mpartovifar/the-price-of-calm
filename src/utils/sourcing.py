"""
sourcing.py
===========
Evidence log for the one qualitative input the panel study cannot get from prices:
where each European firm actually makes its garments (PREREGISTRATION_PANEL.md,
section 3; thesis/03_research_design.md, section 3.4).

The log is a CSV that the AUTHOR fills in from primary sources (annual reports,
supplier lists). This module only checks it: it never invents evidence. A row may be
`todo` with empty fields; a row marked `verified` or `disputed` must carry a source,
a page or section, both dates, a short verbatim quote or a number, and a reviewer.
It also compares each firm's assessed class with the assumption fixed in the
pre-registration, so a disagreement cannot pass unnoticed.

    PYTHONPATH=src python -m utils.sourcing            # report, exit 0
    PYTHONPATH=src python -m utils.sourcing --strict   # exit 1 unless all rows verified
"""

from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

import pandas as pd

from . import config as cfg

EVIDENCE_CSV: Path = cfg.DATA_DIR / "sourcing" / "sourcing_evidence.csv"

COLUMNS = [
    "ticker", "firm", "claim_type", "claim_to_verify", "current_assumption", "status",
    "assessed_class", "value", "unit", "period", "source_type", "source_title",
    "source_url", "page_or_section", "publication_date", "access_date", "quote",
    "reviewer", "notes",
]
CLAIMS: dict[str, str] = {
    "proximity_share": (
        "Where is production sourced? Record the share of production volume (or, if "
        "that is not published, of supplier factories) in Europe, Turkey and North "
        "Africa, against Asia."
    ),
    "business_model": (
        "Does the firm design and source its own garments, buy third-party brands, or "
        "run an online platform?"
    ),
}
STATUSES = ("todo", "verified", "disputed")
CLASSES = ("near-shored", "mixed", "asia-dominant", "platform-not-applicable")
SOURCE_TYPES = ("annual_report", "sustainability_report", "supplier_list",
                "regulatory_filing", "other")
# The classification fixed in PREREGISTRATION_PANEL.md, section 3.
ASSUMPTIONS: dict[str, tuple[str, str]] = {
    "ITX.MC": ("Inditex", "near-shored"),
    "HM-B.ST": ("H&M", "asia-dominant"),
    "NXT.L": ("Next", "asia-dominant"),
    "ABF.L": ("Associated British Foods (Primark)", "asia-dominant"),
    "ZAL.DE": ("Zalando", "platform-not-applicable"),
    "ASC.L": ("ASOS", "platform-not-applicable"),
}
EVIDENCE_FIELDS = ["source_type", "source_title", "source_url", "page_or_section",
                   "publication_date", "access_date", "reviewer"]
MAX_QUOTE_CHARS = 300


def template() -> pd.DataFrame:
    """The empty log: every firm times every claim, status `todo`, no evidence."""
    rows = []
    for ticker, (firm, assumption) in ASSUMPTIONS.items():
        for claim, question in CLAIMS.items():
            rows.append({c: "" for c in COLUMNS} | {
                "ticker": ticker, "firm": firm, "claim_type": claim,
                "claim_to_verify": question, "current_assumption": assumption,
                "status": "todo"})
    return pd.DataFrame(rows, columns=COLUMNS)


def load_evidence(path: Path = EVIDENCE_CSV) -> pd.DataFrame:
    return pd.read_csv(path, dtype=str, keep_default_na=False)


def _iso(value: str) -> date | None:
    try:
        return date.fromisoformat(value.strip())
    except ValueError:
        return None


def validate(frame: pd.DataFrame, today: date | None = None) -> pd.DataFrame:
    """One row per problem found: (row, ticker, issue). Empty means the log is sound."""
    today = today or date.today()
    issues: list[tuple[int, str, str]] = []

    def add(i: int, ticker: str, text: str) -> None:
        issues.append((i, ticker, text))

    missing = [c for c in COLUMNS if c not in frame.columns]
    if missing:
        return pd.DataFrame([(0, "", f"missing columns: {missing}")],
                            columns=["row", "ticker", "issue"])
    for i, r in frame.iterrows():
        t = r["ticker"]
        if t not in ASSUMPTIONS:
            add(i, t, "ticker is not one of the six European firms of the panel")
            continue
        if r["claim_type"] not in CLAIMS:
            add(i, t, f"claim_type must be one of {list(CLAIMS)}")
        if r["status"] not in STATUSES:
            add(i, t, f"status must be one of {list(STATUSES)}")
            continue
        if r["current_assumption"] != ASSUMPTIONS[t][1]:
            add(i, t, "current_assumption differs from PREREGISTRATION_PANEL.md section 3")
        if r["status"] == "todo":
            continue
        for field in EVIDENCE_FIELDS:
            if not r[field].strip():
                add(i, t, f"{r['status']} row needs `{field}`")
        if r["source_type"].strip() and r["source_type"] not in SOURCE_TYPES:
            add(i, t, f"source_type must be one of {list(SOURCE_TYPES)}")
        if r["source_url"].strip() and not r["source_url"].startswith(("http://", "https://")):
            add(i, t, "source_url must start with http:// or https://")
        published, accessed = _iso(r["publication_date"]), _iso(r["access_date"])
        if r["publication_date"].strip() and published is None:
            add(i, t, "publication_date must be ISO (YYYY-MM-DD)")
        if r["access_date"].strip() and accessed is None:
            add(i, t, "access_date must be ISO (YYYY-MM-DD)")
        if accessed and accessed > today:
            add(i, t, "access_date is in the future")
        if published and accessed and accessed < published:
            add(i, t, "access_date is before publication_date")
        if not (r["quote"].strip() or r["value"].strip()):
            add(i, t, "needs a short verbatim `quote` or a numeric `value`")
        if len(r["quote"]) > MAX_QUOTE_CHARS:
            add(i, t, f"quote is longer than {MAX_QUOTE_CHARS} characters; quote briefly")
        if r["claim_type"] == "proximity_share":
            if r["assessed_class"] not in CLASSES:
                add(i, t, f"assessed_class must be one of {list(CLASSES)}")
            elif (r["assessed_class"] != r["current_assumption"] and r["status"] != "disputed"):
                add(i, t, "assessed class differs from the pre-registered assumption: mark the "
                          "row `disputed` and record the change as a deviation")
    covered = set(zip(frame["ticker"], frame["claim_type"], strict=False))
    for t in ASSUMPTIONS:
        for claim in CLAIMS:
            if (t, claim) not in covered:
                add(-1, t, f"no row for claim `{claim}`")
    return pd.DataFrame(issues, columns=["row", "ticker", "issue"])


def summary(frame: pd.DataFrame) -> pd.DataFrame:
    """Rows per firm by status."""
    counts = pd.crosstab(frame["ticker"], frame["status"]).reindex(columns=list(STATUSES), fill_value=0)
    counts["Rows"] = counts.sum(axis=1)
    return counts.reindex(list(ASSUMPTIONS))


def report(path: Path = EVIDENCE_CSV, strict: bool = False) -> int:
    frame = load_evidence(path)
    issues = validate(frame)
    print(f"Sourcing evidence: {path}")
    print(summary(frame).to_string())
    done = int((frame["status"] != "todo").sum())
    print(f"\nRows with evidence recorded: {done} of {len(frame)}")
    if len(issues):
        print("\nProblems:")
        print(issues.to_string(index=False))
        return 1
    if strict and (frame["status"] != "verified").any():
        print("\n--strict: not every row is verified yet.")
        return 1
    print("\nNo structural problems." + ("" if done == len(frame) else " Rows still marked todo."))
    return 0


if __name__ == "__main__":
    sys.exit(report(strict="--strict" in sys.argv))
