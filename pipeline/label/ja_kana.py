"""Japanese text to six-dot Japanese braille (日本点字, kana).

Japanese braille writes pronunciation in kana. It does not distinguish hiragana
from katakana, and it has no kanji: a kanji term must be read first and written
as its reading. Cosmetic ingredient display names (JCIA 成分表示名称) are mostly
katakana, so most of what a label needs is a kana-to-cell mapping; the hard part
is the minority with kanji (ヒアルロン酸Ｎａ, 加水分解コラーゲン), whose reading this
module takes from pykakasi and reports as unverified.

Cells. The kana cells follow the row rule of the Japanese code: a vowel cell
(あ1 い12 う14 え124 お24) plus a consonant component (か行 +6, さ行 +56,
た行 +35, な行 +3, は行 +36, ま行 +356, ら行 +5; や行 and わ行 lower the vowel and
add 4). 濁音符 5 and 半濁音符 6 precede the kana; 拗音符 4, 拗濁音符 45 and
拗半濁音符 46 precede the base kana of a ゃゅょ syllable. The 外来語 combinations
(ティ, ファ, ヴァ...) use 疑問符 26 and 句点符 256 as prefixes. These were
checked against the kana definitions in liblouis `ja-rokutenkanji.utb`
(tests/test_label_ja_kana.py parses that file and compares every kana).

What this module does not do:
- 分かち書き (word division) beyond the spaces already in the input. A compound
  such as 加水分解コラーゲン is written unspaced and flagged.
- The long-vowel spelling rule for kanji readings is applied (おう -> お + ー for
  Sino-Japanese readings), but readings themselves are not verified.
"""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass, field

from pipeline.ko_braille import dots_to_braille

# ---------------------------------------------------------------------------
# Cell tables (dot strings, converted to Unicode below)
# ---------------------------------------------------------------------------

_VOWEL = {"a": "1", "i": "12", "u": "14", "e": "124", "o": "24"}
_ROW_ADD = {"k": "6", "s": "56", "t": "35", "n": "3", "h": "36", "m": "356", "r": "5"}
_ROWS = {
    "": "あいうえお", "k": "かきくけこ", "s": "さしすせそ", "t": "たちつてと",
    "n": "なにぬねの", "h": "はひふへほ", "m": "まみむめも", "r": "らりるれろ",
}


def _merge(*dot_groups: str) -> str:
    return "".join(sorted(set("".join(dot_groups))))


def _build_seion() -> dict[str, str]:
    table: dict[str, str] = {}
    for row, kana in _ROWS.items():
        for vowel, ch in zip("aiueo", kana):
            table[ch] = _merge(_VOWEL[vowel], _ROW_ADD.get(row, ""))
    table.update({"や": "34", "ゆ": "346", "よ": "345", "わ": "3", "を": "35", "ん": "356"})
    return table


SEION = _build_seion()

# 濁音・半濁音: prefix + the plain kana.
_DAKUTEN_BASE = dict(zip(
    "がぎぐげござじずぜぞだぢづでどばびぶべぼ",
    "かきくけこさしすせそたちつてとはひふへほ",
))
_HANDAKUTEN_BASE = dict(zip("ぱぴぷぺぽ", "はひふへほ"))

DAKUTEN = "5"
HANDAKUTEN = "6"
YOON = "4"
YOON_DAKU = "45"
YOON_HANDAKU = "46"
SOKUON = "2"          # っ
CHOON = "25"          # ー
NUMSIGN = "3456"      # 数符
TSUNAGI = "36"        # 第1つなぎ符: digit followed by ア行/ラ行 kana
GAIJI = "56"          # 外字符: introduces a Latin letter sequence
CAPITAL = "6"         # 大文字符; doubled for an all-capital word
QUESTION_PREFIX = "26"   # 疑問符, used as a prefix in 外来語 spellings
KUTEN_PREFIX = "256"     # 句点符, likewise

# 拗音: first kana + small ゃゅょ -> (prefix, base kana).
_YOON_FIRST = {
    "き": ("", "か"), "し": ("", "さ"), "ち": ("", "た"), "に": ("", "な"),
    "ひ": ("", "は"), "み": ("", "ま"), "り": ("", "ら"),
    "ぎ": ("d", "か"), "じ": ("d", "さ"), "ぢ": ("d", "た"), "び": ("d", "は"),
    "ぴ": ("h", "は"),
}
_SMALL_Y_VOWEL = {"ゃ": 0, "ゅ": 2, "ょ": 4}   # index into the a-i-u-e-o row

