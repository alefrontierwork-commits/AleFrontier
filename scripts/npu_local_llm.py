"""Run one bounded local prompt on an explicitly selected Intel NPU model."""

import argparse
import hashlib
import json
import time
from pathlib import Path

import openvino as ov
import openvino_genai as genai


ROOT = Path(__file__).resolve().parents[1]
MODELS = {
    "qwen": ROOT / ".test-tmp/npu-models/Qwen3-8B-int4-cw-ov",
    "phi": ROOT / ".test-tmp/npu-models/Phi-3.5-mini-instruct-int4-gq-ov",
}
MAX_PROMPT_TOKENS = 1024
MAX_RESPONSE_TOKENS = 256


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", choices=MODELS, default="qwen")
    parser.add_argument("--input", type=Path, required=True, help="UTF-8 prompt file")
    parser.add_argument("--output", type=Path, required=True, help="New JSON result file")
    parser.add_argument("--max-new-tokens", type=int, default=256)
    args = parser.parse_args()

    if not 1 <= args.max_new_tokens <= MAX_RESPONSE_TOKENS:
        parser.error(f"--max-new-tokens must be 1..{MAX_RESPONSE_TOKENS}")
    if not args.input.is_file():
        parser.error(f"Prompt file is missing: {args.input}")
    if args.output.exists():
        parser.error(f"Result file already exists: {args.output}")

    prompt = args.input.read_text(encoding="utf-8").strip()
    if not prompt:
        parser.error("Prompt file is empty")
    if args.model == "qwen":
        prompt += "\n/no_think"

    model_path = MODELS[args.model]
    if not model_path.is_dir():
        parser.error(f"Local OpenVINO model is missing: {model_path}")
    if "NPU" not in ov.Core().available_devices:
        parser.error("OpenVINO does not detect an NPU; no CPU/GPU fallback is allowed")

    tokenizer = genai.Tokenizer(str(model_path))
    prompt_tokens = tokenizer.encode(prompt).input_ids.shape[1]
    if prompt_tokens > MAX_PROMPT_TOKENS:
        parser.error(
            f"Prompt has {prompt_tokens} tokens; split it into tasks of at most "
            f"{MAX_PROMPT_TOKENS} tokens"
        )

    start = time.perf_counter()
    pipeline = genai.LLMPipeline(
        str(model_path), "NPU",
        MAX_PROMPT_LEN=MAX_PROMPT_TOKENS,
        MIN_RESPONSE_LEN=MAX_RESPONSE_TOKENS,
    )
    compile_seconds = round(time.perf_counter() - start, 3)
    start = time.perf_counter()
    response = str(
        pipeline.generate(prompt, max_new_tokens=args.max_new_tokens, do_sample=False)
    ).strip()
    generation_seconds = round(time.perf_counter() - start, 3)
    if not response or response.replace("<think>", "").replace("</think>", "").strip() == "":
        raise RuntimeError("NPU model returned no substantive text")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(
            {
                "status": "passed",
                "model": args.model,
                "device_requested": "NPU",
                "openvino_version": ov.__version__,
                "prompt_sha256": hashlib.sha256(prompt.encode("utf-8")).hexdigest(),
                "prompt_tokens": prompt_tokens,
                "max_new_tokens": args.max_new_tokens,
                "compile_seconds": compile_seconds,
                "generation_seconds": generation_seconds,
                "response": response,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    print(f"NPU_GENERATION_PASS {args.model} {args.output}")


if __name__ == "__main__":
    main()
