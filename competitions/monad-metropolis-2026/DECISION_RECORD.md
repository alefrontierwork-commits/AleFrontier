# Monad Metropolis 2026 — 결정 기록 (N1)

**작성일:** 2026-09-18
**대회:** [Monad Metropolis](https://hackathon.monad.xyz/) — Monad 재단 주관, 온라인,
빌드 기간 2026-09-01~10-13(6주), 심사 10/14~27, 수상자 발표 11/3
**Notion 원본:** "Project N1 — Monad Metropolis · 프로젝트 시작" (오늘 목표: 즉시 구현 시작 /
완료 기준: 트랙·문제 정의와 테스트넷 환경을 바로 시작)

## 대회 개요 (웹 조사, 2026-09-18)

- Monad은 EVM 완전 호환 + 병렬 실행으로 초당 최대 1만 TPS를 내는 레이어1 블록체인
  (2025-11-24 메인넷 출시).
- 상금 $250,000+: 트랙 4개 × $30,000(각 트랙 3팀 균등 분배) + 그랜드 챔피언 $25,000(전
  트랙 통합) + 스폰서 바운티 $56,000+.
- 4개 트랙: (1) 온체인 금융·트레이딩, (2) 소비자 상품·결제, (3) 소셜·어텐션·문화, (4) 신뢰·
  정체성·AI 인프라.
- 참가 자격: 팀/솔로 모두 가능, 온체인 경험·사전 자금조달 불필요. 가입은 GitHub/Google/
  Discord 로그인(무료).
- 제출 요건: "작동하는 제품 + 공개 프로젝트 프로필(데모, 짧은 설명, 코드 링크)". 오픈소스
  필수 아님. 10/13 제출물은 이번 6주 안에 새로 만든 것이어야 함(기존 팀/컨텍스트는 허용).

## 비용 게이트 확인 결과 — **통과 (테스트넷 기반 진행 시 0원 유지 가능)**

Nebius(N4)와 달리, Monad Metropolis는 카드 등록이나 실제 청구 없이 0원 원칙을 지키며
참가할 수 있는 경로가 확인됐다.

- **해커톤 참가 자체 무료**: 공식 페이지 전체에서 참가비·팀 등록비·심사 수수료 등 금전적
  비용이 전혀 명시되지 않음.
- **개발용 자금(MON) 확보 경로도 무료**: Monad 테스트넷(체인ID 10143, RPC
  `https://testnet-rpc.monad.xyz`)용 공식 파우셋(`faucet.monad.xyz`)에서 신규 개발자는
  이더리움 메인넷 보유 자산 없이 **0.5 MON을 무료로** 받을 수 있다. (일부 서드파티
  파우셋(Alchemy 등)은 "이더리움 메인넷에 0.001 ETH 이상 보유" 조건으로 10 MON을 주는
  옵션도 있지만, 이건 봇 방지용 잔액 확인일 뿐 구매·결제가 아니며 필수 경로도 아니다 —
  공식 파우셋의 무조건 무료 티어로 충분.)
- **제출물이 메인넷 배포를 요구하지 않음**: FAQ("What do I submit?")는 "작동하는 제품 +
  데모 + 코드 링크"만 요구할 뿐 메인넷/테스트넷을 지정하지 않는다. 실제로 과거·현재
  Metropolis 제출작 중 테스트넷 기반으로 명시한 사례(`YieldShield/yieldshield-monad`,
  "Metropolis testnet build")가 존재해 테스트넷 제출이 관행적으로 인정됨을 확인했다.
  (반대로 `deltamon` 프로젝트처럼 "테스트넷에 유동성이 없어서" 자체적으로 메인넷을
  택한 사례도 있으나, 이는 프로젝트 설계 선택이지 대회 규정이 아니다.)
- **결론**: 이번 참가는 **테스트넷에서만 빌드·데모**하는 것으로 범위를 고정하면 지갑 생성
  (무료)·테스트넷 토큰(무료 파우셋)·RPC(공식 무료 엔드포인트 또는 해커톤 제공 QuickNode
  Build Plan/Tenderly Pro 등 스폰서 무료 인프라) 전부 비용 없이 진행 가능하다. 실비용이
  발생하는 유일한 경로는 "실제 MON을 구매해 메인넷에 배포"하는 선택인데, 이는 범위 밖으로
  못박는다.

## 범위 밖 항목 (0원 원칙 유지를 위한 확정)

- **메인넷 배포·실제 MON 매수는 하지 않는다** — 테스트넷 빌드·데모로 완결한다.
- 서드파티 파우셋의 "이더리움 메인넷 0.001 ETH 보유" 조건부 옵션은 이용하지 않는다(불필요 —
  공식 파우셋 무료 티어로 충분).
- 심사에서 메인넷 제출작보다 불리할 가능성은 감수한다(등수·상금보다 0원 원칙과 실행 가능한
  데모 완성을 우선한다 — Hack Apertus 등 기존 결정과 같은 기준).

## 트랙 확정: Track 04 (신뢰·정체성·AI 인프라) — 2026-09-18

4개 트랙을 비교(도메인 지식·기술 복잡도·기존 자산 연결·솔로 3.5주 완성 난이도·스폰서
바운티 기준)한 결과 Track 04를 선택했다. 근거: (1) OpenProof·데이터 클렌징 툴킷의 "AI는
증거·제안만 만들고 최종 판단은 사람이 한다"는 기존 원칙을 그대로 재사용 가능, (2)
ERC-8004 레퍼런스 구현·공식 가이드(`docs.monad.xyz/guides/erc-8004`)가 이미 있어 설계
부담이 낮음, (3) ack3 스폰서 바운티($15,000, 보안 스캔)와 유사 방향의 기존 제출작
(`MonadGuard`: 에이전트 도구 온체인 신뢰 레지스트리)이 확인돼 패턴이 검증됨, (4) Track
01(온체인 금융)보다 스마트컨트랙트 로직이 얇아 3.5주 솔로 완성 리스크가 낮음.

## 문제 정의 (2026-09-18 후속)

**ERC-8004 배경**: Ethereum 표준으로, AI 에이전트에게 (1) Identity Registry(ERC-721 기반
휴대 가능한 신원), (2) Reputation Registry(상호작용 후 구조화된 피드백을 온체인에 영구
기록), (3) Validation Registry(제3자 검증자가 고위험 작업을 검증 — 개발 중)를 제공한다.
Monad에 이미 배포돼 있다(Identity `0x8004A169...`, Reputation `0x8004BAa1...`).

**기존 유사 제출작과의 차별화 필요**: `MonadGuard`(에이전트 도구/MCP 서버 대상 범용 보안
스캐너 + 온체인 신뢰 레지스트리)가 이미 이 방향으로 제출돼 있어, 똑같은 "범용 에이전트
도구 신뢰 스캐너"를 만들면 중복이다. AleFrontier가 실제로 가진 자산(데이터 클렌징·검증
파이프라인)에 특화해 차별화한다.

