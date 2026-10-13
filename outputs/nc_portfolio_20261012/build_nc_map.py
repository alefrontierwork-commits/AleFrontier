"""NC 포트폴리오 11쪽용 지도. 육지 윤곽·고속도로·20개 랜드마크를 한 장에 그린다.
좌표·윤곽은 layout.json과 reference_rebuild/refine.py의 halfwidth()를 그대로 따른다."""
import json, math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W = Path("C:/AleFrontier/outputs/openworld_lowpoly_20260928")
OUT = Path(__file__).parent / "nc_map.png"
FONT = "C:/Windows/Fonts/malgun.ttf"
L = json.loads((W / "layout.json").read_text(encoding="utf-8"))

S = 1600
X0, Y0, SC = 90, 110, 1420 / 12000  # 12km 월드를 1420px로
def p(x, y): return (X0 + (x + 6000) * SC, Y0 + (6000 - y) * SC)
def f(n, bold=False): return ImageFont.truetype("C:/Windows/Fonts/malgunbd.ttf" if bold else FONT, n)
def halfwidth(y): return 6000 if abs(y) <= 3850 else 6000 - (abs(y) - 3850) / (6000 - 3850) * (2500 if y > 0 else 3000)

im = Image.new("RGB", (S, S), "#101a24"); d = ImageDraw.Draw(im)
def text(x, y, s, n=30, c="#e2eaf1", b=False, anchor="la", pad=0):
    if pad:
        bb = d.textbbox((x, y), s, font=f(n, b), anchor=anchor)
        d.rectangle((bb[0] - pad, bb[1] - pad, bb[2] + pad, bb[3] + pad), fill="#17283a")
    d.text((x, y), s, font=f(n, b), fill=c, anchor=anchor)

ys = list(range(-6000, 6001, 100))
land = [p(halfwidth(y), y) for y in ys] + [p(-halfwidth(y), y) for y in reversed(ys)]
d.polygon(land, fill="#17283a", outline="#8fa3b3")
d.line(land + [land[0]], fill="#8fa3b3", width=5)

for v in range(-5000, 6000, 1000):  # 1km 격자는 육지 안쪽만
    for a, b in ((p(v, -5900), p(v, 5900)), (p(-5900, v), p(5900, v))):
        pass
for v in range(-5000, 6000, 1000):
    hw = halfwidth(v)
    d.line([p(-hw, v), p(hw, v)], fill="#22364a", width=1)
    ymax = 6000
    pts = [y for y in ys if halfwidth(y) >= abs(v)]
    d.line([p(v, min(pts)), p(v, max(pts))], fill="#22364a", width=1)

for yy, lab in ((3800, "북쪽 황무지 경계 (y = +3.8km)"), (-3800, "남쪽 황무지 경계 (y = -3.8km)")):
    a, b = p(-6000, yy), p(6000, yy)
    for x in range(int(a[0]), int(b[0]), 36):
        d.line([(x, a[1]), (x + 18, a[1])], fill="#5d7081", width=3)
text(X0 + 24, p(0, 3800)[1] - 36, "황무지 경계 (+3.8km)", 24, "#8fa3b3")
text(X0 + 24, p(0, -3800)[1] - 36, "황무지 경계 (-3.8km)", 24, "#8fa3b3")
text(p(0, 5800)[0], p(0, 5800)[1], "북쪽 황무지", 28, "#a7bac9", anchor="mm")
text(p(0, -5800)[0], p(0, -5800)[1], "남쪽 황무지", 28, "#a7bac9", anchor="mm")

for c in L["connectors"]:
    d.line([p(*q[:2]) for q in c["points"]], fill="#6f5d3f", width=5)
hw_pts = [p(*q[:2]) for q in L["highway"]]
d.line(hw_pts, fill="#f0a54a", width=11, joint="curve")
d.line(hw_pts, fill="#ffd9a0", width=3, joint="curve")

COL = dict(west="#68bb86", east="#52b8d1")
for r in json.loads(json.dumps(L["territory_sites"])):
    x, y = p(r["x"], r["y"]); rad = 24
    d.ellipse((x - rad, y - rad, x + rad, y + rad), fill=COL[r["faction"]],
              outline="#f5b467" if r["highway_gate"] else "#d8e5ed", width=6 if r["highway_gate"] else 2)
    text(x, y, r["id"][1:], 22, "#10202a", True, "mm")
    right = r["faction"] == "east"
    text(x + (rad + 8 if right else -rad - 8), y, r["id"], 26, "#e2eaf1", False, "lm" if right else "rm")

cx, cy = p(0, 0); text(cx + 150, cy + 4, "중앙 (부촌 폐허)", 26, "#e2eaf1", anchor="lm", pad=6)

text(X0, 28, "ASH CITY 12 × 12 km · 20개 랜드마크", 38, b=True)
d.line([(X0, 1548), (X0 + 60, 1548)], fill="#f0a54a", width=11); text(X0 + 76, 1548, "8자 고속도로 31.5km", 26, anchor="lm")
d.ellipse((X0 + 410, 1536, X0 + 434, 1560), fill="#2a3f52", outline="#f5b467", width=6); text(X0 + 446, 1548, "고속도로 조건 거점", 26, anchor="lm")
d.line([(X0 + 760, 1548), (X0 + 820, 1548)], fill="#8fa3b3", width=5); text(X0 + 832, 1548, "육지 윤곽", 26, anchor="lm")
text(X0, 1584, "좌표 m · 북쪽 ↑ · 1km 격자 · 배치는 설계 제안, 경로는 설계 중심선", 20, "#a7bac9", anchor="lm")
im.save(OUT)
print("saved", OUT)
