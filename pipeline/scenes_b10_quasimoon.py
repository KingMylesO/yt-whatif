"""Batch 10 scenes: What If You Stood on Earth's Quasi-Moon? (+ teaser and "jump on a tiny asteroid" Shorts).

Look "orbital dance": deep TEAL-INDIGO skies, a warm CORAL accent for the rock's sunlit side and highlights, MINT for
orbits / loops / measurements and LILAC for "unknown / still debated / our rough math". Motif: the quasi-moon's yearly
LOOP around Earth (a mint dashed kidney loop with a coral dot riding it backwards) and, in the five "step" chapters, a
small LOCAL-DAY DIAL (top right) where the rock turns once per 28-minute day (sped up). The rock is an elongated
(~1.5:1) code-drawn boulder; the astronaut is a generic code-drawn suit; the probe is a generic box-and-wings craft.
short_b10_tinyrock has its own "tiny" look: violet night with an amber-lit house-sized rock.
Every scene draws on a virtual 1920x1080 stage (Stage). In Shorts the stage is scaled into the 0.266H..0.57H band and
text sizes are multiplied by ts=1.75. Scenes are time-ordered panels; Shorts pick panels by name with opts["seq"].
"""
from common2 import *
import scenes_b3_kit as kit

VW, VH = 1920, 1080
BG_T, BG_B = "#03101a", "#0b2430"
CORAL = "#ff7a59"; CORAL2 = "#ffb59a"; MINT = "#5ef2c2"; LILAC = "#b9a7ff"; DIM = "#8fb3bf"; INK = "#0b1030"
ROCK = "#8a7364"; ROCK_D = "#4a3a33"; ROCK_L = "#d9b8a0"; SUIT = "#eef2f6"; RED_W = "#ff5c6a"; SKY = "#7fd0ff"
TN_T, TN_B = "#0d0820", "#2a1645"; AMBER = "#ffb547"
PAL = dict(accent=CORAL, chip="#0c2630", title2=CORAL)
PAL_TN = dict(accent=AMBER, chip="#22123a", title2=AMBER)
CHIPS = {"qm": "#0b222b", "tiny": "#1d1033"}
_LK = ["qm"]

# ------------------------------------------------------------------ stage + text helpers (pattern from batch 09)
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
    C(c, s, x, y, p, ts, size=size, bg=CORAL if _LK[0] == "qm" else AMBER, fg=INK, a=1)

def RM(c, x, y, p, ts, size=26):
    """'our rough math' tag"""
    C(c, "OUR ROUGH MATH", x, y, p, ts, size=size, dot=LILAC)

def T(c, s, x, y, size, ts, colr="#ffffff", a=1.0, w=900, maxw=1800, **kw):
    if a <= 0.003: return
    fam = kw.pop("fam", "Inter Display")
    sz = fit(s, maxw * (1.0 if ts == 1 else 1.05), size * ts, w, fam)
    text(c, s, x, y, sz, colr, clamp(a), w=w, fam=fam, shadow=kw.pop("shadow", 10), **kw)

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
def bg_img(W, H, look="qm"):
    k = (W, H, look)
    if k not in _BG:
        surf = skia.Surface(W, H); cc = surf.getCanvas(); M = max(W, H)
        if look == "qm":
            fill_bg(cc, W, H, BG_T, BG_B)
            cc.drawPaint(paint(shader=rad(W * 0.85, H * 0.1, M * 0.6, [(0, "#2a8f86", 0.16), (0.6, "#0c3a40", 0.05), (1, "#000000", 0)])))
            cc.drawPaint(paint(shader=rad(W * 0.08, H * 0.92, M * 0.55, [(0, "#ff7a59", 0.10), (1, "#000000", 0)])))
        else:
            fill_bg(cc, W, H, TN_T, TN_B)
            cc.drawPaint(paint(shader=rad(W * 0.2, H * 0.12, M * 0.6, [(0, "#ffb547", 0.12), (1, "#000000", 0)])))
            cc.drawPaint(paint(shader=rad(W * 0.9, H * 0.9, M * 0.5, [(0, "#7a4dff", 0.14), (1, "#000000", 0)])))
        _BG[k] = surf.makeImageSnapshot()
    return _BG[k]

def bg(c, W, H, t, S, look=None, star_a=0.9):
    look = look or _LK[0]
    c.drawImage(bg_img(W, H, look), 0, 0)
    stars(c, W, H, t, star_a, seed=101 if look == "qm" else 102, drift=(-1.2, 0))

# ------------------------------------------------------------------ props
_RP = {}
def rock_shape(seed=7, n=30, elong=1.5):
    k = (seed, n, elong)
    if k not in _RP:
        rng = random.Random(seed); pts = []
        ph = [rng.random() * 6.28 for _ in range(3)]
        for j in range(n):
            th = 2 * math.pi * j / n
            r = 1 + 0.09 * math.sin(3 * th + ph[0]) + 0.05 * math.sin(5 * th + ph[1]) + 0.03 * math.sin(9 * th + ph[2]) + rng.uniform(-0.025, 0.025)
            pts.append((math.cos(th) * r * elong, math.sin(th) * r))
        cr = [(rng.uniform(-0.9, 0.9) * elong, rng.uniform(-0.75, 0.75), rng.uniform(0.07, 0.2)) for _ in range(9)]
        bo = [(rng.uniform(-1.0, 1.0) * elong, rng.uniform(-0.85, 0.85), rng.uniform(0.03, 0.07)) for _ in range(26)]
        _RP[k] = (pts, cr, bo)
    return _RP[k]

def rock_path(x, y, R, ang=0.0, seed=7, elong=1.5):
    pts, _, _ = rock_shape(seed, elong=elong); ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    return poly([(x + (px * ca - py * sa) * R, y + (px * sa + py * ca) * R) for px, py in pts])

def rock(c, x, y, R, ang=0.0, a=1.0, light=(-0.7, -0.7), seed=7, elong=1.5, tone=None, glow=0.5):
    """elongated boulder, short half-axis R px, rotated ang deg; lighting fixed in screen space."""
    if a <= 0 or R <= 0: return
    base, dark, lite = tone or (ROCK, ROCK_D, ROCK_L)
    pts, cr, bo = rock_shape(seed, elong=elong)
    with Layer(c, a):
        if glow: circle(c, x, y, R * elong * 1.6, CORAL if _LK[0] == "qm" else AMBER, 0.07 * glow, blur=R * 0.6)
        pth = rock_path(x, y, R, ang, seed, elong)
        c.drawPath(pth, paint(base))
        c.save(); c.clipPath(pth, doAntiAlias=True)
        ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        def P(px, py): return x + (px * ca - py * sa) * R, y + (px * sa + py * ca) * R
        for px, py, rr in cr:
            qx, qy = P(px, py)
            circle(c, qx, qy, rr * R, dark, 0.55)
            circle(c, qx + light[0] * rr * R * 0.25, qy + light[1] * rr * R * 0.25, rr * R * 0.8, base, 0.9)
            c.drawCircle(qx, qy, rr * R, paint(lite, 0.35, stroke=max(1, rr * R * 0.12)))
        for px, py, rr in bo:
            qx, qy = P(px, py)
            circle(c, qx, qy, rr * R, lite, 0.6); circle(c, qx - light[0] * rr * R * 0.5, qy - light[1] * rr * R * 0.5, rr * R * 0.9, dark, 0.45)
        L = R * elong * 1.3
        c.drawPaint(paint(shader=lin(x + light[0] * L, y + light[1] * L, x - light[0] * L, y - light[1] * L,
                                     [(0, "#fff0e0", 0.35), (0.45, "#000000", 0.0), (0.75, "#000000", 0.45), (1, "#000000", 0.7)])))
        c.restore()
        c.drawPath(pth, paint(CORAL2 if _LK[0] == "qm" else AMBER, 0.35, stroke=max(1.5, R * 0.03)))

def rock_surface(c, x0, x1, y, R, t, a=1.0, tone=None, seed=3):
    """a close-up arc of ground: big circle of radius R whose top sits at y, spanning x0..x1"""
    base, dark, lite = tone or (ROCK, ROCK_D, ROCK_L)
    cx = (x0 + x1) / 2; cy = y + R
    with Layer(c, a):
        c.drawCircle(cx, cy, R, paint(shader=lin(cx, y, cx, y + 400, [(0, mix(base, lite, 0.25), 1), (1, dark, 1)])))
        rng = random.Random(seed)
        c.save(); pp = skia.Path(); pp.addCircle(cx, cy, R); c.clipPath(pp, doAntiAlias=True)
        for _ in range(40):
            an = math.radians(rng.uniform(-60, 60) - 90); d = R - rng.uniform(4, 120)
            bx, by = cx + math.cos(an) * d, cy + math.sin(an) * d; rr = rng.uniform(4, 16)
            circle(c, bx, by, rr, lite, 0.5); circle(c, bx + 3, by + 3, rr * 0.8, dark, 0.4)
        c.restore()
        c.drawCircle(cx, cy, R, paint(CORAL2, 0.35, stroke=3))

def astro(c, x, y, h, rot=0.0, a=1.0, pose="stand", t=0.0, flip=1):
    """generic spacesuit figure, feet at (x, y), body 'up' rotated rot degrees."""
    if a <= 0: return
    with Layer(c, a):
        c.save(); c.translate(x, y); c.rotate(rot); c.scale(flip, 1)
        u = h / 100.0
        sw = 1.2 * math.sin(t * 2.0)
        if pose == "jump": legs = [(-6, 0, -9, 34), (6, 0, 9, 34)]; arms = [(-14, -64, -30, -98), (14, -64, 30, -98)]
        elif pose == "hold": legs = [(-8, 0, -14, 26), (8, 0, 12, 30)]; arms = [(-14, -60, -30, -6), (14, -60, 28, -30)]
        elif pose == "float": legs = [(-6, 0, -16, 32), (6, 0, 14, 30)]; arms = [(-14, -64, -44, -50 + sw * 4), (14, -64, 44, -70 - sw * 4)]
        elif pose == "point": legs = [(-7, 0, -9, 36), (7, 0, 9, 36)]; arms = [(-14, -64, -22, -30), (14, -64, 50, -84)]
        else: legs = [(-7, 0, -9, 36), (7, 0, 9, 36)]; arms = [(-14, -64, -22, -28), (14, -64, 22, -28)]
        crouch = 8 if pose == "hold" else 0
        c.translate(0, crouch * u)
        for x0, y0, x1, y1 in legs:  # legs go from hip (y=-36) down
            line(c, x0 * u, -36 * u + y0 * u, x1 * u, -36 * u + y1 * u, "#cfd6de", 14 * u)
            rrect(c, x1 * u - 9 * u, -36 * u + y1 * u - 4 * u, 18 * u, 8 * u, 3 * u, "#5d6b78")
        rrect(c, -24 * u, -82 * u, 14 * u, 36 * u, 4 * u, "#aab4bf")          # backpack
        rrect(c, -16 * u, -80 * u, 32 * u, 46 * u, 10 * u, SUIT)
        rect(c, -16 * u, -52 * u, 32 * u, 5 * u, CORAL, 0.9)
        for x0, y0, x1, y1 in arms:
            line(c, x0 * u, y0 * u, x1 * u, y1 * u, "#dfe5eb", 11 * u)
            circle(c, x1 * u, y1 * u, 6 * u, "#9aa6b2")
        circle(c, 0, -92 * u, 15 * u, SUIT)
        c.drawOval(skia.Rect.MakeLTRB(-3 * u, -100 * u, 13 * u, -85 * u), paint(shader=lin(0, -100 * u, 0, -85 * u, [(0, "#ffd3c2", 1), (1, "#c2502f", 1)])))
        circle(c, 7 * u, -96 * u, 2.4 * u, "#ffffff", 0.8)
        c.restore()

