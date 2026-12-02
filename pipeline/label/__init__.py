"""Print-ready braille for regulated product labels (Paper 6).

Record -> compose (tier-1 text per language) -> languages (encode) -> layout
(fit to the package face) -> validate (round trip, Korean rule check) ->
export (die/proof SVG, PDF sheet, BRF). See pipeline/label/README.md.
"""
