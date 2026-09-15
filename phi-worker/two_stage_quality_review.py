"""Fail-closed quality packets for Claude-first, Codex-second product reviews."""
from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

from orchestration import Coordinator
from review_pipeline import sanitize


def _read_json(path: Path) -> dict:
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(data, dict):
        raise ValueError(f"JSON object required: {path}")
    return data


def _safe_evidence_content(path: Path):
    """Keep JSON structured, but retain text evidence used by generic contracts."""
    try:
        return sanitize(_read_json(path))
    except (UnicodeDecodeError, json.JSONDecodeError, ValueError):
        return {"text": sanitize(path.read_text(encoding="utf-8", errors="replace"))}


def _digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _steps(root: Path | str, key: str) -> list[dict]:
    rows = [row for row in Coordinator(root).snapshot() if row["run"] == key]
    if not rows:
        raise KeyError(key)
    required = [row for row in rows if row["kind"] in ("build", "verify")]
    if len(required) != 2 or any(row["state"] != "DONE" for row in required):
        raise RuntimeError("build and verify must both be DONE before quality review")
    if any(not row["evidence"] or not row["digest"] for row in required):
        raise RuntimeError("build and verify evidence is incomplete")
    for row in required:
        if _digest(Path(row["evidence"])) != row["digest"]:
            raise RuntimeError("recorded evidence has changed")
    return required


def _base_packet(root: Path | str, key: str) -> dict:
    steps = _steps(root, key)
    inputs = {row["id"]: row["digest"] for row in steps}
    return {
        "schema_version": 1,
        "run": key,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "inputs": inputs,
        "input_definitions": {row["id"]: {"evidence_path": row["evidence"],
                               "meaning": f"SHA-256 of the completed {row['kind']}.json evidence record"}
                              for row in steps},
        "evidence": [{"kind": row["kind"], "path": row["evidence"],
                      "sha256": row["digest"], "content": _safe_evidence_content(Path(row["evidence"])) }
                     for row in steps],
        "response_schema": {
            "reviewer": "Claude or Codex", "verdict": "PASS|FIX|FAIL",
            "criteria": ["specific checked criterion"], "unresolved": ["item or []"],
            "inputs": inputs,
        },
    }


def export_claude_first(root: Path | str, key: str, output_dir: Path | str) -> Path:
    """Create a local packet. Sending it to Claude remains a human action."""
    packet = _base_packet(root, key)
    packet.update({
        "stage": "CLAUDE_FIRST",
        "instruction": "Review evidence for omissions, scope, safety and contradictions. Do not claim local commands were run. Return JSON only using response_schema.",
    })
    target = Path(output_dir) / f"{key}-claude-first-packet.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(packet, ensure_ascii=False, indent=2), encoding="utf-8")
    target.with_suffix(target.suffix + ".sha256").write_text(
        hashlib.sha256(target.read_bytes()).hexdigest() + "\n", encoding="ascii")
    return target


def _validate_review(review: dict, reviewer: str, inputs: dict[str, str], *, require_reproduction: bool) -> None:
    if review.get("reviewer") != reviewer or review.get("verdict") != "PASS":
        raise ValueError(f"{reviewer} review requires reviewer={reviewer} and verdict=PASS")
    if not isinstance(review.get("criteria"), list) or not review["criteria"]:
        raise ValueError("review criteria must be a nonempty list")
    if any(not isinstance(item, str) or not item.strip() for item in review["criteria"]):
        raise ValueError("review criteria must contain text")
    if review.get("unresolved") != [] or review.get("inputs") != inputs:
        raise ValueError("review must have no unresolved findings and exact evidence hashes")
    if require_reproduction:
        commands = review.get("reproduced_commands")
        if not isinstance(commands, list) or not commands:
            raise ValueError("Codex second review requires recorded reproduced_commands")
        if any(not isinstance(item, dict) or item.get("exit_code") != 0 or item.get("skipped") != 0
               or not item.get("command") for item in commands):
            raise ValueError("each reproduced command must pass with no skips")


def apply_claude_first(root: Path | str, key: str, review_file: Path | str, output_dir: Path | str) -> Path:
    inputs = _base_packet(root, key)["inputs"]
    review = _read_json(Path(review_file))
    _validate_review(review, "Claude", inputs, require_reproduction=False)
    record = {"stage": "CLAUDE_FIRST", "review": sanitize(review), "review_file_sha256": _digest(Path(review_file))}
    target = Path(output_dir) / f"{key}-claude-first-review.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
    return target


def export_codex_second(root: Path | str, key: str, output_dir: Path | str) -> Path:
    base = _base_packet(root, key)
    first = Path(output_dir) / f"{key}-claude-first-review.json"
    if not first.is_file():
        raise RuntimeError("a recorded Claude first review is required before the Codex packet")
    claude = _read_json(first).get("review")
    _validate_review(claude if isinstance(claude, dict) else {}, "Claude", base["inputs"], require_reproduction=False)
    base.update({
        "stage": "CODEX_SECOND", "claude_first_review": sanitize(claude),
        "instruction": "Independently reproduce the listed local checks, then review Claude's findings and evidence. Return JSON only. Include reproduced_commands with command, exit_code and skipped for every command run.",
    })
    target = Path(output_dir) / f"{key}-codex-second-packet.json"
    target.write_text(json.dumps(base, ensure_ascii=False, indent=2), encoding="utf-8")
    return target


def apply_codex_second(root: Path | str, key: str, review_file: Path | str, output_dir: Path | str) -> Path:
    base = _base_packet(root, key)
    first = Path(output_dir) / f"{key}-claude-first-review.json"
    if not first.is_file():
        raise RuntimeError("a recorded Claude first review is required before Codex review")
    review = _read_json(Path(review_file))
    _validate_review(review, "Codex", base["inputs"], require_reproduction=True)
    record = {
        "stage": "CODEX_SECOND", "review": sanitize(review),
        "claude_first_review_sha256": _digest(first), "review_file_sha256": _digest(Path(review_file)),
    }
    target = Path(output_dir) / f"{key}-codex-second-review.json"
    target.write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
    return target


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("export-claude", "apply-claude", "export-codex", "apply-codex"))
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--key", required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--review", type=Path)
    args = parser.parse_args()
    if args.action == "export-claude": result = export_claude_first(args.root, args.key, args.output)
    elif args.action == "apply-claude": result = apply_claude_first(args.root, args.key, args.review, args.output)
    elif args.action == "export-codex": result = export_codex_second(args.root, args.key, args.output)
    else: result = apply_codex_second(args.root, args.key, args.review, args.output)
    print(result)


if __name__ == "__main__":
    main()
