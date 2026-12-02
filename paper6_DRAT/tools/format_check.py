"""Scripted format check for the Paper 6 package (DRAT), written to format_check_vN.md.

Counts, never eyeballs: tables vs captions vs in-text citations; figures vs
caption list vs alt text vs in-text citations vs figure files; references vs
distinct citations and their order of first appearance; abstract length and
headings; keywords; Implications box; declarations; em dashes; header lines;
figure resolution. The Korean manuscript is checked for the same numbering.

    PYTHONIOENCODING=utf-8 python paper6_DRAT/tools/format_check.py [--version vN]   (default: paper6_DRAT/version.json)
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from PIL import Image

PAPER = Path(__file__).resolve().parents[1]

LANG = {
    "en": dict(table="Table", fig="Fig.", fig_cite=r"Figs?\.\s*(\d+)", main_start="## 1. Introduction",
               main_end="## Disclosure statement", refs="## References", captions="## Figure captions",
               alt="## Figure alt text", alt_label=r"^\*\*Fig\. (\d+) alt text\.\*\*",
               sections=["## 1. Introduction", "## 2. Materials and methods", "## 3. Results",
                         "## 4. Discussion", "## 5. Conclusion"],
               declarations=["## Disclosure statement", "## Funding", "## Declaration of generative AI use",
                             "## Data availability statement", "## Biographical note"]),
    "ko": dict(table="표", fig="그림", fig_cite=r"그림\s*(\d+)", main_start="## 1. 서론",
               main_end="## 이해관계 공개", refs="## 참고문헌", captions="## 그림 설명",
               alt="## 그림 대체 텍스트", alt_label=r"^\*\*그림 (\d+) 대체 텍스트\.\*\*",
               sections=["## 1. 서론", "## 2. 재료 및 방법", "## 3. 결과", "## 4. 고찰", "## 5. 결론"],
               declarations=["## 이해관계 공개", "## 연구비", "## 생성형 AI 사용 고지", "## 데이터 가용성",
                             "## 저자 소개"]),
}
ABSTRACT_LABELS = {"en": ["Purpose", "Materials and Methods", "Results", "Conclusion"],
                   "ko": ["목적", "재료 및 방법", "결과", "결론"]}
KEYWORDS = {"en": "**Keywords:**", "ko": "**주제어:**"}
IMPLICATIONS = {"en": "## Implications for Rehabilitation", "ko": "## 재활에 대한 시사점"}


def section(text: str, start: str, end_prefix: str = "\n## ") -> str:
    i = text.index(start) + len(start)
    j = text.find(end_prefix, i)
    return text[i:] if j < 0 else text[i:j]


def first_order(seq: list[int]) -> list[int]:
    out = []
    for n in seq:
        if n not in out:
            out.append(n)
    return out


def in_order(order: list[int]) -> bool:
    return order == list(range(1, len(order) + 1))


def expand(cite: str) -> list[int]:
    nums = []
    for part in cite.split(","):
        part = part.strip()
        if "-" in part:
            a, b = part.split("-")
            nums += list(range(int(a), int(b) + 1))
        elif part:
            nums.append(int(part))
    return nums


def check_tables(text: str, cfg: dict) -> dict:
    main = text[text.index(cfg["main_start"]):text.index(cfg["main_end"])]
    lines = main.splitlines()
    caption_re = re.compile(rf"^\*\*{cfg['table']} (\d+)\.\*\*")
    captions = [int(m.group(1)) for line in lines if (m := caption_re.match(line))]
    blocks = 0
    for i, line in enumerate(lines):
        if line.startswith("|") and (i == 0 or not lines[i - 1].startswith("|")):
            blocks += 1
    cite_re = re.compile(rf"{cfg['table']} (\d+)")
    cites = [int(n) for line in lines if not caption_re.match(line) and not line.startswith("|")
             for n in cite_re.findall(line)]
    order = first_order(cites)
    return {"tables": blocks, "captions": len(captions), "caption_numbers": captions,
            "cited_distinct": len(order), "first_citation_order": order,
            "ok": blocks == len(captions) == len(order) and in_order(order) and in_order(captions)}


def check_figures(text: str, cfg: dict, version: str) -> dict:
    main = text[text.index(cfg["main_start"]):text.index(cfg["main_end"])]
    cites = [int(n) for n in re.findall(cfg["fig_cite"], main)]
    order = first_order(cites)
    cap_re = re.compile(rf"^\*\*{re.escape(cfg['fig'])} (\d+)\.\*\*", re.M)
    captions = [int(n) for n in cap_re.findall(section(text, cfg["captions"]))]
    alts = [int(n) for n in re.findall(cfg["alt_label"], section(text, cfg["alt"]), re.M)]
    files = sorted(p.name for p in (PAPER / "figures").glob(f"Fig*_{version}.tif"))
    return {"files_tif": len(files), "captions": len(captions), "alt_texts": len(alts),
            "cited_distinct": len(order), "first_citation_order": order, "file_names": files,
            "ok": len(files) == len(captions) == len(alts) == len(order) and in_order(order)
            and in_order(captions) and in_order(alts)}


def check_refs(text: str, cfg: dict) -> dict:
    body = text[:text.index("\n" + cfg["refs"] + "\n")]
    refs_block = section(text, cfg["refs"])
    entries = [int(n) for n in re.findall(r"^\[(\d+)\] ", refs_block, re.M)]
    cites = []
    for m in re.finditer(r"\[(\d+(?:\s*[-,]\s*\d+)*)\]", body):
        cites += expand(m.group(1))
    order = first_order(cites)
    uncited = sorted(set(entries) - set(cites))
    undefined = sorted(set(cites) - set(entries))
    return {"entries": len(entries), "cited_distinct": len(order), "uncited": uncited,
            "undefined": undefined, "entries_contiguous": entries == list(range(1, len(entries) + 1)),
            "first_appearance_in_order": in_order(order),
            "ok": not uncited and not undefined and in_order(order) and entries == list(range(1, len(entries) + 1))}


def check_front(text: str, lang: str) -> dict:
    abstract = section(text, "## 초록" if lang == "ko" else "## Abstract")
    abstract_body = abstract.split(KEYWORDS[lang])[0]
    words = len(re.findall(r"\S+", abstract_body))
    labels = re.findall(r"\*\*([^*:]+):\*\*", abstract_body)
    kw_line = next(line for line in text.splitlines() if line.startswith(KEYWORDS[lang]))
    keywords = [k.strip() for k in kw_line[len(KEYWORDS[lang]):].split(";") if k.strip()]
    bullets = [line for line in section(text, IMPLICATIONS[lang]).splitlines() if line.startswith("- ")]
    head = "\n".join(text.splitlines()[:12])
    header_noise = re.findall(r"(?i)\bv\d+(?:\.\d+)?\b|last updated|\b20\d\d-\d\d-\d\d\b", head)
    return {"abstract_words": words, "abstract_labels": labels,
            "abstract_ok": words <= 250 and labels == ABSTRACT_LABELS[lang],
            "keywords": len(keywords), "keywords_ok": 5 <= len(keywords) <= 8,
            "implications_bullets": len(bullets), "implications_ok": 2 <= len(bullets) <= 4,
            "header_version_or_date_lines": header_noise}


def check_structure(text: str, cfg: dict) -> dict:
    pos = [text.find("\n" + s + "\n") for s in cfg["sections"]]
    decl = {d: (("\n" + d + "\n") in text) for d in cfg["declarations"]}
    return {"sections_present_in_order": all(p >= 0 for p in pos) and pos == sorted(pos),
            "declarations": decl, "declarations_ok": all(decl.values())}


def figure_dpi(version: str) -> list[dict]:
    out = []
    for p in sorted((PAPER / "figures").glob(f"Fig*_{version}.tif")):
        with Image.open(p) as im:
            dpi = im.info.get("dpi", (0, 0))
            out.append({"file": p.name, "px": im.size, "dpi": [round(d) for d in dpi],
                        "width_mm": round(im.size[0] / dpi[0] * 25.4, 1) if dpi[0] else None})
    return out


def prose_scan(paths: list[Path]) -> list[dict]:
    rows = []
    for p in paths:
        t = p.read_text(encoding="utf-8")
        rows.append({"file": p.name, "em_dash": t.count("—"),
                     "not_X_but_Y": len(re.findall(r"(?i)\bnot\b[^.;:]{0,40}\bbut\b", t)),
                     "author_to_confirm": t.count("[AUTHOR TO CONFIRM")})
    return rows


def word_count_line(text: str) -> str:
    m = re.search(r"^(Word count|단어 수): (.+)$", text, re.M)
    return m.group(2) if m else "missing"


def yes(ok: bool) -> str:
    return "pass" if ok else "FAIL"


def report(version: str) -> str:
    en = (PAPER / f"draft_en_{version}.md").read_text(encoding="utf-8")
    ko = (PAPER / f"draft_ko_{version}.md").read_text(encoding="utf-8")
    res = {}
    for lang, text in (("en", en), ("ko", ko)):
        cfg = LANG[lang]
        res[lang] = {"front": check_front(text, lang), "structure": check_structure(text, cfg),
                     "tables": check_tables(text, cfg), "figures": check_figures(text, cfg, version),
                     "refs": check_refs(text, cfg), "word_count": word_count_line(text)}
    same = {k: res["en"][k]["cited_distinct"] == res["ko"][k]["cited_distinct"]
            for k in ("tables", "figures", "refs")}
    dois = json.loads((PAPER / "tools" / f"doi_checks_{version}.json").read_text(encoding="utf-8"))
    ref_dois = re.findall(r"doi:(\S+)", section(en, "## References"))
    checked = {c["doi"] for c in dois["checks"]}
    prose = prose_scan([PAPER / f"draft_en_{version}.md", PAPER / f"draft_ko_{version}.md",
                        PAPER / f"cover_letter_drat_{version}.md", PAPER / f"OUTLINE_{version}.md"])
    dpi = figure_dpi(version)

    L = [f"# Format check, Paper 6 ({version})", "",
         f"Generated by `paper6_DRAT/tools/format_check.py --version {version}` from `draft_en_{version}.md` and "
         f"`draft_ko_{version}.md`. Rules: `JOURNAL_FORMAT_DRAT.md` and the CLAUDE.md submission checklist.", "",
         "## Summary", "", "| Check | EN | KO |", "|---|---|---|"]
    e, k = res["en"], res["ko"]
    L += [
        f"| Abstract words (<= 250), four labelled parts | {e['front']['abstract_words']} words, {yes(e['front']['abstract_ok'])} | {k['front']['abstract_words']} 어절, {yes(k['front']['abstract_ok'])} |",
        f"| Keywords (5-8) | {e['front']['keywords']}, {yes(e['front']['keywords_ok'])} | {k['front']['keywords']}, {yes(k['front']['keywords_ok'])} |",
        f"| Implications for Rehabilitation (2-4 bullets) | {e['front']['implications_bullets']}, {yes(e['front']['implications_ok'])} | {k['front']['implications_bullets']}, {yes(k['front']['implications_ok'])} |",
        f"| Main sections in order (Intro, M&M, Results, Discussion, Conclusion) | {yes(e['structure']['sections_present_in_order'])} | {yes(k['structure']['sections_present_in_order'])} |",
        f"| Tables = captions = cited, cited 1..N in order | {e['tables']['tables']} / {e['tables']['captions']} / {e['tables']['cited_distinct']}, {yes(e['tables']['ok'])} | {k['tables']['tables']} / {k['tables']['captions']} / {k['tables']['cited_distinct']}, {yes(k['tables']['ok'])} |",
        f"| Figure files = captions = alt texts = cited, cited 1..N in order | {e['figures']['files_tif']} / {e['figures']['captions']} / {e['figures']['alt_texts']} / {e['figures']['cited_distinct']}, {yes(e['figures']['ok'])} | {k['figures']['files_tif']} / {k['figures']['captions']} / {k['figures']['alt_texts']} / {k['figures']['cited_distinct']}, {yes(k['figures']['ok'])} |",
        f"| References = distinct citations, all cited, first appearance in order | {e['refs']['entries']} / {e['refs']['cited_distinct']}, {yes(e['refs']['ok'])} | {k['refs']['entries']} / {k['refs']['cited_distinct']}, {yes(k['refs']['ok'])} |",
        f"| Declarations present (disclosure, funding, generative AI, data, biography) | {yes(e['structure']['declarations_ok'])} | {yes(k['structure']['declarations_ok'])} |",
        f"| Version or date lines in the header | {len(e['front']['header_version_or_date_lines'])} | {len(k['front']['header_version_or_date_lines'])} |",
        f"| Word count stated | {e['word_count']} | {k['word_count']} |",
        f"| Same table / figure / reference numbering as EN | - | {yes(all(same.values()))} |",
    ]
    L += ["", "## Order of first citation", "",
          f"- Tables (EN): {e['tables']['first_citation_order']}; (KO): {k['tables']['first_citation_order']}",
          f"- Figures (EN): {e['figures']['first_citation_order']}; (KO): {k['figures']['first_citation_order']}",
          f"- References: EN first appearance in order = {e['refs']['first_appearance_in_order']}, uncited = {e['refs']['uncited']}, undefined = {e['refs']['undefined']}; "
          f"KO first appearance in order = {k['refs']['first_appearance_in_order']}, uncited = {k['refs']['uncited']}, undefined = {k['refs']['undefined']}",
          f"- Abstract headings (EN): {e['front']['abstract_labels']}"]
    L += ["", "## Figures", "", "| File | Pixels | dpi | Width at that dpi (mm) |", "|---|---|---|---|"]
    L += [f"| {d['file']} | {d['px'][0]} x {d['px'][1]} | {d['dpi'][0]} | {d['width_mm']} |" for d in dpi]
    L += [f"", f"Line art at 1200 dpi (DRAT): {yes(all(d['dpi'][0] >= 1200 for d in dpi))}. PNG copies of the same renders sit beside each TIFF."]
    L += ["", "## DOIs", "", f"DOIs in the English reference list: {len(ref_dois)}. Checked on 2026-11-29 (`tools/doi_checks_{version}.json`): "
          f"{sum(d.rstrip('.') in checked for d in ref_dois)}. Unchecked: {[d for d in ref_dois if d.rstrip('.') not in checked]}.", "",
          "| DOI | Resolution | Metadata compared |", "|---|---|---|"]
    L += [f"| {c['doi']} | {c['resolves']} | {c['metadata']} |" for c in dois["checks"]]
    L += ["", "Dropped as unverifiable or unnecessary:", ""] + [f"- {d['ref']}: {d['why']}" for d in dois["dropped"]]
    L += ["", "## Prose scan", "", "| File | Em dashes | 'not ... but' patterns | [AUTHOR TO CONFIRM] markers |", "|---|---:|---:|---:|"]
    L += [f"| {r['file']} | {r['em_dash']} | {r['not_X_but_Y']} | {r['author_to_confirm']} |" for r in prose]
    all_ok = all([e["front"]["abstract_ok"], e["front"]["keywords_ok"], e["front"]["implications_ok"],
                  e["structure"]["sections_present_in_order"], e["tables"]["ok"], e["figures"]["ok"], e["refs"]["ok"],
                  e["structure"]["declarations_ok"], not e["front"]["header_version_or_date_lines"],
                  k["tables"]["ok"], k["figures"]["ok"], k["refs"]["ok"], all(same.values()),
                  all(r["em_dash"] == 0 for r in prose), all(d["dpi"][0] >= 1200 for d in dpi)])
    L += ["", f"## Result: {'all scripted checks pass' if all_ok else 'one or more checks FAIL'}", ""]
    return "\n".join(L)


def main(argv: list[str]) -> int:
    default = json.loads((PAPER / "version.json").read_text(encoding="utf-8"))["version"]
    version = argv[argv.index("--version") + 1] if "--version" in argv else default
    out = PAPER / f"format_check_{version}.md"
    text = report(version)
    out.write_text(text, encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
