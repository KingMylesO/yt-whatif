"""Batch 12 scenes: What If You Lived in the Clouds of Venus? (+ teaser and "A Day Longer Than a Year" Shorts).

Look "cloud home": sulphur-gold cloud decks with parallax under a cream sky that changes with ALTITUDE (burnt orange at the
ground, gold at 50 km, cream at 56 km, blue-black above), umber chips, and AQUA for everything human (the home's breathable air).
Motif: the ALTITUDE RULER (0-70 km, right edge) and the floating HOME (a glass lens full of ordinary air, with a street inside).
short_b12_longday has its own indigo/coral half-day, half-night look.
Panels are written one per narration line: fn(c, t, L) on a virtual 1920x1080 stage (Shorts: a native 1080x680 box from 0.225H),
where L(f) is the time at fraction f of that line.
"""
from common2 import *
import scenes_b3_kit as kit
import numpy as np
import geo

VW, VH = 1920, 1080
CREAM = "#fff1cf"; GOLDV = "#f2c14e"; AMB = "#e09a2b"; UMBER = "#3a1c0c"; DEEP = "#1e0d06"; AQUA = "#6fe3dc"; AQUA_D = "#17808a"
HOT = "#ff5a2c"; NAVY = "#0b1030"; INDIGO = "#15113a"; CORAL = "#ff7d5c"; LEAD = "#9aa3b2"; GREEN = "#5fc27a"
PAL = dict(accent=GOLDV, chip=UMBER, title2=ACCENT)
LIN = skia.SamplingOptions(skia.FilterMode.kLinear)
_ST = dict(w=VW, bg=UMBER)

def buf(W, H, opaque=False):
    """offscreen surface in the renderer's own pixel format, so cached images blit without conversion"""
    return skia.Surface.MakeRaster(skia.ImageInfo.Make(int(W), int(H), skia.kRGBA_8888_ColorType, skia.kOpaque_AlphaType if opaque else skia.kPremul_AlphaType))

# ------------------------------------------------------------------ text
def C(c, s, x, y, p, size=34, maxw=1500, **kw):
    if p <= 0: return
    w_ = _ST["w"]; maxw = min(maxw, w_ - 60)
    kw.setdefault("bg", _ST["bg"]); kw.setdefault("a", 0.92)
    def width(sz):
        f = sz * 1.15; return tw(s, f, 700, "Inter") + 2 * f * 0.62 + (f * 0.9 if kw.get("dot") else 0)
    while width(size) > maxw and size > 12: size *= 0.96
    wd = width(size); al = kw.get("align", "c")
    left = x - wd / 2 if al == "c" else (x if al == "l" else x - wd)
    x += max(0, 24 - left) - max(0, left + wd - (w_ - 24))
    chip(c, s, x, y, p, size, **kw)

def CA(c, s, x, y, p, size=40, colr=AQUA, **kw): C(c, s, x, y, p, size, bg=colr, fg="#0b1f2a", **{"a": 1, **kw})
def RM(c, x, y, p, size=30, s="OUR ROUGH MATH"): C(c, s, x, y, p, size, dot=AQUA)
def ILL(c, x, y, p, s="ILLUSTRATION", size=30): C(c, s, x, y, p, size, a=0.75)

def T(c, s, x, y, size, colr="#ffffff", a=1.0, maxw=1500, stroke=None, w=900, align="c", stroke_col=DEEP):
    if a <= 0.003: return
    sz = fit(s, maxw, size, w)
    text(c, s, x, y, sz, colr, clamp(a), w=w, align=align, shadow=8, stroke=sz * 0.12 if stroke is None else stroke, stroke_col=stroke_col)

def pop(t, t0, d=0.45): return vis(t, t0, d=d)
def subp(t, a, b=None): return phase(t, a, b, 0.45)

# ------------------------------------------------------------------ sky and cloud decks
_SK = [(0, "#7a3410", "#d0702a"), (20, "#a3501a", "#c87430"), (40, "#cf8230", "#dc9a45"), (50, "#eab95c", "#f0c878"),
       (56, "#f3cf86", "#fbe9bd"), (62, "#6fa3c4", "#fbe8bc"), (70, "#0d1b40", "#e9cf95")]
def sky_cols(alt, night=0.0):
    alt = clamp(alt, 0, 70)
    for k in range(len(_SK) - 1):
        a, b = _SK[k], _SK[k + 1]
        if alt <= b[0]:
            q = (alt - a[0]) / (b[0] - a[0]); top, bot = mix(a[1], b[1], q), mix(a[2], b[2], q); break
    night = night ** 0.45; return mix(top, "#0a0a22", night * 0.95), mix(bot, "#33264a", night * 0.94)

SETS = {"gold": [("#fff6dc", "#f8dfa2", "#e3b465"), ("#fff0c6", "#efc877", "#cb9143"), ("#ffe4a4", "#dba34b", "#9c5f26")],
        "deep": [("#f3bd70", "#d68b3c", "#a4581f"), ("#e5a04c", "#bb6a28", "#7d3c14"), ("#cc7f34", "#8f4a1a", "#4f230c")],
        "night": [("#8f84b4", "#594e80", "#352c58"), ("#6f6496", "#413764", "#241c42"), ("#4d4372", "#2c2349", "#150f2a")]}
@lru_cache(maxsize=24)
def strip(seed, light, base, shade, W=2400, H=740):
    surf = buf(W, H); c = surf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
    rng = random.Random(seed); p1, p2 = rng.random() * 6.28, rng.random() * 6.28; pf = []
    for k in range(96):
        x = rng.random() * W; row = k / 96
        top = 262 + 62 * math.sin(2 * math.pi * x / W * 2 + p1) + 38 * math.sin(2 * math.pi * x / W * 5 + p2)
        pf.append((top + row * 260 + rng.uniform(-26, 26), x, rng.uniform(55, 125) * (0.8 + 0.7 * row)))
    pf.sort()
    c.drawRect(skia.Rect.MakeLTRB(0, 490, W, H), paint(shader=lin(0, 470, 0, H, [(0, base, 1), (1, shade, 1)])))
    for y, x, r in pf:
        for ox in (-W, 0, W):
            if -r < x + ox < W + r:
                X = x + ox
                c.drawCircle(X, y, r, paint(shader=rad(X - r * 0.35, y - r * 0.55, r * 1.65, [(0, light, 1), (0.5, base, 1), (1, shade, 1)])))
    c.drawRect(skia.Rect.MakeLTRB(0, 420, W, H), paint(shader=lin(0, 420, 0, H, [(0, shade, 0), (1, shade, 0.95)])))
    return surf.makeImageSnapshot()

@lru_cache(maxsize=6)
def wisp_img(seed, colr, W=2400, H=520):
    surf = buf(W, H); c = surf.getCanvas(); c.clear(skia.ColorTRANSPARENT); rng = random.Random(seed)
    for _ in range(46):
        x, y, rx, ry, a = rng.random() * W, rng.uniform(50, H - 50), rng.uniform(140, 460), rng.uniform(8, 30), rng.uniform(0.12, 0.4)
        for ox in (-W, 0, W): oval(c, x + ox, y, rx, ry, colr, a, blur=16)
    return surf.makeImageSnapshot()

_SC = {}
def tile(c, img, W, y, k, off, a=1.0):
    """tile img across W at whole pixels (fast blits); images are pre-scaled once per scale k"""
    if a <= 0.01: return
    if abs(k - 1) > 0.001:
        key = (img.uniqueID(), round(k, 3))
        if key not in _SC:
            s = buf(int(img.width() * k), int(img.height() * k)); cc = s.getCanvas(); cc.clear(skia.ColorTRANSPARENT); cc.scale(s.width() / img.width(), s.height() / img.height()); cc.drawImage(img, 0, 0, LIN); _SC[key] = s.makeImageSnapshot()
        img = _SC[key]
    iw = img.width(); x = -(int(round(off)) % iw); p = skia.Paint(); p.setAlphaf(clamp(a))
    while x < W: c.drawImage(img, x, int(round(y)), skia.SamplingOptions(), p); x += iw

def glow(c, x, y, r, colr, a, r0=0.0):
    """soft halo without a blur filter: colr at strength a from r0*r out to 0 at r"""
    if a <= 0.003 or r < 1: return
    c.drawCircle(x, y, r, paint(shader=rad(x, y, r, [(0, colr, a), (r0, colr, a), (r0 + (1 - r0) * 0.45, colr, a * 0.38), (1, colr, 0)])))

def decks(c, W, H, t, alt=56, night=0.0, ys=(0.58, 0.70, 0.84), speed=1.0, a=1.0, dy=0.0):
    k = H / 1080 * (0.8 if H > W else 1.0); dp = clamp((50 - alt) / 14)
    for i, yf in enumerate(ys):
        j = min(2, i + (3 - len(ys)) if len(ys) < 3 else i); off = round(t * 30) * max(1, round((1 + i) * speed)) + i * 700; y = yf * H - 212 * k + dy * (0.6 + 0.4 * i)
        if y > H + 20: continue
        nx = (ys[i + 1] - yf) * H + 500 * k + dy * 0.4 if i + 1 < len(ys) and a > 0.99 else H
        c.save(); c.clipRect(skia.Rect.MakeLTRB(0, max(0, int(y)), W, min(H, int(y + nx) + 2)))
        if dp < 0.99 and night < 0.99: tile(c, strip(40 + i, *SETS["gold"][j]), W, y, k, off, a)
        yb = y + 738 * k
        if yb < H: rect(c, 0, yb, W, H - yb, mix(mix(SETS["gold"][j][2], SETS["deep"][j][2], dp), SETS["night"][j][2], night), a)
        if dp > 0.01 and night < 0.99: tile(c, strip(40 + i, *SETS["deep"][j]), W, y, k, off, a * dp)
        if night > 0.01: tile(c, strip(40 + i, *SETS["night"][j]), W, y, k, off, a * night)
        c.restore()

def vsun(c, x, y, r, a=1.0, colr="#fffbe9"):
    if a <= 0: return
    glow(c, x, y, r * 4.6, "#fff6d6", 0.75 * a, 0.18); circle(c, x, y, r, colr, 0.95 * a)

@lru_cache(maxsize=8)
def sky_img(W, H, alt, night):
    s = buf(W, H, True); top, bot = sky_cols(alt, night); fill_bg(s.getCanvas(), W, H, top, bot); return s.makeImageSnapshot()

def vsky(c, W, H, t, alt=56, night=0.0, sun=None, speed=1.0, ys=(0.58, 0.70, 0.84), deck=1.0, dy=0.0, wisps=0.8):
    c.drawImage(sky_img(int(W), int(H), round(alt, 2), round(night, 2)), 0, 0); k = H / 1080
    sa = max(night, clamp((alt - 63) / 6))
    if sa > 0.02: stars(c, W, int(H), t, sa * 0.8, seed=121)
    if sun: vsun(c, sun[0], sun[1], sun[2], (sun[3] if len(sun) > 3 else 1.0))
    if wisps: tile(c, wisp_img(5, "#ffffff" if night < 0.5 else "#a99fd0"), W, 0.03 * H, k, t * 9 * speed, wisps * (1 - 0.5 * night));
    if deck > 0: decks(c, W, H, t, alt, night, ys, speed, deck, dy)

# ------------------------------------------------------------------ the surface
@lru_cache(maxsize=3)
def surf_img(W, H, hz=0.6):
    s = buf(W, H, True); c = s.getCanvas(); rng = random.Random(61); y0 = hz * H
    fill_bg(c, W, H, "#6d2c0c", "#6d2c0c")
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, y0), paint(shader=lin(0, 0, 0, y0, [(0, "#8a3a10", 1), (0.6, "#c96a22", 1), (1, "#f0a548", 1)])))
    hills(c, W, y0 - 20, 60, "#b4581f", 71, H=H); hills(c, W, y0 + 4, 42, "#8a3d15", 72, H=H)
    for vx, vh in ((0.2, 190), (0.78, 250)):
        x = vx * W; c.drawPath(poly([(x - vh * 2.1, y0 + 20), (x - vh * 0.22, y0 - vh), (x + vh * 0.2, y0 - vh), (x + vh * 2.3, y0 + 20)]), paint(shader=lin(0, y0 - vh, 0, y0 + 20, [(0, "#8f4218", 1), (1, "#a5521f", 1)])))
    c.drawRect(skia.Rect.MakeLTRB(0, y0 + 10, W, H), paint(shader=lin(0, y0, 0, H, [(0, "#8a4219", 1), (1, "#2c1107", 1)])))
    for k in range(70):  # flat, broken slabs
        q = (k / 70) ** 1.5; y = y0 + 24 + q * (H - y0); w = lerp(40, 260, q) * rng.uniform(0.7, 1.4); h = w * rng.uniform(0.12, 0.2); x = rng.random() * W
        pts = [(x - w / 2, y), (x - w * 0.3, y - h), (x + w * 0.28, y - h * rng.uniform(0.8, 1.2)), (x + w / 2, y - h * 0.1), (x + w * 0.2, y + h * 0.7), (x - w * 0.25, y + h * 0.6)]
        c.drawPath(poly([(a, b + h * 0.25) for a, b in pts]), paint("#1e0b04", 0.5)); c.drawPath(poly(pts), paint(mix("#a55a26", "#5a280f", q * 0.7 + rng.random() * 0.25)))
        line(c, x - w * 0.3, y - h, x + w * 0.28, y - h, "#e59a50", 2 + 2 * q, 0.5)
    return s.makeImageSnapshot()

def surface(c, W, H, t, hz=0.6, glow=1.0):
    c.drawImage(surf_img(W, H, hz), 0, 0)
    tile(c, wisp_img(6, "#ffcf8a"), W, 0.02 * H, H / 1080, t * 22, 0.55)
    for k in range(6):  # heat shimmer
        y = hz * H + 6 + k * 13; p = skia.Path(); p.moveTo(0, y)
        for i in range(1, 25): p.lineTo(W * i / 24, y + 5 * math.sin(i * 1.3 + t * 5 + k))
        c.drawPath(p, paint("#ffd79a", 0.14, stroke=5))
    c.drawRect(skia.Rect.MakeLTRB(0, 0.75 * H, W, H), paint(shader=lin(0, 0.75 * H, 0, H, [(0, "#ff5a1f", 0), (1, "#ff5a1f", 0.13 + 0.05 * math.sin(t * 1.7))])))

# ------------------------------------------------------------------ props
def fig(c, x, y, h, pose="stand", t=0.0, a=1.0, flip=1, suit=True, rot=0.0, bag=False):
    """you: cream acid-proof suit with aqua trim and visor (suit=True) or aqua jumper indoors. feet at (x, y)."""
    if a <= 0: return
    with Layer(c, a):
        c.save(); c.translate(x, y); c.rotate(rot); c.scale(flip * h / 100, h / 100); s = math.sin(t * 2.2)
        body, trim, limb = ("#fff6e2", AQUA, "#e9dcc0") if suit else ("#2fa9ad", "#1c7f88", "#26345e")
        legs = {"float": [(-6, -36, -15, -5), (6, -36, 15, -9)], "sit": [(-4, -34, 14, -30), (14, -30, 15, -4)], "walk": [(-3, -36, -12 * s, -2), (3, -36, 12 * s, -2)]}.get(pose, [(-6, -36, -8, -2), (6, -36, 8, -2)])
        arms = {"wave": [(-13, -70, -21, -40), (13, -70, 26, -98 + 5 * math.sin(t * 7))], "point": [(-13, -70, -20, -40), (13, -70, 42, -80)],
                "wipe": [(-13, -70, -18, -42), (13, -70, 36 + 7 * math.sin(t * 6), -88 + 5 * math.cos(t * 6))], "float": [(-13, -70, -36, -88 + 5 * s), (13, -70, 36, -86 - 5 * s)],
                "hold": [(-10, -66, 14, -58), (13, -68, 26, -58)], "up": [(-13, -70, -24, -104), (13, -70, 24, -104)]}.get(pose, [(-13, -70, -19, -38), (13, -70, 19, -38)])
        for x0, y0, x1, y1 in legs: line(c, x0, y0, x1, y1, limb, 12); oval(c, x1 + 3, y1, 9, 5, "#5a3a22" if suit else "#ffffff")
        if suit: rrect(c, -23, -78, 14, 32, 5, "#c9b184"); line(c, -16, -78, -9, -90, trim, 3)
        rrect(c, -15, -78, 30, 46, 11, body);
        if suit: rect(c, -15, -54, 30, 5, trim)
        for x0, y0, x1, y1 in arms: line(c, x0, y0, x1, y1, body, 10); circle(c, x1, y1, 5.5, AQUA_D if suit else "#8a5a3c")
        if suit:
            circle(c, 0, -91, 15.5, body); c.drawOval(skia.Rect.MakeLTRB(-5, -101, 14, -82), paint(shader=lin(0, -101, 0, -82, [(0, "#2a7f92", 1), (1, "#0d3a4a", 1)]))); circle(c, 7, -96, 2.6, "#ffffff", 0.85)
        else:
            circle(c, 0, -91, 13, "#8a5a3c"); p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(-14, -106, 14, -80), 165, 200); p.close(); c.drawPath(p, paint("#1d1420")); circle(c, 6, -90, 1.7, "#1d1420"); circle(c, 11, -90, 1.4, "#1d1420")
        if bag: rrect(c, 14, -40, 30, 24, 4, "#c8553d"); rrect(c, 24, -46, 10, 8, 3, "#7a2f20", stroke=2.5)
        c.restore()

