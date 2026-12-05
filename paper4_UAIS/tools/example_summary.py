"""Print the worked example behind Table 1 of Paper 4 (v5 onward).

The list is constructed for illustration and names no marketed product. The
script prints, per ingredient, the position band, the allergen flag and the
lexicon roots that `pipeline.ingredient_summary.parse_list` returns, and then
the spoken summary that `summarize` produces, for the English and the Korean
spelling of the same list.

    PYTHONIOENCODING=utf-8 python paper4_UAIS/tools/example_summary.py
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from pipeline.ingredient_summary import parse_list, summarize  # noqa: E402

EXAMPLE = {
    "en": "Water, Glycerin, Butylene Glycol, Niacinamide, Caprylic/Capric Triglyceride, "
          "Cetearyl Alcohol, Parfum, Linalool, Limonene, Citronellol, Phenoxyethanol, Hexyl Cinnamal",
    "ko": "정제수, 글리세린, 부틸렌글라이콜, 나이아신아마이드, 카프릴릭/카프릭트라이글리세라이드, "
          "세테아릴알코올, 향료, 리날룰, 리모넨, 시트로넬올, 페녹시에탄올, 헥실신남알",
}


def main() -> None:
    for lang, text in EXAMPLE.items():
        print(f"## {lang}")
        for item in parse_list(text):
            roots = ", ".join(item.roots) or "-"
            print(f"{item.position + 1:>2} | {item.name} | {item.share_band} | "
                  f"{item.labelled_allergen or '-'} | {roots}")
        print(summarize(text))
        print()


if __name__ == "__main__":
    main()
