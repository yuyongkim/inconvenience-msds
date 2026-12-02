# 네 언어로 만드는 규제 제품 라벨용 인쇄 직전 점자: 화장품·화학제품·식품·의약품·포장재를 위한 규정 검사 파이프라인과 벤치마크

김유용 (Yuyong Kim)

University of Wisconsin-Madison, Madison, WI 53706, USA

교신저자: 김유용, yuyongkim@gmail.com, ORCID 0009-0006-4842-666X

논문 유형: Research on products and devices

단어 수: 4,231 (본문, 서론부터 결론까지, 표 제외, 국문 어절 기준)

## 초록

**목적:** 한국은 2025년 7월부터 화장품 라벨에 점자를 표시할 수 있게 했고 2026년 화장품 점자 가이드라인을 냈으며, 일부 의약품에는 점자가 의무다. 제조사는 점자 검수를 장벽으로 꼽고, 규제 라벨 어휘를 여러 점자 체계에 걸쳐 다룬 도구나 벤치마크는 발표된 것이 없다. 13개 관할의 정책을 비교한 뒤 그런 도구를 만들고 평가한다.

**재료 및 방법:** 공개 파이프라인이 제품 레코드에서 짧은 포장 표시 문구를 만들고, 한국어(2017 규정)·영어(통일영어점자 비약자)·스페인어·일본어 가나 점자로 옮기고, 규제기관의 점 격자로 포장면에 맞추고, 검사한 뒤 실물 크기 금형 파일을 쓴다. 국가 해설서 예시 284개를 채점하고, 다섯 규제 영역의 용어 12,351개에 대해 왕복 복원, 규정 검사기 지적, liblouis와의 일치도, 세 포장면 적합도를 측정했다.

**결과:** 외국의 점자 의무는 의약품에 한정되고, 화장품·식품 규정은 장려나 요청 시 의무에 그친다. 다섯 가지를 고친 뒤 한국어 인코더는 해설서 예시 284개 중 279개를 재현했다(98.2%, liblouis ko-g2 83.8%). 왕복 복원율은 61.7%에서 100%였다. 한국어 화학제품 실패 266건 중 137건은 숫자와 붙임표 뒤에 한글이 오는 경우였고, 그 음절의 첫 칸이 숫자로 읽힐 때 규정은 답하지 않는다. 35 × 25 mm 면에는 한국어 화장품 성분명의 3.6%가 들어갔다.

**결론:** 공개 구성요소로 다국어 인쇄 직전 라벨 점자를 만들 수 있다. 작은 면에는 명칭과 제품 유형이 들어가므로, 전체 성분·유해성 목록에는 점자가 아닌 두 번째 층이 필요하다. 점역사 검토와 사용자 평가가 남아 있다.

**주제어:** 점자; 제품 표시; 포장 접근성; 한국 점자; 자동 점역; 장애 정책; 화장품; 비교 정책

## 재활에 대한 시사점

- 작은 포장의 점자에는 제품명과 유형이 들어간다. 성분·유해성 목록은 점자 옆에 음성 또는 마커 층으로 제공해야 한다.
- 제조사는 제품 레코드 하나로 한국어·영어·스페인어·일본어의 규정 검사된 실물 크기 점자를 만들고, 표지 붙은 항목을 점역·교정사에게 넘길 수 있다.
- 규제기관과 옹호 단체는 점자를 읽지 않고도 교정쇄와 검사 보고서로 라벨 점자를 점검할 수 있다.
- 정책 입안자는 임의 표시와 의무 사이에서 외국에 이미 시행되거나 초안으로 나온 수단, 예컨대 면제를 곁들인 최소 점자 내용이나 요청 시 의무를 쓰고, 이를 공공 점역 도구로 뒷받침할 수 있다.

## 1. 서론

### 1.1 규제가 더 많은 제품 라벨로 넓어지다

정보에 대한 동등한 접근은 장애인권리협약 제9조에 따른 국가의 의무이고[1], 한국의 장애인차별금지법은 정보통신·의사소통에서의 편의제공 의무를 정한다(제21조)[2]. 이 연작의 첫 논문은 이 논리를 산업 화학물질 안전에 적용해 화학물질 48,966종의 물질안전보건자료를 한국어 점자로 공개했다[3]. 같은 논리가 다음으로 닿는 곳이 제품 라벨이고, 한국과 유럽의 규제기관은 이미 움직이기 시작했다.

2025년 7월 2일부터 화장품법은 제조사가 기재사항의 전부 또는 일부에 점자나 음성·수어영상변환용 코드를 병행 표시할 수 있게 했다[4]. 이 조항은 임의 규정이다. 2024년 9월 발의된 법안은 점자 의무화를 제안했으나, 국회는 보건복지위원회가 이 법안을 임의 문구를 유지한 위원회 대안에 반영하면서 2025년 3월 13일 폐기했다[5]. 식품의약품안전처(식약처)는 2026년 10월 20일 첫 화장품 점자 가이드라인을 냈다[6]. 이 가이드라인은 법적 구속력이 없다. 점 높이 0.4–0.9 mm(재질상 어려우면 0.2 mm 이상), 점 지름 1.5–1.6 mm, 점간 거리 2.3–2.5 mm, 재질에 따라 5.5 mm부터 6.9·7.3·7.6 mm까지의 자간 거리, 10.0 mm 이상의 줄간 거리, 모서리에서 4 mm 이상의 여백을 정한다. 제품명을 우선하고, 면이 좁으면 명칭 일부만 표시하게 하며, 한글 외에는 통일영어점자를 쓸 수 있게 하고, 시판 전 점자출판 시설이나 점역·교정사의 검수를 권장한다[6].

의약품은 더 앞서 있다. 2024년 7월 21일부터 약사법은 안전상비의약품과 식약처장이 정하는 의약품에 점자와 음성·수어영상변환용 코드 표시를 요구한다[7]. 식약처 표시 고시는 28개 연번을 지정하고, 제품명을 점자로 쓰게 하며, 면적이 좁으면 주성분 명칭과 함량 단위 같은 제품명 일부를 생략할 수 있게 하고, 같은 4 mm 모서리 여백을 정한다[8]. 유럽연합에서는 지침 2001/83/EC 제56a조가 의약품 명칭을 포장에 점자로 쓰도록 요구한다[9]. 집행위원회 지침은 Marburg Medium 셀 크기와 비약자 점자를 권하고, 약자는 10 ml 이하 포장에서만 허용한다[10]. CLP 규정은 지정된 유해성 분류에 속하는 물질·혼합물의 일반 소비자용 포장에 EN ISO 11683이 정한 돌출 삼각형, 즉 촉각 위험경고를 요구한다. 이 경고는 모양이며 점자 문구를 담지 않는다[11]. 유럽접근성법은 닫힌 목록의 제품·서비스를 대상으로 하며 화장품·식품·생활화학제품 포장에는 미치지 않는다[12].

스페인은 화장품·세정제·식품까지 닿는 규정을 준비하고 있다. TRIS 2026/0295/ES로 집행위원회에 통보된 왕령 초안은 매장 면적 1,000 m² 이상 매장이 고객 요청을 받으면 점자 라벨을 출력해 주도록 한다. 이 라벨에는 최소한 제품 유형과 상표, EU 식품법이 정한 알레르기 유발물질이 있으면 "a/i" 표시, 식품이면 소비기한이 들어간다. 이 최소 내용을 이미 점자로 표시한 제품은 면제된다[13]. 이탈리아의 상세의견으로 정지기간이 2026년 12월 15일까지 늘었고, 초안은 채택되지 않았다[13].

### 1.2 국제 정책 지형

표 1은 13개 관할의 점자 표시 정책을 네 제품군에 걸쳐 비교하고, 그림 1은 같은 비교를 격자로 보여 준다. 각 규정을 다섯 수단으로 나눴다. 제조사 포장에 대한 의무, 당사자가 요청하면 판매자나 약국이 접근 가능한 형식을 제공해야 하는 요청 시 의무, 법률상 장려, 임의 표준 또는 지침, 그리고 규정 없음이다. 표의 점자 의무는 모두 의약품에 관한 것이다. EU는 2005년부터 제품명 점자를 요구했고[9], 새 의약품 지침에 대한 2026년 9월 28일 이사회 1독회 입장은 점자 내용을 함량과 제형까지 넓힌다(제74조). 이 문안은 아직 관보에 실리지 않았다[14]. 영국은 EU 탈퇴 뒤에도 제품명 요건을 유지했다[15]. 브라질은 2009년부터 조제 의약품에 점자를 요구했고 지금은 RDC 768/2022가 이를 이어받았다[16]. 중국의 2023년 무장애환경건설법은 규제당국이 의약품에 점자를 포함한 접근 가능한 라벨을 요구하도록 하고, 화장품과 식품을 포함한 다른 상품에는 같은 형식을 장려한다(제37조)[17]. 인도 규제당국은 2025년 처음에는 자율로 하는 의약품 점자안을 의견수렴에 부쳤다[18].

의약품 밖에는 점자 의무가 없다. 대신 중간 수단이 늘었다. 브라질의 2015년 장애인포용법은 모든 공급자가 요청을 받으면 제품 정보를 접근 가능한 형식으로 제공하게 한다(제69조 제2항)[19]. 일본은 2024년 4월 1일 민간 사업자의 합리적 배려를 법적 의무로 바꿨다. 이 의무는 사안별로 작동하며 포장 표시를 정하지 않는다[20]. 임의 표준인 JIS S 0021 계열은 샴푸 용기의 홈 같은 촉각 표시를 표준화한다[21]. 미국 연방의 접근 가능한 처방 라벨 모범관행(2013)은 구속력이 없고[22], 회계감사원은 검토한 약국에서 접근 가능한 라벨이 처방의 1% 미만이며 의무 규정의 부재가 장벽 가운데 하나라고 보고했다[23]. 2024년부터 2026년까지 캘리포니아, 콜로라도, 미네소타, 워싱턴, 아이오와가 채택한 법과 규칙은 약국이 요청을 받으면 점자나 다른 접근 가능한 라벨을 주도록 한다[24-28]. 스페인 초안(1.1절)은 대형 매장에 요청 시 의무를 두고, 최소 내용을 이미 단 포장을 면제한다[13]. 프랑스 정부는 2021년 의회 답변에서 식품 표시는 EU 권한이므로 식품 점자를 강제할 수 없고 자율 이중 표시는 가능하다고 했다[29]. 집행위원회의 2026년 장애인 전략 보완문은 식품·화장품 같은 분야의 접근 가능한 표시를 촉진하겠다고 했으나 입법 제안은 붙이지 않았다[30]. 캐나다, 호주, 뉴질랜드에는 제품 점자 규정이 없다. 캐나다의 포장 관련 문서는 임의 조달 지침 하나이고[31], 호주의 2024년 의약품 표시 협의문은 점자를 언급하지 않았으며[32], 뉴질랜드는 접근성 일반법안을 보류했다[33].

**표 1.** 관할·제품군별 점자 표시 정책(2026년 11월 29일 기준). 의무: 포장에 점자(또는 표에 적은 법정 촉각 표시)가 있어야 함. 요청 시: 당사자가 요청하면 접근 가능한 형식을 제공할 법적 의무. 장려: 법률이 장려함. 임의: 의무 없이 허용·지침·표준. 없음: 조사한 출처에서 규정을 찾지 못함.

