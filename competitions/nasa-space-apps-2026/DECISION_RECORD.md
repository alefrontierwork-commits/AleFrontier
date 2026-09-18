# N5 — NASA Space Apps Challenge 2026 · 결정 기록

## 대회 개요 (2026-09-18 조사)

- 주최: NASA (전 세계 지역 행사 + 가상 Universal Event 병행)
- 행사 기간: **2026-11-14 ~ 11-15**
- 참가 등록: 2026-08-26 시작, 행사 종료 시점까지 등록 가능
- 팀 구성 가능 시점: **2026-09-17부터**(이미 열림, 오늘 09-18 기준 진행 중)
- 팀 규모: 최대 6명
- 챌린지 요약(Challenge Summaries) 공개: **2026-09-17**(이미 공개됨)
- 전체 챌린지 본문 + NASA·우주기관 파트너 데이터셋 공개: **2026-10-28**
- 프로젝트 제출 마감: 2026-11-15 23:59(현지 시간)
- 설문(참가 후속): 2026-11-30까지

출처: [2026 NASA Space Apps Participant Terms and Conditions](https://www.spaceappschallenge.org/legal/),
[Welcome to the 2026 NASA Space Apps Challenge!](https://www.spaceappschallenge.org/2026/),
[Registration is Now Open for the 2026 NASA Space Apps Challenge — Astrobiology](https://astrobiology.com/2026/09/04/registration-is-now-open-for-the-2026-nasa-space-apps-challenge/)

## 비용 게이트 결과: 통과

참가 자체가 전면 무료다(등록비·참가비 없음, 현장/온라인 선택 가능). N4(Nebius)처럼 카드
등록이나 유료 크레딧 신청이 필요한 구조가 없다. 최종 제출물도 "무료 도구·테스트 환경만
사용"이라는 기존 0원 원칙과 충돌하지 않는다 — 필요한 비NASA 자료·라이브러리는 자유
이용 가능하거나 OSI 준수 오픈소스 라이선스여야 한다는 규정 자체가 유료 서비스 사용을
사실상 배제한다.

## 최종 제출물 제작 허용 범위 (공식 규정 확인 완료)

- **AI 도구 사용**: 명시적 제한 없음. 단, 사용한 모든 자원(오픈소스 포함)은 반드시 출처
  인용 필요.
- **외부 라이브러리·API**: 자유 이용 가능하거나 OSI 준수 오픈소스 라이선스인 것만 허용.
  각 라이브러리 라이선스를 문서화하고 출처 인용 필수.
- **지식재산권**: 원본 제출 콘텐츠는 Apache 2.0 또는 OSI 준수 라이선스로 자동 배포된다.
  제3자 자료는 해당 라이선스 조건을 그대로 준수해야 한다. 라이선스 문서 미제출 시 제출물
  자체가 수용되지 않는다.
- 팀 구성·참가 자격상 별도의 기술 요건이나 연령 제한은 없음(단 미성년자는 보호자 동반
  필요, 중국 소재·소유 기관과 연계된 참가는 제한).

출처: [2026 NASA Space Apps Participant Terms and Conditions](https://www.spaceappschallenge.org/legal/)

## 14개 챌린지 요약 확인 (2026-09-18 후속)

공식 사이트 `spaceappschallenge.org/2026/challenges/`에서 9/17 공개된 14개 챌린지 요약을
전부 확인했다(전체 데이터셋은 10/28 공개 전까지 미확정이라 요약 수준 검토만 가능).

전체 목록: Abandoned but not Forgotten(달·화성 방치 장비 스토리텔링) · Be An Earth System
Trend Detective(NASA 변수 트렌드 탐지·시각화) · Build a Junior Astronaut Mission
Trainer(미션 트레이드오프 게임) · CLPS Lunar Mission Browser(달 남극 착륙지 비교 툴) ·
Create Health Monitoring Software for Astronauts(우주비행사 건강 모니터링) · Dancing with
the SARs(NISAR 레이더로 지표 변화 시각화) · Field Shift: Adapting Farms with NASA
Data(농지 의사결정 지원 도구) · Flame in Freefall(미세중력 연소 데이터 AI 대시보드) ·
Harmonization of MODIS and VIIRS Hot Spots(두 위성 센서의 화재 핫스팟 기록 통합) ·
Identify Earth Locations that Analog the Moon and Mars(지구-달/화성 유사지형 식별) ·
Interplanetary Survival Guide: Martian Map(화성 탐사 통합 지도) · Planet X and
SPHEREx(SPHEREx 하늘 이미지 웹 뷰어) · Space Mission Design Game(미션 설계 게임) ·
The Earth Information Jukebox(지구 시각화를 소리로 변환).

### 좁힌 후보 3개 (기존 자산·원칙과의 적합도 기준)

1. **Harmonization of MODIS and VIIRS Hot Spots** — 서로 다른 두 위성 센서의 화재
   핫스팟 기록을 하나의 "연소 활동 캘린더"로 통합하는 문제. **Data Cleaning
   Toolkit의 핵심 역량(서로 다른 스키마·형식의 데이터를 정합성 있게 합치는 것)과
   가장 직접적으로 겹친다.**
2. **Flame in Freefall** — 미세중력 연소 데이터를 AI가 요약·순위화·해석하는
   대시보드. "AI는 근거·요약만 제공, 최종 판단은 사람"이라는 기존 OpenProof/데이터
   클렌징 툴킷 원칙을 그대로 적용 가능.
3. **Field Shift: Adapting Farms with NASA Data** — NASA 지구관측 데이터로 농가의
   작물 순환 의사결정을 지원. Sarafu 솔루션 가설(신용점수·자동판단 금지, 사람이
   검토하는 요약 리포트)과 같은 패턴.

**추천**: 1번(Harmonization of MODIS and VIIRS Hot Spots)이 재사용 가능한 기존 코드
자산과 가장 가깝고 난이도도 상대적으로 낮아 보인다. 최종 트랙 확정은 사람 결정이
필요하다.

## 트랙 확정: Harmonization of MODIS and VIIRS Hot Spots (2026-09-18)

3개 후보 중 **Harmonization of MODIS and VIIRS Hot Spots**로 확정했다 — 솔로 참가
기준으로 판단, 서로 다른 두 위성 센서(MODIS·VIIRS)의 화재 핫스팟 기록을 하나의
"연소 활동 캘린더"로 통합하는 단일 범위 문제라 다른 두 후보(Flame in Freefall의
미세중력 연소과학 지식, Field Shift의 농업·토양·작물 다중 도메인 지식)보다 요구
도메인 지식이 적고, Data Cleaning Toolkit의 스키마 정합·병합 로직을 거의 그대로
재사용할 수 있어 기간 내 혼자 완주하기에 가장 유리하다고 판단했다.

## 아직 확인 안 된 것 / 다음 행동

- 팀 구성(개인 참가 vs 팀 참가) 여부는 아직 미결정(현재 계획은 솔로 참가 전제).
- 확정 트랙의 실제 요구 데이터(MODIS·VIIRS 화재 핫스팟 산출물)의 정확한 접근 경로·
  포맷은 10/28 전체 챌린지 본문·데이터셋 공개 후 확인 필요 — D01(10/28)에서 진행.
- 구체적 문제 정의(대상 사용자, 성공 지표, 범위 밖 항목)는 아직 작성 전 — N1·N2와
  같은 형식으로 데이터 공개 후 작성한다.

## Notion 일정 D01(10/25 "문제·데이터 후보")과 실제 데이터 공개일(10/28) 불일치

Notion에 이미 등록된 D01 항목은 "NASA 공개 데이터 후보와 사용자 문제를 조사한다"를
목표로 10/25에 잡혀 있으나, 공식 전체 데이터셋 공개는 10/28로 D01보다 3일 늦다. 챌린지
**요약**은 9/17에 이미 공개돼 있어 요약 수준 검토는 10/25 이전에도 가능하지만, "데이터
후보"를 실제로 정하려면 10/28 이후여야 정확하다. 이 불일치는 사람 확인 후 D01 날짜를
10/28 이후로 조정할지, 아니면 D01을 "요약 검토"로 범위를 좁히고 별도 날짜에 "데이터
후보"를 새로 잡을지 결정이 필요하다.
