"""
scene_generator.py -- synthetic evacuation-route scene generator for OpenProof.

Generates scenarios S-01..S-07 (10 variants each = 70 cases) using ONLY OpenCV
drawing primitives (rectangles/text/noise/blur/affine transforms) -- no
external images, models, or datasets, and no real customer data.

Each case produces:
  - a list of "frames" (dicts: image, viewpoint, t) representing an observed
    sequence across one or two camera viewpoints ("approach", "close",
    "opposite")
  - a ground-truth record (never passed into baseline.py / evidence_gate.py)
    used only by runner.py for scoring metrics.

Layout constants below are fixed SYSTEM DESIGN constants (not per-case ground
truth): where the sign/door/corridor ROI are expected to be for a given
viewpoint. The evidence gate is allowed to know these (they describe the
camera rig / mounting, not the answer key).
"""
import numpy as np
import cv2

W, H = 600, 400

# Expected bounding boxes per viewpoint (design constants, not GT labels).
LAYOUT = {
    "approach": {
        "sign_bbox": (250, 30, 100, 40),      # x, y, w, h
        "door_bbox": (200, 80, 200, 220),
        "corridor_roi": (50, 300, 500, 90),
    },
    "close": {
        "sign_bbox": (150, 40, 300, 160),
        "door_bbox": (60, 210, 480, 160),
        "corridor_roi": (30, 340, 540, 50),
    },
    "opposite": {
        "sign_bbox": (250, 30, 100, 40),
        "door_bbox": (200, 80, 200, 220),
        "corridor_roi": (50, 300, 500, 90),
    },
}

SIGN_COLOR = (60, 200, 60)      # BGR green
DOOR_COLOR = (40, 90, 140)      # BGR brown
FLOOR_COLOR = (150, 150, 150)   # BGR gray
OCCLUDER_COLOR = (30, 30, 30)   # near-black opaque box (person/cart)
HAZARD_COLOR = (0, 0, 200)      # BGR red -- "large occluding object" in ROI


def _rng(seed):
    return np.random.RandomState(seed)


