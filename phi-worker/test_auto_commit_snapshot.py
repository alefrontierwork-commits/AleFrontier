"""Exercise scheduled Git synchronization against isolated local remotes."""
from pathlib import Path
import subprocess

import pytest


SCRIPT = Path(__file__).with_name('auto_commit_snapshot.ps1')


def git(repo, *args, check=True):
    return subprocess.run(
        ['git', '-C', str(repo), *args], check=check, capture_output=True,
        text=True, encoding='utf-8', errors='replace', timeout=30,
    )


def commit(repo, name, content):
    (repo / name).write_text(content, encoding='utf-8')
    git(repo, 'add', name)
    git(repo, 'commit', '-m', 'synthetic change')


@pytest.fixture
def repos(tmp_path, monkeypatch):
    # Ignore developer Git hooks, signing, and global settings in synthetic repos.
    monkeypatch.setenv('GIT_CONFIG_GLOBAL', str(tmp_path / 'empty.gitconfig'))
    monkeypatch.setenv('GIT_CONFIG_NOSYSTEM', '1')
    monkeypatch.setenv('GIT_TERMINAL_PROMPT', '0')
    remote = tmp_path / 'remote.git'
    git(tmp_path, 'init', '--bare', '--initial-branch=main', str(remote))
    local = tmp_path / 'local'
    peer = tmp_path / 'peer'
    for repo in (local, peer):
        git(tmp_path, 'clone', str(remote), str(repo))
        git(repo, 'config', 'user.name', 'Synthetic Test')
        git(repo, 'config', 'user.email', 'test@example.invalid')
        git(repo, 'config', 'commit.gpgsign', 'false')
        git(repo, 'config', 'core.autocrlf', 'false')
    commit(local, 'shared.txt', 'base\n')
    git(local, 'push', '-u', 'origin', 'main')
    git(peer, 'pull', 'origin', 'main')
    return local, peer, remote


def run_snapshot(repo):
    return subprocess.run(
        ['powershell.exe', '-NoProfile', '-ExecutionPolicy', 'Bypass',
         '-File', str(SCRIPT), '-Repository', str(repo)],
        capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=60,
    )


def test_pull_precedes_snapshot_and_preserves_all_local_changes(repos):
    local, peer, remote = repos
    commit(local, 'local-commit.txt', 'unpublished\n')
    (local / 'shared.txt').write_text('local edit\n', encoding='utf-8')
    (local / 'new.txt').write_text('untracked\n', encoding='utf-8')
    commit(peer, 'remote.txt', 'incoming\n')
    git(peer, 'push')
    remote_before = git(remote, 'rev-parse', 'main').stdout.strip()
    result = run_snapshot(local)
    assert result.returncode == 0, result.stdout + result.stderr
    head = git(local, 'rev-parse', 'HEAD').stdout.strip()
    assert git(remote, 'rev-parse', 'main').stdout.strip() == head
    assert git(local, 'merge-base', '--is-ancestor', remote_before, 'HEAD^').returncode == 0
    for name, expected in [('shared.txt', 'local edit\n'), ('new.txt', 'untracked\n'),
                           ('remote.txt', 'incoming\n'), ('local-commit.txt', 'unpublished\n')]:
        assert git(remote, 'show', f'main:{name}').stdout == expected
    assert not git(local, 'status', '--porcelain').stdout
    assert not git(local, 'stash', 'list').stdout
    # A clean scheduled run does not manufacture another commit.
    result = run_snapshot(local)
    assert result.returncode == 0, result.stdout + result.stderr
    assert git(local, 'rev-parse', 'HEAD').stdout.strip() == head


def test_autostash_conflict_stops_commit_and_push(repos):
    local, peer, remote = repos
    (local / 'shared.txt').write_text('local edit\n', encoding='utf-8')
    commit(peer, 'shared.txt', 'remote edit\n')
    git(peer, 'push')
    remote_before = git(remote, 'rev-parse', 'main').stdout
    result = run_snapshot(local)
    assert result.returncode != 0
    assert git(remote, 'rev-parse', 'main').stdout == remote_before
    assert git(local, 'rev-parse', 'HEAD').stdout == remote_before
    assert git(local, 'ls-files', '--unmerged').stdout
    assert git(local, 'show', 'stash@{0}:shared.txt').stdout == 'local edit\n'
    # Subsequent scheduled runs must leave the unresolved state intact.
    assert run_snapshot(local).returncode != 0
    assert git(local, 'rev-parse', 'HEAD').stdout == remote_before


def test_committed_divergence_conflict_stops_push(repos):
    local, peer, remote = repos
    commit(local, 'shared.txt', 'local commit\n')
    local_before = git(local, 'rev-parse', 'HEAD').stdout
    commit(peer, 'shared.txt', 'remote commit\n')
    git(peer, 'push')
    remote_before = git(remote, 'rev-parse', 'main').stdout
    assert run_snapshot(local).returncode != 0
    assert git(local, 'rev-parse', 'HEAD').stdout == local_before
    assert git(remote, 'rev-parse', 'main').stdout == remote_before
    assert git(local, 'ls-files', '--unmerged').stdout


def test_untracked_collision_is_preserved(repos):
    local, peer, remote = repos
    (local / 'new.txt').write_text('local untracked\n', encoding='utf-8')
    local_before = git(local, 'rev-parse', 'HEAD').stdout
    commit(peer, 'new.txt', 'remote tracked\n')
    git(peer, 'push')
    remote_before = git(remote, 'rev-parse', 'main').stdout
    assert run_snapshot(local).returncode != 0
    assert (local / 'new.txt').read_text(encoding='utf-8') == 'local untracked\n'
    assert git(local, 'rev-parse', 'HEAD').stdout == local_before
    assert git(remote, 'rev-parse', 'main').stdout == remote_before


def test_pull_failure_does_not_create_snapshot(repos, tmp_path):
    local, _, remote = repos
    (local / 'shared.txt').write_text('keep me\n', encoding='utf-8')
    before = git(local, 'rev-parse', 'HEAD').stdout
    git(local, 'remote', 'set-url', 'origin', str(tmp_path / 'missing.git'))
    assert run_snapshot(local).returncode != 0
    assert git(local, 'rev-parse', 'HEAD').stdout == before
    assert git(remote, 'rev-parse', 'main').stdout == before
    assert (local / 'shared.txt').read_text(encoding='utf-8') == 'keep me\n'
