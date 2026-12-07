"""Batch 09 scenes: What If You Had a Tardigrade's Superpowers? (+ teaser Short and "tardigrades on the Moon" Short).

Look: "darkfield microscope". Deep aubergine background with a glowing circular microscope field, a faint reticle
and scale ticks, drifting cyan motes and lime moss fronds at the edges. The water bear is an original design: a
peach, segmented, plump body, eight stubby legs with cream claws, eyespots and a snout; it morphs into a wrinkly
amber TUN (tun=0..1). Colour code: CYAN = water, MINT = alive/revived, GREY = dead, GLASS = glassy state,
AMBER = dried tun, ROSE = human cells, yellow #FFC93C chips for key numbers.
short_b9_moonbears has its own "lunar grey" look (black sky, grey regolith, hot-orange impact accents).
Every scene draws on a virtual 1920x1080 stage. In Shorts the stage is scaled into the 0.255H..0.58H band and text
sizes are multiplied by ts=1.75. Panels are time-ordered; Shorts pick panels by name through opts["seq"].
"""
import math, random
import skia
from common2 import *
import geo
import scenes_b3_kit as kit

VW, VH = 1920, 1080
AUB_T, AUB_B = "#140a1f", "#2c1538"; FIELD = "#4a2b63"
INK = "#1a0f2c"; CHIPBG = "#2a1840"; WHITE = "#ffffff"; SOFT = "#d9cdea"
CYAN = "#5fe3ff"; MINT = "#7ff0c0"; GREY = "#8a8296"; GLASS = "#c4f6ff"; AMBER = "#d9a066"; AMBER_D = "#9c6a3c"
PEACH = "#f8c39b"; PEACH_D = "#d98f68"; CREAM = "#fff1dc"; MOSS = "#9ccf5e"; MOSS_D = "#4f7d3a"
ROSE = "#ff8fb4"; RED = "#ff5a5a"; GREEN = "#5fdc8a"; YEL = ACCENT; LAV = "#b9a3ff"
# moon Short
MN_T, MN_B = "#04050a", "#191a22"; REG = "#8d8b92"; REG_D = "#5a5860"; HOT = "#ff8a3d"

# ------------------------------------------------------------------ stage + text helpers
class Stage:
    """z > 1 (moon Short) zooms the stage in Shorts: virtual x 160..1760 and y 13..1065 stay visible."""
    def __init__(self, c, S, z=1.0): self.c, self.S, self.z = c, S, z
    def __enter__(self):
        c, S = self.c, self.S; c.save()
        if S.P:
            sc = S.W * 0.96 / VW * self.z
            top = (0.255 * S.H + (0.325 * S.H - VH * sc) / 2) if self.z == 1 else 0.40 * S.H - VH * sc / 2
            c.translate(S.W / 2 - VW * sc / 2, top); c.scale(sc, sc)
        else:
            c.scale(S.W / VW, S.W / VW)
        return 1.75 if S.P else 1.0
    def __exit__(self, *e): self.c.restore()

def C(c, s, x, y, p, ts, size=34, yellow=False, **kw):
    kw.setdefault("bg", ACCENT if yellow else CHIPBG); kw.setdefault("fg", INK if yellow else WHITE); kw.setdefault("a", 0.97)
    def width(sz):
        f = sz * 1.15; return tw(s, f, 700, "Inter") + 2 * f * 0.62 + (f * 0.9 if kw.get("dot") else 0)
    sz = size * ts
    while width(sz) > 1840 and sz > 12: sz *= 0.95
    wd = width(sz); al = kw.get("align", "c")
    left = x - wd / 2 if al == "c" else (x if al == "l" else x - wd)
    x += max(0, 30 - left) - max(0, left + wd - 1890)
    chip(c, s, x, y, p, sz, **kw)

def T(c, s, x, y, size, ts, colr=WHITE, a=1.0, w=900, maxw=1800, stroke_col=INK, **kw):
    if a <= 0: return
    fam = kw.pop("fam", "Inter Display"); al = kw.get("align", "c")
    if ts > 1 and al == "c": maxw = min(max(maxw, 600) * 1.2, 2 * min(x, VW - x) - 40)
    sz = fit(s, maxw, size * ts, w, fam)
    text(c, s, x, y, sz, colr, a, w=w, fam=fam, stroke=kw.pop("stroke", 7 * ts), stroke_col=stroke_col, **kw)
    text(c, s, x, y, sz, colr, a, w=w, fam=fam, **kw)

def NOTE(c, s, x, y, ts, a=1.0, size=22, **kw):
    T(c, s, x, y, size, ts, SOFT, a, w=600, fam="Inter", maxw=900, **kw)

_BG = {}
def bg_img(W, H, look="micro"):
    k = (W, H, look)
    if k not in _BG:
        surf = skia.Surface(W, H); cc = surf.getCanvas(); M = max(W, H)
        if look == "micro":
            fill_bg(cc, W, H, AUB_T, AUB_B)
            cx, cy = W / 2, H * (0.5 if W > H else 0.42); R = min(W, H) * (0.46 if W > H else 0.48)
            cc.drawPaint(paint(shader=rad(cx, cy, R * 1.25, [(0, FIELD, 0.85), (0.75, FIELD, 0.35), (1, FIELD, 0)])))
            cc.drawCircle(cx, cy, R, paint(CYAN, 0.10, stroke=M / 500))
            for i in range(72):  # reticle ticks
                an = i / 72 * 2 * math.pi; L = R * (0.04 if i % 6 == 0 else 0.018)
                cc.drawLine(cx + math.cos(an) * R, cy + math.sin(an) * R, cx + math.cos(an) * (R - L), cy + math.sin(an) * (R - L), paint(CYAN, 0.16, stroke=M / 900))
            rng = random.Random(5)
            for _ in range(28):  # soft bokeh cells
                x, y = rng.random() * W, rng.random() * H; r = rng.uniform(0.01, 0.05) * M
                cc.drawCircle(x, y, r, paint(rng.choice([CYAN, MINT, LAV]), rng.uniform(0.03, 0.08), blur=r * 0.35))
            # moss fronds in the corners
            for (bx, by, sgn) in ((0.0, 1.0, 1), (1.0, 1.0, -1), (0.0, 0.0, 1)):
                for j in range(9):
                    x0 = bx * W + sgn * (j * 0.018 * M); y0 = by * H
                    ln = rng.uniform(0.08, 0.17) * M; ang = (-math.pi / 2 if by > 0.5 else math.pi / 2) + sgn * rng.uniform(0.15, 0.6)
                    x1 = x0 + math.cos(ang) * ln; y1 = y0 + math.sin(ang) * ln
                    cc.drawLine(x0, y0, x1, y1, paint(MOSS_D, 0.35, stroke=M / 450))
                    for q in range(1, 7):
                        f = q / 7; px, py = lerp(x0, x1, f), lerp(y0, y1, f)
                        for s_ in (-1, 1):
                            cc.drawLine(px, py, px + math.cos(ang + s_ * 0.8) * M * 0.012, py + math.sin(ang + s_ * 0.8) * M * 0.012, paint(MOSS, 0.22, stroke=M / 700))
            cc.drawPaint(paint(shader=rad(W / 2, H / 2, M * 0.75, [(0.55, "#000000", 0), (1, "#000000", 0.55)])))
        else:  # moon
            fill_bg(cc, W, H, MN_T, MN_B)
            rng = random.Random(11)
            for _ in range(int(W * H / 5000)):
                x, y = rng.random() * W, rng.random() * H
                cc.drawCircle(x, y, rng.uniform(0.5, 1.7) * M / 1920, paint("#ffffff", rng.uniform(0.15, 0.8)))
        _BG[k] = surf.makeImageSnapshot()
    return _BG[k]

def motes(c, W, H, t, a=1.0):
    M = max(W, H)
    for i in range(18):
        rng = random.Random(i * 7 + 1)
        x = ((rng.random() + t * 0.008 * rng.uniform(0.5, 1.5)) % 1.1 - 0.05) * W
        y = (rng.random() + 0.02 * math.sin(t * 0.5 + i)) * H
        circle(c, x, y, M * rng.uniform(0.0012, 0.003), rng.choice([CYAN, MINT, CREAM]), 0.35 * a)

def bg(c, W, H, t, look="micro"):
    c.drawImage(bg_img(W, H, look), 0, 0)
    if look == "micro": motes(c, W, H, t)
    elif H > W: moon_ground(c, W, 0.70 * H, H, t, 0.8)

def run_panels(c, W, H, t, S, items, look="micro"):
    bg(c, W, H, t, look)
    for i, (t0, fn) in enumerate(items):
        t1 = items[i + 1][0] if i + 1 < len(items) else None
        if t1 is not None and t >= t1 + 0.5: continue
        a = phase(t, t0 if i > 0 else None, t1)
        if a <= 0.003: continue
        with Layer(c, a) as on:
            if not on: continue
            if S.P: c.clipRect(skia.Rect.MakeLTRB(0, 0.215 * H, W, 0.59 * H))
            if i > 0 and t < t0 + 0.55: bg(c, W, H, t, look)
            with Stage(c, S, 1.25 if look == "moon" else 1.0) as ts:
                fn(c, ts)
    kit.hook(c, W, H, t, S)

def go(c, W, H, t, S, default, look="micro"):
    seq = S.opts.get("seq")
    sched = [(S.dur * i / len(seq) if i else 0.0, nm) for i, nm in enumerate(seq)] if seq else default
    items = []
    for i, (t0, nm) in enumerate(sched):
        t1 = sched[i + 1][0] if i + 1 < len(sched) else S.dur
        items.append((t0, (lambda f, a, b: (lambda c, ts: f(c, ts, t - a, b - a, t, S)))(PANELS[nm], t0, t1)))
    run_panels(c, W, H, t, S, items, look)

def lsched(S, names, lines=None, lead=0.3):
    lines = lines if lines is not None else list(range(len(names)))
    if S.n() < max(lines) + 1:
        return [(S.dur * k / len(names), nm) for k, nm in enumerate(names)]
    return [(0.0 if k == 0 else max(0.0, S.ls(li) - lead), nm) for k, (nm, li) in enumerate(zip(names, lines))]

PANELS = {}
def panel(fn):
    PANELS[fn.__name__[2:]] = fn; return fn

# ------------------------------------------------------------------ props
def bear(c, x, y, s, t, a=1.0, face=1, walk=1.0, tun=0.0, col=PEACH, eye=True, glow=0.0, grey=0.0):
    """original water-bear design. (x, y) = body centre, s = size unit (body is ~2.6 s long)."""
    if a <= 0: return
    tun = clamp(tun); body = mix(mix(col, AMBER, tun), GREY, grey); dark = mix(mix(PEACH_D, AMBER_D, tun), "#5d566a", grey)
    o = max(2.0, s * 0.06)
    with Layer(c, a):
        c.save(); c.translate(x, y); c.scale(face * (1 - 0.36 * tun), 1 - 0.12 * tun)
        if glow > 0: circle(c, 0, 0, s * 1.9, MINT, 0.25 * glow, blur=s * 0.6)
        segs = [(-1.0, 0.40, 0.42), (-0.52, 0.46, 0.5), (-0.02, 0.47, 0.53), (0.48, 0.44, 0.5)]
        hx = 0.95 - 0.5 * tun
        legx = [-0.86, -0.42, 0.04, 0.5]; L = (1 - tun) * 0.33
        def legs(far):
            for i, lx in enumerate(legx):
                if L <= 0.02: break
                ph = math.sin(t * 5.0 + i * 1.7 + (math.pi if far else 0)) * walk
                bx = (lx + (0.07 if far else 0)) * s; by = 0.3 * s
                ex = bx + (ph * 0.13 - (0.12 if i == 0 else 0)) * s; ey = by + L * s - abs(ph) * 0.04 * s
                lc = mix(body, "#000000", 0.22) if far else body
                c.drawLine(bx, by, ex, ey, paint(INK, 1, stroke=s * 0.27 + 2 * o))
                c.drawLine(bx, by, ex, ey, paint(lc, 1, stroke=s * 0.27))
                for k in (-1, 0, 1):  # claws
                    cx_, cy_ = ex + k * s * 0.06, ey + s * 0.1
                    p = skia.Path(); p.moveTo(ex + k * s * 0.05, ey + s * 0.06); p.quadTo(cx_ + s * 0.05, cy_ + s * 0.02, cx_ + s * 0.09, cy_ - s * 0.02)
                    c.drawPath(p, paint(INK, 1, stroke=s * 0.06)); c.drawPath(p, paint(CREAM, 1, stroke=s * 0.03))
        legs(True)
        # outline pass then fill pass (gives a clean union outline)
        shapes = [(sx * s, 0, rx * s, ry * s) for sx, rx, ry in segs] + [(hx * s, -0.04 * s, 0.38 * s, 0.37 * s)]
        for (cx_, cy_, rx, ry) in shapes: oval(c, cx_, cy_, rx + o, ry + o, INK)
        for (cx_, cy_, rx, ry) in shapes: oval(c, cx_, cy_, rx, ry, body)
        # belly shade + back highlight
        c.save(); c.clipRect(skia.Rect.MakeLTRB(-2 * s, 0.18 * s, 2 * s, 1 * s))
        for (cx_, cy_, rx, ry) in shapes: oval(c, cx_, cy_, rx, ry, dark, 0.35)
        c.restore()
        for (cx_, cy_, rx, ry) in shapes[:4]: oval(c, cx_ - rx * 0.1, cy_ - ry * 0.45, rx * 0.55, ry * 0.18, "#ffffff", 0.22)
        for sx in (-0.76, -0.28, 0.24, 0.72):  # segment creases
            p = skia.Path(); p.moveTo(sx * s, -0.45 * s); p.quadTo((sx + 0.06) * s, 0, sx * s, 0.42 * s)
            c.drawPath(p, paint(dark, 0.8, stroke=s * 0.035))
        if tun > 0.25:  # wrinkles of the dried tun
            w_ = clamp((tun - 0.25) / 0.6)
            for k in range(9):
                yy = (-0.38 + k * 0.095) * s
                p = skia.Path(); p.moveTo(-1.25 * s, yy)
                for q in range(1, 9): p.lineTo((-1.25 + q * 0.25) * s, yy + math.sin(q * 2.1 + k) * 0.03 * s)
                c.drawPath(p, paint(AMBER_D, 0.5 * w_, stroke=s * 0.025))
        if tun < 0.6:  # snout + eyespot
            sa = 1 - tun / 0.6
            rrect(c, (hx + 0.26) * s, -0.06 * s, 0.2 * s, 0.16 * s, 0.08 * s, INK, sa)
            rrect(c, (hx + 0.27) * s, -0.04 * s, 0.17 * s, 0.12 * s, 0.06 * s, mix(body, "#ffffff", 0.15), sa)
            circle(c, (hx + 0.43) * s, 0.02 * s, 0.03 * s, INK, sa)
            if eye:
                circle(c, (hx + 0.1) * s, -0.14 * s, 0.065 * s, INK, sa); circle(c, (hx + 0.12) * s, -0.16 * s, 0.022 * s, "#ffffff", sa)
        c.restore()
        # near legs drawn after body so they overlap the belly
        c.save(); c.translate(x, y); c.scale(face * (1 - 0.36 * tun), 1 - 0.12 * tun); legs(False); c.restore()

