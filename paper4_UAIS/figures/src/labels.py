"""Figure text for Paper 4, one dictionary per language.

The English set is what the journal submission uses. It has no in-figure title
or corner note: UAIS wants captions as manuscript text, and the caption already
says the scenes are synthetic. The Korean set keeps the titles the v1 figures had,
so running a script without arguments still reproduces Fig1-3.png exactly.
"""

KO = {
    "angle": "카메라 축에서 벗어난 각도",
    "fig1_y": "마커 크기 (화면 폭 대비)",
    "fig1_title": "ArUco 검출률 (%), 조건당 {trials}회",
    "fig1_note": "합성 장면 · 상한값",
    "fig2_y": "마커 폭 / 용기 둘레",
    "fig2_rows": {0.0: "평면 (라벨 카드)", 0.10: "0.10 · 넓은 단지 지름 70mm",
                  0.20: "0.20 · 세럼 병 지름 30mm", 0.30: "0.30",
                  0.40: "0.40 · 립밤 지름 16mm", 0.50: "0.50"},
    "fig2_title": "원통면에서의 ArUco 검출률 (%), 마커 120px",
    "fig2_note": "합성 원통 · 정반사 미포함",
    "fig3_legend": "n={sh} (핵 {core:.1f}칸)",
    "fig3_panel": "마커 폭 / 둘레 = {wrap:.2f}",
    "fig3_x": "정반사 정점 밝기 (0–255)",
    "fig3_y": "검출률 (%)",
    "fig3_band": "조건에 따라\n갈리는 구간",
    "fig3_note": "합성 Blinn-Phong 하이라이트 · 정면 · 조건당 {trials}회 · 사진 아님",
}

EN = {
    "angle": "Off-axis angle",
    "fig1_y": "Marker size (share of frame width)",
    "fig1_title": None,
    "fig1_note": None,
    "fig2_y": "Marker width / circumference",
    "fig2_rows": {0.0: "flat (label card)", 0.10: "0.10 · wide jar, d = 70 mm",
                  0.20: "0.20 · serum bottle, d = 30 mm", 0.30: "0.30",
                  0.40: "0.40 · lip balm, d = 16 mm", 0.50: "0.50"},
    "fig2_title": None,
    "fig2_note": None,
    "fig3_legend": "n={sh} (core {core:.1f} cells)",
    "fig3_panel": "Marker width / circumference = {wrap:.2f}",
    "fig3_x": "Specular peak brightness (0-255)",
    "fig3_y": "Detection rate (%)",
    "fig3_band": None,  # the caption explains the shaded span
    "fig3_note": None,
}

LANGS = {"ko": KO, "en": EN}


def parse_args():
    """--lang ko|en and --suffix (e.g. _v2); defaults reproduce the v1 files."""
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", choices=sorted(LANGS), default="ko")
    ap.add_argument("--suffix", default="")
    a = ap.parse_args()
    return LANGS[a.lang], a.suffix
