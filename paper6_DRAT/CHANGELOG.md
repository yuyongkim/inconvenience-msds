# Paper 6 CHANGELOG

## v7 (2026-12-02)

**What.** Two figures added so the policy comparison and the fit result read at a glance; figures renumbered 1-6. Results unchanged (`results/label/pilot_v3.json`). v1-v6 and `submission_v6/` are untouched.

- New Fig. 1 (`figures/src/fig_policy.py`): Table 1 as a jurisdiction x product-class grid, each cell named and shaded by instrument (darker = stronger duty), hatched where the rule is a draft or a statute that directs regulators. Cell codes in `figures/policy_levels_v7.json`; the script stops if its jurisdictions differ from the rows of Table 1. Table 1 stays in the text with its legal bases.
- New Fig. 4 (`figures/src/fig_term_lengths.py`): braille cells per term by domain and code (10th-90th percentile line, middle-half bar, median) on bands for the face capacities of 8, 32 and 34 cells. Data `results/label/cell_lengths_v3.json` from the new `scripts/label_cell_lengths.py`: length histograms only, so the KCIA cosmetic terms appear as counts; n, median and maximum match `pilot_v3.json` for every pair.
- Renumbering: pipeline 1 -> 2, face example 2 -> 3, fit rates 3 -> 5, failure buckets 4 -> 6. The four existing figures are pixel-identical to their v6 renders. Numbers are set once in `figures/src/numbering.py`; the figure modules lost the numbers in their file names (`fig_pipeline.py` etc.), and the face-example sidecar is now `figures/face_example_record_v7.json`.
- Text: Section 1.2 cites Fig. 1 after Table 1; Section 3.3 adds two sentences citing Fig. 4 with the medians (15, 20, 31, 57 cells) against capacities of 8, 32 and 34. Captions and alt texts for the two new figures, EN and KO.
- Data availability now cites commit 1af6a9d (the length script, its output and the figure scripts on top of b382995).
- `OUTLINE_v7.md`, `cover_letter_drat_v7.md`, `tools/doi_checks_v7.json` copied from v6 (outline notes the figure data sources; letter and DOI checks unchanged in content). `version.json` -> v7 with `cell_lengths`.
- Figures now sit in the body of the manuscript .docx: new `tools/build_docx.py` moves each caption under its figure, after the first main-text paragraph that cites it, and drops the end caption list from the .docx (the Markdown keeps it for `format_check.py`). `scripts/md_to_docx.py` takes an optional figure folder and matches named figure files (`Fig1_policy_v7.png`); Paper 4's `Fig1_v3.png` still matches.
- `submission_v7/`: manuscript and cover letter .docx, six `*_v7.tif`, `README_v7.md`.

**Why.** The author found the paper table-heavy and asked for figures that make the point directly. Table 1 carried the policy argument in 12 x 5 cells of prose; the fit result in Table 5 and Fig. 5 showed rates without showing how far terms overshoot the faces.

**Check results** (`format_check_v7.md`): abstract 248 words; keywords 8; tables 7 = 7 = 7; figures 6 files = 6 captions = 6 alt texts = 6 cited, first citation in order 1-6, EN and KO; references 71 = 71 in order; em dashes 0; TIFFs 1200 dpi at 170 mm; main text 6,477 words. The manuscript docx has no em dash, no "Paper 4", no [AUTHOR TO CONFIRM], and cites 1af6a9d.

**Previous versions.** v6, v5, v4, v3, v2, v1 kept in place with their own suffixes.

## v6 (2026-12-02)

**What.** Self-citations cut to published work, and the contact email changed, before submission today. Results unchanged (`results/label/pilot_v3.json`). v1-v5 and `submission_v5/` are untouched.

