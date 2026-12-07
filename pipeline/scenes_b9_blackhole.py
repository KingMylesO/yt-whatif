"""Batch 09 scenes: What If a Black Hole Was Next Door? (+ teaser and "the Sun becomes a black hole" Shorts).

Look "event horizon": graphite-black skies (cool black, no colour cast), a warm GOLD accent for light and accretion,
CYAN for rulers/grids/measurements and ROSE for danger. Motif: a warped SPACETIME GRID sinking into a well, and a
DISTANCE GAUGE (top right) that steps the black hole in, chapter by chapter: 650 ly -> 1 ly -> Oort cloud -> 100 AU
-> 3 AU -> 1,000 km. Dormant black holes are drawn as they'd look: a dark disc that bends the stars behind it
(real point-lens images, lens_stars); only the title/galactic-centre art gets a generic code-drawn glowing disk.
short_b9_sunbh has its own "frost" look: steel-blue to ice white.
Every scene draws on a virtual 1920x1080 stage (Stage). In Shorts the stage is scaled into the 0.266H..0.57H band and
text sizes are multiplied by ts=1.75. Scenes are time-ordered panels; Shorts pick panels by name with opts["seq"].
"""
from common2 import *
import scenes_b3_kit as kit

VW, VH = 1920, 1080
BG_T, BG_B = "#020205", "#0b0c15"
GOLD = "#ffbf47"; GOLD2 = "#ffe6a8"; CYAN = "#56d8ff"; ROSE = "#ff5c8a"; GREEN = "#7dffb0"; DIM = "#93a4b8"
INK = "#0b1030"; YEL = ACCENT; WD = "#dff4ff"; RED_D = "#ff7a4a"
FR_T, FR_B = "#071321", "#1b3a54"; ICE = "#bff0ff"
PAL = dict(accent=GOLD, chip="#1c1a12", title2=GOLD)
PAL_FR = dict(accent=ICE, chip="#0d2436", title2=ICE)
CHIPS = {"gv": "#12141d", "fr": "#0c2234"}
_LK = ["gv"]

# ------------------------------------------------------------------ stage + text helpers (pattern from batch 08)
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
    C(c, s, x, y, p, ts, size=size, bg=GOLD, fg=INK, a=1)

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
def bg_img(W, H, look="gv"):
    k = (W, H, look)
    if k not in _BG:
        surf = skia.Surface(W, H); cc = surf.getCanvas(); M = max(W, H)
        if look == "gv":
            fill_bg(cc, W, H, BG_T, BG_B)
            cc.drawPaint(paint(shader=rad(W * 0.82, H * 0.15, M * 0.55, [(0, "#6a5020", 0.16), (0.5, "#2a2010", 0.05), (1, "#000000", 0)])))
            cc.drawPaint(paint(shader=rad(W * 0.1, H * 0.95, M * 0.6, [(0, "#123a50", 0.18), (1, "#000000", 0)])))
        else:
            fill_bg(cc, W, H, FR_T, FR_B)
            cc.drawPaint(paint(shader=rad(W * 0.5, H * 0.05, M * 0.7, [(0, "#9fdcff", 0.14), (1, "#000000", 0)])))
            rng = random.Random(5)  # frost speckles along the edges
            for _ in range(260):
                e = rng.random()
                x = rng.choice([rng.uniform(0, 0.08), rng.uniform(0.92, 1.0)]) * W if e < 0.5 else rng.random() * W
                y = rng.random() * H if e < 0.5 else rng.choice([rng.uniform(0, 0.05), rng.uniform(0.95, 1)]) * H
                cc.drawCircle(x, y, rng.uniform(1, 3.5), paint("#dff6ff", rng.uniform(0.08, 0.3)))
        _BG[k] = surf.makeImageSnapshot()
    return _BG[k]

def bg(c, W, H, t, S, look=None, star_a=0.9):
    look = look or _LK[0]
    c.drawImage(bg_img(W, H, look), 0, 0)
    stars(c, W, H, t, star_a * (1 if look == "gv" else 0.6), seed=91 if look == "gv" else 92, drift=(-1.5, 0))

def stage_fill(c, top, bot, a=1.0, box=(-40, -40, VW + 80, VH + 80)):
    c.drawRect(skia.Rect.MakeXYWH(*box), paint(shader=lin(0, box[1], 0, box[1] + box[3], [(0, top, a), (1, bot, a)])))

# ------------------------------------------------------------------ motif: spacetime grid well
def well_grid(c, cx, cy, w, depth=1.0, a=1.0, colr=CYAN, n=17, t=0.0, hole=None):
    """perspective grid on a plane, sinking into a well at (cx, cy). w = half-width in px."""
    if a <= 0: return
    def P(gx, gz):
        r = math.hypot(gx, gz * 1.0)
        dip = depth * w * 0.10 / (r + 0.10) - depth * w * 0.10 / 1.6
        persp = 1.0 + 0.35 * gz
        return cx + gx * w * persp, cy + gz * w * 0.32 + max(0, dip)
    for k in range(n):
        g = -1 + 2 * k / (n - 1)
        for horiz in (0, 1):
            pth = skia.Path(); m = 48
            for j in range(m + 1):
                h = -1 + 2 * j / m
                x, y = P(h, g) if horiz else P(g, h)
                (pth.moveTo if j == 0 else pth.lineTo)(x, y)
            edge = 1 - abs(g) ** 3
            c.drawPath(pth, paint(colr, 0.30 * a * edge, stroke=1.6))
    if hole:
        hx, hy = P(0, 0)
        circle(c, hx, hy + hole * 0.15, hole, "#000000", a)

# ------------------------------------------------------------------ black holes
def bh_disk(c, x, y, r, t, a=1.0, tilt=0.2, spin=1.0):
    """generic code-drawn lensed accretion disk (title / galactic-centre art only)."""
    if a <= 0: return
    with Layer(c, a):
        circle(c, x, y, r * 4.2, GOLD, 0.10, blur=r * 1.2)
        rx, ry = r * 2.6, r * 2.6 * tilt
        def disk(half):
            c.save()
            c.clipRect(skia.Rect.MakeLTRB(x - rx * 1.4, y - r * 5 if half < 0 else y, x + rx * 1.4, y if half < 0 else y + r * 5))
            for k, (sc_, w_, al) in enumerate([(1.0, 0.55, 0.55), (0.82, 0.32, 0.9), (0.68, 0.16, 1.0)]):
                c.drawOval(skia.Rect.MakeLTRB(x - rx * sc_, y - ry * sc_, x + rx * sc_, y + ry * sc_),
                           paint(shader=lin(x - rx, y, x + rx, y, [(0, GOLD2, al), (0.5, GOLD, al * 0.85), (1, RED_D, al * 0.55)]), stroke=r * w_))
            for k in range(7):  # hot spots riding the disk
                th = t * 0.9 * spin + k * 0.9
                px, py = x + rx * 0.8 * math.cos(th), y + ry * 0.8 * math.sin(th)
                if (py - y) * half >= 0: circle(c, px, py, r * 0.10, "#ffffff", 0.35, blur=r * 0.08)
            c.restore()
        disk(-1)
        # lensed image of the far side, bent over the top and under the bottom of the shadow
        c.drawCircle(x, y, r * 1.32, paint(shader=lin(x, y - r * 1.5, x, y + r * 1.5, [(0, GOLD2, 0.95), (0.5, GOLD, 0.35), (1, GOLD, 0.6)]), stroke=r * 0.34))
        circle(c, x, y, r * 1.02, "#000000")
        c.drawCircle(x, y, r * 1.06, paint(GOLD2, 0.9, stroke=max(1.5, r * 0.035)))
        disk(1)

# fixed background star list for lensing panels
_LS = {}
def _lstars(seed, n, box):
    k = (seed, n, box)
    if k not in _LS:
        rng = random.Random(seed); x0, y0, x1, y1 = box
        _LS[k] = [(rng.uniform(x0 - 200, x1 + 200), rng.uniform(y0 - 100, y1 + 100), rng.uniform(1.2, 3.6) * (2.0 if rng.random() < 0.05 else 1.0),
                   rng.choice(["#ffffff", "#ffffff", "#d6e6ff", "#fff0cc", "#ffd9b0"])) for _ in range(n)]
    return _LS[k]

def lens_stars(c, lx, ly, thE, box, t=0.0, seed=3, n=260, drift=0.0, a=1.0, ring=0.0, dark_r=None):
    """real point-lens imaging of a background star field by a dark lens at (lx, ly) with Einstein radius thE px."""
    x0, y0, x1, y1 = box
    c.save(); c.clipRect(skia.Rect.MakeLTRB(x0, y0, x1, y1))
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), paint(shader=lin(0, y0, 0, y1, [(0, "#020207", a), (1, "#07080f", a)])))
    span = (x1 - x0) + 400
    for sx, sy, sr, colr in _lstars(seed, n, box):
        bx = (sx - x0 + 200 + drift * t) % span + x0 - 200
        dx, dy = bx - lx, sy - ly; beta = math.hypot(dx, dy) + 1e-3
        if thE <= 0:
            circle(c, bx, sy, sr, colr, a); continue
        u = beta / thE; root = math.sqrt(beta * beta + 4 * thE * thE)
        for sgn in (1, -1):
            th = (beta + sgn * root) / 2
            mu = abs((u * u + 2) / (2 * u * math.sqrt(u * u + 4)) + sgn * 0.5)
            if mu < 0.01: continue
            ix, iy = lx + dx / beta * th, ly + dy / beta * th
            stretch = min(mu, 14.0)
            ang = math.degrees(math.atan2(dy, dx)) + 90
            c.save(); c.translate(ix, iy); c.rotate(ang)
            rr = sr * min(math.sqrt(mu), 2.2)
            c.drawOval(skia.Rect.MakeLTRB(-rr * stretch ** 0.8, -rr * 0.7, rr * stretch ** 0.8, rr * 0.7), paint(colr, a * min(1.0, 0.35 + 0.65 * min(mu, 1.0))))
            c.restore()
    if ring > 0:
        c.drawCircle(lx, ly, thE, paint(GOLD2, 0.35 * ring * a, stroke=3, blur=2))
    dr = dark_r if dark_r is not None else thE * 0.38
    circle(c, lx, ly, dr * 1.25, "#000000", 0.6 * a, blur=dr * 0.3)
    circle(c, lx, ly, dr, "#000000", a)
    c.drawCircle(lx, ly, dr * 1.03, paint("#c9d6ff", 0.25 * a, stroke=1.5))
    c.restore()

def bh_dark(c, x, y, r, t, a=1.0, ring=0.6):
    """a dormant black hole on an ordinary background: dark disc with a faint bent-light rim."""
    if a <= 0: return
    circle(c, x, y, r * 2.2, "#000000", 0.55 * a, blur=r * 0.7)
    c.drawCircle(x, y, r * 1.45, paint("#bcd0ff", 0.10 * ring * a, stroke=r * 0.35, blur=r * 0.2))
    c.drawCircle(x, y, r * 1.12, paint(GOLD2, 0.35 * ring * a, stroke=max(1.5, r * 0.06)))
    circle(c, x, y, r, "#000000", a)

