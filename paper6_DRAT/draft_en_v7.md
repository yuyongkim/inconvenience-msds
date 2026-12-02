# Print-ready braille for regulated product labels in four languages: a rule-checked pipeline and benchmark for cosmetics, chemical products, food, medicines and packaging

Yuyong Kim

University of Wisconsin-Madison, Madison, WI 53706, USA

Corresponding author: Yuyong Kim, yuyongkim@gmail.com, ORCID 0009-0006-4842-666X

Article type: Research on products and devices

Word count: 6,477 (main text, Introduction to Conclusion, excluding tables)

## Abstract

**Purpose:** Korea has allowed braille on cosmetics labels since July 2025 and issued a cosmetics braille guideline in 2026; braille on selected medicines is mandatory. Manufacturers name braille checking as a barrier, and no published tool or benchmark covers regulated label vocabulary across braille codes. We compare policy in 13 jurisdictions, then build and evaluate such a tool.

**Materials and Methods:** An open pipeline composes a short on-pack field from a product record, encodes it in Korean (2017 rules), English (uncontracted UEB), Spanish and Japanese kana braille, fits it to a package face at the regulator's dot grid, checks it, and writes true-scale die files. We scored 284 national handbook examples and measured round trip, rule-checker findings, agreement with liblouis and fit on three package faces for 12,351 terms in five regulated domains.

**Results:** Braille mandates abroad cover medicines; cosmetics and food rules stop at encouragement or on-request duties. After five corrections, the Korean encoder reproduced 279 of 284 handbook examples (98.2%; liblouis ko-g2 83.8%). Round trip ranged from 61.7% to 100%. Of 266 Korean chemical-product failures, 137 put Hangul after a number and a hyphen; the rules leave this open when the syllable's first cell reads as a digit. On a 35 × 25 mm face, 3.6% of Korean cosmetic ingredient names fit.

**Conclusion:** Open components can produce print-ready multilingual label braille. Small faces hold a name and product type, so full ingredient and hazard lists need a second, non-braille tier. Transcriber review and user testing remain.

**Keywords:** braille; product labelling; packaging accessibility; Korean braille; automatic braille transcription; disability policy; cosmetics; comparative policy

## Implications for Rehabilitation

- Braille on small packages can carry a product name and type; ingredient and hazard lists need an audio or marker tier alongside the braille.
- A manufacturer can generate rule-checked, true-scale braille for Korean, English, Spanish and Japanese from one product record, and hand the flagged items to a certified braille transcriber.
- Regulators and advocates can audit label braille from proof sheets and check reports without reading braille.
- Between voluntary marking and a mandate, policy makers can use instruments already in force or drafted abroad, such as a minimum braille content with an exemption or an on-request duty, and back them with a public transcription tool.

## 1. Introduction

### 1.1 Regulation now reaches more product labels

Equal access to information is a state obligation under Article 9 of the Convention on the Rights of Persons with Disabilities [1], and Korea's Act on the Prohibition of Discrimination against Persons with Disabilities extends a duty of accommodation to information and communication (Article 21) [2]. The first paper in this series applied that reasoning to occupational chemical safety: it released Korean braille for the safety data sheets of 48,966 chemicals [3]. Product labels are the next place where the same reasoning applies, and regulators in Korea and Europe have started to act on them.

Since 2 July 2025 the Korean Cosmetics Act has allowed a manufacturer to add braille, or a code for voice and sign-language video, to all or part of the label particulars [4]. The provision is permissive. A bill filed in September 2024 proposed mandatory braille; the National Assembly discarded it on 13 March 2025 when the Health and Welfare Committee merged it into an alternative bill that kept the permissive wording [5]. On 20 October 2026 the Ministry of Food and Drug Safety (MFDS) issued its first cosmetics braille guideline [6]. The guideline has no binding force. It sets a dot height of 0.4–0.9 mm (at least 0.2 mm where the material cannot take more), a dot diameter of 1.5–1.6 mm, a dot spacing of 2.3–2.5 mm, a cell spacing from 5.5 mm up to 6.9, 7.3 or 7.6 mm depending on the material, a line spacing of at least 10.0 mm and a clearance of at least 4 mm from any edge. It puts the product name first, lets a manufacturer emboss part of the name on a small face, accepts Unified English Braille for text outside Korean, and recommends a check by a braille publishing facility or a certified braille transcriber before sale [6].

Medicines are further along. Since 21 July 2024 the Pharmaceutical Affairs Act has required braille, with a voice and sign-language code, on safety-stock medicines and on medicines the MFDS designates [7]. The MFDS labelling notice designates 28 entries, requires the product name in braille, allows parts of the name, such as the active-ingredient name and the strength unit, to be left out when space is short, and sets the same 4 mm edge clearance [8]. In the European Union, Article 56a of Directive 2001/83/EC requires the name of a medicinal product in braille on its packaging [9]. Commission guidance recommends the Marburg Medium cell size and uncontracted braille, with contractions allowed only on packs of up to 10 ml [10]. The CLP Regulation requires a tactile warning of danger, a raised triangle defined by EN ISO 11683, on consumer packaging of substances and mixtures in listed hazard classes; that warning is a shape and carries no braille text [11]. The European Accessibility Act covers a closed list of products and services and does not reach the packaging of cosmetics, food or household chemicals [12].

Spain is drafting a rule that reaches cosmetics, cleaning products and food. Its draft royal decree, notified to the Commission as TRIS 2026/0295/ES, would require stores of 1,000 m² or more to print a braille label on a customer's request. The label carries at least the product type and brand, an "a/i" mark when the product contains an allergen listed in EU food law and, for food, the durability date. Products that already carry this minimum in braille are exempt [13]. After a detailed opinion from Italy, the standstill period runs to 15 December 2026, and the draft has not been adopted [13].

### 1.2 International policy landscape

Table 1 compares braille labelling policy in 13 jurisdictions for four product classes, and Fig. 1 shows the comparison as a grid. We sort each rule into five instruments: a mandate on the manufacturer's pack; an on-request duty, under which a seller or pharmacy must supply an accessible format when a person asks; statutory encouragement; a voluntary standard or guidance; and no rule found. Every braille mandate in the table concerns medicines. The EU has required the product name in braille since 2005 [9], and the Council's first-reading position of 28 September 2026 on the new medicines directive extends the braille content to the strength and the pharmaceutical form (Article 74); the text has not yet appeared in the Official Journal [14]. The United Kingdom kept the name requirement after leaving the EU [15]. Brazil has required braille on dispensed medicines since 2009, now under RDC 768/2022 [16]. China's 2023 Barrier-Free Environment Construction Law directs regulators to require accessible labels, braille included, for medicines, and encourages the same formats for other goods, which takes in cosmetics and food (Article 37) [17]. India's regulator put a proposal for medicine braille, at first voluntary, out for comment in 2025 [18].

Outside medicines, the table holds no braille mandate; legislatures and regulators have turned to the middle instruments instead. Brazil's 2015 inclusion law obliges every supplier to provide product information in an accessible format on request (Article 69, paragraph 2) [19]. Japan made reasonable accommodation a legal duty for private businesses on 1 April 2024; the duty works case by case and does not prescribe packaging [20], while the voluntary JIS S 0021 series standardises tactile marks such as the notches on shampoo bottles [21]. In the United States the federal best practices for accessible prescription labels (2013) are non-binding [22], and the Government Accountability Office found accessible labels on under 1% of prescriptions at the pharmacies it reviewed, with the absence of a requirement among the barriers [23]. State laws and rules adopted from 2024 to 2026 in California, Colorado, Minnesota, Washington and Iowa now oblige pharmacies to provide braille or other accessible labels on request [24-28]. Spain's draft decree (Section 1.1) would add an on-request duty for large stores with an exemption for packs that already carry the minimum [13]. France told its parliament in 2021 that food labelling is an EU competence, so France cannot impose braille on food, although voluntary dual labelling is allowed [29]. The Commission's 2026 update of the disability strategy commits to promote accessible labelling in sectors such as food and cosmetics, with no legislative proposal attached [30]. Canada, Australia and New Zealand have no product braille rule; Canada's only packaging text is a voluntary procurement guide [31], an Australian medicine-labelling consultation in 2024 did not mention braille [32], and New Zealand put its general accessibility bill on hold [33].

**Table 1.** Braille labelling policy by jurisdiction and product class, as of 29 November 2026. Mandatory: the pack must carry braille (or a statutory tactile mark, as noted). On request: a legal duty to supply an accessible format when a person asks. Encouraged: a statute encourages it. Voluntary: permitted, guided or standardised without a duty. None found: no rule in the sources searched.

