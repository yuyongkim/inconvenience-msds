# Paper 6 outline (v4)

## Title

Print-ready braille for regulated product labels in four languages: a rule-checked pipeline and benchmark for cosmetics, chemical products, food, medicines and packaging

## Venue

Disability and Rehabilitation: Assistive Technology (Taylor & Francis), article type "Research on products and devices". Format rules in `JOURNAL_FORMAT_DRAT.md`; choice of venue in `JOURNAL_CANDIDATES_v1.md` (DRAT first, Packaging Technology and Science second if embossed samples are added). Open (non-anonymous) review, numbered [n] citations in order of first appearance.

## Contributions

1. An open pipeline (`pipeline/label/`) from a product record to true-scale die and proof SVG, A4 PDF and BRF in Korean, English (UEB uncontracted), Spanish and Japanese kana braille, with face capacity computed from the MFDS dot grid and a 4 mm edge margin.
2. A Japanese six-dot kana encoder and decoder, checked against the 112 hiragana definitions in liblouis `ja-rokutenkanji.utb`; kanji read by pykakasi and flagged as unverified.
3. A benchmark of 12,351 terms in five regulated domains (round trip, Korean rule checker, agreement with liblouis ko-g2, fit on three faces) and a 284-pair gold set extracted from the 2017 national rules handbook.
4. Five Korean encoder corrections (rules 48, 51, 10, 47 proviso, 37) and a documented rule gap: number, hyphen, Hangul syllable whose first cell reads as a digit (137 of 266 Korean chemical-product round-trip failures follow number-hyphen-Hangul; 124 of those 137 have a digit-shaped first cell, counted from `results/label/pilot_terms_v3.jsonl`). Validation fails braille that contains a character outside U+2800-U+28FF (98 Korean chemical-product terms, 23 Korean drug names)..

5. A comparison of braille labelling policy in 13 jurisdictions (medicines, cosmetics, food, household chemicals; mandatory, on-request, encouraged, voluntary, none) with Korea's bill 2204219 as a case; benchmarked against the one prior cross-country study (Hahn et al., Yakhak Hoeji 2024, medicines only) and with the gap stated (no cross-country study for cosmetics, food or household chemicals, none evaluating the 2017-2026 mandates, none linking policy to producing correct braille; CNKI and CiNii not searched).

## Novelty against the series

| | Paper 1 (UAIS 2026, published) | Paper 4 (submitted to UAIS, v3) | Paper 6 |
|---|---|---|---|
| Question | Can Korean chemical safety data be published in braille at scale? | How does a reader reach a cosmetics label where braille does not fit? | What braille can a regulated label carry, in which codes, and is it right? |
| Output | MSDS braille corpus, one code, page layout | ArUco marker route, INCI summary for speech | print-ready braille files in four codes, fit verdicts, check reports |
| Evaluation | corpus statistics, round trip | detection under size, angle, curvature, gloss | handbook gold set, round trip, rule checks, liblouis agreement, face fit |
| Role in the two-tier label | none | tier 2 (marker and audio) | tier 1 (physical braille) |

What Paper 6 adds over Paper 4: multilingual print-ready braille, package-face fit, a corpus benchmark across five domains, encoder corrections and a documented rule gap. From v6 the manuscript cites only published self-work (Paper 1 and its dataset). Paper 3 (in preparation) and Paper 4 (submitted in parallel to UAIS) are no longer cited; the parallel submission is disclosed in the cover letter only. Neither paper reports the other's results.

## Framing

Infrastructure-grade accessibility: label braille sits with tactile paving and captions; parity of access is the measure, adoption volume is not; low demand is partly produced by absent labels. Legal anchors: UN CRPD Art. 9, 장애인차별금지법 제21조. Secondary readers (inspectors, legislative staff, advocates) audit braille through proof sheets and reports. Extensibility section (4.5) is mandatory.

## Structure

Abstract (Purpose / Materials and Methods / Results / Conclusion), keywords (8), Implications for Rehabilitation (4 bullets), 1 Introduction (regulation, international policy landscape, Korea's legislative record, uptake, infrastructure, related work, contributions), 2 Materials and methods, 3 Results, 4 Discussion (two-tier label, SME, policy, parity, extensibility, limitations, future work), 5 Conclusion, declarations, references, figure captions, alt text.

Tables: 1 policy comparison, 2 corpus, 3 gold set, 4 encoder corrections, 5 fit, 6 round trip, 7 agreement. Figures: 1 pipeline, 2 true-scale record on a 35 x 25 mm face, 3 fit rates, 4 failure buckets.

## Data source rule

Every result number comes from `results/label/pilot_v3.json` (named in `paper6_DRAT/version.json`; v4 changed text only), pasted through `paper6_DRAT/tools/make_tables.py`. The pre-correction gold score (263/284) comes from `notes/2026-11-29-encoder-fixes.md`. Fig. 3's per-record facts are written by its script to `figures/face_example_record_v7.json`. Fig. 4 reads the length histogram `results/label/cell_lengths_v3.json` (`scripts/label_cell_lengths.py`, counts only, medians checked against `pilot_v3.json`). Fig. 1 reads `figures/policy_levels_v7.json`, Table 1 coded by instrument; its script stops if the jurisdictions differ from Table 1. Figure numbers are set once in `figures/src/numbering.py` (v7: policy 1, pipeline 2, face example 3, term lengths 4, fit rates 5, failure buckets 6).

## Open items before submission

- Push `pipeline/label/`, `scripts/label_pilot_eval.py` and `results/label/` to the public repository and deposit a release with a DOI.
- Author to confirm: acknowledgements, generative AI statement, biographical note.
- Optional strengthening: certified transcriber review of flagged items; embossed samples with dot-height measurement (would also open Packaging Technology and Science).

## Policy sources (v4)

`docs/research/2026-11-29_international_policy_v1.md` and `docs/research/notes_2026-11-29_intl/`. The Assembly review report is quoted (read in the original); subcommittee minutes are paraphrased because their quotations were read from summaries.
