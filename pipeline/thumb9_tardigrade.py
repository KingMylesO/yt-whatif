"""Batch 09 thumbnail (1280x720) for b9_tardigrade: one big water bear in a glowing microscope field, half of it still a
dried amber tun and the front half bursting back to life as a water drop lands. Text: DRIED. / ALIVE. (no title words).
Built from the video's own helpers (scenes_b9_tardigrade)."""
import sys, os, math
import numpy as np, skia
sys.path.insert(0, "/home/claude/proj")
from common2 import *
from PIL import Image
import scenes_b9_tardigrade as TD
W, H = 1280, 720
OUT = "/home/claude/out/b9"

def title(c, txt, x, y, size, colr="#ffffff", maxw=600, align="l"):
    sz = fit(txt, maxw, size, 900)
    text(c, txt, x, y, sz, "#000000", 0.5, w=900, align=align, shadow=24)
    text(c, txt, x, y, sz, colr, 1, w=900, align=align, stroke=18, stroke_col="#0b1030")
    text(c, txt, x, y, sz, colr, 1, w=900, align=align)

def tardigrade():
    os.makedirs(OUT, exist_ok=True)
    arr = np.zeros((H, W, 4), np.uint8); c = skia.Surface(arr).getCanvas()
    fill_bg(c, W, H, "#1a0b2c", "#3a1650")
    cx, cy, R = 860, 370, 330
    c.drawPaint(paint(shader=rad(cx, cy, R * 1.5, [(0, "#7a3fa0", 0.9), (0.6, "#4a2b63", 0.5), (1, "#4a2b63", 0)])))
    TD.lens(c, cx, cy, R, colr="#5fe3ff")
    circle(c, cx + 30, cy + 20, 250, "#7ff0c0", 0.25, blur=90)
    TD.bear(c, cx + 10, cy + 40, 175, 0.4, walk=0.8, glow=0.8)
    # water drop landing + splash rings
    TD.droplet(c, cx + 170, cy - 210, 46)
    for k in range(3):
        circle(c, cx + 170, cy - 150, 40 + k * 26, "#5fe3ff", 0.6 - k * 0.18, stroke=5)
    # a dried tun waiting beside it
    TD.bear(c, cx - 230, cy + 190, 70, 0.0, walk=0, tun=1)
    title(c, "DRIED.", 40, 250, 190, "#ffffff", 560)
    title(c, "ALIVE.", 44, 450, 200, ACCENT, 560)
    Image.fromarray(arr[:, :, :3].copy()).save(f"{OUT}/thumbnail_tardigrade.png", optimize=True); print("thumbnail_tardigrade.png")

if __name__ == "__main__":
    tardigrade()