def white_dwarf(c, x, y, s, a=1.0):
    circle(c, x, y, s * 3.0, "#bfe6ff", 0.25 * a, blur=s * 1.2)
    circle(c, x, y, s, WD, a)

def star_ball(c, x, y, r, colr="#ffcf6b", a=1.0, glow=1.0):
    circle(c, x, y, r * 2.4, colr, 0.22 * glow * a, blur=r * 0.8)
    c.drawCircle(x, y, r, paint(shader=rad(x - r * 0.3, y - r * 0.3, r * 1.5, [(0, "#fffbe8", 1), (0.5, colr, 1), (1, mix(colr, "#a03010", 0.4), 1)]), a=a))

def gaia_craft(c, x, y, s, t, a=1.0, beams=1.0):
    """a generic code-drawn astrometry spacecraft: wide sunshield skirt + drum; two sweeping sight-lines."""
    if a <= 0: return
    with Layer(c, a):
        if beams > 0:
            for k, off in enumerate((-0.5, 0.55)):
                an = math.radians(-30 + 25 * math.sin(t * 0.5 + k * 1.3)) + off
                L = s * 9
                c.drawPath(poly([(x, y - s * 0.5), (x + math.cos(an - 0.04) * L, y - s * 0.5 + math.sin(an - 0.04) * L),
                                 (x + math.cos(an + 0.04) * L, y - s * 0.5 + math.sin(an + 0.04) * L)]),
                           paint(shader=lin(x, y, x + math.cos(an) * L, y + math.sin(an) * L, [(0, CYAN, 0.30 * beams), (1, CYAN, 0)])))
        oval(c, x, y + s * 0.25, s * 2.2, s * 0.42, "#1c2c4a")
        for k in range(12):
            an = k / 12 * math.pi * 2
            line(c, x, y + s * 0.25, x + math.cos(an) * s * 2.2, y + s * 0.25 + math.sin(an) * s * 0.42, "#3a5a8a", 2)
        oval(c, x, y + s * 0.25, s * 2.2, s * 0.42, "#7fa6d6", 1, stroke=3)
        rect(c, x - s * 0.62, y - s * 0.75, s * 1.24, s * 0.95, "#c9ced8")
        oval(c, x, y - s * 0.75, s * 0.62, s * 0.16, "#e8ecf2")
        oval(c, x, y + s * 0.2, s * 0.62, s * 0.16, "#9aa2b0")
        rect(c, x - s * 0.62, y - s * 0.45, s * 1.24, s * 0.1, GOLD, 0.8)

def loop_path(cx, cy, tau, R=120, w=1.2, v=55.0, now=0.0):
    """star tracing loops: orbit (R, 0.55R) around a centre drifting right at v px/s (shown in the drifting frame)."""
    return cx - v * (now - tau) + R * math.cos(w * tau), cy + R * 0.55 * math.sin(w * tau)

def wobble(c, cx, cy, t, R=120, a=1.0, trail=7.0, show_bh=0.0, star="wd", w=1.2, v=55.0, centre_q=0.0, ts=1.0, big=1.3):
    if a <= 0: return
    pth = skia.Path(); m = 90
    for j in range(m + 1):
        tau = t - trail + trail * j / m
        x, y = loop_path(cx, cy, tau, R, w, v, t)
        (pth.moveTo if j == 0 else pth.lineTo)(x, y)
    c.drawPath(pth, paint(shader=lin(cx - v * trail - R, cy, cx + R, cy, [(0, CYAN, 0), (1, CYAN, 0.8 * a)]), stroke=5 * big))
    sx, sy = loop_path(cx, cy, t, R, w, v, t)
    if centre_q > 0:
        c.drawCircle(cx, cy, 34 * big, paint(ROSE, 0.8 * centre_q * a, stroke=3 * big, dash=([9, 8], t * 10)))
        T(c, "?", cx, cy, 52 * big, ts if ts == 1 else 1.2, ROSE, centre_q * a, maxw=80 * big, shadow=0)
    if show_bh > 0:
        bh_dark(c, cx, cy, 22 * big, t, show_bh * a)
    if star == "wd": white_dwarf(c, sx, sy, 9 * big, a)
    else: star_ball(c, sx, sy, 16 * big, "#ffd27a", a, 0.8)

def dist_gauge(c, ts, val, km, a=1.0, sub="DISTANCE TO OUR BLACK HOLE", frac=None):
    """motif: top-right distance gauge with a log bar (650 ly at left .. 1,000 km at right)."""
    if a <= 0: return
    if frac is None: frac = dfrac(km)
    x0, y0, w, h = 1376, 30, 514, 196
    rrect(c, x0, y0, w, h, 22, "#05060b", 0.88 * a); rrect(c, x0, y0, w, h, 22, CYAN, 0.5 * a, stroke=2.5)
    T(c, sub, x0 + w / 2, y0 + 32, 24, ts, CYAN, a, w=700, fam="Inter", maxw=w - 40, shadow=0)
    T(c, val, x0 + w / 2, y0 + 92, 64, ts, GOLD, a, maxw=w - 40, shadow=0)
    if frac is not None:
        bx0, bx1, by = x0 + 40, x0 + w - 40, y0 + 160
        line(c, bx0, by, bx1, by, "#3a4a5a", 6, a)
        line(c, bx0, by, lerp(bx0, bx1, frac), by, GOLD, 6, a)
        circle(c, lerp(bx0, bx1, frac), by, 10, GOLD2, a)
        T(c, "FAR", bx0 - 4, by - 20, 16, 1, DIM, a, w=700, fam="Inter", maxw=60, shadow=0)
        T(c, "CLOSE", bx1 - 4, by - 20, 16, 1, DIM, a, w=700, fam="Inter", maxw=80, shadow=0)

KM_LY = 9.46e12; KM_AU = 1.496e8
def dfrac(km):
    return clamp(1 - (math.log10(km) - 3.0) / (math.log10(650 * KM_LY) - 3.0))

def arrowp(c, x0, y0, x1, y1, colr, w, a=1.0):
    if a <= 0: return
    arrow(c, x0, y0, x1, y1, colr, w, a)

def orbit(c, cx, cy, r, colr="#7f93ab", a=1.0, tilt=0.45, w=2.0, dash=False, t=0.0, rot=0.0, ecc=0.0):
    c.save(); c.translate(cx, cy); c.rotate(rot)
    rx = r; ry = r * tilt * (1 - ecc * 0.6)
    c.drawOval(skia.Rect.MakeLTRB(-rx + ecc * r * 0.5, -ry, rx + ecc * r * 0.5, ry), paint(colr, a, stroke=w, dash=([12, 10], -t * 8) if dash else None))
    c.restore()

def opos(cx, cy, r, th, tilt=0.45, rot=0.0, ecc=0.0):
    x, y = r * math.cos(th) + ecc * r * 0.5, r * tilt * (1 - ecc * 0.6) * math.sin(th); rr = math.radians(rot)
    return cx + x * math.cos(rr) - y * math.sin(rr), cy + x * math.sin(rr) + y * math.cos(rr)

def planet(c, x, y, s, colr, a=1.0):
    circle(c, x, y, s * 1.8, colr, 0.2 * a, blur=s * 0.6); circle(c, x, y, s, colr, a)

_OORT = {}
def oort_pts(n=520, seed=7):
    if n not in _OORT:
        rng = random.Random(seed); _OORT[n] = [(rng.uniform(0, 2 * math.pi), rng.uniform(0.72, 1.0) ** 0.7, rng.uniform(0.8, 2.4)) for _ in range(n)]
    return _OORT[n]

def oort(c, cx, cy, R, a=1.0, tilt=0.62, t=0.0, colr="#bfe0ff", push=None):
    for th, rf, s in oort_pts():
        x, y = cx + math.cos(th + t * 0.01) * R * rf, cy + math.sin(th + t * 0.01) * R * rf * tilt
        if push: x, y = push(x, y)
        circle(c, x, y, s * 1.3, colr, 0.75 * a)

def human_fig(c, x, y, h, colr, a=1.0, sy=1.0, sx=1.0):
    """stylised suited figure standing on (x, y); sy/sx stretch for spaghettification."""
    c.save(); c.translate(x, y); c.scale(sx, sy)
    rrect(c, -h * 0.16, -h * 0.80, h * 0.32, h * 0.46, h * 0.1, colr, a)
    line(c, -h * 0.08, -h * 0.36, -h * 0.1, 0, colr, h * 0.12, a); line(c, h * 0.08, -h * 0.36, h * 0.1, 0, colr, h * 0.12, a)
    line(c, -h * 0.16, -h * 0.72, -h * 0.3, -h * 0.42, colr, h * 0.1, a); line(c, h * 0.16, -h * 0.72, h * 0.3, -h * 0.42, colr, h * 0.1, a)
    circle(c, 0, -h * 0.92, h * 0.14, colr, a); circle(c, h * 0.04, -h * 0.93, h * 0.08, "#1a2a44", a)
    c.restore()

def car(c, x, y, s, a=1.0, colr=GOLD):
    rrect(c, x - s, y - s * 0.55, s * 2, s * 0.5, s * 0.15, colr, a)
    c.drawPath(poly([(x - s * 0.55, y - s * 0.55), (x - s * 0.3, y - s * 0.95), (x + s * 0.45, y - s * 0.95), (x + s * 0.7, y - s * 0.55)]), paint(colr, a))
    rect(c, x - s * 0.25, y - s * 0.88, s * 0.3, s * 0.28, "#9fd8ff", a); rect(c, x + s * 0.12, y - s * 0.88, s * 0.3, s * 0.28, "#9fd8ff", a)
    for dx in (-0.55, 0.55): circle(c, x + dx * s, y - s * 0.05, s * 0.24, "#15171f", a)

def campfire(c, x, y, s, t, a=1.0):
    circle(c, x, y - s * 0.5, s * 2.2, "#ff9a3a", 0.25 * a, blur=s)
    flame(c, x, y, s, t, a=a)

def grapefruit(c, x, y, r, a=1.0):
    circle(c, x, y, r, "#ff8a5c", a)
    c.drawCircle(x, y, r, paint(shader=rad(x - r * 0.35, y - r * 0.35, r * 1.4, [(0, "#ffd0a8", 0.8), (1, "#c2462a", 0.6)]), a=a))
    for k in range(8):
        an = k / 8 * math.pi * 2
        line(c, x, y, x + math.cos(an) * r * 0.85, y + math.sin(an) * r * 0.85, "#ffe2c8", max(1.5, r * 0.04), 0.55 * a)
    c.drawCircle(x, y, r * 0.9, paint("#ffe2c8", 0.5 * a, stroke=max(1.5, r * 0.05)))

