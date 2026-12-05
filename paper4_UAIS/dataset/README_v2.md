# Paper 4 ingredient-list corpus, v2

v2 adds the score of the fixed summariser (`corpus_eval_v2.json`, `allergen_misses_v2.csv`) and the frozen pre-fix copy that reproduces v1 (`_legacy/ingredient_summary_v1.py`). The corpus itself is unchanged and keeps its v1 name. `README_v1.md` is kept.

12,928 cosmetic ingredient lists as printed on real products. Each list was typed or OCR'd off the pack by Open Beauty Facts contributors. The ingredient summariser in `pipeline/ingredient_summary.py` was scored on this corpus.

## Source and licence

- Source: Open Beauty Facts full export, `en.openbeautyfacts.org.products.csv.gz`, downloaded 2026-12-05 (81,800 products). The raw export lives outside the repository at `E:/dev-cache/paper4_raw/obf_products_2026-12-05.csv.gz`.
- Licence: the corpus is a derivative database of Open Beauty Facts. It is released under the Open Database Licence 1.0 (https://opendatacommons.org/licenses/odbl/1-0/). Individual contents fall under the Database Contents Licence 1.0. Attribution: "Contains data from Open Beauty Facts (https://world.openbeautyfacts.org), available under the ODbL."
- The Korean Cosmetic Association dictionary is not included. Its terms forbid redistribution.

## Selection

| Step | Products |
|---|---|
| Rows in export | 81,800 |
| Ingredient text present | 24,618 |
| ≥3 ingredients and ≥80% resolved to the Open Beauty Facts English INCI taxonomy | 13,572 |
| Identical texts kept once | 12,928 |

The 80% rule depends on Open Beauty Facts' own parser, so our summariser has no say in which lists enter the corpus. Countries with the most products: United States 2,863; Germany 1,737; Australia 1,122; France 1,097; Spain 789; India 761. Products can list more than one country.

## Files

| File | Contents |
|---|---|
| `obf_inci_corpus_v1.jsonl.gz` | One product per line: `code` (barcode), `product_name`, `brands`, `countries_en`, `last_modified_t`, `ingredients_text` |
| `obf_inci_corpus_v1_manifest.json` | Filter parameters and the counts above |
| `corpus_eval_v1.json`, `corpus_eval_v2.json` | Summariser scores before and after the fixes |
| `allergen_misses_v1.csv`, `allergen_misses_v2.csv` | One row per allergen mention the summariser did not flag: barcode, allergen, cause, the parsed item that held it |
| `_legacy/ingredient_summary_v1.py` | Frozen pre-fix summariser, for `--summariser v1` |
| `build_corpus.py` | Export → corpus |
| `evaluate_corpus.py` | Corpus → scores and misses |

## Results

`corpus_eval_v1.json` scores the summariser as it stood before the fixes (`--summariser v1`, the frozen copy in `_legacy/`). `corpus_eval_v2.json` scores the current `pipeline/ingredient_summary.py`. Both use the same reference: a whole-phrase text search of the raw list for the 26 EU-labelled fragrance allergens, ignoring case, treating a hyphen and a space alike, longer names first. The search finds 19,859 mentions in 5,550 products (42.9%).

| | v1 (before fixes) | v2 (after fixes) |
|---|---:|---:|
| Flagged by the summariser | 17,575 (88.5%) | 18,703 (94.2%) |
| Flagged but not found by the search | 1 | 1 |
| Lists with a high-share name dropped without notice | 299 | 0 |
| Names read, median (list length, median) | 11 (19) | 11 (20) |
| Distinct parsed names with a lexicon root | 11,928 of 39,646 (30.1%) | 11,624 of 45,337 (25.6%) |

The one flag outside the search is a Korean label (제라니올 → geraniol), a correct match the English-only search cannot see.

**What the fixes were** (`pipeline/ingredient_summary.py`, 2026-12-05):

- split lists at semicolons, middle dots, bullets, bars, line breaks, spaced dashes and full stops before a name, as well as at commas (a spaced dash after alpha/beta/gamma stays a prefix);
- drop footnote marks and the footnote text after a spaced mark;
- look allergen names up without bracketed notes, CAS numbers, percentages and hyphen-for-space variants, and inside each bracketed stretch (D-Limonene counts as limonene; the two lichens match with or without "Extract");
- read at most four high-share names first and return the rest to the reading order, so `summarize()` counts every name it skips.

`tests/test_ingredient_summary.py` covers each rule.

**Misses left after the fixes** (`allergen_misses_v2.csv`; a miss is binned by the parsed item that holds the name, so bins are not comparable across versions):

| Cause | v1 | v2 |
|---|---:|---:|
| No separator between names | 629 | 810 |
| Number or percentage in the item | 74 | 135 |
| Parenthetical note | 170 | 126 |
| Joined to the next name by a full stop | 389 | 69 |
| Not inside one parsed item | 2 | 9 |
| List separated by a mark other than a comma | 712 | 7 |
| Footnote mark | 277 | 0 |
| Hyphen or space variant | 31 | 0 |
| Total | 2,284 | 1,156 |

Splitting a list with no separator at all needs an ingredient vocabulary, which the summariser does not have. Names misspelled by OCR (Citronelol) escape both the search and the summariser, so neither count includes them.

**Most frequent allergens** (share of products): linalool 26.2%, limonene 26.0%, benzyl alcohol 16.7%, citronellol 13.4%, hexyl cinnamal 13.0%.

## Reproduce

```
curl -L -o E:/dev-cache/paper4_raw/obf_products_2026-12-05.csv.gz https://static.openbeautyfacts.org/data/en.openbeautyfacts.org.products.csv.gz
python paper4_UAIS/dataset/build_corpus.py --raw E:/dev-cache/paper4_raw/obf_products_2026-12-05.csv.gz --out paper4_UAIS/dataset/obf_inci_corpus_v1.jsonl.gz
PYTHONIOENCODING=utf-8 python paper4_UAIS/dataset/evaluate_corpus.py --corpus paper4_UAIS/dataset/obf_inci_corpus_v1.jsonl.gz --out paper4_UAIS/dataset/corpus_eval_v1.json --misses paper4_UAIS/dataset/allergen_misses_v1.csv --summariser v1
PYTHONIOENCODING=utf-8 python paper4_UAIS/dataset/evaluate_corpus.py --corpus paper4_UAIS/dataset/obf_inci_corpus_v1.jsonl.gz --out paper4_UAIS/dataset/corpus_eval_v2.json --misses paper4_UAIS/dataset/allergen_misses_v2.csv
```

Open Beauty Facts updates its export daily. A fresh download will not reproduce these counts. The corpus file in this folder will.