def _home(c, x, y, s, night, hole):
    """the floating home: a lens of glass filled with ordinary air, with a little street on the deck. s = half width."""
    rx, ry = s, 0.62 * s; yd = y + 0.17 * s
    if True:
        E = skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry); el = skia.Path(); el.addOval(E)
        for sg in (-1, 1): line(c, x + sg * s * 0.8, y + 0.28 * s, x + sg * s * 0.98, y + 0.34 * s, "#8a6a44", s * 0.03); rrect(c, x + sg * s * 0.98 - s * 0.05, y + 0.305 * s, s * 0.1, s * 0.07, s * 0.03, "#f3e2bd")
        c.save(); c.clipPath(el, doAntiAlias=True)
        c.drawRect(E, paint(shader=lin(0, y - ry, 0, yd, [(0, mix("#6fd0e0", "#121740", night), 1), (1, mix("#eafbf4", "#4b4270", night), 1)])))
        gr = mix("#6fc06a", "#1f3a44", night * 0.85)
        oval(c, x - 0.45 * s, yd + 0.02 * s, 0.5 * s, 0.09 * s, gr); oval(c, x + 0.5 * s, yd + 0.02 * s, 0.45 * s, 0.07 * s, mix(gr, "#000000", 0.12))
        cols = ["#ff8a65", "#fff3dc", "#4aa8b0", "#f2c14e", "#e2694f", "#fffaf0"]
        for k, (dx, w, h) in enumerate([(-0.62, 0.13, 0.17), (-0.44, 0.11, 0.26), (-0.3, 0.13, 0.19), (0.08, 0.13, 0.36), (0.23, 0.12, 0.24), (0.38, 0.13, 0.17)]):
            wc = mix(cols[k], "#1a1838", 0.6 * night); X = x + dx * s
            rect(c, X, yd - h * s, w * s, h * s, wc)
            if k in (0, 2, 5): c.drawPath(poly([(X - 0.015 * s, yd - h * s), (X + w * s / 2, yd - (h + 0.07) * s), (X + (w + 0.015) * s, yd - h * s)]), paint(mix("#9a4a34", "#1a1838", 0.6 * night)))
            ww = w * s * 0.2
            for r in range(max(1, int(h / 0.085))):
                for q in (0.2, 0.6): rect(c, X + q * w * s, yd - h * s + (0.035 + r * 0.08) * s, ww, 0.036 * s, mix("#2d5a70", "#ffd97a", night))
        for dx, h in ((-0.76, 0.13), (-0.12, 0.17), (-0.03, 0.12), (0.58, 0.15), (0.7, 0.11), (0.79, 0.08)): tree(c, x + dx * s, yd, h * s, mix("#2e9e5b", "#153040", night * 0.8))
        for k in (0.36, 0.72): c.drawOval(skia.Rect.MakeLTRB(x - rx * k, y - ry, x + rx * k, y + ry), paint("#ffffff", 0.28, stroke=max(1.2, s * 0.008)))
        c.save(); c.clipRect(skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y - 0.44 * s))  # solar crown
        c.drawRect(E, paint("#1d3f78", 0.95));
        for k in range(-7, 8): line(c, x + k * s * 0.11, y - ry, x + k * s * 0.13, y - 0.44 * s, "#8fc0ff", max(1, s * 0.006), 0.6)
        line(c, x - s, y - 0.53 * s, x + s, y - 0.53 * s, "#8fc0ff", max(1, s * 0.006), 0.6); c.restore()
        c.drawRect(skia.Rect.MakeLTRB(x - rx, yd, x + rx, y + ry), paint(shader=lin(0, yd, 0, y + ry, [(0, mix("#fff4d8", "#6a6088", night), 1), (0.5, mix("#dcb878", "#463c66", night), 1), (1, mix("#96652f", "#241c42", night), 1)])))
        for k in range(-5, 6): circle(c, x + k * 0.145 * s, y + 0.29 * s, 0.024 * s, mix("#35606c", "#ffd97a", max(night, 0.25)))
        line(c, x - rx, y + 0.38 * s, x + rx, y + 0.38 * s, "#8a5a2a", max(1, s * 0.008), 0.5)
        c.restore()
        wd = rx * 0.965; rrect(c, x - wd, yd - 0.012 * s, 2 * wd, 0.045 * s, 0.022 * s, "#fffaf0"); rrect(c, x - wd, yd + 0.016 * s, 2 * wd, 0.017 * s, 0.008 * s, AQUA)
        c.drawOval(E, paint("#ffffff", 0.75, stroke=max(1.5, s * 0.014)))
        hp = skia.Path(); hp.addArc(skia.Rect.MakeLTRB(x - rx * 0.9, y - ry * 0.86, x + rx * 0.9, y + ry * 0.86), 200, 42); c.drawPath(hp, paint("#ffffff", 0.6, stroke=max(2, s * 0.028)))
        if hole:
            hx, hy = x + 0.7 * s, y - 0.26 * s; circle(c, hx, hy, 0.055 * s, "#2a1208")
            for k in range(6): an = k * 1.05; line(c, hx, hy, hx + math.cos(an) * 0.11 * s, hy + math.sin(an) * 0.11 * s, "#ffffff", max(1.5, s * 0.01), 0.9)


_HM = {}
def home(c, x, y, s, t, night=0.0, a=1.0, bob=1.0, hole=False):
    """the floating home (see _home); the still part is cached once the size and light settle"""
    if a <= 0 or s < 4: return
    y += math.sin(t * 0.9) * 0.022 * s * bob
    with Layer(c, a):
        glow(c, x, y, s * 1.22, "#fff3c0" if night > 0.4 else "#e8fffa", 0.55, 0.55); key = (round(s, 2), round(night, 3), hole)
        if key not in _HM and key[1] in (0.0, 1.0):
            if len(_HM) > 40: _HM.clear()
            su = buf(int(2.3 * s), int(1.4 * s)); cc = su.getCanvas(); cc.clear(skia.ColorTRANSPARENT); _home(cc, 1.15 * s, 0.7 * s, s, night, hole); _HM[key] = su.makeImageSnapshot()
        if key in _HM: c.drawImage(_HM[key], x - 1.15 * s, y - 0.7 * s, LIN)
        else: _home(c, x, y, s, night, hole)
        for k in range(3): q = (k * 0.7 + t * 0.02) % 2.2 - 1.1; cloud(c, x + q * 0.72 * s, y - (0.36 - 0.07 * k) * s, 0.085 * s, "#ffffff", 0.6 * (1 - 0.75 * night) * clamp((1 - abs(q)) * 4))
        for k in range(3): human(c, x + (-0.18 + 0.14 * k + 0.03 * math.sin(t * 0.5 + k * 2)) * s, y + 0.17 * s, 0.075 * s, ["#c8553d", "#26345e", "#7a4dff"][k])
        for sg in (-1, 1): oval(c, x + sg * s * 1.04, y + 0.34 * s, s * 0.012 + 1, s * 0.13 * abs(math.sin(t * 13)) + 1, "#ffffff", 0.7)

def lander(c, x, y, s, a=1.0):
    """generic 1980s-style lander: toothed ring, legs, sphere, drum and disc brake. y = ground."""
    if a <= 0: return
    with Layer(c, a):
        oval(c, x, y, s * 0.72, s * 0.09, "#160803", 0.55)
        for k in range(9): q = -0.6 + 0.15 * k; c.drawPath(poly([(x + q * s - 0.04 * s, y - 0.06 * s), (x + q * s + 0.04 * s, y - 0.06 * s), (x + q * s, y + 0.03 * s)]), paint("#6f6a66"))
        rrect(c, x - 0.62 * s, y - 0.17 * s, 1.24 * s, 0.13 * s, 0.06 * s, "#b8b2a8"); rrect(c, x - 0.62 * s, y - 0.17 * s, 1.24 * s, 0.045 * s, 0.02 * s, "#efe8da", 0.8)
        for q in (-0.42, -0.2, 0.2, 0.42): line(c, x + q * s, y - 0.16 * s, x + q * 0.6 * s, y - 0.42 * s, "#8f887c", 0.035 * s)
        c.drawCircle(x, y - 0.55 * s, 0.29 * s, paint(shader=rad(x - 0.1 * s, y - 0.68 * s, 0.5 * s, [(0, "#fbf3e2", 1), (0.6, "#bfa987", 1), (1, "#6f5238", 1)])))
        circle(c, x - 0.12 * s, y - 0.5 * s, 0.05 * s, "#17252e"); circle(c, x + 0.13 * s, y - 0.5 * s, 0.05 * s, "#17252e")
        rrect(c, x - 0.14 * s, y - 1.1 * s, 0.28 * s, 0.33 * s, 0.03 * s, "#cfc4ae"); rrect(c, x - 0.42 * s, y - 0.93 * s, 0.84 * s, 0.07 * s, 0.03 * s, "#e8dfcc")
        for k in range(3): line(c, x + (-0.09 + 0.09 * k) * s, y - 1.1 * s, x + (-0.09 + 0.09 * k) * s, y - 0.8 * s, "#8f887c", 0.012 * s)

def vega(c, x, y, r, t, a=1.0, inflate=1.0, tl=2.6):
    if a <= 0: return
    with Layer(c, a):
        c.save(); c.translate(x, y); c.rotate(3 * math.sin(t * 1.1)); R = r * lerp(0.35, 1, inflate)
        line(c, 0, R, 0, R + r * tl, "#4a2a14", max(2, r * 0.03))
        for k, (w, h) in enumerate(((0.24, 0.3), (0.32, 0.36), (0.26, 0.42))): rrect(c, -w * r / 2, R + r * tl + k * 0.4 * r, w * r, h * r, 0.05 * r, ["#fff6e2", "#c9d2d8", "#fff6e2"][k])
        c.drawOval(skia.Rect.MakeLTRB(-R * lerp(0.7, 1, inflate), -R, R * lerp(0.7, 1, inflate), R), paint(shader=rad(-0.35 * R, -0.4 * R, 1.7 * R, [(0, "#ffffff", 1), (0.6, "#e9e4da", 1), (1, "#a79c8c", 1)])))
        for k in (0.35, 0.75): c.drawOval(skia.Rect.MakeLTRB(-R * k, -R, R * k, R), paint("#a79c8c", 0.6, stroke=max(1.2, r * 0.015)))
        c.restore()

def airship(c, x, y, L, t, a=1.0, line_=False):
    """airship concept: solar-topped envelope with a slung cabin. L = full length"""
    if a <= 0: return
    h = 0.13 * L
    with Layer(c, a):
        for sg in (-1, 1): c.drawPath(poly([(x - 0.36 * L, y), (x - 0.52 * L, y + sg * 0.15 * L), (x - 0.45 * L, y + sg * 0.15 * L), (x - 0.27 * L, y + sg * 0.05 * L)]), paint(AQUA_D))
        E = skia.Rect.MakeLTRB(x - L / 2, y - h, x + L / 2, y + h); el = skia.Path(); el.addOval(E)
        c.save(); c.clipPath(el, doAntiAlias=True)
        c.drawRect(E, paint(shader=lin(0, y - h, 0, y + h, [(0, "#fffaf0", 1), (0.6, "#e6d3ab", 1), (1, "#a27c48", 1)])))
        c.drawRect(skia.Rect.MakeLTRB(x - 0.36 * L, y - h, x + 0.36 * L, y - 0.38 * h), paint("#1d3f78"))
        for k in range(-9, 10): line(c, x + k * 0.04 * L, y - h, x + k * 0.04 * L, y - 0.38 * h, "#8fc0ff", max(1, L * 0.002), 0.7)
        c.restore(); c.drawOval(E, paint("#ffffff", 0.7, stroke=max(1.5, L * 0.003)))
        for q in (-0.12, 0.12): line(c, x + q * L, y + 0.9 * h, x + q * 0.7 * L, y + 1.25 * h, "#6a4a2a", L * 0.004)
        rrect(c, x - 0.12 * L, y + 1.15 * h, 0.24 * L, 0.32 * h, 0.12 * h, "#fff6e2")
        for k in range(5): circle(c, x + (-0.08 + 0.04 * k) * L, y + 1.3 * h, 0.05 * h, "#17606c")
        for sg in (-1, 1): oval(c, x + sg * 0.135 * L, y + 1.3 * h, L * 0.003 + 1, 0.22 * h * abs(math.sin(t * 14)) + 1, "#ffffff", 0.85)

def rocket(c, x, y, h, t, fire=0.0, a=1.0, rot=0.0):
    if a <= 0: return
    with Layer(c, a):
        c.save(); c.translate(x, y); c.rotate(rot); w = 0.2 * h
        if fire > 0: flame_dn(c, 0, 0, h * 0.5 * fire, t)
        for sg in (-1, 1): c.drawPath(poly([(sg * w * 0.45, -0.22 * h), (sg * w * 1.0, 0.02 * h), (sg * w * 0.4, -0.02 * h)]), paint(CORAL))
        rrect(c, -w / 2, -0.78 * h, w, 0.78 * h, w * 0.18, "#fff6e2"); p = skia.Path(); p.moveTo(-w / 2, -0.74 * h); p.quadTo(-w * 0.4, -0.95 * h, 0, -h); p.quadTo(w * 0.4, -0.95 * h, w / 2, -0.74 * h); p.close(); c.drawPath(p, paint(CORAL))
        rect(c, -w / 2, -0.3 * h, w, 0.05 * h, AQUA_D); circle(c, 0, -0.6 * h, w * 0.2, "#17606c"); c.restore()

def flame_dn(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(1, -1); flame(c, 0, 0, s, t); c.restore()

@lru_cache(maxsize=3)
def vtex(kind):
    Wt, Ht = 1024, 512; lon = np.linspace(0, 2 * np.pi, Wt, endpoint=False)[None, :]; lat = np.linspace(np.pi / 2, -np.pi / 2, Ht)[:, None]
    rng = np.random.RandomState(3 if kind == "cloud" else 8)
    def noise(shift, nmax, k):
        v = np.zeros((Ht, Wt))
        for _ in range(k):
            n = rng.randint(1, nmax); m = rng.uniform(1.5, 9); v += np.sin(n * (lon + shift * np.abs(lat) ** 1.25) + m * lat + rng.uniform(0, 6.28)) / (n ** 0.65)
        return (v - v.min()) / (v.max() - v.min())
    def cmap(v, stops):
        xs = [s[0] for s in stops]; return np.stack([np.interp(v, xs, [rgb(s[1])[i] for s in stops]) for i in range(3)], -1)
    if kind == "cloud":
        v = 0.6 * noise(1.5, 7, 16) + 0.4 * noise(2.4, 16, 20)
        return cmap(v, [(0.2, "#b06a26"), (0.4, "#dba04a"), (0.55, "#f3cf88"), (0.75, "#fff0cb")]).astype(np.float32)
    v = 0.65 * noise(0.2, 6, 14) + 0.35 * noise(0.0, 18, 18); im = cmap(v, [(0.2, "#0e4f96"), (0.5, "#1f7fcf"), (0.56, "#3aa0d8"), (0.565, "#c9b27a"), (0.62, "#5aa75f"), (0.8, "#8a7a4a")])
    cl = noise(1.2, 11, 20); w = np.clip((cl - 0.58) * 5, 0, 0.9)[..., None]; return (im * (1 - w) + 250 * w).astype(np.float32)

@lru_cache(maxsize=4)
def _sph(R):
    ys, xs = np.mgrid[-R:R, -R:R].astype(np.float32) + 0.5; r2 = (xs ** 2 + ys ** 2) / R ** 2; m = r2 < 1
    z = np.sqrt(np.clip(1 - r2, 0, 1)); X = xs / R; Y = -ys / R; tl = math.radians(8); Y2 = Y * math.cos(tl) + z * math.sin(tl); Z2 = -Y * math.sin(tl) + z * math.cos(tl)
    la = np.arcsin(np.clip(Y2, -1, 1)); lo = np.arctan2(X, Z2); al = np.clip((1 - np.sqrt(r2)) * R, 0, 1) * 255
    return X, Y, z, ((0.5 - la / np.pi) * 511).astype(np.int32).clip(0, 511), lo / (2 * np.pi) * 1024, al.astype(np.uint8), m

_flat = {}
@lru_cache(maxsize=10)
def _vg(R, rot10, kind):
    """unlit globe at a rotation: one table lookup into the packed texture"""
    X, Y, Z, iy, fx, al, m = _sph(R)
    if kind not in _flat: tx = vtex(kind); q = np.full(tx.shape[:2] + (4,), 255, np.uint8); q[..., :3] = np.clip(tx, 0, 255); _flat[kind] = q.view(np.uint32)[..., 0].copy()
    out = _flat[kind][iy, (fx - rot10 / 3600 * 1024).astype(np.int32) & 1023]; out[~m] = 0
    return skia.Image.fromarray(out.view(np.uint8).reshape(2 * R, 2 * R, 4), colorType=skia.kRGBA_8888_ColorType)

@lru_cache(maxsize=24)
def _vshade(R, light, amb):
    """black overlay whose alpha is the shading"""
    X, Y, Z, iy, fx, al, m = _sph(R); n = math.sqrt(sum(q * q for q in light)); d = (X * light[0] + Y * light[1] + Z * light[2]) / n; sh = np.clip(d * 1.25 + 0.12, 0, 1) * (1 - amb) + amb
    out = np.zeros((2 * R, 2 * R, 4), np.uint8); out[..., 3] = np.where(m, (1 - sh) * 255, 0); return skia.Image.fromarray(out, colorType=skia.kRGBA_8888_ColorType)

def halo(c, x, y, R, colr, a):
    if a > 0.003: c.drawCircle(x, y, R * 1.12, paint("#ffffff", stroke=R * 0.26, shader=rad(x, y, R * 1.25, [(0, colr, a), (0.79, colr, a), (0.88, colr, a * 0.35), (1, colr, 0)])))

def vglobe(c, x, y, R, rot=0.0, light=(-0.6, 0.35, 0.7), kind="cloud", a=1.0, amb=0.08, glow=1.0):
    if a <= 0 or R < 2: return
    r = 300 if R > 160 else (160 if R > 60 else 60); halo(c, x, y, R, "#ffe2a0" if kind == "cloud" else "#8cc8ff", 0.5 * glow * a)
    p = skia.Paint(AntiAlias=True); p.setAlphaf(clamp(a)); c.save(); c.translate(x - R, y - R); c.scale(R / r, R / r); pc = skia.Path(); pc.addCircle(r, r, r - 0.8); c.clipPath(pc, doAntiAlias=True); lt = tuple(round(q, 1) if abs(q) > 5 else q for q in light); c.drawImage(_vg(r, int(rot * 10) % 3600, kind), 0, 0, LIN, p); c.drawImage(_vshade(r, lt, amb), 0, 0, LIN, p); c.restore()

@lru_cache(maxsize=4)
def space_img(W, H, top, bot):
    s = buf(W, H, True); c = s.getCanvas(); fill_bg(c, W, H, top, bot); stars(c, W, H, 0, 0.8, seed=122, twinkle=False); c.drawPaint(paint(shader=rad(W * 0.8, H * 0.1, max(W, H) * 0.6, [(0, "#e09a2b", 0.14), (1, "#000000", 0)]))); return s.makeImageSnapshot()

def space(c, W, H, t, top="#0a0a1e", bot="#2a1526"):
    c.drawImage(space_img(W, H, top, bot), 0, 0); rng = random.Random(9)
    for k in range(26): x, y, ph = rng.random() * W, rng.random() * H, rng.random() * 6.28; circle(c, x, y, 2.4, "#ffffff", 0.5 + 0.5 * math.sin(t * (1.5 + k % 3) + ph))

def ruler(c, alt, a=1.0, t=0.0, x=1830, y0=190, y1=890, lab=True):
    """motif: altitude ruler, 0-70 km"""
    if a <= 0: return
    with Layer(c, a):
        rrect(c, x - 88, y0 - 64, 150, y1 - y0 + 112, 30, DEEP, 0.62); Y = lambda km: lerp(y1, y0, km / 70); text(c, "KM", x - 14, y0 - 34, 30, CREAM, 1, w=800, fam="Inter")
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x, y0, x + 26, y1), 13, 13), paint(shader=lin(0, y1, 0, y0, [(0, "#e8330c", 1), (0.45, "#ff8a2c", 1), (0.7, "#ffcf5a", 1), (0.8, "#7fe6c3", 1), (0.92, "#6fb6ff", 1), (1, "#2a4fae", 1)])))
        for km in range(0, 71, 10): line(c, x - 14, Y(km), x - 3, Y(km), "#ffffff", 4, 0.8); text(c, str(km), x - 22, Y(km), 30, "#ffffff", 0.9, w=700, fam="Inter", align="r")
        yy = Y(clamp(alt, 0, 70)); circle(c, x + 13, yy, 26 + 3 * math.sin(t * 4), AQUA, 0.35); circle(c, x + 13, yy, 17, "#ffffff"); circle(c, x + 13, yy, 11, AQUA_D)
        if lab: CA(c, f"{alt:.0f} KM", x - 13, y1 + 92, 1, 32)

