# 조준 없이 화장품 라벨 읽기: 점자가 닿지 않는 곳에서의 공개 피듀셜 마커와 구조화된 성분 요약

김유용
소속: University of Wisconsin-Madison, Madison, WI 53706, USA
Email: yuyongkim@gmail.com
ORCID: 0009-0006-4842-666X

---

## 초록

**목적.** 30 mL 화장품 용기에 점자로 담을 수 있는 것은 제품명 정도이다. 향료 알레르기가 있는 이용자에게 필요한 성분표는 라벨에서 가장 긴 글이다. 이 보고는 점자가 담지 못하는 라벨 내용에 닿는 경로를 시험한다.

**방법.** 경로는 두 요소로 이루어진다. 첫째, 조준이 필요 없는 인식이다. 상용 솔루션 NaviLens의 라이선스 조건을 조사하고, 공개 대안인 ArUco 피듀셜 마커의 검출률을 합성 장면에서 마커 크기, 축 이탈 각도, 용기 곡률, 정반사 하이라이트에 걸쳐 측정하였다. 둘째, 성분 요약기는 INCI 성분표를 함량 순서로 나누고, EU 표시 대상 향료 알레르겐을 표시하고, 음성 출력용 평문 요약을 낸다. 요약기의 알레르겐 한글 표기는 대한화장품협회 성분사전과 대조하였고, 요약기를 Open Beauty Facts의 실제 제품 성분표 12,928건으로 평가하였다.

**결과.** 평면에서는 마커가 화면 폭의 3.4%를 차지하면 축에서 70° 벗어나도 모두 검출되었다. 원통에서는 마커가 둘레의 20%를 차지하는 세럼 병에서 내성이 15°로, 40%인 립밤에서 정면으로 줄었다. 하이라이트 정점 130(255 기준)까지는 모든 조건에서 검출되었고 210에서는 모두 실패하였다. 요약기는 알레르겐 26종 중 12종의 한글명을 갖고 있었고 틀린 것은 없었다. 사전 표기를 채택해 25종으로 늘렸다. 실제 제품 성분표에서 요약기는 알레르겐 언급의 94.2%를 표시하였다. 성분표 분리 규칙을 고치기 전에는 88.5%였다.

**결론.** 상용 라이선스 없이 비조준 경로가 성립한다. 그 한계는 포장 면적과 용기 곡률이 정한다. 요약은 라벨에 적힌 것을 전하며 안전성을 판단하지 않는다.

**키워드:** 접근성; 시각장애; 비조준 스캔; 피듀셜 마커; 화장품 성분; 음성 출력

---

## 1. 서론

선행 연구[1]에서 공개한 MSDS 점자 코퍼스는 지면을 전제한다. 화장품 포장에는 지면이 없다. 작은 포장의 점자에는 제품명과 유형이 들어간다. 이 보고는 라벨의 나머지를 다룬다.

이는 시리즈의 경계 사례이다. 앞선 접근이 확장되지 않는 도메인이며, 접근 경로 자체가 달라져야 한다. 포장을 찾고, 보지 않고 식별하고, 내용을 듣는 순서이다.

### 1.1 코드를 찾는 것이 과업이다

일반 QR 코드는 프레이밍을 요구한다. 알려진 위치에서, 대략 정면으로, 충분히 가까이, 흔들림 없이 촬영해야 한다. 이 넷은 모두 시각적 전제이다. 시각장애 소비자에게는 코드를 찾는 것 자체가 과업이며, 일반 QR 코드는 자기 위치에 대한 단서를 주지 않는다.

시각장애인용 카메라 보조 연구는 이 문제를 15년 넘게 기록해 왔다. Tekin과 Coughlan은 바코드를 해독하기 전에 음성 신호로 사용자를 바코드 쪽으로 안내하는 휴대전화 판독기를 만들었다[2]. 시각장애인 5명이 참여한 후속 평가에서 이들은 바코드를 찾는 일을 판독의 전제 조건으로 기술한다[3]. Manduchi와 Coughlan은 시각장애인 18명에게 인식 앱으로 목표물을 겨누게 했고, 많은 경우 카메라 시야각을 넓혀도 도움이 되지 않았으며 오히려 나빠지기도 했다[4]. Gurari 등은 VizWiz 수집본에서 시각장애인이 찍은 사진의 품질이 낮은 경우가 많음을 보였고[5], Chiu 등은 필요한 대상의 일부가 화면에서 빠지는 프레이밍 불량을 이런 사진의 품질 결함 중 하나로 주석한다[6].

### 1.2 찾히도록 설계된 코드

한 가지 해법은 코드 자체를 찾기 쉽게 만드는 것이다. Coughlan과 Manduchi는 휴대전화를 고정한 상태에서 약 10 m까지 검출되는 색 표적을 설계하였다[7]. Sáez 등은 시각장애인 안내용으로 촘촘하면서도 먼 거리에서 읽히는 색 마커를 발표하였다[8]. NaviLens는 스페인 기업 Neosistec이 알리칸테 대학과 함께 개발한 색 코드이며[9], 뉴욕 버스 정류장[10]과 2020년 영국 켈로그 코코팝스 포장 시범[11]에 배포되었다. NaviLens 코드를 발행하려면 회사의 라이선스가 필요하며, 공개 가격 정보는 찾지 못하였다.

