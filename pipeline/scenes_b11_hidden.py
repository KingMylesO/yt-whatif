"""Batch 11 scenes: What If There's a Hidden Planet Beyond Neptune? (+ teaser, rogue-planet and stretched-orbit Shorts).

Look "dark ice": near-black navy skies with a faint icy SEARCH GRID, ICE-white/FROST-blue orbits, a hot PINK for the hidden
planet and its "tug" lines (dashed pink lines from the ghost planet to the objects it may be pulling), SUN-gold for the Sun and
LAVENDER for "unknown / our rough math". Motifs: the BLINK COMPARATOR (two exposures of the same star patch flicking, one dot
moving: Tombaugh 1930 -> Rubin/THOR 2026), and ORBIT ELLIPSES drawn from a focus (Kepler) with tug lines.
short_b11_rogue has its own "rogue" look (infrared ember on maroon-black); short_b11_orbit has a warm "orb" sunlight look.
Every scene draws on a virtual 1920x1080 stage (Stage). In Shorts the stage is scaled into the 0.255H..0.58H band and text sizes
are multiplied by ts=1.75. Scenes are time-ordered panels; Shorts pick panels by name with opts["seq"].
"""
from common2 import *
import scenes_b3_kit as kit

VW, VH = 1920, 1080
ICE = "#d8f1ff"; FROST = "#7cc4ff"; PINK = "#ff5fa2"; PINK2 = "#ffb3d2"; SUNC = "#ffd36b"; LAV = "#b8a6ff"; DIM = "#8ea3c0"
INK = "#050b16"; GRIDC = "#21416a"; NEP = "#3f6fe0"; URA = "#7fd6d0"; PLU = "#c9a98a"; SED = "#d0674d"
EMBER = "#ff7a3d"; EMBER2 = "#ffc29a"; VIO = "#c9a0ff"
AMB = "#ffb13b"; AMB2 = "#ffe1a8"; EBLUE = "#4fa8ff"; MARS = "#e0643a"
PAL = dict(accent=PINK, chip="#0b1a30", title2=PINK)
PAL_R = dict(accent=EMBER, chip="#2a0c12", title2=EMBER)
PAL_O = dict(accent=AMB, chip="#2a1a3a", title2=AMB)
CHIPS = {"hp": "#0a1a2e", "rogue": "#24090f", "orb": "#22163a"}
ACC = {"hp": PINK, "rogue": EMBER, "orb": AMB}
_LK = ["hp"]

# ------------------------------------------------------------------ stage + text helpers (pattern from batch 10)
class Stage:
    def __init__(self, c, S): self.c, self.S = c, S
    def __enter__(self):
        c, S = self.c, self.S; c.save()
        if S.P:
            sc = S.W * 0.96 / VW
            top = 0.255 * S.H + (0.325 * S.H - VH * sc) / 2
            c.translate(S.W * 0.02, top); c.scale(sc, sc)
        else:
            sc = S.W / VW; c.scale(sc, sc)
        return 1.75 if S.P else 1.0
    def __exit__(self, *e): self.c.restore()

def C(c, s, x, y, p, ts, size=34, **kw):
    kw.setdefault("bg", CHIPS[_LK[0]])
    size *= ts
    def width(sz):
        f = sz * 1.15; return tw(s, f, 700, "Inter") + 2 * f * 0.62 + (f * 0.9 if kw.get("dot") else 0)
    while width(size) > 1840 and size > 12: size *= 0.95
    wd = width(size); al = kw.get("align", "c")
    left = x - wd / 2 if al == "c" else (x if al == "l" else x - wd)
    x += max(0, 30 - left) - max(0, left + wd - 1890)
    chip(c, s, x, y, p, size, **kw)

def CY(c, s, x, y, p, ts, size=34):
    C(c, s, x, y, p, ts, size=size, bg=ACC[_LK[0]], fg=INK, a=1)

def RM(c, x, y, p, ts, size=26):
    C(c, "OUR ROUGH MATH", x, y, p, ts, size=size, dot=LAV)

def T(c, s, x, y, size, ts, colr="#ffffff", a=1.0, w=900, maxw=1800, **kw):
    if a <= 0.003: return
    fam = kw.pop("fam", "Inter Display")
    sz = fit(s, maxw * (1.0 if ts == 1 else 1.05), size * ts, w, fam)
    text(c, s, x, y, sz, colr, clamp(a), w=w, fam=fam, shadow=kw.pop("shadow", 10), **kw)

def TS(c, s, x, y, size, ts, colr=DIM, a=1.0, maxw=900, align="c"):
    """small Inter label (a little larger in Shorts)"""
    if ts != 1: size *= 1.3
    T(c, s, x, y, size, ts, colr, a, w=700, fam="Inter", maxw=maxw, shadow=0, align=align)

class Bt:
    def __init__(self, xs): self.xs = list(xs)
    def __call__(self, j):
        if j < len(self.xs): return self.xs[j]
        return self.xs[-1] + 0.7 * (j - len(self.xs) + 1)

def lb(S, *spec):
    out = []
    for s in spec:
        i, f = (s, 0.0) if isinstance(s, int) else s
        out.append(S.lt(i, f))
    return Bt(out)

# ------------------------------------------------------------------ backgrounds
_BG = {}
def bg_img(W, H, look="hp"):
    k = (W, H, look)
    if k not in _BG:
        surf = skia.Surface(W, H); cc = surf.getCanvas(); M = max(W, H)
        if look == "hp":
            fill_bg(cc, W, H, "#02050d", "#0a1730")
            cc.drawPaint(paint(shader=rad(W * 0.8, H * 0.15, M * 0.6, [(0, "#2a5ea8", 0.16), (0.6, "#0d2448", 0.05), (1, "#000000", 0)])))
            cc.drawPaint(paint(shader=rad(W * 0.12, H * 0.9, M * 0.5, [(0, "#ff5fa2", 0.06), (1, "#000000", 0)])))
            st = 120 * min(W, H) / 1080
            x = (W % st) / 2
            while x < W:
                cc.drawLine(x, 0, x, H, paint(GRIDC, 0.18, stroke=1)); x += st
            y = (H % st) / 2
            while y < H:
                cc.drawLine(0, y, W, y, paint(GRIDC, 0.18, stroke=1)); y += st
        elif look == "rogue":
            fill_bg(cc, W, H, "#070206", "#22080f")
            cc.drawPaint(paint(shader=rad(W * 0.75, H * 0.25, M * 0.6, [(0, "#ff7a3d", 0.10), (1, "#000000", 0)])))
            cc.drawPaint(paint(shader=rad(W * 0.15, H * 0.8, M * 0.55, [(0, "#7a3dff", 0.10), (1, "#000000", 0)])))
        else:
            fill_bg(cc, W, H, "#0a0818", "#2a1838")
            cc.drawPaint(paint(shader=rad(W * 0.5, H * 0.45, M * 0.55, [(0, "#ffb13b", 0.13), (0.6, "#7a3a20", 0.04), (1, "#000000", 0)])))
        _BG[k] = surf.makeImageSnapshot()
    return _BG[k]

def bg(c, W, H, t, S, look=None, star_a=0.9):
    look = look or _LK[0]
    c.drawImage(bg_img(W, H, look), 0, 0)
    stars(c, W, H, t, star_a, seed={"hp": 111, "rogue": 112, "orb": 113}[look], drift=(-0.8, 0) if look != "rogue" else (-3.0, 0.4))

# ------------------------------------------------------------------ geometry + props
def kep(M, e):
    E = M
    for _ in range(8): E -= (E - e * math.sin(E) - M) / (1 - e * math.cos(E))
    return E

def opos(fx, fy, a, e, ang, E, ty=1.0):
    b = a * math.sqrt(max(0.0, 1 - e * e)); x = a * (math.cos(E) - e); y = b * math.sin(E)
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    return fx + x * ca - y * sa, fy + (x * sa + y * ca) * ty

def orbit(c, fx, fy, a, e, ang, colr, alpha, w=3, ty=1.0, dash=None, frac=1.0, n=160):
    if alpha <= 0 or frac <= 0: return
    pth = skia.Path()
    m = max(2, int(n * frac))
    for j in range(m + 1):
        E = math.pi + 2 * math.pi * frac * j / m  # start drawing from aphelion side
        x, y = opos(fx, fy, a, e, ang, E, ty)
        (pth.moveTo if j == 0 else pth.lineTo)(x, y)
    c.drawPath(pth, paint(colr, alpha, stroke=w, dash=dash))

def ball(c, x, y, r, base, a=1.0, light=(-0.45, -0.5), rim=None, glow=0.0):
    if a <= 0 or r <= 0: return
    with Layer(c, a):
        if glow: circle(c, x, y, r * 1.8, rim or base, 0.12 * glow, blur=r * 0.6)
        c.drawCircle(x, y, r, paint(shader=rad(x + light[0] * r, y + light[1] * r, r * 1.6,
                                                [(0, mix(base, "#ffffff", 0.45), 1), (0.45, base, 1), (1, mix(base, "#000000", 0.75), 1)])))
        if rim: c.drawCircle(x, y, r, paint(rim, 0.7, stroke=max(1.5, r * 0.06)))

def ghost(c, x, y, r, t, a=1.0, q=True, ts=1.0):
    """the hidden planet: a dark icy sphere with a pink rim, pulsing halo, '?'."""
    if a <= 0: return
    with Layer(c, a):
        pu = 0.5 + 0.5 * math.sin(t * 2.2)
        circle(c, x, y, r * (1.9 + 0.2 * pu), PINK, 0.10 + 0.06 * pu, blur=r * 0.7)
        c.drawCircle(x, y, r, paint(shader=rad(x - r * 0.45, y - r * 0.5, r * 1.7, [(0, "#5c7590", 1), (0.5, "#1b2a40", 1), (1, "#04070e", 1)])))
        c.drawCircle(x, y, r, paint(PINK, 0.85, stroke=max(2, r * 0.07), dash=([r * 0.35, r * 0.18], t * 8)))
        if q: text(c, "?", x, y, r * 1.1, PINK2, 0.85, w=900)

def tug(c, x0, y0, x1, y1, t, a=1.0, w=3):
    """dashed pink 'tug' line from the planet (x0,y0) to an object (x1,y1), with a small chevron showing the pull."""
    if a <= 0: return
    c.drawLine(x0, y0, x1, y1, paint(PINK, 0.55 * a, stroke=w, dash=([10, 12], -t * 30)))
    ang = math.atan2(y0 - y1, x0 - x1); hx, hy = x1 + math.cos(ang) * 26, y1 + math.sin(ang) * 26
    pts = [(hx + math.cos(ang) * 12, hy + math.sin(ang) * 12), (hx + math.cos(ang + 2.4) * 12, hy + math.sin(ang + 2.4) * 12),
           (hx + math.cos(ang - 2.4) * 12, hy + math.sin(ang - 2.4) * 12)]
    c.drawPath(poly(pts), paint(PINK, 0.8 * a))

def sunpt(c, x, y, s, t, a=1.0, colr=SUNC):
    """the Sun seen from very far: a dazzling point with diffraction spikes."""
    if a <= 0: return
    with Layer(c, a):
        circle(c, x, y, s * 3.0, colr, 0.10, blur=s * 1.5)
        circle(c, x, y, s * 1.2, colr, 0.35, blur=s * 0.5)
        tw_ = 1 + 0.06 * math.sin(t * 5)
        for k in range(4):
            an = math.radians(45 * (k % 2) + 90 * (k // 2) + 0)
            L = s * (5.5 if k < 2 else 3.5) * tw_
            for sg in (-1, 1):
                line(c, x, y, x + sg * math.cos(an) * L, y + sg * math.sin(an) * L, "#fff6dc", s * 0.16, 0.55)
        circle(c, x, y, s * 0.55, "#ffffff", 1.0)

_PS = {}
def patch_stars(seed, n=60):
    if (seed, n) not in _PS:
        rng = random.Random(seed)
        _PS[(seed, n)] = [(rng.random(), rng.random(), rng.uniform(1.2, 4.2), rng.uniform(0.4, 1.0)) for _ in range(n)]
    return _PS[(seed, n)]

def frame_box(c, x0, y0, w, h, a=1.0, colr=FROST):
    rrect(c, x0, y0, w, h, 10, "#03070f", 0.92 * a)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0, y0, w, h), 10, 10), paint(colr, 0.55 * a, stroke=2.5))
    L = min(w, h) * 0.08
    for cx_, cy_, sx, sy in ((x0, y0, 1, 1), (x0 + w, y0, -1, 1), (x0, y0 + h, 1, -1), (x0 + w, y0 + h, -1, -1)):
        line(c, cx_ + sx * 8, cy_ + sy * 8, cx_ + sx * (8 + L), cy_ + sy * 8, ICE, 4, a)
        line(c, cx_ + sx * 8, cy_ + sy * 8, cx_ + sx * 8, cy_ + sy * (8 + L), ICE, 4, a)

def blink(c, cx, cy, w, h, t, a=1.0, seed=5, mover=(0.62, 0.42), shift=(0.05, -0.02), period=1.3, ts=1.0, labels=True,
          ring=True, nstars=60, tag=("NIGHT 1", "NIGHT 2"), colr=PINK):
    """motif: the blink comparator. Same star patch, two exposures flicking; one dot moves."""
    if a <= 0: return
    x0, y0 = cx - w / 2, cy - h / 2
    fr = int(max(0.0, t) / (period / 2)) % 2
    with Layer(c, a):
        frame_box(c, x0, y0, w, h, 1.0)
        c.save(); c.clipRect(skia.Rect.MakeXYWH(x0 + 4, y0 + 4, w - 8, h - 8))
        for px, py, r, br in patch_stars(seed, nstars):
            circle(c, x0 + px * w, y0 + py * h, r * (w / 900), "#ffffff", br)
        mx = x0 + (mover[0] + shift[0] * fr) * w; my = y0 + (mover[1] + shift[1] * fr) * h
        circle(c, mx, my, max(4.0, 4.2 * (w / 900)), "#ffffff", 1)
        if ring and t > period / 2:
            c.drawCircle(mx, my, 34 * (w / 900) + 6, paint(colr, 0.95, stroke=4))
        c.restore()
        if labels:
            T(c, tag[fr], x0 + 22, y0 + 36 * (1 if ts == 1 else 1.3), 26, ts, ICE, 1, w=800, fam="Inter", maxw=w * 0.6, shadow=0, align="l")
    return mx, my

