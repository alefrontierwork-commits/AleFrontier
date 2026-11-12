"""Exercise the scheduled approval gate against isolated local Git remotes."""

import hashlib
import json
import msvcrt
import subprocess
from pathlib import Path

import pytest


SCRIPT = Path(__file__).with_name("auto_commit_snapshot.ps1")


def git(repo, *args, check=True):
    return subprocess.run(["git", "-C", str(repo), *args], check=check,
                          capture_output=True, text=True, encoding="utf-8",
                          errors="replace", timeout=30)


def commit(repo, name, content):
    (repo / name).write_text(content, encoding="utf-8")
    git(repo, "add", name)
    git(repo, "commit", "-m", "synthetic change")


@pytest.fixture
def repos(tmp_path, monkeypatch):
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(tmp_path / "empty.gitconfig"))
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    monkeypatch.setenv("GIT_TERMINAL_PROMPT", "0")
    remote = tmp_path / "remote.git"
    git(tmp_path, "init", "--bare", "--initial-branch=main", str(remote))
    local, peer = tmp_path / "local", tmp_path / "peer"
    for repo in (local, peer):
        git(tmp_path, "clone", str(remote), str(repo))
        git(repo, "config", "user.name", "Synthetic Test")
        git(repo, "config", "user.email", "test@example.invalid")
        git(repo, "config", "commit.gpgsign", "false")
        git(repo, "config", "core.autocrlf", "false")
    commit(local, "shared.txt", "base\n")
    git(local, "push", "-u", "origin", "main")
    git(peer, "pull", "origin", "main")
    # Synthetic repositories use a no-op mirror; production must provide the real script.
    (local / "scripts").mkdir()
    (local / "scripts" / "mirror_status_to_obsidian.ps1").write_text("exit 0\n", encoding="utf-8")
    (local / ".git" / "info" / "exclude").write_text("scripts/\n", encoding="utf-8")
    state = tmp_path / "state"
    state.mkdir()
    return local, peer, remote, state


