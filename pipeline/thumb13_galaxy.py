"""Batch 13 thumbnail (1280x720) for b13_galaxy: one big subject, Andromeda filling the sky over dark rooftops, with the front-row
deckchair for scale. Text: 50/50 ODDS (no title words), Inter Display 900, #FFC93C + white with a dark navy outline."""
import sys, os
import numpy as np, skia
sys.path.insert(0, "/home/claude/proj")
from common2 import *
from PIL import Image
import scenes_b13_galaxy as G
W, H = 1280, 720
OUT = "/home/claude/out/b13"

def title(c, txt, x, y, size, colr="#ffffff", maxw=640, align="l"):
    sz = fit(txt, maxw, size, 900); text(c, txt, x, y, sz, "#000000", 0.6, w=900, align=align, shadow=24)
    text(c, txt, x, y, sz, colr, 1, w=900, align=align, stroke=26, stroke_col="#0b1030"); text(c, txt, x, y, sz, colr, 1, w=900, align=align)

def galaxy():
    os.makedirs(OUT, exist_ok=True)
    s = G.buf(W, H, True); c = s.getCanvas(); G.ink(c, W, H, 1, 171, 1.0, "#0a0420", "#4a1658"); it = []
    u, v, col_, w = G.band(); a = math.radians(-24); it.append((700 + (u * math.cos(a) - v * math.sin(a)) * 900, 330 + (u * math.sin(a) + v * math.cos(a)) * 900, col_, w * 1.6))
    for sd in (4, 14, 24):
        P, rgb, w = G.spiral("ember", 30000, seed=sd); X, Y = G.cam(P, 830, 300, 610, 24, 62, 30, 6); it.append((X, Y, rgb, w * 0.72))
    G.glowpts(c, W, H, it, gain=1.35, bloom=1.0, q=1, fine=1.2, bc=3.0, bw=14); G.glow(c, 830, 300, 210, "#fff0c0", 0.75)
    G.ground(c, W, H, "town", 40); G.seat(c, 1010, 700, 190, 0.4)
    title(c, "50/50", 40, 440, 270, ACCENT, 640); title(c, "ODDS", 44, 625, 170, "#ffffff", 560)
    arr = np.zeros((H, W, 4), np.uint8); s.draw(skia.Surface(arr).getCanvas(), 0, 0)
    Image.fromarray(arr[:, :, :3].copy()).save(f"{OUT}/thumbnail_galaxy.png", optimize=True); print("thumbnail_galaxy.png")

if __name__ == "__main__":
    galaxy()
