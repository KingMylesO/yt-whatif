"""Batch 12 scenes: What If You Were Frozen for 100 Years? (+ teaser Short and the hibernation Short).

Look: "frosted glass". The background colour IS the temperature: pale frosted ice-white with an ice honeycomb (ICE look),
deep petrol glass for -196 C storage (DEEP look), peach dawn for 2127 (WARM look), snowy Alaskan forest for the frog.
Colour code: AMBER = life / warmth (an "ember" in the chest of the faceless silhouette), white 6-fold DENDRITES = ice,
TEAL = water / glass, ROSE = tissue. Motif: frost ferns creeping in from the edges, and a temperature + YEAR HUD top right.
short_b12_hibernate has its own look: a moonlit snow hill cut open to show a warm, amber-lit den.
Long-form panels draw natively on 1920x1080; Shorts have their own portrait panels (1080x1920, action in 0.2H-0.58H).
"""
import math, random
import numpy as np
import skia
from common2 import *
import geo

INK, WHITE = "#0e2a3a", "#ffffff"
AMB, AMB_D, YEL = "#ff9a2e", "#c85a08", ACCENT
TEAL, TEAL_D, GLASS, ICEW = "#2f95a8", "#155a6d", "#7fdbe4", "#f4fcff"
ROSE, ROSE_D, RED = "#e8798a", "#b84a60", "#e8453c"
NIGHT_T, NIGHT_B = "#0b1838", "#3b5c8c"
MINT = "#38b98a"

LOOKS = {"ice": ("#eef7f7", "#9cc5d4"), "deep": ("#04111f", "#145069"), "warm": ("#fff3dd", "#f3a578"), "snow": (NIGHT_T, NIGHT_B)}
_dark = [False]

# ------------------------------------------------------------------ text
def fgc(): return WHITE if _dark[0] else INK
def T(c, s, x, y, size, colr=None, a=1.0, maxw=1700, align="c", w=900, fam="Inter Display", st=None):
    if a <= 0.01: return
    colr = colr or fgc(); sz = fit(s, maxw, size, w, fam)
    lum = sum(rgb(colr)) / 765
    sc = INK if lum > 0.5 else "#ffffff"
    text(c, s, x, y, sz, sc, a * (0.95 if lum > 0.5 else 0.7), w=w, fam=fam, align=align, stroke=st if st is not None else sz * 0.17, stroke_col=sc)
    text(c, s, x, y, sz, colr, a, w=w, fam=fam, align=align)

def C(c, s, x, y, p, size=36, y_=False, W=1920, **kw):
    kw.setdefault("bg", YEL if y_ else INK); kw.setdefault("fg", INK if y_ else WHITE); kw.setdefault("a", 0.95)
    m = 40
    def wd(z): f = z * 1.15; return tw(s, f, 700, "Inter") + 1.24 * f + (f * 0.9 if kw.get("dot") else 0)
    while wd(size) > W - 2 * m: size *= 0.96
    ww = wd(size); al = kw.get("align", "c"); left = x - ww / 2 if al == "c" else (x if al == "l" else x - ww)
    x += max(0, m - left) - max(0, left + ww - (W - m))
    chip(c, s, x, y, p, size, **kw)

def pop(t, t0, d=0.4): return prog(t, t0, d)

# ------------------------------------------------------------------ frost, honeycomb, backgrounds
def _fern(p, x, y, ang, L, depth, rng):
    x1, y1 = x + math.cos(ang) * L, y + math.sin(ang) * L
    p.moveTo(x, y); p.lineTo(x1, y1)
    if depth <= 0: return
    n = 7 if depth > 1 else 5
    for i in range(1, n):
        f = i / n
        for s in (-1, 1):
            if rng.random() < 0.12: continue
            _fern(p, x + (x1 - x) * f, y + (y1 - y) * f, ang + s * math.pi / 3, L * 0.42 * (1 - f * 0.75) * rng.uniform(0.7, 1.1), depth - 1, rng)

_IMG = {}
def frost_img(W, H, seed=3):
    k = ("frost", W, H, seed)
    if k not in _IMG:
        surf = skia.Surface(W, H); cc = surf.getCanvas(); cc.clear(skia.ColorTRANSPARENT); rng = random.Random(seed)
        per = 2 * (W + H); n = int(per / 150)
        for i in range(n):
            d = (i + rng.uniform(-0.3, 0.3)) / n * per
            if d < W: x, y, a0 = d, 0, math.pi / 2
            elif d < W + H: x, y, a0 = W, d - W, math.pi
            elif d < 2 * W + H: x, y, a0 = 2 * W + H - d, H, -math.pi / 2
            else: x, y, a0 = 0, per - d, 0
            corner = 1 - min(1, min(x, W - x) / (W * 0.3) + min(y, H - y) / (H * 0.3)) * 0.65
            p = skia.Path(); _fern(p, x, y, a0 + rng.uniform(-0.5, 0.5), rng.uniform(130, 260) * corner, 2, rng)
            cc.drawPath(p, paint(ICEW, 0.16, stroke=7)); cc.drawPath(p, paint(ICEW, 0.8, stroke=2.2))
        _IMG[k] = surf.makeImageSnapshot()
    return _IMG[k]

def frost(c, W, H, a=1.0, creep=1.0, seed=3):
    """frost ferns; creep 0..1 lets them grow in from the frame edge."""
    if a <= 0.01 or creep <= 0.01: return
    p = skia.Paint(); p.setAlphaf(clamp(a)); c.save()
    if creep < 1:
        k = lerp(0.72, 0.30, creep); hole = skia.Path()
        hole.addOval(skia.Rect.MakeLTRB(W * (0.5 - k), H * (0.5 - k), W * (0.5 + k), H * (0.5 + k)))
        c.clipPath(hole, skia.ClipOp.kDifference, True)
    c.drawImage(frost_img(W, H, seed), 0, 0, skia.SamplingOptions(), p); c.restore()
    c.drawPaint(paint(shader=rad(W / 2, H / 2, math.hypot(W, H) / 2, [(0.62, ICEW, 0), (1, ICEW, 0.75 * clamp(a) * creep)])))

def honey_path(W, H, r):
    p = skia.Path(); dx = r * math.sqrt(3); dy = r * 1.5; j = 0; y = -r
    while y < H + r:
        x = -dx + (dx / 2 if j % 2 else 0)
        while x < W + dx:
            pts = [(x + r * math.sin(math.radians(60 * k)), y - r * math.cos(math.radians(60 * k))) for k in range(4)]
            p.moveTo(*pts[0])
            for q in pts[1:]: p.lineTo(*q)
            x += dx
        y += dy; j += 1
    return p

def bg_img(W, H, look):
    k = ("bg", W, H, look)
    if k not in _IMG:
        surf = skia.Surface(W, H); cc = surf.getCanvas(); M = max(W, H); rng = random.Random(5)
        fill_bg(cc, W, H, *LOOKS[look])
        if look in ("ice", "deep"):
            lc = "#ffffff" if look == "ice" else GLASS
            hp = honey_path(W, H, M / 26)
            cc.drawPath(hp, paint(lc, 0.45 if look == "ice" else 0.075, stroke=3))
            for _ in range(26):
                x, y, r = rng.random() * W, rng.random() * H, rng.uniform(0.02, 0.08) * M
                cc.drawCircle(x, y, r, paint("#ffffff" if look == "ice" else GLASS, 0.10 if look == "ice" else 0.03))
            cc.drawPaint(paint(shader=rad(W * 0.5, H * 0.42, M * 0.45, [(0, "#ffffff" if look == "ice" else "#2b8ba3", 0.55 if look == "ice" else 0.4), (1, "#ffffff" if look == "ice" else "#2b8ba3", 0)])))
        else:
            cc.drawPaint(paint(shader=rad(W * 0.5, H * 0.75, M * 0.6, [(0, "#fffbe8", 0.95), (0.4, "#ffe2a8", 0.55), (1, "#ffb27a", 0)])))
            for i in range(18):
                an = math.radians(-180 + i * 10 + 5); L = M * 1.2
                cc.drawPath(poly([(W / 2, H * 0.78), (W / 2 + math.cos(an) * L, H * 0.78 + math.sin(an) * L), (W / 2 + math.cos(an + 0.06) * L, H * 0.78 + math.sin(an + 0.06) * L)]), paint("#fff6dc", 0.28))
        cc.drawPaint(paint(shader=rad(W / 2, H / 2, M * 0.72, [(0.55, INK, 0), (1, INK, 0.28 if look != "deep" else 0.55)])))
        _IMG[k] = surf.makeImageSnapshot()
    return _IMG[k]

def baked(key, W, H, fn, opaque=True):
    """draw fn(canvas) once into an RGBA image (same pixel layout as the frame buffer, so blitting is cheap)."""
    if key not in _IMG:
        at = skia.kPremul_AlphaType; arr = np.zeros((int(H), int(W), 4), np.uint8); surf = skia.Surface(arr, skia.kRGBA_8888_ColorType, at); fn(surf.getCanvas())
        old = [k for k in _IMG if isinstance(k, tuple) and k[0] == "forest"]
        if len(old) > 30: _IMG.pop(old[0])
        _IMG[key] = skia.Image.fromarray(arr.copy(), colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kOpaque_AlphaType if opaque else at)
    return _IMG[key]
_SRC = skia.Paint(BlendMode=skia.BlendMode.kSrc)

def bg(c, W, H, t, look="ice", fr=0.75):
    def mk(cc):
        cc.drawImage(bg_img(W, H, look), 0, 0)
        if look != "warm": frost(cc, W, H, fr * (1 if look == "ice" else 0.45))
    c.drawImage(baked(("bgx", W, H, look, fr), W, H, mk), 0, 0, skia.SamplingOptions(), _SRC)
    for i in range(22):  # drifting ice dust / warm motes
        rng = random.Random(i * 7 + 1)
        x = (rng.random() + 0.012 * t * rng.uniform(0.4, 1.4)) % 1 * W; y = (rng.random() + (0.02 if look != "warm" else -0.02) * t * rng.uniform(0.5, 1.3)) % 1 * H
        circle(c, x, y, rng.uniform(2, 5.5), "#ffffff" if look != "warm" else "#fff2c4", 0.35 + 0.3 * math.sin(t * 1.3 + i))

# ------------------------------------------------------------------ HUD (long-form)
def fmt_temp(v): v = int(round(v)); return f"{'−' if v < 0 else ''}{abs(v)} °C"
def hud(c, t, year, temp, a=1.0):
    if a <= 0: return
    x, y, w, h = 1396, 38, 484, 78
    rrect(c, x, y, w, h, 39, INK, 0.92 * a); rrect(c, x, y, w, h, 39, GLASS, 0.6 * a, stroke=3)
    k = clamp((temp + 196) / 233); tc = hc(k ** 2.2, "#5cc8ff", AMB, "#d7f2ff")
    rrect(c, x + 26, y + 14, 14, 42, 7, "#ffffff", 0.3 * a); f = 6 + 34 * k
    rrect(c, x + 26, y + 56 - f, 14, f, 7, tc, a); circle(c, x + 33, y + 58, 11, tc, a)
    text(c, fmt_temp(temp), x + 60, y + h / 2, 38, tc, a, w=800, align="l")
    line(c, x + 236, y + 18, x + 236, y + h - 18, "#ffffff", 2, 0.35 * a)
    text(c, "YEAR", x + 256, y + h / 2 + 1, 30, "#bfe3ec", a, w=700, fam="Inter", align="l")
    text(c, str(int(round(year))), x + w - 24, y + h / 2, 38, YEL, a, w=900, align="r")

# ------------------------------------------------------------------ panel runner
PANELS = {}
def panel(fn): PANELS[fn.__name__[2:]] = fn; return fn

def play(c, W, H, t, S, spec, hudon=True, lead=0.25):
    """spec: (panel, line, frac[, year, temp]). Panels cross-fade; each fn(c, t_local, dur, t, S) paints its own background."""
    ts = [0.0 if k == 0 else max(0.0, S.lt(s[1], s[2]) - lead) for k, s in enumerate(spec)] + [S.dur]
    for i, s in enumerate(spec):
        t0, t1 = ts[i], ts[i + 1]
        if t < t0 or (i + 1 < len(spec) and t >= t1 + 0.45): continue
        a = 1.0 if i == 0 else ease(prog(t, t0, 0.4))
        with Layer(c, a) as on:
            if on: PANELS[s[0]](c, t - t0, t1 - t0, t, S)
    if hudon:
        i = max(k for k in range(len(spec)) if t >= ts[k]); s = spec[i]; pv = spec[i - 1] if i else s
        if len(s) > 3:
            q = ease(prog(t, ts[i], 1.2)); lt, d = t - ts[i], ts[i + 1] - ts[i]
            def val(v, x, dd): return v(x, dd) if callable(v) else v
            y1, k1 = val(s[3], lt, d), val(s[4], lt, d)
            y0, k0 = (val(pv[3], 1e9, 1), val(pv[4], 1e9, 1)) if len(pv) > 3 else (y1, k1)
            hud(c, t, y1 if callable(s[3]) else lerp(y0, y1, q), k1 if callable(s[4]) else lerp(k0, k1, q))

# ------------------------------------------------------------------ crystals, molecules, cells
_DP = {}
def dendrite(c, x, y, r, grow=1.0, colr=ICEW, a=1.0, rot_=0.0, seed=1, w=0.05, glow=True):
    """six-fold snow crystal, unit path cached and scaled."""
    if grow <= 0.01 or a <= 0.01: return
    if seed not in _DP:
        rng = random.Random(seed); p = skia.Path(); hexr = 0.16
        br = [(0.32, 0.2 + 0.1 * rng.random()), (0.5, 0.24 + 0.12 * rng.random()), (0.68, 0.16 + 0.08 * rng.random()), (0.84, 0.09)]
        for k in range(6):
            an = k * math.pi / 3; ca, sa = math.cos(an), math.sin(an)
            p.moveTo(0, 0); p.lineTo(ca, sa)
            for f, L in br:
                for s in (-1, 1):
                    b = an + s * math.pi / 3
                    p.moveTo(ca * f, sa * f); p.lineTo(ca * f + math.cos(b) * L, sa * f + math.sin(b) * L)
            p.moveTo(math.cos(an) * hexr, math.sin(an) * hexr); p.lineTo(math.cos(an + math.pi / 3) * hexr, math.sin(an + math.pi / 3) * hexr)
        _DP[seed] = p
    c.save(); c.translate(x, y); c.rotate(rot_); s = r * grow; c.scale(s, s)
    if glow: c.drawPath(_DP[seed], paint(TEAL if not _dark[0] else "#bfefff", 0.35 * a, stroke=w * 2.4))
    c.drawPath(_DP[seed], paint(colr, a, stroke=w)); c.restore()

def _lat(n, m, sp):
    out = []
    for j in range(m):
        for i in range(n):
            x = i * sp * math.sqrt(3) + (sp * math.sqrt(3) / 2 if j % 2 else 0); y = j * sp * 1.5
            out.append((x, y)); out.append((x, y + sp))
    return out

def molecules(c, x0, y0, w, h, t, order=0.0, motion=1.0, r=17, sp=58, seed=2, a=1.0, spread=1.0, tint=None):
    """water in a box: order 0 = random/liquid, 1 = ice honeycomb. motion 0 = frozen in place (glass when order = 0)."""
    n = max(2, int(w / (sp * math.sqrt(3)))) ; m = max(2, int((h - sp) / (sp * 1.5)) + 1)
    lat = _lat(n, m, sp); lw = max(p[0] for p in lat); lh = max(p[1] for p in lat); rng = random.Random(seed)
    ox, oy = x0 + (w - lw) / 2, y0 + (h - lh) / 2; pts = []
    for i, (lx, ly) in enumerate(lat):
        px, py = rng.uniform(r * 1.5, w - r * 1.5), rng.uniform(r * 1.5, h - r * 1.5)
        lx0, ly0 = ox + lx, oy + ly
        # liquid spot: near its lattice spot but scrambled, denser than ice
        gx = x0 + w / 2 + (lx0 - x0 - w / 2) * 0.9 + (px - w / 2) * 0.16; gy = y0 + h / 2 + (ly0 - y0 - h / 2) * 0.9 + (py - h / 2) * 0.2
        ph = rng.random() * 6.28; sp_ = rng.uniform(0.8, 1.6)
        gx += motion * 26 * math.sin(t * sp_ * 1.7 + ph); gy += motion * 26 * math.cos(t * sp_ * 1.3 + ph * 2)
        gx = clamp(gx, x0 + r * 1.4, x0 + w - r * 1.4); gy = clamp(gy, y0 + r * 1.4, y0 + h - r * 1.4)
        q = ease(clamp(order * 1.6 - 0.6 * (lx / max(lw, 1)))) if 0 < order < 1 else order
        lx1 = x0 + w / 2 + (lx0 - x0 - w / 2) * spread; ly1 = y0 + h / 2 + (ly0 - y0 - h / 2) * spread
        an = rng.random() * 6.28 + motion * t * rng.uniform(-1.5, 1.5) * (1 - q)
        pts.append((lerp(gx, lx1, q), lerp(gy, ly1, q), an, q))
    if order > 0.3:
        for i in range(len(pts)):
            for j in range(i + 1, min(len(pts), i + 2 * n + 4)):
                if abs(math.hypot(lat[i][0] - lat[j][0], lat[i][1] - lat[j][1]) - sp) < 3:
                    q = min(pts[i][3], pts[j][3])
                    if q > 0.6: line(c, pts[i][0], pts[i][1], pts[j][0], pts[j][1], WHITE, 7, a * (q - 0.6) * 2.2)
    for (px, py, an, q) in pts:
        for s in (-0.91, 0.91): circle(c, px + math.cos(an + s) * r * 0.95, py + math.sin(an + s) * r * 0.95, r * 0.5, WHITE, a)
        circle(c, px, py, r, tint or mix(TEAL, "#58b9e6", q), a); circle(c, px - r * 0.3, py - r * 0.3, r * 0.3, WHITE, 0.45 * a)

def cell(c, x, y, r, t, shrink=0.0, seed=0, colr=ROSE, a=1.0, squash=(1, 1)):
    if a <= 0.01: return
    rng = random.Random(seed); N = 40; pts = []; ph = rng.random() * 6; spk = [rng.uniform(-1, 1) for _ in range(12)]
    R = r * (1 - 0.32 * shrink)
    for i in range(N):
        an = 2 * math.pi * i / N
        w_ = 1 + 0.035 * math.sin(3 * an + t * 1.4 + ph) + 0.03 * math.sin(5 * an - t + ph)
        w_ += shrink * 0.16 * math.sin(an * 9 + ph) * (0.6 + 0.4 * spk[i % 12])
        pts.append((x + math.cos(an) * R * w_ * squash[0], y + math.sin(an) * R * w_ * squash[1]))
    p = skia.Path(); p.moveTo((pts[0][0] + pts[-1][0]) / 2, (pts[0][1] + pts[-1][1]) / 2)
    for i in range(N): q = pts[(i + 1) % N]; p.quadTo(pts[i][0], pts[i][1], (pts[i][0] + q[0]) / 2, (pts[i][1] + q[1]) / 2)
    p.close(); base = mix(colr, "#8a4a5c", 0.45 * shrink)
    c.drawPath(p, paint(shader=rad(x - R * 0.3, y - R * 0.3, R * 1.6, [(0, mix(base, WHITE, 0.55), 1), (1, base, 1)]), a=a))
    c.drawPath(p, paint(mix(base, INK, 0.35), a, stroke=max(3, r * 0.05)))
    for k in range(7):
        an = rng.random() * 6.28; d = rng.uniform(0.45, 0.75) * R
        oval(c, x + math.cos(an) * d * squash[0], y + math.sin(an) * d * squash[1], r * 0.09, r * 0.05, mix(base, INK, 0.2), 0.55 * a)
    circle(c, x + R * 0.08, y + R * 0.05, R * 0.34, mix(base, "#5b2a52", 0.5), 0.9 * a); circle(c, x + R * 0.0, y - R * 0.03, R * 0.12, WHITE, 0.35 * a)

# ------------------------------------------------------------------ people, pod
def hc(k, cold, hot, mid="#d3e3e4"):
    """cold -> hot colour ramp through a pale middle, so half-warm never turns muddy grey."""
    k = clamp(k); return mix(cold, mid, k * 2) if k < 0.5 else mix(mid, hot, k * 2 - 1)
def body(c, x, y, h, heat=1.0, arms=(8, 8), ember=1.0, t=0.0, a=1.0, colr=None, wide=0.0, out=True):
    """faceless front-view person, feet at (x, y). arms: degrees away from the body (180 = straight up)."""
    if a <= 0.01: return
    col_ = colr or hc(heat, "#7fb0c4", "#f2b27a"); dk = mix(col_, INK, 0.35)
    sh = lin(x - 0.16 * h, 0, x + 0.16 * h, 0, [(0, mix(col_, WHITE, 0.28), 1), (0.55, col_, 1), (1, dk, 1)])
    def P(k):  # k = extra outline px
        kw = dict(shader=sh) if k == 0 else {}
        def pn(w): return paint(INK, 1, stroke=w + 2 * k) if k else paint(stroke=w, shader=sh)
        fl = paint(INK) if k else paint(shader=sh)
        for s, ang in ((-1, arms[0]), (1, arms[1])):
            sx, sy = x + s * 0.105 * h, y - 0.785 * h; an = math.radians(ang)
            ex, ey = sx + s * math.sin(an) * 0.17 * h, sy + math.cos(an) * 0.17 * h; an2 = math.radians(ang * 1.05 + (0 if ang > 60 else -4))
            hx, hy = ex + s * math.sin(an2) * 0.165 * h, ey + math.cos(an2) * 0.165 * h
            p = skia.Path(); p.moveTo(sx, sy); p.quadTo(ex, ey, hx, hy); c.drawPath(p, pn(0.056 * h)); c.drawCircle(hx, hy, 0.03 * h + k, fl)
            lx0, lx1 = x + s * 0.045 * h, x + s * (0.055 + wide) * h
            p = skia.Path(); p.moveTo(lx0, y - 0.47 * h); p.quadTo(lx0 + s * 0.012 * h, y - 0.25 * h, lx1, y - 0.035 * h); c.drawPath(p, pn(0.078 * h))
            c.drawOval(skia.Rect.MakeLTRB(lx1 - 0.036 * h - k + s * 0.012 * h, y - 0.045 * h - k, lx1 + 0.036 * h + k + s * 0.012 * h, y + k), fl)
        p = skia.Path(); kk = k
        p.moveTo(x - 0.03 * h - kk, y - 0.86 * h); p.cubicTo(x - 0.05 * h, y - 0.825 * h - kk, x - 0.135 * h - kk, y - 0.83 * h - kk, x - 0.135 * h - kk, y - 0.77 * h)
        p.cubicTo(x - 0.125 * h - kk, y - 0.68 * h, x - 0.085 * h - kk, y - 0.64 * h, x - 0.088 * h - kk, y - 0.47 * h); p.lineTo(x - 0.07 * h, y - 0.44 * h + kk)
        p.lineTo(x + 0.07 * h, y - 0.44 * h + kk); p.lineTo(x + 0.088 * h + kk, y - 0.47 * h); p.cubicTo(x + 0.085 * h + kk, y - 0.64 * h, x + 0.125 * h + kk, y - 0.68 * h, x + 0.135 * h + kk, y - 0.77 * h)
        p.cubicTo(x + 0.135 * h + kk, y - 0.83 * h - kk, x + 0.05 * h, y - 0.825 * h - kk, x + 0.03 * h + kk, y - 0.86 * h); p.close(); c.drawPath(p, fl)
        c.drawOval(skia.Rect.MakeLTRB(x - 0.056 * h - k, y - h - k, x + 0.056 * h + k, y - 0.858 * h + k), fl)
    with Layer(c, a):
        if out: P(max(3, h * 0.007))
        P(0)
        if ember > 0:
            pu = 1 + 0.08 * math.sin(t * 5); ex, ey = x + 0.02 * h, y - 0.73 * h
            c.drawCircle(ex, ey, 0.13 * h * pu, paint(shader=rad(ex, ey, 0.13 * h * pu, [(0, "#fff3c4", 0.95 * ember), (0.25, AMB, 0.75 * ember), (1, AMB, 0)])))

def pod(c, x, y, h, t, lid=0.0, frosty=0.0, heat=1.0, ember=1.0, person=True, a=1.0, base=True, arms=(8, 8)):
    """upright capsule, centre (x, y), height h. lid 0 closed .. 1 slid open to the left. frosty 0..1."""
    if a <= 0.01: return
    w = 0.44 * h
    with Layer(c, a):
        if base:
            oval(c, x, y + 0.53 * h, 0.42 * h, 0.05 * h, INK, 0.35)
            rrect(c, x - 0.3 * h, y + 0.44 * h, 0.6 * h, 0.09 * h, 0.03 * h, "#27485a"); rrect(c, x - 0.3 * h, y + 0.44 * h, 0.6 * h, 0.025 * h, 0.012 * h, "#7fa6b5")
            for k in range(5): circle(c, x + (k - 2) * 0.06 * h, y + 0.496 * h, 0.009 * h, [AMB, GLASS][(k + int(t * 2)) % 2], 0.95)
        for s in (-1, 1):  # pipes
            p = skia.Path(); p.moveTo(x + s * w * 0.42, y - 0.3 * h); p.cubicTo(x + s * w * 0.95, y - 0.28 * h, x + s * w * 0.62, y + 0.2 * h, x + s * w * 0.62, y + 0.47 * h)
            c.drawPath(p, paint(INK, 0.9, stroke=0.034 * h)); c.drawPath(p, paint("#8fb6c4", 1, stroke=0.02 * h))
        R = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, 0.97 * h), w / 2, w / 2)
        c.drawRRect(R, paint(INK, 1, stroke=0.016 * h)); c.drawRRect(R, paint(shader=lin(x - w / 2, 0, x + w / 2, 0, [(0, "#e9f3f5", 1), (0.3, "#b8d0d8", 1), (0.75, "#6d93a2", 1), (1, "#41677a", 1)])))
        m = 0.045 * h
        I = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2 + m, y - h / 2 + m, w - 2 * m, 0.97 * h - 2 * m), w / 2 - m, w / 2 - m)
        ic = hc(heat, "#0d3246", "#4a2a1c", "#1d3c4a")
        c.drawRRect(I, paint(shader=rad(x, y - 0.15 * h, 0.55 * h, [(0, mix(ic, WHITE, 0.3), 1), (1, ic, 1)])))
        c.save(); c.clipRRect(I, doAntiAlias=True)
        if person: body(c, x, y + 0.40 * h, 0.80 * h, heat, arms=arms, ember=ember, t=t, wide=0.005)
        if frosty > 0:
            c.drawRRect(I, paint(ICEW, 0.28 * frosty))
            q = skia.Paint(); q.setAlphaf(clamp(frosty)); k = 0.97 * h / 1080
            c.save(); c.translate(x - w / 2, y - h / 2); c.scale(w / 620, 0.97 * h / 1080)
            c.drawImage(frost_img(620, 1080, 9), 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), q); c.restore()
        c.restore()
        if lid < 0.98:  # glass cover
            c.save(); c.translate(-w * 0.95 * ease(lid), 0); c.save(); c.clipRRect(I, doAntiAlias=True)
            c.drawRRect(I, paint(GLASS, 0.14)); gx = x - w * 0.36
            c.drawPath(poly([(gx, y - h / 2), (gx + w * 0.16, y - h / 2), (gx - w * 0.02, y + h / 2), (gx - w * 0.18, y + h / 2)]), paint(WHITE, 0.16))
            c.drawPath(poly([(gx + w * 0.24, y - h / 2), (gx + w * 0.29, y - h / 2), (gx + w * 0.11, y + h / 2), (gx + w * 0.06, y + h / 2)]), paint(WHITE, 0.14))
            c.restore(); c.drawRRect(I, paint("#d9f4f8", 0.85, stroke=0.008 * h)); c.restore()

