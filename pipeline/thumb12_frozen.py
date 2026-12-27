"""Batch 12 thumbnail (1280x720) for b12_frozen: one frosted pod with the faceless amber-hearted sleeper, seen close, on
deep petrol glass, frost ferns creeping in. Text: WAKE UP: 2127 (no title words). Built from scenes_b12_frozen helpers."""
import sys, os
import numpy as np, skia
sys.path.insert(0, "/home/claude/proj")
from common2 import *
from PIL import Image
import scenes_b12_frozen as F
W, H = 1280, 720
OUT = "/home/claude/out/b12"

def title(c, txt, x, y, size, colr="#ffffff", maxw=600):
    sz = fit(txt, maxw, size, 900)
    text(c, txt, x, y, sz, "#000000", 0.6, w=900, align="l", shadow=26)
    text(c, txt, x, y, sz, colr, 1, w=900, align="l", stroke=24, stroke_col="#07182a")
    text(c, txt, x, y, sz, colr, 1, w=900, align="l")

def frozen():
    os.makedirs(OUT, exist_ok=True)
    arr = np.zeros((H, W, 4), np.uint8); c = skia.Surface(arr).getCanvas(); F._dark[0] = True
    c.drawImage(F.bg_img(W, H, "deep"), 0, 0)
    c.drawPaint(paint(shader=rad(975, 330, 560, [(0, "#8ff0ff", 0.75), (0.5, "#2b9fc0", 0.4), (1, "#0a2a40", 0)])))
    F.frost(c, W, H, 0.95, 1.0, 3)
    F.pod(c, 965, 610, 1130, 1.05, frosty=0.55, heat=0.0, ember=0, base=False)
    # strong amber ember: the only warm thing in the frame
    ex, ey = 965 + 0.02 * 904, 610 + 0.40 * 1130 - 0.73 * 904
    for r, a in ((260, 0.55), (130, 0.9)): c.drawCircle(ex, ey, r, paint(shader=rad(ex, ey, r, [(0, "#ffe9a8", a), (0.35, "#ff9a2e", a * 0.8), (1, "#ff7a1a", 0)])))
    title(c, "WAKE UP:", 46, 205, 170, "#ffffff", 610)
    title(c, "2127", 36, 440, 330, ACCENT, 660)
    Image.fromarray(arr[:, :, :3].copy()).save(f"{OUT}/thumbnail_frozen.png", optimize=True); print("thumbnail_frozen.png")

if __name__ == "__main__":
    frozen()
