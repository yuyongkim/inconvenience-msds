"""True-scale PDF spec sheet: every language field of one label on A4.

Printed at 100% (no "fit to page"), the dots land at their physical positions,
so the sheet doubles as a check that a field fits the face before a die is cut.
Each block shows the print text, the braille at scale, the cell and line count,
the face it was laid out for, and any flags the layout raised.
"""

from __future__ import annotations

from pathlib import Path

from pipeline.label.geometry import DotSpec, block_size

FONT_FILES = {
    "body": Path(r"C:\Windows\Fonts\malgun.ttf"),       # Hangul + Latin
    "ja": Path(r"C:\Windows\Fonts\msgothic.ttc"),       # kana + kanji
}
_DOT_POS = {1: (0, 0), 2: (0, 1), 3: (0, 2), 4: (1, 0), 5: (1, 1), 6: (1, 2)}


def _register_fonts() -> dict[str, str]:
    from reportlab.pdfbase import pdfmetrics  # noqa: PLC0415
    from reportlab.pdfbase.ttfonts import TTFont  # noqa: PLC0415

    names = {}
    for key, path in FONT_FILES.items():
        name = f"label-{key}"
        if path.exists():
            if name not in pdfmetrics.getRegisteredFontNames():
                pdfmetrics.registerFont(TTFont(name, str(path), subfontIndex=0))
            names[key] = name
        else:
            names[key] = "Helvetica"
    return names


def _draw_block(c, lines: list[str], spec: DotSpec, x_mm: float, y_top_mm: float, page_h_mm: float) -> None:
    from reportlab.lib.units import mm  # noqa: PLC0415

    r = spec.dot_diameter / 2
    for li, line in enumerate(lines):
        for ci, ch in enumerate(line):
            value = ord(ch) - 0x2800
            for n, (col, row) in _DOT_POS.items():
                cx = x_mm + r + ci * spec.cell_pitch + col * spec.dot_pitch
                cy = y_top_mm + r + li * spec.line_pitch + row * spec.dot_pitch
                if value & (1 << (n - 1)):
                    c.circle(cx * mm, (page_h_mm - cy) * mm, r * mm, stroke=0, fill=1)


def render_sheet(path: Path, title: str, blocks: list[dict], spec: DotSpec) -> Path:
    """blocks: [{lang, text, lines, face, flags}] — one per language field."""
    from reportlab.lib.pagesizes import A4  # noqa: PLC0415
    from reportlab.lib.units import mm  # noqa: PLC0415
    from reportlab.pdfgen import canvas  # noqa: PLC0415

    fonts = _register_fonts()
    path.parent.mkdir(parents=True, exist_ok=True)
    page_w_mm, page_h_mm = A4[0] / mm, A4[1] / mm
    c = canvas.Canvas(str(path), pagesize=A4)
    c.setTitle(title)
    margin, y = 15.0, 15.0

    def text(s: str, size: float, x: float, y_mm: float, lang: str = "body") -> None:
        c.setFont(fonts["ja" if lang == "ja" else "body"], size)
        c.drawString(x * mm, (page_h_mm - y_mm) * mm, s)

    text(title, 13, margin, y)
    y += 6
    text(f"Print at 100% scale. Grid: {spec.label}; cell {spec.cell_pitch} mm, "
         f"line {spec.line_pitch} mm, dot {spec.dot_diameter} mm.", 8, margin, y)
    y += 8
    for block in blocks:
        lines = block["lines"]
        w, h = block_size(max((len(line) for line in lines), default=0), len(lines), spec)
        needed = 14 + h + 6
        if y + needed > page_h_mm - margin:
            c.showPage()
            y = margin
        text(f"[{block['lang']}] {block['text']}", 9, margin, y, block["lang"])
        y += 5
        face = block.get("face")
        meta = f"{max((len(line) for line in lines), default=0)} cells x {len(lines)} lines, {w:.1f} x {h:.1f} mm"
        if face:
            meta += f"  |  face {face[0]} x {face[1]} mm"
        if block.get("flags"):
            meta += "  |  " + ", ".join(block["flags"])
        text(meta, 7, margin, y)
        y += 4
        _draw_block(c, lines, spec, margin, y, page_h_mm)
        y += h + 8
    c.save()
    return path