def mol(c, x, y, s, kind, rot=0.0, a=1.0):
    if a <= 0: return
    A = {"CO2": [(-1.05, 0, .62, "#e2553d"), (1.05, 0, .62, "#e2553d"), (0, 0, .66, "#4a4a55")], "O2": [(-.5, 0, .62, "#e2553d"), (.5, 0, .62, "#e2553d")], "N2": [(-.5, 0, .62, "#4a86ff"), (.5, 0, .62, "#4a86ff")],
         "PH3": [(-.85, .5, .4, "#f7f7f7"), (.85, .5, .4, "#f7f7f7"), (0, .95, .4, "#f7f7f7"), (0, 0, .8, "#ff9a3c")], "NH3": [(-.8, .5, .4, "#f7f7f7"), (.8, .5, .4, "#f7f7f7"), (0, .9, .4, "#f7f7f7"), (0, 0, .7, "#4a86ff")],
         "SO2": [(-.95, .45, .62, "#e2553d"), (.95, .45, .62, "#e2553d"), (0, 0, .78, "#f2d13c")], "H2O": [(-.75, .5, .42, "#f7f7f7"), (.75, .5, .42, "#f7f7f7"), (0, 0, .72, "#e2553d")], "H2": [(-.35, 0, .42, "#f7f7f7"), (.35, 0, .42, "#f7f7f7")],
         "H2SO4": [(-1.0, -.35, .5, "#e2553d"), (1.0, -.35, .5, "#e2553d"), (-.7, .85, .5, "#e2553d"), (.7, .85, .5, "#e2553d"), (-1.3, 1.15, .32, "#f7f7f7"), (1.3, 1.15, .32, "#f7f7f7"), (0, .1, .72, "#f2d13c")]}[kind]
    c.save(); c.translate(x, y); c.rotate(rot)
    for dx, dy, r, colr in A: c.drawCircle(dx * s, dy * s, r * s, paint(shader=rad((dx - .22) * s, (dy - .28) * s, r * s * 1.4, [(0, mix(colr, "#ffffff", .55), 1), (.5, colr, 1), (1, mix(colr, "#000000", .35), 1)]), a=a))
    c.restore()

def drop(c, x, y, r, a=1.0, colr=GOLDV):
    if a <= 0 or r < 1: return
    c.drawCircle(x, y, r, paint(shader=rad(x - .3 * r, y - .4 * r, 1.6 * r, [(0, "#fffbe6", .95), (.45, colr, .85), (1, "#b8741f", .9)]), a=a)); c.drawCircle(x, y, r, paint("#fff6d0", .7 * a, stroke=max(1.5, r * .05))); oval(c, x - .35 * r, y - .45 * r, .2 * r, .12 * r, "#ffffff", .9 * a)

def panel(c, x, y, w, h, a=1.0, colr=DEEP, al=0.78, rim=AQUA):
    rrect(c, x, y, w, h, 30, colr, al * a); rrect(c, x, y, w, h, 30, rim, 0.55 * a, stroke=4)

def telescope(c, x, y, s, a=1.0, flip=1, colr="#26345e", ang=32):
    with Layer(c, a):
        c.save(); c.translate(x, y); c.scale(flip * s, s)
        for q in (-0.4, 0, 0.4): line(c, 0, -0.9, q, 0, "#5a3a22", .06)
        c.translate(0, -0.95); c.rotate(-ang); rrect(c, -0.6, -0.12, 1.3, 0.24, 0.05, colr); rrect(c, 0.62, -0.16, 0.16, 0.32, 0.04, "#fff6e2"); rrect(c, -0.78, -0.07, 0.2, 0.14, 0.03, "#8a93a8"); c.restore()

def dish(c, x, y, s, a=1.0, flip=1):
    with Layer(c, a):
        c.save(); c.translate(x, y); c.scale(flip, 1); c.drawPath(poly([(-.25 * s, 0), (.25 * s, 0), (.06 * s, -.7 * s), (-.06 * s, -.7 * s)]), paint("#8a93a8")); c.translate(0, -.8 * s); c.rotate(35)
        p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(-.6 * s, -.55 * s, .6 * s, .45 * s), 0, 180); p.close(); c.drawPath(p, paint("#fff6e2")); oval(c, 0, -.05 * s, .6 * s, .1 * s, "#c7bda6"); line(c, 0, -.05 * s, 0, -.5 * s, "#5a3a22", .04 * s); circle(c, 0, -.5 * s, .06 * s, CORAL); c.restore()

def dim(c, x0, x1, y, s, p, size=40, colr="#ffffff"):
    if p <= 0: return
    q = eout(p); m = (x0 + x1) / 2; a, b = lerp(m, x0, q), lerp(m, x1, q); line(c, a, y, b, y, colr, 6, p)
    for X in (a, b): line(c, X, y - 18, X, y + 18, colr, 6, p)
    CA(c, s, m, y, p, size)

def orbit_xy(cx, cy, r, deg): return cx + r * math.cos(math.radians(deg)), cy - r * math.sin(math.radians(deg))

# ------------------------------------------------------------------ runner
def run(c, W, H, t, S, fns, alts=None):
    """fns: one panel per narration line (None = the previous panel keeps running)."""
    _ST.update(w=VW, bg=UMBER); st = [(i, f, 0 if i == 0 else S.ls(i) - 0.3) for i, f in enumerate(fns) if f]
    c.save(); c.scale(W / VW, W / VW)
    for k, (i, f, t0) in enumerate(st):
        t1 = st[k + 1][2] if k + 1 < len(st) else None
        if t < t0 or (t1 is not None and t >= t1 + 0.45): continue
        with Layer(c, ease(prog(t, t0, 0.4)) if k else 1.0): f(c, t, lambda q, j=0, i=i: S.lt(i + j, q))
    if alts:
        cur = 0
        for i in range(S.n()):
            if t >= S.ls(i) - 0.3: cur = i
        a0 = alts[cur]; al = a0(t) if callable(a0) else a0
        if al is not None:
            pr = alts[cur - 1] if cur else al; pr = pr(t) if callable(pr) else pr
            if pr is not None and not callable(a0): al = lerp(pr, al, ease(prog(t, S.ls(cur) - 0.3, 1.4)))
            ruler(c, al, 1.0, t)
    c.restore()

def srun(c, W, H, t, S, draw, w=1080):
    """Shorts: full-bleed drawing in native portrait pixels; content belongs between 0.20H and 0.58H."""
    _ST.update(w=w); draw(c, t, lambda q, j=0: S.lt(j, q)); kit.hook(c, W, H, t, S)

# ------------------------------------------------------------------ title, cards, ends
def b12v_title(c, W, H, t, S):
    vsky(c, W, H, t, 57, sun=(0.8 * W, 0.2 * H, 60)); home(c, W / 2, 0.36 * H, 430 * eback(prog(t, 0, 0.8)), t); tile(c, strip(42, *SETS["gold"][2]), W, 0.62 * H, 1.1, t * 90 + 300)
    kit.title(c, W, H, t, S, lambda *a: None, lambda *a: None, PAL)

def b12v_card(c, W, H, t, S):
    alt = S.opts.get("alt", 56); al = lerp(alt - 5 if alt > 5 else 3, alt, eout(t / 1.3))
    def cbg(c, W, H, t, S):
        if alt < 2: surface(c, W, H, t)
        else: vsky(c, W, H, t, al, dy=(1 - eout(t / 1.3)) * 260)
    kit.card(c, W, H, t, S, cbg, PAL); ruler(c, al, 1, t)

def b12v_end(c, W, H, t, S):
    _ST.update(w=VW, bg=UMBER); q = S.ls(1) - 0.2; vsky(c, W, H, t, 57, night=1.0, sun=None); f = [S.lt(0, x) for x in (0.12, 0.4, 0.56, 0.72)]
    k = ease(prog(t, q, 0.9)); home(c, 960, lerp(470, 640, k), lerp(330, 360, k), t, night=1)
    its = [("AIR THAT HOLDS YOU UP", 400, 180), ("SUNRISE IN THE WEST", 1520, 180), ("TWO-DAY NIGHTS", 370, 800), ("ACID ON THE WINDOWS", 1540, 800)]
    for (s, x, y), t0 in zip(its, f): C(c, s, x, y, vis(t, t0, q), 40, dot=[AQUA, "#ffd27a", "#a99fd0", GOLDV][its.index((s, x, y))])
    p = prog(t, q + 0.2, 0.5); T(c, S.opts["q"], 960, 190, 100, ACCENT, p, 1750); T(c, "Tell me in the comments", 960, 310, 48, "#ffffff", prog(t, q + 0.8, 0.5), w=700)

def b12v_endshort(c, W, H, t, S):
    if S.opts.get("look") == "long":
        half_sky(c, W, H, t, 0.5 + 0.06 * math.sin(t)); vglobe(c, 540, 830, 230, -t * 14, light=(-0.9, 0.2, 0.35))
        arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(250, 540, 830, 1120), -30, -120); c.drawPath(arc, paint(CORAL, 0.9, stroke=12)); x, y = orbit_xy(540, 830, 290, 150); arrow(c, x + 18, y - 30, x - 14, y + 26, CORAL, 12)
        bg_, pal = None, dict(accent=CORAL)
    else:
        vsky(c, W, H, t, 57, sun=(850, 560, 50)); home(c, 540, 830, 360, t); tile(c, strip(42, *SETS["gold"][2]), W, 1090, 1.3, t * 120); pal = PAL
    kit.end_short(c, W, H, t, S, lambda *a: None, lambda *a: None, pal)

# ------------------------------------------------------------------ HOOK
def ingot(c, x, y, s, q):
    """a lead bar slumping into a puddle, q 0..1"""
    oval(c, x, y + 0.02 * s, lerp(0.75, 1.5, q) * s, lerp(0.05, 0.2, q) * s, "#c3cbd8", clamp(q * 3)); oval(c, x - 0.2 * s, y - 0.02 * s, lerp(0.3, 0.9, q) * s, lerp(0.02, 0.07, q) * s, "#ffffff", 0.6 * clamp(q * 3))
    h = lerp(0.5, 0.1, q) * s; w = lerp(0.8, 0.95, q) * s; p = skia.Path(); p.moveTo(x - w, y); p.cubicTo(x - w * 0.9, y - h * 1.1, x - w * 0.5, y - h * 1.15, x, y - h * lerp(1.1, 1.35, math.sin(q * 3))); p.cubicTo(x + w * 0.5, y - h * 1.15, x + w * 0.9, y - h * 1.1, x + w, y); p.close()
    c.drawPath(p, paint(shader=lin(0, y - h, 0, y, [(0, "#dfe5ee", 1), (0.5, LEAD, 1), (1, "#5a6272", 1)])))
    text(c, "LEAD", x, y - h * 0.5, 0.3 * s * (1 - q), "#3a4252", 1 - clamp(q * 2.2), w=900)

def sub_boat(c, x, y, s, q, a=1.0):
    """little submarine being squeezed, q 0..1"""
    with Layer(c, a):
        c.save(); c.translate(x + (math.sin(q * 60) * 6 if 0 < q < 1 else 0), y); c.scale(lerp(1, 0.86, q), lerp(1, 0.62, q)); rrect(c, -s, -0.3 * s, 2 * s, 0.6 * s, 0.3 * s, "#f2c14e"); rrect(c, -0.3 * s, -0.58 * s, 0.5 * s, 0.34 * s, 0.08 * s, "#dba04a"); line(c, 0, -0.55 * s, 0, -0.8 * s, "#7a4a1a", 0.06 * s)
        for k in range(4): circle(c, (-0.6 + 0.38 * k) * s, 0, 0.11 * s, "#17606c"); circle(c, (-0.6 + 0.38 * k) * s, 0, 0.11 * s, "#fff6e2", stroke=0.03 * s)
        for k in range(int(q * 5)): line(c, (-0.7 + 0.33 * k) * s, -0.28 * s, (-0.6 + 0.33 * k) * s, 0.0, "#5a2c12", 0.035 * s); line(c, (-0.6 + 0.33 * k) * s, 0, (-0.72 + 0.33 * k) * s, 0.26 * s, "#5a2c12", 0.035 * s)
        c.restore()
        if q > 0:
            for dx, dy in ((-1.5, 0), (1.5, 0), (0, -1.15), (0, 0.85)): m = 0.72; arrow(c, x + dx * s, y + dy * s, x + dx * s * m, y + dy * s * m, HOT, 0.09 * s)

def b12v_hook(c, W, H, t, S):
    def h0(c, t, L):
        surface(c, VW, VH, t); q = prog(t, 0.2, L(0.42)); ingot(c, 620, 830, 270, ease(q)); m = vis(t, L(0.5))
        CA(c, "HOT ENOUGH TO MELT LEAD", 620, 190, vis(t, L(0.12)), 46, colr=HOT, maxw=900)
        sub_boat(c, 1330, 560, 210, ease(prog(t, L(0.6), 1.4)) if t > L(0.55) else 0, m); C(c, "ENOUGH TO CRUSH A SUBMARINE", 1290, 300, vis(t, L(0.7)), 40)
    def h1(c, t, L):
        q = ease(prog(t, L(0.0), L(0.62) - L(0.0))); alt = 55 * q; vsky(c, VW, VH, t, alt, ys=(0.62, 0.76, 0.9), dy=math.sin(q * math.pi) * 300, sun=(1300, 230, 60, q))
        sp = math.sin(q * math.pi)
        for k in range(30): x = (k * 211) % 1700; y = ((k * 373) + t * 2600) % 1300 - 150; line(c, x, y, x, y + 150 * sp, "#fff6dc", 5, 0.4 * sp)
        T(c, f"{alt:.0f} KM UP", 860, 430, 230, "#ffffff", 1, 1400); CA(c, "≈ ROOM TEMPERATURE", 860, 640, vis(t, L(0.72)), 62)
    def h2(c, t, L):
        space(c, VW, VH, t); geo.globe(c, 480, 520, 260, rot=t * 6 - 20, tilt=18); vglobe(c, 1400, 520, 260, -t * 7)
        p = pop(t, L(0.4)); c.drawCircle(1400, 520, 292 + 4 * math.sin(t * 3), paint(AQUA, 0.95 * p, stroke=20)); T(c, "≈", 940, 510, 210, AQUA, p)
        C(c, "EARTH", 480, 870, vis(t, 0), 42); C(c, "ONE LAYER OF VENUS'S SKY", 1400, 870, p, 42, dot=AQUA); T(c, "THE MOST EARTH-LIKE PLACE OUTSIDE EARTH", 960, 110, 64, CREAM, vis(t, L(0.55)), 1700); C(c, "AS GEOFFREY LANDIS (NASA) PUTS IT", 960, 985, vis(t, L(0.15)), 32)
    def h3(c, t, L):
        q = ease(prog(t, L(0.2), 1.6)); vsky(c, VW, VH, t, 56, sun=(300, 220, 60)); home(c, 960, lerp(1400, 500, q), 430, t)
        f = 1 - prog(t, L(0.25), 0.8); fig(c, 960, lerp(660, 520, prog(t, L(0), 2)), 300, "float", t, a=f, rot=8 * math.sin(t * 1.5), bag=True); C(c, "NO FLOOR", 960, 880, vis(t, L(0.02), L(0.25)), 50, dot=HOT); arrow(c, 960, 760, 960, 840, HOT, 12, f * vis(t, L(0.05)))
        T(c, "WHAT IF YOU MOVED IN?", 960, 960, 110, "#ffffff", vis(t, L(0.45)), 1500)
    run(c, W, H, t, S, [h0, h1, h2, h3])

# ------------------------------------------------------------------ NOW
def dawn(c, t, W=1920, H=1080, hz=0.78):
    fill_bg(c, W, H, "#101a44", "#ffb27a"); c.drawRect(skia.Rect.MakeWH(W, H), paint(shader=lin(0, 0, 0, hz * H, [(0, "#0c1338", 1), (0.5, "#3a3f86", 1), (0.8, "#d9738a", 1), (1, "#ffc98a", 1)]))); stars(c, W, int(H * 0.5), t, 0.6, seed=123)
    c.drawPaint(paint(shader=rad(W * 0.36, hz * H, W * 0.5, [(0, "#ffe0a0", 0.75), (1, "#ffb27a", 0)]))); hills(c, W, hz * H, 34, "#2a2550", 73, H=H); hills(c, W, hz * H + 80, 40, "#161433", 74, H=H)

def vstar(c, x, y, s, t):
    circle(c, x, y, s * 3.2, "#fff6d6", 0.25, blur=s * 1.4);
    for k in range(4): an = k * math.pi / 4; L = s * (4.2 if k % 2 == 0 else 2.2) * (1 + 0.1 * math.sin(t * 5 + k)); line(c, x - math.cos(an) * L, y - math.sin(an) * L, x + math.cos(an) * L, y + math.sin(an) * L, "#fffbe8", s * 0.16, 0.7)
    circle(c, x, y, s, "#ffffff")

