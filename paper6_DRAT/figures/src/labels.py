"""Display names for the codes in the pilot results (results/label/pilot_vN.json).

The figures and the manuscript tables use these names; the JSON keys stay as
the evaluation script wrote them.
"""

DOMAINS = {
    "cosmetics": "Cosmetics",
    "chemical_product": "Chemical products",
    "drug": "Medicines",
    "food": "Food",
    "packaging": "Packaging",
}
DOMAIN_ORDER = ["cosmetics", "chemical_product", "drug", "food", "packaging"]

LANGS = {"ko": "KO", "en": "EN", "es": "ES", "ja": "JA"}
LANG_ORDER = ["ko", "en", "es", "ja"]

FACES = {
    "carton_30ml_front": "35 x 25 mm front (4 cells x 2 lines)",
    "carton_150ml_front": "60 x 45 mm front (8 cells x 4 lines)",
    "carton_side_long": "110 x 30 mm side (17 cells x 2 lines)",
}
FACE_ORDER = ["carton_30ml_front", "carton_150ml_front", "carton_side_long"]

BUCKETS = {
    "unencoded_char": "character outside the braille block",
    "number_hyphen_hangul": "number, hyphen, Hangul",
    "roman_hyphen_hangul": "Roman letter, hyphen, Hangul",
    "roman_period_merge": "Roman letter, period",
    "hangul_roman_adjacent": "Hangul next to Roman letter",
    "period_without_space": "period inside a Hangul word",
    "capitalisation_backtranslation": "capitals lost in back-translation",
    "editorial_markup_backtranslation": "ellipsis or brackets in back-translation",
    "unsupported_punctuation": "punctuation with no kana-code cell",
    "other": "other",
}
