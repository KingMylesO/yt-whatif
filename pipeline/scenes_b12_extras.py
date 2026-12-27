"""Batch 12 extra standalone Shorts: ex12_titan, ex12_rocket, ex12_heart, ex12_ants, ex12_end.

Four separate looks:
  * titan  : burnt-orange haze over chocolate dunes and black methane lakes; a caped flyer with teal fabric wings.
  * rocket : "dawn coast": indigo-to-coral sky, sea, a steel two-stage rocket (generic, no logos) and a tower with catching arms.
  * heart  : deep wine and cream, a glossy stylised heart, a teal tank for the zebrafish.
  * ants   : picture-book meadow over a terracotta soil cross-section.
Shorts only: content in 0.215H..0.585H, captions 0.635H, badge 0.14H, hook 0.2H, CTA 0.75H. Pixel coordinates of 1080x1920.
"""
import math, random
import skia
from common2 import *
import geo
import scenes_b3_kit as kit
import scenes_b12_venus as V
import scenes_b12_frozen as F
from scenes_b10_extras import cached

INK = "#0b1030"
def TX(c, s, x, y, size, colr="#ffffff", a=1.0, maxw=1000, align="c", st="#1a0d08", w=900):
    if a <= 0.003: return
    if align == "c": maxw = min(maxw, 2 * min(x, 1080 - x) - 40)
    sz = fit(s, maxw, size, w)
    text(c, s, x, y, sz, colr, clamp(a), w=w, align=align, stroke=max(8, sz * 0.14), stroke_col=st); text(c, s, x, y, sz, colr, clamp(a), w=w, align=align)

def CH(c, s, x, y, p, size=38, bg=INK, **kw):
    def wd(z): f = z * 1.15; return tw(s, f, 700, "Inter") + 1.24 * f + (f * 0.9 if kw.get("dot") else 0)
    while wd(size) > 1010: size *= 0.96
    h = wd(size) / 2; x = min(max(x, 32 + h), 1048 - h); chip(c, s, x, y, p, size, bg=bg, **kw)

def ROUGH(c, x, y, p, bg=INK, dot="#5ce1c6"): CH(c, "OUR ROUGH MATH", x, y, p, 34, bg=bg, dot=dot)
def pop(t, t0, d=0.4): return prog(t, t0, d)
def LT(S): return lambda f, i=0: S.lt(i, f)
def grad(c, W, H, stops): c.drawPaint(paint(shader=lin(0, 0, 0, H, [(a, b, 1) for a, b in stops])))

# ================================================================= TITAN
def _tsky(c, W, H):
    grad(c, W, H, [(0, "#3a1a0c"), (0.25, "#8a4214"), (0.5, "#dc8a34"), (0.62, "#f3bd69"), (1, "#f3bd69")])
    rng = random.Random(12)
    for k in range(26):
        y = rng.uniform(0.02, 0.58) * H; oval(c, rng.random() * W, y, rng.uniform(200, 520), rng.uniform(14, 44), rng.choice(["#ffd79a", "#a8541c", "#f2a650"]), 0.13, blur=22)
def _dunes(k):
    def f(c, W, H):
        cols = [("#a35a26", "#7c3f18"), ("#7c4018", "#53270e"), ("#4b230d", "#241006")][k]; rng = random.Random(40 + k); W2 = W
        pts = [(x, 60 + 38 * math.sin(2 * math.pi * x / W2 + 2 * k) + 13 * math.sin(2 * math.pi * x / W2 * (2 + k) + k)) for x in range(0, W2 + 1, 12)]
        c.drawPath(poly(pts + [(W2, H), (0, H)]), paint(shader=lin(0, 0, 0, 600, [(0, cols[0], 1), (1, cols[1], 1)])))
        for j in range(5): c.drawPath(poly([(x, y + 34 + j * 40 + 10 * math.sin(x / W2 * 12.566 + j)) for x, y in pts], close=False), paint("#000000", 0.10, stroke=7))
    return f
def scroll(c, img, y, off, W):
    o = off % W
    for k in (-1, 0, 1): c.drawImage(img, k * W + o, y)
def bg_titan(c, W, H, t, sp=1.0, gy=0.62, lake=True, dy=0.0):
    c.drawImage(cached(W, H, "ex12ts", _tsky), 0, 0)
    for k in range(4):
        q = ((k * 0.31 + t * 0.03 * sp) % 1.4 - 0.2) * W; oval(c, q, (0.24 + 0.09 * k) * H, 330, 26, "#ffe0ac", 0.20, blur=24)
    for k in range(3):
        y = gy * H + k * 130 - 70 + dy * (k + 1); scroll(c, cached(W, H, f"ex12d{k}", _dunes(k)), y, -t * 40 * sp * (k + 1), W)
        if k == 0 and lake:
            for j in range(3):
                x = ((j * 0.55 - t * 0.055 * sp) % 1.6 - 0.3) * W; oval(c, x, y + 128, 230, 26, "#1c100c"); oval(c, x - 30, y + 122, 130, 7, "#ffcf8a", 0.5)

TEALW, TEALD = "#25b8ab", "#0e6d70"
def flyer(c, x, y, s, t, rate=5.0, tilt=0.0, amp=0.5, a=1.0):
    """suited person with strapped-on fabric wings, seen from the front; s ~ wing length."""
    fl = math.sin(t * rate); y = y - 0.10 * s * math.sin(t * rate - 0.9)
    with Layer(c, a):
        c.save(); c.translate(x, y); c.rotate(tilt)
        for sg in (-1, 1):
            c.save(); c.scale(sg, 1); c.translate(0.13 * s, -0.10 * s); c.rotate(-math.degrees(amp * fl) - 6)
            tip = 14 * math.sin(t * rate - 1.0)
            p = skia.Path(); p.moveTo(0, -0.05 * s); p.quadTo(0.5 * s, -0.36 * s, 1.12 * s, -0.16 * s + tip)
            p.quadTo(1.0 * s, 0.02 * s, 0.86 * s, 0.06 * s); p.quadTo(0.78 * s, 0.17 * s, 0.6 * s, 0.17 * s); p.quadTo(0.5 * s, 0.29 * s, 0.32 * s, 0.26 * s); p.quadTo(0.16 * s, 0.36 * s, 0, 0.3 * s); p.close()
            c.drawPath(p, paint(INK, 1, stroke=0.05 * s)); c.drawPath(p, paint(shader=lin(0, 0, 1.1 * s, 0, [(0, TEALD, 1), (0.6, TEALW, 1), (1, "#a8f0dd", 1)])))
            for ex, ey in ((0.86, 0.06), (0.6, 0.17), (0.32, 0.26)): line(c, 0.02 * s, -0.04 * s, ex * s, ey * s, INK, 0.014 * s, 0.6)
            line(c, 0, 0, 0.42 * s, -0.12 * s, "#f3efe6", 0.075 * s); line(c, 0.4 * s, -0.12 * s, 0.62 * s, -0.17 * s, "#f3efe6", 0.06 * s); circle(c, 0.64 * s, -0.175 * s, 0.04 * s, "#ff8a4c")
            c.restore()
        k = 0.05 * s * math.sin(t * rate + 0.6)
        for sg in (-1, 1): line(c, sg * 0.07 * s, 0.32 * s, sg * 0.09 * s + k, 0.72 * s, INK, 0.15 * s); line(c, sg * 0.07 * s, 0.32 * s, sg * 0.09 * s + k, 0.72 * s, "#e4ddd0", 0.115 * s); line(c, sg * 0.09 * s + k, 0.7 * s, sg * 0.10 * s + k, 0.76 * s, "#ff8a4c", 0.12 * s)
        rrect(c, -0.17 * s, -0.17 * s, 0.34 * s, 0.56 * s, 0.13 * s, INK); rrect(c, -0.15 * s, -0.15 * s, 0.30 * s, 0.52 * s, 0.11 * s, "#f3efe6"); rect(c, -0.15 * s, 0.16 * s, 0.30 * s, 0.05 * s, "#ff8a4c"); rrect(c, -0.07 * s, -0.04 * s, 0.14 * s, 0.10 * s, 0.02 * s, "#9fb0bd")
        circle(c, 0, -0.31 * s, 0.19 * s, INK); circle(c, 0, -0.31 * s, 0.172 * s, "#f3efe6"); oval(c, 0, -0.30 * s, 0.13 * s, 0.115 * s, "#2a1a2c"); oval(c, -0.045 * s, -0.34 * s, 0.045 * s, 0.028 * s, "#ffd79a", 0.9)
        c.restore()

def titan_ball(c, x, y, R):
    circle(c, x, y, R * 1.12, "#ffb45c", 0.35, blur=R * 0.12)
    c.drawCircle(x, y, R, paint(shader=rad(x - R * 0.45, y - R * 0.4, R * 1.7, [(0, "#ffd998", 1), (0.45, "#e2923a", 1), (0.8, "#8a4212", 1), (1, "#3a1806", 1)])))
    c.drawCircle(x, y, R * 1.045, paint("#a58cff", 0.4, stroke=R * 0.03))
def saturn(c, x, y, R, t):
    c.save(); c.translate(x, y); c.rotate(-18)
    def ring(half):
        c.save(); c.clipRect(skia.Rect.MakeLTRB(-3 * R, -2 * R if half else 0, 3 * R, 0 if half else 2 * R))
        for r, w_, cl, al in ((2.15, 0.16, "#c9a978", 0.9), (1.9, 0.26, "#ecd3a4", 0.95), (1.55, 0.22, "#a98c62", 0.8)): c.drawOval(skia.Rect.MakeLTRB(-r * R, -r * 0.3 * R, r * R, r * 0.3 * R), paint(cl, al, stroke=w_ * R * 0.7))
        c.restore()
    ring(True); P = skia.Path(); P.addCircle(0, 0, R); c.save(); c.clipPath(P, doAntiAlias=True)
    c.drawPaint(paint(shader=lin(0, -R, 0, R, [(0, "#d9b374", 1), (0.2, "#f2d9a4", 1), (0.35, "#cfa565", 1), (0.5, "#f4dfb2", 1), (0.7, "#c99a5c", 1), (1, "#8f6a3c", 1)]))); c.drawPaint(paint(shader=rad(-R * 0.5, -R * 0.5, R * 2, [(0, "#ffffff", 0.15), (0.5, "#000000", 0), (1, "#000000", 0.75)]))); c.restore(); ring(False); c.restore()
def jar(c, x, y, w, h, n, t, label, colr, p):
    if p <= 0: return
    with Layer(c, p):
        rrect(c, x - w / 2, y - h / 2, w, h, 30, "#1c0d08", 0.72); rrect(c, x - w / 2, y - h / 2, w, h, 30, "#ffe6bf", 0.9, stroke=6); rng = random.Random(n)
        for k in range(n):
            px, py, vx, vy = rng.random(), rng.random(), rng.uniform(-.25, .25), rng.uniform(-.25, .25); f = lambda q: 1 - abs(1 - (q % 2)); circle(c, x + (f(px + vx * t + 4) - 0.5) * (w - 50), y + (f(py + vy * t + 4) - 0.5) * (h - 50), 11, colr)
        TX(c, label, x, y + h / 2 + 46, 48, colr)

