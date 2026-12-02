# Paper 4 투고 파일 (v3): Universal Access in the Information Society

투고 포털(SNAPP)에 올릴 파일만 모았습니다. 원본은 `paper4_UAIS/draft_en_v3.md`, `paper4_UAIS/cover_letter_uais_v3.md`,
`paper4_UAIS/figures/Fig*_v3.*`입니다. 이전 투고 폴더(`paper4_UAIS/submission_v2/`, `paper4_UAIS/submission/`)는 그대로 두었습니다.

- 포털: https://submission.nature.com/new-submission/10209
- 논문 유형: Brief Report

## 업로드 대응

| 파일 | 포털 항목 | 비고 |
|---|---|---|
| `01_manuscript_UAIS_v3.docx` | Manuscript | 편집 가능한 Word. 그림 3개 포함, 필드 코드 0개 |
| `02_cover_letter_UAIS_v3.docx` | Cover letter | Paper 6(DRAT) 동시 투고를 밝히고, 미출간이라 원고에서 인용하지 않는다고 적음 |
| `figures/Fig1_v3.png`, `.pdf` | Figure 1 | 6000 px 폭, 1000 dpi(6 in), PDF는 벡터. v2와 픽셀 단위로 같음 |
| `figures/Fig2_v3.png`, `.pdf` | Figure 2 | 같음 |
| `figures/Fig3_v3.png`, `.pdf` | Figure 3 | 같음 |

형식 점검: `paper4_UAIS/format_check_v3.md` (초록 245단어 4개 부분, 키워드 6, 표 4 = 인용 4, 그림 3 = 인용 3, 참고문헌 4 = 인용 4 순서대로, em dash 0, 모두 통과).

## 포털 입력값

**Abstract.** 원고의 초록을 그대로 붙입니다(Purpose / Methods / Results / Conclusions).

**Keywords.** accessibility; blindness; non-aim scanning; fiducial markers; cosmetic ingredients; speech output

**Declarations.**
- Funding: None.
- Competing interests: No (원고 문구: The author declares no competing financial or non-financial interests.)
- Dual publication: No. 결과·자료·그림은 다른 곳에 발표되거나 심사 중이 아닙니다. 관련 원고(Paper 6)는 DRAT에 심사 중이지만 공유하는 결과가 없으며 커버레터에 밝혔습니다.
- Ethics / Consent: Not applicable.
- Data availability: https://github.com/yuyongkim/inconvenience-msds (원고 Declarations 문구 그대로)
- Author contributions: 원고 Declarations 문구 그대로
- Third party material: No.
- 교신 이메일: yuyongkim@gmail.com (소속은 연구를 수행한 University of Wisconsin-Madison 유지)

## 올리기 전에 확인할 것

1. 생성형 AI 사용 고지: 코드와 데이터 처리 스크립트에만 썼다고 적었습니다(Paper 6 v6과 같은 문구). 원고에 [AUTHOR TO CONFIRM]은 남아 있지 않습니다.
2. 같은 날 Paper 6(DRAT)을 먼저 올린 뒤 이 원고를 올립니다. 커버레터가 Paper 6을 "submitted"로 적고 있습니다.
3. UAIS 지침 페이지는 2026-12-02에 자동 열람이 막혀(로그인 리디렉션) 다시 읽지 못했습니다. `paper4_UAIS/JOURNAL_FORMAT_UAIS.md`의 규칙은 2026-07-03, 2026-11-29 열람 기록에서 가져왔습니다.

## v2와 달라진 점

- 자기인용 정리: 미출간 원고 두 편(Paper 6 submitted, Paper 3 in preparation)을 참고문헌에서 뺐습니다. 출간된 Paper 1만 남았습니다. 참고문헌은 6개에서 4개가 되었고 번호를 다시 매겼습니다.
- 어근 분해는 Paper 3 대신 프로젝트 저장소의 `pipeline/morphology.py`를 출처로 적었습니다.
- 교신 이메일을 yuyongkim@gmail.com으로 바꿨습니다.
- 생성형 AI 고지에 Paper 6과 같은 문구를 넣었습니다.
