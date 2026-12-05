# Reading a Cosmetics Label Without Aiming: Open Fiducial Markers and Structured Ingredient Summaries Where Braille Does Not Fit

Yuyong Kim
University of Wisconsin-Madison, Madison, WI 53706, USA
Email: yuyongkim@gmail.com
ORCID: 0009-0006-4842-666X

---

## Abstract

**Purpose.** A 30 mL cosmetics bottle can carry a product name in braille and little else, while the ingredient list, which a user with a fragrance allergy needs, is the longest text on the label. This report tests an access route for the label text that braille cannot carry.

**Methods.** For recognition without aiming, we reviewed NaviLens licensing and measured detection of an open alternative, ArUco fiducial markers, across marker size, off-axis angle, container curvature and specular highlight in synthetic scenes. An ingredient summariser bands an INCI list by concentration order, flags EU-labelled fragrance allergens and emits a plain-text summary for speech output. We checked its Korean allergen spellings against the Korean Cosmetic Association dictionary and scored it on 12,928 product ingredient lists from Open Beauty Facts.

**Results.** On a flat surface, detection was complete out to 70° off-axis when the marker occupied 3.4% of frame width. On a cylinder, tolerance fell to 15° for a marker spanning 20% of the circumference (a serum bottle) and to head-on only at 40% (a lip balm). Every condition tolerated a highlight peak of 130 of 255; none survived 210. The summariser held Korean names for 12 of the 26 allergens, none wrong; the dictionary raised this to 25. On the product lists it flagged 94.2% of allergen mentions, up from 88.5% after fixes to list splitting.

**Conclusions.** An open non-aim route exists without a commercial licence. Package area and container curvature set its limits. The summary reports what the label states and does not assess safety.

**Keywords:** accessibility; blindness; non-aim scanning; fiducial markers; cosmetic ingredients; speech output

---

## 1. Introduction

The MSDS braille corpus released earlier in this series [1] assumes a page, and cosmetics packaging offers none. Braille on a small pack can carry the product name and type. This report takes up the rest of the label.

Cosmetics labels mark the boundary of the series, where the earlier approach does not extend and a different access route is needed. The reader has to find the package, identify it without sight, and hear the contents.

### 1.1 Finding the code is the task

A standard QR code requires framing: a known location, roughly square on, close enough, held still. Each of the four presupposes sight. For a blind shopper, finding the code is the task, and a plain QR code gives no cue to its location.

Work on camera aids for blind users has documented this for over fifteen years. Tekin and Coughlan built a phone barcode reader that guides the user to the barcode with audio cues before it decodes anything [2]. In the later evaluation of their reader, with five blind or visually impaired participants, they describe finding the barcode as a prerequisite to reading it [3]. Manduchi and Coughlan asked 18 blind participants to aim a recognition app at a target; in many cases a wider camera field of view did not help and sometimes hurt [4]. Gurari et al. found that photographs taken by blind people in the VizWiz collection are often of poor quality [5], and Chiu et al. annotate framing, where parts of the needed item are missing, as one of the quality flaws in such images [6].

### 1.2 Codes designed to be found

One answer makes the code itself findable. Coughlan and Manduchi designed colour targets that a camera phone held still detected at distances up to about 10 m [7]. Sáez et al. described a dense, long-range colour marker for guiding visually impaired people [8]. NaviLens, a colour code developed by the Spanish company Neosistec with the University of Alicante [9], has been deployed at New York bus stops [10] and on Kellogg's Coco Pops packaging in a 2020 UK trial [11]. Publishing NaviLens codes requires a licence from the company, and we found no public pricing.

Accessible QR (Zapvision) takes another route: dots and dashes around one corner of a standard QR code let the vendor's app detect it from further away. The vendor states that a 15 mm code announces the product category and its distance at 1.10 m and the product information at about 60 cm, and names Unilever, Bayer and Diageo among its adopters [12]. Baker et al. added picture-taking guidance to a talking QR reader for tactile graphics and tested it with ten blind and low-vision participants [13].