Accessible QR(Zapvision)은 다른 길을 택한다. 일반 QR 코드의 한 모서리 둘레에 점과 선을 더해, 업체 앱이 더 먼 거리에서 코드를 검출하게 한다. 업체는 15 mm 코드가 1.10 m에서 제품 분류와 거리를, 약 60 cm에서 제품 정보를 음성으로 알린다고 밝히며, 도입 기업으로 Unilever, Bayer, Diageo를 든다[12]. Baker 등은 촉각 그래픽용 음성 QR 판독기에 촬영 안내를 더하고 전맹·저시력 참가자 10명과 시험하였다[13].

소비자는 점자와 함께 이런 코드를 중시한다. 인도의 시각장애 소비자 12명을 면담한 연구에서 점자와 QR 코드의 조합이 가장 유익한 전략으로 꼽혔다[14].

### 1.3 이 보고가 더하는 것

위의 코드 중 NaviLens와 Accessible QR은 업체 앱으로 읽으며, 색 표적과 음성 QR 판독기는 길 찾기와 촉각 그래픽을 위해 만들어졌다. 이 보고는 무료 피듀셜 마커 라이브러리가 화장품 포장에 같은 비조준 속성을 줄 수 있는지, 그리고 용기 곡률과 광택이 그것을 어디까지 제한하는지를 묻는다. 여기에 음성 출력용 성분표 요약을 짝지우고, 그 요약을 실제 제품의 성분표로 평가한다.

## 2. 방법

### 2.1 공개 대안의 선정

ZXing, ZBar, html5-qrcode 등 공개 스캐너는 QR·바코드를 읽으나 비조준 속성을 제공하지 않는다. QR의 프레이밍 요구를 그대로 상속하므로 이용자 관점에서 달라지는 것이 없다.

비조준 속성을 갖는 공개 기술은 피듀셜 마커이다. OpenCV에 포함된 ArUco[15]와 AprilTag[16]는 한 장의 영상에서 마커의 자세 전체를 복원하는 공개 피듀셜 체계이다. 개발자들은 카메라가 움직이고 마커가 임의의 위치에 놓이는 장면을 상정하고 만들었으므로, 거리와 각도에서의 검출이 설계에 포함되어 있다.

### 2.2 검출 성능 측정

주장 대신 측정하였다. `DICT_4X4_50` 사전의 마커를 렌더링하고, 수직축 기준 원근 왜곡을 적용하여 축 이탈을 모사한 뒤, 가우시안 블러(σ=0.8)와 센서 잡음(σ=6)으로 열화시켜 1280×720 프레임 중앙에 배치하였다. 조건당 잡음 시드 12개를 사용하였다. 3.1절과 3.3절은 같은 장면에 곡률과 정반사 하이라이트를 더한다. 조건 종류마다 장면 하나와 그에 대한 검출 결과를 그림 1에 보였다.

### 2.3 성분 요약

INCI 성분표를 그대로 낭독하면 구조 없는 음절의 연속이 된다. 요약기는 세 축으로 재구성한다.

**함량 순서.** INCI는 함량 내림차순으로 기재되므로 위치가 정보를 담는다. 평면적 낭독은 이를 버린다. 요약기는 목록을 대역으로 나누고 상위를 분리하여 읽는다.

**표시 대상 향료.** 요약기는 EU 화장품 규정 1223/2009 부속서 III에서 가져온 향료 알레르겐 26종을 보유한다[17]. 이들은 함량 역치를 넘으면 성분표에 기재해야 한다. 규정 (EU) 2023/1545는 채택 시점에 개별 표시 대상이 24종이라고 적고 56종을 추가하였으며, 이를 표시하지 않은 제품은 2026년 7월 31일 이후 EU 시장에 출시할 수 없다[18]. 요약기는 보유 목록 중 라벨에 있는 것을 영문과 한글로 보고하며, 추가된 56종은 아직 보유하지 않는다.

문구가 중요하다. 출력은 이들이 표시 규정상 기재 대상임을 밝히고, 위험하다는 뜻이 아님을 명시한다. 경고 어조로 낭독되는 알레르겐 목록은 본 연구가 할 자격이 없는 안전성 주장이 된다.

한글 표기가 중요한 이유는 더 무미건조하다. 국내 유통 용기에는 linalool이 아니라 '리날룰'이 인쇄되므로, 대조는 올바른 한글을 보유하고 있느냐에 달린다. 한 음절이라도 틀린 표기는 오류를 일으키지 않는다. 해당 알레르겐이 평범한 성분으로 낭독되고, 이용자는 아무것도 없다고 듣는다. 실제로 사람을 다치게 하는 실패 양상은 이 조용한 누락이므로, 자체 음차를 신뢰하지 않고 26종 전부를 대한화장품협회 성분사전[19]과 대조하였다.

**어근 분해.** 성분명은 선행 코퍼스를 위해 만든 화학명 어근 사전(프로젝트 저장소의 pipeline/morphology.py)으로 분해한다. 산업 화학물질을 명명하는 라틴·그리스 어근이 화장품 성분도 명명하므로 같은 사전을 쓸 수 있다. 라벨이 영문인 경우 동일 사전의 영문 측을 사용한다. 어근은 성분별 데이터로 화면이나 점자 디스플레이에 제공하며, 음성 요약에는 넣지 않는다.

