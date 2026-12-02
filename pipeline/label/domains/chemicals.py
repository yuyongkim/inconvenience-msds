"""Chemical consumer and petrochemical products: GHS statements, substance names, product types.

Three kinds of term, each the text a hazardous product's label actually carries:

- GHS hazard (H) and precautionary (P) statements. English and Spanish are the
  CLP Annex III/IV official wording (data/label/vocab/ghs_*.json); Korean is
  the wording used across the KOSHA MSDS corpus (results/msds/ghs_*_statements
  .csv, from scripts/ghs_braille.py), with the vocab file's Korean preferred
  when it has one.
- Substance names, Korean with English, from the KOSHA register behind Paper 1
  (G:/MSDS/data/terminology.db). Only names that have a Hangul form are used,
  and a fixed hash-ordered sample keeps the run small and repeatable.
- Product categories of household chemical products (Korean only).
"""

from __future__ import annotations

import csv
import hashlib
import re
import sqlite3

from pipeline.label.vocab import PROJECT_ROOT, VocabEntry, read_vocab_file

TERMINOLOGY_DB = "G:/MSDS/data/terminology.db"
GHS_KO_CSV = {"H": PROJECT_ROOT / "results" / "msds" / "ghs_h_statements.csv",
              "P": PROJECT_ROOT / "results" / "msds" / "ghs_p_statements.csv"}
HANGUL = re.compile(r"[가-힣]")
SUBSTANCE_SAMPLE = 2000


def _ko_statements(kind: str) -> dict[str, str]:
    path = GHS_KO_CSV[kind]
    if not path.exists():
        return {}
    with path.open(encoding="utf-8") as f:
        return {row["code"]: row["ko_text"] for row in csv.DictReader(f)}


def _statements(kind: str, filename: str) -> list[VocabEntry]:
    ko = _ko_statements(kind)
    data = read_vocab_file(filename)
    rows = data["entries"] if data else [{"code": code} for code in ko]
    out = []
    for row in rows:
        code = row["code"]
        texts = {lang: row[lang] for lang in ("en", "es", "ja", "ko") if row.get(lang)}
        if "ko" not in texts and code in ko:
            texts["ko"] = ko[code]
        if texts:
            out.append(VocabEntry("chemical_product", f"ghs_{kind.lower()}_statement", code, texts,
                                  "CLP Annex III/IV (en, es); KOSHA MSDS corpus (ko)"))
    return out


def _substances() -> list[VocabEntry]:
    try:
        conn = sqlite3.connect(f"file:{TERMINOLOGY_DB}?mode=ro", uri=True)
    except sqlite3.Error:
        return []
    rows = conn.execute(
        "SELECT external_id, name, name_en FROM chemical_terms WHERE name_en IS NOT NULL AND name_en != ''"
    ).fetchall()
    conn.close()
    rows = [r for r in rows if HANGUL.search(r[1]) and not HANGUL.search(r[2])]
    rows.sort(key=lambda r: hashlib.sha1(r[0].encode()).hexdigest())
    return [VocabEntry("chemical_product", "substance_name", r[0], {"ko": r[1], "en": r[2]},
                       "KOSHA chemical register (terminology.db)") for r in rows[:SUBSTANCE_SAMPLE]]


def _product_types() -> list[VocabEntry]:
    data = read_vocab_file("chemical_consumer_product_types_kr.json")
    if not data:
        return []
    out = []
    for row in data["entries"]:
        texts = {lang: row[lang] for lang in ("ko", "en", "es", "ja") if row.get(lang)}
        out.append(VocabEntry("chemical_product", "product_type", str(row.get("id", row.get("ko"))), texts,
                              "환경부 안전확인대상생활화학제품 품목"))
    return out


def load() -> list[VocabEntry]:
    return (_statements("H", "ghs_hazard_statements.json")
            + _statements("P", "ghs_precautionary_statements.json")
            + _substances() + _product_types())