| Jurisdiction | Medicines | Cosmetics | Food | Household chemicals | Main legal basis (year) |
|---|---|---|---|---|---|
| Korea | Mandatory for designated products and safety-stock medicines (2024) | Voluntary, with guideline (2025, 2026) | Voluntary (2023) | No braille duty found | Pharmaceutical Affairs Act Art. 59-2; Cosmetics Act Art. 10(3); food labelling act Art. 4-2 |
| EU | Mandatory, product name (2005); name, strength and form in the Council position (2026, not in OJ) | None | None | Mandatory tactile warning, not braille | Dir. 2001/83/EC Art. 56a; new directive Art. 74; CLP Annex II 3.2 |
| Spain | EU rule | On request, draft (store-printed label; exemption if the pack carries the minimum) | On request, draft | On request, draft (detergents) | TRIS 2026/0295/ES, not adopted |
| United Kingdom | Mandatory, product name | None found | None found | None found | Human Medicines Regulations 2012 reg. 259 |
| France | EU rule | None | None (EU competence, 2021 answer) | EU CLP | Written question 40924 (2021) |
| United States | No manufacturer rule; pharmacy labels on request in five states (2024-2026); federal best practices (2013) | None found | None found | None found | FDASIA s. 904; state statutes and rules |
| Canada | None found | None found | None found | None found | Voluntary procurement guide (2025) |
| Australia, New Zealand | None found | None found | None found | None found | TGA consultation (2024); NZ bill on hold |
| Japan | No braille rule | Voluntary tactile standard | Voluntary tactile standard | Voluntary | Reasonable-accommodation duty on request (2024); JIS S 0021 |
| China | Statute directs regulators to require (2023) | Encouraged (2023) | Encouraged (2023) | Encouraged (2023) | Barrier-Free Environment Construction Law Art. 37 |
| Brazil | Mandatory, dispensed medicines (2009, 2023) | On request (2015) | On request (2015) | On request (2015) | RDC 71/2009, RDC 768/2022; Law 13.146/2015 Art. 69 §2 |
| India | Draft, initially voluntary (2025) | None found | None found | None found | CDSCO consultation |

### 1.3 Korea's legislative record as a case

Korea's 2024 cosmetics bill shows how the comparison entered law-making. Bill 2204219 proposed mandatory braille and code marking on cosmetics packs with a fine of up to one million won [5]. The committee's review report contained no section on foreign legislation. Its one statement about other countries reads, in our translation: "considering that about 65% of cosmetics produced and distributed in Korea are also exported, marking Korean braille on exported products may confuse foreign consumers, and overseas countries such as Europe and the United States have no rule requiring braille or voice and sign-language codes on cosmetics" [34]. The government's opinion in the same report said that no country mandates braille marking [34]. In the subcommittee the expert adviser repeated the export argument [35], and in February 2025, asked about foreign cases, a ministry official answered that no country had a mandate and that the ministry had not checked whether other countries had recommending provisions [36]. The committee then replaced the bill with a permissive alternative [5].

