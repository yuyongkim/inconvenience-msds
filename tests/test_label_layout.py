"""Package-face geometry and wrapping."""

from __future__ import annotations

from pipeline.label import geometry
from pipeline.label.languages import get_language
from pipeline.label.layout import BLANK, wrap


def test_cells_per_line_follows_the_grid():
    spec = geometry.get_spec("marburg_medium")
    # 40 mm face, 4 mm margins -> 32 mm usable; (32 - 4.0) // 6 + 1 = 5
    assert geometry.cells_per_line(40, spec) == 5
    assert geometry.cells_per_line(8, spec) == 0
    w, h = geometry.block_size(5, 2, spec)
    assert w <= 32 and round(w, 2) == 28.0 and round(h, 2) == 16.5


def test_wrap_never_exceeds_the_line_unless_flagged():
    ko = get_language("ko")
    for text in ["다이프로필렌글라이콜", "부틸렌글라이콜 나이아신아마이드", "정제수"]:
        lay = wrap(text, ko, 6)
        if not any(f.startswith("overflow") for f in lay.flags):
            assert all(len(line) <= 6 for line in lay.lines)


def test_split_pieces_reassemble_to_the_whole_word():
    ko = get_language("ko")
    word = "다이프로필렌글라이콜"
    lay = wrap(word, ko, 6)
    assert "".join(lay.lines) == ko.encode(word).braille


def test_words_join_with_one_blank():
    en = get_language("en")
    lay = wrap("Sora Toner", en, 40)
    assert lay.lines == [en.encode("Sora").braille + BLANK + en.encode("Toner").braille]