Consumers value such codes alongside braille. In interviews with 12 consumers with visual impairment in India, braille combined with QR codes was the strategy they judged most beneficial [14].

### 1.3 What this report adds

Of the findable codes above, NaviLens and Accessible QR are read with their vendors' apps, and the colour targets and the talking QR reader were built for wayfinding and tactile graphics. This report asks whether a free fiducial-marker library gives a cosmetics pack the same non-aim property, and how far container curvature and gloss limit it. It pairs the marker with a summary of the ingredient list for speech output and scores that summary on ingredient lists from real products.

## 2. Methods

### 2.1 Selecting an open alternative

Open scanners such as ZXing, ZBar and html5-qrcode read QR and barcodes but do not provide the non-aim property. They inherit QR's framing requirement, so nothing changes from the user's side.

The open technology that does have the property is the fiducial marker. ArUco [15], bundled with OpenCV, and AprilTag [16] are open fiducial systems that recover a marker's full pose from a single image. Their authors built them for scenes where the camera moves and the marker sits wherever it happens to be, so detection at distance and angle is part of the design.

### 2.2 Measuring detection

A marker from the `DICT_4X4_50` dictionary was rendered, warped in perspective about the vertical axis to simulate off-axis viewing, degraded with Gaussian blur (σ = 0.8) and sensor noise (σ = 6), and placed at the centre of a 1280×720 frame. We used twelve noise seeds per condition. Sections 3.1 and 3.3 add curvature and a specular highlight to the same scene. Fig. 1 shows one scene from each kind of condition, with the detector's result on it.

### 2.3 Summarising the ingredient list

Read verbatim, an INCI list is a run of syllables with no structure. The summariser restructures it along three axes.

**Concentration order.** INCI is ordered by descending concentration, so position carries information that a flat reading discards. The summariser bands the list and reads the head separately.

**Labelled fragrance allergens.** The summariser holds 26 fragrance allergens taken from Annex III of EU Cosmetics Regulation 1223/2009 [17], which must be named in the ingredient list above a concentration threshold. Regulation (EU) 2023/1545 counts 24 allergens as individually labelled at the time of its adoption and adds 56 more; products that omit them may not be placed on the EU market after 31 July 2026 [18]. The summariser reports the allergens on its list that a label contains, in English and Korean, and does not yet hold the 56 additions.

The output states that these are ingredients labelling rules require to be named, and that this does not mean they are dangerous. An allergen list read in a warning tone would be a safety claim we are not qualified to make.

A Korean-market bottle prints 리날룰, not *linalool*, so matching depends on having the right Hangul. A spelling wrong by one syllable does not raise an error: the allergen is read out as an ordinary ingredient and the user is told nothing is there. A silent miss is the failure mode that harms someone, so we checked all 26 against the Korean Cosmetic Association dictionary [19] instead of relying on our own transliterations.

**Root decomposition.** Ingredient names are decomposed using the chemical-name root lexicon in the project repository (pipeline/morphology.py), built for the earlier corpus. The Latin and Greek stock that names industrial chemicals also names cosmetic ingredients, so the same lexicon applies. Where the label is in English, the English side of the same lexicon is used. The roots are returned with each ingredient for a screen or a braille display; the spoken summary leaves them out.

Output is plain text without markup and passes unchanged through the published braille encoder [1] for a refreshable display.

**Worked example.** Table 1 gives the output for a 12-ingredient list constructed for illustration; it names no marketed product. The summariser read the English and the Korean spelling of the list the same way: 12 ingredients, three at the head of the list, and four flagged allergens. The lexicon found roots for 3 of the 12 English names and for 1 of the 12 Korean names.

**Table 1.** Summariser output for an example INCI list of 12 ingredients, in the English and Korean spellings a label would print. Band follows position in the list (most, high, middle, trace). Flag marks fragrance allergens on the summariser's EU list. Roots come from the project lexicon; a dash means none was found.

