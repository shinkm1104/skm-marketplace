"""Mark up a screenshot (game or app capture): crop, circle things, add short Korean labels.

python annotate.py spec.json

spec.json is a list of jobs:
[
  {"src": "cap/c0/00120.png", "out": "site/img/surround.jpg", "crop": [160, 40, 1120, 680], "max": 1000,
   "marks": [
     {"circle": [600, 300, 680, 380], "color": [255, 214, 0], "width": 6},
     {"label": "가까운 적 8마리", "at": [560, 250], "size": 34, "color": [20, 20, 20], "bg": [255, 214, 0]},
     {"label": "체력", "at": [40, 40], "anchor": "lt"}
   ]}
]

crop    [x0, y0, x1, y1] in source pixels, applied first. Mark coordinates are in the source image too.
circle  ellipse inside the box; width is the line width at source scale.
label   short text on a rounded pill. at = anchor point; anchor uses PIL codes (mm centre, lt left-top, ...).
max     thumbnail the result to this width.

Only circles and labels: do not draw arrows or shapes that turn the screenshot into a new diagram.
Find coordinates with inspect_images.py grid on the source image.
"""
import json
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

FONTS = ["C:/Windows/Fonts/malgunbd.ttf", "/System/Library/Fonts/AppleSDGothicNeo.ttc",
         "/usr/share/fonts/truetype/nanum/NanumGothicBold.ttf", "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"]
FONT = next(f for f in FONTS if Path(f).exists())

for job in json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")):
    im = Image.open(job["src"]).convert("RGB")
    d = ImageDraw.Draw(im)
    for m in job.get("marks", []):
        if "circle" in m:
            d.ellipse(m["circle"], outline=tuple(m.get("color", [255, 214, 0])), width=m.get("width", 6))
        if "label" in m:
            f = ImageFont.truetype(FONT, m.get("size", 32))
            anchor = m.get("anchor", "mm")
            x0, y0, x1, y1 = d.textbbox(tuple(m["at"]), m["label"], font=f, anchor=anchor)
            pad = max(6, m.get("size", 32) // 4)
            d.rounded_rectangle([x0 - pad, y0 - pad, x1 + pad, y1 + pad], radius=pad,
                                fill=tuple(m.get("bg", [255, 214, 0])))
            d.text(tuple(m["at"]), m["label"], font=f, anchor=anchor, fill=tuple(m.get("color", [20, 20, 20])))
    if "crop" in job:
        im = im.crop(job["crop"])
    if "max" in job and im.width > job["max"]:
        im.thumbnail((job["max"], 10**6), Image.LANCZOS)
    Path(job["out"]).parent.mkdir(parents=True, exist_ok=True)
    im.save(job["out"], quality=88)
    print(job["out"], im.size)