def sgrid(c, x0, y0, x1, y1, a=1.0, step=120, colr=FROST):
    if a <= 0: return
    x = x0
    while x <= x1 + 1: line(c, x, y0, x, y1, colr, 1.5, 0.25 * a); x += step
    y = y0
    while y <= y1 + 1: line(c, x0, y, x1, y, colr, 1.5, 0.25 * a); y += step
    x = x0
    while x <= x1 + 1:
        y = y0
        while y <= y1 + 1:
            line(c, x - 6, y, x + 6, y, colr, 2, 0.6 * a); line(c, x, y - 6, x, y + 6, colr, 2, 0.6 * a); y += step
        x += step

def sky_dome(c, cx, cy, R, p, t, a=1.0, rings=5, sectors=16, colr=FROST):
    """southern sky as a dome (horizon at cy); tiles light up in order with p (0..1)."""
    if a <= 0: return
    with Layer(c, a):
        pth = skia.Path(); pth.addArc(skia.Rect.MakeLTRB(cx - R, cy - R, cx + R, cy + R), 180, 180); pth.close()
        c.drawPath(pth, paint("#061226", 0.9))
        n = rings * sectors; lit = p * n
        k = 0
        for ri in range(rings):
            r0 = R * ri / rings; r1 = R * (ri + 1) / rings
            for si in range(sectors):
                a0 = 180 + 180 * si / sectors; a1 = 180 + 180 * (si + 1) / sectors
                f = clamp(lit - k); k += 1
                if f <= 0: continue
                tp = skia.Path()
                tp.arcTo(skia.Rect.MakeLTRB(cx - r1, cy - r1, cx + r1, cy + r1), a0, a1 - a0, True)
                if r0 > 0: tp.arcTo(skia.Rect.MakeLTRB(cx - r0, cy - r0, cx + r0, cy + r0), a1, a0 - a1, False)
                else: tp.lineTo(cx, cy)
                tp.close()
                c.drawPath(tp, paint(colr, 0.18 + 0.22 * f))
                c.drawPath(tp, paint(ICE, 0.35 * f, stroke=1.5))
        c.drawPath(pth, paint(ICE, 0.7, stroke=3))
        line(c, cx - R - 40, cy, cx + R + 40, cy, ICE, 3, 0.6)

def mountain(c, x0, x1, y, h, a=1.0, colr="#0b1424"):
    pts = [(x0, y), (x0 + (x1 - x0) * 0.18, y - h * 0.45), (x0 + (x1 - x0) * 0.35, y - h * 0.7), (x0 + (x1 - x0) * 0.5, y - h),
           (x0 + (x1 - x0) * 0.62, y - h * 0.85), (x0 + (x1 - x0) * 0.8, y - h * 0.5), (x1, y)]
    c.drawPath(poly(pts), paint(colr, a))
    c.drawPath(poly(pts, close=False), paint(FROST, 0.35 * a, stroke=2))

def dome(c, x, y, s, a=1.0, slit=0.0):
    """generic observatory: drum + dome with an open slit (not any real building's design)."""
    if a <= 0: return
    with Layer(c, a):
        rect(c, x - s, y - s * 0.7, 2 * s, s * 0.7, "#c9d6e6")
        rect(c, x - s, y - s * 0.7, 2 * s, s * 0.08, "#8fa1b8")
        pth = skia.Path(); pth.addArc(skia.Rect.MakeLTRB(x - s, y - s * 1.7, x + s, y + s * 0.3), 180, 180); pth.close()
        c.drawPath(pth, paint(shader=lin(x - s, y - s, x + s, y - s, [(0, "#f2f6fb", 1), (1, "#8fa1b8", 1)])))
        if slit > 0:
            rect(c, x - s * 0.16, y - s * 1.68, s * 0.32, s * 0.98, "#06101e", slit)
            line(c, x, y - s * 1.0, x + s * 2.2, y - s * 3.4, FROST, s * 0.07, 0.18 * slit, blur=s * 0.06)

def scope(c, x, y, s, ang=-35, a=1.0, colr="#c9d6e6"):
    """generic refractor on a tripod; (x, y) = tripod head."""
    if a <= 0: return
    with Layer(c, a):
        for dx in (-0.55, 0.0, 0.55): line(c, x, y, x + dx * s, y + s * 1.1, "#6f7f95", s * 0.05)
        c.save(); c.translate(x, y); c.rotate(ang)
        rrect(c, -s * 0.55, -s * 0.09, s * 1.5, s * 0.18, s * 0.05, colr)
        rrect(c, s * 0.85, -s * 0.12, s * 0.18, s * 0.24, s * 0.04, "#8fa1b8")
        rrect(c, -s * 0.7, -s * 0.05, s * 0.18, s * 0.1, s * 0.02, "#8fa1b8")
        c.restore()

def doc(c, x, y, w, h, a=1.0, rot=-2, lines_=None, ts=1.0):
    if a <= 0: return
    with Layer(c, a):
        c.save(); c.translate(x, y); c.rotate(rot)
        rrect(c, -w / 2 + 10, -h / 2 + 14, w, h, 12, "#000000", 0.4, blur=14)
        rrect(c, -w / 2, -h / 2, w, h, 12, "#eef3f9")
        rect(c, -w / 2, -h / 2, w, h * 0.06, PINK, 0.9)
        yy = -h / 2 + h * 0.14
        for s, sz, colr, wt in (lines_ or []):
            if s == "~":
                for k in range(4): line(c, -w * 0.4, yy + k * 22, w * (0.4 - 0.12 * (k == 3)), yy + k * 22, "#9fb0c4", 6, 0.8)
                yy += 110; continue
            T(c, s, 0, yy, sz, ts, colr, 1, w=wt, maxw=w * 0.88, shadow=0, fam="Inter" if wt < 850 else "Inter Display")
            yy += sz * ts * 1.5
        c.restore()

def ice_ground(c, x0, x1, y, R, a=1.0, seed=4):
    cx = (x0 + x1) / 2; cy = y + R
    with Layer(c, a):
        c.drawCircle(cx, cy, R, paint(shader=lin(cx, y, cx, y + 380, [(0, "#9fc3df", 1), (0.35, "#3e5f80", 1), (1, "#0c1726", 1)])))
        rng = random.Random(seed)
        c.save(); pp = skia.Path(); pp.addCircle(cx, cy, R); c.clipPath(pp, doAntiAlias=True)
        for _ in range(26):
            an = math.radians(rng.uniform(-55, 55) - 90); d = R - rng.uniform(5, 160)
            bx, by = cx + math.cos(an) * d, cy + math.sin(an) * d
            L = rng.uniform(40, 160); a2 = rng.uniform(-0.4, 0.4)
            line(c, bx, by, bx + math.cos(a2) * L, by + math.sin(a2) * L * 0.3, "#d8f1ff", 2, 0.35)
        c.restore()
        c.drawCircle(cx, cy, R, paint(ICE, 0.5, stroke=3))

def counter(t, t0, d, v):
    return int(round(v * eout(prog(t, t0, d))))

def fmt(n): return f"{n:,}"

def kv(c, ts, title, rows, x, y, p, colr, w=820, size=30):
    T(c, title, x, y, 46, ts, colr, p, maxw=w)
    for k, (s, pk) in enumerate(rows):
        C(c, s, x, y + 90 + k * (80 if ts == 1 else 140), pk, ts, size=size, dot=colr)

def tno_set(cx, cy, scale, n=6, spread=26, base=-20, seed=3):
    """elongated distant-object orbits (a, e, ang) pointing roughly the same way."""
    rng = random.Random(seed); out = []
    for k in range(n):
        a = scale * rng.uniform(0.55, 1.0); e = rng.uniform(0.72, 0.86)
        out.append((a, e, base + rng.uniform(-spread, spread)))
    return out

def solar_core(c, cx, cy, t, s=1.0, a=1.0, nep=True, ty=1.0):
    """the Sun + Neptune's (circular) orbit, small."""
    if a <= 0: return
    with Layer(c, a):
        if nep:
            c.drawOval(skia.Rect.MakeLTRB(cx - 46 * s, cy - 46 * s * ty, cx + 46 * s, cy + 46 * s * ty), paint(NEP, 0.8, stroke=2.5))
            M = t * 0.3
            circle(c, cx + 46 * s * math.cos(M), cy + 46 * s * math.sin(M) * ty, 4.5 * s, NEP)
        sun(c, cx, cy, 13 * s, t)

def cluster_view(c, cx, cy, sc, t, a=1.0, draw=1.0, planet=0.0, ts=1.0, n=6, tugs=True, ty=0.62, pr=None):
    """motif scene: clustered distant orbits around the Sun + optional ghost planet with tug lines."""
    if a <= 0: return
    with Layer(c, a):
        solar_core(c, cx, cy, t, s=sc / 420 * 1.6, ty=ty)
        objs = []
        for k, (A, e, ang) in enumerate(tno_set(cx, cy, sc, n=n)):
            f = clamp(draw * n - k)
            if f <= 0: continue
            orbit(c, cx, cy, A, e, ang, ICE, 0.65 * f, w=2.5, ty=ty, frac=eout(f))
            E = kep((t * 0.05 + k * 0.9) % (2 * math.pi) * 0.25 + 2.5, e)
            ox, oy = opos(cx, cy, A, e, ang, E, ty)
            circle(c, ox, oy, 6, SED if k == 0 else ICE, f)
            objs.append((ox, oy))
        if planet > 0:
            A, e, ang = sc * 1.25, 0.45, 160
            orbit(c, cx, cy, A, e, ang, PINK, 0.5 * planet, w=3, ty=ty, dash=([14, 12], t * 10))
            E = kep(0.6 + t * 0.01, e); px, py = opos(cx, cy, A, e, ang, E, ty)
            if pr is not None: px, py = pr
            ghost(c, px, py, 34, t, planet)
            if tugs:
                for ox, oy in objs[:5]: tug(c, px, py, ox, oy, t, planet * 0.9)
            return px, py

# ------------------------------------------------------------------ panel runner
def run(c, W, H, t, S, P, order, look=None):
    _LK[0] = look or S.opts.get("look") or "hp"
    seq = S.opts.get("seq")
    if seq:
        n = len(seq); end = S.le(S.n() - 1) if S.n() else S.dur
        if S.n() == n: starts = [0] + [S.ls(i) for i in range(1, n)]
        else: starts = [0] + [S.ls(0) + (end - S.ls(0)) * k / n for k in range(1, n)]
        order = [(nm, st, Bt([st + 0.25 + 0.55 * j for j in range(12)])) for nm, st in zip(seq, starts)]
    bg(c, W, H, t, S)
    for i, (nm, t0, bt) in enumerate(order):
        t1 = order[i + 1][1] if i + 1 < len(order) else None
        if t1 is not None and t >= t1 + 0.5: continue
        a = phase(t, t0 if i > 0 else None, t1)
        if a <= 0.003: continue
        with Layer(c, a) as on:
            if not on: continue
            if i > 0 and t < t0 + 0.55: bg(c, W, H, t, S)
            if S.P: c.clipRect(skia.Rect.MakeLTRB(0, 0.215 * H, W, 0.59 * H))
            with Stage(c, S) as ts:
                P[nm](c, ts, bt if isinstance(bt, Bt) else Bt(bt))
    kit.hook(c, W, H, t, S)

# ------------------------------------------------------------------ title / cards / ends
def motif(c, W, H, t, S, cx, cy, s, look=None):
    look = look or _LK[0]
    u = S.u * s * (1.15 if S.P else 1.0)
    c.save(); c.translate(cx, cy); c.scale(u, u)
    if look == "rogue":
        rogue_planet(c, 0, 0, 230, t)
    elif look == "orb":
        sun(c, -40, 0, 60, t)
        orbit(c, -40, 0, 520, 0.45, 0, AMB, 0.8, w=4, ty=0.5, dash=([16, 10], t * 10))
        E = kep(t * 0.4, 0.45); x, y = opos(-40, 0, 520, 0.45, 0, E, 0.5)
        earth(c, x, y, 36, rot=t * 20, sun_dir=1 if x < -40 else -1)
    else:
        cluster_view(c, -120, 0, 520, t, 1.0, draw=1.0, planet=1.0, ty=0.5, pr=(560, -120))
    c.restore()

def bg_plain(c, W, H, t, S): bg(c, W, H, t, S)
def hp11_title(c, W, H, t, S):
    _LK[0] = "hp"; kit.title(c, W, H, t, S, bg_plain, motif, PAL)
def hp11_card(c, W, H, t, S):
    _LK[0] = "hp"
    def cbg(c, W, H, t, S):
        bg(c, W, H, t, S)
        c.save(); c.scale(S.u, S.u)
        blink(c, 1560, 260, 520, 300, t + 0.2, 0.35, seed=hash(S.opts.get("text", "")) % 97, labels=False)
        blink(c, 330, 820, 460, 260, t + 0.9, 0.3, seed=(hash(S.opts.get("text", "")) + 5) % 97, labels=False)
        c.restore()
    kit.card(c, W, H, t, S, cbg, PAL)
def hp11_end(c, W, H, t, S):
    _LK[0] = "hp"; kit.end(c, W, H, t, S, bg_plain, motif, PAL)
