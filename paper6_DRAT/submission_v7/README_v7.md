# Paper 6 투고 파일 (v7): Disability and Rehabilitation: Assistive Technology

투고 포털에 올릴 파일만 모았습니다. 원본과 빌드 스크립트는 `paper6_DRAT/`에 있고, 이 폴더의 파일은
`paper6_DRAT/draft_en_v7.md`, `paper6_DRAT/cover_letter_drat_v7.md`, `paper6_DRAT/figures/*_v7.tif`에서 만들었습니다.
이전 투고 폴더(`submission_v6/`, `submission_v5/`, `submission_v4/`, `submission_v3/`)는 그대로 두었습니다.
v6과 달라진 점: 그림 2개 추가(정책 격자, 용어 길이), 그림 번호 1-6으로 재배열, 데이터 공개 문장의 커밋 번호(1af6a9d).
원고 docx는 `paper6_DRAT/tools/build_docx.py`로 만들었습니다(그림을 본문에 배치). 그림 TIFF는 제작용으로 따로도 올립니다.

## 업로드 대응

| 파일 | 포털 항목 | 비고 |
|---|---|---|
| `01_manuscript_DRAT_v7.docx` | Manuscript (with author details) | 심사 유형은 "authors made known to the reviewers". 첫 쪽에 저자·소속·교신 정보, 초록, Implications for Rehabilitation, 본문, 선언문, 참고문헌 71개, 그림 6개를 본문 안, 처음 인용한 문단 바로 뒤에 넣고 캡션을 그림 아래에 둠. 대체 텍스트 6개는 끝에. 표 7개는 본문 안 |
| `02_cover_letter_DRAT_v7.docx` | Cover letter | UAIS 동시 투고(Paper 4)를 밝히고, 미출간이라 원고에서 인용하지 않는다고 적음 |
| `figures/Fig1_policy_v7.tif` | Figure 1 | 새 그림. 표 1을 관할 × 제품군 격자로, 의무가 강할수록 어둡게 |
| `figures/Fig2_pipeline_v7.tif` | Figure 2 | v6 Fig. 1과 픽셀 단위로 같음 |
| `figures/Fig3_face_example_v7.tif` | Figure 3 | v6 Fig. 2와 같음 |
| `figures/Fig4_term_lengths_v7.tif` | Figure 4 | 새 그림. 용어당 점자 칸 수 분포와 포장 면 수용량(8, 32, 34칸) |
| `figures/Fig5_fit_rates_v7.tif` | Figure 5 | v6 Fig. 3과 같음 |
| `figures/Fig6_failure_buckets_v7.tif` | Figure 6 | v6 Fig. 4와 같음 |

- 논문 유형: Research on products and devices (포털 선택지 이름은 투고 화면에서 확인)
- 형식 점검: `paper6_DRAT/format_check_v7.md` (초록 248단어, 키워드 8개, 표 7 = 캡션 7 = 인용 7, 그림 6 = 캡션 6 = 대체 텍스트 6 = 인용 6 첫 인용 순서, TIFF 1200 dpi, 참고문헌 71 = 인용 71 첫 인용 순서, em dash 0, 모두 통과)
- 국문판(`paper6_DRAT/draft_ko_v7.md`)은 투고 대상이 아니라 넣지 않았습니다.
- 교신 이메일: yuyongkim@gmail.com (소속은 연구를 수행한 University of Wisconsin-Madison 유지)
- 자기인용은 출간된 것만 남겼습니다: Paper 1(UAIS 2026)과 그 데이터셋. Paper 3(준비 중), Paper 4(UAIS 동시 투고)는 인용하지 않습니다.
- Paper 4 원고를 심사용 보조 자료로 올릴 칸이 포털에 있으면 `paper4_UAIS/submission_v3/01_manuscript_UAIS_v3.docx`를 함께 올립니다("not for publication" 표시).
- 올리는 순서: 같은 날 이 원고(DRAT)를 먼저, Paper 4(UAIS)를 다음에 올립니다. 두 커버레터가 서로를 "submitted"로 적고 있습니다.

## 저자 확인 항목 (모두 반영, 원고·커버레터에 [AUTHOR TO CONFIRM] 0개)

- Declaration of generative AI use: 코드와 데이터 처리 스크립트에만 썼다고 적었습니다(원고 초안 작성은 저자 결정으로 뺌). Paper 4 v3과 같은 문구입니다.
- Data availability: 원고는 커밋 1af6a9d(2026-12-02)를 가리킵니다. 라벨 파이프라인·결과(b382995)에 칸 수 집계와 새 그림 스크립트를 더한 커밋입니다. 투고 전에 이 커밋을 push해야 링크가 열립니다. DOI 릴리스(Zenodo 등)는 수정 단계에서 붙여도 됩니다.

- Acknowledgements는 저자 결정에 따라 넣지 않았습니다. 수정(revision) 단계에서 추가합니다.
- Biographical note는 Paper 1 IEEE 원고의 약력(`paper/archive/tex_source/main.tex`)을 가져와 마지막 문장만 이 원고에 맞췄습니다(110단어). "currently pursuing the M.S."는 12월 졸업 여부에 따라 수정 단계에서 바꿀 수 있습니다.

## v4에서 확인해 둘 사실 (원고에 표시는 없음)

- 국회 소위원회 회의록(2024-12-03, 2025-02-19)의 발언은 요약 열람에 근거하므로 원고에서 따옴표 없이 풀어 썼습니다. 직접 인용으로 바꾸려면 회의록 원문 쪽수를 대조해야 합니다.
- 검토보고서 7쪽 문장은 원문을 읽은 인용입니다(영문판은 저자 번역, 국문판은 원문).
- Hahn 등(약학회지 2024)의 저자명은 Crossref 등록 정보(로마자)로 확인했습니다. KCI 화면의 한글 이름은 보지 못했습니다.
- 인도 CDSCO 안은 언론 보도(Medical Dialogues)로만 확인했습니다.
- EU 의약품 지침 제74조는 이사회 1독회 입장(2026-09-28)이며 관보 게재 전입니다. 투고 직전에 게재 여부와 조문 번호를 다시 확인해야 합니다.
