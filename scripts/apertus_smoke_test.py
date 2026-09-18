"""Hack Apertus 2026 (Project N2) — Apertus 모델 최소 호출 테스트.

Hugging Face Inference Providers의 Public AI 경로(무료, swiss-ai가 참여하는
공공 AI 인프라)를 통해 swiss-ai/Apertus-8B-Instruct-2509를 호출한다. 카드/결제
등록이 전혀 필요 없는 무료 티어만 사용한다 — AleFrontier의 "개발·배포 비용 0원"
원칙(competitions/hack-apertus-2026/DECISION_RECORD.md)을 따른다.

사전 준비 (사람이 직접 해야 함 — 계정·로그인 필요):
    1. https://huggingface.co/join 에서 무료 계정 생성
    2. https://huggingface.co/settings/tokens 에서 Read 권한 토큰 발급
    3. 환경변수로 설정: setx HF_TOKEN "hf_..." (또는 현재 세션만이면 $env:HF_TOKEN)

실행:
    python scripts/apertus_smoke_test.py
"""

import os
import sys

from huggingface_hub import InferenceClient

MODEL_ID = "swiss-ai/Apertus-8B-Instruct-2509"
PROVIDER = "publicai"


def main() -> int:
    token = os.environ.get("HF_TOKEN")
    if not token:
        print(
            "HF_TOKEN 환경변수가 설정되어 있지 않습니다.\n"
            "https://huggingface.co/settings/tokens 에서 Read 토큰을 발급받고\n"
            "환경변수 HF_TOKEN으로 설정한 뒤 다시 실행하세요.",
            file=sys.stderr,
        )
        return 1

    client = InferenceClient(provider=PROVIDER, api_key=token)

    # products/01-data-cleaning-toolkit/synthetic_sample_orders.csv의 실제
    # 의심 셀 패턴(음수 Quantity)을 예시로 사용 — 합성 데이터만 사용.
    prompt = (
        "You are helping a non-technical spreadsheet user understand a data "
        "quality issue. A rule-based script flagged this cell as suspicious:\n\n"
        "Column: Quantity\nValue: -2\nRow context: OrderID=ORD-1007, "
        "Status=Completed\n\n"
        "In 2-3 plain sentences, explain (1) why this value is suspicious and "
        "(2) what correction you would suggest. Do not decide anything "
        "automatically — only explain and suggest."
    )

    completion = client.chat.completions.create(
        model=MODEL_ID,
        messages=[{"role": "user", "content": prompt}],
    )

    message = completion.choices[0].message.content
    print("=== Apertus 응답 ===")
    print(message)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
