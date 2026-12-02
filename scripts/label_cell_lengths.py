"""Paper 6 figure data: how many braille cells each label term needs, as counts only.

Encodes every term of the label vocabulary in every production code, as
scripts/label_pilot_eval.py does, and writes the length histogram per domain
and code. Only counts leave this script, so the KCIA cosmetic entries, which
the per-term results file omits, can be shown alongside the public domains.
The medians must equal `cells_median` in results/label/pilot_v3.json; the
script stops if they do not.

    PYTHONIOENCODING=utf-8 python scripts/label_cell_lengths.py
"""

from __future__ import annotations

import json
import sys
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from pipeline.label.domains import load_all  # noqa: E402
from pipeline.label.languages import available, get_language, languages  # noqa: E402

PILOT = PROJECT_ROOT / "results" / "label" / "pilot_v3.json"
OUT = PROJECT_ROOT / "results" / "label" / "cell_lengths_v3.json"


def lengths() -> dict[str, dict[str, list[int]]]:
    codes = [lang.code for lang in languages("production") if available(lang)]
    out: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    for entry in load_all():
        for code in codes:
            text = entry.texts.get(code)
            if text:
                out[entry.domain][code].append(len(get_language(code).encode(text).braille))
    return out


def check_against_pilot(cells: dict[str, dict[str, list[int]]]) -> None:
    vocab = json.loads(PILOT.read_text(encoding="utf-8"))["vocabulary"]
    for domain, per in cells.items():
        for code, values in per.items():
            want = vocab[domain][code]
            got = (len(values), median(values), max(values))
            if got != (want["n"], want["cells_median"], want["cells_max"]):
                raise SystemExit(f"{domain}/{code}: {got} differs from pilot_v3 {want['n'], want['cells_median'], want['cells_max']}")


def main() -> int:
    cells = lengths()
    check_against_pilot(cells)
    result = {
        "note": "Braille cells per term, counted per domain and code; same encoders and vocabulary as pilot_v3.json. Counts only.",
        "source": "results/label/pilot_v3.json",
        "histogram": {d: {c: {str(k): v for k, v in sorted(Counter(vals).items())} for c, vals in per.items()}
                      for d, per in sorted(cells.items())},
    }
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
    print("wrote", OUT.relative_to(PROJECT_ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
