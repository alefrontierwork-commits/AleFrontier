"""Generate original, deterministic garage surface textures for the UE map."""
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter


OUT = Path(__file__).resolve().parent / "Foundry" / "SourceAssets" / "Textures"
OUT.mkdir(parents=True, exist_ok=True)
SIZE = 1024
rng = np.random.default_rng(7713)
y, x = np.mgrid[:SIZE, :SIZE]


def blurred_noise(scale, radius):
    n = (rng.random((SIZE, SIZE)) * 255).astype(np.uint8)
    return np.asarray(Image.fromarray(n).filter(ImageFilter.GaussianBlur(radius)), dtype=np.float32) / 255


low = blurred_noise(1, 40) - .5
mid = blurred_noise(1, 9) - .5
fine = rng.standard_normal((SIZE, SIZE)).astype(np.float32)
concrete = np.zeros((SIZE, SIZE, 3), dtype=np.float32)
base = 114 + low * 62 + mid * 32 + fine * 5
for channel, bias in enumerate((22, 8, -10)):
    concrete[:, :, channel] = base + bias

# Soft oil marks and rubber tracks; no recognizable content or repeated logos.
for _ in range(24):
    cx, cy = rng.integers(0, SIZE, size=2)
    rx, ry = rng.integers(28, 145, size=2)
    dist = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
    mask = np.exp(-dist * 2.5) * rng.uniform(6, 22)
    concrete -= mask[:, :, None]
for _ in range(35):
    sy = int(rng.integers(0, SIZE))
    sx = int(rng.integers(0, SIZE))
    length = int(rng.integers(20, 190))
    width = int(rng.integers(1, 3))
    concrete[sy:sy + width, sx:min(SIZE, sx + length), :] -= rng.uniform(3, 9)
Image.fromarray(np.clip(concrete, 0, 255).astype(np.uint8), "RGB").save(
    OUT / "T_ZeroGarageConcrete.png")

# Painted steel with subtle vertical wear for the back-wall panels.
wall_low = blurred_noise(1, 33) - .5
wall_fine = rng.standard_normal((SIZE, SIZE)).astype(np.float32)
wall = np.zeros_like(concrete)
vertical = np.sin(x / 34) * 1.7 + np.sin(x / 91) * 2.4
base = 78 + wall_low * 28 + wall_fine * 3 + vertical
for channel, bias in enumerate((19, 7, -7)):
    wall[:, :, channel] = base + bias
for _ in range(80):
    sx = int(rng.integers(0, SIZE))
    sy = int(rng.integers(0, SIZE))
    length = int(rng.integers(35, 260))
    width = int(rng.integers(1, 4))
    wall[sy:min(SIZE, sy + length), sx:sx + width, :] -= rng.uniform(4, 13)
Image.fromarray(np.clip(wall, 0, 255).astype(np.uint8), "RGB").save(
    OUT / "T_ZeroPaintedSteel.png")

print(str(OUT))