def probe(c, x, y, s, t, a=1.0, arm=0.0, puff=0.0, rot=0.0):
    """generic code-drawn sample-return probe: foil box, two solar wings, sampling arm (arm 0..1) pointing down."""
    if a <= 0: return
    with Layer(c, a):
        c.save(); c.translate(x, y); c.rotate(rot)
        if arm > 0:
            L = s * 1.7 * arm
            line(c, 0, s * 0.4, 0, s * 0.4 + L, "#c9ced8", s * 0.08)
            rrect(c, -s * 0.16, s * 0.4 + L - s * 0.02, s * 0.32, s * 0.14, s * 0.05, "#7b8794")
            for k in range(5): line(c, -s * 0.13 + k * s * 0.065, s * 0.52 + L, -s * 0.15 + k * s * 0.075, s * 0.62 + L, "#e9dfc9", s * 0.02)
            if puff > 0:
                rng = random.Random(3)
                for k in range(14):
                    an = rng.uniform(-math.pi, 0); q = (puff + rng.random() * 0.4) % 1
                    circle(c, math.cos(an) * s * 1.1 * q, s * 0.6 + L + math.sin(an) * s * 0.7 * q, s * 0.07 * (1 - q) + 1.5, "#ffe2cf", 0.8 * (1 - q))
        for sg in (-1, 1):
            line(c, sg * s * 0.45, 0, sg * s * 0.7, 0, "#9aa4b0", s * 0.05)
            rrect(c, sg * s * 0.7 - (s * 1.3 if sg < 0 else 0), -s * 0.32, s * 1.3, s * 0.64, s * 0.05, "#1d3f7a")
            for k in range(1, 5): line(c, sg * s * 0.7 + sg * k * s * 0.26, -s * 0.32, sg * s * 0.7 + sg * k * s * 0.26, s * 0.32, "#6f95d6", s * 0.015, 0.8)
            line(c, sg * s * 0.7, 0, sg * s * 2.0, 0, "#6f95d6", s * 0.015, 0.8)
        rrect(c, -s * 0.45, -s * 0.42, s * 0.9, s * 0.84, s * 0.08, "#d9a441")
        c.drawRect(skia.Rect.MakeXYWH(-s * 0.45, -s * 0.42, s * 0.9, s * 0.84), paint(shader=lin(-s * 0.45, -s * 0.42, s * 0.45, s * 0.42, [(0, "#fff0b8", 0.5), (1, "#7a5212", 0.4)])))
        circle(c, 0, -s * 0.55, s * 0.18, "#e8ecf2"); line(c, 0, -s * 0.42, 0, -s * 0.55, "#c9ced8", s * 0.05)
        c.restore()

def loop_xy(cx, cy, rx, ry, ph):
    """quasi-satellite epicycle in Earth's rotating frame (retrograde ellipse, along-track 2x radial)."""
    return cx + rx * math.sin(ph), cy - ry * math.cos(ph)

def dance(c, cx, cy, rx, ry, t, a=1.0, speed=0.9, er=34, rock_r=13, trail=True, sun_hint=False, ts=1.0, earth_=True, labels=False):
    """motif: the yearly loop the quasi-moon traces around Earth (mint dashes + coral dot riding it)."""
    if a <= 0: return
    with Layer(c, a):
        c.drawOval(skia.Rect.MakeLTRB(cx - rx, cy - ry, cx + rx, cy + ry), paint(MINT, 0.55, stroke=3.5, dash=([16, 12], t * 20)))
        ph = -t * speed
        if trail:
            for j in range(26):
                q = j / 26; px, py = loop_xy(cx, cy, rx, ry, ph + q * 1.1)
                circle(c, px, py, rock_r * (1 - q) * 0.75, CORAL, 0.35 * (1 - q))
        if earth_: earth(c, cx, cy, er, rot=t * 20, day=1.0, sun_dir=1)
        px, py = loop_xy(cx, cy, rx, ry, ph)
        rock(c, px, py, rock_r, ang=t * 40, glow=0.8)
        if sun_hint:
            arrow(c, cx, cy + ry + 40, cx, cy + ry + 120, "#ffd27a", 5, 0.8)
            T(c, "TO THE SUN", cx + 120, cy + ry + 90, 24, ts, "#ffd27a", 0.9, w=800, fam="Inter", maxw=260, shadow=0)

def dial(c, ts, t, a=1.0, x=1780, y=140, r=62):
    """HUD motif for the step chapters: one local day on the rock = 28 minutes (shown sped up)."""
    if a <= 0 or ts != 1: return
    with Layer(c, a):
        circle(c, x, y, r + 14, "#04141b", 0.85); c.drawCircle(x, y, r + 14, paint(MINT, 0.6, stroke=2.5))
        for k in range(28):
            an = k / 28 * 2 * math.pi
            L = 10 if k % 7 == 0 else 5
            line(c, x + math.cos(an) * (r + 2), y + math.sin(an) * (r + 2), x + math.cos(an) * (r + 2 - L), y + math.sin(an) * (r + 2 - L), MINT, 2, 0.7)
        circle(c, x, y - r + 14, 7, "#ffd27a")
        rock(c, x, y + 4, 20, ang=t * 45, glow=0)
        T(c, "1 DAY ≈ 28 MIN", x - 4, y + r + 36, 22, 1, MINT, 1, w=800, fam="Inter", maxw=210, shadow=0)

def ruler(c, x0, x1, y, label, a=1.0, colr=MINT, ts=1.0, size=30, up=True):
    if a <= 0: return
    line(c, x0, y, lerp(x0, x1, eout(a)), y, colr, 4, a)
    line(c, x0, y - 14, x0, y + 14, colr, 4, a); line(c, x1, y - 14, x1, y + 14, colr, 4, a * (a > 0.95))
    T(c, label, (x0 + x1) / 2, y + (-34 if up else 40) * (1 if ts == 1 else 1.3), size, ts, colr, a, w=800, fam="Inter", maxw=abs(x1 - x0) + 200, shadow=0)

def eiffel(c, x, y, h, a=1.0, colr="#c9a27a"):
    """generic lattice tower silhouette (scale prop)."""
    w = h * 0.42
    pts_l = [(x - w / 2, y), (x - w * 0.18, y - h * 0.35), (x - w * 0.07, y - h * 0.7), (x - w * 0.02, y - h * 0.95), (x, y - h)]
    p = poly(pts_l + [(2 * x - px_, py_) for px_, py_ in reversed(pts_l)])
    c.drawPath(p, paint(colr, a))
    p2 = skia.Path(); p2.addArc(skia.Rect.MakeXYWH(x - w * 0.36, y - h * 0.22, w * 0.72, h * 0.4), 180, 180)
    c.drawPath(p2, paint(INK, a))
    rect(c, x - w * 0.28, y - h * 0.36, w * 0.56, h * 0.03, colr, a); rect(c, x - w * 0.14, y - h * 0.68, w * 0.28, h * 0.025, colr, a)
    for k in range(8):
        yy = y - h * 0.05 - k * h * 0.11
        line(c, x - w * 0.3 * (1 - k / 9), yy, x + w * 0.3 * (1 - k / 9), yy - h * 0.06, INK, 2, a * 0.5)

def capsule(c, x, y, s, a=1.0, chute=0.0, t=0.0):
    if a <= 0: return
    with Layer(c, a):
        if chute > 0:
            sw = math.sin(t * 2) * 3
            for k in (-1, 0, 1): line(c, x + k * s * 0.4, y - s * 0.4, x + k * s * 1.2 + sw, y - s * 2.2, "#dfe5eb", 2, chute)
            p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(x - s * 1.5 + sw, y - s * 3.3, s * 3, s * 2.3), 180, 180); p.close()
            c.drawPath(p, paint(CORAL, chute)); c.drawPath(p, paint("#ffffff", chute * 0.5, stroke=2))
        c.drawPath(poly([(x - s * 0.6, y - s * 0.4), (x + s * 0.6, y - s * 0.4), (x + s * 0.85, y + s * 0.35), (x - s * 0.85, y + s * 0.35)]), paint("#c9ced8"))
        rrect(c, x - s * 0.9, y + s * 0.3, s * 1.8, s * 0.3, s * 0.1, "#7a5a3a")

def kv(c, ts, title, rows, x, y, p, colr, w=820, size=30):
    T(c, title, x, y, 50, ts, colr, p, maxw=w)
    for k, (s, pk) in enumerate(rows):
        C(c, s, x, y + 100 + k * (85 if ts == 1 else 150), pk, ts, size=size, dot=colr)

# ------------------------------------------------------------------ panel runner
def run(c, W, H, t, S, P, order, look=None, hud=False):
    _LK[0] = look or S.opts.get("look") or "qm"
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
    if hud and not S.P:
        with Stage(c, S) as ts: dial(c, ts, t, vis(t, 0.2))
    kit.hook(c, W, H, t, S)

# ------------------------------------------------------------------ title / cards / ends
def motif(c, W, H, t, S, cx, cy, s, look=None):
    u = S.u * s * (1.15 if S.P else 1.0)
    c.save(); c.translate(cx, cy); c.scale(u, u)
    if (look or _LK[0]) == "tiny":
        rock(c, 0, 40, 120, ang=-8, elong=1.35, seed=11, tone=("#9b7a5c", "#4b3526", "#f1cf98"))
        astro(c, 70 + 40 * math.sin(t * 0.8), -150 - 30 * math.sin(t * 0.8), 110, rot=18, pose="float", t=t)
    else:
        dance(c, 0, 0, 520, 250, t, 1.0, er=58, rock_r=30)
    c.restore()

def bg_plain(c, W, H, t, S): bg(c, W, H, t, S)
def qm10_title(c, W, H, t, S):
    _LK[0] = "qm"; kit.title(c, W, H, t, S, bg_plain, motif, PAL)
def qm10_card(c, W, H, t, S):
    _LK[0] = "qm"
    def cbg(c, W, H, t, S):
        bg(c, W, H, t, S)
        c.save(); c.translate(W / 2, H * 0.5); c.scale(S.u, S.u)
        dance(c, 0, 0, 760, 330, t + 3, 0.45, er=40, rock_r=20)
        c.restore()
    kit.card(c, W, H, t, S, cbg, PAL)
def qm10_end(c, W, H, t, S):
    _LK[0] = "qm"; kit.end(c, W, H, t, S, bg_plain, motif, PAL)
def qm10_endshort(c, W, H, t, S):
    look = S.opts.get("look", "qm"); _LK[0] = look
    kit.end_short(c, W, H, t, S, lambda c, W, H, t, S: bg(c, W, H, t, S, look=look),
                  lambda c, W, H, t, S, cx, cy, s: motif(c, W, H, t, S, cx, cy, s, look=look), PAL_TN if look == "tiny" else PAL)

# ------------------------------------------------------------------ qm10_hook
def qm10_hook(c, W, H, t, S):
    long_ = S.n() >= 3
    def pA(c, ts, b):
        if long_:
            # 0: Earth + loop; 1: zoom to rock + probe; 2: facts; 3: astronaut
            z = ease(prog(t, S.lt(1, 0.0), 1.6))
            a0 = 1 - z
            dance(c, 960, 560, 560, 270, t, a0, er=70, rock_r=26, sun_hint=False)
            C(c, "≈ A CENTURY FOLLOWING EARTH AROUND THE SUN", 960, 960, vis(t, 0.6) * a0, ts, size=34, dot=MINT)
            if z > 0:
                rx = lerp(1300, 960, z); R = lerp(30, 150, z)
                rock(c, rx, 600, R, ang=t * 6, a=z)
                pr = vis(t, S.lt(1, 0.2))
                dip = 0.5 + 0.5 * math.cos(min(1, prog(t, S.lt(1, 0.35), 3.0)) * 2 * math.pi)
                probe(c, 960, lerp(260, 380, 1 - dip), 70, t, pr * z, arm=1.0, puff=(t * 0.8) % 1 if dip < 0.3 else 0)
                C(c, "TIANWEN-2 · CNSA · 5 DEC 2026", 960, 90, vis(t, S.lt(1, 0.1)), ts, size=36, dot=CORAL)
                T(c, "KAMOʻOALEWA", 960, 190, 96, ts, CORAL, vis(t, S.lt(1, 0.25), S.ls(3)), stroke=8, stroke_col="#03101a")
                C(c, "≈20 M ACROSS", 470, 900, vis(t, S.lt(2, 0.05), S.ls(3)), ts, size=38, dot=MINT)
                C(c, "SPINS EVERY ≈28 MIN", 960, 990, vis(t, S.lt(2, 0.3), S.ls(3)), ts, size=38, dot=MINT)
                C(c, "A CHIP OF OUR MOON?", 1450, 900, vis(t, S.lt(2, 0.6), S.ls(3)), ts, size=38, dot=LILAC)
                pa = vis(t, S.lt(3, 0.1))
                astro(c, 960 - 30, 600 - 150 + 8, 120, rot=0, a=pa, pose="point", t=t)
                T(c, "WHAT IF YOU STOOD ON IT?", 960, 950, 96, ts, "#ffffff", vis(t, S.lt(3, 0.4)), stroke=8, stroke_col="#03101a")
        else:
            dance(c, 960, 480, 700, 300, t, 1.0, er=120, rock_r=50)
            C(c, "KAMOʻOALEWA · 5 DEC 2026", 960, 900, vis(t, S.lt(0, 0.35)), ts, size=34, dot=CORAL)
    run(c, W, H, t, S, {"a": pA}, [("a", 0, Bt([0]))])

