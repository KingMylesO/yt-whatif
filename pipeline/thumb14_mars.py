"""Batch 14 thumbnail (1280x720) for b14_mars: Mars with a cutaway window and one sleeping cell. Text: STILL ASLEEP? (no title words)."""
import os, sys
import numpy as np, skia
sys.path.insert(0, "/home/claude/proj")
from common2 import *
from PIL import Image
import scenes_b14_mars as M
W, H = 1280, 720
OUT = "/home/claude/out/b14"

def title(c, txt, x, y, size, colr, maxw):
    sz = fit(txt, maxw, size, 900); text(c, txt, x, y, sz, "#000000", 0.6, w=900, align="l", shadow=24)
    text(c, txt, x, y, sz, colr, 1, w=900, align="l", stroke=26, stroke_col="#140616"); text(c, txt, x, y, sz, colr, 1, w=900, align="l")

def main():
    os.makedirs(OUT, exist_ok=True); arr = np.zeros((H, W, 4), np.uint8); c = skia.Surface(arr).getCanvas()
    c.drawImage(M.bg_img("space", W, H), 0, 0); x, y, R = 880, 400, 440
    circle(c, x, y, R * 1.1, "#ff8a5c", 0.5, blur=60); M.mars(c, x, y, R, 20, glow=0)
    # cutaway window: salt crust, soil, cavity
    c.save(); p = skia.Path(); R_ = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - 300, y - 230, x + 340, y + 230), 46, 46); p.addRRect(R_); c.clipPath(p, doAntiAlias=True)
    c.drawPaint(paint("#5b2030")); c.drawRect(skia.Rect.MakeXYWH(x - 400, y + 130, 900, 200), paint("#46182a")); M.pebbles(c, 1280, y - 60, y + 240, 60, ["#8a3c40", "#a4503f", "#43203a"], 5, (8, 24)); c.save(); c.translate(x - 380, 0); M.crystals(c, 800, y - 290, 150, 12); c.restore()
    oval(c, x + 15, y + 65, 275, 155, "#1d0a16"); circle(c, x + 15, y + 65, 240, M.TEAL, 0.35, blur=60); c.restore()
    c.drawRRect(R_, paint("#fff3e2", 1, stroke=14))
    M.bug(c, x + 5, y + 78, 185, 0.4); [text(c, "z", x + 215 + k * 52, y - 70 - k * 62, 70 + 30 * k, "#ffffff", 1, w=900, stroke=14, stroke_col="#140616") for k in range(3)]
    title(c, "STILL", 36, 130, 200, "#ffffff", 560); title(c, "ASLEEP?", 36, 610, 180, ACCENT, 560)
    Image.fromarray(arr[:, :, :3].copy()).save(f"{OUT}/thumbnail_mars.png", optimize=True); print("thumbnail_mars.png")

if __name__ == "__main__":
    main()
