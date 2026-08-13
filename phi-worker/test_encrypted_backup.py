from encrypted_backup import create_backup


def test_encrypted_backup_requires_key(tmp_path, monkeypatch):
    monkeypatch.delenv("ALEFRONTIER_BACKUP_KEY", raising=False)
    try:
        create_backup(str(tmp_path), str(tmp_path / "backup.enc"))
    except RuntimeError as exc:
        assert "BACKUP_KEY" in str(exc)
    else:
        raise AssertionError("backup key must be required")
