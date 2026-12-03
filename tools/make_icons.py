#!/usr/bin/env python3
"""Generate every app icon from the master artwork.
Usage: python3 tools/make_icons.py [icons/source.png]   (needs Pillow)
The master is a rounded, bevelled 726 px tile; the bevel and drop shadow are trimmed
so each platform can draw its own shape."""
import sys, base64, io
from pathlib import Path
from PIL import Image, ImageDraw
root = Path(__file__).resolve().parent.parent
src = Image.open(sys.argv[1] if len(sys.argv) > 1 else root / "icons/source.png").convert("RGBA").resize((726, 726), Image.LANCZOS)
S, BG = 726, (8, 12, 21, 255)
m = Image.new("L", (S, S), 0); ImageDraw.Draw(m).rounded_rectangle((36, 30, S - 36, S - 40), radius=140, fill=255)
art = Image.new("RGBA", (S, S), BG); art.paste(src, (0, 0), m)            # clean full-bleed artwork
def rounded(img, r=.225):
    s = img.width; mk = Image.new("L", (s, s), 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, s - 1, s - 1), radius=int(s * r), fill=255); o = img.copy(); o.putalpha(mk); return o
def pad(img, canvas):
    c = Image.new("RGBA", (canvas, canvas), BG); c.alpha_composite(img, ((canvas - img.width) // 2,) * 2); return c
any_ = rounded(art); out = root / "icons"
for n, s in [("icon-192", 192), ("icon-512", 512)]: any_.resize((s, s), Image.LANCZOS).save(out / f"{n}.png")
pad(art, 830).resize((512, 512), Image.LANCZOS).convert("RGB").save(out / "maskable-512.png")   # mark inside Android's safe circle
art.resize((180, 180), Image.LANCZOS).convert("RGB").save(out / "apple-touch-icon.png")
any_.resize((64, 64), Image.LANCZOS).save(out / "favicon-64.png")
b = io.BytesIO(); any_.resize((112, 112), Image.LANCZOS).save(b, "PNG", optimize=True)
(out / "tile-112.b64").write_text(base64.b64encode(b.getvalue()).decode())             # inlined in the install sheet
print("icons written to", out)