def telescope_dome(c, x, y, s, a=1.0):
    rect(c, x - s, y - s * 0.6, s * 2, s * 0.6, "#c9ced8", a)
    p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(x - s, y - s * 1.6, s * 2, s * 2), 180, 180); p.close(); c.drawPath(p, paint("#e8ecf2", a))
    rect(c, x - s * 0.12, y - s * 1.58, s * 0.24, s * 0.95, "#2a3550", a)
    line(c, x, y - s * 1.2, x + s * 0.8, y - s * 2.1, CYAN, 4, 0.5 * a)

def kv(c, ts, title, rows, x, y, p, colr, w=820, size=30):
    """a CONFIRMED / UNKNOWN style column of chips."""
    T(c, title, x, y, 54, ts, colr, p, maxw=w)
    for k, (s, pk) in enumerate(rows):
        C(c, s, x, y + 115 + k * (100 if ts == 1 else 150), pk, ts, size=size, dot=colr)

# ------------------------------------------------------------------ panel runner
def run(c, W, H, t, S, P, order, look=None, gauge=None):
    _LK[0] = look or S.opts.get("look", "gv")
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
    if gauge and not S.P:
        val, km = gauge(t)
        with Stage(c, S) as ts: dist_gauge(c, ts, val, km, vis(t, 0.2))
    kit.hook(c, W, H, t, S)

# ------------------------------------------------------------------ title / cards / ends
def motif(c, W, H, t, S, cx, cy, s, look=None):
    u = S.u * s * (1.15 if S.P else 1.0)
    c.save(); c.translate(cx, cy); c.scale(u, u)
    if (look or _LK[0]) == "fr":
        circle(c, 0, 0, 260, ICE, 0.10, blur=60)
        bh_dark(c, 0, 0, 70, t, 1.0, ring=1.0)
        a_ = t * 0.5
        planet(c, math.cos(a_) * 330, math.sin(a_) * 120, 26, "#5aa9ff")
        orbit(c, 0, 0, 330, ICE, 0.4, tilt=120 / 330, dash=True, t=t)
    else:
        well_grid(c, 0, 40, 900, depth=1.2, a=0.9, t=t)
        bh_disk(c, 0, -40, 95, t)
    c.restore()

def bg_plain(c, W, H, t, S): bg(c, W, H, t, S)
def bh9_title(c, W, H, t, S):
    _LK[0] = "gv"; kit.title(c, W, H, t, S, bg_plain, motif, PAL)
def bh9_card(c, W, H, t, S):
    _LK[0] = "gv"
    def cbg(c, W, H, t, S):
        bg(c, W, H, t, S)
        c.save(); c.translate(W / 2, H * 0.55); c.scale(S.u, S.u)
        well_grid(c, 0, 80, 1100, depth=1.0 + 0.3 * t / max(S.dur, 0.1), a=0.55, t=t)
        c.restore()
    kit.card(c, W, H, t, S, cbg, PAL)
def bh9_end(c, W, H, t, S):
    _LK[0] = "gv"
    kit.end(c, W, H, t, S, bg_plain, motif, PAL)
def bh9_endshort(c, W, H, t, S):
    look = S.opts.get("look", "gv"); _LK[0] = look
    kit.end_short(c, W, H, t, S, lambda c, W, H, t, S: bg(c, W, H, t, S, look=look),
                  lambda c, W, H, t, S, cx, cy, s: motif(c, W, H, t, S, cx, cy, s, look=look), PAL_FR if look == "fr" else PAL)

# ------------------------------------------------------------------ bh9_hook
def bh9_hook(c, W, H, t, S):
    long_ = S.n() >= 3
    def pA(c, ts, b):
        reveal = vis(t, S.lt(2, 0.15)) if long_ else vis(t, S.lt(0, 0.55))
        if long_:
            gaia_craft(c, 300, 420, 70, t, 1.0)
            wobble(c, 1200, 420, t, R=190, show_bh=reveal, centre_q=(1 - reveal) * vis(t, 1.2), big=1.6)
        else:
            gaia_craft(c, 260, 300, 80, t, 1.0)
            wobble(c, 1150, 470, t, R=280, show_bh=reveal, centre_q=(1 - reveal) * vis(t, 0.8), big=2.4, v=80)
        if long_:
            C(c, "ESA · GAIA DATA RELEASE 4 · 2 DEC 2026", 960, 90, vis(t, 0.4), ts, size=36, dot=GOLD)
            T(c, "GAIA BH21", 960, 760, 120, ts, GOLD, vis(t, S.lt(1, 0.05), S.ls(3)), stroke=8, stroke_col="#020205")
            C(c, "≈650 LIGHT-YEARS AWAY", 620, 910, vis(t, S.lt(1, 0.3), S.ls(3)), ts, size=40, dot=CYAN)
            C(c, "≈10 × THE SUN'S MASS", 1310, 910, vis(t, S.lt(1, 0.5), S.ls(3)), ts, size=40, dot=GOLD)
            C(c, "PARTNER: A WHITE DWARF (A DEAD STAR'S CORE)", 1200, 640, vis(t, S.lt(2, 0.55), S.ls(3)), ts, size=30)
            T(c, "WHAT IF IT WAS NEXT DOOR?", 960, 800, 100, ts, "#ffffff", vis(t, S.lt(3, 0.35)), stroke=8, stroke_col="#020205")
        else:
            C(c, "GAIA BH21 · ≈650 LIGHT-YEARS", 960, 900, vis(t, S.lt(0, 0.3)), ts, size=36, dot=GOLD)
    run(c, W, H, t, S, {"a": pA}, [("a", 0, Bt([0]))])

# ------------------------------------------------------------------ bh9_news
def galaxy_img(R=420):
    k = ("gal", R)
    if k not in _BG:
        sz = int(R * 2.4); surf = skia.Surface(sz, sz); cc = surf.getCanvas(); cc.clear(skia.ColorTRANSPARENT)
        cx = cy = sz / 2; rng = random.Random(11)
        cc.drawCircle(cx, cy, R * 0.35, paint("#fff0c8", 0.35, blur=R * 0.12))
        for arm in range(4):
            for j in range(900):
                q = rng.random() ** 0.8; r = R * (0.12 + 0.88 * q)
                th = arm * math.pi / 2 + 2.6 * math.log(r / (R * 0.12) + 1) + rng.gauss(0, 0.22)
                x, y = cx + r * math.cos(th), cy + r * math.sin(th)
                cc.drawCircle(x, y, rng.uniform(0.6, 2.2), paint(rng.choice(["#ffffff", "#cfe0ff", "#fff0d0", "#bcd8ff"]), rng.uniform(0.2, 0.8)))
        _BG[k] = surf.makeImageSnapshot()
    return _BG[k]

def galaxy(c, x, y, R, t, a=1.0, tilt=0.42, rot=0.0):
    img = galaxy_img(420); p = skia.Paint(); p.setAlphaf(clamp(a))
    c.save(); c.translate(x, y); c.scale(R / 420, R / 420 * tilt); c.rotate(rot + t * 1.2)
    c.drawImage(img, -img.width() / 2, -img.height() / 2, skia.SamplingOptions(skia.FilterMode.kLinear), p)
    c.restore()

def gal_xy(x, y, R, fx, fy, tilt=0.42): return x + fx * R, y + fy * R * tilt

