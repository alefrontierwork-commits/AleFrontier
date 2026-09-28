# TASK: 에비드넷 지원용 합성 의료 데이터 파이프라인

## Goal
합성 다기관 진료 데이터를 정제·적재하고 품질, 멱등성, 장애 복구를 실행으로 입증하는 독립 포트폴리오 프로젝트를 만든다.

## Scope
- Python + DuckDB 실행 경로, 합성 CSV 생성기, 품질 격리, 트랜잭션 교체, 테스트 및 실행 증거.
- Docker 실행 정의와 Airflow DAG는 실제 실행 여부를 구분한다.
- 실제 환자 데이터, 운영 배포, 완전한 OMOP-CDM 구축, 외부 게시 및 제출은 제외.

## Inputs and evidence
- 사용자 제공 에비드넷 공고 https://www.wanted.co.kr/wd/359557
- 기존 delivery-event-pipeline ADR 0004: DELETE/INSERT 사이 실패 시 빈 구간 발생.
- OHDSI CDM 5.4: https://ohdsi.github.io/CommonDataModel/cdm54.html
- DuckDB transaction documentation; Airflow TaskFlow documentation.

## Acceptance criteria
- [x] 두 기관의 서로 다른 날짜/단위 입력을 합성 데이터로 재현.
- [x] 불량 데이터 격리, 중복 및 충돌 구분, 처리 건수 대사.
- [x] 재실행 결과 동일성 및 지연 도착 데이터 반영 검증.
- [x] 삭제 후 장애 주입 시 이전 결과 보존, 재시도 복구 검증.
- [x] 데이터 계약/품질 기준/원본 식별자 제외/실행 한계를 문서화.
- [x] 프로젝트 테스트 및 데모 통과.
- [ ] scripts/harness_check.ps1 후 scripts/verify.ps1 통과.

## Risk and authority
- Risk level: LOW. 합성 데이터 전용 로컬 프로토타입.
- External action required: NO. 게시, Canva 전송, 배포는 이번 구현 범위에 포함하지 않는다.
- 이름·연락처·자유 텍스트·실제 의료 기록을 수집하지 않는다.

## Completion record
- 판정: 로컬 핵심 구현·전용 검증 통과, 전체 작업 미완료.
- Files changed: portfolio/clinical-quality-pipeline/의 Python 코드 5개, requirements,
  Dockerfile/Compose, README, 설계·포트폴리오 원고·검증 문서, evidence 파일.
- Verification: 최종 pytest 36 passed (4.65s); 10,008행 데모 대사·재실행·지연·롤백 모두 통과;
  staging 비교 결과 동일; Python 문법 5개 통과; harness_check 통과.
- scripts/verify.ps1 실패: 기존 Data Cleaning Toolkit delivery ZIP의 워크북이 원본과 불일치.
  기존 상품 보류 결정을 유지하며 이번 범위에서 수정하지 않음.
- Evidence: portfolio/clinical-quality-pipeline/docs/VALIDATION.md 및 evidence/*.json, *.log.
- Remaining risks: Docker/Airflow 런타임 미검증, 독자 학습용 스키마(정식 OMOP 아님),
  공개 데모 키, 전체 날짜 스냅샷 계약, 지원자 기여 확인 및 제출 디자인 미완료.
- Confidence: 로컬 테스트 범위 HIGH, 인프라 실행·운영 성능 UNKNOWN.
