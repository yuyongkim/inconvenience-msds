# Paper 6 outline (v2)

## Title

Print-ready braille for regulated product labels in four languages: a rule-checked pipeline and benchmark for cosmetics, chemical products, food, medicines and packaging

## Venue

Disability and Rehabilitation: Assistive Technology (Taylor & Francis), article type "Research on products and devices". Format rules in `JOURNAL_FORMAT_DRAT.md`; choice of venue in `JOURNAL_CANDIDATES_v1.md` (DRAT first, Packaging Technology and Science second if embossed samples are added). Open (non-anonymous) review, numbered [n] citations in order of first appearance.

## Contributions

1. An open pipeline (`pipeline/label/`) from a product record to true-scale die and proof SVG, A4 PDF and BRF in Korean, English (UEB uncontracted), Spanish and Japanese kana braille, with face capacity computed from the MFDS dot grid and a 4 mm edge margin.
2. A Japanese six-dot kana encoder and decoder, checked against the 112 hiragana definitions in liblouis `ja-rokutenkanji.utb`; kanji read by pykakasi and flagged as unverified.
3. A benchmark of 12,351 terms in five regulated domains (round trip, Korean rule checker, agreement with liblouis ko-g2, fit on three faces) and a 284-pair gold set extracted from the 2017 national rules handbook.
4. Five Korean encoder corrections (rules 48, 51, 10, 47 proviso, 37) and a documented rule gap: number, hyphen, Hangul syllable whose first cell reads as a digit (149 of 184 Korean chemical-product round-trip failures follow number-hyphen-Hangul; 135 of those 149 have a digit-shaped first cell, counted from `results/label/pilot_terms_v2.jsonl`).

## Novelty against the series

| | Paper 1 (UAIS 2026, published) | Paper 4 (in preparation) | Paper 6 |
|---|---|---|---|
| Question | Can Korean chemical safety data be published in braille at scale? | How does a reader reach a cosmetics label where braille does not fit? | What braille can a regulated label carry, in which codes, and is it right? |
| Output | MSDS braille corpus, one code, page layout | ArUco marker route, INCI summary for speech | print-ready braille files in four codes, fit verdicts, check reports |
| Evaluation | corpus statistics, round trip | detection under size, angle, curvature, gloss | handbook gold set, round trip, rule checks, liblouis agreement, face fit |
| Role in the two-tier label | none | tier 2 (marker and audio) | tier 1 (physical braille) |

What Paper 6 adds over Paper 4: multilingual print-ready braille, package-face fit, a corpus benchmark across five domains, encoder corrections and a documented rule gap. Papers 2-5 are cited only as "manuscript in preparation" (Papers 3 and 4).

## Framing

Infrastructure-grade accessibility: label braille sits with tactile paving and captions; parity of access is the measure, adoption volume is not; low demand is partly produced by absent labels. Legal anchors: UN CRPD Art. 9, 장애인차별금지법 제21조. Secondary readers (inspectors, legislative staff, advocates) audit braille through proof sheets and reports. Extensibility section (4.5) is mandatory.

## Structure

Abstract (Purpose / Materials and Methods / Results / Conclusion), keywords (8), Implications for Rehabilitation (4 bullets), 1 Introduction (regulation, uptake, infrastructure, related work, contributions), 2 Materials and methods, 3 Results, 4 Discussion (two-tier label, SME, policy, parity, extensibility, limitations, future work), 5 Conclusion, declarations, references, figure captions, alt text.

Tables: 1 corpus, 2 gold set, 3 encoder corrections, 4 fit, 5 round trip, 6 agreement. Figures: 1 pipeline, 2 true-scale record on a 35 x 25 mm face, 3 fit rates, 4 failure buckets.

## Data source rule

Every result number comes from `results/label/pilot_v2.json` (named in `paper6/version.json`), pasted through `paper6/tools/make_tables.py`. The pre-correction gold score (263/284) comes from `notes/2026-11-29-encoder-fixes.md`. Fig. 2's per-record facts are written by its script to `figures/fig2_record_v2.json`.

## Open items before submission

- Push `pipeline/label/`, `scripts/label_pilot_eval.py` and `results/label/` to the public repository and deposit a release with a DOI.
- `pipeline/label/validate.py` (outside paper6) has a SyntaxError at line 52 (the newline in the unencoded-character check is a raw line break inside a string literal), and `pilot_v2.json` was written before that check existed. Fix it, rerun `scripts/label_pilot_eval.py` to a new pilot version, and rebuild the paper as v3; 121 Korean terms carry characters outside the braille block (105 now pass round trip).
- Author to confirm: acknowledgements, generative AI statement, biographical note.
- Optional strengthening: certified transcriber review of flagged items; embossed samples with dot-height measurement (would also open Packaging Technology and Science).
