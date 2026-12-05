# Paper 4 투고 파일 (v6): Universal Access in the Information Society

투고 포털(SNAPP)에 올릴 파일만 모았습니다. 원본은 `paper4_UAIS/draft_en_v6.md`, `paper4_UAIS/cover_letter_uais_v6.md`,
`paper4_UAIS/figures/Fig*_v6.*`입니다. 이전 투고 폴더(`paper4_UAIS/submission_v5/`, `submission_v4/`, `submission_v3/`, `submission_v2/`, `submission/`)는 그대로 두었습니다.

- 포털: https://submission.nature.com/new-submission/10209
- 논문 유형: Brief Report

## 업로드 대응

| 파일 | 포털 항목 | 비고 |
|---|---|---|
| `01_manuscript_UAIS_v6.docx` | Manuscript | 편집 가능한 Word. 그림 4개, 표 6개 포함, 필드 코드 0개 |
| `02_cover_letter_UAIS_v6.docx` | Cover letter | Paper 6(DRAT) 동시 투고를 밝히고, 미출간이라 원고에서 인용하지 않는다고 적음 |
| `figures/Fig1_v6.png`, `.pdf` | Figure 1 | 합성 장면 예시 8개와 검출 결과. 6000 px 폭, 1000 dpi |
| `figures/Fig2_v6.png`, `.pdf` | Figure 2 | |
| `figures/Fig3_v6.png`, `.pdf` | Figure 3 | |
| `figures/Fig4_v6.png`, `.pdf` | Figure 4 | 그림 1-4는 v5와 픽셀 단위로 같음 |

형식 점검: `paper4_UAIS/format_check_v6.md` (초록 250단어 4개 부분, 키워드 6, 표 6 = 인용 6, 그림 4 = 인용 4, 참고문헌 22 = 인용 22 순서대로, em dash 0, 국문 번호 일치, 모두 통과).

## 포털 입력값

**Abstract.** 원고의 초록을 그대로 붙입니다(Purpose / Methods / Results / Conclusions).

**Keywords.** accessibility; blindness; non-aim scanning; fiducial markers; cosmetic ingredients; speech output

**Declarations.**
- Funding: None.
- Competing interests: No (원고 문구: The author declares no competing financial or non-financial interests.)
- Dual publication: No. 결과·자료·그림은 다른 곳에 발표되거나 심사 중이 아닙니다. 관련 원고(Paper 6)는 DRAT에 심사 중이지만 공유하는 결과가 없으며 커버레터에 밝혔습니다.
- Ethics / Consent: Not applicable.
- Data availability: https://github.com/yuyongkim/inconvenience-msds (원고 Declarations 문구 그대로). 제품 성분표 데이터셋은 `paper4_UAIS/dataset/`, ODbL 1.0. **투고 전에 이 폴더를 커밋·푸시해야 원고 문구와 저장소가 맞습니다.**
- Author contributions: 원고 Declarations 문구 그대로
- Third party material: No.
- 교신 이메일: yuyongkim@gmail.com (소속은 연구를 수행한 University of Wisconsin-Madison 유지)

## 올리기 전에 확인할 것

1. 생성형 AI 사용 고지: 코드와 데이터 처리 스크립트에만 썼다고 적었습니다(Paper 6과 같은 문구). 원고에 [AUTHOR TO CONFIRM]은 남아 있지 않습니다.
2. Paper 6(DRAT)은 2026-12-02에 투고되었습니다(Submission ID 262316100). 커버레터의 "submitted"는 사실과 맞습니다.
3. UAIS 지침 페이지는 2026-12-02에 자동 열람이 막혀(로그인 리디렉션) 다시 읽지 못했습니다. `paper4_UAIS/JOURNAL_FORMAT_UAIS.md`의 규칙은 2026-07-03, 2026-11-29 열람 기록에서 가져왔습니다.

## v5와 달라진 점

- 새 3.5절과 표 6: Open Beauty Facts 실제 제품 성분표 12,928건으로 요약기를 평가. 알레르겐 재현율 88.5% → 94.2%(수정 전후), 알리지 않고 성분을 빠뜨린 성분표 299 → 0.
- 요약기 코드 수정(`pipeline/ingredient_summary.py`): 쉼표 외 구분 기호, 각주 표시, 괄호·숫자·하이픈 표기 차이, 50개 이상 성분표의 상위 성분 누락. 테스트 50개 통과(새 `tests/test_ingredient_summary.py` 10개 포함).
- 참고문헌 [22] Open Beauty Facts 추가(21 → 22). 초록·서론 1.3·결론·한계·데이터 공개·코드 공개 문구 갱신.
- 커버레터에 실제 데이터 평가 문단 추가.
- 데이터셋: `paper4_UAIS/dataset/README_v2.md`.

## v4와 달라진 점 (v5 기준)

- 새 표 1: 예시 성분표(12개, 설명용으로 구성, 실제 제품 아님)에 대한 요약기 출력. 영문·한글 표기, 함량 구간, 알레르겐 표시, 어근, 음성 요약 문장(영문 번역)까지 보임. `paper4_UAIS/tools/example_summary.py`로 다시 만들 수 있음.
- 새 그림 1: 합성 장면 8개(평면 60°, 넓은 단지 30°·45°, 세럼 병 15°·30°, 립밤 15°, 하이라이트 정점 130·210)와 검출 결과. `paper4_UAIS/figures/src/gen_fig_scenes.py`.
- 표 2-5 캡션을 표만 보고 읽히도록 다시 씀(조건, 단위, 시행 수).
- 기존 표 1-4는 2-5로, 그림 1-3은 2-4로 번호 이동.
- 요약기 코드 수정: `/`를 구분자로 써서 "Caprylic/Capric Triglyceride"를 두 성분으로 세던 오류를 고침(`pipeline/ingredient_summary.py`). 테스트 40개 통과.
- 어근 서술을 사실대로 고침: 어근은 성분별 데이터로 제공하고 음성 요약에는 넣지 않음. 예시에서 어근을 찾은 비율(영문 3/12, 한글 1/12)을 한계에 적음.

## v3와 달라진 점

- 서론을 1.1-1.3으로 나눠 선행 연구를 넣었습니다: 맹인의 카메라 조준(Tekin·Coughlan, Manduchi·Coughlan CHI '14), 맹인 촬영 품질(VizWiz, Chiu 등), 찾히도록 설계된 코드(색 표적, Sáez 등 2020, NaviLens, Accessible QR, TGV), 소비자 인터뷰(Thadikaran·Singh).
- v3의 "포장 위 QR은 시각장애 소비자에게 작동한 적이 없다"는 단정을 지웠습니다. Accessible QR처럼 멀리서 찾히는 QR 변형이 있기 때문입니다.
- EU 알레르겐: 규정 2023/1545(기존 24종 + 56종 추가, 2026-07-31 적용)를 넣고, 요약기가 56종을 아직 다루지 않는다고 한계에 적었습니다.
- 3.1절에 곡면 마커 선행 연구(CylinderTag, Thakur 등 프리프린트) 비교, 4절에 Accessible QR의 URL 적재 비교, 한계에 상용 코드 미측정을 추가했습니다.
- 참고문헌 4개에서 21개. 검증 기록: `paper4_UAIS/evidence/reference_checks_v4.json`.
- 커버레터: QR 단정 문장과 NaviLens "per deployment" 표현을 고치고, Note on prior art에 Accessible QR을 넣었습니다.
- 결과 수치, 표, 그림은 v3와 같습니다. 그림은 픽셀 단위로 같고 파일명만 `_v5`입니다.
