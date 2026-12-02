"""Build the numbered Paper 6 manuscripts from the keyed sources.

Steps: fill {{TABLE_*}} from the results file in paper6_DRAT/version.json (make_tables), number
the references in order of first citation (number_refs, Korean reuses the
English numbering), then fill {{WORD_COUNT}} with the main-text word count.

    PYTHONIOENCODING=utf-8 python paper6_DRAT/tools/build_manuscript.py [--overwrite]
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
PAPER = TOOLS.parent
sys.path.insert(0, str(TOOLS))

import make_tables  # noqa: E402
import number_refs  # noqa: E402

VERSION = make_tables.VERSION_FILE["version"]
SOURCES = [("en", PAPER / "src" / f"draft_en_src_{VERSION}.md", PAPER / f"draft_en_{VERSION}.md"),
           ("ko", PAPER / "src" / f"draft_ko_src_{VERSION}.md", PAPER / f"draft_ko_{VERSION}.md")]

TABLES = {"TABLE_GOLD": make_tables.gold_table, "TABLE_FIT": make_tables.fit_table,
          "TABLE_ROUNDTRIP": make_tables.roundtrip_table, "TABLE_AGREEMENT": make_tables.agreement_table}

# Korean labels for the generated tables (longest strings first when replacing).
KO_LABELS = {
    "This encoder (after corrections)": "이 인코더(수정 후)",
    "Clauses with errors (count)": "불일치 항(개수)",
    "Exact matches": "완전 일치", "Rate (%)": "비율(%)", "System": "시스템",
    "Chemical products": "화학제품", "Cosmetics": "화장품", "Medicines": "의약품",
    "Food": "식품", "Packaging": "포장재",
    "Median cells": "칸 수 중앙값", "Domain": "영역", "Code": "점자",
    "Mixed-script round trip (%)": "혼용 문자 왕복(%)", "Mixed-script n": "혼용 문자 n",
    "Terms with KO rule-checker findings": "KO 규정 검사 지적 용어",
    "Terms with characters outside the braille block": "점자 영역 밖 문자가 든 용어", "Terms flagged": "표지 붙은 용어",
    "Round trip (%)": "왕복(%)",
    "Hangul + Latin + digits": "한글+로마자+숫자", "Hangul + Latin": "한글+로마자",
    "Hangul + digits": "한글+숫자", "Hangul only": "한글만", "Latin only": "로마자만", " more": "개 더",
}

MAIN_START = {"en": "## 1. Introduction", "ko": "## 1. 서론"}
MAIN_END = {"en": "## Disclosure statement", "ko": "## 이해관계 공개"}  # first section after the Conclusion


def ko_table(text: str) -> str:
    for en in sorted(KO_LABELS, key=len, reverse=True):
        text = text.replace(en, KO_LABELS[en])
    return text


def fill_tables(text: str, lang: str, pilot: dict) -> str:
    for key, fn in TABLES.items():
        table = fn(pilot)
        text = text.replace("{{" + key + "}}", ko_table(table) if lang == "ko" else table)
    return text


def main_text(text: str, lang: str) -> str:
    body = text[text.index(MAIN_START[lang]):text.index(MAIN_END[lang])]
    keep = [line for line in body.splitlines()
            if not line.startswith("|") and not re.match(r"^\*\*(Table|표) \d+\.", line)]
    return "\n".join(keep)


def word_count(text: str, lang: str) -> int:
    body = re.sub(r"\[\d+(?:[-, ]+\d+)*\]", "", main_text(text, lang))
    body = re.sub(r"^#+\s.*$", "", body, flags=re.M)
    return len(re.findall(r"\S+", body))


def main(argv: list[str]) -> int:
    overwrite = "--overwrite" in argv
    pilot = json.loads(make_tables.PILOT.read_text(encoding="utf-8"))
    numbering = None
    for lang, src, dst in SOURCES:
        tmp = dst.with_suffix(".tmp.md")
        tmp.write_text(fill_tables(src.read_text(encoding="utf-8"), lang, pilot), encoding="utf-8")
        text, numbering = number_refs.render(tmp, numbering)
        tmp.unlink()
        text = text.replace("{{WORD_COUNT}}", f"{word_count(text, lang):,}")
        if dst.exists() and not overwrite:
            raise SystemExit(f"{dst.name} exists; versioned files are never overwritten")
        dst.write_text(text, encoding="utf-8")
        print(f"wrote {dst.name}: {len(numbering)} references, {word_count(text, lang):,} words")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
