"""Batch 11 thumbnail (1280x720) for b11_babyearth: one big subject, a giant Moon hanging over a glowing, cracked Hadean
shore with a tiny astronaut for scale. Text: 5-HOUR DAY? (no title words; models put the early day at ~2.5-6 h, hence the
question mark), Inter Display 900, #FFC93C with a dark navy outline."""
import sys, os
import numpy as np, skia
sys.path.insert(0, "/home/claude/proj")
from common2 import *
from PIL import Image
import scenes_b11_babyearth as B
W, H = 1280, 720
OUT = "/home/claude/out/b11"

def title(c, txt, x, y, size, colr="#ffffff", maxw=640, align="l"):
    sz = fit(txt, maxw, size, 900)
    text(c, txt, x, y, sz, "#000000", 0.6, w=900, align=align, shadow=24)
    text(c, txt, x, y, sz, colr, 1, w=900, align=align, stroke=18, stroke_col="#0b1030")
    text(c, txt, x, y, sz, colr, 1, w=900, align=align)

def babyearth():
    os.makedirs(OUT, exist_ok=True)
    arr = np.zeros((H, W, 4), np.uint8); c = skia.Surface(arr).getCanvas()
    c.save(); c.scale(W / 1920, H / 1080)
    # the giant Moon rises behind the volcanic shore (drawn inside the landscape, behind hills and sea)
    B.scape(c, 1.0, moonR=440, moonXY=(1370, 500), magma=1.0, sea=True, sky=("#120a12", "#5a2e24"))
    c.restore()
    c.drawRect(skia.Rect.MakeXYWH(0, 610, W, 110), paint(shader=lin(0, 610, 0, 720, [(0, "#000000", 0), (1, "#000000", 0.55)])))
    B.astro(c, 1150, 640, 70, pose="point", t=0.0)
    B.zircon(c, 120, 600, 40, ang=-14, glow=0.9)
    title(c, "5-HOUR", 40, 230, 190, ACCENT, 600)
    title(c, "DAY?", 40, 420, 210, "#ffffff", 600)
    Image.fromarray(arr[:, :, :3].copy()).save(f"{OUT}/thumbnail_babyearth.png", optimize=True); print("thumbnail_babyearth.png")

if __name__ == "__main__":
    babyearth()