출력은 마크업 없는 평문이며, 공개 점자 인코더[1]를 그대로 통과하여 점자 디스플레이로도 전달된다.

**예시.** 설명용으로 구성한 12개 성분 목록에 대한 출력을 표 1에 보였다. 실제 판매 제품의 성분표가 아니다. 요약기는 영문 표기와 한글 표기를 같은 방식으로 읽었다. 성분 12가지, 앞쪽 성분 3가지, 표시 대상 알레르겐 4가지이다. 어근은 영문명 12개 중 3개, 한글명 12개 중 1개에서 찾았다.

**표 1.** 예시 INCI 성분표(12개 성분)에 대한 요약기 출력. 라벨에 인쇄되는 영문·한글 표기를 함께 보였다. 구간은 목록 내 위치에 따른다(최다, 상위, 중간, 미량). 표시는 요약기의 EU 목록에 있는 향료 알레르겐이다. 어근은 프로젝트 어근 사전에서 찾은 것이며, '-'는 찾지 못했다는 뜻이다.

| # | 영문 표기 | 한글 표기 | 구간 | 표시 | 어근 (영문 / 한글) |
|---:|---|---|---|---|---|
| 1 | Water | 정제수 | 최다 | - | - / - |
| 2 | Glycerin | 글리세린 | 상위 | - | - / - |
| 3 | Butylene Glycol | 부틸렌글라이콜 | 상위 | - | glycol, butyl / - |
| 4 | Niacinamide | 나이아신아마이드 | 중간 | - | amide / amide |
| 5 | Caprylic/Capric Triglyceride | 카프릴릭/카프릭트라이글리세라이드 | 중간 | - | - / - |
| 6 | Cetearyl Alcohol | 세테아릴알코올 | 중간 | - | - / - |
| 7 | Parfum | 향료 | 미량 | - | - / - |
| 8 | Linalool | 리날룰 | 미량 | 알레르겐 | - / - |
| 9 | Limonene | 리모넨 | 미량 | 알레르겐 | - / - |
| 10 | Citronellol | 시트로넬올 | 미량 | 알레르겐 | - / - |
| 11 | Phenoxyethanol | 페녹시에탄올 | 미량 | - | - / - |
| 12 | Hexyl Cinnamal | 헥실신남알 | 미량 | 알레르겐 | hexyl / - |

한글 목록에 대한 음성 요약은 다음과 같다. "성분 12가지. 함량이 많은 순서로 정제수, 글리세린, 부틸렌글라이콜. 표시 대상 향료 성분이 리날룰, 리모넨, 시트로넬올, 헥실신남알. 유럽 화장품 규정이 이름을 적도록 정한 성분입니다. 위험하다는 뜻이 아니라, 알레르기가 있는 사람이 확인할 수 있게 한 것입니다. 그 밖에 나이아신아마이드, 카프릴릭/카프릭트라이글리세라이드, 세테아릴알코올, 향료, 페녹시에탄올. 성분이 피부에 어떻게 작용하는지는 이 요약이 판단하지 않습니다." 영문 목록은 같은 문장에 영문 성분명이 들어간다. 3.5절은 요약기를 실제 제품 라벨로 평가한다.

## 3. 결과

평면에서의 검출률은 표 2과 그림 2에 있다.

**표 2.** 평면에서의 ArUco 검출률. 마커 크기(픽셀, 괄호 안은 1280픽셀 화면 폭 대비 비율)와 축 이탈 각도별. 4×4 마커, 가우시안 블러 σ = 0.8, 센서 잡음 σ = 6, 조건당 합성 시행 12회.

| 마커 크기 | 0° | 15° | 30° | 45° | 60° | 70° |
|---:|---:|---:|---:|---:|---:|---:|
| 200 px (15.6%) | 100% | 100% | 100% | 100% | 100% | 100% |
| 120 px (9.4%) | 100% | 100% | 100% | 100% | 100% | 100% |
| 72 px (5.6%) | 100% | 100% | 100% | 100% | 100% | 100% |
| 44 px (3.4%) | 100% | 100% | 100% | 100% | 100% | 100% |
| 24 px (1.9%) | 100% | 100% | 100% | 100% | 100% | 0% |
| 16 px (1.2%) | 67% | 100% | 100% | 25% | 8% | 0% |

정면 조건에서 검출은 12 px, 즉 화면 폭의 1% 미만까지 유지되었다. 각도 내성은 마커가 약 44 px(화면 폭 3.4%) 이상을 차지하는 한 70°까지 완전하였다.

포장으로 환산하면, 2 cm 마커는 일반적인 휴대전화 카메라에서 팔 길이 거리까지 44 px 이상을 유지한다. 소비자가 취할 만한 어떤 각도에서도 검출된다는 뜻이며, 이것이 무료 라이브러리에서 얻은 비조준 속성이다.

### 3.1 곡면에서의 재측정

화장품 포장은 대부분 원통형이다. 원통에 감긴 마커는 각도를 달리 본 평면이 아니다. 중심선에서 멀어질수록 표면이 돌아서므로 마커의 정사각형이 폭 방향으로 불균등하게 압축되며, 이는 호모그래피가 표현하지 못하는 변형이다.

마커를 원통면에 투영하여 재측정하였다(표 3). 자유 변수는 마커 폭과 용기 둘레의 비이다.