def bh9_news(c, W, H, t, S):
    def pGaia(c, ts, b):
        T(c, "HOW DO YOU FIND SOMETHING DARK?", 960, 110, 64, ts, "#ffffff", vis(t, b(0), b(1) + 0.3) if S.n() > 1 else 0)
        galaxy(c, 1250, 560, 540, t, vis(t, b(0) + 0.2))
        sx, sy = gal_xy(1250, 560, 540, 0.42, 0.35)
        circle(c, sx, sy, 10, GOLD, vis(t, b(1))); circle(c, sx, sy, 22, GOLD, 0.6 * vis(t, b(1)), stroke=3)
        T(c, "YOU ARE HERE", sx + 10, sy + 50, 30, ts, GOLD, vis(t, b(1)), w=800, fam="Inter", maxw=360)
        gaia_craft(c, 400, 480, 80, t, vis(t, b(1)))
        CY(c, "≈2.8 BILLION STARS & OTHER OBJECTS", 760, 860, vis(t, b(2)), ts, size=40)
        C(c, "OBSERVED JULY 2014 – JANUARY 2020", 760, 975, vis(t, b(3)), ts, size=32, dot=CYAN)
    def pWobble(c, ts, b):
        # a normal star: smooth path (top), a looping star (centre)
        p0 = vis(t, b(0))
        x = 200 + ((t * 90) % 1500)
        line(c, 200, 230, x, 230 - (x - 200) * 0.06, "#9fb8d0", 3, 0.5 * p0)
        star_ball(c, x, 230 - (x - 200) * 0.06, 14, "#cfe0ff", p0, 0.6)
        C(c, "MOST STARS: SMOOTH PATHS", 520, 120, p0, ts, size=36, dot=DIM)
        p1 = vis(t, b(1))
        wobble(c, 1200, 600, t, R=200, a=p1, star="star", centre_q=vis(t, b(2)), big=1.7, v=70)
        C(c, "SOME TRACE LOOPS", 1200, 360, p1, ts, size=40, dot=CYAN)
        CY(c, "…AROUND NOTHING VISIBLE", 1200, 900, vis(t, b(2) + 0.3), ts, size=40)
    def pMass(c, ts, b):
        p = [vis(t, b(k)) for k in range(5)]
        wobble(c, 420, 520, t, R=150, a=p[0], star="star", centre_q=1.0, ts=ts, big=1.6)
        C(c, "LOOP SIZE", 360, 800, p[0], ts, size=36, dot=CYAN)
        C(c, "TIME PER LOOP", 360, 920, p[1], ts, size=36, dot=CYAN)
        arrowp(c, 640, 520, 820, 520, "#ffffff", 6, p[1])
        # balance: invisible partner vs suns
        bx, by = 1180, 600
        line(c, bx, by, bx, by + 250, "#9fb0c4", 8, p[2]); line(c, bx - 300, by, bx + 300, by, "#9fb0c4", 8, p[2])
        bh_dark(c, bx - 300, by - 70, 55, t, p[2], ring=0.8)
        T(c, "?", bx - 300, by - 70, 60, 1, ROSE, p[2], maxw=60, shadow=0)
        for k in range(6):
            star_ball(c, bx + 220 + (k % 3) * 60, by - 50 - (k // 3) * 60, 24, "#ffd27a", p[2], 0.5)
        CY(c, "SEVERAL SUNS + NO LIGHT", 1180, 960, p[3], ts, size=40)
        T(c, "= A BLACK HOLE", 1180, 260, 90, ts, GOLD, p[4], maxw=900)
    def pCount(c, ts, b):
        p0, p1, p2 = vis(t, b(0)), vis(t, b(1)), vis(t, b(2))
        T(c, "26", 330, 470, 260, ts, GOLD, p0, maxw=500)
        if ts == 1: T(c, "DORMANT BLACK HOLES", 330, 640, 40, ts, "#ffffff", p0, maxw=560)
        for k in range(26):
            col_, row = k % 7, k // 7
            x, y = 820 + col_ * 150, 210 + row * 165
            old = k < 3; pk = vis(t, b(0) + 0.06 * k) if old else vis(t, b(1) + 0.05 * (k - 3))
            big = (k == 24)
            r = 48 if big else 34
            if pk <= 0: continue
            bh_dark(c, x, y, r * eback(pk), t, pk, ring=0.3 if old else 1.0)
            if old: c.drawCircle(x, y, r * 1.35, paint(DIM, 0.6 * pk, stroke=3))
            else: c.drawCircle(x, y, r * 1.35, paint(GOLD, 0.8 * pk, stroke=3))
        if ts == 1: C(c, "3 KNOWN BEFORE (2022–2024)", 400, 810, p0, ts, size=32, dot=DIM)
        CY(c, "23 NEW", 340 if ts != 1 else 400, 900 if ts != 1 else 930, p1, ts, size=46)
        if p2 > 0 and ts == 1:
            x, y = 820 + 3 * 150, 210 + 3 * 165
            c.drawCircle(x, y, 80, paint(ROSE, p2, stroke=5))
            C(c, "≈37 SUNS · HEAVIEST OF ITS KIND", 1270, 900, p2, ts, size=34, bg="#2a0a16")
    def pBH21(c, ts, b):
        p0, p1, p2 = vis(t, b(0)), vis(t, b(1)), vis(t, b(2))
        if ts != 1:
            cx, cy = 960, 440
            orbit(c, cx, cy, 520, CYAN, 0.5 * p0, tilt=0.42, dash=True, t=t)
            bh_dark(c, cx, cy, 110, t, p0, ring=1.0)
            wx, wy = opos(cx, cy, 520, t * 0.7, tilt=0.42)
            white_dwarf(c, wx, wy, 24, p0)
            C(c, "≈10 SUNS", 480, 900, p1, ts, size=36, dot=GOLD)
            C(c, "WHITE DWARF", 1440, 900, p1, ts, size=36, dot=WD)
            return
        cx, cy = 560, 450
        orbit(c, cx, cy, 300, CYAN, 0.45 * p0, tilt=0.42, dash=True, t=t)
        bh_dark(c, cx, cy, 70, t, p0, ring=1.0)
        th = t * 0.7
        wx, wy = opos(cx, cy, 300, th, tilt=0.42)
        white_dwarf(c, wx, wy, 15, p0)
        CY(c, "GAIA BH21", cx, 130, p0, ts, size=48)
        C(c, "≈10 × THE SUN'S MASS", cx, 700, p1, ts, size=36, dot=GOLD)
        C(c, "PARTNER: A WHITE DWARF", cx, 810, p1, ts, size=36, dot=WD)
        C(c, "FIRST CONFIRMED BLACK HOLE + WHITE DWARF PAIR (ESA)", 960, 960, p2, ts, size=32)
        # distance bar
        xa, xb = 1130, 1820
        def X(ly): return lerp(xa, xb, ly / 1600)
        pd = vis(t, b(1) + 0.4); yb = 470
        line(c, xa, yb, lerp(xa, xb, pd), yb, "#4a5a6a", 6, pd)
        star_ball(c, xa, yb, 18, "#ffd27a", pd)
        T(c, "SUN", xa, yb + 60, 32, ts, GOLD2, pd, w=800, fam="Inter", maxw=140)
        for ly, nm, colr, yy in ((650, "BH21 · 650 LY", GOLD, yb - 70), (1560, "BH1 · 1,560 LY", DIM, yb + 70)):
            px = X(ly)
            circle(c, px, yb, 20, "#000000", pd); c.drawCircle(px, yb, 24, paint(colr, pd, stroke=4))
            T(c, nm, px - (90 if ly > 1000 else 0), yy, 36, ts, colr, pd, w=800, fam="Inter", maxw=360)
        T(c, "PREVIOUS RECORD", X(1560) - 90, yb + 120, 26, ts, DIM, pd, w=700, fam="Inter", maxw=320)
    def pUnknown(c, ts, b):
        if ts != 1:
            C(c, "CONFIRMED: BH21 · 650 LY", 960, 140, vis(t, b(0)), ts, size=34, dot=GREEN)
            C(c, "CLAIMED: ≈420 LY · PREPRINT", 960, 330, vis(t, b(1)), ts, size=34, dot=ROSE)
            xa, xb, y = 220, 1700, 680; pr = vis(t, b(0) + 0.3)
            line(c, xa, y, xb, y, "#4a5a6a", 8, pr); star_ball(c, xa, y, 26, "#ffd27a", pr)
            T(c, "SUN", xa, y + 90, 40, ts, GOLD2, pr, w=800, fam="Inter", maxw=200)
            for ly, colr, dash in ((650, GOLD, False), (420, ROSE, True)):
                px = lerp(xa, xb, ly / 700); pk = pr if not dash else vis(t, b(1) + 0.3)
                if dash: c.drawCircle(px, y, 40, paint(colr, pk, stroke=7, dash=([12, 10], t * 10)))
                else: circle(c, px, y, 34, "#000000", pk); c.drawCircle(px, y, 40, paint(colr, pk, stroke=7))
                T(c, f"{ly} LY" + ("?" if dash else ""), px, y + 100, 40, ts, colr, pk, w=800, fam="Inter", maxw=300)
            return
        kv(c, ts, "CONFIRMED", [("26 DORMANT BLACK HOLES · 23 NEW", vis(t, b(0) + 0.3)), ("BH21: ≈650 LIGHT-YEARS", vis(t, b(0) + 0.6))],
           480, 200, vis(t, b(0)), GREEN, size=34)
        kv(c, ts, "NOT YET REVIEWED", [("PREPRINT, 3 DEC: ≈420 LY?", vis(t, b(1))), ("NEEDS CHECKING BY OTHERS", vis(t, b(1) + 0.4))],
           1440, 200, vis(t, b(0) + 0.3), ROSE, size=34)
        # mini ruler
        xa, xb, y = 300, 1620, 830 if ts == 1 else 880
        pr = vis(t, b(1) + 0.2)
        line(c, xa, y, xb, y, "#4a5a6a", 6, pr); star_ball(c, xa, y, 14, "#ffd27a", pr)
        for ly, colr, dash in ((650, GOLD, False), (420, ROSE, True)):
            px = lerp(xa, xb, ly / 700)
            if dash: c.drawCircle(px, y, 22, paint(colr, pr, stroke=4, dash=([8, 7], t * 10)))
            else: circle(c, px, y, 18, "#000000", pr); c.drawCircle(px, y, 22, paint(colr, pr, stroke=4))
            T(c, f"{ly} LY", px, y + (60 if ts == 1 else 75), 38, ts, colr, pr, w=800, fam="Inter", maxw=240)
    P = {"gaia": pGaia, "wobble": pWobble, "mass": pMass, "count": pCount, "bh21": pBH21, "unknown": pUnknown}
    order = [("gaia", 0, lb(S, 0, 1, (1, 0.55), (1, 0.85))), ("wobble", S.ls(2), lb(S, (2, 0.0), (2, 0.3), (2, 0.7))),
             ("mass", S.ls(3), lb(S, (3, 0.0), (3, 0.2), (3, 0.45), (3, 0.6), (3, 0.85))),
             ("count", S.ls(4), lb(S, (4, 0.0), (4, 0.35), (4, 0.65))), ("bh21", S.ls(5), lb(S, (5, 0.0), (5, 0.35), (5, 0.7))),
             ("unknown", S.ls(6), lb(S, (6, 0.0), (6, 0.25)))]
    run(c, W, H, t, S, P, order)

# ------------------------------------------------------------------ bh9_rules
def equal_pull(c, ts, t, p, x=960, y=520, gap=440, labels=True, look="gv"):
    """same mass, same orbit: a 10-Sun star vs a 10-Sun black hole, each with a planet in lock-step."""
    if p <= 0: return
    for k, sx in enumerate((x - gap, x + gap)):
        orbit(c, sx, y, 250, CYAN if look == "gv" else ICE, 0.45 * p, tilt=0.42, dash=True, t=t)
        if k == 0: star_ball(c, sx, y, 70, "#ffd27a", p)
        else: bh_dark(c, sx, y, 26, t, p, ring=0.8)
        px, py = opos(sx, y, 250, t * 0.8, tilt=0.42)
        planet(c, px, py, 16, "#5aa9ff", p)
        arrowp(c, px, py, lerp(px, sx, 0.35), lerp(py, y, 0.35), GOLD, 5, p)
        if labels:
            T(c, "STAR" if k == 0 else "BLACK HOLE", sx, y + 190, 40, ts, "#ffffff", p, maxw=560)
    if labels: T(c, "SAME MASS · SAME PULL", x, y - 230, 54, ts, GOLD, p, maxw=1500)

def bh9_rules(c, W, H, t, S):
    def pCopy(c, ts, b):
        p0, p1 = vis(t, b(0)), vis(t, b(1))
        cx, cy = 960, 470
        wa = p0 * (1 - p1)
        orbit(c, cx, cy, 300, CYAN, 0.45 * wa, tilt=0.42, dash=True, t=t)
        wx, wy = opos(cx, cy, 300, t * 0.7, tilt=0.42)
        white_dwarf(c, wx, wy, 13, wa)
        bh_dark(c, cx, cy, 70, t, p0, ring=1.0)
        C(c, "A COPY OF GAIA BH21", cx, 140, p0, ts, size=36, dot=GOLD)
        CY(c, "≈10 SUNS OF MASS · NO PARTNER · ALONE", cx, 820, p1, ts, size=34)
    def pSize(c, ts, b):
        p0, p1 = vis(t, b(0)), vis(t, b(1))
        cx, cy = 960, 420
        bh_dark(c, cx, cy, 170, t, p0, ring=1.0)
        y = 700
        line(c, cx - 170, y, cx + 170, y, CYAN, 4, p0); line(c, cx - 170, y - 20, cx - 170, y + 20, CYAN, 4, p0); line(c, cx + 170, y - 20, cx + 170, y + 20, CYAN, 4, p0)
        T(c, "≈60 KM ACROSS", cx, y - 50 if False else y + 60, 46, ts, CYAN, p0, maxw=700)
        C(c, "EVENT HORIZON: THE POINT OF NO RETURN", cx, 140, p0, ts, size=32, dot=ROSE)
        rect(c, 300, 880, 1320, 14, "#2a3040", p1)
        for k in range(12): rect(c, 320 + k * 110, 885, 50, 4, "#e8ecf2", 0.6 * p1)
        q = ((t - b(1)) / 6.0) % 1 if t > b(1) else 0
        car(c, lerp(cx - 170, cx + 170, q), 878, 30, p1)
        CY(c, "UNDER AN HOUR BY CAR", cx, 970, p1, ts, size=32)
    def pSuck(c, ts, b):
        equal_pull(c, ts, t, vis(t, b(0)))
        C(c, "NASA: SWAP THE SUN FOR A BLACK HOLE → PLANETS STAY IN THEIR ORBITS", 960, 940, vis(t, b(1)), ts, size=26)
        pr = vis(t, b(2))
        if pr > 0:
            c.drawCircle(1400, 520, 90, paint(ROSE, pr, stroke=5, dash=([12, 9], t * 10)))
            CY(c, "DANGER: ONLY UP CLOSE", 1400, 300, pr, ts, size=32)
    def pMany(c, ts, b):
        p0, p1 = vis(t, b(0)), vis(t, b(1))
        galaxy(c, 960, 520, 700, t, p0)
        rng = random.Random(4)
        for k in range(90):
            fx, fy = rng.uniform(-0.9, 0.9), rng.uniform(-0.9, 0.9)
            if fx * fx + fy * fy > 0.8: continue
            x, y = gal_xy(960, 520, 700, fx, fy)
            circle(c, x, y, 5, "#000000", p0 * vis(t, b(0) + k * 0.02)); c.drawCircle(x, y, 7, paint(GOLD, 0.5 * p0 * vis(t, b(0) + k * 0.02), stroke=1.5))
        C(c, "≈100 MILLION BLACK HOLES IN OUR GALAXY (ESTIMATE)", 960, 130, p0, ts, size=32, dot=GOLD)
        sx, sy = gal_xy(960, 520, 700, 0.42, 0.35)
        circle(c, sx, sy, 9, GOLD2, p1); c.drawCircle(sx, sy, 60, paint(ROSE, p1, stroke=3, dash=([10, 8], t * 10)))
        CY(c, "NEAREST LONE ONE: MAYBE ≈80 LY (ESTIMATE)", 960, 880, p1, ts, size=32)
        C(c, "NOT FOUND YET", 960, 980, vis(t, b(2)), ts, size=30, dot=ROSE)
    P = {"copy": pCopy, "size": pSize, "suck": pSuck, "many": pMany}
    order = [("copy", 0, lb(S, (0, 0.05), (0, 0.55))), ("size", S.ls(1), lb(S, (1, 0.0), (1, 0.6))),
             ("suck", S.ls(2), lb(S, (2, 0.0), (2, 0.6), 3)), ("many", S.ls(4), lb(S, (4, 0.0), 5, (5, 0.7)))]
    run(c, W, H, t, S, P, order)

# ------------------------------------------------------------------ bh9_ly
def bh9_ly(c, W, H, t, S):
    def pRuler(c, ts, b):
        p0, p1 = vis(t, b(0)), vis(t, b(1))
        q = ease(prog(t, b(0) + 0.3, 2.5))
        y = 560; xa, xb = 180, 1720
        line(c, xa, y, xb, y, "#3a4a5a", 4, p0)
        star_ball(c, xa, y, 26, "#ffd27a", p0); planet(c, xa + 40, y - 30, 7, "#5aa9ff", p0)
        T(c, "SUN + EARTH", xa + 40, y + 70, 28, ts, GOLD2, p0, w=800, fam="Inter", maxw=300)
        bx = lerp(xb + 600, xb, eout(prog(t, b(0) + 0.2, 2.0)))
        bh_dark(c, bx, y, 34, t, p0)
        T(c, "1 LIGHT-YEAR", 950, y - 80, 70, ts, "#ffffff", p0, maxw=900)
        CY(c, "≈63,000 × THE EARTH–SUN DISTANCE", 950, 760, p1, ts, size=34)
        if t > b(2):
            qq = ((t - b(2)) / 4.0) % 1
            lx = lerp(xa, xb, qq)
            circle(c, lx, y, 14, GOLD2, 0.9, blur=4); line(c, max(xa, lx - 160), y, lx, y, GOLD2, 4, 0.6)
        C(c, "LIGHT TAKES A WHOLE YEAR TO CROSS IT", 950, 880, vis(t, b(2)), ts, size=30, dot=GOLD)
    def pPull(c, ts, b):
        p0, p1 = vis(t, b(0)), vis(t, b(1))
        ex, ey = 960, 520
        star_ball(c, 300, ey, 60, "#ffd27a", p0)
        geo_planet(c, ex, ey, 70, t, p0)
        arrowp(c, ex - 90, ey, ex - 470, ey, GOLD, 16, p0)
        T(c, "SUN'S PULL", ex - 280, ey - 70, 34, ts, GOLD, p0, w=800, fam="Inter", maxw=380)
        circle(c, ex + 120, ey, 4, ROSE, p1)
        line(c, ex + 100, ey, ex + 130, ey, ROSE, 4, p1)
        bh_dark(c, 1700, ey, 30, t, p1)
        T(c, "BLACK HOLE'S PULL", ex + 330, ey - 70, 34, ts, ROSE, p1, w=800, fam="Inter", maxw=420)
        CY(c, "≈2.5 BILLIONTHS OF THE SUN'S PULL", 960, 800, vis(t, b(1) + 0.4), ts, size=36)
        C(c, "OUR ROUGH MATH", 960, 910, vis(t, b(1) + 0.6), ts, size=26, dot=CYAN)
    def pScholz(c, ts, b):
        p0, p1, p2 = vis(t, b(0)), vis(t, b(1)), vis(t, b(2))
        cx, cy = 760, 520
        oort(c, cx, cy, 460, p0, t=t)
        star_ball(c, cx, cy, 10, "#ffd27a", p0)
        T(c, "OORT CLOUD", cx, cy - 330, 30, ts, "#bfe0ff", p0, w=800, fam="Inter", maxw=400)
        q = prog(t, b(0) + 0.3, 9.0)
        rx, ry = lerp(1700, -100, q), lerp(140, 420, q)
        c.drawPath(poly([(1700, 140), (rx, ry)], close=False), paint(RED_D, 0.5 * p0, stroke=3, dash=([10, 8], 0)))
        star_ball(c, rx, ry, 18, "#ff6a4a", p0, 1.2)
        CY(c, "SCHOLZ'S STAR · ≈70,000 YEARS AGO", 760, 950, p0, ts, size=32)
        C(c, "PASSED ≈0.8 LY FROM THE SUN", 760, 860 if ts == 1 else 820, p1, ts, size=28, dot=RED_D)
        # inset: early humans
        if p2 > 0:
            x0, y0, w, h = 1340, 600, 520, 380
            with Layer(c, p2):
                rrect(c, x0, y0, w, h, 22, "#0d1a3a", 1.0)
                c.save(); c.clipRect(skia.Rect.MakeXYWH(x0, y0, w, h))
                rng = random.Random(9)
                for _ in range(60): circle(c, x0 + rng.uniform(0, w), y0 + rng.uniform(0, h * 0.6), rng.uniform(0.8, 2.2), "#ffffff", rng.uniform(0.3, 0.9))
                hills(c, VW, y0 + h - 70, 18, "#0b0d14", 3, H=y0 + h + 10)
                campfire(c, x0 + w / 2, y0 + h - 70, 26, t)
                person(c, x0 + w / 2 - 90, y0 + h - 70, 110, "#05060a", look_up=1.0)
                person(c, x0 + w / 2 + 90, y0 + h - 70, 95, "#05060a", look_up=1.0, arm_up=0.8)
                c.restore()
                rrect(c, x0, y0, w, h, 22, GOLD, 0.5, stroke=3)
            C(c, "NOBODY WOULD HAVE NOTICED", x0 + w / 2 - 40, y0 - 44, p2, ts, size=32, dot=GREEN)
    def pLens(c, ts, b):
        p0, p1, p2 = vis(t, b(0)), vis(t, b(1)), vis(t, b(2))
        box = (120, 120, 1080, 960)
        lx = lerp(260, 940, prog(t, b(1), 10.0)); ly = 540
        with Layer(c, p0):
            lens_stars(c, lx, ly, 160 * vis(t, b(1)), box, seed=21, n=900, ring=0.6, dark_r=40)
            rrect(c, box[0], box[1], box[2] - box[0], box[3] - box[1], 20, CYAN, 0.5, stroke=3)
        C(c, "YOU STILL COULDN'T SEE IT", 600, 1010, p0 * (1 - p1), ts, size=30, dot=ROSE)
        C(c, "ITS GRAVITY BENDS STARLIGHT LIKE A LENS", 600, 1010, p1, ts, size=28, dot=GOLD)
        # light curve
        gx0, gy0, gw, gh = 1180, 300, 640, 420
        pc = p2
        line(c, gx0, gy0 + gh, gx0 + gw, gy0 + gh, "#8090a0", 3, pc); line(c, gx0, gy0, gx0, gy0 + gh, "#8090a0", 3, pc)
        T(c, "BRIGHTNESS", gx0 + 10, gy0 - 30, 22, ts, DIM, pc, w=700, fam="Inter", maxw=300, align="l")
        T(c, "TIME", gx0 + gw - 40, gy0 + gh + 34, 22, ts, DIM, pc, w=700, fam="Inter", maxw=200)
        q = prog(t, b(2), 4.0)
        pth = skia.Path(); m = 80
        for j in range(int(m * q) + 1):
            f = j / m; u = (f - 0.5) * 6
            mu = (u * u + 2 + 0.3) / (math.sqrt(u * u + 0.3) * math.sqrt(u * u + 4.3))
            x, y = gx0 + f * gw, gy0 + gh - 40 - (mu - 1) * 150
            (pth.moveTo if j == 0 else pth.lineTo)(x, y)
        c.drawPath(pth, paint(GOLD, pc, stroke=5))
        CY(c, "HUBBLE, 2022 · ≈5,000 LY AWAY", 1500, 820, vis(t, b(2) + 0.3), ts, size=30)
        C(c, "THE STAR BRIGHTENED FOR 270 DAYS", 1500, 920, vis(t, b(3)), ts, size=28, dot=GOLD)
    P = {"ruler": pRuler, "pull": pPull, "scholz": pScholz, "lens": pLens}
    order = [("ruler", 0, lb(S, 0, 1, (1, 0.6))), ("pull", S.ls(2), lb(S, (2, 0.0), (2, 0.45))),
             ("scholz", S.ls(3), lb(S, 3, (3, 0.5), (4, 0.6))), ("lens", S.ls(5), lb(S, 5, (6, 0.0), (6, 0.45), (6, 0.85)))]
    run(c, W, H, t, S, P, order, gauge=lambda tt: ("650 LY", 650 * KM_LY) if tt < 1.4 else ("1 LIGHT-YEAR", lerp(650, 1, ease(prog(tt, 1.4, 1.5))) * KM_LY))

def geo_planet(c, x, y, R, t, a=1.0, ice=0.0, day=1.0):
    earth(c, x, y, R, rot=t * 6, day=day, ice=ice, a=a, sun_dir=-1)

# ------------------------------------------------------------------ bh9_oort  (line 0 = like & subscribe: keep y > 780 clear)
def bh9_oort(c, W, H, t, S):
    def pCloud(c, ts, b):
        p0 = vis(t, 0.1); p1 = vis(t, b(1))
        cx, cy = 820, 430
        oort(c, cx, cy, 520, p0, t=t)
        star_ball(c, cx, cy, 12, "#ffd27a", p0)
        T(c, "THE OORT CLOUD", cx, cy - 380, 36, ts, "#bfe0ff", p0, w=800, fam="Inter", maxw=600)
        q = ease(prog(t, b(1), 6.0))
        bx, by = lerp(1820, 1330, q), lerp(160, 360, q)
        bh_dark(c, bx, by, 30, t, p1)
        C(c, "STEP 2: INTO THE CLOUD", 820, 760, p1, ts, size=30, dot=GOLD)
        T(c, "1 AU = EARTH–SUN DISTANCE", 1560, 640, 30, ts, DIM, p1, w=700, fam="Inter", maxw=560)
    def pSpeed(c, ts, b):
        p0, p1 = vis(t, b(0)), vis(t, b(1))
        xa, xb, y = 200, 1720, 560
        line(c, xa, y, xb, y, "#3a4a5a", 6, p0)
        for k in range(11):
            x = lerp(xa, xb, k / 10)
            line(c, x, y - 18, x, y + 18, CYAN, 3, p0)
            if k % 2 == 0: T(c, "0" if k == 0 else f"{k},000", x, y + 60, 30, ts if ts == 1 else 1.3, DIM, p0, w=700, fam="Inter", maxw=160)
        T(c, "YEARS →", xa + 20, y - 60, 30, 1, DIM, p0, w=700, fam="Inter", maxw=200, align="l")
        q = prog(t, b(0), max(0.5, (b(2) - b(0))))
        bh_dark(c, lerp(xa, xb, q), y - 120, 38, t, p0)
        T(c, "1 LIGHT-YEAR", 960, 300, 60, ts, "#ffffff", p0, maxw=900)
        C(c, "STARS NEAR US: TENS OF KM/S", 960, 820, p0, ts, size=30, dot=CYAN)
        CY(c, "AT 30 KM/S: ≈10,000 YEARS (ROUGH MATH)", 960, 930, p1, ts, size=32)
    def pComets(c, ts, b):
        p0, p1 = vis(t, b(0)), vis(t, b(1))
        cx, cy = 760, 520
        q = prog(t, b(0) - 0.5, 14.0)
        bx, by = lerp(1500, 600, q), lerp(140, 950, q) * 0 + lerp(150, 900, q)
        def push(x, y):
            dx, dy = x - bx, y - by; d2 = dx * dx + dy * dy + 900
            k = 9000 * p1 / d2 * 60
            return x - dx * min(k, 0.6), y - dy * min(k, 0.6)
        oort(c, cx, cy, 520, p0, t=t, push=push)
        star_ball(c, cx, cy, 12, "#ffd27a", p0)
        bh_dark(c, bx, by, 32, t, p0)
        for k, (ang, outw) in enumerate([(0.3, True), (1.2, False), (2.4, True), (3.7, False), (4.4, False)]):
            pk = vis(t, b(1) + 0.4 * k)
            sx, sy = bx + math.cos(ang) * 90, by + math.sin(ang) * 90
            if outw: arrowp(c, sx, sy, sx + math.cos(ang) * 220, sy + math.sin(ang) * 220, ROSE, 5, pk)
            else: arrowp(c, sx, sy, lerp(sx, cx, 0.55), lerp(sy, cy, 0.55), CYAN, 5, pk)
        C(c, "BILLIONS, MAYBE TRILLIONS OF ICY BODIES (NASA)", 960, 110, p0, ts, size=28, dot="#bfe0ff")
        C(c, "FLUNG OUT", 1650, 820, vis(t, b(1)), ts, size=30, dot=ROSE)
        C(c, "NUDGED TOWARD THE SUN", 1580, 920, vis(t, b(1) + 0.4), ts, size=30, dot=CYAN)
    def pGliese(c, ts, b):
        p0, p1 = vis(t, b(0)), vis(t, b(1))
        cx, cy = 820, 540
        oort(c, cx, cy, 500, p0, t=t)
        star_ball(c, cx, cy, 12, "#ffd27a", p0)
        q = prog(t, b(0), 12.0)
        gx, gy = lerp(1800, -100, q), cy - 300 + 60 * math.sin(q * 3)
        star_ball(c, gx, gy, 24, "#ffb066", p0)
        T(c, "GLIESE 710", gx, gy - 60, 30, ts, "#ffb066", p0, w=800, fam="Inter", maxw=300)
        for k in range(5):
            pk = vis(t, b(1) + 0.5 * k)
            sx, sy = gx + (k - 2) * 90, gy + 60
            if pk > 0:
                qq = ((t - b(1) - 0.5 * k) / 3.0) % 1
                hx, hy = lerp(sx, cx, qq), lerp(sy, cy, qq)
                line(c, hx, hy, hx + (sx - cx) * 0.18, hy + (sy - cy) * 0.18, "#bfe8ff", 5, 0.7 * pk)
                circle(c, hx, hy, 8, "#ffffff", pk)
        CY(c, "IN ≈1.3 MILLION YEARS", 820, 900, p0, ts, size=34)
        C(c, "GAIA: ≈16,000 AU FROM THE SUN · COMET SHOWER POSSIBLE", 820, 1000, p1, ts, size=26, dot=CYAN)
    def pDark(c, ts, b):
        p0, p1 = vis(t, b(0)), vis(t, b(1))
        oort(c, 820, 520, 520, 0.6 * p0, t=t)
        bh_dark(c, 1100, 420, 50, t, p0, ring=0.6)
        T(c, "10 SUNS OF MASS", 1100, 270, 50, ts, GOLD, p0, maxw=800)
        CY(c, "STILL INVISIBLE", 1100, 600, p1, ts, size=40)
    P = {"cloud": pCloud, "speed": pSpeed, "comets": pComets, "gliese": pGliese, "dark": pDark}
    order = [("cloud", 0, lb(S, 0, 1)), ("speed", S.ls(2), lb(S, (2, 0.0), (2, 0.4), 3)), ("comets", S.ls(3), lb(S, (3, 0.0), (3, 0.6))),
             ("gliese", S.ls(4), lb(S, (4, 0.0), (4, 0.6))), ("dark", S.ls(5), lb(S, (5, 0.0), (5, 0.6)))]
    run(c, W, H, t, S, P, order, gauge=lambda tt: ("THOUSANDS OF AU", 5000 * KM_AU))

# ------------------------------------------------------------------ bh9_nep
PLAN = [(5.2, "#e0b98a", 13, "JUPITER"), (9.5, "#e8d49a", 11, "SATURN"), (19.2, "#9fe0e8", 9, "URANUS"), (30.1, "#6a8cff", 9, "NEPTUNE")]
def bh9_nep(c, W, H, t, S):
    sx, sy, AU = 420, 540, 11.5
    def outer(p, t, stretch=0.0, bhx=None):
        for ai, colr, s, nm in PLAN:
            st = stretch if ai > 15 else 0.0
            orbit(c, sx, sy, ai * AU, "#6a7f98", 0.6 * p, tilt=0.42, ecc=0.5 * st, rot=-18 * st)
            th = t * 2.0 / ai ** 1.5 + ai
            px, py = opos(sx, sy, ai * AU, th, tilt=0.42, ecc=0.5 * st, rot=-18 * st)
            planet(c, px, py, s, colr, p)
        star_ball(c, sx, sy, 16, "#ffd27a", p)
    def pOuter(c, ts, b):
        p0, p1 = vis(t, b(0)), vis(t, b(1))
        outer(p0, t)
        bx = sx + 100 * AU
        bh_dark(c, bx, sy, 36, t, p0)
        line(c, sx, sy + 120, bx, sy + 120, CYAN, 3, p0)
        T(c, "≈100 AU", (sx + bx) / 2, sy + 160, 34, ts, CYAN, p0, maxw=400)
        T(c, "NEPTUNE ≈30 AU", sx + 30.1 * AU, sy - 210, 26, ts, "#9fb8ff", p0, w=800, fam="Inter", maxw=360)
        nx, ny = sx + 30.1 * AU, sy
        if p1 > 0:
            planet(c, nx, ny, 12, "#6a8cff", p1)
            arrowp(c, nx - 20, ny, nx - 190, ny, GOLD, 10, p1); arrowp(c, nx + 20, ny, nx + 190, ny, ROSE, 10, p1)
            T(c, "SUN", nx - 110, ny - 50, 26, ts, GOLD, p1, w=800, fam="Inter", maxw=200)
            T(c, "BLACK HOLE", nx + 120, ny - 50, 26, ts, ROSE, p1, w=800, fam="Inter", maxw=260)
        CY(c, "PULL ON NEPTUNE: ROUGHLY EQUAL (ROUGH MATH)", 960, 940, p1, ts, size=30)
    def pStretch(c, ts, b):
        p0 = vis(t, b(0)); q = ease(prog(t, b(0), 4.0))
        outer(p0, t, stretch=q)
        bh_dark(c, sx + 100 * AU, sy - 60 * q, 36, t, p0)
        C(c, "NEPTUNE & URANUS: ORBITS STRETCHED AND TILTED", 960, 940, vis(t, b(1)), ts, size=28, dot=ROSE)
    def pKaib(c, ts, b):
        p0, p1 = vis(t, b(0)), vis(t, b(1))
        cx, cy = 620, 520
        for k in range(9):
            orbit(c, cx, cy, 230, CYAN, 0.25 * p0, tilt=0.6, ecc=0.03 * (k - 4), rot=k * 3 - 12, w=2)
        star_ball(c, cx, cy, 30, "#ffd27a", p0)
        q = prog(t, b(0), 8.0)
        star_ball(c, lerp(-60, 1300, q), 160, 16, "#ffe0a0", p0)
        CY(c, "KAIB & RAYMOND, 2024", 620, 130, p0, ts, size=34)
        C(c, "PASSING STARS → EARTH'S PAST ORBIT HARDER TO RECONSTRUCT", 960, 860, p0, ts, size=26, dot=CYAN)
        C(c, "BEYOND ≈50 MILLION YEARS AGO", 960, 960, vis(t, b(0) + 0.8), ts, size=26, dot=CYAN)
        # comparison bars
        x0 = 1150
        for k, (lab, frac, colr) in enumerate([("THEIR STARS: THOUSANDS OF AU", 1.0, DIM), ("OURS: ≈100 AU · 10 SUNS", 0.05, ROSE)]):
            pk = vis(t, b(1) + 0.4 * k)
            y = 360 + k * 170
            T(c, lab, x0, y - 45, 28, ts, colr, pk, w=800, fam="Inter", maxw=700, align="l")
            rect(c, x0, y, 640 * max(frac, 0.03) * pk, 34, colr, pk)
    P = {"outer": pOuter, "stretch": pStretch, "kaib": pKaib}
    order = [("outer", 0, lb(S, 0, (1, 0.1))), ("stretch", S.ls(2), lb(S, (2, 0.0), (2, 0.5))), ("kaib", S.ls(3), lb(S, (3, 0.0), 4))]
    run(c, W, H, t, S, P, order, gauge=lambda tt: ("≈100 AU", 100 * KM_AU))

# ------------------------------------------------------------------ bh9_inner
INNER = [(0.39, "#b9a58f", 6), (0.72, "#f0d39a", 9), (1.0, "#5aa9ff", 10), (1.52, "#e0704a", 8)]
def bh9_inner(c, W, H, t, S):
    sx, sy, AU = 640, 540, 175.0
    def system(p, t):
        rng = random.Random(3)
        for _ in range(240):
            r = rng.uniform(2.2, 3.2) * AU; th = rng.uniform(0, 6.283) + t * 0.03
            x, y = opos(sx, sy, r, th, tilt=0.42)
            circle(c, x, y, rng.uniform(1, 2.4), "#a8a090", 0.5 * p)
        for ai, colr, s in INNER:
            orbit(c, sx, sy, ai * AU, "#6a7f98", 0.6 * p, tilt=0.42)
            px, py = opos(sx, sy, ai * AU, t * 0.6 / ai ** 1.5 + ai * 3, tilt=0.42)
            planet(c, px, py, s, colr, p)
        star_ball(c, sx, sy, 34, "#ffd27a", p)
    def pBelt(c, ts, b):
        p0, p1 = vis(t, b(0)), vis(t, b(1))
        system(p0, t)
        bx = sx + 3.2 * AU
        bh_dark(c, bx, sy + 20, 30, t, p0)
        C(c, "THE ASTEROID BELT", sx, 900, p0, ts, size=28, dot="#a8a090")
        ex, ey = opos(sx, sy, AU, t * 0.6 + 3, tilt=0.42)
        if p1 > 0:
            arrowp(c, ex, ey, lerp(ex, sx, 0.55), lerp(ey, sy, 0.55), GOLD, 7, p1)
            arrowp(c, ex, ey, lerp(ex, bx, 0.3), lerp(ey, sy + 20, 0.3), ROSE, 7, p1)
        CY(c, "PULLS ON EARTH AS HARD AS THE SUN (ROUGH MATH)", 960, 1000, p1, ts, size=28)
        T(c, "TWO MASTERS", 1480, 300, 60, ts, "#ffffff", vis(t, b(2)), maxw=700)
        T(c, "ONE IS 10× HEAVIER", 1480, 380, 34, ts, ROSE, vis(t, b(2) + 0.4), w=800, fam="Inter", maxw=700)
    def pFates(c, ts, b):
        labs = [("STRETCHED", ROSE), ("FLUNG OUT", GOLD), ("CAPTURED", CYAN)]
        for k, (lab, colr) in enumerate(labs):
            pk = vis(t, b(k + 1))
            x0 = 120 + k * 590; y0 = 250; w, h = 500, 540
            if pk <= 0: continue
            with Layer(c, pk):
                rrect(c, x0, y0, w, h, 24, "#07080f", 0.92); rrect(c, x0, y0, w, h, 24, colr, 0.6, stroke=3)
                cx, cy = x0 + w / 2, y0 + h / 2 - 20
                tt = t - b(k + 1)
                if k == 0:
                    star_ball(c, cx - 110, cy, 18, "#ffd27a")
                    orbit(c, cx - 110, cy, 170, colr, 0.7, tilt=0.55, ecc=0.7, dash=True, t=t)
                    planet(c, *opos(cx - 110, cy, 170, tt * 1.3, tilt=0.55, ecc=0.7), 9, "#5aa9ff")
                elif k == 1:
                    star_ball(c, cx - 140, cy + 100, 18, "#ffd27a")
                    q = clamp((tt % 4.0) / 3.2)
                    pth = skia.Path(); pth.moveTo(cx - 140 + 60, cy + 100)
                    for j in range(30):
                        f = j / 29; pth.lineTo(cx - 80 + f * 300, cy + 100 - f * f * 300)
                    c.drawPath(pth, paint(colr, 0.6, stroke=3, dash=([10, 8], 0)))
                    planet(c, cx - 80 + q * 300, cy + 100 - q * q * 300, 9, "#5aa9ff")
                else:
                    bh_dark(c, cx, cy, 20, t)
                    orbit(c, cx, cy, 120, colr, 0.7, tilt=0.6, dash=True, t=t)
                    planet(c, *opos(cx, cy, 120, tt * 1.4, tilt=0.6), 9, "#5aa9ff")
                    star_ball(c, cx + 180, cy - 190, 12, "#ffd27a", 0.7)
                T(c, lab, cx, y0 + h - 70, 44, ts, colr, 1.0, maxw=w - 40)
        C(c, "IT DEPENDS ON THE EXACT PATH", 960, 120, vis(t, b(0)), ts, size=32, dot="#ffffff")
    def pSky(c, ts, b):
        p0, p1 = vis(t, b(0)), vis(t, b(1))
        box = (120, 100, 1800, 860)
        lx, ly = lerp(1150, 780, prog(t, b(0), 18.0)), 420
        with Layer(c, p0):
            lens_stars(c, lx, ly, 170, box, seed=33, n=1300, ring=p1, dark_r=40)
            hills(c, VW, 860, 30, "#05060a", 7, H=870)
            human_fig(c, 1500, 840, 110, "#0e1018", 1.0)
            rrect(c, box[0], box[1], box[2] - box[0], box[3] - box[1], 20, CYAN, 0.45, stroke=3)
        C(c, "NOT A BLACK BALL: A PATCH WHERE STARS LOOK WRONG", 960, 960, p0, ts, size=28, dot=GOLD)
        CY(c, "STARLIGHT BENT INTO ARCS AND RINGS", 960, 1040 if ts == 1 else 1050, p1, ts, size=28)
    def pTide(c, ts, b):
        p0, p1 = vis(t, b(0)), vis(t, b(1))
        T(c, "TIDES ON EARTH", 960, 160, 70, ts, "#ffffff", p0, maxw=1200)
        for k, (lab, frac, colr) in enumerate([("THE SUN'S TIDE", 1.0, GOLD), ("BLACK HOLE AT ≈3 AU", 0.37, ROSE)]):
            pk = vis(t, b(0) + 0.3 + 0.5 * k)
            y = 360 + k * 220
            T(c, lab, 300, y - 55, 34, ts, colr, pk, w=800, fam="Inter", maxw=900, align="l")
            rect(c, 300, y, 1300 * frac * eout(pk), 70, colr, pk)
            # wave on the bar
            pth = skia.Path(); x1 = 300 + 1300 * frac * eout(pk)
            for j in range(60):
                xx = lerp(300, x1, j / 59); yy = y - 10 + 8 * math.sin(xx / 30 + t * 3)
                (pth.moveTo if j == 0 else pth.lineTo)(xx, yy)
            c.drawPath(pth, paint("#ffffff", 0.5 * pk, stroke=3))
        CY(c, "≈ A THIRD (ROUGH MATH)", 960, 860, p1, ts, size=36)
        C(c, "THE ORBITS GET YOU, NOT THE OCEANS", 960, 970, vis(t, b(2)), ts, size=30, dot=ROSE)
    P = {"belt": pBelt, "fates": pFates, "sky": pSky, "tide": pTide}
    order = [("belt", 0, lb(S, 0, (1, 0.15), (1, 0.7))), ("fates", S.ls(2), lb(S, (2, 0.0), (2, 0.2), (2, 0.45), (2, 0.72))),
             ("sky", S.ls(3), lb(S, (3, 0.0), (3, 0.6))), ("tide", S.ls(4), lb(S, (4, 0.0), (4, 0.4), (4, 0.75)))]
    run(c, W, H, t, S, P, order, gauge=lambda tt: ("≈3 AU", 3 * KM_AU))

# ------------------------------------------------------------------ bh9_fall
def bh9_fall(c, W, H, t, S):
    def pStretch(c, ts, b):
        p0, p1 = vis(t, b(0)), vis(t, b(1))
        box = (0, 0, VW, VH)
        lens_stars(c, 960, 860, 260, box, seed=41, n=1300, ring=0.8, dark_r=120, a=p0)
        q = ease(prog(t, b(1), 6.0))
        fx, fy = 960, lerp(380, 560, q)
        human_fig(c, fx, fy + 80, 170, "#e8ecf2", p0, sy=lerp(1.0, 2.0, q), sx=lerp(1.0, 0.55, q))
        if p1 > 0:
            arrowp(c, fx + 140, fy - 120, fx + 140, fy - 60, CYAN, 6, p1)
            arrowp(c, fx + 140, fy + 30, fx + 140, fy + 190, ROSE, 10, p1)
            T(c, "HEAD", fx + 250, fy - 90, 26, ts, CYAN, p1, w=800, fam="Inter", maxw=200)
            T(c, "FEET", fx + 250, fy + 110, 26, ts, ROSE, p1, w=800, fam="Inter", maxw=200)
        CY(c, "SPAGHETTIFICATION (A REAL TERM)", 960, 120 if ts == 1 else 150, vis(t, b(2)), ts, size=34)
    def pNum(c, ts, b):
        p0, p1 = vis(t, b(0)), vis(t, b(1))
        cx, cy = 640, 540
        c.drawCircle(cx, cy, 380, paint(ROSE, 0.15 * p0)); c.drawCircle(cx, cy, 380, paint(ROSE, 0.8 * p0, stroke=4, dash=([14, 10], t * 10)))
        bh_dark(c, cx, cy, 23, t, p0, ring=1.0)
        T(c, "≈1,000 KM", cx, cy - 420, 40, ts, ROSE, p0, maxw=600)
        T(c, "HORIZON: 60 KM", cx, cy + 70, 26, ts, GOLD2, p0, w=800, fam="Inter", maxw=400)
        human_fig(c, cx + 380, cy + 40, 60, "#e8ecf2", p0, sy=1.6, sx=0.7)
        CY(c, "HEAD-TO-FEET: HUNDREDS OF g", 1450, 420, p1, ts, size=34)
        C(c, "OUR ROUGH MATH", 1450, 530, p1, ts, size=26, dot=CYAN)
        C(c, "STRETCHED APART LONG BEFORE THE HORIZON", 1400, 760, vis(t, b(2)), ts, size=28, dot=ROSE)
    def pGiant(c, ts, b):
        p0, p1 = vis(t, b(0)), vis(t, b(1))
        bh_dark(c, 330, 540, 40, t, p0)
        T(c, "SMALL: HARSH EDGE", 330, 760, 34, ts, ROSE, p0, w=800, fam="Inter", maxw=520)
        bh_disk(c, 1220, 520, 150, t, p0)
        T(c, "GIANT: GENTLE EDGE", 1220, 860, 40, ts, GOLD, p0, w=800, fam="Inter", maxw=800)
        C(c, "OUR GALAXY'S CENTRE: ≈4 MILLION SUNS", 760, 110, p0, ts, size=32, dot=GOLD)
        CY(c, "CROSS IN ONE PIECE… NEVER COME BACK", 960, 990, p1, ts, size=32)
    P = {"stretch": pStretch, "num": pNum, "giant": pGiant}
    order = [("stretch", 0, lb(S, 0, (1, 0.05), (1, 0.6))), ("num", S.ls(2), lb(S, (2, 0.0), (2, 0.3), (2, 0.7))),
             ("giant", S.ls(3), lb(S, (3, 0.0), (3, 0.7)))]
    run(c, W, H, t, S, P, order, gauge=lambda tt: ("≈1,000 KM", 1000))

# ------------------------------------------------------------------ bh9_twist
def bh9_twist(c, W, H, t, S):
    sx, sy = 520, 560
    def pKbo(c, ts, b):
        p0, p1, p2 = vis(t, b(0)), vis(t, b(1)), vis(t, b(2))
        T(c, "THE TWIST", 960, 110, 70, ts, GOLD, p0 * (1 - p1), maxw=900)
        orbit(c, sx, sy, 60, "#6a8cff", 0.8 * p0, tilt=0.5)
        star_ball(c, sx, sy, 10, "#ffd27a", p0)
        T(c, "NEPTUNE", sx, sy + 60, 22, ts, "#9fb8ff", p0, w=700, fam="Inter", maxw=200)
        for k in range(6):
            pk = vis(t, b(1) + 0.15 * k)
            orbit(c, sx + 260, sy, 330 + 25 * k, "#bfe0ff", 0.7 * pk, tilt=0.35, rot=8 + 5 * (k - 3), ecc=0.75)
        C(c, "ICY WORLDS WITH LINED-UP ORBITS", 1300, 900, vis(t, b(1)), ts, size=28, dot="#bfe0ff")
        if p2 > 0:
            orbit(c, sx - 100, sy, 900, GOLD, 0.8 * p2, tilt=0.3, rot=-172, ecc=0.4, dash=True, t=t)
            px, py = opos(sx - 100, sy, 900, 3.6, tilt=0.3, rot=-172, ecc=0.4)
            circle(c, px, py, 30, GOLD, p2, stroke=4); T(c, "?", px, py, 44, 1, GOLD, p2, maxw=60, shadow=0)
            CY(c, "PLANET NINE? (BATYGIN & BROWN, 2016)", 1300, 1000, p2, ts, size=28)
    def pPbh(c, ts, b):
        p0, p1, p2 = vis(t, b(0)), vis(t, b(1)), vis(t, b(2))
        C(c, "NOBODY HAS FOUND IT", 960, 110, p0, ts, size=32, dot=ROSE)
        q = ease(prog(t, b(1), 1.2))
        T(c, "?", 600, 500, 300 * (1 - q) + 1, ts, GOLD, p0 * (1 - q), maxw=400)
        bh_dark(c, 600, 500, 110 * q, t, q)
        C(c, "SCHOLTZ & UNWIN, 2020: A TINY BLACK HOLE?", 960, 880, p1, ts, size=28, dot=GOLD)
        if p2 > 0:
            grapefruit(c, 1300, 500, 110, p2)
            T(c, "≈ SAME SIZE", 950, 500, 40, ts, "#ffffff", p2, w=800, fam="Inter", maxw=300)
            CY(c, "SEVERAL EARTH MASSES → GRAPEFRUIT-SIZED HORIZON", 960, 990, vis(t, b(3)), ts, size=28)
    def pHonest(c, ts, b):
        p0 = vis(t, b(0))
        kv(c, ts, "A LONG SHOT", [("PLANET NINE: NOT FOUND", vis(t, b(0) + 0.4)), ("TINY PRIMORDIAL BLACK HOLES: NEVER CONFIRMED", vis(t, b(1)))],
           760, 220, p0, ROSE, w=1300, size=28)
        telescope_dome(c, 1560, 760, 110, vis(t, b(2)))
        C(c, "RUBIN OBSERVATORY: SEARCHING NOW", 1500, 900, vis(t, b(2)), ts, size=28, dot=CYAN)
    def pHome(c, ts, b):
        p0, p1 = vis(t, b(0)), vis(t, b(1))
        cx, cy = 960, 560
        for ai, colr, s, nm in PLAN:
            orbit(c, cx, cy, ai * 9, "#6a7f98", 0.6 * p0, tilt=0.42)
        star_ball(c, cx, cy, 12, "#ffd27a", p0)
        orbit(c, cx, cy, 760, GOLD, 0.7 * p0, tilt=0.42, dash=True, t=t)
        bx, by = opos(cx, cy, 760, t * 0.08 + 0.5, tilt=0.42)
        bh_dark(c, bx, by, 18, t, p0, ring=1.0)
        T(c, "NOT 650 LIGHT-YEARS AWAY…", 960, 160, 64, ts, "#ffffff", p0, maxw=1500)
        CY(c, "…ORBITING OUR OWN SUN?", 960, 920, p1, ts, size=40)
    P = {"kbo": pKbo, "pbh": pPbh, "honest": pHonest, "home": pHome}
    order = [("kbo", 0, lb(S, 0, (1, 0.0), (1, 0.6))), ("pbh", S.ls(2), lb(S, (2, 0.0), (2, 0.35), 3, (3, 0.5))),
             ("honest", S.ls(4), lb(S, (4, 0.0), (4, 0.4), (4, 0.7))), ("home", S.ls(5), lb(S, (5, 0.0), (5, 0.55)))]
    run(c, W, H, t, S, P, order)

# ------------------------------------------------------------------ bh9_sun (short_b9_sunbh, "frost" look)
def bh9_sun(c, W, H, t, S):
    mode = S.opts.get("mode", "hook")
    def pA(c, ts, b):
        ex, ey = 1500, 540
        if mode == "hook":
            star_ball(c, 600, 540, 230 + 8 * math.sin(t * 2), "#ffcf5a", 1.0, 1.0)
            geo_planet(c, ex, ey, 80, t)
            T(c, "?", 600, 540, 260, ts, INK, vis(t, 0.6), maxw=300, shadow=0)
        elif mode == "size":
            q = ease(prog(t, 0.2, 1.6))
            r = lerp(230, 1, q)
            star_ball(c, 600, 540, r, "#ffcf5a", 1 - q * 0.9)
            bh_dark(c, 600, 540, lerp(0, 22, q), t, q, ring=1.0)
            if q > 0.6:
                c.drawCircle(600, 540, 60, paint(ICE, vis(t, 1.6), stroke=3, dash=([8, 7], t * 10)))
            geo_planet(c, ex, ey, 80, t)
            C(c, "SAME MASS", 1150, 260, vis(t, 0.5), ts, size=34, dot=GOLD)
            C(c, "≈6 KM ACROSS", 600, 760, vis(t, 1.6), ts, size=36, dot=ICE)
        elif mode == "delay":
            bh_dark(c, 260, 540, 22, t, 1.0, ring=1.0)
            q = prog(t, 0.2, S.dur - 0.6)
            fx = lerp(300, ex - 90, q)
            c.drawRect(skia.Rect.MakeLTRB(fx, 380, ex - 90, 700), paint(shader=lin(fx, 0, ex, 0, [(0, "#ffe7a0", 0.0), (0.2, "#ffe7a0", 0.25), (1, "#ffe7a0", 0.35)])))
            line(c, fx, 380, fx, 700, "#ffffff", 3, 0.6)
            geo_planet(c, ex, ey, 90, t, day=1.0)
            mins = 8 * q + 20 / 60 * q
            T(c, f"{int(mins)}:{int((mins % 1) * 60):02d}", 960, 220, 90, ts, ICE, 1.0, maxw=500)
            C(c, "LAST SUNLIGHT STILL ON ITS WAY", 900, 860, vis(t, 0.8), ts, size=30, dot=GOLD)
        elif mode == "orbit":
            cx, cy = 960, 540
            orbit(c, cx, cy, 620, ICE, 0.7, tilt=0.4, dash=True, t=t, w=4)
            bh_dark(c, cx, cy, 28, t, 1.0, ring=1.0)
            px, py = opos(cx, cy, 620, t * 0.45 + 0.3, tilt=0.4)
            circle(c, px, py, 95, ICE, 0.12, blur=20)
            geo_planet(c, px, py, 70, t, day=0.25)
            C(c, "STILL ONE YEAR PER ORBIT", 960, 880, vis(t, 1.0), ts, size=32, dot=ICE)
        elif mode == "nosuck":
            c.save(); c.translate(960, 560); c.scale(1.25, 1.25); c.translate(-960, -560)
            equal_pull(c, ts, t, 1.0, gap=470, look="fr")
            c.restore()
        elif mode == "cold":
            q = ease(prog(t, 0.3, S.dur - 0.5))
            geo_planet(c, 760, 540, 230, t, ice=q, day=0.35)
            thermometer(c, 1420, 760, 420, lerp(15, -25, q), label=False, size=1.6)
            C(c, "NO SUNLIGHT → SLOWLY FREEZING", 1120, 150, vis(t, 0.5), ts, size=30, dot=ICE)
        elif mode == "cant":
            p1, p2 = vis(t, S.lt(0, 0.25)), vis(t, S.lt(0, 0.7))
            for k in range(20):
                x = 170 + (k % 5) * 150; y = 330 + (k // 5) * 120
                star_ball(c, x, y, 42, "#ffcf5a", vis(t, S.lt(0, 0.25) + 0.04 * k) if k else 1.0, 0.4)
            c.drawCircle(170, 330, 62, paint(GOLD, 1.0, stroke=5))
            T(c, "≈20 SUNS NEEDED", 470, 860, 50, ts, ICE, p1, maxw=900)
            white_dwarf(c, 1450, 460, 40, p2)
            T(c, "OURS → WHITE DWARF", 1450, 650, 50, ts, "#ffffff", p2, maxw=900)
            C(c, "NASA", 1450, 820, p2, ts, size=30, dot=ICE)
    run(c, W, H, t, S, {"a": pA}, [("a", 0, Bt([0]))], look="fr")

SCENES = {k: v for k, v in globals().items() if k.startswith("bh9_") and callable(v)}