| # | English label | Korean label | Band | Flag | Roots (EN / KO) |
|---:|---|---|---|---|---|
| 1 | Water | 정제수 | most | - | - / - |
| 2 | Glycerin | 글리세린 | high | - | - / - |
| 3 | Butylene Glycol | 부틸렌글라이콜 | high | - | glycol, butyl / - |
| 4 | Niacinamide | 나이아신아마이드 | middle | - | amide / amide |
| 5 | Caprylic/Capric Triglyceride | 카프릴릭/카프릭트라이글리세라이드 | middle | - | - / - |
| 6 | Cetearyl Alcohol | 세테아릴알코올 | middle | - | - / - |
| 7 | Parfum | 향료 | trace | - | - / - |
| 8 | Linalool | 리날룰 | trace | allergen | - / - |
| 9 | Limonene | 리모넨 | trace | allergen | - / - |
| 10 | Citronellol | 시트로넬올 | trace | allergen | - / - |
| 11 | Phenoxyethanol | 페녹시에탄올 | trace | - | - / - |
| 12 | Hexyl Cinnamal | 헥실신남알 | trace | allergen | hexyl / - |

The summariser speaks Korean. Translated, its summary of the English list reads: "12 ingredients. In order of amount: Water, Glycerin, Butylene Glycol. Labelled fragrance ingredients: Linalool, Limonene, Citronellol, Hexyl Cinnamal. EU cosmetics rules require these names to be printed. This does not mean they are dangerous; it lets people with an allergy check. Others: Niacinamide, Caprylic/Capric Triglyceride, Cetearyl Alcohol, Parfum, Phenoxyethanol. This summary does not judge how the ingredients act on skin." The Korean list gives the same sentences with the Korean names. Section 3.5 scores the summariser on real product labels.

## 3. Results

Table 2 and Fig. 2 give the detection rate on a flat surface.

**Table 2.** ArUco detection rate on a flat surface, by marker size (pixels, with the share of the 1280-pixel frame width in parentheses) and off-axis angle. 4×4 marker, Gaussian blur σ = 0.8, sensor noise σ = 6; twelve synthetic trials per condition.

| Marker size | 0° | 15° | 30° | 45° | 60° | 70° |
|---:|---:|---:|---:|---:|---:|---:|
| 200 px (15.6%) | 100% | 100% | 100% | 100% | 100% | 100% |
| 120 px (9.4%) | 100% | 100% | 100% | 100% | 100% | 100% |
| 72 px (5.6%) | 100% | 100% | 100% | 100% | 100% | 100% |
| 44 px (3.4%) | 100% | 100% | 100% | 100% | 100% | 100% |
| 24 px (1.9%) | 100% | 100% | 100% | 100% | 100% | 0% |
| 16 px (1.2%) | 67% | 100% | 100% | 25% | 8% | 0% |

Head-on, detection held down to 12 px, under 1% of frame width. Angle tolerance was complete to 70° provided the marker occupied about 44 px, or 3.4% of frame width.

Translated to a package, a 2 cm marker stays above 44 px out to roughly arm's length on a typical phone camera, at any angle a shopper would plausibly hold. A free library therefore provides the non-aim property at these distances.

### 3.1 Re-measuring on a curved surface

Cosmetics packaging is mostly cylindrical. A marker wrapped around a bottle is not a plane seen at an angle: the further from the centre line, the more the surface turns away, so the marker's own squares compress unevenly across its width. A homography cannot express that.

We projected the marker onto a cylinder and measured again (Table 3). The free parameter is the ratio of marker width to container circumference.

**Table 3.** ArUco detection rate on a cylinder, by marker width as a share of the container's circumference and off-axis angle. Marker 120 px; the example containers assume a 20 mm marker; twelve synthetic trials per condition. No specular highlight.

| Marker width / circumference | 0° | 15° | 30° | 45° | 60° |
|---|---:|---:|---:|---:|---:|
| flat (label card) | 100% | 100% | 100% | 100% | 100% |
| 0.10 (wide jar, d = 70 mm) | 100% | 100% | 100% | 0% | 0% |
| 0.20 (serum bottle, d = 30 mm) | 100% | 100% | 0% | 0% | 0% |
| 0.30 | 100% | 100% | 0% | 0% | 0% |
| 0.40 (lip balm, d = 16 mm) | 100% | 0% | 0% | 0% | 0% |
| 0.50 | 100% | 0% | 0% | 0% | 0% |