def vapour(c, x, y, w, t, a=1.0, n=16, rise=120, colr="#ffffff", seed=0):
    for i in range(n):
        rng = random.Random(i + seed * 50); q = (rng.random() + t * rng.uniform(0.08, 0.16)) % 1
        r = lerp(26, 90, q); xx = x + (rng.random() - 0.5) * w + math.sin(t * 0.7 + i) * 24
        c.drawCircle(xx, y - rise * q, r, paint(shader=rad(xx, y - rise * q, r, [(0, colr, 0.42 * a * math.sin(q * math.pi)), (1, colr, 0)])))

def hall(c, W, H, t, floor=0.86):
    """cryo hall floor and back-wall ribs on top of a bg look."""
    wc = "#ffffff" if not _dark[0] else GLASS
    for i in range(9):
        x = W * (i + 0.5) / 9
        rrect(c, x - 5, 0.1 * H, 10, (floor - 0.1) * H, 5, wc, 0.22 if not _dark[0] else 0.08)
    c.drawRect(skia.Rect.MakeLTRB(0, floor * H, W, H), paint(shader=lin(0, floor * H, 0, H, [(0, "#5f93a6" if not _dark[0] else "#0c3548", 0.75), (1, INK, 0.92)])))
    line(c, 0, floor * H, W, floor * H, WHITE, 4, 0.5)

# ------------------------------------------------------------------ frog (side view, facing right)
def frog_path():
    p = skia.Path(); p.moveTo(-1.02, 0.30)
    p.cubicTo(-1.10, 0.02, -0.86, -0.22, -0.55, -0.38); p.cubicTo(-0.2, -0.56, 0.05, -0.70, 0.34, -0.80)
    p.cubicTo(0.45, -0.84, 0.47, -0.96, 0.62, -0.97); p.cubicTo(0.76, -0.97, 0.80, -0.86, 0.86, -0.79)
    p.cubicTo(1.0, -0.72, 1.16, -0.62, 1.18, -0.53); p.cubicTo(1.18, -0.44, 1.02, -0.38, 0.88, -0.32)
    p.cubicTo(0.78, -0.18, 0.74, -0.04, 0.62, 0.12); p.cubicTo(0.4, 0.36, 0.0, 0.42, -0.4, 0.42); p.cubicTo(-0.75, 0.44, -0.98, 0.42, -1.02, 0.30); p.close()
    return p
_FP = frog_path()
def frog(c, x, y, s, t=0.0, freeze=0.0, a=1.0, see=0.0, liver=0.0, sugar=0.0, inner_ice=0.0, beat=1.0, face=1, hop=0.0, breathe=True):
    """wood frog: tan, dark eye mask, pale lip line. see 0..1 fades to a see-through body with organs."""
    if a <= 0.01: return
    br = 1 + (0.02 * math.sin(t * 3) if breathe and freeze < 0.5 else 0); o = 0.05
    tan, tan_d, bel = mix("#c98f52", "#8fc4d8", freeze * 0.92), mix("#6e4423", "#4f8fa8", freeze * 0.9), mix("#f2dcb4", "#dff3fa", freeze * 0.95)
    msk = mix("#3a2113", "#355c70", freeze * 0.6); ol = mix("#40240f", "#23495c", freeze * 0.8)
    with Layer(c, a):
        c.save(); c.translate(x, y); c.scale(s * face, s); c.rotate(-14 * hop)
        def leg(pts, w, colr):
            p = skia.Path(); p.moveTo(*pts[0])
            for q in pts[1:]: p.lineTo(*q)
            c.drawPath(p, paint(ol, 1, stroke=w + 2 * o)); c.drawPath(p, paint(colr, 1, stroke=w))
        ext = hop
        # far legs
        leg([(0.38, 0.05), (0.30, 0.32), (0.44 - 0.1 * ext, 0.56)], 0.1, mix(tan, ol, 0.3))
        # hind foot + shin
        foot = [(-0.62, 0.40), (-0.86 - 0.7 * ext, 0.54 + 0.1 * ext), (0.0 - 1.9 * ext, 0.585 + 0.2 * ext)]
        leg([foot[0], foot[1]], 0.16, mix(tan, ol, 0.12)); leg([foot[1], foot[2]], 0.085, mix(tan, ol, 0.12))
        for k in range(3): leg([foot[2], (foot[2][0] + (0.2 - 0.04 * k) * (1 if ext < 0.3 else -1), 0.52 + 0.05 * k + 0.2 * ext)], 0.04, mix(tan, ol, 0.12))
        c.save(); c.scale(1, br)
        c.drawPath(_FP, paint(ol, 1, stroke=2 * o))
        c.drawPath(_FP, paint(shader=lin(0, -0.9, 0, 0.45, [(0, mix(tan, WHITE, 0.12), 1), (0.55, tan, 1), (0.82, bel, 1), (1, bel, 1)]), a=1))
        c.save(); c.clipPath(_FP, doAntiAlias=True)
        rng = random.Random(4)
        for k in range(15): oval(c, rng.uniform(-0.85, 0.3), rng.uniform(-0.45, 0.05), rng.uniform(0.02, 0.055), rng.uniform(0.018, 0.04), tan_d, 0.5 * (1 - see))
        p = skia.Path(); p.moveTo(0.30, -0.70); p.cubicTo(-0.1, -0.58, -0.5, -0.36, -0.9, -0.02); c.drawPath(p, paint(mix(tan, "#ffe3b0", 0.55), 0.9 * (1 - see), stroke=0.05))
        if see > 0:
            c.drawPath(_FP, paint(mix("#ffe9cf", "#d6eef5", max(freeze, inner_ice)), 0.93 * see))
            if inner_ice > 0:  # ice under the skin and round the organs
                c.drawPath(_FP, paint("#59b9d8", 0.95 * inner_ice * see, stroke=0.26)); c.drawPath(_FP, paint(ICEW, 0.95 * inner_ice * see, stroke=0.15))
            gut = skia.Path(); gut.moveTo(-0.62, 0.05)
            for k in range(7): gut.quadTo(-0.55 + k * 0.1, -0.16 if k % 2 else 0.2, -0.48 + k * 0.1, 0.05)
            c.drawPath(gut, paint("#d58f86", see, stroke=0.085))
            lv = skia.Path(); lv.moveTo(0.02, 0.1); lv.cubicTo(-0.02, -0.25, 0.25, -0.34, 0.42, -0.2); lv.cubicTo(0.5, 0.0, 0.3, 0.2, 0.02, 0.1); lv.close()
            if liver > 0: circle(c, 0.24, -0.06, 0.42, AMB, 0.55 * liver * see, blur=0.12)
            c.drawPath(lv, paint(mix("#9c4a34", AMB, liver * 0.75), see)); c.drawPath(lv, paint(ol, 0.7 * see, stroke=0.02))
            hb = 1 + 0.16 * beat * max(0, math.sin(t * 6)); circle(c, 0.56, -0.24, 0.09 * hb, mix("#d8343f", "#8aa9b8", 1 - beat), see); circle(c, 0.53, -0.27, 0.03, WHITE, 0.6 * see)
        c.restore(); c.restore()
        # thigh + front leg on top
        hx = -0.60
        c.save(); c.translate(hx, 0.17); c.rotate(-24 - 25 * ext); a_ = 1 - 0.75 * see
        oval(c, 0, 0, 0.43 + o, 0.235 + o, ol, a_); oval(c, 0, 0, 0.43, 0.235, tan, a_)
        for k in (-0.2, 0.02, 0.22): line(c, k, -0.18, k + 0.07, 0.10, tan_d, 0.07, 0.55 * a_)
        c.restore()
        leg([(0.55, 0.0), (0.66, 0.28), (0.60 + 0.15 * ext, 0.56)], 0.115, tan if see < 0.5 else mix(tan, WHITE, 0.4))
        for k in (-0.12, 0.0, 0.12): leg([(0.60 + 0.15 * ext, 0.56), (0.72 + k + 0.15 * ext, 0.60)], 0.035, tan)
        # mask, lip, eye
        m = skia.Path(); m.moveTo(1.10, -0.60); m.cubicTo(0.95, -0.72, 0.8, -0.80, 0.6, -0.78); m.cubicTo(0.45, -0.74, 0.36, -0.6, 0.32, -0.42); m.cubicTo(0.5, -0.40, 0.8, -0.52, 1.10, -0.60); m.close()
        c.drawPath(m, paint(msk, 0.95)); circle(c, 0.47, -0.55, 0.075, mix(tan, msk, 0.35)); 
        p = skia.Path(); p.moveTo(1.13, -0.51); p.cubicTo(0.9, -0.44, 0.65, -0.38, 0.34, -0.33); c.drawPath(p, paint(mix("#fff1d2", WHITE, freeze), 1, stroke=0.055))
        p = skia.Path(); p.moveTo(1.12, -0.455); p.cubicTo(0.95, -0.40, 0.8, -0.35, 0.68, -0.335); c.drawPath(p, paint(ol, 0.8, stroke=0.022))
        circle(c, 1.09, -0.64, 0.018, ol)
        circle(c, 0.65, -0.82, 0.125, ol)
        if freeze < 0.55:
            circle(c, 0.655, -0.82, 0.10, "#e8b54a"); oval(c, 0.665, -0.82, 0.066, 0.05, "#140a05"); circle(c, 0.69, -0.85, 0.022, WHITE)
        else:
            circle(c, 0.655, -0.82, 0.10, mix(tan, WHITE, 0.25)); line(c, 0.575, -0.80, 0.735, -0.80, ol, 0.025)
        if freeze > 0.05:
            c.save(); c.clipPath(_FP, doAntiAlias=True)
            c.drawPath(_FP, paint(ICEW, 0.6 * freeze, stroke=0.10))
            for k in range(5):
                r2 = random.Random(k); c.save(); c.translate(-0.75 + k * 0.33, -0.18 - 0.1 * k + 0.12 * (k % 2)); c.restore()
            c.restore()
        c.restore()
    if freeze > 0.05 and see < 0.5:
        for k in range(7):
            r2 = random.Random(k + 3)
            dendrite(c, x + face * s * (-0.8 + k * 0.27), y + s * (-0.05 - 0.09 * k + 0.12 * (k % 2)), s * r2.uniform(0.09, 0.15), freeze, a=0.9 * a * freeze, rot_=k * 17, seed=k % 4 + 1, w=0.07, glow=False)

# ------------------------------------------------------------------ organs, lab things
def kidney_path(s=1.0):
    p = skia.Path(); p.moveTo(-0.05, -1.0)
    p.cubicTo(-0.62, -1.02, -0.78, -0.4, -0.76, 0.05); p.cubicTo(-0.74, 0.6, -0.45, 1.02, 0.02, 0.98)
    p.cubicTo(0.42, 0.95, 0.5, 0.62, 0.34, 0.36); p.cubicTo(0.2, 0.14, 0.2, -0.12, 0.34, -0.36); p.cubicTo(0.52, -0.68, 0.36, -0.98, -0.05, -1.0); p.close()
    return p
_KP = kidney_path()
def kidney(c, x, y, s, t=0.0, glassy=0.0, heat=0.0, dots=0.0, a=1.0, drops=0.0, flip=1, vessels=True, seed=1, fail=0.0):
    if a <= 0.01: return
    base = hc(1 - glassy, "#a8dfe8", "#c9505a", "#e6b7c3"); dk = mix("#7a2230", "#2b7f95", glassy)
    c.save(); c.translate(x, y); c.scale(s * flip, s)
    with Layer(c, a):
        if vessels:
            for yy, cc_, ye in ((-0.14, "#d8343f", -0.3), (0.06, "#3f6fc4", 0.02), (0.26, "#e6c063", 0.95)):
                p = skia.Path(); p.moveTo(0.1, yy); p.cubicTo(0.45, yy, 0.6, yy, 0.72 if ye > 0.5 else 1.0, ye)
                c.drawPath(p, paint(INK, 1, stroke=0.17)); c.drawPath(p, paint(mix(cc_, "#a9dbe6", glassy * 0.7), 1, stroke=0.115))
        if heat > 0: circle(c, -0.2, 0, 1.25, AMB, 0.4 * heat, blur=0.25)
        c.drawPath(_KP, paint(INK, 1, stroke=0.085))
        c.drawPath(_KP, paint(shader=rad(-0.35, -0.4, 1.9, [(0, mix(base, WHITE, 0.45), 1), (0.45, base, 1), (1, dk, 1)]), a=1 - 0.22 * glassy))
        c.save(); c.clipPath(_KP, doAntiAlias=True)
        for k in range(7):  # branching vessels
            an = math.radians(110 + k * 23); p = skia.Path(); p.moveTo(0.28, 0.0)
            mx, my = 0.28 + math.cos(an) * 0.45, math.sin(an) * 0.45; p.quadTo(mx, my * 0.7, 0.2 + math.cos(an) * 0.95, math.sin(an) * 1.0)
            c.drawPath(p, paint(mix(dk, "#3a1a12", dots * 0.6), 0.6, stroke=0.05))
            for s_ in (-0.3, 0.3):
                c.drawLine(mx, my * 0.8, mx + math.cos(an + s_) * 0.45, my * 0.8 + math.sin(an + s_) * 0.45, paint(mix(dk, "#3a1a12", dots * 0.6), 0.5, stroke=0.03))
        if dots > 0:
            rng = random.Random(seed)
            for k in range(110):
                q = rng.random(); an = math.radians(105 + rng.uniform(0, 1) * 150); d = rng.uniform(0.1, 1.05)
                px, py = 0.25 + math.cos(an) * d * 0.95, math.sin(an) * d
                if q < dots: circle(c, px + 0.012 * math.sin(t * 9 + k) * heat, py + 0.012 * math.cos(t * 8 + k) * heat, 0.028, mix("#2a1712", "#ffd23f", heat), 1)
        if heat > 0: c.drawPath(_KP, paint(AMB, 0.28 * heat))
        if glassy > 0.02:
            c.drawPath(poly([(-0.55, -1), (-0.3, -1), (-0.62, 1), (-0.87, 1)]), paint(WHITE, 0.38 * glassy)); c.drawPath(poly([(-0.18, -1), (-0.1, -1), (-0.42, 1), (-0.5, 1)]), paint(WHITE, 0.32 * glassy))
        if fail > 0:
            for pts in ([(-0.5, -0.9), (-0.32, -0.45), (-0.5, -0.1), (-0.2, 0.3), (-0.34, 0.95)], [(-0.32, -0.45), (0.1, -0.62), (0.4, -0.5)], [(-0.2, 0.3), (0.12, 0.5), (0.3, 0.8)]):
                c.drawPath(poly(pts, False), paint(INK, fail, stroke=0.04))
        c.restore()
        oval(c, -0.38, -0.5, 0.09, 0.2, WHITE, 0.45)
    c.restore()
    if drops > 0:
        for k in range(3):
            q = (t * 0.7 + k / 3) % 1; dx, dy = x + flip * s * 0.72, y + s * (1.0 + q * 0.6); r = s * 0.075
            p = skia.Path(); p.moveTo(dx, dy - r * 2); p.quadTo(dx + r * 1.4, dy, dx, dy + r); p.quadTo(dx - r * 1.4, dy, dx, dy - r * 2)
            c.drawPath(p, paint("#f2c230", drops * (1 - q))); c.drawPath(p, paint(INK, drops * (1 - q), stroke=3))

def rat(c, x, y, s, t=0.0, a=1.0, colr="#e9e4de"):
    """white lab rat, side view, facing right, feet on y."""
    if a <= 0.01: return
    ol = "#5d5a62"; pk = "#f0a9ac"; o = max(2.5, s * 0.03)
    with Layer(c, a):
        p = skia.Path(); p.moveTo(x - s * 0.8, y - s * 0.22); p.cubicTo(x - s * 1.3, y - s * 0.2, x - s * 1.4, y - s * 0.65, x - s * (1.75 + 0.06 * math.sin(t * 2)), y - s * 0.45)
        c.drawPath(p, paint(ol, 1, stroke=s * 0.09 + 2 * o)); c.drawPath(p, paint(pk, 1, stroke=s * 0.09))
        for dx in (-0.55, 0.5): rrect(c, x + dx * s - s * 0.15, y - s * 0.12, s * 0.34, s * 0.12, s * 0.06, pk); rrect(c, x + dx * s - s * 0.15, y - s * 0.12, s * 0.34, s * 0.12, s * 0.06, ol, stroke=o)
        b = skia.Path(); b.moveTo(x - s * 0.9, y - s * 0.12); b.cubicTo(x - s * 1.05, y - s * 0.75, x - s * 0.35, y - s * 0.92, x + s * 0.2, y - s * 0.72)
        b.cubicTo(x + s * 0.5, y - s * 0.82, x + s * 0.85, y - s * 0.6, x + s * 1.12, y - s * 0.32); b.cubicTo(x + s * 1.1, y - s * 0.2, x + s * 0.85, y - s * 0.17, x + s * 0.6, y - s * 0.14); b.cubicTo(x + s * 0.2, y, x - s * 0.5, y + s * 0.0, x - s * 0.9, y - s * 0.12); b.close()
        c.drawPath(b, paint(ol, 1, stroke=2 * o)); c.drawPath(b, paint(shader=lin(0, y - s * 0.9, 0, y, [(0, "#ffffff", 1), (1, colr, 1)])))
        circle(c, x + s * 0.42, y - s * 0.72, s * 0.17 + o, ol); circle(c, x + s * 0.42, y - s * 0.72, s * 0.17, pk)
        circle(c, x + s * 0.78, y - s * 0.5, s * 0.05, "#7a1f2b"); circle(c, x + s * 1.11, y - s * 0.31, s * 0.045, pk)
        for k in (-1, 0, 1): line(c, x + s * 0.98, y - s * 0.3, x + s * 1.3, y - s * (0.3 - 0.09 * k), ol, 2, 0.6)

def embryo_ball(c, x, y, r, t, a=1.0, cold=0.0, n=8):
    """an early embryo as a small ball of cells inside its clear shell."""
    if a <= 0.01: return
    base = mix("#f6b27c", "#a8dfe8", cold)
    circle(c, x, y, r * 1.5, AMB if cold < 0.5 else GLASS, 0.18 * a, blur=r * 0.35)
    circle(c, x, y, r * 1.18, WHITE, 0.28 * a); circle(c, x, y, r * 1.18, mix(base, WHITE, 0.6), a, stroke=r * 0.1)
    pts = [(0.5 * math.cos(k * 2 * math.pi / 6), 0.5 * math.sin(k * 2 * math.pi / 6)) for k in range(6)] + [(-0.1, 0.14), (0.12, -0.12)]
    for k, (px, py) in enumerate(pts[:n]):
        xx, yy, rr = x + px * r, y + py * r, r * 0.42
        c.drawCircle(xx, yy, rr, paint(shader=rad(xx - rr * 0.3, yy - rr * 0.3, rr * 1.5, [(0, mix(base, WHITE, 0.6), 1), (1, mix(base, INK, 0.12), 1)]), a=a))
        circle(c, xx, yy, rr, mix(base, INK, 0.45), a, stroke=max(1.5, r * 0.035)); circle(c, xx + rr * 0.1, yy + rr * 0.05, rr * 0.3, mix(base, "#7a3a4a", 0.45), 0.7 * a)

def dewar(c, x, y, h, t, a=1.0, label="LN₂"):
    """steel storage tank, base centre (x, y)."""
    if a <= 0.01: return
    w = 0.62 * h
    with Layer(c, a):
        oval(c, x, y, w * 0.56, h * 0.05, INK, 0.35)
        g = lin(x - w / 2, 0, x + w / 2, 0, [(0, "#8fb0bd", 1), (0.25, "#f1f8fa", 1), (0.6, "#a9c4cf", 1), (1, "#527788", 1)])
        R = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - 0.8 * h, w, 0.8 * h), w * 0.16, w * 0.16)
        c.drawRRect(R, paint(INK, 1, stroke=10)); c.drawRRect(R, paint(shader=g))
        N = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w * 0.24, y - 0.95 * h, w * 0.48, 0.18 * h), 14, 14); c.drawRRect(N, paint(INK, 1, stroke=10)); c.drawRRect(N, paint(shader=g))
        rrect(c, x - w * 0.29, y - 1.0 * h, w * 0.58, 0.08 * h, 12, "#2f5568")
        for f in (0.2, 0.62): rect(c, x - w / 2 + 4, y - f * h, w - 8, 8, INK, 0.25)
        rrect(c, x - w * 0.27, y - 0.54 * h, w * 0.54, 0.24 * h, 16, INK, 0.92); text(c, label, x, y - 0.42 * h, h * 0.12, GLASS, 1, w=900)

BRAIN = None
def brain_path():
    p = skia.Path(); p.moveTo(-0.95, 0.12)
    p.cubicTo(-1.12, -0.3, -0.8, -0.72, -0.35, -0.8); p.cubicTo(-0.05, -0.95, 0.45, -0.86, 0.7, -0.62); p.cubicTo(1.02, -0.42, 1.12, 0.0, 0.92, 0.26)
    p.cubicTo(0.84, 0.42, 0.6, 0.42, 0.5, 0.36); p.cubicTo(0.3, 0.5, 0.0, 0.52, -0.2, 0.42); p.cubicTo(-0.5, 0.45, -0.85, 0.4, -0.95, 0.12); p.close(); return p
_BP = brain_path()
def brain(c, x, y, s, t, live=1.0, wiring=1.0, glassy=0.0, a=1.0, seed=3, glow=0.0, n=30):
    """side-view brain with a visible network. live = travelling amber signals; wiring = network strength."""
    if a <= 0.01: return
    base = mix("#f0a5a0", "#9fd8e4", glassy); ol = mix("#7c3a48", "#1d5f75", glassy)
    c.save(); c.translate(x, y); c.scale(s, s)
    with Layer(c, a):
        if glow > 0: c.drawPath(_BP, paint(AMB, 0.5 * glow, blur=0.16))
        st = skia.Path(); st.moveTo(0.42, 0.3); st.cubicTo(0.45, 0.55, 0.36, 0.75, 0.42, 1.0); c.drawPath(st, paint(ol, 1, stroke=0.27)); c.drawPath(st, paint(mix(base, ol, 0.15), 1, stroke=0.2))
        oval(c, 0.74, 0.42, 0.33, 0.22, ol); oval(c, 0.74, 0.42, 0.29, 0.18, mix(base, ol, 0.22))
        for k in range(3): 
            p = skia.Path(); p.moveTo(0.5, 0.36 + k * 0.06); p.quadTo(0.75, 0.34 + k * 0.07, 0.98, 0.38 + k * 0.05); c.drawPath(p, paint(ol, 0.5, stroke=0.018))
        c.drawPath(_BP, paint(ol, 1, stroke=0.08)); c.drawPath(_BP, paint(shader=rad(-0.3, -0.4, 1.6, [(0, mix(base, WHITE, 0.5), 1), (1, base, 1)])))
        c.save(); c.clipPath(_BP, doAntiAlias=True)
        rng = random.Random(1)
        for k in range(9):  # folds
            bx, by = -0.8 + k * 0.2, -0.45 + 0.28 * math.sin(k * 2.1); p = skia.Path(); p.moveTo(bx, by)
            p.cubicTo(bx + 0.2, by - 0.22, bx + 0.1, by + 0.3, bx + 0.32, by + 0.1); c.drawPath(p, paint(ol, 0.28, stroke=0.035))
        rng = random.Random(seed); nd = []
        while len(nd) < n:
            q = (rng.uniform(-0.88, 0.9), rng.uniform(-0.72, 0.34))
            if _BP.contains(*q) and all(math.hypot(q[0] - r_[0], q[1] - r_[1]) > 0.17 for r_ in nd): nd.append(q)
            elif rng.random() < 0.002: break
        ed = [(i, j) for i in range(len(nd)) for j in range(i + 1, len(nd)) if math.hypot(nd[i][0] - nd[j][0], nd[i][1] - nd[j][1]) < 0.36]
        for i, j in ed: line(c, *nd[i], *nd[j], ol, 0.026, 0.75 * wiring)
        for k, (i, j) in enumerate(ed):
            if live > 0.02 and k % 2 == 0:
                q = (t * 0.9 + k * 0.37) % 1.6
                if q < 1: px, py = lerp(nd[i][0], nd[j][0], q), lerp(nd[i][1], nd[j][1], q); circle(c, px, py, 0.075, AMB, 0.35 * live); circle(c, px, py, 0.034, "#fff0b8", live)
        for i, q in enumerate(nd):
            f = live * (0.5 + 0.5 * math.sin(t * 5 + i * 1.7)); circle(c, *q, 0.042, mix(ol, "#ffd23f", f), wiring)
        if glassy > 0: c.drawPath(poly([(-0.7, -1), (-0.45, -1), (-0.85, 0.6), (-1.1, 0.6)]), paint(WHITE, 0.4 * glassy))
        c.restore()
    c.restore()

# ------------------------------------------------------------------ outdoor sets
def snowfall(c, W, H, t, n=60, a=0.9, seed=1, y1=None):
    y1 = y1 or H
    for i in range(n):
        rng = random.Random(i * 13 + seed); sp = rng.uniform(40, 110)
        y = (rng.random() * y1 + t * sp) % y1; x = (rng.random() * W + 26 * math.sin(t * 0.8 + i) + t * 10) % W
        circle(c, x, y, rng.uniform(2, 6), WHITE, a * rng.uniform(0.4, 1))

def aurora(c, W, H, t, y=0.22, a=1.0):
    for k, colr in enumerate(("#4be3a4", "#7fe8d8", "#8b7bff")):
        p = skia.Path(); yy = y * H + k * 38; p.moveTo(-40, yy)
        for i in range(1, 9): p.quadTo(W * (i - 0.5) / 8, yy + 60 * math.sin(i * 1.3 + t * 0.35 + k), W * i / 8, yy + 26 * math.sin(i * 0.9 + t * 0.3 + k * 2))
        c.drawPath(p, paint(colr, 0.20 * a, stroke=120, blur=42))

def forest(c, W, H, t, gy, winter=1.0, dark=1.0, seed=2):
    """snowy Alaskan forest; gy = ground line px. winter 1 snow .. 0 spring green. The still parts are baked."""
    kk = (W, H, round(gy), round(winter, 2), round(dark, 2), seed)
    c.drawImage(baked(("forest", "sky") + kk, W, H, lambda cc: _forest_sky(cc, W, H, gy, winter, dark)), 0, 0, skia.SamplingOptions(), _SRC)
    if dark > 0.3:
        q = skia.Paint(); q.setAlphaf(dark); c.drawImage(baked(("aur", W, H), W + 300, H, lambda cc: aurora(cc, W + 300, H, 0.0, 0.2, 1.3), False), -150 + 90 * math.sin(t * 0.25), 22 * math.sin(t * 0.4), skia.SamplingOptions(), q)
        rng = random.Random(8)
        for k in range(16): circle(c, rng.random() * W, rng.random() * gy * 0.55, 2.4, WHITE, dark * (0.5 + 0.5 * math.sin(t * 2.2 + k)))
    c.drawImage(baked(("forest", "trees") + kk, W, H, lambda cc: _forest_trees(cc, W, H, gy, winter, dark, seed), False), 0, 0)
