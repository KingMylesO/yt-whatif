"""Batch 14 scenes: What If It Never Stopped Raining? (+ teaser and "It Rained Diamonds" Shorts).

Look "wet ink": watercolour washes baked with pigment blooms and paper grain, ink hills that fade into mist, brush-stroke labels,
in SLATE, MOSS and SIGNAL YELLOW. Hero: you, in a yellow raincoat. Running instrument: the RAIN GAUGE that is never full.
Chapter cards look straight down on a crowd of umbrellas. Rain is a few thick looping strokes (cheap to draw and to encode).
One panel per narration line: fn(c, t, v); t = seconds since the panel began, v(f, d) = progress of a beat at fraction f of its line.
"""
from common2 import *
import numpy as np, cv2
import geo

W, H = 1920, 1080
INK, SLATE, STEEL, MIST, PAPER = "#18232b", "#3d4f5b", "#6b8492", "#d3dedd", "#f0eadc"
MOSS, FERN, YEL, WATER, DEEP, MUD, CLAY, EMBER = "#7c9a45", "#3f5f38", "#FFC93C", "#5d95aa", "#28505f", "#86643f", "#b88c5c", "#e2562c"
LINR = skia.SamplingOptions(skia.FilterMode.kLinear)

# ------------------------------------------------------------------ cached surfaces
def buf(w, h, opaque=True):
    return skia.Surface.MakeRaster(skia.ImageInfo.Make(int(w), int(h), skia.kRGBA_8888_ColorType, skia.kOpaque_AlphaType if opaque else skia.kPremul_AlphaType))
WASH = {"slate": ("#4a5f6c", "#202e38"), "mist": ("#a9bbbf", "#dfe6e1"), "storm": ("#55666f", "#93a5a8"), "moss": ("#9db09a", "#dbe2c9"), "sea": ("#5d8796", "#1f4350"),
        "paper": ("#f3eddf", "#e3dac6"), "sun": ("#a9d3e2", "#fbeec8"), "soil": ("#8a6a48", "#4a3524"), "ember": ("#3a1d1e", "#a33b1e"), "night": ("#101b2c", "#2a3f56"),
        "room": ("#5a4636", "#33271f"), "dry": ("#e9c391", "#f6e3bd"), "nep": ("#2f6fb8", "#0c1f52"), "deep": ("#123a86", "#090f2c")}
@lru_cache(maxsize=40)
def wash(kind, w, h):
    sw, sh = w // 2, h // 2; rng = np.random.RandomState(len(kind) * 7 + 14); n = np.zeros((sh, sw), np.float32)
    for g, a in ((3, 1.0), (6, 0.7), (13, 0.4), (40, 0.15)):
        q = rng.rand(max(2, g * sh // max(sw, sh) + 2), max(2, g * sw // max(sw, sh) + 2)).astype(np.float32) - 0.5; n += a * cv2.resize(q, (sw, sh), interpolation=cv2.INTER_CUBIC)
    a, b = (np.array(rgb(k), np.float32) for k in WASH[kind]); g = np.clip(np.linspace(0, 1, sh)[:, None] + 0.35 * n, 0, 1)[:, :, None]
    im = a * (1 - g) + b * g; im *= (1 + 0.12 * n)[:, :, None]
    for lv in (-0.22, 0.05, 0.3): im *= (1 - 0.055 * np.exp(-((n - lv) / 0.018) ** 2))[:, :, None]      # pigment rims
    im += rng.normal(0, 2.0, (sh, sw, 1)); im = cv2.resize(np.clip(im, 0, 255), (w, h), interpolation=cv2.INTER_LINEAR)
    o = np.full((h, w, 4), 255, np.uint8); o[:, :, :3] = np.clip(im, 0, 255); return skia.Image.fromarray(o, colorType=skia.kRGBA_8888_ColorType, copy=True)
def dims(c): d = c.getBaseLayerSize(); return d.width(), d.height()
def bg(c, kind): w, h = dims(c); c.drawImage(wash(kind, w, h), 0, 0)
def inside(c, kind, x, y, w, h):
    """a wash clipped to a picture frame; leaves the canvas clipped (call c.restore())"""
    rrect(c, x - 12, y - 12, w + 24, h + 24, 20, "#000000", 0.28); rrect(c, x - 10, y - 10, w + 20, h + 20, 18, PAPER); c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), 10, 10), True); c.drawImage(wash(kind, int(w), int(h)), x, y)

# ------------------------------------------------------------------ text
def T(c, s, x, y, size, colr=PAPER, a=1.0, maxw=None, align="c", sk=INK, w=900):
    if a <= 0.003: return
    sz = fit(s, maxw or dims(c)[0] - 100, size, w); text(c, s, x, y, sz, colr, clamp(a), w=w, align=align, stroke=sz * 0.14 if sk else 0, stroke_col=sk or INK)
def tag(c, s, x, y, p, size=46, kind="yel", rot=0.0):
    """brush-stroke label; stays inside the frame"""
    if p <= 0: return
    w = dims(c)[0]; f = font(size, 800); q = f.measureText(s)
    if q + 1.6 * size > w - 60: size *= (w - 60) / (q + 1.6 * size); f = font(size, 800); q = f.measureText(s)
    bw, bh = q + 1.5 * size, 1.55 * size; x = clamp(x, bw / 2 + 28, w - bw / 2 - 28); fill, ink = {"yel": (YEL, INK), "ink": (INK, PAPER), "pap": (PAPER, INK), "moss": (FERN, PAPER), "red": ("#b83a24", PAPER), "sea": (DEEP, PAPER)}[kind]
    e = eout(p); c.save(); c.translate(x, y); c.rotate(rot); rg = random.Random(len(s)); P = [(-bw / 2, -bh / 2), (bw / 2, -bh / 2)]
    P += [(bw / 2 + rg.uniform(-10, 16), -bh / 2 + bh * k / 6) for k in range(1, 6)] + [(bw / 2, bh / 2), (-bw / 2, bh / 2)] + [(-bw / 2 - rg.uniform(-8, 14), bh / 2 - bh * k / 6) for k in range(1, 6)]
    c.clipRect(skia.Rect.MakeLTRB(-bw / 2 - 30, -bh, -bw / 2 - 30 + (bw + 60) * e, bh)); c.save(); c.translate(4, 7); c.drawPath(poly(P), paint("#000000", 0.3)); c.restore(); c.drawPath(poly(P), paint(fill)); c.drawString(s, -q / 2, size * 0.36, f, paint(ink)); c.restore()
def rough(c, p, x=0, y=None): tag(c, "OUR ROUGH MATH", x or 260, y or dims(c)[1] - 52, p, 34, "ink")
def toon(c, p, s="ILLUSTRATION"): tag(c, s, 9999, dims(c)[1] - 52, p, 32, "ink")

# ------------------------------------------------------------------ rain, water, instruments
def rain(c, t, k=1.0, slant=-0.10, colr="#eef5f4", x0=0, y0=0, w=None, h=None, seed=5, speed=1.0):
    d = dims(c); w = w or d[0]; h = h or d[1]; rg = random.Random(seed); s = max(0.55, min(w, h) / 1080)
    for far in (1, 0):
        n = int((26 if far else 15) * k * max(0.5, w / 1400)); L = (70 if far else 150) * s; sp = (1150 if far else 1900) * speed * s; p = paint(colr, 0.30 if far else 0.5, stroke=(4 if far else 8) * s); per = h + L + 60
        for _ in range(n):
            a, b = rg.random() * (w + 200) - 60, rg.random() * per; q = (b + t * sp * (0.9 + 0.2 * rg.random())) % per - L; xx = x0 + a + slant * q; c.drawLine(xx, y0 + q, xx + slant * L, y0 + q + L, p)
def rings(c, t, x0, x1, y0, y1, n=9, s=1.0, colr="#eef5f4", seed=3):
    rg = random.Random(seed)
    for _ in range(n):
        q = (t * 1.1 + rg.random()) % 1; k = int(t * 1.1 + 7 * rg.random()); r2 = random.Random(k * 31 + _); x, y = lerp(x0, x1, r2.random()), lerp(y0, y1, r2.random()); r = (14 + 62 * q) * s; oval(c, x, y, r, r * 0.3, colr, 0.6 * (1 - q), stroke=5 * s)
def water(c, y, h, t, colr=WATER, amp=10, x0=0, x1=None, a=1.0):
    x1 = x1 or dims(c)[0]; p = skia.Path(); wl = 190; x = x0 - wl * 2 + (t * 46) % wl; p.moveTo(x0 - 5, y + h); p.lineTo(x0 - 5, y)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(x0, y - 4 * amp, x1, y + h)); p.lineTo(x, y)
    while x < x1 + wl: p.quadTo(x + wl / 4, y - amp, x + wl / 2, y); p.quadTo(x + 3 * wl / 4, y + amp, x + wl, y); x += wl
    p.lineTo(x1 + wl, y + h); p.close(); c.drawPath(p, paint(shader=lin(0, y, 0, y + h, [(0, colr, a), (1, mix(colr, INK, 0.5), a)]))); c.restore()
def drop(c, x, y, r, colr=WATER, sq=0.0, a=1.0):
    """a real raindrop: ball (sq=0) to burger bun (sq=1)"""
    p = skia.Path(); hh = r * (1 - 0.18 * sq); b = r * lerp(1, 0.30, sq); rx = r * (1 + 0.28 * sq); p.moveTo(x - rx, y); p.cubicTo(x - rx, y - hh * 1.33, x + rx, y - hh * 1.33, x + rx, y); p.cubicTo(x + rx, y + b * 1.33, x - rx, y + b * 1.33, x - rx, y); p.close()
    c.drawPath(p, paint(colr, a)); c.drawPath(p, paint(mix(colr, INK, 0.55), a, stroke=max(2, r * 0.06))); oval(c, x - 0.45 * rx, y - 0.45 * hh, r * 0.18, r * 0.13, "#ffffff", 0.85 * a)
def tube(c, x, y, w, h, f, t=0.0, over=False, colr=WATER, ticks=5, bg_a=0.25):
    """glass rain gauge, x = centre, y = top"""
    f = clamp(f); c.drawPath(poly([(x - w * 0.95, y - w * 0.55), (x + w * 0.95, y - w * 0.55), (x + w / 2, y + 4), (x - w / 2, y + 4)]), paint("#ffffff", 0.35)); rrect(c, x - w / 2, y, w, h, w * 0.18, "#ffffff", bg_a)
    if f > 0: wh = (h - 8) * f; rrect(c, x - w / 2 + 5, y + h - 4 - wh, w - 10, wh, w * 0.12, colr); oval(c, x, y + h - 4 - wh, w / 2 - 6, w * 0.07, mix(colr, "#ffffff", 0.5))
    for k in range(1, ticks + 1): yy = y + h - h * k / (ticks + 0.6); line(c, x - w / 2 + 4, yy, x - w / 2 + w * (0.4 if k % 5 else 0.55), yy, PAPER, max(3, w * 0.035))
    rrect(c, x - w / 2, y, w, h, w * 0.18, PAPER, 0.95, stroke=max(4, w * 0.055)); line(c, x - w * 0.95, y - w * 0.55, x - w / 2, y + 2, PAPER, max(4, w * 0.055)); line(c, x + w * 0.95, y - w * 0.55, x + w / 2, y + 2, PAPER, max(4, w * 0.055))
    if over:
        for sg in (-1, 1):
            for k in range(2): q = (t * 0.9 + k / 2 + 0.2 * sg) % 1; circle(c, x + sg * (w * 0.95 + 6), y - w * 0.55 + q * q * h * 0.9, w * 0.09, colr, 1 - q * 0.6)
def meter(c, t, lab, val, f=0.94, over=True, x=1770, y=230, a=1.0):
    """the running gauge, right edge of the frame"""
    with Layer(c, a): rrect(c, x - 125, 40, 250, 640, 26, INK, 0.82); tube(c, x, y, 92, 360, f, t, over); T(c, val, x, 640, 54, YEL, 1, 225); T(c, lab, x, 92, 40, PAPER, 1, 220)

# ------------------------------------------------------------------ land
def ridge(c, y, amp, colr, seed=1, freq=1.0, fade=MIST, h=None, x1=None):
    w, hh = dims(c); w = x1 or w; h = h or hh; rg = random.Random(seed); ph = [rg.random() * 6.28 for _ in range(4)]; P = []
    for i in range(61): u = i / 60; P.append((w * u, y - amp * (0.5 * math.sin(u * 6.28 * freq + ph[0]) + 0.3 * math.sin(u * 15 * freq + ph[1]) + 0.13 * math.sin(u * 37 * freq + ph[2]) + 0.07 * math.sin(u * 80 + ph[3]))))
    c.drawPath(poly(P + [(w, h), (0, h)]), paint(shader=lin(0, y - amp, 0, y + max(200, (h - y)) * 0.9, [(0, colr, 1), (1, mix(colr, fade, 0.45), 1)]))); c.drawPath(poly(P, False), paint(mix(colr, INK, 0.45), 0.5, stroke=6)); return P
def ground(c, y, colr=FERN): w, h = dims(c); c.drawRect(skia.Rect.MakeLTRB(0, y, w, h), paint(shader=lin(0, y, 0, h, [(0, colr, 1), (1, mix(colr, INK, 0.5), 1)]))); line(c, 0, y, w, y, mix(colr, INK, 0.5), 7)
def icloud(c, x, y, s, colr="#4c5e68", a=1.0):
    if a < 0.99:
        if a > 0.01:
            with Layer(c, a): icloud(c, x, y, s, colr)
        return
    for dx, dy, r in ((-0.95, 0.12, 0.42), (-0.45, -0.18, 0.58), (0.15, -0.28, 0.66), (0.7, -0.05, 0.5), (1.1, 0.16, 0.34)): circle(c, x + dx * s, y + dy * s, r * s, colr, a)
    rrect(c, x - 1.35 * s, y + 0.08 * s, 2.75 * s, 0.44 * s, 0.22 * s, colr, a)
    for dx, dy, r in ((-0.5, -0.3, 0.34), (0.1, -0.42, 0.36)): circle(c, x + dx * s, y + dy * s, r * s, mix(colr, "#ffffff", 0.16), a)
def deck(c, t, y=70, s=150, colr="#4c5e68", n=6):
    w = dims(c)[0]; 
    for k in range(n): icloud(c, ((k + 0.5) * w / n + 18 * math.sin(t * 0.4 + k * 2)), y + 26 * math.sin(k * 2.3), s * (1 + 0.15 * math.sin(k * 5)), mix(colr, INK, 0.1 * (k % 3)))
def thouse(c, x, y, s, wall=PAPER, roof="#a04a35", moss=0.0, lit=True):
    """two-storey house, feet at y, height ~1.5 s"""
    rect(c, x - 0.5 * s, y - 1.05 * s, s, 1.05 * s, wall); c.drawPath(poly([(x - 0.62 * s, y - 1.02 * s), (x, y - 1.5 * s), (x + 0.62 * s, y - 1.02 * s)]), paint(roof)); rect(c, x - 0.1 * s, y - 0.38 * s, 0.2 * s, 0.38 * s, roof)
    for dx, dy in ((-0.36, -0.92), (0.16, -0.92), (-0.38, -0.42), (0.2, -0.42)): rect(c, x + dx * s, y + dy * s, 0.2 * s, 0.24 * s, YEL if lit else SLATE)
    rect(c, x - 0.5 * s, y - 1.05 * s, s, 1.05 * s, INK, 0.7, stroke=5)
    if moss > 0: grow(c, [(x - 0.62 * s, y - 1.0 * s), (x, y - 1.5 * s), (x + 0.62 * s, y - 1.0 * s)], 0.085 * s, moss, 3); grow(c, [(x - 0.47 * s, y), (x - 0.47 * s, y - 1.0 * s)], 0.07 * s, moss * 1.2 - 0.2, 5); grow(c, [(x + 0.47 * s, y), (x + 0.47 * s, y - 0.8 * s)], 0.06 * s, moss * 1.2 - 0.2, 6)
def grow(c, pts, r, p, seed=1):
    """moss blobs creeping along a line"""
    if p <= 0: return
    rg = random.Random(seed)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(2, int(math.hypot(x1 - x0, y1 - y0) / (r * 0.9)))
        for k in range(n):
            q = clamp(p * 1.6 - 0.6 * rg.random()); f = (k + rg.random() * 0.6) / n; x, y = lerp(x0, x1, f), lerp(y0, y1, f) + rg.uniform(-0.3, 0.3) * r; circle(c, x, y, r * q * rg.uniform(0.7, 1.15), rg.choice([MOSS, "#688838", "#93ad58", FERN]))
def itree(c, x, y, h, leaf=FERN, lean=0.0, moss=0.0):
    c.save(); c.translate(x, y); c.rotate(lean); line(c, 0, 0, 0, -0.6 * h, "#4a3a2c", 0.085 * h)
    for dx, dy, r in ((0, -0.78, 0.27), (-0.2, -0.6, 0.2), (0.21, -0.62, 0.21)): circle(c, dx * h, dy * h, r * h, leaf); circle(c, (dx - 0.05) * h, (dy - 0.06) * h, r * 0.6 * h, mix(leaf, "#ffffff", 0.14))
    if moss: grow(c, [(0, 0), (0, -0.55 * h)], 0.06 * h, moss, 2)
    c.restore()

