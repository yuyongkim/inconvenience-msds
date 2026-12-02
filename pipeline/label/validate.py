"""Checks on one transcription: does it decode back, does it break a rule.

Round trip is the check every language gets: decode the braille with the same
code and compare with what was encoded. Korean additionally runs the published
rule checker (eval/rule_checker.py). A round trip that fails is a finding about
the encoder/decoder pair, not proof the braille is wrong; the report keeps the
decoded text so a reviewer can see which side slipped.
"""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass, field

from pipeline.label.languages import Language

_SPACES = re.compile(r"\s+")
BRAILLE_FIRST, BRAILLE_LAST, NEWLINE = chr(0x2800), chr(0x28FF), chr(10)


# 제38항 [다만]: a number followed by a syllable whose first cell looks like a
# digit (ㄴㄷㅁㅋㅌㅍㅎ, 운) takes a space that exists only in braille. Both sides
# drop it before comparing, as tests/roundtrip_harness.py does.
_DIGIT_GAP = re.compile(r"(?<=\d) (?=[가-힣])")


def _norm(text: str) -> str:
    text = _SPACES.sub(" ", unicodedata.normalize("NFKC", text)).strip()
    return _DIGIT_GAP.sub("", text)


@dataclass
class Check:
    roundtrip_ok: bool
    decoded: str
    rule_violations: dict[str, int] = field(default_factory=dict)
    unencoded: list[str] = field(default_factory=list)


def check(lang: Language, braille: str, expected: str) -> Check:
    decoded = lang.decode(braille)
    violations: dict[str, int] = {}
    if lang.engine == "ko_rules":
        from eval.rule_checker import check_all_rules  # noqa: PLC0415

        for result in check_all_rules(braille)["results"]:
            if result.count:
                violations[result.rule] = result.count
    # A character with no cell is copied through by the Korean encoder and copied
    # back by its decoder, so the round trip alone would pass it. Braille output
    # must be braille: anything outside the U+2800 block fails the check.
    unencoded = sorted({c for c in braille if not BRAILLE_FIRST <= c <= BRAILLE_LAST and c != NEWLINE})
    if unencoded:
        violations["unencoded_char"] = len(unencoded)
    ok = _norm(decoded) == _norm(expected) and not unencoded
    return Check(ok, decoded, violations, unencoded)
