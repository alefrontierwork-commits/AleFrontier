import importlib.util
import json
import math
import pathlib
import sys
import tempfile
import types
import unittest


ROOT = pathlib.Path(__file__).parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "aws"))
from robot_core import Pose, SafetyController, step


def load(relative):
    path = ROOT / relative
    spec = importlib.util.spec_from_file_location(path.stem, path)
    loaded = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(loaded)
    return loaded


class RoboticsTests(unittest.TestCase):
    def test_straight_and_turn(self):
        straight = step(Pose(), 0.5, 0.5, 0.4, 2.0)
        self.assertAlmostEqual(straight.x_m, 1.0)
        self.assertAlmostEqual(straight.y_m, 0.0)
        turn = step(Pose(), -0.2, 0.2, 0.4, 1.0)
        self.assertAlmostEqual(turn.heading_rad, 1.0)

    def test_invalid_kinematics(self):
        with self.assertRaises(ValueError):
            step(Pose(), 0.1, 0.1, 0, 1)
        with self.assertRaises(ValueError):
            step(Pose(), math.nan, 0.1, 0.4, 1)

    def test_safety_latch_timeout_and_obstacle(self):
        controller = SafetyController()
        self.assertEqual(controller.command(1.5, -1.5, 0, 2), (1.0, -1.0))
        self.assertEqual(controller.command(0.3, 0.3, 0.6, 2), (0.0, 0.0))
        self.assertEqual(controller.command(0.3, 0.3, 0, 0.3), (0.0, 0.0))
        self.assertEqual(controller.command(0.3, 0.3, 0, 2, estop=True), (0.0, 0.0))
        self.assertEqual(controller.command(0.3, 0.3, 0, 2), (0.0, 0.0))
        self.assertFalse(controller.reset_estop(0.2))
        self.assertTrue(controller.reset_estop(2.0))
        self.assertEqual(controller.command(0.3, 0.3, 0, 2), (0.3, 0.3))

    def test_claude_checklist_and_faults(self):
        data = json.loads((ROOT / "claude/requirements.json").read_text(encoding="utf-8"))
        validate = load("claude/checklist.py").validate
        self.assertEqual(validate(data), 4)
        data["checklist"].pop()
        with self.assertRaises(ValueError):
            validate(data)
        self.assertTrue(all(load("claude/fault_review.py").run_cases().values()))

    def test_nvidia_readiness_unknown_and_known(self):
        assess = load("nvidia/isaac_readiness.py").assess
        self.assertIsNone(assess(None, None)["ram_floor_met"])
        self.assertFalse(assess(None, None)["gpu_query_succeeded"])
        result = assess(64, [{"name": "synthetic", "driver": "synthetic", "vram_mib": 16384}])
        self.assertTrue(result["ram_floor_met"])
        self.assertTrue(result["cards"][0]["vram_floor_met"])

    def test_ros_message_subset(self):
        data = json.loads((ROOT / "nvidia/ros_messages.json").read_text(encoding="utf-8"))
        validate = load("nvidia/ros_contract.py").validate
        self.assertTrue(validate(data))
        data["cmd_vel"]["linear"]["x"] = True
        with self.assertRaises(ValueError):
            validate(data)

    def test_telemetry_and_replay(self):
        telemetry = load("aws/telemetry.py")
        replay = load("aws/replay_queue.py")
        event = json.loads((ROOT / "aws/telemetry_sample.json").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "events.jsonl"
            telemetry.append_event(path, event)
            self.assertEqual(len(replay.unique_events(path.read_text(encoding="utf-8").splitlines())), 1)
        lines = (ROOT / "aws/replay_sample.jsonl").read_text(encoding="utf-8").splitlines()
        self.assertEqual(len(replay.unique_events(lines)), 2)
        conflicting = dict(event, x_m=9.0)
        with self.assertRaisesRegex(ValueError, "conflicting payload"):
            replay.unique_events([json.dumps(event), json.dumps(conflicting)])
        with self.assertRaises(ValueError):
            telemetry.validate(dict(event, obstacle_m=-1))


if __name__ == "__main__":
    unittest.main()
