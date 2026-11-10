import os
import shutil
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest


SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"


@pytest.fixture
def sandbox(tmp_path):
    repo = tmp_path / "repo"
    scripts = repo / "scripts"
    scripts.mkdir(parents=True)
    (repo / "docs" / "obsidian-updates").mkdir(parents=True)
    (repo / "PROJECT_STATUS.md").write_text("# Status\n\n## Current\nSafe fixture.\n", encoding="utf-8")
    for name in ("log_obsidian_event.ps1", "mirror_status_to_obsidian.ps1"):
        shutil.copy2(SCRIPTS / name, scripts / name)
    env = os.environ.copy()
    env.pop("ALEFRONTIER_VAULT_LOG_DIR", None)
    env.pop("ALEFRONTIER_VAULT_LOG_ROOT", None)
    return repo, scripts, env


def run(script, env, *args):
    return subprocess.run(
        ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(script), *args],
        env=env, text=True, capture_output=True, timeout=30, check=True,
    )


def test_configured_root_records_event_and_status_in_same_daily_folder(sandbox, tmp_path):
    repo, scripts, env = sandbox
    root = tmp_path / "new vault" / "automatic records"
    root.mkdir(parents=True)
    env["ALEFRONTIER_VAULT_LOG_ROOT"] = str(root)
    day = datetime.now(timezone(timedelta(hours=9))).strftime("%Y-%m-%d")
    event = run(scripts / "log_obsidian_event.ps1", env, "-Event", "VERIFIED", "-Task", "fixture", "-Summary", "event", "-Evidence", "fixture passed")
    assert "Vault mirror failed" not in event.stderr
    assert "fixture passed" in (repo / "docs" / "obsidian-updates" / "WORK_EVENT_LOG.md").read_text(encoding="utf-8")
    assert "fixture passed" in (root / day / "WORK_EVENT_LOG.md").read_text(encoding="utf-8")
    run(scripts / "mirror_status_to_obsidian.ps1", env)
    snapshots = list((root / day).glob("* PROJECT_STATUS.md"))
    assert len(snapshots) == 1
    assert "Safe fixture." in snapshots[0].read_text(encoding="utf-8")


def test_existing_daily_directory_override_takes_precedence(sandbox, tmp_path):
    _, scripts, env = sandbox
    root = tmp_path / "new root"
    day = datetime.now(timezone(timedelta(hours=9))).strftime("%Y-%m-%d")
    legacy_day = tmp_path / "explicit" / day
    env["ALEFRONTIER_VAULT_LOG_ROOT"] = str(root)
    env["ALEFRONTIER_VAULT_LOG_DIR"] = str(legacy_day)
    run(scripts / "log_obsidian_event.ps1", env, "-Event", "VERIFIED", "-Task", "fixture", "-Summary", "override", "-Evidence", "override passed")
    run(scripts / "mirror_status_to_obsidian.ps1", env)
    assert "override passed" in (legacy_day / "WORK_EVENT_LOG.md").read_text(encoding="utf-8")
    assert len(list(legacy_day.glob("* PROJECT_STATUS.md"))) == 1
    assert not root.exists()


def test_missing_root_preserves_repo_log_and_blocks_status_mirror(sandbox, tmp_path):
    repo, scripts, env = sandbox
    missing = tmp_path / "unavailable drive" / "automatic records"
    env["ALEFRONTIER_VAULT_LOG_ROOT"] = str(missing)
    event = run(scripts / "log_obsidian_event.ps1", env, "-Event", "VERIFIED", "-Task", "fixture", "-Summary", "offline", "-Evidence", "offline fixture")
    assert "Vault log root is unavailable" in event.stdout
    assert "offline fixture" in (repo / "docs" / "obsidian-updates" / "WORK_EVENT_LOG.md").read_text(encoding="utf-8")
    assert not missing.exists()
    result = subprocess.run(
        ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(scripts / "mirror_status_to_obsidian.ps1")],
        env=env, text=True, capture_output=True, timeout=30,
    )
    assert result.returncode != 0
    assert not missing.exists()