| 관할 | 의약품 | 화장품 | 식품 | 생활화학제품 | 주요 법적 근거(연도) |
|---|---|---|---|---|---|
| 한국 | 지정 품목과 안전상비의약품 의무(2024) | 임의, 가이드라인 있음(2025, 2026) | 임의(2023) | 점자 의무 없음 | 약사법 제59조의2; 화장품법 제10조③; 식품표시광고법 제4조의2 |
| EU | 의무, 제품명(2005); 이사회 입장에서 명칭·함량·제형(2026, 관보 미게재) | 없음 | 없음 | 촉각 경고 의무, 점자 아님 | 지침 2001/83/EC 제56a조; 새 지침 제74조; CLP 부속서 II 3.2 |
| 스페인 | EU 규정 | 요청 시, 초안(매장 출력 라벨, 최소 내용 표시 포장 면제) | 요청 시, 초안 | 요청 시, 초안(세제) | TRIS 2026/0295/ES, 미채택 |
| 영국 | 의무, 제품명 | 찾지 못함 | 찾지 못함 | 찾지 못함 | Human Medicines Regulations 2012 reg. 259 |
| 프랑스 | EU 규정 | 없음 | 없음(EU 권한, 2021 답변) | EU CLP | 서면질의 40924(2021) |
| 미국 | 제조사 규정 없음. 5개 주에서 약국 라벨 요청 시(2024-2026). 연방 모범관행(2013) | 찾지 못함 | 찾지 못함 | 찾지 못함 | FDASIA 제904조; 주 법률·규칙 |
| 캐나다 | 찾지 못함 | 찾지 못함 | 찾지 못함 | 찾지 못함 | 임의 조달 지침(2025) |
| 호주·뉴질랜드 | 찾지 못함 | 찾지 못함 | 찾지 못함 | 찾지 못함 | TGA 협의(2024); 뉴질랜드 법안 보류 |
| 일본 | 점자 규정 없음 | 임의 촉각 표준 | 임의 촉각 표준 | 임의 | 요청 시 합리적 배려 의무(2024); JIS S 0021 |
| 중국 | 법률이 규제당국에 요구 지시(2023) | 장려(2023) | 장려(2023) | 장려(2023) | 무장애환경건설법 제37조 |
| 브라질 | 의무, 조제 의약품(2009, 2023) | 요청 시(2015) | 요청 시(2015) | 요청 시(2015) | RDC 71/2009, RDC 768/2022; 법률 13.146/2015 제69조 §2 |
| 인도 | 초안, 처음에는 자율(2025) | 찾지 못함 | 찾지 못함 | 찾지 못함 | CDSCO 의견수렴 |

### 1.3 사례로 본 한국 국회 기록

한국의 2024년 화장품 법안은 국가 비교가 입법에 어떻게 들어갔는지 보여 준다. 의안 2204219는 화장품 포장의 점자·코드 표시를 의무로 하고 100만원 이하 과태료를 두려 했다[5]. 위원회 검토보고서에는 외국 입법례 절이 없었다. 외국에 관한 서술은 한 문장이다. "국내에서 생산·유통되는 화장품의 약 65%가 동시에 해외로 수출되고 있음을 고려할 때, 수출되는 제품에 한글점자를 표시할 경우 해외소비자의 혼선을 초래할 우려가 있고, 유럽·미국 등의 해외 국가에서도 화장품에 점자 및 음성·수어영상변환용 코드 등을 의무병기하도록 하는 규정은 두고 있지 않은바, 국제조화적인 관점에서 추가적인 검토가 필요할 것으로 생각됨"[34]. 같은 보고서의 정부 의견도 세계적으로 점자 표시 의무화 사례가 없다고 했다[34]. 소위원회에서 수석전문위원은 수출 논거를 되풀이했고[35], 2025년 2월에는 외국 사례를 묻는 질의에 식약처 국장이 의무화한 나라는 없으며 권장 규정이 있는지는 확인하지 않았다는 취지로 답했다[36]. 위원회는 이 법안을 임의 규정의 대안으로 대체했다[5].

표 1을 보면 첫 번째 주장은 화장품에 한해 맞다. 그러나 기록이 따져 볼 수 있었던 두 가지가 빠졌다. 그때 이미 시행되거나 공개된 중간 수단(2015년 브라질 요청 시 의무, 2023년 중국 법률상 장려, 2024년 8월 공개된 스페인 1차 초안)과, 2005년부터 외국에서 시행된 의약품 의무와 EU가 지금 넓히는 그 범위다. 두 번째 주장은 모든 출하분에 점자 층 하나가 붙는다고 전제한다. 점자는 인쇄 문자처럼 시장을 따라 바꿀 수 있다. 집행위원회 지침은 다국어 포장에 언어마다 의약품 명칭 점자를 넣으라고 하고[10], 스페인 초안은 최소한 카스티야어 점자를 요구한다[13]. 이 논문의 파이프라인은 제품 레코드 하나에서 시장마다 맞는 점자 체계를 만들므로, 제조사는 한국용 포장에는 한국어 점자를, 수출 포장에는 영어·스페인어·일본어 점자를 찍을 수 있다.

### 1.4 표시율과 가독성은 낮다

임의 표시로는 점자가 많이 생기지 않았다. 2022년 한국소비자원 조사에서 14개 식품업체 제품 321개 중 121개(37.7%)에 점자가 있었다. 40–70대 시각장애인 20명이 점자가 있는 78개 제품을 평가했고, 그중 72개(92.3%)가 3점 척도에서 가독성 '중' 미만이었다. 조사 대상 제품 중 날짜를 점자로 표시한 제품은 없었다[37, 38]. 2025년 3월 식약처는 점자나 음성·수어 코드를 표시한 식품을 891개로 집계했고, 이는 2023년 식품영양성분 데이터베이스에 등록된 가공식품 147,999개의 0.6%다[39].

읽는 사람은 이 정보를 원한다. 한국 시각장애인 200명 조사에서 의약품 점자 표기의 평균 요구도는 5점 척도에서 4.71이었다[40]. 사우디아라비아에서는 시각장애 응답자 215명의 91%가 점자 라벨이 치료에 도움이 된다고 답했다[41]. 인도의 시각장애 소비자는 점자나 스캔 코드 하나보다 둘을 함께 쓰는 쪽을 선호했다[42]. 점자 문해율이 부분적이라는 점에서 이 선호는 중요하다. 한국 시각장애인 1,000명 중 점자를 사용하는 사람은 41.6%였다[43].

규제기관은 업계에서 비용 이야기를 들었다. 2026년 11월 2일 마스크팩에 점자를 붙이는 소규모 업체를 방문한 자리에서 식약처장은 포장재 구입과 점자 검수를 업계의 어려움으로 꼽았다[44]. 소규모 제조사는 포장에 어떤 문구를 넣을지 정하고, 시장마다 맞는 점자 체계로 옮기고, 정해진 점 간격에서 그 면에 들어가는지 확인하고, 점역사의 검수를 받아야 한다. 단계마다 시간이 들고, 그 단계 전체가 제품과 언어마다 되풀이된다.

### 1.5 동등성으로 재는 인프라

우리는 라벨 점자를 점자블록, 승강장 스크린도어, 자막과 같은 범주의 인프라로 본다. 인프라는 접근의 동등성으로 평가한다. 이용량은 다른 것을 잰다. 시각장애인 구매자가 적다거나 시각장애 화학자가 적다는 주장은 정보 부재가 그들을 막지 않았다는 전제를 깔고 있다. 접근 가능한 표시가 없는 제품은 그 표시를 쓸 사람을 밀어내고, 그렇게 낮아진 이용은 다시 표시를 빼는 근거가 된다. 협약 제9조[1]와 장애인차별금지법 제21조[2]는 수요의 문턱을 두지 않고 접근 자체에 의무를 둔다.

이 작업의 독자에는 점자를 읽지 않는 사람도 있다. 의무화 법안을 쓰는 국회 보좌진, 노동·소비자 감독관, 변호사, 기자, 시민단체다. 이들은 라벨 점자가 무엇을 말하는지, 규정에 맞는지 확인해야 한다. 점 옆에 원문을 인쇄한 교정쇄와, 적합 여부와 왕복 결과를 적은 검사 보고서가 이들에게 그 접근을 준다.

### 1.6 관련 연구

포장 점자 사용자 연구는 의약품에 몰려 있다. 점자 요구[40, 41]와, 엠보싱이 만들 수 있고 독자가 느낄 수 있는 점 높이[45]를 다룬다. 의약품 밖에서 찾은 동료심사 연구는 앞서 든 인도의 서사 연구[42]이고, 한국 식품 조사[37]는 기관 보고서다.

자동 점역에는 정·역방향 변환표를 여러 점자 체계에 갖춘 성숙한 공개 도구 liblouis가 있다[46]. 한국어 점역은 2026년에 활발한 주제가 되었다. 대규모 언어모델은 한국어 점자를 불안정하게 출력했고, 미세조정한 작은 모델은 사람이 주석한 말뭉치에서 좋은 결과를 냈다[47]. 한 시스템 논문은 언어모델과 자동 검증을 결합해 텍스트를 점자로 옮겼다[48]. BrailleBench는 대규모 언어모델에서 묵자 능력과 점자 능력 사이에 지속적인 격차가 있고 영어 약자 점자 입력이 더 취약하다고 보고했다[49]. BrailleLLM은 영어·중국어 점자에서 문장 속 수식 같은 혼합 텍스트를 다뤘다[50]. 이 연구들은 일반 텍스트로 평가했다. 우리가 검색한 범위에서 화학물질명, 화장품 성분명(INCI), 의약품명, 유해·위험 문구, 알레르기 유발물질명의 점자를 평가한 연구는 없었고, 한 제품의 점자를 여러 체계로 인쇄 직전 형태까지 만들고 포장 치수로 검사하는 시스템도 없었다.

국가 비교 정책 연구는 더 드물다. 우리가 찾은 유일한 국가 간 비교 연구에서 Hahn 등은 EU, 미국, 독일, 아일랜드, 일본의 의약품 점자 지침을 한국과 비교해 대상, 점 규격, 표시 방법·내용·위치를 살피고 점자와 음성 정보의 병행을 권했다[51]. 이 연구는 의약품만 다룬다. 우리가 찾은 다른 연구는 한 나라나 한 주제에 머문다. 중국 의약품 포장의 점자 라벨과 설명서 부족[52], 캐나다 처방 라벨의 인쇄 가독성[53], 시각장애 환자를 위한 일본 점안제 제조사의 지원[54], 시각장애 환자의 안전한 복약을 위한 중재[55], 포장 점자 설계[56]다. 우리가 검색한 범위(KCI, PubMed Central, Crossref, 웹을 통한 영어·한국어 문헌. CNKI와 CiNii는 검색하지 않았다)에서 화장품·식품·생활화학제품의 점자 정책을 나라 간에 비교한 연구, 2017-2026년에 도입된 의무와 요청 시 의무를 평가한 연구, 표시 정책을 올바른 점자를 대량으로 만드는 기술 문제와 연결한 연구는 찾지 못했다.