- Removed the two unpublished self-citations: Paper 4 (submitted to UAIS) and Paper 3 (in preparation). References 73 -> 71. Self-citations left: Paper 1 (UAIS 2026;25:116) and its Hugging Face dataset.
- Section 1 (related work): the Paper 4 sentences replaced by a description of the second, non-braille tier as outside this paper's scope. Methods: tier-2 content "goes to the second, non-braille tier"; the root-boundary preference now names its source in the repository (`pipeline/morphology.py`, which `pipeline/label/layout.py` imports) instead of the Paper 3 lexicon. Discussion: citation dropped from the tier-2 sentence. Fig. 1 caption and alt text no longer name Paper 4. Same changes in the Korean source.
- `figures/src/fig1_pipeline.py`: the tier-2 box text drops "(Paper 4)". `Fig1_pipeline_v6` differs from v5 in that label only; Fig. 2-4 TIFFs are byte-identical to v5. Rebuilding v5 from the current script would now omit the label; the released v5 files are kept as they were.
- Corresponding email ykim288@wisc.edu -> yuyongkim@gmail.com (manuscript and cover letter; the wisc.edu address lapses after December 2026). Affiliation stays University of Wisconsin-Madison, where the work was done.
- Cover letter: says the UAIS manuscript is not cited because it is unpublished; disclosure of the parallel submission unchanged.
- `OUTLINE_v6.md`: citation policy noted. `version.json` -> v6. `tools/doi_checks_v6.json` copied from v5 (no DOI added or removed).
- `submission_v6/`: manuscript and cover letter .docx, figures `*_v6.tif`, `README_v6.md`.
- Stop-slop pass on the English manuscript and cover letter (independent review, 10 findings applied): reveal and setup sentences, closing aphorisms and inanimate subjects with human verbs rewritten (Sections 1.2, 1.3, 1.5, 3.7, 4.1 heading, 4.4, 5; letter paragraphs 3 and 4). Numbers, claims and hedges unchanged. The Korean version was not reworded.
- Acknowledgements section removed (EN and KO) on the author's decision; it will be added at revision. `tools/build_manuscript.py` and `tools/format_check.py` now end the main text at the Disclosure statement instead of Acknowledgements (word count unchanged, 6,412).
- Biographical note filled (110 words) from the Paper 1 IEEE biography (`paper/archive/tex_source/main.tex`), last sentence adapted to this paper; Korean version translated. [AUTHOR TO CONFIRM] markers: manuscript 2 (generative AI, data availability), cover letter 1.
- Last markers resolved on the author's instructions: the generative AI statement (manuscript and cover letter) now covers code and data-processing scripts only, without manuscript drafting; the data availability statement names commit b382995 (pushed 2 December 2026), which holds `pipeline/label`, `scripts/label_*.py` and `results/label/`. [AUTHOR TO CONFIRM] markers: 0.
- Folder renamed `paper6/` -> `paper6_DRAT/` (target journal in the name). `tools/make_tables.py` now finds its paper folder from its own location instead of the literal name `paper6`. Files of v1-v5 still name the old `paper6/` paths; they are kept as released.

**Why.** The author asked to reduce self-citation and to submit Papers 4 and 6 today. Citing manuscripts that reviewers cannot read adds nothing a reviewer can check; the cover letter already discloses the parallel submission.

**Check results** (`format_check_v6.md`): abstract 248 words, four labelled parts; keywords 8; Implications 4 bullets; tables 7 = captions 7 = cited 7; figures 4 = 4 = 4 = 4; references 71 = 71, first appearance in order, none uncited or undefined; Korean numbering identical; em dashes 0; TIFFs 1200 dpi; main text 6,412 words. The docx files contain no field codes, no em dashes and no "Paper 4".

**Previous versions.** v5, v4, v3, v2, v1 kept in place with their own suffixes.

## v5 (2026-12-02)

**What.** Paper 4 is now submitted in parallel to UAIS while this paper goes to DRAT. Text only; results unchanged (`results/label/pilot_v3.json`). v1-v4 and `submission_v4/` are untouched.

