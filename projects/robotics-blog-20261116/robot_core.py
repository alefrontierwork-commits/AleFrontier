"""Small, offline differential-drive robot model shared by the blog exercises."""

import math
from dataclasses import dataclass


@dataclass(frozen=True)
class Pose:
    x_m: float = 0.0
    y_m: float = 0.0
    heading_rad: float = 0.0


def step(pose: Pose, left_mps: float, right_mps: float, wheelbase_m: float, dt_s: float) -> Pose:
    values = (left_mps, right_mps, wheelbase_m, dt_s, pose.x_m, pose.y_m, pose.heading_rad)
    if not all(math.isfinite(value) for value in values) or wheelbase_m <= 0 or dt_s < 0:
        raise ValueError("finite wheel speeds, positive wheelbase and nonnegative dt are required")
    speed = (left_mps + right_mps) / 2
    angular_speed = (right_mps - left_mps) / wheelbase_m
    middle_heading = pose.heading_rad + angular_speed * dt_s / 2
    return Pose(
        pose.x_m + speed * math.cos(middle_heading) * dt_s,
        pose.y_m + speed * math.sin(middle_heading) * dt_s,
        pose.heading_rad + angular_speed * dt_s,
    )


class SafetyController:
    def __init__(self, max_speed_mps=1.0, timeout_s=0.5, stop_distance_m=0.4):
        if min(max_speed_mps, timeout_s, stop_distance_m) <= 0:
            raise ValueError("safety limits must be positive")
        self.max_speed_mps = max_speed_mps
        self.timeout_s = timeout_s
        self.stop_distance_m = stop_distance_m
        self.estop_latched = False

    def command(self, left_mps, right_mps, age_s, obstacle_m, estop=False):
        values = (left_mps, right_mps, age_s, obstacle_m)
        if not all(math.isfinite(value) for value in values) or age_s < 0 or obstacle_m < 0:
            raise ValueError("command values must be finite and nonnegative where required")
        if estop:
            self.estop_latched = True
        if self.estop_latched or age_s > self.timeout_s or obstacle_m < self.stop_distance_m:
            return (0.0, 0.0)
        limit = self.max_speed_mps
        return (max(-limit, min(limit, left_mps)), max(-limit, min(limit, right_mps)))

    def reset_estop(self, obstacle_m, left_mps=0.0, right_mps=0.0):
        if not math.isfinite(obstacle_m) or obstacle_m < self.stop_distance_m or left_mps != 0 or right_mps != 0:
            return False
        self.estop_latched = False
        return True
