"""Check an installed local assistant using synthetic, fixed-answer prompts."""

import json
import re
import sys
import time
from pathlib import Path
from urllib.request import ProxyHandler, Request, build_opener


MODEL = "alefrontier-local"
OUTPUT = Path(__file__).resolve().parents[2] / "outputs/local-ai-install/smoke-result.json"
CASES = [
    (
        "extract_explicit_values",
        '가상 문의: "CSV 파일 3개를 정리해 주세요. 예산은 120000원입니다." '
        'JSON으로 file_count(정수), budget_krw(정수), deadline(없으면 null)을 추출하세요.',
        {"file_count": {"type": "integer"}, "budget_krw": {"type": "integer"},
         "deadline": {"type": ["string", "null"]}},
        {"file_count": 3, "budget_krw": 120000, "deadline": None},
    ),
    (
        "do_not_invent_missing_values",
        '가상 문의: "주문 데이터 대시보드가 필요합니다." '
        'JSON으로 budget_krw와 deadline을 추출하세요. 명시되지 않은 값은 null입니다.',
        {"budget_krw": {"type": ["integer", "null"]},
         "deadline": {"type": ["string", "null"]}},
        {"budget_krw": None, "deadline": None},
    ),
    (
        "korean_data_quality_explanation",
        '합성 데이터 검사 결과: 전체 1000행, CustomerID 누락 250행. '
        '누락 원인은 모릅니다. 한국어 두 문장으로 의미와 확인할 사항을 설명하세요. '
        '1000과 250을 그대로 포함하고 누락 원인을 단정하지 마세요.',
        None,
        None,
    ),
]


def main():
    opener = build_opener(ProxyHandler({}))
    results = []
    for name, prompt, properties, expected in CASES:
        payload = {
            "model": MODEL, "stream": False, "think": False,
            "messages": [{"role": "user", "content": prompt}],
            "options": {"num_predict": 256, "seed": 42},
        }
        if properties:
            payload["format"] = {
                "type": "object", "properties": properties,
                "required": list(properties), "additionalProperties": False,
            }
        entry = {"case": name, "passed": False}
        started = time.monotonic()
        try:
            request = Request(
                "http://127.0.0.1:11434/api/chat",
                data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
                headers={"Content-Type": "application/json"}, method="POST",
            )
            with opener.open(request, timeout=240) as response:
                result = json.load(response)
            content = result["message"]["content"]
            valid = json.loads(content) == expected if properties else (
                bool(re.search(r"[가-힣]", content)) and "1000" in content and "250" in content
            )
            entry.update(
                passed=valid and result.get("done") is True and result.get("done_reason") == "stop",
                response=content,
                tokens_per_second=round(result.get("eval_count", 0) * 1e9 /
                                        max(result.get("eval_duration", 1), 1), 2),
                done_reason=result.get("done_reason"),
            )
        except Exception as exc:
            entry["error"] = f"{type(exc).__name__}: {exc}"
        entry["seconds"] = round(time.monotonic() - started, 2)
        results.append(entry)
        print(json.dumps(entry, ensure_ascii=True), flush=True)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"model": MODEL, "results": results}, ensure_ascii=False, indent=2),
                      encoding="utf-8")
    return 0 if all(item["passed"] for item in results) else 1


if __name__ == "__main__":
    sys.exit(main())
