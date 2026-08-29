# 프로젝트 A-1 OpenCV AI Competition 2026

**작업 범위:** 2026-08-28 일정 — OpenCV 요구사항 체크리스트·재사용 자산 선정
**실행 기록일:** 2026-08-29
**상태:** 완료 — 외부 등록·AWS 생성·제출은 미실행

## 근거 링크

- [공식 대회 개요 및 요구사항](https://opencv26.devpost.com/)
- [공식 규정](https://opencv26.devpost.com/rules)
- [AWS Compute Grant 신청서](https://www.jotform.com/) — 공식 대회 페이지에서 연결됨; 제출 전 실제 대상 폼을 다시 확인한다.

## 요구사항 체크리스트

| 항목 | 상태 | 완료에 필요한 증빙 |
| --- | --- | --- |
| 참가 자격 | 확인 필요 | 거주 국가의 성년 연령 충족, 금지 대상국/운영·심사 관계자 제외 여부를 등록 직전에 공식 규정으로 재확인 |
| 팀·등록 | 미실행 | Devpost 계정, 팀 대표자 지정, 각 팀원의 자격 확인 |
| OpenCV 5 | 필수·로컬 검증 완료 | 핵심 이미지 또는 영상 분석에 OpenCV 5를 실질적으로 사용한 코드·테스트·아키텍처 증빙 |
| AWS | 필수·배포 보류 | 프로젝트의 의미 있는 구성요소가 AWS에서 실행된 배포 증빙 |
| 데이터 권리·책임 사용 | 필수·설계 원칙 확정 | 라이선스/동의가 명확한 공개 또는 합성 입력만 사용, 실제 고객 데이터·무단 미디어·자격증명 제외 |
| 기술 보고서 | 필수·미구현 | 문제, 사용자, 아키텍처, OpenCV 5 구현, AWS 배포, 평가, 한계, 책임 사용 |
| 코드·재현성 | 필수·미구현 | 심사자 접근 가능 저장소 또는 아카이브, 고정 의존성, 빌드·배포·테스트 절차 |
| 아키텍처 다이어그램 | 필수·미구현 | OpenCV 5와 AWS 구성요소를 명확히 표시 |
| 동작 데모 | 필수·미구현 | 웹 엔드포인트 또는 심사자와 합의된 라이브 화면 공유 |
| 영상 | 필수·미구현 | 팀·동작 화면·아키텍처·핵심 결과를 포함한 공개/일부공개 5분 이하 영상 |
| 평가·실패 사례 | 필수·미구현 | 프로젝트에 맞는 정량/정성 평가, 실패 사례 또는 한계 |
| COOL 특별상 | 보류 | AWS Graviton/Arm에서 COOL 핵심 워크로드 실행, 재현 가능한 기준선 대비 측정이 있을 때만 선택 |
| Agentic Vision 특별상 | 보류 | OpenCV 5 출력이 이후 계획·도구 호출·행동·사람 승인 요청을 실제로 바꾸는 trace와 제어·실패 처리 증빙이 있을 때만 선택 |

## 결정 사항

1. 기본 진입 조건은 OpenCV 5 + AWS로 고정한다. COOL과 Agentic Vision은 전체 수상에 필수가 아니므로, 최소 파이프라인 검증 뒤에 실증 가능할 때만 선택한다.
2. “AI 코딩 도구를 사용했다”는 사실만으로는 Agentic Vision 자격이 되지 않는다. 선택 시에는 시각 결과가 다음 행동을 변경한 실행 trace를 별도 산출물로 만든다.
3. 외부 등록, AWS 리소스 생성, Compute Grant 신청, 배포 및 제출은 사람의 명시적 승인이 필요한 외부 행동으로 분리한다.
4. 현재 공식 페이지는 카드에 `Oct 26, 2026 @ 11:45pm PDT`, 본문에는 `11:59 p.m. Pacific Time`을 각각 표시한다. 마감은 보수적으로 **2026-10-26 23:45 PDT 이전**으로 관리하고, 등록·제출 직전에 공식 화면을 다시 확인한다.

## 재사용 자산 선정

| 자산 | 결정 | 재사용 범위와 근거 |
| --- | --- | --- |
| `docs/security.md` | 선정 | 실제 고객 데이터, 자격증명, 무권리 미디어를 배제하고 미확인 정보를 `UNKNOWN`으로 남기는 증빙 규칙을 적용한다. |
| `scripts/harness_check.ps1`, `scripts/verify.ps1` | 선정 | 새 코드가 추가될 때 저장소 계약·회귀 검증의 공통 게이트로 사용한다. 대회 코드 자체나 AWS 동작을 대신 검증하지는 않는다. |
| `products/01-data-cleaning-toolkit/` | 부분 선정 | `build_workbook.py` 등의 제품 코드는 재사용하지 않는다. 합성 샘플만 사용하고 검증 결과를 남기는 작업 방식만 참고한다. |
| `products/02-budget-tracker/` | 제외 | Excel/Apps Script 제품 자산으로 OpenCV 5·AWS 핵심 요건과 기술적 결합점이 없다. |
| `phi-worker/` | 제외 | 현재 로컬 모델 라우팅·운영 자동화 자산이며, 대회 핵심 비전 파이프라인과 직접 결합하면 범위·보안·재현성 위험이 커진다. |
| 기존 대회 계획 파일 | 선정 | `alefrontier_revised_plan_2026.ics`의 A-1 일정과 이 진행 기록을 추적 기준으로 사용한다. |

## 금지 사항

아래 항목은 주제·데이터·구현·제출 전 단계 전체에 적용한다. 예외가 필요하면 작업 전에 근거와 승인 여부를 별도로 기록한다.

| 금지 항목 | 이유 |
| --- | --- |
| 실제 고객 데이터, 고객 사진·영상, 업무용 CCTV 원본 사용 | 고객 동의·개인정보·보안 위험이 있으며 프로젝트 운영 원칙에 어긋난다. |
| 출처·저작자·라이선스를 확인하지 않은 이미지·영상·데이터셋 사용 | 대회는 필요한 권리나 동의 없는 데이터·미디어 사용을 거부 사유로 둔다. 검색 결과, SNS, Kaggle 자료는 확인 전에는 사용할 수 없다. |
| 라이선스가 연구 전용·비상업용·재배포 제한인데 사용 범위가 맞는지 확인하지 않은 데이터 사용 | 제출물·영상·보고서에 공개될 수 있는 사용 범위와 충돌할 수 있다. |
| 개인정보, 얼굴, 차량 번호, 위치 정보 등 민감 정보가 포함된 자료를 무단 수집·업로드·공개 | 개인정보·감시 위험을 만들며 책임 있는 사용 요건에 맞지 않는다. |
| 실제 위험 행동을 유도하거나 사람·동물·재산에 위해가 될 수 있는 현장 실험 | 안전한 합성 입력 또는 비위험 환경의 검증으로 대체한다. |
| AWS 접근 키, 비밀번호, 토큰, 개인 식별 정보, 비공개 URL을 코드·스크린샷·영상·저장소에 넣기 | 비밀정보 유출을 막기 위해서다. 예시는 더미 값으로 대체한다. |
| 대회 등록·투표·심사·플랫폼 트래픽을 봇, 다중 계정, 자동화 등으로 조작 | 공식 규정의 공정성 위반이며 실격 사유가 될 수 있다. |
| 성능, 측정값, AWS 실행 여부, 사람 검토 여부를 실제보다 좋게 표시 | 대회 규정의 허위·오도 금지 및 증빙 원칙을 위반한다. |
| OpenCV 5 또는 AWS를 형식적으로만 넣고 핵심 기능인 것처럼 주장 | 두 기술은 프로젝트의 실질적 이미지·영상 분석과 실행 구성요소에 사용해야 한다. |
| 제3자 모델·코드·데이터를 출처와 라이선스 없이 제출물에 포함 | 사용 권리와 기여 내용을 증명할 수 없으며 제출 라이선스와 충돌할 수 있다. |
| COOL 또는 Agentic Vision 특별상 조건을 충족하지 않는데 해당 경로를 주장 | 각 경로에는 별도의 실행·측정·trace 증빙이 필요하다. |
| 명시 승인 없이 AWS 리소스 생성, 외부 배포, Devpost 등록·제출, Compute Grant 신청 | 비용·계정·외부 공개를 수반하는 행동이므로 별도 승인이 필요하다. |

### 데이터 허용 전 확인표

데이터 파일 하나라도 프로젝트에 넣기 전에 다음 네 가지를 기록한다: 원본 URL, 라이선스/이용 조건, 사용 목적(학습·테스트·데모 중 무엇인지), 공개·재배포 가능 여부. 하나라도 `UNKNOWN`이면 사용하지 않는다.

## 다음 작업 입력값

다음 일정인 “OpenCV 5·AWS 개발환경과 최소 파이프라인 검증”에는 아래를 입력으로 사용한다.

- 문제 정의와 대상 사용자: 아직 `UNKNOWN`; 실제 고객 데이터 없이 공개 라이선스 또는 합성 이미지/영상으로 검증 가능한 주제를 먼저 선택한다.
- 최소 성공 조건: OpenCV 5를 호출하는 이미지/영상 처리 1개, 그 결과를 사용하는 AWS 구성요소 1개, 재실행 가능한 테스트 1개.
- 필수 산출물 시작점: `requirements` 고정 파일, 의존성 잠금 파일, 실행 명령, 입력 데이터 출처/라이선스 기록, 실패 사례 1건.
- 판단 게이트: AWS 비용·계정·권한 설정은 사전 명시 승인 후에만 진행한다. COOL/Agentic Vision은 최소 파이프라인 후 증빙 가능성을 기준으로 결정한다.

## 막힌 항목·남은 위험·다음 행동

- **막힘:** 주제·대상 사용자·데이터셋·AWS 계정 상태가 아직 결정되지 않았다. 이 기록에서 추정하지 않는다.
- **남은 위험:** 공식 페이지의 마감 시각 표기가 서로 다르며, 규정은 변경될 수 있다. 제출 전 공식 공고와 규정을 다시 확인한다.
- **남은 위험:** 공개 데이터도 재배포·상업적 사용·초상권 조건이 다를 수 있다. 선정 전에 라이선스와 사용 범위를 기록한다.
- **다음 행동:** OpenCV 5와 AWS를 포함한 최소 파이프라인을 합성 또는 권리 확인된 공개 입력으로 로컬에서 먼저 검증하고, AWS 단계는 승인 후에만 실행한다.

## 재열람 확인

- 2026-08-29: 이 파일, [공식 대회 개요](https://opencv26.devpost.com/), [공식 규정](https://opencv26.devpost.com/rules)을 다시 열어 요구사항·링크·결정사항을 확인했다.
- 2026-08-29: `powershell -ExecutionPolicy Bypass -File .\\scripts\\harness_check.ps1` 통과, 이어서 `powershell -ExecutionPolicy Bypass -File .\\scripts\\verify.ps1` 통과 (`160 passed, 1 skipped`, 28.06초)로 저장소 검증 게이트를 확인했다.

## 2026-08-29 — OpenCV 5·AWS 개발환경 및 최소 파이프라인 검증

**상태:** 완료 — 로컬 OpenCV 5·Lambda 호환 최소 파이프라인과 표준 저장소 검증을 통과했다. AWS 계정·리소스·배포는 실행하지 않았다.

### 결정 사항

1. Python 3.12 격리 환경에는 GUI가 필요 없으므로 `opencv-python-headless==5.0.0.93`만 설치한다. OpenCV 5.0.0을 실제 import로 확인하는 것이 요구사항 증빙의 최소 단위다.
2. 최소 파이프라인은 자체 생성한 128×128 대피 동선 화살표 프레임 → `cv2.Canny` edge-pixel 측정 → versioned JSON evidence event → AWS Lambda 호환 `lambda_handler` 순서로 고정한다.
3. Lambda handler는 OpenCV 의존성을 포함하지 않는 `openproof_lambda.py`로 분리해 AWS에서 결과 계약만 소비하도록 했다. 지금은 로컬 함수로만 실행하며 AWS 리소스 생성·CDK bootstrap·배포는 비용과 계정 권한을 수반하므로 명시 승인 전에는 하지 않는다.

### 관련 링크와 파일

- [공식 대회 개요](https://opencv26.devpost.com/)
- [OpenCV headless 5.0.0.93 PyPI 패키지](https://pypi.org/project/opencv-python-headless/5.0.0.93/)
- `competitions/opencv-ai-competition-2026/openproof_pipeline.py` — OpenCV 분석과 Lambda 호환 handoff
- `competitions/opencv-ai-competition-2026/openproof_lambda.py` — 표준 라이브러리만 사용하는 Lambda handler
- `competitions/opencv-ai-competition-2026/test_openproof_pipeline.py` — 성공·실패·계약 거부 테스트
- `competitions/opencv-ai-competition-2026/requirements.txt` — 재설치용 고정 의존성

### 실패 사례와 수정

| 시도 | 결과 | 수정 또는 결정 |
| --- | --- | --- |
| 기본 Python 3.12 격리 환경에서 `import cv2` | `ModuleNotFoundError: No module named 'cv2'` | 공식 PyPI에서 `opencv-python-headless==5.0.0.93`를 설치해 OpenCV 5.0.0으로 고정 |
| 네트워크 제한 상태에서 패키지 설치 | `WinError 10013` 연결 거부 | 사용자 승인 후 제한 해제된 설치를 1회 수행; 설치 성공 |
| 빈 합성 프레임 | edge pixel 0 | `REOBSERVE` 및 `REOBSERVE_ROUTE_MARKER`로 fail-closed 처리 |
| 필수 필드가 없는 Lambda event | 유효한 evidence로 해석될 위험 | `ValueError("Invalid OpenProof evidence event")`로 거부 |

### 실행·측정 결과

```powershell
& .\phi-worker\.venv\Scripts\python.exe -m unittest discover -s .\competitions\opencv-ai-competition-2026 -p test_*.py -v
& .\phi-worker\.venv\Scripts\python.exe .\competitions\opencv-ai-competition-2026\openproof_pipeline.py --output .\.test-tmp\opencv-a1\route-marker.json
& .\phi-worker\.venv\Scripts\python.exe .\competitions\opencv-ai-competition-2026\openproof_pipeline.py --blank --output .\.test-tmp\opencv-a1\blank.json
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\harness_check.ps1
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\verify.ps1
```

- OpenCV: `5.0.0`; dedicated tests: **3 passed** (0.006s).
- route marker: `edge_pixels=286`, SHA-256 `dfb9abed09d3876bcce57d132edf2a8ed8eb76a38f2e25e004e59f4cf023376d`, `EVIDENCE_SUFFICIENT` → `HUMAN_REVIEW`.
- blank frame: `edge_pixels=0`, SHA-256 `4fe7b59af6de3b665b67788cc2f99892ab827efae3a467342b3bb4e3bc8e5bfe`, `REOBSERVE` → `REOBSERVE_ROUTE_MARKER`.
- harness check: passed (10 required artifacts and policy links).
- standard repository verification: **161 passed, 1 skipped** (30.29s).

### 재열람 확인

- 2026-08-29: `requirements.txt`, `openproof_pipeline.py`, `test_openproof_pipeline.py`, route-marker/blank 결과 JSON을 다시 열어 version·hash·decision·Lambda 응답을 확인했다.
- 2026-08-29: OpenCV 5 환경, 자체 생성 합성 입력, AWS Lambda 호환 handler만 사용했음을 재확인했다. AWS credential, AWS 계정, 실제 고객 데이터, 외부 이미지·영상은 사용하지 않았다.

### 남은 위험·다음 행동

- **남은 위험:** Lambda에서 OpenCV를 직접 실행하려면 layer 또는 container image의 크기·호환성 검증이 필요하다. 이번 handler는 OpenCV 분석 결과만 받으므로 그 위험을 아직 검증하지 않았다.
- **막힘:** AWS 계정/권한/예산 승인 없음. 외부 리소스를 만들지 않았으므로 막힘은 안전한 보류 상태다.
- **다음 행동:** S-01~07 생성기와 B0는 아래 후속 실행에서 완료됐다. AWS 계정·권한·예산을 명시 승인받은 경우에만 CDK 최소 Lambda 배포와 CloudWatch 로그 검증을 별도 단계로 진행한다.

## 2026-08-29 후속 결정 — OpenProof 최소 검증 명세

이 섹션은 위 초기 작업 기록의 “문제 정의와 대상 사용자 `UNKNOWN`” 상태를 대체하는 후속 `DECISION`이다. 기존 기록은 당시의 판단 근거로 보존한다.

### 확정한 범위

- 제품: **OpenProof — 대피 동선의 시각 증거가 사람의 판단에 충분한지 확인하고, 부족한 관찰을 요청하는 Visual Evidence Gate**
- 사용자: 시설 상태를 기록·검토하는 담당자 한 명
- 입력: 자체 생성 합성 이미지·영상만 사용
- 판정: `EVIDENCE_SUFFICIENT`, `REOBSERVE`, `HUMAN_REVIEW`, `RISK_OBSERVED`
- 제외: 법적 안전 인증, 규정 준수 판정, 실제 사고 예방 주장, 실시간 감시, 새 모델 학습

### 검증 설계

- EC-01~09 증거 계약으로 입력 무결성, 프레임 품질, 표지 가림, 다각도 정합, 관찰 범위, 시간 일관성을 평가한다.
- S-01~07 고정 시드 합성 시나리오와 단일 프레임 기준선 B0를 비교한다.
- 첫 실험은 시나리오당 10개 변형, 총 70개 사례로 고정한다. 이 수는 일반화 성능 주장이 아니라 데모 회귀 검증 묶음이다.
- 실행 기록에는 입력·설정 해시, OpenCV 버전, 컨테이너 digest, 기준선·OpenProof 판정, 재관찰 지점, 실제 측정 시간·비용만 남긴다.

### 경쟁·자산 판정

- 대피 동선 영상 검사 제품은 이미 존재한다. 따라서 “경쟁률이 매우 낮다”는 주장은 `REJECTED`다.
- 차별점인 ‘증거 공백을 근거로 다음 관찰을 요청하고 자동 승인을 차단하는 흐름’은 구현·비교 전까지 `HYPOTHESIS`다.
- 선정 자산은 OpenCV 5.0.0(Apache-2.0), AWS CDK(Apache-2.0), 프로젝트 자체 생성 합성 장면·라벨이다. 외부 사진·영상·사전학습 모델·3D 자산은 첫 프로토타입에서 제외한다.

### 일정 완료 기록

- 2026-08-28 “OpenCV 요구사항·재사용 자산 선정” 일정은 완료 가능한 상태다.
- 노션 일정은 OpenProof 마일스톤 기준으로 보강했고, 마감 뒤 2026-10-27 버퍼는 2026-10-25로 이동했다.
- S-01~07 생성기와 B0 구현·실행은 아래 후속 실행 기록으로 완료됐다. AWS 배포·Devpost 등록·제출은 별도 명시 승인이 필요하다.

## 2026-08-29 후속 실행 — 검증 게이트·S-01~07·B0

**상태:** 완료 — 표준 저장소 검증은 이제 OpenProof 테스트까지 포함한다. AWS 배포와 실제 입력 평가는 보류다.

### 구현 결정

1. `scripts/verify.ps1`는 `phi-worker/test_*.py`와 `competitions/opencv-ai-competition-2026/test_*.py`를 함께 실행한다. 따라서 표준 초록불은 A-1 회귀 테스트도 포함한다.
2. 환경은 Python `3.12.10`, `numpy==2.5.2`, `opencv-python-headless==5.0.0.93`으로 고정했다.
3. evidence의 `decision`은 `EVIDENCE_SUFFICIENT`, `REOBSERVE`, `HUMAN_REVIEW`, `RISK_OBSERVED` 중 하나이고, `next_action`은 별도 허용 집합이다. Lambda는 누락 필드·타입 오류·미지 값·형식이 틀린 hash를 모두 `ValueError`로 거부한다.
4. S-01~07은 각 10개 고정 변형으로 총 70개를 생성한다. B0는 Canny edge count 100 이상만 보는 의도적 단순 기준선이다.

### 측정 결과

- 전용 pytest: **5 passed** (0.18s).
- OpenProof: 기대 판정 **70/70** 일치.
- B0: 증거 불충분·상충·위험 50개를 `EVIDENCE_SUFFICIENT`로 잘못 통과. 이 수치는 고정 합성 회귀 묶음에서의 비교일 뿐 실제 성능 주장이 아니다.
- 표준 검증: 38 test files, **166 passed, 1 skipped** (31.08s). `harness_check.ps1`도 통과.

### S-01~07과 다음 행동

| Scenario | 결과 | 다음 행동 |
| --- | --- | --- |
| S-01 clear marker | `EVIDENCE_SUFFICIENT` | `HUMAN_REVIEW` |
| S-02 missing marker | `REOBSERVE` | `REOBSERVE_ROUTE_MARKER` |
| S-03 occluded marker | `REOBSERVE` | `UNCOVER_ROUTE_MARKER` |
| S-04 blur | `REOBSERVE` | `CAPTURE_SHARPER_FRAME` |
| S-05 narrow coverage | `REOBSERVE` | `CAPTURE_WIDER_ROUTE` |
| S-06 conflicting directions | `HUMAN_REVIEW` | `CONFIRM_DIRECTION_WITH_HUMAN` |
| S-07 obstacle | `RISK_OBSERVED` | `REMOVE_OBSTACLE_AND_REOBSERVE` |

### 남은 위험·다음 행동

- **남은 위험:** 임계값과 사례는 고정 합성 장면에만 맞춰져 있다. 실제 시설·CCTV·안전 판정 성능 또는 규정 준수를 주장할 근거가 없다.
- **보류:** AWS 계정·권한·예산 승인 없음. Lambda 실제 배포, CloudWatch, OpenCV layer/container 검증은 수행하지 않았다.
- **다음 행동:** 고정 합성 계약에서 재현 가능한 실패가 발견되면 그 사례를 추가한다. AWS 검증은 명시 승인을 받은 뒤에만 별도 task로 진행한다.

## 2026-08-29 계약 보강 — 행동·Lambda·색 채널

**상태:** 완료 — 합성 회귀 계약의 decision/action과 Lambda handoff를 같은 테스트에서 고정했다.

- 70개 사례 모두 expected `decision`과 `next_action`을 함께 비교하고, 각 evidence event를 Lambda handler에 통과시킨다.
- Lambda는 decision마다 허용되는 next action만 수락한다. 예: `EVIDENCE_SUFFICIENT` + `REMOVE_OBSTACLE_AND_REOBSERVE`는 거부한다.
- B0 false-sufficient 수는 `> 0` 대신 **정확히 50**으로 고정했다.
- 위험 신호는 BGR의 red channel이 필요하므로 grayscale 입력을 거부한다. grayscale을 안전한 결과로 강등하지 않는다.
- 이 회귀 계약의 변형은 x/y -2~+2px, 선 두께 5~7px뿐이다. S-04 sharpness 4.54~4.88 vs `<200`, S-05 coverage 0.398~0.414 vs `<0.50`, S-07 red pixels 435 vs `>=20`이다. 이는 넓은 임계값 여유를 보여 주며, 실제 시설 이미지 일반화 성능을 주장하지 않는다.
- 검증: OpenProof pytest **5 passed**; `scripts/harness_check.ps1` 통과; A-1을 포함한 `scripts/verify.ps1` **166 passed, 1 skipped** (37.41s).

## 2026-08-29 — 아키텍처 문서 작성·AI Solution Makers 지원 자료 정리

**대상 일정:** 2026-08-30 "OpenCV 아키텍처 작성·AI Solution 지원 자료 정리". 일요일에는 계획
작업을 넣지 않는 원칙에 따라 토요일인 2026-08-29에 앞당겨 실행했다.

**상태:** OpenCV 아키텍처 문서는 완료. AI Solution Makers는 **공식 출처 미확인으로 자격
재확인·제출이 `BLOCKED`** 상태다.

### 만든 것

- `competitions/opencv-ai-competition-2026/ARCHITECTURE.md` — 제출용 아키텍처 문서.
  구성요소 A~H를 각각 `IMPLEMENTED` / `PLANNED` / `NOT STARTED`로 표시하고, OpenCV 5와
  AWS 박스를 다이어그램에 명시했다(대회 필수 요건인 "아키텍처 다이어그램"의 초안).
- `competitions/ai-solution-makers-2026/APPLICATION_PACKAGE.md` — 자격 재확인 시도 기록과
  신청서 본문 초안, 제출 직전 게이트.
- `specs/tasks/TASK-2026-OPENCV-ARCHITECTURE-AI-SOLUTION-SUPPORT.md` — 작업 명세.

### 결정 사항

1. 아키텍처 문서는 영어로 쓴다. 심사 제출물이기 때문이다. 한국어 작업 기록은 이 파일에
   계속 남긴다.
2. 모든 구성요소에 구현 상태 라벨을 붙인다. AWS는 "Lambda 호환 handler는 구현, 실제 배포는
   미실행"으로 분리해 적고, 미실행 사유(계정·권한·예산 승인 없음)를 같이 남긴다.
   대회 필수 요건인 AWS 실행 증빙이 아직 없다는 사실을 문서에서 흐리지 않는다.
3. OpenCV를 Lambda 안에 넣지 않는 구조를 유지한다. layer/container 크기·네이티브 의존성
   위험을 임계 경로에서 빼기 위해 만든 분리이며, 측정된 요구가 생기기 전에는 바꾸지 않는다.
4. AI Solution Makers는 공식 URL을 확인하기 전까지 "자격 있음"으로 기록하지 않는다.
   추정으로 채우면 공통 제출 게이트를 형식적으로만 통과시키는 것이 된다.

### 재측정 결과 (문서에 적은 수치를 다시 실행해 확인)

```powershell
& .\phi-worker\.venv\Scripts\python.exe .\competitions\opencv-ai-competition-2026\openproof_pipeline.py --suite --output .\.test-tmp\opencv-a2\suite.json
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\harness_check.ps1
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\verify.ps1
```

- 사례 70건, 기대 `decision`+`next_action` **70/70** 일치, OpenCV `5.0.0`.
- B0 오통과 **정확히 50건**.
- 임계값 여유 재측정: S-04 sharpness `4.54~4.88` vs `<200`, S-05 coverage `0.398~0.414`
  vs `<0.50`, S-07 red pixels `435` vs `>=20`.
- harness check 통과, 표준 검증 **166 passed, 1 skipped** (41.43초).

### AI Solution Makers 자격 재확인 — 결과

| 확인 항목 | 결과 |
| --- | --- |
| 저장소 안 공식 링크 | 없음 (계획서 표 1행이 유일한 언급) |
| 웹 검색 한국어·영어 각 1회 | 동일 명칭 프로그램 미발견 |
| 지원 마감일 | `UNKNOWN` (9/28~9/30은 행사 일정이지 지원 마감이 아님) |
| 자격 상세·제출물 요건 | `UNKNOWN` |

신청서 본문은 저장소에서 실제 검증된 값만으로 미리 써 두었으므로, 공식 URL만 확보되면
바로 제출 준비가 된다. 접수 확인 화면은 제출하지 않았으므로 존재하지 않는다 —
만들어 넣지 않았다.

### 막힌 항목·남은 위험·다음 행동

- **막힘:** AI Solution Makers 공식 공고 URL. 사람이 링크를 주면 자격 재확인을 마치고
  2026-08-31 지원 일정을 진행한다. 프로그램 명칭 자체가 부정확할 가능성도 열어 둔다.
- **막힘(기존):** AWS 계정·권한·예산 승인. 대회 필수 요건이므로 이 승인이 늦어질수록
  제출 리스크가 커진다. 10/26 마감 기준으로 역산해 별도 승인 요청이 필요하다.
- **남은 위험:** 아키텍처 문서의 성능 관련 서술은 전부 고정 합성 회귀 계약에 한정된다.
  실제 시설 이미지 성능은 여전히 근거가 없다.
- **다음 행동(일정):** 2026-08-31 "AI Solution Makers 지원·SustainableFinance 참가 신청" —
  AI Solution Makers는 위 막힘이 풀려야 진행 가능. SustainableFinance는 별도 확인 필요.
