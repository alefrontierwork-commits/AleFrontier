# TASK-2026-10-10: 가락도매시장 배추 가격 API 수집

## Goal

공식 일별 도·소매 가격 API에서 2015~2024년 가락도매시장 배추 4품종의 가격 행을 수집하는 파이썬 프로그램을 제공한다. 실제 API 성공 화면은 발급받은 인증키로 실행한 뒤 확인한다.

## Scope

- In scope: 공식 명세·과제 URL의 코드 확인, 키 비노출 요청, 페이지 전체 수집, 필터·응답 검증, CSV 저장, 실행법.
- Out of scope: 인증키 수집·저장, 가짜 API 성공 캡처, 다른 품목·시장 분석.

## Inputs and evidence

- 공공데이터포털 `https://www.data.go.kr/data/15156057/openapi.do`의 API 명세 ZIP 및 코드표.
- API 주소 `https://apis.data.go.kr/B552845/perDay/price`; 인증키는 로컬 환경변수로만 공급.
- 사용자가 제공한 과제 이미지: 상품 등급 `04`, 서울 `1101`, 가락도매 `0110211`, 페이지 크기 200; 2015년 봄배추 기대 `totalCount=66`.

## Acceptance criteria

- [x] 2015~2024년, 봄·여름(고랭지)·가을·월동, 가락도매시장과 등급 `04`·서울 `1101`을 과제 코드로 요청한다.
- [x] API 결과 코드·페이지 수·응답 필터를 검증하고 완료 전에 CSV를 만들지 않는다.
- [x] 수정된 요청으로 실제 API 호출 성공 및 전체 기간 수집을 확인했다. 2015년 봄배추 66건, 전체 2,644행이며 기존 5,288행은 제출 근거에서 제외한다.
- [ ] 최종 `COLLECTION_COMPLETE` 출력이 보이는 인증키 비노출 화면을 캡처한다.
- [x] 수정된 코드에 대해 `scripts/harness_check.ps1`와 `scripts/verify.ps1`를 순서대로 종료 0으로 통과했다. 이전 실행 결과는 소급하지 않는다.

## Risk and authority

- Risk level: LOW.
- External action required: 공식 API 조회. 사용자가 발급키를 받아 과제용 수집을 요청함.
- Sensitive-data handling: 인증키를 소스·로그·출력·Git에 저장하지 않는다.

## Forbidden

- 실제 호출 전 성공했다고 쓰지 않는다.
- 인증키 전체 값을 채팅이나 캡처에 노출하지 않는다.
- 원시 고객 데이터나 다른 저장소를 가져오지 않는다.

## Completion record

- Files changed: `projects/garak-cabbage-prices/`, 이 작업 명세.
- Verification command and result: 수정 코드의 `python -m unittest .\projects\garak-cabbage-prices\test_collect.py -v` 5건 통과, `scripts/harness_check.ps1` 종료 0, `scripts/verify.ps1` 종료 0(Python 293+18+1, JS 32, 수식 132). 이전 코드의 첫 verify 샌드박스 실행 종료 1(기존 Git clone 오류 5건)·권한 범위 재실행 종료 0도 원래 기록대로 유지한다.
- Evidence produced: 이전 CSV에서 2015년 봄배추 등급 `04` 66건·`05` 66건 확인. 5,288행 파일은 SHA256 `71DAD516E67B2E959E488716DE1BC04EA994F907AFC31772B66C461A5755B7FF`로 `.local-backup/`에 보존했다. 수정 코드 실호출 출력은 `API_CALL_SUCCESS year=2015 variety=봄 rows=66 resultCode=0`, 최종 `COLLECTION_COMPLETE years=2015-2024 rows=2644`. 새 CSV 독립 검사에서 40개 연도·품종 조합과 2,644행 모두 등급 `04`·서울 `1101`·가락도매 `0110211`이고 가격 값이 존재하며 중복 행은 0이다. 이전 원본에서 같은 조건으로 필터한 행과도 정확히 일치한다.
- Remaining risks: 제출용 실제 터미널 캡처 이미지가 아직 없다. 인증키는 소스·CSV·작업 기록에 저장하지 않았다.
- Confidence: HIGH (실호출·CSV·과제 예시 66건 검증 완료; 캡처 미확인).
