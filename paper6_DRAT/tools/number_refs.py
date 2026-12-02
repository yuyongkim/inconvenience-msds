"""Turn a keyed manuscript source into the numbered manuscript.

Source files (paper6_DRAT/src/*_src_vN.md) cite with keys, e.g. [@paper1] or
[@crpd; @kr_adda], and end with a reference section whose entries start with
"[@key] ". This script numbers the keys in order of first citation in the body,
rewrites the citations as [n] / [n, m] / [n-m], writes the reference list in
that order, and fails if a key is cited but not defined, or defined but never
cited. A second source (the Korean version) can reuse the English numbering.

    python paper6_DRAT/tools/number_refs.py [--overwrite] <src_en> <out_en> [<src_ko> <out_ko>]

--overwrite is for building a version that has not been released yet; a
released _vN file is never rebuilt in place (copy to vN+1 instead).
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

CITE = re.compile(r"\[(@[\w-]+(?:;\s*@[\w-]+)*)\]")
ENTRY = re.compile(r"^\[@([\w-]+)\]\s+(.*)$")
REF_HEADINGS = ("## References", "## 참고문헌")


def split(text: str) -> tuple[str, str, str]:
    """body, reference heading line, reference block + anything after it."""
    for head in REF_HEADINGS:
        i = text.find("\n" + head + "\n")
        if i >= 0:
            return text[:i + 1], head, text[i + 1 + len(head) + 1:]
    raise SystemExit("no reference heading found")


def parse_entries(block: str) -> tuple[dict[str, str], str]:
    entries, tail_lines, in_refs = {}, [], True
    for line in block.splitlines():
        m = ENTRY.match(line)
        if m and in_refs:
            entries[m.group(1)] = m.group(2)
        elif line.startswith("## ") or line.startswith("---"):
            in_refs = False
            tail_lines.append(line)
        elif not in_refs:
            tail_lines.append(line)
    return entries, "\n".join(tail_lines)


def order_of_keys(body: str) -> list[str]:
    order = []
    for m in CITE.finditer(body):
        for key in re.findall(r"@([\w-]+)", m.group(1)):
            if key not in order:
                order.append(key)
    return order


def compress(nums: list[int]) -> str:
    nums = sorted(set(nums))
    parts, start = [], None
    for i, n in enumerate(nums):
        if start is None:
            start = n
        if i + 1 == len(nums) or nums[i + 1] != n + 1:
            parts.append(str(start) if start == n else (f"{start}, {n}" if n == start + 1 else f"{start}-{n}"))
            start = None
    return "[" + ", ".join(parts) + "]"


def render(src: Path, numbering: dict[str, int] | None) -> tuple[str, dict[str, int]]:
    body, head, block = split(src.read_text(encoding="utf-8"))
    entries, tail = parse_entries(block)
    order = order_of_keys(body)
    numbering = numbering or {k: i + 1 for i, k in enumerate(order)}
    missing = [k for k in order if k not in entries]
    unused = [k for k in entries if k not in order]
    if missing or unused:
        raise SystemExit(f"{src.name}: cited but undefined {missing}; defined but uncited {unused}")
    if set(order) != set(numbering):
        raise SystemExit(f"{src.name}: key set differs from the English source")
    body = CITE.sub(lambda m: compress([numbering[k] for k in re.findall(r"@([\w-]+)", m.group(1))]), body)
    refs = "\n\n".join(f"[{numbering[k]}] {entries[k]}" for k in sorted(entries, key=numbering.get))
    out = body + head + "\n\n" + refs + "\n" + ("\n" + tail.strip() + "\n" if tail.strip() else "")
    return out, numbering


def main(argv: list[str]) -> int:
    overwrite = "--overwrite" in argv
    argv = [a for a in argv if a != "--overwrite"]
    pairs = list(zip(argv[0::2], argv[1::2]))
    numbering = None
    for src, dst in pairs:
        text, numbering = render(Path(src), numbering)
        if Path(dst).exists() and not overwrite:
            raise SystemExit(f"{dst} exists; versioned files are never overwritten")
        Path(dst).write_text(text, encoding="utf-8")
        print(f"wrote {dst}: {len(numbering)} references")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