이 연작에서 논문 1은 물질안전보건자료의 한국어 점자 말뭉치를 공개했다. 쪽 단위 문서에 점자 체계 하나를 쓰는 설정이다[3]. 이 논문은 두 층 라벨의 물리적 점자 채널을 맡는다. 전체 성분·유해성 목록은 휴대전화가 읽어 소리로 들려주는 코드 같은 점자 아닌 두 번째 층으로 전달되며, 이 층은 이 논문의 범위 밖이다. 이 논문은 다음을 더한다. 네 점자 체계의 인쇄 직전 점자, 포장면 적합 계산, 다섯 규제 영역에 걸친 말뭉치 벤치마크, 한국어 인코더 수정, 그리고 한국 점자 규정의 문서화된 공백이다.

### 1.7 기여

1. 제품 레코드에서 한국어·영어·스페인어·일본어 점자의 실물 크기 금형·교정 파일까지 가는 공개 파이프라인. 면의 수용량은 점 격자와 모서리 여백으로 계산한다.
2. liblouis 일본어 표의 가나 정의와 대조한 6점 일본어 가나 점자 인코더와 디코더.
3. 화장품·화학제품·의약품·식품·포장재의 용어 12,351개에 대한 왕복 복원, 한국어 규정 검사기 지적, liblouis와의 일치도, 적합도 벤치마크와, 국가 한국 점자 규정 해설서에서 뽑은 284쌍의 정답 세트.
4. 한국어 인코더 수정 다섯 건과, 한국 점자 규정이 답하지 않는 자리 하나. 화학물질명에서의 빈도와 함께 기록했다.
5. 13개 관할의 점자 표시 정책을 네 제품군에 걸쳐 비교하고, 한국 국회 기록을 사례로 삼아 점역 파이프라인이 제공할 수 있는 것과 연결했다.

## 2. 재료 및 방법

### 2.1 구조

파이프라인은 다섯 단계로 움직인다(그림 2). 제품 레코드(JSON)는 영역을 밝히고 상표, 제품 유형 등 필드를 담으며, 언어에 따라 달라지는 필드는 언어별로 적는다. 구성 단계는 영역·언어별 서식을 채워 1층 문구, 즉 포장에 점자로 들어갈 짧은 필드를 만든다. 화장품 서식은 상표와 제품 유형이다(스페인어는 스페인 초안의 순서대로 제품 유형과 상표). 식품은 날짜를 더하고 스페인어에서는 "a/i" 알레르기 표시를 더한다. 화학제품은 GHS 신호어를 더하고, 의약품은 명칭과 함량을, 포장재는 재질명을 쓴다. 식약처 가이드라인이 명칭 일부 표시를 허용하므로 레코드는 자체 1층 문구로 서식을 대체할 수 있다[6]. 2층 내용, 즉 전체 성분·유해성 목록은 점자 아닌 두 번째 층으로 보내며 점자로 찍지 않는다. 이어서 부호화, 배치, 검증, 내보내기 단계가 온다.

### 2.2 점자 체계

한국어는 논문 1의 규칙 기반 인코더를 쓴다[3]. 이 인코더는 2017년 개정 한국 점자 규정[57]을 국가 해설서[58]의 설명대로 따른다. 2026년 8월 해설서 대조 감사 이후 표준인 약자·약어 포함 표기를 쓰며, 이번 작업에서 더 고쳤다(3.2절). 혼용 문자는 규정을 따른다. 로마자표 ⠴가 로마자 구간을 열고 ⠲가 닫으며, ⠼는 수, ⠠는 대문자를 표시한다. 영어는 liblouis 3.39.0의 통일영어점자 비약자 표(en-ueb-g1)를 쓴다[46]. 의약품 포장에 대한 집행위원회 지침을 따른 선택이다[10]. 약자 표(en-ueb-g2)는 약자가 줄여 줄 공간을 재는 기준선으로 쓴다. 스페인어는 liblouis es-g1 표를 쓴다.

일본어는 새 인코더가 필요했다. 표준 일본어 점자는 발음을 6점 가나 칸으로 적고 한자어는 읽기대로 적는다. 별도의 한자 점자 체계도 있으며, liblouis ja-rokutenkanji 표가 그중 하나를 구현한다. 인코더는 일본 점자의 행 규칙(모음 칸에 자음 성분을 더함)으로 가나 칸을 만들고, 탁음·반탁음·요음 앞 기호를 더하며, 외래어 조합을 적는다. 시험 코드는 liblouis ja-rokutenkanji 표의 히라가나 정의 112개를 읽어 인코더가 하나하나 똑같이 내는지 확인한다. 한자는 pykakasi로 읽고[59] 모든 한자 읽기에 미검증 표지를 붙인다. 입력에 있는 공백 밖의 띄어쓰기(分かち書き)는 하지 않는다.

### 2.3 포장 기하

점자 한 칸의 가로는 점간 거리 하나와 점 지름 하나, 세로는 점간 거리 둘과 점 지름 하나다. 너비 W, 높이 H, 모서리 여백 m, 자간 p_c, 줄간 p_l, 칸 너비 w_c, 칸 높이 h_c인 면은 한 줄에 n = ⌊(W − 2m − w_c)/p_c⌋ + 1칸, 줄 수는 ⌊(H − 2m − h_c)/p_l⌋ + 1줄을 담는다. 여백은 화장품 가이드라인과 의약품 고시가 공통으로 정한 m = 4 mm를 썼고[6, 8], 가이드라인 범위 안의 값으로 식약처 격자를 잡았다. 점간 2.5 mm, 자간 6.0 mm, 줄간 10.0 mm, 점 지름 1.55 mm다. 간격 값은 집행위원회가 의약품 포장에 권하는 Marburg Medium과 같다[10]. 기준 면 세 개는 작은 단상자 앞면(35 × 25 mm), 중간 단상자 앞면(60 × 45 mm), 긴 옆면(110 × 30 mm)이다. 식약처 격자에서 각각 4칸 × 2줄, 8칸 × 4줄, 17칸 × 2줄을 담는다. 배치한 줄 수가 면의 줄 수를 넘지 않고 어느 단어도 한 줄을 넘치지 않으면 그 필드는 면에 맞는다.

### 2.4 줄 배치와 안전한 단어 나눔

배치는 빈칸에서 줄을 바꾼다. 한 줄보다 긴 단어는 안전한 지점에서만 나눈다. 안전한 지점은 두 조각을 따로 부호화한 결과가 단어 전체를 부호화한 칸과 정확히 같아지는 묵자 위치 k다. 이 시험은 배치 코드가 규정을 알지 못해도 음절 안, 약자와 그것이 기대는 모음 사이, 수나 로마자 구간 안에서 나누는 것을 막는다. 프로젝트 저장소의 화학명 어근 분절기(pipeline/morphology.py)가 찾은 형태소 경계가 안전하면서 줄 길이를 묵자 두 글자 이하만 손해 보면 그 경계를 고른다. 모든 나눔은 표지로 보고한다. 로마자 구간이나 이어지는 수처럼 공백 너머 문맥에 따라 부호화가 달라지는 경우에는 전체 점자열을 빈칸에서 줄 바꾸고 단어를 나누지 않는다.

### 2.5 출력

내보내기 단계는 레코드와 점자 체계마다 금형 SVG(점만, 별색 하나, 밀리미터 단위, 금형 제작자나 UV 인쇄용), 교정 SVG(같은 점과 빈 점 위치, 원문, 치수), 100% 배율 A4 PDF, BRF 파일, 유니코드 점자 텍스트, 그리고 적합 판정·왕복 결과·모든 표지를 담은 보고서를 쓴다. 명령행 도구는 어느 필드라도 왕복이나 적합에 실패하면 오류로 끝나므로, 실패한 라벨이 일괄 작업을 멈춘다. 그림 3는 한 레코드의 1층 필드 네 개를 작은 면에 실물 크기로 보여 준다.

### 2.6 어휘 말뭉치

벤치마크는 규제 라벨에 실제로 들어가는 용어를 잰다(표 2). 화장품: 대한화장품협회(KCIA) 성분사전 로컬 표본의 한국어 표준 성분명 1,380개, 그중 INCI명이 있는 1,291개[60]. EU 라벨은 모든 언어에서 INCI명을 쓰므로 성분의 스페인어 점자는 INCI 문자열을 스페인어 점자로 적은 것이다. 화학제품: GHS 유해·위험 문구와 예방조치 문구. 영어·스페인어는 CLP 부속서[11], 한국어는 고용노동부 분류·표시 기준 고시[61], 일본어는 GHS 개정 9판 일본어 가역본[62]에서 가져왔다. 여기에 논문 1이 쓴 등록부[3]에서 해시 순서로 고정 추출한 한국어 물질명 2,000개(영문명 포함)와 한국 생활화학제품 품목 41개[63]를 더했다. 의약품: 식약처 제품 허가정보 서비스의 한국어·영어 주성분명 1,650쌍[64]. 식품: 관할마다 자기 언어로 정한 알레르기 유발물질명. 한국어 23개(현행 19개와 2028년부터 더해지는 4개)[65], EU 규정 1169/2011의 영어 14개와 스페인어 14개[66], 일본어 29개[67]. 목록이 서로 다르므로 관할 간 짝을 짓지 않았다. 포장재: 한국 분리배출 표시 도안 안에 인쇄되는 낱말 8개[68]와, 포장이 모든 언어에서 그대로 인쇄하는 집행위원회 결정 97/129/EC의 수지 식별 약어 6개(PET, HDPE, PVC, LDPE, PP, PS)[69].

**표 2.** 영역·점자 체계별 어휘 말뭉치. n은 용어 수이며, 한 용어는 점자 체계마다 한 번 센다.

| 영역 | 용어 종류 | KO | EN | ES | JA | 출처 | 공개 |
|---|---|---:|---:|---:|---:|---|---|
| 화장품 | 성분명 | 1,380 | 1,291 | 1,291 | - | KCIA 성분사전 표본 (EN, ES = INCI) | 통계만 (이용 약관) |
| 화학제품 | GHS 문구, 물질명, 제품 품목 | 2,259 | 2,244 | 244 | 230 | CLP 부속서; 고용노동부 고시; METI 가역본; KOSHA 등록부; 기후에너지환경부 고시 | 용어별 파일 |
| 의약품 | 주성분명 | 1,650 | 1,650 | - | - | 식약처 허가정보 서비스 | 용어별 파일 |
| 식품 | 알레르기 유발물질명 | 23 | 14 | 14 | 29 | 식품표시광고법 시행규칙; EU 1169/2011; 일본 식품표시기준 | 용어별 파일 |
| 포장재 | 분리배출 표시 낱말, 수지 약어 | 14 | 6 | 6 | 6 | 기후에너지환경부고시 제2026-189호; 결정 97/129/EC | 용어별 파일 |

KCIA 이용 약관은 협회의 사전 승낙 없는 영리 목적 이용과 제3자 이용 허용을 금지한다[60]. 그래서 화장품 항목은 측정만 하고 집계 통계만 공개하며, 용어별 결과 파일에서는 뺐다.

### 2.7 평가 설계

정답 정확도(한국어). 국가 해설서 PDF[58]는 점자를 텍스트층이 점자 ASCII인 글꼴로 조판한다. 같은 텍스트 줄에 있는 묵자와 점자 구간을 뽑아 388쌍을 얻었고, 옛글자를 빼니 364쌍, 예시로 잘못 잡힌 규정 문장과 점자 칸 수가 한글 글자 수보다 적은 쌍을 빼니 284쌍이 남았다. 이 인코더와 liblouis 3.39.0 ko-g1, ko-g2의 완전 일치를 셌다. 3.2절의 수정을 찾는 데 같은 세트를 썼으므로 수정 후 점수는 낙관적이다.

