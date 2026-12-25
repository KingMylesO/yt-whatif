"""Batch 11 thumbnail (1280x720) for b11_hiddenplanet: one big dark icy ghost planet (the video's hidden-planet motif:
pink dashed rim, glowing '?') pulling on clustered distant orbits with pink tug lines; the Sun as a tiny far-off spark.
Text: SOMETHING'S / OUT THERE (no title words), Inter Display 900, #FFC93C with a dark navy outline."""
import sys, os
import numpy as np, skia
sys.path.insert(0, "/home/claude/proj")
from common2 import *
from PIL import Image
import scenes_b11_hidden as Q
W, H = 1280, 720
OUT = "/home/claude/out/b11"

def title(c, txt, x, y, size, colr="#ffffff", maxw=700, align="l"):
    sz = fit(txt, maxw, size, 900)
    text(c, txt, x, y, sz, "#000000", 0.6, w=900, align=align, shadow=24)
    text(c, txt, x, y, sz, colr, 1, w=900, align=align, stroke=18, stroke_col="#0b1030")
    text(c, txt, x, y, sz, colr, 1, w=900, align=align)

def hiddenplanet():
    os.makedirs(OUT, exist_ok=True)
    arr = np.zeros((H, W, 4), np.uint8); c = skia.Surface(arr).getCanvas()
    Q._LK[0] = "hp"
    c.drawImage(Q.bg_img(W, H), 0, 0); stars(c, W, H, 0, 1.0, seed=29, twinkle=False)
    # clustered orbits around a tiny Sun (lower left), tugged by the planet
    sx, sy = 250, 600
    objs = []
    for k, (A, e, ang) in enumerate(Q.tno_set(sx, sy, 520, n=6, seed=5, base=-15)):
        Q.orbit(c, sx, sy, A, e, ang, Q.ICE, 0.55, w=3, ty=0.55)
        ox, oy = Q.opos(sx, sy, A, e, ang, 2.6 + 0.1 * k, 0.55)
        circle(c, ox, oy, 7, Q.ICE); objs.append((ox, oy))
    Q.sunpt(c, sx, sy, 9, 0.0)
    px, py = 940, 330
    for ox, oy in objs[:5]: Q.tug(c, px, py, ox, oy, 0.0, 1.0, w=4)
    # the big hidden planet
    R = 250
    circle(c, px, py, R * 1.7, Q.PINK, 0.16, blur=R * 0.6)
    c.drawCircle(px, py, R, paint(shader=rad(px - R * 0.45, py - R * 0.5, R * 1.7, [(0, "#7a95b3", 1), (0.5, "#1c2c44", 1), (1, "#03060c", 1)])))
    c.drawCircle(px, py, R, paint(Q.PINK, 0.95, stroke=12, dash=([62, 30], 0)))
    text(c, "?", px, py + 10, 300, "#000000", 0.5, w=900, shadow=30)
    text(c, "?", px, py + 10, 300, Q.PINK2, 0.95, w=900)
    title(c, "SOMETHING'S", 36, 120, 132, ACCENT, 640)
    title(c, "OUT THERE", 40, 270, 132, "#ffffff", 640)
    Image.fromarray(arr[:, :, :3].copy()).save(f"{OUT}/thumbnail_hiddenplanet.png", optimize=True); print("thumbnail_hiddenplanet.png")

if __name__ == "__main__":
    hiddenplanet()
