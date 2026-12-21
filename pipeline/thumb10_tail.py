"""Batch 10 thumbnail (1280x720) for b10_tail: one big faceless human silhouette (side view) with a long, glowing
burnt-orange tail swinging out behind it, on the video's deep-teal canopy background. Text: YOU HAD ONE.
(no title words), Inter Display 900, #FFC93C + white with a dark navy outline. Built from scenes_b10_tail helpers."""
import sys, os
import numpy as np, skia
sys.path.insert(0, "/home/claude/proj")
from common2 import *
from PIL import Image
import scenes_b10_tail as TL
W, H = 1280, 720
OUT = "/home/claude/out/b10"

def title(c, txt, x, y, size, colr="#ffffff", maxw=600, align="l"):
    sz = fit(txt, maxw, size, 900)
    text(c, txt, x, y, sz, "#000000", 0.55, w=900, align=align, shadow=24)
    text(c, txt, x, y, sz, colr, 1, w=900, align=align, stroke=18, stroke_col="#0b1030")
    text(c, txt, x, y, sz, colr, 1, w=900, align=align)

def tail():
    os.makedirs(OUT, exist_ok=True)
    arr = np.zeros((H, W, 4), np.uint8); c = skia.Surface(arr).getCanvas()
    c.drawImage(TL.bg_img(W, H), 0, 0)
    c.drawPaint(paint(shader=rad(880, 380, 520, [(0, "#ff7a45", 0.35), (0.6, "#1d5a55", 0.25), (1, "#1d5a55", 0)])))
    base = (1040 - 0.07 * 620, 690 - 0.48 * 620)
    pts = TL.tail_pts(base, 1.35 * 0.55 * 620, 1, -0.75, -14, 1.0)
    for p in pts[::2]: circle(c, p[0], p[1], 60, "#ff7a45", 0.10, blur=40)
    TL.person(c, 1040, 690, 620, 0.0, face=1, tail=1.35, droop=-0.75, swing=-14, curl=1.0, arms=(0.35, 0.1), tglow=1.0)
    title(c, "YOU", 40, 190, 200, "#ffffff", 520)
    title(c, "HAD", 44, 380, 200, "#ffffff", 520)
    title(c, "ONE.", 44, 575, 210, ACCENT, 560)
    Image.fromarray(arr[:, :, :3].copy()).save(f"{OUT}/thumbnail_tail.png", optimize=True); print("thumbnail_tail.png")

if __name__ == "__main__":
    tail()
