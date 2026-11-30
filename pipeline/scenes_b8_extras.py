"""Batch 08 extra standalone Shorts (worker C): ex8_gal, ex8_water, ex8_breath, ex8_octo, ex8_end.

Four separate looks, none shared with earlier Shorts:
  * gal    : violet-black deep field, teal/magenta glows, gold JWST honeycomb, lensing arcs, element tiles.
  * water  : ember-brown early Earth (molten globe with glowing cracks) vs aqua water, a lab tube furnace.
  * breath : a LIGHT look (pale mint paper, navy ink, coral CO2 puffs), flat infographic style.
  * octo   : deep teal sea with caustic light shafts, coral octopus, cobalt vs crimson blood.
Shorts only: content lives in the 0.215H..0.585H band (captions 0.635H, badge 0.14H, hook 0.2H, CTA 0.75H).
Scenes draw in pixel coordinates of the 1080x1920 frame.
"""
import math, random
import numpy as np
import skia
from common2 import *
import geo
import scenes_b3_kit as kit
from scenes_b6_now import TX, CH, band_clip

B0, B1 = 0.215, 0.585
_IMG = {}

def L_(S):
    return lambda i, f=0.0: S.lt(i, f)

def fr(S, f, i=0):
    """time at fraction f of line i"""
    return S.lt(i, f)

def heart(c, x, y, s, colr, a=1.0, stroke=0):
    p = skia.Path()
    p.moveTo(x, y + s * 0.9)
    p.cubicTo(x - s * 1.4, y - s * 0.1, x - s * 0.8, y - s * 1.1, x, y - s * 0.45)
    p.cubicTo(x + s * 0.8, y - s * 1.1, x + s * 1.4, y - s * 0.1, x, y + s * 0.9)
    p.close()
    c.drawPath(p, paint(colr, a, stroke=stroke))

def cached_bg(W, H, key, fn):
    k = (key, W, H)
    if k not in _IMG:
        surf = skia.Surface(W, H); cc = surf.getCanvas(); fn(cc, W, H)
        _IMG[k] = surf.makeImageSnapshot()
    return _IMG[k]

def drop(c, x, y, s, colr, a=1.0, hi=True):
    p = skia.Path(); p.moveTo(x, y - s * 1.3)
    p.cubicTo(x + s * 0.2, y - s * 0.9, x + s * 1.0, y - s * 0.2, x + s * 0.95, y + s * 0.25)
    p.cubicTo(x + s * 0.9, y + s * 0.85, x + s * 0.4, y + s * 1.05, x, y + s * 1.05)
    p.cubicTo(x - s * 0.4, y + s * 1.05, x - s * 0.9, y + s * 0.85, x - s * 0.95, y + s * 0.25)
    p.cubicTo(x - s * 1.0, y - s * 0.2, x - s * 0.2, y - s * 0.9, x, y - s * 1.3)
    p.close(); c.drawPath(p, paint(colr, a))
    if hi: oval(c, x - s * 0.38, y + s * 0.15, s * 0.16, s * 0.32, "#ffffff", 0.55 * a)

def qmark(c, x, y, s, colr, a=1.0):
    text(c, "?", x, y, s, colr, a, w=900, shadow=10)

# ====================================================================== GALAXY LOOK
G_T, G_B = "#05020f", "#170932"
TEAL, MAG, ICE, GOLDJ = "#6ef2d8", "#ff6ad5", "#cfe3ff", "#f2c14e"
CHIP_G = "#1c0f3d"

def _gbg(cc, W, H):
    fill_bg(cc, W, H, G_T, G_B)
    cc.drawPaint(paint(shader=rad(W * 0.25, H * 0.33, H * 0.42, [(0, "#5a1f7a", 0.30), (0.6, "#2a0f50", 0.08), (1, "#000000", 0)])))
    cc.drawPaint(paint(shader=rad(W * 0.85, H * 0.52, H * 0.35, [(0, "#0f5a6a", 0.25), (1, "#000000", 0)])))
    rng = random.Random(808)
    for _ in range(26):  # faint background galaxies
        x, y = rng.random() * W, rng.uniform(0.2, 0.6) * H; r = rng.uniform(2, 6)
        cc.save(); cc.translate(x, y); cc.rotate(rng.uniform(0, 180))
        oval(cc, 0, 0, r * 2.2, r, rng.choice(["#ffd9a0", "#bcd4ff", "#ffb0e0"]), rng.uniform(0.15, 0.35), blur=r * 0.5)
        cc.restore()

def bg_gal(c, W, H, t):
    c.drawImage(cached_bg(W, H, "gal", _gbg), 0, 0)
    stars(c, W, H, t, 0.8, seed=88, drift=(-3, 0))

def first_star(c, x, y, r, t, a=1.0, colr="#bfe4ff"):
    if a <= 0.003 or r <= 0: return
    circle(c, x, y, r * 4.0, "#5aa8ff", 0.18 * a, blur=r * 1.4)
    circle(c, x, y, r * 2.0, colr, 0.35 * a, blur=r * 0.6)
    for k in range(4):
        ang = math.radians(45 * k + 8 * math.sin(t * 0.7))
        L = r * (3.2 + 0.3 * math.sin(t * 2 + k))
        c.drawLine(x - math.cos(ang) * L, y - math.sin(ang) * L, x + math.cos(ang) * L, y + math.sin(ang) * L,
                   paint(shader=lin(x - math.cos(ang) * L, y - math.sin(ang) * L, x + math.cos(ang) * L, y + math.sin(ang) * L,
                                    [(0, "#ffffff", 0), (0.5, "#ffffff", 0.8 * a), (1, "#ffffff", 0)]), stroke=max(2, r * 0.08)))
    c.drawCircle(x, y, r, paint(shader=rad(x - r * 0.2, y - r * 0.2, r * 1.2, [(0, "#ffffff", a), (0.6, colr, a), (1, "#6aa8ff", a)])))

def atom_tile(c, x, y, s, sym, name, colr, a=1.0, sc=1.0):
    if a <= 0.003: return
    c.save(); c.translate(x, y); c.scale(sc, sc)
    rrect(c, -s / 2, -s / 2, s, s, s * 0.14, "#0b0620", 0.92 * a)
    rrect(c, -s / 2, -s / 2, s, s, s * 0.14, colr, a, stroke=s * 0.05)
    text(c, sym, 0, -s * 0.06, s * 0.46, colr, a, w=900)
    text(c, name, 0, s * 0.31, s * 0.13, "#ffffff", a * 0.85, w=700, fam="Inter")
    c.restore()

def tiny_galaxy(c, x, y, s, t, a=1.0, glow=1.0):
    if a <= 0.003: return
    circle(c, x, y, s * 2.4, TEAL, 0.22 * a * glow, blur=s * 0.9)
    rng = random.Random(5)
    for k in range(14):
        ang = rng.random() * 6.28 + t * 0.25; d = rng.random() ** 0.8 * s * 0.9
        circle(c, x + math.cos(ang) * d * 1.3, y + math.sin(ang) * d * 0.8, s * rng.uniform(0.12, 0.28), rng.choice([TEAL, "#bff8ff", MAG]), 0.85 * a, blur=s * 0.06)
    circle(c, x, y, s * 0.35, "#ffffff", 0.9 * a, blur=s * 0.08)

def jwst(c, x, y, s, a=1.0, glint=0.0):
    if a <= 0.003: return
    # sunshield
    c.drawPath(poly([(x - s * 1.9, y + s * 1.25), (x, y + s * 0.85), (x + s * 1.9, y + s * 1.25), (x, y + s * 1.75)]), paint("#b9a6e8", 0.85 * a))
    c.drawPath(poly([(x - s * 1.7, y + s * 1.3), (x, y + s * 0.95), (x + s * 1.7, y + s * 1.3), (x, y + s * 1.62)]), paint("#e3d6ff", 0.5 * a, stroke=2))
    line(c, x, y + s * 0.5, x, y + s * 1.0, "#8a7fb0", s * 0.08, a)
    r = s * 0.27; hexes = []
    for q in range(-2, 3):
        for rr_ in range(-2, 3):
            if abs(q + rr_) > 2 or (q == 0 and rr_ == 0): continue
            hx = x + r * 1.75 * (q + rr_ / 2); hy = y + r * 1.52 * rr_
            hexes.append((hx, hy))
    for hx, hy in hexes:
        pts = [(hx + r * 0.95 * math.cos(math.radians(60 * k + 30)), hy + r * 0.95 * math.sin(math.radians(60 * k + 30))) for k in range(6)]
        c.drawPath(poly(pts), paint(shader=lin(hx - r, hy - r, hx + r, hy + r, [(0, "#ffe9a8", a), (0.5, GOLDJ, a), (1, "#a8741c", a)])))
    # secondary mirror struts
    for ang in (-60, 0, 240):
        an = math.radians(ang - 90)
        line(c, x + math.cos(an) * r * 3.2, y + math.sin(an) * r * 3.2, x, y - r * 0.2, "#d6cfe6", s * 0.03, 0.8 * a)
    circle(c, x, y - r * 0.2, s * 0.07, "#d6cfe6", a)
    if glint > 0: circle(c, x - r * 1.5, y - r * 1.2, s * 0.25, "#ffffff", glint * a, blur=s * 0.12)

def cluster(c, x, y, s, t, a=1.0):
    rng = random.Random(17)
    circle(c, x, y, s * 1.5, "#ffcf7a", 0.12 * a, blur=s * 0.6)
    for k in range(26):
        ang = rng.random() * 6.28; d = rng.random() ** 0.7 * s
        gx, gy = x + math.cos(ang) * d, y + math.sin(ang) * d * 0.8
        rr = s * rng.uniform(0.04, 0.12)
        c.save(); c.translate(gx, gy); c.rotate(rng.uniform(0, 180))
        oval(c, 0, 0, rr * 1.5, rr, "#ffd890", 0.9 * a, blur=rr * 0.25); oval(c, 0, 0, rr * 0.5, rr * 0.35, "#fff6e0", a)
        c.restore()

