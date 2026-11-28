"""Draw the thesis figures from the committed tables (thesis/figures/).

    python thesis/make_figures.py        # or: make thesis-pdf (runs first)

Reads reports/tables/panel_c_vols.md and panel_c_decomposition.md, so every plotted number
is a number printed in the tables. Two figures: idiosyncratic volatility by firm, and the
split of the Zara-Temu volatility gap. Direct labels carry the values; colour only separates
the firm in focus from its peers, so the charts also read in greyscale.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
TABLES = ROOT / "reports" / "tables"
OUT = Path(__file__).resolve().parent / "figures"

INK, MUTED, GRID = "#1f2933", "#52606d", "#d9dee3"
FOCUS, PEER = "#c2410c", "#8b98a5"
NAMES = {"PDD": "PDD (Temu)", "BABA": "Alibaba", "JD": "JD.com", "VIPS": "Vipshop",
         "ITX.MC": "Inditex", "HM-B.ST": "H&M", "NXT.L": "Next",
         "ABF.L": "Associated British Foods", "ZAL.DE": "Zalando", "ASC.L": "ASOS"}


def rows(name: str) -> list[list[str]]:
    """Cells of each data row of a pandas-style markdown table."""
    out = []
    for line in (TABLES / name).read_text(encoding="utf-8").splitlines():
        if line.startswith("|") and not re.match(r"^\|[:\-| ]+\|$", line):
            out.append([c.strip() for c in line.strip("|").split("|")])
    return out[1:]


def style(ax) -> None:
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(colors=MUTED, length=0)
    ax.xaxis.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def volatility() -> Path:
    data = []
    for cell, vol in rows("panel_c_vols.md"):
        data.append((NAMES[re.findall(r"'([^']+)'", cell)[1]], float(vol),
                     re.findall(r"'([^']+)'", cell)[0]))
    # Two peer groups, each on its own common sample, so rank within a group only.
    ypos, y, groups = [], 0.0, []
    for g in ("C1", "C2"):
        members = sorted((d for d in data if d[2] == g), key=lambda r: r[1])
        for d in members:
            ypos.append((y, d))
            y += 1
        groups.append((g, y - len(members), y - 1))
        y += 0.8
    fig, ax = plt.subplots(figsize=(7.2, 4.6), dpi=200)
    for y, (name, vol, _) in ypos:
        focus = name in ("PDD (Temu)", "Inditex")
        ax.barh(y, vol, height=0.62, color=FOCUS if focus else PEER)
        ax.text(vol + 0.8, y, f"{vol:.1f}", va="center", color=INK, fontsize=9)
    for g, lo, hi in groups:
        ax.text(71, (lo + hi) / 2, "Chinese e-commerce\nADRs" if g == "C1" else "European fashion\nand retail",
                ha="right", va="center", color=MUTED, fontsize=8.5, style="italic")
    data = [d for _, d in ypos]
    ax.set_yticks([y for y, _ in ypos], [d[0] for d in data], color=INK, fontsize=9)
    ax.set_xlim(0, 72)
    ax.invert_yaxis()
    ax.set_xlabel("Idiosyncratic volatility, % annualised (four-factor residual)", color=MUTED, fontsize=9)
    ax.set_title("Idiosyncratic volatility by firm, in two peer groups",
                 loc="left", color=INK, fontsize=11, fontweight="bold")
    style(ax)
    fig.text(0.01, 0.01, "Orange: the two firms in focus. Grey: peers. Each group has its own common sample: compare within a group (section 6.4).",
             color=MUTED, fontsize=7.5)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    path = OUT / "fig_volatility_by_firm.png"
    fig.savefig(path)
    plt.close(fig)
    return path


def decomposition() -> Path:
    parts = {r[0].split(" (")[0].replace("Region / sector", "Region or sector"): (float(r[2]), float(r[3]))
             for r in rows("panel_c_decomposition.md") if not r[0].startswith("Total")}
    order = ["Inditex-specific", "PDD-specific", "Region or sector"]
    fig, ax = plt.subplots(figsize=(7.2, 2.6), dpi=200)
    left = 0.0
    for key in order:
        ratio, share = parts[key]
        ax.barh(0, share, left=left, height=0.5, color=FOCUS if key == "Inditex-specific" else PEER,
                edgecolor="white", linewidth=2)
        ax.text(left + share / 2, 0, f"{share:.1f}%", ha="center", va="center", color="white",
                fontsize=10, fontweight="bold")
        ax.text(left + share / 2, -0.42, f"{key}\n({ratio:.2f}x)", ha="center", va="top", color=INK, fontsize=8.5)
        left += share
    ax.set_xlim(0, 100)
    ax.set_ylim(-1.1, 0.7)
    ax.axis("off")
    ax.set_title("Almost half of the Temu-Inditex volatility gap is Inditex's own calm",
                 loc="left", color=INK, fontsize=11, fontweight="bold")
    fig.text(0.01, 0.02, "Share of the log gap (total 2.80x), common sample. Exploratory, no standard errors (section 6.5).",
             color=MUTED, fontsize=7.5)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    path = OUT / "fig_gap_decomposition.png"
    fig.savefig(path)
    plt.close(fig)
    return path


def main() -> int:
    OUT.mkdir(exist_ok=True)
    for path in (volatility(), decomposition()):
        print(f"wrote {path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