# ------------------------------------------------------------------ qm10_news
def qm10_news(c, W, H, t, S):
    def pLaunch(c, ts, b):
        T(c, "WHAT ACTUALLY HAPPENED", 960, 100, 64, ts, "#ffffff", vis(t, b(0)))
        ex, ey = 380, 640; kx, ky = 1560, 520
        earth(c, ex, ey, 110, rot=t * 15, day=1.0, sun_dir=1)
        p = clamp((t - b(1)) / 6.0)
        pth = skia.Path(); pth.moveTo(ex + 100, ey - 60); pth.cubicTo(800, 160, 1250, 200, kx - 40, ky - 20)
        c.drawPath(pth, paint(MINT, 0.5 * vis(t, b(1)), stroke=4, dash=([14, 12], -t * 20)))
        def bez(q):
            x0, y0, x1, y1, x2, y2, x3, y3 = ex + 100, ey - 60, 800, 160, 1250, 200, kx - 40, ky - 20
            m = 1 - q
            return (m ** 3 * x0 + 3 * m * m * q * x1 + 3 * m * q * q * x2 + q ** 3 * x3, m ** 3 * y0 + 3 * m * m * q * y1 + 3 * m * q * q * y2 + q ** 3 * y3)
        px, py = bez(ease(p))
        probe(c, px, py, 40, t, vis(t, b(1)))
        rock(c, kx, ky, 40, ang=t * 30)
        C(c, "LAUNCH · MAY 2025", ex, 860, vis(t, b(1) + 0.3), ts, size=32, dot=MINT)
        C(c, "ARRIVED · MID-2026", kx, 700, vis(t, b(2)), ts, size=32, dot=CORAL)
        CY(c, "≈400 DAYS", 960, 900, vis(t, b(3)), ts, size=40)
    def pTouch(c, ts, b):
        sh = ts != 1
        rock_surface(c, -200, 2120, 760 if not sh else 700, 2600, t)
        p = (t - b(0)); k_ = 1.0 if not sh else 0.6
        dip = ease(p / (2.5 * k_)) * (1 - ease((p - 6.5 * k_) / (2.5 * k_)))
        py = lerp(260, 430 if not sh else 370, dip)
        probe(c, 960, py, 85 if not sh else 120, t, 1.0, arm=1.0, puff=((t * 0.9) % 1) if dip > 0.8 else 0)
        if dip > 0.75:
            rng = random.Random(int(t * 4))
            for k in range(10):
                circle(c, 960 + rng.uniform(-160, 160), (760 if not sh else 700) - rng.uniform(10, 140), rng.uniform(3, 8), ROCK_L, 0.7)
        if not sh:
            C(c, "5 DEC 2026 · BEIJING TIME", 960, 90, vis(t, b(0)), ts, size=36, dot=CORAL)
            C(c, "BRUSHES + BURSTS OF GAS", 420, 560, vis(t, b(0) + 1.5), ts, size=32, dot=MINT)
            C(c, "SAMPLES COLLECTED (CNSA)", 1500, 560, vis(t, b(0) + 3.0), ts, size=32, dot=MINT)
            C(c, "FILMED BY AN ON-BOARD CAMERA", 1460, 960, vis(t, S.lt(2, 0.75)), ts, size=30)
        else:
            C(c, "SAMPLES COLLECTED", 960, 930, vis(t, b(2)), ts, size=34, dot=MINT)
    def pSmall(c, ts, b):
        T(c, "WORLDS WE'VE TAKEN SAMPLES FROM", 960, 100, 56, ts, "#ffffff", vis(t, b(0)))
        items = [("RYUGU", "≈1 KM", "JAPAN · 2020", 300, "#5a5560"), ("ITOKAWA", "≈550 M LONG", "JAPAN · 2010", 190, "#9a8a70"),
                 ("BENNU", "≈500 M", "USA · 2023", 170, "#4d4a52")]
        for k, (nm, sz, who, R, colr) in enumerate(items):
            pk = vis(t, b(0) + 0.35 * k)
            x = 330 + k * 500
            rock(c, x, 520, R * 0.62, ang=20 * k + t * 3, a=pk, elong=1.0 if k != 1 else 1.7, seed=20 + k, tone=(colr, mix(colr, "#000000", 0.5), mix(colr, "#ffffff", 0.4)), glow=0)
            T(c, nm, x, 830, 40, ts, "#ffffff", pk, maxw=420)
            T(c, f"{sz} · {who}", x, 890, 26, ts, DIM, pk, w=700, fam="Inter", maxw=440)
        pk = vis(t, b(1))
        rock(c, 1690, 520, 7, ang=t * 20, a=pk, glow=1.0)
        c.drawCircle(1690, 520, 46, paint(CORAL, pk, stroke=4))
        T(c, "KAMOʻOALEWA", 1690, 830, 40, ts, CORAL, pk, maxw=380)
        T(c, "≈20 M · CHINA · 2026", 1690, 890, 26, ts, CORAL2, pk, w=700, fam="Inter", maxw=380)
        C(c, "SMALLEST WORLD EVER SAMPLED (CNSA)", 960, 990, vis(t, b(2)), ts, size=32, dot=CORAL)
        C(c, "FIRST VISIT TO A QUASI-MOON", 960, 220, vis(t, b(3)), ts, size=32, dot=MINT)
    def pUnknown(c, ts, b):
        capsule(c, 960, 520, 120, vis(t, b(0)))
        T(c, "?", 960, 300, 200, ts, LILAC, vis(t, b(0) + 0.3) * (0.8 + 0.2 * math.sin(t * 3)), shadow=20)
        CY(c, "HOW MUCH? NOT ANNOUNCED YET", 960, 860, vis(t, b(0) + 0.5), ts, size=40)
    def pHome(c, ts, b):
        sh = ts != 1
        xs = [300, 960, 1620] if not sh else [260, 960, 1660]
        labels = [("APRIL 2027", "LEAVES THE ROCK"), ("LATE 2027", "CAPSULE TO EARTH"), ("2030s", "ON TO COMET-LIKE 311P")]
        line(c, xs[0], 520, xs[2], 520, "#3d6470", 8, vis(t, b(0)))
        for k, (x, (d, what)) in enumerate(zip(xs, labels)):
            pk = vis(t, b(0) + (0.6 * k if sh else [0, 1.6, 3.5][k]))
            if k == 0: rock(c, x, 380, 36, ang=t * 20, a=pk); probe(c, x + 120, 300 - 40 * pk, 32, t, pk)
            if k == 1:
                earth(c, x, 380 if not sh else 360, 70, rot=t * 15, a=pk, sun_dir=1)
                capsule(c, x + 30, 250 - 20 * math.sin(t), 26, pk, chute=pk)
            if k == 2:
                circle(c, x, 380, 24, "#cfe6ff", pk)
                c.drawPath(poly([(x, 380 - 14), (x + 150, 330), (x + 150, 430)]), paint("#cfe6ff", 0.25 * pk))
            circle(c, x, 520, 16, MINT if k else CORAL, pk)
            T(c, d, x, 600 if not sh else 620, 46, ts, CORAL if k == 1 else "#ffffff", pk, maxw=560)
            T(c, what, x, 670 if not sh else 740, 28 if not sh else 32, ts, DIM if not sh else "#cfe3ea", pk, w=700, fam="Inter", maxw=600 if not sh else 620)
    P = {"launch": pLaunch, "touch": pTouch, "small": pSmall, "unknown": pUnknown, "home": pHome}
    order = [("launch", 0, lb(S, 0, 1, (1, 0.3), (1, 0.7))), ("touch", S.ls(2), lb(S, 2)),
             ("small", S.ls(3), lb(S, (3, 0.0), (3, 0.25), (3, 0.45), (3, 0.75))),
             ("unknown", S.ls(4), lb(S, 4)), ("home", S.ls(5), lb(S, 5))]
    run(c, W, H, t, S, P, order)