def _forest_sky(c, W, H, gy, winter, dark):
    t = 0.0
    fill_bg(c, W, H, mix("#8fd0ee", NIGHT_T, dark), mix("#f3f0d2", "#46699a", dark))
    if dark > 0.3: stars(c, W, H, t, dark, seed=6, density=0.7)
    if dark < 0.7: sun(c, W * 0.8, H * 0.2, 60, t, 1 - dark, 0.7)
def _forest_trees(c, W, H, gy, winter, dark, seed):
    for L, (sc, colr) in enumerate([(0.55, "#6f93b5"), (0.8, "#41698c"), (1.05, "#23476a")]):
        cl = mix(["#9cc7a0", "#5f9e70", "#33764f"][L], colr, max(winter * 0.75, dark)); rng = random.Random(seed + L); x = -40
        while x < W + 60:
            h = rng.uniform(210, 340) * sc * H / 1080 * (1 if W > H else 0.75); conifer(c, x, gy + 10 + L * 6, h, cl, snow=winter * 0.85); x += rng.uniform(70, 130) * sc + 20

# ------------------------------------------------------------------ cards, title, end
def b12f_card(c, W, H, t, S):
    o = S.opts; look = o.get("look", "ice"); _dark[0] = look == "deep"
    bg(c, W, H, t, look, 0.4); frost(c, W, H, 0.9 if look != "warm" else 0.0, lerp(0.15, 1.0, eout(t / S.dur)), seed=8)
    if look != "warm":
        for k, (dx, dy, r) in enumerate([(0.12, 0.24, 120), (0.88, 0.76, 150), (0.83, 0.24, 70), (0.17, 0.8, 80)]): dendrite(c, dx * W, dy * H, r, eout(t / 1.1 - k * 0.1), rot_=t * 6 + k * 20, seed=k + 1, a=0.9)
    p = eout(prog(t, 0.05, 0.35)); C(c, o["label"], W / 2, 0.355 * H, prog(t, 0.15, 0.4), 40, y_=True)
    sz = fit(o["text"], W * 0.8, 170, 900); T(c, o["text"], W / 2, 0.52 * H + (1 - p) * 40, sz, WHITE if _dark[0] else INK, p)
    lw = 620 * eout(prog(t, 0.25, 0.6)); rrect(c, W / 2 - lw / 2, 0.635 * H, max(lw, 1), 12, 6, AMB)
    hud(c, t, o["year"], o["temp"], prog(t, 0.0, 0.3))

def b12f_title(c, W, H, t, S):
    _dark[0] = False; bg(c, W, H, t, "ice"); hall(c, W, H, t, 0.62)
    f = ease(prog(t, 0.6, 1.8)); pod(c, W / 2, 330, 590, t, frosty=f, heat=1 - f, ember=1 - 0.55 * f)
    vapour(c, W / 2, 640, 900, t, 0.9)
    yr = lerp(2027, 2127, ease(prog(t, 0.7, 1.9)))
    for x, s, q in ((420, "2027", 0.1), (1500, "2127", 1.9)): T(c, s, x, 330, 150, INK if x < 960 else AMB_D, prog(t, q, 0.4))
    lx = lerp(600, 1290, ease(prog(t, 0.7, 1.9)))
    for x in range(610, 1300, 46):
        if x < lx and not 800 < x < 1120: circle(c, x, 332, 8, INK, 0.8)
    o = S.opts; p1, p2 = prog(t, 0.15, 0.4), prog(t, 0.6, 0.4)
    T(c, o["l1"], W / 2, 790 + (1 - eout(p1)) * 30, 110, WHITE, p1); T(c, o["l2"], W / 2, 930 + (1 - eout(p2)) * 30, 140, YEL, p2)

# ================================================================== LONG-FORM PANELS
W_, H_ = 1920, 1080
def TOP(c, s, t, t0=0.1, y_=False, size=40):
    C(c, s, 56, 77, pop(t, t0), size, y_=y_, align="l")
def note(c, s, x, y, a, size=32, **kw): T(c, s, x, y, size, None, a, w=700, fam="Inter", **kw)

def snow_ground(c, W, H, gy, a=1.0):
    p = skia.Path(); p.moveTo(0, gy)
    for i in range(1, 7): p.quadTo(W * (i - 0.5) / 6, gy + (18 if i % 2 else -18), W * i / 6, gy)
    p.lineTo(W, H); p.lineTo(0, H); p.close()
    c.drawPath(p, paint(shader=lin(0, gy, 0, H, [(0, "#f4fbff", 1), (1, "#9fc2da", 1)]), a=a))

def leaves(c, x0, x1, y, seed=1, n=60, dep=70, snowy=0.0):
    rng = random.Random(seed)
    for i in range(n):
        x, yy, r, an = rng.uniform(x0, x1), y + rng.uniform(-10, dep), rng.uniform(22, 44), rng.uniform(0, 360)
        c.save(); c.translate(x, yy); c.rotate(an); p = skia.Path(); p.moveTo(-r, 0); p.quadTo(0, -r * 0.7, r, 0); p.quadTo(0, r * 0.7, -r, 0)
        cl = mix(rng.choice(["#a5622c", "#c27a35", "#8a4a26", "#6f3d22", "#b98a48"]), "#dcecf5", snowy * 0.35)
        c.drawPath(p, paint(cl)); line(c, -r * 0.8, 0, r * 0.8, 0, mix(cl, INK, 0.4), 2, 0.6); c.restore()

def den_frog(c, W, H, t, x, y, s, fr, dark=1.0, winter=1.0, **kw):
    """forest with the frog tucked in the leaf litter under a snow blanket (cut open)."""
    gy = y - 1.5 * s; forest(c, W, H, t, gy, winter, dark)
    if winter > 0.05: snow_ground(c, W, H, gy, winter)
    c.drawRect(skia.Rect.MakeLTRB(0, y + 0.62 * s, W, H), paint(shader=lin(0, y + 0.6 * s, 0, H, [(0, "#5a3a26", 1), (1, "#22140e", 1)])))
    if winter > 0.05:
        cav = skia.Path(); cav.moveTo(x - 1.9 * s, y + 0.7 * s); cav.cubicTo(x - 1.9 * s, y - 1.95 * s, x + 1.9 * s, y - 1.95 * s, x + 1.9 * s, y + 0.7 * s); cav.close()
        c.drawPath(cav, paint("#2b1c1a", 0.93 * winter)); c.drawPath(cav, paint(WHITE, 0.6 * winter, stroke=6))
    leaves(c, -20, W + 20, y + 0.62 * s, 3, int(W / 22), 0.35 * s, winter)
    frog(c, x, y, s, t, freeze=fr, **kw)
    leaves(c, x - 1.7 * s, x + 1.7 * s, y + 0.72 * s, 9, 16, 0.12 * s, winter)

@panel
def p_hook_a(c, t, d, gt, S):
    _dark[0] = True; f = ease(prog(t, 1.4, 2.6)); z = 1 + 0.10 * ease(t / d)
    c.save(); c.translate(960, 640); c.scale(z, z); c.translate(-960, -640)
    den_frog(c, W_, H_, gt, 960, 660, 225, f); c.restore(); snowfall(c, W_, H_, gt, 70, y1=520)
    C(c, "ALASKA · WINTER", 56, 77, pop(t, 0.2), 40, align="l")
    for k, (s, li) in enumerate((("NO HEARTBEAT", 0.60), ("NO BREATHING", 0.74), ("ICE UNDER ITS SKIN", 0.87))):
        C(c, s, (430, 960, 1490)[k], 985, pop(t, S.lt(0, li)), 44, y_=(k == 2))
@panel
def p_hook_b(c, t, d, gt, S):
    _dark[0] = False; w = 1 - ease(prog(t, 0.0, 1.0)); hp = prog(t, 1.75, 1.1)
    j = math.sin(hp * math.pi); x = 960 + 900 * ease(hp)
    forest(c, W_, H_, gt, 400, w, 0.4 * w); hills(c, W_, 430, 26, mix("#6fb36a", "#eef8ff", w), 5, H=H_)
    c.drawRect(skia.Rect.MakeLTRB(0, 800, W_, H_), paint(shader=lin(0, 780, 0, H_, [(0, "#6b4630", 1), (1, "#2a180f", 1)])))
    leaves(c, -20, 1940, 800, 3, 90, 80); rng = random.Random(8)
    for k in range(26):
        gx = rng.uniform(0, W_); gh = rng.uniform(40, 110) * ease(prog(t, 0.2, 1.4))
        for s_ in (-1, 0, 1): line(c, gx, 812, gx + s_ * 14 + 5 * math.sin(gt * 2 + k), 812 - gh, "#4f9e4b", 7)
    frog(c, x, 660 - 260 * j, 225, gt, freeze=max(0, 0.9 - t * 0.8), hop=min(1, 1.6 * j))
    C(c, "SPRING", 56, 77, pop(t, 0.1), 40, align="l", y_=True)
@panel
def p_hook_c(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt); hall(c, W_, H_, gt, 0.86); f = ease(prog(t, 1.6, 2.4))
    pod(c, 960, 520, 820, gt, frosty=f, heat=1 - 0.8 * f, ember=1 - 0.4 * f); vapour(c, 960, 960, 1300, gt, 0.8)
    T(c, "TODAY", 370, 430, 110, INK, pop(t, 0.5)); T(c, "+100", 1550, 390, 190, AMB_D, pop(t, S.lt(2, 0.7) - S.lt(2, 0))); T(c, "YEARS", 1550, 530, 90, AMB_D, pop(t, S.lt(2, 0.75) - S.lt(2, 0)))
    for k in range(3): dendrite(c, 370 + (k - 1) * 130, 610, 56, eout(t - 1.2 - 0.3 * k), rot_=gt * 8, seed=k + 1)

# ---- rules
def cal(c, x, y, s, top, big, sub, a=1.0, rot_=0, colr=TEAL_D):
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(rot_); k = lerp(0.8, 1, eback(a)); c.scale(s * k, s * k); a = clamp(a * 1.5)
    rrect(c, -150, -170 + 10, 300, 340, 26, INK, 0.3 * a, blur=12); rrect(c, -150, -170, 300, 340, 26, "#fffdf6", a); rrect(c, -150, -170, 300, 92, 26, colr, a); rect(c, -150, -110, 300, 32, colr, a)
    for sx in (-80, 80): rrect(c, sx - 9, -192, 18, 48, 9, INK, a)
    text(c, top, 0, -124, fit(top, 264, 50, 900), WHITE, a, w=900); text(c, big, 0, 8, fit(big, 262, 120, 900), INK, a, w=900); text(c, sub, 0, 118, 56, colr, a, w=900); c.restore()
@panel
def p_r_in(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt); hall(c, W_, H_, gt, 0.86); ln = S.lt(0, 0); cl = ease(prog(t, d - 1.7, 1.0)); st = ease(prog(t, 1.0, 2.6))
    pod(c, 1160, 520, 820, gt, lid=1 - cl, person=st >= 1)
    if st < 1:
        x = lerp(480, 1160, st); body(c, x, lerp(925, 848, st), lerp(720, 656, st), 1, arms=(12 + 10 * math.sin(t * 7), 12 - 10 * math.sin(t * 7)), t=gt, wide=0.03 * abs(math.sin(t * 7)))
    cal(c, 1680, 420, 1.15, "JANUARY", "1", "2027", pop(t, 1.6), 4); TOP(c, "STEP INTO THE POD", t)
@panel
def p_r_out(c, t, d, gt, S):
    _dark[0] = False; q = ease(prog(t, 0.5, 2.0)); bg(c, W_, H_, gt, "ice"); 
    if q > 0:
        with Layer(c, q): bg(c, W_, H_, gt, "warm")
    hall(c, W_, H_, gt, 0.86); f = math.sin(q * math.pi)
    pod(c, 1160, 520, 820, gt, lid=ease(prog(t, 2.6, 0.9)), frosty=f, heat=1 - f)
    y = int(lerp(2027, 2127, q)); cal(c, 1680, 420, 1.15, "JANUARY", "1", str(y), 1, 4 + 3 * math.sin(gt * 14) * f, colr=mix(TEAL_D, AMB_D, q))
    T(c, "+100 YEARS", 450, 400, 130, AMB_D, pop(t, 2.2), 760); T(c, "IN A BLINK", 450, 540, 84, INK, pop(t, 2.6), 760)
@panel
def p_r_honest(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt); hall(c, W_, H_, gt, 0.9)
    pod(c, 420, 540, 800, gt, frosty=0.6, heat=0.1, ember=0.35); lt = S.ls(2)
    T(c, "FROZEN AND REVIVED", 1240, 290, 92, INK, pop(t, 0.3), 1200)
    n = pop(t, 1.4); T(c, "0", 1240, 530, 380, RED, n); T(c, "PEOPLE, EVER", 1240, 760, 92, INK, pop(t, 1.9), 1100)
    stamp(c, "THOUGHT EXPERIMENT", 1240, 915, prog(t, S.lt(2, 0.72) - lt, 0.35), 1, color=AMB_D, rot=-4, size=74)
@panel
def p_r_real(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt); TOP(c, "THE SCIENCE IS REAL", t, y_=True)
    for k, (x, nm) in enumerate(((400, "RAT KIDNEY · 2023"), (960, "BRAIN SLICES · 2026"), (1520, "PIG KIDNEY · 2026"))):
        p = eback(prog(t, 0.3 + 0.7 * k, 0.5)); y = 500 + 12 * math.sin(gt * 1.5 + k)
        if p <= 0: continue
        rrect(c, x - 245 * p, y - 280 * p, 490 * p, 560 * p, 40, WHITE, 0.6); rrect(c, x - 245 * p, y - 280 * p, 490 * p, 560 * p, 40, TEAL, 0.8, stroke=5)
        if k == 1: brain(c, x, y - 30, 150 * p, gt, glassy=0.5 + 0.5 * math.sin(gt * 2))
        else: kidney(c, x, y - 10, (105 if k == 0 else 175) * p, gt, glassy=0.5 + 0.5 * math.sin(gt * 2 + k))
        C(c, nm, x, 860, pop(t, 0.6 + 0.7 * k), 40)
@panel
def p_r_three(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt); T(c, "THREE MIRACLES", 700, 170, 110, INK, pop(t, 0.1)); L = S.lt(4, 0)
    for k, (x, s, f, sub) in enumerate(((400, "1 · STOP", 0.32, "WITHOUT BREAKING"), (960, "2 · STAY", 0.60, "FOR 100 YEARS"), (1520, "3 · WAKE", 0.80, "AS STILL YOU"))):
        p = eback(prog(t, S.lt(4, f) - L, 0.5)); 
        if p <= 0.02: continue
        cc = ("#ffffff", "#0f3e54", "#ffe0b4")[k]; rrect(c, x - 250 * p, 590 - 300 * p, 500 * p, 600 * p, 44, cc, 0.92); rrect(c, x - 250 * p, 590 - 300 * p, 500 * p, 600 * p, 44, (TEAL, GLASS, AMB)[k], 1, stroke=6)
        if k == 0: body(c, x, 795, 370 * p, 0.3, t=gt, ember=0.5); dendrite(c, x + 150, 420, 60, p, rot_=gt * 10); dendrite(c, x - 160, 690, 46, p, rot_=-gt * 9, seed=2)
        elif k == 1: clock(c, x, 550, 130 * p, 0.14, colr=GLASS); C(c, "PAUSED", x, 735, p, 36, bg=GLASS, fg=INK)
        else: body(c, x, 795, 350 * p, 1, t=gt, arms=(140 + 8 * math.sin(gt * 4), 140 - 8 * math.sin(gt * 4)))
        c1 = _dark[0]; _dark[0] = k == 1; T(c, s, x, 345, 64, WHITE if k == 1 else INK, p, 440); T(c, sub, x, 845, 42, GLASS if k == 1 else (TEAL_D if k == 0 else AMB_D), p, 440); _dark[0] = c1
@panel
def p_r_freezer(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt, "warm"); c.drawRect(skia.Rect.MakeLTRB(0, 930, W_, H_), paint("#8a5a3c")); op = ease(prog(t, 0.8, 0.9))
    rrect(c, 700, 90, 520, 850, 44, INK, 1, stroke=10); rrect(c, 700, 90, 520, 850, 44, "#dfe9ec"); rrect(c, 730, 400, 460, 510, 26, "#c7d7dd"); rrect(c, 760, 440, 18, 180, 9, "#5b7886")
    rrect(c, 730, 118, 460, 260, 20, "#0f3e54"); rrect(c, 730, 118, 460, 260, 20, GLASS, 0.35 * op)
    for k in range(6): 
        x, y = 800 + (k % 3) * 150, 300 if k < 3 else 210; c.save(); c.translate(x, y + 25); c.rotate((k * 13) % 17 - 8); rrect(c, -48, -48, 96, 96, 18, "#d9f5fb", 0.95); rrect(c, -48, -48, 96, 96, 18, TEAL, 0.8, stroke=4); rrect(c, -34, -34, 30, 14, 7, WHITE); c.restore()
    vapour(c, 960, 420, 420, gt, op, 12, 130)
    c.save(); c.translate(730, 0); c.scale(1 - 0.92 * op, 1); rrect(c, 0, 118, 460, 260, 20, "#cddde3"); rrect(c, 0, 118, 460, 260, 20, INK, 0.6, stroke=5); c.restore()
    c.save(); c.clipRect(skia.Rect.MakeLTRB(1230, 0, W_, H_)); T(c, "THE ENEMY:", 1570, 330, 90, INK, pop(t, 0.5), 560); T(c, "ICE", 1570, 500, 230, TEAL_D, pop(t, 1.4)); c.restore()
    dendrite(c, 380, 420, 210, eout(prog(t, 0.6, 1.6)), rot_=gt * 7, seed=2)

def b12f_rules(c, W, H, t, S): play(c, W, H, t, S, [("r_in", 0, 0, 2027, 20), ("r_out", 1, 0, lambda x, d: lerp(2027, 2127, ease(prog(x, 0.5, 2.0))), 20), ("r_honest", 2, 0, 2027, 20), ("r_real", 3, 0, 2027, 20), ("r_three", 4, 0, 2027, 20), ("r_freezer", 5, 0, 2027, 0)])
def b12f_hook(c, W, H, t, S): play(c, W, H, t, S, [("hook_a", 0, 0), ("hook_b", 1, 0), ("hook_c", 2, 0)], hudon=False)

# ---- ice
def cube(c, x, y, s, a=1.0, ice=0.0, ghost=False):
    p1 = [(x - s, y - s * 0.5), (x, y - s), (x + s, y - s * 0.5), (x, y)]; k = s * 1.05
    L = poly([p1[0], p1[3], (x, y + k), (x - s, y - s * 0.5 + k)]); R = poly([p1[3], p1[2], (x + s, y - s * 0.5 + k), (x, y + k)]); Tp = poly(p1)
    if ghost:
        for q in (L, R, Tp): c.drawPath(q, paint(AMB_D, a, stroke=6, dash=([16, 14], 0)))
        return
    b = mix("#3fa3cf", "#d5f2fa", ice)
    c.drawPath(Tp, paint(mix(b, WHITE, 0.45), a * 0.96)); c.drawPath(L, paint(b, a * 0.96)); c.drawPath(R, paint(mix(b, INK, 0.25), a * 0.96))
    for q in (L, R, Tp): c.drawPath(q, paint(INK if ice < 0.5 else TEAL_D, a, stroke=5))
    line(c, x - s * 0.8, y - s * 0.28, x - s * 0.8, y + s * 0.4, WHITE, 9, 0.6 * a)
@panel
def p_i_water(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt); L = S.ls(0); TOP(c, "MOST OF YOU IS WATER", t); x, h = 430, 860
    body(c, x, 1010, h, 0.75, ember=0, t=gt, colr="#f4dcc4"); lev = ease(prog(t, 0.4, 1.4)) * 0.6
    c.save(); yy = 1010 - h * lev; wv = skia.Path(); wv.moveTo(0, yy)
    for i in range(13): wv.lineTo(i * 80, yy + 9 * math.sin(i * 0.9 + gt * 3))
    wv.lineTo(960, H_); wv.lineTo(0, H_); wv.close(); c.clipPath(wv, doAntiAlias=True); body(c, x, 1010, h, 0, ember=0, colr="#2f9fce", t=gt); c.restore()
    T(c, "≈60%", x, 640, 110, WHITE, pop(t, 1.4))
    f = ease(prog(t, S.lt(0, 0.62) - L, 1.2)); a = pop(t, S.lt(0, 0.3) - L)
    s = 170 * (1 + 0.0293 * f * 2.4)   # shown a bit larger than life so the change reads (labelled)
    cube(c, 1300, 560, s, a, f); 
    if f > 0: cube(c, 1300, 560, 170, f, ghost=True); [dendrite(c, 1300 + q[0], 560 + q[1], 52, f, seed=k + 1, colr=TEAL_D, glow=False, w=0.06) for k, q in enumerate(((-85, 60), (85, 60), (0, -85)))]
    T(c, "+9% BIGGER", 1300, 885, 96, AMB_D, pop(t, S.lt(0, 0.8) - L)); C(c, "WATER" if f < 0.5 else "ICE", 1300, 300, a, 44); note(c, "Growth exaggerated so you can see it", 1300, 985, pop(t, S.lt(0, 0.85) - L))
@panel
def p_i_lattice(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt); o = ease(prog(t, 0.9, 2.2)); TOP(c, "A SIX-SIDED PATTERN", t)
    x0, y0, w, h = 330 - 28 * o, 215 - 20 * o, 1260 + 56 * o, 640 + 40 * o
    rrect(c, x0, y0, w, h, 36, mix("#58b9e6", "#e9f9fd", o), 0.75); molecules(c, x0, y0, w, h, gt, order=o, motion=1 - 0.93 * o, r=26, sp=92, spread=1.0); rrect(c, x0, y0, w, h, 36, TEAL_D, 1, stroke=8)
    C(c, "LIQUID: PACKED CLOSE", 960, 960, vis(t, 0.2, 1.4), 44); C(c, "ICE: EXTRA EMPTY SPACE", 960, 960, pop(t, 2.3), 44, y_=True)
@panel
def p_i_bottle(c, t, d, gt, S):
    _dark[0] = True; bg(c, W_, H_, gt, "deep"); cr = prog(t, 1.9, 0.18); f = ease(prog(t, 0.1, 1.7)); sh = 7 * math.sin(gt * 60) * (1 - prog(t, 1.9, 0.5)) * f
    c.save(); c.translate(960 + sh, 0); bottle(c, t, f, cr); c.restore()
    T(c, "CRACK!", 1550, 520, 150, YEL, pop(t, 1.95), 600); note(c, "A full glass bottle in the freezer", 420, 520, pop(t, 0.2), 40, maxw=640)
def bottle(c, t, f, cr):
    b = skia.Path(); b.moveTo(-70, 170); b.lineTo(70, 170); b.lineTo(70, 330); b.cubicTo(80, 420, 190, 430, 190, 560); b.lineTo(190, 920); b.quadTo(190, 960, 150, 960); b.lineTo(-150, 960); b.quadTo(-190, 960, -190, 920); b.lineTo(-190, 560); b.cubicTo(-190, 430, -80, 420, -70, 330); b.close()
    c.drawPath(b, paint(GLASS, 0.18)); c.save(); c.clipPath(b, doAntiAlias=True); c.drawRect(skia.Rect.MakeLTRB(-200, lerp(400, 270, f), 200, 970), paint(mix("#2f9fce", "#dff5fb", f), 0.92))
    for k in range(8): dendrite(c, -120 + (k % 3) * 115, 480 + k * 62, 80, clamp(f * 1.5 - k * 0.08), seed=k % 4 + 1, colr=mix(WHITE, TEAL, 0.35), glow=False, w=0.045, rot_=k * 21)
    c.restore(); c.drawPath(b, paint("#d9f4f8", 1, stroke=12)); rrect(c, -86, 130, 172, 56, 14, AMB); line(c, -140, 580, -140, 860, WHITE, 16, 0.55)
    if cr > 0:
        for pts in ([(-190, 640), (-90, 600), (-20, 690), (80, 640), (190, 700)], [(-20, 690), (-60, 800), (10, 960)], [(80, 640), (110, 520), (60, 420)]):
            c.drawPath(poly(pts, False), paint(INK, cr, stroke=16)); c.drawPath(poly(pts, False), paint(WHITE, cr, stroke=6))
        for k in range(12):
            q = prog(t, 1.9, 1.0); an = k * 0.52; rr = 200 + 260 * eout(q); c.save(); c.translate(math.cos(an) * rr, 680 + math.sin(an) * rr * 0.8 + 260 * q * q); c.rotate(q * 300 + k * 40); c.drawPath(poly([(-16, -12), (18, -4), (-4, 18)]), paint("#d9f4f8", 1 - q)); c.restore()
def tissue(c, x0, y0, nx, ny, r, t, shrink=0.0, push=0.0, seed=0):
    for j in range(ny):
        for i in range(nx):
            x = x0 + (i + (0.5 if j % 2 else 0)) * r * 2.35; y = y0 + j * r * 2.1; sq = (1 - 0.32 * push, 1 + 0.12 * push) if (i + j) % 2 else (1 + 0.1 * push, 1 - 0.34 * push)
            cell(c, x + 6 * math.sin(t + i * 2 + j), y, r * (1 - 0.06 * push), t, shrink, i * 7 + j * 3 + seed, squash=sq)
@panel
def p_i_cells(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt); c.drawRect(skia.Rect.MakeLTRB(0, 150, W_, 930), paint("#bfe3ee", 0.55)); g = ease(prog(t, 1.2, d - 2.4))
    tissue(c, 190, 280, 6, 3, 128, gt, push=g); n = 0
    for j in range(3):
        for i in range(7):
            x = 40 + (i + (0.5 if j % 2 else 0)) * 301; y = 410 + j * 269 - 135; n += 1
            dendrite(c, x + 5, y + 120, 145, clamp(g * 1.7 - 0.09 * (n % 6)), seed=n % 4 + 1, rot_=n * 23, w=0.05)
    TOP(c, "ICE STARTS OUTSIDE THE CELLS", t); C(c, "CRUSHED OR PUNCTURED", 960, 1000, pop(t, S.lt(2, 0.62) - S.ls(2)), 48, y_=True)
def salts(c, x0, y0, x1, y1, n, t, seed=2, r=13, a=1.0):
    for k in range(n):
        rng = random.Random(seed * 99 + k); x = lerp(x0, x1, rng.random()) + 9 * math.sin(t * 2 + k); y = lerp(y0, y1, rng.random()) + 9 * math.cos(t * 1.7 + k)
        cl = AMB if k % 2 else "#a45bd6"; circle(c, x, y, r, INK, a); circle(c, x, y, r - 3, cl, a); text(c, "+" if k % 2 else "−", x, y, r * 1.5, WHITE, a, w=900)
