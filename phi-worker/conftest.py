"""운영 자료와 테스트 자료를 분리하는 공통 pytest 설정."""

import tempfile
from pathlib import Path

import pytest


def pytest_configure(config):
    """기본 pytest 임시 폴더(pytest-of-<user>)의 ACL이 깨진 경우를 우회한다.

    이 폴더는 원인 미상으로 권한이 손상되어(관리자 icacls/takeown도 실패)
    tmp_path 픽스처가 전체 테스트에서 PermissionError로 죽는 사례가 있었다
    (2026-08-21). --basetemp를 명시하지 않았다면 별도 폴더로 우회한다.
    """
    if config.option.basetemp is None:
        config.option.basetemp = Path(tempfile.gettempdir()) / "pytest-alefrontier"


@pytest.fixture(autouse=True)
def isolate_live_automation_state(monkeypatch, tmp_path):
    """테스트가 사용자의 실제 자동화 중지 상태를 읽거나 수정하지 않게 한다."""
    monkeypatch.setenv("ALEFRONTIER_PC_QUEUE", str(tmp_path / "격리된-PC-대기열"))