def b12v_now(c, W, H, t, S):
    def n0(c, t, L):
        dawn(c, t); vstar(c, 1130, 330, 18, t); C(c, "VENUS", 1130, 420, vis(t, 0.4), 42); C(c, "EAST, BEFORE SUNRISE", 340, 960, vis(t, 0.8), 36); T(c, "3 JANUARY 2027", 960, 130, 120, ACCENT, vis(t, L(0.12)))
        m = xfade(t, L(0.52), 0.5)
        if m <= 0: return
        with Layer(c, m):
            space(c, VW, VH, t); sx, sy = 960, 590; sun(c, sx, sy, 62, t, glow=0.6); rE, rV = 440, 440 * 0.723
            c.drawCircle(sx, sy, rV, paint(GOLDV, 0.6, stroke=4)); c.drawCircle(sx, sy, rE, paint("#7fb6ff", 0.6, stroke=4)); ea = 160; va = ea + math.degrees(math.acos(0.723)) - (1 - ease(prog(t, L(0.52), 2.2))) * 28
            ex, ey = orbit_xy(sx, sy, rE, ea); vx, vy = orbit_xy(sx, sy, rV, va); line(c, ex, ey, sx, sy, "#ffffff", 5, 0.5, dash=([16, 12], 0)); line(c, ex, ey, ex + (vx - ex) * 1.5, ey + (vy - ey) * 1.5, AQUA, 6)
            geo.globe(c, ex, ey, 44, rot=30, tilt=18); vglobe(c, vx, vy, 34, -t * 20, light=(sx - vx, vy - sy, 60)); p = vis(t, L(0.8))
            a0 = math.degrees(math.atan2(sy - ey, sx - ex)); a1 = math.degrees(math.atan2(vy - ey, vx - ex)); ar = skia.Path(); ar.addArc(skia.Rect.MakeLTRB(ex - 170, ey - 170, ex + 170, ey + 170), a0, (a1 - a0) * p); c.drawPath(ar, paint(ACCENT, 1, stroke=10))
            T(c, "≈47°", ex + 265, ey + (vy - ey) * 0.33 + 6, 74, ACCENT, p); C(c, "EARTH", ex, ey - 90, 1, 36); C(c, "VENUS", vx + 30, vy + 78, 1, 36); T(c, "GREATEST ELONGATION", 960, 85, 84, CREAM, 1); C(c, "FARTHEST FROM THE SUN IN OUR SKY", 960, 1010, vis(t, L(0.7)), 38, bg="#2a1526"); C(c, "NOT TO SCALE", 1650, 960, 1, 30, bg="#2a1526")
    def n1(c, t, L):
        dawn(c, t); vstar(c, 790, 290, 20, t); fig(c, 330, 930, 260, "hold", t, suit=False); telescope(c, 480, 930, 260, ang=50); C(c, "LOOK EAST BEFORE SUNRISE", 520, 130, vis(t, L(0.02)), 44)
        p = eback(prog(t, L(0.5), 0.6));
        if t > L(0.5):
            circle(c, 1330, 540, 400 * p, "#05060f"); c.drawCircle(1330, 540, 400 * p, paint("#8a93a8", 1, stroke=30)); vglobe(c, 1330 + 6 * math.sin(t * 2), 540, 170 * p, 20, light=(-1, 0.1, 0.02), amb=0.02, glow=0.5); C(c, "HALF-LIT, LIKE A TINY MOON", 1330, 830, vis(t, L(0.72)), 38)
        C(c, "BRIGHTEST AFTER THE MOON", 790, 420, vis(t, L(0.22), L(0.6)), 38, dot="#ffffff")
    def n2(c, t, L):
        space(c, VW, VH, t); vglobe(c, 330, 760, 400, -t * 5, light=(0.6, 0.5, 0.6)); geo.globe(c, 1560, 330, 170, rot=t * 5, tilt=18); q = ease(prog(t, L(0.5), 3.6)); p0, p1, p2 = (560, 420), (980, 60), (1420, 250)
        P = lambda u: ((1 - u) ** 2 * p0[0] + 2 * u * (1 - u) * p1[0] + u * u * p2[0], (1 - u) ** 2 * p0[1] + 2 * u * (1 - u) * p1[1] + u * u * p2[1])
        for k in range(int(q * 40)): x, y = P(k / 40); circle(c, x, y, 5, AQUA)
        vega(c, 560, 360, 60, t, tl=0.9); x, y = P(q); drop(c, x, y, 34 + 4 * math.sin(t * 4)); T(c, "CLOUD SAMPLE RETURN", 1130, 640, 92, CREAM, vis(t, L(0.45)), 1300); C(c, "NASA PAGE · 18 DECEMBER 2026", 1130, 770, vis(t, L(0.08)), 42, dot=ACCENT); C(c, "SCOOP → ROCKET → EARTH", 1130, 880, vis(t, L(0.7)), 40)
    def n3(c, t, L):
        blueprint(c, t); q = prog(t, 0, L(0) + 2.5) * 1; dr = lambda f: clamp((t - L(0) + 0.3) * 1.2 - f)
        c.drawCircle(520, 390, 210 * eout(dr(0)), paint(CREAM, 0.9, stroke=6)); line(c, 520, 600, 520, 600 + 170 * dr(0.5), CREAM, 6); rrect(c, 440, 770, 160, 90, 14, CREAM, dr(0.9), stroke=6); arrow(c, 760, 480, 760 + 260 * dr(1) + 1, 480, AQUA, 9, dr(1)); c.save(); c.translate(1180, 860); rocketline(c, 560, dr(1.3)); c.restore()
        C(c, "BALLOON", 520, 960, dr(0.6), 38); C(c, "ASCENT ROCKET", 1180, 960, dr(1.5), 38); stamp(c, "CONCEPT ONLY", 1580, 320, prog(t, L(0.3), 0.3), 1, color=CORAL, rot=-8, size=76)
    def n4(c, t, L):
        vsky(c, VW, VH, t, 58, sun=(960, 170, 50)); T(c, "THE RULES", 960, 130, 110, ACCENT, vis(t, L(0)))
        for k, (s, f) in enumerate((("BRING YOUR OWN AIR", 0.2), ("USE REAL MEASUREMENTS", 0.4), ("SHOW THE DEBATES", 0.7))):
            p = pop(t, L(f)); x = 350 + 610 * k; y = 540 + (1 - eout(p)) * 90
            if p <= 0: continue
            with Layer(c, p):
                panel(c, x - 265, y - 270, 530, 560); T(c, str(k + 1), x - 195, y - 195, 90, ACCENT)
                if k == 0: rrect(c, x - 60, y - 160, 120, 270, 60, AQUA_D); rrect(c, x - 60, y - 60, 120, 50, 4, CREAM); T(c, "AIR", x, y - 35, 40, NAVY, stroke=0); rrect(c, x - 22, y - 200, 44, 50, 10, "#c9d2d8")
                elif k == 1: thermometer(c, x - 40, y - 40, 230, 20 + 8 * math.sin(t * 2), tmax=80, tmin=0, label=False); clock(c, x + 95, y + 10, 62, (t * 0.2) % 1)
                else:
                    for sg, col_, s_ in ((-1, AQUA, "YES"), (1, CORAL, "NO")): X = x + sg * 82; Y = y - 30 + sg * 34 + 6 * math.sin(t * 3 + sg); rrect(c, X - 86, Y - 62, 172, 118, 30, col_); c.drawPath(poly([(X - 20, Y + 50), (X + 24, Y + 50), (X + sg * 40, Y + 90)]), paint(col_)); T(c, s_, X, Y, 60, NAVY, stroke=0)
                T(c, s, x, y + 215, 44, "#ffffff", 1, 480, w=800, stroke=0)
    run(c, W, H, t, S, [n0, n1, n2, n3, n4])

def blueprint(c, t, W=1920, H=1080):
    fill_bg(c, W, H, "#123b52", "#0c2a3e")
    for k in range(0, W, 80): line(c, k, 0, k, H, "#7fd0e0", 1.5, 0.16)
    for k in range(0, H, 80): line(c, 0, k, W, k, "#7fd0e0", 1.5, 0.16)

def rocketline(c, h, a):
    if a <= 0: return
    w = 0.24 * h; p = skia.Path(); p.moveTo(-w / 2, 0); p.lineTo(-w / 2, -0.72 * h); p.quadTo(-w * 0.4, -0.93 * h, 0, -h); p.quadTo(w * 0.4, -0.93 * h, w / 2, -0.72 * h); p.lineTo(w / 2, 0); p.close(); c.drawPath(p, paint(CREAM, a, stroke=6))
    line(c, -w / 2, -0.35 * h, w / 2, -0.35 * h, CREAM, 6, a); circle(c, 0, -0.58 * h, w * 0.2, CREAM, a, stroke=6)

# ------------------------------------------------------------------ GROUND
def b12v_ground(c, W, H, t, S):
    def g0(c, t, L):
        surface(c, VW, VH, t); q = ease(prog(t, 0.6, 2.4)); c.save(); c.translate(960, 850); c.scale(1 + 0.12 * q, 1 - 0.35 * q); c.skew(0.18 * q, 0); house(c, 0, 0, 430, wall=mix("#e9d8b8", "#d08a4a", q)); c.restore()
        for k in range(3): smoke(c, 800 + k * 160, 640, t + k, 1.0, 0.7 * q, seed=k + 1, col_="#5a2c12")
        T(c, "GROUND FLOOR?", 900, 150, 130, "#ffffff", vis(t, 0.2));
    def g1(c, t, L):
        surface(c, VW, VH, t); m = subp(t, L(0.52)); T_ = lerp(20, 467, ease(prog(t, L(0.05), L(0.4) - L(0.05))))
        thermometer(c, 460, 520, 620, T_, tmax=500, tmin=0, label=False); T(c, f"{T_:.0f} °C", 950, 380, 200, ACCENT, 1, 760); C(c, "SURFACE OF VENUS (NASA)", 950, 540, vis(t, L(0.3)), 38)
        if m > 0:
            with Layer(c, m):
                surface(c, VW, VH, t); fig(c, 860, 860, 330, "up", t); q = prog(t, L(0.53), 0.8)
                for k in range(7): x = 560 + 100 * k; y = 330 + 26 * math.sin(t * 5 + k); arrow(c, x, y - 190, x, y, HOT, 20, q)
                T(c, "93×", 1420, 420, 260, ACCENT, vis(t, L(0.62))); C(c, "EARTH'S SEA-LEVEL PRESSURE", 1390, 600, vis(t, L(0.7)), 38, maxw=660)
    def g2(c, t, L):
        fill_bg(c, VW, VH, "#3fb0d0", "#02101f"); q = ease(prog(t, L(0.1), 3.2)); d = 930 * q; Y = lambda m: 150 + m * 0.88
        for k in range(40): x = (k * 197) % 1500; y = (k * 311 - t * 60) % 1080; circle(c, x, y, 4 + k % 5, "#ffffff", 0.18)
        rect(c, 0, 146, VW, 8, "#ffffff", 0.7); boat_y = 150
        for m in range(0, 1001, 200): line(c, 1500, Y(m), 1560, Y(m), "#ffffff", 5, 0.8); text(c, f"{m} M", 1580, Y(m), 38, "#ffffff", 0.95, w=700, fam="Inter", align="l")
        line(c, 760, 150, 760, Y(d) - 80, "#fff6e2", 4, 0.5); sub_boat(c, 760, Y(d), 140, 0); circle(c, 760, Y(d), 260, "#ffe9a0", 0.12, blur=60)
        T(c, f"{d:.0f} METRES" if q < 1 else "900+ METRES DOWN", 760, 90 if d > 300 else 640, 90, "#ffffff", 1); RM(c, 1180, 480, vis(t, L(0.05)), 36)
    def g3(c, t, L):
        surface(c, VW, VH, t); td = L(0.18); q = ein(prog(t, 0, td)) if t < td else 1; q = clamp((t - L(0) + 0.3) / (td - L(0) + 0.3)); y = lerp(-80, 860, q * q); lander(c, 700, y, 360)
        if t > td:
            z = prog(t, td, 1.6)
            for sg in (-1, 1):
                for k in range(5): circle(c, 700 + sg * (120 + 330 * eout(z) + k * 30), 850 - 18 * k * z, 60 + 60 * z, "#d98a45", 0.35 * (1 - z), blur=22)
        C(c, "VENERA 13 · 1 MARCH 1982", 700, 130, vis(t, L(0.05)), 44, dot=ACCENT)
        m = 127 * ease(prog(t, L(0.34), L(0.74) - L(0.34))); p = vis(t, L(0.32)); x0, x1, by = 1130, 1690, 430
        if p > 0:
            with Layer(c, p):
                panel(c, 1080, 200, 640, 320); T(c, f"{m:.0f} MIN", 1400, 300, 120, ACCENT if m > 32 else "#ffffff"); rrect(c, x0, by, x1 - x0, 34, 17, "#ffffff", 0.2); rrect(c, x0, by, max(34, (x1 - x0) * m / 127), 34, 17, HOT); xp = x0 + (x1 - x0) * 30 / 127; line(c, xp, by - 16, xp, by + 50, AQUA, 6); text(c, "PLAN: ≈30", xp - 40, by + 66, 32, AQUA, 1, w=800, fam="Inter", align="l")
        for k in range(3):
            pk = pop(t, L(0.76) + 0.35 * k)
            if pk > 0:
                c.save(); c.translate(1190 + 215 * k, 730); c.rotate(-7 + 7 * k); c.scale(eback(pk), eback(pk)); rect(c, -108, -88, 216, 176, "#fffaf0"); c.clipRect(skia.Rect.MakeLTRB(-96, -76, 96, 50)); c.translate(-96, -76); c.scale(0.2, 0.2); c.drawImage(surf_img(960, 640, 0.35), 0, 0); c.restore()
        ILL(c, 1405, 890, vis(t, L(0.8)), "COLOUR PICTURES (REDRAWN)", 32)
    def g4(c, t, L):
        surface(c, VW, VH, t); lander(c, 480, 850, 300); T(c, "127 MINUTES", 1060, 330, 170, ACCENT, vis(t, L(0)), 1100); C(c, "STILL THE RECORD ON THE SURFACE", 1060, 480, vis(t, L(0.25)), 42); p = pop(t, L(0.72))
        if p > 0: house(c, 1180, 850, 260, a=p); xmark(c, 1180, 730, 120, prog(t, L(0.8), 0.3))
    run(c, W, H, t, S, [g0, g1, g2, g3, g4], [0, 0, None, 0, 0])

# ------------------------------------------------------------------ GOING UP
def cabin(c, x, y, s, t, pot=0.0):
    line(c, x, -200, x, y - s, "#5a3a22", 12); rrect(c, x - 0.62 * s, y - s, 1.24 * s, 2 * s, 30, "#fff6e2"); c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - 0.52 * s, y - 0.86 * s, x + 0.52 * s, y + 0.88 * s), 18, 18), paint(shader=lin(0, y - s, 0, y + s, [(0, "#c4f1ee", 1), (1, "#7cc6c9", 1)])))
    fig(c, x - 0.05 * s, y + 0.86 * s, 1.35 * s, "wave" if pot > 0.3 else "stand", t, suit=False)
    if pot > 0: rect(c, x + 0.27 * s, y + 0.66 * s, 0.2 * s, 0.2 * s, "#c8553d", pot); [circle(c, x + (0.37 + dx) * s, y + (0.55 + dy) * s, 0.07 * s * pot, k) for dx, dy, k in ((0, -0.06, "#ff8fb0"), (-0.09, 0.03, "#ffd23f"), (0.09, 0.03, "#ffffff"))]
    rrect(c, x - 0.62 * s, y - s, 1.24 * s, 2 * s, 30, AQUA_D, stroke=10); rrect(c, x - 0.3 * s, y - 1.16 * s, 0.6 * s, 0.2 * s, 10, DEEP)

def b12v_up(c, W, H, t, S):
    L_ = lambda i, f: S.lt(i, f)
    def alt(t):
        if t < L_(1, 0): return 14 * ein(prog(t, L_(0, 0.5), L_(1, 0) - L_(0, 0.5)))
        if t < L_(2, 0): return lerp(14, 48, ease(prog(t, L_(1, 0), 2.6)))
        if t < L_(3, 0): return lerp(48, 50, ease(prog(t, L_(2, 0), 1.0)))
        return lerp(50, 56, ease(prog(t, L_(3, 0), 1.8)))
    def lift(c, t, L):
        a = alt(t); v = (alt(t + 0.05) - alt(t - 0.05)) / 0.1
        if a < 10:
            fill_bg(c, VW, VH, "#8a3a10", "#8a3a10"); tile(c, wisp_img(6, "#ffcf8a"), VW, 20, 1, t * 22, 0.55); c.save(); c.translate(0, a * 100); surface(c, VW, VH, t); c.restore(); vsky(c, VW, VH, t, 4, ys=(), wisps=0.4) if a > 9.9 else None
        else: vsky(c, VW, VH, t, a, ys=(0.66, 0.8, 0.92), dy=max(0, (46 - a) * 26) + 14 * math.sin(t), sun=(1550, 170, 55, clamp((a - 46) / 8)))
        if a < 10 and a > 6:
            with Layer(c, (a - 6) / 4): vsky(c, VW, VH, t, 10, ys=())
        n = clamp(v / 8)
        for k in range(26): x = (k * 263) % 1750; y = ((k * 373) + t * 2300) % 1400 - 200; line(c, x, y, x, y + 170 * n, CREAM, 5, 0.35 * n)
        cabin(c, 520, 560 + 8 * math.sin(t * 2.2), 330, t, clamp(prog(t, L_(3, 0.35), 0.6)))
        T(c, f"{a:.0f}", 520, 212, 54, ACCENT, 1, stroke=0)
        panel(c, 950, 200, 720, 640); T(c, f"{a:.0f} KM UP", 1310, 300, 130, "#ffffff", 1, 640, stroke=0)
        i = 1 if t < L_(2, 0) - 0.1 else (2 if t < L_(3, 0) - 0.1 else 3)
        if t < L_(1, 0): C(c, "GOING UP…", 1310, 520, vis(t, 0.5), 50, bg=AQUA_D); C(c, "IMAGINARY LIFT", 1310, 700, vis(t, L_(0, 0.5)), 34); return
        p = vis(t, L_(i, [0, 0.36, 0.72, 0.2][i])); tx, tc = [None, ("30–70 °C", HOT), ("≈75 °C", HOT), ("≈20 °C", AQUA)][i]; T(c, tx, 1310, 625 if i == 2 else 470, 150, tc, p, 640, stroke=0)
        if i == 1: C(c, "NO LONGER AN OVEN", 1310, 660, vis(t, L_(1, 0.8)), 40)
        if i == 2: T(c, "PRESSURE: LIKE HOME", 1310, 460, 80, AQUA, vis(t, L_(2, 0.12)), 640, stroke=0); C(c, "STILL TOO HOT", 1310, 765, vis(t, L_(2, 0.85)), 38, dot=HOT, bg=AQUA_D)
        if i == 3: T(c, "LIKE A SPRING AFTERNOON", 1310, 600, 46, CREAM, vis(t, L_(3, 0.32)), 640, w=800, stroke=0); C(c, "JUST OVER HALF EARTH'S PRESSURE", 1310, 720, vis(t, L_(3, 0.6)), 34, bg=AQUA_D, maxw=670)
    def u4(c, t, L):
        c.drawRect(skia.Rect.MakeWH(VW, VH), paint(shader=lin(0, 0, 0, VH, [(0, "#5f95bd", 1), (0.35, "#f6dfa6", 1), (0.65, "#eda94a", 1), (1, "#a8451a", 1)]))); tile(c, wisp_img(5, "#ffffff"), VW, 60, 1, t * 12, 0.8); decks(c, VW, VH, t, 52, ys=(0.8, 0.92))
        k = pop(t, L(0.72)); rrect(c, 60, 380, 1620, 300, 40, AQUA, 0.22 * k); rrect(c, 60, 380, 1620, 300, 40, "#ffffff", 0.9 * k, stroke=7)
        y = 530 + (190 * math.sin((t - L(0)) * 1.0) if t < L(0.72) else 40 * math.sin(t)); home(c, 860, y, 210, t)
        C(c, "LOWER: THICKER, HOTTER", 400, 850, vis(t, L(0.15)), 44, dot=HOT); arrow(c, 400, 710, 400, 800, HOT, 16, vis(t, L(0.15))); C(c, "HIGHER: THINNER, COOLER", 1310, 190, vis(t, L(0.42)), 44, dot="#6fb6ff"); arrow(c, 1310, 350, 1310, 250, "#2a4fae", 16, vis(t, L(0.42))); T(c, "SWEET SPOT", 1330, 530, 90, "#ffffff", k, 520)
    def u5(c, t, L):
        vsky(c, VW, VH, t, 56)
        for k, (x, s, v, f) in enumerate(((520, "EARTH", 70, 0.25), (1240, "56 KM ABOVE VENUS", 63, 0.7))):
            p = pop(t, L([0, 0.55][k])); q = eout(prog(t, L(f), 0.8))
            if p <= 0: continue
            with Layer(c, p):
                panel(c, x - 300, 170, 600, 740); fig(c, x, 650 + (-8 * abs(math.sin(t * 2)) if k else 0), 350, "stand" if k == 0 else "up", t, suit=False); rrect(c, x - 190, 650, 380, 60, 20, "#fff6e2"); T(c, f"{v * q:.0f} KG", x, 800, 120, "#ffffff" if k == 0 else AQUA, 1, stroke=0); text(c, s, x, 228, 40, CREAM, 1, w=800, fam="Inter")
        CA(c, "GRAVITY: ≈90% OF EARTH'S", 880, 90, vis(t, L(0.05)), 44); RM(c, 880, 980, vis(t, L(0.6)), 34)
    def u6(c, t, L):
        vsky(c, VW, VH, t, 62, ys=(0.66, 0.78, 0.9)); m = subp(t, L(0.6))
        for k in range(22):
            x = (k * 173 + 60) % 1700; q = (t * 0.55 + k * 0.37) % 1; y = q * 520; a = clamp(1.4 - q * 1.5); line(c, x - 40, y - 110, x, y, "#c08aff", 7, a); circle(c, x, y, 9, "#ffffff", a)
        home(c, 860, 660, 270, t); C(c, "SPACE RADIATION", 400, 110, vis(t, L(0)), 42, dot="#c08aff"); C(c, "BLOCKED BY THE AIR ABOVE", 860, 420, vis(t, L(0.2)), 44, dot=AQUA)
        if m > 0:
            with Layer(c, m):
                fill_bg(c, VW, VH, "#12343f", "#0c222e"); bb = (-142, 41, -50, 74); rr = geo.map_rect(bb, 960, 575, height=720); c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(*rr), 24, 24)); geo.draw_map(c, bb, rr, land="#e6d3ab", sea="#2a7f92", outline="#0b1030", outline_w=2); c.restore()
                x, y = geo.lonlat_xy(-101, 57, bb, rr); fig(c, x, y + 130, 260, "wave", t, suit=False); T(c, "“LIKE BEING IN CANADA”", 960, 115, 100, ACCENT, vis(t, L(0.72))); C(c, "DALE ARNEY'S COMPARISON", 960, 1010, vis(t, L(0.75)), 34)
    run(c, W, H, t, S, [lift, None, None, None, u4, u5, u6], [alt, alt, alt, alt, None, 56, None])

