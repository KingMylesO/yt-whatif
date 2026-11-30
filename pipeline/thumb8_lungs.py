"""Batch 08 thumbnail (1280x720) for b8_lungs: one big cut-away bird with its air sacs and stiff lung, a glowing
one-way air loop running through it, on a saturated sky. Built from the video's own helpers.
Text: BREATHE / ONE WAY (no title words)."""
import sys, os, math
import numpy as np, skia
sys.path.insert(0, "/home/claude/proj")
from common2 import *
from PIL import Image
import scenes_b8_lungs as L
W, H = 1280, 720
OUT = "/home/claude/out/b8"

def title(c, txt, x, y, size, colr="#ffffff", maxw=600, align="l"):
    sz = fit(txt, maxw, size, 900)
    text(c, txt, x, y, sz, "#000000", 0.5, w=900, align=align, shadow=24)
    text(c, txt, x, y, sz, colr, 1, w=900, align=align, stroke=18, stroke_col="#0b1030")
    text(c, txt, x, y, sz, colr, 1, w=900, align=align)

def lungs():
    os.makedirs(OUT, exist_ok=True)
    arr = np.zeros((H, W, 4), np.uint8); c = skia.Surface(arr).getCanvas()
    fill_bg(c, W, H, "#0d8fb8", "#ff8a5c")
    c.drawPaint(paint(shader=rad(900, 330, 560, [(0, "#ffffff", 0.35), (1, "#ffffff", 0)])))
    for i in range(6):  # faint air streaks
        y = 90 + i * 110
        p = skia.Path(); p.moveTo(-40, y); p.cubicTo(300, y - 40, 700, y + 40, 1320, y)
        c.drawPath(p, paint("#ffffff", 0.12, stroke=5))
    s = 200; x, y = 975, 420
    L.bird_body(c, x, y, s, 0.6, sac_inf=(1.0, 1.0), glow_lung=1.0)
    # one-way loop arrows through the body (the motif)
    loop = [(x - 1.5 * s, y - 1.25 * s), (x - 1.0 * s, y - 0.75 * s), (x - 0.2 * s, y + 0.05 * s), (x + 0.55 * s, y + 0.3 * s),
            (x + 0.85 * s, y - 0.1 * s), (x + 0.45 * s, y - 0.45 * s), (x - 0.4 * s, y - 0.43 * s), (x - 0.75 * s, y + 0.05 * s)]
    pth = L.smooth_path(loop)
    c.drawPath(pth, paint(ACCENT, 0.45, stroke=34, blur=10))
    c.drawPath(pth, paint("#0b1030", 1, stroke=24)); c.drawPath(pth, paint(ACCENT, 1, stroke=15))
    for q in (0.25, 0.55, 0.85):
        ax, ay = L.along(loop, q); bx, by = L.along(loop, q + 0.02)
        an = math.atan2(by - ay, bx - ax)
        L.arrowhead(c, bx + math.cos(an) * 4, by + math.sin(an) * 4, an, 54, "#0b1030")
        L.arrowhead(c, bx, by, an, 44, ACCENT)
    title(c, "BREATHE", 40, 300, 190, ACCENT, 600)
    title(c, "ONE WAY", 44, 480, 170, "#ffffff", 560)
    Image.fromarray(arr[:, :, :3].copy()).save(f"{OUT}/thumbnail_lungs.png", optimize=True); print("thumbnail_lungs.png")

if __name__ == "__main__":
    lungs()
