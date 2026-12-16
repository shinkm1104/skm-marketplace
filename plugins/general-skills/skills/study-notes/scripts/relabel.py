"""Replace English text inside a figure with Korean, keeping the picture.

python relabel.py spec.json

spec.json is a list of jobs:
[
  {"src": "raw/tradeoff.jpg", "out": "site/img/tradeoff.jpg", "max": 1200,
   "edits": [
     {"box": [330, 105, 1590, 210], "lines": ["Exploration / Exploitation 균형"], "size": 76, "bold": true,
      "color": [255, 255, 255]},
     {"box": [140, 265, 1780, 335], "lines": ["Q에서 만든 policy로 action을 고른다"], "size": 46,
      "color": [0, 0, 0], "bg": [255, 255, 255]},
     {"box": [5, 225, 575, 320], "lines": ["Trajectory(τ):", "state와 action이 이어진 기록"], "size": 34,
      "align": "left"}
   ]}
]

box    pixel box of the text to cover (find it with inspect_images.py grid). Make it a few px larger than the text.
lines  replacement lines. Keep terms (State, Action, Q-value...) in English, translate the rest.
color  text colour. Omit to reuse the original text colour found in the box.
bg     fill colour for a flat panel (white slide box). Omit on gradients: the box is then filled by blending
       the rows just above and below it, column by column, which hides the patch on smooth gradients.
align  center (default) or left. bold: true/false. size: font px at the source image's scale.

Glyph traps (Malgun Gothic): no U+2212 minus (use -), no subscript letters like ₜ (write "action A" or "A(t)").
Check the result by eye; widen the box or shrink size if text overflows.
"""
import json
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

FONTS = [  # (regular, bold), first existing pair wins
    ("C:/Windows/Fonts/malgun.ttf", "C:/Windows/Fonts/malgunbd.ttf"),
    ("/System/Library/Fonts/AppleSDGothicNeo.ttc", "/System/Library/Fonts/AppleSDGothicNeo.ttc"),
    ("/usr/share/fonts/truetype/nanum/NanumGothic.ttf", "/usr/share/fonts/truetype/nanum/NanumGothicBold.ttf"),
    ("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"),
]
REG, BOLD = next((r, b) for r, b in FONTS if Path(r).exists())


def fill(im, box, color=None):
    x0, y0, x1, y1 = box
    px = im.load()
    W, H = im.size
    ya, yb = max(y0 - 3, 0), min(y1 + 3, H - 1)
    for x in range(x0, x1):
        c1, c2 = (color, color) if color else (px[x, ya], px[x, yb])
        for y in range(y0, y1):
            t = (y - y0) / max(y1 - y0, 1)
            px[x, y] = tuple(int(c1[i] * (1 - t) + c2[i] * t) for i in range(3))


def ink(im, box):
    """Original text colour: the pixel farthest from the box's corner colour."""
    x0, y0, x1, y1 = box
    bg = im.getpixel((x0, y0))
    best, bd = bg, -1
    for x in range(x0, x1, 2):
        for y in range(y0, y1, 2):
            p = im.getpixel((x, y))
            d = sum((p[i] - bg[i]) ** 2 for i in range(3))
            if d > bd:
                best, bd = p, d
    return best


def put(im, e):
    box = e["box"]
    col = tuple(e["color"]) if e.get("color") else ink(im, box)
    fill(im, box, tuple(e["bg"]) if e.get("bg") else None)
    d = ImageDraw.Draw(im)
    size = e.get("size", 40)
    f = ImageFont.truetype(BOLD if e.get("bold") else REG, size)
    x0, y0, x1, y1 = box
    lines = e["lines"]
    lh = int(size * 1.3)
    top = (y0 + y1) / 2 - lh * len(lines) / 2
    for i, s in enumerate(lines):
        w = d.textlength(s, font=f)
        x = x0 if e.get("align") == "left" else (x0 + x1 - w) / 2
        if w > x1 - x0:
            print(f"  warning: line wider than box by {w - (x1 - x0):.0f}px: {s}")
        d.text((x, top + i * lh), s, font=f, fill=col)


for job in json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")):
    im = Image.open(job["src"]).convert("RGB")
    for e in job.get("edits", []):
        put(im, e)
    m = job.get("max", 1200)
    if max(im.size) > m:
        im.thumbnail((m, m))
    Path(job["out"]).parent.mkdir(parents=True, exist_ok=True)
    im.save(job["out"], quality=84)
    print(job["out"], im.size)