Table 1 shows that the first claim holds for cosmetics. It omits two things the record could have weighed: the middle instruments in force or published by then (Brazil's on-request duty since 2015, China's statutory encouragement since 2023, Spain's first draft published in August 2024), and the medicine mandates that had been in force abroad since 2005 and that the EU is now widening. The second claim assumes one braille layer on every shipment. Makers can vary braille by market, as they vary print: Commission guidance asks for the medicine name in braille in each language of a multilingual pack [10], and the Spanish draft asks for braille in at least Castilian [13]. The pipeline in this paper generates each market's code from one product record, so a maker can emboss Korean braille for Korea and English, Spanish or Japanese braille for export packs.

### 1.4 Uptake and legibility remain low

Voluntary marking has produced little braille. In a 2022 Korea Consumer Agency survey, 121 of 321 food products from 14 manufacturers (37.7%) carried braille. Twenty blind consumers aged 40 to 70 rated the 78 braille-marked products they examined, and 72 of them (92.3%) scored below "medium" legibility on a three-point scale; none of the surveyed products gave its date in braille [37, 38]. In March 2025 the MFDS counted 891 food products with braille or a voice or sign-language code, 0.6% of the 147,999 processed foods registered in its nutrition database in 2023 [39].

Readers want the information. In a Korean survey of 200 people with visual impairments, the mean need for braille on drug packets was 4.71 on a five-point scale [40]. In Saudi Arabia, 91% of 215 respondents with visual impairments agreed that braille labels would improve their therapy [41]. Consumers with visual impairments in India preferred braille combined with a scannable code over either one alone [42]. The combination suits a population in which braille literacy is partial: 41.6% of 1,000 Korean respondents with visual impairments used braille [43].

The regulator has heard the cost from industry. During a visit on 2 November 2026 to a small firm that adds braille to sheet masks, the MFDS commissioner named the purchase of packaging material and the checking of braille as the industry's difficulties [44]. A small manufacturer has to decide what text goes on the pack, transcribe it in the right code for each market, confirm that it fits the face at the required dot spacing, and get a transcriber to check it. Each step costs time, and the series of steps repeats for every product and language.

### 1.5 Infrastructure, measured by parity

We treat label braille as infrastructure in the same category as tactile paving, platform screen doors and captions. Infrastructure answers to parity of access. An argument from adoption volume, that few blind people buy a product or that few blind chemists exist, presupposes that the missing information did not keep them out. A product without accessible labelling deters the readers who would use the labelling, and the low use then justifies leaving it out. Article 9 of the Convention [1] and Article 21 of the Korean act [2] place the obligation on access itself, without a threshold of demand.

The audience for this work also includes people who do not read braille: legislative staff drafting a mandate, labour and consumer inspectors, lawyers, journalists and advocacy groups. They need to check what a label's braille says and whether it complies. Proof sheets that print the source text beside the dots, and check reports that state the fit and the round trip, give them that access.

### 1.6 Related work

User studies of packaging braille concentrate on medicines. They cover the need for braille [40, 41] and the dot heights that embossing achieves and readers can feel [45]. Outside medicines, the peer-reviewed evidence we found is the Indian narrative study above [42]; the Korean food survey [37] is an agency report.

Automatic braille translation has a mature open tool, liblouis, with forward and backward translation tables for many codes [46]. Korean braille translation became an active topic in 2026. Large language models produced unstable Korean braille, while a fine-tuned small model did well on a human-annotated corpus [47]. A system paper combined a language model with automated verification for text-to-braille translation [48]. BrailleBench found a persistent gap between print and braille ability in large language models, with contracted English braille the more fragile input [49]. BrailleLLM addressed mixed text, formulas within prose, in English and Chinese braille [50]. These studies evaluate general text. In our search we found no study that evaluates braille for chemical names, cosmetic ingredient (INCI) names, drug names, hazard statements or allergen names, and no system that generates print-ready braille for one product in several codes and checks it against package geometry.

Comparative policy research is thinner still. The one cross-country comparison we found, by Hahn and colleagues, sets the medicine braille guidelines of the EU, the United States, Germany, Ireland and Japan against Korea's, covering scope, dot dimensions and the method, content and position of the braille, and recommends pairing braille with audio information [51]. It covers medicines only. The other studies we found stay within one country or one theme: braille labelling and instructions on Chinese medicine packs [52], the print legibility of Canadian prescription labels [53], Japanese eye-drop manufacturers' support for visually impaired patients [54], interventions for safe medicine use by visually impaired patients [55] and the design of braille on packaging [56]. Within the sources we searched (English and Korean literature through KCI, PubMed Central, Crossref and the web; CNKI and CiNii were not searched), we found no study that compares braille policy for cosmetics, food or household chemicals across countries, none that evaluates the mandates and on-request duties adopted from 2017 to 2026, and none that links labelling policy to the technical problem of producing correct braille at scale.

Within this series, Paper 1 released a Korean braille corpus for safety data sheets, a page-based setting with one code [3]. The present paper supplies the physical braille channel of a two-tier label, in which the full ingredient or hazard list reaches the reader through a second, non-braille tier, such as a code read by a phone and spoken aloud; that tier is outside the scope of this paper. It adds print-ready braille in four codes, a fit computation for package faces, a corpus benchmark across five regulated domains, corrections to the Korean encoder, and a documented gap in the Korean rules.

### 1.7 Contributions

1. An open pipeline from a product record to true-scale die and proof files in Korean, English, Spanish and Japanese braille, with the face capacity computed from the dot grid and edge clearance.
2. A six-dot Japanese kana braille encoder and decoder, checked against the kana definitions in the liblouis Japanese table.
3. A benchmark of 12,351 terms across cosmetics, chemical products, medicines, food and packaging, measured for round trip, Korean rule-checker findings, agreement with liblouis and fit, and a 284-pair gold set drawn from the national Korean rules handbook.
4. Five corrections to the Korean encoder and one place where the Korean rules give no answer, documented with its frequency in chemical names.
5. A comparison of braille labelling policy in 13 jurisdictions across four product classes, with Korea's legislative record as a case, linked to what a transcription pipeline can supply.

## 2. Materials and methods

### 2.1 Architecture

The pipeline runs in five stages (Fig. 2). A product record (JSON) names its domain and gives the brand, the product type and other fields, per language where the field depends on language. The compose stage fills a per-domain, per-language template to produce the tier-1 text, the short field that goes on the pack in braille. For cosmetics the template is brand plus product type (product type plus brand in Spanish, the order of the Spanish draft); food adds the date and, in Spanish, the "a/i" allergen mark; chemical products add the GHS signal word; medicines use name plus strength; packaging uses the material word. A record can override the template with its own tier-1 text, because the MFDS guideline allows part of a name [6]. The tier-2 content, the full ingredient or hazard list, goes to the second, non-braille tier and is never embossed. The encode, layout, validate and export stages follow.

### 2.2 Braille codes

Korean uses the rule-based encoder of Paper 1 [3], which follows the 2017 revision of the Korean Braille Rules [57] as explained in the national handbook [58]. After an audit against the handbook in August 2026 the encoder writes the standard contracted form, and this work corrected it further (Section 3.2). Mixed script follows the rules: the roman indicator ⠴ opens a Latin span and ⠲ closes it, ⠼ marks numbers and ⠠ marks capitals. English uses liblouis 3.39.0 with the uncontracted Unified English Braille table (en-ueb-g1) [46], following the Commission's guidance for medicine packs [10]; the contracted table (en-ueb-g2) serves as a baseline to measure the space contractions would save. Spanish uses the liblouis es-g1 table.

Japanese needed a new encoder. Standard Japanese braille writes pronunciation in six-dot kana cells and spells a kanji word by its reading; separate kanji braille systems exist, and the liblouis ja-rokutenkanji table implements one of them. The encoder builds kana cells by the row rule of the Japanese code (a vowel cell plus a consonant component), adds the voiced, semi-voiced and contracted-sound prefixes, and writes the loanword combinations. A test parses the 112 hiragana definitions in liblouis's ja-rokutenkanji table and requires the encoder to reproduce each one. Kanji are read with pykakasi [59], and every kanji reading is flagged as unverified. The encoder applies no word division (wakachigaki) beyond spaces already present in the input.

### 2.3 Package geometry

A braille cell spans one dot pitch plus one dot diameter across and two dot pitches plus one diameter down. For a face of width W and height H, with edge margin m, cell pitch p_c, line pitch p_l, cell width w_c and cell height h_c, the face holds n = ⌊(W − 2m − w_c)/p_c⌋ + 1 cells per line and ⌊(H − 2m − h_c)/p_l⌋ + 1 lines. We used m = 4 mm, the clearance in both the cosmetics guideline and the medicine notice [6, 8], and an MFDS grid with values inside the guideline ranges: dot pitch 2.5 mm, cell pitch 6.0 mm, line pitch 10.0 mm and dot diameter 1.55 mm. The pitches equal those of Marburg Medium, the cell size the Commission recommends for medicine packs [10]. Three reference faces span a small carton front (35 × 25 mm), a medium carton front (60 × 45 mm) and a long side panel (110 × 30 mm). At the MFDS grid they hold 4 cells × 2 lines, 8 cells × 4 lines and 17 cells × 2 lines. A field fits a face when its laid-out lines do not exceed the line count and no word overflows a line.

### 2.4 Line layout and safe word splitting

The layout wraps at blank cells. A word longer than a line is split only at a safe point, a print index k at which encoding the two halves separately gives exactly the cells of encoding the whole word. The test excludes splits inside a syllable, between a contraction and the vowel it depends on, and inside a number or a Latin span, without the layout code knowing those rules. Where a morphological root boundary from the chemical-name root segmenter in the project repository (pipeline/morphology.py) is also safe and costs at most two print characters of line length, the layout prefers it. Every split is reported as a flag. Where encoding depends on context across a space, as with a Latin span or a number that continues, the layout wraps the whole stream at blanks and does not split words.

### 2.5 Outputs

For each record and code the export stage writes a die SVG (dots only, in one spot colour, in millimetre units, for a die maker or a UV printer), a proof SVG (the same dots over empty dot positions, with the print text and the measurements), an A4 PDF at 100% scale, a BRF file and Unicode braille text, and a report with the fit verdict, the round trip and every flag. The command-line tool exits with an error when any field fails the round trip or the fit, so a failing label stops a batch. Fig. 3 shows the four tier-1 fields of one record at true scale on the small face.

### 2.6 Vocabulary corpus

The benchmark measures the terms that regulated labels carry (Table 2). Cosmetics: 1,380 Korean standard ingredient names, 1,291 of them with INCI names, from a local sample of the Korean Cosmetic Association (KCIA) ingredient dictionary [60]. EU labels list INCI names in every language, so the Spanish braille of an ingredient is its INCI string in Spanish braille. Chemical products: GHS hazard and precautionary statements in English and Spanish from the CLP annexes [11], in Korean from the Ministry of Employment and Labor notice on classification and labelling [61] and in Japanese from the provisional Japanese translation of GHS Revision 9 [62]; 2,000 Korean substance names with English names, a fixed hash-ordered sample of the register behind Paper 1 [3]; and 41 Korean household chemical product categories [63]. Medicines: 1,650 Korean and English active-ingredient names from the MFDS product approval service [64]. Food: the allergen names each jurisdiction prescribes, in its own language: 23 Korean (19 in force and four added from 2028) [65], 14 English and 14 Spanish from EU Regulation 1169/2011 [66] and 29 Japanese [67]. We did not pair allergens across jurisdictions, because the lists differ. Packaging: the eight words printed inside Korean recycling marks [68] and six resin identification abbreviations (PET, HDPE, PVC, LDPE, PP, PS) from Commission Decision 97/129/EC [69], which a pack prints unchanged in every language.

**Table 2.** Vocabulary corpus by domain and code. n counts terms; a term appears once per code.

| Domain | Term kinds | KO | EN | ES | JA | Sources | Release |
|---|---|---:|---:|---:|---:|---|---|
| Cosmetics | ingredient names | 1,380 | 1,291 | 1,291 | - | KCIA dictionary sample (EN, ES = INCI) | statistics only (licence) |
| Chemical products | GHS statements, substance names, product categories | 2,259 | 2,244 | 244 | 230 | CLP annexes; MOEL notice; METI provisional translation; KOSHA register; MCEE notice | per-term file |
| Medicines | active-ingredient names | 1,650 | 1,650 | - | - | MFDS approval service | per-term file |
| Food | allergen names | 23 | 14 | 14 | 29 | Korean enforcement rule; EU 1169/2011; Japanese labelling standard | per-term file |
| Packaging | recycling-mark words, resin abbreviations | 14 | 6 | 6 | 6 | MCEE notice 2026-189; Decision 97/129/EC | per-term file |

KCIA terms of use prohibit commercial use and third-party use without the association's consent [60]. We therefore measured the cosmetics entries and publish only aggregate statistics; the per-term results file omits them.

### 2.7 Evaluation design

Gold accuracy (Korean). The national handbook PDF [58] sets its braille in a font whose text layer is braille ASCII. We extracted print and braille spans that share a text row, which gave 388 pairs; 364 remained after removing archaic letters, and 284 after removing rule prose mistaken for examples and pairs whose braille is shorter than their Hangul count. We scored exact matches for our encoder and for liblouis 3.39.0 ko-g1 and ko-g2. The same set helped us find the corrections in Section 3.2, so the post-correction score is optimistic.

Round trip. Each term was encoded and decoded with the same code, and the two print strings were compared after Unicode normalisation, whitespace normalisation and removal of the braille-only space that rule 38 inserts between a number and certain syllables. English and Spanish use liblouis back-translation. For Japanese the comparison uses the encoder's kana reading, so the round trip tests the cell mapping and leaves the kanji reading unchecked. Validation also fails any term whose braille contains a character outside the Unicode braille block (U+2800–U+28FF), because an encoder can copy a character it has no cell for into its output and its decoder can copy it back, which a round trip alone would accept; such a term counts as a round-trip failure and as a rule-checker finding.

Rule checker (Korean). The checker released with Paper 1 [3] counts findings for five rules: the structure of numbers opened by ⠼, pairing of the two-cell brackets of the 2017 revision, the capital sign, spacing around dashes and runs of blank cells.

Cross-implementation agreement (Korean). We compared our encoder with liblouis ko-g2 on every Korean term and grouped terms by script class: Hangul only, Hangul with digits, Hangul with Latin letters, and all three.

Fit. Each term was laid out on the three reference faces at the MFDS grid (Section 2.3).

Failure buckets. Each round-trip failure was assigned to the first matching pattern in a fixed list, built by reading failures: a character outside the braille block (all codes, checked first); then number-hyphen-Hangul, Latin-hyphen-Hangul, Latin letter before a period, Hangul next to a Latin letter and a period inside a Hangul word (Korean); ellipsis or brackets, and capitals lost in back-translation (English and Spanish); punctuation without a kana-code cell (Japanese). Unmatched failures count as "other".

Contraction saving. For every English term we summed cells in uncontracted and contracted UEB.

All measurements come from one script run (scripts/label_pilot_eval.py), written to results/label/pilot_v3.json. Regression tests cover the handbook examples, the kana definitions and the layout.

### 2.8 Policy comparison

We built Table 1 from statutes, regulations, official guidance and parliamentary records read on the web up to 29 November 2026, and from the bill documents and minutes of the Korean National Assembly. The search covered about 20 jurisdictions in Europe, the Americas, Oceania and Asia; Table 1 lists the 13 whose rules, or documented absence of rules, bear on the comparison. For each product class we recorded the strongest instrument in force or formally drafted. Where only a secondary report was available, as for India's proposal, the reference says so. Quotations from the Assembly are limited to the review report, which we read in the original; statements in the subcommittee minutes are paraphrased.

### 2.9 Ethics

The study involved no human participants and no personal data. All inputs are published legal texts, public registers or a licensed dictionary sample handled as described above.

## 3. Results

### 3.1 Handbook gold set

Our encoder reproduced 279 of the 284 handbook examples (98.2%), liblouis ko-g2 238 (83.8%) and liblouis ko-g1 67 (23.6%) (Table 3). Before the corrections in Section 3.2 our encoder scored 263 (92.6%). Of the five remaining mismatches, four are extraction noise: two lines of rule prose, a symbol entry and a verse reference whose colon the extractor read as a comma. The fifth, "3년", where the handbook shows ⠼⠉⠤⠉⠡ and the encoder writes ⠼⠉⠀⠉⠡, needs a check against the printed page. The ko-g2 errors cluster in rule 48 (middle dot, 13 examples), rule 10 (7) and rule 18 (word abbreviations, 4). The ko-g1 table writes uncontracted braille by design, and the handbook examples use the standard contracted form, so its low score reflects the mismatch of forms more than errors.

**Table 3.** Exact matches on the 284 print/braille example pairs of the 2017 Korean rules handbook, with the rule clauses of the mismatches.

| System | Exact matches | Rate (%) | Clauses with errors (count) |
|---|---:|---:|---|
| This encoder (after corrections) | 279/284 | 98.2 | 43 (2), 38 (1), 49 (1), 3 (1) |
| liblouis 3.39.0 ko-g2 | 238/284 | 83.8 | 48 (13), 10 (7), 18 (4), 43 (4), 11 (3), 46 (3), 9 more |
| liblouis 3.39.0 ko-g1 | 67/284 | 23.6 | 15 (56), 12 (39), 38 (23), 6 (19), 48 (13), 14 (10), 16 more |

### 3.2 Encoder corrections

Checking cosmetic ingredient names and chemical names against the handbook exposed five departures from the rules, which we corrected in the encoder, the decoder and the rule checker (Table 4).

**Table 4.** Corrections to the Korean encoder made during this work.

| Rule | Provision | Before | After |
|---|---|---|---|
| 48 | Middle dot is ⠐⠆; between digits the numeral sign is not repeated | "·" passed through as print | "6·25 전쟁" as ⠼⠋⠐⠆⠃⠑…, matching the handbook |
| 51 | Slash is ⠸⠌, written without spaces | "/" passed through; final ㅍ (⠲) then decoded as a period, so "잎/" returned as "이./" | "꽃/잎/줄기추출물" round-trips |
| 10 | Before "예", the abbreviation that drops ㅏ is kept and a hyphen separates | "다예" as ⠊⠣⠤⠌ | ⠊⠤⠌ |
| 47 (proviso) | A thousands comma inside a number is ⠂ | the comma in "14,314" as ⠐ | ⠂, for a comma before a group of three digits |
| 37 | Only a colon, hyphen, thousands separator, middle dot or period continues a number without a new numeral sign | after the listing comma in "1,7-", 7 lost its numeral sign and ⠐⠛ read as "룬" | the numeral sign is repeated after a listing comma |

### 3.3 Fit to package faces

The small face holds 4 cells on each of 2 lines, the medium face 8 cells on 4 lines and the long side 17 cells on 2 lines. Fig. 4 compares the braille length of each term with these capacities. The median term needs 15 cells for Korean drug names, 20 for Korean ingredient names, 31 for INCI names in English or Spanish braille and 57 for Korean chemical-product terms; the small face holds 8 cells and the two larger faces 32 and 34. Ingredient, substance and drug names rarely fit the small face (Table 5, Fig. 5). On the 35 × 25 mm face, 3.6% of Korean cosmetic ingredient names fit, 1.1% of INCI names in English or Spanish braille, 8.3% of Korean and 0.7% of English drug names, and 1.2% of Korean chemical-product terms. The medium face and the long side take most Korean drug names (93.1% and 96.5%) and most Korean ingredient names (73.4% and 80.9%), but under half of the INCI names in English or Spanish braille (46.2% to 49.1%). Korean chemical-product terms, with a median of 57 cells, fit the long side in 26.1% of cases. Allergen names are short: 73.9% of Korean and 86.2% of Japanese allergen names fit the small face. Packaging terms are short too, yet 28.6% of the 14 Korean packaging terms fit the small face, against 33.3% of the six resin abbreviations in English or Spanish braille: inside Korean braille a resin abbreviation takes the roman indicator, a capital sign before each letter and the terminator, so PET needs eight cells.

**Table 5.** Share of terms that fit each reference face at the MFDS grid (dot pitch 2.5 mm, cell pitch 6.0 mm, line pitch 10.0 mm, 4 mm edge margin). Capacities: 35 × 25 mm, 4 cells × 2 lines; 60 × 45 mm, 8 × 4; 110 × 30 mm, 17 × 2.

| Domain | Code | n | Median cells | 35 x 25 mm (%) | 60 x 45 mm (%) | 110 x 30 mm (%) |
|---|---|---:|---:|---:|---:|---:|
| Cosmetics | KO | 1,380 | 20 | 3.6 | 73.4 | 80.9 |
| Cosmetics | EN | 1,291 | 31 | 1.1 | 46.2 | 49.0 |
| Cosmetics | ES | 1,291 | 31 | 1.1 | 46.6 | 49.1 |
| Chemical products | KO | 2,259 | 57 | 1.2 | 20.4 | 26.1 |
| Chemical products | EN | 2,244 | 26 | 1.9 | 60.7 | 64.1 |
| Chemical products | ES | 244 | 57 | 0.0 | 9.4 | 13.1 |
| Chemical products | JA | 230 | 28 | 1.3 | 54.8 | 62.2 |
| Medicines | KO | 1,650 | 15 | 8.3 | 93.1 | 96.5 |
| Medicines | EN | 1,650 | 24 | 0.7 | 68.4 | 69.5 |
| Food | KO | 23 | 5 | 73.9 | 78.3 | 95.7 |
| Food | EN | 14 | 8 | 57.1 | 92.9 | 100.0 |
| Food | ES | 14 | 10 | 42.9 | 100.0 | 100.0 |
| Food | JA | 29 | 4 | 86.2 | 100.0 | 100.0 |
| Packaging | KO | 14 | 7.5 | 28.6 | 85.7 | 100.0 |
| Packaging | EN | 6 | 5 | 33.3 | 100.0 | 100.0 |
| Packaging | ES | 6 | 5 | 33.3 | 100.0 | 100.0 |
| Packaging | JA | 6 | 6 | 0.0 | 100.0 | 100.0 |

A label field fares better than an ingredient name. In Fig. 3 the Korean tier-1 field of the example record, brand plus product type ("소라 토너"), fits the small face in two lines of four cells. The English field ("Sora Toner") needs four lines and the Spanish field ("Tónico Sora") four lines where two are available, and in the Japanese field the kanji word for toner (化粧水) needs six cells on a line that holds four.

### 3.4 Round trip and rule checks

Round trip reached 100% for 11 of the 17 domain and code pairs and fell to 61.7% at the lowest (Table 6). English and Spanish cosmetics, English medicines and every food and packaging code reached 100%. Korean reached 99.3% for cosmetics, 97.2% for medicines and 88.2% for chemical products. Korean terms that mix scripts did worse: 86.1% of 1,736 mixed-script chemical-product terms and 63.9% of 97 mixed-script drug names. The check for characters outside the braille block failed 98 Korean chemical-product terms and 23 Korean drug names, and no term in any other domain or code. Counting those characters, the Korean rule checker reported findings for 330 chemical-product terms and 25 drug names, and none in the other domains.

**Table 6.** Round trip by domain and code, with mixed-script terms, Korean rule-checker findings (including characters outside the braille block), terms whose braille contains a character outside the braille block, and flagged terms.

| Domain | Code | n | Round trip (%) | Mixed-script n | Mixed-script round trip (%) | Terms with KO rule-checker findings | Terms with characters outside the braille block | Terms flagged |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Cosmetics | KO | 1,380 | 99.3 | 364 | 98.6 | 0 | 0 | 0 |
| Cosmetics | EN | 1,291 | 100.0 | 340 | 100.0 | n/a | 0 | 0 |
| Cosmetics | ES | 1,291 | 100.0 | 340 | 100.0 | n/a | 0 | 0 |
| Chemical products | KO | 2,259 | 88.2 | 1,736 | 86.1 | 330 | 98 | 0 |
| Chemical products | EN | 2,244 | 99.1 | 903 | 99.0 | n/a | 0 | 0 |
| Chemical products | ES | 244 | 80.7 | 2 | 100.0 | n/a | 0 | 0 |
| Chemical products | JA | 230 | 61.7 | 4 | 50.0 | n/a | 0 | 230 |
| Medicines | KO | 1,650 | 97.2 | 97 | 63.9 | 25 | 23 | 0 |
| Medicines | EN | 1,650 | 100.0 | 70 | 100.0 | n/a | 0 | 0 |
| Food | KO | 23 | 100.0 | 1 | 100.0 | 0 | 0 | 0 |
| Food | EN | 14 | 100.0 | 0 | n/a | n/a | 0 | 0 |
| Food | ES | 14 | 100.0 | 0 | n/a | n/a | 0 | 0 |
| Food | JA | 29 | 100.0 | 0 | n/a | n/a | 0 | 8 |
| Packaging | KO | 14 | 100.0 | 0 | n/a | 0 | 0 | 0 |
| Packaging | EN | 6 | 100.0 | 0 | n/a | n/a | 0 | 0 |
| Packaging | ES | 6 | 100.0 | 0 | n/a | n/a | 0 | 0 |
| Packaging | JA | 6 | 100.0 | 0 | n/a | n/a | 0 | 0 |

The failures fall into a few causes (Fig. 6). Characters outside the braille block account for 98 of the 266 Korean chemical-product failures and 23 of the 46 Korean medicine failures; the characters are signs the Korean encoder has no cell for, most often the ellipsis of hazard-statement templates, "&", "#", "+", "%" and Greek letters. All 47 Spanish failures and five of the 20 English failures come from the ellipses and brackets in CLP statement templates, which liblouis back-translation does not restore; seven more English failures lost capitals in back-translation. All 88 Japanese failures come from punctuation that has no cell in our kana encoder; on the 142 Japanese chemical-product terms without such punctuation the round trip reached 100%. Every Japanese chemical-product term carries at least one flag, for an unverified kanji reading or an unsupported character. Among the other Korean medicine failures, 17 place Hangul directly next to a Latin letter.

### 3.5 A gap in the rules

Of the 266 Korean chemical-product failures, 137 share one pattern: a number, a hyphen, then a Hangul syllable (terms that also contain a character outside the braille block are counted in that bucket instead). In 124 of the 137, counted in the per-term results file, a syllable after the hyphen begins with a cell that has the shape of a digit. In Korean braille the initial consonants ㅋ (⠋), ㅌ (⠓), ㅍ (⠙) and ㅎ (⠚) share their cells with the digits 6, 8, 4 and 0. Rule 37 lets a hyphen continue a number without a new numeral sign, so in "3-클로로" or "2-트리" a reader, and our decoder, can take the syllable's first cell as another digit. The handbook (p. 64) settles this case only for syllables written with the abbreviations that drop ㅏ, as in "11-나", by writing the ㅏ out. Chemical names produce the same confusion with other syllables, such as 클, 트, 프 and 헥, and the rules give no instruction for them. We report these terms with a flag and list the question for certified transcribers.

### 3.6 Agreement with liblouis

On Hangul-only terms our encoder agreed with liblouis ko-g2 for 98.4% of cosmetics and 96.4% of medicine terms, and for 62.5% of chemical-product terms (Table 7). Agreement fell to 0% for every term containing Latin letters, including the six resin abbreviations, which contain nothing else. The disagreements we inspected have identifiable causes. liblouis ko-g2 writes round brackets as ⠤…⠤, the one-cell form that the 2017 revision replaced with ⠦⠄…⠠⠴ (rule 54) [58]. It does not repeat the numeral sign after a listing comma, writing "3,3-" as ⠼⠉⠐⠉ where our rule 37 correction gives ⠼⠉⠐⠼⠉. It writes Latin spans with English capital signs (⠠⠠) or ⠰ and without the Korean roman indicator ⠴ and terminator ⠲ (rule 30). Our encoder, in turn, writes ⠠ before each capital letter of an all-capital span, where UEB uses one capitalised-word indicator; the gold set holds too few Latin examples to settle which form a Korean transcriber expects. Agreement measures the distance between two implementations; which one is right has to be settled against the handbook or by a transcriber.

**Table 7.** Agreement between this encoder and liblouis 3.39.0 ko-g2 on Korean terms, by domain and script class: % identical (identical/n).

| Domain | Hangul only | Hangul + digits | Hangul + Latin | Hangul + Latin + digits | Latin only |
|---|---:|---:|---:|---:|---:|
| Cosmetics | 98.4 (1000/1016) | 86.6 (284/328) | 0.0 (0/8) | 0.0 (0/28) | - |
| Chemical products | 62.5 (327/523) | 7.2 (27/376) | 0.0 (0/636) | 0.0 (0/724) | - |
| Medicines | 96.4 (1497/1553) | 47.8 (22/46) | 0.0 (0/40) | 0.0 (0/11) | - |
| Food | 81.8 (18/22) | 0.0 (0/1) | - | - | - |
| Packaging | 100.0 (8/8) | - | - | - | 0.0 (0/6) |

### 3.7 English contractions

Contracted UEB would save 7.0% of cells for INCI names, 8.4% for chemical-product terms and 6.7% for drug names, 14.9% on the 148 cells of the 14 English allergen names, and nothing on the 30 cells of the six resin abbreviations. The median INCI name needs 31 cells in uncontracted braille, against eight cells on the medium face's line, so a saving of this size does not change which terms fit.

## 4. Discussion

### 4.1 Fit results and the two-tier label

We use the fit results to set the content of the first tier. A 35 × 25 mm face holds eight cells. The Korean name and type of the example record fit there; a single ingredient name fits in 3.6% of cases, and an ingredient list does not fit at all. In English and Spanish braille even brand plus type overran the small face in our example, so for Latin-script codes a small carton needs the long side, a larger face or a shorter name. The MFDS guideline's allowance for part of a name [6], the medicine notice's allowance for leaving out parts of the name [8] and the Spanish draft's minimum of product type plus brand [13] all describe content that fits. Everything else belongs to the second tier: the full ingredient or hazard list delivered by a marker the user does not need to aim at and by speech. The second tier also serves the majority of readers with visual impairments who do not use braille [43], which fits the preference for braille combined with a code [42].

### 4.2 What a small manufacturer gets

From one product record, a manufacturer gets die and proof files at true scale for four codes, a fit verdict for its own face size, a round-trip and rule-check report, and a list of flagged items: split words, unverified kanji readings, terms in the number-hyphen-Hangul gap, and a failure for any character without a cell. The guideline recommends a check by a certified transcriber [6], and the tool keeps that step. It reduces the step to reviewing a report and the flagged items instead of transcribing from scratch, which addresses the checking burden that the regulator heard from industry [44].

### 4.3 Policy implications

Table 1 shows five instruments a legislator can choose between voluntary marking and a full mandate, and the pipeline bears on each. (1) A minimum braille content with an exemption for packs that already carry it, as in the Spanish draft [13], needs a defined short field; the fit results show which fields fit which face, and the templates encode the minimum per domain. (2) An on-request duty, as in Brazil and the US states [19, 24], needs a seller or pharmacy to produce a braille label quickly for one item; the pipeline produces a checked label from a record in one step. (3) A mandate staged by product class, as in Korea's medicine rule [7] and the EU's widening of the medicine content [14], needs consistent output across many products; the benchmark measures that consistency and reports where it fails. (4) A monitoring and reporting duty needs measurable indicators; the share of products with braille [37, 39] can be joined by the round-trip and rule-check results that the pipeline reports for each label. (5) A public transcription and checking tool would let a small firm pay for the certified transcriber's review and the die and little else, which answers the checking burden the regulator heard from industry [44]. Korea's Cosmetics Act already allows administrative and financial support [4], and Korea, unlike EU member states [29], faces no single-market constraint on choosing among these instruments. The pipeline does not settle which instrument to choose. It bears on one argument made against all of them, that correct multilingual braille is too costly to produce: open components can generate and check it, while certified review and dies still cost money.

### 4.4 Parity of access

Under the framing in Section 1.5, the measure of this work is whether a reader with a visual impairment can learn what a sighted shopper learns from the front of the pack, for the products and languages that reach the market. Sales of braille-labelled products do not measure that, and a low count of blind buyers is partly an effect of absent labels. The obligations in Article 9 of the Convention [1] and Article 21 of the Korean act [2] attach to access. A public, checkable pipeline also gives the secondary audience, the inspectors, legislative staff and advocates of Section 1.5, a way to verify what a label says in braille.

### 4.5 Extensibility

The design treats codes and domains as data. A new code is one entry in the language registry plus, if its engine is new, one module; liblouis already supplies tables for Chinese national common braille (zhcn-cbs), Vietnamese and French [46]. Chinese would need attention to tone marking, characters with several readings and the separate codes of Hong Kong and Taiwan. A new domain is one loader module and one registry line. The same template serves other regulated texts that reach consumers or workers: medicine leaflets, chemical registration and evaluation notices, food labels beyond allergens, and statutory notices. The evaluation layer (handbook gold set, round trip, rule checker, cross-implementation agreement, fit) transfers with the pipeline.

### 4.6 Limitations

No braille reader has tested the outputs, and no certified transcriber has reviewed them. The gold set helped us find the corrections, so 98.2% is optimistic, and the handbook examples contain few chemical names or Latin spans. The Japanese encoder lacks cells for some punctuation, does not divide words beyond input spaces, and takes kanji readings from pykakasi without verification. The cosmetics rows rest on a KCIA sample that the licence keeps us from releasing; the open MFDS ingredient service could replace it. Part of the English and Spanish round-trip failures are artefacts of liblouis back-translation and need not indicate wrong braille. The Korean encoder has no cell for some signs that label text uses, such as "…", "&", "#", "+", "%" and Greek letters. The validation now catches them: it failed 98 Korean chemical-product terms and 23 drug names whose braille contained such a character. Those terms need encoder rules or a transcriber's decision on how to render each sign before they can go on a pack. The capitalisation of Latin spans inside Korean braille differs between the two Korean implementations and remains unresolved. We did not emboss or print samples and did not measure dot height, which the guideline sets at 0.4–0.9 mm and which ISO 17351 addresses for medicine packaging [70]. The food and packaging sets are small. The three faces are reference sizes, and the grid is one choice inside the guideline ranges; a narrower cell pitch would add cells. The benchmark measures single terms, whereas a label combines several fields in one record.

### 4.7 Future work

Three steps follow: a review by certified braille transcribers of the flagged items and a random sample of outputs, with a ruling on the number-hyphen-Hangul gap; a pilot with small manufacturers that embosses or UV-prints samples and measures dot height against the guideline; and a study with braille readers in Korean and Japanese of the tier-1 fields and the two-tier label.

## 5. Conclusion

Open components can turn a product record into print-ready braille in Korean, English, Spanish and Japanese, sized to the face and checked against the rules and against itself. On the national handbook examples the Korean encoder matched 279 of 284 after five corrections, and across 12,351 regulated terms the benchmark located the failures, among them one case the Korean rules do not decide. The fit results limit tier-1 braille on small packs to a name and a product type and leave the full lists to a second tier. The next measurements require review by certified transcribers and testing with braille readers.

## Disclosure statement

The author reports there are no competing interests to declare.

## Funding

No funding was obtained for this study.

## Declaration of generative AI use

Claude (Anthropic) was used to assist in code development and data processing scripts under the author's direction. The author verified all outputs.

## Data availability statement

The pipeline (pipeline/label), the evaluation script (scripts/label_pilot_eval.py), the summary results (results/label/pilot_v3.json) and the per-term results for publishable terms (results/label/pilot_terms_v3.jsonl) are in the project repository at https://github.com/yuyongkim/inconvenience-msds (commit 1af6a9d, 2 December 2026). KCIA cosmetic ingredient entries are withheld under the dictionary's terms of use; only aggregate statistics are released. The KOSHA-derived data are available as described in Paper 1 [3, 71].

## Biographical note

Yuyong Kim received the B.S. in Chemical Engineering and is currently pursuing the M.S. in Data Science and Information Analytics at the University of Wisconsin-Madison. He has twelve years of industry experience in petrochemical and EPC engineering. His current work spans domain-specific large-language-model and retrieval systems for chemical engineering and chemical safety regulation, accessibility infrastructure for technical regulatory information, and quantitative analysis of Korean equity markets. He is the developer of ChemEng AI (a seven-source hybrid retrieval system for chemical engineering documentation), EPC-KOSHA (a regulatory verification platform for plant engineering against KOSHA standards), and KOSHA-Braille (Korean braille for chemical safety data sheets, which the present work extends to product labels).

## References

[1] United Nations General Assembly. Convention on the Rights of Persons with Disabilities, Article 9 (Accessibility). Resolution A/RES/61/106; adopted 13 December 2006, entered into force 3 May 2008.

[2] Republic of Korea. Act on the Prohibition of Discrimination against Persons with Disabilities and Remedy against Infringement of their Rights, Act No. 8341 (2007), Article 21. Available from: https://www.law.go.kr

[3] Kim Y. KOSHA-Braille: infrastructure-grade accessibility for Korean chemical safety information. Univ Access Inf Soc. 2026;25:116. doi:10.1007/s10209-026-01381-0

[4] Republic of Korea. Cosmetics Act, Article 10(3), as amended by Act No. 20901 (promulgated 1 April 2025; Article 10(3)-(5) in force 2 July 2025). Available from: https://www.law.go.kr/LSW/lsRvsDocInfoR.do?lsiSeq=270323

[5] National Assembly of the Republic of Korea. Partial amendment to the Cosmetics Act, bill no. 2204219 (proposed 24 September 2024; discarded 13 March 2025 upon adoption of the Health and Welfare Committee alternative, bill no. 2208876). Bill Information System. Available from: https://likms.assembly.go.kr/bill/bi/billDetailPage.do?billId=PRC_V2Q4R0P9O0O6M1N3U1V7U4U3S2T6S8

[6] Ministry of Food and Drug Safety. 화장품의 점자 표시 등에 대한 가이드라인 [Guideline on braille labelling of cosmetics], guidance no. 안내서-1533-01. Cheongju: MFDS; 20 October 2026. Available from: https://www.mfds.go.kr/brd/m_1060/view.do?seq=15968

[7] Republic of Korea. Pharmaceutical Affairs Act, Article 59-2 (inserted by Act No. 18307, 20 July 2021; in force 21 July 2024). Available from: https://www.law.go.kr

[8] Ministry of Food and Drug Safety. 의약품 표시 등에 관한 규정 [Regulation on the labelling of medicinal products], MFDS Notice No. 2024-40, 22 July 2024, Article 6-3 and Annex 2-3. Available from: https://www.mfds.go.kr/brd/m_207/view.do?seq=14992

[9] European Parliament and Council. Directive 2001/83/EC on the Community code relating to medicinal products for human use, Article 56a (inserted by Directive 2004/27/EC). Consolidated text 02001L0083-20250101. Available from: http://publications.europa.eu/resource/celex/02001L0083-20250101

[10] European Commission, Enterprise and Industry Directorate-General. Guideline on the readability of the labelling and package leaflet of medicinal products for human use, Revision 1. Brussels: European Commission; 12 January 2009.

[11] European Parliament and Council. Regulation (EC) No 1272/2008 on classification, labelling and packaging of substances and mixtures, Annex II section 3.2 and Annexes III-IV. Consolidated text 02008R1272-20260701. Available from: http://publications.europa.eu/resource/celex/02008R1272-20260701

[12] European Parliament and Council. Directive (EU) 2019/882 on the accessibility requirements for products and services, Articles 2-3. Official Journal of the European Union. 2019;L 151.

[13] European Commission. Technical Regulation Information System, notification 2026/0295/ES: Spanish draft royal decree on accessible labelling of consumer products (notified 12 June 2026; standstill extended to 15 December 2026). Available from: https://technical-regulation-information-system.ec.europa.eu/en/notification/28026

[14] Council of the European Union. Position of the Council at first reading on the directive on the Union code relating to medicinal products for human use, document ST 7106/2/26 REV 2, Article 74 and Annex IV; adopted 28 September 2026. Available from: https://data.consilium.europa.eu/doc/document/ST-7106-2026-REV-2/en/pdf

[15] Medicines and Healthcare products Regulatory Agency. Best practice guidance on labelling and packaging of medicines (on Regulation 259 of the Human Medicines Regulations 2012). London: MHRA; June 2026. Available from: https://assets.publishing.service.gov.uk/media/6a4770118effd97622f53be5/Best_practice_guidance_labelling_MHRA_Final_July_2026.pdf

[16] Agência Nacional de Vigilância Sanitária. Resolução RDC nº 768, de 12 de dezembro de 2022, Arts. 85-86 (in force 3 July 2023; succeeding RDC nº 71/2009, Art. 24). Available from: https://www.normasbrasil.com.br/norma/resolucao-768-2022_480432.html

[17] People's Republic of China. 无障碍环境建设法 [Barrier-Free Environment Construction Law], adopted 28 June 2023, in force 1 September 2023, Article 37.

[18] Medical Dialogues. Braille labels, QR code, voice assistance on drugs: CDSCO seeks stakeholder comments [news report]. September 2025. Available from: https://medicaldialogues.in/news/industry/pharma/braille-labels-qr-code-voice-assistance-on-drugs-cdsco-seeks-stakeholder-comments-155027

[19] Brazil. Lei nº 13.146, de 6 de julho de 2015 (Lei Brasileira de Inclusão da Pessoa com Deficiência), Art. 69 §2. Available from: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13146.htm

[20] Cabinet Office, Japan. 改正障害者差別解消法 [Amended Act for Eliminating Discrimination against Persons with Disabilities]: reasonable accommodation by private businesses mandatory from 1 April 2024 [leaflet]. Available from: https://www8.cao.go.jp/shougai/suishin/pdf/gouriteki_hairyo2/leaflet1.pdf

[21] Japanese Standards Association. JIS S 0021 Packaging: accessible design (general requirements 2000, revised 2014; Part 3, information and labelling, 2020). Available from: https://webdesk.jsa.or.jp/preview/pre_jis_s_00021_003_000_2020_j_ed10_ch.pdf

[22] US Access Board. Best practices for making prescription drug container label information accessible, developed under Section 904 of the Food and Drug Administration Safety and Innovation Act (Pub. L. 112-144); July 2013. Available from: https://www.access-board.gov/rx/fda-section-904.html

[23] US Government Accountability Office. Prescription drug labels: actions needed to increase awareness of best practices for accessible labels for individuals who are blind or visually impaired. GAO-17-115. Washington, DC: GAO; 9 December 2016. Available from: https://www.gao.gov/products/gao-17-115

[24] State of California. Business and Professions Code §4076.8, added by AB 1902 (Ch. 330, Stats. 2024), effective 1 January 2025.

[25] State of Colorado. HB24-1115, Prescription Drug Label Accessibility (Session Laws 2024, ch. 321); pharmacy duties from 1 July 2025.

[26] State of Minnesota. Minnesota Statutes §151.212, subd. 4 (Laws 2024, ch. 127, art. 60, s. 10). Available from: https://www.revisor.mn.gov/statutes/cite/151.212

[27] State of Washington, Pharmacy Quality Assurance Commission. WAC 246-945-026 to 246-945-029 (WSR 25-04-003, adopted 22 January 2025).

[28] State of Iowa. H.F. 2585 (2026 Iowa Acts, ch. 1125), Iowa Code §155A.49; accessible labels on request by 1 January 2027. Available from: https://www.legis.iowa.gov/docs/publications/iactc/91.2/CH1125.pdf

[29] Assemblée nationale. Question écrite n° 40924 (V. Ledoux), answer of the Ministry for Persons with Disabilities, 7 December 2021. Available from: https://www.assemblee-nationale.fr/dyn/15/questions/QANR5L15QE40924

[30] European Commission. Enhancing the strategy for the rights of persons with disabilities up to 2030, COM(2026) 541 final. Brussels; 6 May 2026.

[31] Accessibility Standards Canada. Procurement of accessible goods: technical guide. August 2025. Available from: https://accessible.canada.ca/creating-accessibility-standards/procurement-accessible-goods/4-introduction

[32] Therapeutic Goods Administration. Consultation: updates to Australian medicines labelling rules. Canberra: TGA; May 2024. Available from: https://consultations.tga.gov.au/medicines-regulation-division/updates-to-australian-medicines-labelling-rules/

[33] New Zealand Government. Confirming the status of the Accessibility for New Zealanders Bill [Cabinet paper]. 2024. Available from: https://www.whaikaha.govt.nz/assets/Cabinet-Papers/Hon-Louise-Upston/Cabinet-Paper-Confirming-the-status-of-the-Accessibility-for-New-Zealanders-Bill.pdf

[34] Lee J, Chief Expert Adviser, Health and Welfare Committee. 화장품법 일부개정법률안 검토보고 (김예지의원 대표발의, 의안번호 2204219) [Review report on the partial amendment to the Cosmetics Act, bill no. 2204219]. Seoul: National Assembly; November 2024. p. 7-9. Available from: https://likms.assembly.go.kr/bill/billDetail.do?billId=PRC_V2Q4R0P9O0O6M1N3U1V7U4U3S2T6S8

[35] National Assembly Health and Welfare Committee, First Bill Review Subcommittee. Minutes of the 418th session, 3 December 2024. Available from: https://record.assembly.go.kr/assembly/viewer/minutes/xml.do?id=52502&type=view&item=item23

[36] National Assembly Health and Welfare Committee, First Bill Review Subcommittee. Minutes of the 422nd session, 19 February 2025. Available from: https://record.assembly.go.kr/assembly/viewer/minutes/xml.do?id=52744&type=view

[37] Park JT. 시각장애인 식품 점자 표기 소비자문제 실태조사 [Survey of consumer problems with braille on food for people with visual impairments]. Eumseong: Korea Consumer Agency; 2022.

[38] Kukinews. Korea Consumer Agency survey of braille on food products [in Korean]. 14 September 2022. Available from: https://www.kukinews.com/article/view/kuk202209140141

[39] Money Today. 식품 점자표기 1위 롯데칠성·2위 오뚜기… "전체 식품 중 1%도 안 돼" [Braille on food: under 1% of all products, in Korean]. 1 September 2025. Available from: https://www.mt.co.kr/thebio/2025/09/01/2025090115052085008

[40] Lee SM, Oh YJ. Experiences and needs of people with visual impairments concerning braille markings on drug packets. Korean J Vis Impair. 2021;37(1):161-179. doi:10.35154/kjvi.2021.37.1.161

[41] Almukainzi M, Almuhareb A, Aldwisan F, Alquaydhib W. Medication use patterns in the visually impaired in Saudi Arabia and the importance of applying Braille labeling. Saudi Pharm J. 2020;28(3):274-280. doi:10.1016/j.jsps.2020.01.006

[42] Thadikaran GB, Singh SK. Navigating the need for accessible labelling through the narratives of consumers with visual impairment in India. Br J Vis Impair. 2026;44(2):287-298. doi:10.1177/02646196241285276

[43] Kim YI, Lee TH. 시각장애인의 점자에 관한 인식과 점자 사용 실태 [An investigation of the perspectives and current status on the use of braille among individuals with visual impairments]. Korean J Vis Impair. 2015;31(3):157-177.

[44] CNC News. MFDS commissioner visits a cosmetics manufacturer that applies braille [in Korean]. 2 November 2026. Available from: https://www.cncnews.co.kr/news/article.html?no=11394

[45] Douglas G, Weston A, Whittaker J, Wilkins SM, Robinson D. An investigation of the height of embossed braille dots for labels on pharmaceutical products. J Vis Impair Blind. 2009;103(10):662-667. doi:10.1177/0145482X0910301009

[46] liblouis developers. liblouis: an open-source braille translator and back-translator, version 3.39.0 [software]. 2026. Available from: https://github.com/liblouis/liblouis

[47] Abdullah A. I'm sorry, but I can't help with braille: revealing accessibility failures in state-of-the-art LLMs. arXiv:2607.11893 [preprint]; accepted at the LTEDI Workshop, ACL 2026. doi:10.48550/arXiv.2607.11893

[48] An J, Kim D, Kang K. LLM-based system for enhanced text-to-braille translation: incorporating contextual awareness and automated verification. In: Proceedings of the 41st ACM/SIGAPP Symposium on Applied Computing. New York: ACM; 2026. p. 823-830. doi:10.1145/3748522.3779765

[49] Zhang J, Mo F, Chen Z, Han X, Liu K, Lu CT. BrailleBench: investigating multi-criteria braille comprehension in large language models. arXiv:2608.27268 [preprint]. 2026. doi:10.48550/arXiv.2608.27268

[50] Huang T, Zhu Z, Xing H, Shao Z, Yu Z, Yang C, He J, Liu X, Bu J. BrailleLLM: braille instruction tuning with large language models for braille domain tasks. arXiv:2510.18288 [preprint]; accepted to EMNLP 2025. doi:10.48550/arXiv.2510.18288

[51] Hahn J, Cho Y, Lee H, Lee H, Han E. 의약품 점자 표시 국내외 가이드라인의 비교분석 연구 [Comparison and analysis of domestic and foreign guidelines for braille labeling of drugs]. Yakhak Hoeji. 2024;68(5):352-361. doi:10.17480/psk.2024.68.5.352

[52] Feng Z, Liu X, Huang Z. Lack of braille labelling and instructions on Chinese pharmaceutical packaging. Disabil Soc. 2024;39(12):3340-3345. doi:10.1080/09687599.2024.2345343

[53] Leat SJ, Ahrens K, Krishnamoorthy A, Gold D, Rojas-Fernandez CH. The legibility of prescription medication labelling in Canada: moving from pharmacy-centred to patient-centred labels. Can Pharm J. 2014;147(3):179-187. doi:10.1177/1715163514530094

[54] 秋山滋男, 宮本悦子, 毎田千恵子, 堀祐輔, 土井信幸. 視覚障害患者の服薬支援を考慮した点眼薬の製品開発状況に関する医薬品製造販売業者への意識調査 [Survey of marketing authorisation holders on eye-drop product development that supports medication use by visually impaired patients]. Applied Therapeutics. 2023;18:1-8. doi:10.24783/appliedtherapeutics.18.0_1

[55] Habibullah A, AlHammoud FM, Habibullah M, Al-Sallami HS. Interventions to improve the safe and effective use of medicines among visually impaired patients: a systematic review. J Pharm Policy Pract. 2026;19(1):2759557. doi:10.1080/20523211.2026.2759557

[56] Alvarez BA, Cardozo J, Barriga MF, Rada LC. Systematic review on the design and implementation of the braille system on packaging. IET Conf Proc. 2025;2025(3):168-176. doi:10.1049/icp.2025.1111

[57] Ministry of Culture, Sports and Tourism. 한국 점자 규정 [Korean Braille Rules], Notice No. 2017-15. Sejong: MCST; 2017.

[58] National Institute of Korean Language. 『2017 개정 한국 점자 규정』 한글 점자 규정 해설 [Commentary on the Hangul rules of the Korean Braille Rules, 2017 revision]. Publication no. 11-1371028-000702-01. Seoul: NIKL; 2018.

[59] pykakasi: kana-kanji converter for Python [software]. Available from: https://github.com/miurahr/pykakasi

[60] Korean Cosmetic Association. 화장품 성분사전 [Cosmetic ingredient dictionary] and terms of use, Article 9. Available from: https://kcia.or.kr/cid/

[61] Ministry of Employment and Labor. 화학물질의 분류·표시 및 물질안전보건자료에 관한 기준 [Standard for the classification and labelling of chemicals and safety data sheets], MOEL Notice No. 2026-26, Annex 2 (in force 24 April 2026). Available from: https://www.law.go.kr

[62] GHS関係省庁連絡会議 [Japanese Inter-ministerial Committee on GHS]. 化学品の分類および表示に関する世界調和システム（GHS）改訂9版 日本語版 附属書3 (仮訳) [GHS Revision 9, Japanese provisional translation, Annex 3]. Tokyo: Ministry of Economy, Trade and Industry. Available from: https://www.meti.go.jp/policy/chemical_management/int/files/ghs/GHS_rev9_jp_annex2-3_rev.pdf

[63] Ministry of Climate, Energy and Environment. 안전확인대상생활화학제품 지정 및 안전·표시기준 [Designation of household chemical products subject to safety confirmation and their safety and labelling standards], Notice No. 2026-215, Annex 1 (1 September 2026). Available from: https://www.law.go.kr

[64] Ministry of Food and Drug Safety. 의약품 제품 허가정보 서비스 [Drug product approval information service], DrugPrdtPrmsnInfoService07. Korea Public Data Portal. Available from: https://www.data.go.kr

[65] Republic of Korea. Enforcement Rule of the Act on Labeling and Advertising of Foods, Annex 2, I.1.A (amended 30 December 2024; further amended by Ordinance of the Prime Minister No. 2173, 26 November 2026, with effect from 1 January 2028). Available from: https://www.law.go.kr

[66] European Parliament and Council. Regulation (EU) No 1169/2011 on the provision of food information to consumers, Annex II. Consolidated text 02011R1169-20250401. Available from: http://publications.europa.eu/resource/celex/02011R1169-20250401

[67] Japan. 食品表示基準 [Food Labelling Standards], Cabinet Office Ordinance No. 10 of 2015, Appended Table 14; and Consumer Affairs Agency notice on allergen labelling. Available from: https://laws.e-gov.go.jp/api/1/lawdata/427M60000002010

[68] Ministry of Climate, Energy and Environment. 분리배출 표시에 관한 지침 [Guideline on separate-discharge marking], Notice No. 2026-189, Annex (23 July 2026). Available from: https://www.law.go.kr

[69] European Commission. Commission Decision 97/129/EC establishing the identification system for packaging materials pursuant to Directive 94/62/EC, Annex I. Official Journal of the European Communities. 20 February 1997;L 50:29.

[70] International Organization for Standardization. ISO 17351:2013 Packaging: Braille on packaging for medicinal products. Geneva: ISO; 2013.

[71] Kim Y. inconvenience-msds: Korean chemical safety MSDS in braille [dataset]. Hugging Face Datasets; 2026. Available from: https://huggingface.co/datasets/Yuyongkim/inconvenience-msds

## Figure captions

**Fig. 1.** Braille labelling policy by jurisdiction and product class, as of 29 November 2026: Table 1 coded by instrument. Darker cells carry a stronger duty: mandatory on the pack, on request, encouraged by statute, voluntary, none found. Hatched cells are not yet a duty on the pack: a draft (Spain, India) or a statute that directs regulators to require braille (China). In parentheses: a tactile mark instead of braille (EU and French household chemicals under CLP; the Japanese voluntary standard), a duty that applies through the EU rule, and the five US states whose pharmacies must supply accessible labels on request.

**Fig. 2.** Label pipeline. The production path turns one product record into print-ready braille in four codes through five stages; the tier-2 content (full ingredient or hazard list) leaves at the compose stage for a non-braille route (marker and speech). The benchmark path runs the same encode and validate code over the vocabulary corpus, the handbook gold set and the liblouis baselines.

**Fig. 3.** The tier-1 fields of one example record (fictitious brand "Sora", a toner) on a 35 × 25 mm face at the MFDS grid, drawn at true scale when the figure is printed 170 mm wide. Solid outline: face edge; dotted outline: 4 mm clearance. Filled dots fall inside the face's capacity of 4 cells × 2 lines; open dots mark cells that do not fit. Braille, line breaks and verdicts come from the pipeline code.

**Fig. 4.** Braille cells per term, by domain and code, against the capacity of the reference faces at the MFDS grid. Thin line: 10th to 90th percentile; thick bar: 25th to 75th percentile; white dot and right-hand number: median. Shaded bands: up to 8 cells (35 × 25 mm front, 4 cells × 2 lines), up to 32 or 34 cells (60 × 45 mm front, 8 × 4; 110 × 30 mm side, 17 × 2), and longer than every face. Capacity is an upper bound: a term within it does not fit when the layout finds no safe place to break it across lines. Logarithmic axis.

**Fig. 5.** Share of terms that fit each reference face at the MFDS grid, by domain and code. Circles: 35 × 25 mm front (4 cells × 2 lines); squares: 60 × 45 mm front (8 × 4); triangles: 110 × 30 mm side (17 × 2).

**Fig. 6.** Round-trip failures by cause for each domain and code with at least one failure. Bars count terms that failed validation: their braille did not decode back to the source print, or it contained a character outside the braille block. Causes are assigned by the first matching pattern in a fixed list; unmatched failures are "other".

## Figure alt text

**Fig. 1 alt text.** Grid with 12 rows, the jurisdictions of Table 1 from Korea to India, and four columns: medicines, cosmetics, food and household chemicals. Each cell names its instrument and is shaded darker for a stronger duty. The medicines column is mostly black: mandatory in Korea, the EU, Spain, the United Kingdom, France and Brazil, hatched for China; the United States reads on request in five states, India a hatched voluntary draft, and Canada, Australia and New Zealand and Japan none found. In the other three columns no cell is a braille mandate; the two black cells, EU and French household chemicals, are tactile marks. Brazil reads on request and China encouraged across those three columns, Spain reads hatched on-request drafts, Korea and Japan read voluntary, and the remaining cells read none found.

**Fig. 2 alt text.** Flow diagram. Six boxes in a row, linked by arrows: product record, compose, encode (Korean 2017 rules, English en-ueb-g1, Spanish es-g1, Japanese kana encoder), layout, validate (round trip and Korean rule checker), export (die SVG, proof SVG, A4 PDF, BRF). A dashed arrow leads from compose to a dashed box for tier 2, the full list sent to a non-braille marker and audio route. Below, three boxes labelled vocabulary corpus, handbook gold set and baselines feed arrows into encode and validate.

**Fig. 3 alt text.** Four rectangles of 35 by 25 millimetres, each with a dotted inner border 4 millimetres in from the edge. Korean, "소라 토너": eight braille cells in two lines of four, all inside the border; verdict fits. English, "Sora Toner": four lines needed, the lower two drawn as open circles below the rectangle; verdict needs 4 lines with 2 available. Spanish, "Tónico Sora": the same pattern; verdict needs 4 lines with 2 available. Japanese, "ソラ 化粧水": two lines, the second six cells long, its last two cells drawn as open circles past the right border; verdict one word needs 6 cells on a line that holds 4. A 10 millimetre scale bar sits at the lower right.

**Fig. 4 alt text.** Range chart with 17 rows, one per domain and code, on a logarithmic axis of braille cells from 2 to 128. Background bands mark up to 8 cells, up to 32 or 34 cells, and longer. Medians: Korean ingredient names 20, INCI names in English and Spanish 31, chemical-product terms 57 in Korean, 26 in English, 57 in Spanish and 28 in Japanese, drug names 15 in Korean and 24 in English, allergen names 4 to 9, packaging terms 5 to 7. Food and packaging terms sit mostly within 8 cells; ingredient, substance and drug names sit in the middle band or beyond it.

**Fig. 5 alt text.** Dot plot with 17 rows, one per domain and code, and a horizontal axis from 0 to 100 percent. Each row has a circle for the 35 by 25 millimetre face, a square for the 60 by 45 millimetre face and a triangle for the 110 by 30 millimetre face. Circles sit near zero for cosmetics, chemical products and medicines, highest at 8.3 percent for Korean medicines, between 42.9 and 86.2 percent for food, and between 0 and 33.3 percent for packaging. Squares and triangles range from 9.4 and 13.1 percent for Spanish chemical-product terms to 100 percent for several food and packaging rows; Korean medicines reach 93.1 and 96.5 percent.

**Fig. 6 alt text.** Horizontal bar chart grouped by domain and code. Korean cosmetics, 10 failures of 1,380: other 6, Latin letter hyphen Hangul 3, number hyphen Hangul 1. Korean chemical products, 266 of 2,259: number hyphen Hangul 137, character outside the braille block 98, Latin letter hyphen Hangul 16, Latin letter before a period 11, Hangul next to Latin letter 3, other 1. English chemical products, 20 of 2,244: other 8, capitals lost in back-translation 7, ellipsis or brackets 5. Spanish chemical products, 47 of 244: ellipsis or brackets 47. Japanese chemical products, 88 of 230: punctuation with no kana cell 88. Korean medicines, 46 of 1,650: character outside the braille block 23, Hangul next to Latin letter 17, period inside a Hangul word 3, number hyphen Hangul 2, Latin letter before a period 1.
