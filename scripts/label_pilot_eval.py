"""Paper 6 evaluation: regulated label vocabulary through every label braille code.

Four measurements, each written to results/label/:

1. Gold accuracy (Korean). The 2017 handbook's own print/braille examples
   (data/standards/ko_rule_examples_2017.json) scored for this encoder and for
   liblouis ko-g1 / ko-g2. This is the only place with an external answer key.
2. Vocabulary transcription. Every term in every available language: cells,
   round trip, Korean rule-checker violations, mixed-script share, flags.
3. Cross-implementation agreement (Korean). This encoder vs liblouis ko-g2 on
   the label vocabulary, with disagreements bucketed by what the term contains.
4. Fit. Share of terms that fit one line / two lines of reference package faces
   at the MFDS cosmetics grid, and the English contracted-vs-uncontracted saving.

Output versions (all kept in results/label/):
  v1  first run.
  v2  adds the resin identification codes the v1 packaging loader missed.
  v3  also fails any transcription whose output contains a character outside
      the braille block (v1/v2 let a copied-through "…" or "β" pass its round
      trip).

KCIA cosmetic entries are measured but never written out: the per-term file
excludes `publishable=False` entries, the summary carries only counts.

    python scripts/label_pilot_eval.py [--limit-per-domain N]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean, median

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from pipeline.label import geometry, louis_engine  # noqa: E402
from pipeline.label.domains import load_all  # noqa: E402
from pipeline.label.languages import available, get_language, languages  # noqa: E402
from pipeline.label.layout import wrap  # noqa: E402
from pipeline.label.validate import check  # noqa: E402

OUT_DIR = PROJECT_ROOT / "results" / "label"
GOLD = PROJECT_ROOT / "data" / "standards" / "ko_rule_examples_2017.json"
HANGUL = re.compile(r"[가-힣]")
LATIN = re.compile(r"[A-Za-z]")
DIGIT = re.compile(r"[0-9０-９]")

# Reference faces (width x height, mm): the small and medium carton faces of
# docs/research/notes_2026-11-29/industry_standards_tools.md, and a tube length.
FACES = {"carton_30ml_front": (35, 25), "carton_side_long": (110, 30), "carton_150ml_front": (60, 45)}


# Why a round trip failed, by the pattern in the source term. These buckets are
# what the paper reports; each names a cause found by reading failures, and
# anything they do not catch is counted as "other" rather than forced in.
_NUM_HYPHEN_HANGUL = re.compile(r"\d-\s?[가-힣]")
_ROMAN_PERIOD = re.compile(r"[A-Za-z]\.")
_ROMAN_HYPHEN_HANGUL = re.compile(r"[A-Za-z]-[가-힣]")
_MARKUP = re.compile(r"[<>\[\]¡…]|\.\.\.")
_HANGUL_ROMAN = re.compile(r"[가-힣][A-Za-z]")
_PERIOD_IN_WORD = re.compile(r"[가-힣]\.[가-힣]")


def failure_bucket(lang: str, text: str, flags: list[str], decoded: str = "",
                   unencoded: list[str] | None = None) -> str:
    if unencoded:
        return "unencoded_char"
    if lang == "ja":
        if any(f.startswith("unsupported_char") for f in flags):
            return "unsupported_punctuation"
        return "other"
    if lang in ("en", "es"):
        if _MARKUP.search(text):
            return "editorial_markup_backtranslation"
        if text.lower() == decoded.lower():
            return "capitalisation_backtranslation"
        return "other"
    if _NUM_HYPHEN_HANGUL.search(text):
        return "number_hyphen_hangul"
    if _ROMAN_HYPHEN_HANGUL.search(text):
        return "roman_hyphen_hangul"
    if _ROMAN_PERIOD.search(text):
        return "roman_period_merge"
    if _HANGUL_ROMAN.search(text):
        return "hangul_roman_adjacent"
    if _PERIOD_IN_WORD.search(text):
        return "period_without_space"
    return "other"


def _unsupported(row: dict) -> bool:
    return any(f.startswith("unsupported_char") for f in row["flags"])


def _rate(rows: list[dict]) -> float | None:
    return round(sum(r["roundtrip_ok"] for r in rows) / len(rows), 4) if rows else None


def script_class(text: str) -> str:
    kinds = [name for name, rx in (("hangul", HANGUL), ("latin", LATIN), ("digit", DIGIT)) if rx.search(text)]
    return "+".join(kinds) or "other"


# Rule prose such as "...는 ⠦ 과 ⠴ 으로 적는다" puts a particle on the same row
# as an inline symbol, which the extractor pairs as if it were an example.
# These particles are never examples in the handbook; they are dropped here
# rather than in the extractor so the raw extraction stays inspectable.
PROSE_PARTICLES = {"과", "와", "을", "를", "은", "는", "이", "가", "에서", "으로", "로", "약어"}


def gold_pairs() -> tuple[list[dict], str]:
    data = json.loads(GOLD.read_text(encoding="utf-8"))
    pairs = [p for p in data["pairs"] if not p["old_letters"]
             and p["print"] not in PROSE_PARTICLES
             and len(p["braille"]) >= len(HANGUL.findall(p["print"]))]
    return pairs, data["source"]


def gold_eval() -> dict:
    pairs, source = gold_pairs()
    data = {"source": source}
    systems = {"this_encoder": get_language("ko")}
    for code in ("ko-louis-g1", "ko-louis-g2"):
        lang = get_language(code)
        if available(lang):
            systems[code] = lang
    out = {"n_pairs": len(pairs), "source": data["source"], "systems": {}}
    for name, lang in systems.items():
        wrong = [p for p in pairs if lang.encode(p["print"]).braille != p["braille"]]
        by_clause = Counter(p["clause"] for p in wrong)
        out["systems"][name] = {
            "exact": len(pairs) - len(wrong),
            "exact_rate": round((len(pairs) - len(wrong)) / len(pairs), 4),
            "wrong_by_clause": dict(by_clause.most_common()),
            "wrong_examples": [{"clause": p["clause"], "print": p["print"], "gold": p["braille"],
                                "output": lang.encode(p["print"]).braille} for p in wrong[:40]],
        }
    return out


def vocab_eval(entries, langs, spec) -> tuple[list[dict], dict]:
    rows = []
    for entry in entries:
        for code in langs:
            text = entry.texts.get(code)
            if not text:
                continue
            lang = get_language(code)
            t = lang.encode(text)
            chk = check(lang, t.braille, t.expected_roundtrip)
            fits = {}
            for face, (w, h) in FACES.items():
                max_cells = geometry.cells_per_line(w, spec)
                max_lines = geometry.lines_per_face(h, spec)
                lay = wrap(text, lang, max_cells) if len(t.braille) > max_cells else None
                n_lines = lay.n_lines if lay else 1
                overflow = bool(lay and any(f.startswith("overflow") for f in lay.flags))
                fits[face] = (not overflow) and n_lines <= max_lines
            rows.append({
                "domain": entry.domain, "kind": entry.kind, "item_id": entry.item_id,
                "publishable": entry.publishable, "lang": code, "text": text,
                "braille": t.braille, "cells": len(t.braille), "script": script_class(text),
                "roundtrip_ok": chk.roundtrip_ok, "decoded": chk.decoded,
                "rule_violations": chk.rule_violations, "flags": t.flags, "fits": fits,
                "failure_bucket": None if chk.roundtrip_ok else failure_bucket(code, text, t.flags, chk.decoded, chk.unencoded),
            })
    summary: dict = defaultdict(dict)
    groups = defaultdict(list)
    for r in rows:
        groups[(r["domain"], r["lang"])].append(r)
    for (domain, code), rs in sorted(groups.items()):
        cells = [r["cells"] for r in rs]
        mixed = [r for r in rs if "+" in r["script"]]
        summary[domain][code] = {
            "n": len(rs),
            "roundtrip_ok_rate": round(sum(r["roundtrip_ok"] for r in rs) / len(rs), 4),
            "cells_mean": round(mean(cells), 1), "cells_median": median(cells), "cells_max": max(cells),
            "mixed_script_n": len(mixed),
            "mixed_script_roundtrip_ok_rate": round(sum(r["roundtrip_ok"] for r in mixed) / len(mixed), 4) if mixed else None,
            "rule_violation_terms": sum(1 for r in rs if r["rule_violations"]),
            "failure_buckets": dict(Counter(r["failure_bucket"] for r in rs if r["failure_bucket"])),
            # Round trip over terms whose every character has a cell in the code
            # (no unsupported_char flag): separates coverage gaps from errors.
            "roundtrip_ok_rate_supported": _rate([r for r in rs if not _unsupported(r)]),
            "n_supported": sum(1 for r in rs if not _unsupported(r)),
            "flagged_terms": sum(1 for r in rs if r["flags"]),
            "fit_rate": {face: round(sum(r["fits"][face] for r in rs) / len(rs), 4) for face in FACES},
        }
    return rows, summary


def agreement_eval(entries) -> dict:
    ours, theirs = get_language("ko"), get_language("ko-louis-g2")
    if not available(theirs):
        return {"skipped": "liblouis unavailable"}
    buckets = defaultdict(lambda: [0, 0])
    examples = defaultdict(list)
    for entry in entries:
        text = entry.texts.get("ko")
        if not text:
            continue
        a, b = ours.encode(text).braille, theirs.encode(text).braille
        key = f"{entry.domain}/{script_class(text)}"
        buckets[key][0] += 1
        if a != b:
            buckets[key][1] += 1
            if entry.publishable and len(examples[key]) < 5:
                examples[key].append({"text": text, "this_encoder": a, "liblouis_ko_g2": b,
                                      "this_decodes_to": ours.decode(a)})
    return {k: {"n": n, "disagree": d, "agree_rate": round(1 - d / n, 4), "examples": examples[k]}
            for k, (n, d) in sorted(buckets.items())}


def contraction_saving(entries) -> dict:
    g1, g2 = get_language("en"), get_language("en-g2")
    if not available(g2):
        return {"skipped": "liblouis unavailable"}
    by_domain = defaultdict(lambda: [0, 0])
    for entry in entries:
        text = entry.texts.get("en")
        if text:
            by_domain[entry.domain][0] += len(g1.encode(text).braille)
            by_domain[entry.domain][1] += len(g2.encode(text).braille)
    return {d: {"g1_cells": a, "g2_cells": b, "saving": round(1 - b / a, 4)} for d, (a, b) in by_domain.items()}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit-per-domain", type=int, default=0)
    args = parser.parse_args()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    spec = geometry.get_spec("kr_mfds_cosmetics_2026")

    entries = load_all()
    if args.limit_per_domain:
        seen = Counter()
        kept = []
        for e in entries:
            if seen[e.domain] < args.limit_per_domain:
                kept.append(e)
                seen[e.domain] += 1
        entries = kept
    langs = [lang.code for lang in languages("production") if available(lang)]

    gold = gold_eval()
    rows, summary = vocab_eval(entries, langs, spec)
    agreement = agreement_eval(entries)
    saving = contraction_saving(entries)

    result = {
        "liblouis_version": louis_engine.version() if louis_engine.available() else None,
        "spec": spec.name,
        "faces_mm": FACES,
        "cells_per_line": {f: geometry.cells_per_line(w, spec) for f, (w, h) in FACES.items()},
        "lines_per_face": {f: geometry.lines_per_face(h, spec) for f, (w, h) in FACES.items()},
        "entries_by_domain": dict(Counter(e.domain for e in entries)),
        "gold": gold,
        "vocabulary": summary,
        "agreement_ko_vs_liblouis_g2": agreement,
        "english_contraction_saving": saving,
    }
    (OUT_DIR / "pilot_v3.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    with (OUT_DIR / "pilot_terms_v3.jsonl").open("w", encoding="utf-8") as f:
        for r in rows:
            if r["publishable"]:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(json.dumps({k: result[k] for k in ("entries_by_domain", "cells_per_line", "lines_per_face")}, ensure_ascii=False))
    for name, s in gold["systems"].items():
        print(f"gold {name}: {s['exact']}/{gold['n_pairs']} ({s['exact_rate']:.1%})")
    for domain, per in summary.items():
        for code, s in per.items():
            print(f"{domain:<17}{code:<3} n={s['n']:<5} rt={s['roundtrip_ok_rate']:.1%} "
                  f"cells~{s['cells_median']} mixed={s['mixed_script_n']} viol={s['rule_violation_terms']} "
                  f"fit={s['fit_rate']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
