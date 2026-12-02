"""True-scale SVG of a braille block, in millimetres.

Two outputs from one geometry:
- `die` — dots only, one fill colour, no text. This is the layer a die maker or
  a UV/screen printer works from; GlobalVision's artwork guidance asks for
  braille on its own layer in a unique overprint colour, left-aligned.
- `proof` — the same dots over faint empty-dot positions, with the print text
  and the measurements underneath, for a sighted reviewer or a 점역·교정사.

The SVG uses mm as the user unit (viewBox in mm, width/height with "mm"), so
it opens at physical size in Illustrator, Inkscape and browsers.
"""

from __future__ import annotations

from xml.sax.saxutils import escape

from pipeline.label.geometry import DotSpec, block_size

# Dot n of a cell -> (column, row). Dots 1-3 left column top to bottom, 4-6 right.
_DOT_POS = {1: (0, 0), 2: (0, 1), 3: (0, 2), 4: (1, 0), 5: (1, 1), 6: (1, 2)}

DIE_COLOUR = "#E4007F"      # a spot colour unlikely to collide with artwork
PROOF_EMPTY = "#D9D9D9"
PROOF_INK = "#111111"


def _dots(ch: str) -> list[int]:
    value = ord(ch) - 0x2800
    return [n for n in range(1, 7) if value & (1 << (n - 1))]


def _circles(lines: list[str], spec: DotSpec, x0: float, y0: float,
             fill: str, empty: str | None) -> list[str]:
    r = spec.dot_diameter / 2
    out = []
    for li, line in enumerate(lines):
        for ci, ch in enumerate(line):
            present = set(_dots(ch))
            for n, (col, row) in _DOT_POS.items():
                cx = x0 + r + ci * spec.cell_pitch + col * spec.dot_pitch
                cy = y0 + r + li * spec.line_pitch + row * spec.dot_pitch
                if n in present:
                    out.append(f'<circle cx="{cx:.3f}" cy="{cy:.3f}" r="{r:.3f}" fill="{fill}"/>')
                elif empty:
                    out.append(f'<circle cx="{cx:.3f}" cy="{cy:.3f}" r="{r * 0.35:.3f}" fill="{empty}"/>')
    return out


def render(lines: list[str], spec: DotSpec, *, mode: str = "die",
           caption: list[str] | None = None, title: str = "braille") -> str:
    n_cells = max((len(line) for line in lines), default=0)
    w, h = block_size(n_cells, len(lines), spec)
    pad = 2.0
    caption = caption if mode == "proof" else None
    caption_h = 4.0 * len(caption) + 2 if caption else 0
    total_w, total_h = w + 2 * pad, h + 2 * pad + caption_h
    body = [f"<title>{escape(title)}</title>"]
    if mode == "proof":
        body.append(f'<rect x="{pad:.3f}" y="{pad:.3f}" width="{w:.3f}" height="{h:.3f}" '
                    f'fill="none" stroke="#9E9E9E" stroke-width="0.1" stroke-dasharray="0.6 0.6"/>')
        body += _circles(lines, spec, pad, pad, PROOF_INK, PROOF_EMPTY)
        for i, text in enumerate(caption or []):
            y = pad + h + 4.0 * (i + 1)
            body.append(f'<text x="{pad:.3f}" y="{y:.3f}" font-size="2.6" '
                        f'font-family="sans-serif" fill="#333">{escape(text)}</text>')
    else:
        body += _circles(lines, spec, pad, pad, DIE_COLOUR, None)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{total_w:.3f}mm" '
            f'height="{total_h:.3f}mm" viewBox="0 0 {total_w:.3f} {total_h:.3f}">'
            + "".join(body) + "</svg>")
