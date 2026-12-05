"""Run the ingredient summariser over the Open Beauty Facts corpus and score it.

Four measurements, each on the corpus built by `build_corpus.py`:

1. Allergen recall. The reference is a plain text search: one of the 26 EU
   labelled allergens counts as present when its name occurs in the raw
   ingredient text as a whole phrase, case ignored, hyphen and space treated
   alike, longer names matched first so that "hexyl cinnamal" is not also
   counted as "cinnamal". The summariser is scored against that. Each miss is
   put in one bin by what the parsed ingredient that holds the name looks like.
2. Spoken load: how many ingredient names the summary reads out against the
   full list, and how many it leaves out with or without saying so.
3. Root coverage: the share of distinct ingredient names for which
   `parse_list` returns at least one lexicon root.
4. Prevalence of the 26 allergens on real labels, from the reference search.

Usage:
    PYTHONIOENCODING=utf-8 python paper4_UAIS/dataset/evaluate_corpus.py \
        --corpus paper4_UAIS/dataset/obf_inci_corpus_v1.jsonl.gz \
        --out paper4_UAIS/dataset/corpus_eval_v1.json \
        --misses paper4_UAIS/dataset/allergen_misses_v1.csv --summariser v1

`--summariser v1` scores the frozen pre-fix copy in `_legacy/`; the default
scores the current pipeline module (corpus_eval_v2.json onward).
"""

from __future__ import annotations

import argparse
import csv
import gzip
import json
import re
import statistics
import sys
from collections import Counter
from pathlib import Path

import importlib.util  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
LEGACY = Path(__file__).resolve().parent / "_legacy" / "ingredient_summary_v1.py"

MAX_SPOKEN = 8   # summarize()'s default
HEAD_SPOKEN = 4  # summarize() reads at most four of the high-share names


def load_summariser(which: str):
    """`current` is pipeline/ingredient_summary.py; `v1` is the frozen copy scored
    in corpus_eval_v1.json, before the parsing fixes of 2026-12-05."""
    if which == "current":
        import pipeline.ingredient_summary as mod
        return mod
    spec = importlib.util.spec_from_file_location("ingredient_summary_v1", LEGACY)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod  # dataclasses look the module up by name
    spec.loader.exec_module(mod)
    return mod


def allergen_patterns(names) -> list[tuple[str, re.Pattern]]:
    pats = []
    for name in sorted(names, key=len, reverse=True):
        body = r"[\s\-]+".join(re.escape(w) for w in re.split(r"[\s\-]+", name))
        pats.append((name, re.compile(r"(?<![a-z0-9])" + body + r"(?![a-z0-9])", re.I)))
    return pats


def reference_allergens(text: str, pats) -> set[str]:
    found, masked = set(), text
    for name, pat in pats:
        if pat.search(masked):
            found.add(name)
            masked = pat.sub(" ", masked)
    return found


def miss_cause(items, name: str, pat: re.Pattern) -> tuple[str, str]:
    holder = next((i.name for i in items if pat.search(i.name)), None)
    if holder is None:
        return "not inside one parsed item", ""
    if re.sub(r"[\s\-]+", " ", holder.lower()).strip(" .") == re.sub(r"[\s\-]+", " ", name):
        return "hyphen or space variant", holder
    if re.search(r"[·•●|;\n]|\s[-–]\s", holder):
        return "list separated by a mark other than a comma", holder
    if re.search(r"\.\s*\S", holder) or re.search(r"\S\s*\.", holder.rstrip(".")):
        return "joined to a neighbour by a full stop", holder
    if re.search(r"[*°†‡¹²³#]", holder):
        return "footnote mark", holder
    if "(" in holder or ")" in holder or "[" in holder:
        return "parenthetical note", holder
    if re.search(r"\d", holder):
        return "number or percentage", holder
    return "other words in the item, no separator", holder