왕복 복원. 각 용어를 같은 체계로 부호화하고 복호화한 뒤, 유니코드 정규화, 공백 정규화, 그리고 제38항이 수와 일부 음절 사이에 넣는 점자 전용 빈칸을 제거하고 두 묵자열을 비교했다. 영어와 스페인어는 liblouis 역변환을 쓴다. 일본어는 인코더의 가나 읽기와 비교하므로, 왕복은 칸 대응을 검사하고 한자 읽기는 검사하지 않는다. 검증은 점자 출력에 유니코드 점자 영역(U+2800–U+28FF) 밖의 문자가 하나라도 있으면 그 용어를 실패로 처리한다. 인코더가 칸이 없는 문자를 그대로 출력하고 디코더가 그대로 돌려주면 왕복만으로는 통과하기 때문이다. 이런 용어는 왕복 실패이자 규정 검사기 지적으로 센다.

규정 검사기(한국어). 논문 1과 함께 공개한 검사기[3]는 다섯 규칙의 지적을 센다. ⠼로 시작하는 수의 구조, 2017 개정 두 칸 괄호의 짝, 대문자표, 붙임표 주변 띄어쓰기, 연속된 빈칸이다.

구현 간 일치도(한국어). 모든 한국어 용어에서 이 인코더와 liblouis ko-g2를 비교하고, 한글만, 한글과 숫자, 한글과 로마자, 셋 모두로 문자 유형을 나눴다.

적합도. 각 용어를 식약처 격자로 세 기준 면에 배치했다(2.3절).

실패 유형. 각 왕복 실패를 실패 사례를 읽어 만든 고정 목록에서 처음 맞는 유형에 넣었다. 점자 영역 밖 문자(모든 체계, 가장 먼저 검사)를 먼저 보고, 이어서 한국어는 숫자-붙임표-한글, 로마자-붙임표-한글, 마침표 앞 로마자, 로마자와 붙은 한글, 한글 낱말 안의 마침표. 영어·스페인어는 말줄임표나 괄호, 역변환에서 사라진 대문자. 일본어는 가나 점자 칸이 없는 문장부호다. 맞는 유형이 없으면 '기타'로 센다.

약자 절감. 모든 영어 용어에서 비약자와 약자 통일영어점자의 칸 수를 합했다.

모든 측정은 한 번의 스크립트 실행(scripts/label_pilot_eval.py)에서 나와 results/label/pilot_v3.json에 기록된다. 회귀 시험은 해설서 예시, 가나 정의, 배치를 다룬다.

### 2.8 정책 비교

표 1은 2026년 11월 29일까지 웹에서 읽은 법령, 규정, 공식 지침, 의회 기록과 한국 국회의 의안 문서·회의록으로 만들었다. 조사는 유럽, 아메리카, 오세아니아, 아시아의 약 20개 관할을 다뤘고, 표 1에는 규정이 있거나 규정 부재가 확인되어 비교에 의미가 있는 13개 관할을 실었다. 제품군마다 시행 중이거나 공식 초안으로 나온 가장 강한 수단을 적었다. 인도의 제안처럼 2차 보도만 읽을 수 있었던 경우는 참고문헌에 그렇게 밝혔다. 국회 자료의 직접 인용은 원문을 읽은 검토보고서로 한정했고, 소위원회 회의록의 발언은 풀어 썼다.

### 2.9 연구 윤리

이 연구에는 사람 참여자와 개인정보가 없다. 모든 입력은 공개 법령 문서, 공개 등록부, 그리고 위에서 밝힌 대로 다룬 라이선스 사전 표본이다.

## 3. 결과

### 3.1 해설서 정답 세트

해설서 예시 284개 중 이 인코더는 279개(98.2%), liblouis ko-g2는 238개(83.8%), liblouis ko-g1은 67개(23.6%)를 재현했다(표 3). 3.2절의 수정 전 이 인코더는 263개(92.6%)였다. 남은 불일치 다섯 개 중 네 개는 추출 잡음이다. 규정 문장 두 줄, 기호 항목 하나, 쌍점을 추출기가 쉼표로 읽은 성경 구절 하나다. 다섯 번째인 '3년'은 해설서가 ⠼⠉⠤⠉⠡, 인코더가 ⠼⠉⠀⠉⠡로 적는데, 인쇄된 쪽과 대조가 필요하다. ko-g2의 오류는 제48항(가운뎃점, 13개), 제10항(7개), 제18항(약어, 4개)에 몰렸다. ko-g1 표는 설계상 약자 없이 적고 해설서 예시는 약자를 포함한 표준 표기를 쓰므로, 낮은 점수는 오류보다 표기 형식의 차이를 주로 반영한다.

**표 3.** 2017 한국 점자 규정 해설서의 묵자·점자 예시 284쌍에 대한 완전 일치와 불일치 예시의 규정 항.

| 시스템 | 완전 일치 | 비율(%) | 불일치 항(개수) |
|---|---:|---:|---|
| 이 인코더(수정 후) | 279/284 | 98.2 | 43 (2), 38 (1), 49 (1), 3 (1) |
| liblouis 3.39.0 ko-g2 | 238/284 | 83.8 | 48 (13), 10 (7), 18 (4), 43 (4), 11 (3), 46 (3), 9개 더 |
| liblouis 3.39.0 ko-g1 | 67/284 | 23.6 | 15 (56), 12 (39), 38 (23), 6 (19), 48 (13), 14 (10), 16개 더 |

### 3.2 인코더 수정

화장품 성분명과 화학물질명을 해설서와 대조하다가 규정에서 벗어난 다섯 곳을 찾아 인코더, 디코더, 규정 검사기를 고쳤다(표 4).

**표 4.** 이번 작업에서 고친 한국어 인코더 항목.

| 항 | 규정 | 수정 전 | 수정 후 |
|---|---|---|---|
| 48 | 가운뎃점은 ⠐⠆. 숫자 사이에서는 수표를 다시 적지 않음 | "·"를 묵자 그대로 출력 | '6·25 전쟁'을 ⠼⠋⠐⠆⠃⠑…로, 해설서와 일치 |
| 51 | 빗금은 ⠸⠌, 앞뒤를 붙여 씀 | "/"를 그대로 출력. 받침 ㅍ(⠲)이 마침표로 읽혀 '잎/'이 '이./'로 복원 | '꽃/잎/줄기추출물' 왕복 성공 |
| 10 | '예' 앞에서는 ㅏ를 생략한 약자를 그대로 쓰고 붙임표로 가름 | '다예'를 ⠊⠣⠤⠌로 | ⠊⠤⠌ |
| 47 [다만] | 수 안의 자릿점 쉼표는 ⠂ | '14,314'의 쉼표를 ⠐로 | 세 자리 묶음 앞 쉼표를 ⠂로 |
| 37 | 수표 없이 수를 잇는 부호는 쌍점·붙임표·자릿점·가운뎃점·마침표뿐 | '1,7-'의 늘어놓는 쉼표 뒤 7이 수표를 잃어 ⠐⠛이 '룬'으로 읽힘 | 늘어놓는 쉼표 뒤에 수표를 다시 적음 |

### 3.3 포장면 적합도

작은 면은 한 줄 4칸 2줄, 중간 면은 8칸 4줄, 긴 옆면은 17칸 2줄을 담는다. 그림 4는 각 용어의 점자 길이를 이 수용량과 견준다. 중앙값은 한국어 의약품명 15칸, 한국어 성분명 20칸, 영어·스페인어 점자 INCI명 31칸, 한국어 화학제품 용어 57칸이다. 작은 면은 8칸, 큰 두 면은 32칸과 34칸을 담는다. 성분명·물질명·의약품명은 작은 면에 거의 들어가지 않는다(표 5, 그림 5). 35 × 25 mm 면에는 한국어 화장품 성분명의 3.6%, 영어·스페인어 점자 INCI명의 1.1%, 한국어 의약품명의 8.3%와 영어 의약품명의 0.7%, 한국어 화학제품 용어의 1.2%가 들어갔다. 중간 면과 긴 옆면에는 한국어 의약품명 대부분(93.1%, 96.5%)과 한국어 성분명 대부분(73.4%, 80.9%)이 들어가지만, 영어·스페인어 점자 INCI명은 절반이 안 된다(46.2–49.1%). 칸 수 중앙값이 57인 한국어 화학제품 용어는 긴 옆면에 26.1%가 들어갔다. 알레르기 유발물질명은 짧아서 한국어의 73.9%, 일본어의 86.2%가 작은 면에 들어갔다. 포장재 용어도 짧지만 한국어 포장재 용어 14개 중 작은 면에 들어간 것은 28.6%로, 영어·스페인어 점자 수지 약어 6개의 33.3%보다 낮다. 한국어 점자에서 수지 약어는 로마자표, 글자마다 대문자표, 로마자 종료표를 달기 때문에 PET에 8칸이 든다.

**표 5.** 식약처 격자(점간 2.5 mm, 자간 6.0 mm, 줄간 10.0 mm, 모서리 여백 4 mm)에서 각 기준 면에 들어가는 용어 비율. 수용량: 35 × 25 mm는 4칸 × 2줄, 60 × 45 mm는 8 × 4, 110 × 30 mm는 17 × 2.

| 영역 | 점자 | n | 칸 수 중앙값 | 35 x 25 mm (%) | 60 x 45 mm (%) | 110 x 30 mm (%) |
|---|---|---:|---:|---:|---:|---:|
| 화장품 | KO | 1,380 | 20 | 3.6 | 73.4 | 80.9 |
| 화장품 | EN | 1,291 | 31 | 1.1 | 46.2 | 49.0 |
| 화장품 | ES | 1,291 | 31 | 1.1 | 46.6 | 49.1 |
| 화학제품 | KO | 2,259 | 57 | 1.2 | 20.4 | 26.1 |
| 화학제품 | EN | 2,244 | 26 | 1.9 | 60.7 | 64.1 |
| 화학제품 | ES | 244 | 57 | 0.0 | 9.4 | 13.1 |
| 화학제품 | JA | 230 | 28 | 1.3 | 54.8 | 62.2 |
| 의약품 | KO | 1,650 | 15 | 8.3 | 93.1 | 96.5 |
| 의약품 | EN | 1,650 | 24 | 0.7 | 68.4 | 69.5 |
| 식품 | KO | 23 | 5 | 73.9 | 78.3 | 95.7 |
| 식품 | EN | 14 | 8 | 57.1 | 92.9 | 100.0 |
| 식품 | ES | 14 | 10 | 42.9 | 100.0 | 100.0 |
| 식품 | JA | 29 | 4 | 86.2 | 100.0 | 100.0 |
| 포장재 | KO | 14 | 7.5 | 28.6 | 85.7 | 100.0 |
| 포장재 | EN | 6 | 5 | 33.3 | 100.0 | 100.0 |
| 포장재 | ES | 6 | 5 | 33.3 | 100.0 | 100.0 |
| 포장재 | JA | 6 | 6 | 0.0 | 100.0 | 100.0 |

라벨 필드는 성분명보다 사정이 낫다. 그림 3에서 예시 레코드의 한국어 1층 필드인 상표와 제품 유형('소라 토너')은 작은 면에 4칸 두 줄로 들어간다. 영어 필드('Sora Toner')와 스페인어 필드('Tónico Sora')는 두 줄 자리에 네 줄이 필요하고, 일본어 필드에서는 토너를 뜻하는 한자어(化粧水)가 4칸짜리 줄에 6칸을 요구한다.

