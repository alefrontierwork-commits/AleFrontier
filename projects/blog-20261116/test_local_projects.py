import importlib.util
import json
import pathlib
import subprocess
import sys
import types
import unittest


ROOT = pathlib.Path(__file__).parent


def module(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    loaded = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(loaded)
    return loaded


class BlogProjectTests(unittest.TestCase):
    def test_claude_checklist(self):
        data = json.loads((ROOT / "claude/sample.json").read_text(encoding="utf-8"))
        validate = module(ROOT / "claude/checklist.py").validate
        self.assertEqual(validate(data["requirements"], data["checklist"]), 2)
        with self.assertRaisesRegex(ValueError, "missing requirements"):
            validate(data["requirements"], data["checklist"][:1])
        with self.assertRaisesRegex(ValueError, "duplicate"):
            validate(data["requirements"], data["checklist"] * 2)

    def test_claude_review_case(self):
        parse_port = module(ROOT / "claude/review_case.py").parse_port
        self.assertEqual(parse_port("8080"), 8080)
        for value in (True, "0", "65536", " 80", "8.0", "٨٠", None):
            with self.subTest(value=value), self.assertRaises(ValueError):
                parse_port(value)

    def test_nvidia_diagnosis_without_hardware(self):
        diagnose = module(ROOT / "nvidia/diagnose.py").diagnose
        def missing(*args, **kwargs):
            raise FileNotFoundError
        fake_torch = types.SimpleNamespace(__version__="test", cuda=types.SimpleNamespace(is_available=lambda: False))
        result = diagnose(run=missing, torch_module=fake_torch)
        self.assertEqual(result["gpus"], [])
        self.assertFalse(result["torch_cuda_available"])

    def test_nvidia_benchmark_rejects_invalid_inputs(self):
        measure = module(ROOT / "nvidia/benchmark.py").measure
        with self.assertRaises(ValueError):
            measure(None, "cpu", 0, 10)
        with self.assertRaises(ValueError):
            measure(None, "cpu", 10, 0)

    def test_nvidia_benchmark_records_repeats(self):
        measure = module(ROOT / "nvidia/benchmark.py").measure
        fake = types.SimpleNamespace(
            ones=lambda shape, device: object(),
            mm=lambda a, b: object(),
            cuda=types.SimpleNamespace(synchronize=lambda: None),
        )
        result = measure(fake, "cuda", size=2, repeats=3)
        self.assertEqual(result["repeats"], 3)
        self.assertEqual(len(result["samples_ms"]), 3)
        self.assertGreaterEqual(result["median_ms"], 0)

    def test_iam_local_lint(self):
        findings = module(ROOT / "aws/iam_review.py").findings
        policy = json.loads((ROOT / "aws/policy.json").read_text(encoding="utf-8"))
        self.assertEqual(findings(policy), [])
        policy["Statement"][0]["Resource"] = "*"
        self.assertTrue(any("wildcard" in item for item in findings(policy)))
        self.assertTrue(findings({"Version": "2012-10-17", "Statement": [None]}))

    def test_cloudformation_local_structure(self):
        check = module(ROOT / "aws/template_check.py").check
        template = json.loads((ROOT / "aws/template.json").read_text(encoding="utf-8"))
        self.assertEqual(check(template), 1)
        template["Resources"] = {}
        with self.assertRaises(ValueError):
            check(template)
        with self.assertRaises(ValueError):
            check([])


if __name__ == "__main__":
    unittest.main()