@panel
def p_i_picky(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt); q = ease(prog(t, 0.6, d - 0.8)); fx = lerp(330, 1090, q); c.drawRect(skia.Rect.MakeLTRB(0, 170, W_, 900), paint("#58b9e6", 0.7))
    c.save(); fr = skia.Path(); fr.moveTo(0, 170)
    for i in range(12): fr.lineTo(fx + (46 if i % 2 else -26) + 8 * math.sin(gt + i), 170 + 730 * i / 11)
    fr.lineTo(0, 900); fr.close(); c.drawPath(fr, paint(shader=lin(0, 0, fx, 0, [(0, "#ffffff", 1), (1, "#cdeef7", 1)]))); c.clipPath(fr, doAntiAlias=True)
    c.drawPath(honey_path(W_, H_, 62), paint(TEAL, 0.5, stroke=6)); c.restore(); c.drawPath(fr, paint(WHITE, 1, stroke=10))
    for k in range(14):  # water joining the ice
        u = (gt * 0.35 + k / 14) % 1; x, y = lerp(1800, fx, u), 220 + (k * 197) % 640; circle(c, x, y, 16, "#1f7fb5", 1 - u ** 4); [circle(c, x + s_ * 14, y + 12, 8, WHITE, 1 - u ** 4) for s_ in (-1, 1)]
    salts(c, fx + 70, 215, 1860, 860, 56, gt, r=24)
    TOP(c, "ICE IS PICKY", t); C(c, "ICE = PURE WATER", max(300, fx * 0.5), 975, pop(t, 0.8), 44); C(c, "SALT GETS LEFT OUT", 1480, 975, pop(t, S.lt(3, 0.7) - S.ls(3)), 44, y_=True)
@panel
def p_i_shrivel(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt); q = ease(prog(t, 1.0, d - 1.6)); c.drawRect(skia.Rect.MakeLTRB(0, 170, W_, 900), paint(mix("#58b9e6", "#c9a86a", q * 0.8), 0.6))
    salts(c, 60, 200, 600, 870, int(12 + 34 * q), gt, 3, 22); salts(c, 1320, 200, 1860, 870, int(12 + 34 * q), gt, 5, 22)
    cell(c, 960, 535, 310, gt, q, 4)
    for k in range(8):
        an = k * math.pi / 4 + 0.2; u = (gt * 0.6 + k * 0.23) % 1; r0 = 300 - 90 * q + u * 170; x, y = 960 + math.cos(an) * r0, 535 + math.sin(an) * r0
        a = q * 1.6 * math.sin(u * math.pi); circle(c, x, y, 20, "#1f7fb5", a); [circle(c, x + s_ * 17, y + 14, 10, WHITE, a) for s_ in (-1, 1)]
    TOP(c, "THE SNEAKIER PROBLEM: SALT", t); C(c, "WATER LEAKS OUT · CELLS SHRIVEL", 960, 980, pop(t, S.lt(4, 0.55) - S.ls(4)), 48, y_=True)
def berry(c, x, y, s, sag=0.0, icy=0.0, t=0.0):
    c.save(); c.translate(x, y); c.scale(s * (1 + 0.22 * sag), s * (1 - 0.34 * sag)); base = mix("#e2323a", "#a51f35", sag * 0.7)
    p = skia.Path(); p.moveTo(0, -0.62); p.cubicTo(0.62, -0.9, 1.0, -0.45, 0.78, 0.05); p.cubicTo(0.6, 0.5 + 0.2 * sag, 0.25, 0.95, 0, 0.98); p.cubicTo(-0.25, 0.95, -0.6, 0.5 + 0.2 * sag, -0.78, 0.05); p.cubicTo(-1.0, -0.45, -0.62, -0.9, 0, -0.62); p.close()
    c.drawPath(p, paint(INK, 1, stroke=0.07)); c.drawPath(p, paint(shader=rad(-0.3, -0.3, 1.5, [(0, mix(base, WHITE, 0.4), 1), (0.5, base, 1), (1, mix(base, INK, 0.35), 1)])))
    c.save(); c.clipPath(p, doAntiAlias=True)
    for j in range(6):
        for i in range(6): oval(c, -0.75 + i * 0.3 + (0.15 if j % 2 else 0), -0.5 + j * 0.27, 0.028, 0.05, "#ffd977")
    if icy > 0: c.drawPath(p, paint("#dff5fb", 0.45 * icy))
    c.restore()
    for k in range(5):
        an = math.radians(-90 + (k - 2) * 38 + 180 * 0); q = skia.Path(); q.moveTo(0, -0.66); q.quadTo(math.sin((k - 2) * 0.6) * 0.5 - 0.1, -0.95 + 0.1 * abs(k - 2) + 0.2 * sag, math.sin((k - 2) * 0.75) * 0.72, -0.62 + 0.14 * sag); q.quadTo(math.sin((k - 2) * 0.6) * 0.3, -0.55, 0, -0.5)
        c.drawPath(q, paint("#3f9a4d")); c.drawPath(q, paint("#1f5a2d", 1, stroke=0.03))
    c.restore()
    if icy > 0: [dendrite(c, x + dx * s, y + dy * s, s * 0.17, icy, seed=k + 1, a=icy) for k, (dx, dy) in enumerate(((-0.4, -0.1), (0.3, 0.2), (0.1, -0.35), (-0.05, 0.55)))]
@panel
def p_i_berry(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt, "warm" if False else "ice"); c.drawRect(skia.Rect.MakeLTRB(0, 850, W_, H_), paint(shader=lin(0, 850, 0, H_, [(0, "#f1e0c8", 1), (1, "#c39a72", 1)]))); L = S.ls(5)
    a2 = ease(prog(t, S.lt(5, 0.60) - L, 0.5)); oval(c, 520, 858, 270, 26, INK, 0.25); berry(c, 520, 600, 255, 0, min(1, prog(t, 0.6, 1.2)), gt); C(c, "FROZEN: FIRM", 520, 975, pop(t, S.lt(5, 0.6) - L), 48)
    if a2 > 0:
        oval(c, 1400, 860, 380 * a2, 38 * a2, "#c92b45", 0.8); berry(c, 1400, 672, 255, a2, 0, gt); C(c, "THAWED: MUSH", 1400, 975, pop(t, S.lt(5, 0.85) - L), 48, y_=True); arrow(c, 830, 560, 1040, 560, INK, 16, a2)
    TOP(c, "TRY IT WITH A STRAWBERRY", t)
def b12f_ice(c, W, H, t, S): play(c, W, H, t, S, [("i_water", 0, 0, 2027, 0), ("i_lattice", 1, 0, 2027, 0), ("i_bottle", 1, 0.52, 2027, -18), ("i_cells", 2, 0, 2027, -5), ("i_picky", 3, 0, 2027, -5), ("i_shrivel", 4, 0, 2027, -5), ("i_berry", 5, 0, 2027, lambda x, d: lerp(-18, 20, ease(prog(x, 0.55 * d, 1.0))))])

# ---- frog
def ecg(c, x, y, w, h, t, live=1.0, a=1.0, colr=RED, lw=9, bpm=70, gap=260):
    p = skia.Path(); n = 120
    for i in range(n + 1):
        f = i / n; ph = (f * w / gap + t * bpm / 60 * 0.6) % 1; v = 0
        ph *= gap / 260
        if ph < 0.06: v = ph / 0.06
        elif ph < 0.14: v = 1 - (ph - 0.06) / 0.08 * 1.6
        elif ph < 0.2: v = -0.6 + (ph - 0.14) / 0.06 * 0.6
        yy = y - v * h * live; p.moveTo(x, yy) if i == 0 else p.lineTo(x + f * w, yy)
    c.drawPath(p, paint(colr, a, stroke=lw))
def frog_big(c, x, y, s, t, **kw):
    oval(c, x + 0.05 * s, y + 0.62 * s, 1.35 * s, 0.10 * s, INK, 0.28); frog(c, x, y, s, t, **kw)
@panel
def p_f_where(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt); L = S.ls(0); q = ease(prog(t, S.lt(0, 0.55) - L, 1.2))
    frog_big(c, 900, 575, 460, gt, freeze=0.0, see=q, inner_ice=ease(prog(t, S.lt(0, 0.72) - L, 1.2)), beat=1)
    TOP(c, "THE WOOD FROG", t); C(c, "IT DECIDES WHERE THE ICE GOES", 960, 1010, pop(t, S.lt(0, 0.7) - L), 48, y_=True)
@panel
def p_f_sugar(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt); L = S.ls(1); q = ease(prog(t, 0.6, 1.0)); x, y, s = 760, 620, 430
    frog_big(c, x, y, s, gt, see=1, liver=q, inner_ice=0.35, beat=0.8); lx, ly = x + 0.24 * s, y - 0.06 * s
    for k in range(34):
        rng = random.Random(k); u = (gt * 0.32 + rng.random()) % 1; an = rng.uniform(0, 6.28); r = u * rng.uniform(0.35, 0.95) * s
        px, py = lx + math.cos(an) * r * 1.15 - 0.15 * s * u, ly + math.sin(an) * r * 0.5
        if _FP.contains((px - x) / s, (py - y) / s): hx = [(px + 13 * math.cos(j * math.pi / 3), py + 13 * math.sin(j * math.pi / 3)) for j in range(6)]; c.drawPath(poly(hx), paint(YEL, q)); c.drawPath(poly(hx), paint(INK, q, stroke=3))
    line(c, lx - 20, ly - 60, 500, 270, INK, 6, pop(t, 0.8)); C(c, "LIVER", 460, 235, pop(t, 0.8), 42, dot=AMB)
    p = pop(t, S.lt(1, 0.34) - L); cell(c, 1580, 520, 210, gt, 0, 6, a=p)
    for k in range(int(26 * ease(prog(t, S.lt(1, 0.4) - L, 2.5)))):
        rng = random.Random(k + 90); an, r = rng.uniform(0, 6.28), rng.uniform(60, 185); px, py = 1580 + math.cos(an) * r, 520 + math.sin(an) * r
        hx = [(px + 14 * math.cos(j * math.pi / 3), py + 14 * math.sin(j * math.pi / 3)) for j in range(6)]; c.drawPath(poly(hx), paint(YEL if k % 3 else MINT)); c.drawPath(poly(hx), paint(INK, 1, stroke=3))
    TOP(c, "THE SUGAR TRICK", t); C(c, "GLUCOSE", 1430, 800, pop(t, S.lt(1, 0.42) - L), 40, dot=YEL); C(c, "UREA", 1740, 800, pop(t, S.lt(1, 0.62) - L), 40, dot=MINT); C(c, "CELLS KEEP THEIR WATER", 1530, 905, pop(t, S.lt(1, 0.8) - L), 42, y_=True)
@panel
def p_f_spaces(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt); L = S.ls(2); b = 1 - ease(prog(t, S.lt(2, 0.78) - L, 0.7)); q = ease(prog(t, 0.3, 2.2))
    frog_big(c, 760, 610, 460, gt, freeze=0.35 * q, see=1, inner_ice=0.35 + 0.65 * q, beat=b)
    for k in range(12):
        rng = random.Random(k); dendrite(c, 760 + (-0.75 + k * 0.125) * 460, 610 + (0.23 if k % 2 else -0.18 - 0.028 * k) * 460, 42, q, colr=WHITE, seed=k % 4 + 1, rot_=k * 25, w=0.07)
    TOP(c, "SAFER PLACES FOR ICE", t); C(c, "UNDER THE SKIN", 1560, 300, pop(t, S.lt(2, 0.42) - L), 42, dot=GLASS); C(c, "AROUND THE ORGANS", 1560, 400, pop(t, S.lt(2, 0.58) - L), 42, dot=GLASS)
    rrect(c, 1290, 500, 540, 290, 30, INK, 0.94); ecg(c, 1320, 665, 480, 95, gt, b); C(c, "HEART: STOPPED" if b < 0.3 else "HEART: BEATING", 1560, 880, 1, 46, y_=b < 0.3)
@panel
def p_f_lab(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt); L = S.ls(3); th = ease(prog(t, S.lt(3, 0.62) - L, 2.2)); 
    frog_big(c, 640, 620, 400, gt, freeze=1 - th)
    tv = lerp(4, -16, ease(prog(t, 0.4, 1.6))) if th <= 0 else lerp(-16, 4, th); x = 1270
    rrect(c, x - 34, 200, 68, 560, 34, WHITE, 0.95); circle(c, x, 800, 72, WHITE, 0.95); k = clamp((tv + 24) / 34); cl = mix("#2f7fd0", "#4fc3e8", k * 1.3) if tv < 0 else AMB
    rrect(c, x - 20, 740 - 500 * k, 40, 500 * k + 40, 20, cl); circle(c, x, 800, 54, cl)
    T(c, fmt_temp(tv), 1580, 330, 130, TEAL_D, 1, 520); C(c, "SURVIVED IN LAB TESTS", 1580, 455, pop(t, S.lt(3, 0.42) - L), 38)
    a = pop(t, S.lt(3, 0.75) - L); clock(c, 1580, 650, 105, 0.25 + 0.75 * ease(prog(t, S.lt(3, 0.7) - L, 2.2)), a); T(c, "≈30 HOURS", 1580, 830, 76, AMB_D, a, 560); note(c, "to act normally again", 1580, 905, a, 38, maxw=560)
    TOP(c, "ALASKAN WOOD FROGS", t)
def worm(c, x, y, L, t, wake=1.0, a=1.0, w=26):
    pts = [(x + (i / 40 - 0.5) * L, y + math.sin(i * 0.28 + t * 4 * wake) * L * 0.10 * (0.35 + 0.65 * wake)) for i in range(41)]
    for k, cc_, dw in ((0, INK, 10), (1, hc(wake, "#9fd0de", "#f4c9a0"), 0)):
        for i in range(40): 
            ww = w * (0.35 + 0.65 * math.sin(math.pi * (i + 1) / 42)) ; line(c, *pts[i], *pts[i + 1], cc_, ww + dw, a)
    p = poly(pts[4:34], False); c.drawPath(p, paint(mix("#f4c9a0", "#8a4a36", 0.5), 0.6 * a, stroke=w * 0.28))
@panel
def p_f_worm(c, t, d, gt, S):
    _dark[0] = False; L = S.ls(4); fill_bg(c, W_, H_, "#a9d3e6", "#e8f3f4"); conifer(c, 200, 262, 190, "#3f6a58", 0.6); conifer(c, 330, 262, 140, "#4f7a64", 0.6); conifer(c, 1690, 262, 170, "#3f6a58", 0.6)
    for k, (y0, cl) in enumerate(((255, "#6b7d3f"), (300, "#7a5a3e"), (440, "#8ea9b3"), (690, "#6f909e"), (900, "#547787"))): c.drawRect(skia.Rect.MakeLTRB(0, y0, W_, H_), paint(cl))
    rng = random.Random(3)
    for k in range(70): x, y = rng.uniform(0, W_), rng.uniform(470, H_); c.save(); c.translate(x, y); c.rotate(rng.uniform(0, 60)); rrect(c, -30, -7, 60, 14, 7, "#d6eef5", 0.35); c.restore()
    for k in range(16): x, y = rng.uniform(100, 1250), rng.uniform(700, 860); line(c, x, y, x + rng.uniform(-60, 60), y + rng.uniform(-30, 30), "#4d5a2c", 8, 0.8)
    q = ease(prog(t, S.lt(4, 0.32) - L, 1.4)); circle(c, 700, 640, 285, INK, 0.9); circle(c, 700, 640, 270, mix("#5f8797", "#fff0d8", q)); worm(c, 700, 640, 400, gt, q)
    if q < 0.9: [dendrite(c, 700 + dx, 640 + dy, 70, 1 - q, seed=k + 1) for k, (dx, dy) in enumerate(((-150, -110), (140, 120), (90, -150)))]
    circle(c, 700, 640, 270, WHITE, 0.8, stroke=8); a = pop(t, S.lt(4, 0.82) - L); T(c, "≈46,000", 1460, 560, 170, AMB_D, a, 800); T(c, "YEARS OLD", 1460, 700, 90, INK, a); note(c, "(the plants buried beside them)", 1460, 790, a, 38, maxw=780)
    TOP(c, "SIBERIAN PERMAFROST · 2023 STUDY", t)
@panel
def p_f_doubt(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt); TOP(c, "STILL DEBATED", t, y_=True)
    for k, (x, lab) in enumerate(((560, "THE PLANTS: DATED"), (1360, "THE WORMS: ?"))):
        rrect(c, x - 330, 230, 660, 600, 44, WHITE, 0.75); rrect(c, x - 330, 230, 660, 600, 44, (MINT, AMB_D)[k], 1, stroke=7); C(c, lab, x, 910, pop(t, 0.3 + 0.7 * k), 46, y_=k == 1)
    for k in range(5): line(c, 560, 740, 560 + (k - 2) * 95, 400 + 26 * abs(k - 2), "#6b7a34", 16); [oval(c, 560 + (k - 2) * 95 * f, 740 - (340 - 26 * abs(k - 2)) * f, 34, 15, "#8ba046") for f in (0.5, 0.75, 1)]
    check(c, 800, 320, 40, pop(t, 0.5)); worm(c, 1360, 560, 420, gt, 1); T(c, "?", 1610, 330, 150, AMB_D, pop(t, 1.0))
@panel
def p_f_glass(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt); L = S.ls(6); frog(c, 330, 700, 180, gt); worm(c, 330, 380, 260, gt, 1, w=20); g = ease(prog(t, S.lt(6, 0.72) - L, 1.6)); x = 1000
    arrow(c, 590, 560, 760, 560, INK, 14, pop(t, 0.6)); body(c, x, 1010, 830, 1 - g, t=gt, ember=1 - 0.6 * g, colr=mix("#f2b27a", "#bfeaf2", g))
    if g > 0: 
        for k in range(4): xx = x - 60 + k * 40; line(c, xx, 330 + 40 * k, xx - 30, 560 + 40 * k, WHITE, 12, 0.6 * g)
        for k in range(5): q = (gt * 0.5 + k / 5) % 1; sx, sy = x + (-190, 190, -200, 210, -240)[k], (300, 420, 640, 700, 620)[k]; r = 34 * math.sin(q * math.pi) * g; c.drawPath(poly([(sx, sy - r), (sx + r * 0.2, sy - r * 0.2), (sx + r, sy), (sx + r * 0.2, sy + r * 0.2), (sx, sy + r), (sx - r * 0.2, sy + r * 0.2), (sx - r, sy), (sx - r * 0.2, sy - r * 0.2)]), paint(WHITE, 1))
    T(c, "NOT ICE.", 1520, 430, 130, INK, pop(t, S.lt(6, 0.5) - L), 640); T(c, "GLASS.", 1520, 600, 190, TEAL, pop(t, S.lt(6, 0.85) - L), 700)
def b12f_frog(c, W, H, t, S): play(c, W, H, t, S, [("f_where", 0, 0, 2027, 0), ("f_sugar", 1, 0, 2027, -1), ("f_spaces", 2, 0, 2027, -4), ("f_lab", 3, 0, 2027, -16), ("f_worm", 4, 0, 2027, -10), ("f_doubt", 5, 0, 2027, -10), ("f_glass", 6, 0, 2027, 20)])

# ---- glass
@panel
def p_g_two(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt); o = ease(prog(t, 1.2, 3.0)); L = S.ls(0); T(c, "SLOW", 500, 220, 84, INK, pop(t, 0.2)); T(c, "FAST + CHEMICALS", 1420, 220, 72, TEAL_D, pop(t, S.lt(0, 0.45) - L), 740)
    for k, x0 in enumerate((130, 1040)):
        rrect(c, x0, 300, 750, 540, 36, "#e9f9fd" if k == 0 else "#a7e3ea", 0.85)
        if k == 0: molecules(c, x0, 300, 750, 540, gt, order=o, motion=1 - 0.93 * o, r=22, sp=78, seed=4)
        else: m = 1 - ease(prog(t, S.lt(0, 0.5) - L, 1.6)); molecules(c, x0, 300, 750, 540, t * 0 + min(gt, S.lt(0, 0.5) + 1.2), order=0, motion=1, r=22, sp=78, seed=7); [circle(c, x0 + 60 + (i * 137) % 640, 350 + (i * 211) % 440, 20, "#e58bc0") for i in range(11)]
        rrect(c, x0, 300, 750, 540, 36, TEAL_D, 1, stroke=8)
    C(c, "CRYSTALS", 505, 930, pop(t, 3.2), 48); C(c, "NO CRYSTALS", 1415, 930, pop(t, S.lt(0, 0.8) - L), 48, y_=True)
@panel
def p_g_stop(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt, "ice"); L = S.ls(1); st = S.lt(1, 0.38) - L; 
    tt = t if t < st else st + 0.0; ph = tt - 0.5 * tt * tt / (2 * max(st, 0.1)) * 1.0   # clock that slows to a stop
    rrect(c, 160, 190, 1600, 620, 44, mix("#7ccbe2", "#c6eff4", prog(t, 0, st)), 0.9); molecules(c, 160, 190, 1600, 620, ph * 1.6 + 3, order=0, motion=1, r=27, sp=92, seed=9); rrect(c, 160, 190, 1600, 620, 44, TEAL_D, 1, stroke=8)
    g = ease(prog(t, st, 0.8)); c.save(); c.clipRect(skia.Rect.MakeLTRB(164, 194, 1756, 806)); xx = lerp(-300, 1900, prog(t, st, 1.5)); c.drawPath(poly([(xx, 190), (xx + 130, 190), (xx - 90, 810), (xx - 220, 810)]), paint(WHITE, 0.6)); c.drawPath(poly([(420, 190), (560, 190), (340, 810), (200, 810)]), paint(WHITE, 0.28 * g)); c.restore()
    C(c, "SLOWER…" if t < st else "STOPPED", 960, 190, 1, 50, y_=t >= st); T(c, "VITRIFICATION", 960, 905, 120, TEAL_D, pop(t, S.lt(1, 0.55) - L)); note(c, "= turning to glass", 960, 1005, pop(t, S.lt(1, 0.78) - L), 50)
@panel
def p_g_embryo(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt); L = S.ls(2); z = ease(prog(t, 0.9, 1.6)); TOP(c, "EVERY DAY, IN FERTILITY CLINICS", t)
    c.save(); k = lerp(0.35, 1, z); c.translate(620, 560); c.scale(k, k); circle(c, 0, 0, 300, INK); circle(c, 0, 0, 300, WHITE, 0.6, stroke=6); c.restore()
    embryo_ball(c, 620, 560, 78 * k + 8, gt, cold=0.5 + 0.5 * math.sin(gt * 1.2)); C(c, "FULL STOP", 620, 945, pop(t, 1.6), 42); a = pop(t, 2.0)
    line(c, 690, 520, 1050, 420, AMB_D, 7, a); C(c, "ONE EMBRYO", 1230, 400, a, 48, y_=True); note(c, "drawn roughly to scale", 1230, 480, a, 36)
    p = pop(t, S.lt(2, 0.72) - L); stamp(c, "REMEMBER ME", 1360, 720, p, 1, AMB_D, -6, 92)
@panel
def p_g_rat(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt); L = S.ls(3); g = ease(prog(t, S.lt(3, 0.45) - L, 1.5)); TOP(c, "UNIVERSITY OF MINNESOTA · 2023", t); hall(c, W_, H_, gt, 0.88)
    rat(c, 330, 940, 190, gt, pop(t, 0.3)); kidney(c, 940, 530, 270, gt, glassy=g); vapour(c, 940, 860, 700, gt, g, 14, 150); C(c, "RAT KIDNEY → GLASS", 940, 880, pop(t, S.lt(3, 0.5) - L), 44)
    n = int(100 * ease(prog(t, S.lt(3, 0.76) - L, 1.4))); a = pop(t, S.lt(3, 0.74) - L); T(c, str(n), 1560, 470, 280, TEAL_D, a); T(c, "DAYS ON ICE" if False else "DAYS IN STORAGE", 1560, 660, 62, INK, a, 600); C(c, "AT −150 °C", 1560, 760, a, 42)
@panel
def p_g_five(c, t, d, gt, S):
    _dark[0] = False; w = ease(prog(t, 0.1, 1.2)); bg(c, W_, H_, gt); L = S.ls(4)
    with Layer(c, w): bg(c, W_, H_, gt, "warm")
    TOP(c, "WARMED UP + TRANSPLANTED", t); kidney(c, 380, 480, 190, gt, glassy=1 - w, heat=0.6 * math.sin(min(1, w) * math.pi)); arrow(c, 620, 480, 780, 480, INK, 16, pop(t, 1.0))
    for k in range(5):
        p = pop(t, 1.0 + 0.28 * k); x, y = 1010 + (k % 3) * 330 + (165 if k > 2 else 0), 480 if k < 3 else 740; rat(c, x, y, 110 * eback(p), gt + k, min(1, p * 2)); check(c, x + 30, y - 170, 26, pop(t, S.lt(4, 0.5) - L + 0.18 * k), MINT)
    a = pop(t, S.lt(4, 0.5) - L); T(c, "5 OUT OF 5", 380, 800, 100, AMB_D, a, 640); q = ease(prog(t, S.lt(4, 0.6) - L, 1.8)); rrect(c, 760, 900, 1040, 50, 25, WHITE, 0.8); rrect(c, 760, 900, max(50, 1040 * q), 50, 25, MINT); C(c, f"DAY {int(30 * q)} OF 30", 1280, 1005, a, 40)
@panel
def p_g_pig(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt); L = S.ls(5); TOP(c, "OCTOBER 2026 · SAME LAB", t); w = ease(prog(t, S.lt(5, 0.78) - L, 1.2)); cy = 480
    kidney(c, 480, cy, 250, gt, glassy=1 - w, drops=w); kidney(c, 1080, cy, 262, gt, glassy=0, a=pop(t, 1.6)); C(c, "PIG KIDNEY", 480, 900, pop(t, 0.4), 46, y_=True); C(c, "YOURS", 1080, 900, pop(t, 1.7), 46)
    a = pop(t, S.lt(5, 0.45) - L); cal(c, 1610, 440, 1.25, "STORED", f"{int(365 * ease(prog(t, S.lt(5, 0.45) - L, 1.6)))}+", "DAYS", a, 3); C(c, "MAKES URINE AGAIN", 1610, 780, pop(t, S.lt(5, 0.85) - L), 42, dot=YEL)
@panel
def p_g_care(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt); L = S.ls(6); c.save(); c.translate(560, 560); c.rotate(-3); rrect(c, -330, -390 + 12, 660, 800, 20, INK, 0.3, blur=14); rrect(c, -330, -390, 660, 800, 20, "#fffdf6"); rrect(c, -330, -390, 660, 90, 20, TEAL_D); text(c, "PREPRINT", 0, -345, 52, WHITE, 1, w=900)
    kidney(c, -20, -140, 105, gt, glassy=0.6)
    for k in range(6): rrect(c, -270, 30 + k * 54, 540 if k % 3 != 2 else 340, 18, 9, "#b9c6cb")
    c.restore(); stamp(c, "HANDLE WITH CARE", 560, 860, pop(t, 0.35), 1, RED, -8, 74)
    for k, (s, f) in enumerate((("NOT PEER-REVIEWED YET", 0.25), ("PIGS WATCHED FOR 2 HOURS", 0.56), ("SIGNS OF INJURY", 0.82))):
        a = pop(t, S.lt(6, f) - L); y = 330 + k * 200
        if a > 0: circle(c, 1040, y, 52 * eback(a), AMB_D, a); T(c, ("?", "2h", "!")[k], 1040, y, 54, WHITE, a); T(c, s, 1125, y, 56, INK, a, 740, align="l")