# ------------------------------------------------------------------ qm10_orbit
def qm10_orbit(c, W, H, t, S):
    def sun_frame(c, ts, b, cx, cy, a_, tilt, e=0.12, show_rock=1.0, slow=0.45):
        sun(c, cx, cy, 46, t)
        c.drawOval(skia.Rect.MakeLTRB(cx - a_, cy - a_ * tilt, cx + a_, cy + a_ * tilt), paint(SKY, 0.5, stroke=3))
        pth = skia.Path()
        for j in range(121):
            ph = j / 120 * 2 * math.pi; r = a_ * (1 - e * math.cos(ph)); th = ph + 2 * e * math.sin(ph)
            x, y = cx + r * math.cos(th), cy + r * math.sin(th) * tilt
            (pth.moveTo if j == 0 else pth.lineTo)(x, y)
        c.drawPath(pth, paint(CORAL, 0.55 * show_rock, stroke=3, dash=([12, 10], t * 10)))
        M = t * slow
        ex, ey = cx + a_ * math.cos(M), cy + a_ * math.sin(M) * tilt
        r = a_ * (1 - e * math.cos(M)); th = M + 2 * e * math.sin(M)
        rx, ry = cx + r * math.cos(th), cy + r * math.sin(th) * tilt
        earth(c, ex, ey, 30, rot=t * 20, sun_dir=-1 if ex > cx else 1)
        rock(c, rx, ry, 10, ang=t * 40, a=show_rock, glow=1.0)
        return (ex, ey), (rx, ry), M
    def pSun(c, ts, b):
        sh = ts != 1
        T(c, "IT DOESN'T ORBIT EARTH AT ALL", 960, 90, 60, ts, "#ffffff", vis(t, b(0)) if not sh else 0)
        sun_frame(c, ts, b, 960, 560 if not sh else 520, 600 if not sh else 700, 0.55, show_rock=vis(t, b(1)))
        C(c, "IT ORBITS THE SUN", 960, 980 if not sh else 1000, vis(t, b(1)), ts, size=36, dot=CORAL)
        C(c, "ITS YEAR ≈ OUR YEAR", 1520, 200, vis(t, b(2)), ts, size=34, dot=MINT)
    def pAhead(c, ts, b):
        # co-moving view: Earth fixed on its orbit arc, the Sun below; the rock's epicycle (closer = ahead, farther = behind)
        ex, ey, k = 960, 470, 190
        sx, sy = 960, 470 + 1500
        c.drawCircle(sx, sy, 1500, paint(SKY, 0.5, stroke=3))
        circle(c, sx, 1080, 260, "#ffd27a", 0.10, blur=80)
        arrow(c, 1500, 470 + 1500 - math.sqrt(1500 ** 2 - 540 ** 2) - 6, 1600, 470 + 1500 - math.sqrt(1500 ** 2 - 640 ** 2) - 2, SKY, 4, 0.7)
        T(c, "EARTH'S ORBIT", 1640, 520, 24, ts, SKY, 0.8, w=700, fam="Inter", maxw=300, shadow=0)
        c.drawOval(skia.Rect.MakeLTRB(ex - 2 * k, ey - k, ex + 2 * k, ey + k), paint(MINT, 0.35, stroke=3, dash=([12, 10], t * 10)))
        earth(c, ex, ey, 46, rot=t * 20, sun_dir=1)
        ph = (t - b(0)) * 0.55
        rx, ry = ex + 2 * k * math.sin(ph), ey + k * math.cos(ph)
        rock(c, rx, ry, 16, ang=t * 40, glow=1.0)
        vx, vy = math.cos(ph), -0.5 * math.sin(ph)
        arrow(c, rx + vx * 30, ry + vy * 30, rx + vx * 110, ry + vy * 110, CORAL, 5, 0.9)
        inside = math.cos(ph) > 0
        C(c, "CLOSER TO THE SUN → PULLS AHEAD", 960, 860, vis(t, b(0)) * (0.35 + 0.65 * inside), ts, size=34, dot=CORAL)
        C(c, "FARTHER OUT → FALLS BEHIND", 960, 140, vis(t, b(1)) * (0.35 + 0.65 * (not inside)), ts, size=34, dot=MINT)
        T(c, "TO THE SUN ↓", 960, 1010, 26, ts, "#ffd27a", vis(t, b(0)), w=800, fam="Inter", maxw=300, shadow=0)
        T(c, "NOT TO SCALE", 1760, 1030, 22, ts, DIM, vis(t, b(0)), w=700, fam="Inter", maxw=260, shadow=0)
    def pDance(c, ts, b):
        sh = ts != 1
        dance(c, 960, 520 if not sh else 470, 620 if not sh else 720, 300 if not sh else 320, t, 1.0, speed=0.8, er=60 if not sh else 120, rock_r=22 if not sh else 45, sun_hint=not sh, ts=ts)
        if not sh:
            T(c, "SEEN FROM EARTH: ONE LOOP A YEAR", 960, 90, 60, ts, "#ffffff", vis(t, b(0)))
        else:
            C(c, "SEEN FROM EARTH: A LOOP A YEAR", 960, 960, vis(t, b(1)), ts, size=32, dot=MINT)
    def pDist(c, ts, b):
        ex, ey = 260, 540
        earth(c, ex, ey, 60, rot=t * 15, sun_dir=1)
        sc = 13.0  # px per lunar distance
        for ld, lab in ((38, "≈38 × MOON'S DISTANCE"), (100, "≈100 ×")):
            pk = vis(t, b(0) + (0 if ld == 38 else 0.8)); R = ld * sc
            pth = skia.Path(); pth.addArc(skia.Rect.MakeXYWH(ex - R, ey - R, 2 * R, 2 * R), -25, 50)
            c.drawPath(pth, paint(MINT, 0.7 * pk, stroke=4, dash=([14, 10], t * 10)))
            C(c, lab, ex + R * 0.91, ey + R * 0.42 + 40 if ld == 38 else 1000, pk, ts, size=28, dot=MINT)
        circle(c, ex + 1 * sc + 60, ey, 4, "#cfd2da", vis(t, b(0)))
        kx = ex + 52 * sc; pk = vis(t, b(1))
        rock(c, kx, ey, 14, ang=t * 40, a=pk, glow=1.0)
        line(c, ex + 70, ey - 90, kx, ey - 90, CORAL, 4, pk); line(c, kx, ey - 105, kx, ey - 75, CORAL, 4, pk)
        CY(c, "≈20 MILLION KM WHEN SAMPLED", (ex + kx) / 2 + 40, ey - 160, pk, ts, size=32)
        T(c, "NEVER CLOSER, NEVER FARTHER (NASA)", 960, 90, 52, ts, "#ffffff", vis(t, b(0)))
    def pCentury(c, ts, b):
        T(c, "A LONG DANCE", 960, 100, 64, ts, "#ffffff", vis(t, b(0)))
        x0, x1, y = 200, 1720, 560
        line(c, x0, y, x1, y, "#3d6470", 8, vis(t, b(0)))
        def X(yr): return lerp(x0, x1, (yr - 1900) / (2300 - 1900))
        pk = vis(t, b(0) + 0.3)
        rect(c, X(1920), y - 10, X(2026) - X(1920), 20, CORAL, pk)
        c.drawRect(skia.Rect.MakeLTRB(X(2026), y - 10, X(2290), y + 10), paint(shader=lin(X(2026), y, X(2290), y, [(0, MINT, 0.9 * vis(t, b(1))), (1, MINT, 0)])))
        for yr in (1900, 2000, 2100, 2200, 2300):
            line(c, X(yr), y + 20, X(yr), y + 40, DIM, 3, vis(t, b(0)))
            T(c, str(yr), X(yr), y + 70, 28, ts, DIM, vis(t, b(0)), w=700, fam="Inter", maxw=140, shadow=0)
        circle(c, X(2026), y, 18, "#ffffff", vis(t, b(0)))
        C(c, "TODAY", X(2026), y - 70, vis(t, b(0)), ts, size=30)
        C(c, "≈ A CENTURY SO FAR", X(1965), y - 160, pk, ts, size=32, dot=CORAL)
        C(c, "CENTURIES MORE", X(2190), y - 160, vis(t, b(1)), ts, size=32, dot=MINT)
        T(c, "CALCULATIONS: NASA/JPL, 2016", 960, 900, 30, ts, DIM, vis(t, b(1)), w=700, fam="Inter", maxw=900)
    def pName(c, ts, b):
        # telescope dome on a mountain + chant scroll
        pk = vis(t, b(0))
        hills(c, 1920, 860, 60, "#0f3340", 5, a=pk, H=1100)
        x, y = 520, 760
        rect(c, x - 90, y - 60, 180, 60, "#c9ced8", pk)
        p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(x - 90, y - 150, 180, 180), 180, 180); p.close(); c.drawPath(p, paint("#e8ecf2", pk))
        rect(c, x - 14, y - 148, 28, 70, "#2a3550", pk)
        line(c, x, y - 130, x + 260, y - 420, MINT, 4, 0.5 * pk)
        rock(c, x + 300, y - 470, 12, ang=t * 30, a=pk, glow=1)
        C(c, "FOUND APRIL 2016 · PAN-STARRS, HAWAI‘I", 520, 160, pk, ts, size=32, dot=MINT)
        pn = vis(t, b(1))
        T(c, "KAMOʻOALEWA", 1360, 420, 92, ts, CORAL, pn, maxw=900)
        T(c, "FROM A HAWAIIAN CHANT:", 1360, 540, 34, ts, DIM, pn, w=700, fam="Inter", maxw=900)
        T(c, "“A CELESTIAL OBJECT THAT OSCILLATES”", 1360, 610, 40, ts, "#ffffff", vis(t, b(1) + 0.6), w=800, fam="Inter", maxw=920)
        dance(c, 1360, 800, 170, 70, t, vis(t, b(1) + 1.0), er=16, rock_r=8, trail=True)
    P = {"sun": pSun, "ahead": pAhead, "dance": pDance, "dist": pDist, "century": pCentury, "name": pName}
    order = [("sun", 0, lb(S, 0, (0, 0.5), 1)), ("ahead", S.ls(2), lb(S, (2, 0.0), (2, 0.5))), ("dance", S.ls(3), lb(S, 3, (3, 0.3))),
             ("dist", S.ls(4), lb(S, (4, 0.0), (4, 0.65))), ("century", S.ls(5), lb(S, (5, 0.0), (5, 0.55))),
             ("name", S.ls(6), lb(S, 6, 7))]
    run(c, W, H, t, S, P, order)

# ------------------------------------------------------------------ qm10_rules
def court(c, x, y, L, a=1.0):
    """tennis-court outline, length L px (23.8 m), drawn flat."""
    w = L * 10.97 / 23.77
    rect(c, x - L / 2, y - w / 2, L, w, "#2f7a5a", 0.55 * a)
    c.drawRect(skia.Rect.MakeXYWH(x - L / 2, y - w / 2, L, w), paint("#ffffff", a, stroke=3))
    for f in (-1, 1): line(c, x - L / 2, y + f * w * 0.375, x + L / 2, y + f * w * 0.375, "#ffffff", 2, a)
    line(c, x, y - w / 2 - 10, x, y + w / 2 + 10, "#dfe5eb", 4, a)
    for f in (-1, 1): line(c, x + f * L * 0.27, y - w * 0.375, x + f * L * 0.27, y + w * 0.375, "#ffffff", 2, a)
    line(c, x - L * 0.27, y, x + L * 0.27, y, "#ffffff", 2, a)

def qm10_rules(c, W, H, t, S):
    def pSuit(c, ts, b):
        rock(c, 1240, 620, 170, ang=-10 + t * 2)
        probe(c, 1500, 260, 60, t, 1.0)
        astro(c, 560 + 10 * math.sin(t), 820 + 14 * math.sin(t * 0.8), 280, rot=-8, pose="float", t=t)
        for k, (s, colr) in enumerate((("REAL PHYSICS", MINT), ("NEWEST MEASUREMENTS", CORAL), ("OUR ROUGH MATH", LILAC))):
            C(c, s, 400 + k * 560, 110, vis(t, b(1) + 0.5 * k), ts, size=32, dot=colr)
    def pShrink(c, ts, b):
        T(c, "IT KEEPS GETTING SMALLER", 960, 90, 60, ts, "#ffffff", vis(t, b(0)))
        sc = 7.0; cx, cy = 960, 560
        p0 = vis(t, b(0)); p1 = vis(t, b(1)); p2 = vis(t, b(2)); p3 = vis(t, b(3))
        for d, al in ((100, 0.25), (40, 0.45)):
            c.drawCircle(cx, cy, d * sc / 2, paint(LILAC, al * p0 * (1 - 0.6 * p1), stroke=4, dash=([14, 10], t * 8)))
        T(c, "OLD ESTIMATES: 40–100 M", cx, cy - 400, 34, ts, LILAC, p0 * (1 - 0.5 * p1), w=800, fam="Inter", maxw=700)
        R = lerp(50 * sc / 2 / 1.25, 20 * sc / 2 / 1.25, ease(p1))
        rock(c, cx, cy, R, ang=t * 4, a=max(p0, 0.001), elong=1.25 if p3 < 0.5 else lerp(1.25, 1.5, ease(p3)))
        C(c, "TIANWEN-2 IMAGE: ≈20 M", 420, 860, p1, ts, size=34, dot=CORAL)
        C(c, "WEBB: ≈18 M", 1500, 860, p2, ts, size=34, dot=MINT)
        C(c, "STRETCHED: ≈1.5 × LONGER THAN WIDE?", 960, 980, p3, ts, size=30, dot=LILAC)
    def pSize(c, ts, b):  # Shorts: rock + ruler + dial
        rock(c, 620, 470, 190, ang=t * 30)
        ruler(c, 620 - 285, 620 + 285, 860, "≈20 M", vis(t, b(0)), ts=ts, size=34, up=False)
        x, y, r = 1450, 440, 250
        pk = vis(t, b(1))
        circle(c, x, y, r + 20, "#04141b", 0.85 * pk); c.drawCircle(x, y, r + 20, paint(MINT, 0.7 * pk, stroke=5))
        q = (t * 0.25) % 1
        pth = skia.Path(); pth.moveTo(x, y); pth.arcTo(skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), -90, 360 * q, False); pth.close()
        c.drawPath(pth, paint(MINT, 0.25 * pk))
        line(c, x, y, x + math.cos(-math.pi / 2 + 2 * math.pi * q) * r, y + math.sin(-math.pi / 2 + 2 * math.pi * q) * r, "#ffffff", 8, pk)
        T(c, "28 MIN", x, y + r + 110, 50, ts, MINT, pk, maxw=600)
    def pCourt(c, ts, b):
        T(c, "ROUGHLY AS LONG AS A TENNIS COURT", 960, 100, 56, ts, "#ffffff", vis(t, b(0)))
        L = 1000
        rock(c, 960, 560, L / 2 / 1.5, ang=0, a=vis(t, b(0) + 0.6), glow=0)
        court(c, 960, 560, L, vis(t, b(0)) * (1 - 0.35 * vis(t, b(0) + 0.6)))
        ruler(c, 960 - L / 2, 960 + L / 2, 860, "TENNIS COURT ≈ 24 M", vis(t, b(0) + 0.3), ts=ts, size=30, up=False)
    def pMass(c, ts, b):
        T(c, "OUR MODEL ROCK", 960, 90, 60, ts, "#ffffff", vis(t, b(0)))
        rock(c, 520, 520, 150, ang=t * 3, elong=1.0, seed=9)
        ruler(c, 370, 670, 740, "20 M WIDE", vis(t, b(0) + 0.3), ts=ts, size=28, up=False)
        C(c, "SOLID ROCK", 520, 860, vis(t, b(0) + 0.6), ts, size=30, dot=MINT)
        C(c, "2.5 × AS DENSE AS WATER", 520, 950, vis(t, b(0) + 1.0), ts, size=30, dot=MINT)
        pk = vis(t, b(1))
        T(c, "≈10,000 TONNES", 1360, 300, 92, ts, CORAL, pk, maxw=900)
        eiffel(c, 1360, 900, 520, vis(t, b(2)))
        C(c, "≈ THE EIFFEL TOWER (10,100 T)", 1360, 990, vis(t, b(2)), ts, size=30)
        RM(c, 1360, 400, pk, ts)
    P = {"suit": pSuit, "shrink": pShrink, "size": pSize, "court": pCourt, "mass": pMass}
    order = [("suit", 0, lb(S, 0, (0, 0.3))), ("shrink", S.ls(1), lb(S, 1, 2, (2, 0.45), (2, 0.6))),
             ("court", S.ls(3), lb(S, 3)), ("mass", S.ls(4), lb(S, 4, (4, 0.55), (4, 0.85)))]
    run(c, W, H, t, S, P, order)

