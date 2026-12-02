"""Turn product records into print-ready braille packages.

    python scripts/label_print.py data/label/examples/*.json --out results/label/print
    python scripts/label_print.py my_product.json --langs ko en es --spec marburg_medium

Each record gets a folder with die SVGs (to the die maker or UV printer),
proof SVGs, an A4 sheet at true scale, BRF files and a JSON report. The exit
status is 1 if any field failed its round trip or does not fit its face, so the
script can gate an artwork release.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from pipeline.label import export, geometry  # noqa: E402
from pipeline.label.languages import languages  # noqa: E402
from pipeline.label.transcribe import transcribe_record  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("records", nargs="+", type=Path)
    parser.add_argument("--out", type=Path, default=PROJECT_ROOT / "results" / "label" / "print")
    parser.add_argument("--langs", nargs="+", default=[lang.code for lang in languages("production")])
    parser.add_argument("--spec", default=None, help="dot spec name in data/label/dot_specs.json")
    args = parser.parse_args()

    spec = geometry.get_spec(args.spec)
    problems = 0
    for path in args.records:
        record = json.loads(path.read_text(encoding="utf-8"))
        results = transcribe_record(record, args.langs, spec=spec)
        target = export.export_record(record, results, args.out, spec)
        for r in results:
            status = "ok" if (r.roundtrip_ok and r.fits) else "CHECK"
            problems += status != "ok"
            print(f"{record['id']:<28} {r.lang:<3} {r.cells:>3} cells {len(r.lines)} line(s) "
                  f"{status:<5} {r.text}  {' '.join(r.flags)}")
        print(f"  -> {target}")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
