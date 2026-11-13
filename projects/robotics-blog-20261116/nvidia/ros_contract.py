"""Validate a small JSON subset of ROS 2 cmd_vel and odom messages."""

import json
import math
import pathlib
import sys


def finite_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def get_nested(value, *keys):
    for key in keys:
        if not isinstance(value, dict):
            return None
        value = value.get(key)
    return value


def validate(payload):
    if not isinstance(payload, dict):
        raise ValueError("payload must be an object")
    cmd = payload.get("cmd_vel")
    odom = payload.get("odom")
    if not isinstance(cmd, dict) or not isinstance(odom, dict):
        raise ValueError("cmd_vel and odom must be objects")
    for path, value in {
        "cmd_vel.linear.x": get_nested(cmd, "linear", "x"),
        "cmd_vel.angular.z": get_nested(cmd, "angular", "z"),
        "odom.pose.pose.position.x": get_nested(odom, "pose", "pose", "position", "x"),
        "odom.pose.pose.position.y": get_nested(odom, "pose", "pose", "position", "y"),
    }.items():
        if not finite_number(value):
            raise ValueError(f"invalid {path}")
    return True


if __name__ == "__main__":
    payload = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    validate(payload)
    print("synthetic ROS 2 message subset passed; no ROS 2 or Isaac Sim bridge was run")
