"""Fit a braille field onto a package face: wrap at word spaces, split safely.

Wrapping happens at blank cells, as it would on a page. A word longer than the
line is the case that matters on packaging, where a face holds five or six
cells and 다이프로필렌글라이콜 needs twenty. Such a word is split only at a
*safe* point: a print index k where encoding the two halves separately gives
exactly the cells of encoding the whole. That rules out splitting inside a
syllable, between a contraction and the vowel it depends on (제17항), or inside
a number or roman span, without the layout knowing any of those rules. Where a
morphological root boundary (Paper 3 lexicon) is also safe, it is preferred,
because a reader meets 다이프로필렌 / 글라이콜 rather than 다이프로필 / 렌글라이콜.

Splitting a word across lines is reported as a flag, never hidden: braille
codes differ on whether and how a split is marked, and a label is better
shortened than split.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from pipeline.label.languages import Language

BLANK = "⠀"


@dataclass
class Layout:
    lines: list[str]
    max_cells: int
    flags: list[str] = field(default_factory=list)

    @property
    def n_lines(self) -> int:
        return len(self.lines)

    @property
    def widest(self) -> int:
        return max((len(line) for line in self.lines), default=0)


def _root_breaks(word: str) -> set[int]:
    try:
        from pipeline.morphology import segment  # noqa: PLC0415 — Korean only, optional
    except ImportError:
        return set()
    breaks, pos = set(), 0
    for piece, _root in segment(word):
        pos += len(piece)
        breaks.add(pos)
    return breaks


def _safe_breaks(word: str, lang: Language) -> list[int]:
    whole = lang.encode(word).braille
    safe = []
    for k in range(1, len(word)):
        if lang.encode(word[:k]).braille + lang.encode(word[k:]).braille == whole:
            safe.append(k)
    return safe


def _split_word(word: str, lang: Language, max_cells: int) -> list[str] | None:
    """Greedy split into braille chunks of <= max_cells, at safe print breaks."""
    safe = _safe_breaks(word, lang)
    roots = _root_breaks(word) if lang.code.startswith("ko") else set()
    chunks, start = [], 0
    while start < len(word):
        rest = lang.encode(word[start:]).braille
        if len(rest) <= max_cells:
            chunks.append(rest)
            return chunks
        fitting = [k for k in safe if k > start and len(lang.encode(word[start:k]).braille) <= max_cells]
        if not fitting:
            return None
        # A root boundary wins if it costs at most two print characters of line.
        preferred = [k for k in fitting if k in roots]
        k = max(preferred) if preferred and max(preferred) >= max(fitting) - 2 else max(fitting)
        chunks.append(lang.encode(word[start:k]).braille)
        start = k
    return chunks


def wrap(text: str, lang: Language, max_cells: int) -> Layout:
    full = lang.encode(text).braille
    if max_cells <= 0:
        return Layout([], max_cells, ["face_too_small"])
    words = text.split()
    per_word = [lang.encode(w).braille for w in words]
    flags: list[str] = []
    if BLANK.join(per_word) != full:
        # Encoding is context-dependent across a space here (a roman span or a
        # number running on), so words cannot be re-encoded alone: wrap the
        # full stream at blanks and do not split words.
        per_word, words = full.split(BLANK), [None] * len(full.split(BLANK))
        flags.append("cross_word_context")

    lines: list[str] = []
    current = ""
    for word, cells in zip(words, per_word):
        pieces = [cells]
        if len(cells) > max_cells:
            split = _split_word(word, lang, max_cells) if word else None
            if split is None:
                flags.append(f"overflow:{len(cells)}>{max_cells}")
                pieces = [cells]
            else:
                flags.append(f"word_split:{len(split)}")
                pieces = split
        for n, piece in enumerate(pieces):
            candidate = piece if not current else current + BLANK + piece
            if len(candidate) <= max_cells or not current:
                current = candidate
            else:
                lines.append(current)
                current = piece
            if n < len(pieces) - 1:      # a split word continues on the next line
                lines.append(current)
                current = ""
    if current:
        lines.append(current)
    return Layout(lines, max_cells, flags)