Head-on detection is unaffected by curvature; angle tolerance collapses (Fig. 3).

This retracts much of the planar result: a 20 mm marker tolerated 30° on a wide jar, 15° on a serum bottle and only head-on viewing on a lip balm.

Others report the same direction of effect. Wang et al. call the suitability of flat markers on curved objects limited and designed CylinderTag for cylindrical surfaces [20]. In a preprint on spacecraft docking, Thakur et al. detected AprilTag on a cylindrical mock-up in every trial up to 60° and in 56% at 70°, and Fractal ArUco in 99.3% of trials on a flat target against 21.9% on the curved one [21]. Their marker sizes and targets differ from ours, so the angles do not transfer; the drop from flat to curved appears in both studies.

### 3.2 Korean allergen names

Table 4 gives the result of checking the 26 allergens against the dictionary.

**Table 4.** Korean names for the 26 EU-labelled fragrance allergens on the summariser's list, checked one by one against the Korean Cosmetic Association dictionary [19]. Counts of allergens.

| | Count |
|---|---:|
| Our spelling matched the dictionary | 12 |
| Our spelling was wrong | 0 |
| We had no Korean name; the dictionary has one | 12 |
| No standardised Korean name exists | 2 |

None of our spellings was wrong. The gap was in coverage: before this check the summariser could recognise 12 of the 26 allergens on a Korean label and would have passed silently over the other 14. It now recognises 25: the 24 with a dictionary name, and anisyl alcohol under our own spelling. Re-running the check on the adopted table (2 December 2026) found 22 names matched by search, none wrong, and the same four not found under their fragrance-chemical names: the two lichens, matched under their botanical names, and the two without a Korean entry.

Two have no Korean entry. Hydroxyisohexyl 3-cyclohexene carboxaldehyde has been banned in EU cosmetics since August 2021, so a Korean register has no reason to carry it. Anisyl alcohol has no standardised Korean name, which leaves a gap: a Korean label that declares it does so in whatever spelling the manufacturer chooses, and no reader, automated or human, can rely on matching it.

Two others are listed only under their botanical INCI, so the Korean names are the lichens': *Evernia prunastri* is 참나무이끼추출물 and *Evernia furfuracea* is 나무이끼추출물. A summariser keyed to the fragrance-chemical name alone misses both.

### 3.3 Gloss

Cosmetics packaging is glossy, and the cylinder study left that untested. A glossy cylinder under a point light carries a bright vertical band where the surface bisects the light and the camera, and inside the band the sensor clips. We added a Blinn-Phong highlight to the cylinder model and swept its peak brightness against the width of its bright core, measured in marker cells (Table 5).

**Table 5.** Highest specular peak at which detection stayed at 12/12. Peak is in units of the 0-255 sensor range; core width is the highlight's half-power width in marker cells, of which a 4x4 marker has six across.

| Core width | wrap 0.10 | wrap 0.20 |
|---|---:|---:|
| under 1 cell | not run | 170 |
| 1.4-1.6 cells | 130 | 130 |
| 2.3-2.8 cells | 130 | 150 |
| 3.9-4.6 cells | 150 | 170 |
| 7.8 cells | 170 | not run |

Detection survived every condition up to a peak of 130, and no condition survived 210 (Fig. 4). Between those two the conditions part company, and the width of the highlight moves the boundary by less than this sweep can resolve.

Failure depends on how many cells the lobe covers, and the marker as a whole does not saturate. The lobe peaks at full strength whatever its width, so the brightest column always receives the same lift; what changes is how many cells go with it. A core narrower than one cell is averaged away by the detector's own cell sampling, which is why the narrowest lobe on the tighter container tolerates as much as the broadest one.

