import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from workflow_checker import validate, checklist

ROOT = Path(__file__).parent


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.valid = json.loads((ROOT / "workflow_template.json").read_text())

    def test_template(self):
        self.assertEqual(validate(self.valid), [])
        self.assertIn("Confirm: Use only", checklist(self.valid))

    def test_wrong_types_and_empty_values(self):
        for field in self.valid:
            for value in (None, 1, {}, "", " ", [], [""], [5]):
                sample = copy.deepcopy(self.valid)
                sample[field] = value
                self.assertTrue(validate(sample), (field, value))

    def test_list_fields_reject_strings(self):
        for field in ("source_facts", "review_rules"):
            sample = dict(self.valid, **{field: "not a list"})
            self.assertTrue(validate(sample))

    def test_cli_does_not_overwrite(self):
        with tempfile.TemporaryDirectory() as folder:
            source, target = Path(folder) / "in.json", Path(folder) / "out.md"
            source.write_text(json.dumps(self.valid))
            command = [sys.executable, str(ROOT / "workflow_checker.py"), str(source)]
            first = subprocess.run(command + [str(target)], capture_output=True)
            self.assertEqual(first.returncode, 0, first.stderr)
            original = target.read_bytes()
            self.assertNotEqual(subprocess.run(command + [str(target)], capture_output=True).returncode, 0)
            self.assertEqual(target.read_bytes(), original)
            self.assertNotEqual(subprocess.run(command + [str(source)], capture_output=True).returncode, 0)
            self.assertEqual(json.loads(source.read_text()), self.valid)

    def test_invalid_json_creates_no_output(self):
        with tempfile.TemporaryDirectory() as folder:
            source, target = Path(folder) / "in.json", Path(folder) / "out.md"
            source.write_text("{broken")
            run = subprocess.run([sys.executable, str(ROOT / "workflow_checker.py"), str(source), str(target)], capture_output=True)
            self.assertNotEqual(run.returncode, 0)
            self.assertFalse(target.exists())


if __name__ == "__main__":
    unittest.main()