### 3.4 왕복 복원과 규정 검사

왕복 복원율은 영역·점자 체계 쌍 17개 중 11개에서 100%였고 가장 낮은 곳은 61.7%였다(표 6). 영어·스페인어 화장품, 영어 의약품, 식품과 포장재의 모든 체계가 100%였다. 한국어는 화장품 99.3%, 의약품 97.2%, 화학제품 88.2%였다. 문자를 섞어 쓰는 한국어 용어는 더 낮았다. 혼용 화학제품 용어 1,736개의 86.1%, 혼용 의약품명 97개의 63.9%다. 점자 영역 밖 문자 검사는 한국어 화학제품 용어 98개와 한국어 의약품명 23개를 실패로 잡았고, 다른 영역·체계에서는 한 건도 없었다. 이 문자를 포함해 한국어 규정 검사기는 화학제품 용어 330개와 의약품명 25개에 지적을 냈고, 다른 영역에는 지적이 없었다.

**표 6.** 영역·점자 체계별 왕복 복원, 혼용 문자 용어, 한국어 규정 검사기 지적(점자 영역 밖 문자 포함), 점자 영역 밖 문자가 든 용어, 표지 붙은 용어.

| 영역 | 점자 | n | 왕복(%) | 혼용 문자 n | 혼용 문자 왕복(%) | KO 규정 검사 지적 용어 | 점자 영역 밖 문자가 든 용어 | 표지 붙은 용어 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 화장품 | KO | 1,380 | 99.3 | 364 | 98.6 | 0 | 0 | 0 |
| 화장품 | EN | 1,291 | 100.0 | 340 | 100.0 | n/a | 0 | 0 |
| 화장품 | ES | 1,291 | 100.0 | 340 | 100.0 | n/a | 0 | 0 |
| 화학제품 | KO | 2,259 | 88.2 | 1,736 | 86.1 | 330 | 98 | 0 |
| 화학제품 | EN | 2,244 | 99.1 | 903 | 99.0 | n/a | 0 | 0 |
| 화학제품 | ES | 244 | 80.7 | 2 | 100.0 | n/a | 0 | 0 |
| 화학제품 | JA | 230 | 61.7 | 4 | 50.0 | n/a | 0 | 230 |
| 의약품 | KO | 1,650 | 97.2 | 97 | 63.9 | 25 | 23 | 0 |
| 의약품 | EN | 1,650 | 100.0 | 70 | 100.0 | n/a | 0 | 0 |
| 식품 | KO | 23 | 100.0 | 1 | 100.0 | 0 | 0 | 0 |
| 식품 | EN | 14 | 100.0 | 0 | n/a | n/a | 0 | 0 |
| 식품 | ES | 14 | 100.0 | 0 | n/a | n/a | 0 | 0 |
| 식품 | JA | 29 | 100.0 | 0 | n/a | n/a | 0 | 8 |
| 포장재 | KO | 14 | 100.0 | 0 | n/a | 0 | 0 | 0 |
| 포장재 | EN | 6 | 100.0 | 0 | n/a | n/a | 0 | 0 |
| 포장재 | ES | 6 | 100.0 | 0 | n/a | n/a | 0 | 0 |
| 포장재 | JA | 6 | 100.0 | 0 | n/a | n/a | 0 | 0 |

실패 원인은 몇 가지로 모인다(그림 6). 점자 영역 밖 문자는 한국어 화학제품 실패 266건 중 98건, 한국어 의약품 실패 46건 중 23건을 차지한다. 한국어 인코더에 칸이 없는 기호로, 유해·위험 문구 서식의 말줄임표, "&", "#", "+", "%", 그리스 문자가 가장 많다. 스페인어 실패 47건 전부와 영어 실패 20건 중 5건은 CLP 문구 서식의 말줄임표와 괄호를 liblouis 역변환이 되살리지 못해 생겼다. 영어 7건은 역변환에서 대문자를 잃었다. 일본어 실패 88건은 모두 우리 가나 인코더에 칸이 없는 문장부호 때문이며, 그런 문장부호가 없는 일본어 화학제품 용어 142개에서는 왕복이 100%였다. 일본어 화학제품 용어는 모두 미검증 한자 읽기나 미지원 문자 표지를 하나 이상 단다. 나머지 한국어 의약품 실패 중 17건은 한글 바로 옆에 로마자가 붙는 경우다.

### 3.5 규정의 공백

한국어 화학제품 실패 266건 중 137건은 한 유형이다. 숫자, 붙임표, 그리고 한글 음절이 이어진다(점자 영역 밖 문자도 든 용어는 그 유형으로 센다). 용어별 결과 파일로 세어 보면 137건 중 124건에서 붙임표 뒤 음절이 숫자 모양의 칸으로 시작한다. 한국 점자에서 첫소리 ㅋ(⠋), ㅌ(⠓), ㅍ(⠙), ㅎ(⠚)은 숫자 6, 8, 4, 0과 칸이 같다. 제37항은 붙임표가 수표 없이 수를 잇게 하므로, '3-클로로'나 '2-트리'에서 독자도, 우리 디코더도 음절의 첫 칸을 다음 숫자로 읽을 수 있다. 해설서 64쪽은 '11-나'처럼 ㅏ를 생략한 약자로 적는 음절에 대해서만 ㅏ를 생략하지 않는다는 처방을 준다. 화학물질명은 클, 트, 프, 헥 같은 다른 음절에서 같은 혼동을 만들고, 규정은 이에 대한 지시가 없다. 이런 용어에는 표지를 달아 보고하고, 점역·교정사에게 물을 질문으로 정리해 두었다.

### 3.6 liblouis와의 일치도

한글만 있는 용어에서 이 인코더와 liblouis ko-g2는 화장품 용어의 98.4%, 의약품 용어의 96.4%, 화학제품 용어의 62.5%에서 같았다(표 7). 로마자가 들어간 용어는 모두 달라 일치도가 0%였고, 로마자만으로 된 수지 약어 6개도 마찬가지였다. 살펴본 불일치에는 확인할 수 있는 원인이 있다. liblouis ko-g2는 소괄호를 ⠤…⠤로 적는데, 이는 2017 개정이 ⠦⠄…⠠⠴로 바꾼 한 칸 표기다(제54항)[58]. 늘어놓는 쉼표 뒤에 수표를 다시 적지 않아 '3,3-'을 ⠼⠉⠐⠉로 적는데, 우리 제37항 수정은 ⠼⠉⠐⠼⠉를 낸다. 로마자 구간을 영어 대문자표(⠠⠠)나 ⠰로 적고 한국어 로마자표 ⠴와 로마자 종료표 ⠲를 쓰지 않는다(제30항). 거꾸로 이 인코더는 모두 대문자인 구간에서 대문자마다 ⠠를 적는데, 통일영어점자는 대문자 단어표 하나를 쓴다. 정답 세트에는 로마자 예시가 적어 한국 점역사가 어느 쪽을 기대하는지 판단할 수 없다. 일치도는 두 구현 사이의 거리를 잰다. 어느 쪽이 맞는지는 해설서나 점역사만 정할 수 있다.

**표 7.** 한국어 용어에서 이 인코더와 liblouis 3.39.0 ko-g2의 일치도, 영역·문자 유형별: 동일 비율 %(동일/n).

| 영역 | 한글만 | 한글+숫자 | 한글+로마자 | 한글+로마자+숫자 | 로마자만 |
|---|---:|---:|---:|---:|---:|
| 화장품 | 98.4 (1000/1016) | 86.6 (284/328) | 0.0 (0/8) | 0.0 (0/28) | - |
| 화학제품 | 62.5 (327/523) | 7.2 (27/376) | 0.0 (0/636) | 0.0 (0/724) | - |
| 의약품 | 96.4 (1497/1553) | 47.8 (22/46) | 0.0 (0/40) | 0.0 (0/11) | - |
| 식품 | 81.8 (18/22) | 0.0 (0/1) | - | - | - |
| 포장재 | 100.0 (8/8) | - | - | - | 0.0 (0/6) |

### 3.7 영어 약자

약자 통일영어점자를 쓰면 INCI명은 칸의 7.0%, 화학제품 용어는 8.4%, 의약품명은 6.7%를 줄이고, 영어 알레르기 유발물질명 14개의 148칸에서는 14.9%를 줄이며, 수지 약어 6개의 30칸에서는 줄이지 못한다. INCI명 칸 수 중앙값은 비약자에서 31칸이고 중간 면 한 줄은 8칸이므로, 이 정도 절감은 어떤 용어가 들어가는지를 바꾸지 못한다.

## 4. 고찰

### 4.1 두 층 라벨에 대해 수치가 말하는 것

적합도 결과가 첫 번째 층을 정한다. 35 × 25 mm 면은 8칸을 담는다. 예시 레코드의 한국어 제품명과 유형은 들어가지만, 성분명 하나는 3.6%만 들어가고 성분 목록은 들어가지 않는다. 영어·스페인어 점자에서는 상표와 유형조차 예시에서 작은 면을 넘쳤으므로, 로마자 체계에서는 작은 단상자에 긴 옆면, 더 큰 면, 더 짧은 이름이 필요하다. 식약처 가이드라인의 명칭 일부 표시 허용[6], 의약품 고시의 제품명 일부 생략 허용[8], 스페인 초안의 제품 유형과 상표라는 최소 내용[13]은 모두 들어가는 내용을 가리킨다. 나머지는 두 번째 층에 속한다. 겨누지 않아도 되는 마커와 음성으로 전체 성분·유해성 목록을 전하는 경로다. 두 번째 층은 점자를 쓰지 않는 시각장애인 다수[43]에게도 닿고, 점자와 코드를 함께 원한 선호[42]와도 맞는다.

### 4.2 소규모 제조사가 얻는 것

제조사는 제품 레코드 하나로 네 체계의 실물 크기 금형·교정 파일, 자기 포장면 크기에 대한 적합 판정, 왕복·규정 검사 보고서, 그리고 표지 붙은 항목 목록을 얻는다. 표지는 나뉜 단어, 미검증 한자 읽기, 숫자-붙임표-한글 공백에 걸린 용어이며, 칸이 없는 문자는 실패로 보고한다. 가이드라인은 점역·교정사의 검수를 권하고[6], 이 도구는 그 단계를 남겨 둔다. 처음부터 점역하는 대신 보고서와 표지 항목을 검토하는 일로 그 단계를 줄여, 규제기관이 업계에서 들은 검수 부담[44]을 덜어 준다.

### 4.3 정책적 함의