The practical reading concerns exposure. The tolerated peak is a fraction of the sensor range, so a camera that meters for the highlight keeps the marker readable and one that lets the highlight blow out loses it. That is a capture-side setting, independent of the shop's lighting, and it is cheaper to fix than either.

### 3.4 The shape of the failure

On a flat surface, detection fails with size before it fails with angle (Fig. 2). On a curved one, angle binds first. The two constraints act together, so there are two design variables: the area a package can give up, and the curvature that area sits on.

### 3.5 The summariser on real labels

Open Beauty Facts is an open database of cosmetic products whose contributors type or photograph the ingredient list off the pack [22]. Its export of 5 December 2026 holds 81,800 products, 24,618 of them with an ingredient list. We kept a list when Open Beauty Facts had split it into at least three ingredients and resolved at least 80% of them to its English INCI taxonomy, and kept identical lists once: 12,928 lists. The filter rests on Open Beauty Facts' parser, so our summariser had no say in which lists entered.

The reference for allergen recall is a text search. One of the 26 allergens counts as present when its name occurs in the raw list as a whole phrase, ignoring case, with a hyphen and a space treated alike and longer names matched first. The search found 19,859 mentions; 42.9% of the lists carry at least one, led by linalool (26.2% of lists) and limonene (26.0%).

The first run found two faults in the summariser (Table 6). It split a list only at commas, so lists separated by middle dots, bullets, spaced dashes or full stops reached the allergen lookup as one long item, and a footnote mark (Linalool*) or a CAS number in brackets also defeated the exact match. And on lists of 50 or more ingredients it took the fifth and later high-share names out of the reading order without reading them or counting them among the names it said it had skipped. We added these separators, stripped footnote marks, looked names up without bracketed notes, numbers and hyphen-for-space variants, and returned the extra high-share names to the reading order. Recall rose from 88.5% to 94.2%, and no list now loses a name without notice.

**Table 6.** The ingredient summariser on 12,928 product ingredient lists from Open Beauty Facts, before and after the fixes to list splitting described in Section 3.5. Allergen mentions are occurrences of the 26 EU-labelled fragrance allergens found by whole-phrase text search of the raw list. Names read counts the ingredient names in the spoken summary.

| | Before fixes | After fixes |
|---|---:|---:|
| Allergen mentions found by text search | 19,859 | 19,859 |
| Flagged by the summariser | 17,575 (88.5%) | 18,703 (94.2%) |
| Flagged but not found by the search | 1 | 1 |
| Lists with a name dropped without notice | 299 | 0 |
| Names read, median (list length, median) | 11 (19) | 11 (20) |

The one flag outside the search is correct: a Korean label printing 제라니올 (geraniol), which an English-only search cannot see. Of the 1,156 mentions still missed, 810 (70%) are in lists printed with no separator between names at all; most of the rest sit in items where a bracketed note, a number or a full stop joins the allergen to another name. Splitting a list with no separators needs an ingredient vocabulary, which the summariser does not have.

## 4. Discussion

ArUco carries no payload. A marker ID is a small integer, so a resolver mapping ID to product is required. NaviLens bundles that service. Accessible QR keeps a standard QR code at its centre, so it carries a URL and needs no separate resolver [12]. With ArUco the resolver has to be built.

We accept that cost at prototype stage. In exchange, anyone can print the marker and run the detector without a licence, and the ingredient data stay with whoever runs the resolver. The two commercial codes may detect better than ArUco under the conditions we modelled; we did not test them, and Section 6 lists that as a limitation.

The marker route and the braille on the pack serve different parts of the same label. The braille names the product; the marker leads to the full ingredient list. How much braille fits, and in which codes, is outside the scope of this report.

## 5. Scope boundary

The pipeline covers information access only. It does not assess ingredient safety, predict skin reactions, or rank products. The boundary is implemented in the output text rather than in a disclaimer: the summary closes by stating that it does not judge how ingredients act on skin.

We treat this as a design constraint: a system built without dermatological training that sounds authoritative about cosmetic safety would be worse than no system, because users would trust it.

## 6. Limitations