def lens(c, x, y, r, a=1.0, colr=CYAN):
    """microscope field ring with ticks (the video's motif)."""
    if a <= 0: return
    circle(c, x, y, r, FIELD, 0.35 * a); circle(c, x, y, r, colr, 0.55 * a, stroke=6)
    circle(c, x, y, r + 14, INK, 0.7 * a, stroke=14)
    for i in range(48):
        an = i / 48 * 2 * math.pi; L = r * (0.07 if i % 4 == 0 else 0.035)
        line(c, x + math.cos(an) * r, y + math.sin(an) * r, x + math.cos(an) * (r - L), y + math.sin(an) * (r - L), colr, 3, 0.5 * a)

def droplet(c, x, y, r, a=1.0, colr=CYAN):
    if a <= 0 or r <= 0: return
    p = skia.Path(); p.moveTo(x, y - r * 1.5)
    p.cubicTo(x + r * 0.5, y - r * 0.8, x + r, y - r * 0.3, x + r, y + r * 0.1)
    p.cubicTo(x + r, y + r * 0.7, x + r * 0.55, y + r, x, y + r)
    p.cubicTo(x - r * 0.55, y + r, x - r, y + r * 0.7, x - r, y + r * 0.1)
    p.cubicTo(x - r, y - r * 0.3, x - r * 0.5, y - r * 0.8, x, y - r * 1.5); p.close()
    c.drawPath(p, paint(colr, 0.85 * a)); c.drawPath(p, paint(INK, a, stroke=max(2, r * 0.08)))
    oval(c, x - r * 0.35, y - r * 0.1, r * 0.15, r * 0.3, "#ffffff", 0.6 * a)

def blobpath(x, y, r, wob=0.0, seed=0, n=40):
    rng = random.Random(seed); ph = [rng.random() * 6.28 for _ in range(3)]
    pts = []
    for k in range(n):
        an = k / n * 2 * math.pi
        rr = r * (1 + wob * (0.5 * math.sin(an * 5 + ph[0]) + 0.3 * math.sin(an * 9 + ph[1]) + 0.2 * math.sin(an * 3 + ph[2])))
        pts.append((x + math.cos(an) * rr, y + math.sin(an) * rr))
    return poly(pts)

def cell(c, x, y, r, t=0.0, a=1.0, dense=1.0, dry=0.0, glass=0.0, alive=1.0, kind="tardi", seed=1, glow=0.0):
    """a cell; kind 'tardi' (peach) or 'human' (rose). dry shrinks and wrinkles it; alive=0 greys it out."""
    if a <= 0: return
    dry = clamp(dry); base = PEACH if kind == "tardi" else ROSE
    fillc = mix(base, GREY, 1 - alive); rr = r * (1 - 0.38 * dry)
    if glow > 0: circle(c, x, y, rr * 1.5, MINT, 0.35 * glow * a, blur=rr * 0.4)
    pth = blobpath(x, y, rr, 0.03 + 0.12 * dry, seed)
    c.drawPath(pth, paint(fillc, 0.28 * a)); c.drawPath(pth, paint(mix(fillc, "#ffffff", 0.3), a, stroke=max(2, r * 0.05)))
    circle(c, x + rr * 0.15, y - rr * 0.1, rr * 0.26, mix(fillc, INK, 0.25), 0.55 * a)  # nucleus
    rng = random.Random(seed * 13 + 5); n = int(10 + 50 * dense)
    for k in range(n):
        an = rng.random() * 6.28; d = rng.random() ** 0.6 * rr * 0.8
        px, py = x + math.cos(an) * d, y + math.sin(an) * d
        kk = k % 3
        if kk == 0: circle(c, px, py, rr * 0.035, YEL, 0.9 * a * (0.5 + 0.5 * alive))           # ribosomes
        elif kk == 1: circle(c, px, py, rr * 0.06, mix(fillc, "#ffffff", 0.5), 0.8 * a)            # granules
        else: circle(c, px, py, rr * 0.075, "#ffe08a", 0.55 * a * (0.5 + 0.5 * alive))             # lipid droplets
    if glass > 0:
        c.save(); c.clipPath(pth, doAntiAlias=True)
        rng = random.Random(seed + 99)
        for k in range(14):
            px, py = x + rng.uniform(-1, 1) * rr, y + rng.uniform(-1, 1) * rr; s_ = rr * rng.uniform(0.25, 0.5)
            c.drawPath(poly([(px, py - s_), (px + s_ * 0.9, py + s_ * 0.5), (px - s_ * 0.9, py + s_ * 0.5)]), paint(GLASS, 0.18 * glass * a))
            c.drawPath(poly([(px, py - s_), (px + s_ * 0.9, py + s_ * 0.5), (px - s_ * 0.9, py + s_ * 0.5)]), paint("#ffffff", 0.35 * glass * a, stroke=2))
        c.restore()

def dish(c, x, y, r, a=1.0):
    circle(c, x, y, r, "#ffffff", 0.06 * a); circle(c, x, y, r, "#ffffff", 0.5 * a, stroke=6); circle(c, x, y, r * 0.93, "#ffffff", 0.18 * a, stroke=3)
    p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(x - r * 0.85, y - r * 0.85, r * 1.7, r * 1.7), 200, 50)
    c.drawPath(p, paint("#ffffff", 0.45 * a, stroke=8))

def ribosome(c, x, y, s, on=True, a=1.0):
    colr = YEL if on else GREY
    if on: circle(c, x, y, s * 1.4, YEL, 0.25 * a, blur=s * 0.5)
    oval(c, x, y + s * 0.25, s * 0.85, s * 0.55, colr, a); circle(c, x + s * 0.1, y - s * 0.35, s * 0.5, mix(colr, "#ffffff", 0.25), a)
    oval(c, x, y + s * 0.25, s * 0.85, s * 0.55, INK, a, stroke=max(1.5, s * 0.08)); circle(c, x + s * 0.1, y - s * 0.35, s * 0.5, INK, a, stroke=max(1.5, s * 0.08))
    if not on:  # blocked: a little bar across the catalytic centre
        rrect(c, x - s * 0.9, y - s * 0.05, s * 1.8, s * 0.26, s * 0.1, "#3c3550", a)

def figure(c, x, y, h, colr=CYAN, a=1.0, curl=0.0, fillc=None, wave=0.0):
    """friendly 'you' figure standing on (x, y); curl -> 1 rolls it into a wrinkly ball (a human tun)."""
    if a <= 0: return
    curl = clamp(curl); fc = fillc or mix(colr, INK, 0.55)
    with Layer(c, a):
        if curl < 0.999:
            k = 1 - curl
            bh = h * (0.55 * k + 0.3 * curl); bw = h * (0.24 + 0.1 * curl)
            by = y - h * 0.25 * k - bh
            # legs
            for s_ in (-1, 1):
                line(c, x + s_ * bw * 0.25, y - h * 0.3 * k, x + s_ * bw * 0.3, y - h * 0.3 * k + h * 0.3 * k, INK, h * 0.1 + 6, k)
                line(c, x + s_ * bw * 0.25, y - h * 0.3 * k, x + s_ * bw * 0.3, y - h * 0.3 * k + h * 0.3 * k, fc, h * 0.1, k)
            # arms
            for s_ in (-1, 1):
                up = wave if s_ > 0 else 0
                ex = x + s_ * (bw * 0.8 + h * 0.08 * k); ey = by + h * 0.35 * k - up * h * 0.4
                line(c, x + s_ * bw * 0.45, by + h * 0.08, ex, ey, INK, h * 0.08 + 6, k); line(c, x + s_ * bw * 0.45, by + h * 0.08, ex, ey, fc, h * 0.08, k)
            rrect(c, x - bw / 2, by, bw, bh, bw / 2, INK, 1); rrect(c, x - bw / 2 + 3, by + 3, bw - 6, bh - 6, bw / 2 - 3, fc, 1)
            hy = by - h * 0.13 * k + h * 0.12 * curl
            circle(c, x, hy, h * 0.12 + 3, INK); circle(c, x, hy, h * 0.12, fc)
            circle(c, x + h * 0.04, hy - h * 0.02, h * 0.016, "#ffffff", k)
            rrect(c, x - bw / 2, by, bw, bh, bw / 2, colr, 0.8, stroke=3)
        if curl > 0.6:
            q = (curl - 0.6) / 0.4; r = h * 0.28
            cy = y - r
            with Layer(c, q):
                pth = blobpath(x, cy, r, 0.05, 3)
                c.drawPath(pth, paint(AMBER, 1)); c.drawPath(pth, paint(INK, 1, stroke=6))
                for kk in range(6):
                    yy = cy - r * 0.6 + kk * r * 0.24
                    p = skia.Path(); p.moveTo(x - r * 0.8, yy); p.quadTo(x, yy + r * 0.12, x + r * 0.8, yy)
                    c.drawPath(p, paint(AMBER_D, 0.7, stroke=4))
                oval(c, x - r * 0.3, cy - r * 0.45, r * 0.3, r * 0.12, "#ffffff", 0.25)

def sunburst(c, x, y, r, t, a=1.0, colr="#ffd166"):
    if a <= 0: return
    circle(c, x, y, r * 2.2, colr, 0.15 * a, blur=r * 0.6)
    for k in range(12):
        an = k / 12 * 2 * math.pi + t * 0.2
        line(c, x + math.cos(an) * r * 1.25, y + math.sin(an) * r * 1.25, x + math.cos(an) * r * 1.7, y + math.sin(an) * r * 1.7, colr, r * 0.12, a)
    circle(c, x, y, r, colr, a); circle(c, x, y, r, INK, a, stroke=5)

def counter(lt, t0, d, v0, v1):
    return int(round(lerp(v0, v1, eout(prog(lt, t0, d)))))

def egg(c, x, y, s, a=1.0, hatched=0.0):
    oval(c, x, y, s * 0.7, s, CREAM, a); oval(c, x, y, s * 0.7, s, INK, a, stroke=3)
    for k in range(5):
        an = k / 5 * 6.28; circle(c, x + math.cos(an) * s * 0.45, y + math.sin(an) * s * 0.65, s * 0.12, "#e6d2b5", a)
    if hatched > 0:
        p = skia.Path(); p.moveTo(x - s * 0.7, y - s * 0.1)
        for k in range(6): p.lineTo(x - s * 0.7 + (k + 1) * s * 0.24, y - s * 0.1 + (s * 0.18 if k % 2 == 0 else -s * 0.05))
        c.drawPath(p, paint(INK, a * hatched, stroke=3))

def bolt(c, x, y, s, a=1.0, colr="#e9e4ff"):
    c.drawPath(poly([(x, y - s), (x + s * 0.35, y - s * 0.1), (x + s * 0.05, y - s * 0.1), (x + s * 0.3, y + s), (x - s * 0.35, y + s * 0.05), (x - s * 0.05, y + s * 0.05)]), paint(colr, a))

