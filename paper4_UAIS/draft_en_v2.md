# Reading a Cosmetics Label Without Aiming: Open Fiducial Markers and Structured Ingredient Summaries Where Braille Does Not Fit

Yuyong Kim
University of Wisconsin-Madison, Madison, WI 53706, USA
Email: ykim288@wisc.edu
ORCID: 0009-0006-4842-666X

---

## Abstract

**Purpose.** A 30 mL cosmetics bottle can carry a product name in braille and little else, while the ingredient list, which a user with a fragrance allergy needs, is the longest text on the label. This report tests an access route for the label text that braille cannot carry.

**Methods.** The route has two components. First, recognition that does not require aiming: we reviewed the licensing terms of NaviLens and measured detection of an open alternative, ArUco fiducial markers, across marker size, off-axis angle, container curvature and specular highlight in synthetic scenes. Second, an ingredient summariser restructures an INCI list by concentration order, EU-labelled fragrance allergens and chemical roots, and emits plain text for speech output. We checked its Korean allergen spellings one by one against the Korean Cosmetic Association dictionary.

**Results.** On a flat surface, detection was complete out to 70° off-axis when the marker occupied 3.4% of frame width. On a cylinder, tolerance fell to 15° for a marker spanning 20% of the circumference (a serum bottle) and to head-on only at 40% (a lip balm). Detection held up to a highlight peak of 130 of 255 in every condition and failed in all of them by 210. The summariser held Korean names for 12 of the 26 allergens, none wrong; the dictionary raised this to 25.

**Conclusions.** An open non-aim route exists without a commercial licence. Package area and container curvature set its limits. The summary reports what the label states and does not assess safety.

**Keywords:** accessibility; blindness; non-aim scanning; fiducial markers; cosmetic ingredients; speech output

---

## 1. Introduction

The MSDS braille corpus released earlier in this series [1] assumes a page. Cosmetics packaging has none. A companion study transcribes the part of a label that braille can carry, the product name and type, and computes which package faces have room for it [2]. This report takes up the rest of the label.

This is the boundary case of the series: a domain where the earlier approach does not extend and the access route itself must change shape. The reader has to find the package, identify it without sight, and hear the contents.

### 1.1 Why QR is not the answer

A QR code requires framing: a known location, roughly square on, close enough, held still. All four are sighted preconditions. Finding the code is itself the task, and the code offers no help in finding itself.

This is why QR on packaging has never worked for blind shoppers, and it needs stating because QR keeps being proposed as an accessibility solution.

