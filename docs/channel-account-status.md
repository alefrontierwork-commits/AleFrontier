# 13개 판매 채널 계정·KYC·정산 상태표 (B-1)

작성 시작: 2026-09-01 · 정책 근거 재검토: 2026-09-03 · 계정 실측 예정: 2026-10-12~10-19 · 상태: 계정 실측 미입력

## 원칙

### 2026-10-19 확인

오늘까지의 업무 점검에서 13개 판매 채널의 로그인된 대시보드 근거는 확보하지 못했다. 가입·KYC·정산·세금·실제 등록 한도를 새로 확인한 것으로 표시하지 않는다. 아래 공개 정책은 기존 확인 시점의 참고 자료이며 10월 19일 재확인으로 해석하지 않는다. 사람이 이미 완료한 채널의 상태와 확인 날짜만 비식별 형태로 제공하면 그 채널부터 반영한다. 신분증·계좌·세금번호·비밀번호는 받지 않는다.

로컬 준비: 예산·자동화 스타터 검토용 ZIP, 클렌징 크몽 초안, 공통 고객 응답과 FAQ, 납품 모의 추출 기록을 준비했다. 위치: `reports/2026-10-19-due-work/`, `products/LOCAL_LISTING_SUPPLEMENT.md`, `products/BUYER_SUPPORT_PLAYBOOK.md`. 이 준비는 채널 등록이나 판매 승인이 아니다.

- 계정 생성·비밀번호 입력·신분증 제출·결제 수단 등록은 **사람(성찬님)이 직접** 수행한다. 에이전트는 대행하지 않는다.
- 아래 표의 `가입`~`실제 한도` 열은 **로그인한 판매자 대시보드에서만 확인 가능**하므로 사람이 확인 후 기입한다.
- 공개 문서로 확인 가능한 정책(정산 수단 종류, KYC 요구 시점, 수수료)은 에이전트가 조사해 `정책 근거`에 URL과 함께 채운다.
- 추정으로 채우지 않는다. 확인 못 한 항목은 `UNKNOWN`으로 남긴다.

## 상태표