# ------------------------------------------------------------------ people and animals
def brolly(c, x, y, r, colr=YEL, tilt=0.0, pole=1.2, hook=True):
    """umbrella, x, y = top of the canopy dome"""
    c.save(); c.translate(x, y); c.rotate(tilt); line(c, 0, 0, 0, r * pole, INK, max(4, 0.045 * r))
    if hook: p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(-0.2 * r, r * pole - 0.1 * r, 0.2 * r, 0.2 * r), 0, 180); c.drawPath(p, paint(INK, stroke=max(4, 0.045 * r)))
    p = skia.Path(); p.moveTo(-r, 0.72 * r); p.cubicTo(-0.95 * r, -0.2 * r, 0.95 * r, -0.2 * r, r, 0.72 * r)
    for k in range(4): x1 = r - (k + 1) * r / 2; p.quadTo(x1 + r / 4, 0.55 * r, x1, 0.72 * r)
    p.close(); c.drawPath(p, paint(colr))
    for sg in (-1, 1): q = skia.Path(); q.moveTo(0, 0.03 * r); q.quadTo(sg * 0.45 * r, 0.15 * r, sg * 0.5 * r, 0.72 * r); c.drawPath(q, paint(mix(colr, INK, 0.3), 0.8, stroke=max(2, 0.02 * r)))
    c.drawPath(p, paint(mix(colr, INK, 0.55), 1, stroke=max(3, 0.03 * r))); line(c, 0, 0.02 * r, 0, -0.09 * r, INK, max(4, 0.045 * r)); c.restore()
def you(c, x, y, h, pose="stand", t=0.0, flip=1, colr=YEL, umb=None, skin="#8a5a3c", boots="#2f6b57", a=1.0):
    """you, in the yellow raincoat; feet at (x, y). poses: stand, hold (umbrella), up, point, sit, walk, palm, shrug"""
    s = math.sin(t * 6); dk = mix(colr, INK, 0.32); k = h / 100
    L = {"sit": [(-5, -32, 16, -32, 17, -5), (5, -32, 24, -32, 25, -5)], "walk": [(-3, -30, -10 * s - 2, -16, -14 * s, -4), (3, -30, 10 * s + 2, -16, 14 * s, -4)]}.get(pose, [(-6, -30, -7, -16, -7, -4), (6, -30, 7, -16, 7, -4)])
    A = {"hold": [(-12, -64, -20, -40), (11, -64, 24, -60)], "up": [(-12, -64, -28, -86), (12, -64, 28, -86)], "point": [(-12, -64, -18, -38), (12, -64, 38, -72)], "palm": [(-12, -64, -20, -40), (12, -64, 33, -55)], "shrug": [(-12, -62, -32, -58 + 2 * s), (12, -62, 32, -58 + 2 * s)],
         "sit": [(-10, -62, 14, -48), (10, -62, 24, -50)], "walk": [(-10, -64, -12 - 10 * s, -40), (10, -64, 12 + 10 * s, -40)]}.get(pose, [(-12, -64, -19, -38), (12, -64, 19, -38)])
    with Layer(c, a):
        c.save(); c.translate(x, y); c.scale(flip * k, k)
        if umb: brolly(c, 24, -136, 46, umb, -4, 1.72, False)
        for q in L: p = skia.Path(); p.moveTo(q[0], q[1]); p.lineTo(q[2], q[3]); p.lineTo(q[4], q[5]); c.drawPath(p, paint("#27343d", stroke=9)); line(c, q[2], q[3] + 4, q[4], q[5], boots, 11); oval(c, q[4] + 4, q[5] + 1, 9, 5, boots)
        p = skia.Path(); p.moveTo(-10, -72); p.quadTo(-17, -50, -20, -25); p.quadTo(0, -20, 20, -25); p.quadTo(17, -50, 10, -72); p.close(); c.drawPath(p, paint(colr)); c.drawPath(p, paint(dk, stroke=2.4)); line(c, 0, -66, 0, -24, dk, 1.8)
        for by in (-58, -46, -34): circle(c, 3.5, by, 1.5, INK)
        for q in A: line(c, *q, dk, 11.5); line(c, *q, colr, 8.5); circle(c, q[2], q[3], 4.6, skin)
        circle(c, 0, -82, 16.5, dk); circle(c, 0, -82, 15, colr); oval(c, 2, -81, 10.5, 11.5, skin); circle(c, -1.5, -82, 1.6, INK); circle(c, 6.5, -82, 1.6, INK)
        m = skia.Path(); m.addArc(skia.Rect.MakeXYWH(-1, -81, 7, 6), 20, 140); c.drawPath(m, paint(INK, stroke=1.4)); c.restore()
def frog(c, x, y, s, t=0.0, hop=0.0):
    y -= abs(math.sin(hop * 3.14)) * s * 1.2; oval(c, x, y - 0.34 * s, 0.56 * s, 0.38 * s, "#5f9a3c"); oval(c, x + 0.05 * s, y - 0.2 * s, 0.4 * s, 0.2 * s, "#cfe08a")
    for sg in (-1, 1): oval(c, x + sg * 0.5 * s, y - 0.1 * s, 0.24 * s, 0.13 * s, "#4c7f30"); circle(c, x + sg * 0.24 * s, y - 0.68 * s, 0.17 * s, "#5f9a3c"); circle(c, x + sg * 0.24 * s, y - 0.7 * s, 0.11 * s, PAPER); circle(c, x + sg * 0.25 * s, y - 0.7 * s, 0.055 * s, INK)
    line(c, x - 0.2 * s, y - 0.42 * s, x + 0.2 * s, y - 0.42 * s, "#2d5320", 0.035 * s)
def bat(c, x, y, s, t, colr="#3a2f35", wet=False):
    f = math.sin(t * (17 if wet else 9)); c.save(); c.translate(x, y + 8 * f)
    for sg in (-1, 1):
        p = skia.Path(); p.moveTo(0, -0.1 * s); p.quadTo(sg * 0.5 * s, -0.75 * s * f - 0.25 * s, sg * 1.25 * s, -0.5 * s * f); p.quadTo(sg * 0.95 * s, 0.05 * s - 0.2 * s * f, sg * 0.8 * s, 0.25 * s - 0.25 * s * f); p.quadTo(sg * 0.55 * s, 0.05 * s, sg * 0.4 * s, 0.34 * s - 0.1 * s * f); p.quadTo(sg * 0.2 * s, 0.12 * s, 0, 0.3 * s); p.close(); c.drawPath(p, paint(mix(colr, "#ffffff", 0.12))); c.drawPath(p, paint(INK, stroke=0.03 * s))
        c.drawPath(poly([(sg * 0.05 * s, -0.42 * s), (sg * 0.24 * s, -0.75 * s), (sg * 0.24 * s, -0.36 * s)]), paint(colr))
    oval(c, 0, 0.08 * s, 0.2 * s, 0.36 * s, colr); circle(c, 0, -0.32 * s, 0.22 * s, colr)
    for sg in (-1, 1): circle(c, sg * 0.08 * s, -0.34 * s, 0.04 * s, PAPER)
    if wet:
        for k in range(4): q = (t * 1.5 + k / 4) % 1; drop(c, (k - 1.5) * 0.42 * s, 0.4 * s + q * 1.0 * s, 0.07 * s, WATER, 0, 1 - q)
    c.restore()
