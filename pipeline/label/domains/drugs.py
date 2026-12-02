"""Drug active-ingredient names, Korean with English, from the MFDS approval register.

Source: `data/pharma/mfds_ingredients.json` (scripts/fetch_mfds_ingredients.py),
built from MFDS DrugPrdtPrmsnInfoService07, a public-data service. The braille
a medicine pack carries is its product name (약사법; Directive 2001/83/EC Art.
56a); the ingredient name is the part of that name a pharmacist and a reader
share across brands, which is why it is the unit measured here.

Spanish INN spellings differ from English ones (paracetamol/paracetamol, but
amoxicillin/amoxicilina) and are not in this source, so Spanish is absent.
"""

from __future__ import annotations

import json

from pipeline.label.vocab import PROJECT_ROOT, VocabEntry

SOURCE = PROJECT_ROOT / "data" / "pharma" / "mfds_ingredients.json"


def load() -> list[VocabEntry]:
    if not SOURCE.exists():
        return []
    pairs = json.loads(SOURCE.read_text(encoding="utf-8"))["pairs"]
    out = []
    for i, p in enumerate(pairs):
        out.append(VocabEntry("drug", "active_ingredient", f"mfds-ingr-{i}",
                              {"ko": p["ko"], "en": p["en"]},
                              "MFDS 의약품 제품 허가정보 (DrugPrdtPrmsnInfoService07)"))
    return out