def approve(repo, state, *names, base=None):
    entries = []
    for name in names:
        raw = (repo / name).read_bytes()
        entries.append({"path": name, "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()})
    data = {"version": 1, "repository": str(repo.resolve()),
            "base_head": base or git(repo, "rev-parse", "HEAD").stdout.strip(), "files": entries}
    path = state / "approved.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    return path


def run_snapshot(repo, state):
    return subprocess.run(
        ["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File",
         str(SCRIPT), "-Repository", str(repo), "-StateDirectory", str(state),
         "-ApprovalManifest", str(state / "approved.json")],
        capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=90,
    )


def reason(state):
    return json.loads((state / "snapshot.jsonl").read_text(encoding="utf-8").splitlines()[-1])["reason"]


def test_only_exact_approved_tracked_file_is_pushed(repos):
    local, _, remote, state = repos
    (local / "shared.txt").write_text("reviewed\n", encoding="utf-8")
    (local / "unapproved.txt").write_text("leave alone\n", encoding="utf-8")
    approve(local, state, "shared.txt")
    assert run_snapshot(local, state).returncode == 0
    assert git(remote, "show", "main:shared.txt").stdout == "reviewed\n"
    assert git(remote, "show", "main:unapproved.txt", check=False).returncode != 0
    assert (local / "unapproved.txt").read_text(encoding="utf-8") == "leave alone\n"
    assert reason(state) == "pushed"
    assert run_snapshot(local, state).returncode == 0
    assert reason(state) == "no_approved_files"
    assert len(list(state.glob("approved-consumed-*.json"))) == 1


def test_existing_staging_is_preserved(repos):
    local, _, remote, state = repos
    (local / "shared.txt").write_text("staged\n", encoding="utf-8")
    git(local, "add", "shared.txt")
    before = git(local, "rev-parse", ":shared.txt").stdout
    approve(local, state, "shared.txt")
    head = git(remote, "rev-parse", "main").stdout
    assert run_snapshot(local, state).returncode != 0
    assert reason(state) == "existing_staging"
    assert git(local, "rev-parse", ":shared.txt").stdout == before
    assert git(remote, "rev-parse", "main").stdout == head


def test_deleted_file_and_hash_change_stop_before_staging(repos):
    local, _, remote, state = repos
    approve(local, state, "shared.txt")
    (local / "shared.txt").unlink()
    assert run_snapshot(local, state).returncode != 0
    assert reason(state) == "tracked_deletion"
    assert not git(local, "diff", "--cached", "--name-only").stdout
    (local / "shared.txt").write_text("changed\n", encoding="utf-8")
    assert run_snapshot(local, state).returncode != 0
    assert reason(state) == "approval_hash_mismatch"
    assert git(remote, "show", "main:shared.txt").stdout == "base\n"


def test_simultaneous_remote_and_local_changes_stop_without_merge(repos):
    local, peer, remote, state = repos
    (local / "shared.txt").write_text("local\n", encoding="utf-8")
    approve(local, state, "shared.txt")
    commit(peer, "remote.txt", "incoming\n")
    git(peer, "push")
    head = git(local, "rev-parse", "HEAD").stdout
    assert run_snapshot(local, state).returncode != 0
    assert reason(state) == "simultaneous_changes"
    assert git(local, "rev-parse", "HEAD").stdout == head
    assert (local / "shared.txt").read_text(encoding="utf-8") == "local\n"
    assert git(remote, "show", "main:remote.txt").stdout == "incoming\n"


def test_clean_remote_fast_forward_with_no_approved_files(repos):
    local, peer, remote, state = repos
    approve(local, state)
    commit(peer, "remote.txt", "incoming\n")
    git(peer, "push")
    assert run_snapshot(local, state).returncode == 0
    assert reason(state) == "no_approved_files"
    assert git(local, "rev-parse", "HEAD").stdout == git(remote, "rev-parse", "main").stdout


def test_fetch_failure_does_not_change_files(repos, tmp_path):
    local, _, _, state = repos
    (local / "shared.txt").write_text("local\n", encoding="utf-8")
    approve(local, state, "shared.txt")
    git(local, "remote", "set-url", "origin", str(tmp_path / "missing.git"))
    head = git(local, "rev-parse", "HEAD").stdout
    assert run_snapshot(local, state).returncode != 0
    assert reason(state) == "fetch_failed"
    assert git(local, "rev-parse", "HEAD").stdout == head


def test_push_failure_preserves_commit(repos, tmp_path):
    local, _, remote, state = repos
    (local / "shared.txt").write_text("reviewed\n", encoding="utf-8")
    approve(local, state, "shared.txt")
    remote_before = git(remote, "rev-parse", "main").stdout
    git(local, "remote", "set-url", "--push", "origin", str(tmp_path / "missing-push.git"))
    assert run_snapshot(local, state).returncode != 0
    assert reason(state) == "push_failed_commit_preserved"
    assert git(local, "rev-parse", "HEAD").stdout != remote_before
    assert git(remote, "rev-parse", "main").stdout == remote_before
    assert (local / "shared.txt").read_text(encoding="utf-8") == "reviewed\n"


def test_duplicate_execution_is_blocked(repos):
    local, _, remote, state = repos
    approve(local, state)
    lock_path = state / "run.lock"
    with lock_path.open("a+b") as lock:
        lock.write(b"0")
        lock.flush()
        lock.seek(0)
        msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
        try:
            assert run_snapshot(local, state).returncode != 0
            assert reason(state) == "duplicate_execution"
        finally:
            lock.seek(0)
            msvcrt.locking(lock.fileno(), msvcrt.LK_UNLCK, 1)
    assert git(local, "rev-parse", "HEAD").stdout == git(remote, "rev-parse", "main").stdout


def test_secret_and_unapproved_local_commit_stop(repos):
    local, _, remote, state = repos
    (local / "shared.txt").write_text("-----BEGIN " + "PRIVATE KEY-----\n", encoding="utf-8")
    approve(local, state, "shared.txt")
    assert run_snapshot(local, state).returncode != 0
    assert reason(state) == "approval_content_rejected"
    (local / "shared.txt").write_text("base\n", encoding="utf-8")
    commit(local, "local.txt", "unapproved commit\n")
    approve(local, state)
    assert run_snapshot(local, state).returncode != 0
    assert reason(state) == "unapproved_local_commits"
    assert git(remote, "show", "main:local.txt", check=False).returncode != 0
