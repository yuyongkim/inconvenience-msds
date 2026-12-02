"""Six-dot Japanese braille back to hiragana, for round-trip checks.

The decoder inverts `pipeline.label.ja_kana` and nothing more. It returns the
reading (hiragana, with ー and Latin letters), because that is all the cells
carry: katakana/hiragana and kanji are gone by design. A round trip therefore
compares against `JaResult.reading`, not against the printed label.
"""

from __future__ import annotations

from pipeline.label import ja_kana as J

_BLANK = "⠀"


def _c(dots: str) -> str:
    return J._cell(dots)


_BASE = {_c(d): k for k, d in J.SEION.items()}
_DAKU = {v: k for k, v in J._DAKUTEN_BASE.items()}
_HANDAKU = {v: k for k, v in J._HANDAKUTEN_BASE.items()}
_LATIN = {_c(d): ch for ch, d in J._LATIN.items()}
_DIGITS = {_c(J._LATIN[letter]): str(i) for i, letter in enumerate(J._DIGIT_LETTERS)}
_PUNCT = {_c(d): ch for ch, d in J.PUNCT.items()}

# prefix cell -> {base kana -> two-kana spelling}
_PREFIXED: dict[str, dict[str, str]] = {}
for spelling, (prefix, base) in J._TOKUSHU.items():
    _PREFIXED.setdefault(_c(prefix), {})[base] = spelling
for first, (voicing, row_head) in J._YOON_FIRST.items():
    prefix = {"": J.YOON, "d": J.YOON_DAKU, "h": J.YOON_HANDAKU}[voicing]
    row = next(r for r in J._ROWS.values() if r[0] == row_head)
    for small, idx in J._SMALL_Y_VOWEL.items():
        _PREFIXED.setdefault(_c(prefix), {})[row[idx]] = first + small


def decode_japanese_braille(braille: str) -> str:
    cells = list(braille)
    out, i = [], 0
    while i < len(cells):
        c = cells[i]
        nxt = cells[i + 1] if i + 1 < len(cells) else ""
        if c == _BLANK:
            out.append(" ")
            i += 1
        elif c == _c(J.NUMSIGN):
            i += 1
            while i < len(cells) and (cells[i] in _DIGITS or cells[i] in (_c("2"), _c("3"))):
                if cells[i] in _DIGITS:
                    out.append(_DIGITS[cells[i]])
                elif i + 1 < len(cells) and cells[i + 1] in _DIGITS:
                    out.append("." if cells[i] == _c("2") else ",")
                else:
                    break
                i += 1
            # つなぎ符 and the hyphen share a cell; it is a つなぎ符 only when an
            # ア行/ラ行 kana follows, which is the only place the encoder puts one.
            if (i + 1 < len(cells) and cells[i] == _c(J.TSUNAGI)
                    and _BASE.get(cells[i + 1], "") in "あいうえおらりるれろ"
                    and _BASE.get(cells[i + 1])):
                i += 1
        elif c == _c(J.GAIJI) and (nxt in _LATIN or nxt == _c(J.CAPITAL)):
            i += 1
            caps_word = False
            if i + 1 < len(cells) and cells[i] == _c(J.CAPITAL) and cells[i + 1] == _c(J.CAPITAL):
                caps_word, i = True, i + 2
            while i < len(cells) and cells[i] != _BLANK:
                cap = False
                if not caps_word and cells[i] == _c(J.CAPITAL):
                    cap, i = True, i + 1
                if i >= len(cells) or cells[i] not in _LATIN:
                    break
                letter = _LATIN[cells[i]]
                out.append(letter.upper() if (cap or caps_word) else letter)
                i += 1
        elif c in _PREFIXED and nxt in _BASE and _BASE[nxt] in _PREFIXED[c]:
            out.append(_PREFIXED[c][_BASE[nxt]])
            i += 2
        elif c == _c(J.DAKUTEN) and nxt in _BASE and (_BASE[nxt] in _DAKU or _BASE[nxt] == "う"):
            out.append(_DAKU.get(_BASE[nxt], "ゔ"))
            i += 2
        elif c == _c(J.HANDAKUTEN) and nxt in _BASE and _BASE[nxt] in _HANDAKU:
            out.append(_HANDAKU[_BASE[nxt]])
            i += 2
        elif c == _c(J.SOKUON):
            out.append("っ")
            i += 1
        elif c == _c(J.CHOON):
            out.append("ー")
            i += 1
        elif c in _BASE:
            out.append(_BASE[c])
            i += 1
        elif c == _c(J._HYPHEN):
            out.append("-")
            i += 1
        elif c in _PUNCT:
            out.append(_PUNCT[c])
            i += 1
        else:
            out.append("�")
            i += 1
    return "".join(out)