def methanimine(c, x, y, s, rot, a=1.0):
    C1, N1 = (-0.62, 0.08), (0.62, -0.08); hs = [(-1.35, -0.72), (-1.28, 0.95), (1.35, 0.72)]
    with Layer(c, a):
        c.save(); c.translate(x, y); c.rotate(rot); P = lambda q: (q[0] * s, q[1] * s)
        for o in (-0.15, 0.15): line(c, C1[0] * s, (C1[1] + o) * s, N1[0] * s, (N1[1] + o) * s, "#f7ead2", 0.12 * s)
        for h, b in ((hs[0], C1), (hs[1], C1), (hs[2], N1)): line(c, *P(h), *P(b), "#f7ead2", 0.12 * s)
        for q, r, cl, l, fc in ((hs[0], .30, "#ffffff", "H", INK), (hs[1], .30, "#ffffff", "H", INK), (hs[2], .30, "#ffffff", "H", INK), (C1, .47, "#4a4250", "C", "#ffffff"), (N1, .47, "#4f7dff", "N", "#ffffff")):
            px, py = P(q); circle(c, px, py, (r + 0.05) * s, INK); c.drawCircle(px, py, r * s, paint(shader=rad(px - r * s * .4, py - r * s * .4, r * s * 1.6, [(0, mix(cl, "#ffffff", .5), 1), (0.6, cl, 1), (1, mix(cl, "#000000", .4), 1)])))
            c.save(); c.translate(px, py); c.rotate(-rot); text(c, l, 0, 0, r * s * 1.1, fc, 1, w=900); c.restore()
        c.restore()
def dish(c, x, y, s, a=1.0):
    line(c, x, y, x - 0.3 * s, y + s, "#fff0d2", 0.12 * s, a); line(c, x, y, x + 0.3 * s, y + s, "#fff0d2", 0.12 * s, a); c.save(); c.translate(x, y); c.rotate(-35); p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(-0.7 * s, -0.55 * s, 0.7 * s, 0.55 * s), 0, 180); p.close(); c.drawPath(p, paint("#ffffff", a)); line(c, 0, 0, 0, -0.5 * s, "#fff0d2", 0.06 * s, a); circle(c, 0, -0.5 * s, 0.08 * s, "#ff8a4c", a); c.restore()
def drone(c, x, y, s, t, a=1.0):
    """generic eight-rotor lander (illustration)"""
    with Layer(c, a):
        c.save(); c.translate(x, y + 10 * math.sin(t * 1.7)); c.rotate(-4 + 2 * math.sin(t * 1.1))
        for sg in (-1, 1): line(c, sg * 0.35 * s, 0.2 * s, sg * 0.55 * s, 0.62 * s, "#d8cdbb", 0.05 * s); line(c, sg * 0.3 * s, 0.62 * s, sg * 0.85 * s, 0.62 * s, "#d8cdbb", 0.07 * s)
        for sg in (-1, 1):
            for k, (dx, dy) in enumerate(((0.75, -0.12), (1.18, -0.02))):
                X = sg * dx * s; line(c, sg * 0.4 * s, 0, X, dy * s, "#8f8579", 0.06 * s)
                for up in (-0.17, 0.17): line(c, X, dy * s, X, (dy + up) * s, "#e9dfcd", 0.045 * s); oval(c, X, (dy + up) * s, 0.27 * s * (0.55 + 0.45 * abs(math.sin(t * 23 + k + up * 9))), 0.02 * s, "#fff3da", 0.9); oval(c, X, (dy + up) * s, 0.28 * s, 0.035 * s, "#fff3da", 0.25)
        rrect(c, -0.52 * s, -0.24 * s, 1.04 * s, 0.48 * s, 0.14 * s, INK); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-0.49 * s, -0.21 * s, 0.98 * s, 0.42 * s), 0.12 * s, 0.12 * s), paint(shader=lin(0, -0.2 * s, 0, 0.2 * s, [(0, "#fff6e6", 1), (1, "#b9a88f", 1)])))
        rrect(c, 0.4 * s, -0.12 * s, 0.24 * s, 0.24 * s, 0.1 * s, "#7a6d60"); circle(c, -0.22 * s, 0, 0.08 * s, TEALD); circle(c, 0.04 * s, 0, 0.08 * s, TEALD); line(c, -0.35 * s, -0.22 * s, -0.4 * s, -0.5 * s, "#e9dfcd", 0.025 * s); oval(c, -0.4 * s, -0.52 * s, 0.14 * s, 0.05 * s, "#ffffff"); c.restore()