def ex8_gal(c, W, H, t, S):
    o = S.opts; mode = o.get("mode"); L = L_(S); d = S.dur
    bg_gal(c, W, H, t)
    cy = 0.40 * H
    c.save(); band_clip(c, W, H)
    if mode == "hook":
        z = 1 + 0.12 * t / d
        c.save(); c.translate(W / 2, 0.42 * H); c.scale(z, z); c.translate(-W / 2, -0.42 * H)
        ig = eout(prog(t, 0.5, 1.2))
        rng = random.Random(3)
        for k in range(18):  # dark primordial gas clumps
            gx, gy = W / 2 + rng.uniform(-420, 420), 0.42 * H + rng.uniform(-220, 220)
            circle(c, gx, gy, rng.uniform(40, 110), "#3a2a6a", 0.25 * (1 - 0.5 * ig), blur=40)
        first_star(c, W / 2, 0.42 * H, 70 * ig + 6, t, a=0.3 + 0.7 * ig)
        for k in range(3):  # shock rings
            q = (t * 0.6 + k / 3) % 1
            circle(c, W / 2, 0.42 * H, 80 + q * 320, TEAL, 0.4 * (1 - q) * ig, stroke=3)
        c.restore()
        CH(c, "THE COSMIC DAWN", W / 2, 0.56 * H, vis(t, 1.4), 30, bg=CHIP_G, dot=TEAL)
    elif mode == "recipe":
        t1 = L(0, 0.13); t2 = L(0, 0.52)
        # beat 1: never seen
        a0 = 1 - xfade(t, t1 + 0.3, 0.4)
        if a0 > 0.003:
            with Layer(c, a0):
                jwst(c, W / 2 - 250, 0.43 * H, 120, glint=0.4)
                for k in range(5):
                    q = (t * 0.8 + k / 5) % 1
                    circle(c, W / 2 + 200, 0.38 * H, 30 + q * 80, "#ffffff", 0.25 * (1 - q), stroke=3, dash=([10, 8], 0))
                qmark(c, W / 2 + 200, 0.38 * H, 140, MAG, vis(t, 0.3))
                stamp(c, "NEVER SEEN", W / 2 + 120, 0.52 * H, prog(t, 0.4, 0.35), 0.7, color=MAG, size=80, rot=-6)
        # beat 2: H + He star
        a1 = xfade(t, t1, 0.4) * (1 - xfade(t, t2 + 0.3, 0.4))
        if a1 > 0.003:
            with Layer(c, a1):
                first_star(c, W / 2, 0.39 * H, 85, t)
                for k, (sym, colr) in enumerate([("H", TEAL), ("He", MAG), ("H", TEAL), ("H", TEAL), ("He", MAG), ("H", TEAL)]):
                    ang = t * 0.9 + k * 6.28 / 6
                    px, py = W / 2 + math.cos(ang) * 300, 0.39 * H + math.sin(ang) * 140
                    circle(c, px, py, 38, "#0b0620", 0.9); circle(c, px, py, 38, colr, 1, stroke=4)
                    text(c, sym, px, py, 34, colr, 1, w=900)
                CH(c, "ALMOST PURE HYDROGEN + HELIUM", W / 2, 0.55 * H, vis(t, t1 + 0.4), 30, bg=CHIP_G, dot=TEAL)
        # beat 3: heavier elements cooked later
        a2 = xfade(t, t2, 0.4)
        if a2 > 0.003:
            with Layer(c, a2):
                for k, (sym, nm, colr) in enumerate([("O", "OXYGEN", "#ff8a6a"), ("C", "CARBON", ACCENT), ("Fe", "IRON", "#c9c3d9")]):
                    tk = t2 + 0.3 + k * 0.45; p = eback(prog(t, tk, 0.45))
                    x = W / 2 + (k - 1) * 290
                    atom_tile(c, x, 0.40 * H, 210, sym, nm, colr, a=clamp(p * 2), sc=max(0.01, p))
                fl = prog(t, t2, 1.0)
                for k in range(16):  # forge sparks rising
                    q = (t * 0.7 + k / 16) % 1
                    circle(c, W / 2 + math.sin(k * 2.3) * 420, 0.53 * H - q * 260, 4, ACCENT, 0.7 * (1 - q) * fl)
                CH(c, "MADE LATER, INSIDE STARS", W / 2, 0.545 * H, vis(t, t2 + 1.2), 32, bg=CHIP_G, dot=ACCENT)
    elif mode == "find":
        tg = L(0, 0.42); tt = L(0, 0.66)
        q = eout(prog(t, 0.0, 1.0))
        jx, jy = lerp(-160, 210, q), 0.36 * H
        jwst(c, jx, jy, 95, glint=0.5 + 0.5 * math.sin(t * 2))
        gx, gy = 850, 0.33 * H
        # light path
        lp = prog(t, 0.6, 1.2)
        if lp > 0:
            ex = lerp(gx, jx + 90, lp)
            c.drawLine(gx, gy, ex, jy - 10, paint(shader=lin(gx, gy, jx, jy, [(0, TEAL, 0.9), (1, TEAL, 0.25)]), stroke=5, dash=([18, 12], -t * 60)))
        zp = eout(prog(t, tg - 0.3, 0.8))
        tiny_galaxy(c, gx, gy, 18 + 34 * zp, t, glow=0.6 + zp)
        if zp > 0:
            circle(c, gx, gy, 90 * zp + 20, "#ffffff", 0.7 * zp, stroke=3, dash=([12, 8], -t * 20))
        CH(c, "LAP1-B", gx, gy + 150, vis(t, tg), 36, bg=CHIP_G, dot=TEAL)
        # timeline bar: Big Bang -> now
        tp = vis(t, tt - 0.4)
        if tp > 0:
            y2 = 0.53 * H; x0, x1 = 110, 970
            rrect(c, x0, y2 - 10, x1 - x0, 20, 10, "#ffffff", 0.15 * tp)
            fill = eout(prog(t, tt - 0.4, 1.4))
            rrect(c, x0, y2 - 10, max(20, (x1 - x0) * fill), 20, 10, TEAL, 0.8 * tp)
            mk = x0 + (x1 - x0) * (0.8 / 13.8)
            circle(c, mk, y2, 16, MAG, tp); circle(c, mk, y2, 26, MAG, 0.5 * tp, stroke=3)
            TX(c, "BIG BANG", x0 + 10, y2 + 50, 24, "#d9cfff", tp, w=800, align="l", maxw=300)
            TX(c, "TODAY", x1 - 10, y2 + 50, 24, "#d9cfff", tp, w=800, align="r", maxw=300)
            TX(c, "SEEN ≈13 BILLION YEARS AGO", W / 2 + 60, y2 - 60, 40, "#ffffff", tp, w=900, maxw=700)
    elif mode == "lens":
        t2 = L(0, 0.58)
        cxl, cyl = W / 2, 0.385 * H
        # observer (JWST) at bottom-left, background galaxy at top-right... use horizontal geometry
        sx, sy = 90, cyl; ox, oy = 990, cyl
        a_cl = vis(t, 0.1)
        cluster(c, cxl, cyl, 120, t, a=a_cl)
        rp = prog(t, 0.4, 1.4)
        for sgn in (-1, 1):
            for k, off in enumerate((150, 230)):
                pth = skia.Path(); pth.moveTo(sx, sy); pth.quadTo(cxl, cyl + sgn * off * 1.25, ox, oy)
                meas = skia.PathMeasure(pth, False); Lp = meas.getLength()
                seg = skia.Path(); meas.getSegment(0, Lp * rp, seg, True)
                c.drawPath(seg, paint(TEAL, 0.75 - 0.25 * k, stroke=4))
        tiny_galaxy(c, sx, sy, 22, t)
        jwst(c, ox - 10, oy - 20, 46, glint=0.4)
        # lensed arcs around cluster
        ap = vis(t, 1.4)
        for k, rr in enumerate((150, 162)):
            for st in (200, 20):
                pth = skia.Path(); pth.addArc(skia.Rect.MakeLTRB(cxl - rr, cyl - rr * 0.8, cxl + rr, cyl + rr * 0.8), st + 5 * k, 50)
                c.drawPath(pth, paint("#bff8ff", 0.7 * ap, stroke=7 - 3 * k, blur=1))
        mag = int(lerp(1, 100, eout(prog(t, 1.0, 2.0))))
        if t < t2:
            TX(c, f"×{mag}", W / 2, 0.24 * H + 30, 90, ACCENT, vis(t, 1.0), maxw=400)
            CH(c, "GALAXY CLUSTER = NATURAL LENS", W / 2, 0.555 * H, vis(t, 0.5), 30, bg=CHIP_G, dot=ACCENT)
        else:
            hp = prog(t, t2, 1.6)
            clock(c, W / 2, 0.255 * H + 40, 60, hp * 0.999, a=vis(t, t2), colr=TEAL)
            CH(c, "OVER 30 HOURS OF STARING", W / 2, 0.555 * H, vis(t, t2 + 0.2), 30, bg=CHIP_G, dot=TEAL)
    elif mode == "oxygen":
        tr = L(0, 0.62)
        cols, rows = 20, 12
        gw = 44; x0 = W / 2 - cols * gw / 2 + gw / 2; y0 = 0.27 * H
        fade = prog(t, 0.9, 1.4)
        for i in range(cols * rows):
            cx_, cy_ = x0 + (i % cols) * gw, y0 + (i // cols) * gw
            keep = (i == 0)
            ap = vis(t, 0.05 + i * 0.002)
            al = ap if keep else ap * (1 - 0.75 * fade)
            circle(c, cx_, cy_, 15 if not keep else 15 + 6 * fade, "#ff8a6a" if not keep else ACCENT, al)
        if fade > 0.5:
            circle(c, x0, y0, 32 + 4 * math.sin(t * 5), ACCENT, 0.9, stroke=4)
        TX(c, "THE SUN'S OXYGEN: 240", W / 2, y0 - 55, 32, "#ffffff", vis(t, 0.1) * (1 - vis(t, 1.6)), maxw=800)
        TX(c, "LAP1-B: JUST 1", W / 2, y0 - 55, 34, ACCENT, vis(t, 1.6), maxw=800)
        if t > tr - 0.2:
            stamp(c, "RECORD LOW", W / 2, 0.52 * H, prog(t, tr - 0.2, 0.35), 0.75, color=ACCENT, size=86, rot=-5)
    elif mode == "carbon":
        q = prog(t, 0.1, 1.2)
        # supernova of a first star seeding carbon
        sx, sy = 260, 0.38 * H
        if t < 1.4:
            first_star(c, sx, sy, 60, t)
        else:
            qq = t - 1.4
            circle(c, sx, sy, 60 + qq * 180, "#ffffff", clamp(1 - qq / 1.5) * 0.8, blur=20)
            rng = random.Random(9)
            for k in range(40):
                an = rng.random() * 6.28; sp = rng.uniform(140, 320)
                circle(c, sx + math.cos(an) * sp * min(qq, 2.0), sy + math.sin(an) * sp * min(qq, 2.0) * 0.7, 6, ACCENT if k % 3 else MAG, clamp(1 - qq / 3.5))
        # ratio bars
        bx = 640; by = 0.50 * H
        for k, (lab, hv, colr) in enumerate([("TYPICAL", 0.35, "#a99fd0"), ("LAP1-B", 0.85, ACCENT)]):
            hh = 260 * hv * eout(prog(t, 0.5 + k * 0.5, 0.8))
            x = bx + k * 190
            rrect(c, x - 55, by - hh, 110, hh, 14, colr, 0.95)
            TX(c, lab, x, by + 34, 24, "#ffffff", vis(t, 0.5 + k * 0.5), w=800, maxw=200)
        TX(c, "CARBON vs OXYGEN", bx + 95, 0.255 * H, 40, "#ffffff", vis(t, 0.4), w=800, maxw=420)
        CH(c, "MATCHES FIRST-STAR PREDICTIONS", W / 2, 0.565 * H, vis(t, L(0, 0.45)), 28, bg=CHIP_G, dot=ACCENT)
    elif mode == "unknown":
        dim = 0.35 + 0.1 * math.sin(t * 2)
        first_star(c, W / 2, 0.39 * H, 70, t, a=dim, colr="#6a7aa8")
        c.drawCircle(W / 2, 0.39 * H, 200, paint("#05020f", 0.5, blur=50))
        circle(c, W / 2, 0.39 * H, 150 + 8 * math.sin(t * 3), MAG, vis(t, 0.2), stroke=5, dash=([18, 14], -t * 25))
        qmark(c, W / 2, 0.39 * H, 200, MAG, vis(t, 0.3))
        CH(c, "NO FIRST STAR SEEN DIRECTLY… YET", W / 2, 0.555 * H, vis(t, L(0, 0.3)), 30, bg=CHIP_G, dot=MAG)
    c.restore()
    if mode == "hook": kit.hook(c, W, H, t, S)

# ====================================================================== WATER LOOK
W_T, W_B = "#0c0605", "#2a130c"
EMBER, LAVA, AQUA, AQUA_D = "#ff7a2a", "#ffb347", "#4fd8ff", "#1677c9"
CHIP_W = "#2a140c"

def _wbg(cc, W, H):
    fill_bg(cc, W, H, W_T, W_B)
    cc.drawPaint(paint(shader=rad(W * 0.5, H * 0.42, H * 0.45, [(0, "#6a2a10", 0.35), (0.6, "#2a0f06", 0.1), (1, "#000000", 0)])))
    cc.drawPaint(paint(shader=rad(W * 0.1, H * 0.2, H * 0.4, [(0, "#0a4a6a", 0.18), (1, "#000000", 0)])))

def bg_water(c, W, H, t):
    c.drawImage(cached_bg(W, H, "water", _wbg), 0, 0)
    stars(c, W, H, t, 0.45, seed=91, drift=(0, -2), twinkle=False)

def molten_img(R, seed=4):
    k = ("molten", R, seed)
    if k in _IMG: return _IMG[k]
    s = int(R * 2.4); surf = skia.Surface(s, s); cc = surf.getCanvas(); cc.clear(skia.ColorTRANSPARENT)
    cx = cy = s / 2; rng = random.Random(seed)
    cc.save(); pth = skia.Path(); pth.addCircle(cx, cy, R); cc.clipPath(pth, doAntiAlias=True)
    cc.drawPaint(paint(shader=rad(cx - R * 0.3, cy - R * 0.3, R * 1.5, [(0, "#5a2412", 1), (0.6, "#2a0f08", 1), (1, "#120604", 1)])))
    for _ in range(26):  # glowing cracks
        x, y = cx + rng.uniform(-R, R), cy + rng.uniform(-R, R)
        pts = [(x, y)]
        for _ in range(6):
            x += rng.uniform(-R * 0.18, R * 0.18); y += rng.uniform(-R * 0.18, R * 0.18); pts.append((x, y))
        p = poly(pts, close=False)
        cc.drawPath(p, paint(EMBER, 0.6, stroke=R * 0.035, blur=R * 0.02))
        cc.drawPath(p, paint(LAVA, 0.9, stroke=R * 0.012))
    for _ in range(14):
        circle(cc, cx + rng.uniform(-R, R), cy + rng.uniform(-R, R), R * rng.uniform(0.04, 0.1), LAVA, 0.5, blur=R * 0.04)
    cc.drawPaint(paint(shader=lin(cx - R, cy - R, cx + R, cy + R, [(0, "#000000", 0), (0.55, "#000000", 0.15), (1, "#000000", 0.7)])))
    cc.restore()
    _IMG[k] = surf.makeImageSnapshot(); return _IMG[k]

def molten(c, x, y, R, a=1.0, rot=0.0):
    R = int(R); img = molten_img(R)
    p = skia.Paint(); p.setAlphaf(clamp(a))
    circle(c, x, y, R * 1.15, EMBER, 0.25 * a, blur=R * 0.12)
    c.save(); c.translate(x, y); c.rotate(rot)
    c.drawImage(img, -img.width() / 2, -img.height() / 2, skia.SamplingOptions(skia.FilterMode.kLinear), p)
    c.restore()

def blue_earth(c, x, y, R, a=1.0, rot=150):
    R = max(4, int(R) // 4 * 4); k = ("globe", R, rot)
    if k not in _IMG:
        arr = geo.globe_img(R, rot, 18, "earth")
        _IMG[k] = skia.Image.fromarray(arr, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    circle(c, x, y, R * 1.08, "#6fb6ff", 0.3 * a, blur=R * 0.07)
    p = skia.Paint(); p.setAlphaf(clamp(a))
    c.drawImageRect(_IMG[k], skia.Rect.MakeXYWH(x - R, y - R, 2 * R, 2 * R), skia.SamplingOptions(skia.FilterMode.kLinear), p)

def comet(c, x, y, s, ang, a=1.0):
    tr = math.radians(ang + 180)
    tx, ty = x + math.cos(tr) * s * 9, y + math.sin(tr) * s * 9
    c.drawLine(x, y, tx, ty, paint(shader=lin(x, y, tx, ty, [(0, "#d8f6ff", 0.85 * a), (1, AQUA, 0)]), stroke=s * 1.4))
    circle(c, x, y, s * 1.6, "#bff4ff", 0.5 * a, blur=s * 0.6); circle(c, x, y, s * 0.7, "#ffffff", a)

def furnace(c, x, y, w, h, heat, t, a=1.0, gas="H₂", gas_col=AQUA, flow=1.0, water=0.0, sample=True):
    # heater block
    rrect(c, x - w / 2, y - h / 2, w, h, 26, "#3a2a26", a)
    rrect(c, x - w / 2 + 10, y - h / 2 + 10, w - 20, h - 20, 20, mix("#3a2a26", "#ff5a1a", heat), a)
    c.drawRect(skia.Rect.MakeXYWH(x - w / 2 + 10, y - h / 2 + 10, w - 20, h - 20), paint(shader=rad(x, y, w * 0.5, [(0, "#ffd08a", 0.6 * heat * a), (1, "#000000", 0)])))
    # glass tube through it
    tl = w * 1.45
    rrect(c, x - tl / 2, y - 34, tl, 68, 34, "#cfefff", 0.22 * a)
    rrect(c, x - tl / 2, y - 34, tl, 68, 34, "#e8f8ff", 0.6 * a, stroke=3)
    if sample:  # sample boat with rock chips
        rrect(c, x - 70, y + 4, 140, 24, 8, "#d8d0c4", a)
        rng = random.Random(3)
        for k in range(7):
            circle(c, x - 55 + k * 18, y, rng.uniform(9, 14), mix("#3a3a3a", "#ff7a2a", 0.6 * heat), a)
    # gas bottle
    bx = x - tl / 2 - 80
    rrect(c, bx - 42, y - 120, 84, 220, 30, "#33505e", a); rrect(c, bx - 16, y - 145, 32, 30, 8, "#7a8a94", a)
    text(c, gas, bx, y - 10, 36, gas_col, a, w=900)
    line(c, bx + 42, y, x - tl / 2, y, "#7a8a94", 8, a)
    if flow > 0:
        for k in range(14):
            q = (t * 0.5 + k / 14) % 1
            px = lerp(x - tl / 2 + 20, x + tl / 2 - 20, q)
            circle(c, px, y - 14 + 10 * math.sin(k * 1.7), 5, gas_col, 0.8 * flow * a * math.sin(q * math.pi))
    if water > 0:
        rng = random.Random(11)
        for k in range(10):
            px = x + w * 0.42 + rng.uniform(0, tl / 2 - w * 0.45); py = y - 20 + rng.uniform(-8, 30)
            drop(c, px, py, 9 * clamp(water * 1.5 - k * 0.05), AQUA, a * clamp(water * 2 - k * 0.1))

def ex8_water(c, W, H, t, S):
    o = S.opts; mode = o.get("mode"); L = L_(S); d = S.dur
    bg_water(c, W, H, t)
    c.save(); band_clip(c, W, H)
    if mode == "hook":
        tw_ = L(0, 0.55)
        R = 210
        ex, ey = W / 2, 0.42 * H
        molten(c, ex, ey, R, a=1.0, rot=t * 6)
        wp = eout(prog(t, tw_, 1.4))
        if wp > 0:
            c.save(); pth = skia.Path(); pth.addCircle(ex, ey, R); c.clipPath(pth, doAntiAlias=True)
            yy = ey + R - 2 * R * wp
            blue_earth(c, ex, ey, R, a=1.0)
            c.restore()
            c.save(); pth2 = skia.Path(); pth2.addRect(skia.Rect.MakeLTRB(0, 0, W, ey + R - 2 * R * wp)); c.clipPath(pth2)
            molten(c, ex, ey, R, a=1.0, rot=t * 6)
            c.restore()
            line(c, ex - R, yy, ex + R, yy, AQUA, 3, 0.0)
        drop(c, ex + R * 0.95, ey - R * 0.85, 46, AQUA, vis(t, tw_ - 0.1))
        CH(c, "MADE ON THE SPOT?", W / 2, 0.565 * H, vis(t, tw_ + 0.3), 30, bg=CHIP_W, dot=AQUA)
    elif mode == "delivery":
        ex, ey = 300, 0.45 * H
        blue_earth(c, ex, ey, 170, a=1.0)
        for k in range(5):
            t0 = 0.2 + k * 0.85
            q = prog(t, t0, 1.2)
            if 0 < q < 1:
                sx, sy = 1100, 0.22 * H + k * 40
                x = lerp(sx, ex + 120, ein(q) * 0.7 + q * 0.3); y = lerp(sy, ey - 60, q)
                if k % 2 == 0: comet(c, x, y, 14, math.degrees(math.atan2(ey - 60 - sy, ex + 120 - sx)))
                else: asteroid(c, x, y, 20, t, trail=0.5, ang=math.degrees(math.atan2(ey - 60 - sy, ex + 120 - sx)))
            elif q >= 1:
                fl = clamp(1 - (t - t0 - 1.2) / 0.5)
                if fl > 0: circle(c, ex + 120, ey - 60, 40 * (2 - fl), "#ffffff", fl * 0.7, blur=10)
        CH(c, "ICY COMETS", 790, 0.40 * H, vis(t, L(0, 0.45)), 32, bg=CHIP_W, dot=AQUA)
        CH(c, "WATER-RICH ASTEROIDS", 760, 0.49 * H, vis(t, L(0, 0.75)), 30, bg=CHIP_W, dot="#c9a27a")
    elif mode == "lab":
        tu = L(0, 0.2); th = L(0, 0.55); tg = L(0, 0.85)
        heat = eout(prog(t, th - 0.5, 1.8))
        furnace(c, W / 2 + 60, 0.40 * H, 420, 260, heat, t, flow=vis(t, tg - 0.3))
        CH(c, "UNIVERSITY OF NEW MEXICO", W / 2, 0.255 * H, vis(t, tu), 30, bg=CHIP_W, dot=EMBER)
        temp = int(lerp(20, 1400, heat)) // 10 * 10
        if t > th - 0.6:
            TX(c, f"{temp:,} °C", W / 2 + 60, 0.545 * H, 64, LAVA if heat > 0.8 else "#ffffff", vis(t, th - 0.6), maxw=600)
        TX(c, "ROCK SAMPLE", W / 2 + 60, 0.40 * H + 85, 24, "#ffffff", vis(t, tu + 0.5) * (1 - vis(t, th - 0.6)), w=800, maxw=300)
    elif mode == "react":
        tm = L(0, 0.15); th = L(0, 0.62)
        if t < th:
            furnace(c, W / 2 + 60, 0.37 * H, 420, 240, 1.0, t, water=prog(t, tm, 2.5))
            ep = vis(t, 0.2)
            y2 = 0.535 * H
            TX(c, "FeO + H₂  →  Fe + H₂O", W / 2, y2, 52, "#ffffff", ep, maxw=900)
            if t > 0.9: oval(c, W / 2 + 290, y2, 80, 42, AQUA, 0.8 * vis(t, 0.9) * (0.6 + 0.4 * math.sin(t * 6)), stroke=4)
            clock(c, 800, 0.255 * H, 44, prog(t, tm, 2.0) * 0.25, a=vis(t, tm), colr=AQUA)
            TX(c, "MINUTES", 940, 0.255 * H, 28, AQUA, vis(t, tm), w=800, maxw=200)
        else:
            a2 = xfade(t, th, 0.4)
            with Layer(c, a2):
                for k, (gas, colr, ok) in enumerate([("H₂", AQUA, True), ("He", "#d0b8ff", False)]):
                    x = W / 2 + (k * 2 - 1) * 255
                    furnace_mini(c, x, 0.39 * H, colr, gas, ok, t)
                    if ok: check(c, x, 0.52 * H, 40, vis(t, th + 0.5), colr="#5fe08a")
                    else: xmark(c, x, 0.52 * H, 36, vis(t, th + 1.0))
                TX(c, "WATER", W / 2 - 255, 0.255 * H, 40, AQUA, vis(t, th + 0.5), maxw=300)
                TX(c, "NOTHING", W / 2 + 255, 0.255 * H, 40, "#d0b8ff", vis(t, th + 1.0), maxw=300)
    elif mode == "rain":
        ex, ey = W / 2, 0.47 * H
        R = 190
        circle(c, ex, ey, R * 1.75, "#5aa8ff", 0.10, blur=30)
        circle(c, ex, ey, R * 1.55, AQUA, 0.10 + 0.04 * math.sin(t * 2))
        circle(c, ex, ey, R * 1.55, AQUA, 0.35, stroke=3, dash=([16, 12], t * 20))
        molten(c, ex, ey, R, rot=t * 5)
        rng = random.Random(21)
        for k in range(26):
            ang = rng.uniform(-2.6, -0.5); sp = rng.uniform(0.25, 0.45); ph = rng.random()
            q = (t * sp + ph) % 1
            rr = lerp(R * 2.6, R * 1.0, q)
            px, py = ex + math.cos(ang) * rr, ey + math.sin(ang) * rr
            if q > 0.35:  # inside the H2 envelope: a water trail
                for j in range(4):
                    rr2 = rr + (j + 1) * 22
                    drop(c, ex + math.cos(ang) * rr2, ey + math.sin(ang) * rr2, 5, AQUA, 0.7 * (1 - j / 4) * (q - 0.35) / 0.65, hi=False)
            circle(c, px, py, 9, mix("#8a6a5a", LAVA, q), 0.95)
        CH(c, "HOT, HYDROGEN-RICH AIR", W / 2, 0.255 * H, vis(t, L(0, 0.2)), 30, bg=CHIP_W, dot=AQUA)
        CH(c, "PEBBLES MAKE WATER AS THEY FALL", W / 2, 0.575 * H, vis(t, L(0, 0.6)), 26, bg=CHIP_W, dot=LAVA)
    elif mode == "oceans":
        t2 = L(0, 0.34); t3 = L(0, 0.62)
        # one ocean vs hundreds (dashed = extrapolation)
        drop(c, 190, 0.40 * H, 70, AQUA, vis(t, 0.1))
        TX(c, "TODAY'S OCEANS", 190, 0.40 * H + 120, 24, "#ffffff", vis(t, 0.1), w=800, maxw=320)
        n = int(lerp(0, 96, eout(prog(t, 0.6, 2.0))))
        for i in range(n):
            x = 420 + (i % 16) * 38; y = 0.28 * H + (i // 16) * 50
            drop(c, x, y, 13, AQUA, 0.25, hi=False)
            c.save(); c.translate(0, 0)
            p = skia.Path(); p.addCircle(x, y + 2, 15)
            c.drawPath(p, paint(AQUA, 0.6, stroke=2, dash=([5, 4], 0)))
            c.restore()
        TX(c, "HUNDREDS?", 720, 0.28 * H + 6 * 50 + 10, 44, AQUA, vis(t, 1.2) * (1 - vis(t, t2 - 0.2)), maxw=520)
        stamp(c, "EXTRAPOLATION", 720, 0.28 * H + 6 * 50 + 10, prog(t, t2, 0.35), 0.6, color=LAVA, size=70, rot=-6)
        CH(c, "HOW MUCH STAYED? UNKNOWN", W / 2, 0.545 * H, vis(t, t3 - 0.6), 28, bg=CHIP_W, dot=LAVA)
        if t > t3:
            cq = prog(t, t3, 1.6)
            comet(c, lerp(1150, 860, cq), lerp(0.23 * H, 0.255 * H, cq), 9, 170, a=0.9)
    c.restore()
    if mode == "hook": kit.hook(c, W, H, t, S)

def furnace_mini(c, x, y, colr, gas, ok, t):
    rrect(c, x - 180, y - 70, 360, 140, 24, "#3a2a26")
    rrect(c, x - 170, y - 60, 340, 120, 18, "#ff6a2a", 0.85)
    rrect(c, x - 220, y - 26, 440, 52, 26, "#e8f8ff", 0.5, stroke=3)
    for k in range(9):
        q = (t * 0.5 + k / 9) % 1
        circle(c, x - 200 + 400 * q, y - 8 + 8 * math.sin(k), 6, colr, 0.8 * math.sin(q * math.pi))
    text(c, gas, x, y - 105, 46, colr, 1, w=900)
    if ok:
        for k in range(4): drop(c, x + 110 + (k % 2) * 30, y + 4 - (k // 2) * 18, 9, AQUA)

# ====================================================================== BREATH LOOK (light)
P_T, P_B = "#eef7f1", "#cfe7df"
INK, CORAL, SAGE, PLUM = "#13324a", "#ff7f5c", "#4caf7a", "#6a4c93"
CHIP_B = "#13324a"

def _bbg(cc, W, H):
    fill_bg(cc, W, H, P_T, P_B)
    rng = random.Random(4)
    for _ in range(14):
        x, y = rng.random() * W, rng.random() * H
        circle(cc, x, y, rng.uniform(60, 180), "#ffffff", 0.18, blur=30)
    for i in range(0, H, 48):  # faint ruled paper
        cc.drawLine(0, i, W, i, paint("#9fc6b8", 0.10, stroke=1))

def bg_breath(c, W, H, t, top=False, S=None):
    c.drawImage(cached_bg(W, H, "breath", _bbg), 0, 0)
    # navy bands behind the burned-in captions (and the hook / end-card title) so white text reads on the light paper
    ca = 1.0
    if S is not None:
        ca = max([clamp(min((t - Ln["start"] + 0.1) / 0.1, (Ln["end"] + 0.3 - t) / 0.1)) for Ln in S.lines] + [0.0])
    if ca > 0: rrect(c, 30, 0.603 * H, W - 60, 0.064 * H, 0.032 * H, INK, 0.82 * ca)
    if top: rrect(c, 20, 0.178 * H, W - 40, 0.052 * H, 0.026 * H, INK, 0.82)

def BT(c, s, x, y, size, colr=INK, a=1.0, w=900, maxw=980, align="c"):
    if a <= 0.003: return
    size *= 1.2; maxw = min(maxw * 1.2, 1000)
    if align == "c": maxw = min(maxw, 2 * min(x, 1080 - x) - 30)
    sz = fit(s, maxw, size, w)
    text(c, s, x, y, sz, colr, clamp(a), w=w, align=align)

def head(c, x, y, s, colr=INK, a=1.0, face=1):
    """side profile facing +x (face=1) or -x."""
    c.save(); c.translate(x, y); c.scale(face, 1)
    p = skia.Path()
    p.moveTo(-0.55 * s, 0.95 * s)
    p.cubicTo(-0.6 * s, 0.5 * s, -0.75 * s, 0.1 * s, -0.7 * s, -0.25 * s)
    p.cubicTo(-0.65 * s, -0.85 * s, 0.1 * s, -1.1 * s, 0.45 * s, -0.6 * s)
    p.cubicTo(0.6 * s, -0.4 * s, 0.55 * s, -0.2 * s, 0.62 * s, -0.08 * s)
    p.lineTo(0.78 * s, 0.12 * s); p.lineTo(0.6 * s, 0.18 * s)
    p.cubicTo(0.62 * s, 0.3 * s, 0.6 * s, 0.4 * s, 0.5 * s, 0.45 * s)
    p.cubicTo(0.45 * s, 0.6 * s, 0.25 * s, 0.62 * s, 0.15 * s, 0.6 * s)
    p.lineTo(0.15 * s, 0.95 * s); p.close()
    c.drawPath(p, paint(colr, a))
    c.restore()

def puff(c, x, y, s, q, a=1.0, colr=CORAL, label=True, dirx=1):
    """exhaled cloud; q 0..1 life."""
    if a <= 0.003: return
    al = a * math.sin(clamp(q) * math.pi) ** 0.6
    for k, (dx, dy, r) in enumerate([(0.0, 0, 0.35), (0.35, -0.15, 0.42), (0.7, 0.05, 0.5), (1.05, -0.1, 0.45)]):
        rr = s * r * (0.5 + q)
        circle(c, x + dirx * dx * s * (0.4 + q), y + dy * s, rr, colr, 0.55 * al)
    if label and q > 0.3:
        text(c, "CO₂", x + dirx * s * 0.6 * (0.4 + q), y, s * 0.32, "#ffffff", al, w=900)

def person_icon(c, x, y, s, colr=INK, a=1.0):
    circle(c, x, y - s * 0.62, s * 0.2, colr, a)
    rrect(c, x - s * 0.26, y - s * 0.38, s * 0.52, s * 0.6, s * 0.2, colr, a)

def plant(c, x, y, s, colr=SAGE, a=1.0, t=0.0):
    line(c, x, y, x, y - s, mix(colr, "#000000", 0.2), s * 0.06, a)
    for k, (dy, sgn) in enumerate([(0.35, -1), (0.55, 1), (0.75, -1), (0.92, 1)]):
        c.save(); c.translate(x, y - s * dy); c.rotate(sgn * (40 + 5 * math.sin(t * 2 + k)))
        oval(c, 0, -s * 0.16, s * 0.1, s * 0.2, colr, a); c.restore()

def ex8_breath(c, W, H, t, S):
    o = S.opts; mode = o.get("mode"); L = L_(S); d = S.dur
    bg_breath(c, W, H, t, top=(mode == "hook"), S=S)
    c.save(); band_clip(c, W, H)
    if mode == "hook":
        hx, hy = 300, 0.44 * H
        head(c, hx, hy, 190, INK)
        for k in range(3):
            q = ((t - 0.2 - k * 0.9) / 1.6)
            if 0 < q < 1: puff(c, hx + 170 + q * 120, hy + 10 - q * 30, 150, q)
        CH(c, "CARBON DIOXIDE, MADE VISIBLE", W / 2 + 120, 0.565 * H, vis(t, 0.8), 26, bg=CHIP_B, dot=CORAL)
    elif mode == "cells":
        steps = [(0.0, "FOOD"), (0.33, "YOUR CELLS"), (0.66, "CO₂ OUT")]
        y = 0.39 * H
        for k, (f, lab) in enumerate(steps):
            x = 180 + k * 360; p = eback(prog(t, f * d * 0.75, 0.45))
            if p <= 0: continue
            c.save(); c.translate(x, y); c.scale(max(0.01, p), max(0.01, p))
            circle(c, 0, 0, 120, "#ffffff", 0.9); circle(c, 0, 0, 120, INK, 1, stroke=5)
            if k == 0:
                apple(c, -25, 10, 55); rrect(c, 20, -30, 60, 80, 20, "#e0b070"); rrect(c, 20, -30, 60, 80, 20, "#a0703a", stroke=3)
            elif k == 1:
                circle(c, 0, 0, 80, "#ffd9cf"); circle(c, 0, 0, 80, CORAL, 1, stroke=4); circle(c, -10, -6, 26, PLUM, 0.8)
                for j in range(4):
                    c.save(); c.translate(35 * math.cos(j * 1.6 + 0.4), 35 * math.sin(j * 1.6 + 0.4)); c.rotate(j * 40)
                    oval(c, 0, 0, 22, 10, SAGE); c.restore()
                if t > d * 0.3: circle(c, 0, 0, 100 + 10 * math.sin(t * 8), ACCENT, 0.6, stroke=4)
            else:
                puff(c, -55, 0, 110, 0.55 + 0.1 * math.sin(t * 2))
            c.restore()
            BT(c, lab, x, y + 165, 28, INK, vis(t, f * d * 0.75 + 0.2), maxw=330)
            if k > 0:
                arrow(c, x - 360 + 135, y, x - 135, y, INK, 6, vis(t, f * d * 0.75 - 0.2))
    elif mode == "total":
        tn = L(0, 0.55)
        cols, rows = 13, 6
        for i in range(cols * rows):
            x = 95 + (i % cols) * 74; y = 0.27 * H + (i // cols) * 82
            ap = vis(t, 0.05 + i * 0.012)
            person_icon(c, x, y + 30, 52, INK, ap * 0.85)
            ph = (t * 0.7 + (i * 0.37) % 1) % 1
            if ap > 0.5 and ph < 0.6: circle(c, x + 18 + ph * 30, y + 6 - ph * 10, 8 + ph * 14, CORAL, 0.45 * (1 - ph / 0.6))
        if t > tn - 0.4:
            pa = vis(t, tn - 0.4)
            rrect(c, 140, 0.385 * H - 90, 800, 180, 40, "#ffffff", 0.92 * pa)
            rrect(c, 140, 0.385 * H - 90, 800, 180, 40, CORAL, pa, stroke=5)
            val = lerp(0, 2.05, eout(prog(t, tn - 0.3, 1.2)))
            BT(c, f"≈{val:.1f} BILLION TONNES", W / 2, 0.385 * H - 22, 52, INK, pa, maxw=740)
            BT(c, "OF CO₂ IN 2015", W / 2, 0.385 * H + 45, 30, CORAL, pa, w=800, maxw=600)
        CH(c, "ALL OF HUMANITY'S BREATH", W / 2, 0.57 * H, vis(t, 0.6), 28, bg=CHIP_B, dot=CORAL)
    elif mode == "rise":
        tm = L(0, 0.5)
        bx0 = 230; by = 0.535 * H
        for k, (yr, v, colr) in enumerate([("1985", 1.18, "#8fb8c9"), ("2015", 2.05, CORAL)]):
            hh = 330 * v / 2.05 * eout(prog(t, 0.2 + k * 0.6, 0.9))
            x = bx0 + k * 230
            rrect(c, x - 70, by - hh, 140, hh, 16, colr)
            BT(c, yr, x, by + 30, 28, INK, vis(t, 0.2 + k * 0.6), maxw=200)
            if hh > 40: BT(c, f"{v:.2f}", x, by - hh - 30, 30, INK, vis(t, 0.6 + k * 0.6), maxw=200)
        BT(c, "BILLION TONNES CO₂ / YEAR", 345, 0.245 * H, 28, INK, vis(t, 0.2), w=800, maxw=440)
        BT(c, "+74%", 820, 0.33 * H, 96, CORAL, vis(t, 1.3), maxw=400)
        pp = vis(t, tm)
        if pp > 0:
            for i in range(10):
                q = eback(prog(t, tm + i * 0.08, 0.3))
                if q > 0: person_icon(c, 700 + (i % 5) * 62, 0.43 * H + (i // 5) * 90, 60 * q, INK if i < 6 else SAGE)
            BT(c, "MOSTLY: MORE OF US", 820, 0.555 * H, 30, INK, pp, maxw=440)
    elif mode == "person":
        hx, hy = 250, 0.43 * H
        head(c, hx, hy, 150, INK)
        q = (t / 1.6) % 1
        puff(c, hx + 140 + q * 80, hy, 110, q)
        # scale
        sx, sy = 740, 0.43 * H
        rrect(c, sx - 170, sy + 20, 340, 90, 24, INK)
        rrect(c, sx - 120, sy + 40, 240, 50, 10, "#dff3ea")
        kg = lerp(0, 0.75, eout(prog(t, 0.6, 1.6)))
        text(c, f"{kg:.2f} KG", sx, sy + 65, 40, INK, 1, w=900)
        line(c, sx - 150, sy + 10, sx + 150, sy + 10, INK, 10)
        for k in range(int(6 * eout(prog(t, 0.5, 1.6)))):
            puff(c, sx - 100 + (k % 3) * 100, sy - 50 - (k // 3) * 80, 70, 0.6, label=False)
        BT(c, "PER PERSON, PER DAY", sx, 0.27 * H, 30, INK, vis(t, 0.4), w=800, maxw=480)
        BT(c, "2.05 BN T ÷ 7.4 BN PEOPLE ÷ 365", W / 2, 0.555 * H, 26, PLUM, vis(t, L(0, 0.6)), w=800, maxw=900)
    elif mode == "cycle":
        tq = L(0, 0.2); tn = L(0, 0.36); tc = L(0, 0.5)
        if t < tc - 0.1:
            BT(c, "IS BREATHING", W / 2, 0.29 * H, 60, INK, vis(t, 0.1), maxw=960)
            BT(c, "HEATING THE PLANET?", W / 2, 0.29 * H + 90, 60, CORAL, vis(t, 0.3), maxw=960)
            if t > tn: stamp(c, "AUTHORS: NO", W / 2, 0.46 * H, prog(t, tn, 0.35), 0.75, color=SAGE, size=90, rot=-5)
        else:
            a2 = xfade(t, tc - 0.1, 0.4)
            with Layer(c, a2):
                cx_, cy_, R = W / 2, 0.40 * H, 230
                nodes = [("AIR", -90), ("PLANTS", 0), ("FOOD", 90), ("YOU", 180)]
                pth = skia.Path(); pth.addCircle(cx_, cy_, R)
                c.drawPath(pth, paint(SAGE, 0.8, stroke=8, dash=([26, 16], -t * 60)))
                for k, (lab, ang) in enumerate(nodes):
                    an = math.radians(ang); x, y = cx_ + math.cos(an) * R, cy_ + math.sin(an) * R
                    p = eback(prog(t, tc + k * 0.35, 0.4))
                    if p <= 0: continue
                    circle(c, x, y, 70 * p, "#ffffff"); circle(c, x, y, 70 * p, INK, 1, stroke=4)
                    if lab == "PLANTS": plant(c, x, y + 40, 80 * p, t=t)
                    elif lab == "FOOD": apple(c, x, y, 34 * p)
                    elif lab == "YOU": head(c, x - 5, y, 44 * p)
                    else: puff(c, x - 30, y, 60 * p, 0.6, label=False)
                    BT(c, lab, x + (0 if k % 2 == 0 else (150 if k == 1 else -140)), y + (100 if k == 2 else (-100 if k == 0 else 0)), 30, INK, p, w=900, maxw=240)
                q = (t * 0.25) % 1; an = -math.pi / 2 + q * 2 * math.pi
                circle(c, cx_ + math.cos(an) * R, cy_ + math.sin(an) * R, 16, CORAL)
                BT(c, "FAST LOOP", cx_, cy_, 34, SAGE, vis(t, tc + 1.2), maxw=300)
    elif mode == "fossil":
        tr = L(0, 0.5)
        # left: fossil carbon, locked underground
        gx = 280; gy = 0.47 * H
        for k, colr in enumerate(["#b8a48a", "#9a8468", "#7a6448", "#4a3a2a"]):
            rect(c, gx - 220, gy - 40 + k * 45, 440, 46, colr)
        rng = random.Random(6)
        for k in range(9):
            coal_lump(c, gx - 180 + k * 45, gy + 110 + rng.uniform(-14, 14), 18, seed=k)
        rp = prog(t, 0.6, 1.4)
        for k in range(4):
            q = (t * 0.5 + k / 4) % 1
            puff(c, gx - 60 + k * 40, gy - 60 - q * 180, 70, q * rp, colr="#6b6b6b", label=False)
        arrow(c, gx, gy - 50, gx, 0.26 * H, "#4a4a4a", 8, vis(t, 0.6))
        BT(c, "LOCKED FOR MILLIONS OF YEARS", gx, gy + 50, 22, "#ffffff", vis(t, 0.3), maxw=420)
        BT(c, "ADDS NEW CARBON", gx, 0.245 * H, 30, "#4a4a4a", vis(t, 1.0), maxw=440)
        # right: breath loop, puts back
        a2 = vis(t, tr - 0.3)
        if a2 > 0:
            rx = 790; ry = 0.42 * H
            with Layer(c, a2):
                pth = skia.Path(); pth.addCircle(rx, ry, 130)
                c.drawPath(pth, paint(SAGE, 0.9, stroke=8, dash=([22, 14], -t * 60)))
                plant(c, rx + 70, ry + 60, 90, t=t); head(c, rx - 60, ry + 10, 55)
                puff(c, rx - 20, ry - 70, 60, 0.55, label=False)
                BT(c, "PUTS BACK WHAT", rx, 0.245 * H, 26, SAGE, 1, maxw=420)
                BT(c, "PLANTS TOOK OUT", rx, 0.245 * H + 40, 26, SAGE, 1, maxw=420)
        CH(c, "DIFFERENT CARBON, DIFFERENT EFFECT", W / 2, 0.57 * H, vis(t, tr + 0.8), 26, bg=CHIP_B, dot=SAGE)
    c.restore()
    if mode == "hook": kit.hook(c, W, H, t, S)

# ====================================================================== OCTOPUS LOOK
O_T, O_B = "#01131b", "#043340"
OCTO, OCTO_D, COBALT, CRIM, CU = "#ff7a59", "#c9483a", "#3d7bff", "#e63946", "#d98a4a"
CHIP_O = "#06303c"

def _obg(cc, W, H):
    fill_bg(cc, W, H, O_B, O_T)
    cc.drawPaint(paint(shader=rad(W * 0.5, -H * 0.05, H * 0.7, [(0, "#2aa8b8", 0.28), (1, "#000000", 0)])))

def bg_octo(c, W, H, t):
    c.drawImage(cached_bg(W, H, "octo", _obg), 0, 0)
    for k in range(6):  # light shafts
        x = (k * 230 + 60 * math.sin(t * 0.3 + k)) % (W + 300) - 150
        pth = poly([(x, 0), (x + 90, 0), (x + 260, H * 0.75), (x + 120, H * 0.75)])
        c.drawPath(pth, paint("#8ff0ff", 0.035 + 0.02 * math.sin(t * 0.8 + k)))
    rng = random.Random(12)
    for k in range(30):  # marine snow
        x = (rng.random() * W + 10 * math.sin(t * 0.5 + k)) % W; y = (rng.random() * H + t * 18 * rng.uniform(0.5, 1.5)) % H
        circle(c, x, y, rng.uniform(1.5, 3.5), "#cfefff", 0.35)

def tentacle(c, x0, y0, ang, length, t, ph, colr=OCTO, w0=26, curl=1.0, a=1.0):
    n = 26; x, y = x0, y0; th = ang
    for i in range(n):
        f = i / n
        th += (0.09 + 0.05 * math.sin(t * 1.6 + ph + f * 4)) * curl * (1 + f * 1.8)
        step = length / n
        x += math.cos(th) * step; y += math.sin(th) * step
        r = w0 * (1 - f * 0.85)
        circle(c, x, y, r, colr, a)
        if i % 3 == 1 and i < n - 3:
            circle(c, x + math.cos(th + 1.57) * r * 0.55, y + math.sin(th + 1.57) * r * 0.55, r * 0.28, "#ffd2c2", 0.8 * a)

def octopus(c, x, y, s, t, a=1.0, blood=0.0, colr=OCTO):
    with Layer(c, a):
        for k in range(8):
            ang = math.radians(20 + k * 20 + (k >= 4) * 0)
            side = -1 if k < 4 else 1
            base_ang = math.radians(100 + (k - 3.5) * 22)
            tentacle(c, x + (k - 3.5) * s * 0.1, y + s * 0.35, base_ang, s * (1.4 + 0.15 * (k % 3)), t, k * 1.3,
                     colr=mix(colr, "#000000", 0.12 if k % 2 else 0), w0=s * 0.13, curl=side * 0.9)
        oval(c, x, y - s * 0.25, s * 0.62, s * 0.78, colr)
        oval(c, x - s * 0.18, y - s * 0.55, s * 0.18, s * 0.25, "#ffffff", 0.18)
        for sx in (-1, 1):
            circle(c, x + sx * s * 0.3, y + s * 0.22, s * 0.14, "#fff3d6"); circle(c, x + sx * s * 0.3, y + s * 0.25, s * 0.07, "#1a0f10")
        if blood > 0:  # glowing blue vessels
            for k in range(5):
                p = skia.Path(); p.moveTo(x, y + s * 0.3)
                p.quadTo(x + (k - 2) * s * 0.35, y - s * 0.1, x + (k - 2) * s * 0.2, y - s * 0.75)
                c.drawPath(p, paint(COBALT, blood, stroke=s * 0.035, blur=1))
                c.drawPath(p, paint("#9fc0ff", blood * 0.6, stroke=s * 0.012))

def rbc(c, x, y, r, a=1.0, colr=CRIM):
    oval(c, x, y, r, r * 0.8, colr, a); oval(c, x, y, r * 0.5, r * 0.38, mix(colr, "#000000", 0.25), a)

def molecule(c, x, y, s, metal, colr, t, a=1.0, o2=0.0, shell=None):
    rng = random.Random(len(metal))
    shell = shell or colr
    for k in range(10):
        an = k / 10 * 6.28 + 0.15 * math.sin(t + k)
        circle(c, x + math.cos(an) * s * 0.8, y + math.sin(an) * s * 0.8, s * 0.38, shell, 0.55 * a)
    circle(c, x, y, s * 0.75, mix(shell, "#000000", 0.3), 0.9 * a)
    if metal == "Fe":
        circle(c, x, y, s * 0.32, "#b0b8c4", a); text(c, "Fe", x, y, s * 0.3, "#1a1010", a, w=900)
    else:
        for dx in (-0.22, 0.22):
            circle(c, x + dx * s, y, s * 0.22, CU, a)
        text(c, "Cu Cu", x, y + s * 0.42, s * 0.18, "#ffffff", a, w=800)
    if o2 > 0:
        ox = x + s * 0.0; oy = y - s * (0.2 + 0.9 * (1 - o2))
        for dx in (-0.12, 0.12):
            circle(c, ox + dx * s, oy, s * 0.13, "#ff5a5a", a * clamp(o2 * 2))
        text(c, "O₂", ox, oy - s * 0.3, s * 0.18, "#ffffff", a * clamp(o2 * 2), w=900)

def vial(c, x, y, w, h, colr, a=1.0, label=None):
    rrect(c, x - w / 2, y - h / 2, w, h, w / 2, "#e8f8ff", 0.25 * a)
    rrect(c, x - w / 2 + 8, y - h / 2 + h * 0.25, w - 16, h * 0.72, (w - 16) / 2, colr, a)
    rrect(c, x - w / 2, y - h / 2, w, h, w / 2, "#ffffff", 0.7 * a, stroke=4)
    if label: TX(c, label, x, y + h / 2 + 45, 26, "#ffffff", a, w=800, maxw=200)

def human_fig(c, x, y, s, colr="#2a5a6a", a=1.0):
    circle(c, x, y - s * 0.86, s * 0.12, colr, a)
    rrect(c, x - s * 0.17, y - s * 0.72, s * 0.34, s * 0.5, s * 0.1, colr, a)
    for sx in (-1, 1):
        line(c, x + sx * s * 0.2, y - s * 0.66, x + sx * s * 0.32, y - s * 0.3, colr, s * 0.08, a)
        line(c, x + sx * s * 0.08, y - s * 0.25, x + sx * s * 0.11, y + s * 0.15, colr, s * 0.1, a)

def ex8_octo(c, W, H, t, S):
    o = S.opts; mode = o.get("mode"); L = L_(S); d = S.dur
    bg_octo(c, W, H, t)
    c.save(); band_clip(c, W, H)
    if mode == "hook":
        bp = eout(prog(t, 0.6, 1.0))
        octopus(c, W / 2, 0.37 * H + 8 * math.sin(t * 1.5), 210, t, blood=bp, colr=mix(OCTO, "#ff9a7a", 0.2))
        drop(c, W / 2 + 300, 0.33 * H, 48 * bp + 1, COBALT, bp)
    elif mode == "red":
        tz = L(0, 0.42)
        if t < tz:
            # forearm with a blue-looking vein
            rrect(c, 60, 0.36 * H, 960, 220, 110, "#e8b89a")
            p = skia.Path(); p.moveTo(120, 0.40 * H); p.cubicTo(400, 0.37 * H, 620, 0.45 * H, 980, 0.41 * H)
            c.drawPath(p, paint("#6a86b8", 0.8, stroke=16))
            stamp(c, "ILLUSION", W / 2, 0.52 * H + 10, prog(t, 0.9, 0.35), 0.6, color="#ffffff", size=70, rot=-5)
            TX(c, "VEINS LOOK BLUE…", W / 2, 0.27 * H, 56, "#ffffff", vis(t, 0.2), maxw=700)
        else:
            a2 = xfade(t, tz, 0.4)
            with Layer(c, a2):
                rrect(c, -20, 0.30 * H, W + 40, 240, 120, "#5a0f18", 0.6)
                for k in range(9):
                    x = ((k * 150 + t * 160) % (W + 200)) - 100
                    rbc(c, x, 0.30 * H + 120 + 40 * math.sin(k * 1.9), 52)
                molecule(c, W / 2, 0.47 * H, 70, "Fe", CRIM, t, shell="#ff6a6a")
                TX(c, "BLOOD IS ALWAYS RED", W / 2, 0.255 * H, 50, "#ffffff", 1, maxw=800)
                CH(c, "HEMOGLOBIN: IRON", W / 2, 0.575 * H, vis(t, tz + 0.6), 28, bg=CHIP_O, dot=CRIM)
    elif mode == "copper":
        tb = L(0, 0.48); tc = L(0, 0.78)
        cyc = (t * 0.45) % 1
        o2 = 1.0 if t < tc else (0.5 + 0.5 * math.cos(cyc * 6.28))
        if t < tb: o2v = 0.0
        else: o2v = eout(prog(t, tb, 0.6)) if t < tc else o2
        shell = mix("#cfe8ff", COBALT, o2v)
        molecule(c, 300, 0.40 * H, 120, "Cu", COBALT, t, o2=o2v, shell=shell)
        TX(c, "HEMOCYANIN", 300, 0.255 * H, 46, "#9fc0ff", vis(t, 0.2), maxw=480)
        vial(c, 680, 0.38 * H, 120, 250, COBALT, vis(t, tb), "+O₂: BLUE")
        vial(c, 930, 0.38 * H, 120, 250, "#dfeef5", vis(t, tc) * 0.9, "NO O₂: CLEAR")
        CH(c, "COPPER INSTEAD OF IRON", W / 2, 0.575 * H, vis(t, L(0, 0.25)), 28, bg=CHIP_O, dot=CU)
    elif mode == "free":
        th = L(0, 0.62)
        if t < th:
            # left: your RBC packed with hemoglobin; right: hemocyanin free in fluid
            lx, rx, y = 270, 800, 0.40 * H
            rbc(c, lx, y, 170)
            rng = random.Random(2)
            for k in range(30):
                an = rng.random() * 6.28; dd = rng.random() ** 0.5 * 130
                circle(c, lx + math.cos(an) * dd, y + math.sin(an) * dd * 0.78, 9, "#ffb0b0", 0.9)
            TX(c, "YOURS: INSIDE CELLS", lx, 0.545 * H, 30, "#ffffff", vis(t, 0.3), w=800, maxw=470)
            rrect(c, rx - 220, y - 170, 440, 340, 40, "#9fc0ff", 0.10)
            for k in range(9):
                px = rx - 160 + (k % 3) * 160 + 25 * math.sin(t * 1.2 + k); py = y - 110 + (k // 3) * 110 + 20 * math.cos(t + k * 2)
                molecule(c, px, py, 32, "Cu", COBALT, t, shell=COBALT, a=vis(t, 0.8 + k * 0.08))
            TX(c, "OCTOPUS: FREE-FLOATING", rx, 0.545 * H, 30, "#9fc0ff", vis(t, 0.8), w=800, maxw=470)
        else:
            a2 = xfade(t, th, 0.4)
            with Layer(c, a2):
                for k in range(3):
                    p = eback(prog(t, th + k * 0.3, 0.4)); bt = 1 + 0.08 * max(0, math.sin(t * 7 + k))
                    heart(c, W / 2 + (k - 1) * 280, 0.40 * H, 110 * p * bt, COBALT if k != 1 else "#5a8bff")
                    heart(c, W / 2 + (k - 1) * 280, 0.40 * H, 110 * p * bt, "#cfe0ff", 0.6, stroke=4)
                TX(c, "×3", W / 2, 0.27 * H, 80, ACCENT, vis(t, th + 0.8), maxw=300)
    elif mode == "hearts":
        ts_ = L(0, 0.5)
        cx_, cy_ = W / 2, 0.39 * H
        oval(c, cx_, cy_, 330, 210, OCTO, 0.18); oval(c, cx_, cy_, 330, 210, OCTO, 0.6, stroke=4)
        for sx in (-1, 1):  # gills + gill hearts
            gx = cx_ + sx * 220
            for j in range(5): oval(c, gx + sx * 30, cy_ - 80 + j * 40, 50, 14, "#ffb0a0", 0.7)
            bt = 1 + 0.12 * max(0, math.sin(t * 8 + sx))
            heart(c, gx - sx * 40, cy_ + 20, 50 * bt, COBALT)
        swim = t > ts_
        bt = 1 + (0.12 * max(0, math.sin(t * 7)) if not swim else 0)
        heart(c, cx_, cy_ - 10, 72 * bt, "#5a8bff" if not swim else "#3a4a6a")
        TX(c, "GILL", cx_ - 250, cy_ + 120, 24, "#ffffff", vis(t, 0.3), w=800, maxw=200)
        TX(c, "GILL", cx_ + 250, cy_ + 120, 24, "#ffffff", vis(t, 0.3), w=800, maxw=200)
        TX(c, "BODY", cx_, cy_ + 95, 26, "#ffffff", vis(t, 0.8), w=800, maxw=200)
        # ECG line for the body heart
        y0 = 0.545 * H; pts = []
        for i in range(60):
            x = 140 + i * 13.5; tt = t - (59 - i) * 0.03
            v = 0 if (tt > ts_) else (math.exp(-((tt * 1.1) % 1 - 0.5) ** 2 / 0.003) * 50)
            pts.append((x, y0 - v))
        c.drawPath(poly(pts, close=False), paint("#7fffb0" if not swim else "#ff6a6a", vis(t, 0.5), stroke=4))
        if swim: CH(c, "STOPS WHEN IT SWIMS", W / 2, 0.255 * H, vis(t, ts_ + 0.2), 30, bg=CHIP_O, dot="#ff6a6a")
    elif mode == "antarctic":
        # ice shelf + freezing water
        rect(c, 0, 0.215 * H, W, 70, "#e8f6ff", 0.9)
        rng = random.Random(4)
        for k in range(8): c.drawPath(poly([(k * 140, 0.215 * H + 70), (k * 140 + 70, 0.215 * H + 70 + rng.uniform(30, 70)), (k * 140 + 140, 0.215 * H + 70)]), paint("#cfeeff", 0.9))
        octopus(c, 260, 0.41 * H, 95, t, blood=0.8, colr="#e07a8a")
        TX(c, "−1.9 TO 2 °C", 260, 0.555 * H, 38, "#bfeaff", vis(t, 0.3), w=900, maxw=420)
        bx = 600; by = 0.53 * H
        for k, (lab, v, colr) in enumerate([("WARM-WATER", 1.0, "#6a8ab0"), ("ANTARCTIC", 1.4, COBALT)]):
            hh = 200 * v * eout(prog(t, 0.6 + k * 0.6, 0.8))
            x = bx + k * 250
            rrect(c, x - 60, by - hh, 120, hh, 14, colr)
            TX(c, lab, x, by + 34, 25, "#ffffff", vis(t, 0.6 + k * 0.6), w=800, maxw=190)
        TX(c, "+40%", bx + 250, by - 330, 64, ACCENT, vis(t, 1.6), maxw=300)
        CH(c, "OELLERMANN ET AL., 2015", 740, 0.30 * H, vis(t, L(0, 0.5)), 22, bg=CHIP_O, dot=COBALT)
    elif mode == "you":
        hx, hy = 290, 0.52 * H
        human_fig(c, hx, hy, 330, "#2a5a6a")
        vp = vis(t, 0.3)
        for k, (x0, y0, x1, y1) in enumerate([(hx, hy - 260, hx - 90, hy - 120), (hx, hy - 260, hx + 90, hy - 120), (hx, hy - 200, hx - 30, hy + 40), (hx, hy - 200, hx + 30, hy + 40)]):
            line(c, x0, y0, x1, y1, COBALT, 8, vp)
        heart(c, hx, hy - 220, 26, COBALT, vp)
        gauge(c, 790, 0.45 * H, 200, lerp(0.85, 0.5, eout(prog(t, 0.8, 1.4))), "OXYGEN CARRIED", 1.0, colr=COBALT)
        TX(c, "NEED MORE OF IT?", 790, 0.52 * H, 30, "#ffffff", vis(t, L(0, 0.45)), maxw=460)
        stamp(c, "OUR BEST GUESS", W / 2 + 180, 0.27 * H, prog(t, L(0, 0.72), 0.35), 0.55, color=ACCENT, size=72, rot=-4)
    c.restore()
    if mode == "hook": kit.hook(c, W, H, t, S)


# ====================================================================== HOT-DAY LOOK (graphite + heat-scale stripes)
H_T, H_B = "#0d0f12", "#1d1a1a"
HEAT = ["#2b5fa8", "#5b8fd0", "#a9c8e8", "#f2e6d0", "#f4a36a", "#e2573a", "#a8192e"]
HOTC, WARM, COOLC, CHIP_H8 = "#ff5a3c", "#ffb35a", "#7fb2ff", "#2a1614"

def heat_col(v):
    """v 0..1 along the blue->red scale"""
    v = clamp(v) * (len(HEAT) - 1); k = min(int(v), len(HEAT) - 2)
    return mix(HEAT[k], HEAT[k + 1], v - k)

def _hbg(cc, W, H):
    fill_bg(cc, W, H, H_T, H_B)
    rng = random.Random(1940)
    n = 87; sw = W / n  # thin generic temperature-scale stripes along the top and bottom edges
    for i in range(n):
        v = clamp(0.15 + 0.75 * (i / n) ** 1.6 + rng.uniform(-0.12, 0.12))
        rect(cc, i * sw, 0, sw + 1, 0.06 * H, heat_col(v), 0.55)
        rect(cc, i * sw, 0.94 * H, sw + 1, 0.06 * H, heat_col(v), 0.55)
    cc.drawPaint(paint(shader=rad(W * 0.5, H * 0.42, H * 0.4, [(0, "#5a1a10", 0.25), (1, "#000000", 0)])))

def bg_hot(c, W, H, t):
    c.drawImage(cached_bg(W, H, "hot", _hbg), 0, 0)

def therm(c, x, y, h, v, a=1.0, colr=HOTC):
    w = h * 0.16
    rrect(c, x - w / 2 - 6, y - h / 2 - 6, w + 12, h + 12, (w + 12) / 2, "#ffffff", 0.85 * a)
    circle(c, x, y + h / 2 + w * 0.5, w * 1.1, "#ffffff", 0.85 * a)
    top = y + h / 2 - clamp(v) * h
    rrect(c, x - w / 2 + 5, top, w - 10, y + h / 2 - top + w * 0.3, (w - 10) / 2, colr, a)
    circle(c, x, y + h / 2 + w * 0.5, w * 0.82, colr, a)

def series(seed, n, base, amp, spike_at=None, spike=0.0):
    rng = random.Random(seed); v = base; out = []
    for i in range(n):
        v += (base - v) * 0.15 + rng.uniform(-amp, amp)
        b = v
        if spike_at is not None: b += spike * math.exp(-((i - spike_at) / 2.2) ** 2)
        out.append(b)
    return out

def chart(c, x0, y0, w, h, vals, vmin, vmax, prog_, colr=WARM, a=1.0, lw=4):
    k = max(2, int(len(vals) * clamp(prog_)))
    pts = [(x0 + w * i / (len(vals) - 1), y0 + h - h * (vals[i] - vmin) / (vmax - vmin)) for i in range(k)]
    c.drawPath(poly(pts, close=False), paint(colr, a, stroke=lw))
    return pts

def coral(c, x, y, s, colr, a=1.0, t=0.0):
    for k, (dx, ang, L) in enumerate([(-0.3, -20, 0.8), (0, 0, 1.0), (0.3, 20, 0.85), (-0.15, -40, 0.55), (0.18, 38, 0.6)]):
        an = math.radians(ang - 90 + 3 * math.sin(t + k))
        x1, y1 = x + dx * s + math.cos(an) * L * s, y + math.sin(an) * L * s
        line(c, x + dx * s * 0.4, y, x1, y1, colr, s * 0.14, a)
        circle(c, x1, y1, s * 0.1, mix(colr, "#ffffff", 0.3), a)

def ex8_hot(c, W, H, t, S):
    o = S.opts; mode = o.get("mode"); L = L_(S); d = S.dur
    bg_hot(c, W, H, t)
    c.save(); band_clip(c, W, H)
    if mode == "hook":
        ex, ey = W / 2 - 90, 0.43 * H
        pulse = 0.5 + 0.5 * math.sin(t * 3)
        circle(c, ex, ey, 260, HOTC, 0.18 + 0.1 * pulse, blur=60)
        blue_earth(c, ex, ey, 190, rot=200)
        circle(c, ex, ey, 194, HOTC, 0.5 + 0.3 * pulse, stroke=8, blur=6)
        therm(c, 860, 0.45 * H, 280, eout(prog(t, 0.3, 1.8)))
        TX(c, "> 2 °C", 860, 0.29 * H, 56, WARM, vis(t, 1.6), maxw=300)
    elif mode == "day":
        # calendar strip 15..26 Nov, the 18-23 streak lights up day by day
        x0, y0, cw = 75, 0.27 * H, 78
        TX(c, "NOVEMBER 2026", W / 2, y0 - 10, 30, "#ffffff", vis(t, 0.1), w=900, maxw=600)
        for k, dday in enumerate(range(15, 27)):
            x = x0 + k * (cw + 5); y = y0 + 40
            hot_ = 18 <= dday <= 23
            on = prog(t, 0.6 + (dday - 18) * 0.35, 0.3) if hot_ else 0
            rrect(c, x, y, cw, 100, 14, mix("#2a2c33", HOTC, on), vis(t, 0.1 + k * 0.03))
            text(c, str(dday), x + cw / 2, y + 50, 38, "#ffffff" if on > 0.5 else "#9aa3ad", vis(t, 0.1 + k * 0.03), w=900)
        sp = vis(t, 0.6 + 5 * 0.35 + 0.2)
        if sp > 0:
            xa = x0 + 3 * (cw + 5); xb = x0 + 8 * (cw + 5) + cw
            line(c, xa, y0 + 160, xb, y0 + 160, HOTC, 6, sp)
            TX(c, "18–23 NOV", (xa + xb) / 2, y0 + 200, 30, HOTC, sp, w=900, maxw=500)
        tv = L(0, 0.45)
        TX(c, "> 2 °C", 300, 0.50 * H, 96, WARM, vis(t, tv), maxw=420)
        TX(c, "ABOVE 1850–1900", 300, 0.50 * H + 80, 26, "#ffffff", vis(t, tv + 0.2), w=800, maxw=420)
        therm(c, 640, 0.49 * H, 170, eout(prog(t, tv, 1.2)) * 0.9)
        rrect(c, 760, 0.475 * H - 40, 270, 80, 40, CHIP_H8, vis(t, tv + 0.4))
        rrect(c, 760, 0.475 * H - 40, 270, 80, 40, WARM, vis(t, tv + 0.4), stroke=3)
        text(c, "PRELIMINARY", 895, 0.475 * H, 30, WARM, vis(t, tv + 0.4), w=900)
    elif mode == "record":
        x0, y0, w, h = 110, 0.27 * H, 860, 0.22 * H
        vals = series(7, 120, 1.55, 0.05)
        for i in range(84, 108):  # schematic streak above 2 C
            vals[i] = 2.08 + 0.1 * math.sin((i - 84) / 24 * math.pi) + 0.02 * math.sin(i * 1.7)
        y2 = y0 + h - h * (2.0 - 1.2) / (2.4 - 1.2)
        line(c, x0, y2, x0 + w, y2, "#ffffff", 3, 0.7, dash=([14, 10], 0))
        TX(c, "2 °C", x0 + 10, y2 - 30, 24, "#ffffff", 1, w=800, align="l", maxw=120)
        pts = chart(c, x0, y0, w, h, vals, 1.2, 2.4, prog(t, 0.0, 1.6), colr=WARM)
        if len(pts) > 108:
            xa, xb = pts[84][0], pts[107][0]
            rect(c, xa, y0 - 10, xb - xa, h + 20, HOTC, 0.15)
            TX(c, "NEVER BEFORE", (xa + xb) / 2 - 60, y0 - 40, 30, HOTC, vis(t, 1.4), w=900, maxw=400)
        tr = L(0, 0.5)
        if t > tr and len(pts) > 100:
            px, py = pts[96]; circle(c, px, py, 14, "#ffffff"); circle(c, px, py, 28 + 6 * math.sin(t * 5), "#ffffff", 0.7, stroke=4)
            stamp(c, "NEW DAILY RECORD", W / 2, 0.535 * H, prog(t, tr, 0.35), 0.6, color=WARM, size=80, rot=-4)
        TX(c, "SCHEMATIC", x0 + w - 10, y0 + h + 34, 22, "#cfd6e0", vis(t, 0.4), w=800, align="r", maxw=300)
    elif mode == "nino":
        tr = L(0, 0.45)
        # ocean cross-section: warm surface pool spreading east, stored heat rising
        sy = 0.33 * H; by_ = 0.54 * H
        rect(c, 60, sy, 960, by_ - sy, "#0f2f4a")
        sp = eout(prog(t, 0.2, 2.0))
        c.drawRect(skia.Rect.MakeLTRB(60, sy, 60 + 960 * (0.35 + 0.6 * sp), sy + 70), paint(shader=lin(60, 0, 1020, 0, [(0, HOTC, 0.9), (1, WARM, 0.6)])))
        for k in range(12):  # rising heat from below
            q = (t * 0.6 + k / 12) % 1
            x = 110 + (k * 337) % 880; y = lerp(by_ - 20, sy + 80, q)
            circle(c, x, y, 10, WARM, vis(t, tr) * (1 - q) * 0.9)
        for k in range(5):
            q = (t * 0.5 + k / 5) % 1
            arrow(c, 180 + k * 170, sy - 10, 180 + k * 170, sy - 10 - 60 * q, HOTC, 5, vis(t, tr) * (1 - q))
        TX(c, "ASIA", 70, sy - 40, 30, "#cfd6e0", 1, w=800, align="l", maxw=200)
        TX(c, "AMERICAS", 1010, sy - 40, 30, "#cfd6e0", 1, w=800, align="r", maxw=300)
        TX(c, "TROPICAL PACIFIC", W / 2, 0.255 * H, 32, "#ffffff", vis(t, 0.1), w=900, maxw=600)
        CH(c, "STORED OCEAN HEAT COMES OUT", W / 2, 0.57 * H, vis(t, tr + 0.3), 26, bg=CHIP_H8, dot=WARM)
    elif mode == "stack":
        bx, by = W / 2, 0.53 * H
        h1 = 300 * eout(prog(t, 0.1, 0.9))
        rrect(c, bx - 210, by - h1, 420, h1, 18, "#c2503a")
        text(c, "LONG-TERM", bx, by - h1 / 2 - 24, 40, "#ffffff", vis(t, 0.5), w=900)
        text(c, "WARMING", bx, by - h1 / 2 + 24, 40, "#ffffff", vis(t, 0.5), w=900)
        h2 = 90 * eback(prog(t, 1.2, 0.6))
        if h2 > 0:
            rrect(c, bx - 210, by - h1 - h2 - 8, 420, h2, 18, WARM)
            text(c, "+ EL NIÑO", bx, by - h1 - h2 / 2 - 8, 40, "#2a1614", clamp((h2 - 50) / 30), w=900)
        TX(c, "SCHEMATIC", bx + 300, by - 20, 24, "#cfd6e0", vis(t, 0.5), w=800, maxw=200)
    elif mode == "paris":
        x0, y0, w, h = 100, 0.27 * H, 880, 0.22 * H
        vals = series(11, 160, 1.4, 0.09, spike_at=120, spike=0.6)
        y2 = y0 + h - h * (2.0 - 0.9) / (2.2 - 0.9)
        line(c, x0, y2, x0 + w, y2, "#ffffff", 3, 0.75, dash=([14, 10], 0))
        TX(c, "2 °C", x0 + 10, y2 - 30, 24, "#ffffff", 1, w=800, align="l", maxw=120)
        chart(c, x0, y0, w, h, vals, 0.9, 2.2, prog(t, 0.0, 1.6), colr="#e07a5a", a=0.75, lw=3)
        ta = L(0, 0.45)
        if t > ta - 0.3:
            ya = y0 + h - h * (1.4 - 0.9) / (2.2 - 0.9)
            line(c, x0, ya, x0 + w * eout(prog(t, ta - 0.3, 1.0)), ya, COOLC, 8, vis(t, ta - 0.3))
            TX(c, "LONG-TERM ≈1.4 °C", x0 + w - 10, ya + 46, 30, COOLC, vis(t, ta), w=900, align="r", maxw=500)
        TX(c, "DAILY", x0 + w * 120 / 159, y0 - 10, 24, "#e07a5a", vis(t, 1.2), w=800, maxw=200)
        CH(c, "THE GOAL IS ABOUT DECADES, NOT DAYS", W / 2, 0.565 * H, vis(t, L(0, 0.75)), 24, bg=CHIP_H8, dot=COOLC)
    elif mode == "whatif":
        tc = L(0, 0.3); ti = L(0, 0.68)
        TX(c, "WHAT IF 2 °C WERE THE AVERAGE?", W / 2, 0.25 * H, 40, "#ffffff", vis(t, 0.1), maxw=960)
        cp = vis(t, tc - 0.2)
        if cp > 0:
            with Layer(c, cp):
                for k in range(3):
                    q = eout(prog(t, tc + 0.4, 1.2))
                    colr = mix(["#ff7a8a", "#c77dff", "#5fd3c6"][k], "#e8e4dc", q)
                    coral(c, 140 + k * 120, 0.47 * H, 72, colr, t=t)
                TX(c, "CORAL REEFS", 260, 0.33 * H, 30, "#ffffff", 1, w=900, maxw=420)
                TX(c, ">99% LOST", 260, 0.52 * H, 46, HOTC, vis(t, tc + 0.6), maxw=420)
        ip = vis(t, ti - 0.2)
        if ip > 0:
            with Layer(c, ip):
                ix, iy = 790, 0.42 * H
                circle(c, ix, iy, 120, "#1f4a7a")
                melt = 0.5 + 0.5 * math.sin(t * 1.5)
                circle(c, ix, iy, 80 * (1 - 0.6 * melt), "#eaf6ff", 0.95)
                TX(c, "ARCTIC SUMMER ICE", ix, 0.33 * H - 15, 28, "#ffffff", 1, w=900, maxw=420)
                TX(c, "ICE-FREE ≥1× A DECADE", ix, 0.52 * H, 30, COOLC, vis(t, ti + 0.4), maxw=440)
        CH(c, "IPCC SPECIAL REPORT, 2018", W / 2, 0.57 * H, vis(t, tc), 24, bg=CHIP_H8, dot=WARM)
    c.restore()
    if mode == "hook": kit.hook(c, W, H, t, S)

def planet_motif(c, W, H, t, S, cx, cy, s):
    circle(c, cx, cy, 300 * s, HOTC, 0.15, blur=60 * s)
    blue_earth(c, cx, cy, 230 * s, rot=120)

# ====================================================================== END CARDS
def meteor_motif(c, W, H, t, S, cx, cy, s):
    rx, ry = cx + 380 * s, cy - 330 * s  # radiant
    circle(c, rx, ry, 120 * s, "#9fd8ff", 0.12, blur=40 * s)
    rng = random.Random(13)
    dx, dy = -0.866, 0.5
    for k in range(9):
        q = (t * 0.55 + k / 9) % 1
        off = rng.uniform(-260, 120) * s
        x0, y0 = rx + off * 0.5 - rng.uniform(0, 200) * s, ry + off * 0.9 + rng.uniform(0, 120) * s
        L = rng.uniform(220, 360) * s
        hx, hy = x0 + dx * L * q * 1.6, y0 + dy * L * q * 1.6
        tx, ty = hx - dx * L, hy - dy * L
        al = math.sin(q * math.pi)
        c.drawLine(hx, hy, tx, ty, paint(shader=lin(hx, hy, tx, ty, [(0, "#ffffff", al), (1, "#7fd4ff", 0)]), stroke=7 * s))
        circle(c, hx, hy, 9 * s, "#ffffff", al); circle(c, hx, hy, 22 * s, "#bfe8ff", 0.4 * al, blur=8 * s)
    hy = cy + 230 * s; pts = []
    for i in range(41):
        x = W * i / 40; pts.append((x, hy - 40 * s * (0.6 * math.sin(x / W * 6.28 + 1.3) + 0.4 * math.sin(x / W * 17 + 0.4))))
    pts += [(W, H), (0, H)]
    c.drawPath(poly(pts), paint(shader=lin(0, hy - 40 * s, 0, hy + 420 * s, [(0, "#07061a", 1), (0.5, "#07061a", 0.85), (1, "#07061a", 0)])))

def lungs_motif(c, W, H, t, S, cx, cy, s, ink="#ffffff"):
    br = 1 + 0.05 * math.sin(t * 2.4)
    line(c, cx, cy - 200 * s, cx, cy - 60 * s, ink, 22 * s)
    for sx in (-1, 1):
        line(c, cx, cy - 60 * s, cx + sx * 70 * s, cy - 10 * s, ink, 16 * s)
        c.save(); c.translate(cx + sx * 150 * s, cy + 60 * s); c.scale(br, br)
        oval(c, 0, 0, 120 * s, 190 * s, "#ff8fa0", 0.9); oval(c, 0, 0, 120 * s, 190 * s, ink, 0.8, stroke=5 * s)
        c.restore()
    # bird-style air sacs (hint at the long-form)
    for k, (dx, dy) in enumerate([(-300, 150), (300, 150), (-280, -40), (280, -40)]):
        circle(c, cx + dx * s, cy + dy * s, (55 + 6 * math.sin(t * 2.4 + k)) * s, "#9fe0ff", 0.35)
        circle(c, cx + dx * s, cy + dy * s, (55 + 6 * math.sin(t * 2.4 + k)) * s, "#9fe0ff", 0.7, stroke=3 * s)

def ex8_end(c, W, H, t, S):
    look = S.opts.get("look", "gal")
    if look == "gal":
        bgf, motif, acc = (lambda c, W, H, t, S: bg_gal(c, W, H, t)), meteor_motif, TEAL
    elif look == "water":
        bgf, motif, acc = (lambda c, W, H, t, S: bg_water(c, W, H, t)), meteor_motif, AQUA
    elif look == "breath":
        bgf, motif, acc = (lambda c, W, H, t, S: bg_breath(c, W, H, t, top=True, S=S)), (lambda c, W, H, t, S, cx, cy, s: lungs_motif(c, W, H, t, S, cx, cy, s, ink=INK)), CORAL
    elif look == "hot":
        bgf, motif, acc = (lambda c, W, H, t, S: bg_hot(c, W, H, t)), planet_motif, WARM
    else:
        bgf, motif, acc = (lambda c, W, H, t, S: bg_octo(c, W, H, t)), lungs_motif, "#7fe3ff"
    kit.end_short(c, W, H, t, S, bgf, motif, dict(accent=acc))

SCENES = {k: v for k, v in globals().items() if k.startswith("ex8_") and callable(v)}
