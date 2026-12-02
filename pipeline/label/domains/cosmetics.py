"""Cosmetic ingredient names: Korean standard names with their INCI names.

Source: the local KCIA dictionary sample (`data/kcia_cache/sample.json`, made by
scripts/fetch_kcia_sample.py). Its terms (Art. 9(2)) forbid commercial reuse
without consent, so entries are marked unpublishable and only statistics are
released. The open MFDS ingredient service (CsmtcsIngdCpntInfoService01) would
replace it once the project's data.go.kr key is registered for that service.

Spanish: EU labels list ingredients by INCI name in every language, so the
Spanish braille of an ingredient is the INCI string in Spanish braille. Japan
uses JCIA display names, which are not in this source; Japanese is absent here.
"""

from __future__ import annotations

import json

from pipeline.label.vocab import PROJECT_ROOT, VocabEntry

KCIA_CACHE = PROJECT_ROOT / "data" / "kcia_cache" / "sample.json"


def load() -> list[VocabEntry]:
    if not KCIA_CACHE.exists():
        return []
    entries = json.loads(KCIA_CACHE.read_text(encoding="utf-8"))["entries"]
    out = []
    for e in entries:
        texts = {"ko": e["ko"]}
        if e.get("en"):
            texts["en"] = e["en"]
            texts["es"] = e["en"]
        out.append(VocabEntry("cosmetics", "ingredient", f"kcia-{e['code']}", texts,
                              "KCIA 화장품성분사전 (local sample)", publishable=False))
    return out
