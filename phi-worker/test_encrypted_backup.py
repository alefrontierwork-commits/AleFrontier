import json

from cryptography.fernet import Fernet

from encrypted_backup import FILES, create_backup, restore_backup


def test_encrypted_backup_requires_key(tmp_path, monkeypatch):
    monkeypatch.delenv("ALEFRONTIER_BACKUP_KEY", raising=False)
    try:
        create_backup(str(tmp_path), str(tmp_path / "backup.enc"))
    except RuntimeError as exc:
        assert "BACKUP_KEY" in str(exc)
    else:
        raise AssertionError("backup key must be required")


def test_encrypted_backup_round_trip(tmp_path, monkeypatch):
    source = tmp_path / "source"
    restored = tmp_path / "restored"
    source.mkdir()
    originals = {name: f"sample:{name}" for name in FILES}
    for name, contents in originals.items():
        (source / name).write_text(contents, encoding="utf-8")
    key = Fernet.generate_key().decode()
    monkeypatch.setenv("ALEFRONTIER_BACKUP_KEY", key)

    backup = create_backup(str(source), str(tmp_path / "backup.enc"))
    restore_backup(backup, str(restored))

    assert {name: (restored / name).read_text(encoding="utf-8") for name in FILES} == originals
    assert json.loads(Fernet(key.encode()).decrypt((tmp_path / "backup.enc").read_bytes())) == originals
