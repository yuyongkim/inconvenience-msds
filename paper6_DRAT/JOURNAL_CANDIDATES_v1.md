# Paper 6 투고 저널 후보 비교 (v1)

- 작성일·확인일: 2026-11-29
- 대상 원고(가제): *Print-ready braille for regulated product labels: a multilingual (Korean/English/Spanish/Japanese-kana) pre-translation pipeline and benchmark across cosmetics, chemical consumer products, food, packaging and medicines*
- 원고 성격: 시스템 + 벤치마크 논문. 사용자 연구 없음. 규칙 위반 수, 왕복 복호화, liblouis 한국어 표와의 교차 구현 일치도, 혼합 문자열 정확도로 평가.
- 확인 방법: 각 저널 공식 사이트(출판사 페이지)를 직접 읽었습니다. 출판사 사이트 일부는 자동 요청을 막아 처음에는 로컬 Chrome 자동화로 읽었고, 이후에는 WebFetch·WebSearch만 사용했습니다. 공식 페이지에서 확인하지 못한 값은 **미확인**으로 적었습니다.

## 1. 결론

| 구분 | 저널 | 핵심 이유 |
|---|---|---|
| **1순위** | **Disability and Rehabilitation: Assistive Technology** (DRAT, Taylor & Francis) | 범위에 "product development and testing"이 명시되어 있고, 논문 유형에 "research on products and devices"가 따로 있습니다. 분량 제한이 없고 형식 자유 투고입니다. 사용자 평가가 거의 없는 점자 변환 시스템 논문이 2025-2026년에 실렸습니다. |
| **2순위** | **Packaging Technology and Science** (PTS, Wiley) | 범위에 "Packaging design methodology, testing methods, analysis, and quality control", 의약품·대량 소비재·화학물질 포장이 들어 있고, 독자층에 regulatory officers가 있습니다. 지표가 가장 높습니다(JIF 4.7). 다만 점자 논문 선례가 없고 desk reject 비율이 높을 것으로 보여, 실물 엠보싱·인쇄 시편 측정을 보강할 때 1순위로 올릴 만합니다. |
| 3순위 | ACM TACCESS | 접근성 분야 최상위 저널이지만 사용자 연구 없는 원고는 위험하고, 2026년부터 완전 OA로 바뀌어 APC가 듭니다. |
| 비추천 | UAIS (Springer) | 범위는 맞지만 같은 저자의 Paper 1이 이미 실렸고 Papers 2-5가 같은 저널을 겨냥하며, Paper 4와 내용이 겹칩니다. 4절에 따로 정리했습니다. |

## 2. 비교표

적합도는 10점 만점이며 제가 판단한 값입니다(범위 일치, 사용자 연구 없이 통과 가능성, 분량 여유, 비용, 시리즈와의 분리를 종합).

