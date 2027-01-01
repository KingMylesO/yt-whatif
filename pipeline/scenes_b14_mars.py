"""Batch 14 scenes: What If Mars Is Alive Right Now? (+ teaser and "No Spacesuit" Shorts).

Look "ant farm": a glass-fronted cutaway of Martian ground that a small LIFT rides down through. Rust strata, rose sky, plum depths,
TEAL for water, ice and life; cream specimen labels. Motifs: the DEPTH RULER on the left (0 / 2 mm / 10 m / 11.5 km, not to scale),
the lift with its suited passenger, and the sleeping cell in a nightcap ("the neighbour", always an imagined one).
One panel per narration line: fn(c, t, v, S); t = seconds since the panel began, v(f, d, k) = progress of a beat at fraction f of line (first + k).
"""
from common2 import *
import numpy as np, cv2
import geo

W, H = 1920, 1080
RUST, ROSE, PLUM, INK, CREAM, TEAL, ICE, SAND, GOLD = "#b8482c", "#f0a58f", "#3a1428", "#1d0a16", "#fbf0e2", "#5fd6c6", "#bff3ea", "#f4cfa6", "#FFC93C"
VIO, RED = "#a86bff", "#e2372b"
LINR = skia.SamplingOptions(skia.FilterMode.kLinear)

# ------------------------------------------------------------------ cached backdrops
def buf(w, h, opaque=True):
    return skia.Surface.MakeRaster(skia.ImageInfo.Make(int(w), int(h), skia.kRGBA_8888_ColorType, skia.kOpaque_AlphaType if opaque else skia.kPremul_AlphaType))

def _wave(rng, x, amp):
    p = [rng.random() * 6.28 for _ in range(3)]
    return amp * (0.6 * math.sin(x / 420 + p[0]) + 0.3 * math.sin(x / 170 + p[1]) + 0.1 * math.sin(x / 70 + p[2]))
def band(c, w, h, y, colr, seed, amp=18):
    pts = [(x, y + _wave(random.Random(seed), x, amp)) for x in range(0, int(w) + 41, 40)]
    c.drawPath(poly(pts + [(w + 40, h + 40), (0, h + 40)]), paint(colr)); return pts
def pebbles(c, w, y0, y1, n, cols, seed, r=(5, 22)):
    rng = random.Random(seed)
    for _ in range(n):
        x, y = rng.random() * w, rng.uniform(y0, y1); q = rng.uniform(*r) * (0.6 + 0.4 * rng.random()); k = rng.choice(cols)
        c.save(); c.translate(x, y); c.rotate(rng.uniform(-30, 30)); oval(c, 0, 0, q * 1.35, q, k); oval(c, -q * 0.25, -q * 0.3, q * 0.7, q * 0.35, "#ffffff", 0.16); c.restore()
def grain(c, w, h, y0=0, n=None, a=0.07, seed=3):
    rng = random.Random(seed)
    for _ in range(n or int(w * h / 1300)):
        circle(c, rng.random() * w, rng.uniform(y0, h), rng.uniform(1, 2.4), "#ffffff" if rng.random() < 0.5 else "#000000", a)
def vig(c, w, h, a=0.3): c.drawPaint(paint(shader=rad(w / 2, h / 2, 0.72 * max(w, h), [(0, "#000000", 0), (0.5, "#000000", 0), (1, "#000000", a)])))
def mesa(c, x, y, w, h_, colr):
    c.drawPath(poly([(x - w / 2, y), (x - w * 0.34, y - h_ * 0.55), (x - w * 0.3, y - h_), (x + w * 0.26, y - h_), (x + w * 0.31, y - h_ * 0.5), (x + w / 2, y)]), paint(colr))
def crystals(c, w, y, h_, seed, colrs=("#fff8ee", "#f6dcd2", "#e9c3bd", "#ffffff"), a=1.0):
    """a crust of see-through salt: packed facets"""
    rng = random.Random(seed); x = -40
    while x < w + 40:
        bw = rng.uniform(46, 110); top = y + rng.uniform(-16, 14); b = y + h_ + rng.uniform(-18, 22); k = rng.choice(colrs); m = x + bw * rng.uniform(0.35, 0.65)
        c.drawPath(poly([(x, top + 14), (m, top), (x + bw + 8, top + 18), (x + bw + 4, b - 12), (m + 6, b), (x + 4, b - 20)]), paint(k, a))
        c.drawPath(poly([(m, top), (x + bw + 8, top + 18), (x + bw + 4, b - 12), (m + 6, b)]), paint("#c98f92", 0.22 * a))
        line(c, x + 12, top + 24, x + 10, b - 40, "#ffffff", 5, 0.55 * a); x += bw

@lru_cache(maxsize=40)
def bg_img(kind, w, h):
    s = buf(w, h); c = s.getCanvas(); rng = random.Random(14); g = 0.68 * h
    def strata(y0, cols, step, seed):
        y = y0
        for k, q in enumerate(cols): band(c, w, h, y, q, seed + k); y += step * (0.8 + 0.4 * rng.random())
    def sky(top, bot): c.drawPaint(paint(shader=lin(0, 0, 0, g, [(0, top, 1), (1, bot, 1)])))
    if kind == "day":
        sky("#d98f6c", "#fbe3c4"); [mesa(c, x * w, g + 10, q * w, z * h, k) for x, q, z, k in ((0.16, 0.34, 0.17, "#dfa07f"), (0.62, 0.3, 0.12, "#dfa07f"), (0.93, 0.34, 0.22, "#cf8464"))]
        strata(g, ["#c9603e", "#b8482c", "#9c3a28", "#7e2c26"], 0.085 * h, 1); pebbles(c, w, g + 30, h, 70, ["#8c3324", "#d67a55", "#a84431"], 2)
    elif kind == "polar":
        sky("#0b1230", "#31466f"); [circle(c, rng.random() * w, rng.random() * g * 0.9, rng.choice([1.5, 2, 3]), "#ffffff", rng.uniform(0.4, 0.9)) for _ in range(90)]
        mesa(c, 0.25 * w, g + 10, 0.4 * w, 0.14 * h, "#3c5480"); mesa(c, 0.85 * w, g + 10, 0.4 * w, 0.2 * h, "#34496f")
        strata(g, ["#dff2fb", "#b9d8ea", "#8a6f8e", "#5a3550"], 0.07 * h, 4); pebbles(c, w, g + 90, h, 40, ["#9fc4dc", "#6c4a68"], 5)
    elif kind == "dusk":
        sky("#4b2f4a", "#b5a3ad"); c.drawCircle(0.72 * w, 0.6 * h, 0.4 * h, paint(shader=rad(0.72 * w, 0.6 * h, 0.4 * h, [(0, "#cfeaff", 0.95), (0.3, "#8fc3e8", 0.55), (1, "#8fc3e8", 0)])))
        circle(c, 0.72 * w, 0.6 * h, 0.026 * h, "#ffffff"); mesa(c, 0.2 * w, g + 10, 0.4 * w, 0.17 * h, "#6b3a47"); mesa(c, 0.95 * w, g + 10, 0.3 * w, 0.13 * h, "#6b3a47")
        strata(g, ["#7c3436", "#66282f", "#4f1f2b", "#3a1428"], 0.085 * h, 7); pebbles(c, w, g + 30, h, 60, ["#5c2430", "#9a4a42"], 8)
    elif kind in ("salt", "saltnight"):
        n = kind == "saltnight"; c.drawPaint(paint(shader=lin(0, 0, 0, 0.2 * h, [(0, "#1a2145" if n else "#e9a582", 1), (1, "#46537f" if n else "#fbe3c4", 1)])))
        band(c, w, h, 0.33 * h, "#5b2030" if n else "#8f3527", 11, 10); crystals(c, w, 0.18 * h, 0.2 * h, 12, ("#b9c6e6", "#99a5cf", "#8a90c0", "#cfdaf5") if n else ("#fff8ee", "#f6dcd2", "#eecac2", "#ffffff"))
        strata(0.56 * h, ["#4a1a2b" if n else "#782b27", "#3c1426" if n else "#64232a", "#300f20" if n else "#4c1a28"], 0.15 * h, 13); pebbles(c, w, 0.47 * h, h, 90, ["#6c2a38", "#a4503f", "#7c3040"] if not n else ["#5c2b45", "#713650", "#43203a"], 14, (8, 34))
    elif kind == "pore":  # inside a pore in the salt: macro
        c.drawPaint(paint(shader=rad(0.5 * w, 0.5 * h, 0.7 * w, [(0, "#8d4a5c", 1), (0.6, "#54233c", 1), (1, "#2c0f22", 1)])))
        for sgn in (0, 1):
            for k in range(13):
                x = (k + rng.random() * 0.5) * w / 12; L_ = rng.uniform(0.07, 0.17) * h; y = h if sgn else 0; d = -1 if sgn else 1; b = rng.uniform(70, 130)
                c.drawPath(poly([(x - b, y), (x - b * 0.3, y + d * L_), (x + b * 0.3, y + d * L_ * 0.85), (x + b, y)]), paint(rng.choice(["#f3cfca", "#ffe9e0", "#d99a9f"]), 0.85)); line(c, x - b * 0.25, y + d * L_ * 0.9, x - b * 0.7, y + d * 6, "#ffffff", 4, 0.5)
    elif kind == "ice":
        fill_bg(c, w, h, "#4c1c33", "#2a0e22"); strata(0.12 * h, ["#552038", "#451930", "#3a1428", "#2f1024", "#260c1e"], 0.19 * h, 21); pebbles(c, w, 0, h, 80, ["#6b2c44", "#7c3a4b", "#341124"], 22, (8, 30))
        for _ in range(17):
            x, y, r = rng.random() * w, rng.uniform(0.05, 0.97) * h, rng.uniform(40, 150); pts = [(x + math.cos(k / 9 * 6.28) * r * rng.uniform(0.8, 1.25) * 1.5, y + math.sin(k / 9 * 6.28) * r * rng.uniform(0.25, 0.42)) for k in range(9)]
            c.drawPath(poly(pts), paint("#8fe6dc", 0.5)); c.drawPath(poly(pts), paint("#dffcf7", 0.7, stroke=4)); line(c, x - r * 0.7, y - r * 0.12, x + r * 0.3, y - r * 0.18, "#ffffff", 5, 0.6)
    elif kind == "rock":
        fill_bg(c, w, h, "#241226", "#120818"); cols = ["#2e1a33", "#38203a", "#2a1730", "#402440"]
        for j in range(-1, 9):
            for i in range(-1, 15):
                x, y = (i + 0.5 * (j % 2)) * w / 13, j * h / 8; pts = [(x + rng.uniform(4, 22), y + rng.uniform(4, 20)), (x + w / 13 - rng.uniform(4, 20), y + rng.uniform(4, 22)), (x + w / 13 - rng.uniform(4, 22), y + h / 8 - rng.uniform(4, 18)), (x + rng.uniform(4, 20), y + h / 8 - rng.uniform(4, 20))]
                c.drawPath(poly(pts), paint(rng.choice(cols), 1)); c.drawPath(poly(pts), paint("#ffffff", 0.05, stroke=3))
    elif kind == "lab":
        fill_bg(c, w, h, "#134048", "#0a2530"); [line(c, 0, k * 80, w, k * 80, "#9ff0e2", 2, 0.07) for k in range(1, int(h / 80) + 1)]; [line(c, k * 80, 0, k * 80, h, "#9ff0e2", 2, 0.07) for k in range(1, int(w / 80) + 1)]
    elif kind == "paper":
        fill_bg(c, w, h, "#fdf3e4", "#f1d9bd"); [line(c, 0, k * 64, w, k * 64, "#b8482c", 2, 0.09) for k in range(1, int(h / 64) + 1)]; line(c, 0.085 * w, 0, 0.085 * w, h, "#b8482c", 3, 0.2)
    elif kind == "space":
        fill_bg(c, w, h, "#1a0a1c", "#34142f"); [circle(c, rng.random() * w, rng.random() * h, rng.choice([1.5, 2, 2, 3]), rng.choice(["#ffffff", "#ffe3cf", "#cfeaff"]), rng.uniform(0.35, 0.95)) for _ in range(int(w * h / 9000))]
    elif kind == "seventies":
        c.drawPaint(paint("#f3d9a4")); ks = ["#e9b04a", "#dd7a34", "#b8482c", "#6e2a26"]
        for k, q in enumerate(ks): R_ = (1.02 - 0.15 * k) * h; c.drawCircle(w * 0.5, h * 1.06, R_, paint(q))
        c.drawCircle(w * 0.5, h * 1.06, 0.42 * h, paint("#f3d9a4"))
    elif kind == "white":
        sky("#9fc7df", "#eaf6fa"); mesa(c, 0.2 * w, g + 10, 0.5 * w, 0.2 * h, "#c4dfeb"); mesa(c, 0.8 * w, g + 10, 0.5 * w, 0.14 * h, "#d3e8f0")
        band(c, w, h, g, "#ffffff", 31); band(c, w, h, g + 0.07 * h, "#8a7468", 32); band(c, w, h, g + 0.17 * h, "#6f5b53", 33); pebbles(c, w, g + 0.1 * h, h, 50, ["#a08a7c", "#594740"], 34)
    grain(c, w, h, a=0.05 if kind not in ("space", "lab") else 0.02); vig(c, w, h, 0.34 if kind not in ("paper", "day", "white", "seventies") else 0.16)
    return s.makeImageSnapshot()
def bg(c, kind, w=None, h=None, dy=0, z=1.0, cx=None, cy=None):
    w, h = w or W, h or H; im = bg_img(kind, w, h)
    if z == 1.0 and dy == 0: c.drawImage(im, 0, 0); return
    cx, cy = cx if cx is not None else w / 2, cy if cy is not None else h / 2
    c.drawImageRect(im, skia.Rect.MakeXYWH(cx - cx * z, cy - cy * z + dy, w * z, h * z), LINR)
def GW(c): return c.getBaseLayerSize().width()

# ------------------------------------------------------------------ text
def T(c, s, x, y, size, colr=CREAM, a=1.0, maxw=1500, align="c", sc=INK, w=900):
    if a <= 0.003: return
    sz = fit(s, maxw, size, w); text(c, s, x, y + (1 - eout(a)) * 18, sz, colr, clamp(a), w=w, align=align, stroke=sz * 0.14 if sc else 0, stroke_col=sc or INK)
def tag(c, s, x, y, p, size=40, kind="cream", rot=0.0, sub=None):
    """specimen label: cream card with a coloured edge; stays inside the frame"""
    if p <= 0: return
    w = GW(c); f = font(size, 800); tw_ = f.measureText(s); f2 = font(size * 0.68, 700, "Inter"); t2 = f2.measureText(sub) if sub else 0; m = max(tw_, t2)
    if m + 1.7 * size > w - 50: k = (w - 50) / (m + 1.7 * size); size *= k; f = font(size, 800); tw_ = f.measureText(s); f2 = font(size * 0.68, 700, "Inter"); t2 = f2.measureText(sub) if sub else 0; m = max(tw_, t2)
    bw, bh = m + 1.7 * size, size * (2.55 if sub else 1.6); x = clamp(x, bw / 2 + 20, w - bw / 2 - 20)
    fill, ink, ed = {"cream": (CREAM, INK, RUST), "teal": ("#0f3d42", ICE, TEAL), "ink": (INK, CREAM, ROSE), "gold": (GOLD, INK, INK), "red": (RED, "#ffffff", INK)}[kind]
    k = lerp(0.75, 1, eback(p)); a = clamp(p * 3); c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k)
    rrect(c, -bw / 2 + 5, -bh / 2 + 9, bw, bh, 10, "#000000", 0.32 * a); rrect(c, -bw / 2, -bh / 2, bw, bh, 10, fill, a); rrect(c, -bw / 2 + 9, -bh / 2 + 10, size * 0.18, bh - 20, 4, ed, a)
    ox = size * 0.14
    c.drawString(s, ox - tw_ / 2, (size * 0.36 if not sub else -size * 0.16), f, paint(ink, a))
    if sub: c.drawString(sub, ox - t2 / 2, size * 0.82, f2, paint(ink, 0.8 * a))
    c.restore()
def math_(c, p, x=1700, y=1020): tag(c, "OUR ROUGH MATH", x, y, p, 32, "ink")

