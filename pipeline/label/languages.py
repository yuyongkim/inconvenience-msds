"""One interface over every label braille code: encode, decode, compare.

Each language in `data/label/languages.json` names an engine. An engine is a
pair of functions, print -> braille and braille -> print, plus the string a
round trip should reproduce. The registry below is the only place engines are
wired; transcription, validation and the catalogue all go through
`get_language(code)` and never import an engine directly.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path
from typing import Callable

from pipeline.adapters import normalise_for_braille
from pipeline.ko_braille import encode_korean_braille
from pipeline.ko_braille_decoder import decode_korean_braille
from pipeline.label import ja_kana, ja_kana_decoder, louis_engine

PROJECT_ROOT = Path(__file__).resolve().parents[2]
LANGUAGES_PATH = PROJECT_ROOT / "data" / "label" / "languages.json"


@dataclass
class Transcription:
    braille: str
    expected_roundtrip: str          # what decoding the braille should give back
    flags: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class Language:
    code: str
    name: str
    engine: str
    role: str
    standard: str
    grade: str
    table: str | None = None
    caveat: str | None = None

    def encode(self, text: str) -> Transcription:
        return ENGINES[self.engine].encode(self, text)

    def decode(self, braille: str) -> str:
        return ENGINES[self.engine].decode(self, braille)


@dataclass(frozen=True)
class Engine:
    encode: Callable[[Language, str], Transcription]
    decode: Callable[[Language, str], str]


_SPACES = re.compile(r"\s+")


def _squash(text: str) -> str:
    return _SPACES.sub(" ", text).strip()


def _ko_encode(lang: Language, text: str) -> Transcription:
    source = normalise_for_braille(text)
    return Transcription(encode_korean_braille(source), source)


def _ko_decode(lang: Language, braille: str) -> str:
    return decode_korean_braille(braille)


def _louis_encode(lang: Language, text: str) -> Transcription:
    source = _squash(text)
    return Transcription(louis_engine.translate(lang.table, source), source)


def _louis_decode(lang: Language, braille: str) -> str:
    return louis_engine.back_translate(lang.table, braille)


def _ja_encode(lang: Language, text: str) -> Transcription:
    result = ja_kana.encode_japanese_braille(_squash(text))
    return Transcription(result.braille, result.reading, result.flags)


def _ja_decode(lang: Language, braille: str) -> str:
    return ja_kana_decoder.decode_japanese_braille(braille)


ENGINES: dict[str, Engine] = {
    "ko_rules": Engine(_ko_encode, _ko_decode),
    "liblouis": Engine(_louis_encode, _louis_decode),
    "ja_kana": Engine(_ja_encode, _ja_decode),
}


@lru_cache(maxsize=1)
def _load() -> dict[str, Language]:
    data = json.loads(LANGUAGES_PATH.read_text(encoding="utf-8"))
    known = set(Language.__dataclass_fields__)
    return {
        entry["code"]: Language(**{k: v for k, v in entry.items() if k in known})
        for entry in data["languages"]
    }


def get_language(code: str) -> Language:
    return _load()[code]


def languages(role: str | None = None) -> list[Language]:
    return [lang for lang in _load().values() if role is None or lang.role == role]


def available(lang: Language) -> bool:
    """False when the engine's dependency (liblouis) is missing on this machine."""
    return lang.engine != "liblouis" or louis_engine.available()