**표 3.** 원통면에서의 ArUco 검출률. 마커 폭이 용기 둘레에서 차지하는 비율과 축 이탈 각도별. 마커 120 px, 예시 용기는 20 mm 마커 기준, 조건당 합성 시행 12회. 정반사 하이라이트 없음.

| 마커 폭 / 둘레 | 0° | 15° | 30° | 45° | 60° |
|---|---:|---:|---:|---:|---:|
| 평면 (라벨 카드) | 100% | 100% | 100% | 100% | 100% |
| 0.10 (넓은 단지, 지름 70 mm) | 100% | 100% | 100% | 0% | 0% |
| 0.20 (세럼 병, 지름 30 mm) | 100% | 100% | 0% | 0% | 0% |
| 0.30 | 100% | 100% | 0% | 0% | 0% |
| 0.40 (립밤, 지름 16 mm) | 100% | 0% | 0% | 0% | 0% |
| 0.50 | 100% | 0% | 0% | 0% | 0% |

정면에서는 곡률과 무관하게 검출된다. 무너지는 것은 각도 내성이다(그림 3).

이 결과는 평면 수치를 상당 부분 되돌린다. 20 mm 마커 기준으로 넓은 단지에서는 30°까지, 세럼 병에서는 15°까지, 립밤에서는 정면에서만 읽힌다.

다른 연구도 같은 방향의 효과를 보고한다. Wang 등은 평면 마커가 곡면 물체에 맞지 않는 경우가 있다고 보고 원통면용 CylinderTag를 설계하였다[20]. 우주선 도킹에 관한 프리프린트에서 Thakur 등은 원통형 모형 위 AprilTag를 60°까지 모든 시행에서, 70°에서 56%의 시행에서 검출하였고, Fractal ArUco는 평면 표적에서 99.3%, 곡면 표적에서 21.9%였다[21]. 마커 크기와 표적이 본 연구와 달라 각도는 그대로 옮길 수 없으나, 평면에서 곡면으로 갈 때의 하락은 두 연구 모두에서 나타난다.

### 3.2 알레르겐 한글 표기

26종을 사전과 대조한 결과는 표 4과 같다.

**표 4.** 요약기 목록의 EU 표시 대상 향료 알레르겐 26종의 한글명을 대한화장품협회 성분사전[19]과 한 건씩 대조한 결과. 알레르겐 수.

| 구분 | 건수 |
|---|---:|
| 보유 표기가 사전과 일치 | 12 |
| 보유 표기가 틀림 | 0 |
| 한글명 미보유, 사전에는 존재 | 12 |
| 표준 한글명 자체가 부재 | 2 |

작성해 둔 것 중 틀린 것은 없었다. 확인할 가치가 있었던 위험은 이쪽이었다. 실제 발견은 도달 범위이다. 대조 이전의 요약기는 한국어 라벨에서 26종 중 12종만 인식하고 나머지 14종을 조용히 지나쳤다. 현재는 25종을 인식한다. 사전 표기가 있는 24종과, 자체 표기로 남긴 anisyl alcohol이다. 채택한 표로 대조를 다시 돌린 결과(2026년 12월 2일) 검색으로 일치한 것이 22종, 틀린 표기는 없었다. 향료 화학물질명으로 찾지 못한 4종은 같았다. 식물학적 이름으로 대조한 지의류 2종과 한글 항목이 없는 2종이다.

2종은 사전에 항목이 없다. hydroxyisohexyl 3-cyclohexene carboxaldehyde는 2021년 8월부터 EU 화장품에서 금지되었으므로 한국 등록부가 수록할 이유가 없다. anisyl alcohol은 표준 한글명이 존재하지 않으며, 이는 실질적 공백이다. 이를 기재하는 한국어 라벨은 제조사가 택한 표기로 적게 되고, 자동이든 사람이든 대조에 의존할 수 없다.

또 다른 2종은 식물학적 INCI로만 등재되어 있어 한글명이 지의류의 이름이다. *Evernia prunastri* 는 '참나무이끼추출물', *Evernia furfuracea* 는 '나무이끼추출물' 이다. 향료 화학물질명만으로 대조하는 요약기는 둘 다 놓친다.

### 3.3 유광

화장품 포장은 유광이며, 원통 측정은 이를 다루지 못했다. 점광원 아래의 유광 원통에는 표면이 광원과 카메라를 이등분하는 위치에 밝은 세로 띠가 생기고, 그 안에서 센서가 포화한다. 원통 모델에 Blinn-Phong 하이라이트를 더하여, 정점 밝기와 밝은 핵의 폭(마커 칸 단위)을 함께 훑었다(표 5).

**표 5.** 검출률이 12/12를 유지한 최대 정반사 정점. 정점은 0-255 센서 범위 단위이며, 핵 폭은 하이라이트의 반치폭을 마커 칸으로 환산한 값이다. 4×4 마커는 테두리를 포함하여 가로 6칸이다.

| 핵 폭 | wrap 0.10 | wrap 0.20 |
|---|---:|---:|
| 1칸 미만 | 미시행 | 170 |
| 1.4-1.6칸 | 130 | 130 |
| 2.3-2.8칸 | 130 | 150 |
| 3.9-4.6칸 | 150 | 170 |
| 7.8칸 | 170 | 미시행 |

