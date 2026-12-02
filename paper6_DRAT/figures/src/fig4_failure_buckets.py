"""Fig. 4: round-trip failures by cause, for every domain x language pair that has any.

Values are `vocabulary.<domain>.<lang>.failure_buckets` in
the results file in paper6_DRAT/version.json. One grey for all bars: the row label names the
cause, so colour carries nothing.

    python paper6_DRAT/figures/src/fig4_failure_buckets.py
"""

from __future__ import annotations

import matplotlib.pyplot as plt

import data
import labels
import style


def main() -> None:
    style.setup()
    groups = [(d, l, s) for d, l, s in data.vocab_rows(labels.DOMAIN_ORDER, labels.LANG_ORDER)
              if data.failures(s)]
    rows = []                         # (label, count) or (group header, None)
    for d, l, s in groups:
        rows.append((f"{labels.DOMAINS[d]}, {labels.LANGS[l]}: {data.failures(s)} of {s['n']:,} terms", None))
        for bucket, count in sorted(s["failure_buckets"].items(), key=lambda kv: -kv[1]):
            rows.append((labels.BUCKETS[bucket], count))
    n = len(rows)
    height_mm = 16 + 4.4 * n
    fig, ax = plt.subplots(figsize=(style.PAGE_WIDTH_MM * style.MM, height_mm * style.MM))
    fig.subplots_adjust(left=0.36, right=0.95, top=1 - 3 / height_mm, bottom=13 / height_mm)
    ys = list(range(n))[::-1]
    top = max(c for _, c in rows if c)
    for y, (text, count) in zip(ys, rows):
        if count is None:
            ax.text(-0.02, y, text, transform=ax.get_yaxis_transform(), ha="right", va="center",
                    fontsize=style.FONT_SIZE, weight="bold")
            continue
        ax.barh(y, count, height=0.62, color=style.GREY_DARK, linewidth=0)
        ax.text(count + top * 0.01, y, str(count), va="center", ha="left", fontsize=style.FONT_SIZE_SMALL)
        ax.text(-0.02, y, text, transform=ax.get_yaxis_transform(), ha="right", va="center",
                fontsize=style.FONT_SIZE_SMALL)
    ax.set_yticks([])
    ax.set_ylim(-0.7, n - 0.3)
    ax.set_xlim(0, top * 1.08)
    ax.set_xlabel("Terms that failed validation (round trip or a character outside the braille block)")
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    style.save(fig, "Fig4_failure_buckets")


if __name__ == "__main__":
    main()
