"""Extract print -> braille example pairs from the 2017 Korean braille handbook.

`data/standards/2017_한글점자규정해설_국립국어원.pdf` sets every braille example in
the HSBRL01 font, whose text layer is braille ASCII. An example is a print span
and a braille span on the same text row (same baseline within 4 pt), the braille
to the right of the print. Sentence examples, where the braille wraps onto
following rows, are skipped: their line breaks follow the handbook's page
width, not the rules.

Braille ASCII here is the North American table, with one exception the
handbook's font makes: '`' and no-break space are a blank cell (the font draws
them empty), where standard braille ASCII would read '`' as dot 4.

The clause (제N항) an example belongs to is the last clause heading seen above
it, which is how the handbook is laid out.

Output: data/standards/ko_rule_examples_2017.json
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
PDF = PROJECT_ROOT / "data" / "standards" / "2017_한글점자규정해설_국립국어원.pdf"
OUT = PROJECT_ROOT / "data" / "standards" / "ko_rule_examples_2017.json"

# North American braille ASCII, index = dot bits (dot n -> bit n-1).
_NABCC = " A1B'K2L@CIF/MSP\"E3H9O6R^DJG>NTQ,*5<-U8V.%[$+X!&;:4\\0Z7(_?W]#Y)="
_TO_CELL = {ch: chr(0x2800 + i) for i, ch in enumerate(_NABCC)}
_TO_CELL.update({ch.lower(): cell for ch, cell in _TO_CELL.items() if ch.isalpha()})
_TO_CELL.update({"{": _TO_CELL["["], "}": _TO_CELL["]"], "|": _TO_CELL["\\"], "~": _TO_CELL["^"],
                 "`": "⠀", "\xa0": "⠀"})

CLAUSE = re.compile(r"^제(\d+)항")
HANGUL = re.compile(r"[가-힣]")
# A usable example is a short word or phrase: Hangul, digits and the common
# punctuation only. Rule sentences that end in an inline symbol ("붙임표( ⠤")
# are prose quoting a cell, not an example, and fail this.
EXAMPLE = re.compile(r"^[가-힣0-9 .,!?·\-]{1,20}$")
OLD_LETTER_CLAUSES = range(19, 29)   # 제19~28항: 옛글자, outside modern labels


def to_unicode(ascii_braille: str) -> str | None:
    out = []
    for ch in ascii_braille:
        if ch not in _TO_CELL:
            return None
        out.append(_TO_CELL[ch])
    return "".join(out)


def main() -> int:
    import fitz  # PyMuPDF

    doc = fitz.open(PDF)
    pairs, clause = [], None
    for pno, page in enumerate(doc):
        rows: list[tuple[float, float, str, str]] = []   # (y, x, font, text)
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                for span in line["spans"]:
                    text = span["text"]
                    if text.strip("\xa0 "):
                        rows.append((round(span["bbox"][1]), span["bbox"][0], span["font"], text))
        rows.sort()
        for i, (y, x, font, text) in enumerate(rows):
            m = CLAUSE.match(text.strip())
            if m and "HSBRL" not in font:
                clause = int(m.group(1))
            if "HSBRL" in font or not HANGUL.search(text) or not EXAMPLE.match(text.strip()):
                continue
            # the braille span immediately to the right on the same row
            right = [r for r in rows if abs(r[0] - y) <= 4 and r[1] > x and "HSBRL" in r[2]]
            if not right:
                continue
            nearest = min(right, key=lambda r: r[1])
            between = [r for r in rows if abs(r[0] - y) <= 4 and x < r[1] < nearest[1] and "HSBRL" not in r[2]]
            if between:
                continue
            cells = to_unicode(nearest[3].strip("\xa0 "))
            if cells is None:
                continue
            pairs.append({"page": pno + 1, "clause": clause, "print": text.strip(), "braille": cells,
                          "old_letters": clause in OLD_LETTER_CLAUSES})
    OUT.write_text(json.dumps({
        "source": "국립국어원, 2017 한국 점자 규정 해설 (data/standards/)",
        "method": "same-row print/braille span pairs; see scripts/extract_rule_examples.py",
        "count": len(pairs),
        "pairs": pairs,
    }, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(pairs)} pairs -> {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