# ------------------------------------------------------------------ characters and props
def bug(c, x, y, s, t=0.0, awake=0.0, colr=TEAL, a=1.0, cap=True, rot=0.0, happy=True):
    """the neighbour: one imagined cell. awake 0..1 opens the eyes; s = half length"""
    if a <= 0.003: return
    br = 1 + 0.025 * math.sin(t * (1.6 + 2 * awake)); c.save(); c.translate(x, y); c.rotate(rot); c.scale(br, 2 - br); dk = mix(colr, INK, 0.55)
    for k in range(18):  # fringe
        an = k / 18 * 6.283; ex, ey = math.cos(an) * s * 0.98, math.sin(an) * s * 0.6; w_ = math.sin(t * (2 + 5 * awake) + k * 1.3) * 0.1 * s
        line(c, ex, ey, ex * 1.14 + w_ * 0.6, ey * 1.24 + w_ * 0.4, colr, max(2, s * 0.045), 0.9 * a)
    R_ = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-s, -s * 0.6, s, s * 0.6), s * 0.6, s * 0.6)
    c.drawRRect(R_, paint(mix(colr, INK, 0.12), a)); c.drawRRect(R_, paint(shader=rad(-s * 0.35, -s * 0.35, s * 1.5, [(0, "#ffffff", 0.55), (0.45, "#ffffff", 0.05), (1, INK, 0.3)]), a=a)); c.drawRRect(R_, paint(dk, a, stroke=max(2.5, s * 0.055)))
    pth = skia.Path()  # coiled DNA
    for k in range(25):
        q = k / 24; px, py = -s * 0.72 + q * s * 0.62, s * 0.08 + math.sin(q * 15 + t) * s * 0.14
        (pth.moveTo if k == 0 else pth.lineTo)(px, py)
    c.drawPath(pth, paint(RUST, 0.75 * a, stroke=max(2, s * 0.05)))
    for dx in (0.18, 0.58):
        ex, ey = dx * s, -s * 0.08
        if awake > 0.5: circle(c, ex, ey, s * 0.14, "#ffffff", a); circle(c, ex + s * 0.03, ey + s * 0.01, s * 0.075, INK, a); circle(c, ex + s * 0.05, ey - s * 0.03, s * 0.025, "#ffffff", a)
        else:
            p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(ex - s * 0.12, ey - s * 0.1, ex + s * 0.12, ey + s * 0.1), 10, 160); c.drawPath(p, paint(INK, a, stroke=max(2.5, s * 0.05)))
    p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(0.28 * s, s * 0.1, 0.48 * s, s * 0.28), *((15, 150) if happy else (195, 150))); c.drawPath(p, paint(INK, a, stroke=max(2, s * 0.04)))
    if cap and awake < 0.5:
        q = poly([(s * 0.02, -s * 0.52), (s * 0.78, -s * 0.5), (s * 0.98, -s * 0.98), (s * 0.42, -s * 1.02)]); c.drawPath(q, paint(RUST, a)); rrect(c, -s * 0.02, -s * 0.62, s * 0.84, s * 0.16, s * 0.08, CREAM, a); circle(c, s * 1.02, -s * 0.94, s * 0.11, CREAM, a)
    c.restore()
def zzz(c, x, y, s, t, a=1.0, colr=CREAM):
    for k in range(3):
        q = (t * 0.33 + k / 3) % 1; al = a * math.sin(q * 3.14); text(c, "z", x + (q * 1.5 + 0.12 * math.sin(q * 9)) * s, y - q * 1.7 * s, s * (0.4 + 0.5 * q), colr, al, w=900, stroke=s * 0.09, stroke_col=INK)
def conan(c, x, y, s, t=0.0, a=1.0, tough=True, colr="#f08c84"):
    """Deinococcus: four round cells in a cluster"""
    for dx, dy in ((-0.48, 0.45), (0.48, 0.45), (-0.48, -0.45), (0.48, -0.45)):
        circle(c, x + dx * s, y + dy * s, s * 0.58, mix(colr, INK, 0.5), a); circle(c, x + dx * s, y + dy * s, s * 0.52, colr, a); circle(c, x + dx * s - s * 0.15, y + dy * s - s * 0.18, s * 0.16, "#ffffff", 0.45 * a)
    for sg in (-1, 1):
        circle(c, x + sg * 0.42 * s, y - 0.34 * s, s * 0.15, "#ffffff", a); circle(c, x + sg * 0.39 * s, y - 0.32 * s, s * 0.08, INK, a)
        if tough: line(c, x + sg * 0.66 * s, y - 0.68 * s, x + sg * 0.22 * s, y - 0.52 * s, INK, s * 0.1, a)
    line(c, x - 0.16 * s, y + 0.16 * s, x + 0.16 * s, y + 0.16 * s, INK, s * 0.08, a)
    rrect(c, x - s * 1.02, y - s * 0.98, s * 2.04, s * 0.2, s * 0.08, RUST, a); c.drawPath(poly([(x + s, y - s * 0.9), (x + s * 1.5, y - s * (1.12 + 0.06 * math.sin(t * 5))), (x + s * 1.4, y - s * 0.72)]), paint(RUST, a))
def suit(c, x, y, h, a=1.0, face=1, wave=0.0, helmet=True):
    """passenger in a suit, feet at (x, y)"""
    o = INK; w_ = h * 0.035
    def part(x0, y0, x1, y1, wd, k=CREAM): line(c, x0, y0, x1, y1, o, wd + 2 * w_, a); line(c, x0, y0, x1, y1, k, wd, a)
    K, L_ = (CREAM, CREAM) if helmet else ("#2f9a90", "#3c4a72")  # no helmet = everyday clothes
    if helmet: rrect(c, x - face * h * 0.26 - h * 0.08, y - h * 0.72, h * 0.18, h * 0.36, h * 0.05, "#8b6b70", a)
    for sg in (-1, 1): part(x + sg * h * 0.08, y - h * 0.36, x + sg * h * 0.09, y - h * 0.05, h * 0.11, L_); rrect(c, x + sg * h * 0.09 - h * 0.08 + face * h * 0.02, y - h * 0.07, h * 0.16, h * 0.07, h * 0.03, RUST, a)
    part(x - h * 0.15, y - h * 0.62, x - h * 0.24, y - h * 0.4, h * 0.09, K); part(x + h * 0.15, y - h * 0.62, x + h * (0.24 + 0.08 * wave), y - h * (0.4 + 0.45 * wave), h * 0.09, K)
    rrect(c, x - h * 0.17, y - h * 0.7, h * 0.34, h * 0.38, h * 0.09, K, a); rrect(c, x - h * 0.17, y - h * 0.7, h * 0.34, h * 0.38, h * 0.09, o, a, stroke=w_); rect(c, x - h * 0.15, y - h * 0.52, h * 0.3, h * 0.05, RUST if helmet else CREAM, a)
    if helmet:
        circle(c, x, y - h * 0.84, h * 0.17, CREAM, a); circle(c, x, y - h * 0.84, h * 0.17, o, a, stroke=w_); rrect(c, x - h * 0.12 + face * h * 0.02, y - h * 0.91, h * 0.24, h * 0.15, h * 0.07, "#2b6b74", a); rrect(c, x - h * 0.08 + face * h * 0.02, y - h * 0.89, h * 0.09, h * 0.04, h * 0.02, "#ffffff", 0.7 * a)
    else:
        circle(c, x, y - h * 0.83, h * 0.125, "#a8694a", a); circle(c, x, y - h * 0.83, h * 0.125, o, a, stroke=w_ * 0.8)
        p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x - h * 0.135, y - h * 0.975, x + h * 0.135, y - h * 0.72), 175, 190); p.close(); c.drawPath(p, paint("#2a1620", a))
        for dx in (-0.03, 0.065): circle(c, x + dx * h, y - h * 0.82, h * 0.016, o, a)
def lift(c, x, y, s, t=0.0, btn=None, a=1.0, door=0.0, cable=True):
    """glass lift car; (x, y) = centre, s = half height"""
    w_ = s * 0.66
    if cable:
        for dx in (-0.1, 0.1): line(c, x + dx * s, y - s, x + dx * s, -50, "#1a0c14", 7, a); line(c, x + dx * s, y - s, x + dx * s, -50, "#8d7a80", 3, a)
    circle(c, x, y, s * 1.5, "#ffe2a8", 0.16 * a, blur=s * 0.3)
    rrect(c, x - w_, y - s, 2 * w_, 2 * s, s * 0.12, "#4a2a30", a); rrect(c, x - w_ * 0.88, y - s * 0.84, 1.76 * w_, 1.66 * s, s * 0.06, "#ffe6b8", a)
    suit(c, x, y + s * 0.8, s * 1.32, a, wave=0.0)
    for sg in (-1, 1): x0 = x + sg * w_ * 0.44 + sg * door * w_ * 0.8; rect(c, x0 - w_ * 0.44, y - s * 0.84, w_ * 0.88, 1.66 * s, "#bff3ea", 0.2 * a * (1 - 0.6 * door)); line(c, x0 - sg * w_ * 0.42, y - s * 0.82, x0 - sg * w_ * 0.42, y + s * 0.8, "#4a2a30", 4, 0.28 * a * (1 - door))
    rrect(c, x - w_, y - s, 2 * w_, 2 * s, s * 0.12, INK, a, stroke=max(4, s * 0.05)); rrect(c, x - w_ * 0.5, y - s * 1.0, w_, s * 0.15, 4, INK, a)
    if btn: text(c, btn, x, y - s * 0.925, s * 0.12, GOLD, a, w=800)
def rover(c, x, y, s, t=0.0, a=1.0, colr=CREAM):
    for dx in (-0.8, -0.05, 0.75): circle(c, x + dx * s, y - 0.2 * s, 0.22 * s, INK, a); circle(c, x + dx * s, y - 0.2 * s, 0.11 * s, "#8b6b70", a)
    line(c, x - 0.8 * s, y - 0.25 * s, x - 0.3 * s, y - 0.55 * s, INK, 0.07 * s, a); line(c, x + 0.75 * s, y - 0.25 * s, x - 0.3 * s, y - 0.55 * s, INK, 0.07 * s, a)
    rrect(c, x - 0.95 * s, y - 0.92 * s, 1.75 * s, 0.42 * s, 0.08 * s, colr, a); rrect(c, x - 0.95 * s, y - 0.92 * s, 1.75 * s, 0.42 * s, 0.08 * s, INK, a, stroke=0.045 * s); rect(c, x - 0.9 * s, y - 0.74 * s, 1.65 * s, 0.07 * s, RUST, a)
    rrect(c, x - 1.25 * s, y - 1.1 * s, 0.42 * s, 0.34 * s, 0.05 * s, "#6b5560", a); line(c, x + 0.5 * s, y - 0.9 * s, x + 0.5 * s, y - 1.5 * s, INK, 0.09 * s, a); rrect(c, x + 0.3 * s, y - 1.72 * s, 0.5 * s, 0.26 * s, 0.05 * s, colr, a); rrect(c, x + 0.3 * s, y - 1.72 * s, 0.5 * s, 0.26 * s, 0.05 * s, INK, a, stroke=0.04 * s); circle(c, x + 0.66 * s, y - 1.59 * s, 0.07 * s, "#2b6b74", a)
def viking(c, x, y, s, a=1.0, arm=0.0):
    for dx in (-0.95, 0.0, 0.95): line(c, x + dx * s * 0.6, y - 0.55 * s, x + dx * s, y - 0.05 * s, INK, 0.07 * s, a); oval(c, x + dx * s, y - 0.03 * s, 0.17 * s, 0.05 * s, "#8b6b70", a)
    b = poly([(x - 0.75 * s, y - 0.55 * s), (x + 0.75 * s, y - 0.55 * s), (x + 0.88 * s, y - 0.7 * s), (x + 0.75 * s, y - 0.9 * s), (x - 0.75 * s, y - 0.9 * s), (x - 0.88 * s, y - 0.7 * s)]); c.drawPath(b, paint("#e9e2d6", a)); c.drawPath(b, paint(INK, a, stroke=0.045 * s))
    for dx in (-0.45, 0.35): rrect(c, x + dx * s - 0.08 * s, y - 1.3 * s, 0.16 * s, 0.42 * s, 0.04 * s, "#cfc4b6", a); rrect(c, x + dx * s - 0.08 * s, y - 1.3 * s, 0.16 * s, 0.42 * s, 0.04 * s, INK, a, stroke=0.035 * s); rect(c, x + dx * s - 0.02 * s, y - 1.25 * s, 0.04 * s, 0.2 * s, INK, a)
    line(c, x - 0.05 * s, y - 0.9 * s, x - 0.05 * s, y - 1.55 * s, INK, 0.045 * s, a); oval(c, x - 0.05 * s, y - 1.68 * s, 0.3 * s, 0.27 * s, "#e9e2d6", a); oval(c, x - 0.05 * s, y - 1.68 * s, 0.3 * s, 0.27 * s, INK, a, stroke=0.04 * s); circle(c, x - 0.05 * s, y - 1.68 * s, 0.05 * s, RUST, a)
    if arm >= 0: ex, ey = x + (1.15 + 0.45 * arm) * s, y - (0.55 - 0.5 * arm) * s; line(c, x + 0.8 * s, y - 0.72 * s, ex, ey, INK, 0.08 * s, a); line(c, x + 0.8 * s, y - 0.72 * s, ex, ey, "#cfc4b6", 0.04 * s, a); rrect(c, ex - 0.08 * s, ey - 0.05 * s, 0.2 * s, 0.13 * s, 0.03 * s, "#8b6b70", a)
def insight(c, x, y, s, a=1.0):
    for sg in (-1, 1): oval(c, x + sg * 1.05 * s, y - 0.72 * s, 0.62 * s, 0.13 * s, "#2b6b74", a); oval(c, x + sg * 1.05 * s, y - 0.72 * s, 0.62 * s, 0.13 * s, INK, a, stroke=0.04 * s); line(c, x + sg * 0.3 * s, y - 0.1 * s, x + sg * 0.55 * s, y, INK, 0.06 * s, a)
    line(c, x - 0.3 * s, y - 0.35 * s, x - 0.55 * s, y, INK, 0.06 * s, a); line(c, x + 0.3 * s, y - 0.35 * s, x + 0.55 * s, y, INK, 0.06 * s, a)
    rrect(c, x - 0.48 * s, y - 0.78 * s, 0.96 * s, 0.4 * s, 0.06 * s, CREAM, a); rrect(c, x - 0.48 * s, y - 0.78 * s, 0.96 * s, 0.4 * s, 0.06 * s, INK, a, stroke=0.045 * s)
    dx = x + 2.0 * s; p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(dx - 0.3 * s, y - 0.32 * s, dx + 0.3 * s, y + 0.3 * s), 180, 180); p.close(); c.drawPath(p, paint(CREAM, a)); c.drawPath(p, paint(INK, a, stroke=0.045 * s))
    q = skia.Path(); q.moveTo(x + 0.45 * s, y - 0.45 * s); q.cubicTo(x + 0.9 * s, y + 0.15 * s, x + 1.3 * s, y, dx - 0.3 * s, y - 0.03 * s); c.drawPath(q, paint(INK, a, stroke=0.04 * s))
def molecule(c, x, y, s, kind, a=1.0, rot=0.0):
    A, B = {"H2": ("#ffffff", "#ffffff"), "CO": ("#4b3a44", RED), "O2": (RED, RED), "H2O": ("#ffffff", TEAL)}[kind]
    c.save(); c.translate(x, y); c.rotate(rot); r1, r2 = (s * 0.42, s * 0.42) if kind in ("H2", "O2") else (s * 0.5, s * 0.5)
    for dx, k, r in ((-0.38, A, r1), (0.38, B, r2)): circle(c, dx * s, 0, r + s * 0.08, INK, a); circle(c, dx * s, 0, r, k, a); circle(c, dx * s - r * 0.3, -r * 0.3, r * 0.25, "#ffffff", 0.5 * a)
    c.restore()
def drop(c, x, y, s, a=1.0, colr=TEAL):
    p = skia.Path(); p.moveTo(x, y - s); p.cubicTo(x + s * 0.3, y - s * 0.35, x + s * 0.7, y, x + s * 0.7, y + s * 0.35); p.arcTo(skia.Rect.MakeLTRB(x - s * 0.7, y - s * 0.35, x + s * 0.7, y + s * 1.05), 0, 180, False); p.cubicTo(x - s * 0.7, y, x - s * 0.3, y - s * 0.35, x, y - s); p.close()
    c.drawPath(p, paint(colr, a)); oval(c, x - s * 0.28, y + s * 0.35, s * 0.12, s * 0.24, "#ffffff", 0.7 * a)
def sheet(c, x, y, w, h, colr=CREAM, a=1.0, r=16): rrect(c, x + 8, y + 12, w, h, r, "#000000", 0.3 * a); rrect(c, x, y, w, h, r, colr, a)
def mrock(c, x, y, r, seed=4, a=1.0, colr="#7c3a30", rot=0.0):
    rng = random.Random(seed); pts = []
    for k in range(13): an = k / 13 * 6.283 + rot; q = r * rng.uniform(0.78, 1.06); pts.append((x + math.cos(an) * q * 1.15, y + math.sin(an) * q * 0.9))
    c.drawPath(poly(pts), paint(colr, a)); c.drawPath(poly(pts), paint(shader=rad(x - r * 0.4, y - r * 0.5, r * 1.9, [(0, "#ffffff", 0.3), (0.5, "#000000", 0), (1, "#000000", 0.5)]), a=a)); c.drawPath(poly(pts), paint(INK, a, stroke=max(3, r * 0.05)))

