"""Paper 4, example scenes: what the detector is shown in each condition.

Every number in the paper comes from synthetic scenes, so a reader should see
them. This renders one scene per condition with the same functions the sweeps
use (marker 120 px, blur and sensor noise from `marker_feasibility.degrade`),
runs the same detector on it, and prints the outcome under the crop. The
conditions are taken from cells the sweeps report as 12/12 or 0/12, so one
seed shows what all twelve did.

Usage:
    python paper4_UAIS/figures/src/gen_fig_scenes.py --lang en --stem Fig1_v5
    python paper4_UAIS/figures/src/gen_fig_scenes.py --lang ko --stem Fig1_ko_v5
"""
import argparse
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "paper3" / "figures" / "src"))
from figbase import BORDER, DPI_LINE, INK, PAGE_W, W_BOLD, save_to  # noqa: E402
from marker_cylinder import wrap_on_cylinder  # noqa: E402
from marker_feasibility import degrade, detect, place, render_marker, FRAME  # noqa: E402
from marker_specular import scene_with_highlight  # noqa: E402

TEXT = {
    "en": {"ok": "detected", "miss": "not detected",
           "panels": ["Flat, 60°", "Wide jar (0.10), 30°", "Wide jar (0.10), 45°", "Serum bottle (0.20), 15°",
                      "Serum bottle (0.20), 30°", "Lip balm (0.40), 15°", "Serum bottle, peak 130", "Serum bottle, peak 210"]},
    "ko": {"ok": "검출", "miss": "검출 실패",
           "panels": ["평면, 60°", "넓은 단지 (0.10), 30°", "넓은 단지 (0.10), 45°", "세럼 병 (0.20), 15°",
                      "세럼 병 (0.20), 30°", "립밤 (0.40), 15°", "세럼 병, 정점 130", "세럼 병, 정점 210"]},
}

# (kind, wrap, angle, specular peak). Each cell is 12/12 or 0/12 in the sweeps:
# Table 2 (flat, 60°), Table 3 (cylinder rows) and Table 5 (every condition holds
# at peak 130 and none at 210; shown with shininess 24, head-on).
CONDITIONS = [("flat", 0.0, 60, 0), ("cyl", 0.10, 30, 0), ("cyl", 0.10, 45, 0), ("cyl", 0.20, 15, 0),
              ("cyl", 0.20, 30, 0), ("cyl", 0.40, 15, 0), ("spec", 0.20, 0, 130), ("spec", 0.20, 0, 210)]
SHININESS = 24


def scene(kind: str, wrap: float, angle: float, peak: float, marker: np.ndarray) -> np.ndarray:
    if kind == "flat":
        return place(marker, FRAME, angle)
    if kind == "cyl":
        return wrap_on_cylinder(marker, wrap, angle)
    return scene_with_highlight(marker, wrap, angle, SHININESS, float(peak))


def crop(img: np.ndarray, half: int = 82) -> np.ndarray:
    h, w = img.shape
    return img[h // 2 - half: h // 2 + half, w // 2 - half: w // 2 + half]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", choices=sorted(TEXT), default="en")
    ap.add_argument("--stem", required=True)
    a = ap.parse_args()
    t = TEXT[a.lang]

    marker = render_marker(120)
    fig, axes = plt.subplots(2, 4, figsize=(PAGE_W, 3.5))
    fig.subplots_adjust(left=0.01, right=0.99, top=0.93, bottom=0.08, wspace=0.08, hspace=0.42)
    outcomes = []
    for ax, cond, title in zip(axes.flat, CONDITIONS, t["panels"]):
        img = degrade(scene(*cond, marker), np.random.default_rng(0))
        hit = detect(img)
        outcomes.append(hit)
        ax.imshow(crop(img), cmap="gray", vmin=0, vmax=255)
        ax.set_title(title, fontsize=6.6, color=INK, pad=3)
        ax.set_xticks([]), ax.set_yticks([])
        for s in ax.spines.values():
            s.set_color(BORDER)
        ax.text(0.5, -0.07, t["ok"] if hit else t["miss"], transform=ax.transAxes,
                ha="center", va="top", fontsize=6.8, weight=W_BOLD,
                color="#1F5FA8" if hit else "#B02020")
    save_to(fig, Path(__file__).resolve().parents[1], a.stem, DPI_LINE)
    print(a.stem, ["detected" if o else "missed" for o in outcomes])


if __name__ == "__main__":
    main()