_GL = {}
def globe_c(c, x, y, R, rot, tilt=18, a=1.0):
    """geo.globe with the rendered image cached (static rot), so long panels stay cheap."""
    R = max(4, int(R) // 4 * 4); k = (R, rot, tilt)
    if k not in _GL:
        _GL[k] = skia.Image.fromarray(geo.globe_img(R, rot, tilt), colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    circle(c, x, y, R * 1.08, "#6fb6ff", 0.3 * a, blur=R * 0.07)
    p = skia.Paint(); p.setAlphaf(a)
    c.drawImageRect(_GL[k], skia.Rect.MakeXYWH(x - R, y - R, 2 * R, 2 * R), skia.SamplingOptions(skia.FilterMode.kLinear), p)

# ------------------------------------------------------------------ title / card / end
def td9_title(c, W, H, t, S):
    u = S.u; o = S.opts; bg(c, W, H, t)
    cx, cy = W / 2, (0.38 if not S.P else 0.36) * H; R = (330 if not S.P else 300) * u
    lens(c, cx, cy, R)
    c.save(); c.clipPath(blobpath(cx, cy, R, 0, 0), doAntiAlias=True)
    bear(c, cx + lerp(-0.3, 0.1, t / max(S.dur, 1)) * R, cy + 20 * u, 115 * u, t)
    c.restore()
    p1 = prog(t, 0.15, 0.4); p2 = prog(t, 0.6, 0.4)
    yy = 0.76 * H if not S.P else 0.6 * H
    sz = fit(o["l1"], W * 0.9, 96 * u, 900)
    text(c, o["l1"], W / 2, yy + (1 - eout(p1)) * 30 * u, sz, WHITE, p1, w=900, stroke=8 * u, stroke_col=INK)
    text(c, o["l1"], W / 2, yy + (1 - eout(p1)) * 30 * u, sz, WHITE, p1, w=900)
    sz2 = fit(o["l2"], W * 0.92, 112 * u, 900)
    text(c, o["l2"], W / 2, yy + 125 * u + (1 - eout(p2)) * 30 * u, sz2, YEL, p2, w=900, stroke=10 * u, stroke_col=INK)
    text(c, o["l2"], W / 2, yy + 125 * u + (1 - eout(p2)) * 30 * u, sz2, YEL, p2, w=900)

def td9_card(c, W, H, t, S):
    u = S.u; o = S.opts; txt = o["text"]; bg(c, W, H, t)
    c.save(); z = 1 + 0.05 * t / S.dur; c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
    with Layer(c, 0.35): lens(c, W / 2, H / 2, 380 * u)
    big = 160 * u; p = eout(prog(t, 0.0, 0.35))
    sz = fit(txt, W * 0.86, big, 900)
    chip(c, o.get("label", ""), W / 2, H / 2 - 150 * u, prog(t, 0.05, 0.4), 30 * u, bg=CHIPBG)
    text(c, txt, W / 2, H / 2 + (1 - p) * 40 * u, sz, WHITE, p, w=900, stroke=12 * u, stroke_col=INK)
    text(c, txt, W / 2, H / 2 + (1 - p) * 40 * u, sz, WHITE, p, w=900)
    lw = W * 0.3 * eout(prog(t, 0.2, 0.6)); line(c, W / 2 - lw / 2, H / 2 + 120 * u, W / 2 + lw / 2, H / 2 + 120 * u, CYAN, 8 * u)
    bear(c, W / 2 + lw / 2 + 40 * u, H / 2 + 95 * u, 22 * u, t, a=prog(t, 0.6, 0.3))
    c.restore()

def td9_end(c, W, H, t, S):
    u = S.u; o = S.opts; bg(c, W, H, t)
    cx, cy, R = W / 2, 0.64 * H, 300 * u
    lens(c, cx, cy, R)
    c.save(); c.clipPath(blobpath(cx, cy, R, 0, 0), doAntiAlias=True)
    q = (t * 0.25) % 1
    bear(c, cx - 60 * u, cy + 30 * u, 105 * u, t, walk=0.3)
    cell(c, cx + 180 * u, cy - 130 * u, 60 * u, t, glow=0.6, seed=4)
    c.restore()
    p = prog(t, 0.2, 0.5); sz = fit(o["q"], W * 0.9, 96 * u, 900)
    text(c, o["q"], W / 2, 0.16 * H, sz, YEL, p, w=900, stroke=10 * u, stroke_col=INK); text(c, o["q"], W / 2, 0.16 * H, sz, YEL, p, w=900)
    text(c, "Tell me in the comments", W / 2, 0.27 * H, 44 * u, WHITE, prog(t, 0.6, 0.5), w=700, fam="Inter")

def td9_endshort(c, W, H, t, S):
    u = S.u; o = S.opts; look = "moon" if o.get("look") == "moon" else "micro"
    bg(c, W, H, t, look)
    cx, cy = W / 2, 0.42 * H
    if look == "moon":
        moon_ground(c, W, 0.52 * H, H, t)
        globe_c(c, int(W * 0.78), int(0.3 * H), int(80 * u), rot=20, tilt=15)
        bear(c, cx - 20 * u, 0.47 * H, 110 * u, t, walk=0.6)
    else:
        lens(c, cx, cy, 300 * u)
        c.save(); c.clipPath(blobpath(cx, cy, 300 * u, 0, 0), doAntiAlias=True)
        bear(c, cx, cy + 20 * u, 120 * u, t, walk=0.6)
        c.restore()
    p = prog(t, 0.1, 0.4); sz = fit(o["top"], W * 0.9, 96 * u, 900)
    text(c, o["top"], W / 2, 0.21 * H, sz, WHITE, p, w=900, stroke=12 * u, stroke_col=INK)
    text(c, o["top"], W / 2, 0.21 * H, sz, WHITE, p, w=900)
    chip(c, "FULL VIDEO ON THE CHANNEL", W / 2, 0.14 * H, vis(t, S.lt(0, 0.4)), 44 * u, bg=ACCENT, fg=INK, a=1)

# ================================================================== PANELS (virtual 1920x1080 stage)
# hook ------------------------------------------------------------------
@panel
def p_news(c, ts, lt, d, t, S):
    q = eout(prog(lt, 0.0, 0.8)); x0, y0 = 560, 170 + (1 - q) * 120
    rrect(c, x0, y0, 800, 760, 24, "#f7f2ea", 0.97 * q); rrect(c, x0, y0, 800, 760, 24, INK, q, stroke=5)
    T(c, "NATURE · 2 DECEMBER 2026", 960, y0 + 70, 30, ts, INK, q, w=800, fam="Inter", stroke=0, maxw=700)
    for k, ln in enumerate(("Pre-adapted translation-inert", "cytoplasm underlies tardigrade", "anhydrobiosis")):
        T(c, ln, 960, y0 + 150 + k * 52, 40, ts, INK, q, w=800, stroke=0, maxw=720)
    for k in range(5):
        rrect(c, x0 + 60, y0 + 330 + k * 34, 380 + (k % 2) * 60, 12, 6, "#c9c2d4", q)
    rrect(c, x0 + 520, y0 + 320, 220, 220, 16, AUB_B, q)
    cell(c, x0 + 630, y0 + 430, 80, lt, a=q, seed=3)
    for k in range(3):
        rrect(c, x0 + 60, y0 + 520 + k * 34, 400, 12, 6, "#c9c2d4", q)
    C(c, "VIENNA", x0 + 400, y0 + 680, vis(lt, 0.8), ts, size=30, dot=CYAN)
    bear(c, 1520, 840, 90, t, a=vis(lt, 1.2), face=-1)

@panel
def p_dry(c, ts, lt, d, t, S):
    dish(c, 960, 520, 380)
    dr = eout(prog(lt, 0.6, d * 0.45)); wet = prog(lt, d * 0.72, 0.6)
    rng = random.Random(2)
    for k in range(12):
        an = k / 12 * 6.28 + 0.3; rr = 120 + (k % 3) * 70
        cell(c, 960 + math.cos(an) * rr, 520 + math.sin(an) * rr, 58, lt, dry=dr * (1 - wet * 0.0), seed=k)
    dropy = lerp(-60, 480, ein(prog(lt, d * 0.62, 0.45)))
    if prog(lt, d * 0.62, 0.45) < 1: droplet(c, 960, dropy, 60, vis(lt, d * 0.6))
    if wet > 0:
        for k in range(3):
            rr = 380 * clamp(wet * 1.4 - k * 0.2)
            circle(c, 960, 520, rr, CYAN, 0.5 * (1 - clamp(wet * 1.4 - k * 0.2)), stroke=8)
    C(c, "TARDIGRADE CELLS", 960, 80, vis(lt, 0.2), ts, size=34, yellow=True)
    C(c, "DRIED COMPLETELY", 960, 980, vis(lt, 0.9, d * 0.7), ts, size=32, dot=AMBER)
    C(c, "+ WATER", 960, 980, vis(lt, d * 0.72), ts, size=32, dot=CYAN)

def revive_dish(c, ts, lt, x, y, r, kind, n_alive, seed=0, t0=0.5):
    dish(c, x, y, r)
    rv = prog(lt, t0, 1.0)
    for k in range(10):
        an = k / 10 * 6.28 + 0.4 + seed; rr = r * (0.35 if k % 2 else 0.68)
        alive = k < n_alive
        cell(c, x + math.cos(an) * rr, y + math.sin(an) * rr, r * 0.17, lt, kind=kind, dry=1 - (rv if alive else 0),
             alive=1 if alive else 1 - rv, glow=rv if alive else 0, seed=k + 3)

@panel
def p_split(c, ts, lt, d, t, S):
    revive_dish(c, ts, lt, 560, 520, 330, "tardi", 5)
    revive_dish(c, ts, lt, 1360, 520, 330, "human", 0, seed=1)
    T(c, "TARDIGRADE CELLS", 560, 120, 46, ts, PEACH, vis(lt, 0.1), maxw=700)
    T(c, "HUMAN CELLS", 1360, 120, 46, ts, ROSE, vis(lt, 0.1), maxw=700)
    C(c, "≈ HALF SURVIVED", 560, 950, vis(lt, 1.3), ts, size=34, yellow=True)
    C(c, "NONE SURVIVED", 1360, 950, vis(lt, d * 0.55), ts, size=34, dot=RED)

@panel
def p_humanzero(c, ts, lt, d, t, S):
    revive_dish(c, ts, lt, 760, 520, 360, "human", 0, seed=1, t0=0.2)
    T(c, "HUMAN CELLS", 760, 110, 46, ts, ROSE, 1, maxw=700)
    T(c, "0", 1500, 470, 300, ts, RED, vis(lt, 0.8), maxw=500)
    T(c, "SURVIVED", 1500, 680, 56, ts, WHITE, vis(lt, 0.9), maxw=520)

@panel
def p_you(c, ts, lt, d, t, S):
    figure(c, 600, 900, 560, CYAN, vis(lt, 0.1))
    bear(c, 1380, 620, 190, t, a=vis(lt, 0.4))
    T(c, "YOU", 600, 990, 50, ts, CYAN, vis(lt, 0.2)); T(c, "A WATER BEAR", 1380, 990, 50, ts, PEACH, vis(lt, 0.5), maxw=700)
    T(c, "?", 990, 520, 220, ts, YEL, vis(lt, d * 0.45))

def td9_hook(c, W, H, t, S):
    go(c, W, H, t, S, lsched(S, ["news", "dry", "split", "you"]))

# meet --------------------------------------------------------------------
@panel
def p_bear(c, ts, lt, d, t, S):
    lens(c, 960, 520, 420)
    c.save(); c.clipPath(blobpath(960, 520, 420, 0, 0), doAntiAlias=True)
    bear(c, 960 + math.sin(lt * 0.4) * 40, 540, 190, t)
    c.restore()
    C(c, "TARDIGRADE", 960, 60, vis(lt, 0.2), ts, size=38, yellow=True)
    C(c, "A.K.A. WATER BEAR", 960, 1010, vis(lt, 1.0), ts, size=32, dot=PEACH)

@panel
def p_size(c, ts, lt, d, t, S):
    x0, x1, y = 410, 1510, 760
    line(c, x0, y, x1, y, WHITE, 6)
    for k in range(11):
        xx = lerp(x0, x1, k / 10); hh = 50 if k % 5 == 0 else 26
        line(c, xx, y, xx, y - hh, WHITE, 4)
    T(c, "0", x0, y + 50, 34, ts, WHITE, 1, maxw=100); T(c, "1 MM", x1, y + 50, 34, ts, WHITE, 1, maxw=200)
    q = vis(lt, 0.3)
    bear(c, lerp(x0, x1, 0.32), y - 190, 210, t, a=q)
    C(c, "MOST: 1 MM OR LESS", 960, 140, vis(lt, 0.6), ts, size=36, yellow=True)
    C(c, "AN ANIMAL, NOT A GERM", 960, 940, vis(lt, d * 0.25), ts, size=32, dot=MINT)

@panel
def p_legs(c, ts, lt, d, t, S):
    bear(c, 900, 470, 300, t, walk=0.6)
    C(c, "SEGMENTED BODY", 1500, 140, vis(lt, 0.3), ts, size=32, dot=PEACH)
    arrow(c, 1360, 175, 1080, 300, WHITE, 5, vis(lt, 0.3))
    C(c, "8 STUBBY LEGS", 460, 960, vis(lt, 0.9), ts, size=34, yellow=True)
    C(c, "TINY CLAWS ON EVERY FOOT", 1360, 960, vis(lt, 1.6), ts, size=32, dot=CREAM)
    arrow(c, 1300, 905, 1080, 800, WHITE, 5, vis(lt, 1.6))
    for k, lx in enumerate((-0.86, -0.42, 0.04, 0.5)):
        q = vis(lt, 0.9 + k * 0.15)
        circle(c, 900 + lx * 300, 470 + 0.85 * 300, 26, YEL, q); T(c, str(k + 1), 900 + lx * 300, 470 + 0.85 * 300, 30, ts, INK, q, stroke=0, maxw=60)
    T(c, "+ 4 ON THE FAR SIDE", 900, 60, 34, ts, SOFT, vis(lt, 1.6), w=700, fam="Inter", maxw=700)

@panel
def p_names(c, ts, lt, d, t, S):
    for k, (yr, who, said, x) in enumerate((("1773", "JOHANN GOEZE", "“LITTLE WATER BEARS”", 560), ("1776", "LAZZARO SPALLANZANI", "TARDIGRADA = “SLOW STEPPERS”", 1360))):
        q = eout(prog(lt, 0.2 + k * (d * 0.45), 0.6))
        if q <= 0: continue
        rrect(c, x - 340, 220 + (1 - q) * 60, 680, 560, 20, "#efe1c4", q); rrect(c, x - 340, 220 + (1 - q) * 60, 680, 560, 20, "#6b5232", q, stroke=5)
        T(c, yr, x, 300 + (1 - q) * 60, 90, ts, "#6b4a2a", q, stroke=0, maxw=500)
        with Layer(c, q * 0.9):
            bear(c, x, 520 + (1 - q) * 60, 90, 0.0, walk=0, col="#e3c9a0")
        T(c, who, x, 680 + (1 - q) * 60, 34, ts, "#4a3420", q, w=800, fam="Inter", stroke=0, maxw=620)
        T(c, said, x, 740 + (1 - q) * 60, 30, ts, "#7a4a2a", q, w=700, fam="Inter", stroke=0, maxw=640)
    line(c, 900, 500, 1020, 500, WHITE, 5, vis(lt, d * 0.45)); arrowhead_(c, 1030, 500, 0, 22, WHITE, vis(lt, d * 0.45))

def arrowhead_(c, x, y, ang, s, colr, a=1.0):
    if a <= 0: return
    c.drawPath(poly([(x + math.cos(ang) * s, y + math.sin(ang) * s), (x + math.cos(ang + 2.5) * s * 0.8, y + math.sin(ang + 2.5) * s * 0.8),
                     (x + math.cos(ang - 2.5) * s * 0.8, y + math.sin(ang - 2.5) * s * 0.8)]), paint(colr, a))

@panel
def p_where(c, ts, lt, d, t, S):
    # cross-section: mountains (left), moss (centre), deep sea (right)
    q1, q2, q3 = vis(lt, 0.3), vis(lt, d * 0.3), vis(lt, d * 0.55)
    c.drawPath(poly([(120, 640), (360, 230), (470, 360), (560, 180), (760, 640)]), paint("#6b5d86", q1))
    c.drawPath(poly([(510, 280), (560, 180), (610, 280), (585, 300), (560, 270), (535, 300)]), paint("#f4f0ff", q1))
    bear(c, 560, 330, 34, t, a=q1)
    T(c, "6,000+ M", 440, 720, 44, ts, WHITE, q1, maxw=420); T(c, "HIMALAYAS", 440, 780, 28, ts, SOFT, q1, w=700, fam="Inter", maxw=420)
    for k in range(7):
        x = 850 + k * 36
        line(c, x, 640, x + math.sin(k) * 20, 470, MOSS, 10, q2)
        for j in range(5): line(c, x + math.sin(k) * 4 * j, 620 - j * 32, x + 24 + math.sin(k) * 4 * j, 600 - j * 32, MOSS, 5, q2)
    droplet(c, 960, 430, 40, q2); bear(c, 960, 560, 40, t, a=q2)
    T(c, "MOSS & LICHEN", 960, 720, 40, ts, MOSS, q2, maxw=440)
    rect(c, 1240, 300, 560, 520, "#123a6b", q3); rect(c, 1240, 300, 560, 520, CYAN, q3, stroke=4)
    rect(c, 1240, 300, 560, 520, "#000000", 0.0)
    c.drawRect(skia.Rect.MakeXYWH(1240, 300, 560, 520), paint(shader=lin(0, 300, 0, 820, [(0, "#1f6fd1", 0.0), (1, "#03122a", 0.85 * q3)])))
    bear(c, 1520, 740, 34, t, a=q3)
    T(c, "4,700+ M DEEP", 1520, 880, 40, ts, WHITE, q3, maxw=520)
    C(c, "≈1,300 SPECIES NAMED", 960, 110, vis(lt, 0.2), ts, size=36, yellow=True)

@panel
def p_moss(c, ts, lt, d, t, S):
    sunburst(c, 1650, 200, 70, t, vis(lt, 0.3))
    for k in range(11):
        x = 300 + k * 125; hh = 380 + (k % 3) * 70
        line(c, x, 1000, x + math.sin(k * 1.3) * 40, 1000 - hh, MOSS_D, 14)
        for j in range(9):
            yy = 980 - j * hh / 9; xx = x + math.sin(k * 1.3) * 40 * j / 9
            for s_ in (-1, 1): line(c, xx, yy, xx + s_ * 40, yy - 26, mix(MOSS, AMBER, prog(lt, 0.5, d * 0.7)), 7)
    r = 120 * (1 - 0.75 * eout(prog(lt, 0.4, d * 0.8)))
    droplet(c, 960, 640, r)
    bear(c, 960, 720, 60, t, walk=0.4)
    C(c, "MOSS DRIES OUT. A LOT.", 960, 100, vis(lt, 0.4), ts, size=36, yellow=True)

def td9_meet(c, W, H, t, S):
    go(c, W, H, t, S, lsched(S, ["bear", "size", "legs", "names", "where", "moss"]))

# tun ---------------------------------------------------------------------
@panel
def p_puddle(c, ts, lt, d, t, S):
    sunburst(c, 1600, 220, 80, t)
    r = 300 * (1 - 0.6 * eout(prog(lt, 0.2, d)))
    oval(c, 960, 760, r * 1.6, r * 0.35, CYAN, 0.55); oval(c, 960, 760, r * 1.6, r * 0.35, WHITE, 0.6, stroke=4)
    bear(c, 960, 700, 130, t, walk=0.5)
    C(c, "THE PUDDLE IS SHRINKING", 960, 130, vis(lt, 0.3), ts, size=34, yellow=True)

@panel
def p_curl(c, ts, lt, d, t, S):
    tn = ease(prog(lt, 0.4, d * 0.65))
    bear(c, 800, 560, 230, t, walk=1 - tn, tun=tn)
    rng = random.Random(4)
    for k in range(10):
        ph = (lt * 0.5 + k / 10) % 1
        if tn > 0.05 and tn < 0.98:
            an = rng.random() * 6.28
            droplet(c, 800 + math.cos(an) * (180 + ph * 260), 560 + math.sin(an) * (120 + ph * 200), 16 * (1 - ph), 1 - ph)
    bx, by, bh = 1480, 260, 560
    rrect(c, bx - 60, by, 120, bh, 30, WHITE, 0.1); rrect(c, bx - 60, by, 120, bh, 30, WHITE, 0.7, stroke=4)
    lvl = lerp(1.0, 0.04, tn); rrect(c, bx - 52, by + bh * (1 - lvl), 104, bh * lvl, 26, CYAN, 0.9)
    T(c, "WATER", bx, by - 50, 34, ts, CYAN, 1, maxw=300)
    T(c, f"{int(round(lvl * 100))}%" if lvl > 0.05 else "<5%", bx, by + bh + 60, 48, ts, WHITE, 1, maxw=300)
    C(c, "LOSES >95% OF ITS WATER", 800, 980, vis(lt, d * 0.45), ts, size=34, yellow=True)

@panel
def p_tun(c, ts, lt, d, t, S):
    bear(c, 720, 560, 260, t, walk=0, tun=1)
    T(c, "TUN", 720, 250, 110, ts, AMBER, vis(lt, 0.2))
    # metabolism dial
    cx, cy, r = 1420, 560, 210
    p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r), 180, 180)
    c.drawPath(p, paint(WHITE, 0.2, stroke=34, cap="butt"))
    f = lerp(1.0, 0.001, eout(prog(lt, 0.6, 1.6)))
    p2 = skia.Path(); p2.addArc(skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r), 180, 180 * max(f, 0.01))
    c.drawPath(p2, paint(MINT, 1, stroke=34, cap="butt"))
    an = math.pi + math.pi * f
    line(c, cx, cy, cx + math.cos(an) * r * 0.85, cy + math.sin(an) * r * 0.85, WHITE, 8); circle(c, cx, cy, 16, WHITE)
    T(c, "METABOLISM", cx, cy + 70, 34, ts, WHITE, 1, maxw=420)
    T(c, "≈0.1%", cx, cy + 150, 64, ts, YEL, vis(lt, 1.8), maxw=420)
    C(c, "PAUSED, NOT DEAD", 960, 980, vis(lt, d * 0.7), ts, size=34, dot=MINT)

