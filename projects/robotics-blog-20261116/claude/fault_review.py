"""Run three synthetic fault cases against the local safety controller."""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from robot_core import SafetyController


def run_cases():
    controller = SafetyController()
    results = {
        "stale_command": controller.command(0.4, 0.4, 0.6, 2.0) == (0.0, 0.0),
        "near_obstacle": controller.command(0.4, 0.4, 0.0, 0.3) == (0.0, 0.0),
        "estop_latched": controller.command(0.4, 0.4, 0.0, 2.0, estop=True) == (0.0, 0.0)
        and controller.command(0.4, 0.4, 0.0, 2.0) == (0.0, 0.0),
    }
    return results


if __name__ == "__main__":
    results = run_cases()
    for name, passed in results.items():
        print(f"{name}: {'PASS' if passed else 'FAIL'}")
    raise SystemExit(not all(results.values()))
