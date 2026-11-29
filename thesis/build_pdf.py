"""Build the thesis manuscript as one PDF (thesis/The_Price_of_Calm_thesis.pdf).

    python thesis/build_pdf.py        # or: make thesis-pdf

Chapters are joined in order, links to other repository files are turned into plain text
(they do not work inside a PDF), and pandoc writes a .docx that LibreOffice converts to PDF.
Figures come from thesis/make_figures.py. The footer carries page numbers, and the contents
list gets them in a second pass: the PDF is built once, the page of each chapter heading is
read from it with pdftotext, and the document is built again with those numbers.
Needs pypandoc-binary (in requirements.txt) and LibreOffice (`soffice`) on the PATH.
"""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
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
date: "Preprint, not peer reviewed. Working paper built from the repository on {today}."
---

"""
CREDIT = ("© 2026 Michael Arman Partovifar. Licensed under CC BY 4.0 "
          "(https://creativecommons.org/licenses/by/4.0/): you may share and adapt this work, with credit to the author. "
          "Cite as: https://doi.org/10.5281/zenodo.24635861. This is research, not investment advice. Source and data notice: https://github.com/mpartovifar/the-price-of-calm\n\n")
LINK = re.compile(r"(?<!!)\[([^\]]+)\]\((?!https?://|#)[^)]+\)")


def plain(text: str) -> str:
    """Replace links to repository files by their text."""
    return LINK.sub(r"\1", text)


FOOTER = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    '<w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
    '<w:p><w:pPr><w:jc w:val="center"/></w:pPr><w:r><w:fldChar w:fldCharType="begin"/></w:r>'
    '<w:r><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>'
    '<w:r><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:t>1</w:t></w:r>'
    '<w:r><w:fldChar w:fldCharType="end"/></w:r></w:p></w:ftr>'
)


def add_footer(docx: Path) -> None:
    """Add a centred page-number footer to every section of a pandoc .docx."""
    with zipfile.ZipFile(docx) as zin:
        files = {n: zin.read(n) for n in zin.namelist()}
    files["word/footer1.xml"] = FOOTER.encode()
    files["[Content_Types].xml"] = files["[Content_Types].xml"].replace(
        b"</Types>", b'<Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/></Types>')
    rels = files["word/_rels/document.xml.rels"].decode()
    rels = rels.replace("</Relationships>", '<Relationship Id="rIdFooter1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer1.xml"/></Relationships>')
    files["word/_rels/document.xml.rels"] = rels.encode()
    doc = files["word/document.xml"].decode()
    ref = '<w:footerReference w:type="default" r:id="rIdFooter1"/>'
    if "<w:sectPr" in doc:
        doc = re.sub(r"(<w:sectPr[^>]*>)", lambda m: m.group(1) + ref, doc)
    else:
        doc = doc.replace("</w:body>", f"<w:sectPr>{ref}</w:sectPr></w:body>")
    if 'xmlns:r=' not in doc.split(">", 2)[1] + doc[:600]:
        doc = doc.replace("<w:document ", '<w:document xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" ', 1)
    files["word/document.xml"] = doc.encode()
    with zipfile.ZipFile(docx, "w", zipfile.ZIP_DEFLATED) as zout:
        for n, data in files.items():
            zout.writestr(n, data)


def render(source: str, tmp: Path, soffice: str) -> Path:
    docx = tmp / "The_Price_of_Calm_thesis.docx"
    pypandoc.convert_text(source, "docx", format="markdown+pipe_tables", outputfile=str(docx),
                          extra_args=[f"--resource-path={THESIS}"])
    add_footer(docx)
    subprocess.run([soffice, "--headless", "--convert-to", "pdf", "--outdir", str(tmp), str(docx)],
                   check=True, capture_output=True, timeout=300)
    return tmp / "The_Price_of_Calm_thesis.pdf"


def heading_pages(pdf: Path, heads: list[str]) -> dict[str, int]:
    """Page of each chapter heading: the first page after the contents that starts a line with it."""
    pages = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], check=True, capture_output=True,
                           text=True).stdout.split("\f")
    found: dict[str, int] = {}
    start = 0
    for head in heads:
        for i in range(start, len(pages)):
            if re.search(rf"^\s*{re.escape(head)}\s*$", pages[i], re.M):
                found[head] = i + 1
                start = i
                break
    return found


def main() -> int:
    from datetime import date

    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if not soffice:
        print("LibreOffice (soffice) not found; cannot convert to PDF.", file=sys.stderr)
        return 1
    if shutil.which("pdftotext") is None:
        print("pdftotext (poppler-utils) not found; cannot number the contents.", file=sys.stderr)
        return 1
    body = "\n\n".join(plain((THESIS / name).read_text(encoding="utf-8")) for name in CHAPTERS)
    heads = [m for name in CHAPTERS for m in re.findall(r"^# (.+)$", (THESIS / name).read_text(encoding="utf-8"), re.M)]

    def build(pages: dict[str, int], tmp: Path) -> Path:
        lines = [f"- {h} ... {pages[h]}" if h in pages else f"- {h} ... 00" for h in heads]
        contents = "# Contents\n\n" + "\n".join(lines) + "\n\n"
        source = FRONT.format(today=date.today().isoformat()) + CREDIT + contents + body
        return render(source, tmp, soffice)

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        first = build({}, tmp)
        pages = heading_pages(first, heads)
        missing = [h for h in heads if h not in pages]
        if missing:
            print(f"headings not found for page numbers: {missing}", file=sys.stderr)
        final = build(pages, tmp)
        shutil.copyfile(final, OUT)
    print(f"wrote {OUT.relative_to(THESIS.parent)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