# ------------------------------------------------------------------ Mars globe
@lru_cache(maxsize=3)
def mtex(kind="mars"):
    Wt, Ht = 1024, 512; rs = np.random.RandomState(6); n = np.zeros((Ht, Wt), np.float32)
    for g, a in ((6, 1.0), (14, 0.6), (34, 0.35), (90, 0.18)):
        q = rs.rand(g // 2, g).astype(np.float32) - 0.5; q = np.concatenate([q, q[:, :1]], 1); n += a * cv2.resize(q, (Wt, Ht), interpolation=cv2.INTER_CUBIC)
    lat = 90 - (np.arange(Ht) + 0.5) / Ht * 180; C = lambda h_: np.array(rgb(h_), np.float32)
    f = np.clip((n + 0.35) / 0.8, 0, 1)[:, :, None]; o = C("#d9744a") * (1 - f) + C("#f0a878") * f; d = np.clip((-n - 0.22) / 0.12, 0, 1)[:, :, None] * 0.75; o = o * (1 - d) + C("#7c2f2a") * d
    if kind == "sea": w_ = np.clip((0.42 - n) / 0.02, 0, 1)[:, :, None]; o = o * (1 - w_) + (C("#1f8f95") * (0.8 + 0.5 * f)) * w_
    cap = (np.abs(lat)[:, None] + n * 9) > np.where(lat > 0, 74, 80)[:, None]; o[cap] = C("#fdf6ee")
    return np.ascontiguousarray(np.dstack([np.clip(o, 0, 255), np.full((Ht, Wt), 255)]).astype(np.uint8))
_MG = {}
def mars(c, x, y, R, rot=0.0, kind="mars", a=1.0, sun=(-0.6, 0.45, 0.66), glow=0.3, mixsea=0.0):
    r = int(min(R, 300)) // 4 * 4
    if r < 4: circle(c, x, y, R, "#e9895a", a); return
    if r not in _MG:
        nx, ny, nz, al = geo._disk(r); tr = math.radians(12); y2 = ny * math.cos(tr) + nz * math.sin(tr); z2 = -ny * math.sin(tr) + nz * math.cos(tr)
        L = np.array(sun) / np.linalg.norm(sun); lam = np.clip(nx * L[0] + ny * L[1] + nz * L[2], 0, 1); sh = 0.22 + 0.85 * lam
        _MG[r] = ((np.arctan2(nx, z2) / (2 * np.pi) + 0.5).astype(np.float32) * 1024, ((0.5 - np.arcsin(np.clip(y2, -1, 1)) / np.pi) * 512).astype(np.float32), (np.clip(sh, 0, 1.05) * 256).astype(np.uint16)[:, :, None])
    mx, my, sh = _MG[r]; f = lambda k: cv2.remap(mtex(k), (mx + (rot % 360) / 360 * 1024) % 1024, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
    im = f(kind) if mixsea <= 0 else cv2.addWeighted(f("mars"), 1 - mixsea, f("sea"), mixsea, 0)
    im[:, :, :3] = np.minimum((im[:, :, :3].astype(np.uint16) * sh) >> 8, 255).astype(np.uint8); im[:, :, 3] = 255; im = np.ascontiguousarray(im)
    if glow: circle(c, x, y, R * 1.05, "#ffb38a", glow * a, blur=R * 0.1)
    c.save(); p = skia.Path(); p.addCircle(x, y, R); c.clipPath(p, doAntiAlias=True); q = skia.Paint(); q.setAlphaf(a)
    c.drawImageRect(skia.Image.fromarray(im, colorType=skia.kRGBA_8888_ColorType, copy=False), skia.Rect.MakeXYWH(x - R, y - R, 2 * R, 2 * R), LINR, q); c.restore(); circle(c, x, y, R, "#ffd9bd", 0.5 * a, stroke=max(2, R * 0.012))
def eglobe(c, x, y, R, rot=-10, a=1.0): geo.globe(c, x, y, R, rot=rot, a=a)

# ------------------------------------------------------------------ depth ruler + sequencer
STOPS = [("0", "SURFACE"), ("2 mm", "SALT"), ("10 m", "ICE"), ("11.5 km", "ROCK")]
def ruler(c, d, a=1.0):
    """depth ruler, left edge; d = 0..3 (fractions glide between stops)"""
    x, y0, y1 = 64, 190, 890; rrect(c, 22, 120, 214, 840, 24, INK, 0.78 * a); rrect(c, 22, 120, 214, 840, 24, ROSE, 0.35 * a, stroke=3); line(c, x, y0, x, y1, "#8b6b70", 8, a)
    yy = lerp(y0, y1, d / 3); line(c, x, y0, x, yy, TEAL, 8, a)
    for k in range(25): yk = lerp(y0, y1, k / 24); line(c, x - 12, yk, x - 4, yk, "#8b6b70", 2, a)
    for k, (n, s) in enumerate(STOPS):
        y = lerp(y0, y1, k / 3); on = clamp(1 - abs(d - k) * 2); circle(c, x, y, 11, mix("#8b6b70", TEAL, on), a); text(c, n, x + 32, y - 12, 32 + 6 * on, mix("#cbb3b0", "#ffffff", on), a, w=900, align="l"); text(c, s, x + 32, y + 22, 20, mix("#a98f90", TEAL, on), a, w=700, fam="Inter", align="l")
    c.drawPath(poly([(x - 30, yy - 16), (x - 2, yy), (x - 30, yy + 16)]), paint(GOLD, a)); text(c, "not to scale", 129, 938, 18, "#cbb3b0", a, w=600, fam="Inter")

def seq(c, t, S, panels, fade=0.4):
    """panels: fn (one line each) or (fn, n_lines)"""
    i = 0; P = []
    for p in panels: fn, n = p if isinstance(p, tuple) else (p, 1); P.append((fn, i, n)); i += n
    for j, (fn, i, n) in enumerate(P):
        st = 0.0 if j == 0 else S.ls(i) - 0.28; en = S.ls(P[j + 1][1]) - 0.28 if j + 1 < len(P) else 1e9
        if t < st or t > en + fade: continue
        v = lambda f, d=0.5, k=0, i=i: prog(t, S.lt(i + k, f), d)
        with Layer(c, 1.0 if j == 0 else ease(prog(t, st, fade))): fn(c, t - st, v, S)
def scene(panels, depth=None):
    def f(c, W_, H_, t, S):
        seq(c, t, S, panels)
        if depth is not None: ruler(c, depth(t, S) if callable(depth) else depth)
    return f

# =================================================================== HOOK / TITLE / RULES / CARDS
def hook0(c, t, v, S):
    z = 1 + 0.05 * t; bg(c, "salt", z=z, cx=960, cy=560)
    c.save(); c.translate(960, 560); c.scale(z, z); c.translate(-960, -560)
    oval(c, 960, 620, 330, 150, INK, 0.85); circle(c, 960, 620, 360, TEAL, 0.16, blur=70); bug(c, 950, 640, 150, t); zzz(c, 1120, 540, 70, t); c.restore()
    p = v(0.72, 0.4)
    if p > 0: x = 1480; line(c, x, 420, x, 560, GOLD, 8, p); line(c, x - 30, 420, x + 30, 420, GOLD, 8, p); line(c, x - 30, 560, x + 30, 560, GOLD, 8, p); tag(c, "1–2 mm", x + 170, 490, p, 56, "gold")
    tag(c, "IMAGINED, NOT FOUND", 300, 1010, v(0.2), 34, "ink")
def hook1(c, t, v, S):
    bg(c, "space"); q = ease(v(0.42, 0.7)); mars(c, lerp(960, 560, q), 540, lerp(330, 290, q), t * 5)
    stamp(c, "NO LIFE FOUND. EVER.", 960, 540, v(0.12, 0.35) * (1 - q), 1.0, RED, -8, 120)
    if q > 0:
        c.save(); c.translate((1 - q) * 900, 0); sheet(c, 1010, 200, 700, 660); rect(c, 1060, 250, 600, 16, RUST); T(c, "DECEMBER 2026", 1360, 330, 62, INK, 1, sc=None)
        for k, wd in enumerate((560, 600, 480)): rrect(c, 1080, 400 + k * 42, wd, 16, 8, "#d8bfa8", 1)
        bug(c, 1360, 660, 110, t); rrect(c, 1120, 540, 480, 34, 10, "#e9b9ae"); T(c, "WHERE COULD IT HIDE?", 1360, 800, 46, RUST, v(0.7), 600, sc=None); c.restore()
def hook2(c, t, v, S):
    bg(c, "ice", dy=0); y = lerp(-160, 560, ease(prog(t, 0, 1.6))); lift(c, 960, y, 230, t, "GOING DOWN"); T(c, "LET'S GO AND LOOK", 960, 950, 92, GOLD, v(0.1), 1200)
def title(c, W_, H_, t, S):
    bg(c, "space"); mars(c, 960, 400, 290 + 6 * math.sin(t * 4), 40 + t * 8, glow=0.5)
    pth = skia.Path(); n = int(240 * ease(prog(t, 0.3, 1.8)))
    for k in range(n + 1):
        x = k * 8; f = (x % 640) / 640; y = 400 - (190 * math.exp(-((f - 0.5) / 0.022) ** 2) - 110 * math.exp(-((f - 0.56) / 0.02) ** 2) + 26 * math.exp(-((f - 0.35) / 0.04) ** 2))
        (pth.moveTo if k == 0 else pth.lineTo)(x, y)
    c.drawPath(pth, paint(INK, 0.5, stroke=20)); c.drawPath(pth, paint(ICE, 1, stroke=9))
    T(c, S.opts["l1"], 960, 795, 130, "#ffffff", prog(t, 0.15, 0.4)); T(c, S.opts["l2"], 960, 935, 150, GOLD, prog(t, 0.55, 0.4))
def rules0(c, t, v, S):
    bg(c, "paper"); T(c, "WHAT WOULD IT HAVE TO BE LIKE?", 960, 130, 78, RUST, v(0.3), 1500, sc=None)
    for k, (s, f) in enumerate((("COLD-PROOF", 0.6), ("THIRSTY", 0.72), ("RADIATION-PROOF", 0.84))): p = v(f, 0.35); y = 360 + k * 150; rrect(c, 1080, y - 45, 90, 90, 14, RUST, 1, stroke=8); check(c, 1125, y, 30, p, "#1e9c8a"); T(c, s, 1210, y, 64, INK, v(0.5), 620, "l", sc=None)
    sheet(c, 250, 250, 640, 560); oval(c, 570, 520, 230, 140, "#f1d9bd"); bug(c, 560, 530, 170, t); text(c, "?", 570, 330, 110, RUST, 1, w=900)
    tag(c, "SCHULZE-MAKUCH & FINSTER", 570, 900, v(0.05), 46, "cream", sub="PNAS Nexus, reported December 2026")
def rules1(c, t, v, S):
    bg(c, "day"); rng = random.Random(3)
    for k in range(16):
        x = (rng.random() * 1920 + t * rng.uniform(14, 40)) % 2040 - 60; y = 90 + rng.random() * 480 + 16 * math.sin(t + k); molecule(c, x, y, 34, "H2" if k % 2 else "CO", 1, k * 40 + t * 20)
    for k in range(3): bug(c, 560 + k * 400, 880 + 20 * (k % 2), 92, t + k, 1, cap=False); q = (t * 0.45 + k * 0.3) % 1; molecule(c, 620 + k * 400, lerp(600, 850, q), 34, "CO" if k % 2 else "H2", math.sin(q * 3.14))
    T(c, "EATING THE AIR?", 960, 270, 130, CREAM, v(0.35), 1300); tag(c, "JAN SPACEK · DECEMBER 2026", 960, 440, v(0.03), 44, "cream", sub="Preprint: not yet checked by other scientists")
def rules2(c, t, v, S):
    bg(c, "paper"); c.save(); c.translate(960, 540); c.rotate(-2); sheet(c, -700, -400, 1400, 800, "#efc79a"); mars(c, -330, 20, 260, 30, glow=0); c.restore()
    for k in range(9): p = clamp(v(0.35, 1.2) * 9 - k); circle(c, lerp(760, 1190, k / 8), 560 - 90 * math.sin(k / 8 * 3.14), 11, RUST, p)
    p = v(0.62, 0.35); xmark(c, 1260, 560, 62, p, RED); T(c, "LOOK HERE", 1290, 740, 110, RUST, p, 620, sc=None); tag(c, "NO MARTIANS FOUND", 960, 1000, v(0.12), 44, "ink")
def rules3(c, t, v, S):
    bg(c, "salt"); lift(c, 760, 540, 330, t, door=ease(v(0.55, 0.8)) * 0)
    sheet(c, 1180, 190, 420, 700, "#4a2a30")
    for k, (n, s) in enumerate(STOPS): p = v(0.3 + k * 0.1, 0.3); y = 290 + k * 165; circle(c, 1275, y, 56, mix("#7a5a5e", GOLD, p)); circle(c, 1275, y, 56, INK, 1, stroke=6); text(c, str(k), 1275, y, 54, INK, 1, w=900); text(c, n, 1360, y, 54, CREAM, 1, w=900, align="l")
def card(c, W_, H_, t, S):
    o = S.opts; d = o["d"]; kind = ("day", "salt", "ice", "rock", "lab", "seventies")[d]; bg(c, kind, z=1 + 0.03 * t); lab = d >= 4 or o["label"] == "BACK ON TOP"; c.drawPaint(paint(INK, 0.34)); p = eout(prog(t, 0, 0.35)); cx = 960 if lab else 1060
    sz = fit(o["text"], 1450, 170, 900); T(c, o["text"], cx, 560, sz, "#ffffff", p, 1450); tag(c, o["label"], cx, 400, prog(t, 0.1, 0.35), 50, "gold"); lw = 620 * eout(prog(t, 0.2, 0.6)); line(c, cx - lw / 2, 690, cx + lw / 2, 690, TEAL, 10)
    if not lab: ruler(c, lerp(max(0, d - 1), d, ease(prog(t, 0.15, 1.0))))

# =================================================================== THE SURFACE
def surf0(c, t, v, S):
    bg(c, "day"); sun(c, 1560, 190, 46, t, glow=0.5); suit(c, 960, 860, 470, wave=0.0); gy = 860
    for y, s, f, k in ((gy - 20, "24 °C", 0.5, "#e8542b"), (gy - 400, "0 °C", 0.82, "#2f8fb0")):
        p = v(f, 0.4); line(c, 1100, y, 1260, y, k, 9, p); rrect(c, 1270, y - 62, 300 * clamp(p * 1.5), 124, 18, k, p); text(c, s, 1420, y, 78, "#ffffff", p, w=900)
    T(c, "FEET", 760, gy - 20, 60, CREAM, v(0.5), 300, "r"); T(c, "HEAD", 760, gy - 400, 60, CREAM, v(0.82), 300, "r"); tag(c, "EQUATOR, NOON", 620, 200, v(0.15), 48)
def surf1(c, t, v, S):
    bg(c, "polar"); q = ease(v(0.25, 2.0)); thermometer(c, 1180, 470, 520, lerp(0, -150, q), 30, -160); suit(c, 720, 880, 400); rng = random.Random(8)
    for k in range(40): x = (rng.random() * 1700 + 250 + 20 * math.sin(t + k)) % 1920; y = (rng.random() * 1080 + t * rng.uniform(30, 70)) % 1080; circle(c, x, y, rng.uniform(2, 5), "#e6f6ff", 0.8)
    tag(c, "POLAR WINTER", 620, 190, v(0.2), 50, "teal")
def surf2(c, t, v, S):
    bg(c, "day"); p = ease(v(0.05, 0.8))
    for x, h_, n, s in ((560, 430, "EARTH'S AIR", "100%"), (960, 4, "MARS'S AIR", "UNDER 1%")): rect(c, x - 130, 800 - h_ * p, 260, h_ * p, "#6fb9e8" if h_ > 9 else "#fff3e2"); rrect(c, x - 130, 370, 260, 430, 10, INK, 1, stroke=6); T(c, s, x, 320, 66, CREAM, p, 340); T(c, n, x, 850, 40, CREAM, p, 340)
    a = v(0.45, 0.4)
    if a > 0:
        x = 1450; g = poly([(x - 120, 380), (x + 120, 380), (x + 95, 800), (x - 95, 800)]); c.save(); c.clipPath(g, doAntiAlias=True); fz = ease(v(0.72, 0.5)); rect(c, x - 130, 520, 260, 300, mix(TEAL, "#e9fbff", fz * (1 - ease(v(0.9, 0.3)))), a)
        for k in range(14): q = (t * 0.9 + k * 0.17) % 1; circle(c, x - 80 + (k * 37) % 160, lerp(790, 525, q), 8 + k % 4 * 4, "#ffffff", 0.7 * ease(v(0.86, 0.3)))
        c.restore(); c.drawPath(g, paint("#ffffff", a, stroke=10)); T(c, "FREEZES", x, 870, 60, ICE, v(0.72) * (1 - v(0.85, 0.2)), 400); T(c, "OR BOILS", x, 870, 60, GOLD, v(0.87), 400)
        smoke(c, x, 380, t, 0.5, v(0.87), col_="#ffffff", rise=420)
def surf3(c, t, v, S):
    bg(c, "day"); sun(c, 1560, 120, 70, t); p = ease(prog(t, 0.2, 0.9))
    for k in range(9): x0, y0 = 1500 - k * 130, 190 + (k % 2) * 30; x1, y1 = x0 - 200, 730; e = lerp(0, 1, clamp(p * 1.6 - k * 0.07)); arrow(c, x0, y0, lerp(x0, x1, e), lerp(y0, y1, e), VIO, 12, 1 if e > 0.05 else 0); q = (t * 0.8 + k * 0.23) % 1; circle(c, lerp(x0, x1, q), lerp(y0, y1, q), 9, "#ffffff", 0.9 * p)
    T(c, "ULTRAVIOLET", 760, 330, 130, "#efe0ff", v(0.35), 900); tag(c, "ALMOST NOTHING IN THE WAY", 760, 470, v(0.5), 44); tag(c, "THE REAL KILLER", 1000, 920, v(0.78, 0.35), 84, "red", -4)
def surf4(c, t, v, S):
    bg(c, "day"); s = 150 * (1 - 0.1 * ease(v(0.75, 1.0))); conan(c, 720, 560, s, t, colr=mix("#f08c84", "#b9a59a", ease(v(0.72, 1.2)))); [line(c, 400 + k * 130, 120, 360 + k * 130, 330, VIO, 12, 0.5 + 0.4 * math.sin(t * 7 + k)) for k in range(6)]
    tag(c, 'NICKNAME: "CONAN"', 720, 880, v(0.3), 50, sub="Deinococcus radiodurans"); p = v(0.66, 0.4)
    if p > 0: clock(c, 1380, 480, 170 * eback(p), ease(v(0.7, 1.8)) * 0.2, p, VIO); T(c, "A FEW HOURS", 1380, 740, 92, GOLD, v(0.78), 760)
def surf5(c, t, v, S):
    q = ease(v(0.45, 1.3)); c.save(); c.translate(0, -q * 650); bg(c, "day")
    rect(c, 0, 1078, 1920, 760, "#5c2029"); c.drawRect(skia.Rect.MakeXYWH(0, 930, 1920, 150), paint(shader=lin(0, 930, 0, 1080, [(0, "#5c2029", 0), (1, "#5c2029", 1)])))
    rrect(c, 560, 1100, 1000, 420, 60, INK); rrect(c, 580, 1120, 960, 380, 50, "#7a3346"); c.save(); c.clipRect(skia.Rect.MakeXYWH(580, 1120, 960, 380)); circle(c, 1060, 1310, 300, "#ffdf9f", 0.3, blur=80); c.restore(); bug(c, 1060, 1350, 140, t); zzz(c, 1230, 1260, 60, t); rrect(c, 760, 1430, 600, 60, 20, RUST); c.restore()
    T(c, "LOOKS DEAD", 1060, 330, 120, CREAM, v(0.1) * (1 - q), 1200); T(c, "THAT'S JUST THE ROOF", 1060, 190, 110, GOLD, v(0.62), 1300)

# =================================================================== THE SALT CRUST
def salt0(c, t, v, S):
    bg(c, "salt", z=1.12, cy=300); q = ease(prog(t, 0.2, 1.4)); lift(c, 700, lerp(40, 330, q), 190, t, "2 mm", cable=True); p = v(0.55, 0.45)
    if p > 0:
        for k in range(2): rrect(c, 1130, 330, 480, 74, 20, [INK, "#e8b23a"][k], p) if k == 0 else rrect(c, 1138, 338, 464, 58, 16, "#e8b23a", p)
        [line(c, 1160 + k * 22, 342, 1160 + k * 22, 392, "#a8761c", 5, p) for k in range(20)]; line(c, 1680, 330, 1680, 404, GOLD, 8, p); line(c, 1655, 330, 1705, 330, GOLD, 8, p); line(c, 1655, 404, 1705, 404, GOLD, 8, p); tag(c, "A COIN, EDGE-ON", 1380, 500, p, 46)
    T(c, "1–2 MILLIMETRES", 1130, 800, 130, CREAM, v(0.35), 1400)
def salt1(c, t, v, S):
    bg(c, "salt"); p = ease(prog(t, 0.3, 1.0))
    for k in range(4): x = 420 + k * 330; arrow(c, x + 60, -20, lerp(x + 60, x, p), lerp(-20, 190, p), VIO, 14); circle(c, x, 215, 40, VIO, 0.55 * clamp(p * 3 - 2) * (0.7 + 0.3 * math.sin(t * 8 + k)), blur=14)
    q = ease(v(0.52, 0.9)); al = 0.34 * q
    for k in range(4): x = 560 + k * 330; c.drawPath(poly([(x - 26, 200), (x + 26, 200), (x + 100, 200 + 620 * q), (x - 60, 200 + 620 * q)]), paint(GOLD, al))
    bug(c, 1060, 660, 130, t); zzz(c, 1220, 580, 56, t); tag(c, "ULTRAVIOLET: BLOCKED", 620, 480, v(0.8), 44, "ink"); tag(c, "A LITTLE DAYLIGHT", 1500, 480, v(0.55), 44, "gold"); T(c, "A CRUST OF SALT", 1060, 930, 110, CREAM, v(0.08), 1200)
def salt2(c, t, v, S):
    bg(c, "salt"); rng = random.Random(2)
    for k in range(36):
        q = (t * rng.uniform(0.28, 0.5) + rng.random()) % 1; x0 = 280 + rng.random() * 1600; x1 = lerp(x0, 1060, 0.35); drop(c, lerp(x0, x1, q * q), lerp(-30, 290, q * q), 17, math.sin(q * 3.14) * clamp(t), "#2fa9a0")
    for k in range(6): x = 480 + k * 230; gl = 0.5 + 0.5 * math.sin(t * 3 + k); circle(c, x, 300, 50, TEAL, 0.5 * gl * v(0.4), blur=22)
    sheet(c, 620, 560, 880, 300, INK, 0.9); T(c, "THIRSTY SALT", 1060, 640, 110, GOLD, v(0.1), 820); T(c, "pulls water straight out of the air", 1060, 770, 50, ICE, v(0.55), 820, sc=None, w=700)
def salt3(c, t, v, S):
    bg(c, "saltnight"); circle(c, 1640, 70, 24, "#fff3e0"); circle(c, 1640, 70, 60, "#fff3e0", 0.2, blur=20); q = ease(v(0.25, 1.4)); rrect(c, 560, 470, 1000, 420, 120, INK, 0.9); c.save(); r_ = skia.Path(); r_.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(576, 486, 968, 388), 106, 106)); c.clipPath(r_, doAntiAlias=True)
    rect(c, 560, 470, 1000, 420, "#4a2440"); lvl = lerp(890, 690, q); pts = [(x, lvl + 9 * math.sin(x / 70 + t * 2)) for x in range(560, 1581, 20)]; c.drawPath(poly(pts + [(1580, 900), (560, 900)]), paint(TEAL, 0.75)); c.drawPath(poly(pts, False), paint("#ffffff", 0.8, stroke=5)); c.restore()
    sw = ease(v(0.62, 0.6)); bug(c, 1060 + 90 * math.sin(t * 0.6) * sw, lvl - 30 + 8 * math.sin(t * 2), 110, t, sw, cap=True); tag(c, "A THIN FILM OF BRINE", 1060, 960, v(0.35), 48, "teal"); T(c, "A SWIMMING POOL", 1060, 565, 76, GOLD, v(0.85, 0.4), 800)
