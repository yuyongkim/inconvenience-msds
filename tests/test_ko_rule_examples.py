"""Clauses fixed against the 2017 handbook examples while building Paper 6."""

from __future__ import annotations

import pytest

from pipeline.ko_braille import encode_korean_braille
from pipeline.ko_braille_decoder import decode_korean_braille


@pytest.mark.parametrize("text, gold", [
    # 제48항 가운뎃점; between numbers the second number takes no 수표.
    ("정치·경제", "⠨⠻⠰⠕⠐⠆⠈⠻⠨⠝"),
    ("6·25 전쟁", "⠼⠋⠐⠆⠃⠑⠀⠨⠾⠨⠗⠶"),
    ("통권 제54·55·56호", "⠓⠿⠈⠏⠒⠀⠨⠝⠼⠑⠙⠐⠆⠑⠑⠐⠆⠑⠋⠀⠚⠥"),
    # 제51항 빗금, written close on both sides.
    ("남궁만/남궁 만", "⠉⠢⠈⠍⠶⠑⠒⠸⠌⠉⠢⠈⠍⠶⠀⠑⠒"),
    # 제10항: before 예 the ㅏ-dropping contraction stays, and 붙임표 separates.
    ("다예", "⠊⠤⠌"),
    ("나예림", "⠉⠤⠌⠐⠕⠢"),
    # 제47항 [다만] 자릿점 ⠂; a locant comma is not a 자릿점 and stays ⠐.
    ("14,314", "⠼⠁⠙⠂⠉⠁⠙"),
    ("10,000,000원", "⠼⠁⠚⠂⠚⠚⠚⠂⠚⠚⠚⠏⠒"),
    # 제37항 keeps the number sign only across a 자릿점; a locant list restarts it.
    ("1,7-옥타디엔", "⠼⠁⠐⠼⠛⠤⠭⠓⠊⠕⠝⠒"),
])
def test_handbook_examples(text, gold):
    assert encode_korean_braille(text) == gold


@pytest.mark.parametrize("text", ["섬조릿대잎/줄기추출물", "도라지꽃/잎/뿌리/줄기추출물", "A/B 테스트", "8·15 광복",
                                  "다예", "10,000,000원", "1,2-헥산다이올",
                                  "1,7-옥타디엔", "(E)-3,7-디메틸옥타-2,6-디에날"])
def test_slash_and_middle_dot_round_trip(text):
    assert decode_korean_braille(encode_korean_braille(text)) == text
