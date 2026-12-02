"""Packaging material words: Korean recycling-mark texts and resin codes.

Source: data/label/vocab/recycling_marks_kr.json (분리배출 표시에 관한 지침,
기후에너지환경부고시 제2026-189호) and the resin identification abbreviations
(PET, HDPE...). The mark text is the word a sorting decision turns on, and on a
bottle or a pouch it is often the only print a container carries.
"""

from __future__ import annotations

from pipeline.label.vocab import VocabEntry, read_vocab_file


def load() -> list[VocabEntry]:
    data = read_vocab_file("recycling_marks_kr.json")
    if not data:
        return []
    out = []
    for row in data.get("entries", []):
        if row.get("ko_text"):
            out.append(VocabEntry("packaging", "recycling_mark", str(row.get("mark_id", row["ko_text"])),
                                  {"ko": row["ko_text"]}, "분리배출 표시에 관한 지침"))
    # Resin abbreviations 1-6 come from Commission Decision 97/129/EC Annex I;
    # the vocab file leaves 7 (OTHER) out because no free official source names it.
    for row in data.get("resin_identification_codes", []):
        abbr = row.get("abbreviation")
        if abbr:
            out.append(VocabEntry("packaging", "resin_code", f"resin-{row.get('code', abbr)}",
                                  {"ko": abbr, "en": abbr, "es": abbr, "ja": abbr},
                                  "Resin identification code"))
    return out
