"""Encode captured Unreal window frames into an MP4 and verify it reopens."""
import glob
import json
import sys
from pathlib import Path

import cv2


frames_dir = Path(sys.argv[1])
output = Path(sys.argv[2])
fps = int(sys.argv[3])
frames = sorted(glob.glob(str(frames_dir / "frame_*.jpg")))
if not frames:
    raise RuntimeError("no captured frames")
first = cv2.imread(frames[0])
if first is None:
    raise RuntimeError("first frame cannot be read")
height, width = first.shape[:2]
writer = cv2.VideoWriter(str(output), cv2.VideoWriter_fourcc(*"mp4v"), fps, (width, height))
if not writer.isOpened():
    raise RuntimeError("MP4 writer unavailable")
for frame_path in frames:
    frame = cv2.imread(frame_path)
    if frame is None or frame.shape[:2] != (height, width):
        raise RuntimeError(f"invalid frame: {frame_path}")
    writer.write(frame)
writer.release()
check = cv2.VideoCapture(str(output))
decoded = 0
while True:
    ok, _ = check.read()
    if not ok:
        break
    decoded += 1
check.release()
if decoded != len(frames):
    raise RuntimeError(f"encoded frame mismatch: {decoded} / {len(frames)}")
print(json.dumps({"output": str(output), "frames": decoded, "fps": fps,
                  "seconds": decoded / fps, "resolution": [width, height]}))
