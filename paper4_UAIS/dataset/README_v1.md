# Paper 4 ingredient-list corpus, v1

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
| `corpus_eval_v1.json` | Summariser scores (below) |
| `allergen_misses_v1.csv` | One row per allergen mention the summariser did not flag: barcode, allergen, cause, the parsed item that held it |
| `build_corpus.py` | Export → corpus |
| `evaluate_corpus.py` | Corpus → scores and misses |

## Results (`corpus_eval_v1.json`)

**Allergen flagging, 26 EU-labelled fragrance allergens.** The reference is a whole-phrase text search of the raw list. It ignores case, treats a hyphen and a space alike, and matches longer names first.

- The reference finds 19,859 mentions in 5,550 products (42.9%).
- The summariser flags 17,575 of them: recall 88.5%.
- One flag falls outside the reference. It is a Korean label (제라니올 → geraniol), a correct match that the English-only search cannot see.

The 2,284 misses, grouped by cause:

| Cause | Misses |
|---|---|
| List separated by a mark other than a comma (· • – ; line break) | 712 |
| No separator between names | 629 |
| Joined to the next name by a full stop | 389 |
| Footnote mark (`Linalool*`) | 277 |
| Parenthetical note (`Citronellol (T296275/1)`) | 170 |
| Number or percentage in the item | 74 |
| Hyphen or space variant (`Methyl-2-Octynoate`) | 31 |
| Not inside one parsed item | 2 |

Each miss comes from how the list was written or split. All 26 names are in the summariser's table.

**Most frequent allergens.**

| Allergen | Share of products |
|---|---|
| Linalool | 26.2% |
| Limonene | 26.0% |
| Benzyl alcohol | 16.7% |
| Citronellol | 13.4% |
| Hexyl cinnamal | 13.0% |

**Spoken load.**

- The summary reads a median of 11 names against a full list of 19. At the 90th percentile it reads 16 against 34.
- In 299 lists (2.3%), all with 50 or more ingredients, `summarize()` drops some high-share names without reading them and without counting them in "나머지 N가지는 생략".

**Root coverage.** 11,928 of 39,646 distinct parsed names (30.1%) get at least one lexicon root. The 39,646 include parsing debris (several names joined into one item), so the share for clean INCI names is not known from this count.

## Reproduce

```
curl -L -o E:/dev-cache/paper4_raw/obf_products_2026-12-05.csv.gz https://static.openbeautyfacts.org/data/en.openbeautyfacts.org.products.csv.gz
python paper4_UAIS/dataset/build_corpus.py --raw E:/dev-cache/paper4_raw/obf_products_2026-12-05.csv.gz --out paper4_UAIS/dataset/obf_inci_corpus_v1.jsonl.gz
PYTHONIOENCODING=utf-8 python paper4_UAIS/dataset/evaluate_corpus.py --corpus paper4_UAIS/dataset/obf_inci_corpus_v1.jsonl.gz --out paper4_UAIS/dataset/corpus_eval_v1.json --misses paper4_UAIS/dataset/allergen_misses_v1.csv
```

Open Beauty Facts updates its export daily. A fresh download will not reproduce these counts. The corpus file in this folder will.