@panel
def p_g_all(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt); x = 960; body(c, x, 1040, 930, 0.0, ember=0, t=gt, colr="#cfe7ec"); n = pop
    its = [("KIDNEYS", 0), ("BRAIN", 1), ("LUNGS", 2), ("HEART", 3), ("LIVER", 4), ("GUT", 5)]
    def sh(k): return pop(t, 0.3 + 0.42 * k)
    c.save(); c.translate(0, 0)
    for s_ in (-1, 1): kidney(c, x + s_ * 52, 560, 34, gt, a=sh(0), flip=-s_, vessels=False); oval(c, x + s_ * 48, 355, 36, 72, "#f0a5a0", sh(2)); oval(c, x + s_ * 48, 355, 36, 72, INK, sh(2), stroke=4)
    brain(c, x, 165, 36, gt, a=sh(1), n=8); circle(c, x + 10, 375, 34 + 4 * math.sin(gt * 6), "#d8343f", sh(3)); circle(c, x + 10, 375, 34 + 4 * math.sin(gt * 6), INK, sh(3), stroke=4)
    p = skia.Path(); p.moveTo(x - 78, 470); p.cubicTo(x - 40, 420, x + 40, 430, x + 72, 462); p.cubicTo(x + 20, 490, x - 30, 540, x - 78, 520); p.close(); c.drawPath(p, paint("#9c4a34", sh(4))); c.drawPath(p, paint(INK, sh(4), stroke=4))
    q = skia.Path(); q.moveTo(x - 55, 600)
    for k in range(6): q.quadTo(x - 45 + k * 20, 570 if k % 2 else 660, x - 36 + k * 20, 610)
    c.drawPath(q, paint("#d58f86", sh(5), stroke=17)); c.restore()
    for (s, k) in its: C(c, s, 480 if k % 2 == 0 else 1440, 330 + (k // 2) * 180, sh(k), 44, dot=MINT)
    TOP(c, "THEY'D ALL HAVE TO WORK", t); T(c, "AT THE SAME TIME", 1440, 900, 66, AMB_D, pop(t, S.lt(7, 0.75) - S.ls(7)), 700)
def b12f_glass(c, W, H, t, S): play(c, W, H, t, S, [("g_two", 0, 0, 2027, lambda x, d: lerp(20, -130, ease(x / d))), ("g_stop", 1, 0, 2027, -130), ("g_embryo", 2, 0, 2027, -196), ("g_rat", 3, 0, 2027, -150), ("g_five", 4, 0, 2027, lambda x, d: lerp(-150, 37, ease(prog(x, 0.1, 1.2)))), ("g_pig", 5, 0, 2027, -150), ("g_care", 6, 0, 2027, 20), ("g_all", 7, 0, 2027, 20)])

# ---- a century of nothing (deep look)
def starfield(c, W, H, t, a=1.0): stars(c, W, H, t, a, seed=9, density=0.6)
@panel
def p_s_tank(c, t, d, gt, S):
    _dark[0] = True; bg(c, W_, H_, gt, "deep"); hall(c, W_, H_, gt, 0.86); L = S.ls(0); f = ease(prog(t, 0.4, 2.0))
    lv = lerp(930, 210, ease(prog(t, 1.2, 2.8))); pod(c, 960, 520, 820, gt, frosty=0.6 + 0.4 * f, heat=0, ember=0.5)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(600, lv, 1320, 940)); rrect(c, 620, 130, 680, 800, 40, GLASS, 0.20); c.restore(); rrect(c, 620, 130, 680, 800, 40, WHITE, 0.45, stroke=8)
    line(c, 630, lv + 4 * math.sin(gt * 3), 1290, lv - 4 * math.sin(gt * 3), "#dffaff", 6, 0.9); vapour(c, 960, lv, 640, gt, 1, 16, 130)
    for k in range(14): u = (gt * 0.3 + k * 0.17) % 1; circle(c, 650 + (k * 97) % 620, lerp(920, lv, u), 7, WHITE, 0.6 * (1 - u))
    T(c, "−196 °C", 1610, 450, 130, GLASS, pop(t, S.lt(0, 0.68) - L), 540); note(c, "liquid nitrogen", 1610, 560, pop(t, S.lt(0, 0.45) - L), 46, maxw=520); T(c, "GLASS", 310, 450, 130, WHITE, pop(t, S.lt(0, 0.2) - L), 480); note(c, "that's you", 310, 560, pop(t, S.lt(0, 0.25) - L), 46)
@panel
def p_s_stop(c, t, d, gt, S):
    _dark[0] = True; bg(c, W_, H_, gt, "deep"); L = S.ls(1); st = 3.2; ph = min(t, st); an = ph * 200 - 0.5 * 200 / st * ph * ph
    circle(c, 520, 560, 330, INK, 0.85); circle(c, 520, 560, 330, GLASS, 1, stroke=16)
    for k in range(12): a_ = k * math.pi / 6; line(c, 520 + 280 * math.cos(a_), 560 + 280 * math.sin(a_), 520 + 305 * math.cos(a_), 560 + 305 * math.sin(a_), WHITE, 9)
    for le, wd, f in ((260, 11, 1), (170, 18, 1 / 12)): a_ = math.radians(an * f * (1 if f == 1 else 3) - 90 + (0 if f == 1 else -60)); line(c, 520, 560, 520 + le * math.cos(a_), 560 + le * math.sin(a_), WHITE if f == 1 else YEL, wd)
    circle(c, 520, 560, 20, YEL); g = ease(prog(t, st - 0.8, 1.5)); [dendrite(c, 520 + 230 * math.cos(k * 1.05), 560 + 230 * math.sin(k * 1.05), 95, g, seed=k % 4 + 1, rot_=k * 30, a=0.9) for k in range(6)]
    for k, (s, f) in enumerate((("AGEING", 0.30), ("DECAY", 0.40), ("HUNGER", 0.47))):
        a = pop(t, S.lt(1, f) - L); y = 330 + 200 * k; 
        if a > 0: 
            rrect(c, 1040, y - 78, 760, 156, 40, WHITE, 0.10 * a); rrect(c, 1040, y - 78, 760, 156, 40, GLASS, 0.8 * a, stroke=5); T(c, s, 1110, y, 84, WHITE, a, 440, align="l")
            pa = pop(t, S.lt(1, 0.8) - L + k * 0.15); [rrect(c, 1660 + i * 46, y - 42, 26, 84, 8, YEL, pa) for i in (0, 1)]
    TOP(c, "NOTHING CAN MOVE", t)
@panel
def p_s_store(c, t, d, gt, S):
    _dark[0] = True; bg(c, W_, H_, gt, "deep"); L = S.ls(2); TOP(c, "HOW LONG COULD YOU KEEP?", t); x0, x1, y = 200, 1720, 640
    q = ease(prog(t, 0.8, 4.6)); rrect(c, x0, y - 45, x1 - x0, 90, 45, WHITE, 0.14); c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0, y - 45, x1 - x0, 90), 45, 45), doAntiAlias=True)
    c.drawRect(skia.Rect.MakeLTRB(x0, y - 45, lerp(x0, x1, q), y + 45), paint(shader=lin(x0, 0, x1, 0, [(0, AMB, 1), (0.25, YEL, 1), (0.6, GLASS, 1), (1, GLASS, 0.25)]))); c.restore()
    for f, s in ((0.0, "NOW"), (0.33, "100 YEARS"), (0.66, "1,000 YEARS"), (0.97, "…?")): x = lerp(x0, x1, f); line(c, x, y + 55, x, y + 90, WHITE, 6, pop(t, 0.8 + 4 * f)); T(c, s, x, y + 130, 50, WHITE, pop(t, 0.8 + 4 * f), 360)
    body(c, x0 + (x1 - x0) * 0.33, y - 62, 250, 0, t=gt, ember=0.6, a=pop(t, 2.0)); C(c, "YOU NEED THIS", x0 + (x1 - x0) * 0.33, 280, pop(t, 2.2), 42, y_=True)
    a = pop(t, S.lt(2, 0.68) - L); T(c, "CENTURIES, OR MILLENNIA", 1190, 420, 80, GLASS, a, 1000) if False else T(c, "CENTURIES… OR MILLENNIA", 1270, 420, 72, GLASS, a, 940)
    note(c, "Samples kept below about −130 °C · BMC Biology review, 2021", 960, 960, pop(t, 1.2), 38)
SEAS = [("#9fd9f2", "#7cc66b", "#3f9e57"), ("#7fc8f0", "#5fae4e", "#2f8a49"), ("#f3cf9a", "#c98f45", "#d9742c"), ("#c9dbe8", "#eef6fb", "#dfeaf2")]
@panel
def p_s_flick(c, t, d, gt, S):
    _dark[0] = True; bg(c, W_, H_, gt, "deep"); L = S.ls(3); q = clamp(t / (d - 0.2)); yr = 2027 + 99 * ease(q); sp = t / 0.62; i, f = int(sp) % 4, ease(clamp((sp % 1) * 2.2 - 1.2)); n = (i + 1) % 4; cm = [mix(SEAS[i][k], SEAS[n][k], f) for k in range(3)]
    x0, y0, w, h = 90, 170, 1080, 780; c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0, y0, w, h), 40, 40), doAntiAlias=True)
    c.drawRect(skia.Rect.MakeXYWH(x0, y0, w, h), paint(shader=lin(0, y0, 0, y0 + h, [(0, cm[0], 1), (1, mix(cm[0], WHITE, 0.6), 1)])))
    sa = (t * 1.6) % math.pi; circle(c, x0 + w / 2 - math.cos(sa) * 480, 660 - math.sin(sa) * 380, 52, "#fff1b0")
    for k in range(9):  # city grows
        hh = (90 + (k * 67) % 230) * clamp(q * 2.2 - k * 0.13); xx = x0 + 480 + k * 68
        if hh < 8: continue
        rrect(c, xx, 760 - hh, 56, hh + 40, 10, mix("#5b7f95", WHITE, 0.1 * (k % 3))); [rect(c, xx + 12 + 20 * a_, 776 - hh + b_ * 34, 11, 16, YEL, 0.8) for a_ in (0, 1) for b_ in range(int(hh / 40))]
    p = skia.Path(); p.moveTo(x0, 770); p.quadTo(x0 + 400, 690, x0 + w, 780); p.lineTo(x0 + w, y0 + h); p.lineTo(x0, y0 + h); p.close(); c.drawPath(p, paint(cm[1]))
    th = lerp(230, 480, q); tx = x0 + 240; rect(c, tx - 16, 800 - th * 0.5, 32, th * 0.5, "#6b4a2f"); lf = clamp(1.4 - abs(((sp - 0.5) % 4) - 1.0) * 0.55) if True else 1
    for dx, dy, r_ in ((0, -0.72, 0.27), (-0.19, -0.55, 0.21), (0.2, -0.57, 0.22), (0, -0.92, 0.17)): circle(c, tx + dx * th, 800 + dy * th, r_ * th * (0.94 + 0.06 * math.sin(sp)), cm[2])
    if i == 3 or n == 3: snowfall(c, W_, H_, gt * 2, 60, a=(1 - f) if i == 3 else f)
    c.restore(); rrect(c, x0, y0, w, h, 40, WHITE, 0.9, stroke=12); line(c, x0 + w / 2, y0, x0 + w / 2, y0 + h, WHITE, 10, 0.8); line(c, x0, y0 + h / 2, x0 + w, y0 + h / 2, WHITE, 10, 0.8)
    TOP(c, "OUTSIDE", t); pod(c, 1540, 700, 560, gt, frosty=1, heat=0, ember=0.5); T(c, str(int(yr)), 1540, 260, 230, YEL); 
    C(c, "INSIDE: NO TIME AT ALL", 1520, 1035, pop(t, S.lt(3, 0.78) - L), 40, W=1920)
def dna(c, x, y, L, amp, t, a=1.0, breaks=(), patch=0.0, turns=2.2):
    n = 46; A, B_ = [], []
    for i in range(n + 1): f = i / n; ph = f * turns * 2 * math.pi + t * 0.8; A.append((x + (f - 0.5) * L, y + math.sin(ph) * amp, math.cos(ph))); B_.append((x + (f - 0.5) * L, y - math.sin(ph) * amp, -math.cos(ph)))
    for i in range(1, n, 2): line(c, A[i][0], A[i][1], B_[i][0], B_[i][1], "#a9d6e2", 7, 0.7 * a)
    for P, cl in ((A, "#ff9a2e"), (B_, "#5fd0d8")):
        for i in range(n):
            if i in breaks and P is A and patch < 1: continue
            line(c, P[i][0], P[i][1], P[i + 1][0], P[i + 1][1], cl if not (i in breaks and P is A) else YEL, 15, a * (0.65 + 0.35 * (P[i][2] > 0)))
    return A
@panel
def p_s_rad(c, t, d, gt, S):
    _dark[0] = True; bg(c, W_, H_, gt, "deep"); hall(c, W_, H_, gt, 0.88); TOP(c, "ONE CLOCK STILL TICKS", t); pod(c, 960, 530, 820, gt, frosty=0.9, heat=0, ember=0.5)
    for k in range(9):
        u = (gt * 0.55 + k * 0.137) % 1; y = 200 + (k * 173) % 640; x = lerp(-200, 2120, u); dy = (k % 3 - 1) * 60; c.drawLine(x - 170, y - dy * 0.15, x, y, paint(shader=lin(x - 170, y, x, y, [(0, YEL, 0), (1, YEL, 1)]), stroke=9)); circle(c, x, y, 11, WHITE); circle(c, x, y, 26, YEL, 0.35, blur=8)
        if 0.46 < u < 0.58: circle(c, 960, y, 60 * (u - 0.46) / 0.12, YEL, 1 - (u - 0.46) / 0.12, stroke=7)
    T(c, "NATURAL", 330, 380, 90, YEL, pop(t, 1.4), 520); T(c, "RADIATION", 330, 480, 90, YEL, pop(t, 1.6), 520); note(c, "faint, and everywhere", 330, 580, pop(t, 2.6), 42, maxw=520)
@panel
def p_s_repair(c, t, d, gt, S):
    _dark[0] = True; bg(c, W_, H_, gt, "deep"); L = S.ls(5); q = prog(t, S.lt(5, 0.25) - L, 4.5); br = [4, 15, 27, 38, 9, 21, 33, 42]
    for k, (y, lab) in enumerate(((330, "AWAKE: PATCHED AS YOU GO"), (690, "FROZEN: IT PILES UP"))):
        a = pop(t, (0.2, S.lt(5, 0.36) - L)[k]); C(c, lab, 960, y - 165, a, 44, y_=k == 1)
        if k == 0:
            j = int(t / 1.3) % 8; ph = (t / 1.3) % 1; A = dna(c, 960, y, 1500, 80, gt * 0.4, a, (br[j],) if ph < 0.65 else (), 0); bx, by = A[br[j]][0] + 16, A[br[j]][1]
            circle(c, bx, by, 46, RED if ph < 0.65 else MINT, a * (1 - ph) , stroke=9); check(c, bx, by - 86, 26, prog(ph, 0.65, 0.15) * a, MINT)
        else:
            nb = br[: 1 + int(7.4 * q)]; A = dna(c, 960, y, 1500, 80, 1.0, a, nb, 0); [circle(c, A[b][0] + 16, A[b][1], 40, RED, a, stroke=9) for b in nb]
    a = pop(t, S.lt(5, 0.72) - L); T(c, "REPAIRS DUE: ALL ON THE SAME MORNING", 960, 940, 76, YEL, a, 1700)
def b12f_still(c, W, H, t, S): play(c, W, H, t, S, [("s_tank", 0, 0, 2027, -196), ("s_stop", 1, 0, 2027, -196), ("s_store", 2, 0, 2027, -196), ("s_flick", 3, 0, lambda x, d: 2027 + 99 * ease(clamp(x / max(d - 0.2, 0.1))), -196), ("s_rad", 4, 0, 2126, -196), ("s_repair", 5, 0, 2126, -196)])

# ---- the wake-up problem
@panel
def p_w_cta(c, t, d, gt, S):
    _dark[0] = True; bg(c, W_, H_, gt, "deep"); hall(c, W_, H_, gt, 0.70); z = 640
    for k, x in enumerate((260, 610, 1310, 1660)): pod(c, x, 395, 470, gt + k, frosty=1, heat=0, ember=0, person=False, a=0.55)
    pod(c, 960, 400, 640, gt, frosty=0.8, heat=0, ember=0.7 + 0.3 * math.sin(gt * 2)); vapour(c, 960, 720, 1700, gt, 0.9, 20, 130)
@panel
def p_w_curve(c, t, d, gt, S):
    _dark[0] = True; bg(c, W_, H_, gt, "deep"); x0, x1, y0, y1 = 210, 1780, 220, 930; L = S.ls(1)
    def Y(v): return lerp(y1, y0, (v + 196) / 233)
    rect(c, x0, Y(0), x1 - x0, Y(-130) - Y(0), RED, 0.22); T(c, "ICE CAN FORM HERE", (x0 + x1) / 2, Y(-65), 62, "#ffb3ab", pop(t, 0.8))
    for v, s in ((37, "37 °C"), (0, "0"), (-130, "−130"), (-196, "−196")): line(c, x0, Y(v), x1, Y(v), WHITE, 3, 0.35); T(c, s, x0 - 16, Y(v), 40, WHITE, 1, 170, align="r")
    P = [(x0 + 20, 37), (x0 + 300, 37)] + [(x0 + 300 + 260 * i / 20, lerp(37, -196, ease(i / 20))) for i in range(1, 21)] + [(x1 - 560, -196)] + [(x1 - 560 + 260 * i / 20, lerp(-196, 37, ease(i / 20))) for i in range(1, 21)] + [(x1 - 20, 37)]
    q = prog(t, 0.6, d - 1.2); tot = [0]
    for i in range(1, len(P)): tot.append(tot[-1] + math.hypot(P[i][0] - P[i - 1][0], Y(P[i][1]) - Y(P[i - 1][1])))
    lim = q * tot[-1]; cx, cy, cv = P[0][0], Y(P[0][1]), 37
    for i in range(1, len(P)):
        if tot[i - 1] >= lim: break
        f = clamp((lim - tot[i - 1]) / max(tot[i] - tot[i - 1], 1)); cx, cv = lerp(P[i - 1][0], P[i][0], f), lerp(P[i - 1][1], P[i][1], f); cy = Y(cv)
        line(c, P[i - 1][0], Y(P[i - 1][1]), cx, cy, GLASS if P[i][0] < 1225 else AMB, 14)
    circle(c, cx, cy, 44, INK); circle(c, cx, cy, 44, WHITE, 1, stroke=6); body(c, cx, cy + 34, 68, (cv + 196) / 233, ember=0, out=False)
    TOP(c, "THE DANGER ZONE, TWICE", t); C(c, "FREEZING: HARD", 560, 1005, pop(t, S.lt(1, 0.42) - L), 44); C(c, "WARMING: HARDER?", 1400, 1005, pop(t, S.lt(1, 0.8) - L), 44, y_=True)
@panel
def p_w_second(c, t, d, gt, S):
    _dark[0] = True; bg(c, W_, H_, gt, "deep"); w = ease(prog(t, 0.4, 1.4)); o = ease(prog(t, 1.9, 2.6)); L = S.ls(2)
    rrect(c, 160, 190, 1600, 640, 44, mix("#c6eff4", "#e9f9fd", o), 0.92); rrect(c, 160, 190, 1600, 640, 44, hc(0.5 + 0.5 * w, GLASS, AMB), 1, stroke=10); _dark[0] = False
    molecules(c, 160, 190, 1600, 640, 3 + t * w * 0.8, order=o, motion=1 - 0.9 * o, r=27, sp=92, seed=9); _dark[0] = True
    C(c, "GLASS SOFTENS" if o < 0.15 else "ICE GETS A SECOND CHANCE", 960, 190, 1, 48, y_=o >= 0.15); T(c, "THE ONLY ESCAPE: SPEED", 960, 950, 100, YEL, pop(t, S.lt(2, 0.72) - L))
@panel
def p_w_speed(c, t, d, gt, S):
    _dark[0] = True; bg(c, W_, H_, gt, "deep"); L = S.ls(3); x, y, r = 760, 800, 500; TOP(c, "RAT KIDNEY WARMING SPEED", t)
    def ang(v): return math.pi + math.pi * v / 100
    for a0, a1, cl in ((0, 50, RED), (50, 100, MINT)): p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), 180 + 1.8 * a0, 1.8 * (a1 - a0)); c.drawPath(p, paint(cl, 0.9, stroke=70, cap="butt"))
    for v in range(0, 101, 10): a = ang(v); line(c, x + math.cos(a) * (r - 62), y + math.sin(a) * (r - 62), x + math.cos(a) * (r - 95), y + math.sin(a) * (r - 95), WHITE, 7); (v % 50 == 0 or v == 70) and T(c, str(v), x + math.cos(a) * (r - 140), y + math.sin(a) * (r - 140), 46)
    v = 50 * ease(prog(t, S.lt(3, 0.35) - L, 1.2)) + 22 * ease(prog(t, S.lt(3, 0.78) - L, 1.0)) + 0.6 * math.sin(gt * 13); a = ang(max(v, 0)); line(c, x, y, x + math.cos(a) * (r - 75), y + math.sin(a) * (r - 75), YEL, 18); circle(c, x, y, 40, YEL)
    T(c, f"{int(max(v, 0) + 0.4)}", x, y + 120, 150, YEL); note(c, "°C per minute", x, y + 222, 1, 42)
    C(c, "NEEDED: ≈50", 1590, 420, pop(t, S.lt(3, 0.4) - L), 48, dot=RED); C(c, "MANAGED: ≈72", 1590, 540, pop(t, S.lt(3, 0.82) - L), 48, y_=True)
@panel
def p_w_crack(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt, "warm"); L = S.ls(4); tr = S.lt(4, 0.66) - L
    a2 = ease(prog(t, tr, 0.4)); a1 = 1 - a2
    if a1 > 0.01:
        with Layer(c, a1):
            q = ease(prog(t, 0.5, 3.5)); x0, y0, w, h = 460, 270, 1000, 560; rrect(c, x0, y0, w, h, 30, "#bdebf2", 1)
            for k in range(8): rrect(c, x0 + k * 16, y0 + k * 16, w - 32 * k, h - 32 * k, 30, AMB, 0.55 * q * (1 - k / 8), stroke=18)
            cr = prog(t, 3.0, 0.2)
            for pts in ([(460, 420), (620, 470), (760, 400), (900, 560), (1080, 500), (1240, 620), (1460, 590)], [(760, 400), (830, 270)], [(900, 560), (860, 700), (940, 830)], [(1080, 500), (1190, 380), (1180, 270)], [(1240, 620), (1300, 830)]):
                c.drawPath(poly(pts, False), paint(INK, cr, stroke=17)); c.drawPath(poly(pts, False), paint(WHITE, cr, stroke=7))
            rrect(c, x0, y0, w, h, 30, INK, 1, stroke=9); C(c, "OUTSIDE: WARM", 370, 940, pop(t, 0.7), 44, dot=AMB); C(c, "MIDDLE: STILL COLD", 985, 940, pop(t, 1.3), 44, dot=GLASS); C(c, "CRACK", 1500, 940, pop(t, 3.4), 48, y_=True)
    if a2 > 0.01:
        with Layer(c, a2):
            tt = t - tr; drop = ein(prog(tt, 0.2, 0.55)); gl = poly([(660, 330), (1260, 330), (1180, 960), (740, 960)]); c.drawPath(gl, paint(WHITE, 0.4)); c.save(); c.clipPath(gl, doAntiAlias=True); lv = 470 - 14 * math.sin(tt * 9) * math.exp(-tt * 2) * (tt > 0.7)
            c.drawRect(skia.Rect.MakeLTRB(600, lv, 1300, 980), paint(shader=lin(0, lv, 0, 960, [(0, "#d9803a", 0.95), (1, "#9c4a1c", 0.95)]))); c.restore(); cy = lerp(120, 545, drop) + 10 * math.sin(gt * 2); c.save(); c.translate(960, cy); c.rotate(8 + 4 * math.sin(gt * 1.5))
            rrect(c, -105, -105, 210, 210, 34, "#d9f5fb", 0.95); rrect(c, -105, -105, 210, 210, 34, TEAL, 1, stroke=7); cr = prog(tt, 1.3, 0.15)
            for pts in ([(-105, -30), (-30, 0), (20, -40), (105, 10)], [(-30, 0), (-50, 105)], [(20, -40), (0, -105)]): c.drawPath(poly(pts, False), paint(TEAL_D, cr, stroke=9))
            c.restore(); c.drawPath(gl, paint(INK, 1, stroke=10)); vapour(c, 960, 330, 420, gt, 0.8, 9, 170); T(c, "TICK!", 1500, 480, 150, AMB_D, pop(tt, 1.3))
    TOP(c, "IT HAS TO BE EVEN, TOO", t)
@panel
def p_w_nano(c, t, d, gt, S):
    _dark[0] = True; bg(c, W_, H_, gt, "deep"); L = S.ls(5); dq = ease(prog(t, S.lt(5, 0.2) - L, 1.6)); f = ease(prog(t, S.lt(5, 0.58) - L, 0.6)); hq = ease(prog(t, S.lt(5, 0.72) - L, 1.8)); cx, cy = 660, 560
    for k in range(6):  # coil behind
        x = cx - 400 + k * 160; oval(c, x, cy, 62, 380, "#c98a4a", 1, stroke=26)
    if f > 0:
        for k in range(7): yy = cy - 330 + k * 110; p = skia.Path(); p.moveTo(30, yy); [p.quadTo(30 + 156 * (j + 0.5), yy + 34 * math.sin(gt * 7 + j * 2 + k), 30 + 156 * (j + 1), yy) for j in range(8)]; c.drawPath(p, paint("#c79bff", 0.55 * f, stroke=8, dash=([40, 26], -gt * 160)))
    kidney(c, cx + 20, cy, 280, gt, glassy=1 - hq, dots=dq, heat=hq)
    for k in range(6): x = cx - 400 + k * 160; p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x - 62, cy - 380, x + 62, cy + 380), 60, 60); c.drawPath(p, paint("#f0b46a", 1, stroke=28))
    TOP(c, "THE FIX: HEAT FROM INSIDE", t); C(c, "IRON OXIDE PARTICLES", 1570, 360, pop(t, S.lt(5, 0.36) - L), 42, dot="#8a4a30"); C(c, "MAGNETIC FIELD ON", 1570, 480, pop(t, S.lt(5, 0.6) - L), 42, dot="#c79bff"); C(c, "WARM EVERYWHERE AT ONCE", 1530, 600, pop(t, S.lt(5, 0.85) - L), 42, y_=True)
