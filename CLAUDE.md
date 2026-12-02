# KOSHA-Braille

Korean chemical safety MSDS braille conversion pipeline + dataset.
IEEE Access 논문용 프로젝트.

## Paper Framing (중요)

**Infrastructure-grade accessibility** 관점이 논문의 핵심 논조.
"First large-scale dataset" 같은 novelty 자랑이 아니라:

- 정보 접근성은 **서비스**가 아니라 **인프라** — 점자블록·스크린도어·자막과 같은 범주
- 사용량(adoption volume)이 정당성의 척도가 아님 — **parity of access**가 척도
- "시각장애 화학자가 적어서 수요 없음" 반론 → 자기충족적 예언 (정보 없으니 진입 봉쇄, 진입자 없으니 정보 안 만듦)
- 법적 근거: UN CRPD Article 9 + 장애인차별금지법 제21조
- 2차 독자(국회 보좌진, 노동감독관, 변호사, 기자, 시민단체) 포함 시나리오가 중요
- Extensibility (Section VIII) 반드시 명기 — 의약품/식품/K-REACH/법률 등으로 확장 가능한 템플릿

논문 어느 섹션을 수정하든 이 프레이밍 일관성 유지 필수.

## Quick Reference

- **DB**: `G:/MSDS/data/terminology.db` (SQLite, 48,966 chemicals, 769,897 MSDS sections)
- **Web**: `cd web/backend && uvicorn server:app --host 0.0.0.0 --port 8000 --reload`
- **Tests**: `python -m pytest tests/`
- **Full pipeline**: `python pipeline/run_pipeline.py <input.brf>`
- **Bulk MSDS→braille**: `python scripts/msds_bulk_braille.py`
- **HF dataset export**: `python scripts/export_hf_dataset.py`
- **Paper compile**: `cd paper && pdflatex main.tex`

## Architecture

```
EN Braille (.brf/.txt) → decode → correct → structure → translate → KR Braille
KR MSDS (KOSHA DB)     → extract XML → KR text → KR Braille (직접 점역)
```

### pipeline/ (13 modules)

| Module | Role |
|--------|------|
| `loader.py` | BRF/Unicode braille file loader, page/line parsing |
| `decoder.py` | Braille→English text (UEB G1/G2, capital indicator 처리) |
| `encoder.py` | English text→braille (simplified UEB, 테스트용) |
| `corrector.py` | Rule-based noise corrector (7 noise types) |
| `structure.py` | Document structure detector (P/L/T/M blocks) |
| `translator.py` | EN→KR translator (Google Translate free tier) |
| `ko_braille.py` | Korean text→Korean braille (2017 한국 점자 규정) |
| `ko_braille_decoder.py` | Korean braille→Korean text (roundtrip 검증용) |
| `assembler.py` | JSON/Markdown output formatter |
| `embosser.py` | BRF/Unicode/PDF output format generator |
| `brf_tables.py` | BRF ASCII↔Unicode braille mapping tables |
| `ueb_g2_tables.py` | UEB Grade 2 contraction tables |
| `run_pipeline.py` | CLI entry point, 6-stage orchestration |

### scripts/ (주요)

| Script | Role |
|--------|------|
| `msds_bulk_braille.py` | 49K chemicals bulk conversion (3분) |
| `validate_kr_braille.py` | KR braille quality validation (coverage, roundtrip, rule violations) |
| `ghs_braille.py` | GHS H/P statements→braille lookup |
| `export_hf_dataset.py` | HuggingFace JSONL export (48,966 records) |
| `domain_expansion.py` | KISCHEM/FDA/식품 알레르겐 braille export |
| `intl_expansion.py` | CAS 기반 국제 화학물질 cross-reference |

### eval/ (평가)

| Module | Role |
|--------|------|
| `run_e2e_eval.py` | Baseline vs Proposed E2E 비교 (3 documents) |
| `run_noise_correction_eval.py` | Noise corrector 성능 평가 |
| `rule_checker.py` | Korean braille 규정 위반 검사 (5 rules) |
| `similarity.py` | Edit similarity, ChrF, token F1 metrics |

### web/

- `backend/server.py` — FastAPI, SQLite DB 직접 연결, lxml XML 파싱
- `frontend/index.html` — 단일 HTML, 한국어 UI, 검색/조회/다운로드

## DB Schema (terminology.db)

주요 테이블:
- `chemical_terms` — external_id, name, cas_no, name_en
- `msds_details` — chem_id, section_no (1-16), xml_data

## Dependencies

Python 3.10+. No requirements.txt — 주요 패키지:
- `lxml` — XML parsing (MSDS data)
- `deep-translator` — Google Translate (free, no API key)
- `fastapi`, `uvicorn` — web service
- `reportlab` — PDF braille output
- Standard library only for core pipeline

## Key Numbers

- 48,966 chemicals, 0 errors
- 98.1% encoding coverage
- G1 roundtrip 100% (45/45)
- Noise corrector hurt rate 0/748
- HF dataset: `data/hf_dataset/train.jsonl` (943MB, 48,966 records)

## Conventions

- Korean braille follows 2017 한국 점자 규정 (문화체육관광부 고시)
- Mixed script: 로마자 표시(⠴), 수표(⠼), 대문자 표시(⠠)
- GHS pictogram codes (GHS01-09) → descriptive Korean text로 변환
- MSDS sections 1-16 follow KOSHA standard ordering
- Output formats: Unicode (.txt), BRF (.brf), PDF, JSONL

