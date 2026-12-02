"""Food allergen names, per jurisdiction, in the language that jurisdiction labels in.

Source: data/label/vocab/food_allergens.json — Korea's mandatory list (식품표시
광고법 시행규칙 별표 2), EU Regulation 1169/2011 Annex II in English and Spanish,
and Japan's 特定原材料 and recommended items. Each allergen is its own entry
with one language: the lists are not translations of one another (the EU has
celery and lupin, Korea has peach and tomato), so pairing them would invent
equivalences the regulations do not make.
"""

from __future__ import annotations

from pipeline.label.vocab import VocabEntry, read_vocab_file


def load() -> list[VocabEntry]:
    data = read_vocab_file("food_allergens.json")
    if not data:
        return []
    out = []
    for row in data["entries"]:
        if not row.get("name") or not row.get("lang"):
            continue
        notes = [f"reading:{row['reading']}"] if row.get("reading") else []
        out.append(VocabEntry("food", "allergen", f"{row['jurisdiction']}-{row['id']}-{row['lang']}",
                              {row["lang"]: row["name"]}, row.get("legal_basis", ""), notes=notes))
    return out
