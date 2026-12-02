"""Paper 6 manuscript .docx with every figure in the body, after the paragraph that first cites it.

The Markdown manuscript keeps the captions as a list at the end (DRAT order;
format_check.py counts them there). For the .docx each caption moves under its
figure, placed after the first paragraph of the main text that cites it, and
the end list is dropped. The alt-text section stays. Figure files come from
figures/src/numbering.py, so caption N gets Fig<N>_<name>_<version>.png.

    PYTHONIOENCODING=utf-8 python paper6_DRAT/tools/build_docx.py <out.docx>
"""

from __future__ import annotations

import json
import re
import sys
import tempfile
from pathlib import Path

PAPER = Path(__file__).resolve().parents[1]
ROOT = PAPER.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(PAPER / "figures" / "src"))

from md_to_docx import convert  # noqa: E402
from numbering import FIGURE_NUMBER  # noqa: E402

VERSION = json.loads((PAPER / "version.json").read_text(encoding="utf-8"))["version"]
CAPTIONS, MAIN_START, MAIN_END = "## Figure captions", "## 1. Introduction", "## Disclosure statement"
CITE = re.compile(r"Figs?\.\s*(\d+)")
CAPTION = re.compile(r"^\*\*Fig\. (\d+)\.\*\*")


def figure_files() -> dict[int, str]:
    return {n: f"Fig{n}_{name}_{VERSION}.png" for name, n in FIGURE_NUMBER.items()}


def split_captions(lines: list[str]) -> tuple[list[str], dict[int, str]]:
    """Remove the caption section; return the other lines and {number: caption line}."""
    start = lines.index(CAPTIONS)
    end = next(i for i in range(start + 1, len(lines)) if lines[i].startswith("## "))
    caps = {int(m.group(1)): line for line in lines[start:end] if (m := CAPTION.match(line))}
    return lines[:start] + lines[end:], caps


def place(lines: list[str], caps: dict[int, str]) -> list[str]:
    files = figure_files()
    out, placed, in_main = [], set(), False
    for line in lines:
        out.append(line)
        if line == MAIN_START:
            in_main = True
        elif line == MAIN_END:
            in_main = False
        if not in_main or line.startswith(("#", "|", "**Table")):
            continue
        for n in dict.fromkeys(int(x) for x in CITE.findall(line)):
            if n not in placed:
                out += ["", f"{caps[n]} (figures/{files[n]})"]
                placed.add(n)
    if placed != set(caps):
        raise SystemExit(f"figures never cited in the main text: {sorted(set(caps) - placed)}")
    return out


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        raise SystemExit("usage: build_docx.py <out.docx>")
    lines = (PAPER / f"draft_en_{VERSION}.md").read_text(encoding="utf-8").split("\n")
    body, caps = split_captions(lines)
    text = "\n".join(place(body, caps))
    with tempfile.TemporaryDirectory() as tmp:
        md = Path(tmp) / f"draft_en_{VERSION}_docx.md"
        md.write_text(text, encoding="utf-8")
        convert(md, Path(argv[0]), fig_dir=PAPER / "figures")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