# 外来語 (特殊音) two-kana spellings -> (prefix dots, base kana).
_TOKUSHU = {
    "いぇ": (YOON, "え"), "きぇ": (YOON, "け"), "しぇ": (YOON, "せ"),
    "ちぇ": (YOON, "て"), "にぇ": (YOON, "ね"), "ひぇ": (YOON, "へ"),
    "じぇ": (YOON_DAKU, "せ"),
    "うぁ": (QUESTION_PREFIX, "あ"), "うぃ": (QUESTION_PREFIX, "い"),
    "うぇ": (QUESTION_PREFIX, "え"), "うぉ": (QUESTION_PREFIX, "お"),
    "くぁ": (QUESTION_PREFIX, "か"), "くぃ": (QUESTION_PREFIX, "き"),
    "くぇ": (QUESTION_PREFIX, "け"), "くぉ": (QUESTION_PREFIX, "こ"),
    "つぁ": (QUESTION_PREFIX, "た"), "つぃ": (QUESTION_PREFIX, "ち"),
    "つぇ": (QUESTION_PREFIX, "て"), "つぉ": (QUESTION_PREFIX, "と"),
    "ふぁ": (QUESTION_PREFIX, "は"), "ふぃ": (QUESTION_PREFIX, "ひ"),
    "ふぇ": (QUESTION_PREFIX, "へ"), "ふぉ": (QUESTION_PREFIX, "ほ"),
    "ぐぁ": (KUTEN_PREFIX, "か"), "ぐぃ": (KUTEN_PREFIX, "き"),
    "ぐぇ": (KUTEN_PREFIX, "け"), "ぐぉ": (KUTEN_PREFIX, "こ"),
    "ゔぁ": (KUTEN_PREFIX, "は"), "ゔぃ": (KUTEN_PREFIX, "ひ"),
    "ゔぇ": (KUTEN_PREFIX, "へ"), "ゔぉ": (KUTEN_PREFIX, "ほ"),
    "とぅ": (QUESTION_PREFIX, "つ"), "どぅ": (KUTEN_PREFIX, "つ"),
    "すぃ": (YOON, "し"), "てぃ": (YOON, "ち"),
    "ずぃ": (YOON_DAKU, "し"), "でぃ": (YOON_DAKU, "ち"),
    "てゅ": (YOON_HANDAKU, "つ"), "ふゅ": (YOON_HANDAKU, "ゆ"), "ふょ": (YOON_HANDAKU, "よ"),
    "でゅ": ("456", "つ"), "ゔゅ": ("456", "ゆ"), "ゔょ": ("456", "よ"),
}

PUNCT = {"、": "56", "。": "256", "？": "26", "！": "235", "・": "5"}
_DIGIT_LETTERS = "jabcdefghi"   # 0-9 share the cells of a-j
_LATIN = {
    "a": "1", "b": "12", "c": "14", "d": "145", "e": "15", "f": "124", "g": "1245",
    "h": "125", "i": "24", "j": "245", "k": "13", "l": "123", "m": "134", "n": "1345",
    "o": "135", "p": "1234", "q": "12345", "r": "1235", "s": "234", "t": "2345",
    "u": "136", "v": "1236", "w": "2456", "x": "1346", "y": "13456", "z": "1356",
}
_HYPHEN = "36"


def _cell(dots: str) -> str:
    return dots_to_braille("-".join(dots)) if dots else "⠀"


# ---------------------------------------------------------------------------
# Normalisation
# ---------------------------------------------------------------------------

def _kata_to_hira(text: str) -> str:
    out = []
    for ch in text:
        code = ord(ch)
        if 0x30A1 <= code <= 0x30F6:
            out.append(chr(code - 0x60))
        else:
            out.append(ch)
    return "".join(out)


def _is_kanji(ch: str) -> bool:
    return "一" <= ch <= "鿿" or ch == "々"


def _is_kana(ch: str) -> bool:
    return "ぁ" <= ch <= "ゖ" or ch in "ーゔ"


@dataclass
class JaResult:
    braille: str
    reading: str                    # the kana actually written
    flags: list[str] = field(default_factory=list)


def _long_vowel_spelling(reading: str) -> str:
    """Sino-Japanese おう/こう... are written with 長音符: こうそ -> こーそ.

    Applied only to readings generated for kanji, where the う is a length mark.
    Kana the label itself prints are written as printed.
    """
    o_row = set("おこそとのほもよろごぞどぼぽょ")
    u_row = set("うくすつぬふむゆるぐずづぶぷゅ")
    out = []
    for i, ch in enumerate(reading):
        if ch == "う" and i > 0 and (reading[i - 1] in o_row or reading[i - 1] in u_row):
            out.append("ー")
        else:
            out.append(ch)
    return "".join(out)


def _read_kanji(span: str) -> str:
    import pykakasi  # noqa: PLC0415 — only needed when a label contains kanji

    kks = pykakasi.kakasi()
    return "".join(_long_vowel_spelling(item["hira"]) for item in kks.convert(span))