| 저널 | 범위 적합 | 사용자 연구 없는 시스템+벤치마크 | 논문 유형·분량 | OA·APC | 심사 속도(공식) | 지표(공식 페이지) | 적합도 |
|---|---|---|---|---|---|---|---|
| **DRAT** (T&F) | 높음. "product design", "information and communication technologies", "universal design", "policies and standards" 명시 | 가능성 높음. "product development and testing" 명시, 유형 "research on products and devices". 선례: Braille AI(2026, 교사 2명 기능 평가), 인도어 점자 전사 앱(2025, 단위 테스트 중심) | research articles, reviews, research on products and devices, case reports, perspective, protocol, letters. **분량 제한 없음** | Hybrid(Open Select). 비OA 게재는 무료. OA APC 금액 미확인(APC finder 미열람) | 첫 결정 평균 41일, 심사 후 첫 결정 69일, 수락→온라인 15일, 수락률 27% | JIF 2.1(2025), 5년 IF 3.3, CiteScore 5.6, SJR 0.749(Q1) | **8.5** |
| **PTS** (Wiley) | 중상. 포장 설계 방법론·품질관리·ergonomics·의약품/화학물질 포장. 점자 직접 선례는 Crossref 검색 0건 | 불확실. 재료·공정 논문 중심이라 소프트웨어만으로는 desk reject 위험. 실물 시편이 있으면 크게 좋아짐 | full-length ≤10,000 words, short communication ≤2,500 words(표·그림 3개) | Hybrid. 비OA 게재는 page charge 없음. OA APC 미확인 | 첫 결정 중앙값 5일(desk 판정 포함으로 보임), 수락률 19% | JIF 4.7, CiteScore 7.6 | **7.0** |
| **TACCESS** (ACM) | 높음. 접근성 컴퓨팅 전반 | 명시 규정은 없으나 accessibility 문헌 위치 설정을 강하게 요구. 사용자 연구 없으면 위험 | 11,000 words가 흔함(초과도 검토). 초록 150-200 words, 저자-연도 인용 | 2026-01-01부터 완전 OA. 2026 APC: 비회원 US$1,450, ACM/SIG 회원 1인 이상 US$950(저중소득국 할인 별도) | 3-4명 심사, major revision 최대 2회. 기간 미확인 | JIF 미확인(제3자 사이트 4.45는 공식 확인 못함) | 6.5 |
| UAIS (Springer) | 높음 | Paper 1은 Research 유형에서 desk reject 후 Brief Report로 게재(로컬 기록 `paper/피드백.md`) | 공식 페이지에 유형별 분량 제한 없음. 구조화 초록 150-250 words, 키워드 4-6 | Hybrid. APC 금액 미확인 | 첫 결정 중앙값 8일 | JIF 3.1(2025), 5년 IF 3.6 | 6.0 (시리즈 중복 감점) |
| IEEE Access | 중. 다분야 공학 | 가능. 시스템 논문 다수 | 페이지 제한 없음(20쪽 이하 권장) | 완전 OA, APC US$2,160 | 투고→게재 4-6주(공식 문구) | JIF 미확인(IEEE 공식 페이지 직접 열람 못함, 검색 결과상 2024 JCR 3.6) | 5.5 |
| Assistive Technology (RESNA, T&F) | 높음. 유형 "Product Development and Evaluation" 있음 | 가능 | **본문 ≤3,500 words**, 초록 200 words, 키워드 3-5. 이 원고에는 너무 짧음 | Hybrid. 비OA 무료 | 첫 결정 평균 41일, 심사 후 104일, 수락률 26% | JIF 2.7, CiteScore 6.0 | 5.5 |
| Applied Sciences (MDPI) | 중. 범용 응용과학 | 가능 | 제한 미확인 | 완전 OA, APC 미확인(공식 APC 페이지 403) | 첫 결정 16일, 수락→게재 3일 | JIF 2.9, CiteScore 6.1 | 5.0 |
| British Journal of Visual Impairment (SAGE) | 중상. 시각장애 전반, 실무자 독자 | 불확실. 최근 게재는 교육·심리 연구 위주 | 유형·분량 미확인(지침 페이지 접힘 섹션 미열람) | 구독형, double anonymized | 첫 결정 5일, 심사 72일, 수락률 29.6% | JIF 1.0 | 4.5 |
| Journal of Visual Impairment & Blindness (SAGE/AFB) | 중. 교육·재활 실무 중심 | 낮음 | **Article 2,500-5,000 words**, APA 7판, 그림은 흑백만 | 투고·게재료 없음 | 첫 결정 13일, 심사 80일, 수락률 31.2% | JIF 1.6 | 3.5 |
| Technology and Disability (SAGE, AAATE 공식지) | 중상 | 가능(proof-of-concept 게재 사례 있음) | 미확인 | 구독형, APC 별도, single anonymized | 미확인 | JIF 0.8 | 4.0 |
| International Journal of Human-Computer Studies (Elsevier) | 중. "Computers and accessibility" 포함 | **낮음**. "concrete solutions for concrete user audiences", 설계와 평가 요소를 요구 | 초록 ≤250 words, 키워드 1-7 | 구독 무료 또는 OA APC US$3,000 | 첫 결정 25일, 심사 후 116일, 수락까지 278일 | JIF 6.0, CiteScore 10.5 | 3.5 |

## 3. 저널별 메모

**DRAT**
- "Implications for Rehabilitation" 박스(2-4개 항목)가 필수입니다. 인프라 프레이밍(UN CRPD Art. 9, 장애인 정보 접근 동등성)을 이 박스로 짧게 전달할 수 있습니다.
- 심사 익명 여부를 저자가 고릅니다(double anonymous 또는 공개).
- Crossref 유사도 검사를 씁니다. Papers 1-5와 문장이 겹치지 않게 써야 합니다.
- 선례 두 편은 사용자 평가가 매우 작거나 단위 테스트 수준입니다. 그래도 점자 전문 교정사(점역사) 2-3명의 출력 검토 같은 작은 전문가 확인을 넣으면 심사 대응이 쉬워집니다(선택).