| # | 채널 | 구분 | 가입 | 본인인증(KYC) | 정산 수단 | 세금 정보 | 실제 등록 한도 | 막힘 사유 | 정책 근거 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Fiverr | 해외 Gig | UNKNOWN | 게시 전 이메일·전화·개인/사업자 정보(KYC) 확인 필요 | PayPal / Payoneer 경유 은행송금·계정 | 미국 W-9, 해당 시 EU DAC7 등 양식 완료 필요 | 신규 판매자 최대 4개 (계정 실측 필요) | 판매자 온보딩·표시 이름·이메일·전화·KYC·해당 세금 양식이 미완료면 게시 불가 | [Gig 생성](https://help.fiverr.com/hc/en-us/articles/360010451397-Creating-a-Gig) · [정산](https://help.fiverr.com/hc/en-us/articles/360010530058-Withdrawing-your-earnings-managing-payout-methods) |
| 2 | Upwork Project Catalog | 해외 Gig | UNKNOWN | UNKNOWN | 은행송금 / PayPal / Payoneer / M-Pesa 등 (국가별 상이) | 출금을 위해 세금 상태 설정 필요 | 공개 정책: 활성 최대 20개 + 심사 중 최대 20개; 계정 실측 필요 | 판매자 프로필·세금 상태·정산 수단이 미완료이거나, 심사 반려 시 게시/출금 불가 | [프로젝트 생성·한도](https://support.upwork.com/hc/en-us/articles/360057397533-How-to-create-a-project-in-Project-Catalog) · [정산](https://support.upwork.com/hc/en-us/articles/211060918-Manage-How-You-Get-Paid) |
| 3 | Contra Services | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | 공식 도움말의 개인 계정·정산 항목 대시보드 확인 필요 | [Contra 도움말](https://help.contra.com/en/) |
| 4 | Freelancer Services | UNKNOWN | UNKNOWN | 출금 전 이메일·전화·KYC 필요; 방법별 추가 KYC 가능 | PayPal / Express 은행출금 / Wire / Payoneer / Skrill (국가별 상이) | UNKNOWN | UNKNOWN | 계정 KYC 및 선택한 정산수단 검증이 끝나야 출금 가능 | [출금](https://www.freelancer.com/support/employer/payments/how-to-withdraw-funds?w=f) · [Wire 출금](https://www.freelancer.com/support/Payments/wire-transfer?w=f) |
| 5 | PeoplePerHour Offers | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | 공개 정책: 정해진 수량 제한 없음(중복 금지·심사 대상); 계정 실측 필요 | 프리랜서 신청·계정 검증·Offer 심사 또는 중복 정책 충돌 시 게시 불가 | [Offer 게시 정책](https://support.peopleperhour.com/hc/en-us/articles/205218267-Offers-posting-policies) · [공식 수량 답변](https://support.peopleperhour.com/hc/en-us/community/posts/10112253931537-How-many-offers-can-I-publish) |
| 6 | Kwork | 해외 Gig | UNKNOWN | UNKNOWN | 파트너가 제공하는 수단 (인터페이스 표시) | 현지 세법 준수 책임 | 신규 판매자 최대 20개; 첫 주문 성공 후 300개 | 지원 국가·정산 수단은 계정/파트너 규칙에 따라 확인 필요 | [이용약관](https://kwork.com/terms_of_service) |
| 7 | Legiit | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | 공식 공개 근거 재확인 필요 | |
| 8 | ComeUp | 해외 Gig | UNKNOWN | 모든 판매자 신원확인 필요 | UNKNOWN (계정 실측 필요) | UNKNOWN | Basic 최대 6개(검증 전 포함), Plus는 무제한 | 판매자 신원확인 및 서비스 심사; 정산수단은 대시보드 확인 필요 | [Plus 플랜](https://support-en.comeup.com/article/1493-what-are-the-perks-of-a-comeup-plus-plan-and-how-do-i-sign-up) · [판매자 검증](https://support-en.comeup.com/article/1466-is-comeup-a-safe-platform-to-buy-on) |
| 9 | Truelancer Services | UNKNOWN | UNKNOWN | UNKNOWN | 수표 / NEFT / PayPal 등, 수수료는 방법별 상이 | UNKNOWN | UNKNOWN | 실제 서비스 등록 한도와 출금 요건은 대시보드 확인 필요 | [약관](https://www.truelancer.com/legal/terms-service) · [수수료](https://www.truelancer.com/legal/fee-charges) |
| 10 | Zinn Hub | 해외 Gig(시험) | UNKNOWN | UNKNOWN | Zinn Wallet / PayPal / 암호화폐 / 은행송금 / Payoneer | UNKNOWN | 멤버십별; 대시보드에 실사용/허용 수 표시 | 유효한 정산수단·양호한 계정 상태 필요 | [Zinn 관리](https://help.zinnhub.com/article/managing-your-products-zinns) · [약관](https://zinnhub.com/terms/) |
| 11 | 크몽 | 국내 | UNKNOWN | 서비스 등록 전 전문가 인증·프로필 설정 필요 | 수익금 출금용 본인 계좌 | 개인 전문가는 주민등록번호(판매 수수료 세금계산서), 사업자 전문가는 사업자·세금계산서·계좌 증빙 정보 | UNKNOWN | 전문가 인증·프로필 미완료 또는 카테고리별 증빙 미제출 시 등록 불가 | [서비스 등록](https://support.kmong.com/hc/ko/articles/54381962064281-%EC%9A%A9%EC%97%AD-%EC%84%9C%EB%B9%84%EC%8A%A4-%EB%93%B1%EB%A1%9D-%EA%B0%80%EC%9D%B4%EB%93%9C) · [개인정보·정산](https://support.kmong.com/hc/ko/articles/9386067530009-%EA%B0%9C%EC%9D%B8%EC%A0%95%EB%B3%B4%EC%9D%98-%EC%88%98%EC%A7%91-%EB%B0%8F-%EC%9D%B4%EC%9A%A9) |
| 12 | Gumroad | 해외 다운로드 | UNKNOWN | 은행 정산은 Stripe KYC, PayPal 정산은 이름·주소·전화·활성 PayPal 이메일 필요 | 한국 거주자는 KRW 현지 은행계좌 정산 지원(최소 KRW 40,000); 지원 불가 국가는 PayPal | 은행 정산은 개인 ID 또는 사업자 세금 ID·등록자료가 요구될 수 있음 | UNKNOWN | 실제 계정의 국가·은행/PayPal 경로 및 Stripe 검증 요청을 설정에서 확인 필요 | [정산 설정](https://gumroad.com/help/article/260-your-payout-settings-page.html) · [정산](https://gumroad.com/help/article/13-getting-paid.html) |
| 13 | 오투잡 | 국내 | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | 공식 공개 근거 재확인 필요 | |

기존 문서의 채널당 운영 목표 13개(`docs/obsidian-updates/2. 플랫폼 판매 전략.md`)는 **공식 상한이 아니라 가정값**이다.
`실제 등록 한도`는 대시보드에서 실측한 값만 기입하고, 가정값과 다르면 그 차이를 `막힘 사유`에 적는다.

## 사람이 직접 해야 하는 작업 (승인·제출)

- [ ] 13개 채널 계정 생성 / 기존 계정 로그인
- [ ] 신분증·주소 증명 제출 (요구하는 채널만)
- [ ] 정산 수단 등록 (은행 계좌 / Payoneer / PayPal 등)
- [ ] 세금 정보 제출 (미국 채널의 W-8BEN 등)
- [ ] 각 채널 대시보드에서 실제 등록 가능 개수 확인 후 위 표에 기입

## 2026-09-03 체크리스트

- [ ] 13개 채널의 가입·본인인증·정산·세금 상태 확인 — 로그인된 판매자 대시보드 증거 없음
- [ ] 실제 등록 한도와 막힘 사유 기록 — 계정 실측 한도 증거 없음
- [x] 사람 승인 필요한 결제·신분증 제출 분리
- [x] 상태표와 다음 작업 시작점 저장
- [ ] 일정 완료 — 계정 실측 및 전체 저장소 검증 미통과로 보류

## 다음 작업 시작점

### 프로젝트 B 카탈로그 반영 (2026-09-05)

- `docs/offer-catalog.md`의 16개 개별 오퍼와 4개 번들을 연결했다. 같은 문서의
  `Current 13-channel allocation overlay`가 최신 게시 후보표다.
- 13개 채널 모두 HOLD 또는 UNKNOWN이다. 후보 선정은 내부 범위 적합성 판단이며,
  계정별 자격·실제 한도·게시 승인을 의미하지 않는다. 기존 계정 상태값은 변경하지 않았다.
- 단계별 가격·제공 한도·납기·수정 횟수와 번들 Basic 구성은 카탈로그에서 관리한다.
- DC 관련 출시는 TK-001/002 수정·재검증이 먼저다. AU는 프로토타입 검증과
  배포 패키지 완성이 필요하다. 이후 B-1 실측 한도 안에서 후보를 배분한다.

### 계정 실측 순서

1. 2026-10-12부터 위 "사람이 직접 해야 하는 작업" 중 이미 끝난 채널부터 표에 채운다.
2. `UNKNOWN`으로 남은 공개 정책은 각 채널 공식 도움말·약관에서만 추가 확인한다. 검색 결과·블로그·사용자 경험담은 근거로 쓰지 않는다.
3. 표가 채워지면 `docs/offer-catalog.md`의 오퍼 20개를 채널별 실제 한도에 맞춰 배분한다.

## 정책 조사 메모 (2026-09-03)

- 이 표의 정산 수단·세금·등록 한도는 공식 문서의 일반 정책만 적는다. 한국 거주 판매자가 실제 이용 가능한 수단이나 계정별 조건을 보장하지 않는다.
- 2026-09-03 공개 정책 재검토에서 Fiverr, Upwork, Freelancer, Kwork, ComeUp, 크몽, Gumroad의 확인 가능 항목을 갱신했다. Contra, PeoplePerHour, Legiit, Truelancer, Zinn Hub, 오투잡은 개인 판매자용 정산·세금·한도 정책을 이 검토에서 공식 문서로 확정하지 못했다. 해당 값은 대시보드 또는 공식 지원 답변으로 확인할 때까지 `UNKNOWN`이다.
- 모든 `가입`·`본인인증(KYC)`·`세금 정보`·`실제 등록 한도` 값은 로그인한 계정 또는 사람이 보관한 공식 지원 답변의 증거가 있어야 변경한다.
- 이번 공식 문서 재대조에서 Upwork Project Catalog는 활성 20개와 심사 중 20개를 별도로 허용함을, PeoplePerHour는 중복이 아닌 Offer에 수량 상한을 두지 않음을 확인했다. 이는 공개 정책값일 뿐 해당 계정의 판매자 자격·현재 대시보드 표시 한도를 대체하지 않는다.

## 2026-09-03 당일 기록

- 변경: 공개 도움말을 재검토해 정책 근거와 사람 승인 필요 항목을 갱신했다. 계정 생성, 로그인, 결제수단 등록, 신분증·세금 정보 제출, 외부 게시를 수행하지 않았다.
- 일정: 사람 승인으로 계정 실측 기간을 2026-10-01~10-19에서 2026-10-12~10-19로 옮겼다. 2026-10-20~10-24는 KYC 보류·한도 차이·오퍼 배분 보완 버퍼로 둔다. 로컬 ICS를 재생성했으며, Google Calendar에서는 기존 B-1 반복 일정을 찾지 못해 새 외부 일정을 만들지 않았다.
- 검증: 본 문서의 13개 행을 점검했다. 가입·계정별 KYC 완료·정산 등록·세금 제출·실제 등록 한도는 로그인한 판매자 대시보드 증거가 없어 모두 `UNKNOWN` 또는 `계정 실측 필요` 상태로 유지했다. `scripts/harness_check.ps1`은 통과(필수 아티팩트·정책 링크 10개)했으나, `scripts/verify.ps1`은 두 차례 pytest 임시 폴더 정리 중 `.test-tmp` 하위 `pytest` 폴더 접근 거부(WinError 5)로 실패했다. 따라서 전체 저장소 검증은 미통과 상태다.
- 다음 시작점: 2026-10-12에 사람이 각 채널을 로그인 또는 가입한 뒤, 대시보드 화면/공식 지원 답변을 근거로 `가입`부터 `실제 등록 한도`까지 한 채널씩 기록한다. 결제·신분증·세금 제출 직전에는 별도 사람 승인을 받고, 제출 사실이나 신분증 번호는 이 문서·이벤트 로그에 기록하지 않는다.

## 2026-09-03 재대조 기록

- 변경: 판매자 대시보드·로그인 증거가 없는 상태를 유지한 채, 공식 공개 정책으로 Upwork의 활성/심사 중 Project Catalog 한도와 PeoplePerHour의 Offer 수량 정책을 갱신했다. 계정 생성, 로그인, 정산 수단·세금 정보 등록, 결제, KYC, 외부 게시를 수행하지 않았다.
- 확인 범위: 작업 환경의 브라우저에는 기존 로그인 탭이 없어 계정별 상태를 관측하지 못했다. 따라서 13개 행의 `가입`, `본인인증(KYC)`, `정산 수단 등록`, `세금 정보`, `실제 등록 한도`는 대시보드 증거가 생길 때까지 `UNKNOWN` 또는 `계정 실측 필요`로 남긴다.
- 다음 시작점: 사람 승인 후 2026-10-12부터 한 채널씩 대시보드의 상태·한도 화면을 확인하고, 제출 전 단계에서 멈춰 사람에게 승인받는다.
