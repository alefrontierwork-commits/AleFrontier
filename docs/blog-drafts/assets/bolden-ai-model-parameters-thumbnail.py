from pathlib import Path

from PIL import Image, ImageFilter


assets = Path(__file__).resolve().parent
source = assets / "ai-model-parameters-7b-70b-vs-tokens-thumbnail-v2.png"
target = assets / "ai-model-parameters-7b-70b-vs-tokens-thumbnail-v4.png"

with Image.open(source) as original:
    image = original.convert("RGB")
    title_box = (80, 480, 1600, 800)
    title = image.crop(title_box).filter(ImageFilter.MinFilter(5))
    image.paste(title, title_box)
    image.save(target)

print(target)
