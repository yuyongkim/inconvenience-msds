# Paper 6 투고 파일 (v3): Disability and Rehabilitation: Assistive Technology

투고 포털에 올릴 파일만 모았습니다. 원본과 빌드 스크립트는 `paper6/`에 있고, 이 폴더의 파일은
`paper6/draft_en_v3.md`, `paper6/cover_letter_drat_v3.md`, `paper6/figures/*_v3.tif`에서 만들었습니다.

## 업로드 대응

| 파일 | 포털 항목 | 비고 |
|---|---|---|
| `01_manuscript_DRAT_v3.docx` | Manuscript (with author details) | 공개 심사 권장. 첫 쪽에 저자·소속·교신 정보, 초록, Implications for Rehabilitation, 본문, 선언문, 참고문헌, 그림 캡션, 대체 텍스트. 표 6개는 본문 안 |
| `02_cover_letter_DRAT_v3.docx` | Cover letter | |
| `figures/Fig1_pipeline_v3.tif` | Figure 1 | 1200 dpi, line art |
| `figures/Fig2_face_example_v3.tif` | Figure 2 | 1200 dpi |
| `figures/Fig3_fit_rates_v3.tif` | Figure 3 | 1200 dpi |
| `figures/Fig4_failure_buckets_v3.tif` | Figure 4 | 1200 dpi |

- 논문 유형: Research on products and devices (포털 선택지 이름은 투고 화면에서 확인)
- 형식 점검: `paper6/format_check_v3.md` (초록 242단어, 키워드 8개, 표 6 = 캡션 6 = 인용 6, 그림 4 = 캡션 4 = 인용 4, 참고문헌 44 = 인용 44, 모두 통과)
- 국문판(`paper6/draft_ko_v3.md`)은 투고 대상이 아니라 넣지 않았습니다.

## 올리기 전에 사장님이 확인할 것 (원고 안 [AUTHOR TO CONFIRM] 4곳)

1. Acknowledgements 문구
2. Declaration of generative AI use 문구 (원고와 커버레터 모두)
3. Data availability: `pipeline/label`, `scripts/label_*.py`, `results/label/`를 공개 저장소에 커밋하고 DOI가 있는 릴리스(Zenodo 등)를 만든 뒤 주소를 넣어야 합니다
4. Biographical note (200단어 이내)

그 밖에 첫 쪽의 소속(University of Wisconsin-Madison)과 교신 이메일(ykim288@wisc.edu)은 Paper 1에서
가져왔습니다. 현재 기준으로 맞는지 확인해 주십시오.

[AUTHOR TO CONFIRM] 표시를 지운 뒤에는 `paper6/src/`를 고쳐 v4로 다시 빌드하고 이 폴더를
`submission_v4/`로 새로 만듭니다. 이 폴더의 v3 파일은 덮어쓰지 않습니다.