def spoken_load(mod, items) -> dict:
    if hasattr(mod, "plan_summary"):
        plan = mod.plan_summary(items, max_spoken=MAX_SPOKEN)
        return {"full": len(items), "read": len(plan.head) + len(plan.flagged) + len(plan.rest),
                "omitted_announced": plan.remaining, "omitted_unannounced": 0}
    # v1 logic, copied from its summarize().
    head = [i for i in items if i.share_band in ("most", "high")]
    flagged = [i for i in items if i.labelled_allergen]
    spoken_ids = {id(i) for i in head} | {id(i) for i in flagged}
    rest = [i for i in items if id(i) not in spoken_ids][:MAX_SPOKEN]
    announced = max(0, len(items) - len(spoken_ids) - len(rest))
    return {
        "full": len(items),
        "read": min(len(head), HEAD_SPOKEN) + len(flagged) + len(rest),
        "omitted_announced": announced,
        # summarize() takes head items past the fourth out of the "rest" pool but
        # never reads them, and the "remaining" count does not include them.
        "omitted_unannounced": max(0, len(head) - HEAD_SPOKEN),
    }


def pct(a: int, b: int) -> float:
    return round(100 * a / b, 1) if b else 0.0


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--corpus", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--misses", type=Path, required=True)
    ap.add_argument("--summariser", choices=("current", "v1"), default="current")
    a = ap.parse_args()

    mod = load_summariser(a.summariser)
    parse_list = mod.parse_list
    pats = allergen_patterns(mod.EU_LABELLED_ALLERGENS)
    pat_of = dict(pats)
    n = 0
    ref_total = hit = 0
    extra = Counter()
    causes = Counter()
    per_allergen = Counter()
    with_any = 0
    full, read, unannounced_lists = [], [], 0
    names_seen: dict[str, bool] = {}
    miss_rows = []

    with gzip.open(a.corpus, "rt", encoding="utf-8") as f:
        for line in f:
            rec = json.loads(line)
            text = rec["ingredients_text"]
            items = parse_list(text)
            n += 1

            ref = reference_allergens(text, pats)
            ours = {i.labelled_allergen for i in items if i.labelled_allergen}
            with_any += bool(ref)
            per_allergen.update(ref)
            ref_total += len(ref)
            hit += len(ref & ours)
            extra.update(ours - ref)
            for name in sorted(ref - ours):
                cause, holder = miss_cause(items, name, pat_of[name])
                causes[cause] += 1
                miss_rows.append({"code": rec["code"], "allergen": name, "cause": cause, "parsed_item": holder})

            load = spoken_load(mod, items)
            full.append(load["full"])
            read.append(load["read"])
            unannounced_lists += load["omitted_unannounced"] > 0

            for i in items:
                key = i.name.lower()
                if key not in names_seen:
                    names_seen[key] = bool(i.roots)

    with_roots = sum(names_seen.values())
    result = {
        "corpus": a.corpus.name,
        "summariser": a.summariser,
        "products": n,
        "allergen_recall": {
            "reference_mentions": ref_total,
            "flagged_by_summariser": hit,
            "recall_pct": pct(hit, ref_total),
            "flags_not_in_reference": sum(extra.values()),
            "misses_by_cause": dict(causes.most_common()),
        },
        "prevalence": {
            "products_with_any_pct": pct(with_any, n),
            "products_with_any": with_any,
            "top10": [[k, v, pct(v, n)] for k, v in per_allergen.most_common(10)],
        },
        "spoken_load": {
            "median_full": statistics.median(full),
            "median_read": statistics.median(read),
            "p90_full": sorted(full)[int(0.9 * n)],
            "p90_read": sorted(read)[int(0.9 * n)],
            "lists_with_unannounced_omission": unannounced_lists,
        },
        "root_coverage": {
            "distinct_names": len(names_seen),
            "with_root": with_roots,
            "pct": pct(with_roots, len(names_seen)),
        },
    }
    a.out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    with open(a.misses, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["code", "allergen", "cause", "parsed_item"])
        w.writeheader()
        w.writerows(miss_rows)
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