- Reference [57] (Paper 4): "Manuscript in preparation" -> "Manuscript submitted for publication" (EN and KO sources).
- Cover letter: names the parallel UAIS submission, states that neither manuscript reports the other's results, offers Paper 4 to the editor and reviewers; boundary table column renamed "Submitted manuscript (markers, UAIS)".
- `OUTLINE_v5.md`: Paper 4 status updated.
- `version.json` -> v5. Figures rebuilt as `*_v5`; all four TIFFs and `fig2_record_v5.json` byte-identical to v4.
- `submission_v5/`: manuscript and cover letter .docx, figures `*_v5.tif`, `README_v5.md`.

**Why.** The author decided to submit Paper 6 (DRAT) and Paper 4 (UAIS) separately and at the same time. The two papers answer different questions (print-ready braille vs. camera access to the rest of the label) and share no data, figures or results.

**Evidence.** Diff of `draft_en_v4.md` and `draft_en_v5.md` (version suffixes masked): one line, reference [57]. Overlap check against `paper4/draft_en_v2.md` (8-word shingles): 51 shared, all in reference titles and the author block; no shared prose. Paper 6 contains no marker result (no ArUco, angle, curvature or gloss figures); Paper 4 v2 contains no braille transcription result.

**Check results** (`format_check_v5.md`): identical to v4. Abstract 248 words, four labelled parts; keywords 8; Implications 4 bullets; tables 7 = captions 7 = cited 7; figures 4 = 4 = 4 = 4; references 73 = 73, first appearance in order; 15 DOIs checked; Korean numbering identical; em dashes 0; TIFFs 1200 dpi; main text 6,396 words.

**Previous versions.** v4, v3, v2, v1 kept in place with their own suffixes.

## v4 (2026-11-29)

**What.** Added the international policy comparison, a benchmark against the one prior comparative study and a stated gap. Results are unchanged (still `results/label/pilot_v3.json`); v1-v3 and `submission_v3/` are untouched.

- New Introduction sections: 1.2 International policy landscape with new Table 1 (13 jurisdictions x medicines, cosmetics, food, household chemicals: mandatory, on request, encouraged, voluntary, none found; year and legal basis), and 1.3 Korea's legislative record as a case (bill 2204219: review report without a foreign-legislation section; export-confusion and no-mandate claims; what the record omitted; per-market braille as the answer to the export claim). Old 1.2-1.5 became 1.4-1.7; tables renumbered 2-7.
- Related work (1.6): benchmark against Hahn et al., Yakhak Hoeji 2024 (medicines only) and five single-country or thematic studies; gap stated with the search scope (CNKI and CiNii not searched).
- Methods 2.8 Policy comparison (how Table 1 was built; quotation rule for Assembly records); Ethics moved to 2.9.
- Discussion 4.3 rewritten: five instruments (minimum content with exemption, on-request duty, staged mandate by product class, monitoring and reporting, public transcription and checking tool) mapped to what the pipeline supplies, with the limits stated.
- Contributions item 5; abstract (Purpose and Results each gained one policy sentence; trimmed elsewhere), keywords (liblouis and regulatory compliance replaced by disability policy and comparative policy), Implications bullet 4, cover letter, outline.
- Korean version updated in parallel (the Assembly review report is quoted in the original Korean).
- Submission folder `submission_v4/`: manuscript and cover letter .docx via `scripts/md_to_docx.py`, figures `*_v4.tif`, `README_v4.md` with upload table and confirmation checklist.
- `version.json` set to v4 (same results file). Figures rebuilt as `*_v4`; all four byte-identical to v3.

**Why.** Coordinator request: include the cross-country policy landscape, benchmark prior studies, state the gap, then submit.

**Evidence.** `docs/research/2026-11-29_international_policy_v1.md` and `docs/research/notes_2026-11-29_intl/` (only items tagged law, primary or 원문 확인; the India item is cited as a press report). Assembly: review report p.7 quoted (원문 확인); subcommittee minutes paraphrased, since the notes flag those quotations for re-checking. Six new DOIs resolved through doi.org and their metadata were compared with Crossref or J-STAGE (`tools/doi_checks_v4.json`); Hahn et al. authors taken from the Crossref deposit.

**References.** 44 -> 73 (+29: 23 policy and parliamentary sources, 6 journal articles). Dropped: Nguyen et al. 2024 (two papers, unverified), CRPD General Comment No. 2 (paragraph text not read). The Korean food act and the 2021 bills were not added as separate references.

