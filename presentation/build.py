"""Build the deck and the one-page infographic in English, Spanish and German.

    python presentation/build.py            # writes presentation/The_Price_of_Calm.{en,es,de}.pptx
                                            # and presentation/infographic.{en,es,de}.png

The text lives in content.py. The decks are build outputs (gitignored, published as release
assets); the three infographics are tracked because the READMEs show them.
"""

from __future__ import annotations

import sys
import textwrap
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from pptx import Presentation  # noqa: E402
from pptx.dml.color import RGBColor  # noqa: E402
from pptx.util import Emu, Inches, Pt  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from content import AUTHOR, LANGS, SLIDES  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(__file__).resolve().parent
NAVY, GOLD, GREY, WHITE = RGBColor(0x14, 0x2A, 0x4A), RGBColor(0xC9, 0x9A, 0x2E), RGBColor(0x55, 0x5F, 0x6B), RGBColor(255, 255, 255)
W, H = Inches(13.333), Inches(7.5)
CREDIT = f"© 2026 {AUTHOR} · CC BY 4.0 · github.com/mpartovifar/the-price-of-calm"


def _text(slide, x, y, w, h, text, size=18, bold=False, color=NAVY, align=None):
    box = slide.shapes.add_textbox(x, y, w, h)
    frame = box.text_frame
    frame.word_wrap = True
    paragraph = frame.paragraphs[0]
    paragraph.text = text
    paragraph.font.size, paragraph.font.bold, paragraph.font.color.rgb = Pt(size), bold, color
    paragraph.font.name = "Calibri"
    if align:
        paragraph.alignment = align
    return box


def _title(slide, text, number):
    bar = slide.shapes.add_shape(1, 0, 0, W, Inches(0.18))
    bar.fill.solid()
    bar.fill.fore_color.rgb = GOLD
    bar.line.fill.background()
    _text(slide, Inches(0.6), Inches(0.35), Inches(12.1), Inches(1.2), text, size=28, bold=True)
    _text(slide, Inches(12.2), Inches(7.0), Inches(0.9), Inches(0.4), str(number), size=12, color=GREY)


def _bullets(slide, items, top=Inches(1.8), size=20):
    box = slide.shapes.add_textbox(Inches(0.8), top, Inches(11.7), Inches(5))
    frame = box.text_frame
    frame.word_wrap = True
    for i, item in enumerate(items):
        paragraph = frame.paragraphs[0] if i == 0 else frame.add_paragraph()
        paragraph.text = "•  " + item
        paragraph.font.size, paragraph.font.name = Pt(size), "Calibri"
        paragraph.font.color.rgb = NAVY
        paragraph.space_after = Pt(14)


def _table(slide, header, rows, top=Inches(1.9)):
    cols = len(header)
    shape = slide.shapes.add_table(len(rows) + 1, cols, Inches(0.6), top, Inches(12.1), Inches(0.6) * (len(rows) + 1))
    table = shape.table
    for c, label in enumerate(header):
        cell = table.cell(0, c)
        cell.text = label
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        cell.text_frame.paragraphs[0].font.color.rgb = WHITE
        cell.text_frame.paragraphs[0].font.size = Pt(15)
        cell.text_frame.paragraphs[0].font.bold = True
    for r, row in enumerate(rows, start=1):
        for c, value in enumerate(row):
            cell = table.cell(r, c)
            cell.text = value
            cell.text_frame.paragraphs[0].font.size = Pt(14)
    return table


def _pick(value, lang):
    return value[lang] if isinstance(value, dict) else value


