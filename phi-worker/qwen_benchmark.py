"""Run a content-free local Ollama baseline benchmark on the Qwen PC."""

import argparse
import json
import os
import statistics
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


OLLAMA_URL = os.getenv("OLLAMA_URL", "http://127.0.0.1:11434/api/generate")
QWEN_MODEL = os.getenv("QWEN_MODEL", "qwen3:8b")
PROMPT = "Return JSON only: {\"summary\":\"benchmark complete\",\"next_route\":\"HUMAN_REVIEW\"}."


def run_once():
    payload = {
        "model": QWEN_MODEL,
        "prompt": PROMPT,
        "stream": False,
        "format": {"type": "object"},
        "options": {"temperature": 0},
    }
    request = Request(OLLAMA_URL, data=json.dumps(payload).encode("utf-8"), headers={"Content-Type": "application/json"}, method="POST")
    started = time.perf_counter()
    with urlopen(request, timeout=180) as response:
        result = json.loads(response.read().decode("utf-8"))
    wall_seconds = time.perf_counter() - started
    eval_duration = result.get("eval_duration", 0)
    return {
        "wall_seconds": round(wall_seconds, 3),
        "load_seconds": round(result.get("load_duration", 0) / 1_000_000_000, 3),
        "prompt_tokens": result.get("prompt_eval_count"),
        "generated_tokens": result.get("eval_count"),
        "generation_tokens_per_second": round(result["eval_count"] / (eval_duration / 1_000_000_000), 2) if eval_duration and result.get("eval_count") else None,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--runs", type=int, default=3)
    parser.add_argument("--warmup", action="store_true")
    args = parser.parse_args()
    if args.runs < 1:
        parser.error("--runs must be positive")
    try:
        if args.warmup:
            run_once()
        results = [run_once() for _ in range(args.runs)]
    except (HTTPError, URLError, OSError, ValueError, json.JSONDecodeError) as exc:
        print(json.dumps({"model": QWEN_MODEL, "error": type(exc).__name__}))
        raise SystemExit(1)
    speeds = [result["generation_tokens_per_second"] for result in results if result["generation_tokens_per_second"]]
    walls = [result["wall_seconds"] for result in results]
    print(json.dumps({
        "model": QWEN_MODEL,
        "runs": results,
        "median_wall_seconds": round(statistics.median(walls), 3),
        "median_generation_tokens_per_second": round(statistics.median(speeds), 2) if speeds else None,
    }, indent=2))


if __name__ == "__main__":
    main()