**Check results** (`format_check_v4.md`): abstract 248 words, four labelled parts; keywords 8; Implications 4 bullets; tables 7 = captions 7 = cited 7, in order; figures 4 files = 4 captions = 4 alt texts = 4 cited, in order; references 73 = 73 distinct citations, all cited, first appearance in order; 15 DOIs, all checked; Korean numbering identical; em dashes 0; TIFFs 1200 dpi; main text 6,396 words (KO 4,195 어절).

**Previous versions.** v3, v2 and v1 kept in place with their own suffixes.

## v3 (2026-11-29)

**What.** Rebuilt from `results/label/pilot_v3.json`, which applies the fixed unencoded-character check in `pipeline/label/validate.py`. v1 and v2 files are unchanged.

- New files: `draft_en_v3.md`, `draft_ko_v3.md` (from `src/*_src_v3.md`), `cover_letter_drat_v3.md`, `OUTLINE_v3.md`, `format_check_v3.md`, `tools/doi_checks_v3.json`, `figures/*_v3.png/.tif`, `figures/fig2_record_v3.json`. `version.json` now names v3 and `pilot_v3.json`.
- Methods 2.7: validation fails any term whose braille contains a character outside U+2800-U+28FF; such a term is a round-trip failure (bucket checked first) and a rule-checker finding.
- Table 5: new column "Terms with characters outside the braille block" (98 Korean chemical-product terms, 23 Korean drug names, 0 elsewhere); caption notes that rule-checker findings include them.
- Results 3.4, 3.5, Fig. 4 (re-rendered, new bucket and axis label), Fig. 4 caption and alt text, abstract, cover letter and outline updated.
- Limitations: the sentence on copied-through characters now states what the check catches and what those terms still need.
- Fig. 2 was re-rendered through the pipeline (the v2 copy could not be); the render and `fig2_record_v3.json` are byte-identical to v1. Figs. 1 and 3 are byte-identical to v2.

**Why.** Coordinator request after `validate.py` was fixed and the evaluation rerun with results versioned per paper version.

**Evidence.**

- `pilot_v2.json` was rebuilt by the coordinator; every table row generated from it matches `draft_en_v2.md` (50 of 50 rows), so v2 stays faithful to its source.
- Diff `pilot_v2.json` -> `pilot_v3.json`, only Korean chemical products and medicines changed:
  - chemical_product/ko: round trip 0.9185 -> 0.8822 (failures 184 -> 266), mixed-script round trip 0.894 -> 0.8606, rule-violation terms 250 -> 330, buckets number_hyphen_hangul 149 -> 137, roman_period_merge 15 -> 11, unencoded_char 98 (new).
  - drug/ko: round trip 0.9861 -> 0.9721 (failures 23 -> 46), mixed-script round trip 0.7938 -> 0.6392, rule-violation terms 2 -> 25, unencoded_char 23 (new).
  - Fit, gold set, agreement and contraction saving unchanged.
- Rule gap from `pilot_terms_v3.jsonl`: 124 of the 137 number-hyphen-Hangul failures have a digit-shaped first cell after the hyphen (v2: 135 of 149); the 12 terms that left the bucket also contain an unencoded character, which is checked first.
- Characters caught (per-term file): "…" 23 terms, "&" 21, "#" 19, "+" 16, "%" 15, "α" 13, then other Greek letters, primes and unit signs.

**Check results** (`format_check_v3.md`): abstract 242 words, four labelled parts; keywords 8; Implications 4 bullets; tables 6 = captions 6 = cited 6, in order; figures 4 files = 4 captions = 4 alt texts = 4 cited, in order; references 44 = 44 distinct citations, all cited, first appearance in order; Korean numbering identical; em dashes 0; TIFFs 1200 dpi; main text 5,155 words (KO 3,346 어절).

**Previous versions.** v2 and v1 kept in place with their own suffixes and results files (`pilot_v2.json`, `pilot_v1.json`).