def hp11_endshort(c, W, H, t, S):
    look = S.opts.get("look", "hp"); _LK[0] = look
    pal = {"hp": PAL, "rogue": PAL_R, "orb": PAL_O}[look]
    kit.end_short(c, W, H, t, S, lambda c, W, H, t, S: bg(c, W, H, t, S, look=look),
                  lambda c, W, H, t, S, cx, cy, s: motif(c, W, H, t, S, cx, cy, s, look="hp"), pal)

# ------------------------------------------------------------------ hp11_hook
def hp11_hook(c, W, H, t, S):
    long_ = S.n() >= 3
    def pBlink(c, ts, b):
        sh = ts != 1
        if not sh:
            blink(c, 960, 500, 1100, 600, t, 1.0, seed=7, ts=ts)
            T(c, "≈" + fmt(counter(t, 0.4, 5.0, 6200)), 960, 900, 120, ts, PINK, vis(t, 0.3), stroke=8, stroke_col=INK)
            C(c, "NEW OBJECTS · ONE MONTH OF RUBIN IMAGES", 960, 1010, vis(t, 1.2), ts, size=32, dot=FROST)
        else:
            blink(c, 960, 470, 1500, 760, t, 1.0, seed=7, ts=ts)
            T(c, "≈" + fmt(counter(t, 0.3, 4.0, 6200)), 960, 960, 74, ts, PINK, vis(t, 0.3), stroke=8, stroke_col=INK)
    def pFar(c, ts, b):
        z = ease(prog(t, b(0), 2.0))
        sc = lerp(260, 430, z)
        pa = vis(t, b(0) + 1.5)
        cluster_view(c, 640, 560, sc, t, 1.0, draw=clamp((t - b(0)) / 3.0), planet=pa, ty=0.6, pr=(1480, 380))
        C(c, "BEYOND NEPTUNE", 640, 760, vis(t, b(0) + 0.6), ts, size=30, dot=NEP)
        C(c, "A PLANET ≈2 × EARTH'S MASS?", 1480, 560, pa, ts, size=32, dot=PINK)
        C(c, "NOT DETECTED", 1480, 640, vis(t, b(1)), ts, size=30, dot=LAV)
        C(c, "MNRAS · 23 NOV 2026", 1480, 200, vis(t, b(0) + 2.0), ts, size=28)
        C(c, "ORBITS THAT SEEM PULLED", 640, 960, vis(t, b(1) + 0.8), ts, size=32, dot=ICE)
    def pQ(c, ts, b):
        ghost(c, 960, 470, 190, t, 1.0)
        T(c, "WHAT IF IT'S REAL?", 960, 870, 110, ts, "#ffffff", vis(t, b(0) + 0.2), stroke=8, stroke_col=INK)
    if long_:
        order = [("blink", 0, lb(S, 0)), ("far", S.ls(1), lb(S, 1, 2)), ("q", S.ls(3), lb(S, 3))]
        run(c, W, H, t, S, {"blink": pBlink, "far": pFar, "q": pQ}, order)
    else:
        run(c, W, H, t, S, {"blink": pBlink}, [("blink", 0, Bt([0]))])

# ------------------------------------------------------------------ hp11_news
def hp11_news(c, W, H, t, S):
    def pHead(c, ts, b):
        C(c, "10 DEC 2026", 960, 120, vis(t, b(0)), ts, size=34, dot=PINK)
        T(c, "ASTEROID INSTITUTE · B612 FOUNDATION", 960, 230, 54, ts, ICE, vis(t, b(0) + 0.3))
        T(c, "≈" + fmt(counter(t, b(0) + 0.6, 4.5, 6200)), 960, 500, 230, ts, PINK, vis(t, b(0) + 0.5), stroke=10, stroke_col=INK)
        T(c, "POTENTIAL NEW ASTEROIDS AND COMETS", 960, 720, 48, ts, "#ffffff", vis(t, b(1) + 1.2))
        rng = random.Random(4)
        for k in range(70):
            x = rng.uniform(80, 1840); y = rng.uniform(800, 1040); ph = rng.random() * 6
            circle(c, x + (t * 18 * rng.uniform(0.5, 1.5)) % 60, y, rng.uniform(2, 5), ICE, vis(t, b(1) + 0.5 + k * 0.03) * (0.5 + 0.5 * math.sin(t * 2 + ph)))
    def pRubin(c, ts, b):
        sh = ts != 1
        y = 860 if not sh else 900
        mountain(c, 120, 1800, y, 360)
        dome(c, 960, y - 352, 120, slit=vis(t, b(0)))
        rect(c, 0, y, 1920, 300, "#050a14")
        if not sh:
            C(c, "VERA C. RUBIN OBSERVATORY · CHILE", 960, 110, vis(t, b(0)), ts, size=36, dot=FROST)
            CY(c, "ONE MONTH · JULY 2025", 960, 960, vis(t, b(1) + 0.4 if len(S.lines) > 1 else b(0) + 0.6), ts, size=38)
        else:
            C(c, "RUBIN OBSERVATORY · CHILE", 960, 120, vis(t, b(0)), ts, size=30, dot=FROST)
        for k in range(7):  # film strip of exposures sliding by
            x = (k * 300 - t * 60) % 2100 - 150
            frame_box(c, x, 170 if not sh else 220, 220, 140, 0.55 * vis(t, b(0) + 0.3))
            for px, py, r, br in patch_stars(20 + k, 14):
                circle(c, x + px * 220, (170 if not sh else 220) + py * 140, r * 0.9 + 0.8, "#ffffff", br * vis(t, b(0) + 0.3))
    def pThor(c, ts, b):
        sh = ts != 1
        n = 4; w, h = (380, 300) if not sh else (420, 380); y = 470 if not sh else 450
        xs = [960 + (k - 1.5) * (w + 40) for k in range(n)]
        pts = []
        for k in range(n):
            pk = vis(t, b(0) + 0.35 * k)
            q = blink(c, xs[k], y, w, h, 0.0, pk, seed=40 + k, mover=(0.25 + 0.17 * k, 0.65 - 0.1 * k - 0.02 * k * k), shift=(0, 0),
                      ring=False, labels=False, nstars=22)
            pts.append(q)
            TS(c, f"NIGHT {k + 1}", xs[k], y - h / 2 - 30 * (1 if not sh else 1.4), 26, ts, ICE, pk, maxw=w)
        lp = clamp((t - b(0) - 1.6) / 2.5)
        if lp > 0:
            pth = skia.Path(); pth.moveTo(*pts[0])
            for q in pts[1:]: pth.lineTo(*q)
            meas = skia.PathMeasure(pth, False); L = meas.getLength()
            seg = skia.Path(); meas.getSegment(0, L * eout(lp), seg, True)
            c.drawPath(seg, paint(PINK, 0.95, stroke=5, dash=([16, 10], -t * 30)))
            for q in pts[:max(1, int(lp * n + 0.5))]: c.drawCircle(q[0], q[1], 22, paint(PINK, 0.9, stroke=4))
        if not sh:
            T(c, "THOR LINKS SINGLE SIGHTINGS", 960, 110, 60, ts, "#ffffff", vis(t, b(0)))
            C(c, "OLD WAY: ≥2 SIGHTINGS IN ONE NIGHT", 560, 790, vis(t, b(0) + 0.6), ts, size=28, dot=DIM)
            C(c, "THOR: ONE DOT PER NIGHT IS ENOUGH", 1360, 790, vis(t, b(0) + 3.0), ts, size=28, dot=PINK)
            TS(c, "ALGORITHM BY JOACHIM MOEYENS · ASTEROID INSTITUTE", 960, 1000, 24, ts, DIM, vis(t, b(0) + 1.0), maxw=1400)
        else:
            C(c, "THOR · ONE DOT PER NIGHT", 960, 930, vis(t, b(0) + 1.4), ts, size=28, dot=PINK)
    def pMPC(c, ts, b):
        T(c, "THE MINOR PLANET CENTER'S TALLY", 960, 110, 56, ts, "#ffffff", vis(t, b(0)))
        rows = [("SUBMITTED", 5200, ">5,200", FROST), ("CONFIRMED NEW", 4825, "4,825", PINK), ("NOT YET SUBMITTED", 949, "949", LAV)]
        for k, (lab, v, s, colr) in enumerate(rows):
            pk = vis(t, b(0) + 0.5 + 0.7 * k); y = 330 + k * 200
            T(c, lab, 260, y - 40, 36, ts, colr, pk, w=800, fam="Inter", align="l", maxw=700, shadow=0)
            bar(c, 260, y, 1100, 56, v / 6200 * eout(pk), colr, 1, a=pk)
            T(c, s, 1430, y + 28, 60, ts, colr, pk, align="l", maxw=400)
        TS(c, "UNIVERSE TODAY / ASTEROID INSTITUTE, 10–11 DEC 2026 · BARS OUT OF ≈6,200", 960, 1000, 24, ts, DIM, vis(t, b(0) + 1.0), maxw=1500)
    def pMap(c, ts, b):
        sh = ts != 1
        cx, cy = 960, 560 if not sh else 540; ty = 0.55
        sun(c, cx, cy, 26, t)
        for r, colr, nm in ((150, EBLUE, "EARTH"), (230, MARS, "MARS"), (620, "#d9a066", "JUPITER")):
            c.drawOval(skia.Rect.MakeLTRB(cx - r, cy - r * ty, cx + r, cy + r * ty), paint(colr, 0.6, stroke=2.5))
            M = t * (0.4 if r < 300 else 0.08) + r
            circle(c, cx + r * math.cos(M), cy + r * math.sin(M) * ty, 9 if r < 600 else 18, colr)
            if not sh: TS(c, nm, cx + r * math.cos(M), cy + r * math.sin(M) * ty - 34, 22, ts, colr, vis(t, b(0)), maxw=200)
        rng = random.Random(9); pk = vis(t, b(0) + 0.3)
        for k in range(700):
            r = rng.uniform(300, 460); M = rng.random() * 6.283 + t * 0.12 * (300 / r) ** 1.5
            circle(c, cx + r * math.cos(M), cy + r * math.sin(M) * ty, rng.uniform(1.2, 2.6), ICE, pk * clamp(eout(pk) * 700 - k * 0.6 + 1) * 0.8)
        pn = vis(t, b(0) + 1.2 if sh else S.lt(0, 0.3) if S.n() > 0 and not sh else b(0) + 1.2)
        for k in range(4):
            M = t * 0.5 + k * 1.6; r = 150 * (1 + 0.25 * math.sin(M * 0.7 + k))
            x, y = cx + r * math.cos(M), cy + r * math.sin(M) * ty
            circle(c, x, y, 5, SUNC, pn)
        if not sh:
            C(c, "MOSTLY MAIN-BELT ASTEROIDS", cx, 160, pk, ts, size=32, dot=ICE)
            C(c, "A HANDFUL OF NEAR-EARTH OBJECTS", 420, 930, vis(t, S.lt(0, 0.25)), ts, size=28, dot=SUNC)
            C(c, "2025 OD743 · ≈250 M · NO IMPACT RISK FOR ≥100 YEARS", 1300, 1010, vis(t, S.lt(0, 0.55)), ts, size=26, dot=SUNC)
        else:
            C(c, "MAIN BELT", cx, 980, pk, ts, size=28, dot=ICE)
    def pOort(c, ts, b):
        sh = ts != 1
        cx, cy = 760, 560
        rng = random.Random(12); pk = vis(t, b(0))
        for k in range(420):
            an = rng.random() * 6.283; r = rng.uniform(520, 700) if not sh else rng.uniform(560, 760)
            circle(c, cx + r * math.cos(an + t * 0.01), cy + r * math.sin(an + t * 0.01) * 0.62, rng.uniform(1.8, 3.6), FROST, pk * 0.9)
        solar_core(c, cx, cy, t, s=1.0)
        e = 0.95; A = 700 / (1 + e)
        orbit(c, cx, cy, A, e, 15, PINK, 0.8 * vis(t, b(0) + 0.6), w=3, ty=0.62, dash=([12, 10], t * 10))
        E = kep(-0.35 + 0.05 * math.sin(t * 0.3), e); ox, oy = opos(cx, cy, A, e, 15, E, 0.62)
        circle(c, ox, oy, 8, PINK2, vis(t, b(0) + 0.6))
        if not sh:
            C(c, "OORT CLOUD (ILLUSTRATIVE)", 760, 120, pk, ts, size=30, dot=FROST)
            C(c, "2025 NQ585 · ≈8,000-YEAR ORBIT", 1440, 900, vis(t, b(0) + 1.0), ts, size=32, dot=PINK)
            TS(c, "NOT TO SCALE", 1780, 1040, 22, ts, DIM, pk, maxw=260)
        else:
            C(c, "≈8,000-YEAR ORBIT", 1300, 940, vis(t, b(0) + 0.8), ts, size=28, dot=PINK)
    def pLSST(c, ts, b):
        cx, cy, R = 960, 820, 560
        p = clamp((t - b(0)) / max(3.0, S.dur - b(0) - 1.0))
        sky_dome(c, cx, cy, R, ease(p * 1.6) % 1.0001 if p < 0.62 else 1.0, t)
        mountain(c, 0, 1920, cy + 10, 60, colr="#060c18")
        rect(c, 0, cy + 10, 1920, 300, "#050a14")
        C(c, "10-YEAR SURVEY · BEGAN JUNE 2026", 960, 120, vis(t, b(0)), ts, size=36, dot=PINK)
        C(c, "WHOLE SOUTHERN SKY · EVERY FEW NIGHTS", 520, 930, vis(t, b(0) + 1.2), ts, size=30, dot=FROST)
        C(c, "3,200-MEGAPIXEL CAMERA", 1460, 930, vis(t, b(0) + 2.2), ts, size=30, dot=ICE)
        C(c, "THE BIG QUESTION →", 960, 1020, vis(t, S.lt(7, 0.7)), ts, size=30, dot=LAV)
    P = {"head": pHead, "rubin": pRubin, "thor": pThor, "mpc": pMPC, "map": pMap, "oort": pOort, "lsst": pLSST}
    order = [("head", 0, lb(S, 0, 1)), ("rubin", S.ls(2), lb(S, 2, (2, 0.3))), ("thor", S.ls(3), lb(S, 3)), ("mpc", S.ls(4), lb(S, 4)),
             ("map", S.ls(5), lb(S, 5)), ("oort", S.ls(6), lb(S, 6)), ("lsst", S.ls(7), lb(S, 7))]
    run(c, W, H, t, S, P, order)

