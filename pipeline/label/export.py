"""Write the print package for one record: die SVGs, proof SVGs, PDF, BRF, JSON.

Output layout, one directory per record:

    <out>/<record_id>/
        <lang>_die.svg      dots only, spot colour, true scale (to the die maker)
        <lang>_proof.svg    dots + empty positions + text, for review
        <lang>.brf          North American braille ASCII, for an embosser
        <lang>.txt          Unicode braille
        sheet.pdf           all languages on A4 at 100% scale
        report.json         every FieldResult, flags included
"""

from __future__ import annotations

import json
from pathlib import Path

from pipeline.embosser import unicode_to_brf
from pipeline.label import geometry, render_pdf, render_svg
from pipeline.label.transcribe import FieldResult


def export_record(record: dict, results: list[FieldResult], out_dir: Path,
                  spec: geometry.DotSpec | None = None) -> Path:
    spec = spec or geometry.get_spec()
    target = out_dir / record["id"]
    target.mkdir(parents=True, exist_ok=True)
    face = record.get("face")
    blocks = []
    for r in results:
        caption = [f"[{r.lang}] {r.text}", f"{r.cells} cells, {len(r.lines)} line(s), "
                   f"roundtrip {'ok' if r.roundtrip_ok else 'FAILED'}"]
        (target / f"{r.lang}_die.svg").write_text(
            render_svg.render(r.lines, spec, mode="die", title=f"{record['id']} {r.lang}"), encoding="utf-8")
        (target / f"{r.lang}_proof.svg").write_text(
            render_svg.render(r.lines, spec, mode="proof", caption=caption,
                              title=f"{record['id']} {r.lang} proof"), encoding="utf-8")
        (target / f"{r.lang}.txt").write_text("\n".join(r.lines) + "\n", encoding="utf-8")
        (target / f"{r.lang}.brf").write_text(
            unicode_to_brf("\n".join(r.lines), cells_per_line=max(len(x) for x in r.lines) or 1),
            encoding="ascii", errors="replace")
        blocks.append({"lang": r.lang, "text": r.text, "lines": r.lines, "flags": r.flags,
                       "face": (face["width_mm"], face["height_mm"]) if face else None})
    render_pdf.render_sheet(target / "sheet.pdf", f"{record['id']}: braille fields", blocks, spec)
    (target / "report.json").write_text(
        json.dumps({"record": record, "spec": spec.name, "fields": [r.to_dict() for r in results]},
                   ensure_ascii=False, indent=2), encoding="utf-8")
    return target
