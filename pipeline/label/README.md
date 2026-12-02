# pipeline/label: print-ready braille for regulated product labels

Product record in, files for a die maker or UV printer out, in Korean, English,
Spanish and Japanese. Paper 6 describes and evaluates it.

```
record (JSON) -> compose -> languages.encode -> layout.wrap -> validate.check -> export
                 tier-1 text   per code          fit to face    round trip,       die/proof SVG,
                 per language                                   KO rule check     PDF sheet, BRF
```

## Files

| File | Role |
|---|---|
| `compose.py` | Record -> on-pack text per language, from `data/label/templates.json` |
| `languages.py` | Registry over every code: encode, decode, round-trip target. Reads `data/label/languages.json` |
| `louis_engine.py` | Loads liblouis (English UEB, Spanish, and the Korean baselines). `LIBLOUIS_HOME` points at the install |
| `ja_kana.py` | Japanese six-dot kana braille encoder (kanji read by pykakasi, flagged unverified) |
| `ja_kana_decoder.py` | Japanese braille -> kana, for round trips |
| `geometry.py` | Cells per line and lines per face for a dot spec in `data/label/dot_specs.json` |
| `layout.py` | Wraps at word spaces; splits an over-long word only at encoder-safe points, preferring Paper 3 root boundaries |
| `validate.py` | Round trip and the Korean rule checker (`eval/rule_checker.py`) |
| `transcribe.py` | One record -> `FieldResult` per language (braille, lines, fit, checks, flags) |
| `render_svg.py` | True-scale SVG: `die` (dots only, spot colour) and `proof` (with text) |
| `render_pdf.py` | A4 sheet at 100% scale with every language field |
| `export.py` | Writes the print package for one record |
| `vocab.py` | `VocabEntry` and the vocab file reader |
| `domains/` | One loader per domain: `cosmetics`, `chemicals`, `food`, `drugs`, `packaging`. Register a new one in `domains/__init__.py` |

## Data

| Path | Contents |
|---|---|
| `data/label/languages.json` | Codes, engines, tables, standards |
| `data/label/dot_specs.json` | Marburg Medium, MFDS cosmetics guideline (2026-10-20), Spain 2025 draft grid; edge margin 4 mm |
| `data/label/templates.json` | Tier-1 composition per domain and language; GHS signal words |
| `data/label/vocab/` | Official multilingual vocabulary: GHS H/P (CLP EN/ES, 고용노동부고시 KO, METI 仮訳 JA), allergens (KR/EU/JP), recycling marks, household chemical product types |
| `data/label/examples/` | Example records for each domain (fictitious brands) |
| `data/standards/ko_rule_examples_2017.json` | Print/braille pairs extracted from the 2017 handbook (`scripts/extract_rule_examples.py`) |

## Scripts

| Script | Does |
|---|---|
| `scripts/label_print.py` | Records -> print packages under `results/label/print/`; exit 1 if any field fails round trip or fit |
| `scripts/label_pilot_eval.py` | Paper 6 evaluation -> `results/label/pilot_v3.json`, `pilot_terms_v3.jsonl` (publishable terms only; v1, v2 kept; see the script docstring) |
| `scripts/extract_rule_examples.py` | Rebuilds the handbook gold set |

## Requirements

liblouis 3.39 (Windows build unpacked at `E:\dev-cache\liblouis`, or set
`LIBLOUIS_HOME`), the `louis` Python binding, `pykakasi` for Japanese kanji,
`reportlab` for PDF, `PyMuPDF` for the gold extraction. Without liblouis the
Korean and Japanese codes still run; English and Spanish are skipped.

## Licence boundary

KCIA cosmetic ingredient entries (`data/kcia_cache/`, gitignored) are measured
but never written to results: the per-term file keeps `publishable` entries only.
