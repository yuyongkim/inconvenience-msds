"""Fig. 3: share of terms that fit each reference face, by domain and language.

Dot plot, one row per measured domain x language pair, one marker shape per
face (shape carries identity, so the figure reads in greyscale). Values are
`vocabulary.<domain>.<lang>.fit_rate` in the results file in paper6_DRAT/version.json.

    python paper6_DRAT/figures/src/fig3_fit_rates.py
"""

from __future__ import annotations

import matplotlib.pyplot as plt

import data
import labels
import style

MARKERS = {
    "carton_30ml_front": dict(marker="o", facecolor=style.INK, edgecolor=style.INK),
    "carton_150ml_front": dict(marker="s", facecolor="white", edgecolor=style.INK),
    "carton_side_long": dict(marker="^", facecolor=style.GREY_MID, edgecolor=style.INK),
}


def main() -> None:
    style.setup()
    rows = data.vocab_rows(labels.DOMAIN_ORDER, labels.LANG_ORDER)
    n = len(rows)
    fig, ax = plt.subplots(figsize=(style.PAGE_WIDTH_MM * style.MM, (18 + 6.2 * n) * style.MM))
    fig.subplots_adjust(left=0.30, right=0.97, top=0.93, bottom=0.10)
    ys = list(range(n))[::-1]
    for y, (domain, lang, s) in zip(ys, rows):
        ax.axhline(y, color=style.GREY_FAINT, linewidth=0.5, zorder=0)
        for face in labels.FACE_ORDER:
            ax.scatter(100 * s["fit_rate"][face], y, s=16, linewidths=0.5, zorder=3,
                       label=labels.FACES[face] if y == ys[0] else None, **MARKERS[face])
    ax.set_yticks(ys)
    ax.set_yticklabels([f"{labels.DOMAINS[d]}, {labels.LANGS[l]} (n = {s['n']:,})" for d, l, s in rows])
    ax.set_xlim(-2, 102)
    ax.set_xticks(range(0, 101, 20))
    ax.set_xlabel("Terms that fit the face (%)")
    ax.set_ylim(-0.7, n - 0.3)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.legend(loc="lower center", bbox_to_anchor=(0.35, 1.0), ncol=3, frameon=False,
              fontsize=style.FONT_SIZE_SMALL, handletextpad=0.3, columnspacing=1.2)
    style.save(fig, "Fig3_fit_rates")


if __name__ == "__main__":
    main()
