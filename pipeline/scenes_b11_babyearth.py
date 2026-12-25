"""Batch 11 scenes: What If You Visited Earth 4 Billion Years Ago? (+ teaser, "Moon twice as close" and Baja Shorts).

Look "deep time": the long-form's backgrounds cool as the trip goes on, from MAGMA (black-red with an ember glow) through
BASALT dusk to PRIMORDIAL TEAL. Accents: MAGMA orange for heat, ZIRCON rose for the crystals / evidence, TEAL for water,
ICE-BLUE for "model / debated / rough math". Motif: the GEOLOGIC CLOCK (a ring running 4.5 billion years ago -> today, with a
zircon-rose needle at the current stop, HUD top right in every stop chapter) and the code-drawn ZIRCON crystal (a pink
tetragonal prism with growth zoning). Maps and today's globes use real Natural Earth coastlines.
short_b11_closemoon has its own silver-night "close" look; short_b11_baja a sun-baked "baja" desert look.
Long-form scenes draw on a virtual 1920x1080 stage (Stage; in Shorts it is scaled into the 0.255H..0.58H band with ts=1.75);
the two standalone Shorts draw natively in a 1080x680 box from 0.225H (PStage).
"""
from common2 import *
import scenes_b3_kit as kit
import scenes_b10_quasimoon as Q
import geo

VW, VH = 1920, 1080
MAGMA = "#ff6a2b"; EMBER = "#ffb067"; ZIRC = "#ff8fc8"; ZIRC_D = "#b8467e"; ZIRC_L = "#ffd3ea"; TEAL = "#3fd6b8"
ICE = "#9fd8ff"; BONE = "#f3e6d0"; INK = "#0b1030"; BASALT = "#2a2326"; BASALT_L = "#4a3d3d"; MOONC = "#d9d4cc"
SILVER = "#cfe0ff"; NIGHT_T, NIGHT_B = "#050b1e", "#122247"; SAND = "#e8b66a"; SAND_D = "#b9783c"; SEA_B = "#1d6fa8"
PAL = dict(accent=ZIRC, chip="#2a0f14", title2=EMBER)
PAL_CL = dict(accent=SILVER, chip="#0e1a3a", title2=SILVER)
PAL_BJ = dict(accent=SAND, chip="#3a1f0c", title2=SAND)
CHIPS = {"magma": "#2a0d0d", "dusk": "#241a22", "sea": "#08262a", "close": "#0e1a3a", "baja": "#3a1f0c"}
_LK = ["magma"]
_NATIVE = [False]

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

class PStage:
    """native portrait box for the standalone Shorts: 1080 x 680 starting at 0.225H"""
    def __init__(self, c, S): self.c, self.S = c, S
    def __enter__(self):
        self.c.save(); self.c.translate(0, 0.225 * self.S.H); self.c.scale(self.S.W / 1080, self.S.W / 1080); return 1.0
    def __exit__(self, *e): self.c.restore()

def C(c, s, x, y, p, ts, size=34, maxw=1840, **kw):
    kw.setdefault("bg", CHIPS.get(_LK[0], "#2a0d0d"))
    size *= ts
    def width(sz):
        f = sz * 1.15; return tw(s, f, 700, "Inter") + 2 * f * 0.62 + (f * 0.9 if kw.get("dot") else 0)
    while width(size) > maxw and size > 12: size *= 0.95
    wd = width(size); al = kw.get("align", "c")
    left = x - wd / 2 if al == "c" else (x if al == "l" else x - wd)
    lim = 1050 if _NATIVE[0] else 1890
    x += max(0, 30 - left) - max(0, left + wd - lim)
    chip(c, s, x, y, p, size, **kw)

def CY(c, s, x, y, p, ts, size=34, colr=ZIRC, **kw):
    C(c, s, x, y, p, ts, size=size, bg=colr, fg=INK, a=1, **kw)

def TAG(c, s, x, y, p, ts, size=24, **kw):
    """ice-blue 'model / debated / rough math' tag"""
    C(c, s, x, y, p, ts, size=size, dot=ICE, **kw)

def T(c, s, x, y, size, ts, colr="#ffffff", a=1.0, w=900, maxw=1800, **kw):
    if a <= 0.003: return
    fam = kw.pop("fam", "Inter Display")
    sz = fit(s, maxw * (1.0 if ts == 1 else 1.05), size * ts, w, fam)
    text(c, s, x, y, sz, colr, clamp(a), w=w, fam=fam, shadow=kw.pop("shadow", 10), **kw)

Bt, lb = Q.Bt, Q.lb

# ------------------------------------------------------------------ backgrounds
_BG = {}
def bg_img(W, H, look):
    k = (W, H, look)
    if k not in _BG:
        surf = skia.Surface(W, H); cc = surf.getCanvas(); M = max(W, H)
        if look == "magma":
            fill_bg(cc, W, H, "#0c0405", "#2a0b07")
            cc.drawPaint(paint(shader=rad(W * 0.5, H * 1.05, M * 0.7, [(0, "#ff5a1f", 0.22), (0.5, "#7a1a0a", 0.08), (1, "#000000", 0)])))
            cc.drawPaint(paint(shader=rad(W * 0.88, H * 0.05, M * 0.45, [(0, "#ff8fc8", 0.07), (1, "#000000", 0)])))
        elif look == "dusk":
            fill_bg(cc, W, H, "#0d080e", "#2a1a1c")
            cc.drawPaint(paint(shader=rad(W * 0.15, H * 0.95, M * 0.6, [(0, "#ff6a2b", 0.12), (1, "#000000", 0)])))
            cc.drawPaint(paint(shader=rad(W * 0.85, H * 0.15, M * 0.55, [(0, "#3fd6b8", 0.08), (1, "#000000", 0)])))
        elif look == "sea":
            fill_bg(cc, W, H, "#03100f", "#0a2a2c")
            cc.drawPaint(paint(shader=rad(W * 0.8, H * 0.1, M * 0.6, [(0, "#3fd6b8", 0.14), (1, "#000000", 0)])))
            cc.drawPaint(paint(shader=rad(W * 0.1, H * 0.95, M * 0.5, [(0, "#ff8fc8", 0.08), (1, "#000000", 0)])))
        elif look == "close":
            fill_bg(cc, W, H, NIGHT_T, NIGHT_B)
            cc.drawPaint(paint(shader=rad(W * 0.5, H * 0.3, M * 0.6, [(0, "#9fb8ff", 0.12), (1, "#000000", 0)])))
        else:  # baja
            fill_bg(cc, W, H, "#1a0d06", "#3a1d0c")
            cc.drawPaint(paint(shader=rad(W * 0.75, H * 0.15, M * 0.6, [(0, "#ffb067", 0.16), (1, "#000000", 0)])))
            cc.drawPaint(paint(shader=rad(W * 0.1, H * 0.9, M * 0.5, [(0, "#1d6fa8", 0.12), (1, "#000000", 0)])))
        _BG[k] = surf.makeImageSnapshot()
    return _BG[k]

def bg(c, W, H, t, S, look=None, star_a=0.7):
    look = look or _LK[0]
    c.drawImage(bg_img(W, H, look), 0, 0)
    stars(c, W, H, t, star_a * (0.5 if look in ("baja", "dusk") else 1.0), seed={"magma": 111, "dusk": 112, "sea": 113, "close": 114}.get(look, 115), drift=(-1.0, 0))

# ------------------------------------------------------------------ props
def zircon(c, x, y, s, ang=0.0, a=1.0, glow=0.6, zoning=True, colr=ZIRC):
    """code-drawn zircon: an elongated tetragonal prism with pyramid tips and oscillatory growth zoning."""
    if a <= 0 or s <= 0: return
    with Layer(c, a):
        c.save(); c.translate(x, y); c.rotate(ang)
        if glow: circle(c, 0, 0, s * 1.9, colr, 0.16 * glow, blur=s * 0.6)
        out = [(0, -1.75), (0.55, -1.0), (0.55, 1.0), (0, 1.75), (-0.55, 1.0), (-0.55, -1.0)]
        P = lambda pts, k=1.0: poly([(px * s * k, py * s * k) for px, py in pts])
        dark = mix(colr, "#3a0a20", 0.45); lite = mix(colr, "#ffffff", 0.5)
        c.drawPath(P(out), paint(colr, 0.92))
        c.drawPath(P([(0, -1.75), (0.55, -1.0), (0.1, -0.9), (0, -1.75)]), paint(lite, 0.75))
        c.drawPath(P([(0.1, -0.9), (0.55, -1.0), (0.55, 1.0), (0.1, 0.9)]), paint(dark, 0.55))
        c.drawPath(P([(0.1, 0.9), (0.55, 1.0), (0, 1.75)]), paint(dark, 0.8))
        c.drawPath(P([(-0.55, -1.0), (0, -1.75), (0.1, -0.9), (0.1, 0.9), (0, 1.75), (-0.55, 1.0)]), paint(lite, 0.18))
        if zoning:
            for k in (0.78, 0.58, 0.4):
                c.drawPath(P(out, k), paint(mix(colr, "#ffffff", 0.65), 0.35, stroke=max(1, s * 0.025)))
        c.drawPath(P(out), paint(mix(colr, "#ffffff", 0.7), 0.9, stroke=max(1.5, s * 0.04)))
        line(c, -0.3 * s, -0.8 * s, -0.3 * s, 0.3 * s, "#ffffff", max(1.5, s * 0.06), 0.45)
        c.restore()

_PB = {}
def blobs(seed, n, lat=70, rmin=6, rmax=16):
    k = (seed, n, lat, rmin, rmax)
    if k not in _PB:
        rng = random.Random(seed)
        _PB[k] = [(rng.uniform(-180, 180), rng.uniform(-lat, lat), rng.uniform(rmin, rmax)) for _ in range(n)]
    return _PB[k]

def pearth(c, x, y, R, t, mode="magma", rot=None, a=1.0, glow=1.0, tilt=14, light=-1):
    """baby Earth: magma (glowing with dark floes), crust (dark with lava cracks and first water), ocean (teal waterworld with
    small islands), patch (ocean with granite land in some places and grey stagnant-lid areas)."""
    if a <= 0 or R <= 1: return
    rot = t * 12 if rot is None else rot
    with Layer(c, a):
        gc = {"magma": MAGMA, "crust": "#ff8a4a", "ocean": TEAL, "patch": TEAL}[mode]
        circle(c, x, y, R * 1.12, gc, 0.28 * glow, blur=R * 0.1)
        c.save(); pth = skia.Path(); pth.addCircle(x, y, R); c.clipPath(pth, doAntiAlias=True)
        if mode == "magma":
            c.drawCircle(x, y, R, paint(shader=rad(x, y, R, [(0, "#ffd27a", 1), (0.55, "#ff6a2b", 1), (1, "#a8250c", 1)])))
            for lon, lat, r in blobs(5, 46, 75, 5, 13):
                X, Y, Z = core_proj(lon, lat, rot, tilt)
                if Z > -0.1: circle(c, x + X * R, y - Y * R, R * math.radians(r) * (0.5 + 0.5 * max(Z, 0)), "#3a120c", 0.85)
        elif mode == "crust":
            circle(c, x, y, R, "#2e2426")
            for lon, lat, r in blobs(8, 26, 70, 4, 10):
                X, Y, Z = core_proj(lon, lat, rot, tilt)
                if Z > -0.1: circle(c, x + X * R, y - Y * R, R * math.radians(r) * (0.5 + 0.5 * max(Z, 0)), "#1d4a4c", 0.9)
            for lon, lat, r in blobs(9, 34, 70, 2, 4):
                X, Y, Z = core_proj(lon, lat, rot, tilt)
                if Z > 0: circle(c, x + X * R, y - Y * R, R * math.radians(r) * 0.5 * Z, "#ff7a2b", 0.85)
        else:
            c.drawCircle(x, y, R, paint(shader=rad(x - R * 0.2, y - R * 0.2, R * 1.2, [(0, "#1f8f8a", 1), (1, "#06343a", 1)])))
            isl = blobs(12, 18, 60, 3, 8) if mode == "ocean" else blobs(13, 30, 65, 5, 12)
            for j, (lon, lat, r) in enumerate(isl):
                X, Y, Z = core_proj(lon, lat, rot, tilt)
                if Z > -0.1:
                    cc = "#5b4a44" if mode == "ocean" else (ZIRC if j % 3 == 0 else ("#8a8f99" if j % 3 == 1 else "#5b4a44"))
                    circle(c, x + X * R, y - Y * R, R * math.radians(r) * (0.5 + 0.5 * max(Z, 0)), cc, 0.9)
            for lon, lat, r in blobs(14, 22, 60, 5, 12):
                X, Y, Z = core_proj(lon, lat, rot * 1.3 + 30, tilt)
                if Z > 0: circle(c, x + X * R, y - Y * R, R * math.radians(r) * 0.5 * Z, "#e8f0f0", 0.25)
        lx = x + light * R * 0.5
        c.drawCircle(x, y, R, paint(shader=rad(lx, y - R * 0.35, R * 2.0, [(0, "#ffffff", 0.16), (0.5, "#000000", 0.0), (1, "#000000", 0.55)])))
        x0 = x + light * R; x1 = x - light * R
        c.drawCircle(x, y, R, paint(shader=lin(x0, y, x1, y, [(0, "#000000", 0), (0.5, "#000000", 0), (0.66, "#05030a", 0.7 if mode != "magma" else 0.35), (1, "#05030a", 0.85 if mode != "magma" else 0.5)])))
        c.restore()
        circle(c, x, y, R, mix(gc, "#ffffff", 0.3), 0.4 * glow, stroke=max(1.5, R * 0.012))

def core_proj(lon, lat, rot, tilt=12):
    from core import _proj
    return _proj(lon, lat, rot, tilt)

def theia(c, x, y, R, a=1.0, light=1):
    if a <= 0: return
    with Layer(c, a):
        circle(c, x, y, R, "#7a6a62")
        rng = random.Random(21)
        for _ in range(9):
            an = rng.random() * 6.28; d = rng.random() ** 0.7 * R * 0.7
            circle(c, x + math.cos(an) * d, y + math.sin(an) * d, R * rng.uniform(0.08, 0.2), "#5a4c46")
        c.drawCircle(x, y, R, paint(shader=rad(x + light * R * 0.45, y - R * 0.4, R * 1.7, [(0, "#ffffff", 0.2), (1, "#000000", 0.6)])))

