# Sustainable Finance Live 2026 — D12 솔루션 가설 (Sarafu 방향)

**Date:** 2026-09-12 (Asia/Seoul, 작업일 기준 소급 작성 2026-09-17)
**Status:** 조사 기반 솔루션 가설. 실제 데이터셋 접근·팀 검증은 아직 없음.

## 조사한 방향과 선택 근거

공식 계획(`해커톤 준비 — 전체 계획`)의 D12 업무는 One Planet · Sarafu · 지리공간(Satellite to Community Space) 중
한 방향을 조사해 솔루션 가설을 정하는 것이다. **Sarafu**를 선택했다 — 새로운 방향이 아니라 이미 9/6
(`2026-09-06-problem-target-question.md`)과 9/10(`2026-09-10-solution-three-sentences.md`)에서 확정한
"Community Credit and Commitment Pools" 문제 정의를 그대로 잇는 선택이다. 공식 사이트의 Idea Starter도
이 문제 영역에 Sarafu Network를 직접 지목한다.

- One Planet(Problem Statement 1, Collaboration Reverse Challenge)은 이미 선택하지 않은 문제 영역이라 제외.
- 지리공간(Problem Statement 3, Satellite to Community Space)도 후보였지만, 위성/드론 지오스페이셜 데이터
  처리는 팀의 기존 자산(`products/01-data-cleaning-toolkit`의 표 데이터 정제·집계 파이프라인)과 기술적으로
  멀고, 9/6·9/10에 이미 다른 문제 정의를 확정해 둔 상태에서 다시 바꿀 근거가 부족하다.

## 활용 데이터

공개 실측 데이터가 실제로 존재함을 확인했다(가상의 데이터가 아님):

- **Sarafu Network Community Asset Vouchers, 2022–2023** (UK Data Service ReShare,
  https://reshare.ukdataservice.ac.uk/856593/) — 케냐·카메룬·남아공 커뮤니티 통화 이용자 약 20,000명의
  가명처리(pseudonymized) 계정과 2022-04~2023-07 전체 바우처 거래 기록.
- **Sarafu Community Inclusion Currency 2020–2021** (Nature *Scientific Data*, 2022,
  https://www.nature.com/articles/s41597-022-01539-4) — 같은 계열의 선행 공개 데이터셋 논문.
- Sarafu는 Celo 블록체인 기반 Community Asset Voucher(CAV)로, 발신/수신 계정·금액·바우처 종류·시각이
  거래 단위로 기록된다(USSD 피처폰 인터페이스 + 비수탁 지갑 두 경로).

**아직 확인하지 않은 것**: 실제 접근 신청 절차(등록·라이선스 조건), 해커톤 공식 채널이 제공하는 API가 이
공개 데이터셋과 동일한지 여부. 접근 신청은 하지 않았다.

## 사용자 행동 (데이터로 관찰하려는 것)

Sarafu 거래 기록에서 다음 세 가지 행동 신호로 "약속을 실제로 이행하고 자원을 순환시키는" 조직과
"발행만 하고 정체된" 조직을 구분할 수 있다는 것이 가설이다:

1. **순환 빈도** — 특정 조직(스포츠클럽·주택조합·소상공인 등)이 발행한 바우처가 일정 기간 내 몇 번
   재거래되는가.
2. **거래 상대방 다양성** — 같은 소수와만 거래하는지, 지역 내 여러 주체와 폭넓게 거래하는지(네트워크 밀도).
3. **바우처 보유 기간(holding period)** — 발행된 바우처가 얼마나 빨리 다시 쓰이는지(관련 선행 연구:
   "Holding Periods: Measuring the Inverse of Money Velocity from Transaction Records").

이 세 지표는 전통 신용 기록(담보·현금흐름 서류) 없이도 "이 조직이 실제로 지역 경제 안에서 활동하고
있다"는 증거를 거래 로그만으로 재구성하려는 시도다.

## 기대 결과

은행·펀더·지자체가 담보나 재무제표 없이도 볼 수 있는 **"커뮤니티 순환 활동 요약"**(사람이 검토하는 한 페이지
리포트) — 9/10에 이미 정한 원칙을 그대로 유지한다: **신용점수나 자동 대출 판단은 만들지 않는다.** 조직이
자신의 실질 활동을 파트너에게 더 명확히 설명하도록 돕는 도구다.

이 방향이 특히 유효한 이유: 위 산출물의 핵심 작업(거래 로그 정제 → 이상치/중복 제거 → 집계 지표 산출 →
사람이 읽는 요약 리포트)은 `products/01-data-cleaning-toolkit`이 이미 하는 작업과 같은 기술 스택이다.
즉 새 기술을 배우지 않고 기존 자산을 재사용해 프로토타입을 만들 수 있다는 것이 근거이며, 아직 실제로
Sarafu 데이터에 그 파이프라인을 돌려본 것은 아니다.

## 범위 밖 (9/10 결정 유지)

신용평가, 대출 자격·가격 판단, 자금 보관, 자동 금융 조언, 실제 고객·조직 데이터 수집.

## 결과 기록

- **산출물·증빙 링크:** 본 문서 + [UK Data Service 데이터셋](https://reshare.ukdataservice.ac.uk/856593/),
  [Nature Scientific Data 논문](https://www.nature.com/articles/s41597-022-01539-4),
  [공식 해커톤 페이지](https://sustainablefinance.live/hackathon)(Problem Statement 2 Idea Starter 확인).
- **실제 진행 내용·검증 결과:** 공식 사이트에서 Problem Statement 1~4의 Idea Starter 전문을 직접 확인해
  Sarafu·One Planet·지리공간이 각각 무엇을 가리키는지 처음으로 명확히 파악했다. Sarafu 공개 데이터셋의
  실재를 웹 검색으로 확인(가상 전제 아님). 9/6·9/10 결정과의 일관성을 재확인했다.
- **실패 원인·남은 업무:** 실제 데이터셋 접근 신청·다운로드는 하지 않음. 접근 조건(등록·라이선스) 미확인.
  기존 데이터 클렌징 파이프라인을 Sarafu 스키마에 맞춰 돌려본 적 없음(가정일 뿐).
- **다음 행동:** 10/4(공식 일정 "MVP 첫 화면") 전에 (1) UK Data Service 접근 조건 확인, (2) 표본
  일부라도 확보되면 `products/01-data-cleaning-toolkit` 파이프라인으로 소규모 재현 시도, (3) 부트캠프
  (10/16) 브리핑과 이 가설을 대조.