**PTS**
- 참고문헌은 AMA 양식, 본문 인용은 위첨자 번호입니다. Graphical TOC(그림 + 80단어 이하 요약)가 필수입니다.
- 독자가 포장 엔지니어·규제 담당자라서 Marburg Medium 도트 기하, 패키지 면 적합 분석, SVG/PDF 금형 출력이 이 저널에서 가장 잘 읽힙니다.
- 실물 시편(엠보싱 또는 UV 인쇄) 몇 개와 도트 높이·간격 측정이 없으면 "소프트웨어 논문"으로 보고 돌려보낼 가능성이 큽니다. 시편 측정을 추가할 수 있으면 1순위로 바꾸는 것을 권합니다.

**TACCESS**
- 인용이 저자-연도 방식([Nelson, 2004])입니다. 현재 시리즈의 번호 인용과 다릅니다.
- 접근성 문헌(ASSETS·TACCESS·CHI) 인용이 적으면 범위 밖으로 볼 수 있다고 지침에 적혀 있습니다.

**나머지**
- Assistive Technology는 범위가 좋지만 3,500 words 제한 때문에 다국어·다섯 도메인 벤치마크를 담기 어렵습니다.
- JVIB와 BJVI는 교육·실무 독자 중심이고, JVIB는 흑백 그림만 받습니다.
- IJHCS는 사용자 연구 없는 원고를 사실상 받지 않는 범위 문구를 씁니다.

## 4. UAIS 재투고 평가