## v2 (2026-11-29)

**What.** Rebuilt the package from `results/label/pilot_v2.json` after the packaging loader fix. v1 files are kept unchanged beside the v2 files.

- New files: `draft_en_v2.md`, `draft_ko_v2.md` (from `src/draft_en_src_v2.md`, `src/draft_ko_src_v2.md`), `cover_letter_drat_v2.md`, `OUTLINE_v2.md`, `format_check_v2.md`, `tools/doi_checks_v2.json`, `figures/*_v2.png/.tif`, `figures/fig2_record_v2.json`.
- `version.json` (new) is now the one place that names the paper version and the results file; `figures/src/style.py`, `figures/src/data.py`, `tools/make_tables.py`, `tools/build_manuscript.py` and `tools/format_check.py` read it.
- Packaging domain: 14 Korean terms (8 recycling-mark words + 6 resin abbreviations PET, HDPE, PVC, LDPE, PP, PS) and 6 terms each in EN, ES, JA. Table 1 row, Methods 2.6, Results 3.3, 3.4, 3.6, 3.7, Fig. 3 alt text and both totals updated. New reference: Commission Decision 97/129/EC (44 references, was 43).
- Table 6 gained a "Latin only" column (packaging resin abbreviations: 0/6 agree with liblouis ko-g2).
- Limitations: removed the sentence on the loader key mismatch.

**Why.** Coordinator request after two code fixes (packaging loader; unencoded-character check in `pipeline/label/validate.py`).

**Evidence.**

- Diff of `pilot_v1.json` against `pilot_v2.json`: only packaging keys changed (entries 8 -> 14; packaging/ko n 8 -> 14, fit 35x25 0.5 -> 0.2857, 60x45 1.0 -> 0.8571, median cells 7 -> 7.5; packaging/en, /es, /ja added; agreement packaging/latin 0/6 added; English contraction saving packaging 30 -> 30 cells). Every other value is identical. Totals: 12,327 -> 12,351 term-language pairs; 5,445 -> 5,451 entries.
- New derived counts from `results/label/pilot_terms_v2.jsonl`: PET takes 8 cells in Korean braille and 5 in English braille; 121 Korean terms (98 chemical-product, 23 drug) contain characters outside U+2800-U+28FF, of which 105 pass the round trip; the rule-gap count (135 of 149) is unchanged.

**Request not applied as written (unencoded-character check).** The request said to describe the new check in Methods and to state that the corpus count is 0. Neither holds for the results file:
1. `pilot_v2.json` and `pilot_terms_v2.jsonl` were written at 20:45:56, before `pipeline/label/validate.py` was changed at 20:46:11, so no v2 number reflects the check.
2. `validate.py` line 52 does not parse (`SyntaxError: unterminated string literal`): the `"
"` in the check is a raw line break inside the string. Any import of `pipeline.label.transcribe` or `validate` fails, so the evaluation cannot be rerun and Fig. 2 could not be re-rendered.
3. The count is not 0: 121 Korean terms in the per-term v2 file carry such characters ("…" 23, "&" 21, "#" 19, "+" 16, "%" 15, Greek letters and others), 105 of them now passing round trip. The KCIA cosmetics sample, which the per-term file omits, has 0 (checked in memory).
The v2 manuscript therefore keeps the pass-through limitation, updated with these counts, and does not describe the check as applied. Once `validate.py` is fixed and the evaluation rerun, a v3 would describe the check in Methods and update Table 5 (Korean chemical-product and medicine round trip would fall by up to 82 and 23 terms).

**Fig. 2.** Copied from v1 (`Fig2_face_example_v1.*`, `fig2_record_v1.json`) to the v2 names without re-rendering, because the pipeline import fails (point 2 above). Its inputs (the toner record and the encoder) did not change. Figs. 1 and 4 re-rendered byte-identical to v1; Fig. 3 gained three packaging rows.