def bigmoon(c, x, y, R, a=1.0, lit=1.0, glow=1.0):
    if a <= 0: return
    with Layer(c, a):
        circle(c, x, y, R * 1.35, "#ffe7d0", 0.08 * glow, blur=R * 0.3)
        circle(c, x, y, R, mix("#3a3436", MOONC, lit))
        rng = random.Random(31)
        for _ in range(14):
            an = rng.random() * 6.28; d = rng.random() ** 0.7 * R * 0.78; cr = R * rng.uniform(0.05, 0.16)
            circle(c, x + math.cos(an) * d, y + math.sin(an) * d, cr, mix("#2a2628", "#b9b2aa", lit), 0.9)
        for k in range(4):
            an = rng.random() * 6.28; d = rng.random() * R * 0.5
            circle(c, x + math.cos(an) * d, y + math.sin(an) * d, R * rng.uniform(0.2, 0.32), "#8f8780", 0.35)
        c.drawCircle(x, y, R, paint(shader=rad(x - R * 0.35, y - R * 0.4, R * 1.6, [(0, "#ffffff", 0.16), (1, "#000000", 0.45)])))

def geoclock(c, x, y, r, age, a=1.0, ts=1.0, label=True, sub="BILLION YRS AGO"):
    """motif: geologic clock. Top = 4.54 billion years ago (Earth forms); clockwise to TODAY just before the top."""
    if a <= 0: return
    with Layer(c, a):
        circle(c, x, y, r * 1.12, "#0a0507", 0.8)
        c.drawCircle(x, y, r * 1.12, paint("#ffffff", 0.18, stroke=max(1.5, r * 0.02)))
        def ang(g): return math.radians(-90 + (4.54 - g) / 4.54 * 340)
        n = 40; g1 = clamp(age, 0, 4.54)
        for k in range(n):
            ga = 4.54 - (4.54 - g1) * k / n; gb = 4.54 - (4.54 - g1) * (k + 1) / n
            if gb > ga - 1e-6 and k > 0: break
            q = (4.54 - ga) / 4.54
            pth = skia.Path(); a0 = math.degrees(ang(ga)); a1 = math.degrees(ang(gb))
            pth.addArc(skia.Rect.MakeLTRB(x - r * 0.92, y - r * 0.92, x + r * 0.92, y + r * 0.92), a0, a1 - a0 + 0.3)
            c.drawPath(pth, paint(mix(MAGMA, TEAL, q), 0.95, stroke=r * 0.13, cap="butt"))
        for k in range(10):
            g = 4.5 - k * 0.5; an = ang(g)
            L = r * (0.16 if k % 2 == 0 else 0.09)
            line(c, x + math.cos(an) * r * 1.04, y + math.sin(an) * r * 1.04, x + math.cos(an) * (r * 1.04 - L), y + math.sin(an) * (r * 1.04 - L), "#ffffff", max(1.5, r * 0.025), 0.6)
        an = ang(g1)
        line(c, x, y, x + math.cos(an) * r * 0.86, y + math.sin(an) * r * 0.86, "#ffffff", max(2, r * 0.045))
        circle(c, x + math.cos(an) * r * 0.92, y + math.sin(an) * r * 0.92, r * 0.09, ZIRC)
        circle(c, x, y, r * 0.06, "#ffffff")
        if label:
            s = "TODAY" if g1 < 0.005 else (f"{g1:.2f}".rstrip("0").rstrip(".") if g1 < 1 else f"{g1:.1f}")
            rrect(c, x - r * 0.52, y + r * 0.12, r * 1.04, r * 0.62, r * 0.12, "#0a0507", 0.85)
            T(c, s, x, y + r * 0.34, r * 0.3, 1, "#ffffff", 1, maxw=r * 0.95, shadow=0)
            if g1 >= 0.005: T(c, sub, x, y + r * 0.6, r * 0.09, 1, "#ffd9c4", 0.9, w=700, fam="Inter", maxw=r * 0.95, shadow=0)

def hud(c, ts, age, a=1.0):
    if ts != 1 or a <= 0: return
    geoclock(c, 1810, 112, 62, age, a, label=False)
    s = "TODAY" if age < 0.005 else "≈" + f"{age:.1f}" + " BILLION YRS AGO"
    with Layer(c, a): C(c, s, 1810, 220, 1, 1, size=20, dot=ZIRC, align="c")

def capsule_tm(c, x, y, s, t, a=1.0):
    """generic time-machine pod: rounded capsule with a glowing clock window"""
    if a <= 0: return
    with Layer(c, a):
        rrect(c, x - s, y - s * 0.55, s * 2, s * 1.1, s * 0.55, "#d7dbe3")
        rrect(c, x - s, y - s * 0.55, s * 2, s * 1.1, s * 0.55, "#ffffff", 0.6, stroke=max(1.5, s * 0.04))
        geoclock(c, x, y, s * 0.36, 4.5 - (t * 0.5) % 4.5, label=False)
        for k in range(3): circle(c, x - s * 1.08 - k * s * 0.22, y, s * 0.08 * (1 - k * 0.25), EMBER, 0.7 - k * 0.2)

def astro(c, x, y, h, **kw): Q.astro(c, x, y, h, **kw)

def steam(c, x, y, t, s, a=1.0, seed=1, n=6):
    rng = random.Random(seed)
    for i in range(n):
        q = (rng.random() + t * 0.12) % 1
        r = s * (0.3 + q * 0.9)
        circle(c, x + math.sin(q * 5 + i) * s * 0.5 * q + rng.uniform(-s, s) * 0.4, y - q * s * 3.2, r, "#e8dccf", a * 0.22 * (1 - q), blur=r * 0.5)

def scape(c, t, moonR=0.0, moonXY=(1350, 330), sun=None, magma=0.0, sea=True, sky=("#1b1220", "#5a3a34"), steam_a=1.0, flash=None):
    """Hadean landscape on the 1920x1080 stage: unknown-colour hazy sky, the big Moon, volcanic cones, steaming sea, basalt."""
    c.drawRect(skia.Rect.MakeXYWH(0, 0, VW, 760), paint(shader=lin(0, 0, 0, 760, [(0, sky[0], 1), (1, sky[1], 1)])))
    stars(c, VW, 760, t, 0.35, seed=119, twinkle=False)
    if sun:
        sx, sy, sr, sa = sun
        circle(c, sx, sy, sr * 2.8, "#ffd9a0", 0.12 * sa, blur=sr)
        circle(c, sx, sy, sr, "#fff0d0", sa)
    if moonR > 0: bigmoon(c, moonXY[0], moonXY[1], moonR)
    hills(c, VW, 600, 70, "#2a1c20", 41, H=760)
    for vx, vh in ((340, 170), (1560, 120)):
        c.drawPath(poly([(vx - vh * 1.6, 640), (vx - vh * 0.18, 640 - vh), (vx + vh * 0.18, 640 - vh), (vx + vh * 1.6, 640)]), paint("#231619"))
        if magma > 0: circle(c, vx, 640 - vh, vh * 0.12, MAGMA, 0.7 * magma, blur=6)
        steam(c, vx, 640 - vh - 10, t, vh * 0.22, 0.8 * steam_a, seed=vx)
    if sea:
        c.drawRect(skia.Rect.MakeXYWH(0, 640, VW, 130), paint(shader=lin(0, 640, 0, 770, [(0, "#14524f", 1), (1, "#0b2e30", 1)])))
        for k in range(7):
            yy = 652 + k * 17; ph = t * (0.6 + k * 0.1) + k
            for j in range(9):
                xx = (j * 230 + ph * 60 + k * 70) % (VW + 200) - 100
                line(c, xx, yy, xx + 70, yy, "#7fe0cf", 2, 0.18)
        if moonR > 0:
            line(c, moonXY[0] - 40, 660, moonXY[0] + 40, 660, "#ffe9d6", 5, 0.35)
    gp = poly([(0, 770), (300, 745), (620, 772), (980, 750), (1350, 776), (1700, 752), (1920, 768), (1920, 1080), (0, 1080)])
    c.drawPath(gp, paint(shader=lin(0, 750, 0, 1080, [(0, "#3a2e2f", 1), (1, "#120c0e", 1)])))
    rng = random.Random(44)
    for _ in range(26):
        rx, ry = rng.uniform(0, VW), rng.uniform(800, 1060); rr = rng.uniform(8, 30)
        oval(c, rx, ry, rr * 1.5, rr * 0.6, "#4a3d3d", 0.9); oval(c, rx - rr * 0.3, ry - rr * 0.2, rr * 0.8, rr * 0.25, "#6a5a58", 0.6)
    if magma > 0:
        for k, (x0, y0, x1, y1) in enumerate([(120, 900, 420, 960), (420, 960, 640, 930), (1200, 1000, 1500, 940), (1500, 940, 1800, 990)]):
            line(c, x0, y0, x1, y1, MAGMA, 5, magma * (0.6 + 0.3 * math.sin(t * 3 + k)))
            line(c, x0, y0, x1, y1, EMBER, 14, magma * 0.2, blur=6)
    for x_ in (60, 980, 1860): steam(c, x_, 770, t, 40, 0.9 * steam_a, seed=x_)
    if flash: circle(c, flash[0], flash[1], flash[2], "#fff0d0", flash[3], blur=flash[2] * 0.4)

def meteor(c, x, y, ang, L, a=1.0):
    if a <= 0: return
    dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    c.drawLine(x, y, x - dx * L, y - dy * L, paint(shader=lin(x, y, x - dx * L, y - dy * L, [(0, "#fff0c8", a), (0.3, EMBER, 0.7 * a), (1, MAGMA, 0)]), stroke=7))
    circle(c, x, y, 9, "#fffbe8", a); circle(c, x, y, 22, EMBER, 0.3 * a, blur=8)

def dayclock(c, x, y, r, t, speed=1.0, a=1.0, label=None, ts=1.0, hours=24):
    """24-hour style clock whose hand races round (speed = turns per second)"""
    if a <= 0: return
    with Layer(c, a):
        circle(c, x, y, r, "#0b0709", 0.88); c.drawCircle(x, y, r, paint("#ffffff", 0.75, stroke=r * 0.05))
        for k in range(24):
            an = k / 24 * 2 * math.pi
            L = r * (0.14 if k % 6 == 0 else 0.07)
            line(c, x + math.sin(an) * r * 0.9, y - math.cos(an) * r * 0.9, x + math.sin(an) * (r * 0.9 - L), y - math.cos(an) * (r * 0.9 - L), "#ffffff", r * 0.025, 0.7)
        an = t * speed * 2 * math.pi
        # day / night halves
        p = skia.Path(); p.moveTo(x, y); p.arcTo(skia.Rect.MakeXYWH(x - r * 0.7, y - r * 0.7, r * 1.4, r * 1.4), math.degrees(an) - 90, 180, False); p.close()
        c.drawPath(p, paint("#ffd27a", 0.22))
        line(c, x, y, x + math.sin(an) * r * 0.78, y - math.cos(an) * r * 0.78, ZIRC, r * 0.06)
        circle(c, x + math.sin(an) * r * 0.78, y - math.cos(an) * r * 0.78, r * 0.07, "#ffd27a")
        circle(c, x, y, r * 0.07, "#ffffff")
        if label: T(c, label, x, y + r + 50 * ts, 40, ts, "#ffffff", 1, maxw=r * 3)

def run(c, W, H, t, S, P, order, look=None, hud_age=None):
    _LK[0] = look or S.opts.get("look") or "magma"; _NATIVE[0] = False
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
    ha = hud_age(t) if callable(hud_age) else hud_age
    if ha is not None and not S.P:
        with Stage(c, S) as ts: hud(c, ts, ha, vis(t, 0.2) if not callable(hud_age) else 1.0)
    kit.hook(c, W, H, t, S)

def prun(c, W, H, t, S, draw, look):
    """standalone-Short runner: full-frame look background + one native portrait drawing (mode in opts)"""
    _LK[0] = look
    bg(c, W, H, t, S)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0.215 * H, W, 0.59 * H))
    _NATIVE[0] = True
    with PStage(c, S): draw(c, S.opts.get("mode"))
    _NATIVE[0] = False
    c.restore()
    kit.hook(c, W, H, t, S)

# ------------------------------------------------------------------ title / cards / ends
def motif(c, W, H, t, S, cx, cy, s, look=None):
    u = S.u * s * (1.15 if S.P else 1.0); look = look or _LK[0]
    c.save(); c.translate(cx, cy); c.scale(u, u)
    if look == "close":
        geo.globe(c, -170, 60, 120, rot=-20 + t * 6, tilt=18)
        bigmoon(c, 190, -40, 150)
    elif look == "baja":
        R = 230; rr_ = -167 + 4 * math.sin(t * 0.3); geo.globe(c, 0, 0, R, rot=rr_, tilt=22)
        jx, jy, _ = geo.globe_xy(139, 36, 0, 0, R, rr_, 22)
        bx, by, _ = geo.globe_xy(-112, 27, 0, 0, R, rr_, 22)
        pth = skia.Path(); pth.moveTo(jx, jy); pth.quadTo((jx + bx) / 2, min(jy, by) - 160, bx, by)
        c.drawPath(pth, paint(SAND, 0.9, stroke=6, dash=([16, 10], -t * 30)))
        for px_, py_ in ((jx, jy), (bx, by)): circle(c, px_, py_, 12, MAGMA); circle(c, px_, py_, 12, "#ffffff", 0.9, stroke=3)
    else:
        geoclock(c, 0, 0, 330, 4.54 - (t * 0.6) % 4.54 if look != "magma" else 4.0 + 0.5 * (0.5 + 0.5 * math.cos(t * 0.5)), label=False)
        pearth(c, 0, 0, 175, t, mode="crust")
        zircon(c, 300, 230, 60, ang=18 + 5 * math.sin(t))
    c.restore()

def bg_plain(c, W, H, t, S): bg(c, W, H, t, S)
def be11_title(c, W, H, t, S):
    _LK[0] = "magma"; kit.title(c, W, H, t, S, bg_plain, motif, PAL)
def be11_card(c, W, H, t, S):
    age = S.opts.get("age"); age = 4.4 if age is None else age
    _LK[0] = "magma" if age >= 4.45 else ("dusk" if age >= 4.15 else "sea")
    def cbg(c, W, H, t, S):
        bg(c, W, H, t, S)
        c.save(); c.translate(W / 2, H * 0.5); c.scale(S.u, S.u)
        geoclock(c, 0, 0, 470, lerp(min(4.54, age + 0.3), age, eout(t / 1.2)), 0.22, label=False)
        c.restore()
    kit.card(c, W, H, t, S, cbg, PAL)
