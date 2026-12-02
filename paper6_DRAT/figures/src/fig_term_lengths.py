"""How long label terms are in braille, against how many cells each reference face holds.

One row per measured domain x language pair, in the order of the fit-rate
figure. The thin line spans the 10th to 90th percentile of cells per term, the
thick bar the middle half, and the white dot is the median. Shaded bands mark
the capacity of the faces: up to 8 cells (35 x 25 mm front), up to 32 or 34
cells (60 x 45 mm front, 110 x 30 mm side), and beyond every face. Capacity is
a ceiling: a term within it can still fail where a line break falls.
Data: the length histogram in paper6_DRAT/version.json ("cell_lengths").

    python paper6_DRAT/figures/src/fig_term_lengths.py
"""

from __future__ import annotations

import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, NullLocator

import data
import labels
import style

X_MIN, X_MAX = 1.6, 230
TICKS = [2, 4, 8, 16, 32, 64, 128]


def capacities() -> dict[str, int]:
    p = data.pilot()
    return {face: p["cells_per_line"][face] * p["lines_per_face"][face] for face in labels.FACE_ORDER}


def main() -> None:
    style.setup()
    hist = data.cell_histograms()
    rows = [(d, l, hist[d][l]) for d in labels.DOMAIN_ORDER if d in hist
            for l in labels.LANG_ORDER if l in hist[d]]
    n = len(rows)
    cap = capacities()
    small = cap["carton_30ml_front"]
    large = max(cap["carton_150ml_front"], cap["carton_side_long"])
    mid = min(cap["carton_150ml_front"], cap["carton_side_long"])

    height_mm = 30 + 6.2 * n
    fig, ax = plt.subplots(figsize=(style.PAGE_WIDTH_MM * style.MM, height_mm * style.MM))
    fig.subplots_adjust(left=0.30, right=0.90, top=1 - 19 / height_mm, bottom=11 / height_mm)
    ax.set_xscale("log", base=2)
    ax.set_xlim(X_MIN, X_MAX)
    ax.set_ylim(-0.7, n - 0.3)

    bands = [(X_MIN, small, style.GREY_FAINT, f"Within the\n35 × 25 mm front\n(up to {small} cells)"),
             (small, large, "#F3F3F3", f"Within only the\n60 × 45 mm front ({mid})\nor 110 × 30 mm side ({large})"),
             (large, X_MAX, "white", "Longer than\nevery face")]
    for lo, hi, fill, text in bands:
        ax.axvspan(lo, hi, color=fill, zorder=0, linewidth=0)
        ax.text((lo * hi) ** 0.5, 1.0, text, transform=ax.get_xaxis_transform(), ha="center", va="bottom",
                fontsize=style.FONT_SIZE_SMALL, color=style.GREY_DARK, linespacing=1.2)
    for x in (small, mid, large):
        ax.axvline(x, color=style.GREY_MID, linewidth=0.5, linestyle=(0, (2, 1.5)), zorder=1)

    ys = list(range(n))[::-1]
    for y, (domain, lang, h) in zip(ys, rows):
        q10, q25, q50, q75, q90 = (data.quantile(h, q) for q in (0.10, 0.25, 0.50, 0.75, 0.90))
        ax.plot([q10, q90], [y, y], color=style.INK, linewidth=0.6, zorder=3, solid_capstyle="butt")
        ax.plot([q25, q75], [y, y], color=style.INK, linewidth=3.2, zorder=3, solid_capstyle="butt")
        ax.scatter([q50], [y], s=14, facecolor="white", edgecolor=style.INK, linewidths=0.6, zorder=4)
        ax.text(1.01, y, f"{q50}", transform=ax.get_yaxis_transform(), ha="left", va="center",
                fontsize=style.FONT_SIZE_SMALL)
    ax.text(1.01, n - 0.3, "median\ncells", transform=ax.get_yaxis_transform(), ha="left", va="bottom",
            fontsize=style.FONT_SIZE_SMALL, color=style.GREY_DARK, linespacing=1.1)

    ax.set_yticks(ys)
    ax.set_yticklabels([f"{labels.DOMAINS[d]}, {labels.LANGS[l]} (n = {sum(h.values()):,})" for d, l, h in rows])
    ax.xaxis.set_major_locator(FixedLocator(TICKS))
    ax.xaxis.set_minor_locator(NullLocator())
    ax.set_xticklabels([str(t) for t in TICKS])
    ax.set_xlabel("Braille cells per term (log scale). Bar: middle half of terms; line: 10th to 90th percentile; dot: median")
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.tick_params(axis="y", length=0)
    style.save(fig, "term_lengths")


if __name__ == "__main__":
    main()
