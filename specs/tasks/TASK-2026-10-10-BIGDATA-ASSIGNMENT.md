# TASK-2026-10-10: 빅데이터의 이해와 활용 중간과제

## Goal

첨부 과제의 1번 오류 정정과 2번 빅카인즈 분석을 검증 가능한 근거와 함께 작성하고 PDF 제출본으로 만든다.

## Scope

- 1번: 스크래핑과 오픈 API의 차이 및 2009년 서울버스, 2020년 공적 마스크 사례 정정.
- 2번: 사용자 지정 학과와 일자리 검색, 키워드 트렌드와 관계도 해석.

## Inputs and evidence

- 과제 원문: `C:/Users/ahnse/Downloads/2026-2중간과제물과제명_빅데이터의이해와활용 (1).pdf`.
- 사용자가 확정한 학과: 컴퓨터과학과. 주제: 일자리.
- 빅카인즈에서 `컴퓨터과학과 AND 일자리`는 0건. 사용자 승인에 따라 `컴퓨터과학 AND 일자리`로 확대.
- 기간: 2021-10-10~2026-10-10. 검색 결과 194건. 2024-10월 31건.
- 사용자가 빅카인즈에 로그인한 뒤 관계도 화면을 확인함. 정확도 상위 100건, 가중치 7 이상: 인물 1, 장소 12, 기관 11, 키워드 14.

## Acceptance criteria

- [x] 1번의 잘못된 단정과 사례를 공식 자료로 정정.
- [x] 2번 검색 조건, 최다 보도 월, 관련 사건 및 해석 한계 확인.
- [x] 로그인된 빅카인즈 관계도 화면을 직접 확인해 노드·연결 해석.
- [x] 관계도 원본과 빅카인즈 월간 수치의 재시각화를 포함한 제출용 PDF 생성·렌더 검토.
- [x] `scripts/harness_check.ps1` 및 `scripts/verify.ps1` 통과.

## Risk and authority

- Risk level: LOW.
- External action required: NO. 사용자의 빅카인즈 가입과 과제 제출은 사용자가 직접 수행.
- Sensitive-data handling: 계정 정보, 개인 연락처를 기록하지 않음.

## Completion record

- Files changed: 이 작업 파일, 답안 초안, PDF 생성 스크립트, 최종 PDF.
- Verification command and result: PDF 3쪽 생성·렌더·텍스트 추출 확인. `scripts/harness_check.ps1` 통과. `scripts/verify.ps1`은 샌드박스 내 Windows Git 내부 파이프 오류로 실패했으나, 제한 없는 실행에서 통과했다(293개 비Studio 테스트, 18개 Studio 테스트, GUI 분리 테스트 1개).
- Evidence produced: 공식 출처 URL, 빅카인즈 화면에서 확인한 건수, 사용자가 제공한 관계도 원본 이미지, 월간 추이 수치.
- Remaining risks: 키워드 트렌드 원본 다운로드 이미지는 아직 확인되지 않아 빅카인즈 월별 수치를 재시각화했다.
- Confidence: MEDIUM.
