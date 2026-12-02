"""Braille labelling policy by jurisdiction and product class: Table 1 as a grid.

Each cell is shaded by instrument, darker for a stronger duty, and names the
instrument in words, so the figure reads in greyscale without a legend lookup.
Hatching marks a draft, or a statute that directs regulators to require braille. Data:
figures/policy_levels_<version>.json; the jurisdictions are checked against the
rows of Table 1 in the English source.

    python paper6_DRAT/figures/src/fig_policy.py
"""

from __future__ import annotations

import json
import re

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

import style

LEVELS = {   # name shown in the cell, fill, text colour
    "mandatory": ("Mandatory", style.INK, "white"),
    "on_request": ("On request", style.GREY_DARK, "white"),
    "encouraged": ("Encouraged", style.GREY_MID, "white"),
    "voluntary": ("Voluntary", style.GREY_LIGHT, style.INK),
    "none": ("None found", "white", style.GREY_MID),
}
FLAGS = {
    "draft": "draft",
    "directed": "statute directs",
    "tactile": "tactile mark",
    "eu": "EU",
    "states": "5 states, pharmacy",
}
HATCHED = {"draft", "directed"}     # not yet a duty on the pack
DATA = style.FIG_DIR / f"policy_levels_{style.VERSION}.json"
SOURCE = style.PAPER_DIR / "src" / f"draft_en_src_{style.VERSION}.md"

LEFT_MM, COL_MM, ROW_MM, GAP_MM, HEAD_MM, FOOT_MM = 34.0, 33.0, 6.2, 0.8, 9.0, 16.0


def table1_jurisdictions() -> list[str]:
    text = SOURCE.read_text(encoding="utf-8")
    block = text.split("**Table 1.**", 1)[1].split("\n### ", 1)[0]
    rows = [line for line in block.splitlines() if line.startswith("| ") and not line.startswith("| Jurisdiction")]
    return [re.match(r"\| ([^|]+?) \|", line).group(1) for line in rows]


def cell(ax, x, y, level, flags):
    name, fill, ink = LEVELS[level]
    w, h = COL_MM - GAP_MM, ROW_MM - GAP_MM
    edge = style.GREY_LIGHT if level == "none" else fill
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.8",
                                facecolor=fill, edgecolor=edge, linewidth=0.5))
    if HATCHED & set(flags):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.8", facecolor="none",
                                    edgecolor="white" if ink == "white" else style.GREY_MID,
                                    hatch="////", linewidth=0))
    label = name + (f" ({', '.join(FLAGS[f] for f in flags)})" if flags else "")
    ax.text(x + w / 2, y + h / 2, label, ha="center", va="center", color=ink, fontsize=style.FONT_SIZE_SMALL,
            bbox=dict(boxstyle="square,pad=0.35", facecolor=fill, edgecolor="none") if HATCHED & set(flags) else None)


def main() -> None:
    style.setup()
    data = json.loads(DATA.read_text(encoding="utf-8"))
    names = [r["jurisdiction"] for r in data["rows"]]
    if names != table1_jurisdictions():
        raise SystemExit(f"Fig. policy rows {names} differ from Table 1 {table1_jurisdictions()}")
    n, cols = len(data["rows"]), data["columns"]
    width = style.PAGE_WIDTH_MM
    height = HEAD_MM + n * ROW_MM + FOOT_MM
    fig = plt.figure(figsize=(width * style.MM, height * style.MM))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, width)
    ax.set_ylim(0, height)
    ax.axis("off")
    plt.rcParams["hatch.linewidth"] = 0.4

    top = height - HEAD_MM
    for j, col in enumerate(cols):
        ax.text(LEFT_MM + j * COL_MM + (COL_MM - GAP_MM) / 2, top + 2.2, col, ha="center", va="bottom",
                fontsize=style.FONT_SIZE, weight="bold")
    for i, row in enumerate(data["rows"]):
        y = top - (i + 1) * ROW_MM
        ax.text(LEFT_MM - 2.0, y + (ROW_MM - GAP_MM) / 2, row["jurisdiction"], ha="right", va="center",
                fontsize=style.FONT_SIZE)
        for j, (level, flags) in enumerate(row["cells"]):
            cell(ax, LEFT_MM + j * COL_MM, y, level, flags)

    # Scale of instruments, strongest first, under the grid.
    x, y = LEFT_MM, 8.0
    ax.text(LEFT_MM - 2.0, y + 1.6, "Stronger duty", ha="right", va="center", fontsize=style.FONT_SIZE_SMALL,
            color=style.GREY_DARK)
    for level in LEVELS:
        name, fill, ink = LEVELS[level]
        ax.add_patch(FancyBboxPatch((x, y), 5.0, 3.2, boxstyle="round,pad=0,rounding_size=0.5", facecolor=fill,
                                    edgecolor=style.GREY_LIGHT if level == "none" else fill, linewidth=0.5))
        ax.text(x + 6.2, y + 1.6, name, va="center", fontsize=style.FONT_SIZE_SMALL)
        x += 22.5
    ax.text(x - 2.0, y + 1.6, "Weaker", va="center", fontsize=style.FONT_SIZE_SMALL, color=style.GREY_DARK)
    ax.add_patch(FancyBboxPatch((LEFT_MM, 2.5), 5.0, 3.2, boxstyle="round,pad=0,rounding_size=0.5",
                                facecolor="white", edgecolor=style.GREY_MID, hatch="////", linewidth=0.5))
    ax.text(LEFT_MM + 6.2, 4.1, "Hatched: not yet a duty on the pack (a draft, or a statute that directs "
            "regulators to require it)", va="center", fontsize=style.FONT_SIZE_SMALL)
    style.save(fig, "policy")


if __name__ == "__main__":
    main()
