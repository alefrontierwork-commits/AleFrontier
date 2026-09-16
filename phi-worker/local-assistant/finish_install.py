"""Finish the approved Gemma installation after the download restores the firewall."""

import json
import os
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
EVIDENCE = ROOT / "outputs/local-ai-install/gemma4-12b"
STATUS = EVIDENCE / "installation-status.json"
PYTHON = ROOT / "phi-worker/.venv/Scripts/python.exe"
OLLAMA = Path("C:/Users/ahnse/AppData/Local/Programs/Ollama/ollama.exe")
STATE = {"model": "gemma4:12b", "assistant": "alefrontier-local", "status": "waiting_for_download"}


def save_status():
    STATE["updated_at"] = datetime.now(timezone.utc).isoformat()
    STATUS.write_text(json.dumps(STATE, ensure_ascii=False, indent=2), encoding="utf-8")
    event("MODIFIED", "Updated installation status: " + STATE["status"], artifact=STATUS)


def event(kind, summary, artifact=None, evidence=None):
    args = ["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File",
            str(ROOT / "scripts/log_obsidian_event.ps1"), "-Event", kind,
            "-Task", "Gemma4 local installation", "-Summary", summary]
    if artifact:
        args += ["-Artifact", str(artifact)]
    if evidence:
        args += ["-Evidence", evidence]
    subprocess.run(args, cwd=ROOT, check=True, capture_output=True,
                   creationflags=subprocess.CREATE_NO_WINDOW)


def run_check(name, args, env=None):
    path = EVIDENCE / (name + ".log")
    with path.open("wb") as log:
        result = subprocess.run(args, cwd=ROOT, env=env, stdout=log, stderr=subprocess.STDOUT,
                                creationflags=subprocess.CREATE_NO_WINDOW)
    event("MODIFIED", "Saved command output.", artifact=path)
    event("VERIFIED" if result.returncode == 0 else "VERIFY_FAILED", name,
          evidence=f"exit {result.returncode}; output: {path}")
    if result.returncode:
        raise RuntimeError(f"{name} failed (exit {result.returncode}); see {path}")


def main():
    EVIDENCE.mkdir(parents=True, exist_ok=True)
    save_status()
    try:
        receipt = EVIDENCE / "download-result.json"
        while not receipt.exists():
            time.sleep(15)
        for attempt in range(3):
            try:
                download = json.loads(receipt.read_text(encoding="utf-8-sig"))
                break
            except json.JSONDecodeError:
                if attempt == 2:
                    raise
                time.sleep(1)
        if download.get("model") != "gemma4:12b" or not download.get("download_ok"):
            raise RuntimeError("Model download failed; see download-result.json")
        if not download.get("firewall_restored"):
            raise RuntimeError("Firewall restoration requires attention; see download-result.json")
        event("MODIFIED", "Base model download completed.",
              artifact="C:/Users/ahnse/.ollama/models/manifests/registry.ollama.ai/library/gemma4/12b")
        run_check("firewall-restored", ["powershell.exe", "-NoProfile", "-Command",
            "$rules = @(Get-NetFirewallRule -Name "
            "'{eb85a532-6f3f-4ed0-8529-48e043e3d304}',"
            "'{31204c5f-1331-41e8-9610-27cde8c05c8b}' -ErrorAction Stop); "
            "$rules | Select-Object Name,Enabled,Direction,Action | Format-Table; "
            "if ($rules.Count -ne 2 -or @($rules | Where-Object { $_.Enabled -ne 'True' -or "
            "$_.Direction -ne 'Outbound' -or $_.Action -ne 'Block' }).Count) { exit 1 }"])
        STATE["status"] = "creating_assistant"
        save_status()
        run_check("create-assistant", [str(OLLAMA), "create", "alefrontier-local", "-f",
                                      str(ROOT / "phi-worker/local-assistant/Modelfile")])
        event("MODIFIED", "Created AleFrontier assistant model.",
              artifact="C:/Users/ahnse/.ollama/models/manifests/registry.ollama.ai/library/alefrontier-local/latest")
        STATE["status"] = "verifying_offline_responses"
        save_status()
        run_check("offline-smoke", [str(PYTHON), str(ROOT / "phi-worker/local-assistant/smoke_check.py")])
        event("MODIFIED", "Saved synthetic response checks and timings.",
              artifact=ROOT / "outputs/local-ai-install/smoke-result.json")
        run_check("processor", [str(OLLAMA), "ps"])
        run_check("harness", ["powershell.exe", "-ExecutionPolicy", "Bypass", "-File",
                              str(ROOT / "scripts/harness_check.ps1")])
        test_env = dict(os.environ, ALEFRONTIER_RUN_PC_QWEN_SMOKE="1",
                        PC_QWEN_MODEL="alefrontier-local", PC_QWEN_URL="http://127.0.0.1:11434/api/generate")
        run_check("verify", ["powershell.exe", "-ExecutionPolicy", "Bypass", "-File",
                             str(ROOT / "scripts/verify.ps1")], env=test_env)
        STATE["status"] = "verified"
    except Exception as exc:
        STATE.update(status="failed", error=f"{type(exc).__name__}: {exc}")
    finally:
        save_status()
    return 0 if STATE["status"] == "verified" else 1


if __name__ == "__main__":
    raise SystemExit(main())