def mosq(c, x, y, s, t, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    for sg in (-1, 1): oval(c, -0.1 * s, -0.32 * s + 0.1 * s * math.sin(t * 45 + sg), 0.55 * s, 0.12 * s, "#ffffff", 0.55)
    line(c, -0.75 * s, 0.14 * s, 0, 0, INK, 0.13 * s); circle(c, 0.08 * s, -0.02 * s, 0.16 * s, INK); circle(c, 0.32 * s, 0, 0.11 * s, INK); line(c, 0.4 * s, 0.03 * s, 0.72 * s, 0.2 * s, INK, 0.03 * s)
    for dx in (-0.1, 0.05, 0.2): p = skia.Path(); p.moveTo(dx * s, 0.08 * s); p.lineTo((dx - 0.12) * s, 0.38 * s); p.lineTo((dx - 0.05) * s, 0.72 * s); c.drawPath(p, paint(INK, stroke=0.03 * s))
    c.restore()
def corn(c, x, y, h, droop=0.0, t=0.0):
    g = mix("#5f8f35", "#8b7b3f", droop); c.save(); c.translate(x, y); c.rotate(droop * 34 + 2 * math.sin(t + x)); line(c, 0, 0, 0, -h, g, 0.05 * h)
    for k in range(4):
        yy = -h * (0.25 + 0.2 * k); sg = 1 if k % 2 else -1; p = skia.Path(); p.moveTo(0, yy); p.quadTo(sg * 0.25 * h, yy - 0.28 * h * (1 - droop), sg * 0.42 * h, yy + 0.06 * h + 0.25 * h * droop); c.drawPath(p, paint(g, stroke=0.055 * h))
    c.restore()
def tomato(c, x, y, h, sad=0.0):
    rrect(c, x - 0.2 * h, y - 0.3 * h, 0.4 * h, 0.3 * h, 8, "#a04a35"); g = mix("#5f8f35", "#a8a05a", sad); c.save(); c.translate(x, y - 0.3 * h); c.rotate(18 * sad); line(c, 0, 0, 0, -0.66 * h, g, 0.045 * h)
    for k, (dx, dy) in enumerate(((-0.24, -0.25), (0.25, -0.34), (-0.22, -0.5), (0.16, -0.62))):
        line(c, 0, dy * h, dx * h, (dy + 0.02 + 0.1 * sad) * h, g, 0.03 * h); oval(c, dx * h, (dy + 0.02 + 0.1 * sad) * h, 0.11 * h, 0.06 * h, g)
        if k < 3: circle(c, dx * 0.7 * h, (dy + 0.11) * h, 0.065 * h * (1 - 0.45 * sad), mix("#d8392b", "#8fa04a", sad))
    c.restore()

# ------------------------------------------------------------------ globes, arrows, diagrams
@lru_cache(maxsize=4)
def wtex(kind):
    a = geo.texture("earth").astype(np.int32); r, g, b = a[:, :, 0], a[:, :, 1], a[:, :, 2]; wh = (r > 180) & (g > 180); ld = (g > b) & ~wh; n = cv2.resize(np.random.RandomState(2).rand(16, 32).astype(np.float32), (a.shape[1], a.shape[0]), interpolation=cv2.INTER_CUBIC)
    if kind == "lava":
        n2 = cv2.resize(np.random.RandomState(4).rand(40, 80).astype(np.float32), (a.shape[1], a.shape[0]), interpolation=cv2.INTER_CUBIC); q = np.clip(1 - np.abs(n - 0.5) * 7 + (n2 - 0.5) * 0.8, 0, 1)[:, :, None]; o = np.array([58, 30, 30]) * (1 - q) + np.array([255, 150, 50]) * q
    else:
        L, S, P = ((124, 154, 69), (74, 118, 136), (238, 242, 238)) if kind == "moss" else ((150, 122, 82), (60, 104, 122), (238, 242, 238)); o = np.where(wh[:, :, None], P, np.where(ld[:, :, None], L, S)) * (0.86 + 0.28 * n)[:, :, None]
    z = np.full(a.shape[:2] + (4,), 255, np.uint8); z[:, :, :3] = np.clip(o, 0, 255); return z
_M = {}
def globe(c, x, y, R, rot, kind="moss", tilt=15, steam=0.0):
    r = min(300, max(8, int(R) // 4 * 4)); nx, ny, nz, al = geo._disk(r); tx = wtex(kind); h, w = tx.shape[:2]
    if (r, tilt) not in _M: tr = math.radians(tilt); y2 = ny * math.cos(tr) + nz * math.sin(tr); z2 = -ny * math.sin(tr) + nz * math.cos(tr); _M[(r, tilt)] = ((np.arctan2(nx, z2) / (2 * np.pi) + 0.5).astype(np.float32) * w, ((0.5 - np.arcsin(np.clip(y2, -1, 1)) / np.pi) * h).astype(np.float32))
    mx, my = _M[(r, tilt)]; im = cv2.remap(tx, (mx + (rot % 360) / 360 * w) % w, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP); D = skia.Rect.MakeXYWH(x - R, y - R, 2 * R, 2 * R); circle(c, x + 0.03 * R, y + 0.06 * R, R * 1.03, "#000000", 0.25)
    c.save(); p = skia.Path(); p.addCircle(x, y, R); c.clipPath(p, True); c.drawImageRect(skia.Image.fromarray(im, colorType=skia.kRGBA_8888_ColorType, copy=False), D, LINR); c.drawCircle(x, y, R, paint(shader=rad(x - 0.4 * R, y - 0.45 * R, 1.75 * R, [(0, "#ffffff", 0.22), (0.45, INK, 0), (1, INK, 0.72)])))
    if steam > 0:
        for k in range(7): yy = y + (k - 3) * 0.29 * R; line(c, x - R + 0.3 * R * math.sin(k * 2 + rot * 0.05), yy, x + 0.7 * R + 0.3 * R * math.sin(k + rot * 0.04), yy, "#f2e6da", 0.16 * R, 0.55 * steam)
    c.restore(); circle(c, x, y, R, PAPER, 1, stroke=max(3, 0.02 * R))
def rainball(c, x, y, R, t, n=18, colr="#eef5f4"):
    """rain falling onto a globe from all around"""
    for k in range(n): an = k * 2 * math.pi / n + 0.2 * (k % 3); q = (t * 0.9 + k * 0.37) % 1; r = lerp(1.55, 1.07, q) * R; L = 0.13 * R; line(c, x + math.cos(an) * r, y + math.sin(an) * r, x + math.cos(an) * (r + L), y + math.sin(an) * (r + L), colr, 0.022 * R, 0.85 * math.sin(3.14 * clamp(q * 1.1)))
def curve(c, pts, colr, w, p=1.0, dash=None, head=True, a=1.0):
    if p <= 0.02: return
    n = max(2, int(len(pts) * clamp(p))); q = pts[:n]; c.drawPath(poly(q, False), paint(colr, a, stroke=w, dash=dash))
    if head: (x0, y0), (x1, y1) = q[-2], q[-1]; an = math.atan2(y1 - y0, x1 - x0); h = w * 2.4; c.drawPath(poly([(x1 + math.cos(an + o) * h, y1 + math.sin(an + o) * h) for o in (0, 2.2, -2.2)]), paint(colr, a))
def bez(a, b, d, n=40): return [((1 - u) ** 2 * a[0] + 2 * u * (1 - u) * b[0] + u * u * d[0], (1 - u) ** 2 * a[1] + 2 * u * (1 - u) * b[1] + u * u * d[1]) for u in (k / n for k in range(n + 1))]
def psun(c, x, y, r, t, a=1.0):
    with Layer(c, a):
        c.save(); c.translate(x, y); c.rotate(t * 8)
        for k in range(12): c.rotate(30); line(c, 0, -1.25 * r, 0, -(1.6 if k % 2 else 1.45) * r, YEL, 0.13 * r)
        c.restore(); circle(c, x, y, r, YEL); circle(c, x, y, r, "#d99a1c", 1, stroke=0.06 * r)
def num(x): return f"{int(round(x)):,}"
def pane(c, x, y, w, h, t, mull=True):
    """window: beads on the glass, a few running drops, the frame. Draw the view first."""
    key = (int(w), int(h))
    if key not in _P:
        s = buf(w, h, False); d = s.getCanvas(); d.clear(skia.ColorTRANSPARENT); rg = random.Random(8)
        for _ in range(int(w * h / 9000)): r = rg.choice([4, 5, 7, 10, 14]); px, py = rg.random() * w, rg.random() * h; oval(d, px, py, r, r * 1.15, "#ffffff", 0.22); oval(d, px, py, r, r * 1.15, INK, 0.28, stroke=2); circle(d, px - 0.3 * r, py - 0.4 * r, 0.24 * r, "#ffffff", 0.9)
        _P[key] = s.makeImageSnapshot()
    c.drawImage(_P[key], x, y); rg = random.Random(4)
    for k in range(6):
        px = x + w * (0.08 + 0.17 * k + 0.05 * rg.random()); q = (t * rg.uniform(0.12, 0.3) + rg.random()) % 1.2; py = y + h * min(1, q * q * 1.1); line(c, px, max(y, py - 190), px + 4 * math.sin(py * 0.03), py, "#ffffff", 9, 0.28); drop(c, px, py, 15, "#a9c4cc", 0, 0.95) if py < y + h - 20 else None
    for o, cl in ((34, "#3a2a20"), (22, "#8a6a48")):
        rect(c, x, y, w, h, cl, stroke=o)
        if mull: line(c, x + w / 2, y, x + w / 2, y + h, cl, o * 0.8); line(c, x, y + h * 0.5, x + w, y + h * 0.5, cl, o * 0.8)
_P = {}

# ------------------------------------------------------------------ cards and title
_U = {}
def umbtop(c, x, y, r, colr, ang, moss=0.0):
    """an umbrella seen from above"""
    key = (int(r), colr, moss > 0)
    if key not in _U:
        s = buf(2.4 * r, 2.4 * r, False); d = s.getCanvas(); d.clear(skia.ColorTRANSPARENT); o = 1.2 * r; V = [(o + r * math.cos(k * math.pi / 4), o + r * math.sin(k * math.pi / 4)) for k in range(8)]; oval(d, o + 0.06 * r, o + 0.1 * r, r, r, "#000000", 0.28)
        for k in range(8):
            a, b = V[k], V[(k + 1) % 8]; p = skia.Path(); p.moveTo(o, o); p.lineTo(*a); p.quadTo(o + 0.84 * (a[0] + b[0] - 2 * o) / 2 * 1.05, o + 0.84 * (a[1] + b[1] - 2 * o) / 2 * 1.05, *b); p.close(); d.drawPath(p, paint(mix(colr, INK if k % 2 else "#ffffff", 0.14 if k % 2 else 0.06))); d.drawPath(p, paint(mix(colr, INK, 0.5), 1, stroke=max(2, 0.022 * r)))
        if moss > 0: rg = random.Random(3); [circle(d, o + rg.gauss(0, 0.42) * r, o + rg.gauss(0, 0.42) * r, rg.uniform(0.06, 0.15) * r, rg.choice([MOSS, "#93ad58", "#688838"])) for _ in range(26)]
        circle(d, o, o, 0.07 * r, INK); _U[key] = s.makeImageSnapshot()
    c.save(); c.translate(x, y); c.rotate(ang); c.drawImageRect(_U[key], skia.Rect.MakeXYWH(-1.2 * r, -1.2 * r, 2.4 * r, 2.4 * r), LINR); c.restore()
def rn14_card(c, W_, H_, t, S):
    o = S.opts; k = o["k"]; bg(c, ("storm", "soil", "slate", "moss", "sea", "ember")[k]); rings(c, t, 0, W, 60, H, 16, 1.2); rg = random.Random(20 + k); cols = ["#56707f", "#7d949c", "#33444f", "#9aa9a4", "#6c5a66"]; n = (20, 14, 10, 12, 0, 0)[k]
    for i in range(n):
        x = (i % 7 + 0.5) * W / 7 + rg.uniform(-60, 60); y = (i * 7 // max(n, 1) % 3 + 0.5) * H / 3 + rg.uniform(-70, 70)
        if abs(y - 540) < 200 and 330 < x < 1590: y = 130 if i % 2 else 960
        umbtop(c, x + 26 * math.sin(t * 0.8 + i), y + 20 * t * (-1) ** i, rg.choice([110, 125, 140]), cols[i % 5], 12 * t * (-1) ** i + i * 20, 1 if k == 3 else 0)
    if k == 4:
        for i in range(9): x, y = rg.uniform(60, W - 60), (rg.uniform(60, 260), rg.uniform(840, 1030))[i % 2]; c.drawPath(poly([(x + math.cos(q * 0.9 + i) * (70 + 30 * math.sin(q * 5 + i)), y + math.sin(q * 0.9 + i) * 62) for q in range(7)]), paint(mix("#8b9496", INK, 0.1 * (i % 4))))
    if k == 5: lavaland(c, 0, 0.55 + 0.1 * math.sin(t * 2)); rings(c, t, 0, W, 60, H, 16, 1.2, "#ffd9a8")
    umbtop(c, 210 + 30 * t, 860 - 40 * t, 150, YEL, 20 * t); p = eout(prog(t, 0, 0.35)); rect(c, 0, 395, W * p, 290, INK, 0.78); rain(c, t, 0.7)
    tag(c, o["label"], 960, 380, prog(t, 0.08, 0.35), 52, "yel", -1.5); T(c, o["text"], 960 + 80 * (1 - p), 560, 170, PAPER, p, 1660)
def rn14_title(c, W_, H_, t, S):
    o = S.opts; bg(c, "storm"); ridge(c, 640, 60, "#6e838c", 3); 
    for k in range(8): thouse(c, 120 + 240 * k, 800 + 20 * (k % 2), 190, mix(PAPER, STEEL, 0.3 + 0.1 * (k % 3)), ("#8a5048", "#4f6572", "#6f5a48")[k % 3])
    ground(c, 800, "#4a5f58"); deck(c, t, 40, 150); rain(c, t, 1.2); x = lerp(-150, 560, ease(prog(t, 0, 3.4))); you(c, x + 260, 985, 300, "walk", t, umb=YEL); pane(c, 20, 20, W - 40, H - 40, t, False)
    p = eout(prog(t, 0.15, 0.35)); T(c, o["l1"], 1000 + 60 * (1 - p), 330, 150, PAPER, p, 1500); p = eout(prog(t, 0.6, 0.35)); T(c, o["l2"], 1000 + 60 * (1 - p), 500, 180, YEL, p, 1640)

# ================================================================== PANELS: hook, rules
def k_hawaii(c, t, v):
    bg(c, "storm"); ridge(c, 560, 190, "#57757a", 4, 1.1); ridge(c, 720, 90, "#4f7357", 8, 1.4); water(c, 860, 220, t, "#4b7f92", 12); ridge(c, 905, 30, FERN, 11, 1.0); deck(c, t, 50, 170)
    for x, h, l in ((180, 380, -8), (330, 300, 6), (1560, 420, 9)):
        c.save(); c.translate(x, 930); c.rotate(l + 2 * math.sin(t * 1.3 + x)); line(c, 0, 0, 0, -h, "#5a4632", 20)
        for k in range(7): an = math.radians(-170 + 26 * k); p = skia.Path(); p.moveTo(0, -h); p.quadTo(0.3 * h * math.cos(an), -h + 0.3 * h * math.sin(an) - 26, 0.46 * h * math.cos(an), -h + 0.42 * h * math.sin(an) + 60); c.drawPath(p, paint("#3f6b45", stroke=20))
        c.restore()
    thouse(c, 1290, 930, 190, "#e9dcc0", "#6f5a48"); rain(c, t, 1.3); d = 1 + 330 * ease(v(0.42, 4.0)) if v(0.42) > 0 else 1 + (v(0.28) > 0.2); q = (d * 1.0) % 1
    c.save(); c.translate(760, 480); c.rotate(-3); rrect(c, -250, -250, 520, 560, 18, "#000000", 0.3); rrect(c, -260, -260, 520, 560, 18, PAPER); rrect(c, -260, -260, 520, 120, 18, "#b83a24"); T(c, "DAYS OF RAIN", 0, -200, 62, PAPER, 1, 460, sk=None); T(c, str(int(d)), 0, 60, 270, INK, 1, 470, sk=None); [circle(c, sx * 130, -262, 17, INK) for sx in (-1, 1)]; c.restore()
    tag(c, "HAWAII · 1939-40", 760, 130, v(0.05), 54, "yel", -2)
def k_noend(c, t, v):
    bg(c, "slate"); q = v(0.38, 0.5); R = 330; x = 620; globe(c, x, 540, R, 60 - 16 * t); rainball(c, x, 540, R, t, 20 if q > 0 else 6); meter(c, t, "DAY", num(331 + 900 * ein(v(0.3, 4.5))) if v(0.72) < 0.5 else "∞", 0.94, q > 0)
    T(c, "331 DAYS?", 1310, 430, 120, PAPER, v(0.02) * (1 - v(0.36, 0.2)), 640); T(c, "NEVER.", 1310, 260, 150, PAPER, v(0.44, 0.2), 640); T(c, "ANYWHERE.", 1310, 430, 130, PAPER, v(0.68, 0.2), 640); T(c, "EVER.", 1310, 600, 190, YEL, v(0.86, 0.2), 640); you(c, x + 60, 232, 130, "hold", t, umb=YEL)
def street(c, t, y=880, moss=0.0, dim=0.0, shift=0):
    bg(c, "mist" if moss < 0.5 else "moss"); ridge(c, 600, 70, "#8fa2a6", 3)
    for k, (x, s, w) in enumerate(((170, 260, "#d9cdb5"), (480, 300, "#c9a58a"), (1230, 280, "#b9c4bd"), (1560, 320, "#d3b98a"))): thouse(c, x + shift, y, s, w, ("#8a5048", "#4f6572", "#6f5a48", "#7a4a3c")[k], moss)
    ground(c, y, "#56645f" if moss < 0.5 else FERN)
def r_gentle(c, t, v):
    street(c, t); rings(c, t, 100, 1600, 920, 1050, 10); you(c, 860, 960, 400, "hold", t, umb=YEL); rain(c, t, 0.8); tag(c, "RULE ONE", 800, 110, v(0.0), 60, "ink", -2); tag(c, "LIGHT RAIN", 800, 235, v(0.35), 64, "yel", 1); meter(c, t, "PER HOUR", "1 mm", 0.03 + 0.06 * v(0.2, 2), False)
def r_every(c, t, v):
    for k, (kd, x) in enumerate((("dry", 0), ("mist", 640), ("sea", 1280))):
        c.save(); c.clipRect(skia.Rect.MakeXYWH(x, 0, 633, H)); c.drawImage(wash(kd, 640, H), x, 0); c.translate(x, 0)
        if k == 0: ridge(c, 760, 70, "#cf9a5e", 6, 3, x1=640); [(line(c, a, 840, a, 840 - h, "#55803f", 44), line(c, a + 62, 800 - 0.3 * h, a + 62, 800 - 0.62 * h, "#55803f", 30), line(c, a, 800 - 0.3 * h, a + 62, 800 - 0.3 * h, "#55803f", 30)) for a, h in ((170, 320), (380, 220))]
        elif k == 1: skyline(c, 640, 860, H, 5, "#5e717a", 0.8, maxh=0.5); rect(c, 0, 860, 640, 220, "#4a5a60")
        else: water(c, 640, 440, t, "#3f7688", 16, 0, 640); c.save(); c.translate(270, 640 + 8 * math.sin(t * 2)); c.rotate(4 * math.sin(t * 1.6)); c.drawPath(poly([(-120, 0), (130, 0), (90, 60), (-90, 60)]), paint("#a04a35")); line(c, 0, 0, 0, -220, INK, 9); c.drawPath(poly([(8, -215), (120, -40), (8, -40)]), paint(PAPER)); c.restore()
        icloud(c, 320, 130, 170, "#56666f"); c.restore()
    rain(c, t, 1.3); [rect(c, x - 7, 0, 7, H, PAPER) for x in (640, 1280)]
    q = v(0.45, 0.4)
    if q > 0:
        c.save(); c.translate(0, 0); rrect(c, 330, 250, 1010, 700, 24, INK, 0.86 * q); 
        with Layer(c, q): f = ease(v(0.5, 2.2)); thouse(c, 660, 880, 360, PAPER, "#a04a35"); water(c, 880 - 560 * f, 560 * f + 2, t, "#6fa9be", 8, 350, 1000, 0.72); line(c, 1030, 880, 1030, 880 - 560 * f, YEL, 12); T(c, f"{8.8 * f:.1f} m", 1185, 560, 110, YEL, 1, 280); T(c, "PER YEAR", 1185, 660, 50, PAPER, 1, 270)
        c.restore()
    tag(c, "RULE TWO: EVERYWHERE, FOR GOOD", 840, 110, v(0.05), 56, "ink", -1); meter(c, t, "YEAR 1", f"{8.8 * ease(v(0.45, 2.5)):.1f} m", 0.1 + 0.84 * ease(v(0.45, 2.5)), v(0.8) > 0)
def r_maws(c, t, v):
    bg(c, "moss"); ridge(c, 560, 200, "#6d8a76", 9, 1.2); ridge(c, 760, 120, FERN, 5, 1.5); deck(c, t, 30, 160); rain(c, t, 1.4); rect(c, 0, 0, W, H, INK, 0.25)
    for k, (lab, m, cl, f0) in enumerate((("LONDON", 0.6, "#8fb4c2", 0.12), ("OUR RAIN", 8.8, WATER, 0.5), ("MAWSYNRAM", 11.9, "#3f7f96", 0.38))):
        x = 420 + 540 * k; f = ease(v(f0, 1.0)); rect(c, x - 130, 880 - 600, 260, 600, INK, 0.28); hh = 600 * m / 12.4 * f; water(c, 880 - hh, hh + 1, t + k, cl, 7, x - 130, x + 130) if hh > 3 else None; rrect(c, x - 130, 250, 260, 632, 20, PAPER, 1, stroke=11); T(c, lab, x, 950, 64, PAPER, 1, 480); T(c, f"{m:g} m", x, max(330, 880 - hh - 62), 92, YEL, v(f0 + 0.06), 300)
    tag(c, "RAIN IN ONE YEAR, ON AVERAGE", 960, 110, v(0.0), 54, "ink", -1); frog(c, 960, 250, 90, t)
def r_magic(c, t, v):
    bg(c, "sea"); inside(c, "paper", 430, 120, 1060, 860); c.restore(); T(c, "THE BILL", 960, 200, 100, INK, v(0.0), sk=None); line(c, 500, 275, 1420, 275, INK, 6)
    for k, (lab, n, f0) in enumerate((("SUNLIGHT REACHING EARTH", 1, 0.42), ("LIFTING OUR RAIN", 2, 0.14))):
        y = 400 + 230 * (1 - k); T(c, lab, 520, y - 72, 54, INK, v(f0), 880, "l", None); w = 430 * n * eout(v(f0, 0.9)); rrect(c, 520, y - 30, max(20, w), 96, 10, YEL if k == 0 else WATER, v(f0)); T(c, f"×{n}", 520 + w - 60, y + 20, 70, INK, v(f0 + 0.06), sk=None)
    stamp(c, "PAID BY MAGIC", 980, 830, v(0.86, 0.25), 1, "#b83a24", -6, 96); tag(c, "RULE THREE", 300, 90, v(0.05), 60, "yel", -3); rough(c, v(0.3))
    for k in range(3): q = (t * 0.25 + k / 3) % 1; icloud(c, 1700, 960 - 860 * q, 70 + 40 * q, "#c9d6d8", math.sin(3.14 * q)); icloud(c, 210, 1000 - 800 * ((q + 0.4) % 1), 60, "#c9d6d8", math.sin(3.14 * ((q + 0.4) % 1)))

# ================================================================== PANELS: day one
def d_smell(c, t, v):
    bg(c, "dry"); c.drawImageRect(wash("soil", W, 480), skia.Rect.MakeXYWH(0, 600, W, 480), LINR); rg = random.Random(6)
    for k in range(40): circle(c, rg.random() * W, 620 + rg.random() * 440, rg.uniform(10, 30), rg.choice(["#9b7a54", "#6b4f35", "#7f6144"]))
    line(c, 0, 600, W, 600, "#4a3524", 8); q = clamp((t - 0.2) / 0.5); land_ = t > 0.7; sq = ease(prog(t, 0.7, 0.35)); x = 760
    if not land_: drop(c, x, lerp(-120, 480, q * q), 120)
    else:
        rx = lerp(125, 300, sq); ry = lerp(125, 66, sq); oval(c, x, 604 - ry * 0.75, rx, ry, WATER); oval(c, x, 604 - ry * 0.75, rx, ry, DEEP, 1, stroke=7); oval(c, x - 0.45 * rx, 604 - 1.15 * ry, 0.16 * rx, 0.16 * ry, "#ffffff", 0.85)
        for k in range(7):
            p = (t * 0.55 + k * 0.143) % 1; bx = x + (k - 3) * 66 + 8 * math.sin(t * 3 + k)
            if p < 0.45 and v(0.3) > 0: circle(c, bx, lerp(600, 600 - 1.45 * ry * (1 - 0.06 * (k - 3) ** 2), p / 0.45), 15, PAPER, 0.9, stroke=5)
            elif v(0.55) > 0: z = (p - 0.45) / 0.55; [circle(c, bx + 90 * z * (j - 1) + 120 * z, 500 - 330 * z - 24 * j, 9 * (1 - z * 0.5), FERN, 0.9 * (1 - z)) for j in range(3)]
    nose = v(0.72, 0.4); tag(c, "PETRICHOR", 760, 130, v(0.28), 80, "yel", -2); tag(c, "TRAPPED AIR BUBBLES", 760, 800, v(0.5), 50, "pap", 1)
    if nose > 0: you(c, lerp(2100, 1440, eout(nose)), 760, 560, "palm", t, -1)
    meter(c, t, "HOUR", "1 mm", 0.04, False)
def d_bun(c, t, v):
    bg(c, "mist"); rain(c, t, 0.6, colr="#ffffff"); w = 1.2 * math.sin(t * 8)
    tx, ty = 360, 540; p = skia.Path(); p.moveTo(tx, ty - 230); p.cubicTo(tx + 30, ty - 90, tx + 150, ty - 20, tx + 130, ty + 80); p.cubicTo(tx + 100, ty + 200, tx - 100, ty + 200, tx - 130, ty + 80); p.cubicTo(tx - 150, ty - 20, tx - 30, ty - 90, tx, ty - 230); p.close(); c.drawPath(p, paint("#a9bcc3")); c.drawPath(p, paint(SLATE, stroke=7)); tag(c, "A TEAR", tx, 830, v(0.1), 52, "ink"); xmark(c, tx, ty + 20, 140, v(0.3))
    drop(c, 900, 560 + 8 * w, 95, sq=0); tag(c, "SMALL: A BALL", 860, 830, v(0.45), 46, "pap"); sq = ease(v(0.66, 0.6)); drop(c, 1430 + 3 * w, 560 + 8 * w, 175, sq=sq); tag(c, "BIG: A BURGER BUN", 1450, 830, v(0.72), 50, "yel")
    for k in range(5): q = (t * 1.6 + k / 5) % 1; arrow(c, 1250 + 90 * k, 780 - 60 * q, 1250 + 90 * k, 700 - 60 * q, SLATE, 12, sq * math.sin(3.14 * q))
    if v(0.85) > 0: [oval(c, 1430 + dx, 560 - dy, 15, 8, PAPER, v(0.85)) for dx, dy in ((-60, 95), (20, 115), (90, 84), (-10, 72), (-120, 60), (140, 50))]
    tag(c, "REAL RAINDROP SHAPES", 900, 120, v(0.0), 60, "ink", -1)
def d_empty(c, t, v):
    f = ease(v(0.02, 3.0)); e = ease(v(0.62, 1.6)); bg(c, "storm"); ridge(c, 800, 60, "#6e838c", 3); 
    for k in range(6): icloud(c, 150 + 300 * k + 10 * math.sin(t + k), 180 + 40 * math.sin(k * 2), 190 * (1 - 0.72 * e), mix("#4c5e68", "#dfe8e8", e), 1 - 0.45 * e)
    ground(c, 880, "#56645f"); rain(c, t, 1.4 * (1 - e) + 0.01); rings(c, t, 100, 1500, 910, 1040, 8); tube(c, 620, 330, 260, 520, 24 / 25.5 * f, t, False, ticks=24); T(c, f"{24 * f:.0f} mm", 940, 600, 130, YEL, 1, 330); you(c, 1290, 960, 380, "up", t)
    clock(c, 300, 560, 120, f); tag(c, f"{int(24 * f)} HOURS", 300, 740, 1, 52, "ink"); tag(c, "AND THE SKY RUNS OUT", 860, 110, v(0.7), 66, "yel", -2)
def d_layer(c, t, v):
    bg(c, "slate"); f = ease(v(0.1, 2.0)); icloud(c, 560, 230, 260, "#8fa3ab", 1 - 0.8 * f); icloud(c, 1060, 200, 210, "#7b919b", 1 - 0.8 * f); rain(c, t, 1.3 * (1 - f) + 0.02, x0=250, w=1150, h=800)
    rect(c, 180, 820, 1300, 160, CLAY); rect(c, 180, 820, 1300, 160, INK, 1, stroke=6); hh = 92 * f; water(c, 820 - hh, hh + 1, t, "#6fa9be", 4, 180, 1480); rect(c, 180, 640, 150, 182, PAPER); rect(c, 180, 640, 150, 182, INK, 1, stroke=6)
    for k in range(9): line(c, 330, 820 - k * 18.4, 330 - (64 if k % 2 == 0 else 30), 820 - k * 18.4, INK, 5); T(c, str(k // 2), 222, 820 - k * 18.4, 30, INK, 1 if k % 2 == 0 and 0 < k < 9 else 0, sk=None)
    T(c, "RULER, cm", 255, 600, 40, PAPER, 1); tag(c, "ALL THE WATER IN THE SKY", 830, 120, v(0.0), 62, "ink", -1); T(c, "2.5 cm", 850, 520, 250, YEL, v(0.5), 900); arrow(c, 760, 640, 760, 815 - hh, YEL, 14, v(0.5)); meter(c, t, "GONE IN", "25 hours", 1 - 0.9 * v(0.72, 1.4), False, a=v(0.68)); rough(c, v(0.7), 1310)
    frog(c, 1230, 830, 130, t)
def d_loop(c, t, v):
    bg(c, "mist"); ridge(c, 560, 150, "#8aa08f", 13, 1.0); ridge(c, 790, 60, FERN, 4, 0.8); water(c, 800, 280, t, "#4b8296", 14, 0, 700); thouse(c, 1380, 830, 260); icloud(c, lerp(500, 1300, (t * 0.12) % 1), 220, 190, "#5c707a"); icloud(c, 1330, 200, 220, "#4c5e68"); rain(c, t, 1.2, x0=1100, w=470, y0=290, h=520)
    P = (bez((330, 760), (260, 430), (430, 270)), bez((620, 190), (880, 80), (1060, 170)), bez((1640, 380), (1740, 560), (1640, 800)), bez((1480, 940), (1100, 1010), (700, 930)))
    for k, (q, lab, x, y) in enumerate(zip(P, ("UP", "ACROSS", "DOWN", "BACK"), (190, 850, 1770, 1080), (520, 300, 590, 880))): p = v(0.16 + 0.17 * k, 0.8); curve(c, q, YEL, 26, ease(p)); tag(c, lab, x, y, p, 54, "ink")
    for k in range(6): q = (t * 0.22 + k / 6) % 1; k4 = int(q * 4); pt = P[k4][int((q * 4 - k4) * 40)]; drop(c, pt[0], pt[1], 26, "#dff1f6") if v(0.72) > 0 else None
def d_flood(c, t, v):
    bg(c, "storm"); ridge(c, 560, 60, "#7d9299", 3); f = ease(v(0.56, 1.6)); water(c, 700, 380, t, "#3f7688", 12); y = 850 - 40 * f; water(c, y, 300, t, "#5d95aa", 6); c.drawPath(poly([(640, 1080), (900, 905), (1060, 850), (W, 790), (W, 1080)]), paint("#b99a6a")); c.drawPath(poly([(640, 1080), (900, 905), (1060, 850), (W, 790)], False), paint("#8a6f45", stroke=8)); rain(c, t, 1.0)
    you(c, 960, 900, 500, "shrug", t, umb=None); g = v(0.02, 0.3); stamp(c, "GIANT FLOOD", 480, 380, g, 1, "#b83a24", -7, 120); line(c, 90, 430, 90 + 780 * eout(v(0.1)), 430 - 95 * eout(v(0.1)), "#ff5a3a", 26, clamp(v(0.1) * 4)); T(c, "+3.5 cm", 1480, 400, 170, YEL, v(0.62), 560); tag(c, "SEA LEVEL IF THE WHOLE SKY FELL IN", 1480, 540, v(0.66), 38, "ink"); rough(c, v(0.66)); frog(c, 1480, 850, 120, t); tag(c, "SAME WATER, ON A LOOP", 560, 110, v(0.18), 56, "pap", 1)

# ================================================================== PANELS: week one
def w_soil(c, t, v):
    bg(c, "storm"); f = ease(v(0.6, 2.2)); c.drawImageRect(wash("soil", W, 700), skia.Rect.MakeXYWH(0, 330, W, 750), LINR); c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 334, W, H)); rect(c, 0, lerp(H, 330, f), W, H, WATER, 0.5) if False else None
    rg = random.Random(12); 
    for j in range(5):
        for i in range(12):
            x, y = 90 + 165 * i + (80 if j % 2 else 0), 420 + 150 * j
            if x > 1500 and y < 690: rg.uniform(0, 1); continue
            wet = f > clamp((i * 7 + j * 5) % 12 / 14); cl = "#6fa9be" if wet else "#e6d9c0"; gx, gy = x + 84, y + 62; circle(c, gx, gy, 31, cl, 0.95); circle(c, gx, gy, 31, INK, 0.35, stroke=3); bob = 4 * math.sin(t * 3 + i + j); T(c, "AIR", gx, gy, 24, INK, 0 if wet else 0.9, sk=None); rr = rg.uniform(52, 66); c.drawPath(poly([(x + rr * math.cos(a * 0.9) * (1 + 0.1 * math.sin(a * 5 + i)), y + 0.8 * rr * math.sin(a * 0.9)) for a in range(7)]), paint(rg.choice(["#7a5c3f", "#9b7a54", "#65492f", "#86643f"])))
    c.restore(); line(c, 0, 332, W, 332, "#3b2a1c", 10); [line(c, x, 332, x + 10 * math.sin(t * 2 + x), 290, FERN, 9) for x in range(20, 1900, 46)]
    for dx, k in ((900, 1), (960, -1)): curve(c, bez((930, 330), (dx, 480), (930 + k * 170, 690)), "#e8dcc0", 20, 1, head=False); curve(c, bez((930, 430), (930, 520), (930 - k * 60, 880)), "#e8dcc0", 14, 1, head=False)
    itree(c, 930, 336, 250); rain(c, t, 1.0, h=330); tag(c, "FULL OF AIR", 420, 120, v(0.25) * (1 - v(0.6, 0.2)), 64, "pap", -2); tag(c, "FULL OF WATER", 420, 120, v(0.64), 64, "sea", -2); meter(c, t, "DAY", str(1 + int(6 * f)), 0.94, True)
def w_corn(c, t, v):
    bg(c, "storm"); ridge(c, 520, 50, "#7f9487", 7); d = 4 * v(0.42, 3.4); dr = clamp((d - 1.5) / 2.5); ground(c, 760, "#7a5f40"); rain(c, t, 0.9)
    for j in range(3):
        for i in range(9): corn(c, 130 + 180 * i + 60 * (j % 2), 800 + 90 * j, 260 + 50 * j, dr * (0.75 + 0.25 * math.sin(i * 3 + j)), t)
    water(c, lerp(1000, 740, ease(v(0.1, 2.4))), 400, t, "#6b8791", 7, a=0.7); tag(c, "ROOTS NEED AIR", 480, 110, v(0.0), 60, "ink", -2)
    for k, (s, f0) in enumerate((("OXYGEN GONE: ABOUT 2 DAYS", 0.3), ("YOUNG CORN UNDER WATER: ABOUT 4", 0.5))): tag(c, s, 760, 240 + 110 * k, v(f0), 52, ("pap", "yel")[k], 1 - 2 * k)
    meter(c, t, "DAY", str(max(1, int(d + 0.3))), 0.94)
def w_river(c, t, v):
    bg(c, "moss"); f = ease(v(0.45, 2.0)); ridge(c, 300, 60, "#7c967c", 5); ground(c, 330, "#6d8a55"); w0, w1 = lerp(36, 300, f), lerp(70, 640, f); P = [(960 + 130 * math.sin(y / 130), y) for y in range(330, 1100, 24)]; L = []; R = []
    for (x, y) in P: w = lerp(w0 * 0.35, w1, (y - 330) / 750); L.append((x - w, y)); R.append((x + w, y))
    c.drawPath(poly(L + R[::-1]), paint(mix(WATER, "#7d6340", 0.85 * f))); c.drawPath(poly(L, False), paint(DEEP, 0.8, stroke=8)); c.drawPath(poly(R, False), paint(DEEP, 0.8, stroke=8))
    for k in range(10): q = (t * 0.45 + k / 10) % 1; y = 340 + 740 * q * q; x = 960 + 130 * math.sin(y / 130); w = lerp(w0 * 0.35, w1, (y - 330) / 750); xx = x + w * 0.6 * math.sin(k * 2.4); aa = 0.16 * w + 8; pp = skia.Path(); pp.moveTo(xx - aa, y); pp.quadTo(xx - aa / 2, y - 0.5 * aa, xx, y); pp.quadTo(xx + aa / 2, y + 0.5 * aa, xx + aa, y); c.drawPath(pp, paint("#e6d9c0", 0.6, stroke=5 + 5 * q))
    for x, y, h in ((240, 760, 260), (420, 980, 300), (1560, 720, 250)): itree(c, x, y, h)
    deck(c, t, 40, 130); rain(c, t, 1.2); T(c, "×30", 480, 330, 250, YEL, v(0.5), 560); tag(c, "AND MORE, IN EVERY RIVER", 480, 490, v(0.58), 46, "ink"); rough(c, v(0.3)); meter(c, t, "WEEK 1", "168 mm")
def w_hill(c, t, v):
    bg(c, "storm"); ridge(c, 420, 120, "#7f9487", 6); g = ease(v(0.1, 1.4)); s = ease(v(0.32, 1.6)); c.drawPath(poly([(0, 1080), (0, 520), (430, 600), (760, 900), (900, 1080)]), paint("#6d8a55")); c.drawPath(poly([(0, 520), (430, 600), (760, 900)], False), paint("#3f5f38", stroke=14))
    c.save(); c.translate(170 * s, 190 * s); c.drawPath(poly([(160, 555), (430, 602), (610, 768), (430, 760), (260, 680)]), paint(MUD)); [itree(c, x, y, 150, lean=20 * s) for x, y in ((270, 590), (400, 620))]; c.restore()
    water(c, 930, 200, t, mix(WATER, MUD, 0.5), 10, 560, 1210); c.drawPath(poly([(1150, 1080), (1160, 830), (1300, 760), (W, 720), (W, 1080)]), paint("#7f8b8f")); [line(c, 1200 + 130 * k, 860 + 20 * (k % 3), 1270 + 130 * k, 980, "#5c686d", 8) for k in range(5)]
    c.save(); c.translate(820, 850 + 140 * g); c.rotate(24 * g); rect(c, -150, -16, 300, 32, "#3a444a"); [rect(c, -130 + 80 * k, -4, 44, 8, YEL) for k in range(4)]; c.restore()
    rain(c, t, 1.2); q = v(0.5); thouse(c, 1540, 742, 210) if q > 0 else None; you(c, 1330, 768, 250, "up", t) if q > 0 else None; tag(c, "SOLID ROCK", 1430, 330, q, 56, "yel", 2); tag(c, "GENTLE SLOPE", 1430, 430, v(0.66), 56, "pap", -1); tag(c, "NOT IN THE VALLEY", 850, 1010, v(0.82), 46, "ink"); meter(c, t, "WEEK 1", "168 mm", a=1 - q)
def w_desert(c, t, v):
    bg(c, "dry"); ridge(c, 420, 90, "#c98f56", 6, 1.0, "#f6e3bd"); ridge(c, 520, 50, "#b5743f", 9, 1.3, "#e9c391"); ground(c, 560, "#c79058"); f = ease(v(0.3, 1.2)); oval(c, 800, 800, 640 * f, 180 * f, "#4f8ea5"); oval(c, 800, 800, 640 * f, 180 * f, PAPER, 0.5, stroke=7)
    if 0.02 < f: rain(c, t, 0.9 * (1 - v(0.62, 1.0)) + 0.01)
    die = v(0.62, 1.8); rg = random.Random(3); N = 16
    for k in range(N):
        x, y = 800 + 480 * math.cos(k * 2.4) * math.sqrt((k + 0.6) / N), 800 + 130 * math.sin(k * 2.4) * math.sqrt((k + 0.6) / N); gone = clamp(die * 1.5 - 0.5 * (k % 7) / 7) if k not in (2, 7, 11) else 0; s = 42 * (1 + 0.9 * gone) * (1 if gone < 1 else 0)
        if s and v(0.36 + 0.008 * k, 0.2) > 0: microbe(c, x, y, s, t + k, 1 - gone, ("#8fd06a", "#e8c14a", "#e08a5a", "#b9a0e0")[k % 4])
    tag(c, "ATACAMA DESERT, CHILE", 720, 110, v(0.05), 58, "ink", -2); n = 16 if die < 0.05 else int(lerp(16, 3, die)); T(c, "UP TO 16 KINDS" if die < 0.05 else ("2 TO 4 KINDS" if die > 0.9 else f"{n} KINDS"), 800, 300, 120, YEL, v(0.42), 1100); tag(c, "KILLED BY WATER", 800, 430, v(0.86), 60, "red", 2); toon(c, 1)

# ================================================================== PANELS: year one
def icon(c, k, x, y, s, t):
    if k == 0: psun(c, x, y, 0.5 * s, t)
    elif k == 1: [c.drawPath(poly([(x + dx * s + math.cos(j * math.pi / 5 - math.pi / 2) * r * s * (1 if j % 2 == 0 else 0.42), y + dy * s + math.sin(j * math.pi / 5 - math.pi / 2) * r * s * (1 if j % 2 == 0 else 0.42)) for j in range(10)]), paint(PAPER)) for dx, dy, r in ((-0.1, 0.05, 0.55), (0.5, -0.5, 0.25), (-0.6, -0.45, 0.2))]
    elif k == 2: human(c, x - 0.15 * s, y + 0.55 * s, 1.15 * s, PAPER); c.drawPath(poly([(x - 0.25 * s, y + 0.55 * s), (x - 0.05 * s, y + 0.55 * s), (x + 0.85 * s, y + 0.8 * s), (x + 0.62 * s, y + 0.88 * s)]), paint("#000000", 0.55))
    else:
        for j, cl in enumerate(("#d8392b", "#ee8a2f", "#FFC93C", "#62a84a", "#3c7fc0", "#7a56b0")): r = s * (0.85 - 0.1 * j); p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(x - r, y - r + 0.35 * s, 2 * r, 2 * r), 180, 180); c.drawPath(p, paint(cl, stroke=0.1 * s, cap="butt"))
def y_gone(c, t, v):
    bg(c, "slate"); deck(c, t, 30, 150); rain(c, t, 1.1)
    for k, (lab, f) in enumerate((("SUN", 0.30), ("STARS", 0.42), ("SHADOWS", 0.5), ("RAINBOWS", 0.66))):
        x, y = (230, 620, 1010, 1400)[k], 500; p = v(f - 0.2 + 0.03 * k); rrect(c, x - 175, y - 210, 350, 420, 20, INK, 0.75 * p); 
        with Layer(c, p * (1 - 0.55 * v(f + 0.05, 0.5))): icon(c, k, x, y - 20, 190, t)
        T(c, lab, x, y + 165, 54, PAPER, p, 330); xmark(c, x, y - 20, 120, v(f + 0.03, 0.3))
    tag(c, "MISSING FOR ONE YEAR", 820, 130, v(0.2), 64, "yel", -1.5); [you(c, 330 + 250 * k, 1050, 250, "up" if k % 2 else "stand", t, 1, ("#5d7480", YEL, "#7d949c", "#8a6a70")[k]) for k in range(4)]; meter(c, t, "YEAR 1", "8.8 m")
def y_dim(c, t, v):
    f = ease(v(0.06, 1.2)); c.save(); c.clipRect(skia.Rect.MakeXYWH(0, 0, 955, H)); bg(c, "sun"); psun(c, 150, 190, 70, t); ground(c, 800, "#8fb04f"); tomato(c, 480, 960, 420, 0); c.restore()
    c.save(); c.clipRect(skia.Rect.MakeXYWH(965, 0, 955, H)); c.translate(960, 0); c.drawImage(wash("slate", 960, H), 0, 0); [icloud(c, 120 + 260 * k, 70, 160, "#3a4a54") for k in range(4)]; c.drawRect(skia.Rect.MakeXYWH(0, 800, 960, 300), paint("#3c4b3c")); tomato(c, 480, 960, 420, 0.25 + 0.75 * ease(v(0.8, 0.8))); rect(c, 0, 0, 960, H, INK, 0.28); rain(c, t, 0.7, w=960); c.restore(); rect(c, 953, 0, 14, H, PAPER)
    T(c, "100,000 LUX", 480, 330, 110, PAPER, v(0.12), 800); T(c, "1,000 TO 2,000", 1440, 330, 110, YEL, v(0.3), 800); tag(c, "FULL SUN, ROUGHLY", 480, 450, v(0.12), 46, "ink"); tag(c, "NOON, THICK CLOUD", 1440, 450, v(0.3), 46, "ink"); tag(c, "50 TO 100 TIMES DARKER", 960, 130, v(0.34), 66, "yel", -1)
def y_food(c, t, v):
    bg(c, "storm"); ridge(c, 560, 70, "#7f9487", 7); water(c, 900, 200, t, "#64808a", 10)
    for x in range(360, 1420, 250): line(c, x, 700, x, 960, "#5a4632", 30)
    up = eout(v(0.08, 0.8)); c.save(); c.translate(0, 190 * (1 - up)); rect(c, 300, 300, 1160, 400, "#fff3c4", 0.92); c.drawPath(poly([(270, 300), (880, 150), (1490, 300)]), paint("#9db4ba")); 
    for k in range(3): yy = 430 + 120 * k; rect(c, 320, yy, 1120, 14, "#6f5a48"); [(corn(c, 380 + 130 * i, yy, 78, 0, t) if k != 1 else tomato(c, 380 + 130 * i, yy, 100)) for i in range(9)]; rect(c, 340, yy - 112, 1080, 12, YEL); rect(c, 340, yy - 100, 1080, 80, YEL, 0.16 + 0.04 * math.sin(t * 9 + k))
    rect(c, 300, 300, 1160, 400, INK, 1, stroke=10); [line(c, 300 + 290 * k, 300, 300 + 290 * k, 700, INK, 7) for k in range(1, 4)]; line(c, 270, 300, 880, 150, INK, 12); line(c, 880, 150, 1490, 300, INK, 12); c.restore(); rain(c, t, 1.1); you(c, 1570, 960, 330, "point", t, -1, umb=None); tag(c, "DINNER LIVES UPSTAIRS NOW", 860, 830, v(0.35), 56, "yel", -1); meter(c, t, "YEAR 1", "8.8 m")
def y_bat(c, t, v):
    bg(c, "night"); ridge(c, 820, 60, "#22343f", 5); rain(c, t, 0.9); x = 30 * math.sin(t); bat(c, 480 + x, 430, 250, t); bat(c, 1300 - x, 430, 250, t, wet=True); tag(c, "DRY FUR", 480, 680, v(0.1), 56, "pap"); tag(c, "WET FUR", 1300, 680, v(0.3), 56, "sea")
    for k, (bx, n) in enumerate(((480, 1), (1300, 2))): q = eout(v((0.15, 0.55)[k], 0.9)); rrect(c, bx - 300, 800, 600, 74, 12, INK, 0.85); rrect(c, bx - 300, 800, 300 * n * q, 74, 12, (STEEL, YEL)[k]); T(c, ("ENERGY ×1", "ENERGY ×2")[k], bx, 838, 52, PAPER, q)
    tag(c, "BATS HATE THIS", 890, 120, v(0.0), 64, "ink", -2); meter(c, t, "YEAR 1", "8.8 m")
def y_mosq(c, t, v):
    bg(c, "mist"); rain(c, t, 0.5, colr="#ffffff"); q = (t * 0.55) % 1; hit = v(0.16)
    if v(0.5) < 0.5:
        y = lerp(-180, 1200, q); my = 430 if y + 60 < 430 else min(y + 78, 760); fl = clamp((q - 0.62) * 3); drop(c, 640, y, 150, sq=0.9); mosq(c, 640 + 130 * fl, my - 260 * fl, 130, t, 30 * clamp((y - 350) / 200) * (1 - fl)); T(c, "×50", 1230, 480, 300, YEL, v(0.22), 640); tag(c, "A DROP CAN WEIGH 50 MOSQUITOES", 1180, 690, v(0.28), 42, "ink")
    elif v(0.74) < 0.5:
        ground(c, 830, "#56645f"); X = lerp(-700, 560, eout(v(0.5, 1.0))); rrect(c, X - 420, 470, 640, 330, 30, "#a04a35"); rrect(c, X + 190, 570, 210, 230, 30, "#a04a35"); rrect(c, X + 230, 595, 130, 95, 14, "#bcd4da"); [T(c, "VAN", X - 110, 640, 120, PAPER)]; [(circle(c, X + dx, 805, 66, INK), circle(c, X + dx, 805, 28, STEEL)) for dx in (-270, 260)]; f = ease(v(0.62, 0.8)); you(c, 1080 + 260 * f, 850 - 200 * math.sin(3.14 * f), 380, "up", t); tag(c, "SAME WEIGHT RATIO, FOR YOU", 880, 200, v(0.52), 54, "ink", -1); rough(c, 1)
    else:
        g = v(0.74, 2.5); mosq(c, 500 + 560 * g, 560 - 200 * g + 40 * math.sin(t * 5), 260, t, -14); tag(c, "TOO LIGHT TO CRUSH", 860, 180, v(0.76), 70, "yel", -2); drop(c, 420, 700 + 420 * g, 150, sq=0.9)
    meter(c, t, "YEAR 1", "8.8 m")
def knup(c, x, y, h, t, flip=1, colr="#5d7480"):
    """a worker bent under a woven rain shell"""
    c.save(); c.translate(x, y); c.scale(flip * h / 100, h / 100)
    for a, b in ((-4, -6), (8, 10)): line(c, a, -36, b, -3, "#27343d", 9); oval(c, b + 4, -3, 9, 5, "#5a4632")
    line(c, 2, -36, 12, -66, colr, 24); line(c, 14, -60, 32 + 2 * math.sin(t * 5), -36, colr, 8); circle(c, 33 + 2 * math.sin(t * 5), -34, 4.5, "#8a5a3c"); circle(c, 22, -76, 11, "#8a5a3c"); circle(c, 27, -77, 1.4, INK)
    p = skia.Path(); p.moveTo(36, -92); p.cubicTo(10, -112, -34, -84, -28, -24); p.cubicTo(-8, -42, 12, -66, 36, -92); p.close(); c.drawPath(p, paint("#c9a15a")); c.save(); c.clipPath(p, True)
    for k in range(-8, 9): line(c, -40 + 9 * k, -120, 10 + 9 * k, -10, "#8f6a30", 1.8); line(c, 40 + 9 * k, -120, -10 + 9 * k, -10, "#8f6a30", 1.8)
    c.restore(); c.drawPath(p, paint("#6b4c20", stroke=3)); c.restore()
def y_knup(c, t, v):
    bg(c, "moss"); ridge(c, 480, 170, "#6d8a76", 9, 1.2); ridge(c, 700, 90, FERN, 5, 1.5); deck(c, t, 20, 150); ground(c, 860, "#5f7d48"); g = ease(v(0.72, 1.2)); thouse(c, 1330, 870, 340, "#c9a58a", "#6f5a48"); P = [(1120, 528), (1330, 360), (1540, 528)]
    for (a, b), (d, e) in zip(P, P[1:]):
        for k in range(15): q = k / 14; x, y = lerp(a, d, q), lerp(b, e, q); gg = clamp(g * 2 - q); line(c, x, y, x + 8 * math.sin(k), y + 84 * gg, rg_col(k), 24) if gg > 0 else None
    rain(c, t, 1.3); knup(c, 380, 950, 480, t); knup(c, 800, 1000, 400, t + 1, -1, "#8a6a70"); tag(c, "THE KNUP", 560, 250, v(0.28), 84, "yel", -2); tag(c, "BOTH HANDS FREE", 560, 375, v(0.5), 50, "pap", 1); tag(c, "GRASS ROOF: QUIETER RAIN", 1260, 250, v(0.8), 48, "ink", 1); meter(c, t, "YEAR 1", "8.8 m")
def rg_col(k): return ("#a9a14e", "#8f9a46", "#c2b25a")[k % 3]
def y_bridge(c, t, v):
    bg(c, "moss"); ridge(c, 420, 120, "#7c967c", 11); water(c, 820, 280, t, "#5d8f95", 14); c.drawPath(poly([(0, 1080), (0, 560), (330, 600), (430, 1080)]), paint("#55703f")); c.drawPath(poly([(W, 1080), (W, 560), (1400, 600), (1300, 1080)]), paint("#55703f")); g = ease(v(0.1, 3.4))
    for x in (220, 1520): itree(c, x, 610, 560, "#466b3c")
    dk = lambda x, y0, sag: y0 + sag * 4 * ((x - 220) / 1300) * (1 - (x - 220) / 1300)
    for k in range(7):
        y0, sg = 400 + 34 * k, 96 + 10 * math.sin(k * 3); cl = ("#7a5c3f", "#8f6d48", "#65492f")[k % 3]; lw = 11 if k < 3 else 21
        for d in (1, -1): X = [(220 if d > 0 else 1520) + d * 650 * u / 30 for u in range(31)]; curve(c, [(x, dk(x, y0, sg) + 7 * math.sin(x * 0.02 + k)) for x in X], cl, lw, g, head=False)
    for k in range(12): x = 290 + 105 * k; q = ease(clamp(g * 1.5 - 0.5)); line(c, x, dk(x, 400, 96), x + 16 * math.sin(k), lerp(dk(x, 400, 96), dk(x, 590, 96), q), "#6b4c33", 9, q)
    w = v(0.62, 4.0); xx = lerp(330, 1300, w); you(c, xx, dk(xx, 590, 96), 240, "walk" if w < 1 else "stand", t, umb=YEL) if w > 0 else None
    if v(0.6) > 0: b = ease(v(0.66, 1.2)); c.save(); c.translate(870, 800 + 190 * b); c.rotate(14 * b); rect(c, -380, 0, 760, 30, "#8a7350"); [line(c, -340 + 170 * k, 0, -340 + 170 * k, 90, "#6f5a3c", 20) for k in range(5)]; c.restore()
    rain(c, t, 1.1); tag(c, "GROWN, NOT BUILT", 870, 120, v(0.08), 72, "yel", -2); tag(c, "LIVING FIG ROOTS", 870, 240, v(0.35), 50, "pap", 1); meter(c, t, "YEAR 1", "8.8 m")
def y_cta(c, t, v):
    y_bridge_end(c, t); tag(c, "WHILE YOUR SOCKS DRY", 870, 130, v(0.05), 64, "yel", -2); line(c, 420, 320, 1330, 300, INK, 7)
    for k in range(6): x = 500 + 145 * k; y = 318 - 20 * k / 6; c.save(); c.translate(x, y); c.rotate(5 * math.sin(t * 2 + k)); c.scale(1.5, 1.7); cl = (YEL, "#a04a35", PAPER)[k // 2]; rrect(c, -24, 0, 48, 110, 10, cl); rrect(c, -24, 84, 92, 46, 22, cl); rect(c, -24, 14, 48, 12, INK, 0.5); q = (t * 0.8 + k * 0.3) % 1; drop(c, 50, 140 + 120 * q, 9, WATER, 0, 1 - q); c.restore()
def y_bridge_end(c, t):
    bg(c, "room"); circle(c, 240, 420, 420, "#ffce7a", 0.16, blur=120); rect(c, 0, 960, W, 120, "#2a1d15"); line(c, 90, 960, 90, 420, "#8a6a48", 14); c.drawPath(poly([(20, 430), (55, 310), (125, 310), (160, 430)]), paint("#ffce7a")); umbtop(c, 1780, 900, 120, YEL, 8); c.save(); c.clipRect(skia.Rect.MakeXYWH(1420, 160, 400, 520)); c.drawImage(wash("storm", 400, 520), 1420, 160); ridge(c, 560, 40, FERN, 5); rain(c, t, 2.0, x0=1420, y0=160, w=400, h=520); c.restore(); pane(c, 1420, 160, 400, 520, t); you(c, 240, 1000, 420, "sit", t); rrect(c, 140, 870, 210, 100, 18, "#a04a35"); frog(c, 1600, 680, 90, t)

# ================================================================== PANELS: the green century
def c_tall(c, t, v):
    bg(c, "storm"); ridge(c, 900, 40, "#7d8a86", 3); ground(c, 940, "#56645f"); f = ease(v(0.15, 3.2)); S = 0.86; base = 940; hh = 877 * S * f
    x = 620
    for k, (w, h) in enumerate(((190, 250), (150, 410), (112, 560), (76, 660), (42, 730))): rect(c, x - w / 2, base - h * S, w, h * S, mix("#a9b7bb", INK, 0.06 * k)); rect(c, x - w / 2, base - h * S, w, h * S, INK, 0.6, stroke=4)
    line(c, x, base - 730 * S, x, base - 828 * S, "#a9b7bb", 12); rect(c, 1010, base - 830 * S, 230, 830 * S, INK, 0.0); water(c, base - hh, hh + 1, t, "#6fa9be", 7, 1010, 1240); rrect(c, 1005, 100, 240, 845, 16, PAPER, 1, stroke=10)
    for k in range(1, 9): line(c, 1010, base - k * 100 * S, 1060, base - k * 100 * S, PAPER, 6); T(c, str(k * 100), 990, base - k * 100 * S, 36, PAPER, 1, align="r")
    rain(c, t, 1.0); T(c, f"{num(877 * f)} m", 1480, 300, 130, YEL, 1, 420); tag(c, "100 YEARS OF RAIN", 1530, 430, v(0.05), 44, "ink"); tag(c, "BURJ KHALIFA: 828 m", 420, 150, v(0.75), 48, "pap", -2); you(c, 300, 1010, 130, "up", t); tree2(c, 420, 950, 60); rough(c, v(0.1))
def c_hammer(c, t, v):
    bg(c, "storm"); c.drawImageRect(wash("soil", W, 500), skia.Rect.MakeXYWH(0, 640, W, 440), LINR); line(c, 0, 640, W, 640, "#3b2a1c", 9); g = v(0.45, 0.4)
    for k in range(3):
        q = (t * 1.1 + k / 3) % 1; x = 300 + 420 * k; y = lerp(-100, 590, clamp(q / 0.45) ** 2)
        if q < 0.45: drop(c, x, y, 92, sq=0.85)
        else:
            z = (q - 0.45) / 0.55; oval(c, x, 645, 60 + 130 * z, 20, "#5a3f28", 1 - z)
            for j in range(7): an = math.radians(-165 + 25 * j); d = 300 * z; circle(c, x + math.cos(an) * d * 1.15, 630 + math.sin(an) * d + 240 * z * z, 32 * (1 - 0.5 * z), ("#9b7a54", WATER)[j % 2])
    tag(c, "EVERY DROP IS A TINY HAMMER", 760, 120, v(0.1) * (1 - g), 60, "yel", -2)
    if g > 0: T(c, "15,000,000,000 TONNES", 820, 190, 130, YEL, g, 1400); tag(c, "OF MUD AND SAND TO THE SEA, EVERY YEAR, TODAY", 820, 310, g, 44, "ink"); water(c, 800 + 90 * (1 - g), 290, t, "#8a6b45", 16); [circle(c, (t * (330 + 40 * (k % 3)) + 217 * k) % 2100 - 90, 850 + 48 * (k % 5) + 8 * math.sin(t * 3 + k), 15 + 6 * (k % 4), ("#5a3f28", "#b88c5c", "#6b4f35")[k % 3]) for k in range(18)]; tag(c, "OURS: FAR MORE", 820, 720, v(0.85), 64, "red", 2)
    meter(c, t, "CENTURY", "877 m")
def c_brown(c, t, v):
    bg(c, "storm"); f = ease(v(0.05, 2.2)); water(c, 300, 790, t, mix("#4f9ab0", "#8a6b45", 0.85 * f), 14); c.drawPath(poly([(0, 190), (430, 260), (560, 420), (620, 1080), (0, 1080)]), paint("#6d8a55")); c.drawPath(poly([(0, 190), (430, 260), (560, 420), (620, 1080)], False), paint(FERN, stroke=16))
    for k in range(6): q = (t * 0.12 + k / 6) % 1; circle(c, 560 + 1250 * q, 420 + 210 * q + 50 * math.sin(k * 3), 110 + 190 * q, MUD, 0.5 * f * (1 - q), blur=40)
    for k in range(4): x = 800 + 250 * k; c.drawPath(poly([(x, 310), (x + 90, 310), (x + 10, 980), (x - 170, 980)]), paint("#fff6cf", 0.22 * (1 - f)))
    c.drawPath(poly([(560, 1080), (620, 985), (W, 960), (W, 1080)]), paint("#b99a6a" if f < 0.5 else "#7a6040")); dz = ease(v(0.66, 1.4))
    for k in range(26): x = 680 + 44 * k; c.save(); c.translate(x, 990); c.rotate(7 * math.sin(t * 1.8 + k * 0.6) + 62 * dz); line(c, 0, 0, 0, -(120 + 50 * math.sin(k * 2)) * (1 - 0.35 * dz), mix("#58a05a", "#6b5a3c", dz), 14); c.restore()
    for k in range(3): fx = 1000 + 260 * k + 60 * math.sin(t + k); oval(c, fx, 620 + 70 * k, 54, 26, "#f0a04a", 1 - 0.75 * f); c.drawPath(poly([(fx - 48, 620 + 70 * k), (fx - 96, 590 + 70 * k), (fx - 96, 650 + 70 * k)]), paint("#f0a04a", 1 - 0.75 * f))
    rain(c, t, 1.0, h=310); tag(c, "THE COAST TURNS BROWN", 1060, 110, v(0.08), 64, "yel", -1); tag(c, "NO LIGHT ON THE SEABED", 1200, 850, v(0.55), 52, "ink"); meter(c, t, "CENTURY", "877 m")
def c_moss(c, t, v):
    bg(c, "moss"); ground(c, 860, "#5f7d48"); g = ease(v(0.15, 3.4)); rain(c, t, 0.8)
    rect(c, 235, 60, 190, 820, "#4a3a2c"); [line(c, 270 + 40 * k, 860, 262 + 40 * k, 150, "#362a20", 8) for k in range(4)]; grow(c, [(262, 870), (262, 200)], 44, g, 2); grow(c, [(350, 870), (350, 420)], 36, g - 0.15, 9); grow(c, [(410, 870), (410, 560)], 32, g - 0.1, 7)
    c.drawPath(poly([(620, 890), (660, 640), (840, 540), (1030, 620), (1090, 890)]), paint("#7f8b8f")); c.drawPath(poly([(620, 890), (660, 640), (840, 540), (1030, 620), (1090, 890)]), paint(INK, 0.5, stroke=6)); grow(c, [(650, 680), (840, 545), (1030, 625), (1070, 800)], 42, g, 4); grow(c, [(700, 760), (960, 720)], 34, g - 0.2, 8)
    rect(c, 1220, 560, 440, 70, "#9aa3a3"); rect(c, 1250, 630, 90, 250, "#8a9393"); rect(c, 1540, 630, 90, 250, "#8a9393"); grow(c, [(1225, 560), (1655, 560)], 40, g, 5); grow(c, [(1262, 870), (1262, 640)], 32, g - 0.1, 6); grow(c, [(1610, 870), (1610, 640)], 32, g - 0.15, 3)
    for k, (s, x) in enumerate((("BARK", 330), ("BARE ROCK", 855), ("CONCRETE", 1440))): tag(c, s, x, 960, v(0.66 + 0.1 * k), 54, "pap")
    tag(c, "MOSS: NO ROOTS NEEDED", 1060, 120, v(0.3), 70, "yel", -2); tag(c, "IT DRINKS THROUGH ITS SURFACE", 1060, 245, v(0.45), 46, "ink"); frog(c, 850, 548, 110, t)
def c_street(c, t, v):
    g = ease(v(0.05, 3.0)); street(c, t, 880, max(0.02, g)); rect(c, 820, 700, 150, 190, "#8f9a9a"); rect(c, 800, 680, 190, 30, "#a9b3b3"); human(c, 895, 682, 360, "#a9b3b3"); grow(c, [(840, 860), (840, 700), (950, 700)], 22, g, 3); grow(c, [(872, 660), (868, 420)], 17, g * 1.1 - 0.1, 5); grow(c, [(872, 350), (895, 322), (918, 350)], 14, g, 6); grow(c, [(922, 410), (922, 560)], 15, g - 0.15, 4)
    grow(c, [(0, 884), (1900, 884)], 32, g, 8); rain(c, t, 0.9); rings(c, t, 100, 1600, 930, 1050, 9); you(c, 690, 1015, 330, "hold", t, umb=YEL); T(c, "YOUR STREET, YEAR 100", 850, 150, 110, PAPER, v(0.02), 1400); meter(c, t, "CENTURY", "877 m")
def c_lake(c, t, v):
    f = ease(v(0.5, 4.5)) if v(0.5) > 0 else 0; s = ease(v(0.2, 0.8)); bg(c, "dry" if f < 0.5 else "storm"); ridge(c, 430, 190, "#a8714a", 15, 1.0, "#e9c391"); ridge(c, 620, 80, "#8f5f40", 6, 1.3, "#e9c391"); rect(c, 0, 760, W, 320, "#e6d9c0"); [line(c, 200 * k - 40, 1080, 200 * k + 60, 770, "#c9b894", 6) for k in range(11)]
    y = lerp(lerp(1080, 905, s), 600, f); water(c, y, 1080 - y + 5, t, "#4f8ea5", 9); rain(c, t, 0.4 + 0.9 * (f > 0)); c.save(); c.translate(460, max(600, y) - 4 + 6 * math.sin(t * 2)); c.rotate(3 * math.sin(t * 1.7)); c.drawPath(poly([(-170, -20), (170, -20), (110, 44), (-110, 44)]), paint("#a04a35")); you(c, -10, 20, 260, "sit", t, umb=YEL); c.restore()
    tag(c, "DEATH VALLEY", 1000, 120, v(0.1), 74, "ink", -2); tag(c, "A SHALLOW LAKE, AUTUMN 2025", 1000, 250, v(0.4) * (1 - v(0.82, 0.2)), 48, "pap", 1); tag(c, "STILL RISING", 1000, 250, v(0.84), 60, "yel", 1); meter(c, t, "CENTURY", "877 m")

# ================================================================== PANELS: rain versus rock
def m_wear(c, t, v):
    bg(c, "storm"); f = ease(v(0.35, 4.0)); rg = random.Random(5); P = []
    for i in range(81): u = i / 80; e = min(1, 12 * u, 12 * (1 - u)); h = e * (70 + 330 * math.exp(-((u - 0.24) / 0.09) ** 2) + 120 * math.exp(-((u - 0.78) / 0.06) ** 2) + 30 * abs(math.sin(i * 1.7)) * (1 + 3 * math.exp(-((u - 0.24) / 0.1) ** 2)) * 0.5); P.append((180 + 1380 * u, 820 - h * (1 - 0.95 * f)))
    water(c, 826, 260, t, "#3f7688", 12); c.drawPath(poly(P + [(1560, 1080), (180, 1080)]), paint(shader=lin(0, 430, 0, 1080, [(0, "#8f9a8a", 1), (0.5, "#6d8a55", 1), (1, "#4a3a2c", 1)]))); c.drawPath(poly(P, False), paint(FERN, stroke=14)); deck(c, t, 60, 150); rain(c, t, 1.3, h=830)
    for k in range(10): q = (t * 0.35 + k / 10) % 1; circle(c, (lerp(500, 120, q) if k % 2 else lerp(1150, 1640, q)), 850 + 90 * q, 16, MUD, 0.9 * (1 - q))
    T(c, f"{10 * f:.1f} MILLION YEARS", 870, 320, 120, YEL, v(0.3), 1300); tag(c, "NORTH AMERICA, SIDEWAYS · TODAY'S PACE", 870, 960, v(0.2), 46, "ink"); tag(c, "ONE TEXTBOOK ESTIMATE", 870, 440, v(0.6), 46, "pap", 1); meter(c, t, "SO FAR", "88,000 km", a=v(0.55))
def m_float(c, t, v):
    bg(c, "mist"); rain(c, t, 0.9, h=460); base = 480; c.drawImageRect(wash("ember", W, 600), skia.Rect.MakeXYWH(0, base, W, 600), LINR); rect(c, 0, base, W, 600, "#d98a4a", 0.35); n = clamp((t - v.at(0.5)) / max(0.1, v.at(0.98) - v.at(0.5))) * 7 if v(0.5) > 0 else 0; cut = n % 1 if n < 7 else 0; k = int(min(n, 6.999)); q = 1 - 0.10 * k; up = 60 * cut if n < 7 else 0; x = 720
    with Layer(c, 1 - v(0.97, 0.4)):
        top = base - 250 * q; bot = base + 480 * q; M = [(x - 420 * q, base + 20), (x - 250 * q, base - 110 * q), (x - 160 * q, base - 90 * q), (x - 20 * q, top), (x + 90 * q, base - 130 * q), (x + 190 * q, base - 165 * q), (x + 430 * q, base + 20), (x + 330 * q, base + 240 * q), (x + 90 * q, bot), (x - 130 * q, bot - 30 * q), (x - 340 * q, base + 250 * q)]
        c.save(); c.translate(0, 6 * math.sin(t * 1.5) + (34 * (1 - ease(cut * 2)) if n > 0 and cut < 0.5 else 0)); p = poly(M); c.drawPath(p, paint(shader=lin(0, top, 0, bot, [(0, "#eef2ee", 1), (0.12, "#8f9a9a", 1), (0.4, "#6c7674", 1), (1, "#4a4542", 1)]))); c.drawPath(p, paint(INK, 1, stroke=9)); c.restore()
    line(c, 60, base, 1560, base, PAPER, 7, 0.9, dash=([26, 20], 0)); tag(c, "1/7 ABOVE", 1290, 380, v(0.24), 52, "pap", 1); tag(c, "6/7 BELOW", 1290, 720, v(0.3), 52, "ink", -1); arrow(c, 250, 950, 250, 770, YEL, 24, v(0.5)); tag(c, "THE ROOT BOBS UP", 330, 1010, v(0.5), 42, "yel"); tag(c, "MOUNTAINS FLOAT", 640, 110, v(0.18), 70, "yel", -2); meter(c, t, "WORN OFF", f"×{max(0, min(7, int(n + 0.15)))}", clamp(n / 7), False, a=v(0.45))
def m_acid(c, t, v):
    bg(c, "storm"); ridge(c, 620, 190, "#7f8b8f", 15, 0.8); water(c, 860, 230, t, "#3f7688", 12, 1050, W); c.drawPath(poly([(0, 1080), (0, 760), (700, 800), (1080, 870), (1160, 1080)]), paint("#6c7674")); deck(c, t, 50, 150); rain(c, t, 1.0)
    for k in range(9):
        q = (t * 0.16 + k / 9) % 1; P = bez((190 + 60 * (k % 3), 170), (230, 720), (980, 880)) if q < 0.7 else bez((980, 880), (1260, 900), (1420 + 30 * (k % 3), 1010)); u = q / 0.7 if q < 0.7 else (q - 0.7) / 0.3; x, y = P[int(u * 40)]; x += 20 * math.sin(k * 4); circle(c, x, y, 46, INK if q < 0.7 else "#e8dcc0"); T(c, "C" if q >= 0.7 else "CO₂", x, y, 40, PAPER if q < 0.7 else INK, 1, sk=None)
    rect(c, 1160, 1080 - 62 * ease(v(0.55, 1.4)), 760, 64, "#e8dcc0"); tag(c, "WEAK ACID RAIN", 760, 330, v(0.18), 54, "yel", -2); tag(c, "DISSOLVED ROCK", 420, 985, v(0.42), 50, "ink"); tag(c, "BURIED AT SEA", 1690, 950, v(0.6), 50, "pap"); thermometer(c, 1420, 380, 330, lerp(15, 4, ease(v(0.8, 1.6))), 25, 0, 1, False); tag(c, "THE PLANET COOLS", 1420, 720, v(0.82), 52, "sea", 1)
def m_catch(c, t, v):
    bg(c, "slate"); inside(c, "paper", 170, 150, 1300, 760); c.restore(); x0, y0, x1, y1 = 290, 800, 1400, 260; line(c, x0, y0, x1, y0, INK, 8); line(c, x0, y0, x0, y1, INK, 8); T(c, "EROSION SPEED", 845, 856, 46, INK, 1, sk=None); c.save(); c.translate(232, 530); c.rotate(-90); T(c, "CARBON CAPTURED", 0, 0, 42, INK, 1, 520, sk=None); c.restore()
    P = [(x0 + (x1 - x0) * u, y0 - (y0 - y1 - 60) * (1 - 0.0) * (math.sin(3.14 * min(1, u / 0.42 * 0.5)) if u < 0.42 else 1 - 1.3 * (u - 0.42) ** 1.35)) for u in (k / 60 for k in range(61))]; q = ease(v(0.2, 3.2)); curve(c, P, "#3f7f96", 20, q, head=False); i = min(60, int(60 * q)); circle(c, *P[i], 26, YEL); circle(c, *P[i], 26, INK, 1, stroke=6)
    px, py = P[25]; line(c, px, y0, px, py, INK, 5, v(0.45), dash=([14, 12], 0)); tag(c, "0.1 mm A YEAR", px, 210, v(0.45), 56, "yel", -1); tag(c, "TOO FAST: OTHER ROCKS LEAK CARBON", 1040, 730, v(0.72), 40, "ink"); tag(c, "AN ICE AGE?", 800, 75, v(0.02), 60, "sea"); toon(c, v(0.3), "CURVE SIMPLIFIED"); T(c, "?", 1680, 480, 420, YEL, v(0.86), 360)

# ================================================================== PANELS: the twist
@lru_cache(maxsize=4)
def lava(w, h, cool):
    rg = np.random.RandomState(9); n = np.zeros((h // 2, w // 2), np.float32); yy = (np.linspace(0, 1, h // 2) ** 0.7)[:, None]
    A = cv2.resize(rg.rand(14, 20).astype(np.float32), (w // 2, h // 2), interpolation=cv2.INTER_CUBIC); B = cv2.resize(rg.rand(30, 44).astype(np.float32), (w // 2, h // 2), interpolation=cv2.INTER_CUBIC); d = np.minimum(np.abs(A - 0.5), np.abs(B - 0.5) * 1.5) + 0.05 * (B - 0.5); q = np.clip(1 - d / (0.02 if cool else 0.13), 0, 1)[:, :, None]
    o = np.array([46, 42, 46] if cool else [74, 30, 26]) * (1 + 0.5 * (A[:, :, None] - 0.5)) * (1 - q) + np.array([150, 52, 30] if cool else [255, 150, 44]) * q; z = np.full((h // 2, w // 2, 4), 255, np.uint8); z[:, :, :3] = np.clip(o, 0, 255); return skia.Image.fromarray(np.ascontiguousarray(z), colorType=skia.kRGBA_8888_ColorType, copy=True)
def lavaland(c, y, cool):
    w, h = dims(c); D = skia.Rect.MakeLTRB(0, y, w, h); c.drawImageRect(lava(w, 800, False), D, LINR)
    if cool > 0: p = skia.Paint(); p.setAlphaf(clamp(cool)); c.drawImageRect(lava(w, 800, True), D, LINR, p)

def t_drink(c, t, v):
    bg(c, "room"); rect(c, 0, 820, W, 260, "#6f4e35"); line(c, 0, 820, W, 820, "#2a1d15", 10); f = ease(v(0.1, 1.0)); x = 960; c.drawPath(poly([(x - 170, 330), (x + 170, 330), (x + 130, 840), (x - 130, 840)]), paint("#ffffff", 0.16)); hh = 420 * f; yy = 834 - hh; k = hh / 510; c.drawPath(poly([(x - 128 - 40 * k, yy), (x + 128 + 40 * k, yy), (x + 126, 834), (x - 126, 834)]), paint("#6fa9be")); oval(c, x, yy, 128 + 40 * k, 16, "#a9d0dc"); c.drawPath(poly([(x - 170, 330), (x + 170, 330), (x + 130, 840), (x - 130, 840)]), paint(PAPER, 0.9, stroke=9))
    if f < 0.98: line(c, x, -10, x, yy, "#6fa9be", 34)
    for j in range(5): q = (t * 0.5 + j / 5) % 1; circle(c, x - 80 + 40 * j, lerp(820, yy + 20, q), 9, "#ffffff", 0.7, stroke=3) if f > 0.9 else None
    p = v(0.6); tag(c, "VINTAGE: OVER 4 BILLION YEARS", 1130, 945, p, 56, "yel", -2); you(c, 420, 1010, 620, "point", t); icloud(c, 1560, 260, 130, "#8fa3ab"); rain(c, t, 2.4, x0=1400, y0=300, w=320, h=420)
def t_hit(c, t, v):
    bg(c, "night"); stars(c, W, H, t, 0.8, 5); q = v(0.02, 1.9); hit = q >= 1; R = 300; x, y = 800, 560
    if not hit: globe(c, x, y, R, 40 - 10 * t, "dry"); mx, my = lerp(1900, x + 250, ein(q)), lerp(60, y - 260, ein(q)); circle(c, mx, my, 160, "#8a5a44"); circle(c, mx - 30, my - 30, 150, "#a8714a"); [circle(c, mx + dx, my + dy, r, "#7a4a36") for dx, dy, r in ((-60, 20, 30), (40, -50, 24), (20, 60, 36))]
    else:
        z = t - v.at(0.02) - 1.9; st = ease(v(0.72, 1.4)); circle(c, x, y, R * 1.25, "#ff7a2c", 0.45, blur=70); globe(c, x, y, R, 40 - 10 * t, "lava", steam=st)
        for k in range(18): an = k * 0.35 + 0.5 * z; d = R * (1.25 + 0.9 * eout(z / 3)) + 40 * math.sin(k * 5); circle(c, x + d * math.cos(an), y - 0.42 * d * math.sin(an), 9 + 9 * (k % 3), ("#ff9a3c", "#c9562c", "#8a5a44")[k % 3])
        circle(c, x, y, 2000 * z, "#fff1d0", clamp(1 - z * 1.6)) if z < 0.7 else None; m = ease(v(0.45, 1.6)); moon(c, 1420, 300, 90 * m, 0.9) if m > 0.02 else None; tag(c, "THE MOON, PROBABLY", 1420, 440, v(0.5), 44, "ink"); tag(c, "A SKY FULL OF STEAM", 800, 960, v(0.76), 62, "yel", -1)
    tag(c, "4.5 BILLION YEARS AGO", 560, 100, v(0.02), 60, "ink", -2)
def t_fall(c, t, v):
    bg(c, "ember"); st = v(0.72, 1.0); cool = ease(v(0.3, 3.0)); [icloud(c, 160 + 330 * k + 20 * math.sin(t * 0.5 + k), 130 + 60 * math.sin(k * 2), 230, mix("#c98f6a", "#6d6a70", cool)) for k in range(7)]; ridge(c, 700, 110, mix("#5a2a20", "#3c3a3e", cool), 8, 1.3, EMBER); lavaland(c, 780, cool)
    if st > 0:
        rain(c, t, 1.6 * st); rg = random.Random(2)
        for k in range(10): q = (t * 0.7 + rg.random()) % 1; circle(c, rg.random() * W, 900 - 170 * q, 30 + 60 * q, "#f2e6da", 0.35 * (1 - q) * st, blur=14)
    tag(c, "ZAHNLE AND COLLEAGUES, 2007", 720, 110, v(0.05), 48, "ink", -1); tag(c, "THE ROCK SETS", 720, 400, v(0.5) * (1 - v(0.78, 0.2)), 64, "pap"); T(c, "THE FIRST RAIN", 800, 440, 200, YEL, v(0.84), 1400); toon(c, 1)
def t_hot(c, t, v):
    bg(c, "ember"); f = ease(v(0.3, 1.6)); [icloud(c, 120 + 330 * k, 80, 200, "#5a5158") for k in range(7)]; water(c, 700, 380, t, "#7a5a62", 18); rain(c, t, 1.4, h=720)
    for k in range(9): q = (t * 0.35 + k / 9) % 1; circle(c, 120 + 200 * k, 720 - 260 * q, 50 + 70 * q, "#f2e6da", 0.3 * (1 - q), blur=20)
    x, y = 560, 620; rrect(c, x - 280, y - 110, 560, 330, 60, "#9aa9ad"); rrect(c, x - 280, y - 110, 560, 330, 60, INK, 1, stroke=10); rrect(c, x - 310, y - 160, 620, 76, 30, "#7d8d92"); rrect(c, x - 310, y - 160, 620, 76, 30, INK, 1, stroke=10); rect(c, x - 24, y - 232, 48, 74, INK); sh = 4 * math.sin(t * 50); circle(c, x + sh, y - 250, 34, "#b83a24"); [line(c, x + 50 + 30 * k, y - 250 - 14 * k, x + 50 + 30 * k + 34, y - 280 - 14 * k, PAPER, 12, 0.5 + 0.5 * math.sin(t * 12 + k)) for k in range(3)]; rrect(c, x - 190, y - 30, 380, 150, 14, "#ffb070"); water(c, y + 10, 110, t, "#6fa9be", 9, x - 188, x + 188)
    T(c, f"{num(20 + 207 * f)} °C", 1290, 430, 240, YEL, v(0.28), 760); tag(c, "THE FIRST OCEAN, AND STILL LIQUID", 1290, 610, v(0.45), 46, "ink"); tag(c, "ONE TEAM'S CALCULATION", 1290, 720, v(0.5), 42, "pap"); tag(c, "PRESSURE COOKER", 560, 920, v(0.8), 56, "yel", -2)
def t_metre(c, t, v):
    bg(c, "slate"); rect(c, 0, 0, 930, H, "#8f3a22", 0.55); rain(c, t, 1.2); p = v(0.3)
    for k, (x, lab, sub, f0) in enumerate(((470, "THE FIRST RAIN", "FILLING THE OCEANS", 0.4), (1390, "TODAY", "AVERAGE SPOT ON EARTH", 0.58))): f = ease(v(f0, 1.2)); tube(c, x, 330, 190, 470, 0.72 * f, t, False, ticks=7); T(c, lab, x, 130, 92, PAPER, v(f0 - 0.06), 820); tag(c, sub, x, 225, v(f0 - 0.02), 42, "ink"); T(c, "1 m", x + 240, 520, 150, YEL, v(f0 + 0.05)); tag(c, "A YEAR, ROUGHLY", x, 880, v(f0 + 0.06), 46, "pap")
    if v(0.14) > 0 and p < 1: stamp(c, "STORM OF ALL STORMS?", 960, 560, v(0.14, 0.3) * (1 - p), 1, "#ffb84a", -5, 110)
    rect(c, 926, 0, 10, H, PAPER); tag(c, "IT JUST DIDN'T STOP", 930, 990, v(0.9), 66, "yel", -1)
def t_fill(c, t, v):
    bg(c, "storm"); deck(c, t, 50, 160, "#5a5158"); f = ease(v(0.05, 6.0)); B = [(0, 400), (180, 420), (330, 760), (700, 960), (1050, 930), (1290, 700), (1420, 420), (W, 400)]; w = W; rect(c, 0, 400, w, 700, "#7a5a48"); p = poly(B + [(w, 380), (0, 380)]); c.save(); c.clipPath(p, True); c.drawImage(wash("storm", W, H), 0, 0); rain(c, t, 1.4); y = lerp(960, 440, f); water(c, y, 1080 - y, t, "#3f7688", 13, 0, W); c.restore(); c.drawPath(poly(B, False), paint("#3b2a1c", stroke=14)); rain(c, t, 1.1, h=400)
    T(c, f"{num(round(2500 * f / 10) * 10)} YEARS", 760, 610, 170, YEL, v(0.05), 1000); tag(c, "AT 1 METRE A YEAR", 760, 740, v(0.15), 48, "ink"); tag(c, "NOAA: “THOUSANDS OF YEARS”", 760, 230, v(0.62), 58, "pap", -1); rough(c, v(0.1)); meter(c, t, "DEPTH", f"{2.5 * f:.1f} km", 0.9 * f, False)
def t_zircon(c, t, v):
    bg(c, "dry"); ridge(c, 560, 60, "#b5743f", 9, 1.3, "#e9c391"); ground(c, 760, "#a8633a"); x, y = 760, 520; s = 1 + 0.015 * math.sin(t * 2); c.save(); c.translate(x, y); c.scale(s, s); c.rotate(-14); P = [(0, -330), (135, -170), (135, 170), (0, 330), (-135, 170), (-135, -170)]; circle(c, 0, 0, 330, "#fff1d0", 0.5, blur=60); c.drawPath(poly(P), paint("#d98a5a"))
    for q, cl in (([(0, -330), (135, -170), (30, -130)], "#f0b88a"), ([(0, -330), (30, -130), (-135, -170)], "#e6a172"), ([(30, -130), (135, -170), (135, 170), (30, 200)], "#c9764a"), ([(30, 200), (135, 170), (0, 330)], "#a85c38"), ([(-135, 170), (30, 200), (0, 330)], "#b86a42")): c.drawPath(poly(q), paint(cl))
    c.drawPath(poly(P), paint(INK, 1, stroke=9)); drop(c, -50, 30, 62 * eback(v(0.34, 0.5)), "#6fa9be") if v(0.34) > 0 else None; c.restore(); tag(c, "4 BILLION YEARS OLD", 760, 110, v(0.05), 66, "yel", -2); tag(c, "HINTS OF FRESH WATER", 1230, 420, v(0.36), 52, "pap", 1); tag(c, "REALLY SMALLER THAN A GRAIN OF SAND", 760, 930, v(0.12), 42, "ink"); q = v(0.68); icloud(c, 1420, 190, 120, "#5c707a", v(0.5)); rain(c, t, 2.2 * v(0.5), x0=1290, w=260, y0=230, h=130); stamp(c, "CASE NOT CLOSED", 1400, 660, q, 1, "#6e140c", -6, 84)

# ================================================================== PANELS: outro
def o_window(c, t, v):
    bg(c, "storm"); ridge(c, 560, 70, "#7d9299", 3); [thouse(c, 260 + 330 * k, 760, 230, mix(PAPER, STEEL, 0.25 + 0.1 * (k % 3)), ("#8a5048", "#4f6572")[k % 2]) for k in range(5)]; ground(c, 760, "#56645f"); deck(c, t, 40, 150); rain(c, t, 1.3); pane(c, 260, 60, 1400, 760, t); 
    for a in ((0, 0, 245, H), (1675, 0, 245, H), (0, 0, W, 45), (0, 835, W, 245)): rect(c, *a, "#4a382b")
    rect(c, 200, 835, 1520, 46, "#8a6a48"); you(c, 860, 1085, 560, "palm", t, -1); frog(c, 1380, 838, 110, t)
    for k, (s, f) in enumerate((("EVERY OCEAN", 0.42), ("EVERY RIVER", 0.58), ("AND YOU", 0.88))): tag(c, s, (470, 1420, 960)[k], (200, 260, 130)[k], v(f), (54, 54, 76)[k], ("pap", "pap", "yel")[k], (-3, 2, -1)[k])
def o_stop(c, t, v):
    f = ease(v(0.34, 1.4)); bg(c, "storm"); 
    with Layer(c, f): bg(c, "sun")
    psun(c, 1430, 230 + 300 * (1 - f), 110, t, f); 
    if f > 0.3: c.save(); c.translate(0, 330); icon(c, 3, 820, 330, 560 * f, t); c.restore()
    ridge(c, 760, 60, "#8fb04f", 6); ground(c, 880, "#6d9a48"); rain(c, t, 1.4 * (1 - f) + 0.005); [icloud(c, 150 + 330 * k - 900 * f * (1 if k < 3 else -1), 90, 170, "#5c707a", 1 - 0.6 * f) for k in range(6)]; you(c, 800, 980, 440, "hold" if v(0.62) > 0 else "stand", t, umb=YEL if v(0.62) > 0 else None); q = v(0.62); tag(c, "JUST BOUGHT IT", 1180, 480, q, 54, "ink", 3); arrow(c, 1110, 540, 1020, 600, INK, 16, q)
def o_ask(c, t, v):
    bg(c, "slate"); deck(c, t, 20, 140); rain(c, t, 1.1)
    for k, (s, f) in enumerate((("THE SUN", 0.42), ("THE STARS", 0.5), ("DRY SOCKS", 0.6))):
        x = 430 + 530 * k; p = v(f); y = 560 + 20 * (1 - eout(p)); rrect(c, x - 220, y - 230, 440, 470, 24, INK, 0.75 * p)
        with Layer(c, p):
            if k < 2: icon(c, k, x, y - 30, 220, t)
            else: [(rrect(c, x + dx - 36, y - 170, 72, 190, 14, YEL), rrect(c, x + dx - 36, y - 24, 140, 76, 36, YEL), rect(c, x + dx - 36, y - 145, 72, 18, INK, 0.6)) for dx in (-90, 50)]
        T(c, s, x, y + 180, 66, PAPER, p, 400)
    T(c, "WHAT WOULD YOU MISS FIRST?", 960, 190, 130, YEL, v(0.14), 1700); tag(c, "TELL ME IN THE COMMENTS", 960, 930, v(0.84), 60, "pap", -1); umbtop(c, 130, 960, 140, YEL, 14 * t); umbtop(c, 1800, 940, 120, "#7d949c", -12 * t)

# ================================================================== PANELS: Shorts (1080 x 1920; subject between 0.20H and 0.58H)
def blk(c, y, colr): rect(c, 0, y, 1080, 1920 - y, colr); line(c, 0, y, 1080, y, mix(colr, INK, 0.5), 9)
def s_start(c, t, v):
    bg(c, "night"); ridge(c, 800, 60, "#22343f", 3); [thouse(c, 130 + 275 * k, 1080, 240, mix(PAPER, "#33475a", 0.6), ("#5a3a38", "#33475a")[k % 2]) for k in range(4)]; blk(c, 1080, "#26363c"); deck(c, t, 330 - 250, 190, "#3a4a58", 4); q = prog(t, 0.5, 0.4); rain(c, t, 1.4 * q + 0.01); rings(c, t, 0, 1080, 1120, 1880, 14, 1.3); you(c, 540, 1110, 470, "up" if t < 1.6 else "hold", t, umb=YEL if t >= 1.6 else None)
    g = v(0.52, 0.5)
    if g > 0: c.save(); c.translate(0, 0); rr = 1500 * ease(g); p = skia.Path(); p.addCircle(540, 780, rr); c.clipPath(p, True); bg(c, "slate"); globe(c, 540, 870, 270, 60 - 22 * t); rainball(c, 540, 870, 270, t, 20); you(c, 540, 612, 120, "hold", t, umb=YEL); c.restore()
def s_layer(c, t, v):
    bg(c, "storm"); f = ease(v(0.3, 1.8)); icloud(c, 540, 470, 300, "#8fa3ab", 1 - 0.75 * f); rain(c, t, 2.0 * (1 - f) + 0.01, y0=480, h=560)
    if v(0.22) < 1: stamp(c, "GIANT FLOOD", 540, 560, v(0.06, 0.3), 1, "#b83a24", -7, 120); xmark(c, 540, 560, 190, v(0.14, 0.3))
    hh = 92 * f; water(c, 1080 - hh, hh + 2, t, "#6fa9be", 6); c.drawImageRect(wash("soil", 1080, 840), skia.Rect.MakeXYWH(0, 1080, 1080, 840), LINR); line(c, 0, 1080, 1080, 1080, "#3b2a1c", 9); [circle(c, 90 + (k * 233) % 980, 1340 + (k * 97) % 540, 16 + 7 * (k % 4), ("#9b7a54", "#6b4f35")[k % 2]) for k in range(22)]; rect(c, 60, 850, 170, 232, PAPER); rect(c, 60, 850, 170, 232, INK, 1, stroke=7); [(line(c, 230, 1080 - k * 18.4, 230 - (74 if k % 2 == 0 else 36), 1080 - k * 18.4, INK, 6), T(c, str(k // 2), 108, 1080 - k * 18.4, 32, INK, 1 if k % 2 == 0 and 0 < k else 0, sk=None)) for k in range(12)]; frog(c, 860, 1085, 180, t); T(c, "2.5 cm", 560, 720, 270, YEL, v(0.66), 980); tag(c, "ALL THE WATER IN THE SKY", 540, 480, v(0.4), 58, "ink", -1)
def s_loop(c, t, v):
    bg(c, "mist"); ridge(c, 900, 120, "#8aa08f", 13); water(c, 1010, 920, t, "#4b8296", 16, 0, 520); c.drawPath(poly([(500, 1920), (520, 1040), (640, 1000), (1080, 980), (1080, 1920)]), paint("#6d8a55")); thouse(c, 840, 1000, 260); icloud(c, lerp(240, 800, (t * 0.35) % 1), 450, 170, "#5c707a"); icloud(c, 840, 430, 190, "#4c5e68"); rain(c, t, 2.0, x0=680, w=340, y0=500, h=480)
    for k, (q, lab, x, y) in enumerate(((bez((230, 980), (130, 740), (280, 560)), "UP", 170, 830), (bez((330, 400), (520, 330), (700, 400)), "ACROSS", 480, 560), (bez((1010, 560), (1060, 760), (1000, 950)), "DOWN", 900, 620), (bez((860, 1090), (620, 1130), (390, 1090)), "BACK", 590, 1000))): p = v(0.3 + 0.16 * k, 0.45); curve(c, q, YEL, 30, ease(p)); tag(c, lab, x, y, p, 60, "ink")
def s_soil(c, t, v):
    bg(c, "storm"); f = ease(v(0.45, 1.6)); c.drawImageRect(wash("soil", 1080, 1300), skia.Rect.MakeXYWH(0, 700, 1080, 1220), LINR); line(c, 0, 700, 1080, 700, "#3b2a1c", 11); rg = random.Random(12); rain(c, t, 1.2, h=700); [corn(c, 130 + 205 * i, 706, 300, f * 0.9, t) for i in range(5)]
    for j in range(8):
        for i in range(7):
            x, y = 60 + 175 * i + (85 if j % 2 else 0), 790 + 145 * j; wet = f > ((i * 7 + j * 5) % 12) / 13 + 0.02; gx, gy = x + 88, y + 60; circle(c, gx, gy, 36, "#6fa9be" if wet else "#e6d9c0"); circle(c, gx, gy, 36, INK, 0.35, stroke=3); T(c, "AIR", gx, gy, 28, INK, 0 if wet else 0.9, sk=None); rr = rg.uniform(54, 68); c.drawPath(poly([(x + rr * math.cos(a * 0.9), y + 0.8 * rr * math.sin(a * 0.9)) for a in range(7)]), paint(rg.choice(["#7a5c3f", "#9b7a54", "#65492f"])))
    tag(c, "OXYGEN: GONE IN 2 DAYS", 540, 1060, v(0.62), 66, "yel", -2)
def s_year(c, t, v):
    bg(c, "slate"); rain(c, t, 1.4)
    for k, (i, lab, f) in enumerate(((1, "STAR", 0.4), (2, "SHADOW", 0.58), (3, "RAINBOW", 0.78))):
        p = v(f - 0.16); y = 500 + 225 * k; rrect(c, 110, y - 100, 860, 200, 22, INK, 0.75 * p)
        with Layer(c, p * (1 - 0.5 * v(f + 0.05))): icon(c, i, 280, y - 4, 105, t)
        T(c, lab, 660, y, 105, PAPER, p, 440); xmark(c, 280, y, 70, v(f + 0.04, 0.3))
    [you(c, 200 + 230 * k, 1880, 420, "up", t, 1, ("#5d7480", YEL, "#7d949c", "#8a6a70")[k]) for k in range(4)]
def s_moss(c, t, v):
    bg(c, "moss"); g = ease(v(0.1, 2.4)); ridge(c, 760, 70, "#8aa08f", 3); thouse(c, 210, 1090, 420, "#d9cdb5", "#8a5048", g); thouse(c, 900, 1090, 380, "#c9a58a", "#4f6572", g); blk(c, 1090, mix("#56645f", FERN, g)); grow(c, [(0, 1096), (1080, 1096)], 40, g, 8); rect(c, 480, 900, 150, 200, "#8f9a9a"); rect(c, 460, 880, 190, 30, "#a9b3b3"); human(c, 555, 882, 420, "#a9b3b3"); grow(c, [(500, 1090), (500, 895), (620, 895)], 28, g, 3); grow(c, [(520, 870), (520, 570), (555, 490), (592, 570), (592, 760)], 32, g * 1.1 - 0.1, 5); rain(c, t, 1.3); frog(c, 840, 1240 + 160, 210, t) if False else None; tag(c, "EVEN THE STATUES", 540, 420, v(0.55), 70, "yel", -2); you(c, 300, 1880, 420, "hold", t, umb=YEL)
def s_ocean(c, t, v):
    f = ease(v(0.36, 2.6)); bg(c, "ember"); [icloud(c, 130 + 280 * k, 430 + 40 * math.sin(k * 2), 220, mix("#b07a5a", "#5a5158", f)) for k in range(4)]; ridge(c, 840, 110, mix("#5a2a20", "#3c3a3e", f), 8, 1.2, EMBER); lavaland(c, 940, f)
    y = lerp(1960, 860, ease(v(0.42, 3.0))); water(c, y, 1925 - y, t, "#3f7688", 16); rain(c, t, 1.8 * v(0.2, 0.6)); T(c, "THOUSANDS", 540, 560, 190, YEL, v(0.42), 980); T(c, "OF YEARS OF RAIN", 540, 700, 110, PAPER, v(0.46), 980); tag(c, "EARTH'S FIRST OCEAN", 540, 960, v(0.6), 64, "ink", -2)

GEM = ("#bfefff", "#7fd0f0", "#e8fbff", "#4fa8d8", "#9fe0f8")
def gem(c, x, y, s, rot=0.0, a=1.0, tone=0):
    """faceted diamond, side view"""
    c.save(); c.translate(x, y); c.rotate(rot); P = lambda *q: [(u * s, w * s) for u, w in q]; G = GEM if tone == 0 else tuple(mix(k, "#8a6fd0", 0.3) for k in GEM)
    for q, cl in ((P((-1, -0.25), (-0.55, -0.7), (-0.4, -0.25)), G[1]), (P((-0.55, -0.7), (0, -0.7), (-0.4, -0.25)), G[2]), (P((0, -0.7), (0.4, -0.25), (-0.4, -0.25)), G[0]), (P((0, -0.7), (0.55, -0.7), (0.4, -0.25)), G[2]), (P((0.55, -0.7), (1, -0.25), (0.4, -0.25)), G[3]), (P((-1, -0.25), (-0.4, -0.25), (0, 0.95)), G[4]), (P((-0.4, -0.25), (0.4, -0.25), (0, 0.95)), G[2]), (P((0.4, -0.25), (1, -0.25), (0, 0.95)), G[1])): c.drawPath(poly(q), paint(cl, a))
    c.drawPath(poly(P((-1, -0.25), (-0.55, -0.7), (0.55, -0.7), (1, -0.25), (0, 0.95))), paint("#12305a", a, stroke=max(2.5, 0.05 * s))); c.restore()
def gems(c, t, n, y0, y1, s0, s1, sp=500, seed=2, a=1.0):
    rg = random.Random(seed)
    for k in range(n): x, ph, s, r = rg.random() * 1080, rg.random(), rg.uniform(s0, s1), rg.uniform(-60, 60); q = (ph + t * sp / (y1 - y0)) % 1; gem(c, x, lerp(y0, y1, q), s, r + 50 * t * (-1) ** k, a * min(1, 8 * q, 8 * (1 - q)), k % 3 == 0)
def nep(c, x, y, R, t):
    circle(c, x, y, R * 1.1, "#6fb4ff", 0.35, blur=40); c.save(); p = skia.Path(); p.addCircle(x, y, R); c.clipPath(p, True); c.drawCircle(x, y, R, paint(shader=rad(x - 0.4 * R, y - 0.4 * R, 1.9 * R, [(0, "#7fb8ff", 1), (0.5, "#2f6fd0", 1), (1, "#0c1f62", 1)])))
    for k, yy in enumerate((-0.6, -0.25, 0.12, 0.45, 0.72)): oval(c, x + 0.2 * R * math.sin(t * 0.4 + k), y + yy * R, R * 1.1, R * 0.05, "#a9d0ff", 0.25)
    oval(c, x - 0.25 * R + 20 * math.sin(t * 0.5), y + 0.22 * R, 0.26 * R, 0.12 * R, "#143a9a", 0.8); c.restore()
def g_hook(c, t, v):
    bg(c, "deep"); stars(c, 1080, 1920, t, 0.9, 4); nep(c, 540, 860, 330, t); gems(c, t, 11, 380, 1900, 40, 105, 700, 2, ease(prog(t, 0.15, 0.3)))
def g_depth(c, t, v):
    bg(c, "deep"); f = ease(v(0.22, 2.4)); D = lerp(0, 760, f); rect(c, 120, 400, 340, 760, "#0c1f62"); 
    for k, cl in enumerate(("#8fc4ff", "#5a98ee", "#3a6fd0", "#2a50a8", "#1d3a84", "#152a66")): rect(c, 120, 400 + 127 * k, 340, 128, cl)
    [icloud(c, 180 + 110 * k, 425, 62, PAPER, 0.9) for k in range(3)]; rect(c, 120, 400, 340, 762, PAPER, 1, stroke=9); [gem(c, 180 + 74 * k, 1090 + 14 * math.sin(t * 3 + k), 34, 10 * k) for k in range(4)] if f > 0.85 else None; y = 400 + D * 0.9; line(c, 90, y, 500, y, YEL, 12); c.drawPath(poly([(500, y - 34), (560, y), (500, y + 34)]), paint(YEL)); T(c, f"{num(round(10000 * f, -2))} km", 790, clamp(y, 480, 1000), 120, YEL, 1, 480); tag(c, "DOWN", 770, clamp(y, 480, 1000) + 110, 1, 56, "ink")
    if v(0.62) > 0: p = v(0.62); T(c, "×1,000,000", 785, 520, 130, PAPER, p, 520); tag(c, "AND MORE PRESSURE", 790, 640, p, 46, "yel")
    you(c, 780, 1860, 420, "up", t, -1)
def g_squeeze(c, t, v):
    bg(c, "deep"); f = ease(v(0.05, 1.0)); q = ease(v(0.42, 0.7)); s = lerp(170, 20, q); cx, cy = 540, 760
    if q < 0.98:
        for k in range(4):
            an = math.radians(45 + 90 * k); bx, by = cx + math.cos(an) * s, cy + math.sin(an) * s; hx, hy = bx + math.cos(an) * (110 + 190 * f), by + math.sin(an) * (110 + 190 * f); line(c, bx, by, hx, hy, PAPER, 8, 0.5 * (1 - f)); circle(c, hx, hy, 50, PAPER, 1 - f); T(c, "H", hx, hy, 52, INK, 1 - f, sk=None)
            circle(c, bx, by, 96, INK); circle(c, bx, by, 96, STEEL, 1, stroke=8); T(c, "C", bx, by, 100, PAPER, 1)
    for sg in (-1, 1): x = cx + sg * lerp(560, 190 if q < 0.98 else 330, q); arrow(c, x + sg * 240, cy, x, cy, YEL, 46, v(0.36) * (1 - v(0.7, 0.2))); arrow(c, cx, cy + sg * (lerp(560, 190 if q < 0.98 else 300, q) * 0.72 + 130), cx, cy + sg * lerp(560, 190 if q < 0.98 else 300, q) * 0.72, YEL, 46, v(0.36)) if False else None
    if q >= 0.98: z = t - v.at(0.42) - 0.7; sk = ease(v(0.68, 1.6)); gem(c, cx, cy + 260 * sk, 170 * eback(min(1, 0.4 + z * 3)), 8 * math.sin(t * 2)); circle(c, cx, cy, 300 * z, "#ffffff", clamp(0.8 - z * 2)) if z < 0.4 else None; gems(c, t, 9, 1180, 1920, 30, 60, 300, 6, sk)
    tag(c, "CARBON, SQUEEZED HARD", 540, 440, v(0.3) * (1 - v(0.7, 0.2)), 60, "ink", -1); tag(c, "AND DOWN IT GOES", 540, 440, v(0.72), 62, "yel", -1)
def g_lab(c, t, v):
    bg(c, "slate"); hit = v(0.5, 0.25); rect(c, 0, 1090, 1080, 900, "#33444f"); [line(c, 540 + 130 * k, 1090, 540 + 420 * k, 1920, "#263540", 7) for k in range(-4, 5)]; [line(c, 0, yy, 1080, yy, "#263540", 7) for yy in (1160, 1290, 1520, 1860)]; line(c, 0, 1090, 1080, 1090, INK, 9); rrect(c, 40, 700, 300, 150, 20, "#9aa9ad"); rrect(c, 40, 700, 300, 150, 20, INK, 1, stroke=8); rect(c, 340, 748, 60, 54, INK); rect(c, 150, 850, 80, 240, "#5c686d"); c.drawPath(poly([(690, 590), (900, 590), (900, 660), (870, 700), (880, 1085), (710, 1085), (720, 700), (690, 660)]), paint("#9fd0d8", 0.75)); c.drawPath(poly([(690, 590), (900, 590), (900, 660), (870, 700), (880, 1085), (710, 1085), (720, 700), (690, 660)]), paint(INK, 1, stroke=8)); rect(c, 735, 540, 120, 54, "#b83a24")
    if 0 < v(0.42) and v(0.62) < 1: line(c, 400, 775, 715, 775, "#ff5a3a", 26 + 8 * math.sin(t * 50), 0.95); line(c, 400, 775, 715, 775, "#fff1d0", 10)
    if hit > 0: z = v(0.5, 1.2); circle(c, 795, 800, 60 + 200 * z, "#fff6d8", 0.8 * (1 - z)); [gem(c, 795 + math.cos(k * 0.9) * 210 * eout(z), 800 + math.sin(k * 0.9) * 230 * eout(z), 26 + 7 * (k % 3), k * 40) for k in range(7)]
    tag(c, "PLASTIC", 795, 470, v(0.28) * (1 - v(0.6, 0.2)), 56, "pap"); tag(c, "LASER", 190, 640, v(0.36), 56, "yel", -2); tag(c, "DIAMONDS: BILLIONTHS OF A METRE", 540, 440, v(0.66), 50, "ink"); [(c.save(), c.translate(300, 1000), None) and None for _ in ()]
def g_big(c, t, v):
    bg(c, "nep"); f = eback(clamp(v(0.05, 1.3))); s = lerp(50, 330, max(0, f)); gems(c, t, 8, 300, 1900, 20, 44, 260, 8, 0.8); gem(c, 540, 680, s, 6 * math.sin(t * 1.6)); T(c, "MILLIONS", 540, 900, 190, YEL, v(0.42), 960); T(c, "OF CARATS", 540, 1050, 130, PAPER, v(0.5), 960); you(c, 190, 1860, 300, "up", t)
def g_earth(c, t, v):
    bg(c, "storm"); ridge(c, 900, 50, "#7d9299", 3); thouse(c, 850, 1100, 360, "#d9cdb5", "#8a5048"); blk(c, 1100, "#56645f"); gems(c, t, 9, -100, 1160, 34, 52, 1500, 3); h = v(0.86); you(c, 290, 1100, 520, "hold" if h < 0.5 else "shrug", t, umb=YEL if h < 0.5 else None)
    if h > 0: p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(192, 530 - 200 * (1 - eout(h)), 200, 210), 180, 180); p.close(); c.drawPath(p, paint("#b83a24")); c.drawPath(p, paint(INK, 1, stroke=8))
    if v(0.44) > 0 and h < 0.5: [oval(c, 220 + 70 * k, 470 + 20 * (k % 2), 17, 13, INK) for k in range(4)]
    T(c, "70 km/h", 760, 680, 190, YEL, v(0.52), 560); tag(c, "ONE CARAT", 800, 800, v(0.56), 52, "pap"); tag(c, "OUR ROUGH MATH", 800, 1060, v(0.56), 42, "ink"); [gem(c, 60 + 140 * k, 1180 + 90 * (k % 5) + 60 * (k // 5), 40, k * 37) for k in range(10)] if v(0.3) > 0 else None
def g_worth(c, t, v):
    bg(c, "dry"); f = ease(v(0.72, 1.0)); blk(c, 1060, "#b5743f"); x = 540; rrect(c, x - 400, 690, 520, 260, 20, "#e2b23a"); c.drawPath(poly([(x - 440, 660), (x + 160, 660), (x + 110, 720), (x - 400, 720)]), paint("#c9972a")); rrect(c, x + 140, 740, 230, 220, 24, "#e2b23a"); rrect(c, x + 220, 770, 120, 90, 14, "#bcd4da"); [(circle(c, x + dx, 980, 84, INK), circle(c, x + dx, 980, 36, STEEL)) for dx in (-270, 220)]; [gem(c, x - 370 + 62 * k, 650 - 34 * ((k * 3) % 4), 46, k * 50) for k in range(9)] if v(0.1) > 0 else None
    T(c, "22 TONNES", x, 470, 180, YEL, v(0.34) * (1 - v(0.68, 0.2)), 980); tag(c, "ALL MINES, ONE YEAR", x, 590, v(0.4) * (1 - v(0.68, 0.2)), 50, "ink"); stamp(c, "GRAVEL", x, 470, v(0.86, 0.25), 1, "#b83a24", -6, 170)
    if f > 0: gems(c, t, 14, 300, 1900, 36, 60, 1400, 9); rg = random.Random(5); [gem(c, rg.random() * 1080, lerp(1960, 1000 + 130 * (k // 9) + rg.uniform(0, 60), f), 52, rg.random() * 90) for k in range(54)]
def g_end(c, t, v):
    bg(c, "storm"); street_s(c, t); rain(c, t, 1.8); rings(c, t, 0, 1080, 1130, 1880, 12, 1.3); you(c, 540, 1110, 520, "hold", t, umb=YEL); tag(c, "WHAT IF IT NEVER STOPPED?", 540, 430, v(0.2), 62, "yel", -1)
def street_s(c, t): ridge(c, 800, 60, "#8fa2a6", 3); thouse(c, 170, 1080, 330, "#d9cdb5", "#8a5048"); thouse(c, 920, 1080, 360, "#c9a58a", "#4f6572"); blk(c, 1080, "#56645f"); deck(c, t, 90, 190, n=4)

# ------------------------------------------------------------------ dispatcher
class Beat:
    """v(f, d): eased-in progress of a beat that starts at fraction f of the narration line; v.at(f): that time within the panel"""
    def __init__(self, t, a, b): self.t, self.a, self.L = t, a, b - a
    def at(self, f): return self.a + f * self.L
    def __call__(self, f, d=0.45): return prog(self.t, self.at(f), d)
def rn14_seq(c, W_, H_, t, S):
    o = S.opts; q = list(o["seq"]); G = globals()
    if "cta" in o and len(q) < S.n() and not S.P: q.append("y_cta")
    st = [0.0] + [S.ls(i) - 0.2 for i in range(1, len(q))]; i = max(k for k in range(len(q)) if t >= st[k] or k == 0)
    def draw(k): c.save(); G[q[k]](c, t - st[k], Beat(t - st[k], S.ls(k) - st[k], S.le(k) - st[k])); c.restore()
    e = (t - st[i]) / 0.3
    if i and e < 1:
        draw(i - 1); w, h = dims(c); p = skia.Path(); p.addCircle(w / 2, h / 2, ease(e) * 0.62 * math.hypot(w, h)); c.save(); c.clipPath(p, True); draw(i); c.restore()
    else: draw(i)
    if S.P and o.get("hook"): T(c, o["hook"], 540, 0.2 * H_, 130, PAPER, eout(prog(t, 0, 0.2)), 980)
SCENES = {"rn14_card": rn14_card, "rn14_title": rn14_title, "rn14_seq": rn14_seq}