정점 130까지는 모든 조건이 검출을 유지하였고, 210에서는 어느 조건도 살아남지 못하였다(그림 4). 그 사이에서 조건들이 갈리며, 하이라이트의 폭이 경계를 움직이는 정도는 이번 훑기의 분해능보다 작다.

기전은 마커 전체의 포화가 아니다. 로브의 정점은 폭과 무관하게 최대 강도에 도달하므로 가장 밝은 열은 언제나 같은 만큼 들린다. 달라지는 것은 함께 들리는 칸의 수이다. 한 칸보다 좁은 핵은 검출기 자신의 칸 단위 표본화에 평균되어 사라지며, 그래서 더 굽은 용기에서 가장 좁은 로브가 가장 넓은 로브만큼 견딘다.

실용적 함의는 노출에 있다. 허용되는 정점이 센서 범위의 일부이므로, 하이라이트에 노출을 맞추는 카메라는 마커를 읽고 하이라이트를 날려버리는 카메라는 놓친다. 이는 매장 조명과 무관한 촬영 측 설정이며, 둘 중 어느 쪽보다도 고치기 싸다.

### 3.4 실패의 형태

평면 측정에서 검출은 각도보다 크기에서 먼저 실패한다(그림 2). 곡면에서는 반대로 각도가 먼저 걸린다. 두 제약이 함께 작용하므로 설계 변수는 둘이다. 포장이 내줄 수 있는 면적과, 그 면적이 놓이는 곡률이다.

### 3.5 실제 라벨에서의 요약기

Open Beauty Facts는 기여자들이 포장에 적힌 성분표를 입력하거나 촬영해 올리는 화장품 제품 공개 데이터베이스이다[22]. 2026년 12월 5일 내보내기에는 제품 81,800개가 있고 그중 24,618개에 성분표가 있다. Open Beauty Facts가 성분 3개 이상으로 나누고 그중 80% 이상을 영문 INCI 분류에 대응시킨 성분표만 남기고, 같은 성분표는 한 번만 넣어 12,928건을 얻었다. 이 선별은 Open Beauty Facts의 분석기에 기대므로 우리 요약기는 어떤 성분표가 들어올지에 관여하지 않았다.

알레르겐 재현율의 기준은 문자열 검색이다. 26종 중 하나의 이름이 원문 성분표에 온전한 구로 나타나면 있는 것으로 센다. 대소문자는 무시하고, 하이픈과 공백을 같게 보며, 긴 이름부터 맞춘다. 검색은 19,859건의 언급을 찾았다. 성분표의 42.9%에 하나 이상이 있었고, 리날룰(26.2%)과 리모넨(26.0%)이 가장 많았다.

첫 실행에서 요약기의 결함 두 가지가 드러났다(표 6). 요약기는 쉼표에서만 성분표를 나누었다. 그래서 가운뎃점, 글머리 기호, 띄어 쓴 대시, 마침표로 구분한 성분표는 하나의 긴 항목으로 알레르겐 조회에 들어갔고, 각주 표시(Linalool*)나 괄호 안 CAS 번호도 정확 일치를 막았다. 또 성분이 50개 이상인 성분표에서는 함량 상위 성분 중 다섯째 이후를 읽기 순서에서 빼면서, 읽지도 않고 생략했다고 알린 수에도 넣지 않았다. 이 구분 기호들을 추가하고, 각주 표시를 지우고, 괄호 메모·숫자·하이픈 표기 차이를 무시하고 이름을 조회하게 했으며, 남는 상위 성분을 읽기 순서로 되돌렸다. 재현율은 88.5%에서 94.2%로 올랐고, 알리지 않고 성분을 빠뜨리는 성분표는 없어졌다.

**표 6.** Open Beauty Facts의 제품 성분표 12,928건에 대한 성분 요약기 평가. 3.5절에 적은 성분표 분리 규칙 수정 전후를 비교하였다. 알레르겐 언급은 원문 성분표에서 온전한 구 검색으로 찾은 EU 표시 대상 향료 알레르겐 26종의 출현이다. 읽은 성분 수는 음성 요약에 나오는 성분명의 수이다.

| | 수정 전 | 수정 후 |
|---|---:|---:|
| 문자열 검색으로 찾은 알레르겐 언급 | 19,859 | 19,859 |
| 요약기가 표시한 언급 | 17,575 (88.5%) | 18,703 (94.2%) |
| 표시했으나 검색에 없는 것 | 1 | 1 |
| 알리지 않고 성분을 빠뜨린 성분표 | 299 | 0 |
| 읽은 성분 수 중앙값(성분표 길이 중앙값) | 11 (19) | 11 (20) |

검색 밖의 표시 1건은 옳은 표시이다. 제라니올(geraniol)을 적은 한국어 라벨로, 영문 검색으로는 볼 수 없다. 아직 놓친 1,156건 중 810건(70%)은 성분명 사이에 구분 기호가 전혀 없는 성분표에 있다. 나머지는 대부분 괄호 메모, 숫자, 마침표가 알레르겐을 다른 이름에 붙여 놓은 항목에 있다. 구분 기호가 없는 성분표를 나누려면 성분 어휘집이 필요하고, 요약기에는 그것이 없다.

## 4. 논의

