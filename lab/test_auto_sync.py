import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import auto_sync


class SyncSafetyTests(unittest.TestCase):
    def test_text_scope_and_credential_rejection(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "lab").mkdir()
            target = root / "lab" / "example.py"
            target.write_text("print('synthetic')", encoding="utf-8")
            with patch.object(auto_sync, "REPO", root):
                auto_sync.check_file("lab/example.py")
                target.write_text("-----BEGIN PRIVATE KEY-----", encoding="utf-8")
                with self.assertRaises(ValueError):
                    auto_sync.check_file("lab/example.py")
                with self.assertRaises(ValueError):
                    auto_sync.check_file("outside.py")
                target.rename(root / "lab" / "asset.bin")
                with self.assertRaises(ValueError):
                    auto_sync.check_file("lab/asset.bin")

    def test_remote_mismatch_stops_before_staging(self):
        responses = iter([auto_sync.EXPECTED_REMOTE, "main", "", "", "lab/example.py\0", "lab/example.py\0", "token", "different refs/heads/main", "local"])
        with patch.object(auto_sync, "run", side_effect=lambda *a, **k: next(responses)), patch.object(auto_sync, "check_file"):
            with self.assertRaisesRegex(RuntimeError, "Remote changed"):
                auto_sync.main()


if __name__ == "__main__":
    unittest.main()
