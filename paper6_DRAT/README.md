# Paper 6: print-ready braille for regulated product labels (DRAT)

Target journal: Disability and Rehabilitation: Assistive Technology. The current version and the results file it reads are set in `version.json` (now v6, reading `results/label/pilot_v3.json`). Older versions stay in place with their own suffix.

## Build (from the project root)

```
set PYTHONIOENCODING=utf-8
python paper6_DRAT/figures/src/build_all.py                 # figures -> paper6_DRAT/figures/*_<version>.png/.tif
python paper6_DRAT/tools/build_manuscript.py                # src/*_src_<version>.md -> draft_en_<version>.md, draft_ko_<version>.md
python paper6_DRAT/tools/format_check.py                     # -> format_check_<version>.md
```

`build_manuscript.py` refuses to overwrite an existing `_vN` file; `--overwrite` is only for a version not yet released.

## Files

| File | Role |
|---|---|
| `OUTLINE_v6.md` | Contributions, novelty against Papers 1 and 4, venue, open items |
| `draft_en_v6.md` | English manuscript (built; do not edit, edit `src/` and rebuild) |
| `draft_ko_v6.md` | Korean version, same numbering (built) |
| `cover_letter_drat_v6.md` | Cover letter |
| `format_check_v6.md` | Scripted format check output |
| `CHANGELOG.md` | Version history |
| `submission_v6/` | Upload files for the journal portal (docx, TIFF, README_v6.md); earlier `submission_v5/`, `submission_v4/` and `submission_v3/` kept |
| `version.json` | Current paper version and the results file every script reads |
| `JOURNAL_FORMAT_DRAT.md`, `JOURNAL_CANDIDATES_v1.md` | Journal rules and venue choice (separate document, its own version) |
| `src/draft_en_src_v6.md` | English source: citation keys `[@key]`, table placeholders `{{TABLE_*}}` |
| `src/draft_ko_src_v6.md` | Korean source, same keys |
| `tools/make_tables.py` | Result tables as Markdown from the results file in `version.json` |
| `tools/number_refs.py` | Numbers references by first citation; fails on uncited or undefined keys |
| `tools/build_manuscript.py` | Tables + reference numbering + word count -> manuscripts |
| `tools/format_check.py` | Counts tables, figures, references, abstract, keywords, declarations, em dashes, dpi |
| `tools/doi_checks_v6.json` | DOI and source checks made on 2026-11-29, and dropped references |
| `figures/src/style.py` | Fonts, greys, 1200 dpi writer (PNG + LZW TIFF) |
| `figures/src/labels.py` | Display names for domains, codes, faces, failure buckets |
| `figures/src/data.py` | Reads the results file in `version.json` |
| `figures/src/fig1_pipeline.py` | Fig. 1 pipeline diagram |
| `figures/src/fig2_face_example.py` | Fig. 2 true-scale record on a 35 x 25 mm face, drawn through `pipeline.label`; writes `figures/fig2_record_<version>.json` |
| `figures/src/fig3_fit_rates.py` | Fig. 3 fit rates by domain and code |
| `figures/src/fig4_failure_buckets.py` | Fig. 4 round-trip failures by cause |
| `figures/src/build_all.py` | Rebuilds all four figures |