NaviLens exists because of this gap and has been deployed (MTA New York, museums, the Kellogg's Coco Pops trial in the UK). Intellectual property and licensing sit with its parent company Neosistec, and publishing codes requires a per-deployment licence. No public pricing exists.

## 2. Methods

### 2.1 Selecting an open alternative

Open scanners such as ZXing, ZBar and html5-qrcode read QR and barcodes but do not provide the non-aim property. They inherit QR's framing requirement, so nothing changes from the user's side.

The open technology that does have the property is the fiducial marker. ArUco [3], bundled with OpenCV, and AprilTag were designed for robot pose estimation, where the camera moves and the marker is wherever it happens to be, so detection at distance and angle is the design goal from the start.

### 2.2 Measuring detection

We measured rather than asserted. A marker from the `DICT_4X4_50` dictionary was rendered, warped in perspective about the vertical axis to simulate off-axis viewing, degraded with Gaussian blur (σ = 0.8) and sensor noise (σ = 6), and placed at the centre of a 1280×720 frame. Twelve noise seeds were used per condition.

### 2.3 Summarising the ingredient list

Read verbatim, an INCI list is a run of syllables with no structure. The summariser restructures it along three axes.

**Concentration order.** INCI is ordered by descending concentration, so position carries information that a flat reading discards. The summariser bands the list and reads the head separately.

**Labelled fragrance allergens.** EU Cosmetics Regulation 1223/2009 Annex III requires 26 fragrance allergens to be named on the label above a threshold [4]. The summariser reports those present, in English and Korean.

The wording matters. The output states that these are ingredients labelling rules require to be named, and that this does not mean they are dangerous. An allergen list read in a warning tone would be a safety claim we are not qualified to make.

The Korean spellings matter for a duller reason. A Korean-market bottle prints 리날룰, not *linalool*, so matching depends on having the right Hangul. A spelling wrong by one syllable does not raise an error: the allergen is read out as an ordinary ingredient and the user is told nothing is there. Since a silent miss is the failure mode that actually harms someone, we checked all 26 against the Korean Cosmetic Association dictionary [5] rather than trusting our own transliterations.

**Root decomposition.** Ingredient names are decomposed using the chemical root lexicon of [6]. The Latin and Greek stock that names industrial chemicals also names cosmetic ingredients, which is where the two studies connect. Where the label is in English, the English side of the same lexicon is used.

Output is plain text without markup and passes unchanged through the published braille encoder [1] for a refreshable display.

## 3. Results

Table 1 and Fig. 1 give the detection rate on a flat surface.

**Table 1.** ArUco detection rate. Twelve trials per condition, 1280×720 frame.

| Marker size | 0° | 15° | 30° | 45° | 60° | 70° |
|---:|---:|---:|---:|---:|---:|---:|
| 200 px (15.6%) | 100% | 100% | 100% | 100% | 100% | 100% |
| 120 px (9.4%) | 100% | 100% | 100% | 100% | 100% | 100% |
| 72 px (5.6%) | 100% | 100% | 100% | 100% | 100% | 100% |
| 44 px (3.4%) | 100% | 100% | 100% | 100% | 100% | 100% |
| 24 px (1.9%) | 100% | 100% | 100% | 100% | 100% | 0% |
| 16 px (1.2%) | 67% | 100% | 100% | 25% | 8% | 0% |

Head-on, detection held down to 12 px, under 1% of frame width. Angle tolerance was complete to 70° provided the marker occupied about 44 px, or 3.4% of frame width.

Translated to a package, a 2 cm marker stays above 44 px out to roughly arm's length on a typical phone camera, at any angle a shopper would plausibly hold. That is the non-aim property, from a free library.

### 3.1 Re-measuring on a curved surface

Cosmetics packaging is mostly cylindrical. A marker wrapped around a bottle is not a plane seen at an angle: the further from the centre line, the more the surface turns away, so the marker's own squares compress unevenly across its width. A homography cannot express that.

We projected the marker onto a cylinder and measured again (Table 2). The free parameter is the ratio of marker width to container circumference.

**Table 2.** Detection on a cylinder. Marker 120 px, twelve trials per condition.

| Marker width / circumference | 0° | 15° | 30° | 45° | 60° |
|---|---:|---:|---:|---:|---:|
| flat (label card) | 100% | 100% | 100% | 100% | 100% |
| 0.10 (wide jar, d = 70 mm) | 100% | 100% | 100% | 0% | 0% |
| 0.20 (serum bottle, d = 30 mm) | 100% | 100% | 0% | 0% | 0% |
| 0.30 | 100% | 100% | 0% | 0% | 0% |
| 0.40 (lip balm, d = 16 mm) | 100% | 0% | 0% | 0% | 0% |
| 0.50 | 100% | 0% | 0% | 0% | 0% |

Head-on detection is unaffected by curvature. What collapses is angle tolerance (Fig. 2).

This retracts much of the planar result. For a 20 mm marker: 30° on a wide jar, 15° on a serum bottle, head-on only on a lip balm.

### 3.2 Korean allergen names

Table 3 gives the result of checking the 26 allergens against the dictionary.

**Table 3.** The 26 EU-labelled fragrance allergens, checked against the Korean Cosmetic Association dictionary.

| | Count |
|---|---:|
| Our spelling matched the dictionary | 12 |
| Our spelling was wrong | 0 |
| We had no Korean name; the dictionary has one | 12 |
| No standardised Korean name exists | 2 |

Nothing we had written was wrong, which was the risk worth checking for. The real finding is reach: before this check the summariser could recognise 12 of the 26 allergens on a Korean label and would have passed silently over the other 14. It now recognises 25: the 24 with a dictionary name, and anisyl alcohol under our own spelling. Re-running the check on the adopted table (2 December 2026) found 22 names matched by search, none wrong, and the same four not found under their fragrance-chemical names: the two lichens, matched under their botanical names, and the two without a Korean entry.

Two have no Korean entry. Hydroxyisohexyl 3-cyclohexene carboxaldehyde has been banned in EU cosmetics since August 2021, so a Korean register has no reason to carry it. Anisyl alcohol has no standardised Korean name, which is a genuine gap: a Korean label that declares it does so in whatever spelling the manufacturer chooses, and no reader, automated or human, can rely on matching it.

Two others are listed only under their botanical INCI, so the Korean names are the lichens': *Evernia prunastri* is 참나무이끼추출물 and *Evernia furfuracea* is 나무이끼추출물. A summariser keyed to the fragrance-chemical name alone misses both.

### 3.3 Gloss

Cosmetics packaging is glossy, and the cylinder study left that untested. A glossy cylinder under a point light carries a bright vertical band where the surface bisects the light and the camera, and inside the band the sensor clips. We added a Blinn-Phong highlight to the cylinder model and swept its peak brightness against the width of its bright core, measured in marker cells (Table 4).

**Table 4.** Highest specular peak at which detection stayed at 12/12. Peak is in units of the 0-255 sensor range; core width is the highlight's half-power width in marker cells, of which a 4x4 marker has six across.

| Core width | wrap 0.10 | wrap 0.20 |
|---|---:|---:|
| under 1 cell | not run | 170 |
| 1.4-1.6 cells | 130 | 130 |
| 2.3-2.8 cells | 130 | 150 |
| 3.9-4.6 cells | 150 | 170 |
| 7.8 cells | 170 | not run |

Detection survived every condition up to a peak of 130, and no condition survived 210 (Fig. 3). Between those two the conditions part company, and the width of the highlight moves the boundary by less than this sweep can resolve.

The mechanism is not saturation of the marker as a whole. The lobe peaks at full strength whatever its width, so the brightest column always receives the same lift; what changes is how many cells go with it. A core narrower than one cell is averaged away by the detector's own cell sampling, which is why the narrowest lobe on the tighter container tolerates as much as the broadest one.

The practical reading concerns exposure. The tolerated peak is a fraction of the sensor range, so a camera that meters for the highlight keeps the marker readable and one that lets the highlight blow out loses it. That is a capture-side setting, independent of the shop's lighting, and it is cheaper to fix than either.

### 3.4 The shape of the failure

On a flat surface, detection fails with size before it fails with angle (Fig. 1). On a curved one, angle binds first. The two constraints act together, so there are two design variables: the area a package can give up, and the curvature that area sits on.

## 4. Discussion

What ArUco does not carry is payload. A marker ID is a small integer rather than a URL, so a resolver mapping ID to product is required. NaviLens bundles that service; with ArUco it has to be built.

That is a reasonable trade at prototype stage, and it keeps the ingredient data under the researcher's control rather than a vendor's.

The marker route and the braille on the pack serve different parts of the same label. The braille names the product; the marker leads to the full ingredient list. How much braille fits, in which codes, is measured in the companion study [2] and is not repeated here.

## 5. Scope boundary

The pipeline covers information access only. It does not assess ingredient safety, predict skin reactions, or rank products. The boundary is implemented in the output text rather than in a disclaimer: the summary closes by stating that it does not judge how ingredients act on skin.

This is a design constraint. A system built without dermatological training that sounds authoritative about cosmetic safety would be worse than no system, because it would be trusted.

## 6. Limitations

- The measurement uses synthetic scenes with no motion blur, no rolling-shutter skew and no occlusion by fingers. It should be read as an upper bound.
- Gloss is now modelled, but a Blinn-Phong lobe is not a photograph of a coated bottle: it has no coating texture, no coloured light, no inter-reflection between the container and its surroundings, and one light rather than a room full of them. Section 3.3 bounds the effect; it does not settle it.
- The specular sweep was run head-on only, so gloss and off-axis angle were never varied together. They plausibly interact, since both consume the same contrast budget.
- The ID-to-product resolver is not implemented.
- The allergen list is the EU's. Its Korean spellings are now the Korean register's, but Korean labelling *rules* still were not cross-checked: which allergens Korea requires to be declared, and above what threshold, is a separate question from what they are called.
- Anisyl alcohol is matched only under our own spelling, 아니스알코올. A Korean label that spells it differently will be missed, since no standardised spelling exists to match against.
- No blind user has tried this. Detection rates and summary structure are measured and reasoned, not validated with readers.

### Expert-review candidates

- The marker area real cosmetics packaging can give up, and whether it clears 44 px at usable distances.
- Whether a real coated container's highlight behaves like the modelled lobe. Section 3.3 predicts that exposure control matters more than the light's angular size, and that is the prediction a photograph would test first.
- Whether flagging an allergen is information access or interpretation. We drew that line on the access side and said so in the output, but without a dermatologist.

## 7. Conclusion

A non-aim recognition route exists without a commercial licence, but how forgiving it is depends on container shape: 70° on a flat label, 30° on a wide container, near head-on only on a narrow one. The constraints are package area and curvature. The ingredient summary conveys the label's content and what labelling rules single out, with interpretation placed explicitly out of scope.

## Declarations

**Funding.** No funding was received for this work.

**Competing interests.** The author declares no competing financial or non-financial interests.

**Ethics approval.** Not applicable. The study involved no human participants or animals.

**Consent to participate and for publication.** Not applicable.

**Data availability.** The marker measurement scripts, the cylinder and specular sweeps, their JSON outputs, the ingredient summariser, the allergen check and the printable marker sheet are available at https://github.com/yuyongkim/inconvenience-msds. No photographs exist to release; every detection figure is synthetic and the code that generates it is included. The Korean Cosmetic Association dictionary is cited, not redistributed.

**Code availability.** Same repository (MIT licence). The commands below regenerate every table and figure. The allergen check queries the dictionary live, so a re-run checks the current table; the result for the hand-made table behind Table 3 is the committed `docs/track-b-allergen-ko-check.json`.

```
python scripts/marker_feasibility.py
python scripts/marker_cylinder.py
python scripts/marker_specular.py
python scripts/allergen_ko_check.py
python -c "from pipeline.ingredient_summary import summarize; print(summarize('Water, Glycerin, Linalool'))"
python -c "from pipeline.ingredient_summary import summarize; print(summarize('정제수, 글리세린, 참나무이끼추출물, 리날룰, 헥실신남알'))"
```

**Author contributions.** Y.K. conceived the study, implemented the marker measurements and the ingredient summariser, performed the analysis, prepared the figures and tables, wrote the manuscript and approved the final version.

**Use of generative AI.** [AUTHOR TO CONFIRM: statement on AI-assisted coding and editing, matching the statement used in the companion submission.]

## References

[1] Kim, Y. (2026). KOSHA-Braille: infrastructure-grade accessibility for Korean chemical safety information. *Universal Access in the Information Society*, 25, 116. https://doi.org/10.1007/s10209-026-01381-0

[2] Kim, Y. Print-ready braille for regulated product labels in four languages: a rule-checked pipeline and benchmark for cosmetics, chemical products, food, medicines and packaging. Manuscript submitted for publication.

[3] Garrido-Jurado, S., Muñoz-Salinas, R., Madrid-Cuevas, F. J., & Marín-Jiménez, M. J. (2014). Automatic generation and detection of highly reliable fiducial markers under occlusion. *Pattern Recognition*, 47(6), 2280-2292. https://doi.org/10.1016/j.patcog.2014.01.005

[4] European Parliament and Council. Regulation (EC) No 1223/2009 on cosmetic products, Annex III.

[5] 대한화장품협회 [Korean Cosmetic Association]. *화장품 성분사전* [Cosmetic Ingredient Dictionary]. https://kcia.or.kr/cid

[6] Kim, Y. What Korean chemical names are made of: a mined transliteration lexicon and the registry conventions it cannot cross. Manuscript in preparation.

---

## Figures

**Fig. 1** ArUco detection rate on a flat surface, by marker size and off-axis angle. Failing cells cluster at the bottom (small markers) rather than at the right (wide angles). Twelve trials per condition, synthetic scenes. (`figures/Fig1_v2.png`)

**Fig. 2** Detection on a cylinder. The larger the share of the container's circumference a marker spans, the narrower the angle tolerance. Head-on detection is unaffected by curvature. (`figures/Fig2_v2.png`)

**Fig. 3** Detection against the peak brightness of a specular highlight, for four highlight widths on two curvatures. Every condition holds to a peak of 130 out of 255 and none survives 210; the shaded span is where they part company. Synthetic highlight, not photographs. (`figures/Fig3_v2.png`)
