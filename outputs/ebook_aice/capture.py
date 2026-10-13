"""교보eBook 자동 캡처: 현재 앞창을 찍고 → 오른쪽 키 → 반복. 개인 학습용.
사용: python capture.py [시작페이지=275] [끝페이지=548]
시작 후 COUNTDOWN초 안에 교보eBook 창을 클릭해 앞창으로 두세요. 중단: 마우스를 화면 왼쪽 위 모서리로.
"""
import ctypes, sys, time
from ctypes import wintypes
from pathlib import Path

import mss, mss.tools, pyautogui
from PIL import Image, ImageChops

COUNTDOWN, DELAY = 10, 0.8  # DELAY: 페이지 넘김 후 렌더링 대기(초)
start = int(sys.argv[1]) if len(sys.argv) > 1 else 275
end = int(sys.argv[2]) if len(sys.argv) > 2 else 548
out = Path(__file__).parent / "pages"
out.mkdir(exist_ok=True)

for i in range(COUNTDOWN, 0, -1):
    print(f"{i}초 후 시작 — 교보eBook 창을 앞으로", end="\r")
    time.sleep(1)

u = ctypes.windll.user32
r = wintypes.RECT()
u.GetWindowRect(u.GetForegroundWindow(), ctypes.byref(r))
box = {"left": r.left, "top": r.top, "width": r.right - r.left, "height": r.bottom - r.top}

prev = None
with mss.mss() as sct:
    for p in range(start, end + 1):
        shot = sct.grab(box)
        img = Image.frombytes("RGB", shot.size, shot.bgra, "raw", "BGRX")
        if prev and not ImageChops.difference(img, prev).getbbox():
            print(f"\n{p}p: 이전과 동일 → 마지막 페이지로 판단, 종료")
            break
        img.save(out / f"{p:03d}.png")
        prev = img
        print(f"saved {p:03d}.png", end="\r")
        pyautogui.press("right")
        time.sleep(DELAY)
print("\n완료:", out)