# ------------------------------------------------------------------ qm10_land
def qm10_land(c, W, H, t, S):
    def pDown(c, ts, b):
        rock(c, 960, 820, 230, ang=90, elong=1.5)  # long axis vertical: the pole at the top
        line(c, 960, 380, 960, 140, MINT, 3, 0.7 * vis(t, b(0)))
        T(c, "SPIN AXIS", 1060, 170, 24, ts, MINT, vis(t, b(0)), w=700, fam="Inter", maxw=200, shadow=0)
        q = ease(prog(t, b(0), 4.0))
        astro(c, 960, lerp(180, 478, q), 120, pose="float" if q < 0.98 else "stand", t=t)
        C(c, "LANDING SITE: A POLE", 600, 280, vis(t, b(0) + 1.0), ts, size=32, dot=MINT)
    def pGrav(c, ts, b):
        T(c, "GRAVITY HERE", 960, 100, 60, ts, "#ffffff", vis(t, b(0)))
        pk = vis(t, b(0) + 0.3)
        rows = [("EARTH", 1.0, SKY, "1"), ("MOON", 1 / 6, "#cfd2da", "≈ 1/6"), ("KAMOʻOALEWA", 7.1e-7, CORAL, "< 1/1,000,000")]
        for k, (nm, g, colr, lab) in enumerate(rows):
            y = 330 + k * 200; pk2 = vis(t, b(0) + 0.4 * k)
            T(c, nm, 330, y, 40, ts, colr, pk2, maxw=440, w=800)
            bar(c, 600, y - 22, 1000, 44, g * eout(pk2), colr, 1, a=pk2)
            if g < 0.01: circle(c, 604, y, 6, colr, pk2)
            T(c, lab, 1680, y, 40, ts, "#ffffff", pk2, maxw=420, w=800)
        RM(c, 960, 960, vis(t, b(0) + 1.4), ts)
    def pWeigh(c, ts, b):
        T(c, "WHAT YOU WEIGH", 960, 100, 60, ts, "#ffffff", vis(t, b(0)))
        bx, by = 960, 560; tilt = 0
        pk = vis(t, b(0))
        line(c, bx, by, bx, by + 330, "#9fb0c4", 10, pk); line(c, bx - 420, by, bx + 420, by, "#9fb0c4", 10, pk)
        circle(c, bx, by, 14, "#ffffff", pk)
        for sg in (-1, 1):
            line(c, bx + sg * 420, by, bx + sg * 420 - 90, by + 150, "#9fb0c4", 3, pk); line(c, bx + sg * 420, by, bx + sg * 420 + 90, by + 150, "#9fb0c4", 3, pk)
            oval(c, bx + sg * 420, by + 155, 120, 22, "#c9ced8", pk)
        astro(c, bx - 420, by + 140, 150, a=pk, t=t)
        pr = vis(t, b(1))
        for k in (-1, 1):
            oval(c, bx + 420 + k * 16, by + 128, 13, 6, "#fbf6ea", pr)
        C(c, "70 KG ASTRONAUT", bx - 420, by - 330 + 200, pk, ts, size=30, dot=CORAL)
        C(c, "2 GRAINS OF RICE (ON EARTH)", bx + 420, by - 130, pr, ts, size=30, dot=MINT)
        CY(c, "SAME WEIGHT", 960, 990, vis(t, b(1) + 0.8), ts, size=40)
        RM(c, 1600, 300, pr, ts)
    def pGlove(c, ts, b):
        rock_surface(c, -200, 2120, 820, 3000, t)
        astro(c, 700, 822, 330, pose="stand", t=t)
        q = clamp((t - b(0)) / max(0.1, S.dur - b(0) - 0.3))
        gy = lerp(822 - 330 * 0.74, 812, q)
        rrect(c, 790, gy - 18, 34, 36, 10, "#f4f4f4", vis(t, b(0)))
        line(c, 807, 822 - 330 * 0.74 - 40, 807, gy - 30, MINT, 2, 0.4 * vis(t, b(0)), dash=([6, 8], 0))
        x, y, r = 1420, 380, 150
        circle(c, x, y, r, "#04141b", 0.85); c.drawCircle(x, y, r, paint(MINT, 0.8, stroke=5))
        pth = skia.Path(); pth.moveTo(x, y); pth.arcTo(skia.Rect.MakeXYWH(x - r * 0.9, y - r * 0.9, r * 1.8, r * 1.8), -90, 360 * q, False); pth.close()
        c.drawPath(pth, paint(CORAL, 0.6))
        T(c, f"{int(q * 11)} MIN", x, y, 64, ts, "#ffffff", 1, maxw=260)
        C(c, "1.5 M DROP ≈ 11 MINUTES", x, y + r + 60, vis(t, b(0) + 0.6), ts, size=30, dot=CORAL)
        C(c, "SPED UP", x, y - r - 40, vis(t, b(0)), ts, size=24, dot=LILAC)
    P = {"down": pDown, "grav": pGrav, "weigh": pWeigh, "glove": pGlove}
    order = [("down", 0, lb(S, 0)), ("grav", S.ls(1), lb(S, 1)), ("weigh", S.ls(2), lb(S, (2, 0.0), (2, 0.5))),
             ("glove", S.ls(3), lb(S, 3))]
    run(c, W, H, t, S, P, order, hud=True)

# ------------------------------------------------------------------ qm10_jump
def qm10_jump(c, W, H, t, S):
    def pEsc(c, ts, b):
        T(c, "ESCAPE SPEED", 960, 100, 64, ts, "#ffffff", vis(t, b(0)))
        pk = vis(t, b(0) + 0.3)
        earth(c, 420, 520, 140, rot=t * 15, a=pk, sun_dir=1)
        T(c, "EARTH: ≈11 KM/S", 420, 780, 44, ts, SKY, pk, maxw=640)
        # rocket
        q = (t * 0.5) % 1
        ry = 340 - 260 * q
        if pk > 0:
            c.drawPath(poly([(420, ry - 40), (440, ry), (440, ry + 50), (400, ry + 50), (400, ry)]), paint("#e8ecf2", pk * (1 - q)))
            c.drawPath(poly([(404, ry + 50), (436, ry + 50), (420, ry + 110 + 10 * math.sin(t * 20))]), paint("#ffb347", pk * (1 - q)))
        p2 = vis(t, b(2))
        rock(c, 1400, 500, 80, ang=t * 20, a=p2)
        T(c, "HERE: ≈1.2 CM/S", 1400, 780, 44, ts, CORAL, p2, maxw=640)
        # fingernail scale
        x0 = 1250; nail = 120
        rrect(c, x0, 880, nail, 70, 30, "#f2c9b8", p2); rrect(c, x0 + 12, 880, nail - 24, 40, 18, "#fbe3d8", p2)
        dx = (t * nail) % (nail * 2.5)
        circle(c, x0 + dx, 990, 10, CORAL, p2)
        C(c, "≈ A FINGERNAIL'S WIDTH EACH SECOND", 1520, 1000, p2, ts, size=26, dot=CORAL)
        RM(c, 1400, 200, p2, ts)
    def pJump(c, ts, b):
        rock(c, 960, 1040, 520, ang=0, elong=1.6)
        p = prog(t, b(0) + 0.8, 6.0)
        ay = 522 - 400 * p
        astro(c, 960, 522 if p <= 0 else ay, 200, pose="hold" if p <= 0 else "jump", t=t)
        if p > 0:
            for k in range(6): circle(c, 960 + (k - 2.5) * 14, ay + 30 + k * 26, 6 - k * 0.6, MINT, 0.5)
        C(c, "A NORMAL JUMP: ≈2.5 M/S", 480, 260, vis(t, b(0)), ts, size=34, dot=MINT)
        CY(c, "≈200 × ESCAPE SPEED", 1440, 260, vis(t, b(1)), ts, size=40)
        RM(c, 1440, 360, vis(t, b(1)), ts)
    def pDrift(c, ts, b):
        cx, cy = 960, 600
        sun(c, cx, cy, 40, t)
        for r, colr, lab in ((560, CORAL, "THE ROCK"), (590, LILAC, "YOU")):
            c.drawOval(skia.Rect.MakeLTRB(cx - r, cy - r * 0.42, cx + r, cy + r * 0.42), paint(colr, 0.5, stroke=3, dash=([12, 10], t * 10)))
        M = 0.4 + t * 0.08
        rx, ry = cx + 560 * math.cos(M), cy + 560 * 0.42 * math.sin(M)
        rock(c, rx, ry, 10, ang=t * 40, glow=1)
        ax, ay = cx + 590 * math.cos(M - 0.04), cy + 590 * 0.42 * math.sin(M - 0.04)
        astro(c, ax, ay + 20, 50, rot=t * 30, pose="float", t=t)
        C(c, "YOUR OWN ORBIT AROUND THE SUN", 960, 140, vis(t, b(0)), ts, size=36, dot=LILAC)
        C(c, "CLOSE BY · NEVER TOUCHING AGAIN", 960, 1000, vis(t, b(0) + 1.5), ts, size=32, dot=CORAL)
    def pMinerva(c, ts, b):
        T(c, "IT HAPPENED TO A ROBOT", 960, 90, 60, ts, "#ffffff", vis(t, b(0)))
        rock(c, 760, 680, 150, ang=-12, elong=1.9, seed=21, tone=("#9a8a70", "#4f4436", "#e0d2b4"), glow=0)
        probe(c, 1240, 260, 55, t, vis(t, b(0)), rot=8)
        q = clamp((t - b(0) - 1.0) / 8.0)
        mx, my = lerp(1200, 1640, q), lerp(330, 470, q)
        rrect(c, mx - 14, my - 14, 28, 28, 6, "#c9ced8", vis(t, b(0) + 1.0))
        for k in range(4): circle(c, mx - 30 * (k + 1), my + 9 * (k + 1), 3, MINT, 0.4 * vis(t, b(0) + 1.0))
        C(c, "MINERVA · 2005", mx, my - 60, vis(t, b(0) + 1.0), ts, size=28, dot=MINT)
        C(c, "HAYABUSA (JAPAN)", 1240, 380, vis(t, b(0) + 0.5), ts, size=28)
        C(c, "ITOKAWA · ≈550 M LONG", 760, 920, vis(t, b(1)), ts, size=32, dot=CORAL)
        C(c, "RELEASED TOO HIGH · DRIFTED AWAY", 1460, 700, vis(t, b(0) + 3.5), ts, size=28, dot=LILAC)
    def pClimb(c, ts, b):
        # keep the 0.82H band (y ~ 830-950, x 650-1270) clear for the subscribe button
        rock_surface(c, -400, 2320, 520, 2400, t)
        for k in range(7):
            hx = 300 + k * 220; line(c, hx, 520, hx, 500, "#9aa6b2", 6); circle(c, hx, 498, 8, MINT)
        line(c, 300, 498, 1620, 498, MINT, 2, 0.6)
        q = (t * 0.12) % 1
        x = lerp(420, 1500, q)
        astro(c, x, 525, 150, rot=90, pose="hold", t=t)
        C(c, "ALWAYS ONE HAND ON THE ROCK", 960, 160, vis(t, b(0)), ts, size=36, dot=MINT)
    P = {"esc": pEsc, "jump": pJump, "drift": pDrift, "minerva": pMinerva, "climb": pClimb}
    order = [("esc", 0, lb(S, 0, 1, 2)), ("jump", S.ls(3), lb(S, (3, 0.0), (3, 0.6))), ("drift", S.ls(4), lb(S, 4)),
             ("minerva", S.ls(5), lb(S, 5, 6)), ("climb", S.lt(6, 0.4), lb(S, (6, 0.4)))]
    run(c, W, H, t, S, P, order, hud=True)

