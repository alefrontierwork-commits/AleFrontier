"""Launch the AleFrontier desktop client with user-scoped settings.

This wrapper is intended for a logon scheduled task.  It keeps the Router
token in the process environment only and never writes it to arguments,
stdout, or log files.
"""

import os
from pathlib import Path


def main():
    token = os.getenv("ROUTER_API_TOKEN")
    if not token:
        raise RuntimeError("ROUTER_API_TOKEN is not available to the logon task")
    os.environ.setdefault("ALEFRONTIER_ROUTER_URL", "https://100.97.15.106:8080/analyze")
    worker_dir = Path(__file__).parent
    candidates = (
        worker_dir / "certs-v3" / "ca" / "ca.cert.pem",  # laptop Router
        worker_dir / "certs-v4" / "qwen" / "ca.cert.pem",  # Qwen PC copy
    )
    default_ca = next((path for path in candidates if path.is_file()), candidates[0])
    os.environ.setdefault("ALEFRONTIER_ROUTER_CA", str(default_ca))
    from alefrontier_client import AleFrontierClient
    AleFrontierClient().mainloop()


if __name__ == "__main__":
    main()
