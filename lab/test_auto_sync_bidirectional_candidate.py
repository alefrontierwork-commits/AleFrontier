import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import auto_sync_bidirectional_candidate as candidate


def git(repo, *args):
    return subprocess.run(
        ["git", "-C", str(repo), *args], check=True, capture_output=True, text=True
    ).stdout.strip()


class CandidateSyncTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.remote = self.root / "remote.git"
        subprocess.run(["git", "init", "--bare", "--initial-branch=main", str(self.remote)], check=True, capture_output=True)
        self.sender = self.root / "sender"
        subprocess.run(["git", "clone", str(self.remote), str(self.sender)], check=True, capture_output=True)
        git(self.sender, "config", "user.name", "Test")
        git(self.sender, "config", "user.email", "test@example.invalid")
        (self.sender / "lab").mkdir()
        (self.sender / "lab" / "base.txt").write_text("base\n", encoding="utf-8")
        git(self.sender, "add", "lab/base.txt")
        git(self.sender, "commit", "-m", "base")
        git(self.sender, "push", "origin", "main")
        self.receiver = self.root / "receiver"
        subprocess.run(["git", "clone", str(self.remote), str(self.receiver)], check=True, capture_output=True)
        git(self.receiver, "config", "user.name", "Test")
        git(self.receiver, "config", "user.email", "test@example.invalid")
        self.real_run = candidate.run

    def tearDown(self):
        self.temp.cleanup()

    def sync(self):
        def fake_run(*args, **kwargs):
            if args[0] == "gh":
                return "test-token"
            if args[0] == "powershell":
                return "recorded"
            return self.real_run(*args, **kwargs)

        with patch.object(candidate, "REPO", self.receiver), patch.object(candidate, "EXPECTED_REMOTE", str(self.remote)), patch.object(candidate, "run", side_effect=fake_run):
            return candidate.main()

    def advance_remote(self):
        (self.sender / "lab" / "remote.txt").write_text("remote\n", encoding="utf-8")
        git(self.sender, "add", "lab/remote.txt")
        git(self.sender, "commit", "-m", "remote")
        git(self.sender, "push", "origin", "main")

    def test_clean_checkout_receives_remote_change(self):
        self.advance_remote()
        self.assertEqual(self.sync(), 0)
        self.assertEqual((self.receiver / "lab" / "remote.txt").read_text(), "remote\n")
        self.assertEqual(git(self.receiver, "rev-parse", "HEAD"), git(self.sender, "rev-parse", "HEAD"))

    def test_local_change_and_remote_change_stop_without_staging(self):
        self.advance_remote()
        target = self.receiver / "lab" / "base.txt"
        target.write_text("local\n", encoding="utf-8")
        with self.assertRaisesRegex(RuntimeError, "Remote changed"):
            self.sync()
        self.assertEqual(target.read_text(), "local\n")
        self.assertEqual(git(self.receiver, "diff", "--cached", "--name-only"), "")
        self.assertFalse((self.receiver / "lab" / "remote.txt").exists())

    def test_untracked_outside_scope_stops_receive(self):
        self.advance_remote()
        (self.receiver / "private.txt").write_text("preserve\n", encoding="utf-8")
        with self.assertRaisesRegex(RuntimeError, "outside the sync scope"):
            self.sync()
        self.assertEqual((self.receiver / "private.txt").read_text(), "preserve\n")
        self.assertFalse((self.receiver / "lab" / "remote.txt").exists())

    def test_staged_changes_stop_receive(self):
        (self.receiver / "lab" / "base.txt").write_text("staged\n", encoding="utf-8")
        git(self.receiver, "add", "lab/base.txt")
        with self.assertRaisesRegex(RuntimeError, "Staged changes"):
            self.sync()
        self.assertEqual(git(self.receiver, "diff", "--cached", "--name-only"), "lab/base.txt")

    def test_allowed_change_with_outside_file_stops_before_staging(self):
        (self.receiver / "lab" / "new.txt").write_text("allowed\n", encoding="utf-8")
        (self.receiver / "private.txt").write_text("preserve\n", encoding="utf-8")
        with self.assertRaisesRegex(RuntimeError, "outside the sync scope"):
            self.sync()
        self.assertEqual(git(self.receiver, "diff", "--cached", "--name-only"), "")
        self.assertEqual((self.receiver / "private.txt").read_text(), "preserve\n")

    def test_deleted_tracked_file_is_preserved_and_stops(self):
        (self.receiver / "lab" / "base.txt").unlink()
        with self.assertRaisesRegex(RuntimeError, "Deleted files"):
            self.sync()
        self.assertFalse((self.receiver / "lab" / "base.txt").exists())

    def test_clean_local_commit_ahead_is_not_overwritten_or_pushed(self):
        (self.receiver / "lab" / "base.txt").write_text("local commit\n", encoding="utf-8")
        git(self.receiver, "add", "lab/base.txt")
        git(self.receiver, "commit", "-m", "local")
        before = git(self.receiver, "rev-parse", "HEAD")
        with self.assertRaises(RuntimeError):
            self.sync()
        self.assertEqual(git(self.receiver, "rev-parse", "HEAD"), before)
        self.assertNotEqual(git(self.sender, "rev-parse", "HEAD"), before)

    def test_allowed_local_file_is_sent(self):
        (self.receiver / "lab" / "new.txt").write_text("local\n", encoding="utf-8")
        self.assertEqual(self.sync(), 0)
        git(self.sender, "fetch", "origin", "main")
        self.assertEqual(git(self.sender, "show", "FETCH_HEAD:lab/new.txt"), "local")

    def test_overlapping_sync_stops_before_git(self):
        with patch.object(candidate.msvcrt, "locking", side_effect=OSError("locked")), patch.object(candidate, "sync_once") as sync_once:
            with self.assertRaisesRegex(RuntimeError, "Another lab sync"):
                candidate.main()
        sync_once.assert_not_called()

    def test_secret_added_after_initial_check_is_not_pushed(self):
        target = self.receiver / "lab" / "new.txt"
        target.write_text("safe\n", encoding="utf-8")
        before = git(self.receiver, "rev-parse", "HEAD")
        original_check = candidate.check_file

        def change_after_check(path):
            original_check(path)
            target.write_text("-----BEGIN PRIVATE KEY-----\n", encoding="utf-8")

        with patch.object(candidate, "check_file", side_effect=change_after_check):
            with self.assertRaisesRegex(ValueError, "staged credential"):
                self.sync()
        self.assertEqual(git(self.receiver, "rev-parse", "HEAD"), before)
        self.assertEqual(git(self.sender, "rev-parse", "HEAD"), before)
        self.assertTrue(target.exists())


if __name__ == "__main__":
    unittest.main()
