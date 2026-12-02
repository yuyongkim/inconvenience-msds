# Paper 4 CHANGELOG

## v3 (2026-12-02)

**What.** Self-citations cut to published work, and the contact email changed, before submission today. Results and figures unchanged. v2 files and `submission_v2/` are untouched.

- Removed the two unpublished self-citations: [2] Paper 6 (submitted to DRAT) and [6] Paper 3 (in preparation). References 6 -> 4, renumbered by first citation: [1] Paper 1, [2] Garrido-Jurado et al. 2014, [3] EU Regulation 1223/2009, [4] KCIA dictionary.
- Introduction: the companion-study sentence replaced by "Braille on a small pack can carry the product name and type." Methods: root decomposition now names `pipeline/morphology.py` (used by `pipeline/ingredient_summary.py`) instead of the Paper 3 lexicon. Discussion: the braille-fit question is stated as outside the scope. Same changes in the Korean version.
- Generative AI statement filled with the Paper 6 wording, limited on the author's instruction to code and data-processing scripts (no manuscript drafting). [AUTHOR TO CONFIRM] markers: 0.
- Email ykim288@wisc.edu -> yuyongkim@gmail.com (manuscript and cover letter). Affiliation unchanged.
- Cover letter: the DRAT manuscript is disclosed but described as uncited because unpublished; the Paper 3 sentence removed.
- Figures copied to `*_v3` (PNG and PDF, English and Korean); pixel-identical to v2. Submission PNGs carry 1000 dpi metadata.
- `submission_v3/`: manuscript and cover letter .docx, figures, `README_v3.md`.
- Stop-slop pass on the English manuscript and cover letter (independent review, 28 findings applied): reveal sentences ("What collapses is...", "The result worth the editors' attention..."), staccato fragments, closing aphorisms, "rather than" contrasts, intensifiers ("actually", "genuine") and passives with a person as agent rewritten; heading 1.1 renamed "The framing requirement of QR codes". Numbers, claims and hedges unchanged. The Korean version was not reworded; its numbering is unchanged.
- Folder renamed `paper4/` -> `paper4_UAIS/` (target journal in the name); `scripts/build_submission.py` key renamed to match. v1 and v2 files still name the old `paper4/` paths; they are kept as released.

**Why.** The author asked to reduce self-citation and to submit Papers 4 and 6 today.

**Check results** (`format_check_v3.md`): abstract 245 words, four parts; keywords 6; tables 4 = cited 4 in order; figures 3 = cited 3 in order, files present; references 4 = cited 4 in order; em dashes 0, en dashes 0; heading levels 2; Korean numbering identical; 0 [AUTHOR TO CONFIRM]; main text 1,927 words. The manuscript docx embeds 3 figures and has no field codes.

**Previous version.** v2 and v1 kept in place.

## v2 (2026-12-02)

**What.** UAIS submission package, prepared alongside Paper 6 v5 (DRAT). The v1 files (`draft_en.md`, `draft_ko.md`, `cover_letter_uais.md`, `draft_en.docx`, `figures/Fig1-3.*`, `submission/`) are unchanged and count as v1.

- New: `draft_en_v2.md`, `draft_ko_v2.md`, `cover_letter_uais_v2.md`, `JOURNAL_FORMAT_UAIS.md`, `tools/format_check_uais.py`, `format_check_v2.md`, `figures/Fig1-3_v2.png/.pdf` (English), `figures/Fig1-3_ko_v2.png/.pdf` (Korean), `evidence/allergen_recheck_2026-12-02.json`, `submission_v2/`.
- Figures: the v1 figures carried Korean axis labels and titles inside the image, and the v1 English docx embedded them. `figures/src/labels.py` now holds the figure text per language; the three generators take `--lang` and `--suffix`. English v2 figures have no in-figure title or note (captions are manuscript text), and Fig. 3 drops the in-plot band label, which overlapped the curves. Running the generators without arguments still writes Fig1-3.png byte-identical to v1; `Fig*_ko_v2.png` are byte-identical to v1.
- Abstract cut to 245 words (UAIS 150-250); same four parts and numbers.
- Citations: references renumbered by first citation [1]-[6]; ArUco [3], EU Regulation [4] and the KCIA dictionary [5] are now cited in the text (v1 listed them without citing them). Tables 1-4 and Figs. 1-3 are cited in the text in order (v1 cited no table and cited Fig. 1 after Figs. 2 and 3).
- New reference [2], Paper 6 (submitted, DRAT), cited in the Introduction and the Discussion as the study of the braille that fits; no Paper 6 result is reported here.
- Garrido-Jurado et al. 2014 completed (all four authors, DOI 10.1016/j.patcog.2014.01.005; checked against Crossref and doi.org on 2026-12-02). Paper 1 DOI 10.1007/s10209-026-01381-0 checked the same way (UAIS 25(4):116).
- Allergen reach stated exactly: 25 = 24 with a dictionary name + anisyl alcohol under the project's own spelling (`pipeline/ingredient_summary.ALLERGEN_KO`: 25 entries; only hydroxyisohexyl 3-cyclohexene carboxaldehyde has none). The anisyl alcohol limitation now says it is matched only under that spelling.
- Re-run on 2026-12-02: marker, cylinder and specular sweeps reproduce the committed JSON byte for byte. The allergen check queries the KCIA dictionary live, so it now checks the adopted table (22 matched by search, 0 wrong, 4 not found under fragrance-chemical names: two lichens matched by botanical name, two without an entry); saved as `evidence/allergen_recheck_2026-12-02.json`, and the committed `docs/track-b-allergen-ko-check.json` (the hand-made table behind Table 3) was restored. Section 3.2 and Code availability say this.
- Declarations section added (funding, competing interests, ethics, consent, data, code, author contributions, generative AI [AUTHOR TO CONFIRM]); the Reproduction commands moved under Code availability.
- Em dashes removed (manuscript and cover letter); Table 4 "—" cells now read "not run".
- Cover letter: companion paragraph rewritten for the parallel DRAT submission (no shared data, figures or results; offered to the editor); "cites it" removed from the NaviLens note, since NaviLens has no reference entry.
- `scripts/md_to_docx.py`: the figure pattern also matches `Fig1_v2.png`, so versioned manuscripts embed their figures. Paper 6 manuscripts name no `figures/Fig` path, so their builds are unaffected.

**Why.** The author decided to submit Paper 4 to UAIS and Paper 6 to DRAT separately. The v1 package predated the format rules in CLAUDE.md and failed several of them.

**Check results** (`format_check_v2.md`): abstract 245 words, four parts; keywords 6; tables 4 = cited 4 in order; figures 3 = cited 3 in order, files present; references 6 = cited 6 in order; em dashes 0; heading levels 2; Korean numbering identical; main text 1,952 words. Overlap with Paper 6 v5 (8-word shingles): 51 shared, all reference titles and the author block.

**Previous version.** v1 kept in place without suffix (see above).