# ------------------------------------------------------------------ qm10_spin
def qm10_spin(c, W, H, t, S):
    def pTurn(c, ts, b):
        rock(c, 960, 560, 200, ang=t * 25)
        T(c, "ONE TURN ≈ EVERY 28 MINUTES", 960, 120, 60, ts, "#ffffff", vis(t, b(0)))
        p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(960 - 420, 560 - 300, 840, 600), 200, 120)
        c.drawPath(p, paint(MINT, 0.8 * vis(t, b(0)), stroke=6))
        arrow(c, 960 + 420 * math.cos(math.radians(320)) - 10, 560 + 300 * math.sin(math.radians(320)) - 10,
              960 + 420 * math.cos(math.radians(325)), 560 + 300 * math.sin(math.radians(325)), MINT, 6, vis(t, b(0)))
        C(c, "SHOWN SPED UP", 960, 980, vis(t, b(0) + 0.5), ts, size=26, dot=LILAC)
    def pBarrier(c, ts, b):
        T(c, "THE SPIN LIMIT", 960, 90, 60, ts, "#ffffff", vis(t, b(0)))
        # rubble pile flying apart vs solid chunk
        cx, cy = 520, 560; pk = vis(t, b(0))
        rng = random.Random(4)
        fly = clamp((t - b(0) - 1.5) / 4.0)
        for k in range(40):
            an = rng.random() * 6.28; d = rng.random() ** 0.6 * 150
            x, y = cx + math.cos(an) * d, cy + math.sin(an) * d * 0.8
            sp = t * 1.5
            ox, oy = x - cx, y - cy
            rx_, ry_ = cx + ox * math.cos(sp) - oy * math.sin(sp), cy + ox * math.sin(sp) + oy * math.cos(sp)
            rx_ += (rx_ - cx) * fly * 1.5; ry_ += (ry_ - cy) * fly * 1.5
            circle(c, rx_, ry_, rng.uniform(14, 30), mix(ROCK, ROCK_L, rng.random() * 0.5), pk)
        C(c, "RUBBLE PILE: FLIES APART", cx, 900, pk, ts, size=30, dot=RED_W)
        C(c, "IF FASTER THAN ≈ ONE TURN / 2.2 H", cx, 990, vis(t, b(0) + 0.6), ts, size=28)
        p2 = vis(t, b(1))
        rock(c, 1400, 560, 130, ang=t * 90, a=p2)
        C(c, "28 MIN: PROBABLY ONE SOLID CHUNK", 1400, 900, p2, ts, size=30, dot=MINT)
        C(c, "OR HELD BY MORE THAN GRAVITY", 1400, 990, vis(t, b(1) + 0.6), ts, size=28)
    def top_rock(c, x, y, R, t, a=1.0, who=True):
        ang = t * 30
        circle(c, x, y, R, ROCK, a)
        c.drawCircle(x, y, R, paint(shader=rad(x - R * 0.3, y - R * 0.3, R * 1.4, [(0, ROCK_L, 0.6), (1, ROCK_D, 0.8)]), a=a))
        rng = random.Random(8)
        for k in range(10):
            an = rng.random() * 6.28 + math.radians(ang); d = rng.random() * R * 0.8
            circle(c, x + math.cos(an) * d, y + math.sin(an) * d, R * rng.uniform(0.05, 0.12), ROCK_D, 0.5 * a)
        c.drawCircle(x, y, R, paint(CORAL2, 0.5 * a, stroke=3))
        circle(c, x, y, 8, MINT, a)
        if who:
            an = math.radians(ang)
            ax, ay = x + math.cos(an) * R, y + math.sin(an) * R
            astro(c, ax, ay, 70, rot=math.degrees(an) + 90, a=a, pose="hold", t=t)
            return ax, ay, an
    def pSpeed(c, ts, b):
        T(c, "AT THE EQUATOR (SEEN FROM ABOVE THE POLE)", 960, 90, 46, ts, "#ffffff", vis(t, b(0)))
        ax, ay, an = top_rock(c, 600, 580, 250, t)
        pk = vis(t, b(0) + 0.5)
        arrow(c, ax, ay, ax - math.sin(an) * 170, ay + math.cos(an) * 170, CORAL, 7, pk)
        y0 = 420
        for k, (lab, v, colr) in enumerate((("SPIN SPEED ≈3.7 CM/S", 3.7, CORAL), ("ESCAPE SPEED ≈1.2 CM/S", 1.2, LILAC))):
            pk2 = vis(t, b(0) + 0.8 + 0.6 * k)
            T(c, lab, 1080, y0 + k * 200, 36, ts, colr, pk2, w=800, align="l", maxw=760)
            bar(c, 1080, y0 + 40 + k * 200, 720, 40, v / 4.0 * eout(pk2), colr, 1, a=pk2)
        CY(c, "≈3 × ESCAPE SPEED", 1440, 850, vis(t, b(1)), ts, size=40)
        RM(c, 1440, 950, vis(t, b(1)), ts)
    def pFling(c, ts, b):
        T(c, "SPIN BEATS GRAVITY ≈20 TO 1", 960, 90, 56, ts, "#ffffff", vis(t, b(0)))
        ax, ay, an = top_rock(c, 700, 620, 230, t)
        pk = vis(t, b(0) + 0.4)
        ux, uy = math.cos(an), math.sin(an)
        arrow(c, ax + ux * 60, ay + uy * 60, ax + ux * 250, ay + uy * 250, RED_W, 10, pk)
        arrow(c, ax + ux * 40, ay + uy * 40, ax + ux * 24, ay + uy * 24, MINT, 4, pk, head=14)
        C(c, "OUTWARD FLING", 1500, 360, pk, ts, size=32, dot=RED_W)
        C(c, "GRAVITY (≈1/20 OF IT)", 1500, 470, pk, ts, size=32, dot=MINT)
        RM(c, 1500, 580, pk, ts)
    def pLoose(c, ts, b):
        x, y, R = 960, 580, 230
        top_rock(c, x, y, R, t, who=False)
        rng = random.Random(5)
        for k in range(16):
            an0 = rng.random() * 6.28; st = rng.random() * 3
            q = ((t + st) % 3) / 3
            an = an0 + t * 0.52
            d = R + q * 520
            ox = x + math.cos(an0 + (t + st - q * 3) * 0.52) * R
            oy = y + math.sin(an0 + (t + st - q * 3) * 0.52) * R
            tx, ty = -math.sin(an0 + (t + st - q * 3) * 0.52), math.cos(an0 + (t + st - q * 3) * 0.52)
            px, py = ox + tx * q * 520, oy + ty * q * 520
            if k % 5 == 3: rrect(c, px - 20, py - 20, 40, 40, 12, "#f4f4f4", 1 - q)
            else: circle(c, px, py, rng.uniform(10, 18), mix(ROCK_L, "#ffffff", 0.3), 1 - q * 0.8)
        C(c, "DUST · PEBBLES · GLOVES · YOU", 960, 120, vis(t, b(0)), ts, size=36, dot=RED_W)
    def pPoles(c, ts, b):
        rock(c, 760, 560, 230, ang=90, elong=1.0, seed=9)
        pk = vis(t, b(0))
        c.save(); pth = rock_path(760, 560, 230, 90, seed=9, elong=1.0); c.clipPath(pth, doAntiAlias=True)
        rect(c, 400, 560 - 150, 720, 300, RED_W, 0.30 * pk)
        rect(c, 400, 280, 720, 70, MINT, 0.45 * pk); rect(c, 400, 770, 720, 70, MINT, 0.45 * pk)
        c.restore()
        line(c, 760, 230, 760, 890, MINT, 3, 0.8 * pk)
        astro(c, 760, 336, 90, a=pk, t=t)
        C(c, "NEAR THE POLES: GRAVITY WINS", 1400, 330, pk, ts, size=32, dot=MINT)
        C(c, "EQUATOR: SPIN WINS", 1400, 560, pk, ts, size=32, dot=RED_W)
        C(c, "YOU LANDED HERE", 760, 160, vis(t, b(0) + 0.8), ts, size=28, dot=CORAL)
    def pShape(c, ts, b):
        cx, cy = 960, 600
        rock(c, cx, cy, 170, ang=t * 20)
        an = math.radians(t * 20)
        px, py = cx + math.cos(an - math.pi / 2) * 470, cy + math.sin(an - math.pi / 2) * 470
        probe(c, px, py, 50, t, vis(t, b(1)), rot=t * 20)
        p = skia.Path(); p.addCircle(cx, cy, 470)
        c.drawPath(p, paint(MINT, 0.35 * vis(t, b(1)), stroke=3, dash=([12, 10], t * 10)))
        C(c, "NOT A PERFECT BALL: NUMBERS VARY", 960, 110, vis(t, b(0)), ts, size=32, dot=LILAC)
        C(c, "THE PROBE HAD TO MATCH THE SPIN", 960, 1010, vis(t, b(1)), ts, size=32, dot=MINT)
    P = {"turn": pTurn, "barrier": pBarrier, "speed": pSpeed, "fling": pFling, "loose": pLoose, "poles": pPoles, "shape": pShape}
    order = [("turn", 0, lb(S, 0)), ("barrier", S.ls(1), lb(S, (1, 0.0), (1, 0.55))), ("speed", S.ls(2), lb(S, (2, 0.0), (2, 0.6))),
             ("fling", S.ls(3), lb(S, 3)), ("loose", S.ls(4), lb(S, 4)), ("poles", S.ls(5), lb(S, 5)),
             ("shape", S.ls(6), lb(S, (6, 0.0), (6, 0.45)))]
    run(c, W, H, t, S, P, order, hud=True)

