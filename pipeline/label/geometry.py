"""How many braille cells and lines a package face holds.

A cell is inked over one dot pitch plus one dot diameter across (two dot
columns) and two dot pitches plus one diameter down (three dot rows). For a
line of n cells the inked width is (n - 1) * cell_pitch + cell_width, so a face
of usable width W holds the largest n with that width <= W. Height works the
same way with line_pitch and cell_height. Usable size is the face less a
clearance margin on each side (data/label/dot_specs.json).
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
SPECS_PATH = PROJECT_ROOT / "data" / "label" / "dot_specs.json"


@dataclass(frozen=True)
class DotSpec:
    name: str
    label: str
    dot_pitch: float
    cell_pitch: float
    line_pitch: float
    dot_diameter: float
    target_dot_height: float

    @property
    def cell_width(self) -> float:
        return self.dot_pitch + self.dot_diameter

    @property
    def cell_height(self) -> float:
        return 2 * self.dot_pitch + self.dot_diameter


@lru_cache(maxsize=1)
def _data() -> dict:
    return json.loads(SPECS_PATH.read_text(encoding="utf-8"))


def get_spec(name: str | None = None) -> DotSpec:
    data = _data()
    name = name or data["default"]
    s = data["specs"][name]
    return DotSpec(name, s["label"], s["dot_pitch"], s["cell_pitch"], s["line_pitch"],
                   s["dot_diameter"], s["target_dot_height"])


def face_margin() -> float:
    return _data()["face_margin_mm"]


def cells_per_line(face_width_mm: float, spec: DotSpec, margin_mm: float | None = None) -> int:
    margin = face_margin() if margin_mm is None else margin_mm
    usable = face_width_mm - 2 * margin
    if usable < spec.cell_width:
        return 0
    return int((usable - spec.cell_width) // spec.cell_pitch) + 1


def lines_per_face(face_height_mm: float, spec: DotSpec, margin_mm: float | None = None) -> int:
    margin = face_margin() if margin_mm is None else margin_mm
    usable = face_height_mm - 2 * margin
    if usable < spec.cell_height:
        return 0
    return int((usable - spec.cell_height) // spec.line_pitch) + 1


def block_size(n_cells: int, n_lines: int, spec: DotSpec) -> tuple[float, float]:
    """Inked width and height (mm) of a block of n_cells x n_lines."""
    if n_cells <= 0 or n_lines <= 0:
        return 0.0, 0.0
    return ((n_cells - 1) * spec.cell_pitch + spec.cell_width,
            (n_lines - 1) * spec.line_pitch + spec.cell_height)
