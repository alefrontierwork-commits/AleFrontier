"""Trim idle setup time and label the staged, automated Unreal playthrough."""
import json
from pathlib import Path

import cv2


ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "evidence" / "zero_chop_shop_full_run_20261013.mp4"
OUTPUT = ROOT / "evidence" / "zero_chop_shop_playthrough_20261013.mp4"
REPORT = ROOT / "evidence" / "zero_chop_shop_video_qa.json"
START_FRAME = 50
END_FRAME = 432

capture = cv2.VideoCapture(str(SOURCE))
if not capture.isOpened():
    raise RuntimeError("raw gameplay capture cannot be opened")
fps = capture.get(cv2.CAP_PROP_FPS)
width = int(capture.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(capture.get(cv2.CAP_PROP_FRAME_HEIGHT))
raw_count = int(capture.get(cv2.CAP_PROP_FRAME_COUNT))
if raw_count < END_FRAME or fps < 5 or width < 1280 or height < 720:
    raise RuntimeError(f"unexpected source dimensions/count: {raw_count}, {fps}, {width}x{height}")
writer = cv2.VideoWriter(str(OUTPUT), cv2.VideoWriter_fourcc(*"mp4v"), fps,
                         (width, height))
if not writer.isOpened():
    raise RuntimeError("cannot open output MP4 writer")
written = 0
for index in range(END_FRAME):
    ok, frame = capture.read()
    if not ok:
        raise RuntimeError(f"source frame missing: {index}")
    if index < START_FRAME:
        continue
    if written < round(fps * 3):
        cv2.rectangle(frame, (393, 32), (900, 115), (13, 25, 31), -1)
        cv2.putText(frame, "AUTOMATED PLAYTHROUGH", (421, 72),
                    cv2.FONT_HERSHEY_SIMPLEX, .78, (236, 244, 245), 2,
                    cv2.LINE_AA)
        cv2.putText(frame, "4 symbols  |  final dispatch", (421, 99),
                    cv2.FONT_HERSHEY_SIMPLEX, .55, (180, 204, 214), 1,
                    cv2.LINE_AA)
    writer.write(frame)
    written += 1
capture.release()
writer.release()

check = cv2.VideoCapture(str(OUTPUT))
decoded = 0
while True:
    ok, _ = check.read()
    if not ok:
        break
    decoded += 1
check.release()
if decoded != written or written != END_FRAME - START_FRAME:
    raise RuntimeError(f"output decode mismatch: {decoded}/{written}")
REPORT.write_text(json.dumps({"status": "PASS", "source_frames": raw_count,
                              "output_frames": decoded, "fps": fps,
                              "seconds": decoded / fps,
                              "resolution": [width, height],
                              "label": "AUTOMATED PLAYTHROUGH",
                              "output": str(OUTPUT)}, indent=2), encoding="utf-8")
print(REPORT.read_text(encoding="utf-8"))
