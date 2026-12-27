"""Batch 12 thumbnail (1280x720) for b12_venus: one big subject, the glass cloud home (aqua air inside) floating over burnt-orange
Venus clouds. Text: NO FLOOR (no title words), Inter Display 900,
#FFC93C + white with a dark navy outline."""
import sys, os
import numpy as np, skia
sys.path.insert(0, "/home/claude/proj")
from common2 import *
from PIL import Image
import scenes_b12_venus as B
W, H = 1280, 720
OUT = "/home/claude/out/b12"

def title(c, txt, x, y, size, colr="#ffffff", maxw=640, align="l"):
    sz = fit(txt, maxw, size, 900)
    text(c, txt, x, y, sz, "#000000", 0.6, w=900, align=align, shadow=24)
    text(c, txt, x, y, sz, colr, 1, w=900, align=align, stroke=26, stroke_col="#0b1030")
    text(c, txt, x, y, sz, colr, 1, w=900, align=align)

def venus():
    os.makedirs(OUT, exist_ok=True)
    arr = np.zeros((H, W, 4), np.uint8); c = skia.Surface(arr).getCanvas()
    fill_bg(c, W, H, "#b23c10", "#ffb23e"); B.tile(c, B.wisp_img(5, "#ffd9a0"), W, 0, 0.667, 300, 0.7)
    B.decks(c, W, H, 9, alt=36, ys=(0.66, 0.80, 0.93))
    B.glow(c, 860, 330, 560, "#fff3c0", 0.95, 0.5); B.home(c, 860, 335, 385, 0.0)
    title(c, "NO", 44, 455, 230, ACCENT, 600); title(c, "FLOOR", 44, 628, 200, "#ffffff", 620)
    Image.fromarray(arr[:, :, :3].copy()).save(f"{OUT}/thumbnail_venus.png", optimize=True); print("thumbnail_venus.png")

if __name__ == "__main__":
    venus()