표 1은 임의 표시와 전면 의무 사이에서 입법자가 고를 수 있는 다섯 수단을 보여 주며, 파이프라인은 그 각각과 맞닿는다. (1) 스페인 초안처럼 최소 점자 내용을 정하고 이를 이미 단 포장을 면제하는 방식[13]에는 정해진 짧은 필드가 필요하다. 적합도 결과는 어떤 필드가 어떤 면에 들어가는지 보여 주고, 서식은 영역별 최소 내용을 담는다. (2) 브라질과 미국 주처럼 요청 시 의무를 두는 방식[19, 24]에서는 판매자나 약국이 한 품목의 점자 라벨을 빨리 만들어야 한다. 파이프라인은 레코드에서 검사된 라벨을 한 번에 만든다. (3) 한국 의약품 규정[7]과 EU의 의약품 내용 확대[14]처럼 제품군별로 단계적 의무를 두는 방식에는 많은 제품에서 일관된 출력이 필요하다. 벤치마크는 그 일관성을 재고 실패하는 곳을 보고한다. (4) 실태조사와 보고 의무에는 측정할 지표가 필요하다. 점자 표시 제품 비율[37, 39]에 파이프라인이 라벨마다 보고하는 왕복·규정 검사 결과를 더할 수 있다. (5) 공공 점역·검사 도구가 있으면 소규모 업체는 점역·교정사 검토와 금형 비용 정도만 내면 되고, 이는 규제기관이 업계에서 들은 검수 부담[44]에 대한 답이 된다. 화장품법은 이미 행정적·재정적 지원 근거를 두고 있고[4], 한국은 EU 회원국[29]과 달리 이 수단들을 고르는 데 단일시장 제약을 받지 않는다. 파이프라인이 어느 수단을 고를지 정하지는 않는다. 다만 모든 수단에 대해 나오는 반론, 즉 올바른 다국어 점자를 만드는 비용이 너무 크다는 주장과 맞닿는다. 공개 구성요소로 점자를 만들고 검사할 수 있으며, 점역·교정사 검토와 금형 비용은 여전히 든다.

### 4.4 접근의 동등성

1.5절의 틀에서 이 작업의 척도는, 시장에 나오는 제품과 언어에 대해 시각장애 독자가 비장애 구매자가 포장 앞면에서 얻는 정보를 얻을 수 있는가이다. 점자 라벨 제품의 판매량은 이를 재지 못하고, 시각장애 구매자가 적은 것은 일부 라벨 부재의 결과다. 협약 제9조[1]와 장애인차별금지법 제21조[2]의 의무는 접근에 붙는다. 공개되고 검사 가능한 파이프라인은 1.5절의 두 번째 독자, 즉 감독관, 국회 보좌진, 옹호 단체가 라벨 점자 내용을 확인할 길도 준다.

### 4.5 확장성

설계는 점자 체계와 영역을 데이터로 다룬다. 새 체계는 언어 등록부 항목 하나이고, 엔진이 새로우면 모듈 하나를 더한다. liblouis는 이미 중국 국가통용맹문(zhcn-cbs), 베트남어, 프랑스어 표를 갖추고 있다[46]. 중국어는 성조 표기, 여러 음을 가진 글자, 홍콩과 대만의 별도 체계에 주의해야 한다. 새 영역은 로더 모듈 하나와 등록 한 줄이다. 같은 틀은 소비자나 노동자에게 닿는 다른 규제 문서에도 쓸 수 있다. 의약품 첨부문서, 화학물질 등록·평가 관련 고지, 알레르기 밖의 식품 표시, 법정 고지문이다. 평가 계층(해설서 정답 세트, 왕복, 규정 검사기, 구현 간 일치도, 적합도)도 파이프라인과 함께 옮겨 간다.

### 4.6 한계

점자 독자가 출력을 시험한 적이 없고, 점역·교정사가 검토한 적도 없다. 정답 세트로 수정 사항을 찾았으므로 98.2%는 낙관적이며, 해설서 예시에는 화학물질명이나 로마자 구간이 적다. 일본어 인코더는 일부 문장부호에 칸이 없고, 입력 공백 밖의 띄어쓰기를 하지 않으며, 한자 읽기를 검증 없이 pykakasi에서 가져온다. 화장품 행은 이용 약관 때문에 공개할 수 없는 KCIA 표본에 기대고 있으며, 공개된 식약처 성분 서비스로 대체할 수 있다. 영어·스페인어 왕복 실패 일부는 liblouis 역변환의 부산물이라 점자가 틀렸다는 뜻이 아닐 수 있다. 한국어 인코더에는 라벨 문구가 쓰는 일부 기호("…", "&", "#", "+", "%", 그리스 문자 등)의 칸이 없다. 이제 검증이 이를 잡아, 점자에 그런 문자가 든 한국어 화학제품 용어 98개와 의약품명 23개를 실패로 처리했다. 이 용어들은 포장에 넣기 전에 인코더 규칙을 더하거나 점역사가 기호마다 표기 방법을 정해야 한다. 한국어 점자 속 로마자 대문자 표기는 두 한국어 구현이 다르며 결론이 나지 않았다. 시편을 엠보싱하거나 인쇄하지 않았고, 가이드라인이 0.4–0.9 mm로 정하고 ISO 17351이 의약품 포장에 대해 다루는 점 높이도 재지 않았다[70]. 식품과 포장재 세트는 작다. 세 면은 기준 크기이고, 격자는 가이드라인 범위 안의 한 선택이다. 자간을 좁히면 칸이 늘어난다. 벤치마크는 용어를 재고, 라벨은 레코드다.

### 4.7 향후 연구

세 단계가 이어진다. 첫째, 점역·교정사가 표지 항목과 무작위 표본 출력을 검토하고 숫자-붙임표-한글 공백에 대한 판단을 내리게 한다. 둘째, 소규모 제조사와 함께 시편을 엠보싱하거나 UV 인쇄하고 점 높이를 가이드라인 기준으로 잰다. 셋째, 한국어와 일본어 점자 독자와 함께 1층 필드와 두 층 라벨을 평가한다.

## 5. 결론

공개 구성요소로 제품 레코드를 한국어·영어·스페인어·일본어의 인쇄 직전 점자로 바꾸고, 면 크기에 맞추고, 규정과 자기 자신에 대해 검사할 수 있다. 국가 해설서 예시에서 한국어 인코더는 다섯 가지를 고친 뒤 284개 중 279개와 일치했고, 규제 용어 12,351개에 걸친 벤치마크는 실패가 생기는 자리를 찾아냈으며, 그중에는 한국 점자 규정이 정하지 않은 경우가 하나 있다. 적합도 결과는 작은 포장의 1층 점자를 이름과 제품 유형으로 한정하고, 전체 목록은 두 번째 층에 맡긴다. 다음 측정에는 사람이 필요하다. 점역·교정사와 점자 독자다.

## 이해관계 공개

저자는 밝힐 이해관계가 없다.

## 연구비

이 연구는 연구비를 받지 않았다.

## 생성형 AI 사용 고지

코드 개발과 데이터 처리 스크립트 작성에 저자의 지시 아래 Claude(Anthropic)를 보조로 사용했다. 저자가 모든 출력을 검증했다.

## 데이터 가용성

파이프라인(pipeline/label), 평가 스크립트(scripts/label_pilot_eval.py), 요약 결과(results/label/pilot_v3.json), 공개 가능한 용어의 용어별 결과(results/label/pilot_terms_v3.jsonl)는 프로젝트 저장소 https://github.com/yuyongkim/inconvenience-msds (커밋 1af6a9d, 2026년 12월 2일)에 있다. KCIA 화장품 성분 항목은 사전 이용 약관에 따라 공개하지 않고 집계 통계만 공개한다. KOSHA 기반 데이터는 논문 1에 밝힌 대로 이용할 수 있다[3, 71].

## 저자 소개

김유용은 화학공학 학사 학위를 받았고, 위스콘신대학교 매디슨 캠퍼스에서 데이터 과학·정보 분석(Data Science and Information Analytics) 석사 과정을 밟고 있다. 석유화학·EPC 엔지니어링 분야에서 12년간 일했다. 화학공학과 화학안전 규제를 위한 분야 특화 대형 언어 모델·검색 시스템, 기술 규제 정보의 접근성 인프라, 한국 주식시장의 정량 분석을 연구한다. ChemEng AI(화학공학 문서를 위한 7개 출처 하이브리드 검색 시스템), EPC-KOSHA(KOSHA 기준에 대한 플랜트 엔지니어링 규제 검증 플랫폼), KOSHA-Braille(물질안전보건자료의 한국어 점자. 이 연구는 이를 제품 라벨로 넓힌다)을 개발했다.

## 참고문헌

[1] United Nations General Assembly. Convention on the Rights of Persons with Disabilities, Article 9 (Accessibility). Resolution A/RES/61/106; adopted 13 December 2006, entered into force 3 May 2008.

[2] Republic of Korea. Act on the Prohibition of Discrimination against Persons with Disabilities and Remedy against Infringement of their Rights, Act No. 8341 (2007), Article 21. Available from: https://www.law.go.kr

[3] Kim Y. KOSHA-Braille: infrastructure-grade accessibility for Korean chemical safety information. Univ Access Inf Soc. 2026;25:116. doi:10.1007/s10209-026-01381-0

[4] Republic of Korea. Cosmetics Act, Article 10(3), as amended by Act No. 20901 (promulgated 1 April 2025; Article 10(3)-(5) in force 2 July 2025). Available from: https://www.law.go.kr/LSW/lsRvsDocInfoR.do?lsiSeq=270323

[5] National Assembly of the Republic of Korea. Partial amendment to the Cosmetics Act, bill no. 2204219 (proposed 24 September 2024; discarded 13 March 2025 upon adoption of the Health and Welfare Committee alternative, bill no. 2208876). Bill Information System. Available from: https://likms.assembly.go.kr/bill/bi/billDetailPage.do?billId=PRC_V2Q4R0P9O0O6M1N3U1V7U4U3S2T6S8

[6] Ministry of Food and Drug Safety. 화장품의 점자 표시 등에 대한 가이드라인 [Guideline on braille labelling of cosmetics], guidance no. 안내서-1533-01. Cheongju: MFDS; 20 October 2026. Available from: https://www.mfds.go.kr/brd/m_1060/view.do?seq=15968

[7] Republic of Korea. Pharmaceutical Affairs Act, Article 59-2 (inserted by Act No. 18307, 20 July 2021; in force 21 July 2024). Available from: https://www.law.go.kr

[8] Ministry of Food and Drug Safety. 의약품 표시 등에 관한 규정 [Regulation on the labelling of medicinal products], MFDS Notice No. 2024-40, 22 July 2024, Article 6-3 and Annex 2-3. Available from: https://www.mfds.go.kr/brd/m_207/view.do?seq=14992

[9] European Parliament and Council. Directive 2001/83/EC on the Community code relating to medicinal products for human use, Article 56a (inserted by Directive 2004/27/EC). Consolidated text 02001L0083-20250101. Available from: http://publications.europa.eu/resource/celex/02001L0083-20250101

[10] European Commission, Enterprise and Industry Directorate-General. Guideline on the readability of the labelling and package leaflet of medicinal products for human use, Revision 1. Brussels: European Commission; 12 January 2009.

[11] European Parliament and Council. Regulation (EC) No 1272/2008 on classification, labelling and packaging of substances and mixtures, Annex II section 3.2 and Annexes III-IV. Consolidated text 02008R1272-20260701. Available from: http://publications.europa.eu/resource/celex/02008R1272-20260701

[12] European Parliament and Council. Directive (EU) 2019/882 on the accessibility requirements for products and services, Articles 2-3. Official Journal of the European Union. 2019;L 151.

[13] European Commission. Technical Regulation Information System, notification 2026/0295/ES: Spanish draft royal decree on accessible labelling of consumer products (notified 12 June 2026; standstill extended to 15 December 2026). Available from: https://technical-regulation-information-system.ec.europa.eu/en/notification/28026

[14] Council of the European Union. Position of the Council at first reading on the directive on the Union code relating to medicinal products for human use, document ST 7106/2/26 REV 2, Article 74 and Annex IV; adopted 28 September 2026. Available from: https://data.consilium.europa.eu/doc/document/ST-7106-2026-REV-2/en/pdf