ArUco는 적재 정보를 담지 않는다. 마커 ID는 작은 정수이므로 ID를 제품에 대응시키는 리졸버가 필요하다. NaviLens는 이 서비스를 묶어 제공한다. Accessible QR은 가운데에 일반 QR 코드를 그대로 두므로 URL을 담고 별도 리졸버가 필요 없다[12]. ArUco에서는 리졸버를 직접 구축해야 한다.

프로토타입 단계에서는 이 비용을 감수한다. 그 대가로 누구나 라이선스 없이 마커를 인쇄하고 검출기를 돌릴 수 있으며, 성분 데이터는 리졸버를 운영하는 쪽에 남는다. 두 상용 코드가 본 연구가 모형화한 조건에서 ArUco보다 잘 검출될 수도 있다. 이를 시험하지 않았으며 6절에 한계로 적었다.

마커 경로와 포장 위 점자는 같은 라벨의 다른 부분을 맡는다. 점자는 제품을 알리고, 마커는 전체 성분표로 이끈다. 점자가 어느 체계로 얼마나 들어가는지는 이 보고의 범위 밖이다.

## 5. 범위 경계

본 파이프라인은 정보 접근만을 다룬다. 성분의 안전성을 평가하지 않고, 피부 반응을 예측하지 않으며, 제품을 순위 매기지 않는다. 이 경계는 면책 문구가 아니라 출력 텍스트 자체에 구현되어 있으며, 요약의 마지막 문장이 성분의 피부 작용을 판단하지 않음을 밝힌다.

이는 설계 제약이다. 피부과 훈련 없이 구축된 시스템이 화장품 안전에 대해 권위 있게 들린다면, 시스템이 없는 것보다 나쁘다. 신뢰되기 때문이다.

## 6. 한계

- 측정은 합성 장면에 근거하며 모션 블러, 롤링 셔터 왜곡, 손가락에 의한 부분 가림이 없다. 상한값으로 읽어야 한다.
- 유광은 모형화되었으나, Blinn-Phong 로브는 코팅된 용기의 사진이 아니다. 코팅 질감도, 유색광도, 용기와 주변 사이의 상호 반사도 없으며, 광원은 방 하나가 아니라 하나뿐이다. 3.3절은 영향을 한정할 뿐 결론짓지 않는다.
- 정반사 훑기는 정면에서만 수행하였으므로 유광과 이탈 각도를 함께 변화시키지 않았다. 둘은 같은 대비 예산을 소모하므로 상호작용할 개연성이 있다.
- ID-제품 리졸버는 구현되지 않았다.
- NaviLens와 Accessible QR은 같은 합성 조건에서 측정하지 않았다. 따라서 시각장애 소비자가 어느 코드를 더 빨리 찾는지에 대해서는 주장하지 않는다.
- 요약기는 부속서 III의 26종만 보유하며, 규정 (EU) 2023/1545가 추가한 56종은 보유하지 않는다[18].
- 알레르겐 목록은 EU 기준이다. 한글 표기는 이제 한국 등록부의 것이나, 한국의 표시 **규정** 자체는 여전히 대조하지 않았다. 한국이 어떤 알레르겐을 어떤 역치 이상에서 기재하도록 요구하는지는 그것을 무엇이라 부르는지와 별개의 문제이다.
- 어근 범위가 부분적이다. 예시에서 어근을 찾은 것은 영문명 12개 중 3개, 한글명 12개 중 1개였고(표 1), 제품 성분표에서는 서로 다른 성분명 45,337개 중 25.6%였다. 이 수에는 구분 기호가 없어 붙어 버린 이름도 들어 있다.
- 제품 성분표는 영문 INCI 경로만 시험한다. 선별 기준이 Open Beauty Facts가 영문 INCI로 대응시킨 성분표만 남기므로, 한국어 라벨은 실제 데이터로 평가하지 않았다.
- 제품 성분표의 재현율은 바르게 적힌 이름을 기준으로 한다. OCR로 철자가 틀린 이름(Citronelol)은 검색과 요약기 모두를 빠져나가므로 어느 수에도 들어가지 않는다.
- anisyl alcohol은 자체 표기 '아니스알코올'로만 대조된다. 다른 표기를 쓴 한국어 라벨은 놓치게 된다. 대조할 표준 표기가 없기 때문이다.
- 시각장애 이용자가 시험한 바 없다. 검출률과 요약 구조는 측정되고 논증되었으나 독자로 검증되지 않았다.

### 전문가 검토 후보

- 실제 화장품 포장에서 확보 가능한 마커 면적과, 그것이 사용 거리에서 44 px를 넘는지.
- 실제 코팅 용기의 하이라이트가 모형의 로브처럼 움직이는지. 3.3절은 광원의 각 크기보다 노출 제어가 중요하다고 예측하며, 사진으로 가장 먼저 시험할 예측이 이것이다.
- 알레르겐 표시가 정보 접근인지 해석인지의 경계. 본 연구는 접근 쪽으로 그었고 출력에 명시하였으나, 피부과 전문가 없이 내린 판단이다.

## 7. 결론

상용 라이선스 없이 비조준 인식 경로가 성립하나, 그 관대함은 용기 형태에 달려 있다. 평면 라벨에서는 70°까지, 넓은 용기에서는 30°까지, 가는 용기에서는 정면 부근에서만 읽힌다. 제약은 포장 면적과 곡률 두 가지이다. 성분 요약은 라벨의 내용과 표시 규정이 지목한 것만을 전달하며, 해석은 범위 밖으로 명시한다. 실제 성분표 12,928건에서 요약기는 알레르겐 언급의 94.2%를 표시하였고, 놓친 것의 대부분은 구분 기호 없이 인쇄된 성분표에 있었다.