def salt4(c, t, v, S):
    bg(c, "day"); bb = (-82, -40, -54, -5); r = (330, 90, 560, 880); sheet(c, 322, 82, 576, 896); geo.draw_map(c, bb, r, land="#d99a62", sea="#3d98a4", outline_w=3); px, py = geo.lonlat_xy(-69.5, -23.5, bb, r); circle(c, px, py, 30 + 10 * math.sin(t * 4), RED, 0.4); circle(c, px, py, 16, RED); tag(c, "ATACAMA, CHILE", 610, 900, v(0.2), 44)
    p = ease(v(0.3, 0.7)); x, y = 1380, 560; c.save(); c.translate(x, y); c.scale(p, p)
    pts = [(-330, 180), (-300, -60), (-170, -210), (40, -250), (230, -170), (330, 20), (320, 190)]; c.drawPath(poly(pts), paint("#fff8ee")); c.drawPath(poly([(a_ * 0.84, b_ * 0.8 + 20) for a_, b_ in pts]), paint("#f1d5cc")); c.drawPath(poly([(a_ * 0.84, b_ * 0.8 + 20) for a_, b_ in pts]), paint("#37a56b", 1, stroke=36)); c.drawPath(poly(pts), paint(INK, 1, stroke=10))
    for k in range(5): bug(c, -190 + k * 95, 60 - 60 * (k % 2), 40, t + k, 1, "#58c98a", cap=False)
    c.restore(); T(c, "INSIDE A LUMP OF SALT", x, 860, 64, CREAM, v(0.4), 820); tag(c, "DECADES WITHOUT RAIN", x, 950, v(0.68), 42, "gold"); [drop(c, x - 300 + k * 150, 190 + 30 * math.sin(t * 2 + k), 20, v(0.85), "#2fa9a0") for k in range(5)]
def salt5(c, t, v, S):
    bg(c, "salt"); rrect(c, 340, 470, 620, 400, 80, INK, 0.9); rrect(c, 356, 486, 588, 368, 66, "#7a3346"); circle(c, 650, 680, 220, "#ffdf9f", 0.35, blur=60); bug(c, 640, 720, 130, t, 1, cap=False)
    for k, (s, f) in enumerate((("ROOF", 0.1), ("WINDOW", 0.28), ("WATER SUPPLY", 0.45))): p = v(f, 0.3); y = 510 + k * 125; T(c, s, 1160, y, 82, CREAM, p, 620, "l"); check(c, 1080, y, 34, p)
    p = eback(v(0.72, 0.5))
    if p > 0: c.save(); c.translate(1560, 330); c.rotate(4 + 2 * math.sin(t * 2)); c.scale(p, p); rect(c, -10, 50, 20, 130, "#6b4a2f"); sheet(c, -220, -110, 440, 170, GOLD); text(c, "TO LET", 0, -50, 92, INK, 1, w=900); text(c, "cosy, no neighbours", 0, 24, 36, INK, 1, w=700, fam="Inter"); c.restore()

# =================================================================== THE NEIGHBOUR
def cell0(c, t, v, S):
    bg(c, "pore"); p = eback(prog(t, 0.1, 0.6)); q = ease(v(0.42, 0.9)); bug(c, 1080, lerp(540, 400, q), lerp(260, 170, q) * p, t); zzz(c, lerp(1390, 1290, q), lerp(330, 290, q), 74, t, 1 - 0 * q)
    if q > 0: n = 48; [oval(c, 420 + k * 1320 / n + 13, 740, 12, 8, TEAL, clamp(v(0.5, 1.4) * n - k)) for k in range(n)]; line(c, 420, 800, 1740, 800, CREAM, 8, q); [line(c, x, 775, x, 825, CREAM, 8, q) for x in (420, 1740)]; T(c, "5,000 SIDE BY SIDE = 1 MM", 1080, 890, 84, GOLD, v(0.66), 1300); math_(c, v(0.7))
def cell1(c, t, v, S):
    bg(c, "pore"); x, y, R = 700, 540, 290; c.drawCircle(x, y, R, paint(INK, 0.75, stroke=90)); p = ease(v(0.2, 1.6)); a = skia.Path(); a.addArc(skia.Rect.MakeLTRB(x - R, y - R, x + R, y + R), -90, 359.9 * p); c.drawPath(a, paint("#6c3a55", 1, stroke=70, cap="butt"))
    for k in range(12): an = math.radians(k * 30 - 90); line(c, x + math.cos(an) * (R - 35), y + math.sin(an) * (R - 35), x + math.cos(an) * (R + 35), y + math.sin(an) * (R + 35), INK, 4, 0.6)
    q = v(0.45, 0.4); s = skia.Path(); s.addArc(skia.Rect.MakeLTRB(x - R, y - R, x + R, y + R), -92.2, 4.4); c.drawPath(s, paint(GOLD, q, stroke=104, cap="butt")); bug(c, x, y + 20, 110, t); zzz(c, x + 130, y - 50, 50, t)
    T(c, "AWAKE", 1120, 300, 64, CREAM, q, 700, "l"); T(c, "UNDER 100 HOURS", 1120, 385, 92, GOLD, q, 720, "l"); T(c, "ONE MARTIAN YEAR", 1120, 620, 64, CREAM, v(0.78), 700, "l"); T(c, "687 DAYS", 1120, 710, 110, ICE, v(0.84), 700, "l"); tag(c, "ESTIMATE FOR THE PHOENIX LANDING SITE", 1420, 940, v(0.3), 34, "ink")
def cell2(c, t, v, S):
    bg(c, "pore"); k = 0 + (v(0.42, 0.01) > 0) + (v(0.53, 0.01) > 0) + (v(0.66, 0.01) > 0); names = ["WAKES UP", "EATS", "REPAIRS ITSELF", "BACK TO BED"]
    for i, n in enumerate(names): on = i == k; x = 470 + i * 390; rrect(c, x - 175, 170, 350, 110, 20, GOLD if on else INK, 1 if on else 0.6); text(c, n, x, 226, fit(n, 310, 46), INK if on else "#cbb3b0", 1, w=900)
    aw = 1.0 if k < 3 else 0.0; bug(c, 1060, 590, 200 + (8 * math.sin(t * 8) if k == 1 else 0), t, aw)
    if k == 0: T(c, "AWAKE: ABOUT 4 DAYS", 1060, 900, 90, GOLD, v(0.12), 1300)
    if k == 1: [molecule(c, lerp(1750, 1290, (t * 0.9 + j / 3) % 1), 600 + 24 * math.sin(j), 40, "H2" if j % 2 else "CO") for j in range(3)]
    if k == 2: c.save(); c.translate(900, 560); c.rotate(-20 + 18 * math.sin(t * 9)); rrect(c, -14, -140, 28, 150, 10, "#d8c9c0"); circle(c, 0, -150, 36, "#d8c9c0"); rect(c, -14, -196, 28, 44, "#6b3044"); c.restore(); [line(c, 850 + j * 26, 640, 850 + j * 26 + 20, 640 + 30, GOLD, 6, 0.5 + 0.5 * math.sin(t * 9 + j)) for j in range(4)]
    if k == 3: zzz(c, 1290, 470, 80, t); c.save(); rrect(c, 800, 620, 440, 170, 60, RUST); [line(c, 830 + j * 75, 640, 830 + j * 75, 770, ROSE, 8, 0.6) for j in range(6)]; c.restore(); T(c, "SEE YOU NEXT YEAR", 1060, 900, 84, CREAM, v(0.68), 1300)
    tag(c, "ADDED UP OVER ONE MARTIAN YEAR", 1060, 1010, v(0.15) * (k < 3), 34, "ink")
def cell3(c, t, v, S):
    bg(c, "pore"); sheet(c, 330, 170, 720, 720, "#2f3a36"); rrect(c, 330, 170, 720, 720, 16, "#a8714a", 1, stroke=18); T(c, "TODAY'S MENU", 690, 260, 76, CREAM, 1, 600, sc=None)
    T(c, "Soil", 400, 390, 60, "#cfd9d2", v(0.1), 300, "l", sc=None, w=700); T(c, "nearly empty", 980, 390, 50, ROSE, v(0.2), 380, "r", sc=None, w=700); line(c, 400, 390, 510, 390, RED, 8, v(0.3))
    for k, (m, n, f) in enumerate((("H2", "Hydrogen", 0.45), ("CO", "Carbon monoxide", 0.58))): p = v(f); molecule(c, 450, 530 + k * 150, 56, m, p, t * 20); T(c, n, 540, 530 + k * 150, 56, CREAM, p, 440, "l", sc=None, w=800)
    T(c, "from the air, daily", 690, 820, 44, GOLD, v(0.65), 560, sc=None, w=700); bug(c, 1460, 590, 180, t, 1, cap=False)
    for j in range(4): q = (t * 0.55 + j / 4) % 1; molecule(c, lerp(1240 + j * 130, 1540, q * q), lerp(120, 560, q), 38, "H2" if j % 2 else "CO", math.sin(q * 3.14) * v(0.45), 90 * q)
    gl = v(0.78); circle(c, 1460, 590, 260, GOLD, 0.35 * gl * (0.7 + 0.3 * math.sin(t * 9)), blur=60); T(c, "ENERGY", 1460, 860, 90, GOLD, gl, 600)
