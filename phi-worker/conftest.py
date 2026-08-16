"""운영 자료와 테스트 자료를 분리하는 공통 pytest 설정."""

import pytest


@pytest.fixture(autouse=True)
def isolate_live_automation_state(monkeypatch, tmp_path):
    """테스트가 사용자의 실제 자동화 중지 상태를 읽거나 수정하지 않게 한다."""
    monkeypatch.setenv("ALEFRONTIER_PC_QUEUE", str(tmp_path / "격리된-PC-대기열"))