**문제**: 데이터 정리·검증을 수행하는 AI 에이전트(예: `products/01-data-cleaning-toolkit`,
`competitions/opencv-ai-competition-2026`의 OpenProof)가 만든 "증거 JSON"(무엇을 검토했고,
왜 의심스러운지, 사람이 검토해야 하는지)은 지금은 로컬 파일로만 남는다. 이 에이전트의
결과물을 나중에 다른 사람·조직(예: 데이터를 구매하는 고객, 협업하는 다른 에이전트)이
받았을 때, "이 에이전트가 실제로 얼마나 신뢰할 만한지"(과거 검증 이력, 사람 승인율,
오탐률)를 확인할 방법이 없다 — 매번 처음부터 결과를 재검토해야 한다.

**해결 방향**: OpenProof/데이터 클렌징 툴킷이 이미 만드는 "증거 이벤트"(버전 관리된 JSON,
`EVIDENCE_SUFFICIENT`/`REOBSERVE`/`HUMAN_REVIEW` 같은 상태값)를 ERC-8004 Identity +
Reputation Registry에 연결한다 — 에이전트가 Identity Registry에 등록되고, 사람이 각
증거 이벤트를 검토·승인/거부한 결과가 Reputation Registry에 구조화된 피드백으로 쌓인다.
그 결과 "이 데이터 정리 에이전트는 과거 N건 중 M건이 사람 승인을 통과했다"는 기록을
누구나 온체인에서 검증할 수 있게 된다. 모델이 최종 판단을 대신하지 않는다는 원칙
(OpenProof·데이터 클렌징 툴킷과 동일)은 그대로 유지 — 에이전트는 여전히 제안만 하고,
온체인에 남는 건 "사람이 그 제안을 어떻게 판정했는지"의 기록이다.

