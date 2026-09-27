# Sustainable Finance Live 2026 — 부트캠프(10/16) 준비 자료 정리

**작성:** 2026-09-27 (Asia/Seoul) · Jira [KAN-3](https://raphaelahn777.atlassian.net/browse/KAN-3) "SustainableFinance 부트캠프 자료 정리"
**상태:** 기존 자료 4건을 한곳에 묶고 공식 페이지를 다시 확인한 정리본. 주최 측 합격·불합격 통보는 아직 없음(SUBMITTED).

## 1. 자료 지도 (읽는 순서)

| 순서 | 파일 | 내용 | 확정 수준 |
|---|---|---|---|
| 1 | [APPLICATION_STATUS.md](APPLICATION_STATUS.md) | 8/31 개인 지원 제출, 공식 채널·일정 | 제출 완료, 결과 대기 |
| 2 | [2026-09-06-problem-target-question.md](2026-09-06-problem-target-question.md) | 문제 영역(PS2 Community Credit)·대상 커뮤니티·검증 질문 | 가설, 인터뷰 0건 |
| 3 | [2026-09-10-solution-three-sentences.md](2026-09-10-solution-three-sentences.md) | 해결 아이디어 3문장·범위 밖 | 가설 |
| 4 | [2026-09-12-solution-hypothesis-sarafu.md](2026-09-12-solution-hypothesis-sarafu.md) | Sarafu 거래 로그 기반 지표 3개(순환 빈도·상대방 다양성·보유 기간) | 가설, 데이터 미확보 |

한 줄 요약: **PS2 "From Underbanked to Understood" + Sarafu 공개 거래 데이터 → 사람이 검토하는 "커뮤니티 순환 활동 요약" 한 페이지. 신용점수·대출 판단은 만들지 않음.**

## 2. 공식 페이지 재확인 (2026-09-27)

| 항목 | 확인 결과 | 9/1 기록 대비 |
|---|---|---|
| [일정 페이지](https://www.sustainablefinance.live/hackathon-agenda) | 부트캠프 10/16, 해커톤 10/16~27, 컨퍼런스 10/20, 제출 10/27 14:00~15:00, 피치 10/28 10:00~12:00, 심사 13:00~14:00, 시상 15:00~16:00 | 변동 없음. 부트캠프 시간·참가 링크·시간대 여전히 미표기 |
| [해커톤 페이지](https://www.sustainablefinance.live/hackathon) | PS1~4 제목·Idea Starter 동일(PS2 = Sarafu Network). 액터 브리핑은 "부트캠프에서 공유" | 변동 없음. 심사 기준·제출 요건·제공 데이터셋 목록 미공개 |
| [Sarafu 데이터셋](https://reshare.ukdataservice.ac.uk/856593/) | **본 데이터(zip 15MB)는 "Registered users only (safeguarded data)" — UK Data Service 회원 등록 후 다운로드.** README(PDF 47kB)는 공개. 거래 기간 2022-04-20~2023-07-04 | **신규 확인.** 9/12 "접근 조건 미확인" 해소 |

## 3. 부트캠프에서 확인할 질문

1. 액터 브리핑의 PS2 대상 조직이 9/6 가설(영국 푸드허브·생산자 협동조합)과 맞는가, 아니면 Sarafu 쪽 케냐 커뮤니티 조직인가?
2. 제공되는 "exclusive datasets / fintech APIs / Digital Sandbox"에 Sarafu 거래 데이터가 포함되는가? 공개 ReShare 데이터와 같은가?
3. 심사 기준과 제출물 형식(영상·저장소·슬라이드), 10/27 제출 시간의 시간대(BST 추정, 미확인).
4. 개인 참가자의 팀 매칭 여부.

## 4. 부트캠프 전 할 일 (사람 결정 필요 표시)

| 할 일 | 담당 | 비고 |
|---|---|---|
| 합격 메일·부트캠프 참가 링크 확인 (지원 메일함, 공식 LinkedIn) | 사람 | 10/9까지 소식 없으면 `events@finextra.com` 문의 여부 결정 — 외부 발송이라 승인 필요 |
| UK Data Service 회원 등록 여부 결정 | 사람 | 개인정보 입력·약관 동의가 필요하므로 Claude가 대신하지 않음 |
| README(공개 PDF)로 스키마 확인 → 지표 3개 계산 가능 여부 판단 | Claude 가능 | 등록 없이 가능 |
| 데이터 확보 시 `products/01-data-cleaning-toolkit`으로 소규모 재현 | Claude 가능 | 등록·다운로드 이후 |

## 5. 범위 밖 (9/6·9/10 결정 유지)

신용평가, 대출 자격·가격 판단, 자금 보관, 자동 금융 조언, 실제 고객·조직·자원봉사자 데이터 수집. MapleStory Worlds 핵심 루프 점검은 2026-09-18 참가 포기로 KAN-3 범위에서 제외.

## 결과 기록

- **산출물:** 본 문서.
- **확인 결과:** 로컬 자료 4건을 다시 열어 내용을 대조했고, 공식 일정·해커톤 페이지와 Sarafu 데이터셋 페이지를 2026-09-27에 다시 열어 확인. 공식 일정은 변동 없음, 데이터 접근 조건(회원 등록 필요)은 새로 확인.
- **막힌 점:** 합격 통보·부트캠프 시간·액터 브리핑·심사 기준 모두 주최 측 공개 전. 데이터 본체는 회원 등록 전 접근 불가.
- **다음 행동:** (1) 사람이 메일함 확인 + UK Data Service 등록 여부 결정, (2) 공개 README로 스키마 점검, (3) 10/16 부트캠프에서 3절 질문 대조 후 가설 유지·전환 결정.