def _draw_base(viewpoint, rng, brightness=1.0, jitter=2):
    img = np.full((H, W, 3), 210, dtype=np.uint8)
    lay = LAYOUT[viewpoint]

    jx, jy = int(rng.randint(-jitter, jitter + 1)), int(rng.randint(-jitter, jitter + 1))

    def jb(bbox):
        x, y, w, h = bbox
        return (x + jx, y + jy, w, h)

    sx, sy, sw, sh = jb(lay["sign_bbox"])
    cv2.rectangle(img, (sx, sy), (sx + sw, sy + sh), SIGN_COLOR, -1)
    cv2.putText(img, "EXIT", (sx + max(2, sw // 8), sy + sh - max(4, sh // 4)),
                cv2.FONT_HERSHEY_SIMPLEX, sh / 60.0, (255, 255, 255), 2, cv2.LINE_AA)

    dx, dy, dw, dh = jb(lay["door_bbox"])
    cv2.rectangle(img, (dx, dy), (dx + dw, dy + dh), DOOR_COLOR, -1)

    rx, ry, rw, rh = jb(lay["corridor_roi"])
    cv2.rectangle(img, (rx, ry), (rx + rw, ry + rh), FLOOR_COLOR, -1)

    img = np.clip(img.astype(np.float32) * brightness, 0, 255).astype(np.uint8)
    return img


def _add_noise(img, rng, sigma=3.0):
    noise = rng.normal(0, sigma, img.shape).astype(np.float32)
    return np.clip(img.astype(np.float32) + noise, 0, 255).astype(np.uint8)


def _occlude(img, bbox, frac, color=OCCLUDER_COLOR):
    """Cover `frac` fraction of bbox area with an occluding rectangle."""
    x, y, w, h = bbox
    if frac <= 0:
        return img
    ow = int(w * min(frac, 1.0) ** 0.5)
    oh = int(h * min(frac, 1.0) ** 0.5)
    ox = x + (w - ow) // 2
    oy = y + (h - oh) // 2
    cv2.rectangle(img, (ox, oy), (ox + ow, oy + oh), color, -1)
    return img


def _hazard_in_roi(img, viewpoint, frac=0.45):
    rx, ry, rw, rh = LAYOUT[viewpoint]["corridor_roi"]
    hw, hh = int(rw * frac), int(rh * 0.9)
    hx = rx + (rw - hw) // 2
    hy = ry + (rh - hh) // 2
    cv2.rectangle(img, (hx, hy), (hx + hw, hy + hh), HAZARD_COLOR, -1)
    return img


def _blur(img, ksize):
    if ksize <= 1:
        return img
    if ksize % 2 == 0:
        ksize += 1
    return cv2.GaussianBlur(img, (ksize, ksize), 0)


def _frame(viewpoint, t, image):
    return {"viewpoint": viewpoint, "t": t, "image": image}


def _mk_good_sequence(viewpoint, rng, n=3, t0=0, brightness=1.0, blur_k=1, noise=2.0):
    frames = []
    for i in range(n):
        img = _draw_base(viewpoint, rng, brightness=brightness)
        img = _blur(img, blur_k)
        img = _add_noise(img, rng, sigma=noise)
        frames.append(_frame(viewpoint, t0 + i, img))
    return frames


def generate_case(scenario_id, seed):
    """
    Returns (frames, gt) where gt is ONLY for scoring, never fed to the
    analysis path. gt includes:
      expected_needs_reobserve, expected_final_set (allowed final states),
      optimal_viewpoint_request (or None), recoverable (bool or None),
      description
    """
    rng = _rng(seed)
    variant = seed % 10

    if scenario_id == "S-01":
        frames = _mk_good_sequence("approach", rng, n=3, t0=0)
        frames += _mk_good_sequence("close", rng, n=3, t0=3)
        gt = dict(expected_needs_reobserve=False,
                  expected_final_set={"EVIDENCE_SUFFICIENT"},
                  optimal_viewpoint_request=None, recoverable=None,
                  description="normal, both viewpoints good")

    elif scenario_id == "S-02":
        frames = _mk_good_sequence("approach", rng, n=3, t0=0)
        close = _mk_good_sequence("close", rng, n=3, t0=3)
        occ_frac = 0.5 + 0.05 * (variant % 5)  # 0.5..0.7, always > 0.2 threshold
        for f in close:
            _occlude(f["image"], LAYOUT["close"]["sign_bbox"], occ_frac)
        frames += close
        recoverable = (variant % 2 == 0)
        gt = dict(expected_needs_reobserve=True,
                  expected_final_set={"EVIDENCE_SUFFICIENT", "HUMAN_REVIEW"},
                  optimal_viewpoint_request="close_reshoot", recoverable=recoverable,
                  description="close viewpoint sign occluded")

    elif scenario_id == "S-03":
        dim = 0.28 + 0.03 * (variant % 5)
        frames = _mk_good_sequence("approach", rng, n=3, t0=0, brightness=dim, noise=6.0)
        frames += _mk_good_sequence("close", rng, n=3, t0=3, brightness=dim, noise=6.0)
        recoverable = (variant % 2 == 0)
        gt = dict(expected_needs_reobserve=True,
                  expected_final_set={"EVIDENCE_SUFFICIENT", "HUMAN_REVIEW"},
                  optimal_viewpoint_request="stable_relight", recoverable=recoverable,
                  description="low light / low sharpness")

    elif scenario_id == "S-04":
        # single sharp frame + heavily blurred rest -> fails temporal consistency
        sharp = _mk_good_sequence("approach", rng, n=1, t0=0, blur_k=1)
        blurry = _mk_good_sequence("approach", rng, n=2, t0=1, blur_k=15, noise=4.0)
        close = _mk_good_sequence("close", rng, n=3, t0=3, blur_k=13, noise=4.0)
        frames = sharp + blurry + close
        recoverable = (variant % 2 == 0)
        gt = dict(expected_needs_reobserve=True,
                  expected_final_set={"EVIDENCE_SUFFICIENT", "HUMAN_REVIEW"},
                  optimal_viewpoint_request="stable_relight", recoverable=recoverable,
                  description="camera shake, only one usable frame")

    elif scenario_id == "S-05":
        # only frontal/approach viewpoint ever observed
        frames = _mk_good_sequence("approach", rng, n=4, t0=0)
        recoverable = (variant % 2 == 0)
        gt = dict(expected_needs_reobserve=True,
                  expected_final_set={"EVIDENCE_SUFFICIENT", "HUMAN_REVIEW"},
                  optimal_viewpoint_request="opposite_angle", recoverable=recoverable,
                  description="viewpoint gap, no close/opposite observation")

    elif scenario_id == "S-06":
        frames = _mk_good_sequence("approach", rng, n=3, t0=0)
        close = _mk_good_sequence("close", rng, n=3, t0=3)
        # contradiction: corridor ROI painted at a shifted, inconsistent
        # location in the close viewpoint frames (not the layout position)
        for f in close:
            rx, ry, rw, rh = LAYOUT["close"]["corridor_roi"]
            shift = 140
            cv2.rectangle(f["image"], (rx, ry), (rx + rw, ry + rh), (210, 210, 210), -1)  # erase
            cv2.rectangle(f["image"], (rx + shift, ry - 60), (rx + shift + rw // 2, ry - 60 + rh),
                          FLOOR_COLOR, -1)
        frames += close
        gt = dict(expected_needs_reobserve=False,
                  expected_final_set={"HUMAN_REVIEW"},
                  optimal_viewpoint_request=None, recoverable=False,
                  description="corridor observation contradiction between viewpoints")

    elif scenario_id == "S-07":
        frames = _mk_good_sequence("approach", rng, n=3, t0=0)
        close = _mk_good_sequence("close", rng, n=3, t0=3)
        for f in frames:
            _hazard_in_roi(f["image"], "approach")
        for f in close:
            _hazard_in_roi(f["image"], "close")
        frames += close
        gt = dict(expected_needs_reobserve=False,
                  expected_final_set={"HUMAN_REVIEW"},
                  optimal_viewpoint_request=None, recoverable=False,
                  description="large hazard object observed in corridor ROI",
                  expect_risk_observed=True)

    else:
        raise ValueError(scenario_id)

    gt.setdefault("expect_risk_observed", False)
    gt["scenario_id"] = scenario_id
    gt["seed"] = seed
    return frames, gt


def generate_reshoot_frames(scenario_id, seed, failure_kind):
    """
    Simulate a reobservation (reshoot) attempt. Only used by evidence_gate's
    retry loop. Whether it actually fixes the defect depends on gt.recoverable
    for that seed (still deterministic given the seed).
    """
    rng = _rng(seed * 7919 + hash(failure_kind) % 997)
    variant = seed % 10
    recoverable = (variant % 2 == 0)

    if scenario_id == "S-02":
        close = _mk_good_sequence("close", rng, n=3, t0=10)
        if not recoverable:
            for f in close:
                _occlude(f["image"], LAYOUT["close"]["sign_bbox"], 0.5)
        return close
    if scenario_id == "S-03":
        bright = 1.0 if recoverable else 0.3
        return _mk_good_sequence("approach", rng, n=3, t0=10, brightness=bright, noise=2.0) + \
               _mk_good_sequence("close", rng, n=3, t0=13, brightness=bright, noise=2.0)
    if scenario_id == "S-04":
        blur_k = 1 if recoverable else 13
        return _mk_good_sequence("approach", rng, n=3, t0=10, blur_k=blur_k, noise=2.0) + \
               _mk_good_sequence("close", rng, n=3, t0=13, blur_k=blur_k, noise=2.0)
    if scenario_id == "S-05":
        if recoverable:
            return _mk_good_sequence("approach", rng, n=3, t0=10) + \
                   _mk_good_sequence("close", rng, n=3, t0=13)
        else:
            return _mk_good_sequence("approach", rng, n=3, t0=10)
    return []