**공식 지침에서 확인한 사항** (https://link.springer.com/journal/10209/submission-guidelines)
- 논문 유형: 지침 페이지에는 "Research articles and non-research articles (e.g. Opinion, Review, and Commentary articles)"만 나오고, 유형별 분량 제한은 없습니다. Original Article·Brief Report 구분은 투고 시스템에서 고르는 값이며, Brief Report 분량 제한도 공식 페이지에 없습니다(2026-07-03 Paper 1 점검 기록과 같음).
- 형식: LaTeX(Springer Nature 템플릿 `[iicol]`) 또는 Word, 번호 대괄호 인용, 구조화 초록 150-250 words, 키워드 4-6, 제목 3수준 이하, 단일 맹검.
- 중복·분할 정책: "A single study should not be split up into several parts to increase the quantity of submissions", 이를 여러 저널에 내거나 **한 저널에 시간을 두고 나눠 내는 것도** 금지합니다. 동시 투고 금지, 기존 작업 확장은 허용(공개 필요).
- 같은 저자의 여러 논문 수 제한 규정은 공식 페이지에 없습니다(미확인이 아니라 "규정 없음"으로 확인).
- 지표: JIF 3.1(2025), 5년 IF 3.6, 첫 결정 중앙값 8일, 다운로드 60.8만(2025).

**위험 요소**
1. **Paper 4와의 중복.** Paper 4(*Reading a Cosmetics Label Without Aiming: Open Fiducial Markers and Structured Ingredient Summaries Where Braille Does Not Fit*)는 화장품 라벨, 마커, 구조화 성분 요약을 다룹니다. Paper 6의 두 층 라벨 설계(짧은 점자 + 마커/QR 전체 성분)와 화장품 도메인이 겹칩니다. 같은 저널에 연달아 내면 편집장이 Springer의 "one journal over time" 분할 금지 조항을 적용할 여지가 있습니다.
2. **같은 인코더 반복.** Papers 1-3과 Paper 6이 모두 2017 한국 점자 규정 인코더를 씁니다. 같은 편집장(Paper 1 처리)이 계속 보게 됩니다.
3. **Original Article 선례.** Paper 1은 Research 유형으로 냈다가 desk reject 되고 편집장 제안으로 Brief Report로 다시 냈습니다(`paper/피드백.md` 133-135행). Paper 6은 분량상 Original Article이어야 하는데, 사용자 연구 없는 시스템 논문은 같은 판단을 받을 가능성이 있습니다.
4. **시리즈 몰림.** Papers 2-6이 모두 UAIS로 가면 한 저자가 1-2년 사이에 한 저널에 6편을 내는 셈이 됩니다. 규정 위반은 아니지만 편집 부담과 심사자 풀 중복이 커집니다.

**판단.** Paper 6은 UAIS가 아닌 저널(DRAT)로 보내는 쪽이 안전합니다. 어느 저널로 가든 Paper 4를 인용하고, 커버레터와 서론에서 Paper 6이 새로 더한 것(다국어 사전 점역, 실물 크기 인쇄용 출력, 패키지 면 적합, 교차 구현 벤치마크)을 분명히 적어야 합니다. UAIS로 꼭 낸다면 Paper 4 심사 결과가 나온 뒤 내고, 두 원고의 경계를 커버레터에 표로 적는 것을 권합니다.

## 5. 투고 전 보강 권고 (1순위 DRAT 기준)

- 유형은 "research on products and devices"를 고르는 것을 권합니다(투고 포털에서 실제 선택지 이름 확인 필요).
- 사용자 연구가 없다는 점을 Limitations에 직접 적고, 후속 독자 연구 계획을 한 문단으로 둡니다.
- 가능하면 점역 전문가 2-3명의 출력 검토 또는 실물 시편 1-2종 측정을 추가합니다. 둘 다 PTS 전환 시에도 그대로 쓸 수 있습니다.
- 형식 세부는 `JOURNAL_FORMAT_DRAT.md`에 정리했습니다.

## 6. 출처 (모두 2026-11-29 열람)

| 저널 | URL |
|---|---|
| DRAT 투고 지침 | https://www.tandfonline.com/action/authorSubmission?show=instructions&journalCode=iidt20 |
| DRAT 범위·지표 | https://www.tandfonline.com/action/journalInformation?show=aimsScope&journalCode=iidt20 |
| DRAT 선례 | https://doi.org/10.1080/17483107.2026.2661309 , https://doi.org/10.1080/17483107.2025.2539439 |
| PTS 저자 지침 | https://onlinelibrary.wiley.com/page/journal/10991522/homepage/forauthors.html |
| PTS 개요·범위 | https://onlinelibrary.wiley.com/page/journal/10991522/homepage/productinformation.html |
| PTS 홈(지표) | https://onlinelibrary.wiley.com/journal/10991522 |
| TACCESS 지침 | https://dl.acm.org/journal/taccess/author-guidelines |
| TACCESS OA·APC | https://dl.acm.org/journal/taccess/open-access |
| UAIS 지침 | https://link.springer.com/journal/10209/submission-guidelines |
| UAIS 홈(지표) | https://link.springer.com/journal/10209 |
| IEEE Access APC | https://ieeeaccess.ieee.org/about-ieee-access/article-processing-charges/ |
| Assistive Technology 지침·범위 | https://www.tandfonline.com/action/authorSubmission?show=instructions&journalCode=uaty20 , https://www.tandfonline.com/action/journalInformation?show=aimsScope&journalCode=uaty20 |
| Applied Sciences 지침 | https://www.mdpi.com/journal/applsci/instructions |
| BJVI | https://journals.sagepub.com/author-instructions/JVI , https://journals.sagepub.com/metrics/jvi |
| JVIB | https://journals.sagepub.com/author-instructions/JVB , https://journals.sagepub.com/metrics/jvb |
| Technology and Disability | https://journals.sagepub.com/author-instructions/TAD , https://journals.sagepub.com/metrics/tad |
| IJHCS | https://www.sciencedirect.com/journal/international-journal-of-human-computer-studies/publish/guide-for-authors , https://www.sciencedirect.com/journal/international-journal-of-human-computer-studies |
| 점자 선례 검색 | Crossref API(journal ISSN별 "braille" 검색): PTS 0건, TACCESS 0건, IJHCS 0건, DRAT 10건, AT 6건, TAD 3건, UAIS 5건 |

## 7. 미확인 항목

- DRAT, PTS, UAIS, Applied Sciences의 OA APC 금액
- TACCESS, IEEE Access의 공식 JIF
- PTS의 심사 방식(단일/이중 맹검)
- BJVI, Technology and Disability의 논문 유형·분량(지침 페이지 접힘 섹션을 읽지 못함)
- Papers 2-5의 실제 UAIS 투고 상태(로컬 커버레터만 확인)