## 선언

**연구비.** 이 연구는 연구비를 받지 않았다.

**이해 상충.** 저자는 재정적·비재정적 이해 상충이 없음을 밝힌다.

**연구 윤리 승인.** 해당 없음. 사람 참여자나 동물을 대상으로 하지 않았다.

**참여 및 출판 동의.** 해당 없음.

**데이터 공개.** 마커 측정 스크립트, 원통·정반사 훑기와 그 JSON 출력, 성분 요약기, 알레르겐 대조, 인쇄용 마커 시트는 https://github.com/yuyongkim/inconvenience-msds 에 있다. 공개할 사진은 없다. 검출 그림은 모두 합성이며 이를 만드는 코드가 함께 있다. 제품 성분표 12,928건, 수정 전후의 평가 결과, 놓친 알레르겐 언급 목록은 같은 저장소의 `paper4_UAIS/dataset/`에 있으며, Open Beauty Facts의 파생 데이터베이스로서 Open Database Licence 1.0을 따른다[22]. 대한화장품협회 성분사전은 인용만 하고 재배포하지 않는다.

**코드 공개.** 같은 저장소(MIT 라이선스). 아래 명령으로 모든 표와 그림을 다시 만든다. 알레르겐 대조는 사전을 실시간으로 조회하므로 다시 돌리면 현재 표를 대조한다. 표 4의 근거인 수작업 표의 대조 결과는 커밋된 `docs/track-b-allergen-ko-check.json`이다.

```
python scripts/marker_feasibility.py
python scripts/marker_cylinder.py
python scripts/marker_specular.py
python scripts/allergen_ko_check.py
python paper4_UAIS/figures/src/gen_fig_scenes.py --lang en --stem Fig1_v6
PYTHONIOENCODING=utf-8 python paper4_UAIS/tools/example_summary.py
python paper4_UAIS/dataset/build_corpus.py --raw obf_products_2026-12-05.csv.gz --out paper4_UAIS/dataset/obf_inci_corpus_v1.jsonl.gz
PYTHONIOENCODING=utf-8 python paper4_UAIS/dataset/evaluate_corpus.py --corpus paper4_UAIS/dataset/obf_inci_corpus_v1.jsonl.gz --out corpus_eval.json --misses misses.csv [--summariser v1]
python -c "from pipeline.ingredient_summary import summarize; print(summarize('Water, Glycerin, Linalool'))"
python -c "from pipeline.ingredient_summary import summarize; print(summarize('정제수, 글리세린, 참나무이끼추출물, 리날룰, 헥실신남알'))"
```

**저자 기여.** 김유용은 연구를 구상하고, 마커 측정과 성분 요약기를 구현하고, 분석을 수행하고, 그림과 표를 준비하고, 원고를 쓰고 최종본을 승인하였다.

**생성형 AI 사용.** 코드 개발과 데이터 처리 스크립트 작성에 저자의 지시 아래 Claude(Anthropic)를 보조로 사용했다. 저자가 모든 출력을 검증했다.

## 참고문헌

[1] Kim, Y. (2026). KOSHA-Braille: infrastructure-grade accessibility for Korean chemical safety information. *Universal Access in the Information Society*, 25, 116. https://doi.org/10.1007/s10209-026-01381-0

[2] Tekin, E., & Coughlan, J. M. (2010). A mobile phone application enabling visually impaired users to find and read product barcodes. In *Computers Helping People with Special Needs (ICCHP 2010)*, Lecture Notes in Computer Science, vol. 6180 (pp. 290-295). Springer. https://doi.org/10.1007/978-3-642-14100-3_43

[3] Tekin, E., Vásquez, D., & Coughlan, J. M. (2013). S-K smartphone barcode reader for the blind. *Journal on Technology and Persons with Disabilities*, 28, 230-239. PMCID: PMC4288446

[4] Manduchi, R., & Coughlan, J. M. (2014). The last meter: blind visual guidance to a target. In *Proceedings of the SIGCHI Conference on Human Factors in Computing Systems (CHI '14)* (pp. 3113-3122). ACM. https://doi.org/10.1145/2556288.2557328

[5] Gurari, D., Li, Q., Stangl, A. J., Guo, A., Lin, C., Grauman, K., Luo, J., & Bigham, J. P. (2018). VizWiz Grand Challenge: answering visual questions from blind people. In *2018 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)* (pp. 3608-3617). IEEE. https://doi.org/10.1109/CVPR.2018.00380

[6] Chiu, T.-Y., Zhao, Y., & Gurari, D. (2020). Assessing image quality issues for real-world problems. In *2020 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)* (pp. 3643-3653). IEEE. https://doi.org/10.1109/CVPR42600.2020.00370

[7] Coughlan, J., & Manduchi, R. (2007). Color targets: fiducials to help visually impaired people find their way by camera phone. *EURASIP Journal on Image and Video Processing*, 2007, 096357. https://doi.org/10.1155/2007/96357

[8] Sáez, J. M., Lozano, M. A., Escolano, F., & Pita Lozano, J. (2020). An efficient, dense and long-range marker system for the guidance of the visually impaired. *Machine Vision and Applications*, 31, 57. https://doi.org/10.1007/s00138-020-01097-y

