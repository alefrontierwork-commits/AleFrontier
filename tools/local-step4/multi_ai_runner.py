"""Local STEP4 client. No model call occurs without explicit command-line consent.

Local: python multi_ai_runner.py --input artifacts.json --sanitized
Cloud: python multi_ai_runner.py --input request.json --sanitized --cloud
Optional: --save-candidate (unverified only), --output-dir results
Cloud keys: GEMINI_API_KEY, OPENAI_API_KEY, ANTHROPIC_API_KEY.
Cloud models: GEMINI_MODEL, OPENAI_MODEL, ANTHROPIC_MODEL.
"""
import argparse
import json
import os
from pathlib import Path
import sys
import urllib.error
import urllib.request

BASE = "http://127.0.0.1:8766"
DEFAULT_MODELS = {"GEMINI": "gemini-3.8-flash", "OPENAI": "gpt-5.6-terra", "ANTHROPIC": "claude-sonnet-5-5"}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise ValueError("Redirects are not allowed")


class Client:
    def __init__(self):
        self.opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())
        self.token = self.request("session")["token"]

    def request(self, route, body=None, key=None, raw=False):
        headers = {"Content-Type": "application/json"}
        if hasattr(self, "token"):
            headers["X-Local-Token"] = self.token
        if key:
            headers["X-Provider-Key"] = key
        data = None if body is None else json.dumps(body, ensure_ascii=False).encode("utf-8")
        req = urllib.request.Request(BASE + "/api/" + route, data=data, headers=headers)
        try:
            with self.opener.open(req, timeout=200) as response:
                text = response.read().decode("utf-8")
                return text if raw else json.loads(text)
        except urllib.error.HTTPError as exc:
            # The bridge returns sanitized errors; never print provider keys or requests.
            raise RuntimeError("Local service rejected request (HTTP %s)" % exc.code) from None


def run(args):
    if not args.sanitized:
        raise ValueError("--sanitized is required after removing private data and secrets")
    packet = json.loads(Path(args.input).read_text(encoding="utf-8-sig"))
    if not isinstance(packet, dict):
        raise ValueError("Input must be a JSON object")
    packet = {k: packet.get(k, "") for k in ("requirements", "design", "code", "manual")}
    packet["sanitized"] = True
    client = Client()
    if args.cloud:
        providers = [("GEMINI", "GEMINI", "design"), ("OPENAI", "OPENAI", "code"), ("ANTHROPIC", "ANTHROPIC", "manual")]
        config = [(os.environ.get(key + "_API_KEY"), os.environ.get(model + "_MODEL", DEFAULT_MODELS[model]), output) for key, model, output in providers]
        if any(not key or not model for key, model, _ in config):
            raise ValueError("All three provider keys and non-empty models are required")
        for step, (key, model, output) in enumerate(config, 1):
            print("Cloud generation step %d/3 (explicitly selected)" % step)
            result = client.request("cloud", {**packet, "step": step, "model": model, "cloudApproved": True}, key=key)
            if not isinstance(result.get("text"), str) or not result["text"].strip():
                raise ValueError("Empty cloud response")
            packet[output] = result["text"]
    result = client.request("audit", packet)
    if result.get("status") != "MODEL_REVIEW_ONLY" or not result.get("id") or not result.get("review"):
        raise ValueError("Incomplete local review")
    output = Path(args.output_dir)
    output.mkdir(parents=True, exist_ok=True)
    (output / "4_local_review.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    for field, filename in [("design", "1_spec.md"), ("code", "2_code.txt"), ("manual", "3_manual.md")]:
        (output / filename).write_text(packet[field], encoding="utf-8")
    # Generated code is stored as text; it is never executed or packaged automatically.
    if args.save_candidate:
        saved = client.request("candidate", {**packet, "id": result["id"], "confirmCandidate": True})
        print("Unverified candidate: " + ("duplicate" if saved.get("duplicate") else "saved"))
        data = client.request("export", {}, raw=True)
        (output / "4_local_llm_training_dataset.jsonl").write_text(data, encoding="utf-8")
    (output / "Modelfile").write_text(client.request("modelfile", {}, raw=True), encoding="utf-8")
    print("MODEL_REVIEW_ONLY: no code execution, training or security certification performed")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True)
    parser.add_argument("--sanitized", action="store_true")
    parser.add_argument("--cloud", action="store_true", help="Explicitly permit sending artifacts to Gemini, OpenAI and Anthropic")
    parser.add_argument("--save-candidate", action="store_true", help="Explicitly store UNVERIFIED_CANDIDATE, not approved training data")
    parser.add_argument("--output-dir", default="step4-results")
    try:
        run(parser.parse_args())
    except (ValueError, KeyError, OSError, RuntimeError) as exc:
        print("FAILED: " + str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