# ------------------------------------------------------------------ AIR THAT FLOATS
def bubble(c, x, y, r, t, a=1.0, mols=True, seed=4):
    if a <= 0: return
    with Layer(c, a):
        c.drawCircle(x, y, r, paint(shader=rad(x - 0.3 * r, y - 0.35 * r, 1.6 * r, [(0, "#eafffb", 0.9), (0.6, "#9be8e6", 0.75), (1, "#3aa8b0", 0.85)]))); rng = random.Random(seed)
        if mols:
            for k in range(9): an = rng.random() * 6.28 + t * 0.4 * (1 if k % 2 else -1); d = rng.uniform(0.2, 0.72) * r; mol(c, x + math.cos(an) * d, y + math.sin(an) * d, r * 0.075, "N2" if k % 5 < 3 else "O2", k * 40 + t * 50)
        c.drawCircle(x, y, r, paint("#ffffff", 0.95, stroke=max(3, r * 0.03))); hp = skia.Path(); hp.addArc(skia.Rect.MakeLTRB(x - r * 0.82, y - r * 0.82, x + r * 0.82, y + r * 0.82), 195, 50); c.drawPath(hp, paint("#ffffff", 0.8, stroke=r * 0.07))

def co2sea(c, W, y0, y1, t, n=34, s=20, seed=9, a=0.9):
    rng = random.Random(seed)
    for k in range(n): x = (rng.random() * W * 1.1 + t * rng.uniform(10, 40)) % (W * 1.1) - 0.05 * W; y = rng.uniform(y0, y1) + 14 * math.sin(t * 1.3 + k); mol(c, x, y, s, "CO2", k * 37 + t * 25, a)

def jumbo(c, x, y, L, a=1.0, colr="#fff6e2"):
    """generic wide-body airliner side view"""
    h = 0.05 * L; rrect(c, x - L / 2, y - h, L, 2 * h, h, colr, a); c.drawPath(poly([(x - 0.49 * L, y - 0.4 * h), (x - 0.53 * L, y - 3.4 * h), (x - 0.46 * L, y - 3.4 * h), (x - 0.36 * L, y - 0.8 * h)]), paint(AQUA_D, a)); c.drawPath(poly([(x + 0.05 * L, y + 0.3 * h), (x - 0.18 * L, y + 2.4 * h), (x - 0.1 * L, y + 2.4 * h), (x + 0.16 * L, y + 0.3 * h)]), paint(mix(colr, "#000000", 0.2), a))
    for k in range(12): circle(c, x - 0.34 * L + k * 0.06 * L, y - 0.2 * h, 0.16 * h, "#17606c", a)

def b12v_float(c, W, H, t, S):
    def f0(c, t, L):
        vsky(c, VW, VH, t, 56, sun=(300, 200, 60)); home(c, 860, 500, 400, t)
        for k in range(3): arrow(c, 560 + 300 * k, 960, 560 + 300 * k, 850 + 12 * math.sin(t * 4 + k), AQUA_D, 18, vis(t, L(0.1) + 0.2 * k))
        T(c, "WHAT HOLDS IT UP?", 860, 130, 110, "#ffffff", vis(t, L(0.1)))
    def f1(c, t, L):
        vsky(c, VW, VH, t, 53, deck=0.0); m = subp(t, L(0.6)); q = ease(prog(t, L(0.34), 1.1)); ang = 13 * q
        c.save(); c.translate(860, 380); c.rotate(-ang); line(c, -480, 0, 480, 0, UMBER, 22); c.restore(); line(c, 860, 380, 860, 900, UMBER, 26); c.drawPath(poly([(720, 910), (1000, 910), (860, 840)]), paint(UMBER))
        for sg, k, s, col_ in ((-1, "CO2", "CARBON DIOXIDE", HOT), (1, "N2", "YOUR AIR", AQUA)):
            x = 860 + sg * 480 * math.cos(math.radians(ang)); y = 380 - sg * 480 * math.sin(math.radians(ang)) * 1; line(c, x, y, x - 130, y + 170, UMBER, 6); line(c, x, y, x + 130, y + 170, UMBER, 6); rrect(c, x - 170, y + 160, 340, 270, 24, "#fff6e2", 0.92); rrect(c, x - 170, y + 160, 340, 270, 24, col_, stroke=8); rng = random.Random(4)
            for j in range(6): mol(c, x - 100 + (j % 3) * 100, y + 235 + (j // 3) * 115, 27 if k == "CO2" else 34, k if k == "CO2" or j % 5 else "O2", 20 * math.sin(t * 2 + j) + j * 30)
            C(c, s, x, y + 490, vis(t, L(0.08 if sg < 0 else 0.4)), 40, dot=col_)
        T(c, "HEAVY VS LIGHTER", 860, 130, 110, "#ffffff", vis(t, L(0.25)))
        if m > 0:
            with Layer(c, m):
                vsky(c, VW, VH, t, 53, deck=0.0); co2sea(c, 1700, 120, 1040, t, 40, 24); q = ease(prog(t, L(0.62), 2.6)); y = lerp(1000, 520, q); bubble(c, 860, y + 10 * math.sin(t * 1.6), 250, t); arrow(c, 1230, 800, 1230, 480, AQUA_D, 26, q); T(c, "IT FLOATS", 860, 140, 140, ACCENT, vis(t, L(0.75))); C(c, "LIKE HELIUM ON EARTH", 860, 970, vis(t, L(0.85)), 46, dot=AQUA)
    def f2(c, t, L):
        vsky(c, VW, VH, t, 56, sun=(850, 170, 46)); p = pop(t, L(0)); circle(c, 400, 400, 190, CORAL, p); line(c, 270, 530, 330, 700, UMBER, 6, p); line(c, 530, 530, 470, 700, UMBER, 6, p); rrect(c, 320, 700, 160, 110, 18, "#8a5a2a", p); fig(c, 400, 760, 130, "wave", t, a=p); xmark(c, 400, 420, 90, prog(t, L(0.5), 0.3)); C(c, "UNDER THE BALLOON", 400, 910, p, 40)
        home(c, 1190, 480, 390, t, a=pop(t, L(0.62))); CA(c, "INSIDE THE BALLOON", 1190, 910, vis(t, L(0.68)), 46)
    def f3(c, t, L):
        vsky(c, VW, VH, t, 56); m1, m2 = subp(t, L(0.33)), subp(t, L(0.72)); s = 260; x, y = 560, 640; dx, dy = 110, -90
        for pts, col_ in (([(x - s, y - s), (x + s * 0.3, y - s), (x + s * 0.3, y + s * 0.3), (x - s, y + s * 0.3)], "#bdf3ee"), ([(x - s, y - s), (x - s + dx, y - s + dy), (x + s * 0.3 + dx, y - s + dy), (x + s * 0.3, y - s)], "#e8fffb"), ([(x + s * 0.3, y - s), (x + s * 0.3 + dx, y - s + dy), (x + s * 0.3 + dx, y + s * 0.3 + dy), (x + s * 0.3, y + s * 0.3)], "#7fd3d0")):
            c.drawPath(poly([(a, b + 10 * math.sin(t * 1.5)) for a, b in pts]), paint(col_, 0.85)); c.drawPath(poly([(a, b + 10 * math.sin(t * 1.5)) for a, b in pts]), paint("#ffffff", 1, stroke=6))
        C(c, "1 CUBIC METRE OF AIR", 480, 850, vis(t, L(0.02)), 42); arrow(c, 860, 640, 860, 420, AQUA_D, 24, vis(t, L(0.12))); T(c, "LIFTS ≈280 G", 1290, 480, 150, ACCENT, vis(t, L(0.12)), 760); C(c, "AT 56 KM · ONE STUDY", 1290, 640, vis(t, L(0.05)), 38)
        if m1 > 0:
            with Layer(c, m1):
                vsky(c, VW, VH, t, 56); bubble(c, 620, 500 + 8 * math.sin(t), 340, t, mols=False); fig(c, 520, 700 + 8 * math.sin(t), 125, "wave", t, suit=False); fig(c, 720, 700 + 8 * math.sin(t), 125, "stand", t, suit=False, flip=-1); line(c, 345, 702 + 8 * math.sin(t), 895, 702 + 8 * math.sin(t), "#ffffff", 8)
                dim(c, 280, 960, 910, "10 METRES", vis(t, L(0.4)), 44); T(c, "≈150 KG", 1330, 420, 170, ACCENT, vis(t, L(0.52)), 700); C(c, "TWO PEOPLE, NOT MUCH LUGGAGE", 1330, 580, vis(t, L(0.62)), 38, maxw=690); RM(c, 1330, 700, vis(t, L(0.42)), 34)
        if m2 > 0:
            with Layer(c, m2): vsky(c, VW, VH, t, 56); q = ease(prog(t, L(0.72), 1.5)); home(c, 980, 500, lerp(120, 560, q), t); bubble(c, 190, 690, 46, t, mols=False); C(c, "10 M BUBBLE", 200, 790, 1, 34); T(c, "A REAL HOME: FAR BIGGER", 860, 970, 90, "#ffffff", vis(t, L(0.85)))
    def f4(c, t, L):
        blueprint(c, t); q = ease(prog(t, L(0.0), 1.6)); airship(c, 960, 360, 1250 * q + 10, t); dim(c, 335, 1585, 115, "≈130 METRES", vis(t, L(0.3)), 46); C(c, "HAVOC · A NASA STUDY", 960, 730, vis(t, L(0.12), L(0.42)), 44, dot=ACCENT)
        for k in range(2): p = eout(prog(t, L(0.44) + 0.4 * k, 0.8)); jumbo(c, lerp(-500, 650 + 620 * k, p), 760, 600)
        C(c, "TWICE A JUMBO JET", 960, 900, vis(t, L(0.48), L(0.64)), 44)
        p = pop(t, L(0.66))
        for k in range(2): fig(c, 780 + 110 * k, 1040, 170, "wave" if k else "stand", t, a=p)
        CA(c, "2 PEOPLE · 30 DAYS", 1280, 960, p, 46); stamp(c, "NEVER APPROVED", 960, 370, prog(t, L(0.85), 0.3), 1, color="#c42f16", rot=-7, size=110)
    def f5(c, t, L):
        vsky(c, VW, VH, t, 54, ys=(0.66, 0.78, 0.9)); q = clamp((t - L(0) + 0.3) / (L(0.55) - L(0) + 0.3)); y = lerp(-250, 330, eout(q)); inf = ease(prog(t, L(0.4), 1.2))
        for k, x in enumerate((560, 1060)):
            yy = y + 60 * k + 10 * math.sin(t * 1.4 + k); a = 1 - inf
            if a > 0.02: p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x - 170, yy - 330, x + 170, yy - 90), 180, 180); p.close(); c.drawPath(p, paint(CORAL, a)); line(c, x - 165, yy - 210, x, yy - 60, UMBER, 4, a); line(c, x + 165, yy - 210, x, yy - 60, UMBER, 4, a)
            vega(c, x, yy, 120, t + k, inflate=inf)
        T(c, "JUNE 1985", 1450, 150, 120, ACCENT, vis(t, L(0.12)), 560); C(c, "SOVIET VEGA PROBES", 1450, 280, vis(t, L(0.3)), 38, maxw=560); p = vis(t, L(0.78)); dim(c, 440, 680, 150, "3.5 M", p, 40);
    def f6(c, t, L):
        m = subp(t, L(0.62)); vsky(c, VW, VH, t, 54, night=1.0, ys=(0.66, 0.78, 0.9), speed=2.2); h = 46 * ease(prog(t, L(0.1), L(0.55) - L(0.1))); vega(c, 520, 330 + 26 * math.sin(t * 1.1), 150, t, tl=1.9)
        for k in range(8): q = (t * 1.1 + k * 0.23) % 1; line(c, 1750 - q * 1900, 150 + k * 70, 1900 - q * 1900, 150 + k * 70, "#ffffff", 5, 0.25)
        T(c, f"{h:.0f}+ HOURS", 1230, 360, 170, ACCENT, 1, 860); C(c, "AT ≈54 KM", 1230, 510, vis(t, L(0.05)), 42); C(c, "STILL TALKING TO EARTH", 1230, 610, vis(t, L(0.4)), 40, dot=AQUA);
        for k in range(3): r = ((t * 0.6 + k / 3) % 1); c.drawCircle(520, 700, 60 + r * 260, paint(AQUA, 0.6 * (1 - r), stroke=6))
        if m > 0:
            with Layer(c, m): space(c, VW, VH, t); vglobe(c, 860, 560, 360, -t * 9); x = 860 + 230 * math.sin(t * 0.5); vega(c, x, 420, 34, t, tl=1); T(c, "1985", 300, 480, 150, CREAM); T(c, "NONE SINCE", 1430, 480, 100, CORAL, vis(t, L(0.7)), 500); C(c, "THE ONLY BALLOONS EVER FLOWN ON ANOTHER PLANET", 860, 1000, vis(t, L(0.72)), 40)
    run(c, W, H, t, S, [f0, f1, f2, f3, f4, f5, f6], [56, None, 56, 56, None, 54, None])

# ------------------------------------------------------------------ ACID AND WIND
def b12v_acid(c, W, H, t, S):
    def a0(c, t, L):
        q = ease(prog(t, L(0.12), 1.6)); c.save(); c.translate(860, 640); c.scale(1 + q * 1.6, 1 + q * 1.6); c.translate(-860, -640); vsky(c, VW, VH, t, 54); c.restore(); rng = random.Random(3)
        with Layer(c, q):
            for k in range(26): r = rng.uniform(18, 90); drop(c, (rng.random() * 1900 + t * 30) % 1900, rng.random() * 1080 + 16 * math.sin(t + k), r, 0.85)
            drop(c, 860, 520, 270); mol(c, 860, 480, 90, "H2SO4", 8 * math.sin(t))
        T(c, "SULFURIC ACID", 860, 130, 140, "#ffffff", vis(t, L(0.6))); C(c, "ENLARGED: REAL DROPS ARE TINY", 860, 960, vis(t, L(0.55)), 34)
    def a1(c, t, L):
        vsky(c, VW, VH, t, 56, sun=(1500, 180, 55)); rrect(c, -60, 880, 1060, 60, 20, "#fff6e2"); rrect(c, -60, 930, 1060, 24, 10, AQUA_D)
        for k in range(5): line(c, 60 + 210 * k, 880, 60 + 210 * k, 730, "#fff6e2", 12)
        line(c, -40, 730, 990, 730, "#fff6e2", 14); fig(c, 520, 880, 620, "wave", t)
        for k in range(14): drop(c, (k * 137 + t * 60) % 1700, (k * 211 + t * 40) % 800, 9 + k % 4 * 4, 0.7)
        for k, (s, f, ok, y) in enumerate((("PRESSURE SUIT: MAYBE NOT", 0.25, 0, 330), ("OXYGEN MASK", 0.6, 1, 480), ("EVERY BIT OF SKIN COVERED", 0.78, 1, 630))): C(c, s, 1290, y, vis(t, L(f)), 44, dot=AQUA if ok else HOT, maxw=780)
    def a2(c, t, L):
        fill_bg(c, VW, VH, "#24434c", "#122730"); d = 30 * ease(prog(t, L(0.2), L(0.62) - L(0.2))); m = vis(t, L(0.66)); rrect(c, 360, 260, 520, 640, 40, "#ffffff", 0.14); rrect(c, 360, 260, 520, 640, 40, "#ffffff", 0.7, stroke=8); c.drawRect(skia.Rect.MakeLTRB(368, 420, 872, 880), paint(GOLDV, 0.55))
        for k in range(16): q = (t * 0.4 + k * 0.17) % 1; circle(c, 400 + (k * 83) % 440, 870 - q * 440, 7 + k % 4 * 3, "#fffbe6", 0.6 * (1 - q))
        rrect(c, 590, 330, 60, 480, 8, "#dffcff", 0.85); rrect(c, 590, 330, 60, 480, 8, "#ffffff", stroke=5); rect(c, 560, 290, 120, 50, "#8a93a8"); C(c, "CLEAR TEFLON FILM", 620, 180, vis(t, L(0.05)), 40); T(c, f"DAY {d:.0f}", 1300, 330, 170, "#ffffff", 1, 700); C(c, "IN 75–85% SULFURIC ACID", 1300, 470, vis(t, L(0.35)), 40)
        if m > 0:
            c.drawPath(poly([(0, 560), (590, 580), (590, 640), (0, 660)]), paint("#fff6a8", 0.6 * m)); c.drawPath(poly([(650, 580), (1130, 560), (1130, 660), (650, 640)]), paint("#fff6a8", 0.5 * m)); T(c, "≈90%", 1330, 640, 190, ACCENT, m); C(c, "OF THE LIGHT STILL GETS THROUGH", 1330, 800, m, 38)
    def a3(c, t, L):
        vsky(c, VW, VH, t, 54, speed=9)
        for k in range(26): q = (t * (1.5 + 0.07 * (k % 7)) + k * 0.173) % 1; y = 90 + (k * 97) % 760; line(c, 1900 - q * 2300, y, 2160 - q * 2300, y, "#ffffff", 4 + k % 4, 0.5)
        T(c, "100 M/S", 860, 250, 230, "#ffffff", vis(t, L(0.3))); p = eout(prog(t, L(0.66), 0.7)); x = lerp(2300, 860, p); y = 680 + 3 * math.sin(t * 40); rect(c, 0, 742, VW, 64, "#3a2a2e", clamp(p * 3)); [rect(c, 1900 - (t * 1900 + k * 260) % 2200, 770, 130, 10, "#fff6e2", clamp(p * 3)) for k in range(9)]
        c.drawPath(poly([(x - 330, y), (x - 120, y - 34), (x - 40, y - 90), (x + 90, y - 90), (x + 150, y - 40), (x + 300, y - 40), (x + 330, y + 40), (x - 330, y + 40)]), paint(CORAL)); rect(c, x + 230, y - 140, 100, 26, UMBER); line(c, x + 280, y - 120, x + 280, y - 40, UMBER, 12)
        for q in (-200, 210): circle(c, x + q, y + 40, 66, "#1a1420"); circle(c, x + q, y + 40, 28, "#c9d2d8"); an = -t * 30; line(c, x + q, y + 40, x + q + 26 * math.cos(an), y + 40 + 26 * math.sin(an), "#1a1420", 8)
        C(c, "≈360 KM/H: RACING-CAR FAST", 860, 880, vis(t, L(0.72)), 48)
    def a4(c, t, L):
        vsky(c, VW, VH, t, 56, speed=0.25); m = subp(t, L(0.6)); home(c, 860, 480, 360, t); C(c, "DRIFTING WITH THE WIND", 860, 900, vis(t, L(0.15)), 48, dot=AQUA)
        for k in range(5): x = 300 + k * 280; arrow(c, x + 70, 130 + 12 * math.sin(t * 2 + k), x - 70, 130 + 12 * math.sin(t * 2 + k), "#ffffff", 12, 0.9)
        if m > 0:
            with Layer(c, m):
                fill_bg(c, VW, VH, "#2f9fb0", "#0f5a6c")
                for k in range(26): x = 1900 - ((k * 211 + t * 160) % 2100); y = 90 + (k * 137) % 920; p = skia.Path(); p.moveTo(x, y); p.quadTo(x + 60, y - 22, x + 120, y); p.quadTo(x + 180, y + 22, x + 240, y); c.drawPath(p, paint("#c9f5f0", 0.35, stroke=7))
                c.save(); c.translate(860 + 40 * math.sin(t * 0.8), 540 + 20 * math.sin(t * 1.3)); c.rotate(70 + 10 * math.sin(t)); leaf_icon(c, 0, 0, 220, "#e98a3c"); c.restore(); C(c, "LIKE A LEAF ON A RIVER", 860, 900, 1, 48)
    def a5(c, t, L):
        m = subp(t, L(0.28)); vsky(c, VW, VH, t, 50, night=1.0); fl = max(0, math.sin(t * 2.6)) ** 14
        if fl > 0.05: c.drawPaint(paint("#fff6d0", 0.35 * fl))
        pts = [(900, 180), (820, 380), (900, 390), (790, 640), (980, 340), (890, 335), (980, 180)]; c.drawPath(poly(pts), paint("#fff3a8", 0.35 + 0.65 * fl)); T(c, "?", 1170, 420, 340, ACCENT); C(c, "LIGHTNING ON VENUS?", 860, 860, vis(t, L(0)), 52)
        if m > 0:
            with Layer(c, m):
                space(c, VW, VH, t); vglobe(c, 380, 600, 380, -t * 5, light=(-0.7, 0.4, 0.5)); q = prog(t, L(0.3), 2)
                for j in range(3):
                    p = skia.Path()
                    for k in range(90): u = k / 89; x = lerp(1640, 760, u); y = 330 + j * 170 + 30 * math.sin(u * 40 + t * 9) * (0.4 + u * 0.6); p.moveTo(x, y) if k == 0 else p.lineTo(x, y)
                    c.save(); c.clipRect(skia.Rect.MakeLTRB(lerp(1640, 740, q), 0, VW, VH)); c.drawPath(p, paint([AQUA, "#c08aff", GOLDV][j], 0.9, stroke=8)); c.restore()
                x, y = 1300 + 14 * math.sin(t), 215; rrect(c, x - 50, y - 36, 100, 72, 12, "#fff6e2"); rect(c, x - 190, y - 24, 120, 48, "#2a4fae"); rect(c, x + 70, y - 24, 120, 48, "#2a4fae")
                C(c, "WAVES COMING IN FROM SPACE?", 1270, 800, vis(t, L(0.42)), 42, bg="#2a1526", dot=AQUA); T(c, "NO CONCLUSIVE EVIDENCE YET", 960, 960, 88, ACCENT, vis(t, L(0.72))); C(c, "UNIVERSITY OF COLORADO · DECEMBER 2026", 960, 80, vis(t, L(0.3)), 38, bg="#2a1526")
    def a6(c, t, L):
        n = ease(prog(t, L(0) - 0.2, 2.2)); vsky(c, VW, VH, t, 56, night=n, sun=(1500, lerp(260, 560, n), 60, 1 - n * 0.6)); home(c, 860, 410, 400, t, night=n)
    run(c, W, H, t, S, [a0, a1, a2, a3, a4, a5, a6], [54, 56, None, 54, None, None, 56])