**Check results** (`format_check_v2.md`): abstract 242 words, four labelled parts; keywords 8; Implications 4 bullets; tables 6 = captions 6 = cited 6, in order; figures 4 files = 4 captions = 4 alt texts = 4 cited, in order; references 44 = 44 distinct citations, all cited, first appearance in order; Korean numbering identical; em dashes 0; TIFFs 1200 dpi; main text 5,005 words (KO 3,242 어절).

**Previous version.** v1, kept in place: `draft_en_v1.md`, `draft_ko_v1.md`, `cover_letter_drat_v1.md`, `OUTLINE_v1.md`, `format_check_v1.md`, `src/*_v1.md`, `tools/doi_checks_v1.json`, `figures/*_v1.*`. The scripts now build v2; v1 was built from `pilot_v1.json` with `VERSION = "v1"`.

## v1 (2026-11-29)

**What.** First complete package for Disability and Rehabilitation: Assistive Technology (article type: research on products and devices).

- `OUTLINE_v1.md`: contributions, novelty against Paper 1 (published) and Paper 4 (in preparation), venue, open items.
- `draft_en_v1.md`: English manuscript. Structured abstract (Purpose / Materials and Methods / Results / Conclusion), 8 keywords, Implications for Rehabilitation (4 bullets), Introduction with related work, Materials and methods, Results, Discussion (two-tier label, SME, policy, parity of access, extensibility, limitations, future work), Conclusion, declarations, 43 numbered references, figure captions, alt text.
- `draft_ko_v1.md`: Korean version with the same table, figure and reference numbering.
- `cover_letter_drat_v1.md`: cover letter with a boundary table against Paper 1 and Paper 4; requests open review.
- Figures `figures/Fig1_pipeline_v1`, `Fig2_face_example_v1`, `Fig3_fit_rates_v1`, `Fig4_failure_buckets_v1` (PNG and LZW TIFF, 1200 dpi, 170 mm wide); scripts in `figures/src/`. Fig. 2 draws the braille through `pipeline.label` (compose, transcribe, render_svg geometry) and writes `figures/fig2_record_v1.json`.
- `tools/`: table generator, reference numbering, manuscript build, format check, DOI check record.
- `format_check_v1.md`: scripted check output.

**Why.** The venue study (`JOURNAL_CANDIDATES_v1.md`) placed DRAT first; the manuscript had to follow its format from the start (CLAUDE.md, 논문 원고 형식 rule 0).

**Evidence.**

- All result numbers: `results/label/pilot_v1.json` (liblouis 3.39.0, MFDS grid), pasted through `tools/make_tables.py`. Percentages in tables are computed from counts (rate x n, rounded) so that, for example, 49 of 1,380 prints as 3.6.
- Pre-correction gold score 263/284 and the five corrections: `notes/2026-11-29-encoder-fixes.md`.
- One derived count added from the per-term results file: 135 of the 149 number-hyphen-Hangul failures have a digit-shaped first cell after the hyphen (`results/label/pilot_terms_v1.jsonl`, counted 2026-11-29).
- Regulatory facts: only items marked 원문 확인 in `docs/research/2026-11-29_verification_v1.md` and the TRIS facts in `docs/research/2026-11-29_packaging_braille_regulation_v2.md`.
- References: 9 DOIs resolved through doi.org and compared with Crossref or arXiv records; non-DOI sources read where stated (`tools/doi_checks_v1.json`). Dropped: liblouis PR #2018, the secondary-only Chinese, Japanese and cosmetics items in `academic_related_work.md`.

**Check results** (`format_check_v1.md`): abstract 242 words with four labelled parts; keywords 8; Implications 4 bullets; tables 6 = captions 6 = cited 6, in order; figures 4 files = 4 captions = 4 alt texts = 4 cited, in order; references 43 = 43 distinct citations, all cited, first appearance in order; Korean numbering identical; em dashes 0; figure TIFFs 1200 dpi; main text 4,879 words.

**Open items marked [AUTHOR TO CONFIRM].** Acknowledgements; generative AI statement; data availability (label pipeline and results not yet in the public repository; deposit a release with a DOI); biographical note; the AI sentence in the cover letter.

**Previous version.** None (v1 is the first).