def cell4(c, t, v, S):
    bg(c, "white"); rng = random.Random(5)
    for k in range(13): bug(c, 320 + k * 122, 905 + 60 * (k % 3) - 40, 44, t + k, 1, rng.choice([TEAL, "#58c98a", "#f0a58f"]), cap=False)
    for k in range(14): q = (t * 0.22 + rng.random()) % 1; molecule(c, 280 + rng.random() * 1560, lerp(200, 830, q), 24, "H2" if k % 2 else "CO", math.sin(q * 3.14), 50 * q)
    T(c, "ANTARCTICA, EARTH", 1060, 180, 110, "#1f4f66", 1, 1300, sc="#ffffff"); tag(c, "WHOLE COMMUNITIES LIVING ON THIN AIR", 1060, 560, v(0.55), 48)
def cell5(c, t, v, S):
    bg(c, "lab"); p = ease(v(0.12, 1.4))
    for x, f, n, k in ((560, 0.86, "THE MODEL", "#ffffff"), (960, 0.42, "REAL MARS", TEAL)): rrect(c, x - 120, 250, 240, 540, 24, INK, 0.7); hh = 520 * f * p; rrect(c, x - 108, 782 - hh, 216, hh, 16, k, 0.85); rrect(c, x - 120, 250, 240, 540, 24, CREAM, 1, stroke=7); T(c, n, x, 850, 48, CREAM, 1, 360); T(c, "H₂", x, 740, 70, INK, 1, 200, sc=None)
    T(c, "TOO MUCH HYDROGEN", 760, 160, 72, GOLD, v(0.3), 900); arrow(c, 1110, 420, 1240, 420, GOLD, 12, v(0.45)); T(c, "SO WHAT'S USING IT?", 1560, 290, 56, CREAM, v(0.45), 600)
    a = v(0.7); rrect(c, 1290, 380, 530, 190, 24, "#0f3d42", a); bug(c, 1400, 476, 62, t, 1, cap=False, a=a); T(c, "LIFE?", 1620, 476, 80, TEAL, a, 300)
    a = v(0.84); rrect(c, 1290, 620, 530, 190, 24, "#4a2a30", a); T(c, "OR A GAP IN", 1555, 685, 62, ROSE, a, 480); T(c, "THE MODEL?", 1555, 755, 62, ROSE, a, 480); tag(c, "ILLUSTRATION, NOT DATA", 1600, 1000, v(0.2), 32, "ink")

# =================================================================== THE DEEP SLEEPERS
def deep0(c, t, v, S):
    z = 1.35; off = lerp(-700, 0, ease(prog(t, 0, 2.2))); c.save(); c.translate(0, -off * 0.22); bg(c, "ice", z=z, cy=540); c.restore(); lift(c, 1060, 520, 250, t, "10 m"); c.drawPath(poly([(1060, 560), (200, 1080), (1920, 1080)]), paint("#ffe2a8", 0.13)); T(c, "WONDERFULLY BORING", 1060, 930, 110, ICE, v(0.55), 1400)
def deep1(c, t, v, S):
    bg(c, "ice"); rng = random.Random(7); rect(c, 0, 0, 1920, 90, "#c9603e"); rect(c, 0, 84, 1920, 12, INK, 0.6)
    for k in range(20): x = 300 + rng.random() * 1560; L_ = rng.uniform(90, 430) * (0.5 + rng.random()); q = (t * rng.uniform(0.5, 0.9) + rng.random()) % 1; y0 = 40; e = y0 + L_ * clamp(q * 1.6); al = 1 - clamp((q - 0.6) / 0.4); line(c, x, y0, x - 50, e, GOLD, 7, al); circle(c, x - 50, e, 12, "#ffffff", al)
    c.drawRect(skia.Rect.MakeXYWH(0, 90, 1920, 990), paint(shader=lin(0, 90, 0, 1080, [(0, RED, 0.34), (0.5, RED, 0.05), (1, RED, 0)]))); bug(c, 1060, 860, 130, t); zzz(c, 1230, 780, 60, t); T(c, "RADIATION", 1500, 210, 84, "#ffd9c9", v(0.1), 600); tag(c, "10 METRES OF BLANKET", 1060, 620, v(0.6), 54)
def deep2(c, t, v, S):
    bg(c, "lab"); k = ease(v(0.1, 0.8)); rrect(c, 420, 270, 560, 520, 40, INK, 0.7); rrect(c, 420, 270, 560, 520, 40, ICE, 1, stroke=8); conan(c, 700, 540, 140, t, colr=mix("#f08c84", "#bfe3ea", k * 0.7)); rng = random.Random(3)
    for j in range(16): circle(c, 440 + rng.random() * 520, 290 + rng.random() * 480, rng.uniform(3, 8), "#ffffff", 0.8 * k)
    bl = v(0.3, 0.3) * (1 - v(0.55, 0.4))
    for j in range(7): x = 480 + j * 72; line(c, x, 100, x, 300 + 420 * ((t * 1.6 + j * 0.3) % 1), GOLD, 9, bl)
    [tag(c, s_, 1450, 380 + k * 140, v(0.06 + 0.11 * k, 0.3) * (1 - v(0.44, 0.3)), 64, k_) for k, (s_, k_) in enumerate((("DRIED", "cream"), ("FROZEN", "teal"), ("BLASTED WITH RADIATION", "gold")))]; n = ease(v(0.62, 1.8)); T(c, "AT 10 METRES:", 1450, 380, 60, CREAM, v(0.5), 700); T(c, "UP TO", 1450, 480, 56, ICE, v(0.62), 600); T(c, f"{int(280 * n)} MILLION", 1450, 590, 130, GOLD, v(0.62, 0.3), 800); T(c, "YEARS", 1450, 715, 110, GOLD, v(0.62, 0.3), 700); tag(c, "WORKED OUT FROM LAB TESTS", 1450, 850, v(0.75), 36, "ink")
def deep3(c, t, v, S):
    bg(c, "ice"); x0, x1, y = 330, 1800, 660; line(c, x0, y, x1, y, CREAM, 10); p = ease(v(0.05, 2.6)); X = lambda m: lerp(x0, x1, (280 - m) / 280)
    for m, s, f in ((280, "280 MILLION YEARS AGO", 0.0), (240, "FIRST DINOSAURS", 0.3), (0, "TODAY", 0.72)): a = v(f) if f else 1; x = X(m); line(c, x, y - 28, x, y + 28, CREAM, 8, a); text(c, s, x + (4 if m == 280 else 0), y + (72 if m != 240 else 128), 40, CREAM, a, w=800, align="l" if m == 280 else ("r" if m == 0 else "l"), stroke=6, stroke_col=INK)
    a = v(0.3); sauropod(c, X(240) + 200, y - 30, 120, "#e9a06a", a, t); bx = lerp(x0 + 90, x1 - 130, p); bug(c, bx, 240, 110, t); zzz(c, bx + 130, 180, 56, t); line(c, bx, 330, bx, y, TEAL, 5, 0.7, dash=([14, 12], 0)); circle(c, bx, y, 18, TEAL); T(c, "STILL WAITING FOR THE ALARM", 1060, 930, 90, GOLD, v(0.72), 1400)
def deep4(c, t, v, S):
    bg(c, "ice"); hit = S.lt(4, 0.8); T_ = prog(t, 0, 0.01) * 0; im = v(0.8, 0.25); q = v(0.72, 0.6); rect(c, 0, 0, 1920, 150, "#c9603e"); rect(c, 0, 144, 1920, 12, INK, 0.6)
    a = 1 - v(0.68, 0.3); T(c, "SURFACE WATER GONE FOR", 1060, 330, 62, CREAM, v(0.1) * a, 1200); T(c, "2 BILLION+ YEARS", 1060, 450, 130, GOLD, v(0.2) * a, 1300); xmark(c, 1500, 720, 50, v(0.42) * a, RED); T(c, "TOO LONG FOR A NAP", 960, 720, 72, CREAM, v(0.42) * a, 900)
    m = ease(v(0.84, 1.2))
    if q > 0 and im < 1: mrock(c, lerp(1700, 1060, q), lerp(-200, 130, q), 62, a=1); line(c, lerp(1700, 1060, q) + 50, lerp(-200, 130, q) - 50, lerp(1700, 1060, q) + 260, lerp(-200, 130, q) - 300, "#ffb35c", 44, 0.6)
    if im > 0: p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(1060 - 260, -40, 1060 + 260, 300), 0, 180); c.drawPath(p, paint("#ffb35c", 0.95 - 0.4 * m)); circle(c, 1060, 150, 300 + 260 * m, "#ffb35c", 0.35 * (1 - m * 0.6), blur=80); oval(c, 1060, 560 + 60, 480 * m, 200 * m, TEAL, 0.75); oval(c, 1060, 620, 480 * m, 200 * m, ICE, 0.9, stroke=6)
    bug(c, 1060, 640 if q > 0 else 900, 105, t, 1.0 if m > 0.5 else 0.0); [zzz(c, 1210, 820, 56, t) if q <= 0 else None]; T(c, "GOOD MORNING", 1060, 940, 100, ICE, v(0.86, 0.3), 1100)

def deep5(c, t, v, S):
    bg(c, "ice"); circle(c, 1060, 470, 460, "#ffe2a8", 0.12, blur=90); lift(c, 1060, 400, 270, t, "11.5 km", door=1 - ease(clamp(t / 2.5)))
    for k in range(3): x = 1400 + k * 90; c.drawPath(poly([(x - 30, 380), (x + 30, 380), (x, 430)]), paint(GOLD, 0.35 + 0.65 * (int(t * 3) % 3 == k)))
    bug(c, 560, 520, 90, t); zzz(c, 680, 450, 46, t)

# =================================================================== THE HIDDEN SEA
def water_cracks(c, t, a=1.0, h=H, w=W, y0=0.0, seed=4):
    rng = random.Random(seed)
    for k in range(11):
        x, y = rng.random() * w, y0 + rng.random() * (h - y0) * 0.3; p = skia.Path(); p.moveTo(x, y)
        for j in range(9): x += rng.uniform(-110, 110); y += rng.uniform(40, 130); p.lineTo(x, y)
        wd = rng.uniform(9, 24); c.drawPath(p, paint("#1b7f86", a, stroke=wd + 9)); c.drawPath(p, paint(TEAL, a * (0.8 + 0.2 * math.sin(t * 2 + k)), stroke=wd * 0.7)); c.drawPath(p, paint("#ffffff", 0.55 * a, stroke=4, dash=([18, 120], -t * 60)))