def ex12_titan(c, W, H, t, S):
    m = S.opts["mode"]; L = LT(S); BR = "#2a120a"
    if m == "hook":
        bg_titan(c, W, H, t, 1.6); q = eback(pop(t, 0.0, 0.6)); flyer(c, 540, lerp(1250, 800, q), 380, t, 5.4, tilt=5 * math.sin(t * 1.3))
        for k in range(3): bx = (0.2 + 0.3 * k + t * 0.07) % 1.2 - 0.1; oval(c, bx * W, 1010 + 40 * k, 160, 12, "#ffe0ac", 0.4, blur=10)
    elif m == "why":
        t2, t3 = L(0.26), L(0.64)
        if t < t2 + 0.5:
            space_bg(c, W, H, t, 1, seed=12, top="#07050f", bot="#1e1230"); saturn(c, 700, 640, 190, t); titan_ball(c, lerp(210, 350, ease(t / 2.6)), lerp(1010, 940, ease(t / 2.6)), 150); TX(c, "TITAN", lerp(210, 350, ease(t / 2.6)), 1130, 56, ACCENT, pop(t, 0.3))
        a2 = phase(t, t2, t3)
        with Layer(c, a2) as ok:
            if ok: bg_titan(c, W, H, t); jar(c, 290, 740, 400, 440, 9, t, "EARTH'S AIR", "#9fe3ff", 1); jar(c, 790, 740, 400, 440, 36, t, "TITAN'S AIR", ACCENT, 1); TX(c, "≈4× DENSER", 540, 470, 84, "#ffffff", pop(t, t2 + 0.7), st=BR)
        with Layer(c, phase(t, t3)) as ok:
            if ok:
                bg_titan(c, W, H, t); TX(c, "GRAVITY: ≈1/7", 540, 470, 84, "#ffffff", 1, st=BR)
                for k, (x, lab, hh, cl) in enumerate(((290, "EARTH", 39, "#9fe3ff"), (790, "TITAN", 270, ACCENT))):
                    per = 0.7 if k == 0 else 2.1; q = ((t - t3) % per) / per; y = 1010 - hh * 4 * q * (1 - q); oval(c, x, 1030, 120, 16, "#2a120a", 0.55); V.fig(c, x, y, 215, "up" if 0.1 < q < 0.9 else "stand", t); line(c, x - 140, 1030, x + 140, 1030, cl, 8); TX(c, lab, x, 1090, 50, cl)
    elif m == "fall":
        t2 = L(0.40)
        bg_titan(c, W, H, t, 1.3); flyer(c, 540 + 60 * math.sin(t), 790, 340, t, 6.2, 8 * math.sin(t * 1.4)); TX(c, "STRAP ON WINGS. FLAP.", 540, 470, 72, "#ffffff", pop(t, 0.2), st=BR)
        with Layer(c, phase(t, t2)) as ok:
            if ok:
                q = t - t2; bg_titan(c, W, H, t, 0.3); c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, 540, H)); grad(c, W, H, [(0, "#1c63b8"), (0.6, "#8fd0ff"), (1, "#e6f6ff")])
                for k in range(7): y = 1920 - ((k * 311 + q * 1500) % 2300); cloud(c, 60 + (k * 173) % 430, y, 70, "#ffffff", 0.75)
                c.restore(); line(c, 540, 0, 540, H, "#fff3da", 8); c.save(); c.clipRect(skia.Rect.MakeLTRB(544, 0, W, H))
                for k in range(5): y = 1920 - ((k * 400 + q * 265) % 2100); oval(c, 610 + (k * 197) % 430, y, 150, 14, "#ffe0ac", 0.45, blur=8)
                c.restore()
                for x, wob, cl in ((270, 9, "#ff6b4a"), (810, 1.6, TEALW)):
                    c.save(); c.translate(x, 770 + 12 * math.sin(q * wob)); c.rotate(5 * math.sin(q * wob))
                    for sg in (-1, 1): line(c, 0, -20, sg * 110, -75, cl, 34); line(c, 0, 50, sg * 80, 120, cl, 36); circle(c, sg * 116, -80, 19, "#f3efe6"); circle(c, sg * 84, 126, 21, INK)
                    rrect(c, -42, -50, 84, 120, 36, cl); circle(c, 0, -80, 46, "#f3efe6"); oval(c, 0, -78, 33, 26, INK); c.restore()
                for k in range(8): x = 90 + k * 52; line(c, x, 620 - (k * 97 % 160), x, 700 - (k * 97 % 160), "#ffffff", 6, 0.8)
                TX(c, "EARTH", 270, 470, 60, "#ffffff", 1, st="#0b2a52"); TX(c, "TITAN", 810, 470, 60, ACCENT, 1, st=BR)
                TX(c, f"≈{int(200 * ease(prog(t, L(0.72), 0.8)))}", 270, 1020, 116, "#ffffff", pop(t, L(0.72)), st="#0b2a52"); TX(c, "KM/H", 270, 1100, 48, "#ffffff", pop(t, L(0.72)), st="#0b2a52")
                TX(c, "≈35", 810, 1020, 116, ACCENT, pop(t, L(0.66)), st=BR); TX(c, "KM/H", 810, 1100, 48, ACCENT, pop(t, L(0.66)), st=BR); ROUGH(c, 540, 400, pop(t, t2 + 0.6), bg=BR)
    elif m == "lakes":
        grad(c, W, H, [(0, "#a8602a"), (0.5, "#c47a38"), (1, "#7c4018")]); dx = t * 26; rng = random.Random(8)
        for k in range(60): oval(c, (rng.random() * 1300 - dx * 0.8) % 1300 - 100, rng.random() * H, rng.uniform(40, 130), rng.uniform(8, 22), rng.choice(["#8a4a1c", "#dc9a52"]), 0.35)
        c.save(); c.translate(-dx, 0)
        lk = skia.Path(); lk.moveTo(330, 900); lk.cubicTo(230, 700, 520, 560, 700, 640); lk.cubicTo(900, 520, 1330, 600, 1310, 830); lk.cubicTo(1420, 1000, 1180, 1190, 960, 1120); lk.cubicTo(780, 1230, 420, 1130, 330, 900); lk.close()
        def river(pts, w):
            p = skia.Path(); p.moveTo(*pts[0])
            for i in range(1, len(pts) - 1): p.quadTo(*pts[i], (pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2)
            p.lineTo(*pts[-1]); c.drawPath(p, paint("#f0b468", 0.5, stroke=w + 14)); c.drawPath(p, paint("#1b0f10", 1, stroke=w))
        for pts, w in (([(60, 250), (200, 380), (160, 520), (360, 600), (440, 720)], 26), ([(420, 240), (350, 380), (420, 500), (400, 640)], 16), ([(1000, 220), (930, 380), (1010, 500), (960, 620)], 24), ([(1240, 300), (1130, 400), (1010, 470)], 14), ([(40, 1330), (190, 1200), (330, 1160), (460, 1000)], 22), ([(1330, 1400), (1190, 1290), (1160, 1160), (1080, 1080)], 22)): river(pts, w)
        c.drawPath(lk, paint("#f0b468", 0.55, stroke=20)); c.drawPath(lk, paint(shader=lin(300, 560, 1300, 1150, [(0, "#0f0a10", 1), (0.5, "#3a2320", 1), (1, "#120b10", 1)]))); c.save(); c.clipPath(lk, doAntiAlias=True)
        for k in range(16): y = 600 + k * 36; line(c, 330 + (k * 137) % 700 + 20 * math.sin(t * 2 + k), y, 420 + (k * 137) % 700 + 20 * math.sin(t * 2 + k), y, "#ffb86a", 5, 0.35 + 0.25 * math.sin(t * 3 + k))
        c.restore(); c.restore()
        c.save(); c.translate(26, 60); oval(c, 640, 1010, 170, 22, "#000000", 0.35, blur=12); c.restore(); flyer(c, 620 + 40 * math.sin(t * 0.8), 760, 170, t, 5, 10)
        TX(c, "LIQUID METHANE", 540, 470, 84, "#ffffff", pop(t, L(0.38)), st=BR); q = pop(t, L(0.66)); TX(c, "−179 °C", 540, 1060, 120, "#9fe3ff", q, st="#10131f")
    elif m == "molecule":
        bg_titan(c, W, H, t, 0.6); t2, t3 = L(0.20), L(0.88)
        for k in range(4): x = 150 + 260 * k; dish(c, x, 1530 + 30 * (k % 2), 110); q = (t * 0.8 + k * 0.2) % 1; circle(c, x - 40, 1450, 40 + 60 * q, "#fff0d2", 0.5 * (1 - q), stroke=5)
        a1 = 1 - xfade(t, L(0.60), 0.4); y = 720; methanimine(c, lerp(540, 300, ease(prog(t, L(0.56), 0.7))), y, lerp(200, 105, ease(prog(t, L(0.56), 0.7))) * (0.3 + 0.7 * eback(pop(t, t2, 0.6))), 8 * math.sin(t * 1.2), pop(t, t2, 0.2))
        TX(c, "METHANIMINE", 540, 1000, 96, ACCENT, pop(t, L(0.36)) * a1, st=BR); b = pop(t, L(0.62)); arrow(c, 470, 720, 610, 720, "#fff3da", 16, b); 
        if b > 0:
            for k in range(3): circle(c, 720 + k * 120, 690 + 30 * (k % 2), 62 * eback(b), INK); circle(c, 720 + k * 120, 690 + 30 * (k % 2), 54 * eback(b), ["#5ce1c6", "#ff8a4c", "#a58cff"][k])
            TX(c, "AMINO ACID?", 840, 840, 54, "#ffffff", b, st=BR)
        CH(c, "NOT LIFE ITSELF", 540, 1010, prog(t, t3, 0.35), 66, bg="#7a1420", dot="#ff8a6b")
    elif m == "drone":
        bg_titan(c, W, H, t, 2.2); x = lerp(-300, 540, eout(prog(t, 0.0, 1.6))); oval(c, x, 1240, 260, 24, "#1a0b05", 0.4, blur=14); drone(c, x, 740, 262, t); TX(c, "2028", 540, 1050, 150, ACCENT, pop(t, L(0.80)), st=BR); CH(c, "ILLUSTRATION", 540, 400, pop(t, 0.5), 32, bg=BR)

# ================================================================= ROCKET
def _dawn(c, W, H):
    grad(c, W, H, [(0, "#15183f"), (0.28, "#4a3a7e"), (0.46, "#d2677c"), (0.60, "#ffb37a"), (0.66, "#ffd9a0"), (1, "#ffd9a0")]); rng = random.Random(3)
    for _ in range(120): y = rng.random() * H * 0.33; circle(c, rng.random() * W, y, rng.uniform(1, 2.6), "#ffffff", 0.7 * (1 - y / (H * 0.36)))
    for k in range(9): oval(c, rng.random() * W, rng.uniform(0.34, 0.58) * H, rng.uniform(180, 420), rng.uniform(10, 26), "#ffd0b0", 0.35, blur=14)
def bg_dawn(c, W, H, t, ground=True, gy=0.66):
    c.drawImage(cached(W, H, "ex12dawn", _dawn), 0, 0); y = gy * H; c.drawRect(skia.Rect.MakeLTRB(0, y, W, H), paint(shader=lin(0, y, 0, H, [(0, "#c8637a", 1), (0.25, "#4c4a8c", 1), (1, "#141a3e", 1)])))
    for k in range(16): yy = y + 16 + k * k * 2.6; x = (k * 263 + t * 30) % 1300 - 100; line(c, x, yy, x + 90 + k * 10, yy, "#ffd9a0", 5, 0.45)
    if ground: c.drawRect(skia.Rect.MakeLTRB(0, 0.80 * H, W, H), paint(shader=lin(0, 0.8 * H, 0, H, [(0, "#2a2550", 1), (1, "#0f1030", 1)]))); line(c, 0, 0.80 * H, W, 0.80 * H, "#ffb37a", 5, 0.7)
def steel(x, w): return lin(x - w / 2, 0, x + w / 2, 0, [(0, "#6b7488", 1), (0.25, "#f2f5fa", 1), (0.45, "#c3cbd8", 1), (0.8, "#7d8699", 1), (1, "#454d60", 1)])
def fire(c, x, y, w, h, t, a=1.0):
    if a <= 0: return
    for cl, s in (("#ff6a2b", 1.0), ("#ffb547", 0.72), ("#fff3c4", 0.42)):
        f = 1 + 0.10 * math.sin(t * 37 + s * 9); p = skia.Path(); p.moveTo(x - w / 2 * s, y); p.quadTo(x - w * 0.62 * s, y + h * 0.4 * s, x, y + h * s * f); p.quadTo(x + w * 0.62 * s, y + h * 0.4 * s, x + w / 2 * s, y); p.close(); c.drawPath(p, paint(cl, a, blur=4))
def booster(c, x, y, h, t, burn=0.0, a=1.0, rot=0.0):
    """y = bottom. generic steel first stage with grid fins."""
    w = h * 0.135
    with Layer(c, a):
        c.save(); c.translate(x, y); c.rotate(rot); fire(c, 0, -2, w * 0.8, h * 0.45 * burn, t, clamp(burn * 3)); rect(c, -w / 2 - 4, -h - 4, w + 8, h + 8, INK); c.drawRect(skia.Rect.MakeLTRB(-w / 2, -h, w / 2, 0), paint(shader=steel(0, w)))
        for k in range(1, 8): line(c, -w / 2, -h * k / 8, w / 2, -h * k / 8, "#4a5266", 2, 0.5)
        rect(c, -w / 2, -h, w, h * 0.05, "#2a3044"); rect(c, -w / 2, -h * 0.05, w, h * 0.05, "#2a3044")
        for sg in (-1, 1): rrect(c, sg * w * 0.78 - w * 0.26, -h * 0.90, w * 0.52, h * 0.045, 4, "#2a3044"); rrect(c, sg * w * 0.78 - w * 0.26, -h * 0.90, w * 0.52, h * 0.045, 4, "#aab4c6", stroke=3)
        c.restore()
def upper(c, x, y, h, t, burn=0.0, a=1.0, rot=0.0, hot=0.0):
    """y = bottom. generic steel upper stage with nose cone, dark heat-shield side and four flaps."""
    w = h * 0.26
    with Layer(c, a):
        c.save(); c.translate(x, y); c.rotate(rot); fire(c, 0, -2, w * 0.6, h * 0.5 * burn, t, clamp(burn * 3))
        if hot > 0: oval(c, w * 0.5, -h * 0.5, w * 0.9, h * 0.62, "#ff6a2b", 0.6 * hot, blur=26); oval(c, w * 0.45, -h * 0.5, w * 0.6, h * 0.55, "#ffd98a", 0.6 * hot, blur=14)
        for sg in (-1, 1): c.drawPath(poly([(sg * w * 0.45, -h * 0.30), (sg * w * 0.98, -h * 0.13), (sg * w * 0.98, 0), (sg * w * 0.45, 0)]), paint("#39415a")); c.drawPath(poly([(sg * w * 0.36, -h * 0.86), (sg * w * 0.74, -h * 0.76), (sg * w * 0.74, -h * 0.67), (sg * w * 0.45, -h * 0.67)]), paint("#39415a"))
        p = skia.Path(); p.moveTo(-w / 2, 0); p.lineTo(-w / 2, -h * 0.68); p.cubicTo(-w / 2, -h * 0.86, -w * 0.2, -h * 0.97, 0, -h); p.cubicTo(w * 0.2, -h * 0.97, w / 2, -h * 0.86, w / 2, -h * 0.68); p.lineTo(w / 2, 0); p.close()
        c.drawPath(p, paint(INK, stroke=8)); c.drawPath(p, paint(shader=steel(0, w))); c.save(); c.clipPath(p, doAntiAlias=True); rect(c, w * 0.12, -h, w, h, "#1d2236", 0.92)
        for k in range(16):
            for j in range(3): circle(c, w * (0.18 + 0.12 * j + 0.06 * (k % 2)), -h * k / 16 - 8, w * 0.045, "#394060")
        for k in range(1, 6): line(c, -w / 2, -h * k / 8, w * 0.12, -h * k / 8, "#4a5266", 2, 0.5)
        c.restore(); c.restore()
def tower(c, x, gy, h, arm_y, grip, front=False):
    """launch tower at the right of x; arms reach left to x. grip 0 open .. 1 closed."""
    bx = x + 190; w = 110
    if not front:
        rect(c, bx - 6, gy - h - 6, w + 12, h + 6, INK); rect(c, bx, gy - h, w, h, "#5a5f86")
        for k in range(int(h / 90)): yy = gy - k * 90; line(c, bx, yy, bx + w, yy - 90, "#262a4c", 9); line(c, bx + w, yy, bx, yy - 90, "#262a4c", 9); line(c, bx, yy, bx + w, yy, "#262a4c", 9)
        rect(c, bx + 40, gy - h - 60, 14, 60, "#262a4c"); circle(c, bx + 47, gy - h - 64, 9, "#ff5a5a")
    reach = lerp(0.42, 1.0, ease(grip)); L0 = 330 * reach + 40; yy = arm_y + (0 if front else -26); rrect(c, bx - L0, yy, L0 + 30, 30, 8, INK); rrect(c, bx - L0 + 5, yy + 5, L0 + 20, 20, 6, ACCENT if front else "#c99a20")
def splash(c, x, y, q):
    if 0 < q < 1:
        for k in range(9): an = math.radians(-160 + 17.5 * k); r = 160 * q; circle(c, x + math.cos(an) * r, y + math.sin(an) * r * 1.2 + 190 * q * q, 13 * (1 - q) + 3, "#ffffff", 1 - q)
        oval(c, x, y, 170 * q, 26 * q, "#ffffff", 1 - q, stroke=7)
def plane(c, x, y, s, a=1.0):
    p = skia.Path(); p.moveTo(-s, 0); p.quadTo(-0.95 * s, -0.15 * s, -0.6 * s, -0.16 * s); p.lineTo(0.7 * s, -0.16 * s); p.quadTo(0.98 * s, -0.12 * s, 1.0 * s, 0.02 * s); p.quadTo(0.9 * s, 0.12 * s, 0.6 * s, 0.12 * s); p.lineTo(-0.7 * s, 0.12 * s); p.close()
    c.save(); c.translate(x, y); c.drawPath(poly([(-0.95 * s, -0.08 * s), (-1.05 * s, -0.5 * s), (-0.82 * s, -0.5 * s), (-0.55 * s, -0.12 * s)]), paint("#ff8a6b", a)); c.drawPath(p, paint(INK, a, stroke=8)); c.drawPath(p, paint("#fdf6ee", a))
    for k in range(10): rrect(c, (-0.55 + 0.115 * k) * s, -0.07 * s, 0.055 * s, 0.07 * s, 4, "#4a6fb5", a)
    c.drawPath(poly([(0.1 * s, 0.03 * s), (-0.35 * s, 0.34 * s), (-0.12 * s, 0.34 * s), (0.4 * s, 0.03 * s)]), paint("#c9d2e2", a)); circle(c, 0.86 * s, -0.04 * s, 0.05 * s, "#4a6fb5", a)
    for gx in (-0.2, 0.72): circle(c, gx * s, 0.26 * s, 0.06 * s, INK, a); line(c, gx * s, 0.1 * s, gx * s, 0.24 * s, INK, 0.03 * s, a)
    c.restore()

def ex12_rocket(c, W, H, t, S):
    m = S.opts["mode"]; L = LT(S); gy = 0.80 * H; BR = "#1a1a44"
    if m == "hook":
        bg_dawn(c, W, H, t); q = eout(prog(t, 0.0, 1.9)); y = lerp(500, 1130, q); upper(c, 760, y, 470, t, burn=1 - prog(t, 1.9, 0.3)); rrect(c, 620, 1138, 280, 40, 8, "#39415a"); rect(c, 740, 1170, 40, gy - 1170, "#39415a"); plane(c, lerp(-300, 300, eout(prog(t, 0.1, 2.0))), gy - 60, 230)
        for k, (s, f) in enumerate((("LAND", 0.55), ("REFUEL", 0.70), ("GO AGAIN", 0.85))): CH(c, s, 270, 560 + k * 130, pop(t, L(f)), 54, bg=BR, dot=ACCENT)
    elif m == "waste":
        bg_dawn(c, W, H, t, ground=False, gy=0.52); 
        for k in range(4):
            t0 = 0.15 + k * 1.0; q = (t - t0) / 1.5; x = 190 + k * 235; sy = 1050 + 20 * (k % 2)
            if 0 < q < 1: booster(c, x, lerp(200, sy + 210, ein(q) * 0.5 + q * 0.5), 300, t, rot=lerp(-40, 65 + 20 * k, q))
            splash(c, x, sy, (q - 0.86) / 0.7)
            if q > 1:
                with Layer(c, 1): c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, W, sy + 4)); booster(c, x, sy + 250 - 60 * math.exp(-q) + 6 * math.sin(t * 2 + k), 300, t, rot=18 - 12 * k); c.restore(); oval(c, x, sy + 6, 80, 9, "#ffffff", 0.5)
        x = lerp(1150, 200, prog(t, L(0.72), 1.7)); 
        if t > L(0.72):
            for k in range(14): circle(c, x + k * 30, 470 - k * 9, 34 - k * 2, "#ffb547", 0.8 - 0.05 * k, blur=9)
            circle(c, x, 470, 26, "#fff3c4")
        TX(c, "ONE TRIP. GONE.", 540, 640, 96, "#ffffff", pop(t, L(0.30)), st=BR)
    elif m == "booster":
        t2, t3 = L(0.40), L(0.86); cx = 430; bg_dawn(c, W, H, t); tower(c, cx, gy, 1080, 800, prog(t, t3 - 0.4, 0.5))
        if t < t2:
            q = ein(prog(t, 0.5, t2 - 0.4)); y = gy - 40 - 1500 * q; booster(c, cx, y, 480, t, burn=min(1, t * 2)); upper(c, cx, y - 480, 235, t)
            for k in range(14): r = 60 + 90 * ((t * 0.7 + k * 0.17) % 1); circle(c, cx + (k - 7) * 60 * min(1, t), gy - 10, r, "#ffe3c8", 0.55 * clamp(t * 2), blur=20)
        else:
            q = eout(prog(t, t2, t3 - t2)); y = lerp(300, 1290, q); booster(c, cx, y, 520, t, burn=0.8 * (1 - prog(t, t3, 0.25)), rot=8 * (1 - q)); tower(c, cx, gy, 1080, 826, prog(t, t3 - 0.4, 0.5), front=True)
            TX(c, "CAUGHT!", 290, 520, 100, ACCENT, pop(t, t3 + 0.1), st=BR, maxw=520)
        s_ = int(389 * prog(t, 0.5, t3 - 0.5)); CH(c, f"T+ {s_ // 60}:{s_ % 60:02d}", 250, 400, 1, 50, bg=BR, dot="#ff5a5a")
    elif m == "ship":
        t2, t3 = L(0.50), L(0.90)
        if t < t2 + 0.6:
            space_bg(c, W, H, t, 1, seed=5, top="#0a0a26", bot="#2a1f55"); geo.globe(c, 540, 800, 260, t * 30, tilt=20); an = 2 * math.pi * 15 * ease(prog(t, 0.1, t2)) * 0.34; lap = max(1, int(round(15 * ease(prog(t, 0.1, t2 - 0.3)))))
            c.drawOval(skia.Rect.MakeLTRB(180, 700, 900, 900), paint(ACCENT, 0.6, stroke=5, dash=([20, 16], 0))); x, y = 540 + 360 * math.cos(an), 800 + 100 * math.sin(an)
            if math.sin(an) > 0 or abs(math.cos(an)) > 0.72: upper(c, x, y + 45, 110, t, rot=90)
            TX(c, f"LAP {lap}", 540, 480, 110, ACCENT, 1, st=BR); CH(c, "ABOUT 22 HOURS IN ORBIT", 540, 1110, pop(t, 0.6), 42, bg=BR)
        with Layer(c, phase(t, t2, None, 0.3)) as ok:
            if ok:
                cx = 430; bg_dawn(c, W, H, t); g = prog(t, t3 - 0.35, 0.45); tower(c, cx, gy, 1080, 860, g); q = prog(t, t2, t3 - t2); fp = ease(prog(q, 0.45, 0.25)); y = lerp(420, 1160, ease(q)); c.save(); c.translate(cx, y - 200); upper(c, 0, 200, 400, t, burn=clamp((q - 0.55) * 4) * (1 - prog(t, t3, 0.25)), rot=0, hot=0) if fp > 0.98 else (c.rotate(78 * (1 - fp)), upper(c, 0, 200, 400, t, burn=clamp((q - 0.55) * 4), hot=clamp(1 - q * 3))); c.restore(); tower(c, cx, gy, 1080, 886, g, front=True); TX(c, "CAUGHT, TOO!", 330, 500, 92, ACCENT, pop(t, t3 + 0.1), st=BR, maxw=600)
    elif m == "check":
        bg_dawn(c, W, H, t); t2 = L(0.52); booster(c, 330, gy - 60, 640, t); upper(c, 640, gy - 60, 360, t)
        for x in (330, 640): rrect(c, x - 110, gy - 62, 220, 62, 10, "#39415a")
        a1 = 1 - xfade(t, t2, 0.35); TX(c, "BOTH HALVES BACK", 540, 480, 84, "#ffffff", pop(t, 0.3) * a1, st=BR); check(c, 330, 640, 50, pop(t, 0.7) * a1); check(c, 640, 960, 50, pop(t, 1.0) * a1)
        q = t - t2
        if q > 0:
            mx, my = 640 + 70 * math.sin(q * 1.6), 1130 + 170 * math.cos(q * 1.2); line(c, mx + 70, my + 70, mx + 150, my + 150, INK, 30); circle(c, mx, my, 100, "#d9f0ff", 0.28); circle(c, mx, my, 100, INK, stroke=18); circle(c, mx, my, 100, "#ffffff", stroke=8)
            TX(c, "FLOWN AGAIN?", 540, 460, 84, "#ffffff", pop(t, t2 + 0.1), st=BR); 
            if t > L(0.80): stamp(c, "NOT YET", 540, 610, prog(t, L(0.80), 0.3), 1.05, color="#ff5a5a", rot=-6, size=110)
    elif m == "half":
        t2 = L(0.38)
        bg_dawn(c, W, H, t); TX(c, "COST TO SPACE", 540, 505, 80, "#ffffff", pop(t, 0.1), st=BR); n = int(round(lerp(11, 2, ease(prog(t, 0.6, 1.8)))))
        for k in range(n):
            y = 1090 - k * 44; oval(c, 540, y + 16, 170, 44, "#9c6a1c"); oval(c, 540, y, 170, 44, ACCENT); oval(c, 540, y, 120, 28, "#e0a820", stroke=6)
        CH(c, "IF IT WORKS", 540, 400, pop(t, 0.4), 40, bg=BR, dot=ACCENT); arrow(c, 850, 640, 850, 1060, "#5ce1c6", 26, pop(t, 0.8))
        with Layer(c, phase(t, t2)) as ok:
            if ok:
                space_bg(c, W, H, t, 1, seed=6, top="#0a0a26", bot="#2a1f55"); R = 280; geo.globe(c, 540, 780, R, -10, tilt=15); q = ease(prog(t, L(0.55), S.dur - L(0.55) - 0.7)); r = R + 46
                p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(540 - r, 780 - r, 540 + r, 780 + r), 180, 180); c.drawPath(p, paint("#ffffff", 0.35, stroke=6, dash=([18, 14], 0))); p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(540 - r, 780 - r, 540 + r, 780 + r), 180, 180 * q); c.drawPath(p, paint(ACCENT, 1, stroke=12))
                for x in (540 - r, 540 + r): circle(c, x, 780, 20, "#ff8a6b"); circle(c, x, 780, 20, "#ffffff", stroke=5)
                an = math.pi * (1 + q); c.save(); c.translate(540 + r * math.cos(an), 780 + r * math.sin(an)); c.rotate(math.degrees(an) + 180); upper(c, 0, 60, 120, t, burn=0.4); c.restore(); TX(c, f"{int(45 * q)} MIN", 540, 790, 130, "#ffffff", 1, st=BR); ROUGH(c, 540, 1130, pop(t, t2 + 0.6), bg=BR)

