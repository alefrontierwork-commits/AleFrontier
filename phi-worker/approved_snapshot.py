"""Scheduled Git sync for exact, preapproved tracked UTF-8 files."""

import argparse
import hashlib
import json
import msvcrt
import os
import re
import subprocess
import sys
import tempfile
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

MAX_BYTES = 5 * 1024 * 1024
SECRET_PATTERNS = (
    re.compile(rb"-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----", re.I),
    re.compile(rb"github_pat_[A-Za-z0-9_]+|ghp_[A-Za-z0-9]+", re.I),
    re.compile(rb"AKIA[0-9A-Z]{16}"),
    re.compile(rb"(?m)^\s*(?:password|token|secret)\s*[:=]", re.I),
)
FORBIDDEN_NAMES = {".env", "id_rsa", "id_ed25519", "credentials", "credentials.json"}
FORBIDDEN_SUFFIXES = {".pem", ".key", ".p12", ".pfx", ".kdbx"}
FORBIDDEN_FRAGMENTS = ("credential", "secret", "customer")


class SyncStop(Exception):
    pass


def git(repo, *args, allowed=(0,)):
    env = os.environ.copy()
    env["GIT_TERMINAL_PROMPT"] = "0"
    try:
        result = subprocess.run(["git", "-C", str(repo), *args], env=env,
                                capture_output=True, timeout=90, check=False)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise SyncStop("git_unavailable") from exc
    if result.returncode not in allowed:
        raise SyncStop("git_command_failed")
    return result


def record(state_dir, status, reason, count=0, commit=None):
    entry = {"time_utc": datetime.now(timezone.utc).isoformat(),
             "status": status, "reason": reason, "approved_count": count}
    if commit:
        entry["commit"] = commit
    payload = (json.dumps(entry, separators=(",", ":")) + "\n").encode("utf-8")
    fd = os.open(state_dir / "snapshot.jsonl", os.O_CREAT | os.O_APPEND | os.O_WRONLY, 0o600)
    try:
        os.write(fd, payload)
    finally:
        os.close(fd)
    print(f"{status}: {reason}; approved_count={count}" + (f"; commit={commit}" if commit else ""))


@contextmanager
def single_instance(state_dir):
    with (state_dir / "run.lock").open("a+b") as lock:
        lock.seek(0, os.SEEK_END)
        if lock.tell() == 0:
            lock.write(b"0")
            lock.flush()
        lock.seek(0)
        try:
            msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
        except OSError as exc:
            raise SyncStop("duplicate_execution") from exc
        try:
            yield
        finally:
            lock.seek(0)
            msvcrt.locking(lock.fileno(), msvcrt.LK_UNLCK, 1)


def load_approval(path, repo):
    if not path.is_file():
        raise SyncStop("approval_missing")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise SyncStop("approval_invalid") from exc
    if not isinstance(data, dict) or data.get("version") != 1 or not isinstance(data.get("files"), list):
        raise SyncStop("approval_invalid")
    if Path(str(data.get("repository", ""))).resolve() != repo:
        raise SyncStop("approval_repository_mismatch")
    if not re.fullmatch(r"[0-9a-fA-F]{40}", str(data.get("base_head", ""))):
        raise SyncStop("approval_invalid")
    return data


def validate_file(repo, entry):
    if not isinstance(entry, dict):
        raise SyncStop("approval_invalid")
    name = entry.get("path")
    if not isinstance(name, str) or not name or "\\" in name or name.startswith("/"):
        raise SyncStop("approval_path_invalid")
    parts = PurePosixPath(name).parts
    if not parts or ".." in parts or ".git" in parts or PurePosixPath(name).as_posix() != name:
        raise SyncStop("approval_path_invalid")
    leaf = parts[-1].lower()
    if (leaf in FORBIDDEN_NAMES or leaf.startswith(".env")
            or any(fragment in leaf for fragment in FORBIDDEN_FRAGMENTS)
            or any(leaf.endswith(suffix) for suffix in FORBIDDEN_SUFFIXES)):
        raise SyncStop("approval_secret_name")
    expected_hash, expected_bytes = entry.get("sha256"), entry.get("bytes")
    if not isinstance(expected_hash, str) or not re.fullmatch(r"[0-9a-fA-F]{64}", expected_hash):
        raise SyncStop("approval_invalid")
    if type(expected_bytes) is not int or not 0 <= expected_bytes <= MAX_BYTES:
        raise SyncStop("approval_size_invalid")
    file = repo / Path(*parts)
    if not file.resolve().is_relative_to(repo) or file.is_symlink() or not file.is_file():
        raise SyncStop("approval_file_invalid")
    if file.stat().st_size > MAX_BYTES:
        raise SyncStop("approval_size_invalid")
    try:
        raw = file.read_bytes()
        raw.decode("utf-8", errors="strict")
    except (OSError, UnicodeError) as exc:
        raise SyncStop("approval_file_invalid") from exc
    if b"\x00" in raw or any(pattern.search(raw) for pattern in SECRET_PATTERNS):
        raise SyncStop("approval_content_rejected")
    if len(raw) != expected_bytes or hashlib.sha256(raw).hexdigest().lower() != expected_hash.lower():
        raise SyncStop("approval_hash_mismatch")
    if git(repo, "ls-files", "--error-unmatch", "--", name, allowed=(0, 1)).returncode:
        raise SyncStop("approval_untracked")
    return name