- The measurement uses synthetic scenes with no motion blur, no rolling-shutter skew and no occlusion by fingers. It should be read as an upper bound.
- Gloss is now modelled, but a Blinn-Phong lobe is not a photograph of a coated bottle: it has no coating texture, no coloured light, no inter-reflection between the container and its surroundings, and one light rather than a room full of them. Section 3.3 bounds the effect and leaves it unsettled.
- The specular sweep was run head-on only, so gloss and off-axis angle were never varied together. They plausibly interact, since both consume the same contrast budget.
- The ID-to-product resolver is not implemented.
- We did not measure NaviLens or Accessible QR under the same synthetic conditions, so this report makes no claim about which code a blind shopper finds faster.
- The summariser holds the 26 allergens from Annex III and none of the 56 that Regulation (EU) 2023/1545 added [18].
- The allergen list is the EU's. Its Korean spellings are now the Korean register's, but Korean labelling *rules* still were not cross-checked: which allergens Korea requires to be declared, and above what threshold, is a separate question from what they are called.
- Root coverage is partial: in the worked example the lexicon found roots for 3 of 12 English names and 1 of 12 Korean names (Table 1), and on the product lists for 25.6% of 45,337 distinct parsed names, a count that includes names fused by missing separators.
- The product lists test the English INCI path. The filter keeps lists that Open Beauty Facts resolved to English INCI, so Korean labels were not scored on real data.
- Recall on the product lists is measured against correctly spelled names. A name misspelled by OCR (Citronelol) escapes both the search and the summariser, so neither count includes it.
- Anisyl alcohol is matched only under our own spelling, 아니스알코올. A Korean label that spells it differently will be missed, since no standardised spelling exists to match against.
- No blind user has tried this. We measured detection rates and reasoned about summary structure; no reader has validated either.

### Expert-review candidates

- The marker area real cosmetics packaging can give up, and whether it clears 44 px at usable distances.
- Whether a real coated container's highlight behaves like the modelled lobe. Section 3.3 predicts that exposure control matters more than the light's angular size, and that is the prediction a photograph would test first.
- Whether flagging an allergen is information access or interpretation. We drew that line on the access side and said so in the output, but without a dermatologist.

## 7. Conclusion

A non-aim recognition route exists without a commercial licence, but how forgiving it is depends on container shape: 70° on a flat label, 30° on a wide container, near head-on only on a narrow one. The constraints are package area and curvature. The ingredient summary conveys the label's content and what labelling rules single out, and the output states that interpretation is out of scope. On 12,928 real ingredient lists it flagged 94.2% of allergen mentions; lists printed without separators hold most of the rest.

## Declarations

**Funding.** No funding was received for this work.

**Competing interests.** The author declares no competing financial or non-financial interests.

**Ethics approval.** Not applicable. The study involved no human participants or animals.

**Consent to participate and for publication.** Not applicable.

**Data availability.** The marker measurement scripts, the cylinder and specular sweeps, their JSON outputs, the ingredient summariser, the allergen check and the printable marker sheet are available at https://github.com/yuyongkim/inconvenience-msds. No photographs exist to release; every detection figure is synthetic and the code that generates it is included. The 12,928 product ingredient lists, the scores before and after the fixes, and one row per missed allergen mention are in `paper4_UAIS/dataset/` of the same repository, under the Open Database Licence 1.0 as a derivative of Open Beauty Facts [22]. The Korean Cosmetic Association dictionary is cited, not redistributed.

**Code availability.** Same repository (MIT licence). The commands below regenerate every table and figure. The allergen check queries the dictionary live, so a re-run checks the current table; the result for the hand-made table behind Table 4 is the committed `docs/track-b-allergen-ko-check.json`.