@panel
def p_w_scale(c, t, d, gt, S):
    _dark[0] = True; bg(c, W_, H_, gt, "deep"); L = S.ls(6); TOP(c, "SCALE IT UP TO YOU", t)
    e = pop(t, 0.3); circle(c, 330, 520, 5, AMB, e); circle(c, 330, 520, 120, WHITE, 0.8 * e, stroke=7); line(c, 415, 605, 480, 670, WHITE, 16, e); embryo_ball(c, 330, 520, 60 * e, gt); C(c, "EMBRYO", 330, 760, e, 44)
    b = ease(prog(t, 1.0, 1.0)); hq = prog(t, 2.0, 9)
    if b > 0:
        c.save(); c.translate(1130, 500); c.scale(b, b); oval(c, 0, 0, 480, 300, INK); oval(c, 0, 0, 470, 290, "#7fb0c4")
        for k in range(7): oval(c, 0, 0, 462 - 11 * k, 282 - 11 * k, AMB, 0.8 * hq * (1 - k / 7), stroke=14)
        for s_ in (-1, 1): oval(c, s_ * 205, -10, 150, 200, "#a9d6e2"); oval(c, s_ * 205, -10, 150, 200, INK, 0.8, stroke=6)
        circle(c, -25, -60, 88, "#c98a94"); circle(c, -25, -60, 88, INK, 0.8, stroke=6); rrect(c, -48, 130, 96, 110, 30, "#f3e7cf"); rrect(c, -48, 130, 96, 110, 30, INK, 0.8, stroke=6); c.restore()
        C(c, "YOUR CHEST, FROM ABOVE", 1130, 850, b, 44); 
    T(c, "OVER 1,000× THICKER", 560, 960, 70, WHITE, pop(t, S.lt(6, 0.30) - L), 860); T(c, "OVER 1,000,000× SLOWER", 1420, 960, 70, YEL, pop(t, S.lt(6, 0.84) - L), 900); C(c, "OUR ROUGH MATH", 960, 1040, pop(t, S.lt(6, 0.72) - L), 36)
@panel
def p_w_nobody(c, t, d, gt, S):
    _dark[0] = True; bg(c, W_, H_, gt, "deep"); x = 620; body(c, x, 1030, 880, 0, t=gt, ember=0, colr="#8fd0de"); q = ease(prog(t, 0.3, 3))
    c.save(); body(c, x, 1030, 880, 0, t=gt, ember=0, colr=AMB, a=0.75 * q, out=False); body(c, x, 1012, 846, 0, t=gt, ember=0, colr="#8fd0de", a=0.9, out=False); c.restore()
    T(c, "FAST ENOUGH?", 1380, 400, 110, WHITE, pop(t, S.lt(7, 0.45) - S.ls(7)), 900); T(c, "EVEN ENOUGH?", 1380, 550, 110, WHITE, pop(t, S.lt(7, 0.75) - S.ls(7)), 900); T(c, "NOBODY KNOWS HOW", 1380, 730, 84, YEL, pop(t, 0.5), 900)
def b12f_warm(c, W, H, t, S): play(c, W, H, t, S, [("w_cta", 0, 0, 2126, -196), ("w_curve", 1, 0, 2126, -196), ("w_second", 2, 0, 2126, lambda x, d: lerp(-196, -60, ease(x / d))), ("w_speed", 3, 0, 2126, -60), ("w_crack", 4, 0, 2126, -100), ("w_nano", 5, 0, 2126, lambda x, d: lerp(-150, 0, ease(prog(x, 0.7 * d, 1.8)))), ("w_scale", 6, 0, 2126, -196), ("w_nobody", 7, 0, 2126, -196)])

# ---- the brain
@panel
def p_b_alive(c, t, d, gt, S):
    _dark[0] = False; q = ease(prog(t, 0, 1.5)); bg(c, W_, H_, gt, "ice")
    with Layer(c, q): bg(c, W_, H_, gt, "warm")
    hall(c, W_, H_, gt, 0.88); L = S.ls(0); br = 1 + 0.03 * math.sin(gt * 2); x = 700
    body(c, x, 1010, 900, 0.3 + 0.7 * q, t=gt, ember=1); 
    for s_ in (-1, 1): oval(c, x + s_ * 55, 345, 40 * br, 78 * br, "#f7c4b8", 0.8 * pop(t, 1.8)); oval(c, x + s_ * 55, 345, 40 * br, 78 * br, INK, 0.7 * pop(t, 1.8), stroke=4)
    circle(c, x + 12, 365, 32 + 5 * max(0, math.sin(gt * 7)), "#d8343f", pop(t, 0.8)); rrect(c, 1120, 420, 660, 260, 34, INK, 0.92); ecg(c, 1150, 575, 600, 90, gt, 1, colr=MINT)
    C(c, "HEART: OK", 1255, 760, pop(t, 0.9), 42, dot=MINT); C(c, "LUNGS: OK", 1650, 760, pop(t, 1.9), 42, dot=MINT); a = pop(t, S.lt(0, 0.62) - L); T(c, "STILL YOU?", 1450, 300, 120, AMB_D, a, 700); circle(c, x, 175, 86, AMB_D, a, stroke=10)
@panel
def p_b_where(c, t, d, gt, S):
    _dark[0] = True; bg(c, W_, H_, gt, "deep"); L = S.ls(1); off = 1 - ease(prog(t, 0.8, 1.2)); brain(c, 960, 500, 380, gt if off > 0.02 else 0, live=off, glassy=1 - off, n=34)
    TOP(c, "EVERY SIGNAL: STOPPED", t); a = S.lt(1, 0.62) - L
    for k, (x, s, sub) in enumerate(((330, "SIGNALS?", "the activity"), (1590, "WIRING?", "the structure"))):
        p = pop(t, a + 0.75 * k); T(c, s, x, 900, 110, (YEL, GLASS)[k], p, 600); note(c, sub, x, 990, p, 44)
    T(c, "MEMORIES?", 960, 990, 60, WHITE, pop(t, a - 0.6))
def mouse_brain(c, x, y, s, a=1.0, g=0.0, hip=0.0):
    """mouse brain from the side: smooth, olfactory bulb in front, cerebellum behind."""
    ol = "#7c3a48"; b = hc(1 - g, "#a8dfe8", "#f0a5a0", "#e9ccd2")
    with Layer(c, a):
        for dx, dy, rx, ry in ((-1.12, 0.12, 0.26, 0.17), (1.0, 0.05, 0.34, 0.34), (1.28, 0.32, 0.3, 0.14)): oval(c, x + dx * s, y + dy * s, rx * s, ry * s, ol); oval(c, x + dx * s, y + dy * s, rx * s - 6, ry * s - 6, mix(b, ol, 0.12))
        p = skia.Path(); p.moveTo(x - 1.0 * s, y + 0.2 * s); p.cubicTo(x - 0.95 * s, y - 0.5 * s, x - 0.1 * s, y - 0.75 * s, x + 0.55 * s, y - 0.5 * s); p.cubicTo(x + 0.95 * s, y - 0.3 * s, x + 0.95 * s, y + 0.2 * s, x + 0.7 * s, y + 0.38 * s); p.cubicTo(x + 0.2 * s, y + 0.55 * s, x - 0.8 * s, y + 0.5 * s, x - 1.0 * s, y + 0.2 * s); p.close()
        c.drawPath(p, paint(ol, 1, stroke=12)); c.drawPath(p, paint(shader=rad(x - 0.2 * s, y - 0.3 * s, 1.4 * s, [(0, mix(b, WHITE, 0.5), 1), (1, b, 1)])))
        q = skia.Path(); q.moveTo(x + 0.05 * s, y - 0.12 * s); q.cubicTo(x + 0.3 * s, y - 0.38 * s, x + 0.68 * s, y - 0.2 * s, x + 0.6 * s, y + 0.14 * s); c.drawPath(q, paint(ol, 0.5 + 0.5 * hip, stroke=0.17 * s)); c.drawPath(q, paint(mix(b, AMB, 0.3 + 0.7 * hip), 1, stroke=0.12 * s))
def slice_(c, x, y, s, t, g=0.0, live=0.0, a=1.0):
    """schematic hippocampal slice: the interlocking C shapes of cell bodies."""
    ol = "#7c3a48" if g < 0.5 else TEAL_D; b = hc(1 - g, "#a8dfe8", "#f3b4ac", "#ecd3d8"); 
    with Layer(c, a):
        oval(c, x, y, s * 1.2, s * 0.85, ol); oval(c, x, y, s * 1.2 - 8, s * 0.85 - 8, mix(b, WHITE, 0.35))
        c1 = [(x + s * (-0.75 + 1.25 * i / 26), y + s * (0.15 - 0.62 * math.sin(math.pi * (i / 26) ** 0.85))) for i in range(27)]
        c2 = [(x + s * (0.52 - 0.52 * math.sin(math.pi * i / 22)), y + s * (-0.16 + 0.56 * i / 22)) for i in range(23)]
        for j, P in enumerate((c1, c2)):
            for i, (px, py) in enumerate(P):
                f = live * max(0, math.sin(t * 6 - i * 0.5 + j * 2)); f > 0.3 and circle(c, px, py, s * 0.09, AMB, 0.5 * f); circle(c, px, py, s * 0.044, mix(mix(ol, b, 0.25), "#ffd23f", f))
        if g > 0.05: c.save(); q = skia.Path(); q.addOval(skia.Rect.MakeLTRB(x - s * 1.2, y - s * 0.85, x + s * 1.2, y + s * 0.85)); c.clipPath(q, doAntiAlias=True); c.drawPath(poly([(x - 0.5 * s, y - s), (x - 0.2 * s, y - s), (x - 0.75 * s, y + s), (x - 1.05 * s, y + s)]), paint(WHITE, 0.5 * g)); c.restore()
@panel
def p_b_slice(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt); L = S.ls(2); TOP(c, "ERLANGEN, GERMANY · PNAS, MARCH 2026", t); h = ease(prog(t, S.lt(2, 0.5) - L, 0.8)); g = ease(prog(t, S.lt(2, 0.34) - L, 1.6))
    mouse_brain(c, 520, 500, 300, pop(t, 0.2), 0, h); C(c, "MOUSE BRAIN", 520, 760, pop(t, 0.4), 44); C(c, "HIPPOCAMPUS", 640, 260, h, 42, y_=True); arrow(c, 940, 500, 1080, 500, INK, 15, pop(t, 1.6))
    for k in range(3): slice_(c, 1420 + 30 * k - 30, 520 + 38 * k - 50, 250, gt, g, 0, pop(t, 1.8 + 0.25 * k))
    C(c, "SLICES → GLASS", 1420, 850, pop(t, S.lt(2, 0.36) - L), 44); a = pop(t, S.lt(2, 0.84) - L); T(c, "UP TO 7 DAYS", 960, 975, 100, TEAL_D, a)
@panel
def p_b_back(c, t, d, gt, S):
    _dark[0] = False; w = ease(prog(t, 0.1, 1.4)); bg(c, W_, H_, gt); L = S.ls(3)
    with Layer(c, w): bg(c, W_, H_, gt, "warm")
    TOP(c, "AFTER WARMING", t); lv = ease(prog(t, 1.2, 0.8)); slice_(c, 470, 470, 330, gt, 1 - w, lv); C(c, "SIGNALLING AGAIN", 470, 850, pop(t, 1.5), 46, y_=True)
    rrect(c, 960, 200, 840, 260, 30, INK, 0.94); p = skia.Path()
    for i in range(281):
        x = 990 + i * 2.8; ph = i * 0.02 + 0; tt = gt * 1.0 + i / 60; v = 0
        for m in range(3): z = (tt * (0.7 + 0.23 * m) + m * 0.37) % 1; v += math.exp(-((z - 0.5) * 34) ** 2) * (0.7 + 0.3 * m)
        yy = 390 - v * 120 * clamp(lv * 1.3 - (1 - i / 281) * 0.3) + 4 * math.sin(i * 0.9 + gt * 20); p.moveTo(x, yy) if i == 0 else p.lineTo(x, yy)
    c.drawPath(p, paint(YEL, 1, stroke=7)); a = pop(t, S.lt(3, 0.42) - L); g = ease(prog(t, S.lt(3, 0.52) - L, 2.4))
    if a > 0:
        with Layer(c, a):
            y = 680; wd = lerp(26, 74, g); line(c, 980, y, 1330, y, "#7c3a48", wd + 12); line(c, 980, y, 1330, y, "#f3a79c", wd); circle(c, 1340, y, wd * 0.9 + 12, "#7c3a48"); circle(c, 1340, y, wd * 0.9 + 6, "#f3a79c")
            rr = wd * 0.9 + 10; line(c, 1450 + rr * 0.5, y, 1790, y, "#7c3a48", wd + 12); line(c, 1450 + rr * 0.5, y, 1790, y, "#e58bc0", wd); rrect(c, 1435, y - rr, 46, 2 * rr, 23, "#7c3a48"); rrect(c, 1441, y - rr + 6, 34, 2 * rr - 12, 17, "#e58bc0")
            for k in range(int(4 + 12 * g)): u = (gt * 1.6 + k * 0.19) % 1; circle(c, lerp(1390, 1440, u), y + (random.Random(k).random() - 0.5) * rr * 1.5, 7, YEL, 1)
    C(c, "CONNECTIONS CAN STILL STRENGTHEN", 1380, 850, pop(t, S.lt(3, 0.55) - L), 42)
@panel
def p_b_limits(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt); L = S.ls(4); TOP(c, "NOT PERFECT", t, y_=True)
    fs = (0.05, 0.36, 0.86)
    for k, (x, s1, s2) in enumerate(((370, "SOME CELLS", "HARDER TO TRIGGER"), (960, "WHOLE BRAINS:", "1 TRY IN 3 WORKED"), (1550, "NO MOUSE", "WOKE UP"))):
        a = eback(pop(t, S.lt(4, fs[k]) - L)); 
        if a <= 0.02: continue
        rrect(c, x - 270 * a, 520 - 330 * a, 540 * a, 660 * a, 44, WHITE, 0.8); rrect(c, x - 270 * a, 520 - 330 * a, 540 * a, 660 * a, 44, AMB_D, 0.9, stroke=6); T(c, s1, x, 710, 52, INK, a, 490); T(c, s2, x, 780, 52, AMB_D, a, 490)
        if k == 0: cell(c, x, 430, 130, gt, 0.25, 5); T(c, "z z", x + 150, 300, 70, INK, 0.5 + 0.5 * math.sin(gt * 2))
        elif k == 1:
            for j in range(3): mouse_brain(c, x + 10, 300 + j * 130, 78, 1, 0 if j == 0 else 0.8); (check if j == 0 else xmark)(c, x + 180, 300 + j * 130, 24, 1)
        else: mouse_side(c, x + 10, 560, 150, gt, asleep=True); 
def mouse_side(c, x, y, s, t, asleep=False, a=1.0):
    ol = "#5b4a44"; f = "#a98f80"; br = 1 + 0.03 * math.sin(t * 2.4) * (not asleep)
    with Layer(c, a):
        p = skia.Path(); p.moveTo(x - s * 0.9, y - 0.12 * s); p.cubicTo(x - s * 1.5, y - 0.05 * s, x - s * 1.35, y + 0.25 * s, x - s * 0.6, y + 0.12 * s); c.drawPath(p, paint(ol, 1, stroke=16)); c.drawPath(p, paint("#e6a9a4", 1, stroke=9))
        for w_, cl in ((9, ol), (0, f)): oval(c, x - 0.15 * s, y - 0.42 * s * br, 0.92 * s + w_, 0.52 * s * br + w_, cl); circle(c, x + 0.72 * s, y - 0.32 * s, 0.38 * s + w_, cl); oval(c, x + 1.05 * s, y - 0.22 * s, 0.2 * s + w_, 0.15 * s + w_, cl)
        circle(c, x + 0.55 * s, y - 0.68 * s, 0.24 * s + 9, ol); circle(c, x + 0.55 * s, y - 0.68 * s, 0.24 * s, "#e6b3a6"); circle(c, x + 1.24 * s, y - 0.25 * s, 0.05 * s, "#7a2f3a")
        line(c, x + 0.78 * s, y - 0.36 * s, x + 0.94 * s, y - 0.34 * s, ol, 8) if asleep else circle(c, x + 0.86 * s, y - 0.38 * s, 0.055 * s, "#140a05")
