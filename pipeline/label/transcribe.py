"""One product record -> every on-pack braille field, laid out and checked.

This is the step an SME's artwork file calls: record in, a list of field
results out, each carrying the braille, the lines it occupies on the given
face, whether it decodes back, and every flag raised on the way. Nothing here
writes files; `pipeline.label.export` does that from these results.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field

from pipeline.label import compose, geometry, layout, validate
from pipeline.label.languages import Language, available, get_language


@dataclass
class FieldResult:
    record_id: str
    lang: str
    text: str
    braille: str
    cells: int
    lines: list[str]
    fits: bool
    roundtrip_ok: bool
    decoded: str
    rule_violations: dict[str, int] = field(default_factory=dict)
    flags: list[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return asdict(self)


def transcribe_text(text: str, lang: Language, *, record_id: str = "",
                    face: tuple[float, float] | None = None,
                    spec: geometry.DotSpec | None = None) -> FieldResult:
    spec = spec or geometry.get_spec()
    t = lang.encode(text)
    flags = list(t.flags)
    if face:
        max_cells = geometry.cells_per_line(face[0], spec)
        max_lines = geometry.lines_per_face(face[1], spec)
        lay = layout.wrap(text, lang, max_cells)
        flags += lay.flags
        fits = lay.n_lines <= max_lines and not any(f.startswith("overflow") for f in lay.flags)
        if lay.n_lines > max_lines:
            flags.append(f"too_many_lines:{lay.n_lines}>{max_lines}")
        lines = lay.lines
    else:
        lines, fits = [t.braille], True
    chk = validate.check(lang, t.braille, t.expected_roundtrip)
    return FieldResult(record_id, lang.code, text, t.braille, len(t.braille), lines, fits,
                       chk.roundtrip_ok, chk.decoded, chk.rule_violations, flags)


def transcribe_record(record: dict, langs: list[str], *,
                      spec: geometry.DotSpec | None = None) -> list[FieldResult]:
    face = record.get("face")
    face_dims = (face["width_mm"], face["height_mm"]) if face else None
    results = []
    for code in langs:
        lang = get_language(code)
        if not available(lang):
            continue
        text = compose.tier1_text(record, code)
        if text:
            results.append(transcribe_text(text, lang, record_id=record["id"], face=face_dims, spec=spec))
    return results