# ================================================================= HEART
CREAM, WINE, WINE_D, RED = "#fff1df", "#5a1230", "#2a0718", "#f0384f"
def _wine(c, W, H):
    grad(c, W, H, [(0, WINE_D), (0.45, WINE), (1, "#1c0512")]); c.drawPaint(paint(shader=rad(540, 780, 760, [(0, "#d8375a", 0.42), (1, "#000000", 0)])))
    rng = random.Random(5)
    for k in range(16):
        x, y = rng.random() * W, rng.random() * H; p = skia.Path(); p.moveTo(x, y)
        for j in range(4): p.rQuadTo(rng.uniform(-90, 90), rng.uniform(20, 90), rng.uniform(-120, 120), rng.uniform(80, 180))
        c.drawPath(p, paint("#ff6b86", 0.10, stroke=rng.uniform(4, 12)))
def bg_wine(c, W, H, t, ecg=True, stop=None):
    c.drawImage(cached(W, H, "ex12wine", _wine), 0, 0)
    if ecg:
        pts = []; ph = min(t, stop) if stop is not None else t
        for x in range(0, W + 1, 8):
            q = ((x / 400 + ph * 0.9) % 1); v = 0
            if stop is None or t < stop: v = 24 * math.exp(-((q - .3) / .04) ** 2) - 150 * math.exp(-((q - .45) / .018) ** 2) + 60 * math.exp(-((q - .5) / .02) ** 2) - 30 * math.exp(-((q - .72) / .05) ** 2)
            pts.append((x, 1620 + v))
        c.drawPath(poly(pts, close=False), paint("#ff8aa0", 0.75, stroke=7))