@panel
def p_glass(c, ts, lt, d, t, S):
    g = ease(prog(lt, 0.5, d * 0.55))
    cx, cy, r = 760, 540, 330
    circle(c, cx, cy, r, PEACH, 0.12); circle(c, cx, cy, r, PEACH, 0.8, stroke=6)
    rng = random.Random(8)
    for k in range(14):  # floppy proteins -> ordered glassy solid
        x, y = cx + rng.uniform(-0.7, 0.7) * r, cy + rng.uniform(-0.7, 0.7) * r
        p = skia.Path(); p.moveTo(x - 40, y)
        for j in range(1, 6):
            p.lineTo(x - 40 + j * 16, y + math.sin(j * 2 + k + lt * 3 * (1 - g)) * 18 * (1 - g))
        c.drawPath(p, paint(LAV, 0.9, stroke=6))
    if g > 0:
        c.save(); c.clipPath(blobpath(cx, cy, r, 0, 0), doAntiAlias=True)
        for i in range(-4, 5):
            for j in range(-4, 5):
                hx, hy = cx + i * 90 + (j % 2) * 45, cy + j * 78
                pts = [(hx + 48 * math.cos(math.pi / 3 * k + math.pi / 6), hy + 48 * math.sin(math.pi / 3 * k + math.pi / 6)) for k in range(6)]
                c.drawPath(poly(pts), paint(GLASS, 0.12 * g)); c.drawPath(poly(pts), paint(WHITE, 0.4 * g, stroke=2))
        c.restore()
    T(c, "GLASS-LIKE SOLID", cx, 120, 50, ts, GLASS, vis(lt, d * 0.45), maxw=700)
    # amber analogy
    q = vis(lt, d * 0.55); ax, ay = 1500, 560
    blob = blobpath(ax, ay, 170, 0.08, 2); c.drawPath(blob, paint("#ffb347", 0.75 * q)); c.drawPath(blob, paint(INK, q, stroke=5))
    beetle(c, ax, ay, 60, q * 0.9, colr="#3a2410")
    T(c, "LIKE AN INSECT IN AMBER", ax, 800, 32, ts, WHITE, q, w=800, fam="Inter", maxw=560)
    NOTE(c, "BOOTHBY, 2015", 1700, 1040, ts, q) if not S.P else None

@panel
def p_wake(c, ts, lt, d, t, S):
    td = min(d, 9.0)
    hit = prog(lt, td * 0.22, 0.3); grow = ease(prog(lt, td * 0.3, td * 0.35))
    x = lerp(760, 1300, ease(prog(lt, td * 0.6, td * 0.4)))
    bear(c, x, 620, 210, t, tun=1 - grow, walk=grow, glow=grow * (1 - prog(lt, td * 0.7, 1)))
    if hit < 1: droplet(c, 760, lerp(-80, 470, ein(prog(lt, 0.2, td * 0.22))), 55, vis(lt, 0.1))
    if hit > 0:
        for k in range(3):
            rr = 330 * clamp(hit * 1.5 - k * 0.2) * (1 + grow)
            oval(c, 760, 700, rr, rr * 0.25, CYAN, 0.6 * (1 - clamp(prog(lt, td * 0.22, 1.4) - k * 0.15)), stroke=6)
    C(c, "ADD WATER", 960, 120, vis(lt, 0.2), ts, size=36, yellow=True)
    C(c, "LONGER DRY → LONGER WAKE-UP", 960, 980, vis(lt, td * 0.7), ts, size=32, dot=CYAN) if d > 6 else None

def td9_tun(c, W, H, t, S):
    go(c, W, H, t, S, lsched(S, ["puddle", "curl", "tun", "glass", "wake"]))