def perform(repo, approval_path):
    top = Path(git(repo, "rev-parse", "--show-toplevel").stdout.decode("utf-8", "replace").strip()).resolve()
    if top != repo:
        raise SyncStop("repository_mismatch")
    branch = git(repo, "symbolic-ref", "--quiet", "--short", "HEAD").stdout.decode().strip()
    upstream = git(repo, "rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{upstream}").stdout.decode().strip()
    if branch != "main" or upstream != "origin/main":
        raise SyncStop("branch_or_upstream_unexpected")
    for state in ("MERGE_HEAD", "rebase-merge", "rebase-apply", "CHERRY_PICK_HEAD", "REVERT_HEAD", "sequencer"):
        state_path = Path(git(repo, "rev-parse", "--git-path", state).stdout.decode().strip())
        if not state_path.is_absolute():
            state_path = repo / state_path
        if state_path.exists():
            raise SyncStop("git_operation_in_progress")
    if git(repo, "ls-files", "-u").stdout:
        raise SyncStop("unmerged_files")
    if git(repo, "diff", "--cached", "--quiet", allowed=(0, 1)).returncode:
        raise SyncStop("existing_staging")
    if git(repo, "diff", "--name-only", "--diff-filter=D").stdout:
        raise SyncStop("tracked_deletion")
    approval = load_approval(approval_path, repo)
    dirty = bool(git(repo, "status", "--porcelain=v1", "-uall", "-z").stdout)
    if git(repo, "fetch", "--quiet", "origin", allowed=(0, 1, 128)).returncode:
        raise SyncStop("fetch_failed")
    ahead, behind = map(int, git(repo, "rev-list", "--left-right", "--count", "HEAD...@{upstream}").stdout.split())
    if ahead:
        raise SyncStop("unapproved_local_commits")
    if behind:
        if dirty:
            raise SyncStop("simultaneous_changes")
        git(repo, "merge", "--ff-only", "--quiet", "@{upstream}")
    entries = approval["files"]
    if not entries:
        return "no_approved_files", 0, None
    head = git(repo, "rev-parse", "HEAD").stdout.decode().strip()
    if approval["base_head"].lower() != head.lower():
        raise SyncStop("approval_stale")
    names = [validate_file(repo, entry) for entry in entries]
    if len(set(names)) != len(names):
        raise SyncStop("approval_duplicate_path")
    changed = [name for name in names if git(repo, "diff", "--quiet", "HEAD", "--", name, allowed=(0, 1)).returncode == 1]
    if not changed:
        return "approved_files_unchanged", 0, None
    git(repo, "add", "--", *changed)
    staged = git(repo, "diff", "--cached", "--name-only", "-z").stdout.decode("utf-8", "surrogateescape").strip("\x00").split("\x00")
    if set(staged) != set(changed) or len(staged) != len(changed):
        raise SyncStop("staging_scope_mismatch")
    changes = git(repo, "diff", "--cached", "--name-status", "-z").stdout.decode("utf-8", "surrogateescape").strip("\x00").split("\x00")
    if len(changes) != 2 * len(changed) or any(changes[index] != "M" for index in range(0, len(changes), 2)):
        raise SyncStop("staging_action_rejected")
    by_name = {entry["path"]: entry for entry in entries}
    for name in changed:
        validate_file(repo, by_name[name])
        staged_blob = git(repo, "rev-parse", f":{name}").stdout.strip()
        working_blob = git(repo, "hash-object", f"--path={name}", name).stdout.strip()
        if staged_blob != working_blob:
            raise SyncStop("staged_content_mismatch")
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    if git(repo, "-c", "core.hooksPath=NUL", "commit", "--quiet", "-m",
           f"auto-snapshot: approved {stamp}", allowed=(0, 1, 128)).returncode:
        raise SyncStop("commit_failed_staging_preserved")
    commit = git(repo, "rev-parse", "HEAD").stdout.decode().strip()
    if git(repo, "-c", "core.hooksPath=NUL", "push", "--quiet", "origin",
           f"HEAD:refs/heads/{branch}", allowed=(0, 1, 128)).returncode:
        raise SyncStop("push_failed_commit_preserved")
    try:
        consumed = approval_path.parent / f"approved-consumed-{commit}.json"
        if not consumed.exists():
            consumed.write_text(json.dumps(approval, ensure_ascii=False, indent=2), encoding="utf-8")
        empty = {"version": 1, "repository": str(repo), "base_head": commit, "files": []}
        with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=approval_path.parent,
                                         prefix="approved-next-", suffix=".json", delete=False) as temp:
            json.dump(empty, temp, ensure_ascii=False, indent=2)
            temp_name = temp.name
        os.replace(temp_name, approval_path)
    except OSError:
        return "pushed_approval_cleanup_failed", len(changed), commit
    return "pushed", len(changed), commit


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository", required=True)
    parser.add_argument("--state-dir", default=str(Path.home() / "AppData" / "Local" / "AleFrontier" / "auto-snapshot"))
    parser.add_argument("--approval-manifest")
    args = parser.parse_args()
    repo = Path(args.repository).resolve()
    state_dir = Path(args.state_dir).resolve()
    approval_path = Path(args.approval_manifest).resolve() if args.approval_manifest else state_dir / "approved.json"
    state_dir.mkdir(parents=True, exist_ok=True)
    try:
        with single_instance(state_dir):
            reason, count, commit = perform(repo, approval_path)
            record(state_dir, "ok", reason, count, commit)
            return 0
    except SyncStop as exc:
        record(state_dir, "blocked", str(exc))
        return 1
    except Exception:
        record(state_dir, "blocked", "internal_error")
        return 1


if __name__ == "__main__":
    sys.exit(main())