# ------------------------------------------------------------------ hp11_neptune
def hp11_neptune(c, W, H, t, S):
    def pUranus(c, ts, b):
        cx, cy = 760, 560; r = 520
        sun(c, cx, cy, 34, t)
        c.drawOval(skia.Rect.MakeLTRB(cx - r, cy - r * 0.55, cx + r, cy + r * 0.55), paint(URA, 0.5, stroke=3))
        M = 0.6 + t * 0.03
        px, py = cx + r * math.cos(M), cy + r * math.sin(M) * 0.55
        dev = vis(t, b(1)) * 34
        gx, gy = px - 10, py - 4
        circle(c, gx, gy, 20, "#ffffff", 0.0)
        c.drawCircle(px, py, 24, paint(ICE, 0.5 * vis(t, b(1)), stroke=2, dash=([6, 6], 0)))
        TS(c, "PREDICTED", px - 10, py + 64, 30, ts, ICE, vis(t, b(1)), maxw=260)
        ball(c, px + dev, py - dev * 0.5, 22, URA)
        TS(c, "ACTUAL", px + dev - 40, py - dev * 0.5 - 50, 30, ts, URA, vis(t, b(1)), maxw=260)
        arrow(c, px + dev + 30, py - dev * 0.5, px + dev + 150, py - dev * 0.5 - 50, PINK, 6, vis(t, b(1) + 0.8))
        T(c, "?", px + dev + 190, py - dev * 0.5 - 80, 90, ts, PINK, vis(t, b(1) + 1.0))
        T(c, "THE 1840s: URANUS IS OFF TRACK", 960, 100, 60, ts, "#ffffff", vis(t, b(0)))
        C(c, "NEWTON'S LAWS VS. WHAT URANUS DID", 760, 990, vis(t, b(1) + 0.4), ts, size=30, dot=URA)
    def pCalc(c, ts, b):
        T(c, "TWO PEOPLE, TWO CALCULATIONS", 960, 100, 60, ts, "#ffffff", vis(t, b(0)))
        for k, (nm, place, x) in enumerate((("LE VERRIER", "PARIS", 560), ("ADAMS", "ENGLAND", 1360))):
            pk = vis(t, b(0) + (0 if k == 0 else S.lt(2, 0.55) - b(0)))
            doc(c, x, 520, 560, 560, pk, rot=-3 + 6 * k, lines_=[(nm, 48, "#0b1030", 900), (place, 30, "#5a6a80", 700), ("~", 0, 0, 0), ("~", 0, 0, 0)])
            if pk > 0:
                rng = random.Random(k + 3); q = clamp((t - b(0) - 0.5) / 3.0)
                c.save(); c.translate(x, 520); c.rotate(-3 + 6 * k)
                for j in range(int(q * 10)):
                    yy = 80 + j * 18; xx = -200 + rng.uniform(0, 60)
                    line(c, xx, yy, xx + rng.uniform(120, 360), yy, "#3a4a66", 3, 0.7 * pk)
                c.restore()
        C(c, "WHERE MUST AN UNSEEN PLANET BE?", 960, 950, vis(t, b(0) + 1.5), ts, size=32, dot=PINK)
    def pFound(c, ts, b):
        cx, cy, R = 700, 540, 380
        with Layer(c, vis(t, b(0))):
            circle(c, cx, cy, R + 14, "#0c1626")
            c.save(); pp = skia.Path(); pp.addCircle(cx, cy, R); c.clipPath(pp, doAntiAlias=True)
            circle(c, cx, cy, R, "#02040a")
            for px, py, r, br in patch_stars(77, 70):
                circle(c, cx - R + px * 2 * R, cy - R + py * 2 * R, r * 0.9, "#ffffff", br)
            line(c, cx - R, cy, cx + R, cy, PINK, 2, 0.6); line(c, cx, cy - R, cx, cy + R, PINK, 2, 0.6)
            c.drawCircle(cx, cy, 60, paint(PINK, 0.8, stroke=3))
            pn = vis(t, S.lt(3, 0.45))
            nx, ny = cx + 140, cy - 60
            ball(c, nx, ny, 9, NEP, pn, glow=1.0)
            c.drawCircle(nx, ny, 34, paint(ICE, pn, stroke=3))
            c.restore()
            c.drawCircle(cx, cy, R, paint(ICE, 0.6, stroke=4))
        TS(c, "PREDICTED", cx, cy + 90, 24, ts, PINK, vis(t, b(0) + 0.5), maxw=260)
        C(c, "23 SEPT 1846 · BERLIN · JOHANN GALLE", 1440, 260, vis(t, b(0) + 0.3), ts, size=30, dot=PINK)
        T(c, "NEPTUNE", 1440, 420, 96, ts, NEP, vis(t, S.lt(3, 0.45)), stroke=6, stroke_col=INK)
        C(c, "≈1° FROM THE PREDICTION", 1440, 560, vis(t, S.lt(3, 0.6)), ts, size=32, dot=ICE)
        pm = vis(t, S.lt(3, 0.85))
        for k in range(2): moon(c, 1340 + k * 200, 720, 95, a=pm)
        TS(c, "≈ 2 FULL MOONS WIDE", 1440, 860, 28, ts, ICE, pm, maxw=500)
        TS(c, "TELESCOPE VIEW · ILLUSTRATION", 700, 1000, 22, ts, DIM, vis(t, b(0)), maxw=500)
    def pPen(c, ts, b):
        p = clamp((t - b(0)) / 2.0)
        pth = skia.Path(); pth.addArc(skia.Rect.MakeLTRB(760, 300, 1160, 700), -90, 360 * eout(p))
        c.drawPath(pth, paint(NEP, 1, stroke=10))
        if p > 0.98: ball(c, 960, 500, 190, NEP, vis(t, b(0) + 2.0))
        an = math.radians(-90 + 360 * eout(p)); px, py = 960 + 200 * math.cos(an), 500 + 200 * math.sin(an)
        c.save(); c.translate(px, py); c.rotate(35)
        rrect(c, -12, -230, 24, 200, 8, "#e8eef8", 1 - vis(t, b(0) + 2.2)); c.drawPath(poly([(-12, -30), (12, -30), (0, 0)]), paint("#2a3550", 1 - vis(t, b(0) + 2.2)))
        c.restore()
        T(c, "FOUND WITH A PEN", 960, 900, 100, ts, "#ffffff", vis(t, b(0) + 0.8), stroke=8, stroke_col=INK)
    def pPluto(c, ts, b):
        T(c, "1930 · LOOKING FOR PLANET X", 960, 100, 60, ts, "#ffffff", vis(t, b(0)))
        blink(c, 760, 560, 900, 600, t - b(0), vis(t, b(0)), seed=31, mover=(0.55, 0.45), shift=(0.04, 0.01), period=1.2, tag=("PLATE 1", "PLATE 2"))
        C(c, "PERCIVAL LOWELL'S PREDICTION", 1560, 330, vis(t, b(0) + 0.6), ts, size=28, dot=LAV)
        C(c, "CLYDE TOMBAUGH", 1560, 480, vis(t, S.lt(5, 0.35)), ts, size=30, dot=PINK)
        C(c, "PHOTOS DAYS APART, FLICKED", 1560, 570, vis(t, S.lt(5, 0.55)), ts, size=28, dot=ICE)
        T(c, "PLUTO", 1560, 760, 96, ts, PLU, vis(t, S.lt(5, 0.75)), stroke=6, stroke_col=INK)
        TS(c, "BLINK COMPARATOR · ILLUSTRATION", 760, 1000, 22, ts, DIM, vis(t, b(0)), maxw=600)
    def pSmall(c, ts, b):
        earth(c, 620, 520, 260, rot=t * 10, sun_dir=-1)
        ball(c, 1300, 640, 48, PLU, vis(t, b(0) + 0.3))
        T(c, "EARTH", 620, 860, 40, ts, EBLUE, 1, maxw=400)
        T(c, "PLUTO", 1300, 760, 40, ts, PLU, vis(t, b(0) + 0.3), maxw=400)
        CY(c, "MASS ≈ 0.002 × EARTH", 1300, 400, vis(t, b(0) + 0.8), ts, size=34)
        C(c, "FAR TOO SMALL TO TUG ON NEPTUNE", 960, 990, vis(t, b(0) + 1.4), ts, size=32, dot=PINK)
        stamp(c, "NO PLANET X", 1500, 220, vis(t, b(0) + 2.4), 1.0, color=PINK, size=70)
    def pLater(c, ts, b):
        blink(c, 960, 450, 900, 520, t, 0.35, seed=31, labels=False, ring=False)
        T(c, "REMEMBER THIS", 960, 470, 130, ts, PINK, vis(t, b(0)), stroke=8, stroke_col=INK)
    P = {"uranus": pUranus, "calc": pCalc, "found": pFound, "pen": pPen, "pluto": pPluto, "small": pSmall, "later": pLater}
    order = [("uranus", 0, lb(S, 0, 1)), ("calc", S.ls(2), lb(S, 2)), ("found", S.ls(3), lb(S, 3)), ("pen", S.ls(4), lb(S, 4)),
             ("pluto", S.ls(5), lb(S, 5)), ("small", S.ls(6), lb(S, 6)), ("later", S.ls(7), lb(S, 7))]
    run(c, W, H, t, S, P, order)