[15] Medicines and Healthcare products Regulatory Agency. Best practice guidance on labelling and packaging of medicines (on Regulation 259 of the Human Medicines Regulations 2012). London: MHRA; June 2026. Available from: https://assets.publishing.service.gov.uk/media/6a4770118effd97622f53be5/Best_practice_guidance_labelling_MHRA_Final_July_2026.pdf

[16] Agência Nacional de Vigilância Sanitária. Resolução RDC nº 768, de 12 de dezembro de 2022, Arts. 85-86 (in force 3 July 2023; succeeding RDC nº 71/2009, Art. 24). Available from: https://www.normasbrasil.com.br/norma/resolucao-768-2022_480432.html

[17] People's Republic of China. 无障碍环境建设法 [Barrier-Free Environment Construction Law], adopted 28 June 2023, in force 1 September 2023, Article 37.

[18] Medical Dialogues. Braille labels, QR code, voice assistance on drugs: CDSCO seeks stakeholder comments [news report]. September 2025. Available from: https://medicaldialogues.in/news/industry/pharma/braille-labels-qr-code-voice-assistance-on-drugs-cdsco-seeks-stakeholder-comments-155027

[19] Brazil. Lei nº 13.146, de 6 de julho de 2015 (Lei Brasileira de Inclusão da Pessoa com Deficiência), Art. 69 §2. Available from: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2015/lei/l13146.htm

[20] Cabinet Office, Japan. 改正障害者差別解消法 [Amended Act for Eliminating Discrimination against Persons with Disabilities]: reasonable accommodation by private businesses mandatory from 1 April 2024 [leaflet]. Available from: https://www8.cao.go.jp/shougai/suishin/pdf/gouriteki_hairyo2/leaflet1.pdf

[21] Japanese Standards Association. JIS S 0021 Packaging: accessible design (general requirements 2000, revised 2014; Part 3, information and labelling, 2020). Available from: https://webdesk.jsa.or.jp/preview/pre_jis_s_00021_003_000_2020_j_ed10_ch.pdf

[22] US Access Board. Best practices for making prescription drug container label information accessible, developed under Section 904 of the Food and Drug Administration Safety and Innovation Act (Pub. L. 112-144); July 2013. Available from: https://www.access-board.gov/rx/fda-section-904.html

[23] US Government Accountability Office. Prescription drug labels: actions needed to increase awareness of best practices for accessible labels for individuals who are blind or visually impaired. GAO-17-115. Washington, DC: GAO; 9 December 2016. Available from: https://www.gao.gov/products/gao-17-115

[24] State of California. Business and Professions Code §4076.8, added by AB 1902 (Ch. 330, Stats. 2024), effective 1 January 2025.

[25] State of Colorado. HB24-1115, Prescription Drug Label Accessibility (Session Laws 2024, ch. 321); pharmacy duties from 1 July 2025.

[26] State of Minnesota. Minnesota Statutes §151.212, subd. 4 (Laws 2024, ch. 127, art. 60, s. 10). Available from: https://www.revisor.mn.gov/statutes/cite/151.212

[27] State of Washington, Pharmacy Quality Assurance Commission. WAC 246-945-026 to 246-945-029 (WSR 25-04-003, adopted 22 January 2025).

[28] State of Iowa. H.F. 2585 (2026 Iowa Acts, ch. 1125), Iowa Code §155A.49; accessible labels on request by 1 January 2027. Available from: https://www.legis.iowa.gov/docs/publications/iactc/91.2/CH1125.pdf

[29] Assemblée nationale. Question écrite n° 40924 (V. Ledoux), answer of the Ministry for Persons with Disabilities, 7 December 2021. Available from: https://www.assemblee-nationale.fr/dyn/15/questions/QANR5L15QE40924

[30] European Commission. Enhancing the strategy for the rights of persons with disabilities up to 2030, COM(2026) 541 final. Brussels; 6 May 2026.

[31] Accessibility Standards Canada. Procurement of accessible goods: technical guide. August 2025. Available from: https://accessible.canada.ca/creating-accessibility-standards/procurement-accessible-goods/4-introduction

[32] Therapeutic Goods Administration. Consultation: updates to Australian medicines labelling rules. Canberra: TGA; May 2024. Available from: https://consultations.tga.gov.au/medicines-regulation-division/updates-to-australian-medicines-labelling-rules/

[33] New Zealand Government. Confirming the status of the Accessibility for New Zealanders Bill [Cabinet paper]. 2024. Available from: https://www.whaikaha.govt.nz/assets/Cabinet-Papers/Hon-Louise-Upston/Cabinet-Paper-Confirming-the-status-of-the-Accessibility-for-New-Zealanders-Bill.pdf

[34] Lee J, Chief Expert Adviser, Health and Welfare Committee. 화장품법 일부개정법률안 검토보고 (김예지의원 대표발의, 의안번호 2204219) [Review report on the partial amendment to the Cosmetics Act, bill no. 2204219]. Seoul: National Assembly; November 2024. p. 7-9. Available from: https://likms.assembly.go.kr/bill/billDetail.do?billId=PRC_V2Q4R0P9O0O6M1N3U1V7U4U3S2T6S8

[35] National Assembly Health and Welfare Committee, First Bill Review Subcommittee. Minutes of the 418th session, 3 December 2024. Available from: https://record.assembly.go.kr/assembly/viewer/minutes/xml.do?id=52502&type=view&item=item23

[36] National Assembly Health and Welfare Committee, First Bill Review Subcommittee. Minutes of the 422nd session, 19 February 2025. Available from: https://record.assembly.go.kr/assembly/viewer/minutes/xml.do?id=52744&type=view

[37] Park JT. 시각장애인 식품 점자 표기 소비자문제 실태조사 [Survey of consumer problems with braille on food for people with visual impairments]. Eumseong: Korea Consumer Agency; 2022.

[38] Kukinews. Korea Consumer Agency survey of braille on food products [in Korean]. 14 September 2022. Available from: https://www.kukinews.com/article/view/kuk202209140141

[39] Money Today. 식품 점자표기 1위 롯데칠성·2위 오뚜기… "전체 식품 중 1%도 안 돼" [Braille on food: under 1% of all products, in Korean]. 1 September 2025. Available from: https://www.mt.co.kr/thebio/2025/09/01/2025090115052085008

[40] Lee SM, Oh YJ. Experiences and needs of people with visual impairments concerning braille markings on drug packets. Korean J Vis Impair. 2021;37(1):161-179. doi:10.35154/kjvi.2021.37.1.161

[41] Almukainzi M, Almuhareb A, Aldwisan F, Alquaydhib W. Medication use patterns in the visually impaired in Saudi Arabia and the importance of applying Braille labeling. Saudi Pharm J. 2020;28(3):274-280. doi:10.1016/j.jsps.2020.01.006

[42] Thadikaran GB, Singh SK. Navigating the need for accessible labelling through the narratives of consumers with visual impairment in India. Br J Vis Impair. 2026;44(2):287-298. doi:10.1177/02646196241285276

[43] Kim YI, Lee TH. 시각장애인의 점자에 관한 인식과 점자 사용 실태 [An investigation of the perspectives and current status on the use of braille among individuals with visual impairments]. Korean J Vis Impair. 2015;31(3):157-177.

[44] CNC News. MFDS commissioner visits a cosmetics manufacturer that applies braille [in Korean]. 2 November 2026. Available from: https://www.cncnews.co.kr/news/article.html?no=11394

[45] Douglas G, Weston A, Whittaker J, Wilkins SM, Robinson D. An investigation of the height of embossed braille dots for labels on pharmaceutical products. J Vis Impair Blind. 2009;103(10):662-667. doi:10.1177/0145482X0910301009

[46] liblouis developers. liblouis: an open-source braille translator and back-translator, version 3.39.0 [software]. 2026. Available from: https://github.com/liblouis/liblouis

[47] Abdullah A. I'm sorry, but I can't help with braille: revealing accessibility failures in state-of-the-art LLMs. arXiv:2607.11893 [preprint]; accepted at the LTEDI Workshop, ACL 2026. doi:10.48550/arXiv.2607.11893

[48] An J, Kim D, Kang K. LLM-based system for enhanced text-to-braille translation: incorporating contextual awareness and automated verification. In: Proceedings of the 41st ACM/SIGAPP Symposium on Applied Computing. New York: ACM; 2026. p. 823-830. doi:10.1145/3748522.3779765

[49] Zhang J, Mo F, Chen Z, Han X, Liu K, Lu CT. BrailleBench: investigating multi-criteria braille comprehension in large language models. arXiv:2608.27268 [preprint]. 2026. doi:10.48550/arXiv.2608.27268

[50] Huang T, Zhu Z, Xing H, Shao Z, Yu Z, Yang C, He J, Liu X, Bu J. BrailleLLM: braille instruction tuning with large language models for braille domain tasks. arXiv:2510.18288 [preprint]; accepted to EMNLP 2025. doi:10.48550/arXiv.2510.18288

[51] Hahn J, Cho Y, Lee H, Lee H, Han E. 의약품 점자 표시 국내외 가이드라인의 비교분석 연구 [Comparison and analysis of domestic and foreign guidelines for braille labeling of drugs]. Yakhak Hoeji. 2024;68(5):352-361. doi:10.17480/psk.2024.68.5.352

[52] Feng Z, Liu X, Huang Z. Lack of braille labelling and instructions on Chinese pharmaceutical packaging. Disabil Soc. 2024;39(12):3340-3345. doi:10.1080/09687599.2024.2345343

[53] Leat SJ, Ahrens K, Krishnamoorthy A, Gold D, Rojas-Fernandez CH. The legibility of prescription medication labelling in Canada: moving from pharmacy-centred to patient-centred labels. Can Pharm J. 2014;147(3):179-187. doi:10.1177/1715163514530094

[54] 秋山滋男, 宮本悦子, 毎田千恵子, 堀祐輔, 土井信幸. 視覚障害患者の服薬支援を考慮した点眼薬の製品開発状況に関する医薬品製造販売業者への意識調査 [Survey of marketing authorisation holders on eye-drop product development that supports medication use by visually impaired patients]. Applied Therapeutics. 2023;18:1-8. doi:10.24783/appliedtherapeutics.18.0_1

[55] Habibullah A, AlHammoud FM, Habibullah M, Al-Sallami HS. Interventions to improve the safe and effective use of medicines among visually impaired patients: a systematic review. J Pharm Policy Pract. 2026;19(1):2759557. doi:10.1080/20523211.2026.2759557

[56] Alvarez BA, Cardozo J, Barriga MF, Rada LC. Systematic review on the design and implementation of the braille system on packaging. IET Conf Proc. 2025;2025(3):168-176. doi:10.1049/icp.2025.1111

[57] Ministry of Culture, Sports and Tourism. 한국 점자 규정 [Korean Braille Rules], Notice No. 2017-15. Sejong: MCST; 2017.

[58] National Institute of Korean Language. 『2017 개정 한국 점자 규정』 한글 점자 규정 해설 [Commentary on the Hangul rules of the Korean Braille Rules, 2017 revision]. Publication no. 11-1371028-000702-01. Seoul: NIKL; 2018.

[59] pykakasi: kana-kanji converter for Python [software]. Available from: https://github.com/miurahr/pykakasi