```
python scripts/marker_feasibility.py
python scripts/marker_cylinder.py
python scripts/marker_specular.py
python scripts/allergen_ko_check.py
python paper4_UAIS/figures/src/gen_fig_scenes.py --lang en --stem Fig1_v6
PYTHONIOENCODING=utf-8 python paper4_UAIS/tools/example_summary.py
python paper4_UAIS/dataset/build_corpus.py --raw obf_products_2026-12-05.csv.gz --out paper4_UAIS/dataset/obf_inci_corpus_v1.jsonl.gz
PYTHONIOENCODING=utf-8 python paper4_UAIS/dataset/evaluate_corpus.py --corpus paper4_UAIS/dataset/obf_inci_corpus_v1.jsonl.gz --out corpus_eval.json --misses misses.csv [--summariser v1]
python -c "from pipeline.ingredient_summary import summarize; print(summarize('Water, Glycerin, Linalool'))"
python -c "from pipeline.ingredient_summary import summarize; print(summarize('정제수, 글리세린, 참나무이끼추출물, 리날룰, 헥실신남알'))"
```

**Author contributions.** Y.K. conceived the study, implemented the marker measurements and the ingredient summariser, performed the analysis, prepared the figures and tables, wrote the manuscript and approved the final version.

**Use of generative AI.** Claude (Anthropic) was used to assist in code development and data processing scripts under the author's direction. The author verified all outputs.

## References

[1] Kim, Y. (2026). KOSHA-Braille: infrastructure-grade accessibility for Korean chemical safety information. *Universal Access in the Information Society*, 25, 116. https://doi.org/10.1007/s10209-026-01381-0

[2] Tekin, E., & Coughlan, J. M. (2010). A mobile phone application enabling visually impaired users to find and read product barcodes. In *Computers Helping People with Special Needs (ICCHP 2010)*, Lecture Notes in Computer Science, vol. 6180 (pp. 290-295). Springer. https://doi.org/10.1007/978-3-642-14100-3_43

[3] Tekin, E., Vásquez, D., & Coughlan, J. M. (2013). S-K smartphone barcode reader for the blind. *Journal on Technology and Persons with Disabilities*, 28, 230-239. PMCID: PMC4288446

[4] Manduchi, R., & Coughlan, J. M. (2014). The last meter: blind visual guidance to a target. In *Proceedings of the SIGCHI Conference on Human Factors in Computing Systems (CHI '14)* (pp. 3113-3122). ACM. https://doi.org/10.1145/2556288.2557328

[5] Gurari, D., Li, Q., Stangl, A. J., Guo, A., Lin, C., Grauman, K., Luo, J., & Bigham, J. P. (2018). VizWiz Grand Challenge: answering visual questions from blind people. In *2018 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)* (pp. 3608-3617). IEEE. https://doi.org/10.1109/CVPR.2018.00380

[6] Chiu, T.-Y., Zhao, Y., & Gurari, D. (2020). Assessing image quality issues for real-world problems. In *2020 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)* (pp. 3643-3653). IEEE. https://doi.org/10.1109/CVPR42600.2020.00370

[7] Coughlan, J., & Manduchi, R. (2007). Color targets: fiducials to help visually impaired people find their way by camera phone. *EURASIP Journal on Image and Video Processing*, 2007, 096357. https://doi.org/10.1155/2007/96357

[8] Sáez, J. M., Lozano, M. A., Escolano, F., & Pita Lozano, J. (2020). An efficient, dense and long-range marker system for the guidance of the visually impaired. *Machine Vision and Applications*, 31, 57. https://doi.org/10.1007/s00138-020-01097-y

[9] AccessibleEU Centre. NaviLens: smart signage system for inclusive way-finding (Spain). European Commission. https://accessible-eu-centre.ec.europa.eu/navilens-smart-signage-system-inclusive-way-finding-spain_en (accessed 3 December 2026)

[10] Metropolitan Transportation Authority. (2020, October 26). MTA pilots smartphone app to help blind and low-vision bus riders [Press release]. Archived at https://web.archive.org/web/20211013111522/https://new.mta.info/press-release/mta-pilots-smartphone-app-to-help-blind-and-low-vision-bus-riders (accessed 3 December 2026)

[11] NaviLens. Accessible packaging: Kellogg's × RNIB + NaviLens [Case study]. https://www.navilens.com/en/case-studies/kelloggs-rnib-cereales-accesibles (accessed 3 December 2026)