# ------------------------------------------------------------------ ONE DAY
def b12v_day(c, W, H, t, S):
    def d0(c, t, L):
        n = 1 - ease(prog(t, 0.2, 3)); vsky(c, VW, VH, t, 56, night=n, sun=(420, lerp(620, 260, 1 - n), 70)); home(c, 1000, 480, 420, t, night=n)
    def d1(c, t, L):
        surface(c, VW, VH, t); q = prog(t, L(0.1), L(0.85) - L(0.1)); c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, VW, 640)); vsun(c, 760 - 640 * math.cos(math.pi * 2 * q), 660 - 470 * math.sin(math.pi * 2 * q), 60); c.restore()
        c.drawPaint(paint("#0a0a22", 0.6 * clamp(-math.sin(2 * math.pi * q) * 2))); T(c, f"DAY {117 * q:.0f}", 760, 350, 210, "#ffffff"); C(c, "GROUND: SUNRISE TO SUNRISE ≈117 EARTH DAYS", 860, 960, vis(t, L(0.3)), 42)
    def d2(c, t, L):
        space(c, VW, VH, t); q = prog(t, L(0.05), L(0.95) - L(0.05)); vglobe(c, 560, 560, 300, 0, light=(-1, 0, 0.05), amb=0.05); an = -90 - 360 * q
        c.drawCircle(560, 560, 370, paint(AQUA, 0.4, stroke=8, dash=([22, 16], 0))); x, y = orbit_xy(560, 560, 370, an); nt = clamp((x - 520) / 80); home(c, x, y, 95, t, night=nt, bob=0); vsun(c, 60, 560, 40)
        T(c, f"{110 * q:.0f} HOURS", 1330, 250, 150, "#ffffff", 1, 780); C(c, "ONCE AROUND THE PLANET", 1330, 380, vis(t, L(0.2)), 42, bg="#2a1526"); p = vis(t, L(0.55)); w = 640 * p
        rrect(c, 1010, 520, max(1, w), 120, 20, "#ffe9a8", p); T(c, "LIGHT: 2+ DAYS", 1330, 580, 64, "#ffffff", vis(t, L(0.6))); p = vis(t, L(0.78)); rrect(c, 1010, 670, max(1, 640 * p), 120, 20, "#4a3f7a", p); T(c, "DARK: 2+ DAYS", 1330, 730, 64, "#ffffff", vis(t, L(0.82))); RM(c, 1330, 880, vis(t, L(0.55)), 36)
    def d3(c, t, L):
        q = ease(prog(t, L(0), 2.6)); vsky(c, VW, VH, t, 57, night=0.45 * (1 - q), sun=(420, lerp(700, 360, q), 80), ys=(0.62, 0.74, 0.86)); m = subp(t, L(0.45)); C(c, "WEST", 420, 850, 1, 60, dot=ACCENT); C(c, "EAST", 1400, 850, 1, 60); T(c, "SUNRISE IN THE WEST", 900, 130, 120, "#ffffff", vis(t, L(0.15)))
        if m > 0:
            with Layer(c, m):
                space(c, VW, VH, t); geo.globe(c, 500, 520, 260, rot=t * 40, tilt=10); vglobe(c, 1340, 520, 260, -t * 22)
                for x, sg, s in ((500, 1, "EARTH"), (1340, -1, "VENUS: BACKWARDS")): C(c, s, x, 900, 1, 46, bg="#2a1526", dot=ACCENT if sg > 0 else CORAL); spin_arrow(c, x, 550, 330, sg, ACCENT if sg > 0 else CORAL)
    def d4(c, t, L):
        fill_bg(c, VW, VH, "#7a4a2a", "#4a2814")
        for k in range(9): line(c, k * 240, 0, k * 240, 1080, "#5a3218", 6, 0.6)
        c.save(); pth = skia.Path(); pth.addCircle(1040, 470, 400); c.clipPath(pth, doAntiAlias=True); c.translate(640, 70); vsky(c, 800, 800, t, 56, ys=(0.4, 0.55, 0.72), speed=1.6, sun=(560, 170, 44)); c.restore(); c.drawCircle(1040, 470, 400, paint("#fff6e2", 1, stroke=44)); c.drawCircle(1040, 470, 374, paint(AQUA_D, 1, stroke=10)); line(c, 1040, 90, 1040, 850, "#fff6e2", 16)
        rrect(c, 60, 800, 640, 200, 30, "#e2694f"); rrect(c, 60, 740, 210, 110, 40, "#fffaf0"); rect(c, 40, 700, 30, 330, UMBER); rect(c, 0, 1010, VW, 70, "#2e170a"); fig(c, 640, 1010, 440, "up" if t < L(0.3) else "point", t, suit=False); C(c, "NO GROUND. NO STREET.", 1290, 960, vis(t, L(0.3)), 44); C(c, "JUST HAZE, UP AND DOWN", 1290, 960, vis(t, L(0.68)), 44, bg="#4a2814", a=1)
    def d5(c, t, L):
        fill_bg(c, VW, VH, "#f8e3ac", "#cfe8c0"); decks(c, VW, VH, t, 56, ys=(0.4, 0.55)); vsun(c, 300, 180, 60)
        for k in range(9): line(c, k * 230 - 40, 0, k * 230 - 40, 640, "#ffffff", 12, 0.9)
        line(c, 0, 300, VW, 300, "#ffffff", 12, 0.9); rect(c, 0, 640, VW, 440, "#8a5a34"); g = ease(prog(t, L(0), 3.2)); rng = random.Random(8)
        for r in range(3):
            y = 740 + r * 130; rrect(c, -20, y, 1760, 60, 20, ["#6a4022", "#5a3218", "#462410"][r])
            for k in range(13): x = 60 + k * 135 + r * 40; h = (70 + 26 * r) * g * rng.uniform(0.8, 1.2); line(c, x, y + 6, x, y - h * 0.8, "#2f8f55", 7); [leaf_icon(c, x + sg * h * 0.24, y - h * 0.5, h * 0.3, "#4caf50") for sg in (-1, 1)]; (k + r) % 3 == 0 and circle(c, x, y - h * 0.8, h * 0.17, "#ff5a4a" if r % 2 else "#ffd23f")
        fig(c, 1540, 1000, 420, "hold", t, suit=False, flip=-1);
        for k in range(5): q = (t * 0.25 + k / 5) % 1; mol(c, lerp(1700, 500 + 160 * k, q), lerp(80, 620, q), 26, "CO2", t * 40 + k * 50, min(1, 3 * (1 - q)) * vis(t, L(0.4)))
        C(c, "CARBON DIOXIDE: ENDLESS", 560, 130, vis(t, L(0.45)), 44, dot="#4a4a55"); C(c, "SUNLIGHT: PLENTY", 560, 230, vis(t, L(0.6)), 44, dot="#ffd23f")
    def d6(c, t, L):
        vsky(c, VW, VH, t, 58, sun=(1450, 190, 80)); c.save(); c.translate(80, 760); c.rotate(-9)
        for k in range(6): rrect(c, k * 240, -120, 226, 300, 10, "#1d3f78"); [line(c, k * 240 + 56 * j, -120, k * 240 + 56 * j, 180, "#8fc0ff", 3, 0.6) for j in range(1, 4)]; line(c, k * 240, 30, k * 240 + 226, 30, "#8fc0ff", 3, 0.6)
        q = prog(t, L(0.02), L(0.6) - L(0.02)); rng = random.Random(5)
        for k in range(60): x = rng.random() * 1430; (x > q * 1300 + 60) and drop(c, x, rng.uniform(-110, 170), rng.uniform(8, 20), 0.9)
        c.restore(); x = 80 + 1250 * q + 40; fig(c, x, 780 - (x - 80) * 0.158 - 90, 330, "wipe", t); C(c, "WIPING OFF ACID", 460, 130, vis(t, L(0.1)), 44)
        p = vis(t, L(0.62));
        if p > 0:
            f = ease(prog(t, L(0.64), 1.6))
            with Layer(c, p): panel(c, 1120, 770, 560, 190); rrect(c, 1160, 815, 200, 100, 18, "#ffffff", stroke=8); rect(c, 1364, 845, 16, 40, "#ffffff"); rrect(c, 1172, 827, max(10, 176 * f), 76, 10, GREEN); T(c, "POWER", 1520, 865, 64, "#ffffff", 1, 260, stroke=0)
    def d7(c, t, L):
        vsky(c, VW, VH, t, 55, ys=(0.78, 0.9)); st = [(250, L(0.04)), (650, L(0.3)), (1060, L(0.52)), (1470, L(0.7))]; C(c, "WATER: THE HARD PART", 860, 140, vis(t, L(0.02), L(0.56)), 54, dot="#6fb6ff")
        for k, (x, t0) in enumerate(st):
            p = pop(t, t0)
            if k and p > 0: arrow(c, x - 235, 480, x - 165, 480, UMBER, 16, p)
            if p <= 0: continue
            b = 8 * math.sin(t * 2 + k); circle(c, x, 480 + b, 150 * eback(p), "#fffaf0", 0.9); c.drawCircle(x, 480 + b, 150, paint([GOLDV, "#ffffff", AQUA, CORAL][k], p, stroke=10))
            if k == 0: mol(c, x, 450 + b, 52, "H2SO4")
            elif k == 1: [mol(c, x + dx, 480 + dy + b, 44, "H2", 30 * t + dx) for dx, dy in ((-55, -45), (55, 0), (-40, 60))]
            elif k == 2: mol(c, x, 460 + b, 80, "H2O", 8 * math.sin(t * 2))
            else: rrect(c, x - 70, 440 + b, 130, 110, 26, "#e2694f"); c.drawCircle(x + 74, 490 + b, 30, paint("#e2694f", 1, stroke=14)); oval(c, x - 5, 444 + b, 62, 14, "#8a4a1a"); steam3(c, x - 5, 425 + b, t)
            C(c, ["ACID", "HYDROGEN", "+ OXYGEN = WATER", "TEA"][k], x, 700, p, 36, maxw=390)
        T(c, "DRINKING THE CLOUDS", 860, 140, 120, "#ffffff", vis(t, L(0.6))); C(c, "ONE STUDY'S IDEA · SIMPLIFIED", 860, 960, vis(t, L(0.2)), 34)
    run(c, W, H, t, S, [d0, d1, d2, d3, d4, d5, d6, d7], [56, 0, None, None, None, None, 56, None])

def steam3(c, x, y, t):
    for k in range(3):
        p = skia.Path(); X = x - 30 + 30 * k; p.moveTo(X, y); p.cubicTo(X + 16 * math.sin(t * 3 + k), y - 25, X - 16 * math.sin(t * 3 + k), y - 45, X, y - 70); c.drawPath(p, paint("#ffffff", 0.8, stroke=7))

def spin_arrow(c, x, y, r, sg, colr, a=1.0, w=14):
    """equator arrow in front of a globe: sg +1 = Earth-like (left to right, west to east), -1 = backwards"""
    p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x - r, y - r * 0.32, x + r, y + r * 0.32), 155 if sg > 0 else 25, -130 * sg); c.drawPath(p, paint(colr, a, stroke=w))
    an = math.radians(25 if sg > 0 else 155); ex, ey = x + r * math.cos(an), y + 0.32 * r * math.sin(an); arrow(c, ex - sg * 14, ey + 10, ex + sg * 34, ey - 26, colr, w, a)

# ------------------------------------------------------------------ WHAT GOES WRONG
def b12v_wrong(c, W, H, t, S):
    def w0(c, t, L):
        vsky(c, VW, VH, t, 56); home(c, 860, 520, 470, t, hole=t > L(0.55)); x, y = 860 + 0.7 * 470, 520 - 0.26 * 470
        if t > L(0.55): c.drawCircle(x, y, 90 + 12 * math.sin(t * 8), paint(HOT, 0.95, stroke=12))
        T(c, "A HOLE!", 860, 130, 130, HOT, vis(t, L(0.6)))
    def w1(c, t, L):
        m = subp(t, L(0.2)); space(c, VW, VH, t); rrect(c, 430, 400, 760, 270, 135, "#dfe5ee"); [circle(c, 600 + 130 * k, 535, 40, "#17606c") for k in range(4)]; c.drawPath(poly([(430, 420), (300, 300), (300, 770), (430, 650)]), paint(CORAL)); circle(c, 1130, 460, 26, "#1a1420")
        for k in range(26): q = (t * 1.8 + k * 0.137) % 1; an = -0.75 + 0.5 * math.sin(k * 2.3); circle(c, 1130 + math.cos(an) * q * 620, 460 + math.sin(an) * q * 620, 10 + 26 * q, AQUA, 0.6 * (1 - q))
        T(c, "SPACESHIP: AIR RUSHES OUT", 860, 890, 86, "#ffffff", vis(t, L(0.02)))
        if m > 0:
            with Layer(c, m):
                vsky(c, VW, VH, t, 56); pt = t > L(0.88); home(c, 520, 480, 390, t, hole=not pt); x, y = 520 + 0.7 * 390, 480 - 0.26 * 390
                if pt: c.save(); c.translate(x, y); c.rotate(20); rrect(c, -48, -26, 96, 52, 14, CORAL); c.restore(); fig(c, x + 100, y + 160, 210, "wipe", t, flip=-1)
                else: [circle(c, x + 30 + ((t * 0.22 + k / 5) % 1) * 130, y - 20 * k * 0.3, 9 + 16 * ((t * 0.22 + k / 5) % 1), AQUA, 0.6 * (1 - ((t * 0.22 + k / 5) % 1))) for k in range(5)]
                C(c, "PRESSURE INSIDE ≈ OUTSIDE", 520, 900, vis(t, L(0.28)), 44, dot=AQUA); q = ease(prog(t, L(0.56), 2.5)); p = vis(t, L(0.54)); T(c, "THOUSANDS", 1400, 250, 110, ACCENT, p, 640); T(c, "OF HOURS TO LEAK", 1400, 365, 72, "#ffffff", p, 640); clock(c, 1400, 590, 120, (t * 0.7) % 1, p); C(c, "CITY-SIZED HOME · ONE STUDY", 1400, 800, p, 36, maxw=640)
    k_ = S.ls(2) if S.n() > 2 else 0
    def sink(t): return lerp(56, 50, prog(t, S.lt(2, 0.25), S.lt(2, 0.98) - S.lt(2, 0.25)))
    def w2(c, t, L):
        a = sink(t); vsky(c, VW, VH, t, a, dy=-(56 - a) * 34, ys=(0.66, 0.8, 0.94)); c.save(); c.translate(640, 480); c.rotate(-7 * prog(t, L(0.2), 1)); home(c, 0, 0, 380, t); c.restore(); T_ = 20 + 9.17 * (56 - a)
        for k in range(12): y = 1080 - ((t * 700 + k * 190) % 1300); line(c, 100 + k * 130, y, 100 + k * 130, y + 90, CREAM, 6, 0.5)
        T(c, f"≈{T_:.0f} °C", 1370, 360, 170, mix("#ffffff", HOT, (56 - a) / 6), 1, 620); CA(c, "≈9 °C HOTTER PER KM", 1360, 530, vis(t, L(0.5)), 42, colr=GOLDV, maxw=640); RM(c, 1360, 640, vis(t, L(0.12)), 34)
    def fall(t): return 50 * (1 - ease(prog(t, S.lt(3, 0.05), S.lt(3, 0.7) - S.lt(3, 0.05))))
    def w3(c, t, L):
        a = fall(t); vsky(c, VW, VH, t, a, ys=()); m = clamp((14 - a) / 12);
        if m > 0:
            c.save(); c.translate(0, 700 * (1 - ease(m))); surface(c, VW, VH, t); lander(c, 1250, 850, 230); c.restore()
        for k in range(24): y = 1200 - ((t * 1900 + k * 373) % 1500); line(c, (k * 211) % 1700, y, (k * 211) % 1700, y + 150, CREAM, 6, 0.4 * clamp(a / 10))
        cup = lerp(300, 830, ease(prog(t, L(0.05), L(0.7) - L(0.05)))); c.save(); c.translate(640, cup); c.rotate(t * 160 if a > 0.2 else 100); c.scale(1.7, 1.7); rrect(c, -45, -45, 90, 90, 18, "#e2694f"); rrect(c, -45, -45, 90, 16, 8, "#fff6e2"); line(c, -26, -14, -26, 26, "#ffffff", 8, 0.4); c.drawCircle(52, 0, 22, paint("#e2694f", 1, stroke=11)); c.restore(); T(c, "NOTHING TO CATCH YOU", 860, 130, 110, "#ffffff", vis(t, L(0.05)))
    def w4(c, t, L):
        vsky(c, VW, VH, t, 54, speed=2); y = 400 + 90 * math.sin(t * 1.5)
        for k in range(6): x = 160 + k * 290; up = k % 2; q = (t * 0.7 + k * 0.2) % 1; Y = lerp(860, 260, q) if up else lerp(260, 860, q); (k not in (3,)) and arrow(c, x, Y + (70 if up else -70), x, Y - (70 if up else -70), AQUA_D if up else HOT, 22, math.sin(q * math.pi))
        vega(c, 880, y, 105, t, tl=1.5); C(c, "SURPRISE CURRENTS: UP AND DOWN", 860, 90, vis(t, L(0.15)), 46); CA(c, "CARRY SPARE LIFT", 860, 980, vis(t, L(0.65)), 52)
    def w5(c, t, L):
        space(c, VW, VH, t); sx, sy = 480, 560; sun(c, sx, sy, 60, t, glow=0.6); c.drawCircle(sx, sy, 230, paint(GOLDV, 0.6, stroke=4)); c.drawCircle(sx, sy, 390, paint("#7fb6ff", 0.6, stroke=4)); q = ease(prog(t, L(0.3), 2)); q2 = ease(prog(t, L(0.72), 2)); ex, ey = orbit_xy(sx, sy, 390, 200); vx, vy = orbit_xy(sx, sy, 230, 20)
        for qq, col_, th0, th1, r0, r1 in ((q, AQUA, 200, 380, 390, 230), (q2, CORAL, 380, 640, 230, 390)):
            p = skia.Path()
            for k in range(61): u = k / 60 * qq; X, Y = orbit_xy(sx, sy, lerp(r0, r1, ease(u)), lerp(th0, th1, u)); p.moveTo(X, Y) if k == 0 else p.lineTo(X, Y)
            if qq > 0: c.drawPath(p, paint(col_, 1, stroke=10)); X, Y = orbit_xy(sx, sy, lerp(r0, r1, ease(qq)), lerp(th0, th1, qq)); circle(c, X, Y, 16, "#ffffff"); (r1 > 300 and qq > 0.97) and geo.globe(c, X, Y, 44, rot=60, tilt=18)
        geo.globe(c, ex, ey, 44, rot=20, tilt=18); vglobe(c, vx, vy, 36, -t * 15); T(c, "NO POPPING OUT FOR MILK", 1000, 80, 80, CREAM, vis(t, L(0.02)), 1700)
        for y, s, n, col_, f in ((330, "OUT", 110, AQUA, 0.45), (640, "BACK HOME", 300, CORAL, 0.75)): p = eout(prog(t, L(f), 1)); (p > 0) and (rrect(c, 1010, y + 60, 780 * n / 300 * p + 40, 90, 30, col_), T(c, f"{s}: {n * p:.0f} DAYS", 1010, y, 90, "#ffffff", p, 850, align="l"))
        C(c, "HAVOC STUDY · PATHS SIMPLIFIED", 1380, 960, vis(t, L(0.4)), 34, bg="#2a1526")
    def w6(c, t, L):
        vsky(c, VW, VH, t, 58, ys=(0.74, 0.86)); q = prog(t, L(0.24), 2.4); airship(c, 560, 420, 880, t); y = lerp(330, -900, ein(q)); rocket(c, 560, y, 260, t, 1 if q > 0 else 0); q > 0 and [circle(c, 560 + 40 * math.sin(k * 2.1), 330 - (330 - y) * k / 9, 40 + 5 * k, "#ffffff", 0.35 * (1 - prog(t, L(0.24) + 2, 2)), blur=16) for k in range(9)]
        C(c, "A ROCKET FROM A BALLOON", 560, 820, vis(t, L(0.15)), 46); p = vis(t, L(0.5))
        if p > 0:
            with Layer(c, p): panel(c, 1130, 170, 560, 760); f = eout(prog(t, L(0.55), 1.4)); rect(c, 1200, 250, 170, 560, "#ffffff", 0.18); rect(c, 1200, 250 + 560 * (1 - f * 60 / 70), 170, 560 * f * 60 / 70, CORAL); T(c, "≈60 T", 1530, 500, 100, CORAL, f, 290, stroke=0); text(c, "ROCKET HOME", 1530, 580, 36, "#ffffff", f, w=800, fam="Inter"); T(c, "70 T", 1530, 280, 70, CREAM, 1, 290, stroke=0); text(c, "ALL CARGO", 1530, 340, 34, "#ffffff", 1, w=800, fam="Inter"); text(c, "HAVOC STUDY", 1410, 880, 36, CREAM, 1, w=700, fam="Inter")
    run(c, W, H, t, S, [w0, w1, w2, w3, w4, w5, w6], [56, None, sink, fall, 54, None, None])

