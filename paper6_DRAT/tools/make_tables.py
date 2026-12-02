"""Print the Paper 6 result tables as Markdown, straight from the results file in paper6_DRAT/version.json.

The manuscript tables are pasted from this output so that no number is
retyped by hand. Run from the project root:

    PYTHONIOENCODING=utf-8 python paper6_DRAT/tools/make_tables.py > <scratch file>
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

PAPER = Path(__file__).resolve().parents[1]   # the paper folder, whatever it is named
ROOT = PAPER.parent
sys.path.insert(0, str(PAPER / "figures" / "src"))

import labels  # noqa: E402

VERSION_FILE = json.loads((PAPER / "version.json").read_text(encoding="utf-8"))
PILOT = ROOT / VERSION_FILE["pilot"]


def pct(x) -> str:
    return "n/a" if x is None else f"{100 * x:.1f}"


def pct_n(rate, n: int) -> str:
    """Rate stored to 4 decimals -> count -> percentage, so 0.0355 of 1,380 prints as 49/1380 = 3.6."""
    if rate is None or not n:
        return "n/a"
    return f"{100 * round(rate * n) / n:.1f}"


def rows(p: dict):
    v = p["vocabulary"]
    for d in labels.DOMAIN_ORDER:
        for lang in labels.LANG_ORDER:
            if d in v and lang in v[d]:
                yield d, lang, v[d][lang]


def gold_table(p: dict) -> str:
    g = p["gold"]
    out = ["| System | Exact matches | Rate (%) | Clauses with errors (count) |", "|---|---:|---:|---|"]
    names = {"this_encoder": "This encoder (after corrections)", "ko-louis-g2": "liblouis 3.39.0 ko-g2",
             "ko-louis-g1": "liblouis 3.39.0 ko-g1"}
    for key in ("this_encoder", "ko-louis-g2", "ko-louis-g1"):
        s = g["systems"][key]
        clauses = ", ".join(f"{c} ({n})" for c, n in list(s["wrong_by_clause"].items())[:6])
        more = len(s["wrong_by_clause"]) - 6
        if more > 0:
            clauses += f", {more} more"
        out.append(f"| {names[key]} | {s['exact']}/{g['n_pairs']} | {pct(s['exact_rate'])} | {clauses} |")
    return "\n".join(out)


def fit_table(p: dict) -> str:
    faces = labels.FACE_ORDER
    head = "| Domain | Code | n | Median cells | " + " | ".join(
        f"{p['faces_mm'][f][0]} x {p['faces_mm'][f][1]} mm (%)" for f in faces) + " |"
    out = [head, "|---|---|---:|---:|" + "---:|" * len(faces)]
    for d, lang, s in rows(p):
        out.append(f"| {labels.DOMAINS[d]} | {labels.LANGS[lang]} | {s['n']:,} | {s['cells_median']:g} | "
                   + " | ".join(pct_n(s["fit_rate"][f], s["n"]) for f in faces) + " |")
    return "\n".join(out)


def roundtrip_table(p: dict) -> str:
    out = ["| Domain | Code | n | Round trip (%) | Mixed-script n | Mixed-script round trip (%) | "
           "Terms with KO rule-checker findings | Terms with characters outside the braille block | Terms flagged |",
           "|---|---|---:|---:|---:|---:|---:|---:|---:|"]
    for d, lang, s in rows(p):
        rule = str(s["rule_violation_terms"]) if lang == "ko" else "n/a"
        out.append(f"| {labels.DOMAINS[d]} | {labels.LANGS[lang]} | {s['n']:,} | {pct_n(s['roundtrip_ok_rate'], s['n'])} | "
                   f"{s['mixed_script_n']:,} | {pct_n(s['mixed_script_roundtrip_ok_rate'], s['mixed_script_n'])} | {rule} | "
                   f"{s['failure_buckets'].get('unencoded_char', 0)} | {s['flagged_terms']} |")
    return "\n".join(out)


def agreement_table(p: dict) -> str:
    a = p["agreement_ko_vs_liblouis_g2"]
    classes = ["hangul", "hangul+digit", "hangul+latin", "hangul+latin+digit", "latin"]
    out = ["| Domain | Hangul only | Hangul + digits | Hangul + Latin | Hangul + Latin + digits | Latin only |",
           "|---|---:|---:|---:|---:|---:|"]
    for d in labels.DOMAIN_ORDER:
        cells = []
        for c in classes:
            s = a.get(f"{d}/{c}")
            cells.append("-" if not s else f"{pct(s['agree_rate'])} ({s['n'] - s['disagree']}/{s['n']})")
        out.append(f"| {labels.DOMAINS[d]} | " + " | ".join(cells) + " |")
    return "\n".join(out)


def totals(p: dict) -> str:
    n_terms = sum(s["n"] for _, _, s in rows(p))
    n_ko = sum(s["n"] for _, lang, s in rows(p) if lang == "ko")
    entries = sum(p["entries_by_domain"].values())
    sav = p["english_contraction_saving"]
    lines = [f"entries: {entries}", f"term-language pairs: {n_terms}", f"Korean terms: {n_ko}"]
    lines += [f"EN contraction saving {d}: {100 * s['saving']:.1f}% ({s['g1_cells']} -> {s['g2_cells']})"
              for d, s in sav.items()]
    return "\n".join(lines)


def main() -> None:
    p = json.loads(PILOT.read_text(encoding="utf-8"))
    for title, fn in (("GOLD", gold_table), ("FIT", fit_table), ("ROUNDTRIP", roundtrip_table),
                      ("AGREEMENT", agreement_table), ("TOTALS", totals)):
        print(f"## {title}\n{fn(p)}\n")


if __name__ == "__main__":
    main()
