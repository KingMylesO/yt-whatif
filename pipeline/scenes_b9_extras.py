"""Batch 09 extra "happening now" Shorts (worker C): ex9_europa, ex9_nino, ex9_bennu, ex9_ice, ex9_end.

Four separate looks, none shared with each other or with batch 08:
  * europa : deep indigo space, a cream ice moon with rust-red cracks, cutaway ocean, banded Jupiter, real-coastline Earth.
  * nino   : a LIGHT "nautical chart" look: cream paper, navy ink, real Pacific coastlines, coral-red warm water, teal winds.
  * bennu  : near-black lab HUD with phosphor-lime highlights, ball-and-stick molecules, a dark rubble-pile asteroid.
  * ice    : steel-blue glacial twilight, white ice sheets over real European coastlines, warm ochre for people (generic silhouettes).
Shorts only: content lives in the 0.215H..0.585H band (captions 0.635H, badge 0.14H, hook 0.2H, CTA 0.75H).
Scenes draw in pixel coordinates of the 1080x1920 frame.
"""
import math, random
import numpy as np
import skia
from common2 import *
import geo
import scenes_b3_kit as kit
import scenes_b6_now as k6
from scenes_b6_now import band_clip

def TX(c, s, x, y, size, *a, **k):
    k6.TX(c, s, x, y, max(size, 27), *a, **k)

def CH(c, s, x, y, p, size=34, **k):
    k6.CH(c, s, x, y, p, max(size, 26), **k)

_IMG = {}

def L_(S):
    return lambda i, f=0.0: S.lt(i, f)

def cached(W, H, key, fn):
    k = (key, W, H)
    if k not in _IMG:
        surf = skia.Surface(W, H); cc = surf.getCanvas(); cc.clear(skia.ColorTRANSPARENT); fn(cc, W, H)
        _IMG[k] = surf.makeImageSnapshot()
    return _IMG[k]

def blit(c, img, x, y, sc=1.0, a=1.0, rot=0.0):
    p = skia.Paint(); p.setAlphaf(clamp(a))
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    c.drawImage(img, -img.width() / 2, -img.height() / 2, skia.SamplingOptions(skia.FilterMode.kLinear), p)
    c.restore()

def lemniscate(c, x, y, s, frac, colr, w, a=1.0):
    n = max(2, int(120 * clamp(frac)))
    pts = []
    for i in range(n):
        th = 2 * math.pi * i / 119
        d = 1 + math.sin(th) ** 2
        pts.append((x + s * math.cos(th) / d, y + s * math.sin(th) * math.cos(th) / d))
    c.drawPath(poly(pts, close=False), paint(colr, a, stroke=w))

def silhouette(c, x, y, h, colr, a=1.0, walk=None):
    """generic standing/walking person (no face, no features)."""
    if a <= 0.003: return
    circle(c, x, y - h * 0.88, h * 0.1, colr, a)
    rrect(c, x - h * 0.11, y - h * 0.76, h * 0.22, h * 0.42, h * 0.08, colr, a)
    sw = 0.0 if walk is None else math.sin(walk) * h * 0.12
    line(c, x - h * 0.05, y - h * 0.38, x - h * 0.05 - sw, y, colr, h * 0.075, a)
    line(c, x + h * 0.05, y - h * 0.38, x + h * 0.05 + sw, y, colr, h * 0.075, a)
    line(c, x - h * 0.1, y - h * 0.68, x - h * 0.16 + sw * 0.6, y - h * 0.4, colr, h * 0.06, a)
    line(c, x + h * 0.1, y - h * 0.68, x + h * 0.16 - sw * 0.6, y - h * 0.4, colr, h * 0.06, a)

def bolt(c, x, y, s, colr, a=1.0):
    c.drawPath(poly([(x + s * 0.15, y - s), (x - s * 0.5, y + s * 0.1), (x - s * 0.05, y + s * 0.1), (x - s * 0.2, y + s),
                     (x + s * 0.5, y - s * 0.15), (x + s * 0.05, y - s * 0.15)]), paint(colr, a))

def drop(c, x, y, s, colr, a=1.0):
    p = skia.Path(); p.moveTo(x, y - s * 1.3)
    p.cubicTo(x + s * 0.2, y - s * 0.9, x + s, y - s * 0.2, x + s * 0.95, y + s * 0.25)
    p.cubicTo(x + s * 0.9, y + s * 0.85, x + s * 0.4, y + s * 1.05, x, y + s * 1.05)
    p.cubicTo(x - s * 0.4, y + s * 1.05, x - s * 0.9, y + s * 0.85, x - s * 0.95, y + s * 0.25)
    p.cubicTo(x - s, y - s * 0.2, x - s * 0.2, y - s * 0.9, x, y - s * 1.3)
    p.close(); c.drawPath(p, paint(colr, a))
    oval(c, x - s * 0.38, y + s * 0.15, s * 0.16, s * 0.32, "#ffffff", 0.5 * a)

def molecule_icon(c, x, y, s, colr, a=1.0):
    pts = [(x - s * 0.7, y + s * 0.3), (x, y - s * 0.4), (x + s * 0.7, y + s * 0.3)]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]): line(c, x0, y0, x1, y1, colr, s * 0.14, a)
    for k, (px, py) in enumerate(pts): circle(c, px, py, s * (0.32 if k == 1 else 0.24), colr, a)

# ====================================================================== EUROPA LOOK (indigo space, cream ice, rust cracks)
E_T, E_B = "#02030f", "#0d1238"
ICE, RUST, JTAN, OCEAN, CYAN9 = "#f1ece0", "#b8542f", "#e0b48a", "#2f86d6", "#8fe3ff"
CHIP_E = "#141a4a"

def _ebg(cc, W, H):
    fill_bg(cc, W, H, E_T, E_B)
    cc.drawPaint(paint(shader=rad(W * 0.8, H * 0.3, H * 0.4, [(0, "#3a2a7a", 0.22), (1, "#000000", 0)])))
    cc.drawPaint(paint(shader=rad(W * 0.15, H * 0.55, H * 0.35, [(0, "#123a6a", 0.22), (1, "#000000", 0)])))

def bg_europa(c, W, H, t, S=None):
    c.drawImage(cached(W, H, "ebg", _ebg), 0, 0)
    stars(c, W, H, t, 0.85, seed=909, drift=(-2, 0))

def europa_img(R):
    R = int(R); k = ("europa", R)
    if k in _IMG: return _IMG[k]
    n = 2 * R + 8; surf = skia.Surface(n, n); c = surf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
    cx = cy = n / 2; rng = random.Random(1610)
    disc = skia.Path(); disc.addCircle(cx, cy, R)
    c.save(); c.clipPath(disc, doAntiAlias=True)
    c.drawPaint(paint(shader=rad(cx - R * 0.35, cy - R * 0.35, R * 1.5, [(0, "#fbf8f0", 1), (0.6, ICE, 1), (1, "#bfae96", 1)])))
    for _ in range(9):  # mottled chaos terrain
        circle(c, cx + rng.uniform(-0.8, 0.8) * R, cy + rng.uniform(-0.8, 0.8) * R, R * rng.uniform(0.08, 0.22), "#a8855f", rng.uniform(0.18, 0.32), blur=R * 0.06)
    for _ in range(34):  # lineae: long curved cracks, some double ridges
        x0, y0 = cx + rng.uniform(-1.2, 1.2) * R, cy + rng.uniform(-1.2, 1.2) * R
        ang = rng.uniform(0, math.pi); L = R * rng.uniform(0.8, 2.2)
        x3, y3 = x0 + math.cos(ang) * L, y0 + math.sin(ang) * L
        bend = rng.uniform(-0.35, 0.35) * L
        p = skia.Path(); p.moveTo(x0, y0)
        p.cubicTo(x0 + (x3 - x0) / 3 - math.sin(ang) * bend, y0 + (y3 - y0) / 3 + math.cos(ang) * bend,
                  x0 + 2 * (x3 - x0) / 3 - math.sin(ang) * bend, y0 + 2 * (y3 - y0) / 3 + math.cos(ang) * bend, x3, y3)
        w = R * rng.uniform(0.006, 0.02)
        c.drawPath(p, paint(RUST, rng.uniform(0.35, 0.75), stroke=w))
        if rng.random() < 0.35:
            c.save(); c.translate(w * 2.2, w * 1.4); c.drawPath(p, paint(RUST, 0.4, stroke=w * 0.7)); c.restore()
    c.drawPaint(paint(shader=lin(cx - R, cy - R, cx + R, cy + R, [(0, "#000000", 0), (0.55, "#000000", 0.08), (1, "#000020", 0.7)])))
    c.restore()
    _IMG[k] = surf.makeImageSnapshot()
    return _IMG[k]