def beat(t, rate=1.15): q = (t * rate) % 1; return math.exp(-((q - .12) / .06) ** 2) + 0.6 * math.exp(-((q - .34) / .06) ** 2)
def heart_path(s):
    p = skia.Path(); p.moveTo(0, 0.95 * s); p.cubicTo(-1.35 * s, 0.1 * s, -1.0 * s, -0.95 * s, -0.42 * s, -0.78 * s); p.cubicTo(-0.18 * s, -0.72 * s, -0.04 * s, -0.55 * s, 0, -0.42 * s); p.cubicTo(0.04 * s, -0.55 * s, 0.18 * s, -0.72 * s, 0.42 * s, -0.78 * s); p.cubicTo(1.0 * s, -0.95 * s, 1.35 * s, 0.1 * s, 0, 0.95 * s); p.close(); return p
def bigheart(c, x, y, s, k=0.0, a=1.0, missing=0.0, col_=RED, vessels=True, face=False):
    """stylised heart with vessels; missing 0..1 = size of the unfilled notch at the lower right."""
    with Layer(c, a):
        c.save(); c.translate(x, y); z = 1 + 0.06 * k; c.scale(z, z)
        if vessels:
            for x0, x1, y1, w, cl in ((-0.30, -0.42, -1.25, 0.24, "#4f7dff"), (0.05, 0.16, -1.32, 0.28, "#ff6b7c"), (0.42, 0.66, -1.12, 0.17, "#4f7dff")): p = skia.Path(); p.moveTo(x0 * s, -0.5 * s); p.quadTo(x0 * s, -0.95 * s, x1 * s, y1 * s); c.drawPath(p, paint(INK, 1, stroke=(w + .07) * s, cap="butt")); c.drawPath(p, paint(cl, 1, stroke=w * s, cap="butt"))
        P = heart_path(s)
        if missing > 0: n = skia.Path(); n.addCircle(0.62 * s, 0.36 * s, 0.46 * s * missing); Q = skia.Op(P, n, skia.PathOp.kDifference_PathOp); c.drawPath(P, paint(CREAM, 0.7, stroke=0.03 * s, dash=([0.08 * s, 0.07 * s], 0)))
        else: Q = P
        c.drawPath(Q, paint(INK, 1, stroke=0.09 * s)); c.drawPath(Q, paint(shader=rad(-0.4 * s, -0.4 * s, 1.9 * s, [(0, mix(col_, "#ffffff", .45), 1), (0.35, col_, 1), (1, mix(col_, "#2a0010", .65), 1)]))); c.save(); c.clipPath(Q, doAntiAlias=True)
        for pts in (((0.05, -0.4), (0.0, 0.1), (0.2, 0.6)), ((0.02, -0.1), (-0.35, 0.15), (-0.45, 0.45)), ((0.03, 0.1), (0.4, 0.1), (0.6, -0.1))): p = skia.Path(); p.moveTo(pts[0][0] * s, pts[0][1] * s); p.quadTo(pts[1][0] * s, pts[1][1] * s, pts[2][0] * s, pts[2][1] * s); c.drawPath(p, paint("#8a1030", 0.55, stroke=0.045 * s))
        oval(c, -0.52 * s, -0.42 * s, 0.2 * s, 0.12 * s, "#ffffff", 0.55); c.restore(); c.restore()
def zebrafish(c, x, y, s, t, a=1.0):
    w = math.sin(t * 9)
    with Layer(c, a):
        c.save(); c.translate(x, y); body = skia.Path(); body.moveTo(1.0 * s, 0.02 * s); body.cubicTo(0.75 * s, -0.30 * s, 0.1 * s, -0.36 * s, -0.75 * s, -0.09 * s); body.lineTo(-0.75 * s, 0.09 * s); body.cubicTo(0.0, 0.36 * s, 0.7 * s, 0.30 * s, 1.0 * s, 0.02 * s); body.close()
        tail = skia.Path(); tail.moveTo(-0.7 * s, 0); tail.quadTo(-0.95 * s, -0.12 * s, -1.25 * s, (-0.32 + 0.08 * w) * s); tail.quadTo(-1.08 * s, 0.03 * w * s, -1.25 * s, (0.32 + 0.08 * w) * s); tail.quadTo(-0.95 * s, 0.12 * s, -0.7 * s, 0); tail.close()
        c.drawPath(tail, paint(INK, stroke=10)); c.drawPath(tail, paint("#ffd98a")); fin = poly([(-0.1 * s, -0.28 * s), (-0.45 * s, -0.52 * s), (-0.45 * s, -0.2 * s)]); c.drawPath(fin, paint(INK, stroke=10)); c.drawPath(fin, paint("#ffd98a")); fin = poly([(-0.15 * s, 0.24 * s), (-0.5 * s, 0.46 * s), (-0.48 * s, 0.16 * s)]); c.drawPath(fin, paint(INK, stroke=10)); c.drawPath(fin, paint("#ffd98a"))
        c.drawPath(body, paint(INK, stroke=12)); c.drawPath(body, paint(shader=lin(0, -0.3 * s, 0, 0.3 * s, [(0, "#e8c66a", 1), (0.5, "#fff4cf", 1), (1, "#dfe9f2", 1)]))); c.save(); c.clipPath(body, doAntiAlias=True)
        for k, yy in enumerate((-0.2, -0.09, 0.02, 0.13)): p = skia.Path(); p.moveTo(-0.9 * s, yy * 0.45 * s); p.quadTo(0, yy * 1.15 * s, 0.62 * s, yy * 0.95 * s); c.drawPath(p, paint("#2d4aa8", 1, stroke=0.05 * s))
        c.restore(); circle(c, 0.76 * s, -0.05 * s, 0.085 * s, "#ffffff"); circle(c, 0.78 * s, -0.05 * s, 0.055 * s, INK); circle(c, 0.80 * s, -0.07 * s, 0.018 * s, "#ffffff"); c.restore()
def hcell(c, x, y, w, h, t, stripes=1.0, squeeze=0.0, split=0.0, seed=1):
    """rod-shaped heart cell; stripes 1 = ordered sarcomeres, 0 = fallen apart; split 0..1 = pinching nucleus."""
    c.save(); c.translate(x, y); c.scale(1 - 0.13 * squeeze, 1 + 0.10 * squeeze); R = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h), h * .36, h * .36); c.drawRRect(R, paint(INK, stroke=16)); c.drawRRect(R, paint(shader=lin(0, -h / 2, 0, h / 2, [(0, "#ff9aa6", 1), (1, "#d23a58", 1)]))); c.save(); c.clipRRect(R, doAntiAlias=True); rng = random.Random(seed); n = 17
    for row in range(5):
        for k in range(n):
            bx = -w / 2 + (k + .5) * w / n; by = (row - 2) * h / 5; q = 1 - stripes; dx, dy, r = rng.uniform(-60, 60) * q, rng.uniform(-50, 50) * q, rng.uniform(-140, 140) * q; c.save(); c.translate(bx + dx + 6 * q * math.sin(t * 2 + k), by + dy); c.rotate(r); line(c, 0, -h * .085, 0, h * .085, "#7a1030", 13, lerp(0.35, 1, stripes)); c.restore()
    g = split * 0.17 * w
    for sg in (-1, 1): circle(c, sg * g, 0, h * .20, INK); circle(c, sg * g, 0, h * .175, "#7a4dff")
    if split < 0.05: circle(c, 0, 0, h * .175, "#7a4dff")
    c.restore(); c.restore()

