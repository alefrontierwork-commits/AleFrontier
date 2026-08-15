"""Encrypt selected AleFrontier data with a Fernet key from the environment."""
import base64
import json
import os
from pathlib import Path
from cryptography.fernet import Fernet


FILES = ("agent_records.json", "scenario_reviews.json", "phi_learning.jsonl", "review_cases.json", "audit.jsonl")


def create_backup(source: str | None = None, target: str | None = None) -> str:
    key = os.getenv("ALEFRONTIER_BACKUP_KEY")
    if not key: raise RuntimeError("ALEFRONTIER_BACKUP_KEY is required")
    root = Path(source or (Path.home() / "AleFrontier")); payload = {}
    for name in FILES:
        path = root / name
        if path.exists(): payload[name] = path.read_text(encoding="utf-8")
    encrypted = Fernet(key.encode()).encrypt(json.dumps(payload, ensure_ascii=False).encode())
    out = Path(target or (root / "backup" / "alefrontier-backup.enc")); out.parent.mkdir(parents=True, exist_ok=True); out.write_bytes(encrypted)
    return str(out)


def restore_backup(backup: str, target: str, key: str | None = None) -> None:
    secret = key or os.getenv("ALEFRONTIER_BACKUP_KEY")
    if not secret:
        raise RuntimeError("ALEFRONTIER_BACKUP_KEY is required")
    payload = json.loads(Fernet(secret.encode()).decrypt(Path(backup).read_bytes()))
    root = Path(target)
    root.mkdir(parents=True, exist_ok=True)
    for name, contents in payload.items():
        (root / name).write_text(contents, encoding="utf-8")


def generate_key() -> str:
    return Fernet.generate_key().decode()