def sea0(c, t, v, S):
    d = S.le(0) + 0.3; q = ease(clamp(t / d)); off = (q * 5200) % 1080; kinds = ["ice", "ice", "rock", "rock", "rock", "rock"]; i = int(q * 5200 // 1080); c.drawImage(bg_img(kinds[min(i, 5)], W, H), 0, -off); c.drawImage(bg_img(kinds[min(i + 1, 5)], W, H), 0, 1080 - off)
    sp = 4 * q * (1 - q); [line(c, 300 + (k * 173) % 1600, (k * 217 - q * 9000) % 1300 - 100, 300 + (k * 173) % 1600, (k * 217 - q * 9000) % 1300 + 100 * sp, "#ffffff", 4, 0.25 * sp) for k in range(16)]
    lift(c, 820, 540 + 10 * math.sin(t * 20) * sp, 270, t, "HOLD ON"); T(c, f"{0.01 + 11.49 * q:.1f} km", 1400, 540, 190, GOLD, 1, 760); T(c, "DOWN", 1400, 690, 80, CREAM, 1, 400)
def sea1(c, t, v, S):
    bg(c, "dusk"); insight(c, 820, 800, 210); rng = random.Random(1)
    for k in range(5): q = (t * 0.35 + k / 5) % 1; x = 1400; p = skia.Path(); r = 90 + 620 * q; p.addArc(skia.Rect.MakeLTRB(x - r, 1120 - r, x + r, 1120 + r), 190, 160); c.drawPath(p, paint(TEAL, (1 - q) * 0.95, stroke=11))
    sheet(c, 1120, 150, 640, 250, INK); pth = skia.Path()
    for k in range(141): x = 1140 + k * 4.3; e = abs(math.sin((k * 0.09 - t * 2.4))) ** 6; y = 275 + 78 * e * math.sin(k * 1.9 - t * 9); (pth.moveTo if k == 0 else pth.lineTo)(x, y)
    c.drawPath(pth, paint(TEAL, 1, stroke=5)); T(c, "1,300+ MARSQUAKES", 620, 260, 76, GOLD, v(0.42), 720); tag(c, "INSIGHT LANDER, 2018–2022", 640, 370, v(0.1), 40)
def sea2(c, t, v, S):
    bg(c, "rock"); water_cracks(c, t, ease(v(0.1, 1.2))); p = v(0.6, 0.5); x = 1450
    line(c, x, 250, x, 850, GOLD, 10, p); [line(c, x - 40, y, x + 40, y, GOLD, 10, p) for y in (250, 850)]; tag(c, "11.5 km", x + 200, 250, v(0.66), 54, "gold"); tag(c, "20 km", x + 180, 850, v(0.82), 54, "gold"); T(c, "CRACKED ROCK,", 830, 470, 110, CREAM, v(0.05), 1000); T(c, "FULL OF WATER", 830, 600, 110, TEAL, v(0.25), 1000); tag(c, "THE BEST MATCH, NOT A SIGHTING", 830, 790, v(0.4), 42, "ink")
def sea3(c, t, v, S):
    bg(c, "space"); q = ease(v(0.25, 2.0)); mars(c, 760, 540, 360, 60 + t * 6, mixsea=max(q, 0.001)); T(c, "1–2 km DEEP", 1480, 400, 120, TEAL, v(0.45), 760); T(c, "ALL THE WAY ROUND", 1480, 520, 64, CREAM, v(0.5), 760); tag(c, "ONLY IF IT'S LIKE THAT EVERYWHERE", 1480, 660, v(0.1), 36); tag(c, "NOBODY HAS SEEN IT", 1480, 770, v(0.72), 46, "red")
def sea4(c, t, v, S):
    bg(c, "rock"); q = ease(v(0.5, 0.7)); water_cracks(c, t, q * 0.9, seed=9); a = 1 - q
    if a > 0:
        rrect(c, 680, 110, 760, 860, 30, INK, a); rect(c, 700, 130, 720, 110, "#9fd0e8", a); rect(c, 700, 225, 720, 725, "#6b5148", a); tree2(c, 800, 232, 90, a=a); house(c, 1290, 232, 80, a=a); line(c, 1060, 230, 1060, lerp(230, 820, ease(v(0.08, 1.2))), CREAM, 12, a)
        for k in range(6): bug(c, 900 + k * 65, 850 + 30 * (k % 2), 30, t + k, 1, "#58c98a", cap=False, a=a * v(0.25))
        T(c, "EARTH: LIFE AT ~5 km DOWN", 1060, 540, 62, GOLD, v(0.15) * a, 660)
    if q > 0:
        rng = random.Random(11)
        for k in range(17): x, y = 380 + (k % 6) * 272 + rng.uniform(-60, 60), 210 + (k // 6) * 250 + rng.uniform(-60, 60); rrect(c, x - 62, y - 42, 124, 84, 26, "#ffdf9f", q * clamp(v(0.55, 1.5) * 17 - k)); bug(c, x, y + 6, 38, t + k, 1 if k % 3 else 0, TEAL if k % 2 else ROSE, cap=False, a=q * clamp(v(0.55, 1.5) * 17 - k))
        T(c, "POPULATION: UNKNOWN", 1060, 975, 88, GOLD, v(0.72), 1300)
def sea5(c, t, v, S):
    bg(c, "rock"); p = ease(v(0.3, 1.6)); X = [650, 1250]
    for x, d, n, k, s in ((X[0], 11.5, "MARS'S WATER STARTS", TEAL, "11.5 km"), (X[1], 12.26, "DEEPEST HOLE ON EARTH", GOLD, "12.3 km")):
        y1 = 230 + d * 46 * (p if k == GOLD else 1); rect(c, x - 210, 180, 420, 50, "#c9603e" if k == TEAL else "#58a06b"); rect(c, x - 22, 230, 44, y1 - 230, INK); rect(c, x - 13, 230, 26, y1 - 236, k, 0.9); T(c, n, x, 130, 50, CREAM, 1, 560); T(c, s, x + 50, y1 - 30, 88, k, 1 if k == TEAL else v(0.42), 420, "l")
    c.drawPath(poly([(1215, 180), (1250, 60 + 20), (1285, 180)]), paint("#d8c9c0", 1, stroke=8)) if False else None; a = v(0.66); tag(c, "ABOUT 20 YEARS OF DRILLING", 1010, 920, a, 52, "gold"); drop(c, X[0], 230 + 11.5 * 46 + 50, 34, 1)
# =================================================================== HOW WOULD WE KNOW?
def find0(c, t, v, S):
    bg(c, "day"); rover(c, lerp(300, 620, ease(prog(t, 0, 3.0))), 860, 210, t); p = v(0.5); mrock(c, 1400, 800, 150, 9, 1, "#b57a63"); tag(c, "CHEYAVA FALLS", 1400, 530, v(0.72), 56, sub="Jezero Crater, 2024"); arrow(c, 1400, 590, 1400, 660, INK, 12, v(0.72)); tag(c, "PERSEVERANCE", 560, 330, v(0.5), 46)
def spots(c, x, y, s, p=1.0, seed=5, n=26):
    rng = random.Random(seed)
    for k in range(n): X, Y, r = x + rng.uniform(-1, 1) * s * 1.0, y + rng.uniform(-1, 1) * s * 0.55, s * rng.uniform(0.04, 0.1); a = clamp(p * n - k); circle(c, X, Y, r, "#3b1c22", a); circle(c, X, Y, r * 0.62, "#f6e2cf", a)
def find1(c, t, v, S):
    bg(c, "paper"); c.save(); pts = [(300, 760), (250, 480), (420, 230), (760, 170), (1010, 300), (1060, 600), (900, 820), (560, 860)]; c.drawPath(poly([(x + 10, y + 16) for x, y in pts]), paint("#000000", 0.3)); c.clipPath(poly(pts), doAntiAlias=True); rect(c, 200, 100, 900, 800, "#c0714f"); [line(c, 200, 240 + k * 110, 1100, 200 + k * 120, "#f3dccb", 14, 0.8) for k in range(6)]; spots(c, 650, 520, 370, v(0.04, 1.4)); c.restore(); c.drawPath(poly(pts), paint(INK, 1, stroke=9))
    a1, a2 = v(0.25), v(0.52); rrect(c, 1180, 190, 560, 170, 24, "#0f3d42", a1); bug(c, 1290, 278, 58, t, 1, cap=False, a=a1); T(c, "MICROBES?", 1550, 275, 64, TEAL, a1, 340); rrect(c, 1180, 400, 560, 170, 24, "#4a2a30", a2); T(c, "OR JUST CHEMISTRY?", 1460, 485, 64, ROSE, a2, 500)
    T(c, "POTENTIAL", 1460, 690, 84, RUST, v(0.7), 600, sc=None); T(c, "BIOSIGNATURE", 1460, 780, 84, RUST, v(0.72), 600, sc=None); tag(c, "= WE NEED A CLOSER LOOK", 1460, 900, v(0.86), 42, "gold")
def find2(c, t, v, S):
    bg(c, "dusk"); eglobe(c, 1560, 250, 110, -20 + t * 4); q = ease(prog(t, 0.3, 1.6)); cut = v(0.55, 0.3)
    for k in range(7): x = 460 + k * 105; rrect(c, x, 720 + 14 * (k % 2), 46, 190, 20, "#e9e2d6"); rrect(c, x, 720 + 14 * (k % 2), 46, 190, 20, INK, 1, stroke=5); rect(c, x + 6, 790 + 14 * (k % 2), 34, 90, "#b5603f"); rect(c, x, 740 + 14 * (k % 2), 46, 16, RUST)
    for k in range(15): f = k / 14; g = cut * (abs(f - 0.55) < 0.13); circle(c, lerp(900, 1440, f), lerp(690, 300, f) - 90 * math.sin(f * 3.14), 9, GOLD, clamp(q * 15 - k) * (1 - g))
    xmark(c, 1190, 400, 56, cut, RED); tag(c, "BIG LABS: HERE", 1560, 430, v(0.2), 42); tag(c, "ROCK: THERE", 780, 990, v(0.1), 42); tag(c, "JANUARY 2026", 740, 300, v(0.4), 52, "red", sub="Congress stops backing the return plan")
def find3(c, t, v, S):
    c.save(); c.clipRect(skia.Rect.MakeXYWH(0, 0, 955, 1080)); bg(c, "salt", z=1.0); rect(c, 0, 0, 955, 620, "#f0b48c"); rect(c, 0, 600, 955, 480, "#8f3527"); rect(c, 0, 596, 955, 10, INK); pebbles(c, 955, 640, 1070, 26, ["#6c2a38", "#a4503f"], 4); rover(c, 400, 606, 170, t, colr="#e6f0f4"); q = ease(v(0.3, 1.0)); rect(c, 560, 430, 22, 180 + 330 * q, INK); [line(c, 556, 620 + k * 26, 588, 606 + k * 26, "#d8c9c0", 6) for k in range(int(12.5 * q))]; T(c, "2 METRES", 770, 800, 76, GOLD, v(0.45), 330); c.restore()
    c.save(); c.clipRect(skia.Rect.MakeXYWH(965, 0, 955, 1080)); bg(c, "space"); mars(c, 1240, 760, 150, 30, glow=0.2); eglobe(c, 1700, 400, 110); p = ease(v(0.72, 2.0)); [circle(c, lerp(1300, 1660, k / 12), lerp(640, 480, k / 12) - 130 * math.sin(k / 12 * 3.14), 7, CREAM, clamp(p * 13 - k)) for k in range(13)]
    f = p; x, y = lerp(1300, 1660, f), lerp(640, 480, f) - 130 * math.sin(f * 3.14); rrect(c, x - 26, y - 30, 52, 60, 16, CREAM); rrect(c, x - 26, y - 30, 52, 60, 16, INK, 1, stroke=5); rect(c, x - 14, y - 4, 28, 22, RUST); c.restore()
    rect(c, 952, 0, 16, 1080, CREAM); tag(c, "ROSALIND FRANKLIN", 475, 120, v(0.05), 50, sub="Europe, launch planned for 2028"); tag(c, "TIANWEN-3", 1445, 120, v(0.52), 50, sub="China, launch planned for around 2028"); T(c, "BACK ~2031", 1560, 950, 84, GOLD, v(0.85), 620)
def find4(c, t, v, S):
    bg(c, "day"); crystals(c, 440, 720, 90, 5) if False else None; c.save(); c.translate(1250, 0); crystals(c, 420, 720, 70, 5); c.restore(); rover(c, 640, 800, 190, t, colr="#e6f0f4"); q = 0.7 + 0.3 * math.sin(t * 2); rect(c, 820, 620, 20, 190 + 120 * ease(v(0.1, 1.0)), INK)
    bug(c, 1490, 880, 80, t, v(0.7, 0.1)); p = v(0.7); arrow(c, 1490, 540, 1490, 660, GOLD, 16, p); tag(c, "THE SALT'S OVER HERE", 1490, 470, p, 50, "gold"); T(c, "A REAL CHANCE TO LOOK UNDER THE ROOF", 960, 190, 78, CREAM, v(0.05) * (1 - v(0.45)), 1500)

# =================================================================== WHAT IF WE FIND IT
def scientist(c, x, y, h, lean=0.0, coat="#f4f7f8", skin="#8a5a40"):
    c.save(); c.translate(x, y); c.rotate(lean); rrect(c, -h * 0.17, -h * 0.68, h * 0.34, h * 0.68, h * 0.08, coat); rrect(c, -h * 0.17, -h * 0.68, h * 0.34, h * 0.68, h * 0.08, INK, 1, stroke=h * 0.02); line(c, 0, -h * 0.6, 0, -h * 0.05, "#b9c6cb", h * 0.012); circle(c, 0, -h * 0.82, h * 0.13, skin); circle(c, 0, -h * 0.82, h * 0.13, INK, 1, stroke=h * 0.02)
    p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(-h * 0.14, -h * 0.97, h * 0.14, -h * 0.7), 170, 200); p.close(); c.drawPath(p, paint("#2a1620")); line(c, h * 0.12, -h * 0.55, h * 0.34, -h * 0.5, coat, h * 0.1); circle(c, h * 0.37, -h * 0.5, h * 0.045, skin); c.restore()
def microscope(c, x, y, s):
    rrect(c, x - s * 0.6, y - s * 0.14, s * 1.2, s * 0.14, 8, INK); p = skia.Path(); p.moveTo(x + s * 0.4, y - s * 0.1); p.cubicTo(x + s * 0.75, y - s * 0.6, x + s * 0.6, y - s * 1.1, x + s * 0.05, y - s * 1.2); c.drawPath(p, paint(CREAM, 1, stroke=s * 0.16)); rrect(c, x - s * 0.5, y - s * 0.46, s * 0.75, s * 0.09, 4, "#8b6b70"); c.save(); c.translate(x - s * 0.1, y - s * 1.05); c.rotate(-14); rrect(c, -s * 0.11, -s * 0.5, s * 0.22, s * 0.95, 8, CREAM); rrect(c, -s * 0.11, -s * 0.5, s * 0.22, s * 0.95, 8, INK, 1, stroke=5); rrect(c, -s * 0.08, s * 0.4, s * 0.16, s * 0.18, 4, INK); c.restore(); circle(c, x - s * 0.12, y - s * 0.44, s * 0.07, TEAL)
def found0(c, t, v, S):
    bg(c, "lab"); rect(c, 0, 850, 1920, 230, "#0c2028"); rect(c, 0, 850, 1920, 10, TEAL, 0.6); microscope(c, 760, 850, 300); scientist(c, 430, 870, 560, lerp(0, 14, ease(v(0.35, 1.0)))); x, y, R = 1400, 470, 290; circle(c, x, y, R + 14, INK); circle(c, x, y, R, "#153c44"); c.save(); p = skia.Path(); p.addCircle(x, y, R); c.clipPath(p, doAntiAlias=True)
    rng = random.Random(3); [oval(c, x + rng.uniform(-1, 1) * R, y + rng.uniform(-1, 1) * R, rng.uniform(14, 40), rng.uniform(10, 24), "#7c4a3a", 0.8) for _ in range(16)]; q = ease(v(0.6, 1.2)); bug(c, x + lerp(-420, 0, q), y + 10 * math.sin(t * 2), 120, t, 1, cap=False); c.restore(); circle(c, x, y, R, CREAM, 1, stroke=10); T(c, "2031", 1400, 880, 130, GOLD, v(0.15), 500); T(c, "...", 430, 200, 130, CREAM, v(0.85), 300)
def found1(c, t, v, S):
    bg(c, "lab"); oval(c, 540, 840, 420, 26, INK, 0.5); insight(c, 540, 830, 260); rng = random.Random(4); n = int(170 * ease(v(0.42, 1.8)))
    for k in range(n): q = k % 3 - 1; x, y = 540 + (rng.uniform(-0.46, 0.46) * 260 if q == 0 else q * 273 + rng.uniform(-0.5, 0.5) * 270), 830 - (rng.uniform(0.4, 0.76) if q == 0 else rng.uniform(0.66, 0.78)) * 260; circle(c, x, y, rng.uniform(5, 9), "#7ee081", 0.95)
    T(c, "IS IT OURS?", 1380, 220, 130, GOLD, v(0.1), 860); T(c, "ALLOWED ON A LANDER:", 1380, 420, 56, CREAM, v(0.35), 800); T(c, "300,000", 1380, 550, 190, "#7ee081", v(0.55), 820); T(c, "BACTERIAL SPORES", 1380, 690, 72, CREAM, v(0.62), 800); stamp(c, "CLEAN", 1380, 870, v(0.9, 0.3), 1, TEAL, -6, 100)
def helix(c, x, y, h, t, k1, k2, kind=0, a=1.0, w_=70):
    n = 22
    for i in range(n):
        q = i / (n - 1); yy = y - h / 2 + q * h; ph = q * (9.5 if kind == 0 else 4.2) + t * 1.2; x0, x1 = x + math.sin(ph) * w_, x - math.sin(ph) * w_; r = 11 if kind == 0 else 15
        line(c, x0, yy, x1, yy, CREAM, 5, 0.55 * a)
        if kind == 0: circle(c, x0, yy, r, k1, a); circle(c, x1, yy, r, k2, a)
        else: rect(c, x0 - r, yy - r, 2 * r, 2 * r, k1, a); c.drawPath(poly([(x1, yy - r), (x1 + r, yy + r), (x1 - r, yy + r)]), paint(k2, a))
def found2(c, t, v, S):
    bg(c, "lab"); rect(c, 960, 0, 960, 1080, "#4a1f3a", 0.85); a, b = v(0.55), v(0.75); bug(c, 480, 470, 170, t, 1, cap=False); rrect(c, 800, 0, 320, 0, 0, INK) if False else None
    bug(c, 1440, 470, 170, t + 2, 1, VIO, cap=False, rot=180) if False else bug(c, 1440, 470, 170, t + 2, 1, VIO, cap=False); [circle(c, 1440 + math.cos(k * 1.05 + t * 0.3) * 250, 470 + math.sin(k * 1.05 + t * 0.3) * 190, 15, GOLD, b) for k in range(6)]
    T(c, "COUSIN?", 480, 800, 150, TEAL, a, 760); T(c, "STRANGER?", 1440, 800, 150, "#d9b8ff", b, 760); text(c, "or", 960, 480, 90, GOLD, b, w=900, stroke=12, stroke_col=INK)
def found3(c, t, v, S):
    bg(c, "space"); mars(c, 420, 560, 230, 20 + t * 4); eglobe(c, 1540, 560, 230, -20 + t * 4)
    for k in range(7): q = (t * 0.14 + k / 7) % 1; mrock(c, lerp(600, 1360, q), 560 - 210 * math.sin(q * 3.14) + 26 * math.sin(k * 2), 24 + 7 * (k % 3), k + 2, math.sin(q * 3.14) ** 0.5, rot=t + k)
    T(c, "SAME CHEMISTRY = COUSIN", 960, 140, 92, TEAL, v(0.05), 1500); T(c, "ALMOST 400", 960, 860, 120, GOLD, v(0.66), 900); T(c, "MARS ROCKS FOUND ON EARTH", 960, 965, 54, CREAM, v(0.7), 1100)
def found4(c, t, v, S):
    q = ease(v(0.62, 0.8)); bg(c, "space")
    if q < 1:
        with Layer(c, 1 - q): helix(c, 620, 500, 640, t, TEAL, RUST, 0, 1); helix(c, 1300, 500, 640, t, VIO, GOLD, 1, 1, 95); T(c, "US", 620, 920, 90, TEAL, 1, 400); T(c, "THEM", 1300, 920, 90, "#d9b8ff", 1, 400); T(c, "LIFE STARTED TWICE", 960, 110, 100, GOLD, v(0.34), 1300)
    if q > 0:
        rng = random.Random(21)
        for k in range(70): x, y = rng.random() * 1920, rng.random() * 1080; a = q * clamp(v(0.64, 2.0) * 70 - k); circle(c, x, y, 18, TEAL if k % 3 else VIO, 0.35 * a); circle(c, x, y, 7, "#ffffff", a)
        T(c, "PROBABLY ALL OVER THE SKY", 960, 540, 120, GOLD, v(0.78), 1600)

def people0(c, t, v, S):
    bg(c, "day"); x = 1240; b = poly([(x - 110, 760), (x - 110, 330), (x, 130), (x + 110, 330), (x + 110, 760)]); c.drawPath(b, paint(CREAM)); c.drawPath(b, paint(INK, 1, stroke=9)); rect(c, x - 106, 520, 212, 22, RUST); [line(c, x + sg * 90, 690, x + sg * 190, 800, INK, 20) for sg in (-1, 1)]; rrect(c, x - 42, 600, 84, 150, 30, "#4a2a30"); circle(c, x, 400, 38, "#2b6b74"); circle(c, x, 400, 38, INK, 1, stroke=7)
    for k in range(3): suit(c, 480 + k * 190, 860 + 20 * (k % 2), 250, face=1, wave=0.5 + 0.5 * math.sin(t * 4 + k) if k == 1 else 0)
    T(c, "DO WE STILL GO?", 960, 960, 120, GOLD, v(0.35), 1300)
def body(c, x, y, h, colr, a=1.0):
    circle(c, x, y - h * 0.89, h * 0.1, colr, a); rrect(c, x - h * 0.15, y - h * 0.77, h * 0.3, h * 0.4, h * 0.08, colr, a); [line(c, x + sg * h * 0.13, y - h * 0.7, x + sg * h * 0.24, y - h * 0.4, colr, h * 0.075, a) for sg in (-1, 1)]; [line(c, x + sg * h * 0.075, y - h * 0.4, x + sg * h * 0.085, y - h * 0.04, colr, h * 0.11, a) for sg in (-1, 1)]
def people1(c, t, v, S):
    bg(c, "paper"); x, y, h = 620, 980, 880; body(c, x + 8, y + 12, h, "#d8bfa8"); body(c, x, y, h, "#f0c9ae"); rng = random.Random(9); n = 130; q = v(0.25, 1.6)
    for k in range(n):
        r = rng.random()
        if r < 0.5: px, py = x + rng.uniform(-0.12, 0.12) * h, y - rng.uniform(0.42, 0.74) * h
        elif r < 0.62: an, rr = rng.random() * 6.28, rng.random() ** 0.5 * 0.08 * h; px, py = x + math.cos(an) * rr, y - h * 0.89 + math.sin(an) * rr
        else: sg = rng.choice((-1, 1)); px, py = x + sg * h * 0.08 + rng.uniform(-0.03, 0.03) * h, y - rng.uniform(0.06, 0.4) * h
        a = clamp(q * n - k); c.save(); c.translate(px + 3 * math.sin(t * 3 + k), py); c.rotate(k * 47); rrect(c, -14, -6, 28, 12, 6, [TEAL, "#58a06b", RUST, VIO, GOLD][k % 5], a); c.restore()
    T(c, "A WALKING ZOO", 1320, 330, 100, RUST, v(0.05), 860, sc=None); T(c, "~38 TRILLION", 1320, 520, 150, INK, v(0.42), 860, sc=None); T(c, "BACTERIA, ALL TRAVELLING WITH YOU", 1320, 650, 50, INK, v(0.6), 860, sc=None)
def people2(c, t, v, S):
    bg(c, "seventies"); rrect(c, 420, 190, 1080, 700, 40, "#6b5560"); rrect(c, 420, 190, 1080, 700, 40, INK, 1, stroke=10); rrect(c, 500, 320, 920, 500, 24, "#3b1216"); heat = ease(v(0.35, 1.0)); rrect(c, 500, 320, 920, 500, 24, "#ff7a2a", 0.55 * heat); [flame(c, 560 + k * 100, 818, 60 + 14 * (k % 2), t, k, heat) for k in range(9)]; viking(c, 940, 780, 220, arm=-1)
    for k in range(5): circle(c, 1060 + k * 80, 255, 24, CREAM); line(c, 1060 + k * 80, 255, 1060 + k * 80 + 14, 241, INK, 6)
    T(c, "1975", 620, 255, 76, GOLD, v(0.1), 300); tag(c, "ABOUT 112 °C", 480, 980, v(0.38), 60, "red"); tag(c, "30 HOURS", 920, 980, v(0.55), 60, "red"); tag(c, "NOT FOR ASTRONAUTS", 1440, 980, v(0.78), 46, "ink")
def people3(c, t, v, S):
    bg(c, "dusk"); p = eback(prog(t, 0.2, 0.5)); rect(c, 940, 560, 40, 330, "#6b4a2f"); c.save(); c.translate(960, 400); c.scale(p, p); sheet(c, -470, -230, 940, 430, GOLD); rrect(c, -450, -210, 900, 390, 12, INK, 1, stroke=8); T(c, "DO NOT TOUCH", 0, -90, 120, INK, 1, 820, sc=None); T(c, "THE MARTIANS", 0, 55, 120, INK, 1, 820, sc=None); c.restore()
    for k in range(5): bug(c, 360 + k * 300, 930 + 24 * (k % 2), 74, t + k, 1, cap=False); T(c, "WE'RE THE DANGEROUS ONES", 960, 720, 92, CREAM, v(0.72), 1400)

# =================================================================== THE TWIST
def tw0(c, t, v, S):
    bg(c, "seventies"); rrect(c, 430, 170, 1060, 740, 60, "#5b3526"); rrect(c, 430, 170, 1060, 740, 60, INK, 1, stroke=10); c.save(); r_ = skia.Path(); r_.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(490, 230, 740, 620), 50, 50)); c.clipPath(r_, doAntiAlias=True); c.drawImageRect(bg_img("day", W, H), skia.Rect.MakeXYWH(300, 0, 1290, 1080), skia.Rect.MakeXYWH(490, 230, 740, 620), LINR); viking(c, 850, 790, 210, arm=0.3)
    for k in range(31): rect(c, 490, 230 + k * 20 + (t * 30) % 20, 740, 5, "#000000", 0.13)
    c.restore(); rrect(c, 490, 230, 740, 620, 50, INK, 1, stroke=10); [circle(c, 1360, 330 + k * 130, 46, "#e9b04a") or line(c, 1360, 330 + k * 130, 1360 + 30 * math.cos(k + 1), 330 + k * 130 + 30 * math.sin(k + 1), INK, 9) for k in range(2)]; [line(c, 1310, 620 + k * 34, 1410, 620 + k * 34, INK, 9) for k in range(6)]; T(c, "50 YEARS AGO", 860, 320, 90, GOLD, v(0.6), 660)
