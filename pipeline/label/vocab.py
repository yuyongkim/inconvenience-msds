"""Regulated label vocabulary: one entry = one term in several languages.

Domain loaders in `pipeline/label/domains/` read their sources and yield
`VocabEntry` objects; nothing downstream knows where a term came from except
through `source` and `publishable`. `publishable` is False for sources whose
terms forbid redistribution (the KCIA ingredient dictionary): such entries are
measured, and only aggregate statistics leave the machine.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
VOCAB_DIR = PROJECT_ROOT / "data" / "label" / "vocab"


@dataclass
class VocabEntry:
    domain: str
    kind: str
    item_id: str
    texts: dict[str, str]
    source: str
    publishable: bool = True
    notes: list[str] = field(default_factory=list)


def read_vocab_file(name: str) -> dict | None:
    """A JSON file collected into data/label/vocab/, or None if not there yet."""
    path = VOCAB_DIR / name
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))