# ------------------------------------------------------------------ qm10_day
def qm10_day(c, W, H, t, S):
    def pSun(c, ts, b):
        # horizon view: the Sun sweeps up and over every ~5 s (sped-up day), sunrise counter
        per = 5.0; q = ((t - b(0)) % per) / per
        an = math.pi * (1 - q * 2)  # rises left, sets right, then night
        sx, sy = 960 + math.cos(an) * 760, 760 - max(-0.3, math.sin(an)) * 560
        day = clamp(math.sin(an) * 3 + 0.3)
        c.drawRect(skia.Rect.MakeXYWH(-40, -40, 2000, 1160), paint("#000000", 0.25 * (1 - day)))
        if math.sin(an) > -0.2: sun(c, sx, sy, 44, t, a=1.0)
        rock_surface(c, -400, 2320, 760, 3200, t)
        astro(c, 760, 762, 170, t=t)
        n = int(max(0, t - b(0)) // per) + 1
        C(c, f"SUNRISE #{n}", 1500, 160, vis(t, b(0)), ts, size=34, dot=CORAL)
        C(c, "SUNRISE TO SUNRISE ≈28 MIN", 520, 160, vis(t, b(1)), ts, size=32, dot=MINT)
        CY(c, "8 HOURS' SLEEP ≈ 17 SUNRISES", 960, 1000, vis(t, b(2)), ts, size=38)
    def pHorizon(c, ts, b):
        cx, cy, R = 960, 760, 300
        circle(c, cx, cy, R, ROCK); c.drawCircle(cx, cy, R, paint(shader=rad(cx - 100, cy - 140, R * 1.4, [(0, ROCK_L, 0.6), (1, ROCK_D, 0.9)])))
        h = 26
        astro(c, cx, cy - R, h * 4.2, t=t)
        ex, ey = cx + 10, cy - R - h * 3.4
        d = math.sqrt((R + h * 3.4) ** 2 - R ** 2)
        ang = math.asin(R / (R + h * 3.4))
        tx = cx + R * math.sin(math.pi / 2 - ang + 0) * 0
        # tangent point
        th = math.acos(R / (R + h * 3.4))
        px, py = cx + R * math.sin(th), cy - R * math.cos(th)
        pk = vis(t, b(0) + 0.5)
        line(c, ex, ey, ex + (px - ex) * 1.6 * eout(pk), ey + (py - ey) * 1.6 * eout(pk), MINT, 4, pk, dash=([14, 10], 0))
        circle(c, px, py, 10, CORAL, pk)
        CY(c, "HORIZON ≈6 M AWAY", 1460, 320, vis(t, b(0) + 0.8), ts, size=38)
        RM(c, 1460, 420, vis(t, b(0) + 0.8), ts)
        C(c, "20 M BALL · EYES AT 1.7 M", 480, 320, vis(t, b(0)), ts, size=30, dot=DIM)
    def pSky(c, ts, b):
        cx, cy = 960, 900
        pk = vis(t, b(0))
        rng = random.Random(12)
        rot = t * 13 / 60 * 60 * 0.25  # sped-up display rotation (deg)
        for k in range(150):
            r = rng.uniform(60, 1100); a0 = rng.uniform(0, 360)
            p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r), a0 + rot, 14)
            c.drawPath(p, paint(rng.choice(["#ffffff", "#cfe0ff", "#ffe8cc"]), 0.6 * pk, stroke=rng.uniform(1.5, 3.2)))
        rock_surface(c, -400, 2320, 900, 3200, t)
        astro(c, 760, 902, 150, pose="point", t=t)
        C(c, "NO AIR: BLACK SKY IN FULL SUN", 520, 140, vis(t, b(0) + 0.3), ts, size=32, dot=MINT)
        CY(c, "STARS WHEEL ≈13° A MINUTE", 1400, 260, vis(t, b(1)), ts, size=36)
    def pWeather(c, ts, b):
        rock_surface(c, -400, 2320, 700, 3200, t)
        rng = random.Random(30); pk = vis(t, b(0))
        for k in range(40):
            q = ((t * 0.7 + rng.random()) % 1)
            x0 = rng.uniform(-200, 1600); y0 = -40
            x = x0 + q * 500; y = y0 + q * 760
            line(c, x - 40, y - 60, x, y, "#ffd27a", 4, 0.9 * pk * (1 - q * 0.5))
        for k in range(5):
            q = ((t * 0.35 + k / 5) % 1)
            x = 300 + k * 330
            circle(c, x, 700, 70 * q, "#ffffff", 0.8 * (1 - q) * pk, stroke=6); circle(c, x, 700, 12 * (1 - q), "#ffe2cf", pk * (1 - q))
        C(c, "SOLAR WIND + TINY IMPACTS", 520, 160, pk, ts, size=32, dot=CORAL)
        CY(c, "SPACE WEATHERING", 1360, 260, vis(t, b(1)), ts, size=40)
        C(c, "IT CHANGES THE ROCK'S COLOUR", 1360, 370, vis(t, b(1) + 0.5), ts, size=30, dot=LILAC)
    P = {"sun": pSun, "horizon": pHorizon, "sky": pSky, "weather": pWeather}
    order = [("sun", 0, lb(S, (0, 0.3), 1, (1, 0.55))), ("horizon", S.ls(2), lb(S, 2)), ("sky", S.ls(3), lb(S, 3, (3, 0.65))),
             ("weather", S.ls(4), lb(S, 4, (4, 0.5)))]
    run(c, W, H, t, S, P, order, hud=True)

# ------------------------------------------------------------------ qm10_home
def qm10_home(c, W, H, t, S):
    def pFar(c, ts, b):
        T(c, "HOW FAR IS HOME?", 960, 100, 64, ts, "#ffffff", vis(t, b(0)))
        x0, x1, y = 200, 1700, 560
        earth(c, x0, y, 46, rot=t * 15, sun_dir=1)
        pk = vis(t, b(1))
        unit = (x1 - x0) / 52
        for k in range(52):
            circle(c, x0 + 60 + k * unit * 0.97, y, 6, "#cfd2da", pk * clamp((t - b(1)) * 10 - k * 0.12))
        rock(c, x1 + 40, y, 14, ang=t * 30, glow=1)
        C(c, "≈20 MILLION KM", 960, 420, pk, ts, size=38, dot=CORAL)
        CY(c, "≈50 × THE EARTH–MOON DISTANCE", 960, 720, vis(t, b(1) + 1.5), ts, size=36)
    def pDot(c, ts, b):
        sh = ts != 1
        pk = vis(t, b(0))
        stars(c, VW, VH, t, 0.5, seed=7)
        ex, ey = 760, 480
        circle(c, ex, ey, 30, SKY, 0.25 * pk, blur=12); circle(c, ex, ey, 6, "#e8f6ff", pk)
        C(c, "EARTH", ex, ey - 70, pk, ts, size=28, dot=SKY)
        pm = vis(t, b(1))
        circle(c, ex + 130, ey + 26, 3.5, "#cfd2da", pm)
        C(c, "THE MOON", ex + 220, ey + 90, pm, ts, size=26, dot="#cfd2da")
        # inset: full Moon from Earth vs Earth from here, same scale
        ix, iy = 1460, 560; pi_ = vis(t, b(0) + 0.8)
        rrect(c, ix - 300, iy - 260, 600, 520, 24, "#04141b", 0.85 * pi_); rrect(c, ix - 300, iy - 260, 600, 520, 24, MINT, 0.5 * pi_, stroke=2.5)
        moon(c, ix - 110, iy - 20, 140, a=pi_)
        circle(c, ix + 190, iy - 20, 10, SKY, pi_)
        T(c, "FULL MOON FROM EARTH", ix - 110, iy + 180, 22, ts, DIM, pi_, w=700, fam="Inter", maxw=300, shadow=0)
        T(c, "EARTH FROM HERE", ix + 190, iy + 180, 22, ts, SKY, pi_, w=700, fam="Inter", maxw=240, shadow=0)
        CY(c, "≈14 × NARROWER", ix, iy - 300, vis(t, b(0) + 1.4), ts, size=32)
        RM(c, 760, 900, vis(t, b(0) + 1.4), ts)
    def pSunSize(c, ts, b):
        cx, cy = 960, 600
        sun(c, cx, cy, 60, t)
        c.drawOval(skia.Rect.MakeLTRB(cx - 620, cy - 300, cx + 620, cy + 300), paint(SKY, 0.6, stroke=3))
        pth = skia.Path()
        for j in range(121):
            ph = j / 120 * 2 * math.pi; e = 0.1; r = 1 - e * math.cos(ph); th = ph + 2 * e * math.sin(ph)
            x, y = cx + 620 * r * math.cos(th), cy + 300 * r * math.sin(th)
            (pth.moveTo if j == 0 else pth.lineTo)(x, y)
        c.drawPath(pth, paint(CORAL, 0.6, stroke=3, dash=([12, 10], t * 10)))
        M = 0.9 + t * 0.3
        earth(c, cx + 620 * math.cos(M), cy + 300 * math.sin(M), 26, rot=t * 20, sun_dir=-1)
        r = 1 - 0.1 * math.cos(M); th = M + 0.2 * math.sin(M)
        rock(c, cx + 620 * r * math.cos(th), cy + 300 * r * math.sin(th), 9, ang=t * 40, glow=1)
        C(c, "SAME DISTANCE FROM THE SUN AS EARTH", 960, 110, vis(t, b(0)), ts, size=34, dot=MINT)
        CY(c, "THE SUN LOOKS THE SAME SIZE", 960, 1000, vis(t, b(1)), ts, size=38)
    def pApril(c, ts, b):
        T(c, "FROM EARTH, YOU'RE INVISIBLE", 960, 90, 58, ts, "#ffffff", vis(t, b(0)))
        months = "JFMAMJJASOND"
        for k, m in enumerate(months):
            x = 330 + k * 115; pk = vis(t, b(0) + 0.04 * k)
            hot = k == 3
            rrect(c, x - 48, 600, 96, 110, 14, CORAL if hot else "#0f2d38", pk * (1 if hot else 0.8))
            T(c, m, x, 655, 46, ts, INK if hot else DIM, pk, maxw=90, shadow=0)
        x = 330 + 3 * 115
        rect(c, x - 120, 370, 240, 70, "#c9ced8", vis(t, b(0)))
        p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(x - 120, 250, 240, 240), 180, 180); p.close(); c.drawPath(p, paint("#e8ecf2", vis(t, b(0))))
        CY(c, "OBSERVABLE A FEW WEEKS EACH APRIL", 960, 880, vis(t, b(1)), ts, size=36)
        C(c, "TOO SMALL AND FAINT THE REST OF THE YEAR", 960, 980, vis(t, b(1) + 0.6), ts, size=28, dot=LILAC)
    P = {"far": pFar, "dot": pDot, "sunsize": pSunSize, "april": pApril}
    order = [("far", 0, lb(S, 0, 1)), ("dot", S.ls(2), lb(S, 2, 3)), ("sunsize", S.ls(4), lb(S, (4, 0.0), (4, 0.5))),
             ("april", S.ls(5), lb(S, 5, (5, 0.5)))]
    run(c, W, H, t, S, P, order, hud=True)

# ------------------------------------------------------------------ qm10_twist
def far_moon(c, x, y, R, a=1.0, crater=0.0, t=0.0):
    moon(c, x, y, R, a=a)
    if crater > 0:
        cx, cy = x + R * 0.25, y - R * 0.3
        circle(c, cx, cy, R * 0.06, "#ffffff", crater * a)
        for k in range(10):
            an = k / 10 * 2 * math.pi
            line(c, cx, cy, cx + math.cos(an) * R * 0.28, cy + math.sin(an) * R * 0.28, "#ffffff", max(1.5, R * 0.012), 0.6 * crater * a)
        c.drawCircle(cx, cy, R * 0.1 + 6 * math.sin(t * 3), paint(CORAL, crater * a, stroke=4))

