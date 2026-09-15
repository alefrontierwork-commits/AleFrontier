"""운영 자료와 테스트 자료를 분리하는 공통 pytest 설정."""

import tempfile
import uuid
from pathlib import Path

import pytest
import _pytest.tmpdir
import _pytest.pathlib


def _windows_accessible_mkdtemp(suffix=None, prefix=None, dir=None):
    """Test-only mkdtemp variant that avoids Windows' broken 0700 ACL."""
    prefix, suffix, directory, output_type = tempfile._sanitize_params(prefix, suffix, dir)
    names = tempfile._get_candidate_names()
    if output_type is bytes:
        names = map(tempfile._os.fsencode, names)
    for _ in range(tempfile.TMP_MAX):
        path = tempfile._os.path.join(directory, prefix + next(names) + suffix)
        try:
            tempfile._os.mkdir(path, 0o777)
        except FileExistsError:
            continue
        return tempfile._os.path.abspath(path)
    raise FileExistsError("unable to create a unique accessible temporary directory")


def pytest_configure(config):
    """Use Windows-accessible temporary directories for pytest fixtures.

    On this host, Python's Windows implementation can make a directory with
    mode 0o700 that the creating process cannot enumerate. pytest normally
    uses that mode for its base directory and every tmp_path directory.
    These paths contain test-only state, so use the normal inherited Windows
    ACL instead while retaining pytest's per-test directory isolation.
    """
    def get_windows_accessible_basetemp(factory):
        if factory._basetemp is None:
            base = Path(tempfile.gettempdir()) / f"pytest-alefrontier-{uuid.uuid4().hex}"
            base.mkdir(parents=True)
            factory._basetemp = base.resolve()
        return factory._basetemp

    _pytest.tmpdir.TempPathFactory.getbasetemp = get_windows_accessible_basetemp
    original_make_numbered_dir = _pytest.pathlib.make_numbered_dir

    def make_windows_accessible_dir(root, prefix, mode=0o700):
        return original_make_numbered_dir(root, prefix, mode=0o777)

    _pytest.pathlib.make_numbered_dir = make_windows_accessible_dir
    _pytest.tmpdir.make_numbered_dir = make_windows_accessible_dir
    tempfile.mkdtemp = _windows_accessible_mkdtemp
    # This is housekeeping only; tmp_path remains isolated per test.
    _pytest.tmpdir.cleanup_dead_symlinks = lambda _root: None


@pytest.fixture(autouse=True)
def isolate_live_automation_state(monkeypatch, tmp_path):
    """테스트가 사용자의 실제 자동화 중지 상태를 읽거나 수정하지 않게 한다."""
    monkeypatch.setenv("ALEFRONTIER_PC_QUEUE", str(tmp_path / "격리된-PC-대기열"))