def to_reading(text: str) -> tuple[str, list[str]]:
    """Normalise width, read kanji, and fold katakana into hiragana."""
    flags: list[str] = []
    text = unicodedata.normalize("NFKC", text)
    out, i = [], 0
    while i < len(text):
        if _is_kanji(text[i]):
            j = i
            while j < len(text) and _is_kanji(text[j]):
                j += 1
            span = text[i:j]
            reading = _read_kanji(span)
            flags.append(f"kanji_reading_unverified:{span}={reading}")
            out.append(reading)
            i = j
        else:
            out.append(text[i])
            i += 1
    reading = _kata_to_hira("".join(out))
    # 読点 shares its cell with 外字符 and 句点 with 句点符; the space after them
    # is what tells a reader (and the decoder) which is meant, so it is part of
    # what gets written.
    reading = re.sub(r"([、。])(?=[^ ])", lambda m: m.group(1) + " ", reading)
    return reading, flags


# ---------------------------------------------------------------------------
# Encoder
# ---------------------------------------------------------------------------

def _kana_cells(reading: str, i: int) -> tuple[str, int] | None:
    pair = reading[i:i + 2]
    if pair in _TOKUSHU:
        prefix, base = _TOKUSHU[pair]
        return _cell(prefix) + _cell(SEION[base]), 2
    if len(pair) == 2 and pair[1] in _SMALL_Y_VOWEL and pair[0] in _YOON_FIRST:
        voicing, row_head = _YOON_FIRST[pair[0]]
        row = next(r for r in _ROWS.values() if r[0] == row_head)
        base = row[_SMALL_Y_VOWEL[pair[1]]]
        prefix = {"": YOON, "d": YOON_DAKU, "h": YOON_HANDAKU}[voicing]
        return _cell(prefix) + _cell(SEION[base]), 2
    ch = reading[i]
    if ch in SEION:
        return _cell(SEION[ch]), 1
    if ch in _DAKUTEN_BASE:
        return _cell(DAKUTEN) + _cell(SEION[_DAKUTEN_BASE[ch]]), 1
    if ch in _HANDAKUTEN_BASE:
        return _cell(HANDAKUTEN) + _cell(SEION[_HANDAKUTEN_BASE[ch]]), 1
    if ch == "ゔ":
        return _cell(DAKUTEN) + _cell(SEION["う"]), 1
    if ch == "っ":
        return _cell(SOKUON), 1
    if ch == "ー":
        return _cell(CHOON), 1
    return None


def _latin_word(reading: str, i: int) -> tuple[str, int]:
    j = i
    while j < len(reading) and reading[j].isascii() and reading[j].isalpha():
        j += 1
    word = reading[i:j]
    cells = _cell(GAIJI)
    if len(word) > 1 and word.isupper():
        cells += _cell(CAPITAL) + _cell(CAPITAL)
        cells += "".join(_cell(_LATIN[c.lower()]) for c in word)
    else:
        for c in word:
            if c.isupper():
                cells += _cell(CAPITAL)
            cells += _cell(_LATIN[c.lower()])
    return cells, j


def _number(reading: str, i: int) -> tuple[str, int]:
    j = i
    cells = _cell(NUMSIGN)
    while j < len(reading) and (reading[j].isdigit() or
                                (reading[j] in ",." and j + 1 < len(reading) and reading[j + 1].isdigit())):
        ch = reading[j]
        if ch.isdigit():
            cells += _cell(_LATIN[_DIGIT_LETTERS[int(ch)]])
        elif ch == ".":
            cells += _cell("2")      # 小数点
        else:
            cells += _cell("3")      # 位取り点 / comma inside a number
        j += 1
    # ア行・ラ行 kana after a number would read as digits a-e: 第1つなぎ符.
    if j < len(reading) and reading[j] in "あいうえおらりるれろ":
        cells += _cell(TSUNAGI)
    return cells, j


def encode_japanese_braille(text: str) -> JaResult:
    reading, flags = to_reading(text)
    out, i = [], 0
    while i < len(reading):
        ch = reading[i]
        if ch == " ":
            out.append("⠀")
            i += 1
            continue
        if ch.isdigit():
            cells, i = _number(reading, i)
            out.append(cells)
            continue
        if ch.isascii() and ch.isalpha():
            cells, i = _latin_word(reading, i)
            out.append(cells)
            continue
        kana = _kana_cells(reading, i)
        if kana:
            out.append(kana[0])
            i += kana[1]
            continue
        if ch in PUNCT:
            out.append(_cell(PUNCT[ch]))
        elif ch == "-":
            out.append(_cell(_HYPHEN))
        else:
            flags.append(f"unsupported_char:{ch}")
        i += 1
    return JaResult(braille="".join(out), reading=reading, flags=flags)
