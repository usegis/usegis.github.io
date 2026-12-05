"""Draws the lookup's favicon, the precinct from lookup.svg alone. Usage: python3 bin/favicon_ico.py lookup.svg out.ico"""
import re
import sys
from PIL import Image, ImageDraw

src, out = sys.argv[1:3]
K = 8                      # supersampling
FILL = (235, 213, 146)     # the card's 60% yellow over a block, made solid
STROKE = (122, 122, 122)

d = re.search(r'<path d="([^"]+)" fill="#e7c357"', open(src).read()).group(1)
pts = [tuple(map(float, p.split())) for p in re.findall(r'-?[\d.]+ -?[\d.]+', d)]
xs, ys = [x for x, _ in pts], [y for _, y in pts]
side = max(max(xs) - min(xs), max(ys) - min(ys))

icons = []
for n in (48, 32, 16):
    width = max(K, round(n * K / 20))
    s = (n * K - width) / side
    ox = (n * K - (max(xs) - min(xs)) * s) / 2 - min(xs) * s
    oy = (n * K - (max(ys) - min(ys)) * s) / 2 - min(ys) * s
    img = Image.new('RGBA', (n * K, n * K), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    poly = [(x * s + ox, y * s + oy) for x, y in pts]
    draw.polygon(poly, fill=FILL)
    draw.line(poly + poly[:2], fill=STROKE, width=width, joint='curve')
    icons.append(img.resize((n, n), Image.LANCZOS))
icons[0].save(out, sizes=[(i.width, i.height) for i in icons], append_images=icons[1:])