def ex12_heart(c, W, H, t, S):
    m = S.opts["mode"]; L = LT(S); BR = "#2a0718"
    if m == "hook":
        bg_wine(c, W, H, t); q = 1 - ease(prog(t, 0.9, 1.5)); bigheart(c, 540, 860, 260, beat(t), missing=q if q > 0.02 else 0)
        for k in range(12): an = k * 2 * math.pi / 12; r = 330 + 90 * prog(t, 2.2, 0.6); a = prog(t, 2.2, 0.2) * (1 - prog(t, 2.5, 0.5)); circle(c, 540 + r * math.cos(an), 840 + r * math.sin(an), 11, ACCENT, a)
    elif m == "fish":
        grad(c, W, H, [(0, "#063a4c"), (0.5, "#0f8a94"), (1, "#052430")]); rng = random.Random(9)
        for k in range(26): q = (rng.random() + t * rng.uniform(.05, .12)) % 1; circle(c, rng.random() * W + 10 * math.sin(t * 2 + k), (1 - q) * H, rng.uniform(6, 18), "#dffcff", 0.45, stroke=4)
        for k in range(9): x = 40 + k * 125; p = skia.Path(); p.moveTo(x, H); p.cubicTo(x + 50 * math.sin(t + k), H - 200, x - 60 * math.sin(t * 1.2 + k), H - 330, x + 40 * math.sin(t + k * 2), H - 430 - 60 * (k % 3)); c.drawPath(p, paint("#0b5a4a", 0.9, stroke=30))
        t2 = L(0.20); k = ease(prog(t, t2, 0.6)); zebrafish(c, lerp(lerp(-300, 540, eout(prog(t, 0, 0.9))), 300, k), lerp(800, 560, k), lerp(330, 210, k), t)
        if k > 0.02:
            x, y = 660, 795; line(c, 400, 600, x - 170, y - 150, CREAM, 6, k); circle(c, x, y, 262 * k, INK); c.drawCircle(x, y, 246 * k, paint(shader=rad(x, y, 250, [(0, "#7a1838", 1), (1, "#3a0a20", 1)]))); circle(c, x, y, 250 * k, CREAM, stroke=10); ms = ease(prog(t, L(0.36), 0.4)) * (1 - ease(prog(t, L(0.72), 1.0))); bigheart(c, x, y + 20, 165 * k, beat(t, 2.0), missing=ms if ms > 0.02 else 0, vessels=False)
            TX(c, "≈20% GONE", 245, 790, 60, "#ffffff", pop(t, L(0.40)) * (1 - prog(t, L(0.72), 0.3)), st="#052430"); TX(c, "GROWN BACK", 235, 790, 58, ACCENT, pop(t, L(0.80)), st="#052430"); CH(c, "SIMPLIFIED HEART", 660, 1106, pop(t, 1.6), 32)
    elif m == "onepct":
        bg_wine(c, W, H, t); t2 = L(0.55); bigheart(c, 540, 850, 240, beat(t)); TX(c, "YOURS?", 540, 480, 96, CREAM, pop(t, 0.1), st=BR)
        with Layer(c, phase(t, L(0.24))) as ok:
            if ok:
                bg_wine(c, W, H, t); b = beat(t); TX(c, "100 HEART MUSCLE CELLS", 540, 450, 68, CREAM, 1, st=BR)
                for i in range(100):
                    r, k = divmod(i, 10); x, y = 174 + k * 81, 530 + r * 54; on = i == 46 and t > t2; w_ = 68; rrect(c, x - w_ / 2, y - 20, w_, 40, 16, "#5ce1c6" if on else mix("#d23a58", "#ff7a8e", (k + r) % 3 / 3 + 0.2 * b)); circle(c, x, y, 9, "#3a0a20")
                if t > t2: q = (t * 1.2) % 1; x, y = 174 + 6 * 81, 530 + 4 * 54; rrect(c, x - 46 - 20 * q, y - 34 - 20 * q, 92 + 40 * q, 68 + 40 * q, 26, "#5ce1c6", 1 - q, stroke=7)
                TX(c, "≈1 NEW ONE A YEAR", 540, 1120 + 0, 1, CREAM, 0); CH(c, "≈1 RENEWED A YEAR", 540, 1105, pop(t, t2 + 0.1), 48, bg="#0e6d70", dot="#5ce1c6")
    elif m == "clue":
        t2 = L(0.52); bg_wine(c, W, H, t); bb = (-11.5, 34.5, 5.5, 45.0); r = geo.map_rect(bb, 540, 770, width=900); P = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(*r), 36, 36); c.save(); c.clipRRect(P, doAntiAlias=True); geo.draw_map(c, bb, r, land="#ffcfae", sea="#7a1f42", outline="#ffffff", outline_w=3); c.restore(); c.drawRRect(P, paint(CREAM, stroke=8)); mx, my = geo.lonlat_xy(-3.7, 40.42, bb, r)
        q = (t * .9) % 1; circle(c, mx, my, 20 + 80 * q, RED, 1 - q, stroke=8); circle(c, mx, my, 20, RED); circle(c, mx, my, 20, "#ffffff", stroke=5); TX(c, "CNIC, MADRID", mx + 20, my - 70, 52, "#ffffff", pop(t, 0.4), st=BR)
        with Layer(c, phase(t, t2)) as ok:
            if ok:
                bg_wine(c, W, H, t)
                for k in range(3): q = (t * 1.15 + k / 3) % 1; c.save(); c.translate(540, 860); z = 1 + 0.75 * q; c.scale(z, z); c.drawPath(heart_path(230), paint("#ff8aa0", 0.7 * (1 - q), stroke=9)); c.restore()
                bigheart(c, 540, 860, 230, beat(t) * 1.6); TX(c, "THE BEAT ITSELF?", 540, 470, 92, ACCENT, pop(t, t2 + 0.2), st=BR)
    elif m == "pause":
        t1, t2, t3, t4 = L(0.10), L(0.36), L(0.62), L(0.86); on = t < t1 or t > t4; bg_wine(c, W, H, t, stop=None if on else t1); st = 1 - ease(prog(t, t2, 0.8)) if t < t4 else ease(prog(t, t4, 0.5)); sp = ease(prog(t, t3, 1.0)) * (1 - ease(prog(t, t4, 0.5))); hcell(c, 540, 830, 900, 330, t, st, beat(t, 1.6) if on else 0, sp)
        TX(c, "STRIPES = TINY MOTORS", 540, 590, 58, CREAM, pop(t, 0.1) * (1 - prog(t, t2, 0.2)), st=BR); TX(c, "MOTORS COME APART", 540, 590, 68, ACCENT, vis(t, t2, t3), st=BR); TX(c, "GETTING READY TO DIVIDE", 540, 590, 64, "#5ce1c6", vis(t, t3, t4), st=BR); TX(c, "BACK TO WORK", 540, 590, 80, "#ff8aa0", pop(t, t4 + 0.1), st=BR)
        x, y = 540, 455; circle(c, x, y, 66, CREAM); 
        if on: c.drawPath(poly([(x - 20, y - 32), (x + 36, y), (x - 20, y + 32)]), paint(WINE))
        else: rect(c, x - 26, y - 30, 18, 60, WINE); rect(c, x + 8, y - 30, 18, 60, WINE)
        CH(c, "ILLUSTRATION", 540, 1085, pop(t, 0.3), 34)
    elif m == "trade":
        bg_wine(c, W, H, t); t2, t3 = L(0.24), L(0.60); tl = lerp(0, 9, eback(prog(t, t2, 0.5))) - lerp(0, 9, eback(prog(t, L(0.42), 0.5))); px, py = 540, 640; c.save(); line(c, px, py, px, 1110, CREAM, 22); oval(c, px, 1115, 170, 20, CREAM); c.translate(px, py); c.rotate(-tl); line(c, -330, 0, 330, 0, CREAM, 20); c.restore(); circle(c, px, py, 26, ACCENT)
        for sg, lab, cl in ((-1, "NEVER STOPS", ACCENT), (1, "BARELY HEALS", "#ff8aa0")):
            an = math.radians(-tl); x, y = px + sg * 330 * math.cos(an), py + sg * 330 * math.sin(an); 
            for d in (-120, 120): line(c, x, y, x + d, y + 230, CREAM, 6)
            p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x - 150, y + 170, x + 150, y + 290), 0, 180); p.close(); c.drawPath(p, paint(CREAM)); 
            if sg < 0: bigheart(c, x, y + 150, 68, beat(t, 1.6) * 2, pop(t, 0.1), vessels=False)
            else: circle(c, x, y + 150, 66, "#5ce1c6", pop(t, 0.3)); rrect(c, x - 14, y + 108, 28, 84, 8, "#ffffff", pop(t, 0.3)); rrect(c, x - 42, y + 136, 84, 28, 8, "#ffffff", pop(t, 0.3)); xmark(c, x, y + 150, 56, pop(t, L(0.44)))
            TX(c, lab, 540 + sg * 270, y + 350, 50, cl, pop(t, t2 if sg < 0 else L(0.42)), st=BR)
        TX(c, "THE TRADE?", 540, 480, 84, CREAM, pop(t, 0.1) * (1 - prog(t, t3, 0.2)), st=BR); CH(c, "EARLY LAB WORK, NOT A TREATMENT", 540, 480, pop(t, t3), 44, bg="#0e6d70", dot="#5ce1c6")

# ================================================================= ANTS
TERRA, SOILD, LEAF, SKY = "#a8542e", "#4a1f12", "#4e9a3a", "#bfe9f2"
def _soil(c, W, H):
    grad(c, W, H, [(0, TERRA), (0.5, "#7c3a20"), (1, SOILD)]); rng = random.Random(21)
    for _ in range(170): x, y, r = rng.random() * W, rng.random() * H, rng.uniform(5, 26); oval(c, x, y, r, r * .7, rng.choice(["#c9764a", "#5e2a18", "#d9a07a"]), 0.45)
def meadow(c, W, H, t, gy, night=0.0):
    fill_bg(c, W, H, mix(SKY, "#10183a", night), mix("#fff6d8", "#33406a", night)); 
    if night < .5: circle(c, 990, 560, 66, "#ffd65c"); circle(c, 990, 560, 100, "#ffd65c", .25, blur=20)
    else: stars(c, W, 900, t, night); moon(c, 930, 500, 60)
    for k in range(2): cloud(c, ((k * .6 + t * .015) % 1.4 - .2) * W, 420 + 130 * k, 90, mix("#ffffff", "#3a4670", night), .9)
    hills(c, W, gy - 70, 70, mix("#9fd07a", "#1c3a4a", night), 4, H=H); hills(c, W, gy - 20, 30, mix(LEAF, "#143038", night), 9, H=H); c.save(); c.clipRect(skia.Rect.MakeLTRB(0, gy, W, H)); c.drawImage(cached(W, H, "ex12soil", _soil), 0, gy); c.drawRect(skia.Rect.MakeLTRB(0, gy, W, H), paint("#0a0a28", .35 * night)); c.restore(); gc = mix("#3d8a34", "#12302c", night)
    for x in range(-10, W + 20, 22): h = 34 + 20 * math.sin(x * 1.7); c.drawPath(poly([(x - 9, gy + 8), (x + 8 * math.sin(t * 1.6 + x), gy - h), (x + 9, gy + 8)]), paint(gc))
    rect(c, 0, gy, W, 16, gc)
