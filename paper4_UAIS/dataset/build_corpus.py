"""Build the Paper 4 ingredient-list corpus from an Open Beauty Facts export.

Open Beauty Facts (https://world.openbeautyfacts.org) is a crowd-sourced
database of cosmetic products, released under the Open Database Licence 1.0
with contents under the Database Contents Licence 1.0. Its contributors type
or OCR the ingredient list off the pack, so the text is what a label says,
noise included.

A product is kept when:
  1. its `ingredients_text` is not empty;
  2. Open Beauty Facts split it into at least 3 ingredients;
  3. at least 80% of those ingredients resolved to its English INCI taxonomy
     (an `en:` tag). This keeps INCI lists and drops textile labels, Cyrillic
     lists and OCR that came out as nonsense, without our own parser deciding
     what counts as an ingredient list.
Identical ingredient texts (case-folded, whitespace-collapsed) are kept once,
the first product in export order.

Usage:
    python paper4_UAIS/dataset/build_corpus.py \
        --raw E:/dev-cache/paper4_raw/obf_products_2026-12-05.csv.gz \
        --out paper4_UAIS/dataset/obf_inci_corpus_v1.jsonl.gz
"""

from __future__ import annotations

import argparse
import csv
import gzip
import json
import re
from pathlib import Path

MIN_TAGS = 3
MIN_EN_SHARE = 0.8
FIELDS = ("code", "product_name", "brands", "countries_en", "last_modified_t", "ingredients_text")


def read_export(path: Path):
    csv.field_size_limit(10**9)
    with gzip.open(path, "rt", encoding="utf-8", newline="") as f:
        yield from csv.DictReader(f, delimiter="\t")


def en_share(tags_field: str) -> tuple[float, int]:
    tags = [t for t in (tags_field or "").split(",") if t]
    if not tags:
        return 0.0, 0
    return sum(t.startswith("en:") for t in tags) / len(tags), len(tags)


def select(rows) -> tuple[list[dict], dict]:
    counts = {"rows": 0, "with_text": 0, "inci_like": 0, "unique": 0}
    seen: set[str] = set()
    kept: list[dict] = []
    for row in rows:
        counts["rows"] += 1
        text = (row.get("ingredients_text") or "").strip()
        if not text:
            continue
        counts["with_text"] += 1
        share, n = en_share(row.get("ingredients_tags", ""))
        if n < MIN_TAGS or share < MIN_EN_SHARE:
            continue
        counts["inci_like"] += 1
        key = re.sub(r"\s+", " ", text.lower())
        if key in seen:
            continue
        seen.add(key)
        kept.append({k: (row.get(k) or "").strip() for k in FIELDS})
    counts["unique"] = len(kept)
    return kept, counts


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()

    kept, counts = select(read_export(a.raw))
    a.out.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(a.out, "wt", encoding="utf-8") as f:
        for rec in kept:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    manifest = {"source_export": a.raw.name, "filter": {"min_tags": MIN_TAGS, "min_en_share": MIN_EN_SHARE},
                "counts": counts, "output": a.out.name}
    a.out.with_name(a.out.name.replace(".jsonl.gz", "_manifest.json")).write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(counts))


if __name__ == "__main__":
    main()
