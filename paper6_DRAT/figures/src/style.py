"""Shared figure settings for Paper 6: fonts, sizes, greys, output writer.

Every figure script imports from here, so a font, a grey or the output
resolution is set once. DRAT asks for line art at 1200 dpi (TIFF accepted);
figures are written as PNG and LZW TIFF at that resolution.
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import font_manager  # noqa: E402
from PIL import Image  # noqa: E402

from numbering import FIGURE_NUMBER  # noqa: E402

PAPER_DIR = Path(__file__).resolve().parents[2]
PROJECT_ROOT = PAPER_DIR.parent
FIG_DIR = PAPER_DIR / "figures"
_VERSION_FILE = json.loads((PAPER_DIR / "version.json").read_text(encoding="utf-8"))
VERSION = _VERSION_FILE["version"]          # paper6_DRAT/version.json is the only place it is set
PILOT = PROJECT_ROOT / _VERSION_FILE["pilot"]
CELL_LENGTHS = PROJECT_ROOT / _VERSION_FILE["cell_lengths"]   # from v7

DPI = 1200
MM = 1 / 25.4                     # inches per millimetre
PAGE_WIDTH_MM = 170.0             # full text width used for every figure

FONT_FILES = ["C:/Windows/Fonts/malgun.ttf", "C:/Windows/Fonts/msgothic.ttc"]
FONT_FAMILY = ["Malgun Gothic", "MS Gothic"]   # Latin + Hangul first, kana/kanji fallback

INK = "#000000"
GREY_DARK = "#404040"
GREY_MID = "#808080"
GREY_LIGHT = "#BFBFBF"
GREY_FAINT = "#E6E6E6"

FONT_SIZE = 7.0
FONT_SIZE_SMALL = 6.0


def setup() -> None:
    for path in FONT_FILES:
        if Path(path).exists():
            font_manager.fontManager.addfont(path)
    plt.rcParams.update({
        "font.family": FONT_FAMILY,
        "font.size": FONT_SIZE,
        "axes.linewidth": 0.5,
        "axes.edgecolor": INK,
        "axes.labelcolor": INK,
        "xtick.color": INK,
        "ytick.color": INK,
        "xtick.major.width": 0.5,
        "ytick.major.width": 0.5,
        "lines.linewidth": 0.8,
        "svg.fonttype": "none",
        "pdf.fonttype": 42,
    })


def save(fig, name: str) -> list[Path]:
    """Write Fig<N>_<name>_<VERSION>.png and .tif at DPI, N from numbering.py; return the paths."""
    stem = f"Fig{FIGURE_NUMBER[name]}_{name}"
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    png = FIG_DIR / f"{stem}_{VERSION}.png"
    tif = FIG_DIR / f"{stem}_{VERSION}.tif"
    fig.savefig(png, dpi=DPI, facecolor="white")
    plt.close(fig)
    with Image.open(png) as im:
        im.convert("L").save(tif, compression="tiff_lzw", dpi=(DPI, DPI))
    return [png, tif]
