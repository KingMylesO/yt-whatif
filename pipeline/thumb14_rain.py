"""Batch 14 thumbnail (1280x720) for b14_rain: you under the yellow umbrella, a street turned to moss, and the rain counter.
Text: DAY 36,500 (no title words). Built from scenes_b14_rain helpers."""
import os, sys
import numpy as np, skia
sys.path.insert(0, "/home/claude/proj")
from common2 import *
from PIL import Image
import scenes_b14_rain as N
W, H = 1280, 720
OUT = "/home/claude/out/b14"

def title(c, txt, x, y, size, colr, maxw):
    sz = fit(txt, maxw, size, 900); text(c, txt, x, y, sz, "#000000", 0.6, w=900, align="l", shadow=24)
    text(c, txt, x, y, sz, colr, 1, w=900, align="l", stroke=30, stroke_col="#0d1a22"); text(c, txt, x, y, sz, colr, 1, w=900, align="l")

def rain():
    os.makedirs(OUT, exist_ok=True); arr = np.zeros((H, W, 4), np.uint8); c = skia.Surface(arr).getCanvas()
    c.drawImage(N.wash("storm", W, H), 0, 0); c.drawPaint(paint(shader=rad(900, 330, 640, [(0, "#eaf6dc", 0.75), (0.5, "#9dc08a", 0.35), (1, "#16242c", 0.55)])))
    N.thouse(c, 560, 640, 300, "#d9cdb5", "#8a5048", 1.0); N.thouse(c, 1210, 640, 330, "#c9a58a", "#4f6572", 1.0)
    c.drawRect(skia.Rect.MakeLTRB(0, 636, W, H), paint("#35552f")); N.grow(c, [(0, 640), (1280, 640)], 30, 1, 8); N.rain(c, 1.3, 2.4, slant=-0.16)
    for colr, k in (("#0d1a22", 1.0),): circle(c, 935, 210, 300, "#fff3c4", 0.35, blur=70)
    N.you(c, 890, 712, 470, "hold", 0, umb=N.YEL)
    title(c, "DAY", 36, 140, 190, "#ffffff", 420); title(c, "36,500", 36, 330, 230, ACCENT, 640)
    Image.fromarray(arr[:, :, :3].copy()).save(f"{OUT}/thumbnail_rain.png", optimize=True); print("thumbnail_rain.png")

if __name__ == "__main__":
    rain()