def be11_end(c, W, H, t, S):
    _LK[0] = "sea"; kit.end(c, W, H, t, S, bg_plain, motif, PAL)
def be11_endshort(c, W, H, t, S):
    look = S.opts.get("look", "dusk"); _LK[0] = look
    kit.end_short(c, W, H, t, S, lambda c, W, H, t, S: bg(c, W, H, t, S, look=look),
                  lambda c, W, H, t, S, cx, cy, s: motif(c, W, H, t, S, cx, cy, s, look=look),
                  PAL_CL if look == "close" else (PAL_BJ if look == "baja" else PAL))

# ------------------------------------------------------------------ be11_hook
def oz_map(c, cx, cy, width, t, a=1.0, pin=True, ts=1.0, label=True):
    bb = (110, -40, 156, -9)
    rr = geo.map_rect(bb, cx, cy, width=width)
    with Layer(c, a):
        geo.draw_map(c, bb, rr, land="#8a5a3c", sea="#0e2a33", outline="#0b1030", outline_w=2)
        rrect(c, rr[0], rr[1], rr[2], rr[3], 14, "#ffffff", 0.5, stroke=3)
        if pin:
            px, py = geo.lonlat_xy(116.6, -26.1, bb, rr)
            pulse = 0.5 + 0.5 * math.sin(t * 3)
            circle(c, px, py, 26 + 10 * pulse, ZIRC, 0.25); circle(c, px, py, 12, ZIRC); circle(c, px, py, 12, "#ffffff", 0.9, stroke=3)
            if label: C(c, "JACK HILLS", px + 40, py - 50, 1, ts, size=28, dot=ZIRC, align="l", maxw=900)
        return rr

def teaser(c, t, S, which):
    """native portrait panels (1080 x 680) for short_b11_babyearth"""
    L0 = S.lt(0, 0.0)
    if which == "short":
        q = eout(prog(t, 0.2, 2.5))
        dayclock(c, 540, 320, 270, t, speed=lerp(0.05, 1.4, q))
    elif which == "crash":
        crash(c, t, 0.2, 1, dur=max(4.0, S.dur - 0.6), ex=540, ey=360, R=165, labels=False, start=(1060, -40))
    elif which == "day":
        dayclock(c, 290, 330, 230, t, speed=1.1)
        T(c, "1 DAY ≈", 790, 200, 64, 1, "#ffffff", vis(t, L0), maxw=520)
        T(c, "2.5–6 H", 790, 330, 110, 1, EMBER, vis(t, L0 + 0.4), maxw=520)
        TAG(c, "MODELS DISAGREE", 790, 470, vis(t, L0 + 1.0), 1, size=30, maxw=500)
    elif which == "sky":
        c.save(); c.scale(0.5625, 0.5625)
        scape(c, t, moonR=lerp(170, 250, eout(prog(t, L0, 3))), moonXY=(1250, 380), magma=0.5, sea=True)
        astro(c, 480, 860, 190, pose="point", t=t)
        c.restore()
        C(c, "THE MOON: FAR CLOSER", 540, 645, vis(t, L0 + 0.5), 1, size=32, dot=MOONC, maxw=1000)
    elif which == "day18":
        dayclock(c, 290, 330, 230, t, speed=0.25)
        T(c, "1.4 BILLION YRS AGO", 790, 200, 44, 1, "#ffffff", vis(t, L0), maxw=520, w=800)
        T(c, "≈18 H DAY", 790, 320, 96, 1, EMBER, vis(t, L0 + 0.5), maxw=520)
        TAG(c, "ONE STUDY · ROCK LAYERS", 790, 450, vis(t, L0 + 1.0), 1, size=26, maxw=500)
    elif which == "today":
        geo.globe(c, 200, 330, 150, rot=t * 8 - 30, tilt=18)
        bigmoon(c, 930, 330, 60, glow=0.4)
        k = ((t - L0) * 0.9) % 1.0
        line(c, 340, 320, lerp(340, 860, k), 325, "#ff4d4d", 6, 0.9); circle(c, lerp(340, 860, k), 325, 11, "#ff8080", 0.9)
        CY(c, "MOON: +3.8 CM A YEAR", 540, 110, vis(t, L0 + 0.5), 1, size=38, colr=TEAL, maxw=1000)
        C(c, "MEASURED WITH LASERS", 540, 560, vis(t, L0 + 1.2), 1, size=32, dot="#ff4d4d", maxw=1000)

def tease(c, W, H, t, S, look):
    which = (S.opts.get("seq") or [S.opts.get("mode")])[0]
    prun(c, W, H, t, S, lambda c, mode: teaser(c, t, S, which), look)

def be11_hook(c, W, H, t, S):
    if S.opts.get("mode") == "short":
        tease(c, W, H, t, S, "magma"); return
    def pA(c, ts, b):
        zircon(c, 960, 520, 170, ang=12 + 6 * math.sin(t * 0.7), glow=0.8)
        C(c, "THE OLDEST KNOWN PIECES OF EARTH", 960, 110, vis(t, 0.4), ts, size=36, dot=ZIRC)
        C(c, "SMALLER THAN A GRAIN OF SAND", 470, 860, vis(t, b(0)), ts, size=32, dot=ZIRC)
        CY(c, "≈4.4 BILLION YEARS OLD", 1450, 860, vis(t, b(1)), ts, size=38)
        TAG(c, "ILLUSTRATION · ENLARGED", 960, 1010, vis(t, 1.0), ts)
    def pB(c, ts, b):
        oz_map(c, 640, 540, 900, t)
        T(c, "ZIRCONS", 1430, 320, 110, ts, ZIRC, vis(t, b(0)), stroke=8, stroke_col=INK)
        for k in range(5):
            zircon(c, 1180 + k * 120, 560 + (k % 2) * 40, 40 + (k % 3) * 8, ang=k * 23 + t * 6, a=vis(t, b(0) + 0.3 + 0.2 * k), glow=0.3)
        C(c, "TINY TIME CAPSULES", 1430, 800, vis(t, b(1)), ts, size=36, dot=ZIRC)
    def pC(c, ts, b):
        T(c, "A WORLD WITH…", 960, 120, 64, ts, "#ffffff", vis(t, b(0)))
        p1, p2, p3 = vis(t, b(0) + 0.2), vis(t, b(1)), vis(t, b(2))
        with Layer(c, p1):
            bigmoon(c, 330, 470, 190)
            C(c, "A GIANT MOON", 330, 780, 1, ts, size=32, dot=MOONC)
        with Layer(c, p2):
            dayclock(c, 960, 470, 170, t, speed=1.2)
            C(c, "DAYS HOURS LONG", 960, 780, 1, ts, size=32, dot=EMBER)
        with Layer(c, p3):
            circle(c, 1590, 470, 170, "#9fd8ff", 0.15); c.drawCircle(1590, 470, 170, paint(ICE, 0.8, stroke=6))
            T(c, "O₂", 1590, 470, 150, 1, "#ffffff", 1)
            line(c, 1470, 590, 1710, 350, "#ff4d4d", 16)
            C(c, "NO OXYGEN", 1590, 780, 1, ts, size=32, dot="#ff4d4d")
    def pD(c, ts, b):
        pearth(c, 960, 520, 300, t, mode="crust")
        bigmoon(c, 1450, 260, 70)
        astro(c, 560 + 10 * math.sin(t), 380 + 14 * math.sin(t * 0.8), 150, rot=-14, pose="float", t=t)
        T(c, "WHAT IF YOU VISITED?", 960, 960, 100, ts, "#ffffff", vis(t, b(0) + 0.8), stroke=8, stroke_col=INK)
    L = lb(S, 0, (0, 0.55), 1, (1, 0.6), 2, 3)
    run(c, W, H, t, S, {"a": pA, "b": pB, "c": pC, "d": pD},
        [("a", 0, Bt([L(1), L(1) + 0.6])), ("b", S.ls(1), Bt([L(2) + 0.4, L(3)])), ("c", S.ls(2), lb(S, (2, 0.0), (2, 0.25), (2, 0.55))),
         ("d", S.ls(3), lb(S, 3))], look="magma")

# ------------------------------------------------------------------ be11_zircon
def atoms_panel(c, cx, cy, t, t0, ts, a=1.0):
    """uranium (green) atoms turning into lead (grey) inside a crystal: the clock"""
    with Layer(c, a):
        zircon(c, cx, cy, 230, ang=0, glow=0.3, zoning=False, colr=mix(ZIRC, "#ffffff", 0.15))
        rng = random.Random(77); q = clamp((t - t0) / 6.0)
        for k in range(18):
            x = cx + rng.uniform(-90, 90); y = cy + rng.uniform(-260, 260) * 0.95
            flip = rng.random() < q * 0.9
            circle(c, x, y, 18, "#8a8f99" if flip else "#9cff6e")
            circle(c, x, y, 18, "#ffffff", 0.6, stroke=2)
        C(c, "URANIUM", cx + 420, cy - 120, 1, ts, size=32, dot="#9cff6e")
        C(c, "→ LEAD", cx + 420, cy - 20, vis(t, t0 + 1.0), ts, size=32, dot="#8a8f99")
        CY(c, "A NATURAL CLOCK", cx + 420, cy + 120, vis(t, t0 + 2.5), ts, size=36)

def be11_zircon(c, W, H, t, S):
    def p0(c, ts, b):
        zircon(c, 720, 540, 200, ang=10 + 4 * math.sin(t), glow=0.8)
        T(c, "ZIRCON", 1340, 420, 130, ts, ZIRC, vis(t, b(0)), stroke=8, stroke_col=INK)
        C(c, "ZIRCONIUM SILICATE · ZrSiO₄", 1340, 560, vis(t, b(0) + 0.5), ts, size=30, dot=ZIRC)
    def p1(c, ts, b):
        zircon(c, 960, 540, 180, ang=0, glow=0.9)
        items = [("EROSION", 400, 300), ("HEAT", 1520, 300), ("PRESSURE", 960, 930)]
        for k, (s, x, y) in enumerate(items):
            pk = vis(t, b(0) + 0.6 * k)
            C(c, s, x, y, pk, ts, size=40, dot=MAGMA)
            if pk > 0.2: arrow(c, x + (960 - x) * 0.25, y + (540 - y) * 0.25, x + (960 - x) * 0.55, y + (540 - y) * 0.55, MAGMA, 8, pk * 0.8)
        CY(c, "IT SURVIVES", 960, 120, vis(t, b(0) + 2.2), ts, size=40)
    def p2(c, ts, b): atoms_panel(c, 700, 540, t, b(0), ts)
    def p3(c, ts, b):
        oz_map(c, 560, 520, 820, t, ts=ts)
        T(c, "≈4.4 BILLION YEARS", 1380, 300, 80, ts, ZIRC, vis(t, b(0)))
        x0, x1, y = 980, 1820, 560
        pb = vis(t, b(0) + 1.2)
        line(c, x0, y, lerp(x0, x1, eout(pb)), y, "#ffffff", 6, pb)
        for g, lab, col_ in ((4.567, "SOLAR SYSTEM BEGINS", EMBER), (4.4, "JACK HILLS ZIRCON", ZIRC)):
            xx = lerp(x0, x1, (4.6 - g) / 0.3)
            pk = vis(t, b(0) + (1.4 if g > 4.5 else 2.2))
            circle(c, xx, y, 16, col_, pk)
            T(c, lab, xx, y + (-60 if g > 4.5 else 70), 34, ts, col_, pk, w=800, fam="Inter", maxw=520)
        C(c, "ONLY ≈160 MILLION YEARS LATER", 1400, 760, vis(t, b(0) + 3.2), ts, size=34, dot=ZIRC)
    def p4(c, ts, b):
        cx, cy = 700, 540
        zircon(c, cx, cy, 220, glow=0.3, zoning=False)
        c.save(); c.clipPath(poly([(cx, cy - 385), (cx + 121, cy - 220), (cx + 121, cy + 220), (cx, cy + 385), (cx - 121, cy + 220), (cx - 121, cy - 220)]), doAntiAlias=True)
        for i in range(-6, 7):
            for j in range(-14, 15):
                circle(c, cx + i * 22 + (j % 2) * 11, cy + j * 26, 6, "#ffffff", 0.35)
        sy = cy - 380 + ((t - b(0)) * 160) % 760
        line(c, cx - 140, sy, cx + 140, sy, "#9cff6e", 6, 0.9); rect(c, cx - 140, sy - 30, 280, 30, "#9cff6e", 0.15)
        c.restore()
        T(c, "ATOM BY ATOM", 1380, 380, 90, ts, "#ffffff", vis(t, b(0)))
        C(c, "VALLEY ET AL. · 2014", 1380, 520, vis(t, b(0) + 0.6), ts, size=34, dot=ZIRC)
        CY(c, "AGE CONFIRMED", 1380, 650, vis(t, b(0) + 1.6), ts, size=38)
    def p5(c, ts, b):
        zircon(c, 700, 540, 200, glow=0.7)
        dy = 30 * math.sin(t * 2)
        p = skia.Path(); x, y, s = 700, 520 + dy, 60
        p.moveTo(x, y - s * 1.4); p.cubicTo(x + s, y - s * 0.2, x + s * 0.8, y + s, x, y + s); p.cubicTo(x - s * 0.8, y + s, x - s, y - s * 0.2, x, y - s * 1.4)
        c.drawPath(p, paint(TEAL, vis(t, b(0)) * 0.95)); c.drawPath(p, paint("#ffffff", vis(t, b(0)) * 0.7, stroke=4))
        C(c, "COOL ENOUGH FOR LIQUID WATER", 1380, 420, vis(t, b(0) + 0.3), ts, size=34, dot=TEAL)
        T(c, "“TINY TIME CAPSULES”", 1380, 600, 66, ts, ZIRC, vis(t, b(1)), w=800)
        T(c, "— JOHN VALLEY", 1380, 690, 34, ts, "#ffffff", vis(t, b(1) + 0.5), w=600, fam="Inter")
    run(c, W, H, t, S, {"0": p0, "1": p1, "2": p2, "3": p3, "4": p4, "5": p5},
        [("0", 0, lb(S, 0)), ("1", S.ls(1), lb(S, 1)), ("2", S.ls(2), lb(S, 2)), ("3", S.ls(3), lb(S, 3)),
         ("4", S.ls(4), lb(S, 4)), ("5", S.ls(5), lb(S, 5, (5, 0.55)))], look="magma", hud_age=4.4)

