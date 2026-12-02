"""Scripted format check for Paper 4 against UAIS rules (JOURNAL_FORMAT_UAIS.md).

Counts instead of eyeballing: abstract words and parts, keywords, tables, figures,
references and their order of first citation, prose markers, figure files, and
that the Korean version uses the same numbering.

    PYTHONIOENCODING=utf-8 python paper4_UAIS/tools/format_check_uais.py v2
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

from PIL import Image

PAPER = Path(__file__).resolve().parents[1]

ABSTRACT_PARTS = {"en": ["Purpose", "Methods", "Results", "Conclusions"],
                  "ko": ["목적", "방법", "결과", "결론"]}
TABLE_WORD = {"en": "Table", "ko": "표"}
FIG_CAPTION = {"en": r"^\*\*Fig\. (\d+)\*\*", "ko": r"^\*\*그림 (\d+)\*\*"}
FIG_CITE = {"en": r"Fig\. (\d+)", "ko": r"그림 (\d+)"}
KEYWORDS = {"en": r"\*\*Keywords:\*\*\s*(.+)", "ko": r"\*\*키워드:\*\*\s*(.+)"}
MAIN = {"en": ("## 1. Introduction", "## Declarations"), "ko": ("## 1. 서론", "## 선언")}
REFS = {"en": "## References", "ko": "## 참고문헌"}


def first_order(nums: list[int]) -> list[int]:
    seen: list[int] = []
    for n in nums:
        if n not in seen:
            seen.append(n)
    return seen


def check(lang: str, text: str) -> dict:
    out: dict = {}
    a0 = text.index("## " + ("Abstract" if lang == "en" else "초록"))
    a1 = text.index(KEYWORDS[lang].split(r"\s")[0].replace("\\", ""), a0)
    abstract = text[a0:a1]
    parts = re.findall(r"\*\*(.+?)\.\*\*", abstract)
    body = re.sub(r"\*\*.+?\.\*\*", "", abstract.split("\n", 1)[1])
    out["abstract_words"] = len(body.split())
    out["abstract_parts"] = parts
    out["abstract_parts_ok"] = parts == ABSTRACT_PARTS[lang]
    kw = re.search(KEYWORDS[lang], text).group(1)
    out["keywords"] = len([k for k in kw.split(";") if k.strip()])

    m0, m1 = (text.index(s) for s in MAIN[lang])
    main = text[m0:m1]
    tw = TABLE_WORD[lang]
    captions = [int(n) for n in re.findall(rf"^\*\*{tw} (\d+)\.\*\*", text, re.M)]
    no_caps = re.sub(rf"^\*\*{tw} \d+\.\*\*.*$", "", main, flags=re.M)
    cites = first_order([int(n) for n in re.findall(rf"{tw} (\d+)", no_caps)])
    out["tables"] = (len(captions), len(cites), cites)
    out["tables_ok"] = captions == list(range(1, len(captions) + 1)) and cites == captions

    fig_caps = [int(n) for n in re.findall(FIG_CAPTION[lang], text, re.M)]
    fcites = first_order([int(n) for n in re.findall(FIG_CITE[lang], main)])
    files = re.findall(r"\(`figures/(Fig\d+(?:_ko)?_v\d+)\.png`\)", text)
    out["figures"] = (len(fig_caps), len(fcites), fcites, files)
    out["figures_ok"] = (fig_caps == list(range(1, len(fig_caps) + 1)) and fcites == fig_caps
                         and len(files) == len(fig_caps)
                         and all((PAPER / "figures" / f"{f}.png").exists() for f in files))

    r0 = text.index(REFS[lang])
    ref_ids = [int(n) for n in re.findall(r"^\[(\d+)\]", text[r0:], re.M)]
    rcites = first_order([int(n) for n in re.findall(r"\[(\d+)\]", text[:r0])])
    out["references"] = (len(ref_ids), rcites)
    out["references_ok"] = ref_ids == list(range(1, len(ref_ids) + 1)) and rcites == ref_ids

    out["em_dash"] = text.count("—")
    out["en_dash"] = text.count("–")
    out["author_to_confirm"] = text.count("[AUTHOR TO CONFIRM")
    head = text[: text.index("## ")]
    out["header_noise"] = len(re.findall(r"(?i)\bv\d+(\.\d+)?\b|last updated|draft", head))
    heading_levels = {len(h) for h in re.findall(r"^(#+) ", text, re.M)}
    out["max_heading_level"] = max(heading_levels) - 1  # '#' is the title
    words = re.sub(r"^\|.*$", "", main, flags=re.M)
    out["main_words"] = len(re.sub(r"[#*`|]", " ", words).split())
    return out


def fig_info(version: str) -> list[tuple[str, tuple[int, int], object]]:
    rows = []
    for p in sorted((PAPER / "figures").glob(f"Fig[0-9]_{version}.png")):
        im = Image.open(p)
        rows.append((p.name, im.size, im.info.get("dpi")))
    return rows


def main() -> None:
    version = sys.argv[1] if len(sys.argv) > 1 else "v2"
    en = check("en", (PAPER / f"draft_en_{version}.md").read_text(encoding="utf-8"))
    ko = check("ko", (PAPER / f"draft_ko_{version}.md").read_text(encoding="utf-8"))
    letter = (PAPER / f"cover_letter_uais_{version}.md").read_text(encoding="utf-8")

    def ok(b: bool) -> str:
        return "pass" if b else "FAIL"

    same = (en["tables"][0], en["figures"][0], en["references"][0]) == \
           (ko["tables"][0], ko["figures"][0], ko["references"][0])
    checks = {
        "abstract": 150 <= en["abstract_words"] <= 250 and en["abstract_parts_ok"],
        "keywords": 4 <= en["keywords"] <= 6,
        "tables": en["tables_ok"] and ko["tables_ok"],
        "figures": en["figures_ok"] and ko["figures_ok"],
        "references": en["references_ok"] and ko["references_ok"],
        "em_dash": en["em_dash"] == 0 and ko["em_dash"] == 0 and letter.count("—") == 0,
        "headings": en["max_heading_level"] <= 3,
        "header": en["header_noise"] == 0,
        "ko_same_numbering": same,
    }
    lines = [
        f"# Format check, Paper 4 ({version}), UAIS",
        "",
        f"Generated by `paper4_UAIS/tools/format_check_uais.py {version}`. Rules: `JOURNAL_FORMAT_UAIS.md`.",
        "",
        "| Check | EN | KO |",
        "|---|---|---|",
        f"| Abstract (150-250 words, Purpose/Methods/Results/Conclusions) | {en['abstract_words']} words, {en['abstract_parts']}, {ok(checks['abstract'])} | {ko['abstract_words']} 어절, {ko['abstract_parts']} |",
        f"| Keywords (4-6) | {en['keywords']}, {ok(checks['keywords'])} | {ko['keywords']} |",
        f"| Tables: captions / cited, cited in order | {en['tables'][0]} / {en['tables'][1]} {en['tables'][2]}, {ok(en['tables_ok'])} | {ko['tables'][0]} / {ko['tables'][1]} {ko['tables'][2]}, {ok(ko['tables_ok'])} |",
        f"| Figures: captions / cited, in order, files exist | {en['figures'][0]} / {en['figures'][1]} {en['figures'][2]} {en['figures'][3]}, {ok(en['figures_ok'])} | {ko['figures'][0]} / {ko['figures'][1]} {ko['figures'][2]} {ko['figures'][3]}, {ok(ko['figures_ok'])} |",
        f"| References = cited, first citation in order | {en['references'][0]} / {en['references'][1]}, {ok(en['references_ok'])} | {ko['references'][0]} / {ko['references'][1]}, {ok(ko['references_ok'])} |",
        f"| Em dashes (manuscript, letter) | {en['em_dash']}, letter {letter.count(chr(0x2014))} | {ko['em_dash']} |",
        f"| En dashes | {en['en_dash']} | {ko['en_dash']} |",
        f"| Heading levels below the title (max 3) | {en['max_heading_level']}, {ok(checks['headings'])} | {ko['max_heading_level']} |",
        f"| Version or date lines in the header | {en['header_noise']} | {ko['header_noise']} |",
        f"| [AUTHOR TO CONFIRM] markers | {en['author_to_confirm']} | {ko['author_to_confirm']} |",
        f"| Main text words (Introduction to Conclusion, tables excluded) | {en['main_words']:,} | {ko['main_words']:,} 어절 |",
        f"| Same table / figure / reference numbering as EN | - | {ok(same)} |",
        "",
        "## Figure files (submission set)",
        "",
        "| File | Pixels | dpi |",
        "|---|---|---|",
    ]
    for name, size, dpi in fig_info(version):
        lines.append(f"| {name} | {size[0]} x {size[1]} | {dpi[0] if dpi else 'not stored'} |")
    lines += ["", "## Result: " + ("all scripted checks pass" if all(checks.values())
                                   else "FAILED: " + ", ".join(k for k, v in checks.items() if not v))]
    out = PAPER / f"format_check_{version}.md"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
