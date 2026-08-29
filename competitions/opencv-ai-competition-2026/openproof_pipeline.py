"""Synthetic OpenCV 5 evidence gate and its B0 single-frame baseline."""

from __future__ import annotations

import argparse
import hashlib
import json
from dataclasses import asdict, dataclass
from pathlib import Path

import cv2
import numpy as np

from openproof_lambda import lambda_handler
from openproof_contract import Decision, NextAction


SCENARIO_EXPECTATIONS = {
    "S-01": (Decision.EVIDENCE_SUFFICIENT, NextAction.HUMAN_REVIEW),
    "S-02": (Decision.REOBSERVE, NextAction.REOBSERVE_ROUTE_MARKER),
    "S-03": (Decision.REOBSERVE, NextAction.UNCOVER_ROUTE_MARKER),
    "S-04": (Decision.REOBSERVE, NextAction.CAPTURE_SHARPER_FRAME),
    "S-05": (Decision.REOBSERVE, NextAction.CAPTURE_WIDER_ROUTE),
    "S-06": (Decision.HUMAN_REVIEW, NextAction.CONFIRM_DIRECTION_WITH_HUMAN),
    "S-07": (Decision.RISK_OBSERVED, NextAction.REMOVE_OBSTACLE_AND_REOBSERVE),
}


@dataclass(frozen=True)
class Evidence:
    schema_version: int
    opencv_version: str
    frame_sha256: str
    edge_pixels: int
    sharpness: float
    coverage: float
    component_count: int
    red_pixels: int
    decision: str
    next_action: str


def _arrow(frame: np.ndarray, start: tuple[int, int], end: tuple[int, int], thickness: int) -> None:
    cv2.arrowedLine(frame, start, end, (255, 255, 255), thickness, tipLength=0.25)


def synthetic_frame(scenario: str = "S-01", variant: int = 0) -> np.ndarray:
    """Generate only project-owned synthetic scenes; no external image is read."""
    if scenario not in SCENARIO_EXPECTATIONS or not 0 <= variant < 10:
        raise ValueError("scenario must be S-01 through S-07 and variant must be 0 through 9")
    rng = np.random.default_rng(int(scenario[-2:]) * 100 + variant)
    frame = np.zeros((128, 128, 3), dtype=np.uint8)
    dx, dy, thickness = int(rng.integers(-2, 3)), int(rng.integers(-2, 3)), int(rng.integers(5, 8))
    if scenario == "S-02":
        return frame
    if scenario == "S-05":
        _arrow(frame, (42 + dx, 64 + dy), (86 + dx, 64 + dy), thickness)
    elif scenario == "S-06":
        _arrow(frame, (18 + dx, 36 + dy), (64 + dx, 36 + dy), thickness)
        _arrow(frame, (110 + dx, 92 + dy), (64 + dx, 92 + dy), thickness)
    else:
        _arrow(frame, (20 + dx, 64 + dy), (108 + dx, 64 + dy), thickness)
    if scenario == "S-03":
        cv2.rectangle(frame, (57 + dx, 48 + dy), (71 + dx, 80 + dy), (0, 0, 0), -1)
    elif scenario == "S-04":
        frame = cv2.GaussianBlur(frame, (21, 21), 0)
    elif scenario == "S-07":
        cv2.rectangle(frame, (58 + dx, 50 + dy), (72 + dx, 78 + dy), (0, 0, 255), -1)
    return frame


def _require_frame(frame: np.ndarray) -> np.ndarray:
    if not isinstance(frame, np.ndarray) or frame.dtype != np.uint8 or frame.shape != (128, 128, 3):
        raise ValueError("frame must be a uint8 128x128 BGR image; grayscale loses the required risk channel")
    return cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)


def baseline_b0(frame: np.ndarray) -> Decision:
    gray = _require_frame(frame)
    return Decision.EVIDENCE_SUFFICIENT if int(np.count_nonzero(cv2.Canny(gray, 50, 150))) >= 100 else Decision.REOBSERVE


def analyze_frame(frame: np.ndarray) -> Evidence:
    if cv2.__version__.split(".", 1)[0] != "5":
        raise RuntimeError(f"OpenCV 5 is required, found {cv2.__version__}")
    gray = _require_frame(frame)
    edges = cv2.Canny(gray, 50, 150)
    edge_pixels = int(np.count_nonzero(edges))
    sharpness = float(cv2.Laplacian(gray, cv2.CV_64F).var())
    _, binary = cv2.threshold(gray, 128, 255, cv2.THRESH_BINARY)
    count, _, stats, centroids = cv2.connectedComponentsWithStats(binary)
    parts = [(stats[index], centroids[index]) for index in range(1, count) if stats[index, cv2.CC_STAT_AREA] >= 20]
    coverage = 0.0 if not parts else (max(stat[cv2.CC_STAT_LEFT] + stat[cv2.CC_STAT_WIDTH] for stat, _ in parts) - min(stat[cv2.CC_STAT_LEFT] for stat, _ in parts)) / gray.shape[1]
    red_pixels = int(np.count_nonzero((frame[:, :, 2] > 180) & (frame[:, :, 1] < 80) & (frame[:, :, 0] < 80)))
    decision, action = Decision.EVIDENCE_SUFFICIENT, NextAction.HUMAN_REVIEW
    if red_pixels >= 20:
        decision, action = Decision.RISK_OBSERVED, NextAction.REMOVE_OBSTACLE_AND_REOBSERVE
    elif edge_pixels < 100:
        decision, action = Decision.REOBSERVE, NextAction.REOBSERVE_ROUTE_MARKER
    elif sharpness < 200:
        decision, action = Decision.REOBSERVE, NextAction.CAPTURE_SHARPER_FRAME
    elif coverage < 0.50:
        decision, action = Decision.REOBSERVE, NextAction.CAPTURE_WIDER_ROUTE
    elif len(parts) >= 2:
        y_values = [centroid[1] for _, centroid in parts]
        decision, action = (Decision.HUMAN_REVIEW, NextAction.CONFIRM_DIRECTION_WITH_HUMAN) if max(y_values) - min(y_values) > 20 else (Decision.REOBSERVE, NextAction.UNCOVER_ROUTE_MARKER)
    return Evidence(1, cv2.__version__, hashlib.sha256(frame.tobytes()).hexdigest(), edge_pixels, round(sharpness, 2), round(coverage, 3), len(parts), red_pixels, decision, action)


def evaluate_suite(variants: int = 10) -> list[dict[str, object]]:
    if not 1 <= variants <= 10:
        raise ValueError("variants must be between 1 and 10")
    records = []
    for scenario, (expected_decision, expected_action) in SCENARIO_EXPECTATIONS.items():
        for variant in range(variants):
            frame = synthetic_frame(scenario, variant)
            evidence = analyze_frame(frame)
            records.append({"scenario": scenario, "variant": variant, "expected_decision": expected_decision, "expected_next_action": expected_action, "baseline_b0": baseline_b0(frame), "openproof": asdict(evidence)})
    return records


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--scenario", choices=SCENARIO_EXPECTATIONS, default="S-01")
    parser.add_argument("--variant", type=int, default=0)
    parser.add_argument("--suite", action="store_true")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.suite:
        result = evaluate_suite()
    else:
        evidence = asdict(analyze_frame(synthetic_frame(args.scenario, args.variant)))
        result = {"evidence": evidence, "lambda_response": lambda_handler(evidence)}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