def qm10_twist(c, W, H, t, S):
    def pChip(c, ts, b):
        astro(c, 760, 742, 180, t=t)
        rock_surface(c, -400, 2320, 740, 3200, t)
        far_moon(c, 1380, 330, 170, a=vis(t, b(0)))
        T(c, "A PIECE OF THE MOON?", 960, 950, 84, ts, CORAL, vis(t, b(0) + 0.6), stroke=8, stroke_col="#03101a")
    def pSpec(c, ts, b):
        T(c, "2021 · UNIVERSITY OF ARIZONA", 960, 90, 52, ts, "#ffffff", vis(t, b(0)))
        x0, y0, w, h = 300, 220, 1320, 600
        pk = vis(t, b(0))
        line(c, x0, y0 + h, x0 + w, y0 + h, DIM, 3, pk); line(c, x0, y0, x0, y0 + h, DIM, 3, pk)
        T(c, "COLOUR OF REFLECTED SUNLIGHT →", x0 + w / 2, y0 + h + 50, 26, ts, DIM, pk, w=700, fam="Inter", maxw=800, shadow=0)
        def curve(f, colr, pk2, dash=None):
            pth = skia.Path()
            for j in range(61):
                q = j / 60; x = x0 + q * w; y = y0 + h - f(q) * h
                (pth.moveTo if j == 0 else pth.lineTo)(x, y)
            c.drawPath(pth, paint(colr, pk2, stroke=6, dash=dash))
        pa = vis(t, b(1)); pl = vis(t, b(2))
        curve(lambda q: 0.35 + 0.25 * q - 0.12 * math.exp(-((q - 0.3) / 0.12) ** 2) - 0.08 * math.exp(-((q - 0.75) / 0.12) ** 2), "#9fb0c4", pa, dash=([16, 10], 0))
        curve(lambda q: 0.2 + 0.65 * q - 0.06 * math.exp(-((q - 0.3) / 0.12) ** 2), "#cfd2da", pl)
        rng = random.Random(2)
        for j in range(16):
            q = 0.03 + j / 16 * 0.94
            y = y0 + h - (0.2 + 0.65 * q - 0.06 * math.exp(-((q - 0.3) / 0.12) ** 2) + rng.uniform(-0.03, 0.03)) * h
            circle(c, x0 + q * w, y, 11, CORAL, vis(t, b(0) + 0.4 + 0.05 * j))
        C(c, "KAMOʻOALEWA", 1500, 220, vis(t, b(0) + 0.4), ts, size=28, dot=CORAL)
        C(c, "NEAR-EARTH ASTEROIDS: NO MATCH", 760, 700, pa, ts, size=28, dot="#9fb0c4")
        C(c, "APOLLO MOON SOIL: MATCH", 1180, 320, pl, ts, size=28, dot="#cfd2da")
        T(c, "ILLUSTRATIVE CURVES", 1620, 1000, 22, ts, DIM, pk, w=700, fam="Inter", maxw=300, shadow=0)
    def pCrater(c, ts, b):
        T(c, "2024: A LAUNCH SITE?", 960, 90, 60, ts, "#ffffff", vis(t, b(0)))
        cr = vis(t, b(0) + 0.6)
        far_moon(c, 560, 560, 300, crater=cr, t=t)
        C(c, "GIORDANO BRUNO CRATER · FAR SIDE", 560, 940, cr, ts, size=30, dot=CORAL)
        C(c, "≈22 KM WIDE · ≈4 MILLION YEARS OLD", 1420, 300, vis(t, b(0) + 1.2), ts, size=30, dot=MINT)
        q = clamp((t - b(1)) / 5.0)
        sx, sy = 560 + 75, 560 - 90
        if q > 0:
            pth = skia.Path(); pth.moveTo(sx, sy); pth.quadTo(1100, 0, 1620, 620)
            c.drawPath(pth, paint(MINT, 0.5, stroke=4, dash=([14, 10], -t * 20)))
            m = 1 - q; px = m * m * sx + 2 * m * q * 1100 + q * q * 1620; py = m * m * sy + 2 * m * q * 0 + q * q * 620
            rock(c, px, py, 10 + 8 * q, ang=t * 60, glow=1)
            C(c, "IMPACT → CHUNK → ORBIT LIKE OURS", 1420, 760, vis(t, b(1) + 1.0), ts, size=28, dot=LILAC)
        T(c, "A HYPOTHESIS (JIAO ET AL., NATURE ASTRONOMY)", 1420, 400, 24, ts, DIM, vis(t, b(0) + 1.4), w=700, fam="Inter", maxw=760, shadow=0)
    def pDebate(c, ts, b):
        sh = ts != 1
        bx, by = 960, 370
        if sh: by = 330; c.save(); c.translate(960, 330); c.scale(1.2, 1.2); c.translate(-960, -330)
        tip = 4 * math.sin(t * 1.2)
        pk = vis(t, b(0))
        line(c, bx, by, bx, by + 400, "#9fb0c4", 10, pk)
        c.save(); c.translate(bx, by); c.rotate(tip)
        line(c, -520, 0, 520, 0, "#9fb0c4", 10, pk)
        for sg, lab, colr in ((-1, "MOON ROCK?", "#cfd2da"), (1, "STONY ASTEROID?", CORAL)):
            oval(c, sg * 520, 120, 150, 26, "#c9ced8", pk)
            line(c, sg * 520, 0, sg * 520 - 110, 115, "#9fb0c4", 3, pk); line(c, sg * 520, 0, sg * 520 + 110, 115, "#9fb0c4", 3, pk)
            if sg < 0: moon(c, sg * 520, 60, 56, a=pk)
            else: rock(c, sg * 520, 70, 44, ang=t * 20, a=pk)
            T(c, lab, sg * 520, 195, 40, ts, colr, pk, maxw=600 if not sh else 440)
        c.restore()
        if not sh:
            kv(c, ts, "FOR", [("2021: SPECTRUM LIKE APOLLO SOIL", vis(t, b(0) + 0.5)), ("2024: CRATER MATCH PROPOSED", vis(t, b(0) + 0.9))], 440, 740, pk, "#cfd2da", size=26)
            kv(c, ts, "AGAINST (2026)", [("WEBB: FAR BRIGHTER THAN MOON ROCK", vis(t, b(1))), ("COLOURS LIKE A STONY ASTEROID", vis(t, b(1) + 0.4)),
                                         ("MATCHES A STONY METEORITE TYPE", vis(t, b(2)))], 1480, 740, vis(t, b(1)), CORAL, size=26)
        else:
            C(c, "STILL DEBATED", 960, 700, vis(t, b(1)), ts, size=30, dot=LILAC)
            c.restore()
    def pCapsule(c, ts, b):
        earth(c, 960, 1260, 640, rot=t * 3, sun_dir=1)
        q = clamp((t - b(0)) / max(1.0, S.dur - b(0)))
        capsule(c, 960, lerp(240, 420, q), 60, 1.0, chute=1.0, t=t)
        T(c, "?", 1110, 300, 120, ts, LILAC, vis(t, b(0) + 0.6) * (0.75 + 0.25 * math.sin(t * 3)), shadow=16)
        CY(c, "THE ANSWER LANDS LATE 2027", 960, 100, vis(t, b(0)), ts, size=40)
    def pIf(c, ts, b):
        far_moon(c, 1380, 330, 150)
        dance(c, 1380, 330, 380, 180, t, 0.5 * vis(t, b(0)), er=0.01, rock_r=8, earth_=False)
        rock_surface(c, -400, 2320, 760, 3200, t)
        astro(c, 760, 762, 180, pose="point", t=t)
        C(c, "IF IT'S MOON ROCK…", 560, 200, vis(t, b(0)), ts, size=34, dot="#cfd2da")
        C(c, "…YOU'RE STANDING ON A PIECE OF THE MOON", 960, 960, vis(t, b(0) + 2.0), ts, size=34, dot=CORAL)
    P = {"chip": pChip, "spec": pSpec, "crater": pCrater, "debate": pDebate, "capsule": pCapsule, "if": pIf}
    order = [("chip", 0, lb(S, 0)), ("spec", S.ls(1), lb(S, (1, 0.0), (1, 0.35), (1, 0.7))), ("crater", S.ls(2), lb(S, 2, 3)),
             ("debate", S.ls(4), lb(S, (4, 0.0), (4, 0.25), (4, 0.75))), ("capsule", S.ls(5), lb(S, 5)), ("if", S.ls(6), lb(S, 6))]
    run(c, W, H, t, S, P, order)

# ------------------------------------------------------------------ qm10_tiny (standalone Short)
TONE_T = ("#9b7a5c", "#4b3526", "#f1cf98")
def qm10_tiny(c, W, H, t, S):
    mode = S.opts.get("mode", "hook")
    def body(c, ts, b):
        tl = t
        if mode == "hook":
            rock(c, 960, 640, 260, ang=-6, elong=1.35, seed=11, tone=TONE_T)
            house(c, 1560, 820, 260, a=0.85 * vis(t, 0.6))
            T(c, "HOUSE", 1560, 880, 30, ts, AMBER, vis(t, 0.6), w=800, fam="Inter", maxw=300, shadow=0)
            p = prog(t, S.lt(0, 0.55), 2.0)
            y = 640 - 260 * 1.0 - 4
            astro(c, 960, y - 1400 * ein(p) * 0.6, 150, pose="hold" if p <= 0 else "jump", t=t)
            if p > 0:
                for k in range(6): circle(c, 960 + (k - 2.5) * 12, y - 1400 * ein(p) * 0.6 + 40 + k * 26, 5, AMBER, 0.5)
        elif mode == "rock":
            rock(c, 620, 500, 260, ang=t * 8, elong=1.0, seed=11, tone=TONE_T)
            ruler(c, 360, 880, 880, "10 M", vis(t, 0.3), colr=AMBER, ts=ts, size=34, up=False)
            C(c, "SOLID ROCK", 1420, 360, vis(t, S.lt(0, 0.4)), ts, size=34, dot=AMBER)
            T(c, "≈1,300 TONNES", 1420, 560, 80, ts, AMBER, vis(t, S.lt(0, 0.7)), maxw=700)
        elif mode == "gravity":
            pk = vis(t, 0.2)
            T(c, "EARTH", 480, 220, 44, ts, SKY, pk, maxw=400)
            arrow(c, 480, 300, 480, 860, SKY, 26, pk)
            T(c, "THE ROCK", 1440, 220, 44, ts, AMBER, pk, maxw=500)
            circle(c, 1440, 330, 6, AMBER, pk)
            T(c, "÷ ≈3,000,000", 1440, 520, 70, ts, "#ffffff", vis(t, S.lt(0, 0.3)), maxw=700)
            q = clamp((t - S.lt(0, 0.55)) / 75.0)
            rect(c, 1240, 840, 400, 20, "#6b5040", vis(t, S.lt(0, 0.55)))
            circle(c, 1440, 790 + 40 * q, 24, "#d9cbb8", vis(t, S.lt(0, 0.55)))
            T(c, "1 CM FALL ≈ 75 S", 1440, 690, 30, ts, AMBER, vis(t, S.lt(0, 0.6)), w=800, fam="Inter", maxw=640)
        elif mode == "escape":
            pk = vis(t, 0.2)
            T(c, "≈6 MM/S", 960, 260, 150, ts, AMBER, pk, maxw=1200)
            pw = 160
            for k in range(6):
                x = 380 + k * pw
                circle(c, x + pw / 2, 680, pw / 2 - 4, "#f2c94c", vis(t, 0.5 + 0.1 * k)); circle(c, x + pw / 2, 680, pw / 4.5, "#3a2a1a", vis(t, 0.5 + 0.1 * k))
            q = ((t - 0.5) % 6.0)
            circle(c, 380 + q * pw, 820, 16, "#ffffff", vis(t, 0.5))
            T(c, "ONE PENCIL-WIDTH PER SECOND", 960, 900, 30, ts, "#ffffff", vis(t, S.lt(0, 0.5)), w=800, fam="Inter", maxw=1500)
        elif mode == "jump":
            rock(c, 480, 820, 200, ang=0, elong=1.35, seed=11, tone=TONE_T)
            p = prog(t, 0.6, 5.0)
            ax, ay = 480 + 200 * p, 820 - 200 - 5 - 520 * p
            astro(c, ax, ay, 110, rot=20 * p, pose="hold" if p <= 0 else "jump", t=t)
            for k, (lab, v, colr) in enumerate((("JUMP ≈2.5 M/S", 1.0, SKY), ("ESCAPE ≈0.006 M/S", 0.0024, AMBER))):
                pk = vis(t, 0.4 + 0.5 * k); y = 330 + k * 170
                T(c, lab, 960, y - 20, 40, ts, colr, pk, w=800, align="l", maxw=900)
                bar(c, 960, y + 50, 900, 44, v * eout(pk), colr, 1, a=pk)
                if v < 0.01: circle(c, 966, y + 72, 9, colr, pk)
            # orbit inset
            pi_ = vis(t, S.lt(0, 0.7)); cx, cy = 1450, 780
            sun(c, cx, cy, 22, t, a=pi_)
            for r, colr in ((240, AMBER), (262, LILAC)):
                c.drawOval(skia.Rect.MakeLTRB(cx - r, cy - r * 0.35, cx + r, cy + r * 0.35), paint(colr, 0.6 * pi_, stroke=3, dash=([10, 8], t * 10)))
        elif mode == "hop":
            rock_surface(c, -400, 2320, 800, 3000, t, tone=TONE_T)
            per = 6.0; q = ((t - 0.3) % per) / per
            h = 4 * q * (1 - q)
            astro(c, 700, 802 - h * 300, 230, pose="stand", t=t)
            line(c, 900, 802, 900, 802 - 300, AMBER, 4, vis(t, 0.3)); line(c, 880, 502, 920, 502, AMBER, 4, vis(t, 0.3))
            T(c, "14 CM", 1000, 650, 40, ts, AMBER, vis(t, 0.3), maxw=300, align="l")
            x, y, r = 1450, 420, 150
            circle(c, x, y, r, "#130a22", 0.9); c.drawCircle(x, y, r, paint(AMBER, 0.8, stroke=5))
            pth = skia.Path(); pth.moveTo(x, y); pth.arcTo(skia.Rect.MakeXYWH(x - r * 0.9, y - r * 0.9, r * 1.8, r * 1.8), -90, 360 * q, False); pth.close()
            c.drawPath(pth, paint(AMBER, 0.5))
            T(c, f"{int(q * 9.6)} MIN", x, y, 60, ts, "#ffffff", 1, maxw=250)
            C(c, "PUSH OFF: 1 MM/S", 600, 260, vis(t, 0.2), ts, size=32, dot=AMBER)
        if mode not in ("hook",):
            RM(c, 960, 1010, vis(t, 0.3), ts, size=24)
    _LK[0] = "tiny"
    run(c, W, H, t, S, {"a": body}, [("a", 0, Bt([0]))], look="tiny")

SCENES = {k: v for k, v in globals().items() if k.startswith("qm10_") and callable(v)}
