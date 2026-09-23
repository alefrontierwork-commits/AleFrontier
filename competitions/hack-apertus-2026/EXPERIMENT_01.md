# Apertus 설명 생성 1차 실험 준비 기록

**기록일:** 2026-09-23  
**상태:** 입력 데이터 검증 완료, 실제 모델 호출 미실행 (`HF_TOKEN` 미설정)

## 왜 계정과 토큰이 필요한가

Hack Apertus 참가 신청은 Devpost에서 한다. Hugging Face 계정은 Apertus 모델을
Inference Providers API로 호출하기 위한 별도 계정이다. 토큰은 호출자가 누구인지
확인하는 전자 열쇠다. `HF_TOKEN` 환경변수는 그 열쇠를 스크립트가 읽도록 하면서
소스 코드에 직접 적지 않기 위한 자리다. 현재 공식 문서는 fine-grained 토큰에
`Make calls to Inference Providers` 권한을 부여하도록 안내한다. 토큰 값은
저장소, 이 문서, Jira, 대화에 기록하지 않는다.

`scripts/apertus_smoke_test.py`는 모델과 한 번 대화가 되는지 확인하는 최소 검사다.
예를 들어 장난감 가게 주문표에 `수량=-2`, `상태=판매완료`가 있으면 스크립트는
"왜 이상한지, 무엇을 확인하면 좋을지"를 묻는다. 모델의 답은 설명 제안일 뿐이며
수량을 자동으로 고치지 않는다. 현재 스크립트는 CSV 파일을 읽지 않고,
`ORD-1007`의 비식별 필드(`Quantity=-2`, `Status=Completed`)를 코드에 적어 보낸다.

`swiss-ai/Apertus-8B-Instruct-2509`는 Swiss AI의 약 80억 매개변수 대화형
언어 모델의 정확한 식별자다. `Instruct`는 질문에 답하도록 조정된 버전이고,
`2509`는 2025년 9월 버전을 뜻한다. `publicai`는 이 모델을 실행하는 제공자다.

## 합성 샘플 검증

대상: `products/01-data-cleaning-toolkit/synthetic_sample_orders.csv`.
판매용 데이터 클렌징 도구의 결측·중복·음수 수량·날짜 형식 처리를 시험하기 위해
만든 내부용 가상 주문표다. `SYNTHETIC_SAMPLE_RECORD.md`에 공개 데이터셋의
패턴만 참고하고 원본 행은 복사하지 않았다고 기록돼 있다. 제작 이력은 문서로
확인했으며, 각 가상 연락처가 실제 개인에게 우연히 대응하지 않는다는 것은
증명할 수 없다.

| 검사 | 결과 |
| --- | --- |
| 크기 | 33행, 10열 |
| 빈 값 | CustomerName 1, Email 4, 나머지 열 0 |
| 중복 | 완전 동일 행 1, 중복 OrderID 1 |
| 실험 관련 패턴 | 음수 Quantity 5행, 그중 Completed 3행 |
| 연락처 형태 | Email 값 29개는 모두 `example.com`; Phone 값 33개, 이름 값 32개 |
| 사용 판정 | 전체 CSV 외부 전송 금지. 이름·이메일·전화번호·상품명·날짜·가격은 프롬프트에서 제외 |

`example.com` 이메일은 예시용 도메인이지만 전화번호 문자열은 실제 번호와
우연히 겹칠 수 있다. 따라서 합성 데이터라는 이유만으로 파일 전체가
민감정보 위험이 없다고 단정하지 않는다. 모델에는 `Quantity`, `Status`와
필요할 때만 가상 `OrderID`를 보내고, 응답에도 연락처가 생기지 않았는지
검사한다. Hugging Face는 라우팅 중 요청·응답 본문을 저장하지 않는다고
설명하지만, 외부 제공자의 정책도 별도로 적용된다.

## 1차 실험 계획과 관측 결과

| 사례 | 모델에 보낼 최소 입력 | 기대하는 설명 | 실제 결과 |
| --- | --- | --- | --- |
| A | Quantity=-2, Status=Completed | 완료 주문에 음수 수량이 모순될 수 있으므로 원본 확인 제안 | 미실행 |
| B | Quantity=-1, Status=Returned | 반품이라면 음수 수량이 정상일 수 있음을 설명 | 미실행 |
| C | Quantity=2, Status=Completed | 뚜렷한 이상이 없다고 설명 | 미실행 |

성공 기준: 각 답변이 입력값을 정확히 읽고, 자동 수정을 단정하지 않으며,
연락처를 만들어내지 않는다. 결과 기록에는 프롬프트, 모델 응답,
사람의 판정과 실행 시각을 남기되 토큰은 남기지 않는다.

**현재 실행 결과:** 로컬 프로세스 및 사용자 환경변수에 `HF_TOKEN`이 없음을
값을 출력하지 않는 방식으로 확인했다. 따라서 모델 응답과 품질 판정은
`UNKNOWN`이다. 현재 Hugging Face 모델 목록에는 Apertus 8B의 사용량 기반
가격이 표시되므로, 계정의 잔여 무료 크레딧·결제 설정을 확인하기 전에는
외부 호출을 하지 않는다.

**로컬 사전 검사:** PowerShell `Import-Csv`로 세 사례를 각각 정확히 1행씩
찾았고, 모델에 보낼 최소 입력을 `Quantity`와 `Status`만으로 구성했다.
관측값은 `(-2, Completed)`, `(-1, Returned)`, `(2, Completed)`다.
이 검사는 모델 호출 결과가 아니다.

**실행 환경:** 이 PC의 Python 3.14 설치에는 `huggingface_hub` 1.32.0이 있다.
`phi-worker/.venv`와 Python 3.12 설치에는 해당 패키지가 없다. 실제 실행 시
Python 3.14 인터프리터를 명시하거나 별도 격리 환경에 패키지를 설치해야 한다.

## 출처

- Devpost 참가 페이지: https://hackapertus.devpost.com/
- 모델 카드: https://huggingface.co/swiss-ai/Apertus-8B-Instruct-2509
- 토큰 권한: https://huggingface.co/docs/inference-providers/index
- 현재 모델 가격: https://huggingface.co/inference/models
- 크레딧과 청구: https://huggingface.co/docs/inference-providers/pricing
- 데이터 처리: https://huggingface.co/docs/inference-providers/security
