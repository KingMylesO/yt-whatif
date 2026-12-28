"""Batch 13 thumbnail (1280x720) for b13_nospin: one big stopped paper Earth, half day / half night, oceans drained off the equator.
Text: THE OCEANS MOVED (no title words). Built from scenes_b13_nospin helpers."""
import os, sys
import numpy as np, skia
sys.path.insert(0, "/home/claude/proj")
from common2 import *
from PIL import Image
import scenes_b13_nospin as N
W, H = 1280, 720
OUT = "/home/claude/out/b13"

def title(c, txt, x, y, size, colr, maxw):
    sz = fit(txt, maxw, size, 900); text(c, txt, x, y, sz, "#000000", 0.6, w=900, align="l", shadow=24)
    text(c, txt, x, y, sz, colr, 1, w=900, align="l", stroke=26, stroke_col="#07182a"); text(c, txt, x, y, sz, colr, 1, w=900, align="l")

def nospin():
    os.makedirs(OUT, exist_ok=True); arr = np.zeros((H, W, 4), np.uint8); c = skia.Surface(arr).getCanvas()
    c.drawImage(N.bg_img("table", W, H), 0, 0); c.drawPaint(paint(shader=rad(880, 360, 620, [(0, "#8ff0dc", 0.6), (0.6, "#2a8f8b", 0.3), (1, "#0c2f35", 0)])))
    N.pg(c, 905, 360, 420, 14, 0, 0.0, sun=-48, elev=6, rim=False); circle(c, 905, 360, 420, "#fffaf0", stroke=12)
    for sg in (-1, 1):
        A = poly([(980 + dx, 360 + sg * dy) for dx, dy in ((-34, 48), (-34, 165), (-88, 165), (0, 268), (88, 165), (34, 165), (34, 48))])
        c.drawPath(A, paint("#07182a", 1, stroke=30)); c.drawPath(A, paint(ACCENT))
    title(c, "THE", 40, 165, 170, "#ffffff", 420); title(c, "OCEANS", 40, 345, 220, ACCENT, 700); title(c, "MOVED", 40, 545, 220, "#ffffff", 700)
    Image.fromarray(arr[:, :, :3].copy()).save(f"{OUT}/thumbnail_nospin.png", optimize=True); print("thumbnail_nospin.png")

if __name__ == "__main__":
    nospin()