def build_deck(lang: str) -> Path:
    prs = Presentation()
    prs.slide_width, prs.slide_height = W, H
    blank = prs.slide_layouts[6]
    for number, spec in enumerate(SLIDES, start=1):
        slide = prs.slides.add_slide(blank)
        kind = spec["kind"]
        if kind == "title":
            slide.background.fill.solid()
            slide.background.fill.fore_color.rgb = NAVY
            _text(slide, Inches(0.8), Inches(0.7), Inches(11.7), Inches(1.2), _pick(spec["title"], lang), size=48, bold=True, color=WHITE)
            _text(slide, Inches(0.8), Inches(1.9), Inches(11.7), Inches(1.0), _pick(spec["subtitle"], lang), size=24, color=GOLD)
            _text(slide, Inches(0.8), Inches(3.0), Inches(11.7), Inches(1.4), _pick(spec["claim"], lang), size=20, color=WHITE)
            for i, (big, label) in enumerate(spec["stats"]):
                x = Inches(0.8 + i * 4.1)
                _text(slide, x, Inches(4.6), Inches(3.8), Inches(1.0), big, size=44, bold=True, color=GOLD)
                _text(slide, x, Inches(5.6), Inches(3.8), Inches(1.0), _pick(label, lang), size=14, color=WHITE)
            _text(slide, Inches(0.8), Inches(6.8), Inches(11.7), Inches(0.4), AUTHOR, size=14, color=WHITE)
            continue
        _title(slide, _pick(spec["title"], lang), number)
        if kind == "bullets":
            _bullets(slide, [_pick(b, lang) for b in spec["bullets"]])
        elif kind == "table":
            _table(slide, [_pick(h, lang) for h in spec["header"]], [[_pick(v, lang) for v in row] for row in spec["rows"]])
            if spec.get("note"):
                _text(slide, Inches(0.6), Inches(6.2), Inches(12.1), Inches(0.9), _pick(spec["note"], lang), size=16, color=GREY)
        elif kind == "cards":
            for i, (tag, name, body) in enumerate(spec["cards"]):
                x = Inches(0.6 + i * 4.1)
                _text(slide, x, Inches(2.0), Inches(3.8), Inches(0.5), tag, size=16, bold=True, color=GOLD)
                _text(slide, x, Inches(2.5), Inches(3.8), Inches(0.8), _pick(name, lang), size=24, bold=True)
                _text(slide, x, Inches(3.4), Inches(3.8), Inches(3.0), _pick(body, lang), size=16, color=GREY)
        elif kind == "columns":
            for i, (head, items) in enumerate(spec["columns"]):
                x = Inches(0.6 + i * 4.1)
                _text(slide, x, Inches(1.9), Inches(3.8), Inches(0.6), _pick(head, lang), size=22, bold=True, color=GOLD)
                box = slide.shapes.add_textbox(x, Inches(2.6), Inches(3.8), Inches(4.2))
                frame = box.text_frame
                frame.word_wrap = True
                for j, item in enumerate(items):
                    paragraph = frame.paragraphs[0] if j == 0 else frame.add_paragraph()
                    paragraph.text = "•  " + _pick(item, lang)
                    paragraph.font.size, paragraph.font.name = Pt(16), "Calibri"
                    paragraph.font.color.rgb = NAVY
                    paragraph.space_after = Pt(10)
        elif kind == "image":
            picture = slide.shapes.add_picture(str(ROOT / spec["image"]), Inches(0.6), Inches(1.7), height=Inches(4.6))
            if picture.width > Inches(12.1):
                ratio = Inches(12.1) / picture.width
                picture.width, picture.height = Emu(int(picture.width * ratio)), Emu(int(picture.height * ratio))
            _text(slide, Inches(0.6), Inches(6.4), Inches(12.1), Inches(0.9), _pick(spec["note"], lang), size=14, color=GREY)
    _text(prs.slides[len(prs.slides) - 1], Inches(0.6), Inches(7.0), Inches(11.0), Inches(0.4), CREDIT, size=11, color=GREY)
    path = OUT / f"The_Price_of_Calm.{lang}.pptx"
    prs.save(path)
    return path


INFOGRAPHIC = {
    "en": ("The Price of Calm", "Inditex is calm. The reason is not shown.",
           [("3.0x", "volatility, Temu over Zara\n2021-2024"), ("1.5x", "same ratio, unseen data\n2025-2026"),
            ("~40%", "lower idiosyncratic volatility\nthan European peers"), ("0", "evidence of a seasonal alpha\nacross 16 seasons")],
           "Only one near-shored large retailer is listed, so near-shoring cannot be isolated."),
    "es": ("El precio de la calma", "Inditex es estable. No se demuestra la razón.",
           [("3,0x", "volatilidad, Temu sobre Zara\n2021-2024"), ("1,5x", "mismo cociente, datos no vistos\n2025-2026"),
            ("~40%", "menos volatilidad idiosincrática\nque los pares europeos"), ("0", "evidencia de alfa estacional\nen 16 temporadas")],
           "Solo hay un gran minorista con near-shoring cotizado: no se puede aislar."),
    "de": ("Der Preis der Ruhe", "Inditex ist ruhig. Der Grund ist nicht gezeigt.",
           [("3,0x", "Volatilität, Temu zu Zara\n2021-2024"), ("1,5x", "gleiches Verhältnis, ungesehene Daten\n2025-2026"),
            ("~40%", "geringere idiosynkratische Volatilität\nals europäische Wettbewerber"), ("0", "Hinweise auf saisonales Alpha\nüber 16 Saisons")],
           "Nur ein großer Near-Shoring-Händler ist börsennotiert: Near-Shoring lässt sich nicht isolieren."),
}


def build_infographic(lang: str) -> Path:
    title, sub, cards, foot = INFOGRAPHIC[lang]
    fig = plt.figure(figsize=(12, 6.2), facecolor="#142A4A")
    fig.text(0.04, 0.88, title, color="white", fontsize=30, fontweight="bold")
    fig.text(0.04, 0.80, sub, color="#C99A2E", fontsize=17)
    for i, (big, label) in enumerate(cards):
        x = 0.04 + i * 0.24
        fig.text(x, 0.50, big, color="#C99A2E", fontsize=40, fontweight="bold")
        # wrap to the column width so long German and Spanish labels cannot run into the next column
        fig.text(x, 0.36, textwrap.fill(label.replace("\n", " "), width=24), color="white", fontsize=12, va="top")
    fig.text(0.04, 0.10, foot, color="white", fontsize=12)
    fig.text(0.04, 0.03, CREDIT, color="#C99A2E", fontsize=10)
    path = OUT / f"infographic.{lang}.png"
    fig.savefig(path, dpi=150, facecolor=fig.get_facecolor())
    plt.close(fig)
    return path


def main() -> None:
    for lang in LANGS:
        print(build_deck(lang).name, build_infographic(lang).name)


if __name__ == "__main__":
    main()
