"""Product record -> the print text of each on-pack braille field.

A record names its domain and gives structured fields, per language where the
field is language-dependent (brand names usually are not):

    {"id": "toner-01", "domain": "cosmetics",
     "face": {"width_mm": 40, "height_mm": 30},
     "brand": "Sora",
     "product_type": {"ko": "토너", "en": "Toner", "es": "Tónico", "ja": "化粧水"},
     "ingredients": {"ko": ["정제수", "글리세린"], "en": ["Water", "Glycerin"]}}

A field may also be given directly as `tier1: {lang: text}`, which overrides the
template. That is the escape hatch for a label whose shortest distinguishing
name is not "brand + type"; the guideline allows part of a name.
"""

from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
TEMPLATES_PATH = PROJECT_ROOT / "data" / "label" / "templates.json"

_PLACEHOLDER = re.compile(r"\{(\w+)\}")


@lru_cache(maxsize=1)
def templates() -> dict:
    return json.loads(TEMPLATES_PATH.read_text(encoding="utf-8"))


def _value(record: dict, key: str, lang: str) -> str:
    fixed = templates()["fixed"]
    if key == "allergen_mark":
        return fixed["allergen_mark"].get(lang, "") if record.get("contains_allergens") else ""
    if key == "signal_word":
        word = record.get("signal_word")
        return fixed["signal_word"][word][lang] if word else ""
    value = record.get(key, "")
    if isinstance(value, dict):
        value = value.get(lang, "")
    return str(value or "")


def tier1_text(record: dict, lang: str) -> str:
    override = record.get("tier1", {})
    if lang in override:
        return override[lang]
    template = templates()["domains"][record["domain"]]["tier1"][lang]
    filled = _PLACEHOLDER.sub(lambda m: _value(record, m.group(1), lang), template)
    return re.sub(r"\s+", " ", filled).strip()


def tier2_items(record: dict, lang: str) -> list[str]:
    field = templates()["domains"][record["domain"]].get("tier2_field")
    if not field:
        return []
    items = record.get(field, {})
    return list(items.get(lang, [])) if isinstance(items, dict) else []