def europa(c, x, y, R, a=1.0, rot=0.0, glow=1.0):
    if a <= 0.003: return
    if glow: circle(c, x, y, R * 1.12, CYAN9, 0.12 * a * glow, blur=R * 0.12)
    Rq = max(8, int(R) // 8 * 8)
    blit(c, europa_img(Rq), x, y, R / Rq, a, rot)

def europa_cut(c, x, y, R, op, t, a=1.0, rot=0.0, labels=0.0):
    """Europa with a wedge cut out showing ice shell / ocean / rock (layer thicknesses exaggerated)."""
    europa(c, x, y, R, a, rot)
    if op <= 0.003: return
    a0, sweep = -30, 80 * op
    wedge = skia.Path(); wedge.moveTo(x, y); wedge.arcTo(skia.Rect.MakeLTRB(x - R - 1, y - R - 1, x + R + 1, y + R + 1), a0, sweep, False); wedge.close()
    c.save(); c.clipPath(wedge, doAntiAlias=True)
    circle(c, x, y, R + 1, "#e9f6ff", a)
    circle(c, x, y, R * 0.86, OCEAN, a)
    for k in range(5):  # shimmer in the ocean
        q = (t * 0.35 + k / 5) % 1
        circle(c, x, y, R * (0.72 + 0.13 * q), "#bfe8ff", 0.25 * a * math.sin(q * math.pi), stroke=3)
    circle(c, x, y, R * 0.72, "#7b5a43", a)
    circle(c, x, y, R * 0.36, "#a7a2ad", a)
    c.restore()
    c.drawPath(wedge, paint("#0b1030", 0.5 * a, stroke=3))
    if labels > 0:
        for frac, txt, col_ in [(0.93, "ICE SHELL", "#ffffff"), (0.79, "SALTY OCEAN", CYAN9), (0.55, "ROCK", "#e0c2a8")]:
            ang = math.radians(a0 + sweep * 0.5)
            px, py = x + math.cos(ang) * R * frac, y + math.sin(ang) * R * frac
            lx = x + R + 40; ly = y + {"ICE SHELL": -110, "SALTY OCEAN": 0, "ROCK": 110}[txt]
            line(c, px, py, lx - 8, ly, col_, 3, labels * a)
            TX(c, txt, lx, ly, 30, col_, labels * a, align="l", maxw=360)

def jupiter_img(R):
    R = int(R); k = ("jup", R)
    if k in _IMG: return _IMG[k]
    n = 2 * R + 8; surf = skia.Surface(n, n); c = surf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
    cx = cy = n / 2
    disc = skia.Path(); disc.addCircle(cx, cy, R)
    c.save(); c.clipPath(disc, doAntiAlias=True)
    c.drawPaint(paint("#e8d3b4"))
    bands = [(-0.95, 0.2, "#b98f6a"), (-0.62, 0.12, "#c99a70"), (-0.38, 0.16, "#a86f4a"), (-0.12, 0.1, "#f2e4cc"),
             (0.12, 0.17, "#b47a52"), (0.4, 0.1, "#d6b08a"), (0.62, 0.14, "#9e7556"), (0.88, 0.2, "#b89676")]
    for yy, hh, colr in bands:
        rect(c, cx - R, cy + yy * R - hh * R / 2, 2 * R, hh * R, colr, 0.9, blur=R * 0.015)
    oval(c, cx + 0.3 * R, cy + 0.28 * R, R * 0.17, R * 0.09, "#c0553a", 0.95)
    oval(c, cx + 0.3 * R, cy + 0.28 * R, R * 0.17, R * 0.09, "#f2d6c0", 0.6, stroke=R * 0.012)
    c.drawPaint(paint(shader=lin(cx - R, cy - R, cx + R, cy + R, [(0, "#000000", 0), (0.6, "#000000", 0.12), (1, "#000020", 0.72)])))
    c.restore()
    _IMG[k] = surf.makeImageSnapshot()
    return _IMG[k]

def jupiter(c, x, y, R, a=1.0):
    circle(c, x, y, R * 1.15, "#ffb070", 0.12 * a, blur=R * 0.15)
    Rq = max(8, int(R) // 8 * 8)
    blit(c, jupiter_img(Rq), x, y, R / Rq, a)

def clipper(c, x, y, s, ang=0.0, a=1.0):
    """generic long-winged Jupiter probe (illustration, not a technical drawing)."""
    if a <= 0.003: return
    c.save(); c.translate(x, y); c.rotate(ang)
    for sx in (-1, 1):
        line(c, sx * s * 0.25, 0, sx * s * 0.5, 0, "#c9cfda", s * 0.06, a)
        for k in range(2):
            x0 = sx * s * (0.5 + k * 1.05) if sx > 0 else -s * (0.5 + (k + 1) * 1.05)
            rect(c, x0, -s * 0.24, s, s * 0.48, "#1f3e8f", a)
            for j in range(1, 4): line(c, x0 + s * j / 4, -s * 0.24, x0 + s * j / 4, s * 0.24, "#7fa6ff", 1.5, 0.6 * a)
            rect(c, x0, -s * 0.24, s, s * 0.48, "#c9d6ff", 0.8 * a, stroke=2)
    rrect(c, -s * 0.25, -s * 0.42, s * 0.5, s * 0.84, s * 0.08, "#e8e4da", a)
    circle(c, 0, -s * 0.55, s * 0.36, "#f4f1ea", a); circle(c, 0, -s * 0.55, s * 0.36, "#8a8f9e", a, stroke=2)
    line(c, 0, -s * 0.55, 0, -s * 0.9, "#c9cfda", 2, a)
    c.restore()

def earth_r(c, x, y, R, rot=20.0, a=1.0):
    geo.globe(c, x, y, R, rot, tilt=18, a=a)

def ex9_europa(c, W, H, t, S):
    o = S.opts; mode = o.get("mode"); L = L_(S); d = S.dur
    bg_europa(c, W, H, t)
    c.save(); band_clip(c, W, H)
    if mode == "hook":
        z = 1 + 0.06 * t / d
        ex, ey, R = W / 2, 0.41 * H, 250 * z
        europa_cut(c, ex, ey, R, eout(prog(t, 0.6, 1.0)), t, rot=-8 + 3 * t)
        for k in range(6):  # bubbles of '?' rising in the ocean slice
            q = (t * 0.5 + k / 6) % 1
            ang = math.radians(-30 + 80 * (k + 0.5) / 6)
            r_ = R * (0.74 + 0.1 * q)
            text(c, "?", ex + math.cos(ang) * r_, ey + math.sin(ang) * r_, 34, "#ffffff", vis(t, 1.4) * math.sin(q * math.pi), w=900)
        CH(c, "ICE MOON OF JUPITER", W / 2, 0.56 * H, vis(t, 1.6), 28, bg=CHIP_E, dot=RUST)
    elif mode == "flyby":
        ex, ey, R = 330, 0.42 * H, 168
        Rq = max(4, int(R) // 4 * 4)
        earth_r(c, ex, ey, R, rot=20 + 2 * t)
        dper = Rq * (1 + 3228 / 6371)
        e = 1.6; p_ = dper * (1 + e)
        th = lambda deg: (ex + p_ / (1 + e * math.cos(math.radians(deg))) * math.cos(math.radians(deg)),
                          ey + p_ / (1 + e * math.cos(math.radians(deg))) * math.sin(math.radians(deg)))
        pd = eout(prog(t, 0.2, 1.4))
        pts = [th(-112 + 224 * i / 80 * pd) for i in range(81)]
        c.drawPath(poly(pts, close=False), paint(CYAN9, 0.7, stroke=4, dash=([16, 12], 0)))
        tq = ease(prog(t, 0.6, d - 1.2))
        sx, sy = th(-100 + 200 * tq)
        sx2, sy2 = th(-100 + 200 * tq + 1)
        clipper(c, sx, sy, 26, math.degrees(math.atan2(sy2 - sy, sx2 - sx)))
        # ISS orbit for scale
        iv = vis(t, L(0, 0.45))
        circle(c, ex, ey, Rq * (1 + 420 / 6371), "#ffffff", 0.55 * iv, stroke=2, dash=([6, 8], 0))
        TX(c, "SPACE STATION ≈400 KM", ex, ey + Rq + 48, 24, "#cfd8ff", iv, w=800, maxw=520)
        # altitude dimension
        dv = vis(t, L(0, 0.72))
        if dv > 0:
            line(c, ex + Rq, ey, ex + dper, ey, ACCENT, 5, dv)
            for xx in (ex + Rq, ex + dper): line(c, xx, ey - 16, xx, ey + 16, ACCENT, 5, dv)
            TX(c, "3,228 KM UP", 800, ey - 10, 50, ACCENT, dv, maxw=480)
            TX(c, "CLOSEST POINT", 800, ey + 55, 26, "#ffffff", dv, w=800, maxw=480)
        CH(c, "NASA'S EUROPA CLIPPER", 760, 0.27 * H, vis(t, L(0, 0.55)), 26, bg=CHIP_E, dot=CYAN9)
        TX(c, "3 DEC 2026", 760, 0.315 * H, 34, "#ffffff", vis(t, 0.4), maxw=420)
    elif mode == "assist":
        t2 = L(0, 0.62)
        a1 = 1 - xfade(t, t2, 0.4)
        if a1 > 0.003:
            with Layer(c, a1):
                ex, ey = 420, 0.42 * H
                earth_r(c, ex, ey, 120, rot=40)
                pts = []
                for i in range(61):
                    s_ = -1 + 2 * i / 60
                    pts.append((ex + 200 * math.cosh(s_ * 1.3) - 40, ey + 190 * math.sinh(s_ * 1.0) / 1.2))
                k = int(60 * eout(prog(t, 0.2, 1.6)))
                if k > 1:
                    c.drawPath(poly(pts[:k + 1], close=False), paint("#ffffff", 0.35, stroke=4))
                    for i in range(2, k):
                        pass
                    x0, y0 = pts[0]; x1, y1 = pts[12]
                    arrow(c, x0, y0, x1, y1, CYAN9, 8, vis(t, 0.3))
                if k >= 55:
                    xa, ya = pts[48]; xb, yb = pts[60]
                    dx, dy = xb - xa, yb - ya; n_ = math.hypot(dx, dy)
                    arrow(c, xa, ya, xa + dx / n_ * 170, ya + dy / n_ * 170, ACCENT, 12, vis(t, 1.7))
                    TX(c, "LEAVES FASTER*", 800, 0.515 * H, 34, ACCENT, vis(t, 1.9), maxw=420)
                    TX(c, "*RELATIVE TO THE SUN", W / 2, 0.565 * H, 26, "#cfd8ff", vis(t, 2.2), w=800, maxw=700)
                TX(c, "ARRIVES", 820, 0.28 * H, 34, CYAN9, vis(t, 0.5), maxw=300)
                # fuel gauge
                fx, fy = 180, 0.285 * H
                rrect(c, fx - 90, fy - 40, 180, 80, 16, "#ffffff", 0.9, stroke=4)
                fl = lerp(0.35, 0.85, eout(prog(t, 1.8, 1.2)))
                rrect(c, fx - 82, fy - 32, 164 * fl, 64, 10, "#6fffb0", 0.9)
                TX(c, "FUEL SAVED", fx, fy + 70, 28, "#6fffb0", vis(t, 2.2), maxw=360)
        a2 = xfade(t, t2, 0.4)
        if a2 > 0.003:
            with Layer(c, a2):
                TX(c, "INSTRUMENT CHECK", W / 2, 0.255 * H, 44, "#ffffff", 1, maxw=900)
                clipper(c, W / 2, 0.34 * H, 60)
                for i in range(9):
                    col_, row = i % 3, i // 3
                    x = W / 2 + (col_ - 1) * 230; y = 0.43 * H + row * 0.045 * H
                    on = prog(t, t2 + 0.3 + i * 0.22, 0.25)
                    rrect(c, x - 100, y - 36, 200, 72, 16, mix("#1b2260", "#1f6a4a", on), 1)
                    rrect(c, x - 100, y - 36, 200, 72, 16, "#ffffff", 0.25, stroke=2)
                    text(c, f"{i + 1}", x - 50, y, 40, "#ffffff", 1, w=900)
                    if on > 0: check(c, x + 40, y, 22, on, "#6fffb0")
                TX(c, "9 SCIENCE INSTRUMENTS", W / 2, 0.565 * H, 28, "#cfd8ff", vis(t, t2 + 0.6), w=800, maxw=700)
    elif mode == "jupiter":
        t2 = L(0, 0.45)
        a1 = 1 - xfade(t, t2, 0.4)
        if a1 > 0.003:
            with Layer(c, a1):
                ex, ey = 170, 0.52 * H; jx, jy = 840, 0.33 * H
                earth_r(c, ex, ey, 44, rot=0)
                jupiter(c, jx, jy, 150)
                pts = []
                for i in range(61):
                    s_ = i / 60
                    pts.append((lerp(ex, jx - 120, s_), lerp(ey, jy + 60, s_) - 220 * math.sin(s_ * math.pi)))
                k = max(2, int(60 * ease(prog(t, 0.1, t2 - 0.4))))
                c.drawPath(poly(pts[:k], close=False), paint("#ffffff", 0.6, stroke=4, dash=([12, 10], 0)))
                px, py = pts[k - 1]
                clipper(c, px, py, 20, 20)
                TX(c, "2030", 520, 0.55 * H, 64, ACCENT, vis(t, 0.6), maxw=400)
        a2 = xfade(t, t2, 0.4)
        if a2 > 0.003:
            with Layer(c, a2):
                jx, jy = W / 2, 0.38 * H
                c.save(); c.translate(jx, jy)
                nloops = int(49 * ease(prog(t, t2 + 0.2, 2.6)))
                for k in range(nloops):
                    c.save(); c.rotate(k * 360 / 49 * 2.3)
                    oval(c, 170, 0, 260, 95, CYAN9, 0.16, stroke=2)
                    c.restore()
                c.restore()
                oval(c, jx, jy, 330, 110, "#ffffff", 0.35, stroke=2, dash=([6, 8], 0))
                jupiter(c, jx, jy, 105)
                ang = t * 0.8
                europa(c, jx + math.cos(ang) * 330, jy + math.sin(ang) * 110, 30, glow=0.6)
                TX(c, "EUROPA", jx + math.cos(ang) * 330, jy + math.sin(ang) * 110 - 60, 26, "#ffffff", 1, w=800, maxw=260)
                n_ = int(49 * ease(prog(t, t2 + 0.2, 2.6)))
                TX(c, f"{n_} FLYBYS", W / 2, 0.54 * H, 60, ACCENT, vis(t, t2 + 0.2), maxw=700)
    elif mode == "ocean":
        t2 = L(0, 0.55)
        a1 = 1 - xfade(t, t2, 0.4)
        if a1 > 0.003:
            with Layer(c, a1):
                europa_cut(c, 330, 0.41 * H, 230, eout(prog(t, 0.1, 0.9)), t, labels=vis(t, 0.9))
                TX(c, "NOT TO SCALE", 330, 0.565 * H, 24, "#aab4e0", vis(t, 1.2), w=800, maxw=400)
        a2 = xfade(t, t2, 0.4)
        if a2 > 0.003:
            with Layer(c, a2):
                r1, r2 = 115, 115 * 2 ** (1 / 3)
                p1 = eback(prog(t, t2 + 0.1, 0.5)); p2 = eback(prog(t, t2 + 0.6, 0.5))
                for (x, r, p, lab, colr) in [(300, r1, p1, "ALL EARTH'S OCEANS", "#4aa3ff"), (770, r2, p2, "EUROPA (ESTIMATE)", CYAN9)]:
                    if p <= 0: continue
                    circle(c, x, 0.40 * H, r * p, colr, 0.9)
                    circle(c, x - r * 0.35 * p, 0.40 * H - r * 0.35 * p, r * 0.25 * p, "#ffffff", 0.35, blur=8)
                    TX(c, lab, x, 0.40 * H + r2 + 50, 26, "#ffffff", clamp(p), w=800, maxw=440)
                TX(c, "≈ 2×", W / 2 + 20, 0.30 * H, 60, ACCENT, vis(t, t2 + 1.0), maxw=300)
                TX(c, "VOLUME OF WATER", W / 2, 0.255 * H, 26, "#cfd8ff", vis(t, t2 + 1.0), w=800, maxw=500)
    elif mode == "habit":
        t2 = L(0, 0.33)
        a1 = 1 - xfade(t, t2, 0.4)
        if a1 > 0.003:
            with Layer(c, a1):
                clipper(c, W / 2, 0.37 * H, 70, -8)
                circle(c, W / 2, 0.37 * H, 260, "#ff5a5a", 0.9 * vis(t, 0.8), stroke=14)
                line(c, W / 2 - 184, 0.37 * H + 184, W / 2 + 184, 0.37 * H - 184, "#ff5a5a", 14, vis(t, 0.8))
                TX(c, "NOT A LIFE DETECTOR", W / 2, 0.55 * H, 44, "#ffffff", vis(t, 0.5), maxw=900)
        a2 = xfade(t, t2, 0.4)
        if a2 > 0.003:
            with Layer(c, a2):
                TX(c, "COULD THE OCEAN SUPPORT LIFE?", W / 2, 0.26 * H, 40, "#ffffff", 1, maxw=960)
                items = [(0.72, "WATER", lambda x, y, a: drop(c, x, y, 52, "#4aa3ff", a)),
                         (0.82, "CHEMISTRY", lambda x, y, a: molecule_icon(c, x, y, 70, "#c58bff", a)),
                         (0.93, "ENERGY", lambda x, y, a: bolt(c, x, y, 62, ACCENT, a))]
                for k, (fr, lab, fn) in enumerate(items):
                    x = W / 2 + (k - 1) * 330; y = 0.40 * H
                    p = eback(prog(t, L(0, fr) - 0.35, 0.4))
                    rrect(c, x - 140, y - 140, 280, 280, 40, "#141a4a", 0.95 * clamp(p * 2))
                    rrect(c, x - 140, y - 140, 280, 280, 40, "#ffffff", 0.3 * clamp(p * 2), stroke=3)
                    if p > 0:
                        c.save(); c.translate(x, y - 25); c.scale(max(0.01, p), max(0.01, p)); fn(0, 0, 1.0); c.restore()
                    TX(c, lab, x, y + 95, 30, "#ffffff", clamp(p * 2), maxw=260)
                CH(c, "HABITABLE ≠ INHABITED", W / 2, 0.555 * H, vis(t, L(0, 0.5)), 28, bg=CHIP_E, dot=ACCENT)
    elif mode == "unknown":
        europa_cut(c, W / 2, 0.47 * H, 300, 1.0, t, rot=-6 + t)
        circle(c, W / 2, 0.47 * H, 200, "#000010", 0.0)
        p = eback(prog(t, 0.3, 0.6))
        text(c, "?", W / 2 + 150, 0.33 * H, 260 * max(0.01, p), ACCENT, clamp(p), w=900, shadow=20, stroke=10, stroke_col="#0b1030")
        CH(c, "NOBODY KNOWS YET", W / 2 - 150, 0.255 * H, vis(t, 0.8), 30, bg=CHIP_E, dot=ACCENT)
    c.restore()
    if mode == "hook": kit.hook(c, W, H, t, S)

# ====================================================================== EL NINO LOOK (cream nautical chart)
PAPER, PAPER2, INK, SEA, LAND = "#f3ead7", "#e8dcc2", "#1d2b45", "#cfe2e6", "#e6d6b4"
WARM, HOTR, COOL, WIND = "#f08a3c", "#d9412b", "#2f7fa8", "#1f8f86"
CHIP_N = "#1d2b45"
SX = 5.4; PX0, PY0 = 27, int(0.335 * 1920)
HALF = [((100, -30, 180, 32), (PX0, PY0, int(80 * SX), int(62 * SX))),
        ((-180, -30, -70, 32), (PX0 + int(80 * SX), PY0, int(110 * SX), int(62 * SX)))]
PW, PH = int(80 * SX) + int(110 * SX), int(62 * SX)

def TI(c, s, x, y, size, colr=INK, a=1.0, w=900, maxw=980, align="c"):
    """ink text for the light chart look (no dark outline)."""
    if a <= 0.003: return
    size = max(size, 26) * 1.2; maxw = min(maxw * 1.2, 1000)
    if align == "c": maxw = min(maxw, 2 * min(x, 1080 - x) - 30)
    elif align == "l": maxw = min(maxw, 1080 - x - 30)
    sz = fit(s, maxw, size, w)
    text(c, s, x, y, sz, colr, clamp(a), w=w, align=align)

def _nbg(cc, W, H):
    fill_bg(cc, W, H, PAPER, PAPER2)
    for i in range(0, W, 60): line(cc, i, 0, i, H, "#c8b896", 1, 0.35)
    for j in range(0, H, 60): line(cc, 0, j, W, j, "#c8b896", 1, 0.35)
    rng = random.Random(1950)
    for _ in range(900):  # paper fibres
        x, y = rng.random() * W, rng.random() * H
        circle(cc, x, y, rng.uniform(0.6, 1.8), "#8a7550", rng.uniform(0.04, 0.1))
    cc.drawPaint(paint(shader=rad(W / 2, H * 0.42, H * 0.7, [(0, "#000000", 0), (1, "#5a4020", 0.25)])))
    rect(cc, 0, 0, W, 0.228 * H, INK); rect(cc, 0, 0.598 * H, W, 0.402 * H, INK)
    for yy in (0.228 * H + 8, 0.598 * H - 8): line(cc, 0, yy, W, yy, INK, 3, 0.8)
    rng2 = random.Random(7)
    for _ in range(140):
        circle(cc, rng2.random() * W, 0.6 * H + rng2.random() * 0.4 * H, rng2.uniform(1, 2.5), "#8fb3d9", rng2.uniform(0.05, 0.2))

def bg_nino(c, W, H, t, S=None):
    c.drawImage(cached(W, H, "nbg", _nbg), 0, 0)

def pxy(lon, lat):
    Lg = lon if lon >= 100 else lon + 360
    return PX0 + (Lg - 100) * SX, PY0 + (32 - lat) * SX

def pac_map(c, layer=None, a=1.0, labels=True):
    with Layer(c, a):
        c.save(); c.clipRect(skia.Rect.MakeXYWH(PX0, PY0, PW, PH))
        rect(c, PX0, PY0, PW, PH, SEA)
        if layer: layer(c)
        for bbox, r in HALF:
            pth = geo.land_path(bbox, r)
            c.drawPath(pth, paint(LAND)); c.drawPath(pth, paint(INK, 0.7, stroke=2))
        y0 = pxy(180, 0)[1]
        line(c, PX0, y0, PX0 + PW, y0, INK, 2, 0.45, dash=([10, 8], 0))
        c.restore()
        rect(c, PX0, PY0, PW, PH, INK, 0.9, stroke=4)
        if labels:
            TI(c, "EQUATOR", PX0 + 12, y0 - 20, 18, INK, 0.6, w=800, align="l", maxw=200)
            for lon, lat, s, al in [(132, -24, "AUSTRALIA", "c"), (110, 12, "ASIA", "c"), (-100, 22, "MEXICO", "c"), (-74, -12, "PERU", "r")]:
                x, y = pxy(lon, lat)
                TI(c, s, x, y, 20, INK, 0.85, w=800, align=al, maxw=260)

def warm_blob(c, lon, lat, rl, rt, colr, a):
    x, y = pxy(lon, lat)
    oval(c, x, y, rl * SX, rt * SX, colr, a, blur=rt * SX * 0.5)

def trades(c, t, a, strength=1.0):
    if a <= 0.003: return
    for row, lat in enumerate((7, -7)):
        for k in range(6):
            q = (t * 0.35 * strength + k / 6 + row * 0.08) % 1
            lon = lerp(-85, 150, q)
            x, y = pxy(lon, lat)
            ln = 60 * strength
            arrow(c, x + ln / 2, y, x - ln / 2, y, WIND, 7, a * math.sin(q * math.pi), head=24)

def ex9_nino(c, W, H, t, S):
    o = S.opts; mode = o.get("mode"); L = L_(S); d = S.dur
    bg_nino(c, W, H, t)
    c.save(); band_clip(c, W, H)
    if mode == "hook":
        pulse = 0.5 + 0.5 * math.sin(t * 4)
        def lay(cc):
            for k, lon in enumerate(range(165, 285, 12)):
                warm_blob(cc, lon, 0, 14, 7 + 1.5 * pulse, HOTR if k > 3 else WARM, 0.55)
        pac_map(c, lay)
        months = ["DEC", "JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV"]
        m = months[int(t * 4) % 12]
        rrect(c, 820, 0.535 * H - 50, 200, 100, 18, INK, 0.95)
        TI(c, m, 920, 0.535 * H, 48, "#ffffff", 1, maxw=180)
        TI(c, "TROPICAL PACIFIC", 320, 0.535 * H, 34, INK, vis(t, 0.5), maxw=560)
    elif mode == "record":
        t2 = L(0, 0.55)
        x0, x1, y = 90, 990, 0.33 * H
        line(c, x0, y, x0 + (x1 - x0) * eout(prog(t, 0.1, 1.2)), y, INK, 6)
        for yr in (1950, 1975, 2000, 2026):
            x = lerp(x0, x1, (yr - 1950) / 76); v = vis(t, 0.3 + (yr - 1950) / 76)
            line(c, x, y - 18, x, y + 18, INK, 5, v)
            TI(c, str(yr), x, y + 50, 26, INK, v, maxw=200)
        TI(c, "MODERN RECORDS", W / 2, y - 60, 30, INK, vis(t, 0.4), maxw=700)
        mp = eback(prog(t, 1.4, 0.5))
        if mp > 0:
            mx = x1
            circle(c, mx - 40, y - 5, 46 * mp, HOTR, 1)
            TI(c, "#1", mx - 40, y - 5, 34 * mp, "#ffffff", 1, maxw=90)
        stamp(c, "STRONGEST SINCE 1950", W / 2, 0.42 * H, prog(t, L(0, 0.6), 0.35), 0.62, color=HOTR, size=80, rot=-4)
        tv = vis(t, L(0, 0.72))
        if tv > 0:
            with Layer(c, tv):
                thermometer(c, 150, 0.51 * H, 150, 18, tmax=20, tmin=-5, label=False)
                TI(c, "+3.6 °C FORECAST, DEC–FEB", 610, 0.495 * H, 34, HOTR, 1, maxw=760)
                TI(c, "SEA SURFACE, CENTRAL & EAST EQUATORIAL PACIFIC", 610, 0.535 * H, 20, INK, 1, w=800, maxw=760)
    elif mode == "normal":
        t2 = L(0, 0.36)
        a1 = 1 - xfade(t, t2, 0.4)
        if a1 > 0.003:
            with Layer(c, a1):
                months = [("DEC", "2026"), ("JAN", "2027"), ("FEB", "2027"), ("MAR", "2027")]
                for k, (m, yv) in enumerate(months):
                    x = 180 + k * 240; y = 0.38 * H
                    on = prog(t, 0.2 + k * 0.35, 0.3)
                    rrect(c, x - 100, y - 110, 200, 220, 20, mix("#fffaf0", "#f6c9a8", on), 1)
                    rrect(c, x - 100, y - 110, 200, 220, 20, INK, 1, stroke=4)
                    rect(c, x - 100, y - 110, 200, 54, HOTR if on > 0.5 else INK, 1)
                    TI(c, yv, x, y - 83, 24, "#ffffff", 1, maxw=170)
                    TI(c, m, x, y + 20, 52, INK, 1, maxw=180)
                TI(c, "≈100% CHANCE IT LASTS THROUGH MARCH (WMO)", W / 2, 0.52 * H, 28, HOTR, vis(t, 1.4), maxw=980)
        a2 = xfade(t, t2, 0.4)
        if a2 > 0.003:
            with Layer(c, a2):
                def lay(cc):
                    for lon in range(110, 175, 10): warm_blob(cc, lon, 0, 14, 10, WARM, 0.55)
                    for lon in range(230, 285, 10): warm_blob(cc, lon, -2, 12, 5, COOL, 0.45)
                pac_map(c, lay)
                trades(c, t, 1.0)
                TI(c, "NORMAL YEAR: TRADE WINDS BLOW WEST", W / 2, 0.29 * H, 30, INK, 1, maxw=980)
                x, y = pxy(158, 19)
                TI(c, "WARM WATER PILES UP", x, y, 24, HOTR, vis(t, t2 + 1.0), maxw=420)
                x, y = pxy(-110, -9)
                TI(c, "COOLER", x, y + 40, 24, COOL, vis(t, t2 + 1.4), maxw=300)
    elif mode == "kelvin":
        sp = ease(prog(t, 0.2, d - 1.0))
        def lay(cc):
            for k, lon in enumerate(range(120, 175, 10)):
                warm_blob(cc, lon + sp * (95 - k * 6), 0, 14, 8, WARM if k < 3 else HOTR, 0.55)
            for k in range(3):
                q = (t * 0.3 + k / 3) % 1
                x, y = pxy(lerp(160, 278, q), 0)
                oval(cc, x, y, 50, 22, HOTR, 0.7 * math.sin(q * math.pi), stroke=5)
        pac_map(c, lay)
        trades(c, t, 1 - 0.75 * ease(prog(t, 0.2, 1.5)), strength=lerp(1, 0.4, ease(prog(t, 0.2, 1.5))))
        TI(c, "TRADE WINDS WEAKEN → WARM WATER MOVES EAST", W / 2, 0.29 * H, 28, INK, 1, maxw=980)
        # cross-section strip: warm layer over cold, a bulge travelling east
        y0, y1 = PY0 + PH + 30, int(0.585 * H) - 6
        kv = vis(t, L(0, 0.45))
        if kv > 0:
            with Layer(c, kv):
                rect(c, PX0, y0, PW, y1 - y0, "#2a5a7a")
                q = (t * 0.22) % 1; bx = PX0 + PW * q
                pts = [(PX0, y0)]
                for i in range(61):
                    x = PX0 + PW * i / 60
                    pts.append((x, y0 + 30 + 45 * math.exp(-((x - bx) / 110) ** 2)))
                pts.append((PX0 + PW, y0))
                c.drawPath(poly(pts), paint(WARM, 0.95))
                rect(c, PX0, y0, PW, y1 - y0, INK, 1, stroke=3)
                TI(c, "KELVIN WAVE", bx, y0 + 30, 22, "#ffffff", 1, maxw=260)
                TI(c, "COLD DEEP WATER", PX0 + PW - 20, y1 - 26, 18, "#d8eef5", 1, w=800, align="r", maxw=300)
    elif mode == "swot":
        bbox = (-122, 8, -82, 32)
        r = geo.map_rect(bbox, W / 2, 0.415 * H, width=900)
        geo.draw_map(c, bbox, r, land=LAND, sea=SEA, outline=INK, outline_w=2.5)
        rect(c, r[0], r[1], r[2], r[3], INK, 0.9, stroke=4)
        coast = [(-91.8, 13.2), (-94.2, 15.4), (-96.4, 15.0), (-98.8, 15.6), (-101.4, 16.9), (-103.9, 18.2), (-105.6, 19.6),
                 (-106.2, 21.2), (-107.6, 23.0), (-109.6, 21.9), (-111.5, 23.6), (-113.0, 25.3), (-114.8, 27.4), (-116.4, 29.8), (-117.6, 32.2)]
        def at(f):
            f = clamp(f) * (len(coast) - 1); i = min(int(f), len(coast) - 2); u = f - i
            lo = lerp(coast[i][0], coast[i + 1][0], u); la = lerp(coast[i][1], coast[i + 1][1], u)
            return geo.lonlat_xy(lo - 0.7, la - 0.6, bbox, r)
        pv = vis(t, 1.2)
        c.save(); c.clipRect(skia.Rect.MakeXYWH(*r))
        for k in range(3):
            q = (t * 0.16 + k / 3) % 1
            x, y = at(q)
            circle(c, x, y, 46, HOTR, 0.45 * pv * math.sin(q * math.pi), blur=14)
            circle(c, x, y, 26, WARM, 0.8 * pv * math.sin(q * math.pi))
        # satellite pass with swath
        sq = (t * 0.12) % 1
        sx, sy = lerp(r[0] + 80, r[0] + r[2] - 80, sq), r[1] + 70
        rect(c, sx - 70, r[1], 140, r[3], "#ffffff", 0.18)
        c.restore()
        rect(c, sx - 18, sy - 14, 36, 28, "#f4f1ea", 1); rect(c, sx - 18, sy - 14, 36, 28, INK, 1, stroke=2)
        for s_ in (-1, 1): rect(c, sx + s_ * 26 - (40 if s_ < 0 else 0), sy - 10, 40, 20, "#2f5fa8", 1)
        TI(c, "SWOT", sx, sy - 42, 24, INK, 1, maxw=200)
        TI(c, "MEXICO", *geo.lonlat_xy(-101.5, 21.5, bbox, r), 30, INK, 0.9, maxw=300)
        TI(c, "PACIFIC", *geo.lonlat_xy(-114, 20, bbox, r), 30, COOL, 0.8, maxw=300)
        # tide ruler (schematic)
        gx, gy = r[0] + 120, r[1] + r[3] - 140
        gv = vis(t, L(0, 0.55))
        if gv > 0:
            with Layer(c, gv):
                rrect(c, gx - 70, gy - 110, 140, 220, 16, "#fffaf0", 0.95); rrect(c, gx - 70, gy - 110, 140, 220, 16, INK, 1, stroke=3)
                lv = 30 * eout(prog(t, L(0, 0.6), 1.2))
                rect(c, gx - 60, gy + 60 - lv * 3, 120, 40 + lv * 3, "#4aa3d6", 0.8)
                line(c, gx - 60, gy + 60, gx + 60, gy + 60, INK, 3, 1, dash=([8, 6], 0))
                TI(c, f"+{int(lv)} CM", gx, gy - 75, 30, HOTR, 1, maxw=130)
        TI(c, "SEA LEVEL ROSE ≈30 CM BY LATE SUMMER", W / 2, r[1] - 28, 24, INK, vis(t, L(0, 0.8)), maxw=980)
    elif mode == "forever":
        t2 = L(0, 0.27); t3 = L(0, 0.52)
        a1 = 1 - xfade(t, t3, 0.4)
        if a1 > 0.003:
            with Layer(c, a1):
                cx, cy, R = 300, 0.40 * H, 160
                circle(c, cx, cy, R, INK, 0.15, stroke=34)
                fr_ = 0.75 + 0.25 * ease(prog(t, 0.3, 1.2)) if t < t2 else 1.0
                pth = skia.Path(); pth.addArc(skia.Rect.MakeLTRB(cx - R, cy - R, cx + R, cy + R), -90, 360 * fr_ * ease(prog(t, 0.2, 1.4)))
                c.drawPath(pth, paint(WARM, 1, stroke=34, cap="butt"))
                for m in range(12):
                    ang = math.radians(-90 + 30 * m)
                    line(c, cx + math.cos(ang) * (R - 26), cy + math.sin(ang) * (R - 26), cx + math.cos(ang) * (R + 26), cy + math.sin(ang) * (R + 26), PAPER, 4)
                TI(c, "USUALLY", cx, cy - 30, 26, INK, 1, maxw=260)
                TI(c, "9–12", cx, cy + 15, 52, INK, 1, maxw=260)
                TI(c, "MONTHS", cx, cy + 62, 24, INK, 1, maxw=260)
                lv = vis(t, t2)
                if lv > 0:
                    lemniscate(c, 780, 0.40 * H, 210, prog(t, t2, 1.6), HOTR, 26, lv)
                    TI(c, "NEVER ENDING?", 780, 0.53 * H, 34, HOTR, vis(t, t2 + 0.8), maxw=480)
        a2 = xfade(t, t3, 0.4)
        if a2 > 0.003:
            with Layer(c, a2):
                def lay(cc):
                    for k, lon in enumerate(range(165, 285, 12)): warm_blob(cc, lon, 0, 14, 7, HOTR if k > 3 else WARM, 0.5)
                pac_map(c, lay, labels=False)
                TI(c, "A TYPICAL EL NIÑO PATTERN (NOAA)", W / 2, 0.29 * H, 28, INK, 1, maxw=980)
                # rain over Peru / Ecuador
                rp = eback(prog(t, L(0, 0.62), 0.5))
                if rp > 0:
                    x, y = pxy(-82, -2)
                    c.save(); c.translate(x - 20, y - 40); c.scale(max(0.01, rp), max(0.01, rp))
                    cloud(c, 0, 0, 1.1, "#5a6b85", 1)
                    for k in range(5):
                        q = (t * 1.5 + k / 5) % 1
                        line(c, -40 + k * 20, 30 + q * 50, -46 + k * 20, 48 + q * 50, "#2f6fd6", 5, 1 - q)
                    c.restore()
                    TI(c, "HEAVY RAIN", *pxy(-100, -14), 26, "#2f6fd6", clamp(rp), maxw=300)
                    TI(c, "PERU & ECUADOR", *pxy(-100, -22), 22, INK, clamp(rp), w=800, maxw=320)
                # drought over Indonesia & Australia
                for k, (lon, lat, fr) in enumerate([(116, -2, 0.82), (135, -22, 0.9)]):
                    dp = eback(prog(t, L(0, fr), 0.5))
                    if dp <= 0: continue
                    x, y = pxy(lon, lat)
                    circle(c, x, y, 38 * dp, "#f2b134", 1)
                    for j in range(8):
                        ang = math.radians(45 * j + t * 30)
                        line(c, x + math.cos(ang) * 48 * dp, y + math.sin(ang) * 48 * dp, x + math.cos(ang) * 64 * dp, y + math.sin(ang) * 64 * dp, "#f2b134", 6, 1)
                for (lo_, la_, ww) in [(182, -12, 260), (182, -20, 360)]:
                    xx, yy = pxy(lo_, la_); rrect(c, xx - ww / 2, yy - 20, ww, 40, 20, PAPER, 0.9 * vis(t, L(0, 0.86)))
                TI(c, "DROUGHT RISK", *pxy(182, -12), 26, "#b0741a", vis(t, L(0, 0.86)), maxw=300)
                TI(c, "INDONESIA & AUSTRALIA", *pxy(182, -20), 22, INK, vis(t, L(0, 0.86)), w=800, maxw=360)
    elif mode == "pliocene":
        t2 = L(0, 0.68)
        a1 = 1 - xfade(t, t2, 0.4)
        if a1 > 0.003:
            with Layer(c, a1):
                def lay(cc):
                    for lon in range(110, 285, 12): warm_blob(cc, lon, 0, 16, 9, WARM, 0.45)
                pac_map(c, lay, labels=False)
                TI(c, "THE OLD IDEA: A PERMANENT EL NIÑO", W / 2, 0.29 * H, 28, INK, 1, maxw=980)
                y = PY0 + PH + 70
                line(c, 120, y, 960, y, INK, 5)
                q = ease(prog(t, 0.2, 1.6))
                mx = lerp(940, 160, q)
                circle(c, mx, y, 18, HOTR); TI(c, "NOW", 960, y + 40, 22, INK, 1, maxw=150)
                TI(c, f"≈{q * 3:.1f} MILLION YEARS AGO" if q < 0.99 else "≈3 MILLION YEARS AGO", mx + (60 if mx < 540 else -60), y - 40, 26, HOTR, 1,
                   align="l" if mx < 540 else "r", maxw=440)
                TI(c, "PLIOCENE", 160, y + 40, 22, INK, vis(t, 1.6), maxw=200)
        a2 = xfade(t, t2, 0.4)
        if a2 > 0.003:
            with Layer(c, a2):
                TI(c, "WEST vs EAST PACIFIC WARMTH", W / 2, 0.27 * H, 30, INK, 1, maxw=980)
                for k, (lab, hw, he) in enumerate([("TODAY (NORMAL YEAR)", 300, 180), ("PLIOCENE (NEWER STUDIES)", 300, 235)]):
                    bx = 290 + k * 500; by = 0.52 * H
                    g = ease(prog(t, t2 + 0.2 + k * 0.6, 0.6))
                    rrect(c, bx - 150, by - hw * g, 120, hw * g, 12, HOTR, 1)
                    rrect(c, bx + 30, by - he * g, 120, he * g, 12, WARM if k else COOL, 1)
                    TI(c, "W", bx - 90, by + 26, 24, INK, 1, maxw=60); TI(c, "E", bx + 90, by + 26, 24, INK, 1, maxw=60)
                    TI(c, lab, bx, by + 66, 22, INK, g, w=800, maxw=470)
                    if g > 0.9:
                        line(c, bx - 20, by - hw, bx + 160, by - hw, INK, 3, 1, dash=([6, 6], 0))
                        arrow(c, bx + 170, by - hw, bx + 170, by - he, INK, 4, 1, head=16)
                TI(c, "SMALLER GAP, NOT GONE · SCHEMATIC", W / 2, 0.315 * H, 22, INK, vis(t, t2 + 1.6), w=800, maxw=900)
    c.restore()
    if mode == "hook": kit.hook(c, W, H, t, S)

# ====================================================================== BENNU LOOK (lab HUD, phosphor lime)
B_T, B_B = "#070806", "#141a10"
LIME, PORG, OXY, CARB, HYD = "#c8ff4d", "#ff9f1c", "#ff6b5b", "#cfd5c8", "#ffffff"
CHIP_B = "#1d2414"

def _bbg(cc, W, H):
    fill_bg(cc, W, H, B_T, B_B)
    r = 34
    for row in range(int(H / (r * 1.5)) + 2):
        for col in range(int(W / (r * 1.73)) + 2):
            x = col * r * 1.73 + (r * 0.865 if row % 2 else 0); y = row * r * 1.5
            pts = [(x + r * math.cos(math.radians(60 * k + 30)), y + r * math.sin(math.radians(60 * k + 30))) for k in range(6)]
            cc.drawPath(poly(pts), paint(LIME, 0.045, stroke=1.2))
    cc.drawPaint(paint(shader=rad(W / 2, H * 0.4, H * 0.45, [(0, "#2a3a10", 0.35), (1, "#000000", 0)])))
    for (x, y, sx, sy) in [(40, 0.225 * H, 1, 1), (W - 40, 0.225 * H, -1, 1), (40, 0.575 * H, 1, -1), (W - 40, 0.575 * H, -1, -1)]:
        line(cc, x, y, x + sx * 70, y, LIME, 4, 0.5); line(cc, x, y, x, y + sy * 70, LIME, 4, 0.5)

def bg_bennu(c, W, H, t, S=None):
    c.drawImage(cached(W, H, "bbg", _bbg), 0, 0)

def bennu(c, x, y, R, rot=0.0, a=1.0, seed=901):
    if a <= 0.003: return
    Rq = max(12, int(R) // 12 * 12)
    img = k6.rock_img(Rq, seed, 0.9, 0.22, light="#6e6862", dark="#151311")
    blit(c, img, x, y, R / Rq, a, rot)

def atom(c, x, y, r, colr, lab=None, a=1.0):
    if a <= 0.003: return
    c.drawCircle(x, y, r, paint(shader=rad(x - r * 0.35, y - r * 0.35, r * 1.4, [(0, mix(colr, "#ffffff", 0.55), a), (0.6, colr, a), (1, mix(colr, "#000000", 0.4), a)])))
    if lab: text(c, lab, x, y, r * 0.9, "#0b0c0a" if colr != CARB or True else "#ffffff", a, w=900)

def bondl(c, x0, y0, x1, y1, a=1.0, w=10):
    line(c, x0, y0, x1, y1, "#e8eee0", w, a)

def phosphate(c, x, y, s, a=1.0, ester=0.0, chain=1):
    """P with four O; ester (0..1) slides a carbon group onto the left O."""
    os_ = [(-1.0, 0.0), (0.0, -1.0), (1.0, 0.0), (0.0, 1.0)]
    for dx, dy in os_: bondl(c, x, y, x + dx * s, y + dy * s, a, s * 0.12)
    for k, (dx, dy) in enumerate(os_):
        atom(c, x + dx * s, y + dy * s, s * 0.34, OXY, "O", a)
    atom(c, x, y, s * 0.46, PORG, "P", a)
    if ester > 0:
        ox = x - s
        cx_ = lerp(ox - s * 2.2, ox - s * 0.95, eout(ester))
        if ester > 0.85: bondl(c, ox - s * 0.34, y, cx_ + s * 0.3, y, a, s * 0.12)
        for j in range(chain):
            cxx = cx_ - j * s * 0.95
            if j: bondl(c, cxx, y, cxx + s * 0.95, y, a, s * 0.12)
            for hy in (-1, 1):
                bondl(c, cxx, y, cxx - s * 0.2, y + hy * s * 0.55, a, s * 0.07)
                atom(c, cxx - s * 0.2, y + hy * s * 0.55, s * 0.17, HYD, None, a)
            atom(c, cxx, y, s * 0.34, CARB, "C", a)

def dna_strip(c, x0, x1, y, amp, t, a=1.0, hi=1.0):
    n = 14
    for k in range(n):
        x = lerp(x0, x1, (k + 0.5) / n); ph = k * 0.55 + t * 0.8
        ya, yb = y - amp * math.cos(ph), y + amp * math.cos(ph)
        line(c, x, ya, x, yb, ["#5fb3ff", "#ff7aa8", "#ffd34d", "#9b8cff"][k % 4], 10, 0.75 * a)
    for sgn in (-1, 1):
        pts = []
        for i in range(81):
            x = lerp(x0, x1, i / 80); ph = (i / 80 * n - 0.5) * 0.55 + t * 0.8
            pts.append((x, y + sgn * amp * math.cos(ph)))
        c.drawPath(poly(pts, close=False), paint("#e8eee0", 0.8 * a, stroke=6))
        for k in range(n):
            x = lerp(x0, x1, (k + 0.5) / n); ph = k * 0.55 + t * 0.8
            yy = y + sgn * amp * math.cos(ph)
            if k % 2 == 0:
                circle(c, x, yy, 24, LIME, a * hi, blur=8 * hi)
                atom(c, x, yy, 17, LIME, "P", a)
            else:
                pent = [(x + 16 * math.cos(math.radians(72 * j - 90)), yy + 16 * math.sin(math.radians(72 * j - 90))) for j in range(5)]
                c.drawPath(poly(pent), paint("#d9c9a3", a))

def capsule(c, x, y, s, a=1.0, chute=1.0, t=0.0):
    if chute > 0:
        cy_ = y - s * 3.2
        sw = 3 * math.sin(t * 2)
        c.save(); c.translate(x, cy_); c.rotate(sw)
        for k in range(6):
            p = skia.Path(); a0 = 180 + k * 30
            p.moveTo(0, 0); p.arcTo(skia.Rect.MakeLTRB(-s * 2, -s * 1.3, s * 2, s * 1.3), a0, 30, False); p.close()
            c.drawPath(p, paint(PORG if k % 2 == 0 else "#f4efe4", a * chute))
        for k in range(5):
            line(c, -s * 2 + k * s, 0, 0, s * 3.0, "#cfd5c8", 2, 0.7 * a * chute)
        c.restore()
    c.drawPath(poly([(x - s * 0.5, y - s * 0.3), (x + s * 0.5, y - s * 0.3), (x + s * 0.85, y + s * 0.35), (x - s * 0.85, y + s * 0.35)]), paint("#d8d2c4", a))
    oval(c, x, y + s * 0.38, s * 0.88, s * 0.18, "#5a4a3a", a)

def ex9_bennu(c, W, H, t, S):
    o = S.opts; mode = o.get("mode"); L = L_(S); d = S.dur
    bg_bennu(c, W, H, t)
    c.save(); band_clip(c, W, H)
    if mode == "hook":
        bennu(c, W / 2, 0.41 * H, 210, rot=t * 8)
        for k in range(7):
            q = (t * 0.45 + k / 7) % 1
            ang = k * 0.9 + 0.3
            r_ = 230 + q * 220
            x, y = W / 2 + math.cos(ang) * r_, 0.41 * H + math.sin(ang) * r_ * 0.6
            mp = math.sin(q * math.pi) * vis(t, 0.5)
            circle(c, x, y, 26, LIME, 0.35 * mp, blur=10)
            molecule_icon(c, x, y, 34, LIME, mp)
        CH(c, "ASTEROID BENNU", W / 2, 0.565 * H, vis(t, 1.2), 28, bg=CHIP_B, dot=LIME)
    elif mode == "sample":
        t2 = L(0, 0.5)
        a1 = 1 - xfade(t, t2, 0.4)
        if a1 > 0.003:
            with Layer(c, a1):
                gy = 0.53 * H
                rect(c, 0, gy, W, 0.06 * H, "#3a2f24")
                for k in range(5): hills(c, W, gy - 4, 30, "#4a3c2c", 30 + k, a=0.6)
                q = eout(prog(t, 0.1, max(0.5, t2 - 0.6)))
                capsule(c, W / 2 + 60 * (1 - q), lerp(0.28 * H, gy - 28, q), 52, chute=1.0, t=t)
                TX(c, "UTAH DESERT · 24 SEPT 2023", W / 2, 0.255 * H, 30, "#ffffff", vis(t, 0.5), w=800, maxw=900)
        a2 = xfade(t, t2, 0.4)
        if a2 > 0.003:
            with Layer(c, a2):
                bennu(c, 230, 0.36 * H, 120, rot=t * 6)
                arrow(c, 380, 0.36 * H, 520, 0.39 * H, LIME, 8, vis(t, t2 + 0.2))
                # dish of dark grains
                dx, dy = 760, 0.42 * H
                oval(c, dx, dy + 40, 230, 60, "#cfd5c8", 0.9)
                oval(c, dx, dy + 30, 210, 50, "#2a2a28", 1)
                rng = random.Random(4)
                for _ in range(int(160 * eout(prog(t, t2 + 0.3, 1.2)))):
                    gx_ = dx + rng.uniform(-190, 190); gy_ = dy + 30 + rng.uniform(-40, 30)
                    if ((gx_ - dx) / 200) ** 2 + ((gy_ - dy - 30) / 46) ** 2 < 1:
                        circle(c, gx_, gy_ - rng.uniform(0, 20), rng.uniform(3, 9), rng.choice(["#3a3633", "#55504a", "#1c1a18"]))
                TX(c, "≈120 GRAMS", dx, 0.51 * H, 54, LIME, vis(t, t2 + 0.8), maxw=480)
                TX(c, "BROUGHT HOME", 230, 0.47 * H, 28, "#ffffff", vis(t, t2 + 0.5), w=800, maxw=380)
    elif mode == "lab":
        t2 = L(0, 0.45)
        cx, cy, R = 330 if t > t2 else W / 2, 0.40 * H, 230
        cx = lerp(W / 2, 330, ease(prog(t, t2, 0.6)))
        c.save(); pth = skia.Path(); pth.addCircle(cx, cy, R); c.clipPath(pth, doAntiAlias=True)
        rect(c, cx - R, cy - R, 2 * R, 2 * R, "#1a1c16")
        rng = random.Random(77)
        for _ in range(26):
            bennu(c, cx + rng.uniform(-R, R), cy + rng.uniform(-R, R), rng.uniform(24, 60), rot=rng.uniform(0, 360), seed=rng.choice([903, 904, 905]))
        sy = cy - R + (t * 220) % (2 * R)
        rect(c, cx - R, sy - 3, 2 * R, 6, LIME, 0.7)
        rect(c, cx - R, sy - 40, 2 * R, 40, LIME, 0.08)
        c.restore()
        circle(c, cx, cy, R, LIME, 0.8, stroke=6)
        line(c, cx - R, cy, cx + R, cy, LIME, 2, 0.35); line(c, cx, cy - R, cx, cy + R, LIME, 2, 0.35)
        hp = vis(t, 1.0)
        if hp > 0:
            px_, py_ = cx + 70, cy - 50
            circle(c, px_, py_, 30 + 8 * math.sin(t * 6), LIME, hp, stroke=5)
            circle(c, px_, py_, 10, LIME, hp)
        pv = eback(prog(t, t2 + 0.2, 0.5))
        if pv > 0:
            c.save(); c.translate(800, 0.40 * H); c.rotate(4); c.scale(max(0.01, pv), max(0.01, pv))
            rrect(c, -190, -240, 380, 480, 14, "#f4f1ea", 1)
            text(c, "Nature", -150, -185, 52, "#1a1a1a", 1, w=800, fam="Inter", align="l")
            text(c, "2 DEC 2026", -150, -128, 28, "#5a5a5a", 1, w=700, fam="Inter", align="l")
            for k in range(7): rect(c, -150, -80 + k * 38, 300 - (k % 3) * 40, 14, "#9a9a9a", 0.8)
            rrect(c, -150, 190 - 30, 300, 50, 25, "#2a3a10", 1)
            text(c, "BENNU SAMPLES", 0, 185, 24, LIME, 1, w=800, fam="Inter")
            c.restore()
        CH(c, "JAMSTEC-LED TEAM", 330, 0.565 * H, vis(t, L(0, 0.35)), 26, bg=CHIP_B, dot=LIME)
    elif mode == "bond":
        t2 = L(0, 0.48); t3 = L(1, 0.0) - 0.2
        a1 = 1 - xfade(t, t2, 0.4)
        if a1 > 0.003:
            with Layer(c, a1):
                phosphate(c, 640, 0.39 * H, 110, ester=prog(t, 0.6, 0.8))
                TX(c, "PHOSPHATE", 640, 0.255 * H, 34, PORG, vis(t, 0.2), maxw=500)
                TX(c, "+ CARBON", 220, 0.30 * H, 34, CARB, vis(t, 0.8), maxw=360)
                CH(c, "P–O–C LINK = PHOSPHOESTER", W / 2, 0.545 * H, vis(t, 1.5), 28, bg=CHIP_B, dot=LIME)
        a2 = xfade(t, t2, 0.4) * (1 - xfade(t, t3, 0.4))
        if a2 > 0.003:
            with Layer(c, a2):
                dna_strip(c, 70, 1010, 0.40 * H, 120, t, hi=0.6 + 0.4 * math.sin(t * 4))
                TX(c, "YOUR DNA'S BACKBONE", W / 2, 0.255 * H, 40, "#ffffff", 1, maxw=900)
                CH(c, "PHOSPHATE LINKS IN EVERY STRAND", W / 2, 0.55 * H, vis(t, t2 + 0.8), 26, bg=CHIP_B, dot=LIME)
        a3 = xfade(t, t3, 0.4)
        if a3 > 0.003:
            with Layer(c, a3):
                for k, (nm, ch) in enumerate([("METHYL PHOSPHATE", 1), ("ETHYL PHOSPHATE", 2)]):
                    x = 290 + k * 500; y = 0.37 * H
                    p = eback(prog(t, t3 + 0.2 + k * 0.5, 0.4))
                    if p <= 0: continue
                    c.save(); c.translate(x, y); c.scale(max(0.01, p), max(0.01, p))
                    rrect(c, -230, -170, 460, 340, 30, "#141a10", 0.95); rrect(c, -230, -170, 460, 340, 30, LIME, 0.6, stroke=3)
                    sz_ = 80 if ch == 1 else 70
                    phosphate(c, (0.4 if ch == 1 else 0.88) * sz_, -20, sz_, ester=1.0, chain=ch)
                    c.restore()
                    TX(c, nm, x, y + 140, 26, "#ffffff", clamp(p), w=800, maxw=440)
                TX(c, "TINY AMOUNTS", W / 2, 0.51 * H, 44, LIME, vis(t, t3 + 1.2), maxw=700)
                TX(c, "≈30–200 TRILLIONTHS OF A MOLE PER GRAM", W / 2, 0.553 * H, 22, "#cfd5c8", vis(t, t3 + 1.5), w=800, maxw=960)
    elif mode == "brine":
        t2 = L(0, 0.35); t3 = L(0, 0.72)
        R = 230; cx, cy = W / 2, 0.40 * H
        bennu(c, cx, cy, R, rot=-10, seed=906)
        wet = 1 - ease(prog(t, t2, 1.4))
        rng = random.Random(12)
        c.save(); pth = skia.Path(); pth.addCircle(cx, cy, R * 0.9); c.clipPath(pth, doAntiAlias=True)
        for k in range(9):
            x0, y0 = cx + rng.uniform(-R, R), cy + rng.uniform(-R, R)
            x1, y1 = cx + rng.uniform(-R, R), cy + rng.uniform(-R, R)
            p = skia.Path(); p.moveTo(x0, y0); p.cubicTo((x0 + x1) / 2 + 60, y0, (x0 + x1) / 2 - 60, y1, x1, y1)
            c.drawPath(p, paint("#4aa3ff", 0.85 * wet, stroke=12, blur=2))
            c.drawPath(p, paint("#bfe6ff", 0.6 * wet, stroke=4))
        c.restore()
        TX(c, "SALTY WATER IN THE PARENT ASTEROID", W / 2, 0.255 * H, 30, "#bfe6ff", vis(t, 0.2, t2 + 0.6), w=800, maxw=960)
        if t > t2:
            for k in range(8):  # vapour wisps
                q = (t * 0.6 + k / 8) % 1
                x = cx - 200 + k * 57; y = cy - R - q * 120
                circle(c, x, y, 14 + q * 20, "#d8eef5", 0.35 * (1 - q) * vis(t, t2) * (1 - ease(prog(t, t3, 1))))
            TX(c, "DRYING OUT", W / 2, 0.255 * H, 34, "#ffffff", vis(t, t2 + 0.6), maxw=700)
            rng = random.Random(3)
            for k in range(14):
                cp = eback(prog(t, t2 + 0.6 + k * 0.08, 0.3))
                if cp <= 0: continue
                ang = rng.random() * 6.28; dd = rng.random() ** 0.6 * R * 0.75
                x, y = cx + math.cos(ang) * dd, cy + math.sin(ang) * dd
                c.save(); c.translate(x, y); c.rotate(rng.uniform(0, 90)); s_ = 16 * cp
                rect(c, -s_, -s_, 2 * s_, 2 * s_, "#f4f7f0", 0.95); c.restore()
                if k % 3 == 0: circle(c, x + 24, y - 18, 10 * cp, LIME, 1, blur=3)
        stamp(c, "NO LIFE NEEDED", W / 2, 0.545 * H, prog(t, t3, 0.35), 0.62, color=LIME, size=80, rot=-4)
    elif mode == "shelf":
        items = [(0.18, "AMINO ACIDS", "amino"), (0.42, "ALL 5 DNA/RNA BASES", "base"), (0.85, "SUGARS", "sugar"), (0.95, "PHOSPHOESTERS · NEW", "p")]
        for k, (fr, lab, kind) in enumerate(items):
            x = 290 + (k % 2) * 500; y = 0.315 * H + (k // 2) * 0.14 * H
            p = eback(prog(t, (L(0, fr) - 0.3) if kind != "p" else max(1.0, L(0, fr) - 0.3), 0.4))
            if p <= 0: continue
            c.save(); c.translate(x, y); c.scale(max(0.01, p), max(0.01, p))
            hi = kind == "p"
            rrect(c, -230, -118, 460, 236, 30, "#1d2414" if not hi else "#2a3a10", 0.96)
            rrect(c, -230, -118, 460, 236, 30, LIME if hi else "#cfd5c8", 0.7 if hi else 0.35, stroke=4)
            iy = -30
            if kind == "amino":
                pts = [(-90, iy), (-30, iy - 30), (30, iy), (90, iy - 30)]
                for (x0, y0), (x1, y1) in zip(pts, pts[1:]): bondl(c, x0, y0, x1, y1, 1, 8)
                for (px, py), colr, lb in zip(pts, ["#5fb3ff", CARB, CARB, OXY], ["N", "C", "C", "O"]): atom(c, px, py, 24, colr, lb)
            elif kind == "base":
                hexp = [(40 * math.cos(math.radians(60 * j + 30)), iy + 40 * math.sin(math.radians(60 * j + 30))) for j in range(6)]
                c.drawPath(poly(hexp), paint("#9b8cff", 1, stroke=8))
                for j in (0, 2, 4): circle(c, hexp[j][0], hexp[j][1], 10, "#5fb3ff")
            elif kind == "sugar":
                pent = [(42 * math.cos(math.radians(72 * j - 90)), iy + 42 * math.sin(math.radians(72 * j - 90))) for j in range(5)]
                c.drawPath(poly(pent), paint("#d9c9a3", 1, stroke=8)); circle(c, pent[0][0], pent[0][1], 11, OXY)
            else:
                phosphate(c, 30, iy, 40, ester=1.0)
            text(c, lab, 0, 80, 34 if len(lab) < 16 else 28, LIME if hi else "#ffffff", 1, w=900)
            c.restore()
        TX(c, "FOUND IN BENNU SAMPLES (2025–2026)", W / 2, 0.56 * H, 24, "#cfd5c8", vis(t, 0.5), w=800, maxw=900)
    elif mode == "unknown":
        t2 = L(0, 0.27); t3 = L(0, 0.5)
        a1 = 1 - xfade(t, t3, 0.4)
        if a1 > 0.003:
            with Layer(c, a1):
                for k, lab in enumerate(["NO DNA", "NO CELLS"]):
                    x = 290 + k * 500; y = 0.37 * H
                    p = eback(prog(t, 0.1 + k * 0.5, 0.4))
                    if p <= 0: continue
                    if k == 0: dna_strip(c, x - 160, x + 160, y, 70, t, a=0.8, hi=0.0)
                    else:
                        circle(c, x, y, 110, "#7ee081", 0.25); circle(c, x, y, 110, "#7ee081", 0.8, stroke=5); circle(c, x + 20, y - 10, 34, "#7ee081", 0.6)
                    xmark(c, x, y, 120 * p, clamp(p), "#ff5a5a")
                    TX(c, lab, x, y + 160, 40, "#ffffff", clamp(p), maxw=440)
                TX(c, "JUST INGREDIENTS", W / 2, 0.255 * H, 40, LIME, vis(t, t2), maxw=800)
        a2 = xfade(t, t3, 0.4)
        if a2 > 0.003:
            with Layer(c, a2):
                bennu(c, 220, 0.40 * H, 90, rot=t * 10)
                arrow(c, 340, 0.40 * H, 560, 0.40 * H, LIME, 10, vis(t, t3 + 0.3), dash=([18, 12], 0))
                ex, ey = 800, 0.40 * H
                circle(c, ex, ey, 170, "#1d4f7a")
                for k in range(6):
                    circle(c, ex + math.cos(k * 1.7) * 90, ey + math.sin(k * 2.3) * 80, 40 + 10 * (k % 3), "#6a4a35", 0.85)
                circle(c, ex, ey, 170, "#9fd8ff", 0.4, stroke=5)
                TX(c, "EARLY EARTH", ex, ey + 210, 28, "#ffffff", 1, w=800, maxw=360)
                pq = eback(prog(t, t3 + 0.6, 0.5))
                text(c, "?", 450, 0.33 * H, 200 * max(0.01, pq), ACCENT, clamp(pq), w=900, stroke=10, stroke_col="#0b1030")
                CH(c, "DID ROCKS LIKE THIS HELP?", W / 2, 0.255 * H, vis(t, t3 + 0.4), 30, bg=CHIP_B, dot=ACCENT)
    c.restore()
    if mode == "hook": kit.hook(c, W, H, t, S)

# ====================================================================== ICE AGE LOOK (steel-blue glacial twilight)
I_T, I_M, I_B = "#0c1a2e", "#2e4a6e", "#7f9fbf"
SNOW, GLAC, OCHRE, SEA_I, LAND_I, INK_I = "#f4f8fb", "#9ee7ff", "#e8a54b", "#1d3552", "#8e9a80", "#0b1424"
CHIP_I = "#132a44"
ICE_POLY = [(-11, 55.5), (-10.5, 52), (-8, 51.6), (-5.5, 51.6), (-4, 51.4), (-2.5, 52.2), (0.5, 52.8), (2, 53.8), (4, 54.5), (7, 54.2),
            (9.5, 54), (11, 53.3), (13.5, 52.8), (16, 52.6), (19, 52.3), (22, 52.8), (25, 53.5), (28, 54.5), (31, 55.5), (34, 56.5),
            (37, 58), (40, 60), (43, 62.5), (46, 64), (48, 66), (52, 68), (55, 71.5), (40, 72), (30, 72), (20, 72), (10, 69),
            (4, 64.5), (0, 62), (-4, 60), (-8, 58.5), (-11, 57)]
SHELF = [(-7.5, 47.7), (-7.5, 51.9), (-3.0, 52.2), (0.0, 52.4), (1.0, 53.0), (1.0, 54.0), (5.5, 54.0), (5.5, 50.3), (2.0, 49.8),
         (-1.0, 48.6), (-4.5, 47.9)]
FRANCE_SITE = (1.6, 44.4)   # Cuzoul de Vers rock shelter, Quercy (Lot), approx.

def _ibg(cc, W, H):
    cc.drawPaint(paint(shader=lin(0, 0, 0, H, [(0, I_T, 1), (0.42, I_M, 1), (0.75, I_B, 1), (1, "#a9bfd4", 1)])))
    cc.drawPaint(paint(shader=rad(W * 0.75, H * 0.3, H * 0.3, [(0, "#7a6aa8", 0.25), (1, "#000000", 0)])))

def bg_ice(c, W, H, t, S=None, snow=True):
    c.drawImage(cached(W, H, "ibg", _ibg), 0, 0)
    if snow:
        rng = random.Random(23)
        for k in range(70):
            x0 = rng.random() * W; sp = rng.uniform(30, 70); ph = rng.random()
            y = ((ph + t * sp / H) % 1) * H
            circle(c, (x0 + 20 * math.sin(t + k)) % W, y, rng.uniform(1.5, 3.5), "#ffffff", 0.5)

def poly_ll(pts, bbox, r):
    return poly([geo.lonlat_xy(lo, la, bbox, r) for lo, la in pts])

def ice_map(c, bbox, r, t, ice=1.0, shelf=0.0, outline_today=False):
    X, Y, Wd, Hd = r
    c.save(); c.clipRect(skia.Rect.MakeXYWH(X, Y, Wd, Hd))
    rect(c, X, Y, Wd, Hd, SEA_I)
    if shelf > 0: c.drawPath(poly_ll(SHELF, bbox, r), paint("#cdbb93", shelf))
    pth = geo.land_path(bbox, r)
    c.drawPath(pth, paint(LAND_I))
    if outline_today: c.drawPath(pth, paint("#ffffff", 0.9, stroke=3, dash=([10, 7], 0)))
    else: c.drawPath(pth, paint(INK_I, 0.5, stroke=2))
    if ice > 0:
        c.save(); c.clipRect(skia.Rect.MakeXYWH(X, Y, Wd, Hd * ice))
        ip = poly_ll(ICE_POLY, bbox, r)
        c.drawPath(ip, paint(SNOW, 0.93)); c.drawPath(ip, paint(GLAC, 0.9, stroke=4))
        c.restore()
    c.restore()
    rect(c, X, Y, Wd, Hd, "#ffffff", 0.6, stroke=3)

def pin(c, x, y, colr, a=1.0, t=0.0):
    if a <= 0.003: return
    for k in range(2):
        q = (t * 0.7 + k / 2) % 1
        circle(c, x, y, 14 + 40 * q, colr, a * (1 - q), stroke=4)
    circle(c, x, y, 13, colr, a); circle(c, x, y, 13, INK_I, a, stroke=3)

def glacier_land(c, W, H, t, fire=1.0, people=True):
    hy = 0.47 * H
    pts = [(0, hy)]
    rng = random.Random(9)
    for i in range(25):
        pts.append((W * i / 24, hy - 70 - rng.uniform(0, 60)))
    pts += [(W, hy), (W, H), (0, H)]
    c.drawPath(poly(pts), paint(shader=lin(0, hy - 140, 0, hy + 40, [(0, "#ffffff", 1), (1, "#a9cbe6", 1)])))
    for i in range(24):
        x = W * (i + 0.5) / 24
        line(c, x, hy - 90 + 10 * math.sin(i), x + 8, hy - 10, "#7fb6dd", 2, 0.5)
    c.drawPath(poly([(0, 0.5 * H), (W * 0.3, 0.49 * H), (W * 0.7, 0.505 * H), (W, 0.49 * H), (W, H), (0, H)]), paint("#dde8f0"))
    if people:
        fx, fy = 640, 0.545 * H
        circle(c, fx, fy - 20, 90, OCHRE, 0.25 * fire, blur=30)
        for k in range(3):
            fl = 0.7 + 0.3 * math.sin(t * 9 + k)
            c.drawPath(poly([(fx - 22 + k * 22 - 10, fy), (fx - 22 + k * 22, fy - 50 * fl), (fx - 22 + k * 22 + 10, fy)]), paint(OCHRE if k != 1 else "#ffd27a", fire))
        for k, (x, h) in enumerate([(470, 130), (540, 110), (780, 135), (850, 118)]):
            silhouette(c, x, 0.55 * H, h, "#1a2438", 1)

def ex9_ice(c, W, H, t, S):
    o = S.opts; mode = o.get("mode"); L = L_(S); d = S.dur
    bg_ice(c, W, H, t, snow=mode in ("hook", "dna", "sea", "unknown"))
    c.save(); band_clip(c, W, H)
    if mode == "hook":
        z = 1 + 0.05 * t / d
        c.save(); c.translate(W / 2, 0.5 * H); c.scale(z, z); c.translate(-W / 2, -0.5 * H)
        glacier_land(c, W, H, t)
        c.restore()
        CH(c, "≈23,000 YEARS AGO", W / 2, 0.30 * H, vis(t, 1.0), 30, bg=CHIP_I, dot=GLAC)
    elif mode == "dna":
        t2 = L(0, 0.35)
        bbox = (-6, 41, 10, 51.5)
        r = geo.map_rect(bbox, 760, 0.40 * H, width=470)
        mv = vis(t, 0.1)
        with Layer(c, mv):
            ice_map(c, bbox, r, t, ice=0.0)
            x, y = geo.lonlat_xy(*FRANCE_SITE, bbox, r)
            pin(c, x, y, OCHRE, vis(t, 0.6), t)
            TX(c, "SOUTHWESTERN FRANCE", 760, r[1] + r[3] + 40, 26, "#ffffff", vis(t, 0.8), w=800, maxw=460)
        # left: a generic silhouette, then a DNA helix
        a1 = 1 - xfade(t, t2, 0.4)
        if a1 > 0.003:
            with Layer(c, a1):
                circle(c, 270, 0.40 * H, 190, "#0c1a2e", 0.6); circle(c, 270, 0.40 * H, 190, OCHRE, 0.8, stroke=5)
                silhouette(c, 270, 0.40 * H + 150, 300, "#e8d6b8", 1)
                TX(c, "ONE WOMAN", 270, 0.255 * H, 30, OCHRE, vis(t, 0.3), maxw=400)
        a2 = xfade(t, t2, 0.4)
        if a2 > 0.003:
            with Layer(c, a2):
                for i in range(18):
                    y = 0.27 * H + i * 0.0155 * H; ph = i * 0.6 + t * 2
                    xa, xb = 270 + 110 * math.sin(ph), 270 - 110 * math.sin(ph)
                    line(c, xa, y, xb, y, ["#ff9f6b", GLAC, "#ffd27a", "#b9a3ff"][i % 4], 7, 0.9)
                    circle(c, xa, y, 11, "#ffffff"); circle(c, xb, y, 11, "#ffffff", 0.7)
                n_ = int(23000 * eout(prog(t, t2 + 0.2, 1.6)) / 100) * 100
                TX(c, f"≈{n_:,} YEARS AGO", 270, 0.565 * H, 34, ACCENT, vis(t, t2 + 0.2), maxw=480)
    elif mode == "sheets":
        bbox = (-12, 40, 40, 71)
        r = geo.map_rect(bbox, 400, 0.40 * H, height=640)
        ice_map(c, bbox, r, t, ice=ease(prog(t, 0.4, 2.4)))
        x, y = geo.lonlat_xy(*FRANCE_SITE, bbox, r)
        pin(c, x, y, OCHRE, 1, t)
        lx = r[0] + r[2] + 30
        TX(c, "ICE SHEETS", lx, 0.27 * H, 38, SNOW, vis(t, 1.2), align="l", maxw=300)
        TX(c, "(APPROX.)", lx, 0.30 * H, 24, GLAC, vis(t, 1.4), w=800, align="l", maxw=300)
        for k, (lab, fr) in enumerate([("SCANDINAVIA", 0.68), ("BRITAIN &", 0.8), ("IRELAND", 0.8)]):
            TX(c, lab, lx, 0.36 * H + k * 0.03 * H + (0.02 * H if k else 0), 26, "#ffffff", vis(t, L(0, fr)), w=800, align="l", maxw=300)
        TX(c, "HER HOME", x + 6, y + 46, 26, OCHRE, vis(t, 0.6), w=900, maxw=300)
    elif mode == "sea":
        gy = 0.53 * H; drop_ = 120 * eout(prog(t, 0.4, L(0, 0.85) - 0.4))
        # ice sheet mound growing on the left
        hgt = 140 + drop_ * 1.3
        mound = [(0, gy)] + [(x, gy - hgt * math.sin(min(1, x / 520) * math.pi / 2) ** 0.6 * (1 - max(0, x - 420) / 200)) for x in range(0, 621, 20)] + [(620, gy)]
        c.drawPath(poly(mound), paint(shader=lin(0, gy - hgt, 0, gy, [(0, "#ffffff", 1), (1, "#bfe6ff", 1)])))
        c.drawPath(poly(mound, close=False), paint(GLAC, 0.9, stroke=4))
        text(c, "ICE SHEET", 230, gy - hgt * 0.4, 40, "#2e4a6e", 1, w=900)
        # sea on the right
        y_today = 0.36 * H; y_then = y_today + drop_ * 1.35
        rect(c, 620, y_then, W - 620, gy + 60 - y_then, "#2a6fae", 0.95)
        line(c, 600, y_today, W - 20, y_today, "#ffffff", 4, 0.9, dash=([12, 9], 0))
        TX(c, "TODAY'S SEA LEVEL", 840, y_today - 34, 24, "#ffffff", 1, w=800, maxw=440)
        if drop_ > 5:
            arrow(c, 660, y_today + 6, 660, y_then - 6, ACCENT, 6, 1, head=20)
            TX(c, f"−{int(drop_)} M", 760, (y_today + y_then) / 2, 46, ACCENT, 1, maxw=300)
        for k in range(4):  # water -> snow -> ice
            q = (t * 0.4 + k / 4) % 1
            x = lerp(900, 380, q); y = lerp(y_then, gy - hgt - 40, math.sin(q * math.pi / 2)) - 80 * math.sin(q * math.pi)
            circle(c, x, y, 9, "#ffffff", 0.8 * math.sin(q * math.pi))
        rect(c, 0, gy, 620, 0.06 * H, "#6c7f94")
        # rough comparison: ~40-storey tower
        bv = vis(t, L(0, 0.9))
        if bv > 0:
            bx = 990; bh = 120 * 1.35
            rect(c, bx - 30, y_today, 60, bh, "#0b1424", bv)
            for j in range(10): rect(c, bx - 20, y_today + 8 + j * 15, 40, 5, "#ffd27a", 0.7 * bv)
            TX(c, "≈40 STOREYS (ROUGH)", 860, y_today + bh + 40, 22, "#ffffff", bv, w=800, maxw=400)
    elif mode == "walk":
        t2 = L(0, 0.55)
        a1 = 1 - xfade(t, t2, 0.4)
        if a1 > 0.003:
            with Layer(c, a1):
                bbox = (-7.5, 47.6, 5.5, 54.0)
                r = geo.map_rect(bbox, W / 2, 0.40 * H, height=620)
                ice_map(c, bbox, r, t, ice=1.0, shelf=vis(t, 0.2), outline_today=True)
                path_ll = [(-0.3, 49.3), (-1.0, 49.9), (-1.6, 50.3), (-2.0, 50.7)]
                pts = [geo.lonlat_xy(lo, la, bbox, r) for lo, la in path_ll]
                q = ease(prog(t, 0.6, max(0.6, t2 - 0.7)))
                c.drawPath(poly(pts, close=False), paint(OCHRE, 0.9, stroke=5, dash=([10, 8], 0)))
                k = min(2, int(q * 3)); u = q * 3 - k
                wx, wy = lerp(pts[k][0], pts[k + 1][0], min(1, u)), lerp(pts[k][1], pts[k + 1][1], min(1, u))
                silhouette(c, wx, wy, 70, "#1a2438", 1, walk=t * 8)
                TX(c, "TAN = DRY LAND THEN (APPROX.)", W / 2, r[1] + r[3] - 40, 26, "#ffe9b8", 1, w=900, maxw=700)
                TX(c, "- - TODAY'S COAST", r[0] + 20, r[1] + 30, 20, "#ffffff", 1, w=800, align="l", maxw=400)
                TX(c, "FRANCE", *geo.lonlat_xy(1.5, 48.6, bbox, r), 32, "#ffffff", 1, maxw=300)
                TX(c, "BRITAIN", *geo.lonlat_xy(-1.2, 51.9, bbox, r), 32, "#ffffff", 1, maxw=300)
        a2 = xfade(t, t2, 0.4)
        if a2 > 0.003:
            with Layer(c, a2):
                for k, (lab, v, colr) in enumerate([("TODAY", 14, "#ff8a5a"), ("THEN", 8, GLAC)]):
                    x = 300 + k * 480; y = 0.43 * H
                    vv = v if k == 0 else lerp(14, 8, ease(prog(t, t2 + 0.3, 1.0)))
                    hh = 300 * vv / 16
                    rrect(c, x - 40, y + 120 - 320, 80, 320, 40, "#ffffff", 0.25)
                    rrect(c, x - 40, y + 120 - hh, 80, hh, 40, colr, 1)
                    circle(c, x, y + 150, 60, colr, 1)
                    TX(c, lab, x, 0.255 * H, 34, "#ffffff", 1, maxw=300)
                    TX(c, f"≈{vv:.0f} °C", x + 160, y, 44, colr, 1, maxw=260)
                TX(c, "GLOBAL AVERAGE · ≈6 °C COLDER", W / 2, 0.565 * H, 24, "#ffffff", vis(t, t2 + 1.0), w=800, maxw=900)
    elif mode == "links":
        t2 = L(0, 0.55)
        bbox = (-12, 30, 115, 68)
        r = geo.map_rect(bbox, W / 2, 0.385 * H, width=1040)
        ice_map(c, bbox, r, t, ice=1.0)
        fx, fy = geo.lonlat_xy(*FRANCE_SITE, bbox, r)
        sx_, sy_ = geo.lonlat_xy(103.5, 53.0, bbox, r)      # Lake Baikal region (Siberia)
        ix, iy = geo.lonlat_xy(16.0, 43.0, bbox, r)         # Italy / Balkans region
        pin(c, fx, fy, OCHRE, 1, t)
        circle(c, sx_, sy_, 36, "#ff7aa8", 0.35 * vis(t, 0.3)); circle(c, ix, iy, 36, "#b9a3ff", 0.35 * vis(t, 0.3))
        TX(c, "SIBERIA", sx_, sy_ - 60, 28, "#ffffff", vis(t, L(0, 0.55) - 0.6), maxw=300)
        TX(c, "SOUTHERN EUROPE", ix + 40, iy + 60, 22, "#ffffff", vis(t, L(0, 0.3) - 0.4), w=800, maxw=420)
        TX(c, "FRANCE", fx - 10, fy + 44, 22, OCHRE, 1, w=800, maxw=300)
        for (x0, y0, colr, t0, bend) in [(ix, iy, "#b9a3ff", L(0, 0.2), -60), (sx_, sy_, "#ff7aa8", L(0, 0.45), -160)]:
            pts = []
            for i in range(41):
                s_ = i / 40
                pts.append((lerp(x0, fx, s_), lerp(y0, fy, s_) + bend * math.sin(s_ * math.pi)))
            k = max(2, int(41 * ease(prog(t, t0, 1.2))))
            c.drawPath(poly(pts[:k], close=False), paint(colr, 0.9, stroke=6))
            if t > t2:  # generations: many small figures handing the ancestry along
                ng = int(14 * ease(prog(t, t2, 1.4)))
                for j in range(ng):
                    px, py = pts[int((j + 0.5) / 14 * 40)]
                    silhouette(c, px, py + 14, 34, colr, 1)
        if t > t2 + 1.6:
            p = eback(prog(t, t2 + 1.6, 0.4))
            TX(c, "MANY GENERATIONS, NOT ONE TRIP", W / 2, r[1] + r[3] + 46, 30, ACCENT, clamp(p), maxw=980)
    elif mode == "unknown":
        t2 = L(0, 0.5)
        a1 = 1 - xfade(t, t2, 0.4)
        if a1 > 0.003:
            with Layer(c, a1):
                TX(c, "WHEN DID THE SIBERIAN LINK ARRIVE?", W / 2, 0.27 * H, 36, "#ffffff", 1, maxw=980)
                y = 0.42 * H
                line(c, 100, y, 980, y, "#ffffff", 6, 0.8)
                for k, (lab, v) in enumerate([("40,000", 40), ("30,000", 30), ("23,000 YRS AGO", 23)]):
                    x = lerp(120, 900, (40 - v) / 17)
                    line(c, x, y - 18, x, y + 18, "#ffffff", 5); TX(c, lab, x, y + 50, 22, "#ffffff", 1, w=800, maxw=300)
                qx = 500 + 260 * math.sin(t * 2.2)
                text(c, "?", qx, y - 90, 140, ACCENT, 1, w=900, stroke=8, stroke_col="#0b1030")
                TX(c, "RANGE SHOWN IS ILLUSTRATIVE", W / 2, 0.53 * H, 22, GLAC, 1, w=800, maxw=600)
        a2 = xfade(t, t2, 0.4)
        if a2 > 0.003:
            with Layer(c, a2):
                rng = random.Random(6)
                for k in range(70):
                    silhouette(c, rng.uniform(60, 1020), 0.34 * H + rng.uniform(0, 0.08) * H, rng.uniform(50, 70), "#ffffff", 0.12)
                for k in range(6):
                    p = eback(prog(t, t2 + 0.1 + k * 0.12, 0.3))
                    silhouette(c, 215 + k * 130, 0.52 * H, 170 * max(0.01, p), OCHRE, clamp(p))
                TX(c, "6 GENOMES", W / 2, 0.255 * H, 50, ACCENT, vis(t, t2 + 0.3), maxw=700)
    c.restore()
    if mode == "hook": kit.hook(c, W, H, t, S)

# ====================================================================== END CARDS
def tardigrade_motif(c, W, H, t, S, cx, cy, s, ink="#3a2a1a"):
    """the same water bear as the tardigrade long-form (scenes_b9_tardigrade.bear), so the end card matches it."""
    import scenes_b9_tardigrade as _td
    _td.bear(c, cx, cy + 6 * math.sin(t * 2.2) * s, 210 * s, t, walk=0.6)
    return
    bob = 6 * math.sin(t * 2.2) * s
    cy += bob
    body = "#e9c9a0"
    for k in range(4):  # stubby legs with claws
        lx = cx + (-190 + k * 125) * s
        sw = 10 * math.sin(t * 4 + k) * s
        rrect(c, lx - 30 * s, cy + 40 * s, 60 * s, 95 * s, 26 * s, mix(body, "#000000", 0.1))
        for j in (-1, 0, 1): line(c, lx + j * 14 * s, cy + 132 * s, lx + j * 18 * s + sw, cy + 152 * s, ink, 5 * s)
    oval(c, cx, cy, 270 * s, 125 * s, body)
    for k in range(1, 5):
        x = cx + (-270 + k * 108) * s
        c.drawLine(x, cy - 115 * s, x - 10 * s, cy + 115 * s, paint(mix(body, "#7a5a3a", 0.35), 1, stroke=4 * s))
    oval(c, cx, cy, 270 * s, 125 * s, ink, 0.8, stroke=5 * s)
    circle(c, cx + 250 * s, cy - 10 * s, 66 * s, body); circle(c, cx + 250 * s, cy - 10 * s, 66 * s, ink, 0.8, stroke=5 * s)
    circle(c, cx + 268 * s, cy - 32 * s, 9 * s, ink)
    oval(c, cx + 306 * s, cy + 6 * s, 14 * s, 12 * s, "#b07a62")

def blackhole_motif(c, W, H, t, S, cx, cy, s):
    """generic black hole: dark shadow, a thin photon ring, a flat glowing disk and its lensed far side (illustration)."""
    circle(c, cx, cy, 330 * s, "#ffb347", 0.10, blur=70 * s)
    c.save(); c.translate(cx, cy); c.rotate(-8)
    p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(-340 * s, -64 * s, 340 * s, 64 * s), 180, 180)
    c.drawPath(p, paint("#ffcf7a", 0.85, stroke=30 * s, blur=4 * s))          # far side of the disk
    p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(-205 * s, -205 * s, 205 * s, 205 * s), 180, 180)
    c.drawPath(p, paint("#ffd98f", 0.9, stroke=26 * s, blur=5 * s))           # lensed image over the top
    p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(-190 * s, -190 * s, 190 * s, 190 * s), 0, 180)
    c.drawPath(p, paint("#ffb347", 0.55, stroke=12 * s, blur=4 * s))          # lensed image under the bottom
    c.restore()
    circle(c, cx, cy, 158 * s, "#fff0c8", 0.9, stroke=5 * s, blur=2 * s)
    circle(c, cx, cy, 152 * s, "#000000")
    c.save(); c.translate(cx, cy); c.rotate(-8)
    p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(-340 * s, -64 * s, 340 * s, 64 * s), 0, 180)
    c.drawPath(p, paint("#ffe2a8", 0.95, stroke=30 * s, blur=4 * s))          # near side passes in front
    c.restore()

def pacific_motif(c, W, H, t, S, cx, cy, s):
    R = int(240 * s)
    geo.globe(c, cx, cy, R, -150 + 4 * t, tilt=10)
    for lon in range(-170, -80, 10):
        x, y, v = geo.globe_xy(lon, 0, cx, cy, R, -150 + 4 * t, tilt=10)
        if v: circle(c, x, y, 26 * s, HOTR, 0.5, blur=10 * s)

def ex9_end(c, W, H, t, S):
    look = S.opts.get("look", "europa")
    if look == "europa":
        bgf, motif, acc = bg_europa, lambda c, W, H, t, S, cx, cy, s: tardigrade_motif(c, W, H, t, S, cx, cy, s, ink="#0b1030"), CYAN9
    elif look == "nino":
        bgf, motif, acc = bg_nino, pacific_motif, WARM
    elif look == "bennu":
        bgf, motif, acc = bg_bennu, blackhole_motif, LIME
    else:
        bgf, motif, acc = (lambda c, W, H, t, S=None: bg_ice(c, W, H, t)), tardigrade_motif, GLAC
    kit.end_short(c, W, H, t, S, bgf, motif, dict(accent=acc))

SCENES = {k: v for k, v in globals().items() if k.startswith("ex9_") and callable(v)}
