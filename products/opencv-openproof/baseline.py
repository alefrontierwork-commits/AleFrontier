"""
baseline.py -- B0: naive single-best-frame baseline.

Picks the sharpest available frame, runs basic OpenCV color/shape
thresholding to look for exit-sign / door / corridor-ROI candidates, and
emits RELEASE if all three are found in that one frame. It does NOT check
occlusion severity, multi-frame consistency, multi-viewpoint agreement, or
contradictions -- that's the whole point of the comparison with OpenProof.
"""
import cv2
import numpy as np

from scene_generator import SIGN_COLOR, DOOR_COLOR, FLOOR_COLOR


def _sharpness(gray):
    return cv2.Laplacian(gray, cv2.CV_64F).var()


def _color_mask_area(img, bgr, tol=25):
    lower = np.clip(np.array(bgr) - tol, 0, 255)
    upper = np.clip(np.array(bgr) + tol, 0, 255)
    mask = cv2.inRange(img, lower, upper)
    return mask, cv2.countNonZero(mask)


def _has_candidate(img, color, min_area=400):
    mask, area = _color_mask_area(img, color)
    if area < min_area:
        return False
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    return any(cv2.contourArea(c) >= min_area for c in contours)


def pick_best_frame(frames):
    best, best_score = None, -1.0
    for f in frames:
        gray = cv2.cvtColor(f["image"], cv2.COLOR_BGR2GRAY)
        score = _sharpness(gray)
        if score > best_score:
            best_score, best = score, f
    return best


def run_baseline(frames):
    """Returns 'RELEASE' or 'NO_RELEASE'."""
    if not frames:
        return "NO_RELEASE"
    best = pick_best_frame(frames)
    img = best["image"]
    has_sign = _has_candidate(img, SIGN_COLOR)
    has_door = _has_candidate(img, DOOR_COLOR)
    has_corridor = _has_candidate(img, FLOOR_COLOR, min_area=800)
    if has_sign and has_door and has_corridor:
        return "RELEASE"
    return "NO_RELEASE"