@panel
def p_b_survey(c, t, d, gt, S):
    _dark[0] = True; bg(c, W_, H_, gt, "deep"); L = S.ls(5); TOP(c, "SURVEY: 312 NEUROSCIENTISTS", t); cols, n = 26, 312; q = prog(t, 0.3, 1.8); g = prog(t, S.lt(5, 0.38) - L, 1.6)
    for i in range(n):
        x, y = 140 + (i % cols) * 40, 240 + (i // cols) * 54; a = clamp(q * n / 12 - i / 12); on = i < 220 and g * 220 > i
        if a > 0: circle(c, x, y - 11, 9, YEL if on else "#8fb6c4", a); rrect(c, x - 12, y + 1, 24, 22, 10, YEL if on else "#8fb6c4", a)
    T(c, "≈70%", 1530, 370, 230, YEL, pop(t, S.lt(5, 0.4) - L), 640); T(c, "MEMORY =", 1530, 560, 80, WHITE, pop(t, S.lt(5, 0.66) - L), 600); T(c, "STRUCTURE", 1530, 660, 100, GLASS, pop(t, S.lt(5, 0.8) - L), 640); note(c, "mainly, for long-term memories · PLOS One, 2025", 640, 960, pop(t, 1.5), 40, maxw=1100)
def bike(c, x, y, s, t, colr=INK):
    for dx in (-0.55, 0.55): circle(c, x + dx * s, y, 0.36 * s, colr, 1, stroke=0.08 * s); [line(c, x + dx * s, y, x + dx * s + 0.33 * s * math.cos(t * 3 + k * 1.05), y + 0.33 * s * math.sin(t * 3 + k * 1.05), colr, 2, 0.6) for k in range(6)]
    for a_, b_ in (((-0.55, 0), (-0.25, -0.5)), ((-0.25, -0.5), (0.4, -0.5)), ((0.4, -0.5), (0.0, 0)), ((0, 0), (-0.55, 0)), ((0, 0), (-0.25, -0.5)), ((0.55, 0), (0.36, -0.72)), ((0.2, -0.76), (0.42, -0.72)), ((-0.42, -0.62), (-0.12, -0.62)), ((-0.25, -0.5), (-0.28, -0.62))): line(c, x + a_[0] * s, y + a_[1] * s, x + b_[0] * s, y + b_[1] * s, RED if colr == INK else colr, 0.085 * s)
@panel
def p_b_mem(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt, "warm"); L = S.ls(6); brain(c, 960, 710, 270, gt, live=0.8, glow=0.5, n=26); TOP(c, "IF THEY'RE RIGHT…", t); q = S.lt(6, 0.78) - L
    for k, (x, y, f, lab) in enumerate(((330, 420, 0.32, "FIRST BIKE RIDE"), (960, 250, 0.42, "A FRIEND'S LAUGH"), (1590, 420, 0.56, "EVERY SONG"))):
        p = eback(pop(t, S.lt(6, f) - L)); yy = y + 10 * math.sin(gt * 1.6 + k)
        if p <= 0.02: continue
        for j in range(3): u = (j + 1) / 4; circle(c, lerp(x, 960, u * 0.62 + 0.25), lerp(yy, 520, u * 0.62 + 0.25), 10 + 6 * (3 - j), WHITE, 0.9 * p)
        r_ = (200 if k != 1 else 150) * p; circle(c, x, yy, r_, WHITE, 0.94); circle(c, x, yy, r_, AMB_D, 1, stroke=7)
        c.save(); c.translate(x, yy); c.scale(p, p)
        if k == 0: bike(c, 0, 40, 130, gt)
        elif k == 1: [circle(c, sx * 60, -10 + 6 * abs(math.sin(gt * 6 + sx)), 32, cl) or rrect(c, sx * 60 - 42, 32, 84, 80, 34, cl) for sx, cl in ((-1, TEAL), (1, AMB))]; text(c, "ha ha!", 0, -88, 48, INK, 1, w=900)
        else: 
            for j in range(3): nx, ny = -90 + j * 85, 30 - 22 * abs(math.sin(gt * 3 + j)); oval(c, nx, ny, 26, 19, INK); line(c, nx + 23, ny, nx + 23, ny - 95, INK, 9); line(c, nx + 23, ny - 95, nx + 55, ny - 70, INK, 11)
        c.restore(); C(c, lab, x, yy + (255 if k != 1 else -205) if k != 1 else 440, pop(t, S.lt(6, f) - L + 0.2), 38)
    a = pop(t, q); 
    if a > 0: T(c, "IF.", 1600, 850, 230, RED, a); T(c, "NEVER TESTED ON A PERSON", 560, 1000, 62, INK, pop(t, S.lt(6, 0.88) - L), 1000)
def b12f_brain(c, W, H, t, S): play(c, W, H, t, S, [("b_alive", 0, 0, 2126, lambda x, d: lerp(-130, 37, ease(prog(x, 0, 1.5)))), ("b_where", 1, 0, 2126, -196), ("b_slice", 2, 0, 2026, -130), ("b_back", 3, 0, 2026, lambda x, d: lerp(-130, 30, ease(prog(x, 0.1, 1.4)))), ("b_limits", 4, 0, 2026, 20), ("b_survey", 5, 0, 2025, 20), ("b_mem", 6, 0, 2126, 20)])

# ---- hello, 2127
def city27(c, W, H, t, gy, a=1.0, night=0.0):
    """a guessed future skyline: rounded towers with gardens."""
    for L in range(2):
        rng = random.Random(4 + L); x = -60
        while x < W + 60:
            w = rng.uniform(80, 150) * (0.8 + 0.4 * L); h = rng.uniform(180, 470) * (1 - 0.25 * L); cl = mix(("#e8b08a", "#8d6a78")[L], ("#26355f", "#16213f")[L], night)
            rrect(c, x, gy - h, w, h + 40, w * 0.45, cl, a); rng2 = random.Random(int(x))
            for k in range(int(h / 46)):
                if rng2.random() < 0.7: rrect(c, x + w * 0.2, gy - h + 60 + k * 46, w * 0.6, 12, 6, mix("#fff3d6", YEL, night), a * (0.55 + 0.35 * night))
            if rng.random() < 0.6: [circle(c, x + w * (0.25 + 0.25 * j), gy - h + 8, w * 0.17, mix("#6fae6a", "#2c5a4a", night), a) for j in range(3)]
            x += w + rng.uniform(6, 40)
@panel
def p_k_lid(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt, "warm", 0); city27(c, W_, H_, gt, 940, 0.55); hall(c, W_, H_, gt, 0.86); st = ease(prog(t, 1.4, 2.2)); L = S.ls(0)
    pod(c, 560, 520, 820, gt, lid=ease(prog(t, 0.2, 1.0)), frosty=0.6 * (1 - prog(t, 0, 1)), person=st <= 0); vapour(c, 560, 940, 900, gt, 1 - st, 14)
    if st > 0: body(c, lerp(560, 960, st), lerp(848, 960, st), lerp(656, 740, st), 1, t=gt, arms=(14, 14 + 130 * ease(prog(t, 3.4, 0.6)) + 8 * math.sin(gt * 6)), wide=0.03 * abs(math.sin(t * 6)) * (st < 1))
    cal(c, 1560, 470, 1.6, "WEDNESDAY", "1", "JAN 2127", pop(t, S.lt(0, 0.28) - L), 3, AMB_D); C(c, "THIS PART WE CAN CALCULATE", 1500, 880, pop(t, S.lt(0, 0.72) - L), 42, y_=True)
@panel
def p_k_1927(c, t, d, gt, S):
    _dark[0] = False; L = S.ls(1); fill_bg(c, W_, H_, "#e9dcc0", "#b79c72"); rng = random.Random(6)
    for k in range(13): w = rng.uniform(110, 190); h = rng.uniform(170, 420); rect(c, k * 155 - 30, 800 - h, w, h, "#9c825c"); [rect(c, k * 155 - 10 + i * 36, 820 - h + j * 58, 18, 30, "#f4e7c6", 0.8) for i in range(int(w / 40)) for j in range(int(h / 62))]
    rect(c, 0, 800, W_, 280, "#7a6244"); [rect(c, ((k * 260 - gt * 60) % 2080) - 130, 900, 130, 12, "#d9c69c") for k in range(8)]
    x = (gt * 130) % 2400 - 250; o = "#3b2d1e"; rrect(c, x, 760, 320, 80, 20, o); rrect(c, x + 60, 680, 170, 100, 22, o); rrect(c, x + 78, 700, 60, 48, 8, "#f4e7c6"); rrect(c, x + 152, 700, 60, 48, 8, "#f4e7c6"); [circle(c, x + dx, 850, 42, o) or circle(c, x + dx, 850, 20, "#c9b48a") for dx in (70, 255)]
    C(c, "LOOK BACK: 1927", 56, 77, pop(t, 0.1), 40, y_=True, align="l"); T(c, "≈2 BILLION PEOPLE", 960, 250, 130, INK, pop(t, S.lt(1, 0.42) - L))
    for k, (s, f) in enumerate((("ANTIBIOTICS", 0.66), ("SATELLITES", 0.80), ("INTERNET", 0.90))):
        a = pop(t, S.lt(1, f) - L); xx = 370 + k * 590; 
        if a > 0: rrect(c, xx - 260, 470, 520, 150, 36, "#fffdf6", 0.95 * a); T(c, s, xx, 545, 62, INK, a, 440, st=0); line(c, xx - 230, 590, xx - 230 + 460 * ease(prog(t, S.lt(1, f) - L + 0.2, 0.35)), 500, RED, 14, a)
@panel
def p_k_pop(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt, "warm", 0); x0, x1, y0, y1 = 190, 1740, 240, 900; L = S.ls(2)
    D = [(1927, 2.0), (1950, 2.5), (1974, 4.0), (1999, 6.0), (2011, 7.0), (2026, 8.3), (2050, 9.7), (2084, 10.3), (2100, 10.2)]
    def P(yr, v): return lerp(x0, x1, (yr - 1927) / 200), lerp(y1, y0, v / 11.5)
    rrect(c, x0 - 110, 170, x1 - x0 + 190, 830, 36, WHITE, 0.72)
    for v in (0, 5, 10): y = P(1927, v)[1]; line(c, x0, y, x1, y, INK, 3, 0.25); T(c, str(v), x0 - 20, y, 40, INK, 1, align="r", st=0)
    for yr in (1927, 2026, 2100, 2127): x = P(yr, 0)[0]; line(c, x, y1, x, y1 + 16, INK, 5); T(c, str(yr), x, y1 + 52, 44, AMB_D if yr == 2127 else INK, 1, st=0)
    q1 = prog(t, 0.2, S.lt(2, 0.22) - L); q2 = prog(t, S.lt(2, 0.36) - L, S.lt(2, 0.66) - S.lt(2, 0.36)); lim = 1927 + 99 * q1 + 74 * q2; lp = P(*D[0])
    for i in range(1, len(D)):
        a_, b_ = D[i - 1], D[i]
        if lim <= a_[0]: break
        f = clamp((lim - a_[0]) / (b_[0] - a_[0])); e = (lerp(a_[0], b_[0], f), lerp(a_[1], b_[1], f)); proj = b_[0] > 2026; p0, p1 = P(*a_), P(*e); line(c, *p0, *p1, AMB_D if proj else TEAL_D, 14, dash=([24, 22], 0) if proj else None)
        lp = p1
    circle(c, *lp, 18, YEL); circle(c, *lp, 18, INK, 1, stroke=5)
    T(c, "BILLIONS OF PEOPLE", 110, 215, 44, INK, 1, st=0, align="l"); C(c, "TODAY: OVER 8 BILLION", 560, 390, pop(t, S.lt(2, 0.12) - L), 40); C(c, "UN PROJECTION: PEAK ≈10 BILLION", 1200, 215, pop(t, S.lt(2, 0.5) - L), 38, y_=True)
    a = pop(t, S.lt(2, 0.84) - L); xa = P(2100, 0)[0]; rect(c, xa, y0, x1 - xa, y1 - y0, AMB_D, 0.18 * a); T(c, "?", (xa + x1) / 2, 560, 230, AMB_D, a); 
@panel
def p_k_guess(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt, "warm", 0); city27(c, W_, H_, gt, 860, 0.7); c.drawRect(skia.Rect.MakeLTRB(0, 860, W_, H_), paint(shader=lin(0, 860, 0, H_, [(0, "#d9a06f", 1), (1, "#8a5a3c", 1)]))); L = S.ls(3)
    body(c, 520, 1010, 640, 1, t=gt, arms=(10, 62)); a = pop(t, S.lt(3, 0.26) - L)
    if a > 0: rrect(c, 700, 590, 100, 180, 18, INK, a); rrect(c, 710, 604, 80, 150, 10, "#bfe3ec", a); xmark(c, 750, 660, 18, a); line(c, 750, 580, 750, 440, INK, 5, a); C(c, "NO SIGNAL", 750, 400, a, 42)
    b = pop(t, S.lt(3, 0.72) - L)
    for k, x in enumerate((1280, 1480, 1680)): body(c, x, 1000, 470 + 30 * (k % 2), 1, t=gt + k, arms=(12, 12 if k else 60), ember=0, colr=("#8fb6c4", "#b79ad0", "#8fc79a")[k], a=b)
    if b > 0: rrect(c, 1130, 330, 720, 140, 60, WHITE, 0.96 * b); c.drawPath(poly([(1290, 460), (1350, 460), (1290, 520)]), paint(WHITE, 0.96 * b)); T(c, "What were the 2020s like?", 1490, 400, 52, INK, b, 660, st=0)
    C(c, "\"COOL\" → ANCIENT SLANG", 340, 285, vis(t, S.lt(3, 0.52) - L), 42); stamp(c, "PURE GUESSWORK", 1100, 210, pop(t, 0.7, 0.35), 1, RED, -5, 76)
@panel
def p_k_comet(c, t, d, gt, S):
    _dark[0] = True; c.save(); fill_bg(c, W_, H_, "#050b24", "#2b3f78"); stars(c, W_, H_, gt, 1, seed=12); L = S.ls(4); q = t / d; x, y = lerp(560, 1060, q), lerp(430, 330, q)
    for k in range(26):
        an = math.radians(200 + (k - 13) * 0.75); LL = 620 - 12 * abs(k - 13); c.drawLine(x, y, x + math.cos(an) * LL, y + math.sin(an) * LL * 0.9 - 0, paint(shader=lin(x, y, x + math.cos(an) * LL, y + math.sin(an) * LL, [(0, "#dffaff", 0.4), (1, "#7fdbe4", 0)]), stroke=14))
    circle(c, x, y, 60, "#dffaff", 0.6, blur=26); circle(c, x, y, 24, WHITE); city27(c, W_, H_, gt, 940, 1, 1); rect(c, 0, 940, W_, 140, "#0b1430"); c.restore()
    TOP(c, "COMET SWIFT–TUTTLE", t); a = pop(t, S.lt(4, 0.55) - L); T(c, "SUMMER 2126", 1450, 330 + 120, 110, YEL, a, 760); T(c, "MISSED IT!", 1450, 580, 90, WHITE, pop(t, S.lt(4, 0.68) - L), 700)
@panel
def p_k_moon(c, t, d, gt, S):
    _dark[0] = True; fill_bg(c, W_, H_, "#04081c", "#1c2a58"); stars(c, W_, H_, gt, 1, seed=14); L = S.ls(5); q = ease(prog(t, 1.5, d - 4.0)); sx, sy, R, r = 1060, 470, 330, 125
    circle(c, sx, sy, R * 1.75, "#000000", 0.28); circle(c, sx, sy, R, "#2a0d0a", 0.72); circle(c, sx, sy, R, "#ff8a5a", 0.35, stroke=4); T(c, "EARTH'S SHADOW", sx, sy - R + 75, 40, "#ffc2a8", pop(t, 0.6))
    mx, my = lerp(300, 1040, q), lerp(560, 500, q); fr = clamp((r + R - math.hypot(mx - sx, my - sy)) / (2 * r)); circle(c, mx, my, r * 1.35, mix("#dfe6ff", "#ff6a3a", fr), 0.25, blur=36); moon(c, mx, my, r)
    c.save(); m = skia.Path(); m.addCircle(mx, my, r + 2); c.clipPath(m, doAntiAlias=True); circle(c, sx, sy, R, mix("#1a0a10", "#c2411c", fr), lerp(0.9, 0.72, fr)); c.restore()
    city27(c, W_, H_, gt, 1070, 1, 1); TOP(c, "TOTAL LUNAR ECLIPSE", t); a = pop(t, S.lt(5, 0.1) - L); T(c, "28 MARCH 2127", 1600, 300, 74, YEL, a, 560); C(c, "CALCULATED IN 2026", 1600, 400, pop(t, S.lt(5, 0.75) - L), 38)
def b12f_wake(c, W, H, t, S): play(c, W, H, t, S, [("k_lid", 0, 0, 2127, 37), ("k_1927", 1, 0, 1927, 20), ("k_pop", 2, 0, lambda x, d: 2027 if x < 0.6 * d else 2100, 20), ("k_guess", 3, 0, 2127, 20), ("k_comet", 4, 0, 2126, 20), ("k_moon", 5, 0, 2127, 20)])

# ---- twist
@panel
def p_x_small(c, t, d, gt, S):
    _dark[0] = True; bg(c, W_, H_, gt, "deep"); q = ease(prog(t, 0.6, d - 1.4)); k = lerp(1, 0.02, q ** 0.6); pod(c, 960, 540, 820 * k + 4, gt, frosty=1, heat=0, ember=1, a=1 - prog(t, d - 1.4, 0.5)); embryo_ball(c, 960, 540, 90 * ease(prog(t, d - 1.3, 0.8)), gt, a=prog(t, d - 1.4, 0.4), cold=0.7)
    for j in range(4): z = (t * 0.5 + j / 4) % 1; circle(c, 960, 540, lerp(620, 90, z), GLASS, 0.5 * math.sin(z * math.pi) * q, stroke=5)
    T(c, "THE TWIST", 960, 180, 150, YEL, vis(t, 0.1, 2.3)); T(c, "SOMEONE ALREADY DID THIS. SMALL.", 960, 900, 80, WHITE, pop(t, S.lt(0, 0.62) - S.ls(0)))
@panel
def p_x_1994(c, t, d, gt, S):
    _dark[0] = True; bg(c, W_, H_, gt, "deep"); hall(c, W_, H_, gt, 0.86); L = S.ls(1); q = ease(prog(t, 2.2, 1.3)); dewar(c, 960, 960, 640, gt); y = lerp(230, 420, q)
    vapour(c, 960, 330, 260, gt, 1, 12, 130); embryo_ball(c, 960, y, 70 * (1 - 0.55 * q), gt, cold=q, a=1 - prog(t, 3.1, 0.4)); cal(c, 380, 480, 1.5, "YEAR", "1994", "FROZEN", pop(t, 0.3), -4)
    a = pop(t, S.lt(1, 0.68) - L)
    if a > 0:  # old CRT monitor
        rrect(c, 1330, 290, 460, 380, 34, INK, a); rrect(c, 1340, 300, 440, 360, 28, "#d9cfb8", a); rrect(c, 1380, 335, 360, 260, 18, "#0f3e54", a); rrect(c, 1470, 670, 180, 40, 8, "#b8ad94", a); rrect(c, 1410, 700, 300, 30, 12, "#d9cfb8", a)
        T(c, "WELCOME TO", 1560, 400, 40, MINT, a, 320); T(c, "THE WEB", 1560, 460, 56, MINT, a, 320); rrect(c, 1410, 525, 300, 26, 13, WHITE, 0.25 * a); rrect(c, 1410, 525, 300 * ((gt * 0.3) % 1), 26, 13, YEL, a); C(c, "LOADING…", 1560, 800, a, 38)
@panel
def p_x_2025(c, t, d, gt, S):
    _dark[0] = False; w = ease(prog(t, 0.2, 1.6)); bg(c, W_, H_, gt, "ice"); L = S.ls(2)
    with Layer(c, w): bg(c, W_, H_, gt, "warm")
    x0, x1, y = 260, 1660, 880; q = ease(prog(t, 0.4, 2.8)); rrect(c, x0, y - 13, x1 - x0, 26, 13, WHITE, 0.8); rrect(c, x0, y - 13, max(26, (x1 - x0) * q), 26, 13, AMB); T(c, "1994", x0, y + 70, 70, TEAL_D); T(c, "2025", x1, y + 70, 70, AMB_D, pop(t, 2.8)); C(c, "OVER 30 YEARS ON ICE", 960, 965, pop(t, S.lt(2, 0.3) - L), 46, y_=True)
    circle(c, lerp(x0, x1, q), y, 30, AMB); circle(c, lerp(x0, x1, q), y, 30, INK, 1, stroke=6); a = ease(prog(t, S.lt(2, 0.42) - L, 0.7)); embryo_ball(c, 960, 470, 150 * (1 - 0.4 * a), gt, cold=1 - w, a=1 - a)
    if a > 0:  # swaddled, faceless newborn
        with Layer(c, a):
            c.save(); c.translate(960, 480 + 8 * math.sin(gt * 2)); c.rotate(-14 + 3 * math.sin(gt * 1.3)); circle(c, 0, 0, 330, AMB, 0.3, blur=70)
            p = skia.Path(); p.moveTo(-300, 20); p.cubicTo(-300, -150, -80, -190, 60, -170); p.cubicTo(250, -150, 330, -60, 330, 20); p.cubicTo(330, 120, 200, 180, 40, 170); p.cubicTo(-140, 170, -300, 130, -300, 20); p.close()
            c.drawPath(p, paint(INK, 1, stroke=14)); c.drawPath(p, paint(shader=lin(0, -190, 0, 180, [(0, "#ffffff", 1), (1, "#bfe3ec", 1)])))
            circle(c, 185, -20, 122, INK); circle(c, 185, -20, 113, "#f2b27a"); q_ = skia.Path(); q_.addArc(skia.Rect.MakeLTRB(72, -133, 298, 93), 190, 170); q_.close(); c.drawPath(q_, paint("#7fcbd8")); circle(c, 185, -145, 24, WHITE)
            for k in range(3): pp = skia.Path(); pp.moveTo(-250 + k * 90, -110 + 5 * k); pp.quadTo(-170 + k * 90, 20, -230 + k * 95, 130); c.drawPath(pp, paint("#8fb6c4", 0.8, stroke=7))
            c.restore()
        C(c, "BORN JULY 2025 · USA", 960, 190, a, 48)
@panel
def p_x_pause(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt, "warm"); L = S.ls(3); r_ = 230 + 8 * math.sin(gt * 3); circle(c, 960, 480, r_ + 40, AMB, 0.35, blur=40); circle(c, 960, 480, r_, INK); [rrect(c, 960 + s_ * 75 - 34, 370, 68, 220, 18, YEL) for s_ in (-1, 1)]
    T(c, "PAUSED FOR DECADES: REAL", 960, 860, 90, INK, pop(t, 0.6))
    for k, (x, s, f) in enumerate(((340, "A HEARTBEAT", 0.68), (1580, "A MEMORY", 0.86))):
        a = pop(t, S.lt(3, f) - L)
        if a > 0:
            C(c, s, x, 680, a, 46)
            if k == 0: p = skia.Path(); p.moveTo(x, 560); p.cubicTo(x - 190, 430, x - 90, 300, x, 390); p.cubicTo(x + 90, 300, x + 190, 430, x, 560); c.drawPath(p, paint("#d8343f", a)); c.drawPath(p, paint(INK, a, stroke=8))
            else: brain(c, x, 440, 130, gt, a=a, n=14)
            xmark(c, x, 455, 90, pop(t, S.lt(3, f) - L + 0.35), RED)
    C(c, "NOT YET WITH…", 960, 985, pop(t, S.lt(3, 0.62) - L), 42, y_=True)
@panel
def p_x_count(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt, "ice"); L = S.ls(4); embryo_ball(c, 400, 500, 120 * eback(pop(t, 0.2)), gt); T(c, "A FEW CELLS", 400, 800, 72, INK, pop(t, 0.6), 560); x = 1300; q = prog(t, S.lt(4, 0.5) - L, 1.8)
    body(c, x, 960, 800, 1, t=gt, ember=0, colr="#fbe3cb", a=pop(t, 1.2)); 
    key = "bodydots"
    if key not in _IMG:
        import numpy as np
        arr = np.zeros((1080, 1920, 4), np.uint8); cc = skia.Surface(arr).getCanvas(); body(cc, x, 960, 790, 1, ember=0, colr="#ffffff", out=False); rng = random.Random(1); _IMG[key] = [(px, py, rng.choice([AMB, ROSE, "#f2b27a", "#e58bc0", AMB_D])) for px, py in ((rng.randrange(1040, 1560), rng.randrange(150, 960)) for _ in range(9000)) if arr[py, px, 3] > 200]
    D = _IMG[key]
    for i in range(int(len(D) * q)): circle(c, D[i][0], D[i][1] + 1.5 * math.sin(gt * 3 + i), 8, D[i][2])
    T(c, "≈30 TRILLION", 1300, 1015, 90, AMB_D, pop(t, S.lt(4, 0.66) - L), 760)
@panel
def p_x_ladder(c, t, d, gt, S):
    _dark[0] = False; bg(c, W_, H_, gt, "ice"); L = S.ls(5); TOP(c, "HOW BIG CAN THE PAUSE GET?", t); q0 = S.lt(5, 0.47) - L; T(c, "CAN WE PRESS PAUSE?", 960, 420, 120, INK, vis(t, 0.1, q0)); line(c, 330, 425, 330 + 1260 * ease(prog(t, S.lt(5, 0.24) - L, 0.35)), 425, RED, 16, vis(t, S.lt(5, 0.24) - L, q0)); T(c, "HOW BIG CAN IT GET?", 960, 640, 150, AMB_D, vis(t, S.lt(5, 0.30) - L, q0))
    st = [("EMBRYO", 0.50, "since the 1980s"), ("RAT KIDNEY", 0.66, "2023"), ("BRAIN SLICES", 0.82, "2026"), ("YOU?", 0.97, "…")]
    for k, (s, f, yr) in enumerate(st):
        a = eout(pop(t, S.lt(5, f) - L)); x = 280 + k * 455; h = (170, 290, 410, 600)[k]
        if a <= 0: continue
        y = 1080 - h * a; rrect(c, x - 215, y, 430, h + 60, 30, ("#a7e3ea", "#8fd3dd", "#74c0cf", "#ffcf9a")[k]); rrect(c, x - 215, y, 430, h + 60, 30, INK, 1, stroke=7); T(c, s, x, y + 60, 54, INK, a, 390, st=0)
        if k == 0: embryo_ball(c, x, y - 90, 55, gt)
        elif k == 1: kidney(c, x, y - 115, 95, gt)
        elif k == 2: slice_(c, x, y - 110, 105, gt, 0, 1)
        else: body(c, x, y - 6, 330, 0.0, t=gt, ember=0.6, a=0.75); T(c, "?", x + 130, y - 210, 130, AMB_D, a)
@panel
def p_x_next(c, t, d, gt, S):
    _dark[0] = True; bg(c, W_, H_, gt, "deep"); L = S.ls(6); hall(c, W_, H_, gt, 0.86); pod(c, 960, 520, 820, gt, frosty=0.7, heat=0, ember=0.6 + 0.4 * math.sin(gt * 3))
    for k, (s, x, y, f, cl) in enumerate((("10 YEARS?", 380, 330, 0.28, WHITE), ("100 YEARS?", 1540, 400, 0.48, YEL), ("NEVER?", 400, 640, 0.72, "#ffb3ab"))): T(c, s, x, y + 10 * math.sin(gt * 2 + k), 110, cl, pop(t, S.lt(6, f) - L), 640)
    C(c, "NOBODY KNOWS", 1540, 680, pop(t, S.lt(6, 0.9) - L), 50, y_=True)
def b12f_twist(c, W, H, t, S): play(c, W, H, t, S, [("x_small", 0, 0, lambda x, d: lerp(2127, 1994, ease(clamp(x / d))), -196), ("x_1994", 1, 0, 1994, -196), ("x_2025", 2, 0, lambda x, d: lerp(1994, 2025, ease(prog(x, 0.4, 2.8))), lambda x, d: lerp(-196, 37, ease(prog(x, 0.2, 2.0)))), ("x_pause", 3, 0, 2026, 20), ("x_count", 4, 0, 2026, 20), ("x_ladder", 5, 0, 2026, 20), ("x_next", 6, 0, 2027, -196)])

def b12f_end(c, W, H, t, S):
    _dark[0] = True; a2 = ease(prog(t, S.ls(1) - 0.3, 0.6)); z = 1 + 0.05 * t / S.dur; c.save(); c.translate(960, 700); c.scale(z, z); c.translate(-960, -700); den_frog(c, W, H, t, 960, 780, 185, 1.0); c.restore(); snowfall(c, W, H, t, 70, y1=600)
    for k, (s, f) in enumerate((("NO POD", 0.62), ("NO LAB", 0.70), ("JUST SUGAR", 0.80), ("AND PATIENCE", 0.92))): C(c, s, (250, 640, 1120, 1630)[k], 1010, vis(t, S.lt(0, f), S.ls(1) - 0.2), 44, y_=k > 1)
    if a2 > 0: c.drawRect(skia.Rect.MakeLTRB(0, 0, W, 460), paint(shader=lin(0, 0, 0, 460, [(0, "#04111f", 0.85 * a2), (1, "#04111f", 0)]))); T(c, S.opts["q"], W / 2, 190, 128, YEL, a2, 1700); T(c, "Tell me in the comments", W / 2, 315, 56, WHITE, prog(t, S.ls(1) + 0.4, 0.5), fam="Inter", w=700)

# ================================================================== SHORTS (portrait panels, 1080x1920)
PW, PH = 1080, 1920
def PC(c, s, y, p, size=44, y_=False, x=540, **kw): C(c, s, x, y, p, size, y_=y_, W=PW, **kw)
def PT(c, s, y, size, colr=None, a=1.0, x=540, maxw=960): T(c, s, x, y, size, colr, a, maxw)

@panel
def p_s_pod(c, t, d, gt, S):
    _dark[0] = False; bg(c, PW, PH, gt); hall(c, PW, PH, gt, 0.73); f = ease(prog(t, 0.9, 1.4)); pod(c, 540, 890, 880, gt, frosty=f, heat=1 - f, ember=1 - 0.5 * f, lid=1 - ease(prog(t, 0, 0.6))); vapour(c, 540, 1360, 1000, gt, 0.9)
    y = 2027 + 100 * ease(prog(t, 1.3, 1.6)); PT(c, str(int(y)), 1600, 260, mix(WHITE, YEL, prog(t, 1.3, 1.6)), 1); frost(c, PW, PH, 0.9, 0.3 + 0.7 * f, 8)
@panel
def p_s_bottle(c, t, d, gt, S):
    _dark[0] = True; bg(c, PW, PH, gt, "deep"); tt = t * 1.9 / (d * 0.62); cr = prog(tt, 1.9, 0.18); f = ease(prog(tt, 0.1, 1.7)); c.save(); c.translate(400 + 6 * math.sin(gt * 60) * f * (1 - cr), 345); c.scale(0.8, 0.8); bottle(c, tt, f, cr); c.restore()
    PT(c, "+9%", 640, 170, YEL, pop(t, d * 0.42), 830, 420); PT(c, "BIGGER", 780, 84, WHITE, pop(t, d * 0.5), 830, 420); dendrite(c, 830, 960, 110, eout(prog(t, d * 0.2, 1)), rot_=gt * 20)
    for k in range(5): dendrite(c, 130 + k * 210, 1560 + 90 * (k % 2), 90, eout(prog(t, 0.2 * k, 1)), rot_=gt * 8 + k * 20, seed=k % 4 + 1, a=0.6)
@panel
def p_s_crush(c, t, d, gt, S):
    _dark[0] = False; bg(c, PW, PH, gt); g = ease(prog(t, 0.2, d - 0.9)); tissue(c, 120, 420, 5, 6, 122, gt, push=g); n = 0
    for j in range(7):
        for i in range(5): n += 1; dendrite(c, -10 + (i + (0.5 if j % 2 == 0 else 0)) * 287, 290 + j * 256, 150, clamp(g * 1.8 - 0.1 * (n % 6)), seed=n % 4 + 1, rot_=n * 23)
    PC(c, "ICE CRUSHES CELLS", 415, pop(t, 0.5), 54, y_=True)
@panel
def p_s_crystal(c, t, d, gt, S):
    _dark[0] = False; bg(c, PW, PH, gt); o = ease(prog(t, 0.2, 1.4)); rrect(c, 60, 480, 960, 600, 40, "#e9f9fd", 0.85); molecules(c, 60, 480, 960, 600, gt, order=o, motion=1 - 0.93 * o, r=26, sp=90, seed=4); rrect(c, 60, 480, 960, 600, 40, TEAL_D, 1, stroke=9)
    PT(c, "SKIP THE CRYSTALS", 410, 84, INK, pop(t, 0.1)); xmark(c, 540, 780, 170, pop(t, d * 0.55), RED); [dendrite(c, 150 + k * 260, 1600 + 60 * (k % 2), 110, 1 - prog(t, d * 0.55, 0.6), seed=k + 1, rot_=gt * 10) for k in range(4)]
@panel
def p_s_glass(c, t, d, gt, S):
    _dark[0] = False; bg(c, PW, PH, gt); st = 1.3; tt = min(t, st); ph = tt - 0.5 * tt * tt / st; rrect(c, 60, 480, 960, 600, 40, "#b7eaf1", 0.92); molecules(c, 60, 480, 960, 600, 3 + ph * 2.4, order=0, motion=1, r=26, sp=90, seed=9); [circle(c, 120 + (i * 197) % 850, 540 + (i * 131) % 490, 22, "#e58bc0") for i in range(9)]
    c.save(); c.clipRect(skia.Rect.MakeLTRB(64, 484, 1016, 1076)); xx = lerp(-250, 1300, prog(t, st - 0.2, 1.1)); c.drawPath(poly([(xx, 480), (xx + 110, 480), (xx - 90, 1080), (xx - 200, 1080)]), paint(WHITE, 0.7)); c.restore(); rrect(c, 60, 480, 960, 600, 40, TEAL_D, 1, stroke=9)
    PT(c, "FAST + CHEMICALS", 410, 84, TEAL_D, pop(t, 0.1)); g = ease(prog(t, st, 0.7)); body(c, 540, 1890, 540, 1 - g, t=gt, colr=mix("#f2b27a", "#bfeaf2", g), ember=1 - 0.6 * g) if False else None
    PC(c, "NO ICE, JUST GLASS", 1500, pop(t, st), 56, y_=True)
@panel
def p_s_kidney(c, t, d, gt, S):
    _dark[0] = False; bg(c, PW, PH, gt); hall(c, PW, PH, gt, 0.74); g = ease(prog(t, d * 0.3, 0.9)); kidney(c, 350, 790, 260, gt, glassy=g); vapour(c, 350, 1090, 600, gt, g, 12, 160); a = pop(t, d * 0.55); PT(c, str(int(100 * ease(prog(t, d * 0.55, 1.2)))), 700, 230, TEAL_D, a, 830, 420); PT(c, "DAYS STORED", 850, 76, INK, a, 830, 420); PT(c, "RAT KIDNEY → GLASS", 425, 78, INK, pop(t, 0.2))
    rat(c, 540, 1660, 210, gt, 0.9)
@panel
def p_s_rats(c, t, d, gt, S):
    _dark[0] = False; bg(c, PW, PH, gt, "warm")
    for k in range(5): x, y = (190, 530, 870, 360, 700)[k], 720 if k < 3 else 1010; p = pop(t, 0.12 * k); rat(c, x, y, 98 * eback(p), gt + k, min(1, 2 * p)); check(c, x + 20, y - 170, 30, pop(t, 0.7 + 0.15 * k), MINT)
    PT(c, "5 OUT OF 5 WORKED", 440, 92, AMB_D, pop(t, 0.5)); kidney(c, 480, 1720, 130, gt, heat=0.4 + 0.3 * math.sin(gt * 4))
@panel
def p_s_brain(c, t, d, gt, S):
    _dark[0] = False; w = ease(prog(t, 0.6, 1.0)); bg(c, PW, PH, gt); 
    with Layer(c, w): bg(c, PW, PH, gt, "warm")
    lv = ease(prog(t, 1.4, 0.7)); PT(c, "MOUSE BRAIN SLICE", 425, 80, INK, pop(t, 0.1)); slice_(c, 540, 740, 320, gt, 1 - w, lv); rrect(c, 90, 1400, 900, 270, 36, INK, 0.95); p = skia.Path()
    for i in range(281):
        x = 120 + i * 3; tt = gt * 1.2 + i / 60; v = sum(math.exp(-(((tt * (0.7 + 0.23 * m) + m * 0.37) % 1 - 0.5) * 34) ** 2) * (0.7 + 0.3 * m) for m in range(3)); v = min(v, 1.12); yy = 1610 - v * 150 * lv + 4 * math.sin(i * 0.9 + gt * 20); p.moveTo(x, yy) if i == 0 else p.lineTo(x, yy)
    c.drawPath(p, paint(YEL, 1, stroke=8)); PC(c, "SIGNALS ARE BACK", 1070, pop(t, 1.7), 50, y_=True)
@panel
def p_s_nobody(c, t, d, gt, S):
    _dark[0] = True; bg(c, PW, PH, gt, "deep"); pod(c, 290, 760, 640, gt, frosty=0.8, heat=0, ember=0.4); PT(c, "0", 640, 330, RED, pop(t, 0.3), 760); PT(c, "PEOPLE", 850, 92, WHITE, pop(t, 0.5), 760, 460); PT(c, "REVIVED", 950, 92, WHITE, pop(t, 0.6), 760, 460); hall(c, PW, PH, gt, 0.74); vapour(c, 540, 1430, 1000, gt, 0.9)
@panel
def p_s_big(c, t, d, gt, S):
    _dark[0] = True; bg(c, PW, PH, gt, "deep"); x = 720; q = ease(prog(t, 0.3, d)); body(c, x, 1780, 1330, 0, ember=0, colr=AMB, t=gt); body(c, x, 1764, 1290, 0, ember=0, colr="#8fd0de", t=gt, a=1 - 0.25 * q, out=False)
    embryo_ball(c, 230, 600, 42, gt); PC(c, "EASY", 710, pop(t, 0.2), 46, x=230); PC(c, "TOO BIG. FOR NOW.", 1010, pop(t, d * 0.4), 54, y_=True, x=540); PT(c, "FAST + EVEN?", 420, 88, WHITE, pop(t, 0.4), 330, 560)
@panel
def p_s_wake(c, t, d, gt, S):
    _dark[0] = False; bg(c, PW, PH, gt, "warm"); city27(c, PW, PH, gt, 1420, 0.6); hall(c, PW, PH, gt, 0.73); st = ease(prog(t, 0.7, 1.4)); pod(c, 330, 930, 800, gt, lid=ease(prog(t, 0, 0.7)), person=False); vapour(c, 400, 1370, 900, gt, 1 - st)
    body(c, lerp(330, 730, st), lerp(1250, 1470, st), lerp(640, 900, st), 1, t=gt, arms=(14, 150 + 9 * math.sin(gt * 6)) if t > 2.0 else (12, 12), wide=0.03 * abs(math.sin(t * 6)) * (st < 1)); PT(c, "2127", 430, 190, AMB_D, pop(t, 0.3), 330, 520); PT(c, "STILL YOU?", 1640, 130, WHITE, pop(t, d * 0.42))

# ---- hibernation: moonlit hill cut open to show a warm den
def hill(c, t, warm=1.0, spring=0.0, gy=590, glow=AMB, cav=(540, 860, 430, 235), seed=2):
    fill_bg(c, PW, 900, mix("#0a1230", "#7cc6ea", spring), mix("#4b6b9e", "#fdeec4", spring))
    if spring < 0.5: stars(c, PW, PH, t, 1 - spring, seed=21, density=0.8); aurora(c, PW, PH, t, 0.12, 1 - spring); moon(c, 880, 190, 70, a=1 - spring)
    else: sun(c, 860, 230, 80, t, spring, 0.8)
    rng = random.Random(seed)
    for L, cl in enumerate(("#5f82ab", "#2f5480")):
        for k in range(9): x = -30 + k * 140 + 60 * L; conifer(c, x, gy + 20 * L - 26 * math.sin(x / PW * 3.1), rng.uniform(170, 260) * (0.8 + 0.3 * L), mix(cl, ("#7fb38a", "#3f8558")[L], spring), snow=0.9 * (1 - spring))
    top = skia.Path(); top.moveTo(0, gy + 16); top.cubicTo(300, gy - 50, 700, gy - 40, PW, gy + 26); top.lineTo(PW, PH); top.lineTo(0, PH); top.close()
    c.save(); c.clipPath(top, doAntiAlias=True); c.drawRect(skia.Rect.MakeLTRB(0, gy - 60, PW, PH), paint(shader=lin(0, gy, 0, PH, [(0, "#6b4a33", 1), (0.5, "#3d281c", 1), (1, "#1c110c", 1)])))
    for k in range(38): 
        x, y, r_ = rng.uniform(0, PW), rng.uniform(gy + 110, PH), rng.uniform(14, 46); oval(c, x, y, r_, r_ * 0.65, rng.choice(["#8a7160", "#6b5648", "#53423a"]), 0.75); oval(c, x - r_ * 0.2, y - r_ * 0.2, r_ * 0.5, r_ * 0.25, WHITE, 0.12)
    for k in range(9):  # roots
        x = 60 + k * 125; p = skia.Path(); p.moveTo(x, gy + 40); p.cubicTo(x + 30, gy + 110, x - 40, gy + 160, x + rng.uniform(-50, 50), gy + rng.uniform(170, 260)); c.drawPath(p, paint("#a07a58", 0.7, stroke=8))
    crest = skia.Path(); crest.moveTo(-80, gy + 24); crest.lineTo(0, gy + 16); crest.cubicTo(300, gy - 50, 700, gy - 40, PW, gy + 26); crest.lineTo(PW + 80, gy + 34); c.drawPath(crest, paint(mix("#f4fbff", "#6cb35c", spring), 1, stroke=110)); c.restore()
    if cav:
        x, y, rx, ry = cav; tun = skia.Path(); tun.moveTo(x + rx * 0.55, y - ry * 0.3); tun.quadTo(x + rx * 1.05, y - ry * 0.8, x + rx * 0.98, gy + 8); c.drawPath(tun, paint("#24140f", 1, stroke=120)); oval(c, x, y, rx + 14, ry + 14, "#8a5f40"); oval(c, x, y, rx, ry, "#24140f")
        c.drawOval(skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry), paint(shader=rad(x, y + ry * 0.2, rx, [(0, glow, 0.75 * warm), (0.6, glow, 0.28 * warm), (1, glow, 0)])))
        for k in range(46):  # bedding
            r2 = random.Random(k); an = math.radians(r2.uniform(15, 165)); px, py = x + math.cos(an) * rx * 0.88, y + math.sin(an) * ry * 0.86; line(c, px - 34, py - r2.uniform(-10, 14), px + 34, py + r2.uniform(-10, 14), r2.choice(["#b98a48", "#8f6a35", "#d1a55f"]), 7)
    if spring < 0.5: snowfall(c, PW, PH, t, 60, 0.9 * (1 - spring), y1=gy)
