"""Minimal, content-free operational audit events for AleFrontier."""

import json
import os
import threading
from datetime import UTC, datetime
from pathlib import Path


_LOCK = threading.Lock()


def _log_path(component):
    directory = Path(os.getenv("ALEFRONTIER_LOG_DIR", Path(__file__).with_name("logs")))
    directory.mkdir(parents=True, exist_ok=True)
    return directory / f"{component}.jsonl"


def record(component, event, **fields):
    """Append metadata only; never pass request text, headers, tokens, or summaries."""
    payload = {
        "timestamp": datetime.now(UTC).isoformat(),
        "component": component,
        "event": event,
        **{key: value for key, value in fields.items() if value is not None},
    }
    with _LOCK, _log_path(component).open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(payload, separators=(",", ":")) + "\n")