# study ---------------------------------------------------------------------
@panel
def p_question(c, ts, lt, d, t, S):
    cell(c, 760, 540, 300, lt, seed=6, dry=0.5 + 0.5 * math.sin(lt * 1.2))
    T(c, "?", 1380, 520, 380, ts, YEL, vis(lt, 0.4))
    C(c, "HOW DO THE CELLS SURVIVE?", 960, 980, vis(lt, 0.8), ts, size=34)

@panel
def p_vienna(c, ts, lt, d, t, S):
    bb = (-6, 40, 30, 58)
    rr = geo.map_rect(bb, 760, 560, width=1060)
    geo.draw_map(c, bb, rr, land="#5b3f78", sea="#1b0f2a", outline=CYAN, outline_w=2)
    rrect(c, rr[0], rr[1], rr[2], rr[3], 14, CYAN, 0.6, stroke=4)
    vx, vy = geo.lonlat_xy(16.37, 48.21, bb, rr)
    q = vis(lt, 0.5)
    for k in range(3):
        rp = ((lt * 0.8 + k / 3) % 1)
        circle(c, vx, vy, 20 + rp * 90, YEL, (1 - rp) * 0.7 * q, stroke=5)
    circle(c, vx, vy, 16, YEL, q); circle(c, vx, vy, 16, INK, q, stroke=4)
    T(c, "VIENNA", vx, vy - 60, 40, ts, WHITE, q, maxw=300)
    C(c, "MAX PERUTZ LABS", 1560, 330, vis(lt, 0.8), ts, size=30, yellow=True)
    C(c, "LED BY ALWIN KÖHLER", 1560, 440, vis(lt, 1.4), ts, size=28)
    bear(c, 1560, 690, 120, t, a=vis(lt, 2.0))
    T(c, "RAMAZZOTTIUS VARIEORNATUS", 1560, 860, 28, ts, PEACH, vis(lt, 2.2), w=800, fam="Inter", maxw=640)