# ------------------------------------------------------------------ hp11_clue
def hp11_clue(c, W, H, t, S):
    def pSedna(c, ts, b):
        ball(c, 960, 500, 210, SED, 1.0, glow=0.6)
        C(c, "FOUND IN 2003", 960, 120, vis(t, b(0) + 0.3), ts, size=34, dot=SED)
        T(c, "SEDNA", 960, 860, 120, ts, SED, vis(t, b(0) + 0.5), stroke=8, stroke_col=INK)
        TS(c, "ILLUSTRATION · ROUGHLY 1,000 KM ACROSS (ESTIMATE)", 960, 990, 24, ts, DIM, vis(t, b(0) + 0.8), maxw=900)
    def pAU(c, ts, b):
        x0, x1, y = 160, 1760, 380
        def X(au): return lerp(x0, x1, au / 80)
        sw = ease(prog(t, S.lt(1, 0.72), 1.5))
        with Layer(c, 1 - sw):
            line(c, x0, y, x1, y, DIM, 4)
            sun(c, x0, y, 26, t)
            for au, nm, colr, pk in ((1, "EARTH · 1 AU", EBLUE, vis(t, b(0) + 0.2)), (30, "NEPTUNE · 30 AU", NEP, vis(t, S.lt(1, 0.2))),
                                     (76, "SEDNA'S CLOSEST · 76 AU", SED, vis(t, S.lt(1, 0.4)))):
                circle(c, X(au), y, 12, colr, pk)
                line(c, X(au), y + 20, X(au), y + 120 + (au == 30) * 80, colr, 3, pk)
                T(c, nm, X(au) - (120 if au == 76 else 0), y + 160 + (au == 30) * 80, 32, ts, colr, pk, w=800, fam="Inter", maxw=520, shadow=0)
            C(c, "1 AU = EARTH–SUN DISTANCE", 960, 140, vis(t, b(0)), ts, size=32, dot=ICE)
            C(c, "NEPTUNE CAN'T HAVE FLUNG IT OUT THERE", 1100, 860, vis(t, S.lt(1, 0.55)), ts, size=30, dot=PINK)
        if sw > 0:
            with Layer(c, sw):
                cx, cy = 700, 560
                solar_core(c, cx, cy, t, 1.6, ty=0.6)
                e = 0.85; A = 1000 / (1 + e) * 1.0
                orbit(c, cx, cy, A, e, 180, SED, 0.85, w=4, ty=0.6, frac=eout(prog(t, S.lt(1, 0.72), 2.5)))
                E = kep(t * 0.05, e); ox, oy = opos(cx, cy, A, e, 180, E, 0.6)
                ball(c, ox, oy, 12, SED)
                CY(c, "ONE ORBIT ≈ 11,000 YEARS", 1300, 860, vis(t, S.lt(1, 0.85)), ts, size=36)
                TS(c, "NOT TO SCALE", 1780, 1040, 22, ts, DIM, 1, maxw=260)
    def pCluster(c, ts, b):
        sh = ts != 1
        cluster_view(c, 820 if not sh else 760, 560 if not sh else 520, 520 if not sh else 600, t, 1.0, draw=clamp((t - b(0)) / 3.0), planet=0.0, ty=0.6)
        if not sh:
            C(c, "TRUJILLO & SHEPPARD (2014): THEY POINT THE SAME WAY", 960, 110, vis(t, b(0) + 1.5), ts, size=30, dot=ICE)
            TS(c, "SKETCH · ORBITS NOT TO SCALE", 1700, 1030, 22, ts, DIM, vis(t, b(0)), maxw=600)
        else:
            C(c, "POINTING THE SAME WAY", 960, 980, vis(t, b(0) + 1.5), ts, size=30, dot=ICE)
    def pNine(c, ts, b):
        cluster_view(c, 820, 560, 460, t, 1.0, draw=1.0, planet=vis(t, b(0) + 0.4), ty=0.6, pr=(1600, 360))
        C(c, "PLANET NINE · BATYGIN & BROWN, CALTECH, 2016", 960, 100, vis(t, b(0)), ts, size=32, dot=PINK)
        C(c, "≈10 × EARTH'S MASS", 1580, 520, vis(t, b(0) + 1.4), ts, size=30, dot=PINK)
        C(c, "ONE ORBIT: 10,000–20,000 YEARS", 1450, 980, vis(t, b(0) + 2.6), ts, size=30, dot=LAV)
        TS(c, "PREDICTED, NEVER SEEN · SKETCH", 300, 1030, 22, ts, DIM, vis(t, b(0)), maxw=600)
    def pOdds(c, ts, b):
        rng = random.Random(5)
        for k in range(140):
            x = 200 + (k % 20) * 80; y = 260 + (k // 20) * 70
            hit = k == 87
            circle(c, x, y, 16 if hit else 9, PINK if hit else DIM, vis(t, b(0) + 0.004 * k) * (1 if hit else 0.45))
        T(c, "1 IN ≈14,000", 960, 820, 150, ts, PINK, vis(t, b(0) + 0.6), stroke=8, stroke_col=INK)
        C(c, "THEIR ODDS IT WAS JUST LUCK (2016)", 960, 980, vis(t, b(0) + 1.0), ts, size=30, dot=ICE)
    def pUnseen(c, ts, b):
        sgrid(c, 240, 160, 1680, 880, vis(t, b(0)), step=120)
        q = (t - b(0)) * 0.6
        x = 240 + (q % 1.0) * 1440
        line(c, x, 160, x, 880, PINK, 4, 0.8 * vis(t, b(0)))
        c.drawRect(skia.Rect.MakeLTRB(240, 160, x, 880), paint(PINK, 0.06 * vis(t, b(0))))
        T(c, "NOT FOUND", 960, 520, 140, ts, "#ffffff", vis(t, b(0) + 0.5), stroke=8, stroke_col=INK)
        C(c, "10 YEARS OF SEARCHING", 960, 980, vis(t, b(0) + 0.8), ts, size=32, dot=LAV)
    P = {"sedna": pSedna, "au": pAU, "cluster": pCluster, "nine": pNine, "odds": pOdds, "unseen": pUnseen}
    order = [("sedna", 0, lb(S, 0)), ("au", S.ls(1), lb(S, 1)), ("cluster", S.ls(2), lb(S, 2)), ("nine", S.ls(3), lb(S, 3)),
             ("odds", S.ls(4), lb(S, 4)), ("unseen", S.ls(5), lb(S, 5))]
    run(c, W, H, t, S, P, order)

# ------------------------------------------------------------------ hp11_x2
def hp11_x2(c, W, H, t, S):
    def pPaper(c, ts, b):
        doc(c, 640, 540, 760, 820, vis(t, b(0)), rot=-2, lines_=[("MONTHLY NOTICES OF THE", 26, "#5a6a80", 700), ("ROYAL ASTRONOMICAL SOCIETY", 26, "#5a6a80", 700),
                                                                  ("SIGNATURES OF AN EARTH-CLASS", 40, "#0b1030", 900), ("PLANET IN THE DISTANT", 40, "#0b1030", 900),
                                                                  ("SOLAR SYSTEM", 40, "#0b1030", 900), ("~", 0, 0, 0), ("~", 0, 0, 0)])
        C(c, "PUBLISHED 23 NOV 2026", 1440, 300, vis(t, b(0) + 0.4), ts, size=32, dot=PINK)
        kv(c, ts, "THE TEAM", [("PATRYK SOFIA LYKAWKA · KINDAI UNIV.", vis(t, S.lt(0, 0.35))), ("PEDRO BERNARDINELLI", vis(t, S.lt(0, 0.5))),
                                ("JONATHAN HORNER", vis(t, S.lt(0, 0.6)))], 1440, 460, vis(t, S.lt(0, 0.3)), ICE, size=26)
    def pSim(c, ts, b):
        cx, cy = 960, 540
        T_ = clamp((t - b(0)) / max(4.0, S.le(1) - b(0)))
        sun(c, cx, cy, 24, t)
        rn = lerp(150, 260, ease(T_))
        c.drawOval(skia.Rect.MakeLTRB(cx - rn, cy - rn * 0.55, cx + rn, cy + rn * 0.55), paint(NEP, 0.8, stroke=3))
        M = t * 0.5; ball(c, cx + rn * math.cos(M), cy + rn * math.sin(M) * 0.55, 12, NEP)
        arrow(c, cx + rn + 20, cy, cx + rn + 90, cy, NEP, 5, vis(t, b(0) + 0.5) * (1 - T_))
        rng = random.Random(21)
        for k in range(260):
            r0 = rng.uniform(200, 340); an0 = rng.random() * 6.283
            kick = clamp((T_ * 1.3 - rng.random() * 0.8)) * rng.uniform(0, 1)
            e = 0.8 * kick; A = r0 * (1 + 2.5 * kick)
            E = kep((an0 + t * 0.3 * (300 / A) ** 1.5) % 6.283, min(e, 0.9))
            x, y = opos(cx, cy, A, min(e, 0.9), an0 * 57, E, 0.55)
            circle(c, x, y, 2.2, ICE, 0.75)
        T(c, f"{4.5 * ease(T_):.1f} BILLION YEARS", 960, 110, 64, ts, "#ffffff", vis(t, b(0)))
        C(c, "NEPTUNE DRIFTS OUTWARD", 400, 900, vis(t, b(0) + 1.0), ts, size=30, dot=NEP)
        C(c, "WHICH HIDDEN PLANET LEAVES WHAT WE SEE?", 960, 1000, vis(t, S.lt(2, 0.1)), ts, size=32, dot=PINK)
        TS(c, "SIMULATION SKETCH · NOT THEIR DATA", 1700, 900, 22, ts, DIM, vis(t, b(0)), maxw=500)
    def pOrbit(c, ts, b):
        sh = ts != 1
        cx, cy = (440, 540) if not sh else (330, 520)
        k = 0.95 if not sh else 1.5  # px per au
        sun(c, cx, cy, 16, t)
        c.drawCircle(cx, cy, 30 * k, paint(NEP, 0.9, stroke=2.5))
        for A, al in ((350, 0.9), (500, 0.6)):
            q = 200; e = 1 - q / A
            orbit(c, cx, cy, A * k, e, 180, PINK, al * vis(t, b(0) + (0 if A == 350 else 0.6)), w=3.5, ty=0.55, dash=([14, 10], t * 10) if A == 500 else None)
        e = 1 - 200 / 420; E = kep(t * 0.15, e); px, py = opos(cx, cy, 420 * k, e, 180, E, 0.55)
        ghost(c, px, py, 26, t, 1.0, q=False)
        pq = vis(t, b(0) + 1.2 if sh else S.lt(3, 0.3))
        line(c, cx, cy + 40, cx - 200 * k, cy + 40, ICE, 3, pq)
        TS(c, "≈200 AU", cx - 100 * k, cy + 80 * (1 if not sh else 1.25), 28, ts, ICE, pq, maxw=300)
        if not sh:
            C(c, "CLOSEST: ≈200 AU", 1560, 200, vis(t, S.lt(3, 0.3)), ts, size=32, dot=ICE)
            C(c, "AVERAGE: ≈350–500 AU", 1560, 300, vis(t, S.lt(3, 0.55)), ts, size=32, dot=PINK)
            C(c, "TILT ≈1–15°", 1560, 400, vis(t, S.lt(3, 0.8)), ts, size=32, dot=LAV)
            earth(c, 1420, 780, 70, rot=t * 15, sun_dir=-1, a=vis(t, b(0) + 0.5))
            ghost(c, 1720, 780, 88, t, vis(t, b(0) + 0.8))
            TS(c, "EARTH", 1420, 890, 26, ts, EBLUE, vis(t, b(0) + 0.5), maxw=200)
            TS(c, "1–2 EARTH MASSES (2 FITS BEST)", 1640, 915, 26, ts, PINK, vis(t, b(0) + 0.8), maxw=600)
            TS(c, "NEPTUNE'S ORBIT (30 AU)", cx, cy - 60, 22, ts, NEP, vis(t, b(0)), maxw=400)
            TS(c, "SIZE UNKNOWN · ORBITS DRAWN TO SCALE, SKETCH", 960, 1030, 22, ts, DIM, vis(t, b(0)), maxw=500)
        else:
            ghost(c, 1720, 300, 100, t, vis(t, b(0) + 0.3))
            C(c, "≈2 × EARTH'S MASS?", 1560, 930, vis(t, b(0) + 0.6), ts, size=28, dot=PINK)
    def pCompare(c, ts, b):
        T(c, "PLANET NINE vs PLANET X2", 960, 100, 60, ts, "#ffffff", vis(t, b(0)))
        ghost(c, 520, 480, 200, t, vis(t, b(0) + 0.2))
        ghost(c, 1400, 500, 110, t, vis(t, b(0) + 0.5))
        T(c, "PLANET NINE (2016)", 520, 770, 44, ts, LAV, vis(t, b(0) + 0.2), maxw=700)
        TS(c, "≈10 EARTH MASSES · FARTHER OUT", 520, 830, 28, ts, ICE, vis(t, b(0) + 0.3), maxw=700)
        T(c, "PLANET X2 (2026)", 1400, 770, 44, ts, PINK, vis(t, b(0) + 0.5), maxw=700)
        TS(c, "1–2 EARTH MASSES · CLOSER IN", 1400, 830, 28, ts, ICE, vis(t, b(0) + 0.6), maxw=700)
        C(c, "IN THEIR TEST OF ONE PLANET NINE VERSION: WORSE FIT", 960, 980, vis(t, S.lt(4, 0.45)), ts, size=28, dot=PINK)
    def pCaveat(c, ts, b):
        sh = ts != 1
        items = [("SIMULATIONS", True), ("NOT A SIGHTING", False), ("DOESN'T MATCH EVERYTHING", False), ("REAL TEST: FIND IT", True)]
        if sh:
            ghost(c, 960, 360, 170, t, 1.0)
            stamp(c, "NOT DETECTED", 960, 760, vis(t, b(0) + 0.3), 1.6, color=PINK, size=60)
            return
        ghost(c, 1500, 520, 200, t, vis(t, b(0)))
        T(c, "WHAT THIS IS, AND ISN'T", 760, 120, 60, ts, "#ffffff", vis(t, b(0)))
        for k, (s, ok) in enumerate(items):
            pk = vis(t, b(0) + [0.3, 0.8, S.lt(5, 0.45) - b(0), S.lt(5, 0.8) - b(0)][k]); y = 300 + k * 170
            (check if ok else xmark)(c, 300, y, 40, pk, colr=ICE if ok else PINK)
            T(c, s, 380, y, 52, ts, ICE if ok else PINK2, pk, align="l", maxw=900)
    def pCta(c, ts, b):
        # keep the 0.82H band (y ≈ 885 on the stage) clear for the subscribe button
        sunpt(c, 1500, 220, 14, t)
        ice_ground(c, -600, 2520, 640, 3400, a=vis(t, b(0)))
        T(c, "NEXT: STANDING ON PLANET X2", 960, 360, 60, ts, ICE, vis(t, b(0) + 0.3))
    P = {"paper": pPaper, "sim": pSim, "orbit": pOrbit, "compare": pCompare, "caveat": pCaveat, "cta": pCta}
    order = [("paper", 0, lb(S, 0)), ("sim", S.ls(1), lb(S, 1, 2)), ("orbit", S.ls(3), lb(S, 3)), ("compare", S.ls(4), lb(S, 4)),
             ("caveat", S.ls(5), lb(S, 5)), ("cta", S.ls(6), lb(S, 6))]
    run(c, W, H, t, S, P, order)

# ------------------------------------------------------------------ hp11_life
_GRID = {}
def dots_grid(n=200, size=600):
    if n not in _GRID:
        surf = skia.Surface(size, size); cc = surf.getCanvas(); cc.clear(skia.Color(0, 0, 0, 0))
        st = size / n
        for i in range(n):
            for j in range(n):
                cc.drawRect(skia.Rect.MakeXYWH(i * st, j * st, st * 0.7, st * 0.7), paint("#4a6a8f", 0.55))
        _GRID[n] = surf.makeImageSnapshot()
    return _GRID[n]

def hp11_life(c, W, H, t, S):
    def pSurf(c, ts, b):
        z = ease(prog(t, 0.0, max(4.0, S.le(1))))
        sunpt(c, 1300 - 80 * z, 300 + 30 * z, 22 + 8 * z, t, 1.0)
        ice_ground(c, -600 - 200 * z, 2520 + 200 * z, 800 - 90 * z, 3400)
        C(c, "STANDING ON PLANET X2 · AT ≈200 AU", 960, 110, vis(t, b(0)), ts, size=32, dot=PINK)
        C(c, "THE SUN: A DAZZLING POINT", 1300, 480, vis(t, b(1)), ts, size=30, dot=SUNC)
        RM(c, 1300, 560, vis(t, b(1) + 0.3), ts)
        TS(c, "IMAGINED VIEW · ILLUSTRATION", 960, 1030, 22, ts, DIM, vis(t, b(0)), maxw=600)
    def pBright(c, ts, b):
        sunpt(c, 340, 300, 18, t)
        moon(c, 340, 640, 40, a=vis(t, b(0) + 0.3))
        T(c, "≈10 × A FULL MOON", 340, 470, 40, ts, SUNC, vis(t, b(0)), maxw=560)
        TS(c, "FULL MOON ON EARTH", 340, 730, 24, ts, DIM, vis(t, b(0) + 0.3), maxw=500)
        pg = vis(t, b(0) + 1.4)
        if pg > 0:
            c.save(); c.translate(1060, 200)
            c.saveLayerAlpha(None, int(255 * pg)); c.drawImage(dots_grid(), 0, 0); c.restore(); c.restore()
            rect(c, 1060, 200, 3, 3, SUNC, pg); c.drawCircle(1061.5, 201.5, 18, paint(SUNC, pg, stroke=3))
            T(c, "1 IN 40,000", 1360, 870, 60, ts, SUNC, pg, maxw=700)
            TS(c, "OF THE SUNLIGHT EARTH GETS", 1360, 940, 26, ts, ICE, pg, maxw=700)
        RM(c, 340, 980, vis(t, b(0) + 0.5), ts)
    def pLight(c, ts, b):
        sun(c, 160, 540, 60, t)
        ghost(c, 1760, 540, 50, t, 1.0, q=False)
        q = clamp((t - b(0)) / 3.0)
        line(c, 230, 540, lerp(230, 1700, q), 540, SUNC, 6, 0.9)
        circle(c, lerp(230, 1700, q), 540, 12, "#ffffff", 1)
        T(c, "27+ HOURS", 960, 400, 120, ts, SUNC, vis(t, b(0) + 0.4), stroke=8, stroke_col=INK)
        C(c, "EARTH: ≈8 MINUTES", 960, 700, vis(t, b(0) + 1.0), ts, size=32, dot=EBLUE)
        RM(c, 960, 800, vis(t, b(0) + 1.2), ts)
    def pFar(c, ts, b):
        cx, cy = 320, 560; A = 520; e = 0.5
        orbit(c, cx, cy, A, e, 180, PINK, 0.7, w=3, ty=0.55, dash=([14, 10], t * 10))
        q = ease(clamp((t - b(0)) / 4.0)); E = lerp(0.0, math.pi, q)
        px, py = opos(cx, cy, A, e, 180, E, 0.55)
        sun(c, cx, cy, 20, t)
        ghost(c, px, py, 26, t, 1.0, q=False)
        dimv = lerp(1.0, 0.28, q)
        sunpt(c, 1500, 380, 26 * dimv + 4, t, a=0.4 + 0.6 * dimv)
        moon(c, 1500, 720, 50, a=vis(t, b(0) + 3.0))
        CY(c, "FAR END: ≈600 AU OR MORE", 1500, 160, vis(t, b(0) + 0.5), ts, size=32)
        C(c, "SUN ≈ AS BRIGHT AS A FULL MOON", 1500, 860, vis(t, b(0) + 3.0), ts, size=30, dot=SUNC)
        RM(c, 1500, 950, vis(t, b(0) + 3.2), ts)
    def pCold(c, ts, b):
        thermometer(c, 560, 540, 600, -240, tmax=20, tmin=-273, a=vis(t, b(0)), label=False, size=1.6)
        T(c, "≈ −240 °C", 1250, 420, 130, ts, ICE, vis(t, b(0) + 0.4), stroke=8, stroke_col=INK)
        C(c, "MAYBE NEVER WARMER (LYKAWKA & ITO, 2023)", 1250, 600, vis(t, b(0) + 0.8), ts, size=28, dot=ICE)
        C(c, "AN ESTIMATE FOR A PLANET LIKE THIS", 1250, 690, vis(t, b(0) + 1.2), ts, size=26, dot=LAV)
    def pHeat(c, ts, b):
        cx, cy, R = 760, 560, 300
        c.drawCircle(cx, cy, R, paint(shader=rad(cx, cy, R, [(0, "#ff8a3d", 1), (0.35, "#8a3a20", 1), (0.6, "#3e5f80", 1), (1, "#9fc3df", 1)])))
        c.drawCircle(cx, cy, R, paint(ICE, 0.6, stroke=4))
        pk = vis(t, b(0) + 0.3)
        for k in range(10):
            an = k / 10 * 6.283 + 0.3; L = 60 + 20 * math.sin(t * 3 + k)
            arrow(c, cx + math.cos(an) * (R + 10), cy + math.sin(an) * (R + 10), cx + math.cos(an) * (R + 10 + L), cy + math.sin(an) * (R + 10 + L), EMBER, 6, pk)
        for k in range(3):
            y = cy - 120 + k * 120
            arrow(c, 1760, y, 1500, y + (cy - y) * 0.3, SUNC, 3, 0.6 * vis(t, b(0) + 0.8))
        T(c, "INNER HEAT", 760, 140, 54, ts, EMBER, pk, maxw=600)
        T(c, "SUNLIGHT", 1660, 300, 40, ts, SUNC, vis(t, b(0) + 0.8), maxw=400)
        C(c, "IF IT'S ROCKY LIKE EARTH: INNER HEAT COULD WIN", 960, 980, vis(t, b(0) + 1.4), ts, size=28, dot=EMBER)
        RM(c, 1500, 900, vis(t, b(0) + 1.6), ts)
        TS(c, "CROSS-SECTION SKETCH", 760, 900, 22, ts, DIM, pk, maxw=400)
    def pYear(c, ts, b):
        cx, cy, R = 520, 520, 260
        c.drawCircle(cx, cy, R, paint(PINK, 0.3, stroke=18))
        q = clamp((t - b(0)) / max(3.0, S.dur - b(0) - 1)); pth = skia.Path()
        pth.addArc(skia.Rect.MakeLTRB(cx - R, cy - R, cx + R, cy + R), -90, 360 * eout(q))
        c.drawPath(pth, paint(PINK, 0.95, stroke=18))
        T(c, "1 ORBIT", cx, cy - 30, 50, ts, "#ffffff", 1, maxw=400)
        T(c, "≈6,500–11,000 YR", cx, cy + 40, 40, ts, PINK, 1, maxw=440)
        RM(c, cx, 880, vis(t, b(0) + 0.4), ts)
        x0, x1, y = 960, 1800, 560
        line(c, x0, y, x1, y, DIM, 4, vis(t, b(0) + 0.6))
        def X(ya): return lerp(x1, x0, ya / 11000)
        for ya, lab in ((11000, "11,000 YR AGO"), (6500, "6,500 YR AGO"), (0, "TODAY")):
            line(c, X(ya), y - 16, X(ya), y + 16, ICE, 3, vis(t, b(0) + 0.6))
            TS(c, lab, X(ya), y + 50, 22, ts, ICE, vis(t, b(0) + 0.6), maxw=260)
        rect(c, X(11000), y - 8, X(6500) - X(11000), 16, PINK, 0.8 * vis(t, b(0) + 1.0))
        pw = vis(t, S.lt(7, 0.7))
        circle(c, X(5200), y, 12, SUNC, pw)
        T(c, "FIRST WRITING ≈5,000+ YR AGO", X(5200), y - 70, 30, ts, SUNC, pw, w=800, fam="Inter", maxw=500, shadow=0)
        TS(c, "LAST TIME IT WAS HERE", (X(11000) + X(6500)) / 2, y + 100, 22, ts, PINK, vis(t, b(0) + 1.0), maxw=400)
    P = {"surf": pSurf, "bright": pBright, "light": pLight, "far": pFar, "cold": pCold, "heat": pHeat, "year": pYear}
    order = [("surf", 0, lb(S, 0, 1)), ("bright", S.ls(2), lb(S, 2)), ("light", S.ls(3), lb(S, 3)), ("far", S.ls(4), lb(S, 4)),
             ("cold", S.ls(5), lb(S, 5)), ("heat", S.ls(6), lb(S, 6)), ("year", S.ls(7), lb(S, 7))]
    run(c, W, H, t, S, P, order)

# ------------------------------------------------------------------ hp11_hard
def hp11_hard(c, W, H, t, S):
    def pQ(c, ts, b):
        ghost(c, 960, 480, 200, t, 1.0)
        T(c, "WHY HAVEN'T WE SEEN IT?", 960, 850, 90, ts, "#ffffff", vis(t, b(0) + 0.2), stroke=8, stroke_col=INK)
    def pReflect(c, ts, b):
        sx, px, ex = 200, 1660, 420
        sun(c, sx, 420, 50, t)
        earth(c, ex, 760, 40, rot=t * 15, sun_dir=-1)
        ghost(c, px, 420, 40, t, 1.0, q=False)
        q = clamp((t - b(0)) / 2.5)
        line(c, sx + 60, 420, lerp(sx + 60, px - 50, q), 420, SUNC, 5, 0.9)
        q2 = clamp((t - b(0) - 2.5) / 2.5)
        if q2 > 0: line(c, px - 40, 450, lerp(px - 40, ex + 50, q2), lerp(450, 740, q2), FROST, 5, 0.9)
        C(c, "OUT: FADES WITH DISTANCE²", 960, 330, vis(t, b(0) + 0.8), ts, size=30, dot=SUNC)
        C(c, "BACK: FADES AGAIN", 1150, 700, vis(t, b(0) + 3.0), ts, size=30, dot=FROST)
        p3 = vis(t, S.lt(2, 0.35))
        T(c, "10 × FARTHER →", 520, 960, 44, ts, "#ffffff", p3, maxw=600)
        T(c, "1/100", 1040, 960, 54, ts, DIM, p3, maxw=300)
        line(c, 960, 960, 1120, 960, PINK, 6, vis(t, S.lt(2, 0.55)))
        T(c, "1/10,000", 1400, 960, 64, ts, PINK, vis(t, S.lt(2, 0.6)), maxw=500)
        T(c, "THE LIGHT FADES TWICE", 960, 100, 60, ts, "#ffffff", vis(t, b(0)))
    def pFaint(c, ts, b):
        x0, x1, y = 200, 1720, 520
        line(c, x0, y, x1, y, DIM, 4)
        pts = [(0, "BRIGHTEST STARS", 1.0), (0.3, "DIMMEST STAR YOU CAN SEE", 0.7), (1.0, "PLANET X2 (AT BEST)", 0.1)]
        for k, (f, lab, br) in enumerate(pts):
            pk = vis(t, b(0) + 0.4 * k); x = lerp(x0, x1, f)
            if k < 2: circle(c, x, y, 18 * br + 4, "#ffffff", pk)
            else: ghost(c, x, y, 20, t, pk, q=False)
            T(c, lab, x, y + (70 if k != 1 else -70), 28, ts, ICE if k < 2 else PINK, pk, w=800, fam="Inter", maxw=520, shadow=0)
        pr = vis(t, b(0) + 1.4)
        arrow(c, lerp(x0, x1, 0.32), y + 150, x1 - 20, y + 150, PINK, 6, pr)
        T(c, "≥100,000 × TOO FAINT FOR YOUR EYES", 1050, y + 230, 40, ts, PINK, pr, maxw=1300)
        RM(c, 960, 980, vis(t, b(0) + 1.6), ts)
        T(c, "YOU'D NEED A BIG TELESCOPE", 960, 120, 56, ts, "#ffffff", vis(t, S.lt(3, 0.6)))
    def pCreep(c, ts, b):
        q = (t - b(0))
        ax = 200 + (q * 260) % 1600
        line(c, ax - 220, 260, ax, 260, SUNC, 6, 0.4); circle(c, ax, 260, 10, SUNC)
        TS(c, "ASTEROID NEAR EARTH: CROSSES THE SKY IN HOURS", 960, 200, 26, ts, SUNC, vis(t, b(0)), maxw=1400)
        blink(c, 960, 520, 600, 300, q, vis(t, b(0) + 0.5), seed=55, mover=(0.5, 0.5), shift=(0.012, 0), period=1.2, labels=False, nstars=24)
        TS(c, "DISTANT PLANET: NIGHT 1 → NIGHT 2", 960, 700, 26, ts, PINK, vis(t, b(0) + 0.5), maxw=900)
        pc = vis(t, S.lt(4, 0.6))
        circle(c, 1700, 900, 26, "#e9c46a", pc); circle(c, 1700, 900, 18, "#c9a24a", pc)
        line(c, 240, 900, 1660, 900, ICE, 3, pc, dash=([12, 10], 0)); circle(c, 220, 900, 16, "#ffffff", pc)
        TS(c, "A COIN SEEN FROM ½ KM ≈ ITS NIGHTLY SHIFT", 960, 960, 26, ts, ICE, pc, maxw=1300)
        RM(c, 960, 1030, pc, ts, size=22)
    def pWise(c, ts, b):
        cx, cy = 760, 560
        for k in range(5):
            r = 120 + k * 90
            c.drawCircle(cx, cy, r, paint(FROST, 0.12 + 0.05 * k, stroke=2))
        c.drawCircle(cx, cy, 480, paint(FROST, 0.10))
        c.drawCircle(cx, cy, 480, paint(FROST, 0.8, stroke=4))
        sun(c, cx, cy, 16, t)
        TS(c, "10,000 AU", cx, cy - 500, 28, ts, FROST, vis(t, b(0)), maxw=300)
        C(c, "NASA WISE, 2014: NOTHING SATURN-SIZED OR BIGGER", 1400, 160, vis(t, b(0) + 0.3), ts, size=28, dot=FROST)
        ghost(c, cx + 140, cy - 60, 18, t, vis(t, b(0) + 1.5), q=False)
        C(c, "A SMALL, COLD WORLD: TOO FAINT FOR THAT SEARCH", 1300, 900, vis(t, b(0) + 1.8), ts, size=28, dot=PINK)
        TS(c, "NOT TO SCALE", 1780, 1040, 22, ts, DIM, 1, maxw=260)
    def pPatch(c, ts, b):
        sgrid(c, 120, 180, 1800, 900, 1.0, step=120)
        q = (t - b(0)) * 0.35
        x = 120 + (q % 1.0) * 1680
        c.drawRect(skia.Rect.MakeLTRB(120, 180, x, 900), paint(FROST, 0.07)); line(c, x, 180, x, 900, PINK, 4, 0.8)
        c.drawPath(poly([(300, 760), (700, 420), (1200, 330), (1700, 380), (1650, 520), (1150, 470), (720, 600), (380, 860)]),
                   paint(PINK, 0.12 * vis(t, b(0) + 0.5)))
        C(c, "WHERE IT MIGHT BE: A WIDE BAND", 960, 980, vis(t, b(0) + 0.6), ts, size=30, dot=PINK)
        T(c, "OVER AND OVER AGAIN", 960, 100, 60, ts, "#ffffff", vis(t, b(0) + 1.0))
        TS(c, "ILLUSTRATIVE REGION", 1700, 1040, 22, ts, DIM, 1, maxw=400)
    P = {"q": pQ, "reflect": pReflect, "faint": pFaint, "creep": pCreep, "wise": pWise, "patch": pPatch}
    order = [("q", 0, lb(S, 0)), ("reflect", S.ls(1), lb(S, 1, 2)), ("faint", S.ls(3), lb(S, 3)), ("creep", S.ls(4), lb(S, 4)),
             ("wise", S.ls(5), lb(S, 5)), ("patch", S.ls(6), lb(S, 6))]
    run(c, W, H, t, S, P, order)

# ------------------------------------------------------------------ hp11_search
def hp11_search(c, W, H, t, S):
    def pTiles(c, ts, b):
        cx, cy, R = 960, 840, 600
        p = clamp((t - b(0)) / 4.0)
        sky_dome(c, cx, cy, R, (t - b(0)) * 0.35 % 1.0001, t)
        rect(c, 0, cy + 2, 1920, 300, "#050a14")
        dome(c, 960, cy + 2, 60, slit=1.0)
        T(c, "RUBIN, EVERY FEW NIGHTS", 960, 100, 60, ts, "#ffffff", vis(t, b(0)))
        n = counter(t, S.ls(1), max(1.0, S.le(1) - S.ls(1)), 800)
        T(c, f"VISITS PER SPOT: ≈{n}", 960, 990, 50, ts, PINK, vis(t, S.ls(1)), maxw=1200)
    def pTNO(c, ts, b):
        cx, cy = 960, 560
        sun(c, cx, cy, 18, t)
        c.drawOval(skia.Rect.MakeLTRB(cx - 200, cy - 110, cx + 200, cy + 110), paint(NEP, 0.8, stroke=3))
        TS(c, "NEPTUNE", cx, cy - 140, 24, ts, NEP, 1, maxw=300)
        rng = random.Random(8); n = counter(t, b(0) + 0.3, 3.0, 380)
        for k in range(n):
            an = rng.random() * 6.283; r = rng.uniform(230, 520)
            circle(c, cx + r * math.cos(an + t * 0.02), cy + r * math.sin(an + t * 0.02) * 0.55, 3, ICE, 0.85)
        T(c, f"≈{n} NEW OBJECTS BEYOND NEPTUNE", 960, 100, 56, ts, "#ffffff", vis(t, b(0)))
        C(c, "FIRST ≈6 WEEKS OF TEST IMAGES (NSF, JUNE 2026)", 960, 990, vis(t, b(0) + 1.0), ts, size=28, dot=FROST)
        TS(c, "DOTS ILLUSTRATIVE", 1760, 1040, 22, ts, DIM, 1, maxw=300)
    def pBlink(c, ts, b):
        blink(c, 560, 540, 760, 520, t - b(0), 1.0, seed=31, tag=("1930", "1930"), period=1.2)
        blink(c, 1380, 540, 760, 520, t - b(0) + 0.3, vis(t, b(0) + 0.8), seed=88, tag=("2026", "2026"), period=1.0)
        T(c, "LOOK FOR THE DOT THAT MOVED", 960, 120, 60, ts, "#ffffff", vis(t, b(0)))
        C(c, "TOMBAUGH'S PLATES → RUBIN + SOFTWARE", 960, 950, vis(t, b(0) + 1.2), ts, size=30, dot=PINK)
    def pTwo(c, ts, b):
        T(c, "TWO WAYS TO TEST IT", 960, 100, 60, ts, "#ffffff", vis(t, b(0)))
        p1 = vis(t, b(0) + 0.3)
        blink(c, 520, 480, 640, 400, t - b(0), p1, seed=63, labels=False)
        T(c, "1. CATCH IT DIRECTLY", 520, 760, 40, ts, PINK, p1, maxw=700)
        p2 = vis(t, S.lt(4, 0.3))
        cluster_view(c, 1300, 480, 300, t, p2, draw=1.0, planet=0.0, n=9, ty=0.6)
        T(c, "2. MAP MANY MORE ORBITS", 1400, 760, 40, ts, ICE, p2, maxw=700)
        C(c, "THE PLANET X2 TEAM'S PROPOSED TEST: RUBIN'S SURVEY", 960, 960, vis(t, S.lt(4, 0.75)), ts, size=28, dot=PINK)
    def pOdds(c, ts, b):
        donut(c, 760, 520, 230, 0.75 * eout(vis(t, b(0) + 0.3)), PINK, 1.0, bg="#ffffff")
        T(c, "70–80%", 760, 520, 90, ts, "#ffffff", vis(t, b(0) + 0.5), maxw=360)
        C(c, "SCOTT SHEPPARD'S ESTIMATE, 2025", 1380, 400, vis(t, b(0) + 0.6), ts, size=30, dot=PINK)
        C(c, "CHANCE RUBIN FINDS PLANET NINE", 1380, 490, vis(t, b(0) + 0.9), ts, size=30, dot=ICE)
        C(c, "…IF IT'S REAL", 1380, 580, vis(t, b(0) + 1.3), ts, size=30, dot=LAV)
    P = {"tiles": pTiles, "tno": pTNO, "blink": pBlink, "two": pTwo, "odds": pOdds}
    order = [("tiles", 0, lb(S, 0, 1)), ("tno", S.ls(2), lb(S, 2)), ("blink", S.ls(3), lb(S, 3)), ("two", S.ls(4), lb(S, 4)),
             ("odds", S.ls(5), lb(S, 5))]
    run(c, W, H, t, S, P, order)

# ------------------------------------------------------------------ hp11_twist
def bh(c, x, y, r, t, a=1.0):
    if a <= 0: return
    with Layer(c, a):
        for k in range(3): c.drawCircle(x, y, r * (1.4 + 0.25 * k), paint(LAV, 0.25 - 0.07 * k, stroke=3))
        c.drawCircle(x, y, r * 1.18, paint(shader=rad(x, y, r * 1.18, [(0, "#000000", 1), (0.8, "#000000", 1), (1, "#ffd8a8", 0.9)])))
        circle(c, x, y, r, "#000000")

def hp11_twist(c, W, H, t, S):
    def pNone(c, ts, b):
        f = 1 - ease(prog(t, b(0) + 0.8, 2.0))
        ghost(c, 960, 470, 200, t, f)
        c.drawCircle(960, 470, 200, paint(PINK, 0.6 * (1 - f), stroke=4, dash=([16, 14], t * 10)))
        T(c, "NO PLANET AT ALL?", 960, 860, 110, ts, "#ffffff", vis(t, b(0) + 0.3), stroke=8, stroke_col=INK)
    def pLowell(c, ts, b):
        blink(c, 620, 520, 760, 520, t, 0.6, seed=31, labels=False)
        stamp(c, "PLANET X: NOT REAL", 620, 520, vis(t, b(0) + 0.3), 1.0, color=PINK, size=60)
        T(c, "A TRICK OF HOW WE LOOK?", 1420, 520, 56, ts, "#ffffff", vis(t, S.lt(1, 0.55)), maxw=800)
    def pBias(c, ts, b):
        cx, cy = 960, 560
        sun(c, cx, cy, 16, t)
        R = 420
        c.drawCircle(cx, cy, R, paint(DIM, 0.35, stroke=2, dash=([10, 10], 0)))
        for ang in (-30, 10, 200):
            pth = skia.Path(); pth.moveTo(cx, cy)
            pth.arcTo(skia.Rect.MakeLTRB(cx - R - 60, cy - R - 60, cx + R + 60, cy + R + 60), ang - 12, 24, False); pth.close()
            c.drawPath(pth, paint(FROST, 0.22 * vis(t, b(0) + 0.3)))
        rng = random.Random(14)
        for k in range(30):
            an = rng.random() * 360; r = rng.uniform(260, 470)
            inside = any(abs(((an - a0 + 180) % 360) - 180) < 12 for a0 in (-30, 10, 200))
            x, y = cx + r * math.cos(math.radians(an)), cy + r * math.sin(math.radians(an))
            circle(c, x, y, 7, PINK if inside else DIM, vis(t, b(0) + 1.2) if inside else 0.25 * vis(t, b(0) + 1.2))
        C(c, "WHERE SURVEYS LOOKED (SKETCH)", 1500, 200, vis(t, b(0) + 0.3), ts, size=28, dot=FROST)
        C(c, "FOUND = WHERE WE LOOKED", 1500, 900, vis(t, b(0) + 1.6), ts, size=30, dot=PINK)
        C(c, "MISSED", 380, 900, vis(t, b(0) + 1.8), ts, size=28, dot=DIM)
    def pNapier(c, ts, b):
        cx, cy = 760, 560
        solar_core(c, cx, cy, t, 1.4, ty=0.6)
        rng = random.Random(41); q = clamp((t - b(0)) / 3.0)
        for k in range(14):
            f = clamp(q * 14 - k)
            if f <= 0: continue
            A = rng.uniform(240, 420); e = rng.uniform(0.7, 0.85); ang = k * 360 / 14 + rng.uniform(-10, 10)
            orbit(c, cx, cy, A, e, ang, ICE, 0.55 * f, w=2, ty=0.6, frac=eout(f))
        C(c, "NAPIER ET AL., 2021 · 3 SURVEYS · 14 OBJECTS", 1300, 120, vis(t, b(0)), ts, size=28, dot=ICE)
        CY(c, "NO EVIDENCE OF CLUSTERING", 1400, 860, vis(t, b(0) + 2.0), ts, size=34)
        C(c, "PLANET NINE TEAM: THE PATTERN IS REAL", 1400, 960, vis(t, S.lt(3, 0.8)), ts, size=28, dot=PINK)
        TS(c, "SKETCH", 300, 1030, 22, ts, DIM, 1, maxw=200)
    def pAmmo(c, ts, b):
        cx, cy = 760, 560
        solar_core(c, cx, cy, t, 1.4, ty=0.6)
        for k, ang in enumerate((-30, -15, -5, 10)):
            orbit(c, cx, cy, 400 - k * 30, 0.82, ang, ICE, 0.6, w=2.5, ty=0.6)
        pa = vis(t, b(0) + 0.8)
        orbit(c, cx, cy, 360, 0.8, 170, PINK, pa, w=4, ty=0.6, frac=eout(pa))
        E = kep(t * 0.1, 0.8); ox, oy = opos(cx, cy, 360, 0.8, 170, E, 0.6); circle(c, ox, oy, 9, PINK2, pa)
        C(c, "2023 KQ14 · \"AMMONITE\"", 1450, 300, vis(t, b(0) + 0.5), ts, size=32, dot=PINK)
        C(c, "POINTS THE OTHER WAY", 1450, 400, vis(t, b(0) + 1.0), ts, size=30, dot=PINK)
        C(c, "NATURE ASTRONOMY, JULY 2025", 1450, 500, vis(t, b(0) + 1.4), ts, size=28, dot=ICE)
        C(c, "MAY MAKE PLANET NINE LESS LIKELY", 1250, 960, vis(t, S.lt(4, 0.65)), ts, size=30, dot=LAV)
        TS(c, "SKETCH", 300, 1030, 22, ts, DIM, 1, maxw=200)
    def pBH(c, ts, b):
        bh(c, 620, 500, 90, t, vis(t, b(0) + 0.6))
        pg = vis(t, S.lt(5, 0.55))
        circle(c, 1100, 500, 90, "#ff9a4a", pg); circle(c, 1100, 500, 90, "#ffd0a0", 0.5 * pg, stroke=4)
        for k in range(8): line(c, 1100, 500, 1100 + 80 * math.cos(k * 0.785), 500 + 80 * math.sin(k * 0.785), "#ffd0a0", 3, 0.5 * pg)
        TS(c, "GRAPEFRUIT", 1100, 640, 28, ts, "#ffb37a", pg, maxw=300)
        TS(c, "PRIMORDIAL BLACK HOLE?", 620, 660, 28, ts, LAV, vis(t, b(0) + 0.6), maxw=500)
        C(c, "SCHOLTZ & UNWIN, 2020", 1500, 260, vis(t, b(0) + 0.3), ts, size=30, dot=LAV)
        CY(c, "A FRINGE IDEA · NO EVIDENCE YET", 960, 900, vis(t, S.lt(5, 0.85)), ts, size=34)
        TS(c, "SIZES ILLUSTRATIVE", 1700, 1040, 22, ts, DIM, 1, maxw=400)
    def pCount(c, ts, b):
        for k, (s, colr) in enumerate((("PLANET?", PINK), ("NONE?", ICE))):
            T(c, s, 620 + k * 680, 420, 170, ts, colr, vis(t, b(0) + 0.6 * k), stroke=8, stroke_col=INK, maxw=640)
        mountain(c, 300, 1620, 980, 220)
        dome(c, 960, 770, 80, slit=1.0)
        C(c, "RUBIN IS WATCHING", 960, 1030 - 70, vis(t, S.lt(7, 0.4)), ts, size=30, dot=PINK)
    P = {"none": pNone, "lowell": pLowell, "bias": pBias, "napier": pNapier, "ammo": pAmmo, "bh": pBH, "count": pCount}
    order = [("none", 0, lb(S, 0)), ("lowell", S.ls(1), lb(S, 1)), ("bias", S.ls(2), lb(S, 2)), ("napier", S.ls(3), lb(S, 3)),
             ("ammo", S.ls(4), lb(S, 4)), ("bh", S.ls(5), lb(S, 5)), ("count", S.ls(6), lb(S, 6))]
    run(c, W, H, t, S, P, order)

# ------------------------------------------------------------------ hp11_rogue (standalone Short, "rogue" look)
def rogue_planet(c, x, y, r, t, a=1.0):
    """a starless world: almost black, lit only by a faint infrared glow from its own heat."""
    if a <= 0: return
    with Layer(c, a):
        circle(c, x, y, r * 1.7, EMBER, 0.10, blur=r * 0.5)
        c.drawCircle(x, y, r, paint(shader=rad(x + r * 0.3, y + r * 0.35, r * 1.4, [(0, "#4a1a14", 1), (0.6, "#1a0a0c", 1), (1, "#050203", 1)])))
        c.save(); pp = skia.Path(); pp.addCircle(x, y, r); c.clipPath(pp, doAntiAlias=True)
        for k in range(5):
            yy = y - r + (k + 0.5) * 2 * r / 5 + 6 * math.sin(t * 0.6 + k)
            line(c, x - r, yy, x + r, yy + 10, "#6a2a1a", r * 0.08, 0.35)
        c.restore()
        c.drawCircle(x, y, r, paint(EMBER, 0.55, stroke=max(2, r * 0.03)))

def hp11_rogue(c, W, H, t, S):
    mode = S.opts.get("mode", "hook")
    def body(c, ts, b):
        if mode == "hook":
            dx = -t * 30
            rogue_planet(c, 1100 + dx, 540, 330, t)
            T(c, "NO STAR", 420, 300, 70, ts, EMBER2, vis(t, S.lt(0, 0.2)), maxw=700)
            C(c, "MORE THAN STARS? (ONE ESTIMATE)", 520, 860, vis(t, S.lt(0, 0.65)), ts, size=26, dot=VIO)
        elif mode == "lens":
            sx, sy = 1300, 420
            q = clamp((t - 0.3) / max(2.0, S.dur - 1.0))
            px = lerp(500, 1900, q); d = abs(px - sx) / 400
            boost = 1 + 2.5 * math.exp(-d * d * 3)
            circle(c, sx, sy, 16 * boost, "#fff4e0", 1); circle(c, sx, sy, 40 * boost, "#ffd9a8", 0.25, blur=20)
            rogue_planet(c, px, sy + 30, 70, t)
            x0, x1, y0 = 300, 1620, 920
            line(c, x0, y0, x1, y0, DIM, 3)
            pth = skia.Path()
            for j in range(101):
                qq = j / 100
                if qq > q: break
                ppx = lerp(500, 1900, qq); dd = abs(ppx - sx) / 400
                yy = y0 - 260 * math.exp(-dd * dd * 3)
                (pth.moveTo if j == 0 else pth.lineTo)(lerp(x0, x1, qq), yy)
            c.drawPath(pth, paint(EMBER, 1, stroke=6))
            TS(c, "BACKGROUND STAR'S BRIGHTNESS", 960, 1000, 26, ts, EMBER2, 1, maxw=1200)
        elif mode == "weigh":
            rogue_planet(c, 700, 500, 220, t)
            ball(c, 1400, 520, 150, "#d9b97a", vis(t, 0.6))
            c.drawOval(skia.Rect.MakeLTRB(1400 - 260, 520 - 50, 1400 + 260, 520 + 50), paint("#e9d3a0", 0.6 * vis(t, 0.6), stroke=10))
            T(c, "≈ SATURN'S MASS", 1050, 870, 80, ts, EMBER2, vis(t, 0.9), maxw=1300)
            C(c, "SUBO DONG ET AL. · EARTH + GAIA VIEWS", 960, 110, vis(t, 0.3), ts, size=26, dot=EMBER)
        elif mode == "outer":
            cx, cy = 600, 560
            sun(c, cx, cy, 18, t)
            c.drawOval(skia.Rect.MakeLTRB(cx - 260, cy - 140, cx + 260, cy + 140), paint(NEP, 0.8, stroke=3))
            q = clamp((t - 0.2) / max(2.0, S.dur - 0.5))
            rx, ry = lerp(1900, 1100, q), lerp(150, 900, q)
            rng = random.Random(3)
            for k in range(36):
                an = rng.random() * 6.283; r = rng.uniform(330, 560)
                x, y = cx + r * math.cos(an), cy + r * math.sin(an) * 0.55
                d = math.hypot(x - rx, y - ry); pull = clamp(1 - d / 500) * 60
                x += (rx - x) / max(d, 1) * pull; y += (ry - y) / max(d, 1) * pull
                circle(c, x, y, 5, "#d8f1ff", 0.9)
            rogue_planet(c, rx, ry, 90, t)
            arrow(c, rx + 60, ry - 100, rx - 20, ry - 10, EMBER, 6, 0.8)
            TS(c, "SKETCH", 1780, 1040, 22, ts, DIM, 1, maxw=200)
        elif mode == "inner":
            cx, cy = 760, 540
            sun(c, cx, cy, 30, t)
            for k, (r, colr) in enumerate(((110, "#b0a08a"), (170, "#e8c07a"), (240, EBLUE), (330, MARS))):
                c.drawOval(skia.Rect.MakeLTRB(cx - r, cy - r * 0.55, cx + r, cy + r * 0.55), paint(colr, 0.6, stroke=2.5))
                M = t * (1.2 / (k + 1)) + k; circle(c, cx + r * math.cos(M), cy + r * math.sin(M) * 0.55, 9, colr)
            T(c, ">95%", 1460, 420, 150, ts, EMBER2, vis(t, S.lt(0, 0.5)), maxw=600)
            TS(c, "OF RUNS: NO PLANET LOST", 1460, 560, 32, ts, EMBER2, vis(t, S.lt(0, 0.55)), maxw=600)
            TS(c, "STARS PASSING WITHIN 100 AU · MNRAS 2023", 1460, 640, 24, ts, DIM, vis(t, S.lt(0, 0.55)), maxw=700)
            ball(c, 1460, 820, 30, EMBER, vis(t, S.lt(0, 0.8)))
            TS(c, "A PLANET: FAR LIGHTER", 1460, 900, 26, ts, EMBER2, vis(t, S.lt(0, 0.82)), maxw=600)
        elif mode == "roman":
            scope(c, 600, 500, 300, ang=-25, a=1.0, colr="#e9e0ff")
            rng = random.Random(6); n = counter(t, 0.3, 2.5, 400)
            for k in range(n):
                circle(c, 1100 + rng.uniform(0, 700), 200 + rng.uniform(0, 700), 6, EMBER, 0.85)
            T(c, f"≈{n}", 1450, 540, 150, ts, "#ffffff", vis(t, 0.3), stroke=8, stroke_col="#200a10", maxw=600)
            TS(c, "GENERIC TELESCOPE · ILLUSTRATION", 600, 1000, 22, ts, DIM, 1, maxw=600)
    _LK[0] = "rogue"
    run(c, W, H, t, S, {"a": body}, [("a", 0, Bt([0]))], look="rogue")

# ------------------------------------------------------------------ hp11_orbit (extra Short, "orb" look)
def sunlight_bar(c, x, y, w, frac, label, ts, a=1.0, colr=AMB):
    bar(c, x - w / 2, y, w, 40, frac, colr, 1, a=a)
    TS(c, label, x, y - 34 * (1 if ts == 1 else 1.3), 26, ts, AMB2, a, maxw=w + 200)

def hp11_orbit(c, W, H, t, S):
    mode = S.opts.get("mode", "hook")
    def body(c, ts, b):
        if mode == "hook":
            cx, cy = 860, 540
            sun(c, cx, cy, 70, t)
            e = 0.0167 * 6; A = 560
            orbit(c, cx, cy, A, e, 0, AMB2, 0.7, w=3, ty=0.55)
            q = ease(clamp((t - 0.2) / 2.0)); E = lerp(-1.0, 0.0, q)
            x, y = opos(cx, cy, A, e, 0, E, 0.55)
            earth(c, x, y, 46, rot=t * 20, sun_dir=-1)
            C(c, "PERIHELION", x, y - 100, vis(t, 1.0), ts, size=28, dot=AMB)
            TS(c, "ECCENTRICITY EXAGGERATED ×6", 1700, 1040, 22, ts, DIM, 1, maxw=500)
        elif mode == "peri":
            sun(c, 160, 540, 90, t)
            for k, (d, lab, colr) in enumerate(((147.1, "3 JAN: ≈147.1 MILLION KM", AMB), (152.1, "EARLY JULY: ≈152.1 MILLION KM", EBLUE))):
                y = 420 + k * 240; x = 160 + (d - 120) * 46
                line(c, 260, y, x - 50, y, colr, 4, vis(t, 0.3 + 0.5 * k))
                earth(c, x, y, 36, rot=t * 20, sun_dir=-1, a=vis(t, 0.3 + 0.5 * k))
                TS(c, lab, 900, y - 60, 28, ts, colr, vis(t, 0.3 + 0.5 * k), maxw=1100)
            CY(c, "≈5 MILLION KM CLOSER", 1300, 920, vis(t, S.lt(0, 0.4)), ts, size=34)
            T(c, "+≈7% SUNLIGHT", 1300, 120, 70, ts, AMB, vis(t, S.lt(0, 0.55)), maxw=900)
            RM(c, 1300, 225, vis(t, S.lt(0, 0.6)), ts, size=22)
        elif mode == "circle":
            cx, cy, R = 700, 540, 360
            c.drawCircle(cx, cy, R, paint("#ffffff", 0.35, stroke=10))
            orbit(c, cx + R * 0.0167, cy, R, 0.0167, 0, AMB, 1, w=4)
            sun(c, cx + R * 0.0167, cy, 30, t)
            E = t * 0.6; x, y = opos(cx + R * 0.0167, cy, R, 0.0167, 0, E)
            earth(c, x, y, 26, rot=t * 20, sun_dir=1 if x < cx else -1)
            TS(c, "EARTH'S ORBIT, TRUE SHAPE · WHITE = PERFECT CIRCLE", 700, 990, 24, ts, AMB2, 1, maxw=1300)
            earth(c, 1500, 520, 130, rot=t * 15, sun_dir=-1, a=vis(t, S.lt(0, 0.45)))
            line(c, 1500 - 60, 520 - 140, 1500 + 60, 520 + 140, "#ffffff", 4, vis(t, S.lt(0, 0.5)))
            TS(c, "SEASONS: THE TILT", 1500, 730, 30, ts, AMB2, vis(t, S.lt(0, 0.5)), maxw=500)
        elif mode == "mars":
            cx, cy = 720, 540; A = 380; e = 0.0935
            orbit(c, cx, cy, A, e, 0, MARS, 1, w=4)
            c.drawCircle(cx - A * e, cy, A * math.sqrt(1 - e * e), paint("#ffffff", 0.2, stroke=3, dash=([10, 10], 0)))
            sun(c, cx, cy, 30, t)
            E = t * 0.5; x, y = opos(cx, cy, A, e, 0, E)
            ball(c, x, y, 20, MARS)
            r = A * (1 - e * math.cos(E)); fr = (A * (1 - e) / r) ** 2
            sunlight_bar(c, 1500, 520, 520, fr, "SUNLIGHT ON MARS NOW", ts)
            T(c, "+≈45%", 1500, 360, 110, ts, MARS, vis(t, 0.6), maxw=600)
            TS(c, "CLOSEST vs FARTHEST · NASA DATA, OUR MATH", 1500, 700, 24, ts, AMB2, vis(t, 0.6), maxw=700)
        elif mode == "stretch":
            cx, cy = 720, 540; A = 400; e = 0.2
            orbit(c, cx, cy, A, e, 0, AMB, 1, w=4, dash=([16, 10], t * 10))
            c.drawCircle(cx - A * e, cy, A, paint(EBLUE, 0.3, stroke=3, dash=([10, 10], 0)))
            sun(c, cx, cy, 36, t)
            E = kep(t * 0.7, e); x, y = opos(cx, cy, A, e, 0, E)
            earth(c, x, y, 26, rot=t * 20, sun_dir=1 if x < cx else -1)
            r = A * (1 - e * math.cos(E)) / A; fr = (0.8 / r) ** 2
            sunlight_bar(c, 1500, 520, 520, fr, "SUNLIGHT NOW", ts)
            TS(c, "0.8 → 1.2 × TODAY'S DISTANCE", 1500, 380, 30, ts, AMB2, 1, maxw=700)
            T(c, "≈2.25 × SWING", 1500, 700, 70, ts, AMB, vis(t, S.lt(0, 0.7)), maxw=700)
            RM(c, 1500, 800, vis(t, S.lt(0, 0.75)), ts, size=22)
        elif mode == "hd":
            cx, cy = 560, 540; A = 520; e = 0.93
            orbit(c, cx, cy, A, e, 180, "#ff8a5a", 1, w=4)
            sun(c, cx, cy, 24, t)
            E = kep((t * 1.2) % 6.283, e); x, y = opos(cx, cy, A, e, 180, E)
            r = (1 - e * math.cos(E)); hot = clamp((0.25 - r) / 0.2)
            ball(c, x, y, 22, mix("#7a4a3a", "#ffdd88", hot), glow=hot * 2)
            K = int(lerp(800, 1500, hot))
            thermometer(c, 1500, 560, 520, lerp(-10, 18, hot), tmax=20, tmin=-30, a=1.0, label=False, size=1.3)
            T(c, f"≈{K} K", 1500, 260, 80, ts, "#ffdd88", 1, maxw=500)
            TS(c, "800 → 1,500 K IN ≈6 HOURS (NASA SPITZER, 2009)", 1180, 1000, 24, ts, AMB2, 1, maxw=1300)
            TS(c, "ORBIT SKETCH", 300, 1040, 22, ts, DIM, 1, maxw=300)
    _LK[0] = "orb"
    run(c, W, H, t, S, {"a": body}, [("a", 0, Bt([0]))], look="orb")

SCENES = {k: v for k, v in globals().items() if k.startswith("hp11_") and callable(v)}