def chamber(c, x, y, w_, h_, lvl=0.0, a=1.0):
    rrect(c, x - w_ / 2, y - h_ / 2, w_, h_, 40, "#f9ece0", 0.25 * a); c.save(); p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w_ / 2, y - h_ / 2, w_, h_), 40, 40)); c.clipPath(p, doAntiAlias=True); sy = y + h_ * 0.18; rect(c, x - w_ / 2, sy, w_, h_, "#b5603f", a); pts = random.Random(4); [oval(c, x + pts.uniform(-0.5, 0.5) * w_, sy + pts.uniform(0.05, 0.3) * h_, 20, 13, "#8c3f2c", a) for _ in range(16)]
    if lvl > 0: rect(c, x - w_ / 2, y + h_ / 2 - lvl * h_, w_, lvl * h_, TEAL, 0.55 * a); line(c, x - w_ / 2, y + h_ / 2 - lvl * h_, x + w_ / 2, y + h_ / 2 - lvl * h_, "#ffffff", 6, 0.8 * a)
    c.restore(); rrect(c, x - w_ / 2, y - h_ / 2, w_, h_, 40, CREAM, a, stroke=10)
def tw1(c, t, v, S):
    bg(c, "lab"); chamber(c, 1000, 590, 620, 560, 0.0); wet = ease(v(0.36, 0.8)); oval(c, 1000, 720, 230 * wet, 40 * wet, "#6b2f22", 0.9); q = v(0.28, 0.5)
    if 0 < q < 1: drop(c, 1000, lerp(300, 690, q), 34)
    rrect(c, 960, 180, 80, 130, 12, "#8b6b70"); gas = v(0.72, 0.3)
    for k in range(18): f = (t * 0.5 + k / 18) % 1; circle(c, 800 + (k * 83) % 400 + 20 * math.sin(f * 8 + k), lerp(690, 340, f), 12 + 6 * (k % 3), GOLD, 0.85 * gas * math.sin(f * 3.14))
    viking(c, 380, 850, 170, arm=ease(v(0.05, 0.8))); T(c, "1976", 380, 320, 130, GOLD, v(0.0), 400); gauge(c, 1590, 620, 190, 0.08 + 0.75 * ease(v(0.74, 1.2)), "GAS GIVEN OFF", 1.0); tag(c, "SOIL + FOOD + WATER", 1000, 950, v(0.38), 46); T(c, "GAS CAME OUT", 1590, 340, 80, GOLD, v(0.82), 560)
def tw2(c, t, v, S):
    bg(c, "lab"); sheet(c, 250, 210, 760, 620); T(c, "INGREDIENTS OF LIFE", 630, 300, 62, INK, 1, 660, sc=None)
    for k in range(4): y = 420 + k * 95; rrect(c, 310, y - 30, 640, 60, 10, "#e9d5c2"); p = v(0.08 + k * 0.07, 0.3); rrect(c, 320, y - 20, 620 * p * 0.02 + 8, 40, 6, RUST); text(c, "0", 910, y, 50, RED, p, w=900)
    T(c, "NOTHING FOUND", 630, 895, 84, ROSE, v(0.35), 800); sheet(c, 1110, 210, 700, 330, INK); T(c, "SECOND INSTRUMENT", 1460, 270, 44, ICE, v(0.05), 600, sc=None); pth = skia.Path()
    for k in range(125): x = 1135 + k * 5.2; y = 460 + 5 * math.sin(k * 1.7 + t * 4); (pth.moveTo if k == 0 else pth.lineTo)(x, y)
    c.drawPath(pth, paint(TEAL, 1, stroke=5)); q = (t * 0.4) % 1; circle(c, 1135 + q * 645, 460, 10, GOLD)
    stamp(c, "STRANGE CHEMISTRY", 1460, 680, v(0.62, 0.35), 1, TEAL, -5, 66); tag(c, "STILL THE TEXTBOOK ANSWER", 1460, 860, v(0.82), 42)
def tw3(c, t, v, S):
    bg(c, "pore"); bug(c, 960, 800, 130, t); zzz(c, 1120, 720, 60, t); r = 150 + 90 * ease(clamp(t / 3)); drop(c, 960, 300, r, 1); T(c, "THE DRINK", 1500, 380, 110, GOLD, v(0.6), 660); tag(c, "SCHULZE-MAKUCH'S WORRY", 430, 200, v(0.08), 44)