## Data Locations

| Path | Contents |
|------|----------|
| `data/hf_dataset/train.jsonl` | HuggingFace dataset (48,966 chemicals) |
| `data/braille/en/` | English braille test samples |
| `data/braille/ref_converter/` | External Korean braille reference impl |
| `data/domain_expansion/` | KISCHEM, FDA, food allergen JSONL |
| `data/e2e/` | E2E evaluation documents (d01-d03) |
| `results/msds/` | Bulk conversion results, GHS stats |
| `paper/` | IEEE Access LaTeX source + figures |


## 개인 지식 위키 참조
배경 지식, 프로필, 관련 프로젝트 정보가 필요하면 `C:\Users\USER\Desktop\LLM Wiki`를 참조하세요.
- 소유자 프로필: `LLM Wiki/identity/profile.md`
- 전체 프로젝트 목록: `LLM Wiki/projects/_index.md`
- 프롬프트 모음: `LLM Wiki/tools/prompts/_index.md`

## 글쓰기 — stop-slop 스킬 적용

산문(문서·보고서·원고·커밋 메시지 등)을 쓰거나 고칠 때 `stop-slop` 스킬(`~/.claude/skills/stop-slop`)을 적용한다. SKILL.md와 `references/` 를 먼저 읽고 규칙을 따른다.

- 군더더기 서두, 강조 남용, 부사를 걷어낸다.
- 이항 대비("X가 아니라 Y"), 부정 나열, 수사적 설정, 과장된 단문 끊기를 쓰지 않는다.
- 능동태로 쓰고 행위 주체를 주어로 세운다. 무생물이 사람 동사를 하지 않게 한다.
- 모호한 단언 대신 구체적인 대상을 적는다. em dash는 쓰지 않는다.
- 인용구처럼 들리는 문장은 고쳐 쓴다.

**예외(정확도가 문체보다 우선한다).** 수치·주장·헤지 표현·인용은 바꾸지 않는다. 행위 주체가 사람이 아니라 장치·제도인 경우 수동태를 허용한다. 학술 원고에서는 "당신"으로 독자를 부르지 않는다. 인용문, 코드 식별자, 표 내용, 그림 라벨, 참고문헌은 건드리지 않는다.

## 사용량 한도에 걸렸을 때

"hit the limit" 또는 세션 한도로 작업이 멈추면 **끝내지 말고 안내된 리셋 시각까지 기다렸다가 하던 작업을 이어간다.**

- 리셋 시각은 오류 메시지에서 읽는다. **이미 지난 시각이면 다음 날로 넘기지 말고 즉시 재개한다.**
- 백그라운드 에이전트가 한도로 죽으면 리셋 후 다시 깨운다. 진행 상태는 디스크에 남아 있으므로 멈춘 지점부터 이어간다.
- 메인 세션은 `~/.claude/settings.json` 의 `autoContinueAtUsageLimit: true` 로 자동 대기·재개한다.

## 논문 원고 형식 — 저널 형식 사전 파악·투고 전 필수 점검 (2026-10-20)

Paper 4(APFM) 교정쇄에서 질의 56건이 나왔다. 1차 투고본과 수정본 R1 모두 저널 형식을 확인하지 않은 채 표 번호·캡션, 본문 그림 인용, 인용 연도 없이 나갔기 때문이다. 이것은 기본이다. 어기면 제출 금지.

0. **저널 형식을 먼저 파악한다.** 원고를 쓰거나 저널을 바꿀 때 가장 먼저 대상 저널의 Author Guidelines(Submission Guidelines)를 직접 읽고 요약해 프로젝트 폴더에 `JOURNAL_FORMAT_<저널>.md` 로 남긴다: 인용 방식(저자-연도/번호), 참고문헌 양식·정렬, 표·그림 번호와 캡션 위치, 본문 인용 표기(Fig. 1/Figure 1), 제목 수준, 초록 길이, 키워드 수, 필수 선언문(Declarations·Data availability·Funding 등), 익명화 규칙, 파일 형식. 원고는 처음부터 이 형식으로 만든다.
1. **인용은 그 저널 방식 그대로.** 저자-연도 방식이면 참고문헌 전부가 본문에 (저자 연도)로 인용된다. "Altman's model"처럼 이름만 쓰는 서술 금지 → "Altman (1968)". 번호 방식이면 모든 항목이 [n]으로 인용되고 번호가 순서대로다.
2. **표마다 번호·캡션.** "Table N. 제목"이 있고 본문에서 "Table N"으로 순서대로 인용된다.
3. **그림은 본문에서 인용.** 캡션만으로는 안 된다. 본문 문장 안에 "(Fig. N)"이 1부터 순서대로 나온다.
4. **원고 머리 정리.** 버전·날짜 줄("v5.0 / Last updated" 등)과 작업 메모를 지운다.
5. **참고문헌.** 저널 양식과 정렬 규칙을 지키고, DOI는 전부 실제로 열어 확인한다. 본문에 인용되지 않은 항목은 없앤다.
6. **수정본·재투고본에도 똑같이.** 심사 답변만 고치고 형식 점검을 건너뛰지 않는다. 저널을 옮기면 0번부터 다시 한다.

점검은 눈으로만 하지 말고 스크립트로 센다(표 수 = 캡션 수 = 본문 Table 인용 수, 그림 수 = 본문 Fig 인용 수, 참고문헌 수 = 본문 인용 종류 수). 제출 패키지를 보고할 때 이 점검 결과를 함께 적는다.
