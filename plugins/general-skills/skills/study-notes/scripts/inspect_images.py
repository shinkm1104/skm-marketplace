"""Two helpers for choosing and measuring figures.

python inspect_images.py sheet img_dir out.jpg        # contact sheet with file names, to pick figures
python inspect_images.py grid  image.jpg out.jpg      # coordinate grid (red x, green y, label every 100px)

Read the grid image to find the pixel box of each English sentence before relabelling.
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw

mode, src, out = sys.argv[1:4]

if mode == "sheet":
    files = sorted(p for p in Path(src).iterdir() if p.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp", ".gif"))
    W, H, C = 400, 225, 5
    rows = (len(files) + C - 1) // C
    sheet = Image.new("RGB", (W * C, (H + 16) * max(rows, 1)), "white")
    d = ImageDraw.Draw(sheet)
    for i, f in enumerate(files):
        im = Image.open(f).convert("RGB")
        im.thumbnail((W, H))
        x, y = (i % C) * W, (i // C) * (H + 16)
        sheet.paste(im, (x, y + 16))
        d.text((x + 3, y + 2), f.name, fill="red")
    sheet.save(out, quality=80)
elif mode == "grid":
    im = Image.open(src).convert("RGB")
    d = ImageDraw.Draw(im)
    W, H = im.size
    for x in range(0, W, 50):
        d.line([(x, 0), (x, H)], fill=(255, 0, 0) if x % 100 == 0 else (255, 190, 190))
        if x % 100 == 0:
            d.text((x + 2, 2), str(x), fill="red")
    for y in range(0, H, 50):
        d.line([(0, y), (W, y)], fill=(0, 160, 0) if y % 100 == 0 else (190, 255, 190))
        if y % 100 == 0:
            d.text((2, y + 2), str(y), fill="green")
    im.save(out, quality=85)
    print(src, im.size)
else:
    sys.exit("mode must be sheet or grid")