[12] Zappar. Zapvision: what is Accessible QR (AQR)? https://www.zappar.com/zapvision/accessible-qr-codes/ (accessed 3 December 2026)

[13] Baker, C. M., Milne, L. R., Scofield, J., Bennett, C. L., & Ladner, R. E. (2014). Tactile graphics with a voice: using QR codes to access text in tactile graphics. In *Proceedings of the 16th International ACM SIGACCESS Conference on Computers & Accessibility (ASSETS '14)* (pp. 75-82). ACM. https://doi.org/10.1145/2661334.2661366

[14] Thadikaran, G. B., & Singh, S. K. (2026). Navigating the need for accessible labelling through the narratives of consumers with visual impairment in India. *British Journal of Visual Impairment*, 44(2), 287-298. https://doi.org/10.1177/02646196241285276

[15] Garrido-Jurado, S., Muñoz-Salinas, R., Madrid-Cuevas, F. J., & Marín-Jiménez, M. J. (2014). Automatic generation and detection of highly reliable fiducial markers under occlusion. *Pattern Recognition*, 47(6), 2280-2292. https://doi.org/10.1016/j.patcog.2014.01.005

[16] Olson, E. (2011). AprilTag: a robust and flexible visual fiducial system. In *2011 IEEE International Conference on Robotics and Automation (ICRA)* (pp. 3400-3407). IEEE. https://doi.org/10.1109/ICRA.2011.5979561

[17] European Parliament and Council. Regulation (EC) No 1223/2009 on cosmetic products, Annex III.

[18] European Commission. (2023). Commission Regulation (EU) 2023/1545 of 26 July 2023 amending Regulation (EC) No 1223/2009 as regards labelling of fragrance allergens in cosmetic products. *Official Journal of the European Union*, L 188, 1-23. http://data.europa.eu/eli/reg/2023/1545/oj

[19] 대한화장품협회 [Korean Cosmetic Association]. *화장품 성분사전* [Cosmetic Ingredient Dictionary]. https://kcia.or.kr/cid

[20] Wang, S., Zhu, M., Hu, Y., Li, D., Yuan, F., & Yu, J. (2024). CylinderTag: an accurate and flexible marker for cylinder-shape objects pose estimation based on projective invariants. *IEEE Transactions on Visualization and Computer Graphics*, 30(12), 7486-7499. https://doi.org/10.1109/TVCG.2024.3350901

[21] Thakur, R. K., Vrba, M., & Saska, M. (2026). Spacecraft fiducial marker for autonomous rendezvous, proximity operations, and docking. arXiv preprint arXiv:2606.27566. https://arxiv.org/abs/2606.27566

[22] Open Beauty Facts. Open Beauty Facts product database, full export of 5 December 2026. Open Database Licence 1.0. https://world.openbeautyfacts.org (accessed 5 December 2026)

---

## Figures

**Fig. 1** Example synthetic scenes and the detector's result on each, one seed per condition; each condition was detected in 12 of 12 or 0 of 12 trials in the sweeps behind Tables 2, 3 and 5. Values in parentheses are marker width as a share of container circumference; peak is the specular highlight's peak brightness on the 0-255 scale (serum bottle, head-on). The curved scenes stay close to square to the eye, but their columns compress unevenly toward the far edge, which shows as a narrower margin on that side. (`figures/Fig1_v6.png`)

**Fig. 2** ArUco detection rate on a flat surface, by marker size and off-axis angle. Failing cells cluster at the bottom (small markers) rather than at the right (wide angles). Twelve trials per condition, synthetic scenes. (`figures/Fig2_v6.png`)

**Fig. 3** Detection on a cylinder. The larger the share of the container's circumference a marker spans, the narrower the angle tolerance. Head-on detection is unaffected by curvature. (`figures/Fig3_v6.png`)

**Fig. 4** Detection against the peak brightness of a specular highlight, for four highlight widths on two curvatures. Every condition holds to a peak of 130 out of 255 and none survives 210; the shaded span is where they part company. Synthetic highlight, not photographs. (`figures/Fig4_v6.png`)