# ------------------------------------------------------------------ ANYONE HOME?
def germ(c, x, y, s, t, a=1.0):
    """imagined chain of cells"""
    c.save(); c.translate(x, y); c.rotate(40 * math.sin(t * 0.8)); [(circle(c, (k - 1) * 1.25 * s, 0.18 * s * math.sin(t * 3 + k), 0.72 * s, "#2f8f6a", a), circle(c, (k - 1) * 1.25 * s - 0.15 * s, 0.18 * s * math.sin(t * 3 + k) - 0.15 * s, 0.3 * s, "#8fe3b8", a)) for k in range(3)]; c.restore()

def b12v_life(c, W, H, t, S):
    def l0(c, t, L):
        vsky(c, VW, VH, t, 53); drop(c, 860, 520, 330 + 6 * math.sin(t * 2));
        for k in range(4): germ(c, 860 + 180 * math.cos(t * 0.5 + k * 1.6), 520 + 150 * math.sin(t * 0.6 + k * 1.6), 40, t + k, vis(t, L(0.35) + 0.2 * k))
        T(c, "?", 860, 520, 300, "#ffffff", vis(t, L(0.6))); C(c, "IMAGINED", 860, 940, vis(t, L(0.4)), 40)
    def l1(c, t, L):
        space(c, VW, VH, t); vglobe(c, 1470, 250, 190, -t * 10); dish(c, 300, 960, 330);
        for k in range(4): q = (t * 0.5 + k / 4) % 1; x, y = lerp(1330, 420, q), lerp(330, 640, q); c.drawCircle(x, y, 30 + 40 * q, paint(AQUA, 0.7 * (1 - q), stroke=6))
        p = pop(t, L(0.3)); T(c, "2020", 330, 190, 150, ACCENT, vis(t, L(0.02))); p > 0 and (mol(c, 900, 470, 130 * eback(p), "PH3", 12 * math.sin(t * 1.4)), T(c, "PHOSPHINE", 900, 750, 120, "#ffffff", p, 800)); C(c, "ON EARTH: MICROBES + INDUSTRY", 960, 900, vis(t, L(0.65)), 44, bg="#2a1526", dot=GREEN)
    def l2(c, t, L):
        vsky(c, VW, VH, t, 52, night=1.0); T(c, "SAME SIGNAL, TWO READINGS", 860, 110, 90, "#ffffff", vis(t, L(0.02))); panel(c, 140, 210, 1440, 260); p = skia.Path()
        for k in range(200): u = k / 199; x = 180 + 1360 * u; y = 310 + 130 * math.exp(-((u - 0.5) / 0.045) ** 2) + 9 * math.sin(k * 1.7) + 7 * math.sin(k * 0.61 + t * 2); p.moveTo(x, y) if k == 0 else p.lineTo(x, y)
        c.drawPath(p, paint(ACCENT, 1, stroke=7))
        for k, (x, m_, s, f) in enumerate(((500, "PH3", "PHOSPHINE?", 0.1), (1220, "SO2", "SULFUR DIOXIDE?", 0.38))): q = pop(t, L(f)); q > 0 and (mol(c, x, 640, 82 * eback(q), m_, 8 * math.sin(t + k)), C(c, s, x, 820, q, 48))
        C(c, "OTHER TELESCOPES STRUGGLED TO SEE IT", 860, 960, vis(t, L(0.72)), 44, dot=HOT); ILL(c, 1400, 250, vis(t, 0), "SCHEMATIC", 30)
    def l3(c, t, L):
        space(c, VW, VH, t); vglobe(c, 860, 1250, 620, -t * 5, light=(-0.4, 0.8, 0.45)); T(c, "2024", 300, 140, 150, ACCENT, vis(t, L(0))); p = eout(prog(t, L(0.12), 1.5));
        for k, (h, s, col_) in enumerate(((3.4, "2020", GOLDV), (470, "NEW", AQUA))): rrect(c, 200 + 210 * k, 760 - h * p, 150, h * p, min(14, h / 2), col_); C(c, s, 275 + 210 * k, 815, 1, 36, bg="#2a1526")
        C(c, "≈140× THE DATA, EACH RUN", 380, 900, vis(t, L(0.2)), 36, bg="#2a1526", maxw=700); q = pop(t, L(0.32)); q > 0 and (mol(c, 900, 380, 95 * eback(q), "NH3", 10 * math.sin(t)), C(c, "HINTS OF AMMONIA", 900, 560, q, 40, bg="#2a1526")); stamp(c, "PRELIMINARY", 1420, 330, prog(t, L(0.48), 0.3), 1, color=CORAL, rot=-8, size=88); T(c, "NO PROOF OF LIFE", 1330, 720, 100, "#ffffff", vis(t, L(0.72)), 860)
    def l4(c, t, L):
        vsky(c, VW, VH, t, 62, ys=(0.55, 0.7, 0.86)); d = vis(t, L(0.2)); rng = random.Random(6)
        for k in range(7): oval(c, 200 + k * 230 + 40 * math.sin(t * 0.4 + k), 640 + 60 * math.sin(k * 2), 190, 40, "#5a2a5e", 0.5 * d, blur=22)
        for k in range(12): x = 130 + k * 130; q = (t * 0.6 + k * 0.29) % 1; stop = k % 2 == 0; y1 = 640 if stop else 1040; Y = lerp(-60, y1, q); line(c, x, Y - 130, x, Y, "#fff3a8", 12, 0.95 if not stop else 0.95 * (1 - q ** 4)); stop and q > 0.85 and circle(c, x, 640, 36, "#c08aff", 0.7, blur=10)
        T(c, "≈ HALF THE SUN'S ENERGY ABSORBED", 860, 140, 84, "#ffffff", vis(t, L(0.32))); T(c, "BY WHAT?", 860, 420, 180, ACCENT, vis(t, L(0.7))); C(c, "UNKNOWN UV ABSORBER", 860, 940, vis(t, L(0.45)), 44, dot="#c08aff")
    def l5(c, t, L):
        q = prog(t, L(0.42), L(0.98) - L(0.42)); up = ease(prog(t, L(0.62), 2.2)); m = subp(t, L(0.8)); vsky(c, VW, VH, t, lerp(54, 68, up), ys=(0.7, 0.82, 0.94), dy=up * 500); y = 330 + up * 900; vega(c, 700, y, 170, t, tl=0.8)
        rk = lerp(640, 300, up); rocket(c, 1050, rk, 300, t, 1 if t > L(0.62) else 0, a=vis(t, L(0.55))); c.drawPath(poly([(700, y + 190), (1050, y + 330), (1050, y + 350), (700, y + 210)]), paint(UMBER, 0.6 * vis(t, L(0.55)) * (1 - up)))
        for k in range(12): qq = (t * 0.5 + k / 12) % 1; (t > L(0.42) and up < 0.5) and drop(c, 700 + math.cos(k) * 420 * (1 - qq), y + 330 + math.sin(k * 1.7) * 260 * (1 - qq), 15, qq)
        C(c, "1 · CATCH DROPLETS", 370, 880, vis(t, L(0.44)), 42); C(c, "2 · LAUNCH", 860, 880, vis(t, L(0.62)), 42); C(c, "CHRISTOPHER CARR · GEORGIA TECH", 860, 90, vis(t, L(0.18)), 40, dot=ACCENT)
        if m > 0:
            with Layer(c, m):
                space(c, VW, VH, t); geo.globe(c, 430, 600, 330, rot=t * 6 + 60, tilt=18); q = ease(prog(t, L(0.8), 1.3)); x, y = lerp(1700, 720, q), lerp(60, 420, q); line(c, x, y, x + 300, y - 110, CORAL, 24, 0.5, blur=8); c.save(); c.translate(x, y); c.rotate(-20); c.drawPath(poly([(-60, 30), (60, 30), (34, -40), (-34, -40)]), paint("#fff6e2")); oval(c, 0, 32, 64, 16, "#8a4a1a"); c.restore()
                rrect(c, 1180, 420, 300, 420, 30, "#ffffff", 0.18); rrect(c, 1180, 420, 300, 420, 30, "#ffffff", stroke=8); drop(c, 1330, 670, 90); C(c, "3 · A LAB ON EARTH", 1330, 930, 1, 46, bg="#2a1526")
    run(c, W, H, t, S, [l0, l1, l2, l3, l4, l5], [53, None, None, None, None, None])

# ------------------------------------------------------------------ TWIST
def b12v_twist(c, W, H, t, S):
    def t0(c, t, L):
        space(c, VW, VH, t); geo.globe(c, 500, 540, 300, rot=t * 6 - 20, tilt=14); q = ease(prog(t, L(0.62), 1.6)); vglobe(c, 1400, 540, 285, -t * 6, kind="wet"); vglobe(c, 1400, 540, 285, -t * 6, a=q); T(c, "TWINS?", 950, 130, 150, "#ffffff", vis(t, L(0.15))); C(c, "EARTH", 500, 930, 1, 44, bg="#2a1526"); C(c, "VENUS, IMAGINED WITH WATER", 1400, 930, 1 - prog(t, L(0.55), 0.4), 38, bg="#2a1526"); C(c, "VENUS TODAY", 1400, 930, prog(t, L(0.62) + 1.2, 0.4), 44, bg="#2a1526")
    def t1(c, t, L):
        space(c, VW, VH, t); vglobe(c, 960, 330, 210, -t * 6, kind="wet"); vglobe(c, 960, 330, 210, -t * 6, a=ease(prog(t, L(0.78), 1))); X = lambda g: lerp(180, 1740, (4.5 - g) / 4.5); p = eout(prog(t, L(0.02), 1.2)); rrect(c, 180, 700, 1560 * p, 44, 22, "#ffffff", 0.25)
        for g, s in ((4.5, "4.5 BILLION YEARS AGO"), (3, "3"), (0, "TODAY")): line(c, X(g), 684, X(g), 762, "#ffffff", 6, p); C(c, s, X(g), 820, p, 36, bg="#2a1526")
        g = lerp(4.5, 3.75, prog(t, L(0.05), L(0.48) - L(0.05))) if t < L(0.48) else (lerp(3.75, 3.45, prog(t, L(0.48), L(0.75) - L(0.48))) if t < L(0.75) else lerp(3.45, 0, ease(prog(t, L(0.75), L(1) - L(0.75))))); line(c, X(g), 660, X(g), 780, ACCENT, 8, p); circle(c, X(g), 660, 17, ACCENT, p)
        q = pop(t, L(0.48)); xa, xb = X(3.75), X(3.45); rrect(c, xa, 690, (xb - xa) * eout(q), 64, 14, AQUA, q); T(c, "IF EVER: ≈300 MILLION YEARS", 700, 600, 72, AQUA, q, 1100); CA(c, "ENDED MORE THAN 3 BILLION YEARS AGO", 960, 930, vis(t, L(0.75)), 46, colr=CORAL); C(c, "MODEL ESTIMATE · 2026 · PLACEMENT ILLUSTRATIVE", 960, 1020, vis(t, L(0.12)), 32, bg="#2a1526")
    def t2(c, t, L):
        m = vis(t, L(0.5));
        for k in range(2):
            c.save(); c.clipRect(skia.Rect.MakeLTRB(960 * k, 0, 960 + 960 * k, 1080)); top, bot = (("#a3501a", "#e8a24c"), ("#5fa8d8", "#d6eef8"))[k]; c.drawRect(skia.Rect.MakeLTRB(960 * k, 0, 960 + 960 * k, 1080), paint(shader=lin(0, 0, 0, 1080, [(0, top, 1), (1, bot, 1)]))); x = 480 + 960 * k
            c.drawPath(poly([(x - 460, 1080), (x - 90, 560), (x + 90, 560), (x + 460, 1080)]), paint("#6a2f12" if k == 0 else "#4a5a50")); oval(c, x, 562, 90, 20, HOT)
            for j in range(16): q = (t * 0.22 + j / 16) % 1; wet = j == 3 if k == 0 else j % 5 != 0; circle(c, x + math.sin(j * 2.4 + t * 0.5) * (40 + 220 * q), 540 - q * 470, 30 + 75 * q, "#ffffff" if wet else ("#7a3a14" if k == 0 else "#8a93a8"), 0.62 * (1 - q), blur=12)
            c.restore()
        rect(c, 954, 0, 12, 1080, "#fff6e2"); C(c, "VENUS", 480, 90, 1, 50); C(c, "EARTH", 1440, 90, 1, 50); T(c, "≤6% WATER", 480, 800, 130, ACCENT, vis(t, L(0.36)), 860); T(c, "MOSTLY STEAM", 1440, 800, 110, "#ffffff", m, 860); CA(c, "SO PROBABLY NEVER ANY OCEANS", 960, 960, vis(t, L(0.72)), 52, colr=GOLDV); C(c, "CAMBRIDGE · 2024", 960, 200, vis(t, L(0.05)), 38)
    def t3(c, t, L):
        q = ease(prog(t, L(0.35), 2)); space(c, VW, VH, t); vglobe(c, 960, 1560 - 100 * q, 1000, -t * 3, light=(-0.4, 0.85, 0.4))
        with Layer(c, q): vsky(c, VW, VH, t, 57, sun=(1540, 200, 70)); home(c, 960, 480, 480, t)
        T(c, "NOT IN THE PAST.", 960, 400, 130, CREAM, vis(t, L(0.02), L(0.4))); T(c, "RIGHT NOW, UP HERE", 960, 960, 130, ACCENT, vis(t, L(0.6)))
    def t4(c, t, L):
        a = 60 - 40 * prog(t, L(0), L(1) - L(0)); vsky(c, VW, VH, t, a, ys=(0.66, 0.8, 0.94), dy=-(60 - a) * 34 + 200, deck=clamp((a - 38) / 8)); x, y = 640 + 30 * math.sin(t * 1.2), 560
        for k in range(12): Y = 1080 - ((t * 420 + k * 190) % 1300); line(c, 100 + k * 130, Y, 100 + k * 130, Y + 70, CREAM, 6, 0.4)
        p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x - 230, y - 420, x + 230, y - 110), 180, 180); p.close(); c.drawPath(p, paint(CORAL)); [line(c, x + d, y - 265, x, y - 70, UMBER, 5) for d in (-225, -80, 80, 225)]
        c.drawCircle(x, y, 95, paint(shader=rad(x - 30, y - 40, 170, [(0, "#ffffff", 1), (0.6, "#c9b184", 1), (1, "#6a4a2a", 1)]))); rrect(c, x - 112, y - 12, 224, 26, 12, "#8a93a8"); T(c, "DAVINCI", 1330, 330, 170, "#ffffff", vis(t, L(0.12)), 700); C(c, "PLANNED NASA PROBE", 1330, 470, vis(t, L(0.05)), 44, dot=ACCENT); T(c, "ALWAYS DRY?", 1330, 660, 110, ACCENT, vis(t, L(0.7)), 700); ILL(c, 640, 960, vis(t, L(0.2)))
    run(c, W, H, t, S, [t0, t1, t2, t3, t4], [None, None, None, None, None])