## 대상 사용자

데이터 정리·검증 결과를 외부(고객, 협업 파트너, 다른 자동화 파이프라인)에 전달해야 하는
1인 데이터 작업자·소규모 팀 — 결과를 받는 쪽이 "이 결과를 얼마나 믿어야 하는지" 판단할
근거가 필요한 상황.

## 성공 지표

- 합성 데이터로 만든 증거 이벤트 N건을 실제로 Monad 테스트넷의 ERC-8004 Identity +
  Reputation Registry에 기록하고, 조회 시 사람이 읽을 수 있는 신뢰 이력(승인율 등)이
  나오는 데모 1개 완성
- 기존 OpenProof/데이터 클렌징 파이프라인 코드를 최소 침습적으로 재사용(증거 JSON
  스키마를 온체인 트랜잭션으로 매핑하는 어댑터만 신규 작성)
- 마감(10/13)까지 실행 가능한 데모 + 이 결정 기록 1개 완성 — 등수·상금은 성공 지표에
  포함하지 않는다(Hack Apertus와 동일 기준)

## 범위 밖 항목

- 실제 고객 데이터 사용 금지 — 합성 데이터만 사용(AleFrontier 운영 원칙)
- 에이전트의 자동 수정 실행(사람 승인 없는 온체인 쓰기)은 만들지 않는다
- Validation Registry(제3자 검증자 모델, "개발 중")는 이번 데모 범위에서 제외 —
  Identity + Reputation 두 레지스트리만 사용
- 범용 "모든 종류의 AI 에이전트/MCP 서버" 신뢰 스캐너는 만들지 않는다(MonadGuard와
  중복) — 데이터 정리·검증 에이전트라는 좁은 도메인에 한정
- 메인넷 배포·실제 MON 매수는 하지 않는다(위 비용 게이트 결정과 동일)

## ERC-8004 SDK 조사 + 증거 JSON→온체인 매핑 설계 (2026-09-18 후속)

### SDK 실사용법 (agent0-py, `pip install agent0-sdk`)

- Monad 테스트넷(chainId 10143)은 agent0 SDK가 **공식 지원**한다(Ethereum/Base/Polygon/BSC
  메인넷·테스트넷과 함께 배포 목록에 포함 확인). Monad 공식 가이드(`docs.monad.xyz/guides/
  erc-8004`)의 컨트랙트 주소(Identity `0x8004A169FB4a3325136EB29fA0ceB6D2e539a432`,
  Reputation `0x8004BAa17C55a88189AE136b182e5fdA19dE9b63`)와 agent0 SDK 배포 목록이
  일치함을 교차 확인했다.
- 초기화: `SDK(chainId=10143, rpcUrl=<Monad 테스트넷 RPC>, signer=<지갑 프라이빗키>,
  ipfs="pinata", pinataJwt=<Pinata JWT>)` — 프라이빗키는 트랜잭션 서명에 필수(읽기 전용
  제외), IPFS 저장소는 Pinata/Filecoin/로컬 노드 중 선택(무료 Pinata 계정으로 충분,
  0원 원칙 유지 가능).
- 에이전트 등록(Identity Registry): `sdk.createAgent(name, description, image)` →
  `agent.setMCP(...)`/`agent.setA2A(...)`로 엔드포인트 설정 → `agent.registerIPFS()` →
  `tx.wait_confirmed()`로 `agentId` 확보.
