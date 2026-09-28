# McKinsey QuantumBlack Data Engineer I — 자격 대조 (KAN-55)

- 공고: [Job ID 107581, Seoul](https://www.mckinsey.com/careers/search-jobs/jobs/dataengineer-quantumblackaibymckinsey-107581) — 2026-09-27 원문 재확인, 게시 중(마감일 표기 없음)
- 경력 근거 원본: `Git_portfolio/deliverables/CJ올리브영_Data_Scientist_경력기술서.md`
- 작성: 2026-09-27 (계획일 9/30에서 앞당김)

## KAN-55 필수 조건 3종

| 조건 (공고 원문) | 판정 | 근거 / 남은 확인 |
|---|---|---|
| Degree in CS/Engineering, **or equivalent experience** | 부분 충족 | 한국방송통신대 컴퓨터과학 전공(통계·데이터과학 복수전공) 재학. 졸업(예정) 연월 `[근거 필요]`. 공고가 "equivalent experience"를 허용하므로 재학 중이어도 지원 불가 사유는 아님 |
| Strong communication, **English and local office language(s)** (구두·서면) | 한국어 충족 / **영어 미충족** | 한국어: 기자 경력(이포커스, 2020.09–2021.02). 영어: 2026-09-27 사용자 확인 — "아예 안 되는 수준". 필수 조건이며 대체 조항 없음 |
| 출장 가능 | 해당 없음 | 2026-09-27 원문 자격 목록에 출장 조건 없음. 9/23 분석 때 넣은 항목이 원문에서 확인되지 않음 → 판정 대상에서 제외 |

## 그 밖의 자격 (참고)

| 조건 | 판정 | 근거 |
|---|---|---|
| 데이터 직무 0–2+년 (인턴·학교 프로젝트 인정) | 충족 | 개인 프로젝트 3건 (Commerce Analytics Engineering Lab 외). 상용 DE 경력은 없음 |
| Python·SQL로 깔끔한 코드 작성 | 충족 | dbt 17개 모델, 47개 테스트, 재실행 해시 일치 |
| 데이터 플랫폼·클라우드·도구 친숙 | 부분 | dbt·DuckDB·Pandas 사용. BigQuery·Spark·클라우드 근거 없음 → `delivery-event-pipeline`에 BigQuery 대상 추가 예정(PROJECT_STATUS 원칙) |
| Git, DevOps·MLOps/LLMOps·CI/CD 기초 | 부분 | Git 사용(하). CI/CD·LLMOps 근거 약함 → RAG 파이프라인 작업으로 보완 |
| 코딩 에이전트 경험 (우대) | 충족 | Claude Code·Codex로 Dough to Journey 등 제작 |

## 결론

- **영어 필수 조건 미충족**(2026-09-27 사용자 확인). 학위는 "equivalent experience" 조항으로 통과 가능하지만, 영어는 대체할 조항이 없다.
- 권고: 맥킨지 준비(KAN-56~62, 9/30~10/16)를 중단하고, 그 시간을 국내 DE 공고(데이터스랩 10/18·에코마케팅 10/19 마감)로 돌린다. 준비하던 RAG·BigQuery 보강은 국내 공고에도 그대로 쓸 수 있다.
- 우선순위 재결정: 사용자 최종 결정 대기.
