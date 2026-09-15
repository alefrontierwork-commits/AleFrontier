"""Bounded, local product verification pilot. Never approves independent quality."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path

from orchestration import Coordinator

REPO = Path(__file__).resolve().parent.parent
AUTHORITY = "specs/tasks/TASK-2026-TEAM-AUTOMATION-PILOT.md"
SOURCE = "products/01-data-cleaning-toolkit/verify_product.py"
PRODUCT = Path(SOURCE).parent
AUDIT = False


def audit(event, summary, path=None, evidence=None):
    if not AUDIT:
        return
    argv = ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File",
            str(REPO / "scripts/log_obsidian_event.ps1"), "-Event", event,
            "-Task", "Team automation pilot", "-Summary", summary]
    if path:
        argv += ["-Artifact", str(path)]
    if evidence:
        argv += ["-Evidence", evidence]
    subprocess.run(argv, cwd=REPO, check=True, capture_output=True, timeout=30)


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False, indent=2)
    path.write_text(text, encoding="utf-8")
    audit("MODIFIED", "Saved local pilot artifact", path)
    return path


def commands():
    node = shutil.which("node")
    if not node:
        raise RuntimeError("Node.js is required for the shipped Apps Script verification")
    return {
        "build": [
            [sys.executable, str(PRODUCT / "build_workbook.py")],
            [sys.executable, str(PRODUCT / "build_delivery_package.py")],
            [sys.executable, str(REPO / SOURCE)],
            [sys.executable, str(PRODUCT / "test_formula_parity.py")],
            [node, str(PRODUCT / "test_cleaning_script.mjs")],
        ],
        "verify": [
            ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File",
             str(REPO / "scripts/harness_check.ps1")],
            ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File",
             str(REPO / "scripts/verify.ps1")],
        ],
    }


def evidence_provenance():
    """Portable context for a reviewer; failures stay visible as UNKNOWN."""
    revision = "UNKNOWN"
    working_tree_dirty = "UNKNOWN"
    working_tree_diff_sha256 = "UNKNOWN"
    working_tree_changes = "UNKNOWN"
    try:
        result = subprocess.run(["git", "rev-parse", "HEAD"], cwd=REPO, capture_output=True,
                                text=True, timeout=10, check=False)
        if result.returncode == 0 and re.fullmatch(r"[0-9a-f]{40}", result.stdout.strip()):
            revision = result.stdout.strip()
        diff = subprocess.run(["git", "diff", "--binary", "--no-ext-diff"], cwd=REPO,
                              capture_output=True, timeout=10, check=False)
        if diff.returncode == 0:
            working_tree_dirty = bool(diff.stdout)
            working_tree_diff_sha256 = hashlib.sha256(diff.stdout).hexdigest()
        status = subprocess.run(["git", "diff", "--name-status", "--no-ext-diff"], cwd=REPO,
                                capture_output=True, text=True, timeout=10, check=False)
        if status.returncode == 0:
            working_tree_changes = [line for line in status.stdout.splitlines() if line]
    except (OSError, subprocess.SubprocessError):
        pass
    return {"captured_at": datetime.now(timezone.utc).isoformat(), "source_revision": revision, "platform": platform.platform(),
            "python": sys.version, "executable": sys.executable,
            "working_tree_dirty": working_tree_dirty,
            "working_tree_diff_sha256": working_tree_diff_sha256,
            "working_tree_changes": working_tree_changes}


def product_artifacts():
    """Hash every distributable file used by the bounded product-01 check."""
    root = REPO / PRODUCT
    if not root.is_dir():
        raise RuntimeError("product artifact directory is missing")
    return [{"path": str(path.relative_to(REPO)).replace("\\", "/"),
             "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
            for path in sorted(root.rglob("*"))
            if path.is_file() and ".git" not in path.parts
            and "__pycache__" not in path.parts and path.suffix != ".pyc"]


def verify_product_artifacts(artifacts):
    """Recompute every shipped-file digest before the build evidence is saved."""
    for artifact in artifacts:
        path = REPO / artifact["path"]
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != artifact["sha256"]:
            raise RuntimeError("product artifact digest changed during verification")
    return {"verified_at": datetime.now(timezone.utc).isoformat(), "files_checked": len(artifacts),
            "verdict": "PASS"}


def assertion(kind, index):
    assertions = {
        "build": [
            "Regenerates the workbook from the current workbook source.",
            "Rebuilds the buyer ZIP from the regenerated workbook and current buyer files.",
            "Checks the product contract, including byte-for-byte ZIP/source parity.",
            "Executes workbook-formula versus shipped Apps Script date-parity cases.",
            "Executes the shipped Apps Script behavior suite against cleaning_script.gs.",
        ],
        "verify": [
            "Checks required Harness artifacts and policy links.",
            "Runs the repository regression suites; a pass requires exit code zero and no skipped tests.",
        ],
    }
    return assertions[kind][index]


def execute(argv, log, coordinator, work, seconds):
    """Keep the lease alive and stop the process tree on timeout or kill switch."""
    started = datetime.now(timezone.utc).isoformat()
    reason = None
    with log.open("wb") as stream:
        process = subprocess.Popen(argv, cwd=REPO, stdout=stream, stderr=subprocess.STDOUT,
                                   shell=False)
        deadline = time.monotonic() + seconds
        try:
            while True:
                try:
                    code = process.wait(timeout=min(10, max(.01, deadline - time.monotonic())))
                    break
                except subprocess.TimeoutExpired:
                    coordinator.heartbeat(work["id"], work["token"])
                    if time.monotonic() >= deadline:
                        raise TimeoutError("command exceeded allocated time")
        except BaseException as exc:
            try:
                if os.name == "nt":
                        stopped = subprocess.run(["taskkill", "/PID", str(process.pid), "/T", "/F"],
                                                 capture_output=True, timeout=30)
                        if stopped.returncode and process.poll() is None:
                            # Some restricted Windows sessions deny taskkill
                            # even for this direct child. Fall back to the
                            # Popen handle, then retain the existing wait as
                            # the confirmation that this process stopped.
                            process.kill()
                else:
                    process.kill()
                process.wait(timeout=30)
            except Exception as stop_error:
                raise RuntimeError("process tree stop unconfirmed; preserve RUNNING/HOLD") from stop_error
            if not isinstance(exc, Exception):
                raise
            reason = f"{type(exc).__name__}: {exc}"
            code = 124
    output = log.read_text(encoding="utf-8", errors="replace")
    skipped = sum(int(n) for n in re.findall(r"\b(\d+) skipped\b", output))
    deselected = sum(int(n) for n in re.findall(r"\b(\d+) deselected\b", output))
    # A zero exit without the expected suite summary is not verification evidence.
    if "verify.ps1" in str(argv[-1]) and not re.search(r"\b\d+ passed\b", output):
        code = code or 65
        reason = reason or "pytest result summary missing"
    if not log.stat().st_size:
        save(log, "Command produced no output; exit code recorded in evidence.\n")
    audit("MODIFIED", "Captured command output", log)
    audit("VERIFY_FAILED" if code or skipped else "VERIFIED", "Executed pilot check",
          evidence=f"command={json.dumps(argv)}; exit={code}; skipped={skipped}; log={log}")
    suite_summaries = re.findall(r"\b\d+ passed(?:, \d+ deselected)?(?: in [^\r\n]+)?", output)
    return {"command": argv, "exit_code": code, "skipped": skipped, "deselected": deselected,
            "suite_summaries": suite_summaries,
            "started": started, "ended": datetime.now(timezone.utc).isoformat(),
            "reason": reason, "log": str(log.resolve()),
            "sha256": hashlib.sha256(log.read_bytes()).hexdigest()}


def run(root, key, queue=None, minutes=90):
    if not re.fullmatch(r"PILOT-[A-Za-z0-9-]{1,100}", key):
        raise ValueError("pilot key must start PILOT- and contain only letters, digits, hyphens")
    if type(minutes) is not int or not 1 <= minutes <= 90:
        raise ValueError("pilot allocation must be 1..90 minutes, within daily 240-minute plan")
    # Capture before event logging.  The event log is intentionally append-only
    # and tracked, so recording that the pilot began must not make an otherwise
    # clean source snapshot appear uncommitted.
    source_snapshot = evidence_provenance()
    c = Coordinator(root, queue)
    c.enqueue(key, "product", SOURCE, AUTHORITY)
    audit("MODIFIED", "Registered or confirmed pilot contract", c.db)
    attempt = Path(root).resolve() / "evidence" / key / uuid.uuid4().hex
    attempt.mkdir(parents=True)
    deadline = time.monotonic() + minutes * 60
    checks = []
    error = None
    started = datetime.now(timezone.utc).isoformat()
    try:
        for kind, role in (("plan", "codex"), ("build", "codex"), ("verify", "verification")):
            rows = [r for r in c.snapshot() if r["run"] == key]
            stage = next(r for r in rows if r["kind"] == kind)
            if stage["state"] == "DONE":
                continue
            # Retries require cause review, not another scheduled invocation.
            if stage["state"] != "PENDING":
                error = f"{kind}: {stage['state']}; inspect evidence before retry"
                break
            if time.monotonic() >= deadline:
                error = "time budget exhausted before next stage"
                break
            work = c.claim("technical-pilot", role, run=key)
            if work is None:
                error = "claim unavailable: dependency, active work or unresolved hold"
                break
            evidence = attempt / f"{kind}.json"
            if kind == "plan":
                save(evidence, {"goal": "제품 01 기존 산출물 검증; 수정·출시 제외",
                                "source": SOURCE, "authority": AUTHORITY,
                                "commands": commands(), "allocation_minutes": minutes})
                c.finish(work["id"], work["token"], evidence)
                continue
            stage_checks = []
            try:
                for index, argv in enumerate(commands()[kind]):
                    c.heartbeat(work["id"], work["token"])
                    remaining = deadline - time.monotonic()
                    if remaining <= 0:
                        raise TimeoutError("time budget exhausted")
                    check = execute(argv, attempt / f"{kind}-{index}.log", c, work, min(600, remaining))
                    check["assertion"] = assertion(kind, index)
                    checks.append(check)
                    stage_checks.append(check)
                    if check["exit_code"] or check["skipped"]:
                        raise RuntimeError("required check failed or skipped; see command log")
                evidence_payload = {"checks": stage_checks, "provenance": source_snapshot,
                                    "provenance_scope": "Single source snapshot captured before plan/build/verify; reused unchanged for every stage in this pilot."}
                if kind == "build":
                    artifacts = product_artifacts()
                    evidence_payload["product_artifacts"] = artifacts
                    evidence_payload["product_artifact_scope"] = (
                        "All tracked product-source and distributable files under the product root; "
                        "transient __pycache__ directories and .pyc compiled files are intentionally excluded."
                    )
                    evidence_payload["product_artifact_integrity"] = verify_product_artifacts(artifacts)
                save(evidence, evidence_payload)
                c.finish(work["id"], work["token"], evidence)
            except Exception as exc:
                error = f"{type(exc).__name__}: {exc}"
                save(evidence, {"checks": stage_checks, "error": error})
                # Unconfirmed process termination must retain its lease for human reconciliation.
                if "stop unconfirmed" not in str(exc):
                    c.fail(work["id"], work["token"], evidence)
                break
    except Exception as exc:
        error = f"{type(exc).__name__}: {exc}"
    rows = [{k: r[k] for k in ("id", "kind", "state", "evidence", "digest", "receipt")}
            for r in c.snapshot() if r["run"] == key]
    result = {"key": key, "started": started, "ended": datetime.now(timezone.utc).isoformat(),
              "status": "BLOCKED" if error else "QUALITY_PENDING", "error": error,
              "checks_this_invocation": checks, "steps": rows,
              "notion": "NOT_SENT", "mail": "NOT_SENT"}
    save(attempt / "result.json", result)
    body = [f"# 운영·기술 파일럿 보고서 — {key}",
            f"판정: {result['status']}. 독립 검수·전체 작업 완료를 선언하지 않습니다.",
            f"실제 시작(UTC): {started}\n실제 종료(UTC): {result['ended']}",
            "## 계획과 실제", "제품 01 기존 산출물 검사 → Harness → 전체 테스트. 새 제품 제작은 포함하지 않습니다.",
            "## 단계 상태", *[f"- {r['kind']}: {r['state']}; 근거: {r['evidence']}" for r in rows],
            "## 이번 호출에서 실행한 검증",
            *[f"- 명령: {json.dumps(v['command'], ensure_ascii=False)}\n  종료: {v['exit_code']}; 건너뜀: {v['skipped']}; 로그: {v['log']}; SHA256: {v['sha256']}" for v in checks],
            "## 문제와 다음 행동", error or "별도 검수자가 build·verify 근거를 재현한 후 quality 단계 처리 필요.",
            "## 처음 읽는 사람을 위한 설명", "build는 이번 파일럿에서 기존 제품 검사입니다. verify는 저장소 회귀 검사이며 quality는 별도 실행자의 독립 검수입니다. PENDING은 미실행, DONE은 해당 단계만 완료입니다.",
            "## 저장·전달", "이 파일은 검수 전 운영 상태 보고입니다. Notion 저장·메일 발송은 아직 수행하지 않았습니다. 기존 DE·QA 예약에는 영향을 주지 않습니다."]
    save(attempt / "report.md", "\n\n".join(body))
    return result, attempt


if __name__ == "__main__":
    AUDIT = True
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=REPO / ".orchestration")
    parser.add_argument("--key", required=True)
    parser.add_argument("--queue", type=Path)
    parser.add_argument("--minutes", type=int, default=90)
    args = parser.parse_args()
    result, folder = run(**vars(args))
    print(json.dumps({"status": result["status"], "report": str(folder / "report.md"),
                      "error": result["error"]}, ensure_ascii=False))
    sys.exit(2 if result["status"] == "BLOCKED" else 0)