# ================================================================== SHORTS (1080 x 1920, content 384..1114)
def b12v_sbubble(c, W, H, t, S):
    def d(c, t, L):
        if S.opts.get("mode") == "hook":
            vsky(c, W, H, t, 56, sun=(880, 520, 50)); q = eout(prog(t, 0, 0.9)); home(c, 540, lerp(960, 745, q), 410, t); [arrow(c, 300 + 240 * k, 1110, 300 + 240 * k, 1050 - 10 * math.sin(t * 5 + k), AQUA_D, 16, q) for k in range(3)]; return
        vsky(c, W, H, t, 53, ys=(0.72, 0.84)); co2sea(c, W, 420, 1110, t, 30, 22); q = ease(prog(t, L(0.42), 1.6)); y = lerp(890, 700, q) + 10 * math.sin(t * 1.7); bubble(c, 540, y, 195, t)
        C(c, "CO₂: HEAVY", 220, 440, vis(t, L(0.12)), 44, dot="#4a4a55"); C(c, "BREATHABLE AIR: LIGHTER", 540, 1050, vis(t, L(0.45)), 44, dot=AQUA); arrow(c, 860, 900, 860, 640, AQUA_D, 24, q);
        CA(c, "IT FLOATS", 830, 440, vis(t, L(0.6)), 48)
    srun(c, W, H, t, S, d)

def b12v_sground(c, W, H, t, S):
    def d(c, t, L):
        surface(c, W, H, t, 0.46); q = ease(prog(t, L(0.5), 1.8)); ingot(c, 700, 1080, 210, q); n = lerp(20, 467, ease(prog(t, 0.1, L(0.55)))); thermometer(c, 190, 790, 480, n, tmax=500, tmin=0, label=False); T(c, f"{n:.0f} °C", 680, 560, 170, ACCENT, 1, 660); C(c, "MELTS LEAD", 700, 760, vis(t, L(0.75)), 56, dot=HOT)
    srun(c, W, H, t, S, d)

def b12v_sup(c, W, H, t, S):
    def d(c, t, L):
        q = ease(prog(t, 0.05, L(0.42))); a = 56 * q; v = math.sin(q * math.pi)
        if a < 9: fill_bg(c, W, H, "#8a3a10", "#8a3a10"); c.save(); c.translate(0, a * 200); surface(c, W, H, t, 0.46); c.restore()
        else: vsky(c, W, H, t, a, dy=max(0, (46 - a) * 30), sun=(250, 520, 46, clamp((a - 45) / 8)))
        for k in range(24): x = (k * 163) % 1080; y = ((k * 373) + t * 3000) % 2300 - 200; line(c, x, y, x, y + 240 * v, CREAM, 6, 0.4 * v)
        cabin(c, 300, 800 + 6 * math.sin(t * 2), 250, t, prog(t, L(0.6), 0.5)); T(c, f"{a:.0f} KM", 740, 500, 130, "#ffffff", 1, 540); T(c, "≈20 °C", 740, 720, 160, AQUA, vis(t, L(0.38)), 560); C(c, "JUST OVER HALF", 740, 890, vis(t, L(0.62)), 44, maxw=540); C(c, "EARTH'S PRESSURE", 740, 985, vis(t, L(0.7)), 44, maxw=540)
    srun(c, W, H, t, S, d)

def b12v_svega(c, W, H, t, S):
    def d(c, t, L):
        n = ease(prog(t, L(0.4), 1)); vsky(c, W, H, t, 54, night=n, speed=2.5); vega(c, 270, 600 + 20 * math.sin(t * 1.3), 130, t, tl=1.3); vega(c, 500, 520 + 20 * math.sin(t * 1.1 + 2), 80, t + 1, tl=1.3)
        for k in range(8): q = (t * 1.2 + k * 0.23) % 1; line(c, 1100 - q * 1300, 420 + k * 85, 1220 - q * 1300, 420 + k * 85, "#ffffff", 6, 0.35)
        h = 46 * ease(prog(t, L(0.45), L(0.98) - L(0.45))); T(c, f"{h:.0f}+", 850, 690, 200, ACCENT, vis(t, L(0.42)), 400); T(c, "HOURS", 850, 850, 96, "#ffffff", vis(t, L(0.42)), 460); C(c, "FILLED WITH HELIUM", 700, 1040, vis(t, L(0.3)), 44, dot=AQUA)
    srun(c, W, H, t, S, d)

def b12v_sacid(c, W, H, t, S):
    def d(c, t, L):
        q = prog(t, L(0.72), 1.6); vsky(c, W, H, t, 56 - 14 * ease(q), dy=-ease(q) * 260); rng = random.Random(3)
        for k in range(24): drop(c, rng.random() * 1080, (rng.random() * 1900 + t * 90) % 1900, rng.uniform(12, 44), 0.85)
        home(c, 720, 640 + 260 * ein(q), 290, t); fig(c, 230, 1100, 560, "wave" if q <= 0 else "up", t); C(c, "SULFURIC ACID", 700, 440, vis(t, L(0.18), L(0.5)), 52, dot=GOLDV); C(c, "COVER YOUR SKIN", 700, 440, vis(t, L(0.5), L(0.72)), 52, dot=AQUA); C(c, "NEVER SINK", 700, 440, vis(t, L(0.74)), 58, dot=HOT); arrow(c, 990, 900, 990, 1070, HOT, 22, q)
    srun(c, W, H, t, S, d)

# ------------------------------------------------------------------ A DAY LONGER THAN A YEAR
@lru_cache(maxsize=4)
def town_img(W, night):
    """a hillside town for the bottom of the frame; drawn once by day and once by night"""
    s = buf(W, 460); c = s.getCanvas(); c.clear(skia.ColorTRANSPARENT); rng = random.Random(12); g = ("#b4553f", "#8c3c3a", "#5e2734") if not night else ("#1a1444", "#130e36", "#0b0826")
    hills(c, W, 120, 40, g[0], 81, H=460); x = -20
    while x < W:
        w, h = rng.uniform(56, 100), rng.uniform(90, 230); rect(c, x, 270 - h, w, h + 60, mix(g[1], "#ffd9a0" if not night else "#2a2470", rng.uniform(0.1, 0.4)))
        for a in range(2):
            for b in range(int(h / 42)): rect(c, x + w * (0.2 + 0.38 * a), 270 - h + 16 + b * 40, w * 0.2, 20, "#ffe9b8" if not night else ("#ffd97a" if rng.random() < 0.7 else "#2a2470"), 0.9)
        x += w + rng.uniform(6, 40)
    hills(c, W, 290, 24, g[1], 82, H=460)
    for k in range(9): tree(c, 40 + k * 126 + rng.uniform(-20, 20), 340, rng.uniform(80, 130), mix(g[2], "#3f8f5a" if not night else "#0f3a3a", 0.55), g[2])
    hills(c, W, 370, 16, g[2], 83, H=460); return s.makeImageSnapshot()

def half_sky(c, W, H, t, f=0.5, town=True):
    """left = day (coral/peach), right = night (indigo), soft terminator at f*W"""
    c.drawPaint(paint(shader=lin(0, 0, W, 0, [(0, "#ffb37a", 1), (clamp(f - 0.22, 0.01, 0.97), "#ff8a66", 1), (clamp(f, 0.02, 0.98), "#7a3f78", 1), (clamp(f + 0.2, 0.03, 0.99), "#1e1850", 1), (1, "#0d0a2a", 1)])))
    c.save(); c.clipRect(skia.Rect.MakeLTRB(clamp(f + 0.05) * W, 0, W, H)); stars(c, W, H, t, 0.8, seed=124); c.restore()
    c.drawRect(skia.Rect.MakeLTRB(0, 0.6 * H, W, H), paint(shader=lin(0, 0.6 * H, 0, H, [(0, "#0d0a2a", 0), (1, "#0d0a2a", 0.75)])))
    if town:
        c.drawImage(town_img(W, True), 0, H - 440); c.saveLayer(None, None); c.drawImage(town_img(W, False), 0, H - 440)
        p = paint(shader=lin((f - 0.12) * W, 0, (f + 0.12) * W, 0, [(0, "#000000", 1), (1, "#000000", 0)])); p.setBlendMode(skia.BlendMode.kDstIn); c.drawPaint(p); c.restore()

def bike(c, x, y, s, t):
    for sg in (-1, 1): c.drawCircle(x + sg * 0.62 * s, y - 0.36 * s, 0.36 * s, paint("#fff6e2", 1, stroke=0.06 * s)); an = t * 9; [line(c, x + sg * 0.62 * s, y - 0.36 * s, x + sg * 0.62 * s + 0.34 * s * math.cos(an + k * 2.1), y - 0.36 * s + 0.34 * s * math.sin(an + k * 2.1), "#fff6e2", 0.02 * s, 0.8) for k in range(3)]
    P = lambda *q: [line(c, x + a * s, y + b * s, x + d * s, y + e * s, CORAL, 0.07 * s) for a, b, d, e in q]; P((-.62, -.36, -.2, -.85), (-.2, -.85, .42, -.85), (.42, -.85, -.02, -.36), (-.02, -.36, -.62, -.36), (-.02, -.36, -.24, -.95), (.62, -.36, .38, -1.02)); line(c, x + .38 * s, y - 1.02 * s, x + .56 * s, y - 1.06 * s, UMBER, .06 * s); an = t * 7
    for k in (0, math.pi): fx, fy = x - .02 * s + .16 * s * math.cos(an + k), y - .3 * s + .16 * s * math.sin(an + k); kx, ky = (x - .24 * s + fx) / 2 + .2 * s, (y - 1.0 * s + fy) / 2; line(c, x - .24 * s, y - 1.02 * s, kx, ky, "#26345e", .13 * s); line(c, kx, ky, fx, fy, "#26345e", .11 * s)
    line(c, x - .24 * s, y - 1.05 * s, x + .1 * s, y - 1.55 * s, "#2fa9ad", .24 * s); line(c, x + .08 * s, y - 1.5 * s, x + .5 * s, y - 1.1 * s, "#2fa9ad", .1 * s); circle(c, x + .2 * s, y - 1.82 * s, .19 * s, "#8a5a3c"); p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x, y - 2.05 * s, x + .4 * s, y - 1.65 * s), 170, 195); p.close(); c.drawPath(p, paint(ACCENT))

def flat_map(c, x, y, w, t, f, a=1.0):
    """world map with a moving night half: f = longitude fraction of the evening terminator"""
    bb = (-180, -60, 180, 80); rr = geo.map_rect(bb, x, y, width=w); c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(*rr), 24, 24)); geo.draw_map(c, bb, rr, land="#f0b070", sea="#3f7fb8")
    for k in (-1, 0, 1): x0 = rr[0] + (f + k) * rr[2]; c.drawRect(skia.Rect.MakeXYWH(x0, rr[1], rr[2] / 2, rr[3]), paint(shader=lin(x0, 0, x0 + rr[2] / 2, 0, [(0, "#0d0a2a", 0), (0.08, "#0d0a2a", 0.82), (0.92, "#0d0a2a", 0.82), (1, "#0d0a2a", 0)])))
    c.restore(); rrect(c, rr[0], rr[1], rr[2], rr[3], 24, "#fff6e2", 0.9, stroke=6); return rr

def b12v_long(c, W, H, t, S):
    _ST["bg"] = "#1c1648"; m = S.opts.get("mode")
    def d(c, t, L):
        if m == "hook":
            half_sky(c, W, H, t, 0.5 + 0.05 * math.sin(t * 0.8)); k = eout(prog(t, L(0.5), 0.8)); vglobe(c, lerp(540, 290, k), 770, lerp(280, 200, k), -t * 16, light=(-0.95, 0.15, 0.3));
            if k > 0: geo.globe(c, lerp(1300, 790, k), 770, 200, rot=t * 14, tilt=14); T(c, "EARTH?", 790, 1040, 70, "#ffffff", k, stroke_col=INDIGO)
            T(c, "VENUS", lerp(540, 290, k), lerp(1100, 1040, k), 70, "#ffffff", 1, stroke_col=INDIGO)
        elif m == "spin":
            half_sky(c, W, H, t, 0.45); q = prog(t, L(0.1), L(0.55) - L(0.1)); vglobe(c, 270, 640, 190, -t * 14 - 20); spin_arrow(c, 270, 660, 232, -1, CORAL); T(c, f"{243 * ease(q):.0f}", 270, 940, 130, "#ffffff", 1, stroke_col=INDIGO); C(c, "DAYS: 1 SPIN", 270, 1050, 1, 42, maxw=480)
            q = ease(prog(t, L(0.55), L(0.95) - L(0.55))); p = vis(t, L(0.5)); sun(c, 800, 640, 60, t, p, 0.6); c.drawCircle(800, 640, 190, paint(ACCENT, 0.4 * p, stroke=6)); pp = skia.Path(); pp.addArc(skia.Rect.MakeLTRB(610, 450, 990, 830), 90, -360 * q); c.drawPath(pp, paint(ACCENT, p, stroke=12)); x, y = orbit_xy(800, 640, 190, -90 + 360 * q); vglobe(c, x, y, 38, 0, a=p); T(c, f"{225 * q:.0f}", 800, 940, 130, ACCENT, p, stroke_col=INDIGO); C(c, "DAYS: 1 YEAR", 800, 1050, p, 42, maxw=480)
        elif m == "sunrise":
            q = prog(t, L(0.38), L(0.95) - L(0.38)); half_sky(c, W, H, t, 0.5); cx, cy = 330, 760; vsun(c, 540, 470, 0, 0); c.save(); vglobe(c, cx, cy, 230, -360 * q * 0.5, light=(-1, 0.05, 0.1), amb=0.1); spin_arrow(c, cx, cy + 10, 280, -1, CORAL, vis(t, L(0.15))); c.restore(); C(c, "BACKWARDS", cx, 1070, vis(t, L(0.2)), 46, dot=CORAL, maxw=500)
            rrect(c, 640, 480, 400, 560, 30, "#0d0a2a"); c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(640, 480, 1040, 1040), 30, 30)); e = math.sin(2 * math.pi * q); n = clamp(0.5 - e * 1.6); c.drawRect(skia.Rect.MakeLTRB(640, 480, 1040, 1040), paint(shader=lin(0, 480, 0, 900, [(0, mix("#ff8a66", "#0d0a2a", n), 1), (1, mix("#ffd9a0", "#2a2060", n), 1)]))); vsun(c, 840 - 160 * math.cos(2 * math.pi * q), 900 - 270 * e, 44); rect(c, 640, 900, 400, 140, "#5a2a4a"); hills(c, W, 905, 12, "#5a2a4a", 75, H=1040); c.restore(); rrect(c, 640, 480, 400, 560, 30, "#fff6e2", stroke=8); T(c, f"DAY {117 * q:.0f}", 840, 975, 84, ACCENT, 1, 360, stroke_col=INDIGO)
        elif m == "earth":
            f = 0.12 + 0.75 * prog(t, 0, S.dur); half_sky(c, W, H, t, 0.5); rr = flat_map(c, 540, 660, 1000, t, f); p = vis(t, L(0.42)); w = 480 * eout(prog(t, L(0.45), 1)); rrect(c, 50, 950, max(1, w), 130, 24, "#ffb37a", p); T(c, "58 LIGHT", 290, 1015, 74, "#ffffff", p, 440, stroke_col=INDIGO); p = vis(t, L(0.75)); w = 480 * eout(prog(t, L(0.75), 0.8)); rrect(c, 550, 950, max(1, w), 130, 24, "#2a2060", p); T(c, "58 DARK", 790, 1015, 74, "#ffffff", p, 440, stroke_col=INDIGO); C(c, "OUR ROUGH MATH", 540, 435, vis(t, 0.3), 38, dot=CORAL)
        elif m == "bike":
            q = subp(t, L(0.34)); half_sky(c, W, H, t, 0.35)
            for k in range(3): p = pop(t, L(0.0) + 0.5 * k); x = 200 + 340 * k; p > 0 and (rrect(c, x - 150, 560, 300, 380, 30, "#1c1648", 0.92 * p), c.save(), c.clipRect(skia.Rect.MakeLTRB(x - 150, 560, x + 150, 800)), vsun(c, x, 800 - 70 * eout(p), 66, p), c.restore(), line(c, x - 120, 800, x + 120, 800, "#fff6e2", 8, p), T(c, str(k + 1), x, 875, 90, "#ffffff", p, stroke_col=INDIGO))
            C(c, "3 SUNRISES A YEAR", 540, 1040, vis(t, L(0.2)), 54, dot=ACCENT)
            if q > 0:
                with Layer(c, q):
                    f = 0.62 - 0.05 * prog(t, L(0.34), 5) ; c.save(); c.scale(-1, 1); c.translate(-W, 0); half_sky(c, W, H, t, f, town=False); c.restore(); vsun(c, 960, 930, 70); hills(c, W, 1005, 14, "#4a2c66", 76, H=1920); [hills(c, W, 1260 + 190 * k, 46, ("#3c2459", "#2e1b4b", "#1f123a")[k], 77 + k, H=1920) for k in range(3)]; [pine(c, (90 + 170 * k - t * 70) % 1300 - 110, 1500 + 30 * (k % 2), 200 + 40 * (k % 3), "#26153f") for k in range(8)]
                    for k in range(9): x = 1100 - ((t * 420 + k * 150) % 1350); line(c, x, 1060, x + 80, 1060, "#ffb37a", 8, 0.6)
                    bike(c, 560 + 30 * math.sin(t), 1050, 230, t); T(c, "14 KM/H", 330, 500, 120, ACCENT, vis(t, L(0.62)), 600, stroke_col=INDIGO); C(c, "OUR ROUGH MATH", 250, 610, vis(t, L(0.5)), 38, dot=CORAL)
        else:
            q = ease(prog(t, L(0.25), 1.8)); fill_bg(c, W, H, "#0d0a2a", "#3a2358"); stars(c, W, H, t, 0.9, seed=125); vsun(c, 540, 330, 0, 0); c.save(); c.translate(540, 1300); c.rotate(90); geo.globe(c, 0, 0, 460, rot=10 + t * 2, tilt=0, light=(-0.95, 0, 0.35)); c.restore()
            for k in range(9): x = 250 + k * 72; Y = 440 + ((t * 300 + k * 47) % 330); line(c, x, Y - 60, x, Y, "#ffe9a8", 10, 0.85)
            sh = 1 + 0.03 * math.sin(t * 2)
            for k in range(11): an = math.radians(222 + k * 9.6); r = 490; x = 540 + r * math.cos(an); y = 1300 + r * math.sin(an); circle(c, x, y, (62 + 16 * math.sin(k * 2.3)) * q * sh, mix("#fff6e2", "#ffd9c0", (k % 3) / 3))
            [arrow(c, 540 + sg * 130, 730, 540 + sg * 330, 520, "#ffe9a8", 18, vis(t, L(0.5))) for sg in (-1, 1)]; C(c, "CLOUD PARASOL", 540, 1060, vis(t, L(0.52)), 54, dot="#ffffff"); C(c, "COOLER PLANET", 540, 945, vis(t, L(0.82)), 50, bg=AQUA_D)
    srun(c, W, H, t, S, d); _ST["bg"] = UMBER

SCENES = {k: v for k, v in list(globals().items()) if k.startswith("b12v_") and callable(v)}