def tw4(c, t, v, S):
    bg(c, "day"); q = ease(v(0.45, 1.0)); rng = random.Random(6); rain = v(0.06, 0.4) * (1 - v(0.5, 0.6))
    for k in range(60): x = rng.random() * 1920; f = (t * rng.uniform(1.2, 1.8) + rng.random()) % 1; line(c, x, f * 760, x - 8, f * 760 + 44, "#2f8fb0", 6, 0.9 * rain)
    lv = lerp(1100, 790, ease(v(0.1, 1.4))); rect(c, 0, lv, 1920, 400, "#2fa9a0", 0.75); line(c, 0, lv, 1920, lv, "#ffffff", 7, 0.8)
    cols = [TEAL, ROSE, GOLD, VIO, "#58c98a", "#f08c84", "#9fd3ff", "#e9a06a"]
    for k in range(16): dead = k not in (3, 9, 14); a = 1 - (ease(clamp(v(0.5, 1.2) * 16 - k * 0.8)) * 0.85 if dead else 0); bug(c, 330 + (k % 8) * 180, 420 + 150 * (k // 8), 58, t + k, 1, mix(cols[k % 8], "#8b7b76", (1 - a)), cap=False, a=a, happy=not (dead and a < 0.9))
    T(c, "RAIN IN THE ATACAMA", 960, 190, 100, CREAM, v(0.05), 1300); tag(c, "UP TO 16 KINDS OF MICROBE → 2 TO 4", 960, 680, v(0.55), 48, "red"); T(c, "BUILT TO SIP", 960, 930, 100, GOLD, v(0.72), 1000)
def tw5(c, t, v, S):
    bg(c, "lab"); q = ease(v(0.5, 1.6)); chamber(c, 960, 520, 900, 640, 0.25 + 0.6 * q); bug(c, 960, lerp(600, 560, q) + 10 * math.sin(t * 2), 150, t, 1 if q < 0.75 else 0, mix(TEAL, "#8fa5a5", q * 0.8), cap=False, happy=q < 0.3, rot=18 * q)
    for k in range(9): f = (t * 0.5 + k / 9) % 1; circle(c, 1090 + 20 * math.sin(f * 9 + k), lerp(540, 260, f), 7 + 4 * (k % 3), "#ffffff", 0.8 * q * math.sin(f * 3.14))
    T(c, "OOPS?", 960, 140, 120, GOLD, v(0.62), 600); tag(c, "ONLY AN IDEA. NOBODY CAN PROVE IT.", 960, 960, v(0.74), 50, "ink")
def tw6(c, t, v, S):
    bg(c, "white"); mrock(c, 740, 560, 320, 12, colr="#8f5a48"); c.save(); p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(560, 440, 900, 690)); c.clipPath(p, doAntiAlias=True); rect(c, 500, 400, 500, 350, "#4a1f2a"); circle(c, 730, 560, 190, "#ffdf9f", 0.25, blur=40); bug(c, 720, 580, 100, t, a=v(0.7)); c.restore(); oval(c, 730, 565, 170, 125, INK, 1, stroke=8)
    thermometer(c, 1330, 480, 480, lerp(-60, 40, ease(v(0.35, 1.2))), 100, -80); T(c, "MAX INSIDE", 1500, 170, 60, "#1f4f66", v(0.4), 500, sc="#ffffff"); tag(c, "ALH84001, FOUND IN ANTARCTICA", 620, 960, v(0.1), 40); tag(c, "A GERM COULD SURVIVE THAT", 1480, 960, v(0.8), 40, "teal")
def tw7(c, t, v, S):
    bg(c, "space"); mars(c, 330, 430, 210, 30 + t * 4); eglobe(c, 1590, 430, 210, -20 + t * 4); q2 = ease(v(0.5, 0.6))
    for k in range(10): q = (t * 0.16 + k / 10) % 1; mrock(c, lerp(510, 1410, q), 430 - 190 * math.sin(q * 3.14) + 30 * math.sin(k * 2.2), 18 + 7 * (k % 3), k + 2, (math.sin(q * 3.14) ** 0.5) * (1 - 0.5 * q2), rot=t + k)
    if q2 > 0: f = ease(v(0.5, 1.8)); x, y = lerp(560, 1190, f), 430 - 120 * math.sin(f * 3.14); c.save(); c.translate(x, y); c.rotate(-6); sheet(c, -130, -85, 260, 170, a=q2); rect(c, 55, -65, 54, 62, RUST, q2); bug(c, 82, -34, 18, t, 1, cap=False, a=q2); [line(c, -105, -20 + k * 32, 20, -20 + k * 32, "#8b6b70", 7, q2) for k in range(3)]; c.restore()
    T(c, "ABOUT 1 BILLION TONS", 960, 760, 96, GOLD, v(0.1) * (1 - v(0.72, 0.3)), 1300); tag(c, "ONE ESTIMATE, SINCE THE PLANETS FORMED", 960, 860, v(0.14) * (1 - v(0.72, 0.3)), 38); T(c, "WE'D BE THE MARTIANS", 960, 840, 140, GOLD, v(0.8), 1600)

# =================================================================== OUTRO
def night(c, t, mx, my, big=0.0):
    bg(c, "space"); pts = [(x, 850 - 40 * math.sin(x / 300 + 1) - 16 * math.sin(x / 90)) for x in range(0, 1961, 40)]; c.drawRect(skia.Rect.MakeXYWH(0, 420, 1920, 460), paint(shader=lin(0, 420, 0, 880, [(0, "#c9603e", 0), (1, "#e08a5c", 0.6)]))); c.drawPath(poly(pts + [(1960, 1080), (0, 1080)]), paint("#120616")); house(c, 320, 880, 130, "#1d0a16", "#120616"); rect(c, 350, 820, 20, 20, GOLD); conifer(c, 1560, 905, 190, "#120616"); conifer(c, 1690, 900, 140, "#120616"); circle(c, mx, my, 60, "#ff9a5c", 0.35, blur=26); circle(c, mx, my, 15 + big * 2, "#ffb27a"); circle(c, mx, my, 8, "#ffe7d2")
def out0(c, t, v, S): night(c, t, 1480, lerp(800, 330, ease(clamp(t / 6)))); person(c, 560, 870, 190, "#120616", look_up=1, arm_up=1); T(c, "19 FEBRUARY 2027", 700, 190, 110, GOLD, v(0.05), 1100); tag(c, "MARS, ABOUT 101 MILLION KM AWAY", 700, 330, v(0.7), 44)
def out1(c, t, v, S): night(c, t, 1480, 330); person(c, 560, 870, 190, "#120616", look_up=1, arm_up=1); p = v(0.25); circle(c, 1480, 330, 90, GOLD, p, stroke=7); arrow(c, 1230, 480, 1380, 385, GOLD, 12, p); tag(c, "STEADY. ORANGE. NO TELESCOPE NEEDED.", 1060, 550, v(0.35), 44)
def out2(c, t, v, S):
    bg(c, "salt"); oval(c, 960, 640, 400, 190, INK, 0.9); circle(c, 960, 640, 330, "#ffdf9f", 0.35, blur=60); q = ease(v(0.62, 0.9)); bug(c, 950, 670, 150, t); zzz(c, 1120, 580, 64, t); c.save(); c.translate(540, 560); c.rotate(-38 * q); c.translate(-540, -560); c.save(); c.translate(500, 0); crystals(c, 850, 450, 300, 15); c.restore(); c.restore(); T(c, "LOOKS DEAD", 960, 940, 110, CREAM, v(0.05) * (1 - q), 1000); T(c, "UNTIL YOU LIFT THE LID", 960, 940, 110, GOLD, v(0.75), 1300)
def out3(c, t, v, S):
    bg(c, "salt", z=1.0); c.drawPaint(paint(INK, 0.45)); bug(c, 950, 560, 210, t); zzz(c, 1190, 430, 90, t); T(c, "BRING IT HOME,", 960, 180, 120, GOLD, v(0.25), 1500); T(c, "OR LET IT SLEEP?", 960, 870, 120, TEAL, v(0.5), 1500); T(c, "Tell me in the comments", 960, 995, 54, CREAM, v(0.8), 900, w=700)

# =================================================================== SHORTS (1080 x 1920; content 0.20H-0.58H)
PW, PH = 1080, 1920
def pbg(c, k, **kw): bg(c, k, PW, PH, **kw)
def sh_salt(c, t, kind="salt"):
    """tall cutaway used by the teaser: sky, crust at y~345-730, then soil"""
    pbg(c, kind)
def s_hook0(c, t, v, S):
    pbg(c, "space"); mars(c, 540, 760, 320, 20 + t * 14, glow=0.5); p = v(0.62, 0.3); pal = eback(v(0.62, 0.5)); T(c, "NOT GREEN.", 540, 1060, 130, "#7ee081", v(0.3, 0.3) * (1 - p), 980); xmark(c, 540, 760, 150, v(0.42, 0.25) * (1 - p), RED)
    if p > 0: bug(c, 530, 770, 190 * pal, t); zzz(c, 740, 650, 90, t); T(c, "ASLEEP.", 540, 1030, 150, GOLD, p, 980)
def s_hook1(c, t, v, S):
    q = ease(v(0.45, 0.8)); pbg(c, "salt"); a = 1 - v(0.4, 0.3); stamp(c, "NOTHING FOUND YET", 540, 850, v(0.04, 0.3) * a, 1, RED, -6, 84)
    if q > 0: oval(c, 540, 930, 330 * q, 150 * q, INK, 0.9); bug(c, 530, 950, 140 * q, t); zzz(c, 690, 860, 66, t, q); p = v(0.62); line(c, 340, 738, 340, 860, GOLD, 9, p); [line(c, 310, y, 370, y, GOLD, 9, p) for y in (738, 860)]; tag(c, "1–2 mm", 170, 800, p, 54, "gold"); tag(c, "CRUST OF SALT", 540, 560, v(0.84, 0.4), 62)
    tag(c, "DECEMBER 2026", 540, 430, v(0.3), 54, "ink")
def s_salt0(c, t, v, S):
    night_ = v(0.45, 0.5); pbg(c, "salt")
    if night_ > 0:
        with Layer(c, night_): pbg(c, "saltnight")
    p = ease(prog(t, 0.1, 0.6)) * (1 - night_)
    for k in range(5): x = 170 + k * 200; arrow(c, x + 60, 230, x, lerp(230, 440, ease(prog(t, 0.1, 0.5))), VIO, 16, p); circle(c, x, 455, 50, VIO, 0.5 * p, blur=16)
    rng = random.Random(3)
    for k in range(26): q = (t * rng.uniform(0.4, 0.7) + rng.random()) % 1; drop(c, 60 + rng.random() * 960, lerp(200, 520, q * q), 22, night_ * math.sin(q * 3.14))
    oval(c, 540, 930, 350, 160, INK, 0.9); lv = ease(v(0.65, 1.2)); oval(c, 540, 1010, 290 * lv, 70 * lv, TEAL, 0.8); bug(c, 530, 940, 140, t); zzz(c, 690, 860, 66, t); tag(c, "SUNLIGHT: BLOCKED", 540, 640, v(0.12) * (1 - night_), 62); tag(c, "WATER FROM THE AIR", 540, 640, v(0.62), 62, "teal")
def s_salt1(c, t, v, S): pbg(c, "saltnight"); oval(c, 540, 880, 400, 200, INK, 0.9); circle(c, 540, 880, 330, TEAL, 0.2, blur=70); bug(c, 530, 900, 200, t); zzz(c, 760, 780, 90, t); T(c, "SHHH", 540, 560, 150, GOLD, v(0.1, 0.3), 800)
def s_cell0(c, t, v, S):
    pbg(c, "pore"); aw = v(0.16, 0.05) * (1 - v(0.5, 0.05)); bug(c, 540, 900, 210, t, aw); y = 520; p = ease(v(0.2, 1.2)); rrect(c, 110, y - 45, 860, 90, 45, INK, 0.85); rrect(c, 122, y - 33, 836 * p, 66, 33, "#6c3a55"); rrect(c, 122, y - 33, 24, 66, 12, GOLD, v(0.25)); T(c, "UNDER 100 HOURS AWAKE", 540, 430, 72, GOLD, v(0.25), 980); text(c, "one Martian year", 560, y, 42, CREAM, v(0.45), w=700, fam="Inter")
    for j in range(6): q = (t * 0.5 + j / 6) % 1; molecule(c, lerp((90, 990)[j % 2], 540, q), lerp(700 + 40 * (j % 3), 900, q), 40, "H2" if j % 2 else "CO", v(0.7) * math.sin(q * 3.14))
    T(c, "LIVING ON THIN AIR", 540, 1100, 76, ICE, v(0.72), 980); [zzz(c, 750, 760, 80, t) if aw < 0.5 else None]
def s_cell1(c, t, v, S):
    with Layer(c, 1): pbg(c, "white")
    c.save(); c.clipRect(skia.Rect.MakeXYWH(0, 0, PW, 790)); bg(c, "day", PW, PH, dy=-700); c.restore(); rect(c, 0, 784, PW, 12, CREAM)
    c.save(); c.translate(540, 600); pts = [(-250, 110), (-230, -40), (-120, -140), (40, -160), (180, -110), (250, 10), (240, 115)]; c.drawPath(poly(pts), paint("#fff8ee")); c.drawPath(poly([(a * 0.82, b * 0.78 + 10) for a, b in pts]), paint("#37a56b", 1, stroke=28)); c.drawPath(poly(pts), paint(INK, 1, stroke=9)); [bug(c, -130 + k * 88, 30 - 30 * (k % 2), 36, t + k, 1, "#58c98a", cap=False) for k in range(4)]; c.restore()
    tag(c, "CHILE'S SALT", 540, 410, v(0.25), 64); rect(c, 0, 1000, PW, 920, "#7d675c"); pebbles(c, PW, 1160, 1900, 34, ["#a08a7c", "#594740", "#6f5b53"], 5, (10, 26)); [bug(c, 130 + k * 165, 1060 + 18 * (k % 2), 52, t + k, 1, [TEAL, ROSE, "#58c98a"][k % 3], cap=False) for k in range(6)]; tag(c, "ANTARCTICA'S SOIL", 540, 890, v(0.5), 64, "teal")
def s_vik0(c, t, v, S):
    pbg(c, "day"); viking(c, 470, 1100, 255, arm=ease(v(0.45, 0.8))); T(c, "1976", 540, 460, 190, GOLD, v(0.2, 0.3), 900); q = v(0.72, 0.4)
    if q > 0: drop(c, 880, lerp(700, 1030, q), 56, 1)
def s_vik1(c, t, v, S):
    e = v(0.6, 0.4); pbg(c, "lab"); q = ease(v(0.12, 1.3)); chamber(c, 540, 850, 820, 480, 0.25 + 0.6 * q); bug(c, 540, 860 + 8 * math.sin(t * 2), 150, t, 1 if q < 0.7 else 0, mix(TEAL, "#8fa5a5", q * 0.8), cap=False, happy=q < 0.3, rot=16 * q); [circle(c, 680 + 16 * math.sin(t * 3 + k), lerp(820, 560, (t * 0.5 + k / 6) % 1), 9 + 4 * (k % 3), "#ffffff", 0.7 * q) for k in range(6)]
    T(c, "DROWNED?", 540, 430, 150, GOLD, v(0.38, 0.3) * (1 - e), 960); tag(c, "ONE SCIENTIST'S IDEA", 540, 1040, v(0.3) * (1 - e), 50, "ink"); T(c, "IS MARS ALIVE?", 540, 400, 120, GOLD, e, 980); tag(c, "FULL STORY ON THE CHANNEL", 540, 510, e, 54, "gold")
def n_step0(c, t, v, S): pbg(c, "day"); suit(c, 540, 1180, 640, helmet=False); [line(c, 120 + k * 40, 760 + 90 * k, 120 + k * 40 + 160 + 40 * math.sin(t * 4 + k), 760 + 90 * k, CREAM, 9, 0.6) for k in range(3)]; tag(c, "COLD ISN'T THE FIRST PROBLEM", 540, 1090, v(0.62, 0.3), 54, "teal")
def n_step1(c, t, v, S):
    pbg(c, "day"); suit(c, 380, 1130, 640, helmet=False)
    for y, s, f, k, n in ((1090, "24 °C", 0.4, "#e8542b", "FEET"), (600, "0 °C", 0.8, "#2f8fb0", "HEAD")): p = v(f, 0.3); line(c, 540, y, 660, y, k, 10, p); rrect(c, 660, y - 75, 330, 150, 20, k, p); text(c, s, 825, y + 16, 92, "#ffffff", p, w=900); text(c, n, 825, y - 46, 32, "#ffffff", p, w=800)
    tag(c, "EQUATOR, NOON", 540, 420, v(0.1), 58)
def n_air0(c, t, v, S):
    a = 1 - v(0.38, 0.4)
    pbg(c, "day")
    if a > 0:
        p = ease(prog(t, 0.2, 0.7))
        for x, h_, n, s, k in ((300, 470, "EARTH", "100%", "#6fb9e8"), (780, 5, "MARS", "UNDER 1%", CREAM)): rect(c, x - 150, 1040 - h_ * p, 300, h_ * p, k, a); rrect(c, x - 150, 570, 300, 470, 12, INK, a, stroke=7); T(c, s, x, 510, 80, CREAM, a, 400); T(c, n, x, 1095, 56, CREAM, a, 400)
        T(c, "AIR PRESSURE", 540, 410, 84, GOLD, a * v(0.05), 900)
    if a < 1:
        with Layer(c, 1 - a):
            pbg(c, "dusk"); x, y = 540, 850; circle(c, x, y, 330, "#a8694a"); circle(c, x, y, 330, INK, 1, stroke=12); p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x - 348, y - 360, x + 348, y + 300), 185, 170); p.close(); c.drawPath(p, paint("#2a1620"))
            for sg in (-1, 1): oval(c, x + sg * 125, y - 10, 66, 48, "#ffffff"); circle(c, x + sg * 125, y - 6, 26, INK)
            oval(c, x, y + 165, 130, 70, "#5b1c22"); oval(c, x, y + 200, 85, 40, "#e77a76"); b = v(0.6, 0.3)
            for k in range(26): f = (t * 0.9 + k / 26) % 1; X = (x - 125, x + 125, x)[k % 3] + 40 * math.sin(k * 2.4); Y = (y - 30, y - 30, y + 175)[k % 3]; circle(c, X, Y - 90 * f, 7 + 5 * (k % 3), "#d9fbff", 0.9 * b * (1 - f))
            T(c, "BOILING AT 37 °C", 540, 430, 100, GOLD, v(0.82), 980)
def n_air1(c, t, v, S):
    fill_bg(c, PW, PH, "#6a2034", "#2a0e1c"); y = 760; rect(c, 0, y - 190, PW, 380, "#8f2a35"); [rect(c, 0, yy, PW, 34, ROSE) for yy in (y - 224, y + 190)]
    for k in range(11): X = ((k * 173 + t * 230) % 1320) - 120; oval(c, X, y - 110 + (k * 71) % 230, 62, 40, "#e2483d"); oval(c, X, y - 110 + (k * 71) % 230, 34, 18, "#b52f2c")
    for k in range(4): X = 170 + k * 250; arrow(c, X, y - 360, X, y - 240, GOLD, 15, v(0.45)); arrow(c, X, y + 360, X, y + 240, GOLD, 15, v(0.45))
    tag(c, "BLOOD: NOT BOILING", 540, y, v(0.1), 62)
def n_air2(c, t, v, S): pbg(c, "day"); suit(c, 540, 1140, 590, helmet=True, wave=0.6 + 0.4 * math.sin(t * 6)); T(c, "MUCH BETTER", 540, 430, 110, GOLD, v(0.45, 0.3), 900)
def n_clock0(c, t, v, S): pbg(c, "dusk"); q = ease(prog(t, 0.2, 2.4)); clock(c, 540, 790, 270, q * 0.25, 1, RED); rect(c, 0, 0, PW, PH, "#000000", 0.45 * ease(v(0.72, 0.8))); T(c, "10–15 SECONDS", 540, 440, 120, GOLD, v(0.3, 0.3), 980)
def n_clock1(c, t, v, S):
    pbg(c, "seventies"); rrect(c, 170, 560, 740, 590, 300, "#8b8f98"); rrect(c, 170, 560, 740, 590, 300, INK, 1, stroke=14); circle(c, 540, 850, 235, "#1b2a33"); c.save(); p = skia.Path(); p.addCircle(540, 850, 235); c.clipPath(p, doAntiAlias=True); suit(c, 540, 1120, 420); b = v(0.72, 0.3); [circle(c, 560 + 40 * math.sin(k * 2.1), 760 - 110 * ((t * 0.8 + k / 9) % 1), 9 + 3 * (k % 3), "#d9fbff", 0.9 * b) for k in range(9)]; c.restore(); circle(c, 540, 850, 235, CREAM, 1, stroke=18); [circle(c, 540 + math.cos(k * 0.785) * 268, 850 + math.sin(k * 0.785) * 268, 13, INK) for k in range(8)]
    T(c, "1966", 540, 450, 170, GOLD, v(0.18, 0.3), 700); tag(c, "VACUUM CHAMBER TEST", 540, 1100, v(0.4) * (1 - b), 50); tag(c, '"SALIVA STARTING TO BUBBLE"', 540, 1100, b, 50, "ink")
def n_end0(c, t, v, S):
    q = ease(v(0.1, 0.6)); d = ease(v(0.55, 0.5)); pbg(c, "seventies" if d < 0.5 else "day")
    if d < 0.5: suit(c, 540, 1130, 600, helmet=False, wave=q); T(c, "HE RECOVERED", 540, 450, 120, GOLD, v(0.25, 0.3), 980); rng = random.Random(3); [line(c, 40 + rng.random() * 1000, 560 + k * 60, 140 + rng.random() * 1000, 560 + k * 60, CREAM, 8, 0.5 * (1 - q)) for k in range(9)]
    else: rrect(c, 330, 560, 420, 590, 30, "#6b5560"); rrect(c, 330, 560, 420, 590, 30, INK, 1, stroke=12); circle(c, 540, 850, 90, "#1b2a33"); circle(c, 540, 850, 90, CREAM, 1, stroke=14); xmark(c, 540, 850, 120, v(0.66, 0.3), RED); T(c, "NO DOOR ON MARS", 540, 450, 110, CREAM, 1, 980)
def n_end1(c, t, v, S): pbg(c, "salt"); oval(c, 540, 930, 370, 170, INK, 0.9); bug(c, 530, 950, 160, t, v(0.3, 0.05)); T(c, "NO SUIT NEEDED?", 540, 500, 110, GOLD, v(0.15, 0.3) * (1 - v(0.6, 0.3)), 980); T(c, "IS MARS ALIVE?", 540, 460, 120, GOLD, v(0.6), 980); tag(c, "FULL STORY ON THE CHANNEL", 540, 620, v(0.66), 56, "gold")
def sscene(panels):
    f0 = scene(panels)
    def f(c, W_, H_, t, S):
        f0(c, W_, H_, t, S)
        if S.opts.get("hook") and t < S.ls(1) - 0.3: T(c, S.opts["hook"], 540, 0.222 * PH, 110, "#ffffff", clamp(t / 0.2) * (1 - prog(t, S.ls(1) - 0.6, 0.3)), 980)
    return f

def _dglide(a, b, d=1.2): return lambda t, S: lerp(a, b, ease(prog(t, 0.2, d)))
def _dsea(t, S): return lerp(2, 3, ease(clamp(t / (S.le(0) + 0.3))))
SCENES = {
    "mr14_hook": scene([hook0, hook1, hook2]), "mr14_title": title, "mr14_rules": scene([rules0, rules1, rules2, rules3]), "mr14_card": card,
    "mr14_surface": scene([surf0, surf1, surf2, surf3, surf4, surf5], 0), "mr14_salt": scene([salt0, salt1, salt2, salt3, salt4, salt5], 1),
    "mr14_cell": scene([cell0, cell1, cell2, cell3, cell4, cell5], 1), "mr14_deep": scene([deep0, deep1, deep2, deep3, deep4, deep5], 2),
    "mr14_sea": scene([sea0, sea1, sea2, sea3, sea4, sea5], _dsea), "mr14_find": scene([find0, find1, find2, find3, find4]),
    "mr14_found": scene([found0, found1, found2, found3, found4]), "mr14_people": scene([people0, people1, people2, people3]),
    "mr14_twist": scene([tw0, tw1, tw2, tw3, tw4, tw5, tw6, tw7]), "mr14_outro": scene([out0, out1, out2, out3]),
    "mr14_s_hook": sscene([s_hook0, s_hook1]), "mr14_s_salt": sscene([s_salt0, s_salt1]), "mr14_s_cell": sscene([s_cell0, s_cell1]), "mr14_s_viking": sscene([s_vik0, s_vik1]),
    "mr14_n_step": sscene([n_step0, n_step1]), "mr14_n_air": sscene([n_air0, n_air1, n_air2]), "mr14_n_clock": sscene([n_clock0, n_clock1]), "mr14_n_end": sscene([n_end0, n_end1]),
}
