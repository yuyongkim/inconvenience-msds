"""One record's four tier-1 fields on a 35 x 25 mm face, drawn at true scale.

The braille, the line breaks and the fit verdict come from pipeline.label
(transcribe_text with the MFDS cosmetics grid), and the dot positions from
pipeline.label.render_svg, so the figure cannot drift from the code that
writes the print files. Printed at 170 mm wide, 1 mm in the figure is 1 mm on
the pack. The computed fields are also written to face_example_record_<version>.json.

    python paper6_DRAT/figures/src/fig_face_example.py
"""

from __future__ import annotations

import json
import sys

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle

import style

sys.path.insert(0, str(style.PROJECT_ROOT))

from pipeline.label import compose, geometry, render_svg, transcribe  # noqa: E402
from pipeline.label.languages import get_language  # noqa: E402

RECORD = style.PROJECT_ROOT / "data" / "label" / "examples" / "cosmetic_toner_v1.json"
FACE_MM = (35.0, 25.0)            # reference face: carton_30ml_front in the pilot results
SPEC = "kr_mfds_cosmetics_2026"
LANGS = ["ko", "en", "es", "ja"]
LANG_NAMES = {"ko": "Korean", "en": "English (UEB uncontracted)", "es": "Spanish", "ja": "Japanese (kana)"}

PANEL_W = 40.0
PANEL_GAP = (style.PAGE_WIDTH_MM - 4 * PANEL_W) / 3
LABEL_H = 9.0
DRAW_H = 44.0


def verdict(res, max_cells: int, max_lines: int) -> str:
    widest = max(len(line) for line in res.lines)
    if res.fits:
        return f"{len(res.lines)} lines of up to {widest} cells: fits"
    if widest > max_cells and len(res.lines) <= max_lines:
        return f"one word needs {widest} cells (line holds {max_cells})"
    return f"{res.cells} cells, needs {len(res.lines)} lines ({max_lines} available)"


def draw_panel(ax, x0, top, lang_code, res, spec, max_cells, max_lines):
    margin = geometry.face_margin()
    fw, fh = FACE_MM
    y_face_top = top - LABEL_H
    ax.add_patch(Rectangle((x0, y_face_top - fh), fw, fh, fill=False, linewidth=0.6, edgecolor=style.INK))
    ax.add_patch(Rectangle((x0 + margin, y_face_top - fh + margin), fw - 2 * margin, fh - 2 * margin,
                           fill=False, linewidth=0.4, edgecolor=style.GREY_MID, linestyle=(0, (1.5, 1.2))))
    r = spec.dot_diameter / 2
    bx, by = x0 + margin, y_face_top - margin          # block origin: top-left of first cell
    for li, line in enumerate(res.lines):
        for ci, ch in enumerate(line):
            outside = li >= max_lines or ci >= max_cells
            for n, (col, row) in render_svg._DOT_POS.items():
                if n not in render_svg._dots(ch):
                    continue
                cx = bx + r + ci * spec.cell_pitch + col * spec.dot_pitch
                cy = by - r - li * spec.line_pitch - row * spec.dot_pitch
                ax.add_patch(Circle((cx, cy), r, linewidth=0.35, edgecolor=style.INK,
                                    facecolor="white" if outside else style.INK))
    ax.text(x0, top, LANG_NAMES[lang_code], ha="left", va="top", fontsize=style.FONT_SIZE, weight="bold")
    ax.text(x0, top - 3.6, f"print: {res.text}", ha="left", va="top", fontsize=style.FONT_SIZE_SMALL)
    ax.text(x0, top - LABEL_H - DRAW_H + 1.0, verdict(res, max_cells, max_lines),
            ha="left", va="bottom", fontsize=style.FONT_SIZE_SMALL)


def main() -> None:
    style.setup()
    record = json.loads(RECORD.read_text(encoding="utf-8"))
    spec = geometry.get_spec(SPEC)
    max_cells = geometry.cells_per_line(FACE_MM[0], spec)
    max_lines = geometry.lines_per_face(FACE_MM[1], spec)
    results = []
    for code in LANGS:
        text = compose.tier1_text(record, code)
        results.append(transcribe.transcribe_text(text, get_language(code), record_id=record["id"],
                                                  face=FACE_MM, spec=spec))

    width = style.PAGE_WIDTH_MM
    height = LABEL_H + DRAW_H + 8.0
    fig = plt.figure(figsize=(width * style.MM, height * style.MM))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, width)
    ax.set_ylim(0, height)
    ax.set_aspect("equal")
    ax.axis("off")
    top = height - 1.0
    for i, (code, res) in enumerate(zip(LANGS, results)):
        draw_panel(ax, i * (PANEL_W + PANEL_GAP), top, code, res, spec, max_cells, max_lines)

    # 10 mm scale bar, bottom right.
    sx, sy = width - 12.0, 2.0
    ax.plot([sx, sx + 10], [sy, sy], color=style.INK, linewidth=0.8)
    ax.text(sx + 5, sy + 0.8, "10 mm", ha="center", va="bottom", fontsize=style.FONT_SIZE_SMALL)
    style.save(fig, "face_example")

    sidecar = {
        "record": str(RECORD.relative_to(style.PROJECT_ROOT)).replace("\\", "/"),
        "face_mm": FACE_MM, "spec": SPEC, "cells_per_line": max_cells, "lines_per_face": max_lines,
        "fields": [{"lang": r.lang, "text": r.text, "braille": r.braille, "cells": r.cells,
                    "lines": r.lines, "fits": r.fits, "roundtrip_ok": r.roundtrip_ok, "flags": r.flags}
                   for r in results],
    }
    out = style.FIG_DIR / f"face_example_record_{style.VERSION}.json"
    out.write_text(json.dumps(sidecar, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