def ant(c, x, y, s, t, rot=0.0, a=1.0, flip=1, colr="#3a1410", load=None, ghost=False):
    """side-view ant, s = body half length."""
    if a <= 0.01: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(flip, 1); al = a; lw = max(2, .07 * s); hi = mix(colr, "#ff9a6b", .45)
    for k, hx in enumerate((-.12, .06, .22)):
        for j in (0, 1): w = .16 * math.sin(t * 13 + k * 2.1 + j * math.pi); fx = hx + (-.42, .02, .42)[k] + w; ky = -.12 + (.05 if j else 0); q = skia.Path(); q.moveTo(hx * s, .02 * s); q.lineTo((hx + fx) / 2 * s, ky * s - .12 * s); q.lineTo(fx * s, .46 * s); c.drawPath(q, paint(mix(colr, "#000000", .3 * j), al, stroke=lw))
    for bx, by, rx, ry, r in ((-.68, -.10, .42, .27, -8), (-.14, -.02, .10, .08, 0), (.12, -.05, .27, .16, 0), (.62, -.10, .25, .21, 10)): c.save(); c.translate(bx * s, by * s); c.rotate(r); (oval(c, 0, 0, rx * s, ry * s, colr, al, stroke=lw * .8, dash=([.12 * s, .1 * s], 0)) if ghost else (oval(c, 0, 0, rx * s, ry * s, colr, al), oval(c, -.1 * rx * s, -.4 * ry * s, .5 * rx * s, .25 * ry * s, hi, .7 * al))); c.restore()
    for d in (0, .1): w = .05 * math.sin(t * 7 + d * 30); q = skia.Path(); q.moveTo(.76 * s, -.24 * s); q.lineTo((.88 + d) * s, (-.52 + w) * s); q.lineTo((1.12 + d) * s, (-.44 + w) * s); c.drawPath(q, paint(colr, al, stroke=lw * .8))
    if not ghost: circle(c, .70 * s, -.15 * s, .045 * s, "#ffffff", al); line(c, .84 * s, -.04 * s, .97 * s, .02 * s, colr, lw, al)
    if load: load(c, 1.02 * s, -.12 * s, s)
    c.restore()
def seed(c, x, y, s, a=1.0):
    oval(c, x + .20 * s, y - .06 * s, .30 * s, .20 * s, "#7a4a1c", a); oval(c, x + .14 * s, y - .13 * s, .13 * s, .06 * s, "#c98a4a", a); circle(c, x + .52 * s, y - .06 * s, .13 * s, "#fff0b0", a); circle(c, x + .60 * s, y - .13 * s, .08 * s, "#fff0b0", a)
TUN = [[(540, 1010), (520, 1110), (300, 1160), (150, 1290)], [(500, 1120), (700, 1230), (930, 1260)], [(660, 1210), (560, 1400), (300, 1470), (120, 1600)], [(560, 1400), (780, 1530), (960, 1640)]]
def along(pts, q):
    q = clamp(q) * (len(pts) - 1); i = min(int(q), len(pts) - 2); f = q - i; (x0, y0), (x1, y1) = pts[i], pts[i + 1]; return lerp(x0, x1, f), lerp(y0, y1, f), math.degrees(math.atan2(y1 - y0, x1 - x0))
def nest(c, dy=0, col_="#2a0f0a", a=1.0, fill=0.0):
    c.save(); c.translate(0, dy); cl = mix(col_, "#8a4426", fill)
    for p in TUN: q = skia.Path(); q.moveTo(*p[0]); [q.lineTo(*z) for z in p[1:]]; c.drawPath(q, paint(cl, a, stroke=58 * (1 - .6 * fill)))
    for x, y, rx in ((150, 1295, 110), (930, 1262, 120), (130, 1600, 110), (950, 1640, 110), (560, 1395, 90)): oval(c, x, y, rx * (1 - .5 * fill), 56 * (1 - .5 * fill), cl, a)
    c.restore()
def nest_ants(c, t, dy=0, a=1.0, n=5, s=44, ghost=False, **kw):
    for i, p in enumerate(TUN):
        for k in range(n): q = (k / n + t * .10 * (1 if i % 2 else -1) + .03 * i) % 1; x, y, an = along(p, q); fl = 1 if i % 2 else -1; an2 = an if abs(an) < 90 else an - 180; ant(c, x, y + dy + 4, s, t + k, rot=an2, a=a, flip=(1 if p[-1][0] > p[0][0] else -1) * (1 if i % 2 else -1), colr=kw.get("colr", "#ffb08a" if ghost else "#e2794a"), ghost=ghost)
def elephant(c, x, y, s, colr="#7d8aa0", a=1.0):
    oval(c, x, y - .62 * s, .62 * s, .40 * s, colr, a); [rrect(c, x + d * s, y - .4 * s, .17 * s, .42 * s, .05 * s, mix(colr, "#000000", .12 * (k % 2)), a) for k, d in enumerate((-.5, -.28, .08, .3))]; circle(c, x + .62 * s, y - .82 * s, .27 * s, colr, a); oval(c, x + .48 * s, y - .80 * s, .19 * s, .27 * s, mix(colr, "#ffffff", .2), a); p = skia.Path(); p.moveTo(x + .80 * s, y - .76 * s); p.quadTo(x + 1.02 * s, y - .45 * s, x + .90 * s, y - .12 * s); c.drawPath(p, paint(colr, a, stroke=.12 * s)); circle(c, x + .72 * s, y - .88 * s, .03 * s, INK, a)
def anteater(c, x, y, s, a=1.0, colr="#6a5a50"):
    oval(c, x, y - .42 * s, .48 * s, .24 * s, colr, a); p = skia.Path(); p.moveTo(x + .35 * s, y - .56 * s); p.quadTo(x + .62 * s, y - .62 * s, x + 1.05 * s, y - .22 * s); p.quadTo(x + .6 * s, y - .32 * s, x + .38 * s, y - .26 * s); p.close(); c.drawPath(p, paint(colr, a)); q = skia.Path(); q.moveTo(x - .4 * s, y - .5 * s); q.cubicTo(x - .8 * s, y - .9 * s, x - 1.25 * s, y - .5 * s, x - 1.15 * s, y - .05 * s); q.quadTo(x - .8 * s, y - .3 * s, x - .42 * s, y - .3 * s); q.close(); c.drawPath(q, paint(mix(colr, "#000000", .25), a)); [line(c, x + d * s, y - .3 * s, x + d * s, y - .03 * s, colr, .11 * s, a) for d in (-.32, -.16, .2, .34)]; c.drawPath(poly([(x + .3 * s, y - .6 * s), (x + .34 * s, y - .2 * s), (x + .0 * s, y - .5 * s)]), paint("#f1e4d2", a)); circle(c, x + .58 * s, y - .48 * s, .028 * s, "#ffffff", a); circle(c, x + .42 * s, y - .62 * s, .06 * s, colr, a)
def lizard(c, x, y, s, t, a=1.0, colr="#2f8f55"):
    p = skia.Path(); p.moveTo(x + .5 * s, y); p.cubicTo(x, y - .1 * s, x - .5 * s, y + .12 * s, x - 1.1 * s, y - .12 * s + .06 * s * math.sin(t * 3)); c.drawPath(p, paint(colr, a, stroke=.12 * s)); oval(c, x + .1 * s, y, .42 * s, .13 * s, colr, a); oval(c, x + .66 * s, y - .05 * s, .22 * s, .13 * s, colr, a); [line(c, x + d * s, y, x + (d + .12) * s, y + .24 * s, colr, .07 * s, a) for d in (-.15, .32)]; circle(c, x + .74 * s, y - .10 * s, .035 * s, "#ffffff", a)
def plant(c, x, y, h, t, g=1.0, bites=0, fruit=0.0, a=1.0):
    h *= g
    if h < 5: return
    sw = 10 * math.sin(t * 1.3 + x); p = skia.Path(); p.moveTo(x, y); p.quadTo(x, y - h * .5, x + sw, y - h); c.drawPath(p, paint("#3d8a34", a, stroke=max(5, h * .05)))
    for k in range(5):
        f = .22 + .17 * k; sg = 1 if k % 2 else -1; lx, ly = x + sw * f * f, y - h * f; c.save(); c.translate(lx, ly); c.rotate(sg * 62); lf = skia.Path(); r = h * .24; lf.moveTo(0, 0); lf.quadTo(-r * .55, -r * .6, 0, -r * 1.3); lf.quadTo(r * .55, -r * .6, 0, 0); lf.close()
        if bites > k: b = skia.Path(); b.addCircle(r * .25, -r * .8, r * .3); b.addCircle(-r * .25, -r * .45, r * .22); lf = skia.Op(lf, b, skia.PathOp.kDifference_PathOp)
        c.drawPath(lf, paint("#59b04a" if bites <= k else "#a9a04a", a)); c.restore()
        if fruit > 0 and k > 1: circle(c, lx + sg * h * .1, ly + h * .06, h * .055 * fruit, "#ff6b3c", a)

