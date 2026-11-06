"""Sync approved text files from the isolated lab repository, without merging."""
from __future__ import annotations

import os
from pathlib import Path
import re
import subprocess
import sys
from datetime import datetime

ROOT = Path(__file__).resolve().parent.parent
REPO = ROOT / "lab" / "sync-preview"
EXPECTED_REMOTE = "https://github.com/alefrontierwork-commits/experiment-lab.git"
ALLOWED = {".py", ".md", ".txt", ".json", ".ini", ".cs", ".meta", ".asset", ".uproject", ".gs", ".js", ".yaml", ".yml", ".toml", ".ps1"}
SECRET = re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|(?:ghp_|github_pat_|sk-proj-)[A-Za-z0-9_\-]{20,}|AKIA[0-9A-Z]{16}")


def run(*args: str, env=None) -> str:
    result = subprocess.run(args, cwd=REPO, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if result.returncode:
        raise RuntimeError(f"Command failed ({result.returncode}): {args[0]}")
    return result.stdout.strip()


def check_file(path: str) -> None:
    candidate = REPO / path
    if not (path.startswith("lab/") or path == "README.md") or candidate.suffix.lower() not in ALLOWED:
        raise ValueError(f"File type or location requires manual review: {path}")
    if candidate.is_symlink() or not candidate.is_file() or not candidate.resolve().is_relative_to(REPO.resolve()):
        raise ValueError(f"File is missing or outside the lab: {path}")
    if candidate.stat().st_size > 5_000_000:
        raise ValueError(f"File exceeds 5 MB; use Drive: {path}")
    try:
        content = candidate.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError(f"Binary file requires manual review: {path}") from exc
    if SECRET.search(content):
        raise ValueError(f"Possible credential detected; sync stopped: {path}")


def main() -> int:
    if run("git", "remote", "get-url", "origin") != EXPECTED_REMOTE or run("git", "branch", "--show-current") != "main":
        raise RuntimeError("Unexpected repository or branch; sync stopped")
    if run("git", "diff", "--cached", "--name-only"):
        raise RuntimeError("Staged changes already exist; sync stopped")
    if run("git", "ls-files", "--deleted", "--", "lab", "README.md"):
        raise RuntimeError("Deleted files require manual review; sync stopped")
    changed = run("git", "ls-files", "-m", "-o", "--exclude-standard", "-z", "--", "lab", "README.md")
    paths = [p for p in changed.split("\0") if p]
    if not paths:
        print("No lab changes to sync")
        return 0
    for path in paths:
        check_file(path)
    token = run("gh", "auth", "token", "--user", "alefrontierwork-commits")
    env = os.environ.copy()
    env["GH_TOKEN"] = token
    remote = run("git", "-c", "credential.helper=", "-c", "credential.helper=!gh auth git-credential", "ls-remote", "origin", "refs/heads/main", env=env).split()
    if not remote or remote[0] != run("git", "rev-parse", "HEAD"):
        raise RuntimeError("Remote changed or an earlier push is pending; sync stopped")
    run("powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(ROOT / "scripts" / "mirror_status_to_obsidian.ps1"))
    artifact = "https://github.com/alefrontierwork-commits/experiment-lab"
    logger = ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(ROOT / "scripts" / "log_obsidian_event.ps1")]
    run("git", "add", "--ignore-removal", "--", *paths)
    run("git", "commit", "-m", "lab sync " + datetime.now().strftime("%Y-%m-%d %H:%M"))
    run(*logger, "-Event", "MODIFIED", "-Task", "실험실 자동 동기화", "-Summary", "격리 실험실 변경 커밋", "-Artifact", str(REPO / ".git"))
    try:
        run("git", "-c", "credential.helper=", "-c", "credential.helper=!gh auth git-credential", "push", "origin", "HEAD:main", env=env)
    finally:
        run(*logger, "-Event", "UPLOAD_ATTEMPTED", "-Task", "실험실 자동 동기화", "-Summary", "실험실 커밋 push 시도", "-Artifact", artifact)
    sha = run("git", "rev-parse", "HEAD")
    actual = run("git", "-c", "credential.helper=", "-c", "credential.helper=!gh auth git-credential", "ls-remote", "origin", "refs/heads/main", env=env).split()
    if not actual or actual[0] != sha:
        raise RuntimeError("Push receipt did not match the local commit")
    run(*logger, "-Event", "UPLOADED", "-Task", "실험실 자동 동기화", "-Summary", "실험실 커밋 원격 확인", "-Artifact", artifact, "-Evidence", "Remote commit " + sha)
    print("Synced commit " + sha)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"Sync stopped: {exc}", file=sys.stderr)
        sys.exit(1)