[60] Korean Cosmetic Association. 화장품 성분사전 [Cosmetic ingredient dictionary] and terms of use, Article 9. Available from: https://kcia.or.kr/cid/

[61] Ministry of Employment and Labor. 화학물질의 분류·표시 및 물질안전보건자료에 관한 기준 [Standard for the classification and labelling of chemicals and safety data sheets], MOEL Notice No. 2026-26, Annex 2 (in force 24 April 2026). Available from: https://www.law.go.kr

[62] GHS関係省庁連絡会議 [Japanese Inter-ministerial Committee on GHS]. 化学品の分類および表示に関する世界調和システム（GHS）改訂9版 日本語版 附属書3 (仮訳) [GHS Revision 9, Japanese provisional translation, Annex 3]. Tokyo: Ministry of Economy, Trade and Industry. Available from: https://www.meti.go.jp/policy/chemical_management/int/files/ghs/GHS_rev9_jp_annex2-3_rev.pdf

[63] Ministry of Climate, Energy and Environment. 안전확인대상생활화학제품 지정 및 안전·표시기준 [Designation of household chemical products subject to safety confirmation and their safety and labelling standards], Notice No. 2026-215, Annex 1 (1 September 2026). Available from: https://www.law.go.kr

[64] Ministry of Food and Drug Safety. 의약품 제품 허가정보 서비스 [Drug product approval information service], DrugPrdtPrmsnInfoService07. Korea Public Data Portal. Available from: https://www.data.go.kr

[65] Republic of Korea. Enforcement Rule of the Act on Labeling and Advertising of Foods, Annex 2, I.1.A (amended 30 December 2024; further amended by Ordinance of the Prime Minister No. 2173, 26 November 2026, with effect from 1 January 2028). Available from: https://www.law.go.kr

[66] European Parliament and Council. Regulation (EU) No 1169/2011 on the provision of food information to consumers, Annex II. Consolidated text 02011R1169-20250401. Available from: http://publications.europa.eu/resource/celex/02011R1169-20250401

[67] Japan. 食品表示基準 [Food Labelling Standards], Cabinet Office Ordinance No. 10 of 2015, Appended Table 14; and Consumer Affairs Agency notice on allergen labelling. Available from: https://laws.e-gov.go.jp/api/1/lawdata/427M60000002010

[68] Ministry of Climate, Energy and Environment. 분리배출 표시에 관한 지침 [Guideline on separate-discharge marking], Notice No. 2026-189, Annex (23 July 2026). Available from: https://www.law.go.kr

[69] European Commission. Commission Decision 97/129/EC establishing the identification system for packaging materials pursuant to Directive 94/62/EC, Annex I. Official Journal of the European Communities. 20 February 1997;L 50:29.

[70] International Organization for Standardization. ISO 17351:2013 Packaging: Braille on packaging for medicinal products. Geneva: ISO; 2013.

[71] Kim Y. inconvenience-msds: Korean chemical safety MSDS in braille [dataset]. Hugging Face Datasets; 2026. Available from: https://huggingface.co/datasets/Yuyongkim/inconvenience-msds

## 그림 설명

**그림 1.** 관할·제품군별 점자 표시 정책(2026년 11월 29일 기준). 표 1을 수단별로 나눠 격자로 그렸다. 칸이 어두울수록 의무가 강하다. 순서대로 포장 의무, 요청 시 의무, 법률상 장려, 임의, 확인된 규정 없음이다. 빗금 칸은 아직 포장에 대한 의무가 아니다. 안(스페인, 인도)이거나, 규제 당국이 점자를 요구하도록 지시하는 법률(중국)이다. 괄호 안은 점자가 아닌 촉각 표시(CLP에 따른 EU·프랑스 가정용 화학제품, 일본 임의 표준), EU 규정을 통한 의무, 약국이 요청하면 접근 가능한 라벨을 제공해야 하는 미국 5개 주를 뜻한다.

**그림 2.** 라벨 파이프라인. 생산 경로는 제품 레코드 하나를 다섯 단계를 거쳐 네 점자 체계의 인쇄 직전 점자로 바꾼다. 2층 내용(전체 성분·유해성 목록)은 구성 단계에서 점자 아닌 경로(마커와 음성)로 빠진다. 벤치마크 경로는 같은 부호화·검증 코드를 어휘 말뭉치, 해설서 정답 세트, liblouis 기준선에 돌린다.

**그림 3.** 예시 레코드(가상 상표 '소라', 토너)의 1층 필드를 식약처 격자로 35 × 25 mm 면에 놓은 모습. 그림을 170 mm 너비로 인쇄하면 실물 크기다. 실선은 면 가장자리, 점선은 4 mm 여백이다. 채운 점은 면의 수용량(4칸 × 2줄) 안에 있고, 빈 점은 들어가지 않는 칸이다. 점자, 줄바꿈, 판정은 파이프라인 코드에서 나온다.

**그림 4.** 식약처 격자에서 영역·점자 체계별 용어당 점자 칸 수와 기준 면의 수용량. 가는 선은 10에서 90 백분위, 굵은 막대는 25에서 75 백분위, 흰 점과 오른쪽 숫자는 중앙값이다. 음영 띠는 8칸 이하(35 × 25 mm 앞면, 4칸 × 2줄), 32칸 또는 34칸 이하(60 × 45 mm 앞면, 8 × 4; 110 × 30 mm 옆면, 17 × 2), 모든 면보다 긴 범위다. 수용량은 상한이다. 배치 단계가 줄을 나눌 안전한 자리를 찾지 못하면 수용량 안의 용어도 들어가지 않는다. 가로축은 로그 눈금이다.

**그림 5.** 식약처 격자에서 각 기준 면에 들어가는 용어 비율, 영역·점자 체계별. 원: 35 × 25 mm 앞면(4칸 × 2줄), 사각형: 60 × 45 mm 앞면(8 × 4), 삼각형: 110 × 30 mm 옆면(17 × 2).

**그림 6.** 실패가 하나 이상 있는 영역·점자 체계별 왕복 실패 원인. 막대는 검증에 실패한 용어 수다. 점자가 원문으로 복원되지 않았거나 점자 영역 밖 문자를 담은 경우다. 원인은 고정 목록에서 처음 맞는 유형으로 정하고, 맞는 유형이 없으면 '기타'로 센다.

## 그림 대체 텍스트

**그림 1 대체 텍스트.** 12행 4열 격자. 행은 표 1의 관할(한국부터 인도까지), 열은 의약품, 화장품, 식품, 가정용 화학제품이다. 각 칸에 수단 이름이 적혀 있고 의무가 강할수록 어둡다. 의약품 열은 대부분 검은색이다. 한국, EU, 스페인, 영국, 프랑스, 브라질은 의무이고 중국은 빗금이며, 미국은 5개 주의 요청 시 의무, 인도는 빗금 친 임의 안, 캐나다, 호주·뉴질랜드, 일본은 규정 없음이다. 나머지 세 열에는 점자 의무 칸이 없다. 검은 칸 두 개(EU·프랑스 가정용 화학제품)는 촉각 표시다. 이 세 열에서 브라질은 요청 시 의무, 중국은 장려, 스페인은 빗금 친 요청 시 의무 안, 한국과 일본은 임의이고, 나머지 칸은 규정 없음이다.

**그림 2 대체 텍스트.** 흐름도. 화살표로 이은 상자 여섯 개가 한 줄로 놓인다. 제품 레코드, 구성, 부호화(한국어 2017 규정, 영어 en-ueb-g1, 스페인어 es-g1, 일본어 가나 인코더), 배치, 검증(왕복과 한국어 규정 검사기), 내보내기(금형 SVG, 교정 SVG, A4 PDF, BRF). 구성 단계에서 점선 화살표가 2층 상자로 이어지며, 이 상자는 점자 아닌 마커·음성 경로로 보내는 전체 목록이다. 아래에는 어휘 말뭉치, 해설서 정답 세트, 기준선 상자 세 개가 부호화와 검증으로 화살표를 보낸다.

**그림 3 대체 텍스트.** 가로 35, 세로 25 밀리미터 사각형 네 개. 각 사각형 안쪽 4 밀리미터에 점선 테두리가 있다. 한국어 '소라 토너': 점자 8칸이 4칸씩 두 줄로 모두 테두리 안에 있다. 판정은 들어감. 영어 'Sora Toner': 네 줄이 필요하고 아래 두 줄은 사각형 아래에 빈 원으로 그려진다. 판정은 두 줄 자리에 네 줄 필요. 스페인어 'Tónico Sora': 같은 모양, 같은 판정. 일본어 'ソラ 化粧水': 두 줄이며 둘째 줄이 6칸이라 마지막 두 칸이 오른쪽 테두리 밖에 빈 원으로 그려진다. 판정은 4칸 줄에 6칸 단어. 오른쪽 아래에 10 밀리미터 축척 막대가 있다.

**그림 4 대체 텍스트.** 영역·점자 체계마다 한 행씩 17행인 범위 그림. 가로축은 점자 2칸에서 128칸까지 로그 눈금이다. 배경 띠가 8칸 이하, 32칸 또는 34칸 이하, 그보다 긴 범위를 나눈다. 중앙값은 한국어 성분명 20, 영어·스페인어 INCI명 31, 화학제품 용어는 한국어 57, 영어 26, 스페인어 57, 일본어 28, 의약품명은 한국어 15, 영어 24, 알레르기 유발 성분명 4에서 9, 포장재 용어 5에서 7이다. 식품·포장재 용어는 대부분 8칸 안에 있고, 성분명·물질명·의약품명은 가운데 띠나 그 너머에 있다.

**그림 5 대체 텍스트.** 영역·점자 체계마다 한 행씩 17행이고 가로축은 0에서 100 퍼센트인 점 그림. 각 행에 35 × 25 밀리미터 면은 원, 60 × 45 밀리미터 면은 사각형, 110 × 30 밀리미터 면은 삼각형으로 표시한다. 원은 화장품·화학제품·의약품에서 0 근처이고 가장 높은 것이 한국어 의약품 8.3 퍼센트이며, 식품은 42.9에서 86.2 퍼센트, 포장재는 0에서 33.3 퍼센트다. 사각형과 삼각형은 스페인어 화학제품 용어의 9.4와 13.1 퍼센트부터 여러 식품·포장재 행의 100 퍼센트까지 퍼져 있고, 한국어 의약품은 93.1과 96.5 퍼센트다.

**그림 6 대체 텍스트.** 영역·점자 체계별로 묶은 가로 막대그래프. 한국어 화장품 1,380개 중 실패 10건: 기타 6, 로마자-붙임표-한글 3, 숫자-붙임표-한글 1. 한국어 화학제품 2,259개 중 266건: 숫자-붙임표-한글 137, 점자 영역 밖 문자 98, 로마자-붙임표-한글 16, 마침표 앞 로마자 11, 로마자와 붙은 한글 3, 기타 1. 영어 화학제품 2,244개 중 20건: 기타 8, 역변환에서 사라진 대문자 7, 말줄임표나 괄호 5. 스페인어 화학제품 244개 중 47건: 말줄임표나 괄호 47. 일본어 화학제품 230개 중 88건: 가나 점자 칸이 없는 문장부호 88. 한국어 의약품 1,650개 중 46건: 점자 영역 밖 문자 23, 로마자와 붙은 한글 17, 한글 낱말 안의 마침표 3, 숫자-붙임표-한글 2, 마침표 앞 로마자 1.
