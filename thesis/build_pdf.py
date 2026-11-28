"""Build the thesis manuscript as one PDF (thesis/The_Price_of_Calm_thesis.pdf).

    python thesis/build_pdf.py        # or: make thesis-pdf

Chapters are joined in order, links to other repository files are turned into plain text
(they do not work inside a PDF), and pandoc writes a .docx that LibreOffice converts to PDF.
The contents list is generated from the chapter headings (no page numbers).
Needs pypandoc-binary (in requirements.txt) and LibreOffice (`soffice`) on the PATH.
"""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import pypandoc

THESIS = Path(__file__).resolve().parent
OUT = THESIS / "The_Price_of_Calm_thesis.pdf"
CHAPTERS = [
    "00_abstract.md", "01_introduction.md", "02_literature_review.md", "03_research_design.md",
    "04_data_and_methods.md", "05_results_case_study.md", "06_results_panel.md",
    "07_discussion.md", "08_conclusion.md", "09_appendix.md", "references.md",
]
FRONT = """---
title: "The Price of Calm"
subtitle: "Supply-chain proximity, seasonality and risk in listed fashion retail. A pre-registered test of a business narrative."
author: "Michael Arman Partovifar"
date: "Working draft, ongoing project. Built from the repository on {today}."
---

"""
CREDIT = ("© 2026 Michael Arman Partovifar. Licensed under CC BY 4.0 "
          "(https://creativecommons.org/licenses/by/4.0/): you may share and adapt this work, with credit to the author. "
          "Source and data notice: https://github.com/mpartovifar/the-price-of-calm\n\n")
LINK = re.compile(r"\[([^\]]+)\]\((?!https?://|#)[^)]+\)")


def plain(text: str) -> str:
    """Replace links to repository files by their text."""
    return LINK.sub(r"\1", text)


def main() -> int:
    from datetime import date

    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if not soffice:
        print("LibreOffice (soffice) not found; cannot convert to PDF.", file=sys.stderr)
        return 1
    body = "\n\n".join(plain((THESIS / name).read_text(encoding="utf-8")) for name in CHAPTERS)
    heads = [m for name in CHAPTERS for m in re.findall(r"^# (.+)$", (THESIS / name).read_text(encoding="utf-8"), re.M)]
    contents = "# Contents\n\n" + "\n".join(f"- {h}" for h in heads) + "\n\n"
    source = FRONT.format(today=date.today().isoformat()) + CREDIT + contents + body
    with tempfile.TemporaryDirectory() as tmp:
        docx = Path(tmp) / "The_Price_of_Calm_thesis.docx"
        pypandoc.convert_text(source, "docx", format="markdown+pipe_tables", outputfile=str(docx),
                              extra_args=[])
        subprocess.run([soffice, "--headless", "--convert-to", "pdf", "--outdir", tmp, str(docx)],
                       check=True, capture_output=True, timeout=300)
        shutil.copyfile(Path(tmp) / "The_Price_of_Calm_thesis.pdf", OUT)
    print(f"wrote {OUT.relative_to(THESIS.parent)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
