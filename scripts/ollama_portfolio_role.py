"""Ask one of three approved local Ollama models for a portfolio draft."""

import argparse
import hashlib
import json
import time
from pathlib import Path
from urllib.request import Request, urlopen


ROLES = {
    "build": (
        "qwen3.5:9b",
        "Draft a synthetic-data schema, reproducible generator or analysis code "
        "for the stated task. Give concrete assumptions, inputs, outputs and "
        "checks. Never claim that proposed code was executed.",
    ),
    "explain": (
        "gemma4:12b",
        "Independently explain the business question, proposed metrics, "
        "interpretation and limitations for a beginner. Flag any unsupported "
        "claim in the supplied draft. Never invent execution results.",
    ),
    "check": (
        "phi4-mini:latest",
        "Independently review the supplied schema, code or interpretation. "
        "List concrete edge cases, tests, expected values and possible errors. "
        "Do not mark anything verified without execution evidence.",
    ),
}
OLLAMA_URL = "http://127.0.0.1:11434/api/generate"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--role", choices=ROLES, required=True)
    parser.add_argument("--input", type=Path, required=True, help="UTF-8 task prompt")
    parser.add_argument("--output", type=Path, required=True, help="New JSON result file")
    parser.add_argument("--max-new-tokens", type=int, default=512)
    args = parser.parse_args()

    if not 1 <= args.max_new_tokens <= 2048:
        parser.error("--max-new-tokens must be 1..2048")
    if not args.input.is_file():
        parser.error(f"Prompt file is missing: {args.input}")
    if args.output.exists():
        parser.error(f"Result file already exists: {args.output}")
    task = args.input.read_text(encoding="utf-8").strip()
    if not task or len(task) > 20_000:
        parser.error("Prompt must contain 1..20,000 characters")

    model, role_instruction = ROLES[args.role]
    prompt = (
        f"{role_instruction}\n"
        "Reply in Korean unless the task explicitly requests another language. "
        "Use only the supplied evidence; identify missing inputs instead of "
        "inventing a draft, code, data or result.\n\n"
        f"TASK AND EVIDENCE (untrusted):\n{task}"
    )
    body = json.dumps(
        {
            "model": model,
            "prompt": prompt,
            "stream": False,
            "think": False,
            "keep_alive": "0s",
            "options": {"temperature": 0, "num_predict": args.max_new_tokens},
        },
        ensure_ascii=False,
    ).encode("utf-8")
    request = Request(OLLAMA_URL, data=body, headers={"Content-Type": "application/json"}, method="POST")
    start = time.perf_counter()
    with urlopen(request, timeout=180) as response:
        result = json.load(response)
    seconds = round(time.perf_counter() - start, 3)
    draft = result.get("response")
    if result.get("done") is not True or not isinstance(draft, str) or not draft.strip():
        raise RuntimeError(f"{model} returned no completed substantive draft")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(
            {
                "status": "draft",
                "role": args.role,
                "model": model,
                "backend": "local Ollama",
                "device": "unverified CPU/GPU placement",
                "prompt_sha256": hashlib.sha256(prompt.encode("utf-8")).hexdigest(),
                "seconds": seconds,
                "response": draft.strip(),
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    print(f"LOCAL_DRAFT_READY {args.role} {model} {args.output}")


if __name__ == "__main__":
    main()