def ex12_ants(c, W, H, t, S):
    m = S.opts["mode"]; L = LT(S); BR = "#2a0f0a"
    if m == "hook":
        gone = L(0.55); n = prog(t, gone, 0.35); meadow(c, W, H, t, 760, night=1); c.save(); c.translate(0, -250); nest(c); 
        if n < 1: nest_ants(c, t, 0, 1 - n)
        if n > 0:
            nest_ants(c, gone, 0, .75, ghost=True)
            for i, p in enumerate(TUN):
                for k in range(5): x, y, _ = along(p, (k / 5 + gone * .10 * (1 if i % 2 else -1) + .03 * i) % 1); circle(c, x, y, 20 + 50 * n, "#ffe9c8", .8 * (1 - n), stroke=6)
        c.restore()
        for k in range(6): x = 200 + k * 130; ant(c, x + 20 * min(t, gone), 742, 44, t + k, a=1 - n, colr="#ffb08a"); ant(c, x + 20 * gone, 742, 44, 0, a=.7 * n, colr="#ffb08a", ghost=True)
    elif m == "count":
        t2 = L(0.50); gy = 1150; meadow(c, W, H, t, gy); rng = random.Random(4); q = prog(t, 0.0, S.dur - 0.8)
        for k in range(150):
            r = math.sqrt(rng.random()); an = rng.uniform(math.pi, 2 * math.pi); X = 640 + 380 * r * math.cos(an); Y = gy + 380 * r * math.sin(an) * .8; t0 = .1 + 3.8 * (1 - (gy - Y) / 304 * .2) * (k / 150); f = prog(t, t0, .45)
            if f > 0: ant(c, X, lerp(Y - 700, Y, ein(f)), 46, t * (f < 1) + k, rot=rng.uniform(-25, 25) , flip=rng.choice((-1, 1)), colr=rng.choice(["#3a1410", "#6a2412", "#8a3a1c"]))
        V.fig(c, 135, gy + 4, 330, "wave", t, suit=False); TX(c, "20 QUADRILLION ANTS", 540, 460, 84, "#ffffff", pop(t, .3) * (1 - prog(t, t2, .2)), st=BR); TX(c, "≈2.5 MILLION EACH", 540, 460, 96, ACCENT, pop(t, t2 + .2), st=BR)
    elif m == "scale":
        gy = 1180; meadow(c, W, H, t, gy); tl = -13 * eback(prog(t, L(.44), .7)) + 1.2 * math.sin(t * 2); px, py = 540, 700; c.drawPath(poly([(px - 26, py), (px + 26, py), (px + 80, gy), (px - 80, gy)]), paint("#8a4426")); c.save(); c.translate(px, py); c.rotate(tl); line(c, -350, 0, 350, 0, BR, 34); line(c, -350, 0, 350, 0, "#ffcf6b", 20); c.restore(); circle(c, px, py, 30, "#ffcf6b"); an = math.radians(tl)
        for sg in (-1, 1):
            x, y = px + sg * 335 * math.cos(an), py + sg * 335 * math.sin(an)
            for d in (-150, 150): line(c, x, y, x + d, y + 220, BR, 7)
            p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x - 185, y + 160, x + 185, y + 290), 0, 180); p.close(); c.drawPath(p, paint("#ffcf6b")); c.drawPath(p, paint(BR, stroke=8))
            if sg < 0:
                rng = random.Random(7)
                for r in range(5):
                    for k in range(6 - r): ant(c, x - 125 + r * 25 + k * 50, y + 205 - r * 32, 34, t + k + r, rot=rng.uniform(-14, 14), flip=rng.choice((-1, 1)), colr=rng.choice(["#3a1410", "#8a3a1c"]))
                TX(c, "ANTS", x + 5, y + 335, 60, ACCENT, 1, st=BR)
            else: elephant(c, x - 22, y + 222, 150); pigeon(c, x - 95, y + 45, 50, colr="#e2694f"); small_mammal(c, x - 125, y + 222, 40, "#8a5a34"); bird(c, x + 70, y + 10, 40, t, "#2d4aa8"); TX(c, "WILD BIRDS", x - 5, y + 335, 48, "#ffffff", 1, st=BR); TX(c, "+ MAMMALS", x - 5, y + 392, 48, "#ffffff", 1, st=BR)
        CH(c, "BY CARBON IN THEIR BODIES", 540, 420, pop(t, .2), 42, bg=BR)
    elif m == "seeds":
        t1, t2, t3 = L(.18), L(.60), S.ls(1) - .15; gy = 900; meadow(c, W, H, t, gy); c.save(); c.translate(0, -110); nest(c); c.restore()
        for k in range(6): x = (k * 230 + t * 95) % 1400 - 160; ant(c, x, gy - 34, 88, t + k, load=lambda cc, a_, b_, s_: seed(cc, a_, b_, s_ * .9))
        for k in range(5): plant(c, 90 + k * 225, gy, 190 + 40 * (k % 2), t, ease(prog(t, .6 + k * .5, 1.2)))
        n = 11000 * ease(prog(t, L(.36), 1.2)); TX(c, f"{int(n):,}+ SPECIES", 540, 460, 92, "#ffffff", pop(t, L(.30)) * (1 - prog(t, t2, .2)), st=BR); CH(c, "ONE ESTIMATE", 540, 565, pop(t, L(.42)) * (t < t2), 38, bg=BR)
        with Layer(c, phase(t, t2, None, .35)) as ok:
            if ok:
                c.drawImage(cached(W, H, "ex12soil", _soil), 0, 0); q = eback(pop(t, t2, .6)); circle(c, 540, 800, 330, "#ffe9c8", .16); c.save(); c.translate(430, 790); c.rotate(-6 + 4 * math.sin(t)); c.scale(q, q)
                oval(c, 0, 0, 236, 162, BR); c.drawOval(skia.Rect.MakeLTRB(-222, -148, 222, 148), paint(shader=rad(-80, -60, 330, [(0, "#d99a5a", 1), (.6, "#8a5424", 1), (1, "#4a2410", 1)])))
                for dx, dy, r in ((270, -10, 92), (330, -70, 62), (345, 40, 66), (400, -15, 48)): circle(c, dx, dy, r + 12, BR)
                for dx, dy, r in ((270, -10, 92), (330, -70, 62), (345, 40, 66), (400, -15, 48)): c.drawCircle(dx, dy, r, paint(shader=rad(dx - 20, dy - 20, r * 1.4, [(0, "#fffbe0", 1), (1, "#f2cf6a", 1)])))
                c.restore(); TX(c, "SEED", 400, 800, 78, "#ffffff", pop(t, t2 + .3), st=BR); TX(c, "SNACK", 790, 560, 84, ACCENT, pop(t, L(.80)), st=BR); arrow(c, 790, 610, 775, 700, ACCENT, 14, pop(t, L(.80)))
                e = ease(prog(t, L(.78), 1.0)); ant(c, lerp(1300, 900, e), 985, 175, t if e < 1 else t * .4, flip=-1, rot=8); ant(c, lerp(-260, 170, e), 1010, 150, t if e < 1 else t * .4, rot=-6)
    elif m == "farm":
        t1, t2, t3 = L(.14), L(.42), L(.72); gy = 1080; meadow(c, W, H, t, gy); g = ease(prog(t, 0, 1.2)); line(c, 540, 520, 540, gy + 200, "#ffffff", 8, .85, dash=([22, 18], 0))
        for k in range(3): plant(c, 100 + k * 170, gy, 340, t, g, bites=4 * prog(t, t1, 1.4), fruit=.6 * prog(t, t2, .8)); plant(c, 640 + k * 170, gy, 390, t, g, bites=0, fruit=1.5 * prog(t, t2, .8))
        for k in range(3): x = 100 + k * 170 + 34; [circle(c, x + j * 24, 830 - 60 * k + 9 * math.sin(t * 5 + j), 19, "#9ed14a" if j else "#e2694f", prog(t, t1, .4)) for j in range(5)]
        for k in range(5): ant(c, 600 + (k * 110 + t * 60) % 480, gy - 22, 54, t + k)
        TX(c, "NO ANTS", 270, 470, 72, "#ffffff", 1, st=BR); TX(c, "ANTS", 810, 470, 72, ACCENT, 1, st=BR); CH(c, "SIMPLIFIED", 540, 385, pop(t, .8), 32, bg=BR)
        with Layer(c, phase(t, t3, None, .35)) as ok:
            if ok:
                fill_bg(c, W, H, "#dff3c8", "#8cc06a"); q = skia.Path(); q.moveTo(-40, 1080); q.quadTo(540, 900, 1120, 930); c.drawPath(q, paint("#2f6f2a", stroke=112)); c.drawPath(q, paint("#59a046", stroke=94))
                for k in range(8): x = 130 + k * 118; y = 960 - 6 * k + (22 if k < 2 else 0); oval(c, x, y - 62, 44, 34, "#2f6f2a"); oval(c, x, y - 64, 38, 29, "#b9e06a"); circle(c, x + 30, y - 72, 5, INK); [line(c, x + d, y - 40, x + d, y - 18, "#2f6f2a", 5) for d in (-16, 4, 22)]; circle(c, x - 48, y - 72 , 9 + 3 * math.sin(t * 4 + k), "#fff3b0", .95)
                ant(c, 300 + 30 * math.sin(t), 770, 170, t * .5, rot=-5); ant(c, 800, 730, 170, t * .5, flip=-1, rot=3); TX(c, "APHIDS, UNDER GUARD", 540, 500, 84, "#ffffff", pop(t, t3 + .1), st="#1f4a1a")
    elif m == "soil":
        t2 = L(.50); meadow(c, W, H, t, 620); c.save(); c.translate(0, -390); nest(c)
        for i, p in enumerate(TUN):
            for k in range(6): q = (k / 6 + t * .22) % 1; x, y, _ = along(p, q); circle(c, x, y - 6, 11, "#bff2ff", .9); circle(c, x, y - 6, 11, "#ffffff", stroke=3)
        nest_ants(c, t, 0, 1, n=3, s=46); c.restore(); TX(c, "AIR GETS IN", 540, 460, 88, "#ffffff", pop(t, .2), st=BR)
        with Layer(c, phase(t, t2)) as ok:
            if ok:
                gy = 1120; meadow(c, W, H, t, gy); conifer(c, 1000, gy, 420); conifer(c, 60, gy, 330); anteater(c, 400, gy, 255); oval(c, 890, gy + 6, 150, 62, "#9a8f86"); lizard(c, 870, gy - 74, 125, t); pigeon(c, 250, 640 + 10 * math.sin(t * 2), 95, colr="#e2694f")
                for k, (x, y) in enumerate(((640, 830), (400, 530), (880, 940))): 
                    p = pop(t, t2 + .4 + .25 * k); 
                    if p > 0: rrect(c, x - 95, y - 62, 190, 108, 40, "#ffffff", p); c.drawPath(poly([(x - 30, y + 40), (x + 6, y + 40), (x - 40, y + 76)]), paint("#ffffff", p)); ant(c, x - 4, y - 8, 52, 0, colr="#8a5a50", ghost=True, a=p)

# ================================================================= ENDS
def ex12_end(c, W, H, t, S):
    lk = S.opts["look"]; accent = ACCENT
    if lk in ("titan", "rocket"):
        V.vsky(c, W, H, t, 57, sun=(850, 560, 50)); V.home(c, 540, 830, 330, t)
        if lk == "titan": flyer(c, 180 + 50 * t, 560 - 10 * t, 80, t, 5.5, 8)
        else: q = eout(prog(t, 0, 2.5)); c.save(); c.translate(lerp(1200, 900, q), lerp(250, 560, q)); c.rotate(-140 + 0 * q); upper(c, 0, 80, 170, t, burn=.7); c.restore()
        V.tile(c, V.strip(42, *V.SETS["gold"][2]), W, 1090, 1.3, t * 120)
    elif lk == "heart":
        bg_wine(c, W, H, t); F.pod(c, 540, 860, 520, t, frosty=ease(prog(t, 1.0, 2.5)), heat=1 - ease(prog(t, .6, 2.5)))
    else:
        meadow(c, W, H, t, 900); c.save(); c.translate(0, -110); nest(c); c.restore()
        for k in range(5): ant(c, 130 + k * 205, 866, 78, 0, colr="#ffffff" , ghost=True, a=.55 + .4 * math.sin(t * 2 + k)); plant(c, 60 + k * 240, 900, 200, t, 1, bites=k)
    kit_top(c, W, H, t, S, accent)
def kit_top(c, W, H, t, S, accent):
    o = S.opts; sz = fit(o["top"], W * .9, 100, 900); p = prog(t, .1, .4); text(c, o["top"], W / 2, .21 * H, sz, "#ffffff", p, w=900, shadow=14, stroke=12, stroke_col=INK); text(c, o["top"], W / 2, .21 * H, sz, "#ffffff", p, w=900)
    chip(c, o.get("chip", "FULL VIDEO ON THE CHANNEL"), W / 2, .14 * H, vis(t, S.lt(0, .4)), 44, bg=accent, fg=INK, a=1)

def _hooked(fn):
    def f(c, W, H, t, S):
        fn(c, W, H, t, S)
        if S.opts.get("hook"): kit.hook(c, W, H, t, S)
    f.__name__ = fn.__name__; return f
SCENES = {"ex12_titan": _hooked(ex12_titan), "ex12_rocket": _hooked(ex12_rocket), "ex12_heart": _hooked(ex12_heart), "ex12_ants": _hooked(ex12_ants), "ex12_end": ex12_end}
