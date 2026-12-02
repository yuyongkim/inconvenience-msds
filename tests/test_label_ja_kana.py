"""Japanese kana braille: cells against liblouis's own kana definitions, and round trip."""

from __future__ import annotations

import re

import pytest

from pipeline.ko_braille import dots_to_braille
from pipeline.label import louis_engine
from pipeline.label.ja_kana import encode_japanese_braille
from pipeline.label.ja_kana_decoder import decode_japanese_braille

# `sign <kana> <dots>` lines of ja-rokutenkanji.utb. Its kana cells are the
# standard six-dot ones; only its katakana/kanji wrappers differ from 日本点字.
_SIGN = re.compile(r"^(?:sign|always)\s+(\S+)\s+([0-9-]+)", re.M)


def _liblouis_kana() -> dict[str, str]:
    path = louis_engine.table_dir() / "ja-rokutenkanji.utb"
    if not path.exists():
        pytest.skip("liblouis tables not installed")
    out = {}
    for kana, dots in _SIGN.findall(path.read_text(encoding="utf-8")):
        if all("ぁ" <= ch <= "ゖ" for ch in kana) and kana not in out:
            out[kana] = "".join(dots_to_braille(group) for group in dots.split("-"))
    return out


def test_every_hiragana_definition_matches_liblouis():
    reference = _liblouis_kana()
    # Small kana standing alone and the archaic ゐゑ are not label text.
    skip = set("ぁぃぅぇぉゃゅょゐゑ")
    checked = 0
    for kana, cells in reference.items():
        if set(kana) & skip and len(kana) == 1:
            continue
        assert encode_japanese_braille(kana).braille == cells, kana
        checked += 1
    assert checked >= 100


@pytest.mark.parametrize("text", [
    "グリセリン", "トコフェロール", "ティーツリー", "ジャスミン", "ヴィーガン",
    "ＢＧ", "ＰＥＧ－１００", "ＣＩ７７４９１", "ギョーザ", "ウォーター", "１アミノ",
])
def test_round_trip_reproduces_reading(text):
    result = encode_japanese_braille(text)
    assert decode_japanese_braille(result.braille) == result.reading


def test_kanji_is_read_and_flagged():
    result = encode_japanese_braille("化粧水")
    assert result.reading == "けしょーすい"
    assert any(flag.startswith("kanji_reading_unverified") for flag in result.flags)


def test_tsunagi_only_before_a_and_ra_rows():
    assert encode_japanese_braille("１アミノ").braille.endswith(dots_to_braille("36") + dots_to_braille("1")
                                                               + encode_japanese_braille("ミノ").braille)
    assert dots_to_braille("36") not in encode_japanese_braille("１カ").braille
