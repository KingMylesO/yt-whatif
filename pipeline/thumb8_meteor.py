"""Batch 08 thumbnail (1280x720) for b8_meteor: a meteor storm bursting from one radiant over the pine-night hill with
the lone watcher, in the video's green-black look. Text: 40 PER SECOND (no title words), Inter Display 900, #FFC93C."""
import sys, os, math, random
import numpy as np, skia
sys.path.insert(0, "/home/claude/proj")
from common2 import *
from PIL import Image
import scenes_b8_meteor as M
W, H = 1280, 720
OUT = "/home/claude/out/b8"

def title(c, txt, x, y, size, colr="#ffffff", maxw=700, align="l"):
    sz = fit(txt, maxw, size, 900)
    text(c, txt, x, y, sz, "#000000", 0.6, w=900, align=align, shadow=24)
    text(c, txt, x, y, sz, colr, 1, w=900, align=align, stroke=18, stroke_col="#0b1030")
    text(c, txt, x, y, sz, colr, 1, w=900, align=align)

def meteor():
    os.makedirs(OUT, exist_ok=True)
    arr = np.zeros((H, W, 4), np.uint8); c = skia.Surface(arr).getCanvas()
    c.drawImage(M.bg_img(W, H), 0, 0); stars(c, W, H, 0, 1.0, seed=18, twinkle=False)
    rx, ry = 860, 170
    c.drawCircle(rx, ry, 260, paint(shader=rad(rx, ry, 260, [(0, "#c6ff5e", 0.30), (1, "#c6ff5e", 0)])))
    rng = random.Random(5)
    cols = ["#e8fff0", "#e8fff0", "#fff3c4", "#8dffc0", "#ffd9a8", "#bfe8ff"]
    for k in range(95):
        ang = rng.uniform(0, 2 * math.pi); d0 = rng.uniform(40, 560); L = rng.uniform(60, 220) * (0.6 + d0 / 560)
        x0, y0 = rx + math.cos(ang) * d0, ry + math.sin(ang) * d0
        x1, y1 = x0 + math.cos(ang) * L, y0 + math.sin(ang) * L
        colr = rng.choice(cols); w = rng.uniform(2.5, 7)
        c.drawLine(x0, y0, x1, y1, paint(shader=lin(x0, y0, x1, y1, [(0, colr, 0), (1, colr, 0.95)]), stroke=w))
        circle(c, x1, y1, w * 2.4, colr, 0.35, blur=w * 1.4); circle(c, x1, y1, w * 0.7, "#ffffff")
    # one big fireball streak for contrast
    x0, y0, x1, y1 = 1260, 0, 980, 330
    c.drawLine(x0, y0, x1, y1, paint(shader=lin(x0, y0, x1, y1, [(0, "#fff3c4", 0), (1, "#fffbe8", 1)]), stroke=18))
    circle(c, x1, y1, 46, "#fff1c4", 0.55, blur=20); circle(c, x1, y1, 13, "#ffffff")
    M.radiant(c, rx, ry, 0.0, 1.0)
    # hill + watcher (stage is 1920x1080; scale to 1280x720)
    c.save(); c.scale(W / 1920, H / 1080); M.land(c, 0.0, hy=930); c.restore()
    title(c, "40 PER", 40, 470, 175, ACCENT, 620)
    title(c, "SECOND", 44, 625, 150, "#ffffff", 600)
    Image.fromarray(arr[:, :, :3].copy()).save(f"{OUT}/thumbnail_meteor.png", optimize=True); print("thumbnail_meteor.png")

if __name__ == "__main__":
    meteor()