- 피드백 기록(Reputation Registry): `sdk.giveFeedback(agentId, value, feedbackFile=...)` —
  `feedbackFile`은 `sdk.prepareFeedbackFile({...})`로 임의 JSON을 IPFS에 올려 첨부 가능.
- 조회: `sdk.getReputationSummary(agentId)`로 평균 평점 등 요약 확인, `sdk.searchFeedback(...)`
  로 개별 피드백 검색.

출처: [Agent0 SDK 공식 문서](https://sdk.ag0.xyz/docs), [agent0-py GitHub](https://github.com/agent0lab/agent0-py),
[Monad ERC-8004 가이드](https://docs.monad.xyz/guides/erc-8004)

### 기존 OpenProof 증거 스키마 확인 (`competitions/opencv-ai-competition-2026/openproof_pipeline.py`,
`openproof_contract.py`)

현재 `Evidence` 데이터클래스 필드: `schema_version, opencv_version, frame_sha256,
edge_pixels, sharpness, coverage, component_count, red_pixels, decision, next_action`.
`decision`은 `Decision` Enum(`EVIDENCE_SUFFICIENT`/`REOBSERVE`/`HUMAN_REVIEW`/
`RISK_OBSERVED`), `next_action`은 `NextAction` Enum — 둘 다 이미 문자열 직렬화 가능
(`asdict()` 결과가 그대로 JSON 직렬화됨).

### 매핑 설계

1. **에이전트 등록(1회)**: 데이터 정리·검증 파이프라인 자체를 하나의 에이전트로
   `sdk.createAgent()`에 등록 — name/description은 "AleFrontier Data Cleaning/OpenProof
   Evidence Agent" 식으로 고정. 반환된 `agentId`를 이후 모든 피드백에 재사용.
2. **증거 이벤트마다 1건의 `giveFeedback` 호출**: 사람이 각 `Evidence` 레코드를 검토한
   뒤(승인/거부) 기록 — `value`는 사람 판정 결과(예: 승인=100, 거부=0 또는 부분 점수),
   `feedbackFile`에는 `asdict(evidence)` 전체(스키마 버전·프레임 해시·의사결정 값 등)를
   그대로 IPFS에 올려 원본 증거를 보존. 이 매핑은 기존 코드를 수정하지 않고 **어댑터
   함수 하나**(`Evidence` → `giveFeedback` 인자)만 추가하면 된다 — DECISION_RECORD
   상단의 "최소 침습적 재사용" 성공 지표와 일치.
3. **신뢰 이력 조회**: `sdk.getReputationSummary(agentId)`가 "과거 N건 중 M건 사람
   승인 통과"에 해당하는 평균 평점·건수를 그대로 제공 — 별도 집계 로직을 새로 만들
   필요가 없다.
4. **사람 판단 원칙 유지**: `giveFeedback`을 호출하는 시점 자체가 "사람이 이미 검토를
   마친 후"이므로, 에이전트가 자동으로 온체인에 쓰는 것이 아니라 사람 승인 결과만
   기록된다는 원칙이 SDK 사용 흐름과 자연스럽게 맞아떨어진다.

## 다음 행동

1. ~~트랙 선정~~ — 완료 (2026-09-18, Track 04)
2. ~~문제 정의~~ — 완료 (2026-09-18, 위 참고)
3. ~~ERC-8004 SDK 조사 + 매핑 설계~~ — 완료 (2026-09-18, 위 참고)
4. (사람) 해커톤 공식 가입(`hackathon.monad.xyz`, GitHub/Google/Discord 로그인).
5. (사람) EVM 지갑 준비(MetaMask 등) + Monad 테스트넷 연결 + 공식 파우셋에서 MON 수령
   + Pinata 무료 계정(JWT 발급). 시드 구문·프라이빗키는 Claude에게 절대 공유하지 않는다.
6. 계정·지갑·Pinata 준비 확인되면 최소 스모크 테스트(에이전트 1개 등록 + 합성 증거
   1건에 대한 피드백 1건 기록)부터 시작 — 어댑터 함수 구현 포함.
