"""Fig. 1: the label pipeline (compose, encode, layout, validate, export) and the benchmark path.

    python paper6_DRAT/figures/src/fig1_pipeline.py
"""

from __future__ import annotations

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

import style

STAGES = [
    ("Product record", "JSON: domain,\nbrand, product\ntype, face size"),
    ("Compose", "tier-1 text per\nlanguage from\ndomain templates"),
    ("Encode", "KO: 2017 rules\nEN: en-ueb-g1\nES: es-g1\nJA: kana encoder"),
    ("Layout", "cells per line and\nlines per face; wrap\nat spaces; split words\nat encoder-safe points"),
    ("Validate", "round trip (all codes);\nKO rule checker;\nflags kept with\nthe output"),
    ("Export", "die SVG, proof SVG,\nA4 PDF at 100%,\nBRF, Unicode text"),
]
BENCH = [
    ("Vocabulary corpus", "5 domains, 4 languages,\nofficial and register terms"),
    ("Handbook gold set", "284 print/braille pairs\n(2017 rules handbook)"),
    ("Baselines", "liblouis ko-g1, ko-g2,\nen-ueb-g2 (contracted)"),
]
TIER2 = ("Tier 2 (full list)", "ingredients, hazard\nstatements; marker and\naudio route")


def box(ax, x, y, w, h, title, body, *, dashed=False, fill="white"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=1.2",
                                linewidth=0.6, edgecolor=style.INK, facecolor=fill,
                                linestyle=(0, (2, 1.5)) if dashed else "-"))
    ax.text(x + w / 2, y + h - 2.4, title, ha="center", va="top", fontsize=style.FONT_SIZE, weight="bold")
    ax.text(x + w / 2, y + h - 6.4, body, ha="center", va="top", fontsize=style.FONT_SIZE_SMALL,
            linespacing=1.25)


def arrow(ax, p, q, *, dashed=False):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=6, linewidth=0.6,
                                 color=style.INK, linestyle=(0, (2, 1.5)) if dashed else "-",
                                 shrinkA=0, shrinkB=0))


def main() -> None:
    style.setup()
    width, height = style.PAGE_WIDTH_MM, 78.0
    fig = plt.figure(figsize=(width * style.MM, height * style.MM))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, width)
    ax.set_ylim(0, height)
    ax.axis("off")

    n = len(STAGES)
    gap = 4.0
    w = (width - 4 - gap * (n - 1)) / n
    h, y = 25.0, 46.0
    xs = [2 + i * (w + gap) for i in range(n)]
    for i, (title, body) in enumerate(STAGES):
        box(ax, xs[i], y, w, h, title, body, fill=style.GREY_FAINT if title in ("Encode", "Validate") else "white")
        if i:
            arrow(ax, (xs[i - 1] + w, y + h / 2), (xs[i], y + h / 2))
    ax.text(2, y + h + 3, "Production path: one record to print-ready braille in four codes",
            fontsize=style.FONT_SIZE, ha="left", va="bottom")

    # Tier 2 leaves the compose stage for the non-braille route.
    tx, ty, tw, th = xs[1] - 2, 10.0, w + 4, 20.0
    box(ax, tx, ty, tw, th, *TIER2, dashed=True)
    arrow(ax, (xs[1] + w / 2, y), (xs[1] + w / 2, ty + th), dashed=True)

    # Benchmark inputs feed encode and validate in the same code.
    bw = w + 6
    bx0 = xs[2] + 4
    for j, (title, body) in enumerate(BENCH):
        bx = bx0 + j * (bw + 3)
        box(ax, bx, ty, bw, th, title, body)
    ax.text(bx0, ty - 2.4, "Benchmark path: the same encode and validate code over a term corpus",
            fontsize=style.FONT_SIZE, ha="left", va="top")
    arrow(ax, (bx0 + bw / 2, ty + th), (xs[2] + w / 2, y))
    arrow(ax, (bx0 + 2.5 * bw + 3, ty + th), (xs[4] + w / 2, y))
    style.save(fig, "Fig1_pipeline")


if __name__ == "__main__":
    main()