def zzz(c, x, y, t, colr=WHITE, s=1.0):
    for k in range(3): u = (t * 0.4 + k / 3) % 1; T(c, "z", x + 70 * u * s + 12 * math.sin(u * 6), y - 150 * u * s, (44 + 44 * u) * s, colr, math.sin(u * math.pi))
def fur(c, pts, colr, L=16, w=5):
    for i, (x, y, an) in enumerate(pts): line(c, x, y, x + math.cos(an) * L, y + math.sin(an) * L, colr, w)
def bear_curl(c, x, y, s, t, a=1.0):
    """sleeping black bear, curled, head on its paws at the right. (x, y) = floor centre."""
    ol, f, f2, mz = "#0f0b0e", "#3a2f35", "#54444a", "#c08e5e"; br = 1 + 0.025 * math.sin(t * 1.5); o = 0.035
    with Layer(c, a):
        c.save(); c.translate(x, y); c.scale(s, s)
        b = skia.Path(); b.moveTo(-1.05, -0.05); b.cubicTo(-1.3, -0.55 * br, -0.85, -1.0 * br, -0.25, -1.02 * br); b.cubicTo(0.3, -1.04 * br, 0.7, -0.78 * br, 0.86, -0.38); b.cubicTo(0.9, -0.1, 0.5, 0.0, 0.0, 0.0); b.cubicTo(-0.5, 0.02, -0.95, 0.06, -1.05, -0.05); b.close()
        for w_ in (2 * o, 0): c.drawPath(b, paint(ol, 1, stroke=w_ or 0.001) if w_ else paint(shader=rad(-0.3, -0.95, 1.5, [(0, "#75626a", 1), (0.45, f, 1), (1, "#241c21", 1)])))
        rng = random.Random(2)
        for k in range(46):
            px, py = rng.uniform(-1.0, 0.7), rng.uniform(-0.92, -0.12)
            if b.contains(px, py) and b.contains(px + 0.08, py + 0.1): line(c, px, py, px + 0.05, py + 0.085, f2 if k % 2 else "#2a2126", 0.02, 0.9)
        p = skia.Path(); p.moveTo(-0.95, -0.1); p.cubicTo(-0.95, -0.62, -0.35, -0.68, -0.22, -0.2); c.drawPath(p, paint(ol, 0.75, stroke=0.03))  # haunch
        for px, w_ in ((-0.25, 0.34), (0.55, 0.42)):  # paws
            rrect(c, px - w_ - o, -0.17 - o, 2 * w_ + 2 * o, 0.2 + 2 * o, 0.1 + o, ol); rrect(c, px - w_, -0.17, 2 * w_, 0.2, 0.1, f)
            for j in range(4): line(c, px + w_ - 0.02 - 0.0, -0.13 + j * 0.043, px + w_ + 0.05, -0.12 + j * 0.043, "#d9c9b6", 0.02)
        for ex, ey in ((0.42, -0.78), (0.86, -0.80)): circle(c, ex, ey, 0.13 + o, ol); circle(c, ex, ey, 0.13, f); circle(c, ex, ey + 0.01, 0.07, "#7a5d60")
        oval(c, 0.66, -0.48, 0.37 + o, 0.34 + o, ol); c.drawOval(skia.Rect.MakeLTRB(0.29, -0.82, 1.03, -0.14), paint(shader=rad(0.55, -0.7, 0.75, [(0, "#6a5860", 1), (1, f, 1)])))
        oval(c, 0.86, -0.33, 0.26 + o, 0.17 + o, ol); oval(c, 0.86, -0.33, 0.26, 0.17, mz); oval(c, 1.05, -0.41, 0.085, 0.06, "#150e10"); circle(c, 1.03, -0.43, 0.018, WHITE, 0.8)
        p = skia.Path(); p.moveTo(1.04, -0.30); p.quadTo(0.92, -0.22, 0.78, -0.26); c.drawPath(p, paint(ol, 0.9, stroke=0.024))
        for ex in (0.56, 0.86): p = skia.Path(); p.moveTo(ex - 0.06, -0.55); p.quadTo(ex, -0.49, ex + 0.06, -0.55); c.drawPath(p, paint("#0a0608", 1, stroke=0.032)); 
        c.restore()
def bear_walk(c, x, y, s, t, a=1.0):
    ol, f, mz = "#0f0b0e", "#3a2f35", "#c08e5e"; o = 0.035
    with Layer(c, a):
        c.save(); c.translate(x, y); c.scale(s, s)
        def leg(px, ph, cl, back):
            sw = 0.16 * math.sin(t * 5 + ph); lift = 0.05 * max(0, math.cos(t * 5 + ph)); p = skia.Path(); p.moveTo(px, -0.55); p.quadTo(px + sw * 0.4 + (0.06 if back else -0.02), -0.3, px + sw, -0.07 - lift)
            c.drawPath(p, paint(ol, 1, stroke=0.24 + 2 * o)); c.drawPath(p, paint(cl, 1, stroke=0.24)); oval(c, px + sw + 0.06, -0.05 - lift, 0.17 + o, 0.075 + o, ol); oval(c, px + sw + 0.06, -0.05 - lift, 0.17, 0.075, cl)
        leg(-0.55, 2.6, "#2a2126", True); leg(0.5, 0.0, "#2a2126", False)
        b = skia.Path(); b.moveTo(-0.92, -0.62); b.cubicTo(-0.95, -1.05, -0.45, -1.12, 0.0, -1.03); b.cubicTo(0.3, -1.12, 0.62, -1.12, 0.8, -0.88); b.cubicTo(0.88, -0.6, 0.72, -0.36, 0.4, -0.36); b.cubicTo(0.0, -0.24, -0.5, -0.28, -0.72, -0.36); b.cubicTo(-0.88, -0.42, -0.92, -0.52, -0.92, -0.62); b.close()
        c.drawPath(b, paint(ol, 1, stroke=2 * o)); c.drawPath(b, paint(shader=lin(0, -1.1, 0, -0.3, [(0, "#6a5860", 1), (0.5, f, 1), (1, "#241c21", 1)])))
        leg(-0.66, 0.0, f, True); leg(0.42, 2.6, f, False); hy = -0.92 + 0.02 * math.sin(t * 5)
        for ex in (0.86, 1.08): circle(c, ex, hy - 0.27, 0.095 + o, ol); circle(c, ex, hy - 0.27, 0.095, f)
        oval(c, 0.98, hy, 0.28 + o, 0.26 + o, ol); oval(c, 0.98, hy, 0.28, 0.26, "#4a3c43"); oval(c, 1.22, hy + 0.07, 0.19 + o, 0.12 + o, ol); oval(c, 1.22, hy + 0.07, 0.19, 0.12, mz); oval(c, 1.38, hy + 0.01, 0.06, 0.045, "#150e10"); circle(c, 1.06, hy - 0.07, 0.032, "#0a0608"); circle(c, 1.07, hy - 0.08, 0.011, WHITE)
        c.restore()
def squirrel(c, x, y, s, t, a=1.0, cold=0.0):
    """arctic ground squirrel, curled into a ball, tail wrapped over."""
    ol = "#4a2c18"; f = mix("#c8893f", "#a9b7bb", cold * 0.35); br = 1 + 0.01 * math.sin(t)
    with Layer(c, a):
        c.save(); c.translate(x, y); c.scale(s, s * br); o = 0.035
        circle(c, 0, -0.72, 0.8 + o, ol); c.drawCircle(0, -0.72, 0.8, paint(shader=rad(-0.25, -1.15, 1.4, [(0, "#e8b56a", 1), (0.5, f, 1), (1, "#8a5a2c", 1)]))); rng = random.Random(5)
        for k in range(34): 
            an, r_ = rng.uniform(math.pi * 0.95, math.pi * 1.95), rng.uniform(0.2, 0.7); oval(c, math.cos(an) * r_, -0.72 + math.sin(an) * r_, 0.032, 0.022, "#fbe7bf", 0.9)
        oval(c, 0.42, -0.36, 0.36 + o, 0.29 + o, ol); oval(c, 0.42, -0.36, 0.36, 0.29, "#d99a4e"); circle(c, 0.28, -0.62, 0.085 + o, ol); circle(c, 0.28, -0.62, 0.085, "#b0713a"); oval(c, 0.62, -0.28, 0.17, 0.13, "#f6dcae"); oval(c, 0.77, -0.33, 0.045, 0.035, "#3a1c12")
        p = skia.Path(); p.moveTo(0.40, -0.44); p.quadTo(0.47, -0.38, 0.54, -0.43); c.drawPath(p, paint("#2a140a", 1, stroke=0.032))
        tl = skia.Path(); tl.moveTo(-0.72, -0.4); tl.cubicTo(-0.55, 0.05, 0.1, 0.08, 0.62, -0.04); c.drawPath(tl, paint(ol, 1, stroke=0.3 + 2 * o)); c.drawPath(tl, paint("#b87a38", 1, stroke=0.3)); c.drawPath(tl, paint("#6b3f1c", 0.8, stroke=0.1)); 
        for px in (0.18, 0.34): oval(c, px, -0.14, 0.09, 0.055, ol); oval(c, px, -0.14, 0.07, 0.038, "#f0c284")
        c.restore()
def drop_icon(c, x, y, r, colr="#3fa3cf"): p = skia.Path(); p.moveTo(x, y - r * 1.4); p.cubicTo(x + r * 1.5, y + r * 0.2, x + r * 0.9, y + r, x, y + r); p.cubicTo(x - r * 0.9, y + r, x - r * 1.5, y + r * 0.2, x, y - r * 1.4); c.drawPath(p, paint(colr)); c.drawPath(p, paint(INK, 1, stroke=5))

@panel
def p_w_you(c, t, d, gt, S):
    _dark[0] = True; z = 1 + 0.05 * t / d; c.save(); c.translate(540, 860); c.scale(z, z); c.translate(-540, -860); hill(c, gt); y = 1010; br = 1 + 0.03 * math.sin(gt * 2)
    rrect(c, 640, y - 90, 230, 90, 44, INK); rrect(c, 646, y - 84, 218, 78, 38, "#f4f7fb"); circle(c, 750, y - 140, 74, INK); circle(c, 750, y - 140, 67, "#f2b27a"); q = skia.Path(); q.addArc(skia.Rect.MakeLTRB(680, y - 210, 820, y - 70), 165, 160); q.close(); c.drawPath(q, paint("#5a3524"))
    b = skia.Path(); b.moveTo(190, y); b.cubicTo(180, y - 150, 260, y - 215 * br, 420, y - 200 * br); b.cubicTo(560, y - 260 * br, 690, y - 190 * br, 705, y - 60); b.quadTo(706, y, 660, y); b.close(); c.drawPath(b, paint(INK, 1, stroke=14)); c.drawPath(b, paint("#d8504f")); c.save(); c.clipPath(b, doAntiAlias=True); [line(c, 160 + k * 90, y + 20, 260 + k * 90, y - 280, "#f7d9c0", 16, 0.8) for k in range(7)]; c.restore()
    zzz(c, 770, y - 215, gt); c.restore(); cal(c, 540, 1590, 1.15, "WAKE ME IN", "APRIL" if t > d * 0.45 else "DEC", "", 1, 3 * math.sin(gt * 3))
@panel
def p_w_bear(c, t, d, gt, S):
    _dark[0] = True; hill(c, gt); bear_curl(c, 500, 1060, 330, gt); zzz(c, 830, 780, gt); q = prog(t, 0.2, d - 1.0)
    for k, m in enumerate(("NOV", "DEC", "JAN", "FEB", "MAR", "APR")): on = q * 6 > k; x = 125 + k * 166; rrect(c, x - 74, 395, 148, 92, 24, YEL if on else INK, 0.95); text(c, m, x, 441, 48, INK if on else WHITE, 1, w=900)
    for k in range(3):
        a = eback(pop(t, d * (0.42 + 0.16 * k))); x, y = 230 + k * 310, 1620
        if a <= 0.02: continue
        circle(c, x, y, 128 * a, "#fff7e6"); circle(c, x, y, 128 * a, INK, 1, stroke=7)
        if k == 0: berry(c, x, y - 4, 66)
        elif k == 1: drop_icon(c, x, y + 10, 52)
        else: rrect(c, x - 62, y - 50, 124, 100, 20, "#ffffff"); rrect(c, x - 62, y - 50, 124, 100, 20, INK, 1, stroke=6); oval(c, x - 62, y, 24, 50, "#e5ecef"); oval(c, x - 62, y, 24, 50, INK, 1, stroke=6); oval(c, x - 62, y, 9, 18, "#b98a48"); rrect(c, x + 22, y + 10, 40, 82, 6, "#ffffff"); rrect(c, x + 22, y + 10, 40, 82, 6, INK, 1, stroke=5)
        xmark(c, x, y, 78, pop(t, d * (0.46 + 0.16 * k)), RED)
@panel
def p_w_heart(c, t, d, gt, S):
    _dark[0] = True; hill(c, gt); bear_curl(c, 440, 1060, 300, gt); q = ease(prog(t, d * 0.42, 1.0)); v = lerp(55, 14, q); fr = lerp(5.8, 1.6, q); hb = 1 + 0.14 * max(0, math.sin(gt * fr)); c.save(); c.translate(850, 720); c.scale(hb, hb); p = skia.Path(); p.moveTo(0, 95); p.cubicTo(-190, -30, -95, -165, 0, -75); p.cubicTo(95, -165, 190, -30, 0, 95); c.drawPath(p, paint("#e23b46")); c.drawPath(p, paint(WHITE, 1, stroke=9)); c.restore()
    PT(c, f"{int(round(v))}", 465, 220, YEL if q > 0.5 else WHITE, 1, 390, 420); PT(c, "BEATS A MINUTE", 470, 54, WHITE, 1, 800, 420); rrect(c, 60, 1400, 960, 260, 36, INK, 0.95); ecg(c, 90, 1570, 900, 110, gt, 1, bpm=lerp(75, 26, q), gap=lerp(260, 800, q), colr="#ff6a6a", lw=10)
@panel
def p_w_energy(c, t, d, gt, S):
    _dark[0] = True; hill(c, gt); bear_curl(c, 440, 1060, 300, gt); q = 1 - 0.75 * ease(prog(t, 0.4, 1.3)); PT(c, "ENERGY USE", 430, 78, WHITE, 1, 540); x, y, w, h = 170, 1430, 700, 230; rrect(c, x, y, w, h, 40, INK, 0.95); rrect(c, x + w, y + 70, 36, 90, 14, WHITE); rrect(c, x, y, w, h, 40, WHITE, 1, stroke=12); rrect(c, x + 24, y + 24, max(60, (w - 48) * q), h - 48, 24, mix(YEL, MINT, 1 - q))
    PT(c, f"{int(round(100 * q))}%", 1545, 130, WHITE, 1, 540); PT(c, "≈25%", 640, 170, YEL, pop(t, 1.5), 810, 420); zzz(c, 790, 860, gt)
@panel
def p_w_muscle(c, t, d, gt, S):
    _dark[0] = False; bg(c, PW, PH, gt, "warm"); q = ease(prog(t, 0.6, d - 1.6)); PT(c, "MUSCLE AFTER WINTER", 425, 76, INK, pop(t, 0.1))
    for k, (x, lab, cl, k1) in enumerate(((290, "YOU", ROSE, 0.42), (790, "BEAR", MINT, 0.9))):
        v = lerp(1, k1, q); rrect(c, x - 110, 500, 220, 470, 50, WHITE, 0.85); hh = 430 * v; rrect(c, x - 90, 950 - hh, 180, hh, 40, cl); rrect(c, x - 110, 500, 220, 470, 50, INK, 1, stroke=8); PC(c, lab, 1050, 1, 52, x=x, y_=k == 1)
    note(c, "illustration, not data", 540, 1130, pop(t, 0.5), 38); body(c, 290, 1830, 480, 0.6, t=gt, ember=0); bear_walk(c, 710, 1800, 215, gt * 0.5)
@panel
def p_w_spring(c, t, d, gt, S):
    _dark[0] = False; hill(c, gt, spring=1, gy=1000, cav=None); x = lerp(180, 590, ease(prog(t, 0, d))); oval(c, 100, 985, 190, 130, "#24140f"); bear_walk(c, x, 1025, 300, gt)
    for k in range(18): rng = random.Random(k); fx, fy = rng.uniform(0, PW), rng.uniform(1010, 1050); line(c, fx, fy + 24, fx, fy - 26, "#3f8a48", 6); circle(c, fx, fy - 34, 15, rng.choice(["#fff3a6", "#ffb3cd", "#ffffff"])); circle(c, fx, fy - 34, 6, AMB)
    PT(c, "GOOD MORNING", 425, 92, INK, pop(t, 0.2))
@panel
def p_w_squirrel(c, t, d, gt, S):
    _dark[0] = True; hill(c, gt, warm=0.35, glow="#8fd0e8", seed=5); z = 1 + 0.06 * t / d; c.save(); c.translate(520, 1070); c.scale(z, z); squirrel(c, 0, 0, 270, gt, cold=0.4); c.restore(); [dendrite(c, x_, y_, 52, eout(prog(t, 0.4 + 0.2 * k, 1)), seed=k % 4 + 1, rot_=k * 20) for k, (x_, y_) in enumerate(((190, 860), (890, 900), (820, 720), (260, 720), (540, 655)))]; zzz(c, 760, 860, gt)
    PC(c, "ARCTIC GROUND SQUIRREL", 440, pop(t, 0.2), 50); 
    for k in range(4): dendrite(c, 150 + k * 260, 1600 + 60 * (k % 2), 105, eout(prog(t, 0.5 + 0.15 * k, 1)), seed=k + 1, rot_=gt * 7, a=0.55)
@panel
def p_w_minus(c, t, d, gt, S):
    _dark[0] = False; bg(c, PW, PH, gt); tv = lerp(37, -2.9, ease(prog(t, 0.2, 2.0))); x = 230; rrect(c, x - 60, 420, 120, 1180, 60, INK); rrect(c, x - 46, 434, 92, 1150, 46, WHITE); circle(c, x, 1610, 104, INK); circle(c, x, 1610, 90, "#3f8fd8" if tv < 0 else AMB); Y = lambda v: lerp(980, 470, v / 40); yt = Y(tv); rrect(c, x - 30, yt, 60, 1600 - yt, 28, "#3f8fd8" if tv < 0 else AMB)
    line(c, x - 90, Y(0), 1000, Y(0), RED, 8, dash=([26, 20], 0)); T(c, "WATER FREEZES: 0 °C", 660, Y(0) - 48, 50, RED, 1, 640); squirrel(c, 680, 850, 180, gt, cold=clamp(-tv / 3)); PT(c, f"{'−' if tv < -0.05 else ''}{abs(tv):.1f} °C", 1090, 130, TEAL_D, 1, 660, 700); PT(c, "NO ICE INSIDE", 435, 90, INK, pop(t, 2.0), 660, 740)
    PC(c, "BELOW FREEZING", 1560, pop(t, 2.2), 56, y_=True, x=690)
@panel
def p_w_mars(c, t, d, gt, S):
    _dark[0] = True; fill_bg(c, PW, PH, "#05060f", "#2a1420"); stars(c, PW, PH, gt, 1, seed=31, drift=(-14, 0)); r_ = 130 + 16 * t; mx, my = 830, 520; circle(c, mx, my, r_ * 1.25, "#ff8a5a", 0.25, blur=40); c.drawCircle(mx, my, r_, paint(shader=rad(mx - 50, my - 60, r_ * 1.6, [(0, "#ffb27a", 1), (0.5, "#d2603a", 1), (1, "#5a1f16", 1)]))); m = skia.Path(); m.addCircle(mx, my, r_); c.save(); c.clipPath(m, doAntiAlias=True); [oval(c, mx + dx * r_, my + dy * r_, rx * r_, ry * r_, "#9c3f28", 0.55) for dx, dy, rx, ry in ((-0.3, 0.1, 0.5, 0.12), (0.35, 0.35, 0.4, 0.1), (0.1, -0.4, 0.35, 0.09))]; oval(c, mx, my - r_ * 0.95, r_ * 0.4, r_ * 0.13, "#fff3ea"); c.restore()
    y = 900 + 12 * math.sin(gt * 1.4); c.save(); c.translate(470, y); c.rotate(-7); rrect(c, -440, -165, 850, 330, 165, INK); rrect(c, -430, -155, 830, 310, 155, "#dfe8ec"); rrect(c, -350, -110, 660, 220, 60, "#1d3246")
    for k in range(3):
        px = -240 + k * 215; rrect(c, px - 95, -70, 190, 140, 66, GLASS, 0.35); circle(c, px - 45, 8, 30, "#f2b27a"); rrect(c, px - 18, -22, 100, 60, 28, (AMB, TEAL, ROSE)[k]); rrect(c, px - 95, -70, 190, 140, 66, "#d9f4f8", 1, stroke=6)
    for s_ in (-1, 1): c.drawPath(poly([(-300, s_ * 150), (100, s_ * 150), (60, s_ * 300), (-260, s_ * 300)]), paint("#2f63a8")); [line(c, -280 + j * 75, s_ * 152, -265 + j * 70, s_ * 298, "#9fc4ea", 4) for j in range(6)]
    c.restore(); zzz(c, 330, 760, gt); PC(c, "A NAP ON THE WAY TO MARS?", 1560, pop(t, d * 0.45), 50, y_=True)
@panel
def p_w_end(c, t, d, gt, S):
    _dark[0] = True; bg(c, PW, PH, gt, "deep"); hall(c, PW, PH, gt, 0.73); f = ease(prog(t, d * 0.3, 1.4)); pod(c, 540, 890, 860, gt, frosty=f, heat=1 - f, ember=1 - 0.5 * f); vapour(c, 540, 1350, 1000, gt, 0.9); frost(c, PW, PH, 0.9, 0.3 + 0.7 * f, 8); PT(c, "NO HUMAN CAN. YET.", 420, 86, WHITE, vis(t, 0.1, d * 0.3)); PT(c, "FROZEN FOR 100 YEARS?", 420, 84, YEL, pop(t, d * 0.33)); y = 2027 + 100 * ease(prog(t, d * 0.35, 1.8)); PT(c, str(int(y)), 1610, 230, YEL, pop(t, d * 0.33))

def b12f_short(c, W, H, t, S):
    seq = S.opts["seq"]; n = len(seq); t1 = S.ls(0) + (S.dur - S.ls(0)) if n == 1 else None
    if n == 2 and S.n() == 2 and S.opts.get("cta") == 1: cut = [0.0, S.lt(0, 0.82)]   # payoff panel stays under the subscribe button
    else: cut = [S.dur * i / n for i in range(n)]
    cut.append(S.dur)
    for i, nm in enumerate(seq):
        t0, t1 = cut[i], cut[i + 1]
        if t < t0 or (i + 1 < n and t >= t1 + 0.32): continue
        with Layer(c, 1.0 if i == 0 else ease(prog(t, t0, 0.28))) as on:
            if on: PANELS[nm](c, t - t0, t1 - t0, t, S)
    if S.opts.get("hook"): sz = fit(S.opts["hook"], W * 0.9, 100, 900); text(c, S.opts["hook"], W / 2, 0.2 * H, sz, WHITE, eout(t / 0.25), w=900, stroke=16, stroke_col=INK); text(c, S.opts["hook"], W / 2, 0.2 * H, sz, WHITE, eout(t / 0.25), w=900)

SCENES = {k: v for k, v in list(globals().items()) if k.startswith("b12f_") and callable(v)}