[9] AccessibleEU Centre. NaviLens: smart signage system for inclusive way-finding (Spain). European Commission. https://accessible-eu-centre.ec.europa.eu/navilens-smart-signage-system-inclusive-way-finding-spain_en (accessed 3 December 2026)

[10] Metropolitan Transportation Authority. (2020, October 26). MTA pilots smartphone app to help blind and low-vision bus riders [Press release]. Archived at https://web.archive.org/web/20211013111522/https://new.mta.info/press-release/mta-pilots-smartphone-app-to-help-blind-and-low-vision-bus-riders (accessed 3 December 2026)

[11] NaviLens. Accessible packaging: Kellogg's × RNIB + NaviLens [Case study]. https://www.navilens.com/en/case-studies/kelloggs-rnib-cereales-accesibles (accessed 3 December 2026)

[12] Zappar. Zapvision: what is Accessible QR (AQR)? https://www.zappar.com/zapvision/accessible-qr-codes/ (accessed 3 December 2026)

[13] Baker, C. M., Milne, L. R., Scofield, J., Bennett, C. L., & Ladner, R. E. (2014). Tactile graphics with a voice: using QR codes to access text in tactile graphics. In *Proceedings of the 16th International ACM SIGACCESS Conference on Computers & Accessibility (ASSETS '14)* (pp. 75-82). ACM. https://doi.org/10.1145/2661334.2661366

[14] Thadikaran, G. B., & Singh, S. K. (2026). Navigating the need for accessible labelling through the narratives of consumers with visual impairment in India. *British Journal of Visual Impairment*, 44(2), 287-298. https://doi.org/10.1177/02646196241285276

[15] Garrido-Jurado, S., Muñoz-Salinas, R., Madrid-Cuevas, F. J., & Marín-Jiménez, M. J. (2014). Automatic generation and detection of highly reliable fiducial markers under occlusion. *Pattern Recognition*, 47(6), 2280-2292. https://doi.org/10.1016/j.patcog.2014.01.005

[16] Olson, E. (2011). AprilTag: a robust and flexible visual fiducial system. In *2011 IEEE International Conference on Robotics and Automation (ICRA)* (pp. 3400-3407). IEEE. https://doi.org/10.1109/ICRA.2011.5979561

[17] European Parliament and Council. Regulation (EC) No 1223/2009 on cosmetic products, Annex III.

[18] European Commission. (2023). Commission Regulation (EU) 2023/1545 of 26 July 2023 amending Regulation (EC) No 1223/2009 as regards labelling of fragrance allergens in cosmetic products. *Official Journal of the European Union*, L 188, 1-23. http://data.europa.eu/eli/reg/2023/1545/oj

[19] 대한화장품협회 [Korean Cosmetic Association]. *화장품 성분사전* [Cosmetic Ingredient Dictionary]. https://kcia.or.kr/cid

[20] Wang, S., Zhu, M., Hu, Y., Li, D., Yuan, F., & Yu, J. (2024). CylinderTag: an accurate and flexible marker for cylinder-shape objects pose estimation based on projective invariants. *IEEE Transactions on Visualization and Computer Graphics*, 30(12), 7486-7499. https://doi.org/10.1109/TVCG.2024.3350901

[21] Thakur, R. K., Vrba, M., & Saska, M. (2026). Spacecraft fiducial marker for autonomous rendezvous, proximity operations, and docking. arXiv preprint arXiv:2606.27566. https://arxiv.org/abs/2606.27566

[22] Open Beauty Facts. Open Beauty Facts product database, full export of 5 December 2026. Open Database Licence 1.0. https://world.openbeautyfacts.org (accessed 5 December 2026)

---

## 그림

**그림 1** 합성 장면 예시와 각 장면에 대한 검출 결과(조건당 시드 1개). 각 조건은 표 2, 3, 5의 측정에서 12회 중 12회 또는 0회 검출된 조건이다. 괄호 안 값은 마커 폭이 용기 둘레에서 차지하는 비율이며, 정점은 정반사 하이라이트의 정점 밝기(0-255, 세럼 병, 정면)이다. 곡면 장면은 눈으로는 정사각형에 가깝게 보이지만, 열이 먼 쪽 가장자리로 갈수록 고르지 않게 압축되어 그쪽 여백이 좁아진다. (`figures/Fig1_ko_v6.png`)

**그림 2** 평면에서의 ArUco 검출률(마커 크기 × 축 이탈 각도). 실패 칸은 오른쪽(큰 각도)이 아니라 아래쪽(작은 마커)에 모인다. 조건당 12회, 합성 장면. (`figures/Fig2_ko_v6.png`)

**그림 3** 원통면 검출률. 마커가 용기 둘레에서 차지하는 비율이 클수록 각도 내성이 좁아진다. 정면 검출은 곡률과 무관하다. (`figures/Fig3_ko_v6.png`)

**그림 4** 정반사 하이라이트의 정점 밝기에 따른 검출률. 두 곡률, 네 가지 하이라이트 폭. 모든 조건이 정점 130(255 기준)까지 유지되고 210에서는 하나도 살아남지 못한다. 음영 구간이 조건이 갈리는 범위이다. 합성 하이라이트이며 사진이 아니다. (`figures/Fig4_ko_v6.png`)