# ------------------------------------------------------------------ be11_rules
def be11_rules(c, W, H, t, S):
    def p0(c, ts, b):
        capsule_tm(c, 400, 520, 170, t, vis(t, b(0)))
        astro(c, 960, 690, 300, pose="stand", t=t, a=vis(t, b(0) + 1.2))
        for k in range(5):
            an = -math.pi / 2 + k / 5 * 2 * math.pi
            circle(c, 1520 + math.cos(an) * 140, 520 + math.sin(an) * 140, 34, ZIRC, vis(t, b(0) + 2.0 + 0.2 * k))
            T(c, str(k + 1), 1520 + math.cos(an) * 140, 520 + math.sin(an) * 140, 40, 1, INK, vis(t, b(0) + 2.0 + 0.2 * k))
        for s, x, k in (("A TIME MACHINE", 400, 0), ("A SPACESUIT", 960, 1.2), ("FIVE STOPS", 1520, 2.0)):
            C(c, s, x, 860, vis(t, b(0) + k), ts, size=34, dot=ZIRC)
    def p1(c, ts, b):
        T(c, "ALL OF EARTH'S HISTORY AS ONE DAY", 960, 100, 56, ts, "#ffffff", vis(t, b(0)))
        cx, cy, r = 700, 560, 300
        q = eout(prog(t, b(0) + 0.5, 4.0))
        circle(c, cx, cy, r, "#0b0709", 0.9); c.drawCircle(cx, cy, r, paint("#ffffff", 0.7, stroke=6))
        p = skia.Path(); p.moveTo(cx, cy); p.arcTo(skia.Rect.MakeXYWH(cx - r * 0.92, cy - r * 0.92, r * 1.84, r * 1.84), -90, 359.9 * q, False); p.close()
        c.drawPath(p, paint(shader=skia.GradientShader.MakeSweep(cx, cy, [col(MAGMA), col(EMBER), col(TEAL), col(MAGMA)], [0, 0.4, 0.95, 1.0]), a=0.75))
        for k in range(24):
            an = k / 24 * 2 * math.pi
            line(c, cx + math.sin(an) * r * 0.97, cy - math.cos(an) * r * 0.97, cx + math.sin(an) * r * 0.88, cy - math.cos(an) * r * 0.88, "#ffffff", 3, 0.6)
        T(c, "MIDNIGHT", cx, cy - r - 40, 30, ts, "#ffffff", vis(t, b(0) + 0.3), w=800, fam="Inter")
        # zoom inset at the last seconds
        pz = vis(t, b(0) + 4.0)
        with Layer(c, pz):
            line(c, cx + 10, cy - r + 10, 1200, 330, "#ffffff", 3, 0.6)
            rrect(c, 1200, 260, 620, 420, 24, "#0b0709", 0.92); rrect(c, 1200, 260, 620, 420, 24, "#ffffff", 0.6, stroke=3)
            T(c, "THE LAST MINUTE", 1510, 310, 34, ts, "#ffffff", 1, w=800, fam="Inter", maxw=560)
            x0, x1, y = 1260, 1760, 470
            line(c, x0, y, x1, y, "#ffffff", 8, 0.4)
            xs = lerp(x0, x1, 54 / 60)
            rect(c, xs, y - 30, x1 - xs, 60, ZIRC, 0.95)
            T(c, "HUMANS: LAST ≈6 SECONDS", 1510, 580, 34, ts, ZIRC, 1, w=800, fam="Inter", maxw=580)
        TAG(c, "OUR ROUGH MATH", 700, 960, vis(t, b(0) + 4.4), ts)
    def p2(c, ts, b):
        geoclock(c, 660, 540, 330, lerp(4.54, 4.5, eout(prog(t, b(0), 1.5))))
        T(c, "STOP 1:", 1400, 440, 90, ts, "#ffffff", vis(t, b(0) + 0.3))
        T(c, "JUST AFTER MIDNIGHT", 1400, 560, 60, ts, ZIRC, vis(t, b(0) + 0.6), maxw=760)
    def p3(c, ts, b):
        items = [("ROCKS", BASALT_L), ("CRYSTALS", ZIRC), ("MOON SAMPLES", MOONC), ("COMPUTER MODELS", ICE)]
        for k, (s, colr) in enumerate(items):
            C(c, s, 480 + (k % 2) * 960, 360 + (k // 2) * 200, vis(t, b(0) + 0.5 * k), ts, size=44, dot=colr)
        TAG(c, "WHERE SCIENTISTS ARGUE, YOU'LL SEE THIS TAG", 960, 800, vis(t, b(1)), ts, size=34)
    run(c, W, H, t, S, {"0": p0, "1": p1, "2": p2, "3": p3},
        [("0", 0, lb(S, 0)), ("1", S.ls(1), lb(S, 1)), ("2", S.ls(2), lb(S, 2)), ("3", S.ls(3), lb(S, 3, (3, 0.55)))], look="magma",
        hud_age=lambda t: 4.54)

# ------------------------------------------------------------------ be11_impact
def crash(c, t, t0, ts, dur=7.0, ex=1060, ey=560, R=210, labels=True, start=(1850, 220)):
    """Theia approaches, hits, a debris disk forms and a moonlet gathers."""
    q = (t - t0) / dur
    hit = 0.45
    if q < hit:
        k = eout(q / hit)
        tx = lerp(start[0], ex + R * 0.95, k); ty = lerp(start[1], ey - R * 0.55, k)
        pearth(c, ex, ey, R, t, mode="magma", glow=0.6)
        theia(c, tx, ty, R * 0.53)
        if labels: C(c, "THEIA ≈ MARS-SIZED", 1500, 120, vis(t, t0 + 0.4), ts, size=34, dot="#b9a89e")
    else:
        k = (q - hit) / (1 - hit)
        pearth(c, ex, ey, R * 1.05, t, mode="magma", glow=1.2)
        fl = clamp(1 - k * 3)
        if fl > 0:
            circle(c, ex + R * 0.9, ey - R * 0.5, R * (0.6 + k * 4), "#fff4d0", fl * 0.9, blur=R * 0.3)
        rng = random.Random(5)
        spread = eout(clamp(k * 2.0))
        for j in range(160):
            an = rng.random() * 6.28 + t * (0.6 + rng.random() * 0.3)
            rr = R * (1.25 + rng.random() * 1.1 * spread)
            x = ex + math.cos(an) * rr; y = ey + math.sin(an) * rr * 0.32
            if math.sin(an) < 0 and abs(x - ex) < R * 1.02 and abs(y - ey) < R: continue
            circle(c, x, y, rng.uniform(2, 6), mix(EMBER, "#ffffff", rng.random() * 0.5), 0.8 * spread)
        mk = clamp((k - 0.35) / 0.5)
        if mk > 0: bigmoon(c, ex + R * 2.1, ey - R * 0.25, R * 0.3 * mk, a=mk, lit=0.8)

def be11_impact(c, W, H, t, S):
    def pC(c, ts, b):  # teaser
        crash(c, t, 0.2, ts, dur=max(4.0, S.dur - 0.6), labels=False)
    if S.opts.get("seq"):
        tease(c, W, H, t, S, "magma"); return
    def p0(c, ts, b):
        pearth(c, 1400, 560, 170, t, mode="magma")
        capsule_tm(c, 520 + 20 * math.sin(t * 0.6), 480, 140, t)
        C(c, "PARKED FAR OUT IN SPACE", 520, 760, vis(t, b(0) + 0.5), ts, size=34, dot=EMBER)
    def p1(c, ts, b):
        q = eout(prog(t, b(0), 6.0))
        pearth(c, 1060, 560, 210, t, mode="magma")
        theia(c, lerp(1850, 1500, q), lerp(160, 330, q), 112)
        C(c, "BABY EARTH", 1060, 900, vis(t, b(0)), ts, size=34, dot=MAGMA)
        C(c, "THEIA ≈ MARS-SIZED", 1250, 110, vis(t, b(0) + 1.5), ts, size=34, dot="#b9a89e")
    def p2(c, ts, b):
        q = eout(prog(t, b(0), 7.0))
        pearth(c, 1060, 560, 210, t, mode="magma")
        theia(c, lerp(1500, 1300, q), lerp(330, 420, q), 112)
        CY(c, "GIANT-IMPACT HYPOTHESIS", 540, 300, vis(t, b(0)), ts, size=38, colr=EMBER)
        C(c, "THE LEADING IDEA FOR THE MOON'S ORIGIN", 540, 420, vis(t, b(0) + 0.8), ts, size=28, maxw=900)
        C(c, "NASA: ≈4.5 BILLION YEARS AGO", 540, 820, vis(t, b(1)), ts, size=32, dot=MAGMA, maxw=900)
    def p3(c, ts, b):
        crash(c, t, b(0) - 3.2, ts, dur=7.0, labels=False)
        TAG(c, "ONE SIMULATION: A MOON WITHIN HOURS?", 960, 100, vis(t, b(1)), ts, size=30)
        C(c, "MOLTEN ROCK + VAPOUR INTO ORBIT", 960, 960, vis(t, b(0) + 0.5), ts, size=32, dot=EMBER)
    def p4(c, ts, b):
        z = lerp(1.0, 1.25, eout(prog(t, b(0), 8)))
        pearth(c, 960, 560, 300 * z, t, mode="magma", glow=1.4)
        bigmoon(c, 1600, 300, 60, lit=0.8)
        C(c, "A GLOWING MAGMA OCEAN", 960, 120, vis(t, b(0) + 0.3), ts, size=38, dot=MAGMA)
        T(c, "▶▶  FAST-FORWARD", 1560, 950, 54, ts, EMBER, vis(t, b(1)))
    run(c, W, H, t, S, {"0": p0, "1": p1, "2": p2, "3": p3, "4": p4},
        [("0", 0, lb(S, 0)), ("1", S.ls(1), lb(S, 1)), ("2", S.ls(2), lb(S, 2, (2, 0.6))), ("3", S.ls(3), lb(S, 3, (3, 0.45))),
         ("4", S.ls(4), lb(S, 4, (4, 0.75)))], look="magma", hud_age=4.5)

# ------------------------------------------------------------------ be11_moon
def fingers(c, x, y, n, fw, a=1.0, h=300):
    """n fingers side by side, each fw px wide, fingertips at y"""
    with Layer(c, a):
        for k in range(n):
            xx = x - (n - 1) * fw / 2 + k * fw
            rrect(c, xx - fw * 0.47, y, fw * 0.94, h, fw * 0.47, "#e9b99a")
            rrect(c, xx - fw * 0.3, y + fw * 0.12, fw * 0.6, fw * 0.6, fw * 0.25, "#f6d6c6")
            rrect(c, xx - fw * 0.47, y, fw * 0.94, h, fw * 0.47, "#6a3a2a", 0.6, stroke=3)

def tide_earth(c, x, y, R, t, mx, my, k=1.0, a=1.0, mode="crust", real=False):
    """Earth with an exaggerated ocean bulge toward/away from the Moon at (mx, my)."""
    with Layer(c, a):
        an = math.degrees(math.atan2(my - y, mx - x))
        c.save(); c.translate(x, y); c.rotate(an)
        oval(c, 0, 0, R * (1 + 0.22 * k), R * (1 - 0.04 * k), TEAL, 0.55)
        c.restore()
        if real: geo.globe(c, x, y, R, rot=t * 10, tilt=18)
        else: pearth(c, x, y, R, t, mode=mode, glow=0.4)

def be11_moon(c, W, H, t, S):
    def pSky(c, ts, b):
        scape(c, t, moonR=lerp(150, 230, eout(prog(t, b(0), 3))), moonXY=(1300, 360), magma=0.5, sea=True)
        astro(c, 520, 860, 170, pose="point", t=t)
        if S.P: C(c, "THE MOON: FAR CLOSER", 960, 120, vis(t, b(0) + 0.5), ts, size=34, dot=MOONC)
    def pDay(c, ts, b):
        dayclock(c, 700, 540, 300, t, speed=1.1)
        T(c, "1 DAY ≈", 1400, 380, 80, ts, "#ffffff", vis(t, b(0)))
        T(c, "2.5–6 HOURS", 1400, 510, 100, ts, EMBER, vis(t, b(0) + 0.4))
        TAG(c, "MODELS DISAGREE", 1400, 660, vis(t, b(0) + 1.0), ts, size=30)
    if S.opts.get("seq"):
        tease(c, W, H, t, S, "dusk"); return
    def p0(c, ts, b):
        up = eout(prog(t, b(0) + 1.5, 3.0))
        c.save(); c.translate(0, lerp(-120, 0, up))
        scape(c, t, moonR=0, magma=0.8, sea=False)
        c.restore()
        astro(c, 820, 880 + lerp(-120, 0, up), 170, pose="stand", t=t)
        C(c, "A THIN, DARK CRUST", 960, 110, vis(t, b(0) + 0.6), ts, size=34, dot=BASALT_L)
    def p1(c, ts, b):
        R = lerp(40, 260, eout(prog(t, b(0), 3.5)))
        scape(c, t, moonR=R, moonXY=(1150, 330), magma=0.6, sea=False)
        astro(c, 520, 880, 170, pose="point", t=t)
        TAG(c, "SOME MODELS: >10× CLOSER THAN TODAY", 960, 990, vis(t, b(1)), ts, size=30)
    def p2(c, ts, b):
        T(c, "AT ARM'S LENGTH", 960, 100, 60, ts, "#ffffff", vis(t, b(0)))
        # 1 degree at arm's length = 80 px: little finger ~1 deg, Moon 0.5 deg today, 5 deg at 10x; three fingers ~5 deg
        bigmoon(c, 480, 400, 20, glow=0.5); fingers(c, 480, 450, 1, 80, vis(t, b(0) + 0.4), h=320)
        C(c, "TODAY: ONE FINGERTIP", 480, 860, vis(t, b(0) + 0.4), ts, size=32, dot=MOONC)
        pk = vis(t, b(1))
        bigmoon(c, 1380, 330, 200 * eout(pk), a=pk)
        fingers(c, 1380, 560, 3, 133, vis(t, b(1) + 0.6), h=240)
        C(c, "10× CLOSER: ≈3 FINGERS", 1380, 860, vis(t, b(1) + 0.6), ts, size=32, dot=ZIRC)
        TAG(c, "OUR ROUGH MATH", 1380, 960, vis(t, b(1) + 1.0), ts)
    def p3(c, ts, b): pDay(c, ts, b)
    def p4(c, ts, b):
        ph = (t * 0.45) % 1.0
        sx = lerp(-100, 2020, ph); sy = 620 - math.sin(ph * math.pi) * 480
        day = clamp(math.sin(ph * math.pi) * 2)
        scape(c, t, moonR=160, moonXY=(1500, 300), sun=(sx, sy, 40, 1.0), sky=(mix("#0d0810", "#4a3a4a", day), mix("#2a1a1c", "#8a6a5a", day)), sea=True)
        dayclock(c, 260, 220, 110, t, speed=0.45)
        C(c, "SLEEP 8 HOURS = MISS A SUNRISE OR TWO", 1100, 990, vis(t, b(1)), ts, size=32, dot=EMBER)
    def p5(c, ts, b):
        k = eout(prog(t, b(0), 3))
        mx = lerp(1700, 1350, k)
        tide_earth(c, 680, 540, 230, t, mx, 540, k=lerp(0.2, 1.0, k))
        bigmoon(c, mx, 540, lerp(30, 80, k))
        C(c, "TIDE FORCE GROWS AS 1 / DISTANCE³", 960, 110, vis(t, b(0) + 0.5), ts, size=36, dot=TEAL)
        CY(c, "10× CLOSER ≈ 1,000× STRONGER", 960, 920, vis(t, b(1)), ts, size=36, colr=TEAL)
        TAG(c, "OUR ROUGH MATH · BULGE EXAGGERATED", 960, 1010, vis(t, b(1) + 0.5), ts, size=24)
    def p6(c, ts, b):
        k = eout(prog(t, b(0), 7))
        pearth(c, 620, 540, 220, t, mode="crust", rot=t * lerp(60, 15, k))
        mx = lerp(1150, 1650, k); bigmoon(c, mx, 520, 70)
        arrow(c, mx + 90, 520, mx + 200, 520, ZIRC, 8, vis(t, b(0) + 1.0))
        pth = skia.Path(); pth.addArc(skia.Rect.MakeXYWH(620 - 280, 540 - 280, 560, 560), 200, 120)
        c.drawPath(pth, paint(EMBER, 0.9, stroke=10))
        C(c, "EARTH'S SPIN SLOWS", 620, 900, vis(t, b(0) + 0.5), ts, size=34, dot=EMBER)
        C(c, "THE MOON MOVES OUT", 1500, 760, vis(t, b(0) + 1.2), ts, size=34, dot=ZIRC)
    run(c, W, H, t, S, {"0": p0, "1": p1, "2": p2, "3": p3, "4": p4, "5": p5, "6": p6},
        [("0", 0, lb(S, 0)), ("1", S.ls(1), lb(S, 1, (1, 0.55))), ("2", S.ls(2), lb(S, 2, (2, 0.5))), ("3", S.ls(3), lb(S, 3)),
         ("4", S.ls(4), lb(S, 4, (4, 0.45))), ("5", S.ls(5), lb(S, 5, (5, 0.6))), ("6", S.ls(6), lb(S, 6))], look="dusk", hud_age=4.5)

# ------------------------------------------------------------------ be11_land
def be11_land(c, W, H, t, S):
    def p0(c, ts, b):
        d = eout(prog(t, b(0), 3.0))
        scape(c, t, moonR=120, moonXY=(1420, 260), sun=(380, 200, 34, 0.8), magma=0.3)
        astro(c, 900, lerp(500, 880, d), 180, pose="float" if d < 0.98 else "stand", t=t)
        C(c, "TOUCHDOWN · ≈4.4 BILLION YEARS AGO", 960, 100, vis(t, b(0) + 0.5), ts, size=34, dot=ZIRC)
    def p1(c, ts, b):
        T(c, "THE AIR", 960, 110, 70, ts, "#ffffff", vis(t, b(0)))
        x0, y0, w, h = 260, 360, 1400, 120
        pk = eout(vis(t, b(0) + 0.6))
        rrect(c, x0, y0, w, h, 26, "#ffffff", 0.1)
        rrect(c, x0, y0, w * pk, h, 26, mix(ICE, "#7a8aa0", 0.4), 0.9)
        T(c, "MOSTLY N₂ + CO₂", x0 + w / 2, y0 + h / 2, 52, ts, INK, pk, shadow=0)
        TAG(c, "EXACT MIX STILL DEBATED", 960, 560, vis(t, b(1) - 0.3), ts, size=28)
        p2 = vis(t, b(1))
        rrect(c, x0, 680, w, h, 26, "#ffffff", 0.1 * p2)
        rrect(c, x0, 680, 8, h, 4, "#ff4d4d", p2)
        T(c, "FREE OXYGEN ≈ 0", x0 + w / 2, 740, 52, ts, "#ff4d4d", p2)
        C(c, "KEEP YOUR HELMET ON", 960, 920, vis(t, b(1) + 0.8), ts, size=36, dot="#ff4d4d")
    def p2(c, ts, b):
        geoclock(c, 660, 540, 330, lerp(4.4, 2.4, eout(prog(t, b(0) + 0.3, 2.2))))
        T(c, "BREATHABLE AIR:", 1400, 440, 64, ts, "#ffffff", vis(t, b(0)))
        T(c, "≈2 BILLION YEARS LATER", 1400, 560, 56, ts, TEAL, vis(t, b(0) + 0.6), maxw=760)
    def p3(c, ts, b):
        sun(c, 560, 520, 170, t, glow=1.0)
        C(c, "TODAY'S SUN", 560, 900, vis(t, b(0)), ts, size=34, dot="#ffd166")
        pk = vis(t, b(1) - 0.4)
        with Layer(c, pk):
            sun(c, 1360, 520, 150, t, glow=0.55)
            circle(c, 1360, 520, 260, "#000000", 0.25)
        C(c, "YOUNG SUN: ≈¾ AS BRIGHT", 1360, 900, pk, ts, size=34, dot=EMBER)
    def p4(c, ts, b):
        k = eout(prog(t, b(0), 2.0))
        with Layer(c, 1 - eout(prog(t, b(2), 1.0))):
            circle(c, 620, 520, 230, "#e8f4ff"); circle(c, 620, 520, 230, "#9fd8ff", 0.6, stroke=10)
            T(c, "FROZEN?", 620, 520, 80, 1, INK, k)
        pearth(c, 1300, 520, 230, t, mode="ocean")
        T(c, "?", 1300, 520, 200, 1, "#ffffff", vis(t, b(1)), stroke=10, stroke_col=INK)
        C(c, "THE FAINT YOUNG SUN PARADOX", 960, 110, vis(t, b(1) + 0.3), ts, size=38, dot=ZIRC)
        pg = vis(t, b(2))
        c.drawCircle(1300, 520, 290, paint(EMBER, 0.35 * pg, stroke=40, blur=10))
        TAG(c, "ONE LEADING IDEA: A GREENHOUSE BLANKET", 1060, 920, pg, ts, size=30)
    def p5(c, ts, b):
        cols = [("#2a1a24", "#8a5a44"), ("#0d1f3a", "#6a8aa8"), ("#2a2a30", "#8a8a90"), ("#3a1a0a", "#c08040")]
        k = (t - b(0)) / 1.6; i = int(k) % 4; f = ease(k - int(k))
        a0, b0 = cols[i]; a1, b1 = cols[(i + 1) % 4]
        sk = (mix(a0, a1, f), mix(b0, b1, f))
        scape(c, t, moonR=120, moonXY=(1420, 260), sun=(380, 200, 34, 0.8), sky=sk)
        T(c, "?", 960, 320, 260, ts, "#ffffff", vis(t, b(0)), stroke=12, stroke_col=INK)
        CY(c, "SKY COLOUR: UNKNOWN", 960, 120, vis(t, b(0) + 0.5), ts, size=38, colr=ICE)
    def p6(c, ts, b):
        x = lerp(0, -260, eout(prog(t, b(0), 8)))
        c.save(); c.translate(x, 0); c.scale(1.14, 1.0)
        scape(c, t, moonR=120, moonXY=(1420, 260), sun=(380, 200, 34, 0.8), magma=0.4)
        c.restore()
        for k, (s, xx) in enumerate((("VOLCANIC ROCK", 400), ("STEAMING SHORES", 960), ("A HUGE OCEAN?", 1520))):
            C(c, s, xx, 120, vis(t, b(0) + 0.5 + 0.8 * k), ts, size=32, dot=(BASALT_L, "#e8dccf", TEAL)[k])
    def p7(c, ts, b):
        scape(c, t, moonR=120, moonXY=(1420, 260), sun=(380, 200, 34, 0.8))
        rrect(c, 760, 250, 400, 400, 200, "#0b0709", 0.6)
        c.drawCircle(960, 450, 200, paint("#ffffff", 0.8, stroke=10))
        line(c, 1100, 590, 1220, 710, "#ffffff", 22)
        C(c, "NO LIFE FOUND", 960, 120, vis(t, b(0) + 0.3), ts, size=38, dot=ZIRC)
        T(c, "(YET)", 960, 450, 70, ts, ZIRC, vis(t, b(1)))
    def p8(c, ts, b):  # CTA: calm landscape, nothing in the 0.82H band
        scape(c, t, moonR=130, moonXY=(1300, 280), sun=(420, 210, 34, 0.8), magma=0.3)
        astro(c, 1560, 760, 140, pose="point", t=t)
    run(c, W, H, t, S, {str(k): f for k, f in enumerate([p0, p1, p2, p3, p4, p5, p6, p7, p8])},
        [("0", 0, lb(S, 0)), ("1", S.ls(1), lb(S, 1, (1, 0.5))), ("2", S.ls(2), lb(S, 2)), ("3", S.ls(3), lb(S, 3, (3, 0.55))),
         ("4", S.ls(4), lb(S, 4, (4, 0.3), (4, 0.7))), ("5", S.ls(5), lb(S, 5)), ("6", S.ls(6), lb(S, 6)), ("7", S.ls(7), lb(S, 7, (7, 0.6))),
         ("8", S.ls(8), lb(S, 8))], look="dusk", hud_age=4.4)

# ------------------------------------------------------------------ be11_bomb
def rate_chart(c, x0, y0, w, h, t, ts, spike=1.0, smooth=0.0, a=1.0):
    """impact rate vs time (4.5 -> 3.0 billion years ago). spike: old 'cataclysm' curve; smooth: slowly fading rain."""
    with Layer(c, a):
        rrect(c, x0 - 30, y0 - 30, w + 60, h + 110, 20, "#0b0709", 0.75)
        line(c, x0, y0 + h, x0 + w, y0 + h, "#ffffff", 4, 0.7); line(c, x0, y0, x0, y0 + h, "#ffffff", 4, 0.7)
        for g in (4.5, 4.0, 3.5, 3.0):
            xx = x0 + (4.5 - g) / 1.5 * w
            T(c, f"{g:.1f}", xx, y0 + h + 40, 28, ts, "#ffffff", 0.8, w=700, fam="Inter", shadow=0)
        T(c, "BILLION YEARS AGO", x0 + w / 2, y0 + h + 80, 24, ts, "#ffd9c4", 0.8, w=700, fam="Inter", shadow=0)
        def curve(f, colr, prog_, dash=None):
            pth = skia.Path(); n = 80
            for i in range(int(n * prog_) + 1):
                g = 4.5 - 1.5 * i / n; xx = x0 + i / n * w; yy = y0 + h - f(g) * h
                (pth.moveTo if i == 0 else pth.lineTo)(xx, yy)
            c.drawPath(pth, paint(colr, 0.95, stroke=7, dash=dash))
        if spike > 0: curve(lambda g: 0.12 + 0.75 * math.exp(-((g - 3.9) / 0.08) ** 2) + 0.25 * clamp((g - 4.1) / 0.4), MAGMA, spike, dash=([18, 10], 0))
        if smooth > 0: curve(lambda g: 0.92 * math.exp(-(4.5 - g) / 0.45) + 0.04, TEAL, smooth)

def moon_face(c, x, y, R, t, far=False, a=1.0):
    with Layer(c, a):
        bigmoon(c, x, y, R, glow=0.3)
        if not far:
            for mx, my, mr in ((-0.3, -0.25, 0.28), (0.15, -0.1, 0.22), (0.25, 0.25, 0.18), (-0.1, 0.2, 0.15)):
                circle(c, x + mx * R, y + my * R, mr * R, "#5a5452", 0.75)
        else:
            circle(c, x + 0.0 * R, y + 0.35 * R, 0.5 * R, "#7a7270", 0.45)

def be11_bomb(c, W, H, t, S):
    rng = random.Random(91)
    MET = [(rng.uniform(200, 1900), rng.uniform(0, 3.0), rng.uniform(100, 130)) for _ in range(9)]
    def rain(c, t, b0, a=1.0, n=9):
        for k, (x, off, ang) in enumerate(MET[:n]):
            q = ((t - b0) * 0.45 + off / 3.0) % 1.0
            mx = x - q * 700 * math.cos(math.radians(180 - ang)); my = -50 + q * 820
            meteor(c, mx, my, ang - 180 + 180, 220, a * (1 - q * 0.3))
            if q > 0.94: circle(c, mx, 780, 60, "#fff0d0", a * (1 - (q - 0.94) / 0.06) * 0.8, blur=20)
    def p0(c, ts, b):
        scape(c, t, moonR=110, moonXY=(1500, 250), magma=0.4)
        rain(c, t, b(0))
        astro(c, 700, 880, 160, pose="point", t=t)
        C(c, "LEFTOVERS FROM BUILDING THE PLANETS", 960, 1010, vis(t, b(1)), ts, size=30, dot=EMBER)
    def p1(c, ts, b):
        rate_chart(c, 760, 220, 1000, 560, t, ts, spike=eout(prog(t, b(0), 3)))
        C(c, "THE OLD STORY: A SPIKE ≈3.9?", 760 + 500, 140, vis(t, b(0) + 0.5), ts, size=34, dot=MAGMA)
        moon_face(c, 330, 480, 190, t, a=vis(t, b(1)))
        C(c, "APOLLO MOON ROCKS", 330, 760, vis(t, b(1) + 0.4), ts, size=30, dot=MOONC)
    def p2(c, ts, b):
        moon_face(c, 760, 540, 330, t)
        bx, by = 760 - 0.3 * 330, 540 - 0.25 * 330
        k = (t - b(0)) % 3.0 / 3.0
        circle(c, bx, by, 60 + k * 330, EMBER, 0.6 * (1 - k), stroke=10)
        for sx, sy in ((0.2, 0.15), (0.35, -0.05), (-0.05, 0.35), (0.5, 0.2)):
            circle(c, 760 + sx * 330, 540 + sy * 330, 12, "#ffffff"); circle(c, 760 + sx * 330, 540 + sy * 330, 12, INK, 0.6, stroke=3)
        C(c, "ONE GIANT IMPACT'S SPLASH?", 1450, 380, vis(t, b(0) + 0.5), ts, size=34, dot=EMBER)
        TAG(c, "SAMPLING PROBLEM?", 1450, 520, vis(t, b(1)), ts, size=30)
        TAG(c, "ILLUSTRATION · SITES SCHEMATIC", 760, 960, vis(t, b(0) + 0.5), ts, size=22)
    def p3(c, ts, b):
        moon_face(c, 640, 540, 330, t, far=True)
        px, py = 640, 540 + 0.4 * 330
        pulse = 0.5 + 0.5 * math.sin(t * 3)
        circle(c, px, py, 30 + 12 * pulse, ZIRC, 0.3); circle(c, px, py, 16, ZIRC); circle(c, px, py, 16, "#ffffff", 0.9, stroke=3)
        T(c, "FAR SIDE", 640, 140, 56, ts, "#ffffff", vis(t, b(0)))
        CY(c, "CHANG'E-6 · 2024", 1380, 380, vis(t, b(0) + 0.5), ts, size=38)
        C(c, "FIRST ROCKS FROM THE FAR SIDE", 1380, 500, vis(t, b(0) + 1.0), ts, size=30, dot=ZIRC, maxw=900)
        C(c, "28 IMPACT-MELT ROCKS · JULY 2026", 1380, 660, vis(t, b(1)), ts, size=30, dot=EMBER, maxw=900)
    def p4(c, ts, b):
        x0, x1, y = 200, 1720, 560
        T(c, "AGES OF THE 28 ROCKS", 960, 140, 60, ts, "#ffffff", vis(t, b(0)))
        line(c, x0, y, x1, y, "#ffffff", 6, 0.7)
        for g in (4.5, 4.0, 3.5, 3.0, 2.5, 2.0, 1.5, 1.0):
            xx = lerp(x0, x1, (4.5 - g) / 3.5)
            line(c, xx, y - 14, xx, y + 14, "#ffffff", 4, 0.7)
            T(c, f"{g:.1f}", xx, y + 60, 30, ts, "#ffffff", 0.8, w=700, fam="Inter", shadow=0)
        T(c, "BILLION YEARS AGO", 960, y + 120, 26, ts, "#ffd9c4", 0.8, w=700, fam="Inter", shadow=0)
        xs = lerp(x0, x1, (4.5 - 3.9) / 3.5)
        rect(c, xs - 30, y - 300, 60, 300, MAGMA, 0.15 * vis(t, b(0) + 3.0))
        T(c, "3.9?", xs, y - 330, 34, ts, MAGMA, vis(t, b(0) + 3.0), w=800, fam="Inter")
        rr = random.Random(28)
        ages = [4.33 - (4.33 - 1.13) * (j + rr.uniform(-0.35, 0.35)) / 27 for j in range(1, 27)] + [4.33, 1.13]
        for k, g in enumerate(ages):
            xx = lerp(x0, x1, (4.5 - g) / 3.5); yy = y - 40 - (k % 4) * 46
            circle(c, xx, yy, 15, ZIRC, vis(t, b(0) + 0.4 + 0.07 * k))
        C(c, "SPREAD OUT · NO PILE-UP AT 3.9", 960, 880, vis(t, b(0) + 3.4), ts, size=34, dot=ZIRC)
        TAG(c, "ILLUSTRATIVE SPREAD (4.33–1.13)", 960, 990, vis(t, b(0) + 0.6), ts, size=24)
    def p5(c, ts, b):
        rate_chart(c, 460, 220, 1000, 560, t, ts, spike=1.0, smooth=eout(prog(t, b(0), 3)))
        C(c, "A LONG, FADING RAIN?", 1460, 140, vis(t, b(0) + 0.5), ts, size=34, dot=TEAL, maxw=900)
        CY(c, "DEBATE: STILL OPEN", 960, 960, vis(t, b(1)), ts, size=38, colr=ICE)
    def p6(c, ts, b):
        scape(c, t, moonR=110, moonXY=(1500, 250), magma=0.4)
        rain(c, t, b(0), n=6)
        rrect(c, 600, 700, 520, 40, 12, "#8a8f99"); rect(c, 620, 740, 22, 140, "#8a8f99"); rect(c, 1078, 740, 22, 140, "#8a8f99")
        astro(c, 860, 880, 140, pose="hold", t=t)
        C(c, "BRING A STURDY ROOF", 860, 600, vis(t, b(0) + 0.3), ts, size=34, dot=EMBER)
    run(c, W, H, t, S, {str(k): f for k, f in enumerate([p0, p1, p2, p3, p4, p5, p6])},
        [("0", 0, lb(S, 0, (0, 0.5))), ("1", S.ls(1), lb(S, 1, (1, 0.55))), ("2", S.ls(2), lb(S, 2, (2, 0.5))), ("3", S.ls(3), lb(S, 3, (3, 0.55))),
         ("4", S.ls(4), lb(S, 4)), ("5", S.ls(5), lb(S, 5, (5, 0.55))), ("6", S.ls(6), lb(S, 6))], look="dusk", hud_age=4.1)

# ------------------------------------------------------------------ be11_cont
def section(c, t, t0, ts, a=1.0):
    """schematic cross-section: wet slab sinks, water rises, melt makes granite, granite floats into land above the sea"""
    with Layer(c, a):
        q = clamp((t - t0) / 10.0)
        x0, x1, ys, yb = 140, 1780, 420, 980
        c.drawRect(skia.Rect.MakeLTRB(x0, ys, x1, yb), paint(shader=lin(0, ys, 0, yb, [(0, "#4a2a22", 1), (1, "#a8401c", 1)])))
        c.drawRect(skia.Rect.MakeLTRB(x0, ys - 110, x1, ys), paint("#14524f", 0.9))
        line(c, x0, ys - 110, x1, ys - 110, "#7fe0cf", 4, 0.8)
        sh = (t * 18) % 60
        slab = poly([(x0, ys - 10), (900, ys - 10), (1300, 900), (1220, 940), (840, ys + 40), (x0, ys + 40)])
        c.drawPath(slab, paint("#5b4a44")); c.drawPath(slab, paint("#ffffff", 0.3, stroke=3))
        for k in range(5):
            xx = 300 + k * 140 + sh
            if xx < 880: arrow(c, xx, ys + 15, xx + 50, ys + 15, "#ffffff", 4, 0.5)
        arrow(c, 1080, 640, 1180, 820, "#ffffff", 7, 0.8)
        C(c, "WET ROCK SINKS", 560, ys + 120, vis(t, t0 + 0.3), ts, size=30, dot="#b9a89e", maxw=700)
        pw = clamp((q - 0.15) / 0.3)
        rng = random.Random(4)
        for k in range(14):
            ph = (rng.random() + t * 0.25) % 1
            xx = 1150 + rng.uniform(-60, 60) + ph * 40; yy = 820 - ph * 300
            circle(c, xx, yy, 9, TEAL, pw * (1 - ph))
        C(c, "WATER RELEASED", 1500, 860, pw, ts, size=30, dot=TEAL, maxw=700)
        pm = clamp((q - 0.4) / 0.3)
        for k in range(6):
            ph = (k / 6 + t * 0.12) % 1
            circle(c, 1280 + math.sin(k) * 50, 640 - ph * 220, 26 * (1 - ph * 0.4), ZIRC, pm * 0.8 * (1 - ph))
        pg = clamp((q - 0.6) / 0.3)
        land = poly([(1180, ys), (1290, ys - 110 - 70 * pg), (1420, ys - 110 - 110 * pg), (1560, ys - 110 - 60 * pg), (1700, ys)])
        c.drawPath(land, paint(ZIRC, pg)); c.drawPath(land, paint("#ffffff", pg * 0.7, stroke=3))
        C(c, "GRANITE FLOATS → LAND", 1450, ys - 300, pg, ts, size=32, dot=ZIRC, maxw=800)
        TAG(c, "SCHEMATIC", 300, 1010, 1, ts, size=22)

def world_pins(c, cx, cy, wdt, t, ts, a=1.0):
    bb = (-180, -60, 180, 80)
    rr = geo.map_rect(bb, cx, cy, width=wdt)
    with Layer(c, a):
        geo.draw_map(c, bb, rr, land="#4a3d3d", sea="#0b2a2c", outline="#0b1030", outline_w=1.5)
        rrect(c, rr[0], rr[1], rr[2], rr[3], 12, "#ffffff", 0.4, stroke=3)
        for lon, lat, colr in ((116.6, -26.1, ZIRC), (30.0, -26.0, "#b9bfc9")):
            px, py = geo.lonlat_xy(lon, lat, bb, rr)
            circle(c, px, py, 26, colr, 0.3); circle(c, px, py, 13, colr); circle(c, px, py, 13, "#ffffff", 0.9, stroke=3)
        return rr

def be11_cont(c, W, H, t, S):
    def p0(c, ts, b):
        pearth(c, 960, 540, 320, t, mode="ocean")
        T(c, "LAND?", 960, 540, 150, ts, "#ffffff", vis(t, b(0) + 0.4), stroke=10, stroke_col=INK)
    def p1(c, ts, b):
        for k in range(6):
            x = 300 + k * 260; y = 560
            zircon(c, x, y, 58, ang=10 * math.sin(k), glow=0.3)
            on = abs(((t - b(0)) * 0.8) % 6 - k) < 0.5
            if on:
                line(c, x, 140, x, y - 80, "#9cff6e", 10, 0.9); circle(c, x, y, 40, "#9cff6e", 0.35, blur=10)
        CY(c, "NATURE · FEBRUARY 2026", 960, 120, vis(t, b(0)), ts, size=38)
        C(c, "TRACE ELEMENTS · ONE GRAIN AT A TIME", 960, 860, vis(t, b(1)), ts, size=34, dot=ZIRC)
        C(c, "VALLEY ET AL. · JACK HILLS ZIRCONS", 960, 980, vis(t, b(0) + 0.6), ts, size=28, dot="#ffffff")
    def p2(c, ts, b):
        T(c, "WHERE DID THE GRAINS FORM?", 960, 110, 58, ts, "#ffffff", vis(t, b(0)))
        for k, (lab, hgt, colr, dl) in enumerate((("STRAIGHT FROM THE MANTLE", 0.22, "#b9bfc9", 0.4), ("CRUST ABOVE SINKING ROCK", 0.78, ZIRC, 1.0))):
            x = 620 + k * 680; base = 820; hh = 520 * hgt * eout(vis(t, b(0) + dl))
            rrect(c, x - 140, base - hh, 280, hh, 18, colr, 0.95)
            T(c, lab, x, base + 60, 34, ts, colr, vis(t, b(0) + dl), w=800, fam="Inter", maxw=620)
        T(c, "MOST", 1300, 820 - 520 * 0.78 - 60, 56, ts, ZIRC, vis(t, b(1)))
        TAG(c, "SCHEMATIC, NOT THE PAPER'S DATA", 960, 1000, vis(t, b(0) + 1.0), ts, size=24)
    def p3(c, ts, b): section(c, t, b(0), ts)
    def p4(c, ts, b):
        scape(c, t, moonR=100, moonXY=(1500, 240), sun=(360, 200, 30, 0.8), sea=True)
        k = eout(prog(t, b(0), 4))
        mt = poly([(500, 660), (720, 660 - 260 * k), (860, 660 - 180 * k), (1040, 660 - 330 * k), (1240, 660 - 200 * k), (1420, 660)])
        c.drawPath(mt, paint(mix("#b86a8a", "#5b4a44", 0.3))); c.drawPath(mt, paint("#ffffff", 0.4, stroke=3))
        C(c, "FIRST CONTINENTS & MOUNTAINS?", 960, 100, vis(t, b(0) + 0.3), ts, size=36, dot=ZIRC)
        TAG(c, "PROBABLY NOT PLATE TECTONICS AS TODAY", 960, 1000, vis(t, b(1)), ts, size=28)
    def p5(c, ts, b):
        world_pins(c, 960, 520, 1500, t, ts)
        C(c, "JACK HILLS: CRUST ABOVE SINKING ROCK", 1360, 860, vis(t, b(0)), ts, size=28, dot=ZIRC, maxw=900)
        C(c, "SOUTH AFRICA: STAGNANT LID", 560, 860, vis(t, b(1)), ts, size=28, dot="#b9bfc9", maxw=900)
        TAG(c, "PINS ON TODAY'S MAP", 960, 990, vis(t, b(0) + 0.5), ts, size=22)
    def p6(c, ts, b):
        pearth(c, 960, 540, 320, t, mode="patch")
        C(c, "BUSY HERE", 460, 380, vis(t, b(0) + 0.4), ts, size=34, dot=ZIRC)
        C(c, "QUIET THERE", 1460, 700, vis(t, b(0) + 1.0), ts, size=34, dot="#b9bfc9")
        CY(c, "A PATCHWORK PLANET?", 960, 980, vis(t, b(0) + 1.6), ts, size=38)
    run(c, W, H, t, S, {str(k): f for k, f in enumerate([p0, p1, p2, p3, p4, p5, p6])},
        [("0", 0, lb(S, 0)), ("1", S.ls(1), lb(S, 1, (1, 0.5))), ("2", S.ls(2), lb(S, 2, (2, 0.6))), ("3", S.ls(3), lb(S, 3)),
         ("4", S.ls(4), lb(S, 4, (4, 0.55))), ("5", S.ls(5), lb(S, 5, (5, 0.45))), ("6", S.ls(6), lb(S, 6))], look="sea", hud_age=4.2)

# ------------------------------------------------------------------ be11_fast
def stromatolites(c, t, a=1.0):
    with Layer(c, a):
        c.drawRect(skia.Rect.MakeXYWH(0, 0, VW, 560), paint(shader=lin(0, 0, 0, 560, [(0, "#2a3a4a", 1), (1, "#7a8a8a", 1)])))
        c.drawRect(skia.Rect.MakeXYWH(0, 560, VW, 520), paint(shader=lin(0, 560, 0, 1080, [(0, "#1f6a66", 1), (1, "#0b2e30", 1)])))
        for k, (x, w, h) in enumerate(((300, 220, 160), (620, 300, 230), (980, 240, 180), (1300, 320, 250), (1640, 220, 150))):
            for j in range(6):
                oval(c, x, 900 - j * h / 6, w * (1 - j * 0.1), h / 4, mix("#8a6a4a", "#c8a070", j / 6), 1)
            for j in range(5):
                line(c, x - w * 0.8, 900 - j * h / 5, x + w * 0.8, 900 - j * h / 5, "#5a4030", 2, 0.5)
        for k in range(10):
            ph = (k / 10 + t * 0.2) % 1
            circle(c, 200 + k * 170, 880 - ph * 330, 6, "#e8fff8", 0.6 * (1 - ph))

def be11_fast(c, W, H, t, S):
    def tl(c, ts, b, g, a=1.0):
        x0, x1, y = 160, 1760, 980
        with Layer(c, a):
            rrect(c, x0 - 30, y - 50, x1 - x0 + 60, 110, 20, "#000000", 0.45)
            line(c, x0, y, x1, y, "#ffffff", 5, 0.7)
            for gg, lab in ((4.5, "4.5"), (3.5, "3.5"), (2.4, "2.4"), (1.4, "1.4"), (0, "NOW")):
                xx = lerp(x0, x1, (4.5 - gg) / 4.5); line(c, xx, y - 12, xx, y + 12, "#ffffff", 4, 0.8)
                T(c, lab, xx, y + 34, 24, ts, "#ffffff", 0.8, w=700, fam="Inter", shadow=0)
            xx = lerp(x0, x1, (4.5 - g) / 4.5)
            circle(c, xx, y, 16, ZIRC); circle(c, xx, y, 16, "#ffffff", 0.9, stroke=3)
    def pDay18(c, ts, b):
        dayclock(c, 640, 520, 300, t, speed=0.25)
        T(c, "1.4 BILLION YEARS AGO", 1360, 380, 56, ts, "#ffffff", vis(t, b(0)), maxw=900)
        T(c, "1 DAY ≈ 18 HOURS", 1360, 520, 84, ts, EMBER, vis(t, b(0) + 0.5), maxw=900)
        TAG(c, "ONE STUDY · ANCIENT ROCK LAYERS", 1360, 660, vis(t, b(0) + 1.0), ts, size=28)
    def pToday(c, ts, b):
        geo.globe(c, 420, 560, 200, rot=t * 8 - 30, tilt=18)
        bigmoon(c, 1560, 520, 90, glow=0.4)
        k = ((t - b(0)) * 0.9) % 1.0
        line(c, 600, 540, lerp(600, 1470, k), lerp(540, 520, k), "#ff4d4d", 6, 0.9)
        circle(c, lerp(600, 1470, k), lerp(540, 520, k), 12, "#ff8080", 0.9)
        CY(c, "+3.8 CM A YEAR", 1560, 300, vis(t, b(0) + 0.6), ts, size=40, colr=TEAL)
        C(c, "LASER RANGING · NASA", 1000, 800, vis(t, b(0) + 0.3), ts, size=30, dot="#ff4d4d")
    if S.opts.get("seq"):
        tease(c, W, H, t, S, "sea"); return
    def p0(c, ts, b):
        g = lerp(4.0, 0.0, ease(prog(t, b(0) + 0.3, 3.0)))
        geoclock(c, 960, 480, 330, g)
        T(c, "▶▶", 1500, 480, 120, ts, EMBER, vis(t, b(0)) * (0.6 + 0.4 * math.sin(t * 6)))
    def p1(c, ts, b):
        stromatolites(c, t)
        CY(c, "≈3.5 BILLION YEARS AGO", 960, 110, vis(t, b(0)), ts, size=38)
        C(c, "OLDEST WIDELY ACCEPTED FOSSILS: MICROBE MATS", 960, 230, vis(t, b(0) + 0.8), ts, size=30, dot=ZIRC)
        tl(c, ts, b, 3.5)
    def p2(c, ts, b):
        stromatolites(c, t)
        q = eout(prog(t, b(0), 5))
        c.drawRect(skia.Rect.MakeXYWH(0, 0, VW, 560), paint("#7fc8ff", 0.4 * q))
        for k in range(24):
            ph = (k / 24 + t * 0.25) % 1
            circle(c, 120 + (k * 77) % 1700, 860 - ph * 760, 14, "#ffffff", 0.7 * (1 - ph) * q + 0.1)
            T(c, "O₂", 120 + (k * 77) % 1700, 860 - ph * 760, 16, 1, INK, 0.7 * (1 - ph) * q, shadow=0) if k % 3 == 0 else None
        CY(c, "≈2.4 BILLION YEARS AGO", 960, 110, vis(t, b(0)), ts, size=38, colr=TEAL)
        C(c, "THE GREAT OXIDATION EVENT", 960, 230, vis(t, b(0) + 0.8), ts, size=34, dot=TEAL)
        tl(c, ts, b, 2.4)
    def p3(c, ts, b):
        stromatolites(c, t)
        c.drawRect(skia.Rect.MakeXYWH(0, 560, VW, 520), paint("#3fbf5a", 0.55 * eout(prog(t, b(0), 2.5))))
        TAG(c, "ONE STUDY: GREEN OCEANS?", 960, 160, vis(t, b(0) + 0.4), ts, size=36)
        C(c, "IRON IN THE WATER", 960, 290, vis(t, b(0) + 1.2), ts, size=30, dot="#3fbf5a")
        tl(c, ts, b, 2.4)
    def p4(c, ts, b):
        pDay18(c, ts, b); tl(c, ts, b, 1.4)
    def p5(c, ts, b):
        pToday(c, ts, b)
        dayclock(c, 960, 300, 120, t, speed=0.08)
        T(c, "24 H… AND GROWING", 960, 470, 40, ts, "#ffffff", vis(t, b(1)), w=800, fam="Inter")
        tl(c, ts, b, 0.0)
    run(c, W, H, t, S, {str(k): f for k, f in enumerate([p0, p1, p2, p3, p4, p5])},
        [("0", 0, lb(S, 0)), ("1", S.ls(1), lb(S, 1)), ("2", S.ls(2), lb(S, 2)), ("3", S.ls(3), lb(S, 3)),
         ("4", S.ls(4), lb(S, 4)), ("5", S.ls(5), lb(S, 5, (5, 0.6)))], look="sea",
        hud_age=lambda t: None if t < S.ls(1) else (3.5 if t < S.ls(2) else (2.4 if t < S.ls(4) else (1.4 if t < S.ls(5) else 0.0))))

# ------------------------------------------------------------------ be11_twist
def tree_of_life(c, x, y, h, t, p, a=1.0):
    with Layer(c, a):
        rng = random.Random(3)
        def br(x0, y0, ang, L, d):
            if d > 5 or L < 12: return
            q = clamp(p * 6 - d)
            if q <= 0: return
            x1 = x0 + math.cos(ang) * L * q; y1 = y0 + math.sin(ang) * L * q
            line(c, x0, y0, x1, y1, mix(ZIRC, TEAL, d / 5), max(2, 12 - d * 2), 0.95)
            if q >= 1:
                for s in (-1, 1): br(x1, y1, ang + s * rng.uniform(0.25, 0.55), L * 0.72, d + 1)
        br(x, y, -math.pi / 2, h * 0.32, 0)
        circle(c, x, y, 22, ZIRC); circle(c, x, y, 22, "#ffffff", 0.9, stroke=4)

def be11_twist(c, W, H, t, S):
    def axis(c, ts, a=1.0):
        x0, x1, y = 200, 1720, 600
        with Layer(c, a):
            line(c, x0, y, x1, y, "#ffffff", 6, 0.7)
            for g in (4.5, 4.0, 3.5, 3.0):
                xx = lerp(x0, x1, (4.6 - g) / 1.6); line(c, xx, y - 14, xx, y + 14, "#ffffff", 4, 0.8)
                T(c, f"{g:.1f}", xx, y + 50, 30, ts, "#ffffff", 0.8, w=700, fam="Inter", shadow=0)
            T(c, "BILLION YEARS AGO", 960, y + 105, 26, ts, "#ffd9c4", 0.8, w=700, fam="Inter", shadow=0)
        return lambda g: lerp(x0, x1, (4.6 - g) / 1.6), y
    def p0(c, ts, b):
        zircon(c, 560, 540, 150, glow=0.6)
        T(c, "?", 960, 540, 260, ts, "#ffffff", vis(t, b(0)), stroke=10, stroke_col=INK)
        for k in range(4): oval(c, 1360, 700 - k * 50, 240 - k * 30, 40, mix("#8a6a4a", "#c8a070", k / 4))
        T(c, "LIFE OLDER THAN ITS FOSSILS?", 960, 940, 70, ts, ZIRC, vis(t, b(0) + 0.6))
    def p1(c, ts, b):
        X, y = axis(c, ts)
        for g, lab, colr, dl, dy, dx in ((4.54, "EARTH FORMS", MAGMA, 0.0, -60, 0), (4.4, "ZIRCONS: WATER", ZIRC, 0.8, -115, 110), (3.5, "OLDEST ACCEPTED FOSSILS", TEAL, 1.6, -60, 0)):
            pk = vis(t, b(0) + dl)
            circle(c, X(g), y, 18, colr, pk)
            T(c, lab, X(g) + dx, y + dy, 30, ts, colr, pk, w=800, fam="Inter", maxw=560)
        pb = vis(t, b(1))
        xa, xb = X(4.4), X(3.5)
        with Layer(c, pb):
            line(c, xa, y - 200, xb, y - 200, ICE, 6); line(c, xa, y - 220, xa, y - 180, ICE, 6); line(c, xb, y - 220, xb, y - 180, ICE, 6)
        TAG(c, "≈800 MILLION YEARS HABITABLE? (VALLEY)", (xa + xb) / 2, y - 280, pb, ts, size=30)
    def p2(c, ts, b):
        X, y = axis(c, ts)
        xa, xb = X(4.4), X(3.5)
        rect(c, xa, y - 260, xb - xa, 240, "#ffffff", 0.06)
        T(c, "NO FOSSILS HERE", (xa + xb) / 2, y - 140, 64, ts, "#ffffff", vis(t, b(0)))
        C(c, "“THIS DOESN'T ANSWER THAT QUESTION” — VALLEY", 960, 900, vis(t, b(1)), ts, size=30, dot=ZIRC)
    def p3(c, ts, b):
        tree_of_life(c, 560, 920, 760, t, prog(t, b(0), 4.0))
        CY(c, "LUCA ≈4.2 BILLION YEARS AGO", 1360, 400, vis(t, b(1)), ts, size=36)
        TAG(c, "ONE ESTIMATE · MOODY ET AL. 2024", 1360, 520, vis(t, b(1) + 0.5), ts, size=28)
        C(c, "GENES ACROSS LIVING THINGS", 1360, 700, vis(t, b(0) + 0.8), ts, size=30, dot=TEAL)
    def p4(c, ts, b):
        scape(c, t, moonR=200, moonXY=(1250, 320), sun=(380, 200, 30, 0.8), sea=True)
        for k in range(30):
            rr = random.Random(k)
            circle(c, 800 + rr.uniform(-300, 300), 700 + rr.uniform(-40, 50), 4 + rr.random() * 4, TEAL, 0.5 + 0.4 * math.sin(t * 2 + k))
        C(c, "MAYBE EVEN UNDER THAT GIANT MOON", 960, 990, vis(t, b(1)), ts, size=32, dot=TEAL)
    run(c, W, H, t, S, {str(k): f for k, f in enumerate([p0, p1, p2, p3, p4])},
        [("0", 0, lb(S, 0)), ("1", S.ls(1), lb(S, 1, (1, 0.45))), ("2", S.ls(2), lb(S, 2, (2, 0.45))), ("3", S.ls(3), lb(S, 3, (3, 0.65))),
         ("4", S.ls(4), lb(S, 4, (4, 0.6)))], look="sea")

# ================================================================== short_b11_closemoon (native portrait 1080 x 680)
def be11_close(c, W, H, t, S):
    o = S.opts
    def draw(c, mode):
        L0 = S.lt(0, 0.0)
        if mode in ("hook", "size"):
            # night sea horizon with a growing Moon
            c.drawRect(skia.Rect.MakeXYWH(0, 470, 1080, 210), paint(shader=lin(0, 470, 0, 680, [(0, "#16315e", 1), (1, "#081530", 1)])))
            if mode == "hook":
                R = lerp(60, 120, eout(prog(t, 0.6, 2.0)))
                bigmoon(c, 540, 260, R, glow=1.4)
                line(c, 540 - R * 0.6, 500, 540 + R * 0.6, 500, SILVER, 6, 0.4)
                return
            pk = vis(t, S.lt(0, 0.25))
            bigmoon(c, 280, 300, 70, glow=0.8)
            T(c, "TODAY", 280, 420, 36, 1, "#ffffff", 1, w=800, fam="Inter")
            bigmoon(c, 760, 260, 140 * eout(pk), a=pk, glow=1.0 + 1.4 * pk)
            T(c, "HALF THE DISTANCE", 760, 440, 36, 1, SILVER, pk, w=800, fam="Inter")
            C(c, "≈4× BRIGHTER FULL MOON", 540, 560, vis(t, S.lt(0, 0.7)), 1, size=34, dot=SILVER, maxw=1000)
            TAG(c, "OUR ROUGH MATH", 540, 650, vis(t, S.lt(0, 0.4)), 1, size=26, maxw=1000)
        elif mode == "dist":
            geo.globe(c, 150, 330, 100, rot=-60 + t * 8, tilt=18)
            mx = 960
            line(c, 260, 330, mx - 60, 330, "#ffffff", 4, 0.5, dash=([14, 10], 0))
            bigmoon(c, mx, 330, 34, glow=0.6)
            T(c, "≈384,000 KM", 600, 270, 54, 1, "#ffffff", vis(t, S.lt(0, 0.5)))
            pk = vis(t, S.lt(0, 0.05))
            with Layer(c, pk):
                circle(c, 600, 330, 34, SILVER, 0.25); c.drawCircle(600, 330, 34, paint(SILVER, 0.8, stroke=3, dash=([8, 6], 0)))
            C(c, "ONCE FAR CLOSER", 380, 520, pk, 1, size=32, dot=ZIRC, maxw=1000)
        elif mode == "tide":
            k = eout(prog(t, L0, 2.5))
            tide_earth(c, 330, 330, 150, t, 900, 330, k=lerp(0.25, 1.0, k), real=True)
            bigmoon(c, lerp(980, 880, k), 330, 50)
            C(c, "TIDE FORCE GROWS AS 1 / DISTANCE³", 540, 60, vis(t, L0 + 0.5), 1, size=34, dot=TEAL, maxw=1000)
            for j, (lab, v) in enumerate((("TODAY", 1), ("½ DISTANCE", 8))):
                x = 700 + j * 190; hh = 40 * v * eout(vis(t, S.lt(0, 0.6) + 0.4 * j))
                rrect(c, x - 60, 620 - hh, 120, hh, 14, TEAL if j else "#ffffff", 0.9)
                T(c, lab, x, 650, 26, 1, "#ffffff", 1, w=800, fam="Inter", maxw=180)
                T(c, f"{v}×", x, 620 - hh - 34, 44, 1, "#ffffff", vis(t, S.lt(0, 0.6) + 0.4 * j))
            TAG(c, "ROUGH MATH · BULGE EXAGGERATED", 300, 620, vis(t, L0 + 1.0), 1, size=22, maxw=560)
        elif mode == "month":
            for j, (lab, per, cx) in enumerate((("TODAY ≈27 DAYS", 27.3, 280), ("½ DISTANCE ≈10 DAYS", 9.65, 800))):
                r = 210 if j == 0 else 150
                geo.globe(c, cx, 320, 60, rot=t * 10, tilt=18)
                c.drawCircle(cx, 320, r, paint("#ffffff", 0.35, stroke=3, dash=([10, 8], 0)))
                an = t * 2 * math.pi * 3.0 / per - math.pi / 2
                bigmoon(c, cx + math.cos(an) * r, 320 + math.sin(an) * r, 26 if j == 0 else 40, glow=0.5)
                T(c, lab, cx, 600, 34, 1, SILVER if j else "#ffffff", vis(t, L0 + 0.6 * j), w=800, fam="Inter", maxw=500)
            TAG(c, "OUR ROUGH MATH (KEPLER'S LAW)", 540, 660, vis(t, L0 + 0.8), 1, size=22, maxw=1000)
        elif mode == "eclipse":
            for j, cx in enumerate((280, 800)):
                circle(c, cx, 300, 150, "#ffffff", 0.25, blur=40)
                circle(c, cx, 300, 110, "#ffd27a")
                if j == 0:
                    circle(c, cx, 300, 96, "#05070f")
                    line(c, cx - 150, 450, cx + 150, 150, "#ff4d4d", 14, vis(t, L0 + 1.0))
                else:
                    k = eout(prog(t, L0 + 0.8, 1.5))
                    circle(c, cx, 300, 190, "#cfe0ff", 0.15 * k, blur=30)
                    circle(c, lerp(cx + 260, cx, k), 300, 190, "#05070f")
            T(c, "RING OF FIRE", 280, 520, 36, 1, "#ffffff", 1, w=800, fam="Inter")
            T(c, "ALWAYS TOTAL", 800, 520, 36, 1, SILVER, vis(t, L0 + 0.8), w=800, fam="Inter")
            TAG(c, "MOON ≈1° WIDE vs SUN ≈0.5° · ROUGH MATH", 540, 640, vis(t, L0 + 1.2), 1, size=22, maxw=1000)
        elif mode == "roche":
            geo.globe(c, 540, 320, 120, rot=t * 10, tilt=18)
            c.drawCircle(540, 320, 300, paint("#ff4d4d", 0.8, stroke=4, dash=([16, 10], -t * 20)))
            k = eout(prog(t, S.lt(0, 0.45), 3.0))
            an0 = t * 0.6
            if k <= 0.01: bigmoon(c, 540 + math.cos(an0) * lerp(420, 300, eout(prog(t, L0, 2))), 320 + math.sin(an0) * 110, 40)
            else:
                rng = random.Random(8)
                for j in range(70):
                    a2 = an0 + (rng.random() - 0.5) * (0.3 + 6.0 * k)
                    rr = 260 + rng.uniform(-20, 20)
                    circle(c, 540 + math.cos(a2) * rr, 320 + math.sin(a2) * rr * 0.35, rng.uniform(4, 10), "#cfc8c0", 0.9)
            C(c, "ROCHE LIMIT ≈20,000 KM", 540, 30, vis(t, L0 + 0.3), 1, size=32, dot="#ff4d4d", maxw=1000)
            TAG(c, "DISTANCES NOT TO SCALE", 540, 650, 1, 1, size=22, maxw=1000)
    prun(c, W, H, t, S, draw, "close")

# ================================================================== short_b11_baja (native portrait 1080 x 680)
BAJA_BB = (-121, 21, -102, 34)
RIFT = [(-114.4, 31.4), (-113.6, 30.0), (-112.6, 28.9), (-111.6, 27.7), (-110.3, 26.0), (-109.1, 24.3), (-108.0, 23.0)]

def baja_map(c, t, rift=1.0, arrows=0.0, stress=0.0, label=True, a=1.0):
    rr = geo.map_rect(BAJA_BB, 540, 330, width=1000)
    with Layer(c, a):
        geo.draw_map(c, BAJA_BB, rr, land="#c98a4a", sea="#123a5c", outline="#3a1f0c", outline_w=2)
        rrect(c, rr[0], rr[1], rr[2], rr[3], 14, "#ffffff", 0.5, stroke=3)
        c.save(); c.clipRect(skia.Rect.MakeXYWH(*rr))
        if stress > 0:
            gx, gy = geo.lonlat_xy(-111.5, 27.8, BAJA_BB, rr)
            circle(c, gx, gy, 230, "#ff4d4d", 0.35 * stress, blur=60)
        if rift > 0:
            pts = [geo.lonlat_xy(lo, la, BAJA_BB, rr) for lo, la in RIFT]
            n = max(2, int(len(pts) * clamp(rift) + 0.999))
            pth = poly(pts[:n], close=False)
            c.drawPath(pth, paint(MAGMA, 0.3, stroke=22, blur=8)); c.drawPath(pth, paint("#ffd27a", 0.9, stroke=5, dash=([14, 8], -t * 20)))
        if arrows > 0:
            for lo, la in ((-115.5, 30.5), (-113.0, 27.0), (-110.8, 24.5)):
                x, y = geo.lonlat_xy(lo, la, BAJA_BB, rr)
                sh = 12 * math.sin(t * 2)
                arrow(c, x + 30, y + 22, x - 50 + sh * -0.7, y - 40 + sh * -0.6, "#ffffff", 9, arrows)
        c.restore()
        if label:
            for s, lo, la, colr in (("BAJA CALIFORNIA", -117.6, 26.3, "#ffffff"), ("MEXICO", -104.8, 27.5, "#ffffff"), ("PACIFIC", -118.5, 22.5, ICE)):
                x, y = geo.lonlat_xy(lo, la, BAJA_BB, rr)
                T(c, s, x, y, 30, 1, colr, 0.95, w=800, fam="Inter", maxw=380, stroke=5, stroke_col="#1a0d06")
        return rr

def be11_baja(c, W, H, t, S):
    def draw(c, mode):
        L0 = S.lt(0, 0.0)
        if mode == "hook":
            baja_map(c, t, rift=eout(prog(t, 0.3, 3.0)), label=False)
            C(c, "≈12 MILLION YEARS AGO", 540, 620, vis(t, S.lt(0, 0.2)), 1, size=32, dot=MAGMA, maxw=1000)
        elif mode == "gulf":
            rr = baja_map(c, t, rift=1.0)
            gx, gy = geo.lonlat_xy(-110.2, 27.2, BAJA_BB, rr)
            C(c, "GULF OF CALIFORNIA", 700, 650, vis(t, S.lt(0, 0.45)), 1, size=30, dot="#ffd27a", maxw=1000)
            line(c, 700, 620, gx, gy + 20, "#ffd27a", 4, vis(t, S.lt(0, 0.45)))
        elif mode == "japan":
            bb = (122, 22, 152, 46)
            rr = geo.map_rect(bb, 300, 330, height=620)
            geo.draw_map(c, bb, rr, land="#c98a4a", sea="#123a5c", outline="#3a1f0c", outline_w=2)
            rrect(c, rr[0], rr[1], rr[2], rr[3], 14, "#ffffff", 0.5, stroke=3)
            c.save(); c.clipRect(skia.Rect.MakeXYWH(*rr))
            for pts, colr in (([(144.5, 41), (143.8, 37), (142.5, 34), (142.3, 30), (142.6, 25)], "#ff4d4d"),
                              ([(138.5, 34.2), (135.5, 32.8), (132.5, 31.0), (130.0, 28.5), (127.5, 25.5), (125.0, 23.5)], "#ffd27a")):
                xy = [geo.lonlat_xy(lo, la, bb, rr) for lo, la in pts]
                c.drawPath(poly(xy, close=False), paint(colr, 0.95, stroke=6, dash=([16, 9], -t * 25)))
            c.restore()
            T(c, "JAPAN", rr[0] + rr[2] * 0.55, rr[1] + 60, 30, 1, "#ffffff", 1, w=800, fam="Inter")
            # schematic two slabs
            x0 = 640
            rect(c, x0, 140, 420, 40, "#123a5c")
            for j, (colr, off) in enumerate((("#ff4d4d", 0), ("#ffd27a", 120))):
                k = 0.5 + 0.5 * math.sin(t * 1.2 + j)
                sl = poly([(x0 + 60 + off, 180), (x0 + 120 + off, 180), (x0 + 200 + off, 440 + 20 * k), (x0 + 150 + off, 460 + 20 * k)])
                c.drawPath(sl, paint(colr, 0.85))
                arrow(c, x0 + 160 + off, 330, x0 + 190 + off, 420 + 20 * k, "#ffffff", 6, 0.8)
            rect(c, x0, 180, 420, 300, "#4a2a1a", 0.35)
            T(c, "TWO SINKING SLABS", x0 + 210, 520, 30, 1, "#ffffff", vis(t, L0 + 0.4), w=800, fam="Inter", maxw=420)
            TAG(c, "SCHEMATIC · TRENCHES APPROX.", x0 + 210, 600, vis(t, L0 + 0.8), 1, size=20, maxw=420)
        elif mode == "model":
            rot = -167; R = 300; tl_ = 22
            geo.globe(c, 540, 350, R, rot=rot, tilt=tl_)
            jx, jy, _ = geo.globe_xy(139, 36, 540, 350, R, rot, tl_)
            bx, by, _ = geo.globe_xy(-112, 27, 540, 350, R, rot, tl_)
            k = eout(prog(t, L0 + 0.3, 2.5))
            pth = skia.Path(); pth.moveTo(jx, jy); pth.quadTo((jx + bx) / 2, min(jy, by) - 170, bx, by)
            meas = skia.PathMeasure(pth, False); seg = skia.Path(); meas.getSegment(0, meas.getLength() * k, seg, True)
            c.drawPath(seg, paint(SAND, 0.95, stroke=7, dash=([18, 10], -t * 30)))
            circle(c, jx, jy, 14, "#ff4d4d"); circle(c, jx, jy, 14, "#ffffff", 0.9, stroke=3)
            ps = vis(t, S.lt(0, 0.6))
            circle(c, bx, by, 60 + 20 * math.sin(t * 4), "#ff4d4d", 0.35 * ps, blur=20); circle(c, bx, by, 14, MAGMA); circle(c, bx, by, 14, "#ffffff", 0.9, stroke=3)
            T(c, "9,000+ KM", 540, 70, 56, 1, SAND, vis(t, S.lt(0, 0.5)), stroke=6, stroke_col="#1a0d06")
            C(c, "MODEL: STRESS ↑ NEAR BAJA", 760, 620, ps, 1, size=28, dot="#ff4d4d", maxw=600)
            T(c, "JAPAN", jx, jy + 46, 28, 1, "#ffffff", 1, w=800, fam="Inter", stroke=5, stroke_col="#1a0d06")
        elif mode == "speed":
            T(c, "TIME FOR A RIFT TO BECOME AN OCEAN", 540, 60, 34, 1, "#ffffff", 1, w=800, fam="Inter", maxw=1000)
            for j, (lab, lo_, hi_, colr, dl) in enumerate((("TYPICAL RIFTS", 30, 80, "#b9bfc9", 0.0), ("GULF OF CALIFORNIA", 6, 13, SAND, 1.0))):
                y = 220 + j * 230; pk = eout(vis(t, L0 + dl))
                x0 = 80; sc_ = 900 / 80
                rrect(c, x0, y, 900, 70, 35, "#ffffff", 0.08)
                rrect(c, x0 + lo_ * sc_ * pk, y, (hi_ - lo_) * sc_ * pk, 70, 35, colr, 0.95)
                T(c, lab, x0, y - 40, 32, 1, colr, pk, w=800, fam="Inter", align="l")
                T(c, f"≈{lo_}–{hi_} MILLION YEARS", x0 + 900, y - 40, 32, 1, "#ffffff", pk, w=800, fam="Inter", align="r")
            TAG(c, "RANGES FROM THE STUDY'S COVERAGE", 540, 640, vis(t, L0 + 1.4), 1, size=22, maxw=1000)
        elif mode == "drift":
            baja_map(c, t, rift=1.0, arrows=vis(t, S.lt(0, 0.35)))
            C(c, "≈5 CM A YEAR · NORTHWEST", 540, 34, vis(t, S.lt(0, 0.4)), 1, size=32, dot="#ffffff", maxw=1000)
            pf = vis(t, S.lt(0, 0.75))
            with Layer(c, pf):
                rrect(c, 840, 520, 160, 150, 60, "#e9b99a"); rrect(c, 870, 540, 100, 80, 36, "#f6d6c6")
            C(c, "≈ FINGERNAIL SPEED", 600, 620, pf, 1, size=28, dot="#f6d6c6", maxw=560)
            TAG(c, "THE STUDY IS A MODEL: CANDIDATE, NOT PROOF", 540, 132, vis(t, L0 + 0.1), 1, size=24, maxw=1000)
    prun(c, W, H, t, S, draw, "baja")

SCENES = {k: v for k, v in globals().items() if k.startswith("be11_") and callable(v)}
