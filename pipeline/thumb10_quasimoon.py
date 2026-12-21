"""Batch 10 thumbnail (1280x720) for b10_quasimoon: one big code-drawn elongated rock (the quasi-moon) with a tiny
astronaut clinging to it and drifting off, Earth as a small blue dot on the video's mint loop. Text: DON'T JUMP
(no title words), Inter Display 900, #FFC93C with a dark navy outline."""
import sys, os
import numpy as np, skia
sys.path.insert(0, "/home/claude/proj")
from common2 import *
from PIL import Image
import scenes_b10_quasimoon as Q
W, H = 1280, 720
OUT = "/home/claude/out/b10"

def title(c, txt, x, y, size, colr="#ffffff", maxw=700, align="l"):
    sz = fit(txt, maxw, size, 900)
    text(c, txt, x, y, sz, "#000000", 0.6, w=900, align=align, shadow=24)
    text(c, txt, x, y, sz, colr, 1, w=900, align=align, stroke=18, stroke_col="#0b1030")
    text(c, txt, x, y, sz, colr, 1, w=900, align=align)

def quasimoon():
    os.makedirs(OUT, exist_ok=True)
    arr = np.zeros((H, W, 4), np.uint8); c = skia.Surface(arr).getCanvas()
    Q._LK[0] = "qm"
    c.drawImage(Q.bg_img(W, H), 0, 0); stars(c, W, H, 0, 1.0, seed=23, twinkle=False)
    # loop motif + Earth dot (upper right)
    c.drawOval(skia.Rect.MakeLTRB(760, 40, 1250, 250), paint(Q.MINT, 0.6, stroke=5, dash=([18, 12], 0)))
    earth(c, 1005, 145, 34, rot=40, day=1.0, sun_dir=-1)
    # the rock, big, sunlit from the upper left
    circle(c, 860, 470, 330, Q.CORAL, 0.10, blur=90)
    Q.rock(c, 860, 500, 205, ang=-14, glow=0)
    # astronaut drifting off with a reaching arm, plus a lost glove
    Q.astro(c, 1100, 330, 150, rot=38, pose="jump")
    rrect(c, 1165, 210, 30, 30, 9, "#f4f4f4")
    for k in range(5): circle(c, 1040 - 22 * k, 360 + 16 * k, 6 - k, Q.MINT, 0.6)
    title(c, "DON'T", 44, 250, 200, ACCENT, 560)
    title(c, "JUMP!", 44, 450, 200, "#ffffff", 560)
    Image.fromarray(arr[:, :, :3].copy()).save(f"{OUT}/thumbnail_quasimoon.png", optimize=True); print("thumbnail_quasimoon.png")

if __name__ == "__main__":
    quasimoon()