@panel
def p_cells(c, ts, lt, d, t, S):
    bear(c, 620, 540, 250, t, walk=0.2)
    for k in range(9):
        ph = clamp((lt - 0.6 - k * 0.25) / 4.0)
        if ph <= 0: continue
        x = lerp(700, 1300 + (k % 3) * 160, eout(ph)); y = lerp(540, 300 + (k // 3) * 220, eout(ph))
        cell(c, x, y, 48 + 14 * eout(ph), lt, seed=k, a=clamp(ph * 3))
    C(c, "HUNDREDS OF STORAGE CELLS", 1400, 960, vis(lt, 1.2), ts, size=32, yellow=True)
    C(c, "DRIED · OUTSIDE THE BODY", 1400, 90, vis(lt, d * 0.55), ts, size=30, dot=AMBER)

@panel
def p_result(c, ts, lt, d, t, S):
    y0, hmax = 860, 560
    for k, (lab, f, colr, t0) in enumerate((("TARDIGRADE CELLS", 0.5, MINT, 0.3), ("HUMAN CELLS", 0.0, ROSE, 1.2))):
        x = 660 + k * 600; q = eout(prog(lt, t0, 0.8))
        rrect(c, x - 150, y0 - hmax, 300, hmax, 20, WHITE, 0.08); rrect(c, x - 150, y0 - hmax, 300, hmax, 20, WHITE, 0.4, stroke=3)
        h = hmax * f * q
        if h > 2: rrect(c, x - 150, y0 - h, 300, h, 20, colr, 0.95)
        T(c, "≈50%" if f else "0%", x, y0 - h - 60, 72, ts, colr, vis(lt, t0 + 0.4), maxw=360)
        T(c, lab, x, y0 + 60, 34, ts, WHITE, vis(lt, t0), maxw=560)
    T(c, "SURVIVED DRYING + REHYDRATION", 960, 120, 40, ts, YEL, vis(lt, 0.2), maxw=1300)
    NOTE(c, "HUMAN CELLS: A COMMON LAB CELL LINE", 960, 1010, ts, vis(lt, 1.6)) if not S.P else None

@panel
def p_packed(c, ts, lt, d, t, S):
    cell(c, 560, 520, 290, lt, kind="human", dense=0.15, seed=2, a=vis(lt, 0.1))
    cell(c, 1360, 520, 290, lt, kind="tardi", dense=2.6, seed=5, a=vis(lt, 0.5))
    T(c, "HUMAN CELL", 560, 140, 40, ts, ROSE, vis(lt, 0.1), maxw=600); T(c, "TARDIGRADE CELL", 1360, 140, 40, ts, PEACH, vis(lt, 0.5), maxw=600)
    C(c, "≈3× THE DRY MATTER", 960, 900, vis(lt, 1.2), ts, size=38, yellow=True)
    q = vis(lt, d * 0.5)
    for k, (lab, colr) in enumerate((("RIBOSOMES", YEL), ("GRANULES", "#ffe9f0"), ("FAT DROPLETS", "#ffe08a"))):
        C(c, lab, 520 + k * 440, 1010, q, ts, size=24, dot=colr)

@panel
def p_glassy(c, ts, lt, d, t, S):
    dr = ease(prog(lt, 0.3, d * 0.6))
    cell(c, 960, 520, 330, lt, dense=2.6, dry=dr * 0.6, glass=dr, seed=5)
    C(c, "CROWDING MAY HOLD IT STEADY", 960, 110, vis(lt, 0.3), ts, size=34, yellow=True)
    C(c, "…AS IT TURNS GLASSY", 960, 960, vis(lt, d * 0.4), ts, size=32, dot=GLASS)
    NOTE(c, "THE RESEARCHERS' SUGGESTION, NOT YET PROVEN", 960, 1040, ts, vis(lt, d * 0.4)) if not S.P else None

def ribo_grid(c, ts, lt, x0, y0, cols=6, rows=5, gap=120, s=34, t0=0.3):
    k = 0; on_set = {3, 10, 17, 22, 27}
    for j in range(rows):
        for i in range(cols):
            q = vis(lt, t0 + k * 0.03)
            ribosome(c, x0 + i * gap, y0 + j * gap, s, on=k in on_set, a=q); k += 1

@panel
def p_ribo(c, ts, lt, d, t, S):
    ribo_grid(c, ts, lt, 300, 260)
    T(c, "83%", 1430, 420, 170, ts, YEL, vis(lt, 1.0), maxw=600)
    T(c, "OF RIBOSOMES SWITCHED OFF", 1430, 560, 34, ts, WHITE, vis(lt, 1.2), maxw=640)
    C(c, "EVEN IN WELL-FED ANIMALS", 1430, 690, vis(lt, 1.8), ts, size=28, dot=MINT)
    T(c, "PROTEIN FACTORIES", 600, 140, 34, ts, SOFT, vis(lt, 0.3), w=800, fam="Inter", maxw=700)

@panel
def p_known(c, ts, lt, d, t, S):
    rrect(c, 140, 160, 780, 760, 24, GREEN, 0.10); rrect(c, 140, 160, 780, 760, 24, GREEN, 0.6, stroke=4)
    rrect(c, 1000, 160, 780, 760, 24, YEL, 0.08); rrect(c, 1000, 160, 780, 760, 24, YEL, 0.6, stroke=4)
    T(c, "CONFIRMED", 530, 240, 50, ts, GREEN, 1, maxw=600); T(c, "STILL UNKNOWN", 1390, 240, 50, ts, YEL, 1, maxw=650)
    for k, s_ in enumerate(("ISOLATED CELLS", "ONE SPECIES", "IN A LAB")):
        q = vis(lt, 0.4 + k * 0.4); check(c, 240, 400 + k * 150, 30, q); T(c, s_, 300, 400 + k * 150, 38, ts, WHITE, q, align="l", maxw=560)
    for k, s_ in enumerate(("THE WHOLE ANIMAL?", "MEDICAL USE: NONE")):
        q = vis(lt, d * 0.45 + k * 0.5)
        if k == 0: T(c, "?", 1100, 400, 50, ts, YEL, q, maxw=60)
        else: xmark(c, 1100, 550, 20, q)
        T(c, s_, 1160, 400 + k * 150, 38, ts, WHITE, q, align="l", maxw=580)

def td9_study(c, W, H, t, S):
    go(c, W, H, t, S, lsched(S, ["question", "vienna", "cells", "result", "packed", "glassy", "ribo", "known"]))

# records -------------------------------------------------------------------
@panel
def p_claims(c, ts, lt, d, t, S):
    bear(c, 960, 760, 110, t, walk=0.3)
    for k, (s_, x, y, rot) in enumerate((("INDESTRUCTIBLE!", 480, 260, -8), ("IMMORTAL!", 1460, 280, 7), ("SURVIVES ANYTHING!", 520, 860, 6), ("LIVES FOREVER!", 1420, 850, -6))):
        q = vis(lt, 0.2 + k * 0.25)
        c.save(); c.translate(x, y); c.rotate(rot)
        rrect(c, -260, -55, 520, 110, 55, WHITE, 0.92 * q); T(c, s_, 0, 0, 40, ts, INK, q, stroke=0, maxw=480)
        c.restore()
    stamp(c, "CHECK THE EXPERIMENTS", 960, 470, prog(lt, d * 0.55, 0.35), 0.8 * ts, color=YEL, size=80, rot=-6)

@panel
def p_cold(c, ts, lt, d, t, S):
    rrect(c, 420, 230, 640, 620, 30, "#dff4ff", 0.16); rrect(c, 420, 230, 640, 620, 30, "#dff4ff", 0.8, stroke=6)
    for k in range(20):
        rng = random.Random(k); x = 420 + rng.random() * 640; y = 230 + ((rng.random() + lt * 0.05) % 1) * 620
        circle(c, x, y, 5, WHITE, 0.6)
    for k in range(7): line(c, 560 + k * 60, 760, 560 + k * 60 + 20, 560, MOSS, 10)
    bear(c, 740, 720, 60, t, tun=1, walk=0)
    thermometer(c, 1200, 520, 420, -20, tmax=20, tmin=-30, label=False)
    T(c, "−20 °C", 1330, 400, 64, ts, CYAN, 1, align="l", maxw=400)
    yr = counter(lt, 1.6, 2.4, 1983, 2014)
    T(c, str(yr), 1450, 650, 120, ts, WHITE, vis(lt, 0.2), maxw=500)
    T(c, "ANTARCTIC MOSS", 740, 170, 40, ts, WHITE, vis(lt, 0.2), maxw=700)
    C(c, "FROZEN FOR 30+ YEARS", 960, 980, vis(lt, d * 0.55), ts, size=34, yellow=True)

@panel
def p_eggs(c, ts, lt, d, t, S):
    bear(c, 330, 560, 130, t, glow=0.6)
    T(c, "2 TARDIGRADES + 1 EGG REVIVED", 960, 130, 40, ts, MINT, vis(lt, 0.2), maxw=1400)
    for k in range(19):
        i, j = k % 7, k // 7; x, y = 760 + i * 150, 380 + j * 190
        q = vis(lt, 0.8 + k * 0.08)
        egg(c, x, y, 46, q, hatched=prog(lt, 2.6 + k * 0.08, 0.3) if k < 14 else 0)
        if k < 14 and prog(lt, 2.6 + k * 0.08, 0.3) >= 1:
            bear(c, x + 4, y - 72, 16, t)
    C(c, "19 EGGS · 14 HATCHED", 1200, 960, vis(lt, 2.6), ts, size=34, yellow=True)
    NOTE(c, "TSUJIMOTO, IMURA & KANDA 2016", 330, 1040, ts, vis(lt, 1.0)) if not S.P else None

def capsule(c, x, y, s, a=1.0):
    c.drawPath(poly([(x - s, y + s * 0.6), (x - s * 0.6, y - s * 0.7), (x + s * 0.6, y - s * 0.7), (x + s, y + s * 0.6)]), paint("#c9c6d6", a))
    c.drawPath(poly([(x - s, y + s * 0.6), (x - s * 0.6, y - s * 0.7), (x + s * 0.6, y - s * 0.7), (x + s, y + s * 0.6)]), paint(INK, a, stroke=5))
    oval(c, x, y + s * 0.6, s, s * 0.2, "#8d8aa0", a); oval(c, x, y + s * 0.6, s, s * 0.2, INK, a, stroke=4)
    for sgn in (-1, 1):
        rect(c, x + sgn * s * 1.05 - (s * 1.1 if sgn < 0 else 0), y - s * 0.15, s * 1.1, s * 0.3, "#2f5fb8", a); rect(c, x + sgn * s * 1.05 - (s * 1.1 if sgn < 0 else 0), y - s * 0.15, s * 1.1, s * 0.3, INK, a, stroke=4)

@panel
def p_space(c, ts, lt, d, t, S):
    globe_c(c, 960, 1600, 1000, rot=40, tilt=20)
    x = lerp(700, 1220, lt / max(d, 1))
    capsule(c, x, 420, 120)
    rrect(c, x - 90, 270, 180, 60, 10, "#3a3150"); rrect(c, x - 90, 270, 180, 60, 10, WHITE, 0.8, stroke=3)
    for k in range(5): bear(c, x - 64 + k * 32, 300, 9, t, tun=1, walk=0)
    C(c, "FOTON-M3 · SEPTEMBER 2007", 960, 100, vis(lt, 0.2), ts, size=34, yellow=True)
    C(c, "10 DAYS OPEN TO SPACE", 960, 760, vis(lt, 1.4), ts, size=32, dot=CYAN)

@panel
def p_sun(c, ts, lt, d, t, S):
    sunburst(c, 1640, 180, 80, t)
    for k, (lab, n_alive, shaded) in enumerate((("VACUUM + COSMIC RAYS", 8, True), ("+ FULL SUNLIGHT", 1, False))):
        x = 600 + k * 720; y = 560
        rrect(c, x - 260, y - 150, 520, 300, 20, "#3a3150"); rrect(c, x - 260, y - 150, 520, 300, 20, WHITE, 0.7, stroke=4)
        if shaded: rrect(c, x - 280, y - 230, 560, 40, 12, "#6a6480"); T(c, "UV FILTER", x, y - 210, 24, ts, WHITE, 1, w=700, fam="Inter", maxw=300)
        else:
            for j in range(6): line(c, 1600 - j * 30, 250, x - 200 + j * 80, y - 160, "#ffd166", 5, 0.45)
        rv = prog(lt, 0.8 + k * 1.2, 0.8)
        for j in range(10):
            bx = x - 200 + (j % 5) * 100; by = y - 60 + (j // 5) * 120
            alive = j < n_alive
            bear(c, bx, by, 26, t, tun=1 - (rv if alive else 0), walk=rv if alive else 0, grey=0 if alive else rv)
        T(c, lab, x, y + 230, 34, ts, WHITE, vis(lt, 0.3 + k * 1.2), maxw=600)
        T(c, "MOST SURVIVED" if shaded else "ONLY A FEW SURVIVED", x, y + 300, 38, ts, MINT if shaded else RED, vis(lt, 1.4 + k * 1.2), maxw=600)
    C(c, "SURVIVORS STILL LAID EGGS THAT HATCHED", 960, 1000, vis(lt, d * 0.75), ts, size=30, yellow=True)

def td9_records(c, W, H, t, S):
    go(c, W, H, t, S, lsched(S, ["claims", "cold", "eggs", "space", "sun"]))

@panel
def p_trophy(c, ts, lt, d, t, S):
    # CTA panel: keep the band below y~830 clear for the subscribe button
    for k, (lab, x, h, colr) in enumerate((("COLD", 640, 200, CYAN), ("SPACE", 960, 290, LAV), ("RADIATION?", 1280, 150, YEL))):
        q = eout(prog(lt, 0.2 + k * 0.3, 0.6))
        rrect(c, x - 140, 740 - h * q, 280, h * q, 16, colr, 0.85)
        T(c, lab, x, 700 - h * q, 34, ts, WHITE, q, maxw=300)
    bear(c, 960, 380 - 120 * 0, 90, t, a=vis(lt, 0.8), walk=0.2)
    C(c, "HALFWAY THROUGH THE RECORDS", 960, 110, vis(lt, 0.2), ts, size=32, yellow=True)

@panel
def p_rad(c, ts, lt, d, t, S):
    x0, x1, y0 = 360, 1700, 300
    T(c, "RADIATION DOSE (GRAY) · LOG SCALE", 1030, 160, 30, ts, SOFT, 1, w=700, fam="Inter", maxw=1200)
    def X(v): return lerp(x0, x1, math.log10(v) / 4.0)
    for v in (1, 10, 100, 1000, 10000):
        line(c, X(v), y0, X(v), 760, WHITE, 2, 0.25); T(c, f"{v:,}", X(v), 800, 28, ts, SOFT, 1, w=700, fam="Inter", maxw=200)
    for k, (lab, v, colr, t0) in enumerate((("A PERSON ≈5", 5, ROSE, 0.4), ("WATER BEAR ≈5,000", 5000, MINT, 1.2))):
        q = eout(prog(lt, t0, 1.0)); yy = 400 + k * 200
        rrect(c, x0, yy - 50, (X(v) - x0) * q + 10, 100, 20, colr, 0.9)
        T(c, lab, x0 + 20, yy - 90, 34, ts, colr, vis(lt, t0), align="l", maxw=700)
        if k == 0: bolt(c, X(v) + 50, yy, 40, q)
        else: bear(c, X(v) + 80, yy, 30, t, a=q)
    C(c, "≈1,000× MORE", 960, 930, vis(lt, d * 0.6), ts, size=38, yellow=True)
    NOTE(c, "HALF SURVIVED 2 DAYS · ONE SPECIES · 2006", 960, 1015, ts, vis(lt, 1.6)) if not S.P else None

@panel
def p_sterile(c, ts, lt, d, t, S):
    bear(c, 560, 540, 170, t, walk=0.3)
    for k in range(5):
        x = 1100 + k * 150; egg(c, x, 540, 52, vis(lt, 0.3 + k * 0.1))
        xmark(c, x, 540, 40, prog(lt, 1.0 + k * 0.15, 0.3))
    T(c, "SURVIVING ≠ FINE", 960, 160, 64, ts, YEL, vis(lt, 0.2), maxw=1200)
    C(c, "ABOVE ≈1,000 GRAY: NO YOUNG HATCHED", 960, 900, vis(lt, 1.0), ts, size=32, dot=RED)

def helix(c, x0, x1, y, amp, t, a=1.0, shield=0.0):
    for strand in (0, 1):
        p = skia.Path()
        for k in range(121):
            x = lerp(x0, x1, k / 120); ph = k / 120 * 6 * math.pi + t * 0.8 + strand * math.pi
            (p.moveTo if k == 0 else p.lineTo)(x, y + math.sin(ph) * amp)
        c.drawPath(p, paint(CYAN if strand else LAV, a, stroke=10))
    for k in range(0, 121, 6):
        x = lerp(x0, x1, k / 120); ph = k / 120 * 6 * math.pi + t * 0.8
        line(c, x, y + math.sin(ph) * amp, x, y - math.sin(ph) * amp, WHITE, 4, 0.5 * a)
    if shield > 0:
        for k in range(8):
            x = lerp(x0, x1, (k + 0.5) / 8)
            oval(c, x, y, 52 * eback(clamp(shield * 1.2 - k * 0.05)), amp * 1.25, YEL, 0.35 * shield * a)
            oval(c, x, y, 52 * eback(clamp(shield * 1.2 - k * 0.05)), amp * 1.25, YEL, 0.8 * shield * a, stroke=4)

@panel
def p_dsup(c, ts, lt, d, t, S):
    sh = ease(prog(lt, 1.0, 1.2))
    helix(c, 360, 1560, 520, 110, t, shield=sh)
    for k in range(5):
        ph = (lt * 0.6 + k / 5) % 1
        x = 400 + k * 260; y = lerp(80, 360, ph)
        if ph < 0.95: bolt(c, x, y, 34, 0.9 * (1 - ph * 0.5), colr="#e9e4ff")
    C(c, "DSUP = “DAMAGE SUPPRESSOR”", 960, 120, vis(lt, 0.3), ts, size=34, yellow=True)
    C(c, "≈40% LESS X-RAY DAMAGE", 960, 860, vis(lt, d * 0.45), ts, size=34, dot=YEL)
    NOTE(c, "HUMAN CELLS IN A DISH · HASHIMOTO ET AL. 2016", 960, 960, ts, vis(lt, d * 0.5))

@panel
def p_heat(c, ts, lt, d, t, S):
    x0, x1, y = 260, 1660, 600
    def X(v): return lerp(x0, x1, v / 160)
    c.drawRect(skia.Rect.MakeLTRB(x0, y - 30, x1, y + 30), paint(shader=lin(x0, 0, x1, 0, [(0, "#3fa7ff", 1), (0.4, "#ffd166", 1), (1, "#ff4d4d", 1)])))
    rrect(c, x0, y - 30, x1 - x0, 60, 30, INK, 1, stroke=4)
    for v in (0, 40, 80, 120, 160): T(c, f"{v} °C", X(v), y + 80, 28, ts, SOFT, 1, w=700, fam="Inter", maxw=200)
    q1 = vis(lt, 0.4); line(c, X(150), y - 40, X(150), y - 200, WHITE, 5, q1)
    T(c, "150 °C+", X(150), y - 240, 46, ts, WHITE, q1, maxw=300)
    stamp(c, "BRIEF ONLY", X(150) - 140, y - 340, prog(lt, 1.6, 0.35), 0.6 * ts, color=RED, size=70, rot=-8)
    q2 = vis(lt, d * 0.5); line(c, X(63), y + 40, X(63), y + 170, AMBER, 6, q2)
    bear(c, X(63), y + 230, 40, t, tun=1, walk=0, a=q2)
    C(c, "DRY TUNS, 1 FULL DAY: HALF DEAD AT ≈63 °C", 960, 960, q2, ts, size=30, yellow=True)
    NOTE(c, "NEVES ET AL. 2020", 1700, 1040, ts, q2) if not S.P else None

@panel
def p_time(c, ts, lt, d, t, S):
    x0, x1, y = 260, 1660, 560
    def X(v): return lerp(x0, x1, v / 100)
    line(c, x0, y, x1, y, WHITE, 6)
    for v in (0, 20, 40, 60, 80, 100): line(c, X(v), y - 20, X(v), y + 20, WHITE, 4); T(c, f"{v} YRS", X(v), y + 60, 28, ts, SOFT, 1, w=700, fam="Inter", maxw=200)
    q = eout(prog(lt, 0.3, 1.2)); rrect(c, x0, y - 120, (X(100) - x0) * q, 60, 30, GREY, 0.5)
    T(c, "“A CENTURY”", X(100) - 150, y - 180, 40, ts, SOFT, vis(lt, 0.6), maxw=400)
    stamp(c, "MYTH", X(90), y - 270, prog(lt, 1.6, 0.35), 0.7 * ts, color=RED, size=80, rot=-8)
    q2 = eout(prog(lt, d * 0.45, 1.0)); rrect(c, x0, y + 130, (X(20) - x0) * q2, 70, 35, MINT, 0.95)
    T(c, "≈20 YEARS", X(20) + 40, y + 165, 46, ts, MINT, vis(lt, d * 0.45 + 0.6), align="l", maxw=500)
    C(c, "LONGEST WELL-DOCUMENTED: DRIED MOSS", 960, 960, vis(lt, d * 0.55), ts, size=30, yellow=True)

def td9_records2(c, W, H, t, S):
    go(c, W, H, t, S, lsched(S, ["trophy", "rad", "sterile", "dsup", "heat", "time"]))

# your new body ---------------------------------------------------------------
@panel
def p_whatif(c, ts, lt, d, t, S):
    figure(c, 640, 900, 560, CYAN)
    bear(c, 1300, 620, 150, t, walk=0.4)
    arrow(c, 1150, 600, 880, 600, YEL, 8, vis(lt, 0.6))
    stamp(c, "PURE WHAT-IF", 960, 230, prog(lt, 0.8, 0.35), 0.8 * ts, color=YEL, size=80, rot=-5)

@panel
def p_water(c, ts, lt, d, t, S):
    figure(c, 760, 960, 720, CYAN, fillc="#1d2a44")
    q = eout(prog(lt, 0.4, 1.4)); lvl = 960 - 720 * 0.62 * q
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, lvl, VW, 1080))
    figure(c, 760, 960, 720, CYAN, fillc="#2c8fd0")
    c.restore()
    T(c, "≈60%", 1380, 460, 140, ts, CYAN, vis(lt, 1.0), maxw=600)
    T(c, "OF YOU IS WATER", 1380, 590, 40, ts, WHITE, vis(lt, 1.2), maxw=600)
    C(c, "AS A TUN: ALMOST ALL OF IT GOES", 1380, 760, vis(lt, d * 0.55), ts, size=28, dot=AMBER)

@panel
def p_husk(c, ts, lt, d, t, S):
    figure(c, 560, 920, 560, CYAN)
    T(c, "70 KG", 560, 990, 50, ts, WHITE, 1, maxw=300)
    arrow(c, 820, 700, 1120, 700, YEL, 8, vis(lt, 0.6))
    cu = ease(prog(lt, 0.8, 1.6))
    figure(c, 1380, 920, 560, CYAN, curl=cu)
    T(c, "≈30 KG", 1380, 990, 50, ts, AMBER, vis(lt, 2.0), maxw=300)
    C(c, "OUR ROUGH MATH", 960, 130, vis(lt, 0.2), ts, size=34, yellow=True)

@panel
def p_kit(c, ts, lt, d, t, S):
    cell(c, 960, 540, 220, lt, dense=2.4, kind="human", seed=9, glass=0.6)
    items = (("PACKED INSIDES", 430, 260), ("GLASSY PROTEINS", 1490, 260), ("FACTORIES SWITCHED OFF", 430, 830), ("DSUP FOR DNA", 1490, 830))
    for k, (lab, x, y) in enumerate(items):
        q = vis(lt, 0.4 + k * 0.6)
        rrect(c, x - 270, y - 90, 540, 180, 24, CHIPBG, 0.92 * q); rrect(c, x - 270, y - 90, 540, 180, 24, CYAN, 0.6 * q, stroke=3)
        if k == 0:
            for j in range(12): circle(c, x - 200 + (j % 4) * 28, y - 30 + (j // 4) * 28, 10, PEACH, q)
        elif k == 1:
            pts = [(x - 160 + 40 * math.cos(math.pi / 3 * i), y + 40 * math.sin(math.pi / 3 * i)) for i in range(6)]
            c.drawPath(poly(pts), paint(GLASS, 0.5 * q)); c.drawPath(poly(pts), paint(WHITE, q, stroke=3))
        elif k == 2: ribosome(c, x - 160, y, 30, on=False, a=q)
        else:
            oval(c, x - 160, y, 36, 46, YEL, 0.5 * q); oval(c, x - 160, y, 36, 46, YEL, q, stroke=4)
        T(c, lab, x + 50, y, 30, ts, WHITE, q, w=800, fam="Inter", maxw=380)
        line(c, x + (220 if x < 960 else -220) * 0 + (270 if x < 960 else -270), y, 960 + (-150 if x < 960 else 150), 540 + (-100 if y < 540 else 100), CYAN, 3, 0.5 * q)

@panel
def p_trillions(c, ts, lt, d, t, S):
    q = eout(prog(lt, 0.2, 2.0))
    rng = random.Random(1); n = int(1500 * q); cx = 700
    parts = [("c", cx, 250, 62), ("r", cx - 105, 330, 210, 330), ("r", cx - 175, 340, 55, 270), ("r", cx + 120, 340, 55, 270),
             ("r", cx - 95, 660, 80, 290), ("r", cx + 15, 660, 80, 290)]
    wts = [1.0, 6.0, 1.3, 1.3, 2.0, 2.0]
    for k in range(n):
        pt = rng.choices(parts, wts)[0]
        if pt[0] == "c":
            an = rng.random() * 6.28; r = pt[3] * rng.random() ** 0.5; x, y = pt[1] + math.cos(an) * r, pt[2] + math.sin(an) * r
        else: x, y = pt[1] + rng.random() * pt[3], pt[2] + rng.random() * pt[4]
        circle(c, x, y, 4, rng.choice([ROSE, PEACH, LAV]), 0.85)
    T(c, "≈30 TRILLION", 1380, 420, 100, ts, YEL, vis(lt, 0.8), maxw=700)
    T(c, "HUMAN CELLS", 1380, 530, 40, ts, WHITE, vis(lt, 1.0), maxw=600)
    C(c, "ALL STOP AND RESTART TOGETHER?", 1380, 700, vis(lt, d * 0.45), ts, size=28, dot=YEL)
    C(c, "UNKNOWN", 1380, 820, vis(lt, d * 0.65), ts, size=34, yellow=True)
    NOTE(c, "ESTIMATE: SENDER, FUCHS & MILO 2016", 1380, 1010, ts, vis(lt, 1.0)) if not S.P else None

def td9_you(c, W, H, t, S):
    go(c, W, H, t, S, lsched(S, ["whatif", "water", "husk", "kit", "trillions"]))

# time jumps -----------------------------------------------------------------
def cracked(c, y, a=1.0):
    rect(c, 0, y, VW, 1080 - y, "#6b4a35", a)
    rng = random.Random(3)
    for k in range(30):
        x = rng.random() * VW; yy = y + rng.random() * (1080 - y)
        p = skia.Path(); p.moveTo(x, yy)
        for j in range(4): x += rng.uniform(-60, 60); yy += rng.uniform(-20, 30); p.lineTo(x, yy)
        c.drawPath(p, paint("#3b271b", a, stroke=4))

@panel
def p_heatwave(c, ts, lt, d, t, S):
    sunburst(c, 1500, 220, 110, t)
    cracked(c, 880)
    figure(c, 760, 880, 520, CYAN)
    C(c, "DAY 1 · HEAT WAVE", 960, 100, vis(lt, 0.2), ts, size=36, yellow=True)

@panel
def p_curlup(c, ts, lt, d, t, S):
    sunburst(c, 1500, 220, 110, t, 0.8)
    cracked(c, 880)
    figure(c, 760, 880, 520, CYAN, curl=ease(prog(lt, 0.5, d * 0.7)))
    C(c, "ARMS AND LEGS IN", 1400, 600, vis(lt, 0.8), ts, size=32, dot=AMBER)

@panel
def p_slow(c, ts, lt, d, t, S):
    f = clamp(lt / max(d, 1) * 1.05)
    clock(c, 620, 520, 230, (f * 3) % 1, colr=AMBER)
    T(c, f"DAY {min(3, 1 + int(f * 3))}", 620, 860, 56, ts, WHITE, 1, maxw=400)
    C(c, "LAB TARDIGRADES: ≈3 DAYS TO DRY", 1340, 420, vis(lt, 0.3), ts, size=30, yellow=True)
    C(c, "YOU, BY OUR GUESS: SAME", 1340, 560, vis(lt, d * 0.5), ts, size=30, dot=CYAN)

@panel
def p_tunyou(c, ts, lt, d, t, S):
    cracked(c, 880)
    figure(c, 960, 880, 520, CYAN, curl=1)
    T(c, "DAY 3: A HUMAN TUN", 960, 200, 56, ts, AMBER, vis(lt, 0.2), maxw=1200)
    for k in range(3): circle(c, 900 + k * 60, 360, 14, WHITE, 0.3 + 0.7 * (int(lt * 2) % 3 == k))
    T(c, "JUST WAITING", 960, 960, 40, ts, WHITE, vis(lt, d * 0.4), maxw=600)

def td9_dry(c, W, H, t, S):
    go(c, W, H, t, S, lsched(S, ["heatwave", "curlup", "slow", "tunyou"]))

@panel
def p_frozen(c, ts, lt, d, t, S):
    rrect(c, 640, 300, 640, 560, 40, "#cfefff", 0.25); rrect(c, 640, 300, 640, 560, 40, "#e8f8ff", 0.85, stroke=6)
    figure(c, 960, 800, 420, CYAN, curl=1)
    for k in range(4): line(c, 680 + k * 120, 330, 760 + k * 120, 420, WHITE, 6, 0.5)
    yr = counter(lt, 0.8, d * 0.7, 2026, 2056)
    T(c, str(yr), 1560, 520, 110, ts, CYAN, 1, maxw=450)
    C(c, "FROZEN 30 YEARS", 960, 960, vis(lt, 0.3), ts, size=34, yellow=True)

@panel
def p_thaw(c, ts, lt, d, t, S):
    g = ease(prog(lt, 0.8, d * 0.45))
    droplet(c, 960, lerp(-60, 420, ein(prog(lt, 0.0, 0.8))), 50, 1 - prog(lt, 0.8, 0.2))
    figure(c, 960, 880, 520, CYAN, curl=1 - g)
    for k in range(3):
        q = vis(lt, d * 0.5 + k * 0.3); T(c, "z", 1150 + k * 50, 330 - k * 60, 50 + k * 12, ts, SOFT, q * (0.5 + 0.5 * math.sin(t * 2 + k)), maxw=100)
    C(c, "THE TARDIGRADE: ≈2 WEEKS TO CRAWL & EAT", 960, 100, vis(lt, 1.0), ts, size=28, yellow=True)
    C(c, "YOU, BY OUR GUESS: GROGGY", 960, 980, vis(lt, d * 0.6), ts, size=28, dot=CYAN)

@panel
def p_world(c, ts, lt, d, t, S):
    rect(c, 560, 640, 360, 260, "#3a2d52"); rect(c, 560, 640, 360, 260, WHITE, 0.6, stroke=4)
    rrect(c, 650, 360, 180, 300, 26, "#20202a"); rrect(c, 665, 380, 150, 250, 14, "#3b4c7a")
    T(c, "PHONE, 2026", 740, 760, 30, ts, WHITE, 1, w=800, fam="Inter", maxw=300)
    T(c, "MUSEUM PIECE", 740, 820, 26, ts, SOFT, 1, w=700, fam="Inter", maxw=300)
    for k in range(3):
        x = 1180 + k * 180; q = vis(lt, 0.6 + k * 0.3)
        figure(c, x, 900, 380, GREY, a=q, fillc="#4a4458")
        oval(c, x, 900 - 380 * 0.99, 380 * 0.125, 380 * 0.07, "#e4e0ec", q)  # grey hair
    C(c, "+30 YEARS FOR EVERYONE ELSE", 1360, 120, vis(lt, 0.3), ts, size=30, yellow=True)
    C(c, "NO MEMORY OF THE WAIT", 960, 1000, vis(lt, d * 0.6), ts, size=28, dot=CYAN)

def td9_decades(c, W, H, t, S):
    go(c, W, H, t, S, lsched(S, ["frozen", "thaw", "world"]))

@panel
def p_vacuum(c, ts, lt, d, t, S):
    globe_c(c, 960, 1600, 1000, rot=80, tilt=18)
    rrect(c, 360, 300, 1200, 220, 40, "#c9c6d6"); rrect(c, 360, 300, 1200, 220, 40, INK, stroke=6)
    for k in range(6): circle(c, 480 + k * 190, 410, 34, "#3b4c7a"); circle(c, 480 + k * 190, 410, 34, INK, stroke=4)
    figure(c, 960, 300, 300, CYAN, curl=1)
    line(c, 900, 260, 1020, 260, YEL, 8)
    C(c, "VACUUM: MAYBE ✓", 960, 120, vis(lt, 0.5), ts, size=34, yellow=True)

@panel
def p_shade(c, ts, lt, d, t, S):
    sunburst(c, 300, 220, 110, t)
    for k in range(7): line(c, 380, 260, 900 + k * 80, 620, "#ffd166", 6, 0.35)
    c.drawPath(poly([(780, 560), (1100, 380), (1500, 560)]), paint("#2f5fb8")); c.drawPath(poly([(780, 560), (1100, 380), (1500, 560)]), paint(INK, stroke=6))
    line(c, 1140, 470, 1140, 760, WHITE, 8)
    figure(c, 1140, 900, 300, CYAN, curl=1)
    C(c, "FULL SUN KILLED MOST TUNS", 960, 100, vis(lt, 0.3), ts, size=32, dot=RED)
    C(c, "SHADE · A RIDE HOME · A DRINK", 960, 990, vis(lt, d * 0.5), ts, size=30, yellow=True)

def td9_orbit(c, W, H, t, S):
    go(c, W, H, t, S, lsched(S, ["vacuum", "shade"]))

# twist -------------------------------------------------------------------------
@panel
def p_hero(c, ts, lt, d, t, S):
    x, y = 700, 900
    c.drawPath(poly([(x - 90, y - 420), (x + 90, y - 420), (x + 200, y - 40), (x - 200, y - 40)]), paint(RED, 0.85))
    figure(c, x, y, 520, YEL, wave=1.0)
    xmark(c, x, y - 300, 160, prog(lt, 1.2, 0.4))
    bear(c, 1400, 700, 160, t, tun=1, walk=0)
    T(c, "NOT A SUPERHERO", 960, 140, 64, ts, YEL, vis(lt, 0.3), maxw=1200)

@panel
def p_fragile(c, ts, lt, d, t, S):
    rrect(c, 560, 300, 520, 600, 30, CYAN, 0.15); rrect(c, 560, 300, 520, 600, 30, WHITE, 0.7, stroke=6)
    for k in range(6):
        ph = (lt * 0.4 + k / 6) % 1; circle(c, 620 + k * 80, lerp(880, 330, ph), 8, WHITE, 0.5 * (1 - ph))
    bear(c, 820, 620, 140, t, walk=1 - prog(lt, d * 0.5, 2.0) * 0.8, grey=0.6 * prog(lt, d * 0.5, 2.0))
    thermometer(c, 1300, 560, 380, 37, tmax=40, tmin=-10, label=False)
    T(c, "37 °C", 1420, 440, 70, ts, RED, 1, align="l", maxw=400)
    T(c, "≈ YOUR BODY TEMPERATURE", 1420, 520, 26, ts, SOFT, 1, w=700, fam="Inter", align="l", maxw=480)
    C(c, "ACTIVE WATER BEARS: HALF DEAD IN 24 H", 960, 990, vis(lt, d * 0.5), ts, size=30, yellow=True)
    NOTE(c, "NEVES ET AL. 2020", 1700, 1060, ts, vis(lt, d * 0.5)) if not S.P else None

@panel
def p_waitout(c, ts, lt, d, t, S):
    bear(c, 960, 680, 170, t, tun=1, walk=0)
    k = int(lt / 1.2) % 3
    if k == 0:
        for j in range(30):
            rng = random.Random(j); circle(c, rng.random() * VW, ((rng.random() + lt * 0.3) % 1) * 1080, 6, WHITE, 0.7)
    elif k == 1: sunburst(c, 1500, 250, 110, t)
    else:
        bolt(c, 700, 300, 120, 0.9); bolt(c, 1250, 260, 90, 0.8)
    T(c, "SWITCH OFF. WAIT IT OUT.", 960, 160, 60, ts, YEL, vis(lt, 0.4), maxw=1400)

@panel
def p_primed(c, ts, lt, d, t, S):
    ribo_grid(c, ts, lt, 300, 260, t0=0.1)
    T(c, "ALWAYS", 1430, 430, 100, ts, YEL, vis(lt, 0.6), maxw=600)
    T(c, "HALF-READY", 1430, 550, 70, ts, WHITE, vis(lt, 0.8), maxw=600)
    C(c, "MOST FACTORIES OFF, EVEN ON A GOOD DAY", 960, 990, vis(lt, 1.4), ts, size=28, dot=YEL)

@panel
def p_life(c, ts, lt, d, t, S):
    x0, y = 260, 520
    T(c, "AWAKE LIFESPAN: ≈3 MONTHS TO 2.5 YEARS", 960, 200, 40, ts, WHITE, vis(lt, 0.2), maxw=1500)
    q = eout(prog(lt, 0.4, 1.0)); rrect(c, x0, y - 40, 620 * q, 80, 40, MINT, 0.9)
    q2 = eout(prog(lt, 1.6, 1.6)); L = 1400 * q2
    rrect(c, x0, y + 120, max(1, L), 80, 40, MINT, 0.9)
    for k in range(3):
        xs = x0 + 200 + k * 380
        if xs + 180 < x0 + L:
            rrect(c, xs, y + 120, 180, 80, 20, AMBER, 1); T(c, "TUN", xs + 90, y + 160, 30, ts, INK, 1, stroke=0, maxw=160)
    T(c, "WITHOUT TUNS", x0, y - 90, 28, ts, SOFT, vis(lt, 0.4), w=700, fam="Inter", align="l", maxw=500)
    T(c, "WITH TUNS (STRETCHED)", x0, y + 250, 28, ts, SOFT, vis(lt, 1.6), w=700, fam="Inter", align="l", maxw=600)

@panel
def p_curl2(c, ts, lt, d, t, S):
    for j in range(40):
        rng = random.Random(j); x = ((rng.random() + lt * 0.15) % 1) * VW; y = rng.random() * 700
        line(c, x, y, x - 30, y + 60, CYAN, 3, 0.4)
    figure(c, 960, 860, 520, CYAN, curl=1)
    T(c, "STILL THERE WHEN IT'S OVER", 960, 160, 56, ts, YEL, vis(lt, 0.6), maxw=1400)

def td9_twist(c, W, H, t, S):
    go(c, W, H, t, S, lsched(S, ["hero", "fragile", "waitout", "primed", "life", "curl2"]))

# ================================================================== MOON SHORT (lunar grey look)
def moon_ground(c, W, y, H, t, a=1.0):
    c.drawRect(skia.Rect.MakeLTRB(0, y, W, H), paint(shader=lin(0, y, 0, H, [(0, REG, a), (1, REG_D, a)])))
    rng = random.Random(4)
    for k in range(14):
        x = rng.random() * W; yy = y + rng.random() * (H - y) * 0.8 + 10; r = rng.uniform(10, 50) * W / 1920
        oval(c, x, yy, r, r * 0.3, REG_D, 0.8 * a); oval(c, x, yy - r * 0.06, r * 0.85, r * 0.22, "#6e6c74", 0.8 * a)

def lander(c, x, y, s, a=1.0, ang=0.0):
    c.save(); c.translate(x, y); c.rotate(ang)
    for sgn in (-1, 1):
        line(c, sgn * s * 0.4, s * 0.2, sgn * s * 0.85, s * 0.75, "#c9c6d6", s * 0.06, a); line(c, sgn * s * 0.95, s * 0.75, sgn * s * 0.75, s * 0.75, "#c9c6d6", s * 0.06, a)
    rrect(c, -s * 0.5, -s * 0.4, s, s * 0.6, s * 0.12, "#d9d6e4", a); rrect(c, -s * 0.5, -s * 0.4, s, s * 0.6, s * 0.12, INK, a, stroke=4)
    circle(c, 0, -s * 0.1, s * 0.16, "#ffd166", a); circle(c, 0, -s * 0.1, s * 0.16, INK, a, stroke=3)
    c.restore()

@panel
def p_q(c, ts, lt, d, t, S):
    moon(c, 960, 520, 360)
    bear(c, 960, 520, 70, t, tun=1, walk=0)
    T(c, "?", 1440, 300, 200, ts, YEL, vis(lt, 0.3))

@panel
def p_crash(c, ts, lt, d, t, S):
    moon_ground(c, VW, 820, 1080, t)
    globe_c(c, 1500, 200, 110, rot=20, tilt=15)
    ti = min(d * 0.45, 3.0); f = prog(lt, 0.0, ti)
    if f < 1: lander(c, lerp(300, 1000, f), lerp(150, 800, ein(f)), 150, ang=-25)
    hit = prog(lt, ti, 0.4)
    if hit > 0:
        circle(c, 1000, 820, 250 * eout(hit), HOT, 0.7 * (1 - prog(lt, ti + 0.3, 1.0)), blur=40)
        rng = random.Random(2)
        for k in range(26):
            an = math.pi + rng.random() * math.pi; r = 420 * eout(prog(lt, ti, 1.6)) * rng.uniform(0.4, 1)
            circle(c, 1000 + math.cos(an) * r, 820 + math.sin(an) * r * 0.6, rng.uniform(5, 14), "#bdbac4", 1 - prog(lt, ti + 1.0, 1.2))
    C(c, "BERESHEET CRASHED", 960, 120, vis(lt, ti), ts, size=36, yellow=True)

@panel
def p_library(c, ts, lt, d, t, S):
    q = eout(prog(lt, 0.2, 1.2))
    for k in range(8):
        y = 700 - k * 18 - q * k * 26
        oval(c, 960, y, 440, 125, mix("#9aa0b8", "#e9e6f2", k / 8), 1); oval(c, 960, y, 440, 125, INK, 1, stroke=3)
        if k == 3:
            oval(c, 960, y, 440, 125, "#ffb347", 0.55 * q)
            for j in range(11): bear(c, 660 + j * 60, y + math.sin(j) * 30, 13, t, tun=1, walk=0, a=q)
    C(c, "DVD-SIZED ARCHIVE", 960, 140, vis(lt, 0.3), ts, size=30)
    C(c, "TUNS SEALED IN RESIN", 960, 890, vis(lt, 1.2), ts, size=30, dot=AMBER)
    NOTE(c, "ARCH MISSION FOUNDATION", 960, 1010, ts, vis(lt, 1.8))

@panel
def p_tough(c, ts, lt, d, t, S):
    for k, (lab, ok) in enumerate((("VACUUM", True), ("DEEP COLD", True), ("RADIATION", True), ("A CRASH?", None))):
        x = 620 + (k % 2) * 680; yc = 230 + (k // 2) * 480; q = vis(lt, 0.3 + k * 0.6)
        circle(c, x, yc, 150, "#2a2a36", q); circle(c, x, yc, 150, WHITE, 0.6 * q, stroke=5)
        if k == 0: bear(c, x, yc, 62, t, tun=1, walk=0, a=q)
        elif k == 1:
            for j in range(6): line(c, x, yc, x + math.cos(j * 1.047) * 80, yc + math.sin(j * 1.047) * 80, "#cfefff", 10, q)
        elif k == 2: bolt(c, x, yc, 80, q, colr=YEL)
        else: lander(c, x, yc + 10, 120, q, ang=-25)
        if ok: check(c, x + 110, yc - 130, 40, q)
        else: T(c, "?", x + 110, yc - 130, 110, ts, YEL, q, maxw=120)
        T(c, lab, x + 0, yc + 190, 32, ts, WHITE, q, maxw=380)

@panel
def p_gun(c, ts, lt, d, t, S):
    rect(c, 0, 0, VW, VH, "#0c0f1e", 0.5)
    for k in range(0, VW, 80): line(c, k, 0, k, VH, "#3b5bd1", 1, 0.25)
    for k in range(0, VH, 80): line(c, 0, k, VW, k, "#3b5bd1", 1, 0.25)
    rrect(c, 200, 470, 440, 160, 30, "#5d6c8f"); rrect(c, 200, 470, 440, 160, 30, WHITE, 0.8, stroke=5)
    rect(c, 640, 520, 760, 60, "#8b96b3"); rect(c, 640, 520, 760, 60, WHITE, 0.8, stroke=4)
    rrect(c, 1440, 380, 200, 340, 20, "#c8a46a"); rrect(c, 1440, 380, 200, 340, 20, INK, stroke=5)
    T(c, "TARGET", 1540, 760, 30, ts, WHITE, 1, w=800, fam="Inter", maxw=300)
    per = 2.6; ph = (lt % per) / per
    if ph < 0.55:
        bx = lerp(660, 1420, ph / 0.55)
        rrect(c, bx - 50, 525, 100, 50, 25, "#f4f0e6"); rrect(c, bx - 50, 525, 100, 50, 25, INK, stroke=3)
        bear(c, bx, 550, 12, t, tun=1, walk=0)
        if ph < 0.1: circle(c, 660, 550, 60, HOT, 0.8, blur=20)
    else: circle(c, 1440, 550, 50, HOT, 0.6 * (1 - (ph - 0.55) / 0.45), blur=20)
    T(c, "TWO-STAGE LIGHT-GAS GUN", 640, 400, 30, ts, WHITE, 1, w=800, fam="Inter", maxw=600)
    C(c, "UNIVERSITY OF KENT · 2021", 960, 150, vis(lt, 0.3), ts, size=32, yellow=True)
    C(c, "TARDIGRADES IN NYLON BULLETS", 960, 860, vis(lt, 1.0), ts, size=30, dot=HOT)

@panel
def p_speed(c, ts, lt, d, t, S):
    x0, x1, y = 380, 1540, 540
    def X(v): return lerp(x0, x1, v / 1500)
    rrect(c, x0, y - 40, X(900) - x0, 80, 40, GREEN, 0.85); rect(c, X(900), y - 40, x1 - X(900) - 40, 80, RED, 0.85); rrect(c, x1 - 80, y - 40, 80, 80, 40, RED, 0.85)
    for v in (0, 500, 1000, 1500): T(c, f"{v:,}", X(v), y + 90, 28, ts, WHITE, 1, w=700, fam="Inter", maxw=260)
    sp = 1400 * eout(prog(lt, 0.3, d * 0.7)); nx = X(sp)
    c.drawPath(poly([(nx, y - 60), (nx - 26, y - 110), (nx + 26, y - 110)]), paint(WHITE))
    bear(c, nx, y - 160, 22, t, tun=1, walk=0, grey=1.0 if sp > 900 else 0.0)
    line(c, X(900), y - 70, X(900), y + 60, YEL, 8)
    T(c, "≈900 M/S", X(900), y - 250, 60, ts, YEL, vis(lt, 0.6), maxw=400)
    T(c, "SOME SURVIVED", (x0 + X(900)) / 2, y, 34, ts, INK, 1, stroke=0, maxw=500)
    T(c, "NONE", (X(900) + x1) / 2, y, 34, ts, WHITE, 1, maxw=300)
    T(c, "METERS PER SECOND", 960, y + 150, 26, ts, SOFT, 1, w=700, fam="Inter", maxw=600)
    C(c, "≈3,240 KM/H · SHOCK ≈1.14 GPa", 960, 960, vis(lt, d * 0.5), ts, size=30)

@panel
def p_verdict(c, ts, lt, d, t, S):
    moon_ground(c, VW, 820, 1080, t)
    for k, (lab, v, colr) in enumerate((("SURVIVAL LIMIT", 0.45, GREEN), ("BERESHEET CRASH", 0.85, RED))):
        q = eout(prog(lt, 0.3 + k * 0.8, 0.9)); y = 330 + k * 200
        rrect(c, 300, y - 45, 1300 * v * q, 90, 45, colr, 0.9)
        T(c, lab, 320, y - 85, 32, ts, WHITE, vis(lt, 0.3 + k * 0.8), align="l", maxw=700)
    T(c, "SHOCK PRESSURE", 960, 150, 36, ts, SOFT, 1, w=700, fam="Inter", maxw=800)
    NOTE(c, "SCHEMATIC, NOT TO SCALE", 960, 1000, ts)
    stamp(c, "PROBABLY NOT", 1300, 640, prog(lt, 2.0, 0.35), 0.7 * ts, color=HOT, size=80, rot=-7)

@panel
def p_nowater(c, ts, lt, d, t, S):
    moon_ground(c, VW, 760, 1080, t)
    globe_c(c, 1500, 220, 120, rot=40, tilt=15)
    bear(c, 720, 640, 120, t, tun=1, walk=0)
    droplet(c, 1150, 480, 95, 1)
    xmark(c, 1150, 480, 105, prog(lt, 0.6, 0.3), colr=HOT)
    C(c, "NO LIQUID WATER = NO WAKE-UP", 960, 120, vis(lt, 0.3), ts, size=32, yellow=True)

MOON = ("q", "crash", "library", "tough", "gun", "speed", "verdict", "nowater")

def td9_moon(c, W, H, t, S):
    seq = S.opts.get("seq", ["q"])
    go(c, W, H, t, S, [(0.0, seq[0])], look="moon")

SCENES = {k: v for k, v in globals().items() if k.startswith("td9_") and callable(v)}
