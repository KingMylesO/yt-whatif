"""Batch 09 thumbnail (1280x720) for b9_blackhole: one big code-drawn black hole (generic lensed disk) sinking into the
video's cyan spacetime grid, with a small Earth "next door" for scale. Text: CLOSEST EVER FOUND (no title words),
Inter Display 900, #FFC93C with a dark navy outline."""
import sys, os
import numpy as np, skia
sys.path.insert(0, "/home/claude/proj")
from common2 import *
from PIL import Image
import scenes_b9_blackhole as B
W, H = 1280, 720
OUT = "/home/claude/out/b9"

def title(c, txt, x, y, size, colr="#ffffff", maxw=700, align="l"):
    sz = fit(txt, maxw, size, 900)
    text(c, txt, x, y, sz, "#000000", 0.6, w=900, align=align, shadow=24)
    text(c, txt, x, y, sz, colr, 1, w=900, align=align, stroke=18, stroke_col="#0b1030")
    text(c, txt, x, y, sz, colr, 1, w=900, align=align)

def blackhole():
    os.makedirs(OUT, exist_ok=True)
    arr = np.zeros((H, W, 4), np.uint8); c = skia.Surface(arr).getCanvas()
    c.drawImage(B.bg_img(W, H), 0, 0); stars(c, W, H, 0, 1.0, seed=19, twinkle=False)
    cx, cy = 880, 330
    B.well_grid(c, cx, cy + 120, 620, depth=1.4, a=1.0)
    c.drawCircle(cx, cy, 420, paint(shader=rad(cx, cy, 420, [(0, "#ffbf47", 0.28), (1, "#ffbf47", 0)])))
    B.bh_disk(c, cx, cy, 120, 1.3, tilt=0.24)
    B.earth(c, 1170, 610, 46, rot=40, day=1.0, sun_dir=-1)
    title(c, "CLOSEST", 40, 300, 190, ACCENT, 560)
    title(c, "EVER", 44, 450, 150, "#ffffff", 420)
    title(c, "FOUND", 44, 590, 150, "#ffffff", 460)
    Image.fromarray(arr[:, :, :3].copy()).save(f"{OUT}/thumbnail_blackhole.png", optimize=True); print("thumbnail_blackhole.png")

if __name__ == "__main__":
    blackhole()
