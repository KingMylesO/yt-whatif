"""Batch 13 scenes: What If Earth Stopped Spinning? (+ teaser and "Earth Spun Backwards" Shorts).

Look "map table": cut-paper globe and maps in TERRACOTTA (today's land), CREAM (drained seafloor, paper) and deep BLUE-GREEN (water),
on a dark teal table. Motifs: the SPIN DIAL (speedometer that runs from 1,670 km/h to zero) and the half-day / half-night split.
The migrating oceans come from flood(): real coastlines (Natural Earth) + invented smooth relief + the 21.4 km equator-to-pole sea-level
drop, with the water volume conserved and the northern ocean 1.4 km higher, after W. Fraczek's Esri model. Always labelled illustration.
One panel per narration line: fn(c, t, v); t = seconds since the panel began, v(f, d) = progress of a beat at fraction f of its line.
"""
from common2 import *
import numpy as np, cv2
import geo

W, H = 1920, 1080
CREAM, INK, TERRA, OCHRE = "#f6e7c8", "#10262b", "#d9643c", "#eab04a"
SEA, DEEP, TABLE, NIGHT, SAND, RED = "#2a8287", "#0f4e57", "#0f3a40", "#0b1d33", "#ead6aa", "#c33a2b"
LINR = skia.SamplingOptions(skia.FilterMode.kLinear)
EQ = 1670

# ------------------------------------------------------------------ cached surfaces
def buf(w, h, opaque=True):
    return skia.Surface.MakeRaster(skia.ImageInfo.Make(int(w), int(h), skia.kRGBA_8888_ColorType, skia.kOpaque_AlphaType if opaque else skia.kPremul_AlphaType))

@lru_cache(maxsize=20)
def bg_img(kind, w, h):
    s = buf(w, h); c = s.getCanvas(); rng = random.Random(13)
    top, bot = {"table": ("#17525a", "#0c2f35"), "cream": ("#fbefd4", "#ecd3a0"), "night": ("#081427", "#1b3a52"), "day": ("#9fd0cc", "#f8e6bd"),
                "dusk": ("#2b4a66", "#f0a05a"), "snow": ("#8fc0c6", "#eaf2ea"), "hot": ("#f2b45a", "#e0703c")}[kind]
    fill_bg(c, w, h, top, bot); dark = kind in ("table", "night")
    if kind == "table":  # faint graticule engraved in the table
        for k in range(1, 9): c.drawCircle(w / 2, h * 0.5, k * 0.13 * max(w, h), paint("#9fd6cf", 0.07, stroke=2))
        for k in range(12): an = k * math.pi / 12; line(c, w / 2 - math.cos(an) * 2000, h / 2 - math.sin(an) * 2000, w / 2 + math.cos(an) * 2000, h / 2 + math.sin(an) * 2000, "#9fd6cf", 2, 0.05)
    if kind == "night":
        for _ in range(int(w * h / 9000)):
            x, y, r = rng.random() * w, rng.random() * h * 0.95, rng.choice([1.6, 2, 2.6, 4]); circle(c, x, y, r, CREAM, rng.uniform(0.35, 0.95))
    for _ in range(int(w * h / 1500)):  # paper fibres
        x, y, an, l = rng.random() * w, rng.random() * h, rng.random() * 6.28, rng.uniform(4, 16)
        line(c, x, y, x + math.cos(an) * l, y + math.sin(an) * l, "#ffffff" if rng.random() < 0.5 else "#000000", 1.4, 0.05 if dark else 0.06)
    c.drawPaint(paint(shader=rad(w / 2, h / 2, 0.75 * max(w, h), [(0, "#000000", 0), (0.55, "#000000", 0), (1, "#000000", 0.34 if dark else 0.14)])))
    return s.makeImageSnapshot()
def bg(c, kind, w=None, h=None): c.drawImage(bg_img(kind, w or W, h or H), 0, 0)

# ------------------------------------------------------------------ text
def T(c, s, x, y, size, colr=CREAM, a=1.0, maxw=1500, align="c", stroke_col=INK, w=900):
    if a <= 0.003: return
    sz = fit(s, maxw, size, w); text(c, s, x, y, sz, colr, clamp(a), w=w, align=align, stroke=sz * 0.13 if stroke_col else 0, stroke_col=stroke_col or INK)

def tag(c, s, x, y, p, size=42, kind="cream", rot=0.0, w=None):
    """a paper label pinned on the table; stays inside the frame"""
    if p <= 0: return
    w = w or c.getBaseLayerSize().width(); f = font(size, 800); tw_ = f.measureText(s)
    if tw_ + 1.3 * size > w - 60: size *= (w - 60) / (tw_ + 1.3 * size); f = font(size, 800); tw_ = f.measureText(s)
    bw, bh = tw_ + 1.3 * size, 1.62 * size; x = clamp(x, bw / 2 + 24, w - bw / 2 - 24)
    fill, ink = {"cream": (CREAM, INK), "terra": (TERRA, "#fff6e2"), "ink": (INK, CREAM), "gold": (ACCENT, INK), "sea": (DEEP, CREAM)}[kind]
    k = lerp(0.7, 1, eback(p)); a = clamp(p * 3)
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k)
    rrect(c, -bw / 2 + 5, -bh / 2 + 8, bw, bh, 8, "#000000", 0.3 * a); rrect(c, -bw / 2, -bh / 2, bw, bh, 8, fill, a)
    rrect(c, -bw / 2 + 5, -bh / 2 + 5, bw - 10, bh - 10, 5, ink, 0.22 * a, stroke=2)
    c.drawString(s, -tw_ / 2, size * 0.36, f, paint(ink, a)); c.restore()
def ill(c, s="ILLUSTRATION, AFTER ESRI'S MODEL", p=1.0, x=None, y=None, size=34):
    d = c.getBaseLayerSize(); tag(c, s, x or d.width() - 40, y or d.height() - 48, p, size, "ink")
def math_(c, p, x=0, y=None, size=34): tag(c, "OUR ROUGH MATH", x, y or c.getBaseLayerSize().height() - 48, p, size, "ink")

# ------------------------------------------------------------------ the migrating oceans
TW, TH = 1536, 768
@lru_cache(maxsize=1)
def relief():
    """land mask and an invented, smooth relief in km (real coastlines; heights only roughly right)"""
    s = buf(TW, TH); c = s.getCanvas(); c.clear(skia.ColorBLACK)
    c.drawPath(geo.land_path((-180, -90, 180, 90), (0, 0, TW, TH), "110m"), paint("#ffffff"))
    m = np.frombuffer(s.makeImageSnapshot().tobytes(), np.uint8).reshape(TH, TW, 4)[:, :, 0] > 127
    m[int(TH * 0.985):] = True; wm = np.concatenate([m[:, -200:], m, m[:, :200]], 1).astype(np.uint8)
    dl = cv2.distanceTransform(wm, cv2.DIST_L2, 5)[:, 200:-200]; ds = cv2.distanceTransform(1 - wm, cv2.DIST_L2, 5)[:, 200:-200]
    rng = np.random.RandomState(5); n = np.zeros((TH, TW), np.float32)
    for g, a in ((10, 1.0), (22, 0.6), (50, 0.3)):
        q = rng.rand(g // 2, g).astype(np.float32) - 0.5; q = np.concatenate([q, q[:, :1]], 1); n += a * cv2.resize(q, (TW, TH), interpolation=cv2.INTER_CUBIC)
    z = np.where(m, 0.12 + np.minimum(dl * 0.022, 0.75) + 0.25 * n, -0.05 - np.minimum(ds * 0.16, 4.3) - 1.3 * n * np.minimum(ds / 25, 1)).astype(np.float32)
    def ridge(pts, h, wd):
        lay = np.zeros((TH, TW), np.float32); P = [(int((a + 180) / 360 * TW), int((90 - b) / 180 * TH)) for a, b in pts]
        cv2.polylines(lay, [np.array(P, np.int32)], False, 1.0, wd); return cv2.GaussianBlur(lay, (0, 0), wd * 0.8) * h
    z += np.where(m, ridge([(-72, -48), (-70, -25), (-76, -10), (-78, 0), (-74, 8)], 5, 9) + ridge([(-105, 32), (-112, 45), (-125, 58), (-145, 62)], 2.6, 14) + ridge([(75, 36), (85, 32), (98, 32)], 6, 22)
                  + ridge([(37, 10), (36, -8)], 2, 14) + ridge([(10, 46), (45, 40), (55, 33)], 1.5, 8), 0)
    lat = 90 - (np.arange(TH) + 0.5) / TH * 180; z += np.where(m & (lat < -65)[:, None], 1.7, 0) + 0
    z = np.where(m, np.maximum(z, 0.05), np.minimum(z, -0.05))
    z -= ridge([(142, 30), (143, 20), (146, 12)], 11, 5) + ridge([(-176, -17), (-179, -32)], 9, 5) + ridge([(100, -4), (112, -10)], 9, 4) + ridge([(127, 11), (128, 4)], 9, 4) + ridge([(-72, -10), (-80, -6)], 8, 3) + ridge([(-66, 20), (-60, 17)], 9, 3)
    return m, z

D2 = lambda n: 21.4 * np.cos(np.radians(90 - (np.arange(n) + 0.5) / n * 180)) ** 2
@lru_cache(maxsize=1)
def levels():
    m, z = relief(); zz = z[::4, ::4]; n = zz.shape[0]; A = np.cos(np.radians(90 - (np.arange(n) + 0.5) / n * 180))[:, None]; nor = (np.arange(n) < n / 2)[:, None]
    V0 = (A * np.clip(-zz, 0, None)).sum(); out = []
    for i in range(81):
        s = i / 80; k = 0.7 * clamp((0.45 - s * s) / 0.45); lo, hi = -2.0, 20.0
        for _ in range(24):
            C = (lo + hi) / 2; sf = np.where(nor, C + k, C - k) - (1 - s * s) * D2(n)[:, None]
            if (A * np.clip(sf - zz, 0, None)).sum() > V0: hi = C
            else: lo = C
        out.append((C + k, C - k))
    return out
@lru_cache(maxsize=1)
def _luts():
    def lut(stops):
        x = np.linspace(-24, 24, 4096); r = np.array([rgb(q) for _, q in stops], np.float32); e = [p for p, _ in stops]; o = np.zeros((4096, 4), np.float32); o[:, 3] = 255
        o[:, :3] = r[0]
        for k in range(1, len(stops)): f = np.clip((x - e[k]) / 0.07 + 0.5, 0, 1)[:, None]; o[:, :3] = o[:, :3] * (1 - f) + r[k] * f
        return o.astype(np.uint8)
    wet = [(-0.06, "#fff3d6"), (0.06, "#6cb7ae"), (0.7, "#409a99"), (2.6, SEA), (4.6, "#1b6a72"), (8.5, DEEP)]
    # depth of water at a point: negative = dry land. Old land terracotta, drained seafloor cream
    return lut([(-24, "#a94426"), (-3.2, "#c4552f"), (-1.3, TERRA)] + wet), lut([(-24, "#cdb07c"), (-6.5, "#dcc391"), (-3.4, SAND)] + wet)
@lru_cache(maxsize=90)
def _flood(i):
    m, z = relief(); CN, CS = levels()[i]; s = i / 80; y = np.arange(TH)
    bl = 1 / (1 + np.exp((y - TH / 2) / 12)); sf = (CS + (CN - CS) * bl - (1 - s * s) * D2(TH))[:, None].astype(np.float32)
    ix = np.clip((sf - z + 24) * (4095 / 48), 0, 4095).astype(np.int32); a, b = _luts(); out = np.where(m[:, :, None], a[ix], b[ix]).astype(np.uint8)
    cap = 90 - (y + 0.5) / TH * 180; lon = (np.arange(TW) + 0.5) / TW * 360 - 180; ice = m & ((cap < -62)[:, None] | ((cap > 60)[:, None] & ((lon > -57) & (lon < -18))[None, :]) | ((cap > 73)[:, None] & ((lon > -72) & (lon < -10))[None, :])) & (sf < z); out[ice, :3] = (245, 241, 230)
    for la in range(-60, 61, 30): out[int((90 - la) / 180 * TH), :, :3] = (out[int((90 - la) / 180 * TH), :, :3] * 0.82).astype(np.uint8)
    for lo in range(0, TW, TW // 12): out[:, lo, :3] = (out[:, lo, :3] * 0.82).astype(np.uint8)
    out = np.ascontiguousarray(out); return out, skia.Image.fromarray(out, colorType=skia.kRGBA_8888_ColorType, copy=True)
def flood(s): return _flood(int(round(clamp(s) * 80)))

# ------------------------------------------------------------------ paper globe and map
_G = {}
def _maps(R, tilt):
    k = (R, tilt)
    if k not in _G:
        if len(_G) > 12: _G.clear()
        nx, ny, nz, _ = geo._disk(R); tr = math.radians(tilt); y2 = ny * math.cos(tr) + nz * math.sin(tr); z2 = -ny * math.sin(tr) + nz * math.cos(tr)
        _G[k] = ((np.arctan2(nx, z2) / (2 * np.pi) + 0.5).astype(np.float32) * TW, ((0.5 - np.arcsin(np.clip(y2, -1, 1)) / np.pi) * TH).astype(np.float32))
    return _G[k]
@lru_cache(maxsize=130)
def _shade(R, ang, elev):
    nx, ny, nz, _ = geo._disk(R); la, le = math.radians(ang * 3), math.radians(elev); L = (math.sin(la) * math.cos(le), math.sin(le), math.cos(la) * math.cos(le))
    lam = nx * L[0] + ny * L[1] + nz * L[2]; n = np.clip(0.5 - lam * R / 5, 0, 1); al = 0.72 * n + 0.14 * np.clip(0.45 - lam, 0, 0.45) / 0.45 * (1 - n)
    o = np.zeros((2 * R, 2 * R, 4), np.uint8); o[:, :, 0], o[:, :, 1], o[:, :, 2] = (9 * al), (24 * al), (48 * al); o[:, :, 3] = al * 255
    return skia.Image.fromarray(np.ascontiguousarray(o), colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType, copy=True)
def pg(c, x, y, R, rot, tilt=14, s=1.0, sun=-62, elev=12, shadow=True, rim=True):
    """paper globe. rot = longitude facing us (decrease it to spin east), s = spin left (1 = today's sea, 0 = stopped), sun = light angle
    in degrees around the vertical axis (-90 left, 0 face-on, None = fully lit)."""
    R = max(4, int(R) // 4 * 4); r = R if R <= 320 else 320 if R < 480 else 440; mx, my = _maps(r, tilt)
    im = cv2.remap(flood(s)[0], (mx + (rot % 360) / 360 * TW) % TW, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
    if shadow: circle(c, x + 0.03 * R, y + 0.06 * R, R * 1.02, "#000000", 0.28)
    D = skia.Rect.MakeXYWH(x - R, y - R, 2 * R, 2 * R); c.save(); p = skia.Path(); p.addCircle(x, y, R); c.clipPath(p, doAntiAlias=True)
    c.drawImageRect(skia.Image.fromarray(im, colorType=skia.kRGBA_8888_ColorType, copy=False), D, LINR)
    if sun is not None: c.drawImageRect(_shade(r, int(round((sun % 360) / 3)) % 120, elev), D, LINR)
    c.restore()
    if rim: circle(c, x, y, R, CREAM, 1, stroke=max(3, R * 0.022))
gxy = geo.globe_xy

def sheet(c, x, y, w, h, r=14, colr=CREAM, a=1.0):
    rrect(c, x + 8, y + 12, w, h, r, "#000000", 0.3 * a); rrect(c, x, y, w, h, r, colr, a)
def pmap(c, x, y, w, s=1.0, night=None, view=(-180, -90, 180, 90), frame=16):
    """flat paper map; x, y = top left, w = width; night = longitude where it is noon (half the map goes dark). returns lonlat -> xy"""
    lo0, la0, lo1, la1 = view; h = w * (la1 - la0) / (lo1 - lo0); k = TW / 360
    if frame: sheet(c, x - frame, y - frame, w + 2 * frame, h + 2 * frame, 10)
    D = skia.Rect.MakeXYWH(x, y, w, h)
    c.save(); c.clipRect(D)
    c.drawImageRect(flood(s)[1], skia.Rect.MakeLTRB((lo0 + 180) * k, (90 - la1) * k, (lo1 + 180) * k, (90 - la0) * k), D, LINR)
    if night is not None:
        for o in (-360, 0, 360):
            xa = x + (night + 90 + o - lo0) / (lo1 - lo0) * w; rect(c, xa, y, w * 180 / (lo1 - lo0), h, "#091a33", 0.62); line(c, xa, y, xa, y + h, ACCENT, 5, 0.9); line(c, xa + w * 180 / (lo1 - lo0), y, xa + w * 180 / (lo1 - lo0), y + h, OCHRE, 5, 0.6)
    c.restore(); return lambda lon, lat: (x + (lon - lo0) / (lo1 - lo0) * w, y + (la1 - lat) / (la1 - la0) * h)

# ------------------------------------------------------------------ props
_DL = {}
def dial(c, x, y, r, f, lab="km/h at the equator", val=None, a=1.0):
    """the spin dial: 0..1 of today's spin"""
    r = int(r)
    if r not in _DL:
        su = buf(2.3 * r, 2.3 * r, False); d = su.getCanvas(); d.clear(skia.ColorTRANSPARENT); o = 1.15 * r
        circle(d, o + 0.02 * r, o + 0.05 * r, r, "#000000", 0.32); circle(d, o, o, r, TERRA); circle(d, o, o, 0.91 * r, CREAM); circle(d, o, o, 0.88 * r, INK, 0.5, stroke=2)
        for k in range(41):
            an = math.radians(150 + 240 * k / 40); big = k % 5 == 0; q = 0.68 if big else 0.75; line(d, o + math.cos(an) * q * r, o + math.sin(an) * q * r, o + math.cos(an) * 0.82 * r, o + math.sin(an) * 0.82 * r, RED if k < 5 else INK, r * (0.028 if big else 0.012))
        _DL[r] = su.makeImageSnapshot()
    with Layer(c, a):
        c.drawImage(_DL[r], x - 1.15 * r, y - 1.15 * r); an = math.radians(150 + 240 * clamp(f, 0, 1.06))
        c.drawPath(poly([(x + math.cos(an) * 0.74 * r, y + math.sin(an) * 0.74 * r), (x + math.cos(an + 1.57) * 0.05 * r, y + math.sin(an + 1.57) * 0.05 * r), (x - math.cos(an) * 0.15 * r, y - math.sin(an) * 0.15 * r), (x - math.cos(an + 1.57) * 0.05 * r, y - math.sin(an + 1.57) * 0.05 * r)]), paint(RED))
        circle(c, x, y, 0.09 * r, INK); T(c, val if val is not None else f"{int(round(EQ * f)) if f < 0.97 else EQ:,}", x, y + 0.36 * r, 0.33 * r, INK, 1, 1.2 * r, stroke_col=None)
        if lab: tag(c, lab, x, y + 1.02 * r, 1, max(34, 0.13 * r), "ink")

def doll(c, x, y, h, shirt=TERRA, pose="stand", t=0.0, flip=1, rot=0.0, a=1.0, skin="#8a5a3c"):
    """cut-paper you, feet at (x, y), white paper edge"""
    if a <= 0: return
    s = math.sin(t * 6.5); L = {"walk": [(-2, -38, -13 * s, -3), (2, -38, 13 * s, -3)], "sit": [(-2, -36, 18, -34), (18, -34, 19, -4)], "fly": [(-3, -38, -16 + 3 * s, -6), (3, -38, -4 + 3 * s, -2)]}.get(pose, [(-6, -38, -8, -3), (6, -38, 8, -3)])
    A = {"walk": [(0, -70, 12 * s, -46), (0, -70, -12 * s, -46)], "sit": [(0, -68, 20, -54)], "fly": [(-8, -70, 24, -92 + 4 * s), (8, -70, 30, -78 - 4 * s)], "wave": [(-11, -70, -19, -42), (11, -70, 25, -98 + 5 * s)], "point": [(-11, -70, -19, -42), (11, -70, 38, -80)],
         "up": [(-11, -70, -24, -100 + 3 * s), (11, -70, 24, -100 - 3 * s)], "cup": [(-11, -70, -19, -42), (9, -68, 24, -66)]}.get(pose, [(-11, -70, -19, -42), (11, -70, 19, -42)])
    with Layer(c, a):
        c.save(); c.translate(x, y); c.rotate(rot); c.scale(flip * h / 104, h / 104)
        for o in (7, 0):
            e = o > 0
            for q in L: line(c, *q, "#fffaf0" if e else "#24424a", 11 + o)
            for q in L: oval(c, q[2] + 3, q[3], 8 + o / 2, 4.5 + o / 2, "#fffaf0" if e else INK)
            line(c, 0, -68, 0, -42, "#fffaf0" if e else shirt, 26 + o)
            for q in A: line(c, *q, "#fffaf0" if e else mix(shirt, "#000000", 0.14), 9 + o); circle(c, q[2], q[3], 5 + o / 2, "#fffaf0" if e else skin)
            circle(c, 1, -91, 12 + o / 2, "#fffaf0" if e else skin)
        hp = skia.Path(); hp.addArc(skia.Rect.MakeLTRB(-13, -106, 14, -80), 165, 190); hp.close(); c.drawPath(hp, paint("#2a1a18")); circle(c, 8, -90, 1.8, "#2a1a18")
        if pose == "cup": rrect(c, 22, -74, 12, 11, 3, "#fffaf0"); rrect(c, 22, -74, 12, 4, 2, "#a5602c")
        c.restore()

def waves(c, w, y, h, t, colr=SEA, amp=14, n=3, spd=40, step=None):
    for k in range(n):
        yy = y + k * (step or amp * 1.9); cl = mix(colr, "#07262c", k / max(1, n) * 0.55); p = skia.Path(); p.moveTo(-20, h + 5); wl = 9 * amp * (1 + 0.15 * k); off = (t * spd * (1 + 0.4 * k) * (-1) ** k) % wl; x = -wl * 2 + off; p.lineTo(x, yy)
        while x < w + wl: p.quadTo(x + wl / 4, yy - amp * 1.5, x + wl / 2, yy); p.quadTo(x + wl * 0.75, yy + amp * 1.1, x + wl, yy); x += wl
        p.lineTo(w + 2 * wl, h + 5); p.close(); c.save(); c.translate(0, -5); c.drawPath(p, paint(mix(cl, CREAM, 0.6))); c.restore(); c.drawPath(p, paint(cl))
def land(c, w, y, h, colr, seed=1, amp=30, freq=1.0): hills(c, w, y - 5, amp, mix(colr, CREAM, 0.55), seed, H=h, freq=freq); hills(c, w, y, amp, colr, seed, H=h, freq=freq)

def psun(c, x, y, r, t, a=1.0):
    with Layer(c, a):
        c.save(); c.translate(x, y); c.rotate(t * 8)
        for k in range(16): c.rotate(22.5); c.drawPath(poly([(-r * 0.17, -r * 1.08), (0, -r * (1.5 if k % 2 else 1.32)), (r * 0.17, -r * 1.08)]), paint(OCHRE))
        c.restore(); circle(c, x, y, r, "#fffaf0"); circle(c, x, y, r * 0.93, ACCENT)
def pmoon(c, x, y, r, mask=0.0, look=0.0):
    circle(c, x + 4, y + 7, r, "#000000", 0.3); circle(c, x, y, r, "#fffaf0"); circle(c, x, y, r * 0.94, "#d9d3c4")
    for dx, dy, k in ((-0.4, -0.52, 0.16), (0.42, -0.5, 0.11), (0.1, 0.55, 0.2), (-0.48, 0.42, 0.12), (0.56, 0.34, 0.1)): circle(c, x + dx * r, y + dy * r, k * r, "#b9b09c")
    if mask > 0:
        for sg in (-1, 1): oval(c, x + sg * 0.36 * r, y - 0.05 * r, 0.36 * r * mask, 0.22 * r * mask, INK); oval(c, x + sg * 0.36 * r, y - 0.05 * r, 0.17 * r * mask, 0.12 * r * mask, "#fffaf0"); circle(c, x + (sg * 0.36 + look * 0.08) * r, y - 0.05 * r, 0.075 * r * mask, INK)
        rect(c, x - 0.95 * r, y - 0.11 * r, 1.9 * r, 0.1 * r, INK, 0.0); line(c, x - 0.72 * r, y - 0.07 * r, x - 0.93 * r, y - 0.12 * r, INK, 0.08 * r); line(c, x + 0.72 * r, y - 0.07 * r, x + 0.93 * r, y - 0.12 * r, INK, 0.08 * r)

def city(c, x, y, s, seed=2, n=7, lean=0.0, gone=0.0, t=0.0):
    rng = random.Random(seed); X = x
    for k in range(n):
        w, h = rng.uniform(0.5, 0.85) * s, rng.uniform(0.9, 2.3) * s; cl = [TERRA, SAND, "#5a9d97", OCHRE, "#b0502f"][k % 5]
        g = clamp(gone * 1.6 - k * 0.08) if gone else 0; c.save(); c.translate(X + g * g * 2200, y - g * 260); c.rotate(lean * (0.6 + 0.4 * math.sin(t * 9 + k)) + g * 130)
        rect(c, -3, -h - 3, w + 6, h + 3, "#fffaf0"); rect(c, 0, -h, w, h, cl)
        for r in range(int(h / (0.34 * s))):
            for q in (0.2, 0.6): rect(c, q * w, -h + (0.14 + r * 0.32) * s, 0.2 * w, 0.14 * s, "#fff3cf" if (r + k) % 3 else INK, 0.9)
        c.restore(); X += w + 0.12 * s
def ptree(c, x, y, h, lean=0.0, leaf="#3d8a72"):
    c.save(); c.translate(x, y); c.rotate(lean); line(c, 0, 0, 0, -0.5 * h, "#7a4a2f", 0.08 * h)
    for dy, w in ((-0.35, 0.34), (-0.58, 0.27), (-0.8, 0.19)): c.drawPath(poly([(-w * h, dy * h), (0, (dy - 0.32) * h), (w * h, dy * h)]), paint(CREAM, 1, stroke=5)); c.drawPath(poly([(-w * h, dy * h), (0, (dy - 0.32) * h), (w * h, dy * h)]), paint(leaf))
    c.restore()
def wind(c, w, y0, y1, t, n=14, spd=1500, a=0.8, colr="#ffffff", lw=6, seed=3):
    rng = random.Random(seed)
    for k in range(n):
        L = rng.uniform(140, 420); x = (rng.random() * (w + 900) + t * spd * rng.uniform(0.7, 1.2)) % (w + 900) - 450; y = rng.uniform(y0, y1); line(c, x, y, x + L, y, colr, lw * rng.uniform(0.5, 1.1), a * rng.uniform(0.35, 1))
def armchair(c, x, y, s):
    for o, cl in ((7, "#fffaf0"), (0, "#3f8f8b")): rrect(c, x - 0.62 * s - o, y - 1.12 * s - o, 0.42 * s + 2 * o, 1.05 * s + 2 * o, 24, cl); rrect(c, x - 0.6 * s - o, y - 0.5 * s - o, 1.18 * s + 2 * o, 0.42 * s + 2 * o, 24, cl)
    rrect(c, x - 0.32 * s, y - 0.66 * s, 0.86 * s, 0.2 * s, 18, "#63b0a8"); line(c, x - 0.45 * s, y - 0.06 * s, x - 0.45 * s, y, INK, 0.07 * s); line(c, x + 0.45 * s, y - 0.06 * s, x + 0.45 * s, y, INK, 0.07 * s)
def lever(c, x, y, s, p, lab="BRAKE"):
    """a big hand brake; p = 0 up .. 1 pulled"""
    an = math.radians(lerp(-68, -8, p)); sheet(c, x - 0.75 * s, y - 0.12 * s, 1.5 * s, 0.5 * s, 14, TERRA); T(c, lab, x, y + 0.17 * s, 0.24 * s, CREAM, 1, 1.3 * s, stroke_col=None)
    ex, ey = x + math.cos(an) * 1.35 * s, y + math.sin(an) * 1.35 * s
    for o, cl in ((10, "#fffaf0"), (0, INK)): line(c, x, y - 0.1 * s, ex, ey - 0.1 * s, cl, 0.13 * s + o)
    for o, cl in ((10, "#fffaf0"), (0, RED)): line(c, lerp(x, ex, 0.72), lerp(y, ey, 0.72) - 0.1 * s, ex, ey - 0.1 * s, cl, 0.22 * s + o)
    circle(c, x, y - 0.1 * s, 0.14 * s, OCHRE)
def curve(c, pts, colr, w, a=1.0, head=True, p=1.0, dash=None):
    """polyline arrow revealed to fraction p"""
    if p <= 0.02: return
    n = max(2, int(len(pts) * clamp(p))); q = pts[:n]; c.drawPath(poly(q, False), paint(colr, a, stroke=w, dash=dash))
    if head: (x0, y0), (x1, y1) = q[-2], q[-1]; an = math.atan2(y1 - y0, x1 - x0); h = w * 2.6; c.drawPath(poly([(x1 + math.cos(an) * h, y1 + math.sin(an) * h), (x1 + math.cos(an + 2.2) * h, y1 + math.sin(an + 2.2) * h), (x1 + math.cos(an - 2.2) * h, y1 + math.sin(an - 2.2) * h)]), paint(colr, a))
def arc(x, y, rx, ry, a0, a1, n=40): return [(x + math.cos(math.radians(lerp(a0, a1, k / n))) * rx, y + math.sin(math.radians(lerp(a0, a1, k / n))) * ry) for k in range(n + 1)]
def eastarrow(c, x, y, R, t, a=1.0, colr=ACCENT, p=1.0): curve(c, arc(x, y + 0.02 * R, 1.13 * R, 0.3 * R, 168, 22), colr, max(8, 0.045 * R), a, p=p)
def rev(t, om, t0, d): """angle turned by a wheel at om deg/s that brakes to rest from t0 over d"""; return om * (t if t < t0 else t0 + (lambda q: q - q * q / (2 * d))(min(t - t0, d)))
def section(c, x, y, R, s, lab=False):
    """slice through a (hugely exaggerated) Earth: rock keeps its bulge, water follows the spin s"""
    wx, wy = lerp(1.05, 1.24, s) * R, lerp(1.05, 0.96, s) * R; oval(c, x + 6, y + 12, max(wx, 1.14 * R), wy, "#000000", 0.25); oval(c, x, y, wx, wy, CREAM, stroke=10); oval(c, x, y, wx, wy, SEA)
    for k, cl in ((1.0, TERRA), (0.8, "#c4552f"), (0.55, OCHRE), (0.28, CREAM)): oval(c, x, y, 1.14 * R * k, 0.86 * R * k, cl)
    line(c, x, y - 1.2 * R, x, y + 1.2 * R, CREAM, 6, 0.8, dash=([18, 14], 0))
def slab(c, x, y, w, h, colr, p, right=None, left=None, size=44):
    """horizontal paper bar growing with p, label to its left, value at its tip"""
    if p <= 0: return
    q = max(min(h, w), w * eout(p)); sheet(c, x, y - h / 2, q, h, 8, colr)
    if left: T(c, left, x - 24, y, size, CREAM, clamp(p * 3), align="r", maxw=420)
    if right: T(c, right, x + q + 26, y, size * 1.15, ACCENT, clamp(p * 3), align="l", maxw=520)

# ------------------------------------------------------------------ cards and titles
def ns13_card(c, W_, H_, t, S):
    o = S.opts; bg(c, "table"); f = o["spin"]; pg(c, 380, 560, 420, 20 - 60 * t * f, 14, o.get("sea", f), sun=-70)
    dial(c, 1640, 890, 150, f + 0.015 * math.sin(t * 17) * (f > 0), None); p = eout(prog(t, 0, 0.35)); tag(c, o["label"], 1300, 285, prog(t, 0.05, 0.35), 44, "terra", -2)
    ws = o["text"].split(); k = min(range(1, len(ws)), key=lambda j: abs(len(" ".join(ws[:j])) - len(" ".join(ws[j:]))))
    for i, s in enumerate((" ".join(ws[:k]), " ".join(ws[k:]))): T(c, s, 1300 + (1 - p) * 90, 410 + i * 140, 140, (CREAM, ACCENT)[i], p, 1090)
def ns13_title(c, W_, H_, t, S):
    o = S.opts; bg(c, "table"); st = 1.3; r = rev(t, 90, st, 0.5); f = 1 - ease(prog(t, st, 0.45)); sh = 9 * math.sin(t * 60) * (1 - prog(t, st + 0.35, 0.4)) * (t > st + 0.35)
    c.save(); c.translate(sh, 0); pg(c, 960, 370, 330, 30 - r, 14, 1.0, sun=-90, elev=0); eastarrow(c, 960, 370, 330, t, f); c.restore()
    dial(c, 1610, 300, 190, f, None); p = eout(prog(t, 0.1, 0.35)); T(c, o["l1"], 960, 790 + 40 * (1 - p), 130, CREAM, p, 1700); p = eout(prog(t, st, 0.3)); T(c, o["l2"], 960, 945 + 40 * (1 - p), 160, ACCENT, p, 1760)

# ================================================================== PANELS: hook, rules
def h_sit(c, t, v):
    z = v(0.42, 0.9); z = ease(z)
    if z < 1:
        bg(c, "cream"); rect(c, 0, 830, W, 250, "#b0683c"); rect(c, 0, 830, W, 10, CREAM); sheet(c, 1180, 180, 420, 330, 8, "#9fd0cc"); psun(c, 1390 + 6 * t, 330, 54, t); oval(c, 960, 850, 420, 34, TERRA)
        armchair(c, 900, 850, 400); doll(c, 890, 842, 560, TERRA, "sit"); line(c, 480, 850, 480, 420, INK, 14); c.drawPath(poly([(390, 430), (430, 300), (530, 300), (570, 430)]), paint(OCHRE))
        for k in range(3): q = (t * 0.4 + k / 3) % 1; circle(c, 1012 + 8 * math.sin(q * 9), 520 - 90 * q, 9 + 14 * q, "#ffffff", 0.5 * (1 - q))
        tag(c, "SITTING STILL?", 420, 160, v(0.05), 60, "terra", -3)
    if z > 0:
        c.save(); R = lerp(20, 1500, z); q = skia.Path(); q.addCircle(960, 620, R); c.clipPath(q, doAntiAlias=True); bg(c, "table"); rot = 40 - 70 * t; k = lerp(0.6, 1, z); pg(c, 760, 550, 420 * k, rot, 10); eastarrow(c, 760, 550, 420 * k, t)
        x, y = gxy(rot + 25, 0, 760, 550, 420 * k, rot, 10)[:2]; armchair(c, x, y, 90); doll(c, x, y - 2, 126, TERRA, "sit"); dial(c, 1540, 480, 280 * k, ease(v(0.55, 1.2))); tag(c, "EAST", 1280, 900, v(0.6), 52, "gold"); c.restore()
def h_fast(c, t, v):
    bg(c, "table"); rot = 140 - 80 * t; pg(c, 520, 540, 420, rot, 8); eastarrow(c, 520, 540, 420, t); f = 1 + 0.012 * math.sin(t * 15); dial(c, 1390, 420, 330, f * ease(v(0.02, 1.4)))
    tag(c, "THE EQUATOR", 520, 100, v(0.0), 46, "terra", -2); p = v(0.62)
    if p > 0: slab(c, 1050, 880, 610 * 1235 / 1670, 54, "#63b0a8", p, "SOUND"); slab(c, 1050, 970, 610, 54, TERRA, v(0.68), "YOU")
def h_stop(c, t, v):
    bg(c, "table"); st = v(0.62, 0.25); T0 = 1.3; sh = 14 * math.sin(t * 70) * (st > 0) * (1 - v(0.8, 0.5)); c.save(); c.translate(sh, 0); pg(c, 860, 540, 400, 0 - 80 * min(t, 1.75), 8, sun=-90, elev=0); c.restore(); dial(c, 1610, 540, 250, 1 - st); lever(c, 230, 760, 190, st)
    if st > 0: circle(c, 860, 540, 420 + 260 * v(0.62, 0.6), CREAM, 0.8 * (1 - v(0.62, 0.6)), stroke=14)
def r_two(c, t, v):
    bg(c, "table"); f = 1 - v(0.72, 0.25); pg(c, 700, 540, 380, 60 - 80 * min(t, 4.6), 10); eastarrow(c, 700, 540, 380, t, f); lever(c, 1380, 620, 300, ease(v(0.7, 0.25))); tag(c, "WAY ONE", 1430, 170, v(0.3), 60, "terra", -3); tag(c, "STOPS IN ONE SECOND", 1430, 290, v(0.62), 54, "cream", 1)
def r_gentle(c, t, v):
    bg(c, "cream"); a = rev(t, 380, 0.4, 5); x, y, r = 700, 540, 360
    for o, cl in ((44, INK), (22, "#63b0a8")): circle(c, x, y, r, cl, stroke=o)
    for k in range(14): an = math.radians(a + k * 360 / 14); line(c, x, y, x + math.cos(an) * r, y + math.sin(an) * r, INK, 5, 0.8)
    an = math.radians(a); circle(c, x + math.cos(an) * r * 0.8, y + math.sin(an) * r * 0.8, 26, RED); pg(c, x, y, 150, -a, 10); line(c, x, y + 380, x, 1080, INK, 34)
    dial(c, 1420, 640, 270, 1 - ease(clamp(t / 4.4))); tag(c, "WAY TWO", 1420, 170, v(0.0), 60, "terra", 3); tag(c, "THE SPIN FADES OUT", 1420, 285, v(0.4), 54, "cream", -1)
def bits(c, w, y0, y1, t, spd=900, n=9, seed=4, k=1.0):
    rng = random.Random(seed)
    for i in range(n):
        x = (rng.random() * (w + 400) + t * spd * rng.uniform(0.7, 1.2)) % (w + 400) - 200; y = rng.uniform(y0, y1); s = rng.uniform(34, 62) * k; c.save(); c.translate(x, y + 18 * math.sin(t * 5 + i)); c.rotate(t * 260 * rng.uniform(0.5, 1.4) + i * 50); q = i % 5
        if q == 0: rrect(c, -s, -0.7 * s, 2 * s, 1.4 * s, 8, "#fffaf0"); rrect(c, -0.88 * s, -0.55 * s, 1.76 * s, 1.1 * s, 6, "#63b0a8")
        elif q == 1: rrect(c, -0.6 * s, -s, 1.2 * s, 0.9 * s, 8, "#fffaf0", stroke=8); rrect(c, -0.6 * s, -s, 1.2 * s, 0.9 * s, 8, TERRA); line(c, -0.5 * s, 0, -0.5 * s, 0.8 * s, INK, 8); line(c, 0.5 * s, 0, 0.5 * s, 0.8 * s, INK, 8)
        elif q == 2: rrect(c, -0.5 * s, -0.4 * s, s, 0.9 * s, 12, "#fffaf0"); circle(c, 0.6 * s, 0, 0.26 * s, "#fffaf0", stroke=9)
        elif q == 3: c.drawPath(poly([(-s, 0.4 * s), (0, -0.7 * s), (s, 0.4 * s)]), paint("#b0502f")); c.drawPath(poly([(-s, 0.4 * s), (0, -0.7 * s), (s, 0.4 * s)]), paint("#fffaf0", stroke=6))
        else: circle(c, 0, 0, 0.6 * s, OCHRE); circle(c, 0, 0, 0.6 * s, "#fffaf0", stroke=6); line(c, -0.6 * s, 0, 0.6 * s, 0, "#fffaf0", 5)
        c.restore()
def r_mess(c, t, v):
    bg(c, "table"); sheet(c, 60, 130, 880, 820); c.save(); c.clipRect(skia.Rect.MakeXYWH(80, 150, 840, 780)); c.translate(80, 150); c.drawImage(bg_img("day", 840, 780), 0, 0); land(c, 840, 620, 780, "#c4552f", 3, 20); city(c, 90, 640, 110, 4, 6, 5, 0, t); wind(c, 840, 60, 600, t, 12); bits(c, 840, 90, 560, t, 800, 8, k=0.9); c.restore()
    tag(c, "ONE: A MESS", 500, 100, v(0.0), 56, "terra", -2); pmap(c, 990, 330, 860, 1 - 0.999 * ease(v(0.45, 2.2))); tag(c, "TWO: A NEW MAP", 1420, 210, v(0.45), 56, "gold", 2); ill(c, p=v(0.55))
def r_keep(c, t, v):
    bg(c, "cream"); x, y = 660, 620; w = 7 * math.sin(t * 4)
    c.save(); c.translate(x, y + 330); c.rotate(w); oval(c, 0, 0, 180, 20, "#000000", 0.2); c.drawPath(poly([(-270, -330), (270, -330), (0, 0)]), paint("#fffaf0", stroke=12)); c.drawPath(poly([(-270, -330), (270, -330), (0, 0)]), paint(TERRA))
    for k in range(5): q = ((k / 5 + t * 1.1) % 1) * 2 - 1; c.drawPath(poly([(q * 270 - 26, -330), (q * 270 + 26, -330), (0, 0)]), paint(OCHRE, 0.9 * (1 - abs(q))))
    pg(c, 0, -420, 250, -170 * t, 10); line(c, 0, -670, 0, -730, INK, 18); c.restore()
    p = v(0.2); tag(c, "SPINNING THINGS KEEP SPINNING", 1390, 300, p, 48, "ink", 2); q = v(0.42); 
    if q > 0: arrow(c, 1300 - 180 * eout(q), 560, 1010 - 60 * eout(q), 560, RED, 34); tag(c, "UNLESS SOMETHING PUSHES", 1390, 470, q, 46, "terra", -1)
    if v(0.7) > 0: dial(c, 1470, 790, 200, 0.75 + 0.27 * ease(v(0.7, 1.0)), None, val="HUGE", a=v(0.7))
def r_energy(c, t, v):
    bg(c, "night"); psun(c, 230, 420, 170, t)
    for k in range(7):
        y = 300 + 45 * k; q = (t * 1.5 + k * 0.37) % 1; line(c, lerp(420, 900, q), y + 60, lerp(420, 900, q) + 120, y + 60, ACCENT, 12, math.sin(math.pi * q))
    pg(c, 1240, 440, 270, 60 - 70 * t, 12); n = 38800 * ease(v(0.42, 3.2)); T(c, f"{int(n / 100) * 100:,} YEARS OF SUNLIGHT", 960, 850, 120, ACCENT, 1, 1500)
    rrect(c, 260, 940, 1400, 34, 17, "#ffffff", 0.18); rrect(c, 260, 940, max(34, 1400 * n / 38800), 34, 17, TERRA); tag(c, "ENERGY IN EARTH'S SPIN", 1240, 100, v(0.05), 50, "cream", -1); math_(c, v(0.05), 0, 60)
def r_brake(c, t, v):
    bg(c, "table"); p = ease(v(0.72, 0.3)); lever(c, 830, 760, 430, p); s = 5 * math.sin(t * 40) * v(0.4) * (1 - p); doll(c, 420 + s, 930, 620, OCHRE, "point"); tag(c, "SEATBELTS ON", 520, 170, v(0.05), 64, "terra", -3); dial(c, 1660, 270, 200, 1 - p)

# ================================================================== the sudden stop
def s_ground(c, t, v):
    bg(c, "day"); st = 2.2; x = 260 * min(t, st); d = max(0, t - st); [cloud(c, (300 + 700 * k - 1.6 * x) % 2300 - 150, 150 + 90 * k, 70, "#fffaf0", 0.9) for k in range(3)]; c.save(); c.translate(-x, 0); land(c, W * 1.5, 700, H, "#63a39a", 5, 60, 1.5); c.restore(); go = 780 * eout(min(d, 1.2) * 0.75) if d > 0 else 0
    rect(c, 0, 820, W, 260, TERRA); rect(c, 0, 814, W, 10, CREAM)
    for k in range(9): X = k * 260 - 100; rect(c, X, 900, 130, 18, CREAM, 0.8); ptree(c, X + 40, 822, 190)
    tag(c, "GROUND: STOPPED" if d > 0 else "GROUND: MOVING EAST", 420, 1000, 1, 50, "ink" if d <= 0 else "terra"); doll(c, 640 + go, 822 - 60 * math.sin(math.pi * clamp(d / 1.2)), 420, OCHRE, "fly" if d > 0 else "stand", t, rot=22 * eout(d)); arrow(c, 1380, 180, 1680, 180, INK, 24); T(c, "EAST", 1330, 180, 90, INK, align="r", stroke_col=None)
    if d > 0: wind(c, 640 + go - 60, 500, 760, t, 5, 900, 0.7)
def s_bus(c, t, v):
    q = v(0.62, 0.5); bg(c, "day"); st = 1.7; d = max(0, t - st); x = 900 * min(t, st) + 900 * (min(d, 0.35) - min(d, 0.35) ** 2 / 0.7); land(c, W, 720, H, "#63a39a", 7, 36)
    for k in range(6): ptree(c, (k * 400 - x) % (W + 400) - 200, 800, 210)
    rect(c, 0, 800, W, 280, "#39555b"); [rect(c, (k * 320 - x) % (W + 320) - 160, 920, 170, 16, CREAM) for k in range(7)]
    lean = 34 * math.sin(clamp(d / 0.9) * math.pi) ** 0.8 + 3 * math.sin(t * 9) * (d <= 0); c.save(); c.translate(0, 6 * math.sin(t * 22) * (d < 0.4)); bx, by = 420, 380; sheet(c, bx, by, 1080, 400, 40, OCHRE); rrect(c, bx + 36, by + 46, 1008, 190, 18, "#cfe8e2")
    c.save(); c.clipRect(skia.Rect.MakeXYWH(bx + 36, by + 46, 1008, 190))
    for k in range(4): doll(c, bx + 160 + 240 * k, by + 380, 340, [TERRA, "#3f8f8b", "#5a4a8a", "#b0502f"][k], "stand", t, rot=lean)
    c.restore(); rect(c, bx, by + 262, 1080, 16, CREAM); [(circle(c, bx + X, by + 410, 74, INK), circle(c, bx + X, by + 410, 34, CREAM)) for X in (230, 850)]; circle(c, bx + 1050, by + 330, 22, "#fff6c8"); c.restore()
    if q < 1: tag(c, "BRAKES!", 960, 220, prog(t, st, 0.3), 80, "terra", -3)
    if q > 0: c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, W * eout(q), H)); bg(c, "table"); pg(c, 860, 520, 420, 60, 10); [bits(c, W, 180, 860, t, 1100, 7, 9)]; arrow(c, 1380, 520, 1720, 520, ACCENT, 40); T(c, "EAST", 1540, 400, 110, ACCENT); tag(c, "SAME THING, BIGGER BUS", 860, 1000, v(0.72), 54, "cream"); c.restore()
CITY = [("SINGAPORE", 103.8, 1.35, 1670), ("NEW YORK", -74, 40.7, 1270), ("LONDON", 0, 51.5, 1040), ("REYKJAVIK", -21.9, 64.1, 730)]
def pin(c, x, y, s, p=1.0, colr=RED):
    if p > 0: k = s * eback(p); circle(c, x, y - k, 0.55 * k, "#fffaf0"); c.drawPath(poly([(x - 0.42 * k, y - 0.66 * k), (x, y), (x + 0.42 * k, y - 0.66 * k)]), paint(colr)); circle(c, x, y - k, 0.46 * k, colr); circle(c, x, y - k, 0.18 * k, "#fffaf0")
def s_sing(c, t, v):
    bg(c, "table"); rot = lerp(150, 104, eout(t / 1.6)) - 3 * t; pg(c, 640, 540, 440, rot, 6, sun=-40); [curve(c, arc(640, 540 + 440 * math.sin(math.radians(6)), 440, 46, 180, 0), ACCENT, 6, 0.8, False)]
    x, y, _ = gxy(103.8, 1.35, 640, 540, 440, rot, 6); pin(c, x, y, 90, v(0.45)); tag(c, "SINGAPORE", x + 40, y + 60, v(0.5), 50); dial(c, 1440, 520, 320, ease(v(0.5, 1.1))); tag(c, "FULL SPEED", 1440, 130, v(0.62), 60, "terra", 3)
def s_cities(c, t, v):
    bg(c, "table"); on = [0.0, 0.03, 0.36, 0.55]; x0 = 420; k = 1100 / 1670
    p = v(0.78)
    if p > 0: X = x0 + 900 * k; line(c, X, 130, X, 850 * eout(p) + 60, CREAM, 6, 0.9, dash=([20, 14], -t * 40)); tag(c, "AIRLINER CRUISE: ABOUT 900", X, 960, p, 46, "ink")
    for i, (n, lo, la, sp) in enumerate(CITY): y = 230 + 175 * i; p = 1.0 if i == 0 else v(on[i], 0.8); (p > 0) and slab(c, x0, y, sp * k, 92, [TERRA, OCHRE, "#63b0a8", SAND][i], p, f"{sp:,}", n, 54); (p > 0) and doll(c, x0 + max(60, sp * k * eout(p)) - 60, y + 40, 124, "#24424a", "fly", t + i)
    tag(c, "GROUND SPEED, KM/H", 960, 80, 1, 44, "cream")
def s_lap(c, t, v):
    bg(c, "table"); x, y, R, ti = 760, 560, 430, 52; a = 38 * t; pg(c, x, y, R, -a, ti, sun=-50, elev=30)
    for k, (la, cl) in enumerate(((0, ACCENT), (40.7, TERRA), (64, CREAM), (82, "#9fe0d6"))):
        pts = [gxy(l, la, x, y, R, 0, ti) for l in range(0, 361, 8)]; seg = []
        for px, py, vi in pts + [(0, 0, False)]:
            if vi: seg.append((px, py))
            else: (len(seg) > 1) and c.drawPath(poly(seg, False), paint(cl, 1, stroke=9)); seg = []
        (len(seg) > 1) and c.drawPath(poly(seg, False), paint(cl, 1, stroke=9)); px, py, vi = gxy(((a - 70 + 180) % 360) - 180, la, x, y, R, 0, ti); vi and doll(c, px, py + 6, 120, [TERRA, "#3f8f8b", "#5a4a8a", RED][k], "walk", t * 1.6)
    tag(c, "ONE LAP = ONE DAY", 1480, 200, v(0.2), 56, "terra", 2)
    for k, (s, w, cl) in enumerate((("EQUATOR", 520, ACCENT), ("NEW YORK", 394, TERRA), ("REYKJAVIK", 228, CREAM), ("NEAR THE POLE", 72, "#9fe0d6"))): p = v(0.45 + 0.08 * k, 0.6); (p > 0) and (T(c, s, 1260, 400 + 140 * k, 40, cl, p, align="l"), rrect(c, 1260, 435 + 140 * k, w * eout(p), 26, 13, cl))
def s_orbit(c, t, v):
    bg(c, "night"); x, y, R = 640, 1320, 900; pg(c, x, y, R, 20, 30, sun=-30, elev=40); a = -70 + t * 24
    c.drawCircle(x, y, R + 330, paint(CREAM, 0.6, stroke=5, dash=([26, 18], 0))); an = math.radians(-128 + 24 * t); circle(c, x + math.cos(an) * (R + 330), y + math.sin(an) * (R + 330), 20, ACCENT); q = ease(v(0.6, 2.0)); an = math.radians(-104 + 11 * q); hh = R + 8 + 34 * math.sin(math.pi * q)
    doll(c, x + math.cos(an) * hh, y + math.sin(an) * hh, 170, OCHRE, "fly" if 0 < q < 1 else "stand", t, rot=math.degrees(an) + 90 + 30 * math.sin(math.pi * q)); tag(c, "NOPE", 640, 130, v(0.08), 76, "terra", -4)
    slab(c, 1230, 380, 560, 76, TERRA, v(0.26, 0.9)); T(c, "ORBIT: 28,000 KM/H", 1230, 300, 50, CREAM, v(0.26), align="l", maxw=640); slab(c, 1230, 580, 560 * 1670 / 28000, 76, ACCENT, v(0.6, 0.6)); T(c, "YOU: 1,670 AT MOST", 1230, 500, 50, CREAM, v(0.6), align="l", maxw=640)

def a_wind(c, t, v):
    bg(c, "dusk"); g = v(0.38, 1.6); s = min(1, t / 1.0); land(c, W, 800, H, "#3f7f7c", 6, 40); city(c, 160, 860, 210, 6, 8, 5 * s, ease(g) * 1.35, t); rect(c, 0, 860, W, 220, "#b0502f"); rect(c, 0, 854, W, 9, CREAM)
    for k in range(5): ptree(c, 260 + 390 * k, 862, 210, 30 * s + 8 * math.sin(t * 14 + k)) if g < 0.3 + 0.1 * k else None
    wind(c, W, 120, 850, t, 26, 2600, 0.9 * s, lw=8); (g > 0) and bits(c, W, 160, 780, t, 1700, 12, 8, 1.4); tag(c, "\"SCOUR THE SURFACE CLEAN\"", 960, 960, v(0.62), 62, "cream", -1); tag(c, "ASTRONOMY MAGAZINE", 960, 1035, v(0.68), 34, "ink")
def a_gust(c, t, v):
    bg(c, "table"); wind(c, W, 100, 1000, t, 14, 1900, 0.35); k = 1080 / 1670; slab(c, 440, 380, 408 * k, 130, "#63b0a8", v(0.02, 1.2), "408 km/h", "RECORD GUST", 56); slab(c, 440, 640, 1670 * k, 130, TERRA, v(0.66, 0.9), None, "THIS WIND", 56)
    p = v(0.8); T(c, "ABOUT 4 TIMES", 980, 640, 100, CREAM, p, 1000); [line(c, 440 + 408 * k * j, 560, 440 + 408 * k * j, 720, INK, 6, p) for j in (1, 2, 3, 4)]; tag(c, "OUTSIDE A TORNADO", 700, 250, v(0.18), 44, "ink"); tag(c, "AT THE EQUATOR", 980, 830, v(0.6), 48, "gold")
def a_sea(c, t, v):
    bg(c, "table"); m = pmap(c, 210, 130, 1500, view=(-180, -72, 180, 78)); p = v(0.2, 1.2)
    for k in range(16): lo = [-170, -150, -135, -120, -45, -35, -28, -38, 60, 72, 85, -160, -145, -128, 62, 78][k]; la = [10, 30, -10, 0, 25, -5, 40, -30, -15, 0, -30, -30, 45, -40, 10, -25][k]; q = (t * 0.5 + k * 0.23) % 1; x, y = m(lo + 14 * q, la); arrow(c, x, y, x + 80, y, CREAM, 11, math.sin(math.pi * q) * p)
    for i, (lab, pts) in enumerate((("AMERICAS", [(-126, 48), (-122, 36), (-108, 22), (-88, 10), (-82, -4), (-78, -16), (-74, -32), (-77, -46)]), ("EUROPE", [(-10, 52), (-3, 46), (-11, 39)]), ("AFRICA", [(-13, 28), (-19, 14), (-6, 3), (7, -2), (11, -16), (15, -30)]))):
        g = v((0.62, 0.8, 0.9)[i], 0.7)
        if g > 0:
            q = [m(a, b) for a, b in pts]; pu = 6 * math.sin(t * 6); c.drawPath(poly(q, False), paint(CREAM, 1, stroke=(46 + pu) * g)); c.drawPath(poly(q, False), paint("#1b6a72", 1, stroke=(30 + pu) * g)); x, y = m(*((-150, 0), (-34, 53), (-36, 4))[i]); tag(c, lab, x + 20, y, g, 48, "terra")
    tag(c, "THE SEA KEEPS GOING EAST", 960, 985, v(0.12), 56, "cream", -1)
def a_pole(c, t, v):
    bg(c, "table"); z = lerp(1.0, 1.25, ease(clamp(t / 4))); pg(c, 960, 560, 400 * z, 20 - 22 * t, -88, sun=None); pin(c, 960, 560, 130, v(0.55)); tag(c, "SOUTH POLE", 960, 640, v(0.6), 64, "terra", -2); [curve(c, arc(960, 560, 455 * z, 455 * z, 200 + 22 * t + o, 270 + 22 * t + o), ACCENT, 14) for o in (0, 180)]
def mug(c, x, y, s, t):
    circle(c, x + 0.62 * s, y - 0.5 * s, 0.26 * s, "#fffaf0", stroke=0.12 * s); rrect(c, x - 0.5 * s, y - s, s, s, 0.14 * s, "#fffaf0"); rrect(c, x - 0.5 * s, y - 0.66 * s, s, 0.22 * s, 0, TERRA); oval(c, x, y - 0.97 * s, 0.46 * s, 0.09 * s, "#a5602c")
    for k in range(3): q = (t * 0.35 + k / 3) % 1; circle(c, x + (0.18 * math.sin(q * 8 + k)) * s, y - (1.1 + 0.8 * q) * s, (0.07 + 0.12 * q) * s, "#ffffff", 0.6 * (1 - q))
def a_tea(c, t, v):
    bg(c, "snow"); land(c, W, 520, H, "#cfe2de", 8, 22); st = 6.1; a = rev(t, 26, st, 0.4); x, y = 860, 760; oval(c, x + 6, y + 22, 640, 190, "#000000", 0.18); oval(c, x, y, 640, 185, "#fffaf0"); oval(c, x, y, 610, 172, "#e3ede6")
    for k in range(12): an = math.radians(a + 30 * k); line(c, x + math.cos(an) * 480, y + math.sin(an) * 136, x + math.cos(an) * 590, y + math.sin(an) * 166, "#5a9d97", 12)
    an = math.radians(a - 60); an += math.radians(150); its = sorted([(math.sin(an), 0), (math.sin(an + 2.6), 1), (0.05, 2)])
    for _, k in its:
        if k == 0: X, Y = x + math.cos(an) * 400, y + math.sin(an) * 110; line(c, X, Y, X, Y - 330, INK, 12); rrect(c, X, Y - 330, 150, 84, 4, TERRA)
        elif k == 1: X, Y = x + math.cos(an + 2.6) * 380, y + math.sin(an + 2.6) * 105; rrect(c, X - 150, Y - 150, 300, 120, 14, "#fffaf0"); rrect(c, X - 140, Y - 142, 280, 104, 12, TERRA); [rect(c, X - 110 + 62 * j, Y - 112, 36, 36, "#fff3cf") for j in range(4)]; [line(c, X + j, Y - 34, X + j, Y, INK, 12) for j in (-110, 110)]
        else: rrect(c, x - 130, y - 160, 260, 26, 10, "#b0683c"); [line(c, x + j, y - 140, x + j, y + 10, "#8a4a28", 16) for j in (-100, 100)]; mug(c, x, y - 160, 170, t)
    tag(c, "TURNS ONCE A DAY, ON THE SPOT", 860, 130, v(0.3), 54, "ink"); dial(c, 1640, 420, 190, 1 - ease(prog(t, st, 0.3)), "at the equator"); p = v(0.86); check(c, 1200, 480, 70, p, "#2f8f6a")
def a_sunc(c, t, v):
    bg(c, "snow"); st = 5.2; a = 240 - rev(t, 40, st, 0.6); X, Y = 960 + 760 * math.cos(math.radians(a)), 330 + 110 * math.sin(math.radians(a)); oval(c, 960, 330, 760, 110, TERRA, 0.8, stroke=6, dash=([26, 20], 0)); psun(c, X, Y, 78, t); land(c, W, 640, H, "#dbe9e4", 9, 26); land(c, W, 800, H, "#c3d9d3", 10, 20)
    doll(c, 800, 900, 400, TERRA, "stand"); doll(c, 1080, 905, 380, OCHRE, "point" if t > st + 0.4 else "stand", flip=1); p = v(0.82); tag(c, "WAIT. IS IT STUCK?", 1540, 540, p, 60, "cream", 2)
    wind(c, W, 560, 760, t, 6, 700, 0.6 * v(0.05))

# ================================================================== the gentle stop
def l_rewind(c, t, v):
    bg(c, "table"); q = clamp(t / 1.2); f = q if t < 1.6 else 1 - ease(v(0.6, 2.0)) * 0.96; a = -300 * min(t, 1.6) + (70 * (t - 1.6) if t > 1.6 else 0); pg(c, 620, 520, 400, 20 - a, 12); dial(c, 1420, 430, 300, f)
    for k in range(3): X = 520 + 110 * k; (t < 1.6) and c.drawPath(poly([(X + 60, 440), (X - 40, 520), (X + 60, 600)]), paint(CREAM, 0.95))
    yr = int(30 * ease(v(0.6, 2.0))); rrect(c, 1080, 880, 680, 40, 20, "#ffffff", 0.16); rrect(c, 1080, 880, max(40, 680 * yr / 30), 40, 20, TERRA); T(c, f"YEAR {yr}", 1420, 980, 76, ACCENT)
def l_brake(c, t, v):
    bg(c, "day"); land(c, W, 640, H, "#63a39a", 5, 30); rect(c, 0, 760, W, 320, "#39555b"); [rect(c, 80 + 330 * k, 900, 180, 16, CREAM) for k in range(6)]
    q = eout(clamp(t / 1.6)); X = lerp(-200, 640, q); c.save(); c.translate(X, 860); c.rotate(5 * math.sin(math.pi * clamp((t - 1.0) / 0.8))); rrect(c, -190, -110, 380, 100, 30, "#fffaf0"); rrect(c, -182, -102, 364, 86, 26, TERRA); c.drawPath(poly([(-110, -104), (-60, -180), (70, -180), (120, -104)]), paint("#fffaf0")); c.drawPath(poly([(-90, -106), (-50, -166), (60, -166), (98, -106)]), paint("#9fd0cc")); [circle(c, o, -8, 42, INK) or circle(c, o, -8, 18, CREAM) for o in (-110, 110)]; c.restore()
    line(c, 950, 860, 950, 380, INK, 20); rrect(c, 890, 240, 120, 280, 26, INK); [circle(c, 950, 290 + 88 * k, 34, cl, a) for k, cl, a in ((0, "#ff5a3c", 1), (1, ACCENT, 0.2), (2, "#5fc27a", 0.2))]
    p = v(0.32); tag(c, "MILLIONS OF TIMES GENTLER", 1480, 180, p, 52, "gold", 2); pg(c, 1500, 560, 250, 30 - 30 * t, 12); (p > 0) and tag(c, "EARTH'S BRAKES", 1500, 880, p, 48, "cream"); math_(c, v(0.3)); wind(c, W, 560, 840, t, 4, 700, 0.5 * (t < 1.4))
def l_days(c, t, v):
    bg(c, "cream"); ks = [(0.0, "24 HOURS"), (0.42, "30 HOURS"), (0.62, "ONE WEEK"), (0.78, "???")]; i = max(k for k in range(4) if k == 0 or v(ks[k][0]) > 0); s = ks[i][1]; p = v(ks[i][0], 0.3) if i else 1
    x, y, r = 560, 560, 340; oval(c, x + 10, y + 16, r, r, "#000000", 0.22); circle(c, x, y, r, TERRA); circle(c, x, y, r * 0.9, "#fffaf0"); sp = (90, 60, 22, 5)[i]
    for k in range(24): an = k * math.pi / 12; line(c, x + math.cos(an) * r * 0.78, y + math.sin(an) * r * 0.78, x + math.cos(an) * r * 0.86, y + math.sin(an) * r * 0.86, INK, 10 if k % 6 == 0 else 5)
    pie = skia.Path(); pie.moveTo(x, y); pie.arcTo(skia.Rect.MakeLTRB(x - 0.74 * r, y - 0.74 * r, x + 0.74 * r, y + 0.74 * r), 0, 180, False); pie.close(); c.drawPath(pie, paint(NIGHT, 0.85)); an = math.radians(sp * t - 90); line(c, x, y, x + math.cos(an) * 0.7 * r, y + math.sin(an) * 0.7 * r, RED, 18); circle(c, x, y, 24, INK)
    sheet(c, 1060, 250, 700, 620, 20, "#fffaf0"); rrect(c, 1060, 250, 700, 120, 20, TERRA); T(c, "A DAY LASTS", 1410, 312, 64, CREAM, stroke_col=None); c.save(); c.translate(1410, 610); k = lerp(0.7, 1, eback(p)); c.scale(k, k); T(c, s, 0, 0, 170, INK if i < 3 else RED, 1, 620, stroke_col=None); c.restore()
    if i == 3:
        for k in range(7): q = clamp((t - (4.6 + 0.05 * k)) * 0.7); c.save(); c.translate(1150 + 90 * k + 60 * math.sin(5 * q + k), 860 + 500 * q * q); c.rotate(200 * q * (-1) ** k); rrect(c, -50, -55, 100, 110, 8, CREAM); rrect(c, -44, -49, 88, 98, 6, OCHRE); T(c, str(k + 1), 0, 6, 56, INK, stroke_col=None); c.restore()
def l_year(c, t, v):
    bg(c, "night"); cx, cy = 960, 550; oval(c, cx, cy, 640, 270, CREAM, 0.6, stroke=5, dash=([22, 16], 0)); psun(c, cx, cy, 120, t); a = 200 - 42 * t; ex, ey = cx + 640 * math.cos(math.radians(a)), cy + 270 * math.sin(math.radians(a))
    sun_a = math.degrees(math.atan2(cx - ex, (cy - ey) * 1.9)); pg(c, ex, ey, 112, 0, 14, 0.0, sun=sun_a, elev=8); doll(c, ex, ey + 8, 96, ACCENT); lit = math.cos(math.radians(sun_a)) > 0
    tag(c, "YOU: IN THE LIGHT" if lit else "YOU: IN THE DARK", 960, 990, 1, 44, "gold" if lit else "ink"); tag(c, "1 DAY = 1 YEAR", 960, 90, v(0.05), 76, "terra", -2); tag(c, "6 MONTHS LIGHT", 400, 990, v(0.55), 50, "gold"); tag(c, "6 MONTHS DARK", 1520, 990, v(0.8), 50, "cream")
def l_west(c, t, v):
    p = ease(v(0.36, 2.4)); c.drawImage(bg_img("dusk", W, H), 0, 0); c.drawImage(bg_img("day", W, H), 0, 0, LINR, paint("#ffffff", 0.75 * p)); psun(c, 380 + 170 * p, 760 - 330 * p, 100, t); land(c, W, 760, H, "#3f7f7c", 11, 30); land(c, W, 880, H, "#b0502f", 12, 24)
    house(c, 1180, 900, 260, SAND, TERRA); doll(c, 860, 940, 360, OCHRE, "point" if p > 0.1 else "stand", flip=-1); x, y = 1650, 330; circle(c, x + 6, y + 10, 170, "#000000", 0.25); circle(c, x, y, 170, TERRA); circle(c, x, y, 150, CREAM)
    for s, dx, dy in (("N", 0, -112), ("E", 112, 0), ("S", 0, 112), ("W", -112, 0)): T(c, s, x + dx, y + dy, 60 if s != "W" else 60 + 16 * p, RED if s == "W" else INK, stroke_col=None)
    an = lerp(-90, -180, ease(v(0.2, 0.8))) + 4 * math.sin(t * 6); c.save(); c.translate(x, y); c.rotate(an); c.drawPath(poly([(86, 0), (0, -18), (0, 18)]), paint(RED)); c.drawPath(poly([(-60, 0), (0, -18), (0, 18)]), paint(INK)); c.restore(); tag(c, "SUNRISE: IN THE WEST", 760, 130, v(0.3), 72, "gold", -2)
CONST = [(0, 0), (90, -60), (190, -40), (260, 40), (350, 20), (330, 130), (240, 130), (260, 40)]
def l_stars(c, t, v):
    st = 1.9; bg(c, "night"); a = rev(t, 30, st, 0.7); cx, cy = 900, 420; rng = random.Random(8); tr = 34 * (1 - ease(prog(t, st, 0.9)))
    for k in range(70): r, a0 = 60 + rng.random() ** 0.7 * 1050, rng.random() * 360; an = math.radians(a0 + a); x, y = cx + r * math.cos(an), cy + r * math.sin(an); (0 < y < 900) and circle(c, x, y, rng.uniform(3, 6), CREAM); (tr > 2 and k % 2 == 0) and c.drawArc(skia.Rect.MakeLTRB(cx - r, cy - r, cx + r, cy + r), a0 + a - tr, tr, False, paint(CREAM, 0.3, stroke=3))
    c.save(); c.translate(cx, cy); c.rotate(a - 52); c.translate(-180, -190); g = v(0.4, 1.2); n = max(2, int(len(CONST) * g)); (g > 0) and c.drawPath(poly(CONST[:n], False), paint(ACCENT, 0.9, stroke=5)); [circle(c, px, py, 11 + 2 * math.sin(t * 4 + px), ACCENT) for px, py in CONST]; c.restore()
    land(c, W, 850, H, "#17454c", 13, 26); house(c, 960, 930, 330, SAND, TERRA); rect(c, 1032, 782, 53, 46, ACCENT); doll(c, 1280, 950, 300, OCHRE, "up", t); tag(c, "YOUR STARS, FOR GOOD", 960, 1010, v(0.45), 58, "cream", -1)
def l_pole(c, t, v):
    c.drawImage(bg_img("dusk", W, H), 0, 0); p = ease(prog(t, 0.6, 3.2)); psun(c, 260 + 330 * p, 720 - 250 * p, 110, t); land(c, W, 700, H, "#dbe9e4", 14, 20); line(c, 1110, 900, 1110, 470, "#8a4a28", 22); sheet(c, 875, 430, 470, 150, 8, TERRA); T(c, "SOUTH POLE", 1110, 505, 68, CREAM, 1, 420, stroke_col=None)
    doll(c, 1600, 930, 380, OCHRE, "cup"); tag(c, "ALREADY 1 SUNRISE A YEAR", 960, 140, v(0.3), 70, "gold", -1); land(c, W, 900, H, "#c3d9d3", 15, 14); (v(0.72) > 0) and tag(c, "SAME AS USUAL", 1640, 470, v(0.72), 44, "cream", 3)

# ================================================================== the oceans leave
def o_watch(c, t, v):
    bg(c, "day"); psun(c, 1500, 260, 90, t); q = ease(clamp(t / 3.2)); waves(c, W, 560 + 150 * q, H, t, SEA, 22, 4, 60); p = skia.Path(); p.moveTo(0, 760); p.cubicTo(500, 740, 800, 900, 1500, 1080); p.lineTo(0, 1080); p.close(); c.drawPath(p, paint(CREAM, 1, stroke=16)); c.drawPath(p, paint(SAND)); doll(c, 420, 900, 440, TERRA, "point"); tag(c, "WATCH THE WATER", 860, 160, v(0.45), 76, "terra", -2)
def o_lift(c, t, v):
    bg(c, "table"); f = 1 - ease(v(0.5, 2.4)); pg(c, 450, 500, 330, 20 - 80 * t * max(f, 0.05), 6); arrow(c, 800, 500, 800 + 130 * (0.3 + f), 500, ACCENT, 26, clamp(f * 3)); (f > 0.02) and tag(c, "OUTWARD PUSH", 520, 930, v(0.02), 48, "gold")
    sheet(c, 1130, 820, 620, 130, 30, "#fffaf0"); rrect(c, 1290, 844, 300, 84, 12, INK); T(c, f"{70 + 0.24 * (1 - f):.2f} kg", 1440, 886, 58, ACCENT, stroke_col=None, maxw=270); doll(c, 1440, 822 + 8 * (1 - f), 520, TERRA, "stand", t); tag(c, "WITHOUT SPIN: +240 g", 1440, 200, v(0.68), 58, "terra", 2); math_(c, v(0.6), 0)
def o_fat(c, t, v):
    bg(c, "cream"); x, y, R = 700, 540, 340; q = ease(v(0.1, 1.4)); oval(c, x + 8, y + 14, R * lerp(1, 1.24, q), R * lerp(1, 0.88, q), "#000000", 0.22); c.save(); c.translate(x, y); c.scale(lerp(1, 1.24, q), lerp(1, 0.88, q)); pg(c, 0, 0, R, 20 - 60 * t, 6, shadow=False); c.restore(); circle(c, x, y, R, RED, 0.9, stroke=6, dash=([20, 14], 0))
    if q > 0.2: arrow(c, x + R + 10, y, x + R * 1.24 + 110, y, RED, 22, q); arrow(c, x - R - 10, y, x - R * 1.24 - 110, y, RED, 22, q)
    T(c, "+21 km", 1570, 430, 170, TERRA, v(0.32), 560, stroke_col=CREAM); T(c, "AT THE EQUATOR", 1570, 580, 64, INK, v(0.45), 560, stroke_col=None); tag(c, "BULGE HUGELY EXAGGERATED", 1540, 760, v(0.2), 38, "ink")
def o_heap(c, t, v):
    bg(c, "table"); s = 1 - ease(v(0.66, 3.0)); x, y, R = 760, 540, 340; section(c, x, y, R, s + 0.03 * math.sin(t * 3) * s); g = v(0.66)
    if s > 0.97: tag(c, "WATER BULGE: ABOUT 8 km", 1480, 420, v(0.3), 50, "cream", 1); line(c, x + 1.2 * R, y, 1180, 440, CREAM, 5, v(0.3))
    if g > 0: [curve(c, arc(x, y, 1.42 * R, 1.3 * R, a0, a1), ACCENT, 16, p=v(0.7, 1.0)) for a0, a1 in ((-14, -70), (14, 70), (194, 250), (166, 110))]; tag(c, "DOWNHILL IS POLEWARD", 1570, 540, g, 44, "terra", -1)
    dial(c, 1480, 800, 170, s, None); tag(c, "SLICE THROUGH EARTH · EXAGGERATED", 380, 60, 1, 34, "ink"); tag(c, "FRACZEK / ESRI", 1480, 280, v(0.12), 40, "ink")
def o_north(c, t, v):
    bg(c, "table"); s = 1 - 0.60 * ease(v(0.17, 2.6)) - 0.10 * ease(v(0.46, 3.0)); m = pmap(c, 170, 110, 1580, s)
    for lab, lo, la, a in (("CANADA", -103, 60, 0.3), ("SIBERIA", 114, 64, 0.38), ("EUROPE", 4, 50, 0.63), ("RUSSIA", 56, 60, 0.7), ("ANTARCTICA", 0, -78, 0.88)): x, y = m(lo, la); tag(c, lab, x, y, v(a), 50, "terra" if a < 0.8 else "ink")
    dial(c, 190, 880, 150, s, None); ill(c, x=1330, y=1000); tag(c, "SPIN LEFT", 420, 985, 1, 36, "cream")
def o_drain(c, t, v):
    bg(c, "table"); s = 0.26 * (1 - ease(clamp(t / 4.6))); pg(c, 640, 540, 450, 150 - 16 * t, 0, 0.04 + s, sun=-30); dial(c, 1470, 760, 180, 0.04 + s, None); tag(c, "OLD LAND", 1470, 250, v(0.02), 60, "terra", -2); tag(c, "OLD SEAFLOOR", 1470, 390, v(0.3), 60, "cream", 2); tag(c, "WATER", 1470, 525, v(0.05), 60, "sea", -1); ill(c, x=640, y=1040)
def o_mega(c, t, v):
    bg(c, "table"); q = ease(v(0.72, 0.8)); w = lerp(1580, 1180, q); X = lerp(170, 70, q); Y = lerp(110, 230, q); m = pmap(c, X, Y, w, 0.0); k = w / 1580
    tag(c, "NORTHERN OCEAN", m(20, 68)[0], m(20, 68)[1], v(0.42), 60 * k, "sea"); tag(c, "ONE GIANT CONTINENT", m(20, 2)[0], m(20, 2)[1], v(0.12), 78 * k, "terra", -1); tag(c, "SOUTHERN OCEAN", m(20, -66)[0], m(20, -66)[1], v(0.42), 60 * k, "sea"); ill(c, x=m(0, -90)[0], y=m(0, -90)[1] + 66)
    if q > 0.9:
        p = v(0.82, 0.6); x0 = 1340; sheet(c, x0, 270, 520, 620, 16, "#fbefd4"); c.save(); c.clipRect(skia.Rect.MakeXYWH(x0, 270, 520, 620)); c.translate(x0, 0); waves(c, 520, 890 - 420 * p, 900, t, SEA, 10, 2); c.save(); c.clipRect(skia.Rect.MakeLTRB(300, 0, 520, 900)); rect(c, 300, 270, 220, 620, "#fbefd4"); waves(c, 520, 890 - 190 * p, 900, t + 1, "#1b6a72", 10, 2); c.restore(); c.drawPath(poly([(190, 900), (235, 380), (300, 380), (345, 900)]), paint(TERRA)); c.restore()
        T(c, "NORTH", x0 + 100, 330, 46, INK, p, stroke_col=None); T(c, "SOUTH", x0 + 420, 330, 46, INK, p, stroke_col=None); arrow(c, x0 + 420, 690, x0 + 420, 490, RED, 14, p); T(c, "+1,400 m", x0 + 420, 440, 46, RED, p, 190, stroke_col=None)
def o_cta(c, t, v): bg(c, "table"); an = -82 + 5 * t; psun(c, 960 + 640 * math.sin(math.radians(an)), 330, 80, t); pg(c, 960, 400, 320, 20, 8, 0.0, sun=an); dial(c, 1560, 400, 200, 0, None); doll(c, 960, 92 + 6, 80, TERRA, "wave", t); waves(c, W, 960, H, t, DEEP, 16, 2, 40)

# ================================================================== the megacontinent
def m_walk(c, t, v):
    bg(c, "day"); x = 150 * t; psun(c, 1790, 130, 66, t); c.save(); c.translate(-0.2 * (x % 4000), 0); land(c, W * 2, 620, H, "#dcb98a", 16, 90, 2); c.restore(); c.save(); c.translate(-0.5 * x, 0); land(c, W * 2, 760, H, SAND, 17, 40, 2); c.restore(); rect(c, 0, 870, W, 210, "#d3b276"); rect(c, 0, 862, W, 10, "#fffaf0"); X = 1050 - x
    c.save(); c.translate(X, 872); c.rotate(-14); c.drawPath(poly([(-240, -110), (240, -150), (190, 20), (-190, 20)]), paint("#fffaf0", stroke=12)); c.drawPath(poly([(-240, -110), (240, -150), (190, 20), (-190, 20)]), paint("#8a4a28")); line(c, 0, -120, 0, -390, "#5a3020", 20); line(c, -90, -300, 90, -300, "#5a3020", 12); c.restore()
    for k in range(6): X = 240 + 520 * k - x; circle(c, X, 920 + 30 * (k % 2), 26, TERRA); [line(c, X, 920 + 30 * (k % 2), X + 40 * math.cos(1.25 * j), 920 + 30 * (k % 2) + 40 * math.sin(1.25 * j), TERRA, 16) for j in range(5)]
    q = v(0.55); X = 2150 - x; (X < W + 500) and (oval(c, X, 960, 420, 100, "#fffaf0"), oval(c, X, 964, 400, 88, DEEP), oval(c, X, 975, 330, 55, "#0a3940")); doll(c, 560, 884 - (90 * math.sin(math.pi * clamp((t - 5.6) / 1.0)) if 5.6 < t < 6.6 else 0), 400, TERRA, "walk", t); tag(c, "THIS WAS THE SEAFLOOR", 620, 130, v(0.05), 64, "terra", -2); tag(c, "TRENCHES = INLAND SEAS", 1330, 280, q, 50, "sea", 1)
def m_chim(c, t, v):
    bg(c, "dusk"); y0 = 900; k = 640 / 13615; g = ease(v(0.3, 1.8)); h1, h2 = 13615 * k * g, 8849 * k * ease(clamp(t / 0.7))
    for X, h, wd, cl in ((1380, h2, 330, "#5a9d97"), (640, h1, 460, TERRA)):
        pts = [(X - wd, y0), (X - wd * 0.42, y0 - h * 0.55), (X - wd * 0.2, y0 - h * 0.62), (X, y0 - h), (X + wd * 0.24, y0 - h * 0.6), (X + wd * 0.5, y0 - h * 0.42), (X + wd, y0)]; c.drawPath(poly(pts), paint("#fffaf0", stroke=14)); c.drawPath(poly(pts), paint(cl)); c.drawPath(poly([(X - wd * 0.115, y0 - h * 0.78), (X, y0 - h), (X + wd * 0.13, y0 - h * 0.78), (X + wd * 0.04, y0 - h * 0.72), (X - wd * 0.04, y0 - h * 0.8)]), paint("#fffaf0"))
    waves(c, W, y0 - 10, H, t, SEA, 14, 4, 40); T(c, f"{int(13615 * g):,} m", 640, y0 - h1 - 62, 92, ACCENT, v(0.3), 700); T(c, "8,849 m", 1380, y0 - h2 - 56, 72, CREAM, 1); tag(c, "CHIMBORAZO, STOPPED EARTH", 640, 1010, v(0.22), 48, "terra"); tag(c, "EVEREST TODAY", 1380, 1010, 1, 48, "cream"); [cloud(c, (300 + 700 * j + 30 * t) % 2100 - 90, 420 + 70 * j, 80, "#fffaf0", 0.7) for j in range(3)]
def m_town(c, t, v):
    bg(c, "day"); y0, k = 960, 720 / 7.6; g = ease(v(0.1, 2.0)); top = y0 - 7 * k * g; waves(c, W, y0 - 6, H, t, SEA, 14, 3); pts = [(260, H), (330, top + 120), (420, top), (1160, top), (1230, top + 150), (1300, H)]; c.drawPath(poly(pts), paint("#fffaf0", stroke=14)); c.drawPath(poly(pts), paint(SAND)); c.save(); c.clipPath(poly(pts), doAntiAlias=True)
    for j in range(9): rect(c, 200, top + 70 + j * 105, 1200, 44, ("#d9b779", "#cfa565")[j % 2], 0.8)
    c.restore(); [line(c, 1040 + 12 * j, top, 1010 + 26 * j - 13, top - 130, "#7a4a2f", 9) for j in (0,)]; [house(c, X, top, s, w_, r_) for X, s, w_, r_ in ((510, 110, "#fffaf0", TERRA), (650, 130, SAND, "#b0502f"), (790, 105, "#cfe8e2", TERRA))]; line(c, 930, top, 930, top - 150, "#7a4a2f", 10); c.drawPath(poly([(850, top - 110), (930, top - 170), (1010, top - 110)]), paint(RED)); doll(c, 1090, top, 130, OCHRE, "stand")
    x = 1480; line(c, x, y0, x, y0 - 7.4 * k, INK, 8); [(line(c, x, y0 - j * k, x + 26, y0 - j * k, INK, 6), T(c, f"{j} km", x + 44, y0 - j * k, 42, INK, 1, align="l", stroke_col=None)) for j in range(1, 8)]
    if v(0.7) > 0: yb = y0 - 5.36 * k; line(c, 1240, yb, 1620, yb, RED, 6, dash=([18, 12], 0)); tag(c, "EVEREST BASE CAMP", 1660, yb - 48, v(0.7), 40, "terra")
    tag(c, "OLD BEACH TOWN", 740, max(110, top - 235), v(0.12), 54, "terra", -2); math_(c, v(0.3), 0, 1032)
def m_air(c, t, v):
    bg(c, "cream"); g = ease(v(0.12, 2.6)); P = lambda x: 720 - 300 * math.exp(-((x - 960) / 430) ** 2); pts = [(x, P(x) + 190) for x in range(-20, 1961, 40)]; rng = random.Random(4)
    c.drawPath(poly([(0, 830), (0, H), (W, H), (W, 830)]), paint(SEA)); waves(c, W, 780, H, t, SEA, 12, 3); c.drawPath(poly(pts + [(1960, H + 20), (-20, H + 20)]), paint("#fffaf0", stroke=14)); c.drawPath(poly(pts + [(1960, H + 20), (-20, H + 20)]), paint(SAND))
    for k in range(150):
        x0 = rng.random() * W; sg = -1 if x0 < 960 else 1; keep = rng.random() < 0.4 or abs(x0 - 960) > 520; x1 = x0 if keep else 960 + sg * rng.uniform(520, 940); x = lerp(x0, x1, g) + 9 * math.sin(t * 2 + k); u = rng.random() ** 1.6; y = min(P(x) + 170, 750) - u * 430; circle(c, x, y, 13, "#3f8f8b", 0.75)
    tag(c, "LESS THAN HALF THE AIR", 960, 100, v(0.5), 64, "terra", -1); tag(c, "THICK AIR", 230, 250, v(0.3), 48, "ink"); tag(c, "THICK AIR", 1690, 250, v(0.3), 48, "ink"); tag(c, "OLD TROPICS", 960, 860, v(0.05), 50, "cream"); math_(c, v(0.35), 960, 1030)
@lru_cache(maxsize=1)
def coast_img():
    m, z = relief(); CN, CS = levels()[0]; y = np.arange(TH); sf = (np.where(y < TH / 2, CN, CS) - D2(TH))[:, None]; d = z - sf; a = ((d > 0) & (d < 2.2) & (np.abs(90 - y / TH * 180) < 58)[:, None]).astype(np.uint8); a = cv2.morphologyEx(a, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); a = cv2.GaussianBlur(a.astype(np.float32), (0, 0), 1.2)
    o = np.zeros((TH, TW, 4), np.uint8); r = rgb(ACCENT); [o.__setitem__((slice(None), slice(None), k), (r[k] * a).astype(np.uint8)) for k in range(3)]; o[:, :, 3] = a * 255
    return skia.Image.fromarray(np.ascontiguousarray(o), colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType, copy=True)
def m_coasts(c, t, v):
    bg(c, "table"); m = pmap(c, 170, 110, 1580, 0.0); g = v(0.05, 0.8) * (0.72 + 0.28 * math.sin(t * 4)); c.drawImageRect(coast_img(), skia.Rect.MakeXYWH(170, 110, 1580, 790), LINR, paint("#ffffff", g)); tag(c, "THE COMFORTABLE BITS", 960, 60, v(0.12), 56, "gold", -1)
    x, y = m(18, 40); pin(c, x, y, 80, v(0.42)); tag(c, "NEAR TODAY'S MEDITERRANEAN", x, y - 130, v(0.44), 44, "terra"); x, y = m(137, -36); pin(c, x, y, 80, v(0.55)); tag(c, "SOUTHERN AUSTRALIA", x - 60, y + 70, v(0.57), 44, "terra"); tag(c, "MOUNTAIN AIR", m(-10, 2)[0], m(0, 2)[1], v(0.72), 50, "cream"); tag(c, "OPEN SEA", m(-120, 70)[0], m(0, 68)[1], v(0.88), 50, "sea"); tag(c, "OPEN SEA", m(-120, -66)[0], m(0, -66)[1], v(0.88), 50, "sea"); ill(c, "ILLUSTRATION · OUR ROUGH MATH", x=960, y=990)

# ================================================================== life on a stopped Earth
def swirl(c, x, y, r, a, colr="#fffaf0", arms=5, un=0.0, al=1.0):
    for k in range(arms): pts = [(x + math.cos(math.radians(a + 360 * k / arms + q * 13 * (1 - un))) * r * (0.16 + q / 24 * (0.9 + 0.6 * un)), y + math.sin(math.radians(a + 360 * k / arms + q * 13 * (1 - un))) * r * 0.8 * (0.16 + q / 24 * (0.9 + 0.6 * un))) for q in range(25)]; c.drawPath(poly(pts, False), paint(colr, al, stroke=r * 0.13))
    (un < 0.5) and circle(c, x, y, r * 0.13, SEA, al)
def f_cor(c, t, v):
    bg(c, "table"); pg(c, 620, 540, 440, 300 - 50 * t, 10, sun=None); q = v(0.2, 1.4)
    for sg in (-1, 1):
        for o in (-250, -40, 170): pts = [(620 + o + 150 * (k / 20) ** 2 * 1.0, 540 - sg * (60 + 250 * k / 20)) for k in range(21)]; curve(c, pts, CREAM, 15, p=q)
    tag(c, "CORIOLIS EFFECT", 1450, 150, v(0.5), 64, "terra", 2); p = 1; circle(c, 1450, 600, 330, "#000000", 0.25 * p); circle(c, 1450, 590, 330, SEA, p); circle(c, 1450, 590, 330, CREAM, p, stroke=9); (p > 0) and swirl(c, 1450, 590, 270 * eback(p), -120 * t); (p > 0) and tag(c, "SPIN MAKES IT TURN", 1450, 960, v(0.7), 46, "cream")
def f_none(c, t, v):
    bg(c, "table"); circle(c, 620, 560, 400, "#000000", 0.25); circle(c, 620, 550, 400, SEA); circle(c, 620, 550, 400, CREAM, stroke=10); u = ease(v(0.12, 1.8)); c.save(); q = skia.Path(); q.addCircle(620, 550, 392); c.clipPath(q, doAntiAlias=True); swirl(c, 620, 550, 330, -120 * min(t, 1.2) - 30 * math.sin(t), un=u, al=1 - u); [arrow(c, lerp(330, 380, (t * 0.7) % 1), 550 + o, lerp(330, 380, (t * 0.7) % 1) + 480, 550 + o, CREAM, 26, clamp(u * 2 - 1)) for o in (-170, 0, 170)]; c.restore()
    sheet(c, 1130, 240, 600, 640, 20, "#fffaf0"); rrect(c, 1130, 240, 600, 130, 20, TERRA); T(c, "HURRICANE SEASON", 1430, 306, 56, CREAM, stroke_col=None, maxw=540)
    for k in range(20): X, Y = 1200 + 115 * (k % 5), 450 + 105 * (k // 5); rrect(c, X - 40, Y - 38, 80, 76, 10, SAND); q = clamp((v(0.42, 1.6)) * 20 - k); (q > 0) and xmark(c, X, Y, 24, q, RED)
    p = v(0.72, 0.35); stamp(c, "CANCELLED", 1430, 610, p, 1, RED, -14, 110)
def f_temp(c, t, v):
    c.drawImage(bg_img("hot", W, H), 0, 0); q = v(0.6, 0.6); psun(c, 420, 230, 120, t); [line(c, 260 + 70 * k, 420 + 20 * math.sin(t * 5 + k), 250 + 70 * k, 540 + 20 * math.sin(t * 5 + k), ACCENT, 12, 0.7) for k in range(6)]; land(c, W, 760, H, TERRA, 21, 26)
    for k in range(6): X = 110 + 150 * k; c.drawPath(poly([(X, 860), (X + 60, 900), (X + 20, 960), (X + 90, 1010)], False), paint("#7d3018", 1, stroke=9))
    c.save(); c.clipRect(skia.Rect.MakeLTRB(960, 0, W, H)); bg(c, "night"); land(c, W, 760, H, "#b9d3d3", 21, 26); land(c, W, 880, H, "#8fb6ba", 22, 20)
    for k in range(26): y = (90 * k + 170 * t) % 1100; circle(c, 980 + (k * 173) % 940 + 20 * math.sin(t + k), y, 9, "#fffaf0", 0.9)
    [c.drawPath(poly([(1100 + 210 * k, 770), (1140 + 210 * k, 770 - 190 * (0.5 + 0.5 * q)), (1180 + 210 * k, 770)]), paint("#dff0ee")) for k in range(4)]; c.restore(); rect(c, 955, 0, 10, H, ACCENT)
    for X, f, cl in ((780, lerp(0.35, 0.95, ease(clamp(t / 3))), RED), (1140, lerp(0.6, 0.1, ease(v(0.55, 2))), "#4aa3c0")): rrect(c, X - 40, 300, 80, 440, 40, "#fffaf0"); circle(c, X, 740, 66, "#fffaf0"); circle(c, X, 740, 48, cl); rrect(c, X - 20, 720 - 380 * f, 40, 380 * f + 20, 20, cl)
    tag(c, "6 MONTHS OF SUN", 440, 980, v(0.25), 52, "gold"); tag(c, "6 MONTHS OF DARK", 1470, 980, v(0.62), 52, "ink")
def f_wind(c, t, v):
    bg(c, "table"); x, y = 960, 560; pg(c, x, y, 340, 20, 8, 0.0, sun=-90, elev=0); psun(c, 160, 560, 90, t)
    for sg in (-1, 1): curve(c, arc(x, y, 420, 420, 180 + sg * 22, 180 + sg * 158), TERRA, 22, p=v(0.1, 1.3)); q = (t * 0.35) % 1; [circle(c, x + 420 * math.cos(math.radians(180 + sg * lerp(22, 158, (q + j / 4) % 1))), y + 420 * math.sin(math.radians(180 + sg * lerp(22, 158, (q + j / 4) % 1))), 17, ACCENT, v(0.3)) for j in range(4)]
    tag(c, "DAY SIDE", 380, 250, v(0.35), 54, "gold"); tag(c, "NIGHT SIDE", 1560, 250, v(0.42), 54, "ink"); arrow(c, 780, 90, 1140, 90, TERRA, 20, v(0.2)); T(c, "?", 1580, 580, 340 + 20 * math.sin(t * 4), ACCENT, v(0.7)); tag(c, "HOW WELL? NOBODY KNOWS", 1500, 980, v(0.76), 48, "cream", -1)
def f_sunset(c, t, v):
    bg(c, "table"); m = pmap(c, 170, 110, 1580, 0.0, night=55 + 5 * t); x, y = m(-31 + 5 * t, 0); doll(c, x, y + 100, 210, TERRA, "walk", t); arrow(c, x + 80, y + 20, x + 230, y + 20, ACCENT, 16, v(0.3))  # the Sun now drifts EAST over the ground, so dusk is the day side's west edge; T(c, "≈ 4.5 km/h", 960, 985, 130, ACCENT, v(0.62)); tag(c, "SUNSET LINE", x - 200, y - 170, v(0.5), 44, "gold"); math_(c, v(0.66), 0, 985)
def f_walk(c, t, v):
    c.drawImage(bg_img("dusk", W, H), 0, 0); psun(c, 1500, 560, 150, t); x = 210 * t; c.save(); c.translate(-0.15 * x, 0); land(c, W * 1.6, 640, H, "#a85a3a", 23, 60, 1.6); c.restore(); land(c, W, 760, H, "#7d3f2c", 24, 6); rect(c, 0, 830, W, 250, "#5a2d24"); rect(c, 0, 824, W, 8, OCHRE)
    for k in range(4): X = 700 + 900 * k - x; (rrect(c, X - 150, 740, 300, 26, 8, SAND), rrect(c, X - 150, 680, 300, 26, 8, SAND), [line(c, X + j, 760, X + j, 832, INK, 14) for j in (-120, 120)], xmark(c, X, 620, 40, v(0.6), RED), ptree(c, X + 430, 832, 260, 0, "#24565a"))
    c.drawPath(poly([(600, 900), (120, 960), (120, 990), (640, 910)]), paint("#000000", 0.3)); rrect(c, 552, 610, 80, 130, 20, "#fffaf0"); rrect(c, 558, 616, 68, 118, 16, "#3f8f8b"); doll(c, 640, 905, 420, TERRA, "walk", t); tag(c, "ONE LONG GOLDEN EVENING", 960, 150, v(0.2), 68, "gold", -1); tag(c, "NO SITTING DOWN", 1330, 990, v(0.66), 56, "terra", 2)

# ================================================================== the magnetic field
def fieldlines(c, x, y, R, t, k=1.0, a=1.0, mess=0.0):
    for i, L in enumerate((1.45, 2.0, 2.7)):
        for sg in (-1, 1):
            pts = []
            for j in range(37): th = math.radians(8 + 164 * j / 36); r = R * max(0.9, L * math.sin(th) ** 2 * k); w = mess * R * 0.24 * math.sin(j * 1.1 + i * 2 + t * 3); pts.append((x + sg * (r * math.sin(th) + w), y - r * math.cos(th) + w))
            c.drawPath(poly(pts, False), paint("#7fd6cc", a * (0.95 - 0.2 * i), stroke=8, dash=([40, 16], -t * 60)))
def d_shield(c, t, v):
    bg(c, "night"); x, y, q = 1060, 540, v(0.55, 0.4); fl = 1 if q <= 0 else 0.55 + 0.45 * math.sin(t * 16); fieldlines(c, x, y, 230, t, 1, fl); pg(c, x, y, 220, 30 - 20 * t, 12)
    for k in range(14): p = (t * 0.45 + k * 0.618) % 1; yy = 90 + 68 * k; b = 1 - math.exp(-((yy - 540) / 300) ** 2); X = lerp(-60, 460 + 260 * b, p); circle(c, X, yy + (yy - 540) * 0.35 * clamp(p * 2 - 1), 11, ACCENT, math.sin(math.pi * p)); line(c, X - 60, yy, X - 14, yy, ACCENT, 5, 0.6 * math.sin(math.pi * p))
    T(c, "?", 1640, 520, 420, ACCENT, q); tag(c, "WOULD THE SHIELD SURVIVE?", 960, 985, q, 60, "cream", -1)
def cut(c, x, y, R, t, sw=1.0, order=1.0):
    pg(c, x, y, R, 20, 8, sun=None)
    for r, cl in ((0.86, "#8d3a22"), (0.62, OCHRE), (0.26, "#fff3cf")): circle(c, x, y, r * R, "#fffaf0", stroke=8); circle(c, x, y, r * R, cl)
    for k in range(8): an = math.radians(45 * k + 8 * math.sin(t * 0.6)); X, Y = x + math.cos(an) * 0.44 * R, y + math.sin(an) * 0.44 * R; c.drawArc(skia.Rect.MakeLTRB(X - 0.12 * R, Y - 0.12 * R, X + 0.12 * R, Y + 0.12 * R), (160 * t + 60 * k) * (1 if k % 2 else -1), 250, False, paint(RED, sw, stroke=0.035 * R))
def d_core(c, t, v):
    bg(c, "table"); x, y, R = 700, 540, 450; cut(c, x, y, R, t)
    for k in range(8): an = math.radians(22.5 + 45 * k); q = (t * 0.8 + k * 0.3) % 1; r0 = lerp(0.3, 0.56, q) * R; line(c, x + math.cos(an) * r0, y + math.sin(an) * r0, x + math.cos(an) * (r0 + 40), y + math.sin(an) * (r0 + 40), "#fffaf0", 14, v(0.55) * math.sin(math.pi * q))
    tag(c, "OUTER CORE: MOLTEN METAL", 1480, 330, v(0.18), 48, "gold", 1); line(c, 1000, 480, 1200, 360, CREAM, 6, v(0.18)); tag(c, "HEAT DOES THE CHURNING", 1480, 560, v(0.58), 52, "terra", -1); tag(c, "NOT THE SPIN", 1480, 690, v(0.88), 52, "ink", 1)
def d_tidy(c, t, v):
    bg(c, "cream"); m = ease(v(0.55, 1.2)); rng = random.Random(6)
    for k in range(10):
        X, Y = 210 + 235 * (k % 5), 330 + 330 * (k // 5); an = lerp(-90, -90 + rng.uniform(-170, 170), m) + 8 * m * math.sin(t * 2 + k); circle(c, X + 5, Y + 8, 100, "#000000", 0.2); circle(c, X, Y, 100, OCHRE); circle(c, X, Y, 100, "#fffaf0", stroke=8); c.drawArc(skia.Rect.MakeLTRB(X - 74, Y - 74, X + 74, Y + 74), 170 * t + 40 * k, 270, False, paint(TERRA, 1, stroke=13)); r = math.radians(an); arrow(c, X - math.cos(r) * 62, Y - math.sin(r) * 62, X + math.cos(r) * 78, Y + math.sin(r) * 78, INK, 14)
    h = lerp(520, 70, m); sheet(c, 1400, 160, 420, 740, 18, TABLE); arrow(c, 1610, 800, 1610, 800 - h, ACCENT, 60 if m < 0.6 else 34); T(c, "TOTAL FIELD", 1610, 850, 48, CREAM, stroke_col=None); tag(c, "WITH SPIN: LINED UP" if m < 0.3 else "NO SPIN: THEY CANCEL", 680, 130, 1, 60, "ink" if m < 0.3 else "terra", -1); tag(c, "W. BRUCE BANERDT, NASA JPL", 680, 960, v(0.62), 42, "cream")
def d_likely(c, t, v):
    bg(c, "night"); m = ease(clamp(t / 2.2)); fieldlines(c, 620, 540, 220, t, lerp(1, 0.75, m), lerp(1, 0.4, m), m); pg(c, 620, 540, 210, 30, 12, 0.0); x, y, r = 1450, 640, 300; c.drawArc(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), 180, 180, False, paint(CREAM, 1, stroke=74, cap="butt")); c.drawArc(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), 288, 47, False, paint(TERRA, 1, stroke=60, cap="butt"))
    an = math.radians(180 + 132 * ease(v(0.3, 0.9)) + 3 * math.sin(t * 5)); line(c, x, y, x + math.cos(an) * 270, y + math.sin(an) * 270, ACCENT, 16); circle(c, x, y, 28, ACCENT); T(c, "NO", x - r, y + 60, 50); T(c, "YES", x + r, y + 60, 50); tag(c, "SHIELD LOST?", x, 230, 1, 54, "ink"); tag(c, "LIKELY, NOT CERTAIN", x, 830, v(0.6), 58, "gold", -2)

# ================================================================== the thief
def t_moon(c, t, v):
    bg(c, "night"); pg(c, 800, 560, 360, 30 - 60 * t, 12, sun=-40); p = ease(v(0.45, 0.9)); pmoon(c, lerp(1080, 1420, p), lerp(420, 330, p), 170, v(0.62, 0.3), math.sin(t * 3)); dial(c, 270, 300, 180, 1 - 0.06 * v(0.3, 2), None)
    for k in range(5): q = (t * 0.6 + k / 5) % 1; X, Y = lerp(1120, 1370, q), lerp(560, 400, q) - 60 * math.sin(math.pi * q); c.drawArc(skia.Rect.MakeLTRB(X - 24, Y - 24, X + 24, Y + 24), 200 * t + 70 * k, 280, False, paint(ACCENT, math.sin(math.pi * q) * v(0.25), stroke=9))
    tag(c, "STOLEN SPIN", 1330, 620, v(0.3), 50, "terra", 3); tag(c, "SUSPECT Nº 1", 1420, 830, v(0.75), 60, "cream", -2)
def t_tides(c, t, v):
    bg(c, "night"); x, y, R = 620, 540, 270; q = ease(v(0.2, 1.0)); th = -14; c.save(); c.translate(x, y); c.rotate(th); oval(c, 0, 0, R * (1.06 + 0.26 * q), R * 1.05, CREAM, stroke=8); oval(c, 0, 0, R * (1.06 + 0.26 * q), R * 1.05, SEA); c.restore(); pg(c, x, y, R, 30 - 60 * t, 86, shadow=False, sun=None); pmoon(c, 1420, 460 + 12 * math.sin(t), 120); line(c, 1000, 430, 1280, 452, CREAM, 6, 0.8 * q, dash=([20, 14], -t * 50))
    curve(c, arc(x, y, 420, 400, 312, 205), ACCENT, 20, p=v(0.0, 0.8)); tag(c, "SPIN", 1010, 220, v(0.05), 50, "gold"); curve(c, arc(x, y, 420, 400, 62, 112), RED, 24, p=v(0.42, 0.8)); tag(c, "DRAG", 900, 900, v(0.45), 50, "terra"); T(c, "+0.002 s", 1420, 740, 150, ACCENT, v(0.66), 700); T(c, "TO THE DAY, EVERY CENTURY", 1420, 860, 48, CREAM, v(0.72), 760); tag(c, "SEEN FROM ABOVE THE NORTH POLE · NOT TO SCALE", 1400, 60, 1, 34, "ink")
def t_drift(c, t, v):
    bg(c, "night"); x, y = 560, 560; pg(c, x, y, 190, 30 - 60 * t, 46, sun=-40); pts = [(x + (330 + 1.6 * k) * math.cos(math.radians(-150 - 7 * k)), y + (330 + 1.6 * k) * 0.85 * math.sin(math.radians(-150 - 7 * k))) for k in range(0, 96)]; n = int(clamp(t / 6.5) * 80) + 6; c.drawPath(poly(pts[:n], False), paint(CREAM, 0.7, stroke=6, dash=([18, 14], 0))); pmoon(c, *pts[n - 1], 74)
    sheet(c, 1250, 700, 560, 150, 12, OCHRE); [line(c, 1290 + 52 * k, 700, 1290 + 52 * k, 700 + (70 if k % 5 == 0 else 40), INK, 6) for k in range(10)]; g = v(0.62, 1.2); arrow(c, 1290, 650, 1290 + 200 * max(0.06, g), 650, ACCENT, 18, g); T(c, "ALMOST 4 cm A YEAR", 1530, 540, 74, ACCENT, v(0.62), 660); tag(c, "SPIN GOES IN, MOON GOES OUT", 1440, 200, v(0.25), 48, "cream", 1)
def t_lock(c, t, v):
    bg(c, "night"); x, y = 700, 580; q = v(0.52, 1.0); th = -40 * t; al = -150 * min(t, 5.5) - 40 * max(0, t - 5.5); mx, my = x + 470 * math.cos(math.radians(th)), y + 330 * math.sin(math.radians(th)); oval(c, x, y, 470, 330, CREAM, 0.5, stroke=5, dash=([20, 16], 0))
    pg(c, x, y, 190, al, 60, sun=None); p = v(0.62); (p > 0) and line(c, x + 200 * math.cos(math.radians(th)), y + 200 * math.sin(math.radians(th)) * 0.95, mx, my, ACCENT, 16, p); pmoon(c, mx, my, 76); (p > 0) and padlock(c, (x + mx) / 2 + 20, (y + my) / 2, 54, p)
    xmark(c, 700, 580, 120, v(0.14) * (1 - v(0.34, 0.3)), RED); n = int(round(lerp(1, 47, ease(v(0.72, 1.8))))); T(c, str(n), 1500, 470, 380, ACCENT, 1); T(c, "OF TODAY'S DAYS" if n > 1 else "DAY", 1500, 690, 62, CREAM); tag(c, "ONE DAY WOULD LAST", 1500, 220, v(0.7), 48, "terra", 2)
def t_half(c, t, v):
    bg(c, "night"); x, y = 900, 620; s = v(0.5); pg(c, x, y, 330, 20, 12, sun=70); pmoon(c, 1530, 330 + 10 * math.sin(t * 1.5), 130); an = -45; doll(c, x + 330 * math.cos(math.radians(an)), y + 330 * math.sin(math.radians(an)) + 6, 190, TERRA, "point", rot=an + 90); an = 205; doll(c, x + 330 * math.cos(math.radians(an)), y + 330 * math.sin(math.radians(an)) + 6, 190, OCHRE, "up" if s > 0 else "stand", t, rot=an - 270)
    line(c, 1210, 290, 1380, 310, CREAM, 6, 0.7, dash=([16, 12], -t * 40)); tag(c, "MOON, FOREVER", 1530, 560, v(0.08), 52, "cream", 2); tag(c, "WHAT MOON?", 330, 250, s, 60, "terra", -3)
def t_sun(c, t, v):
    q = ease(v(0.2, 3.2)); c.drawImage(bg_img("night", W, H), 0, 0); c.drawImage(bg_img("hot", W, H), 0, 0, LINR, paint("#ffffff", 0.9 * q)); psun(c, 420, 380, lerp(130, 250, q), t); lv = lerp(700, 1000, ease(v(0.36, 3.0))); land(c, W, 960, H, SAND, 26, 60); (lv < 995) and waves(c, W, lv, H, t, SEA, 16, 4)
    for k in range(9): p = (t * 0.32 + k / 9) % 1; circle(c, 260 + 180 * k + 40 * math.sin(p * 6 + k), lv - 420 * p, 26 + 50 * p, "#fffaf0", 0.55 * (1 - p) * q)
    tag(c, "ABOUT 1 BILLION YEARS FROM NOW", 1280, 130, v(0.14), 56, "ink", 1); dial(c, 1520, 520, 220, 0.8, None, val="STILL ON"); tag(c, "TIME'S UP", 1000, 660, v(0.84), 84, "terra", -4)

# ================================================================== clocks
def k_fast(c, t, v):
    bg(c, "cream"); x, y, r = 520, 560, 330; circle(c, x + 8, y + 14, r, "#000000", 0.22); rrect(c, x - 40, y - r - 90, 80, 80, 12, INK); circle(c, x, y, r, INK); circle(c, x, y, 0.9 * r, "#fffaf0"); [line(c, x + math.cos(k * math.pi / 30) * 0.8 * r, y + math.sin(k * math.pi / 30) * 0.8 * r, x + math.cos(k * math.pi / 30) * 0.86 * r, y + math.sin(k * math.pi / 30) * 0.86 * r, INK, 9 if k % 5 == 0 else 4) for k in range(60)]
    an = math.radians(-90 + 120 * t + 40 * max(0, t - 4)); line(c, x, y, x + math.cos(an) * 0.72 * r, y + math.sin(an) * 0.72 * r, RED, 16); circle(c, x, y, 24, RED); pg(c, x, y + 120, 70, -160 * t, 12); tag(c, "FASTER, SINCE ABOUT 2020", 1370, 170, v(0.2), 56, "terra", 2)
    T(c, "24 HOURS", 1010, 340, 50, INK, 1, align="l", stroke_col=None); slab(c, 1010, 430, 700, 80, "#63b0a8", 1); T(c, "SOME DAYS, JULY 2025", 1010, 570, 50, INK, v(0.55), align="l", stroke_col=None); (v(0.55) > 0) and slab(c, 1010, 660, 660, 80, TERRA, v(0.55, 1.0)); p = v(0.78); line(c, 1710, 380, 1710, 720, RED, 6, 1, dash=([14, 10], 0)); T(c, "MORE THAN 1 ms SHORT", 1360, 840, 74, RED, p, 760, stroke_col="#fffaf0"); tag(c, "GAP HUGELY EXAGGERATED", 1360, 960, p, 36, "ink")
def k_core(c, t, v):
    bg(c, "table"); x, y, R = 600, 560, 420; pg(c, x, y, R, 20, 8, sun=None); [(circle(c, x, y, k * R, "#fffaf0", stroke=8), circle(c, x, y, k * R, cl)) for k, cl in ((0.88, "#8d3a22"), (0.6, OCHRE))]; w = 16 * math.sin(t * 1.5); c.save(); c.translate(x, y); c.rotate(w - 20); oval(c, 0, 0, 0.34 * R, 0.25 * R, "#fffaf0", stroke=8); oval(c, 0, 0, 0.34 * R, 0.25 * R, "#fff3cf"); line(c, 0.36 * R, 0, 0.6 * R, 0, RED, 12, v(0.6)); line(c, -0.36 * R, 0, -0.6 * R, 0, RED, 12, v(0.6)); c.restore(); tag(c, "INNER CORE", x, y, v(0.55), 40, "ink")
    tag(c, "NATURE, 2026", 1440, 180, v(0.14), 52, "cream", 2); sheet(c, 1100, 330, 700, 400, 16, "#fbefd4"); line(c, 1130, 530, 1770, 530, INK, 3, 0.4); n = int(60 * clamp(t / 6)) + 2; pts = [(1130 + 640 * k / 60, 530 - 120 * math.sin(k / 60 * 2 * math.pi * 1.5)) for k in range(61)]; c.drawPath(poly(pts[:n], False), paint(TERRA, 1, stroke=14)); circle(c, *pts[min(60, n - 1)], 20, RED); T(c, "LENGTH OF DAY", 1450, 375, 40, INK, stroke_col=None); tag(c, "ONE WOBBLE: ABOUT 70 YEARS", 1450, 800, v(0.42), 46, "gold", -1); tag(c, "SKETCH", 1720, 700, 1, 34, "ink")
def k_leap(c, t, v):
    bg(c, "table"); q = v(0.8, 0.4); s = ["23:59:58", "23:59:59", "23:59:60", "00:00:00"][int(t * 0.9) % 4] if q <= 0 else ["23:59:57", "23:59:58", "00:00:00"][int(t * 1.1) % 3]; sheet(c, 360, 250, 1200, 390, 40, INK); rrect(c, 390, 280, 1140, 330, 26, "#0a3a3e"); w = "60" in s and q <= 0; T(c, s, 960, 450, 250, ACCENT if w else CREAM, 1, 1060, stroke_col=None)
    [rrect(c, X - 60, 640, 120, 46, 10, INK) for X in (560, 1360)]; tag(c, "+1 LEAP SECOND" if q <= 0 else "−1 SECOND? NEVER TRIED", 960, 780, v(0.36), 76, "gold" if q <= 0 else "terra", -2); pg(c, 190, 850, 130, 30 - 40 * t, 12); tag(c, "27 ADDED SINCE 1972", 960, 130, v(0.45), 46, "cream", 1); clock(c, 1730, 850, 120, (t * 0.2) % 1)
def k_vote(c, t, v):
    bg(c, "cream"); rng = random.Random(3)
    for k in range(9): X = 130 + 207 * k; h = 250 + 50 * (k % 3) + 70 * eback(v(0.3 + 0.012 * k, 0.4)); cl = ["#8a5a3c", "#c98f68", "#5a3826", "#e0b48e"][k % 4]; line(c, X, H + 40, X, H - h, "#fffaf0", 84); line(c, X, H + 40, X, H - h, [TERRA, "#3f8f8b", OCHRE][k % 3], 68); circle(c, X, H - h - 34, 48, "#fffaf0"); circle(c, X, H - h - 34, 40, cl); [line(c, X + j, H - h - 50, X + j * 1.25, H - h - 104, cl, 17) for j in (-24, -8, 8, 24)]
    q = v(0.42, 0.7); [(c.save(), c.translate(960 + sg * 190 * eout(q), 330 + 60 * q), c.rotate(sg * 14 * q), c.clipRect(skia.Rect.MakeLTRB(-420 if sg < 0 else 0, -200, 0 if sg < 0 else 420, 200)), rrect(c, -390, -120, 780, 240, 22, TERRA), rrect(c, -372, -102, 744, 204, 14, CREAM, stroke=4), T(c, "LEAP SECOND", 0, 0, 100, CREAM, 1, 700, stroke_col=None), c.restore()) for sg in (-1, 1)]
    tag(c, "OCTOBER 2026", 960, 110, v(0.24), 56, "ink", -1); tag(c, "ALLOWED DRIFT: UP TO 1 HOUR", 960, 650, v(0.68), 62, "gold", 1)

# ================================================================== outro
def u_wheel(c, t, v):
    bg(c, "table"); rot = 40 - 40 * t; pg(c, 760, 560, 420, rot, 8); eastarrow(c, 760, 560, 420, t); x, y = 760 + 300 * math.sin(math.radians(20 * math.sin(t * 0.5))), 560 - 40; armchair(c, x, y, 130); doll(c, x, y - 3, 185, TERRA, "sit"); dial(c, 1540, 460, 270, 1 + 0.01 * math.sin(t * 14)); tag(c, "TURNING FOR 4.5 BILLION YEARS", 1380, 930, v(0.7), 52, "gold", -1)
def u_sea(c, t, v):
    bg(c, "dusk"); p = ease(clamp(t / 3)); psun(c, 960, 720 - 330 * p, 150, t); waves(c, W, 700, H, t, SEA, 22, 5, 50, 62); T(c, "MORNINGS", 420, 250, 110, CREAM, v(0.05), 640); T(c, "THE SEA", 1500, 250, 110, ACCENT, v(0.45), 640); c.save(); c.translate(960 + 300 * math.sin(t * 0.3), 790 + 10 * math.sin(t * 2)); c.rotate(4 * math.sin(t * 1.6)); c.drawPath(poly([(-130, 0), (130, 0), (90, 56), (-90, 56)]), paint("#fffaf0")); c.drawPath(poly([(-118, 6), (118, 6), (84, 48), (-84, 48)]), paint(TERRA)); line(c, 0, 0, 0, -210, INK, 10); c.drawPath(poly([(10, -200), (120, -30), (10, -30)]), paint(CREAM)); c.restore()
def u_q(c, t, v):
    bg(c, "table"); pg(c, 600, 600, 400, 10, 0, 0.0, sun=-60 + 7 * t); [pin(c, *q, 90, v(f)) for f, q in ((0.26, (550, 362)), (0.4, (720, 850)))]; T(c, "WHERE WOULD YOU LIVE?", 960, 80, 100, ACCENT, 1, 1700)
    for k, (s, f) in enumerate((("NORTHERN SHORE", 0.26), ("SOUTHERN SHORE", 0.4), ("WALKING AFTER SUNSET", 0.55))): tag(c, s, 1480, 330 + 170 * k, v(f), 56, ("sea", "terra", "gold")[k], (-1, 1, -1)[k])
    a = math.radians(-26 + 4 * math.sin(t)); p = v(0.55); (p > 0) and doll(c, 620 + 20 * t, 660, 190 * eback(p), TERRA, "walk", t); tag(c, "TELL ME IN THE COMMENTS", 1450, 900, v(0.8), 46, "cream")

# ================================================================== SHORTS (1080 x 1920: content 0.20H-0.58H, paper ground below)
SW, SH = 1080, 1920
def sbg(c, t, kind="table", floor="sea"):
    bg(c, kind, SW, SH)
    if floor == "sea": waves(c, SW, 1330, SH, t, "#1b6a72", 24, 5, 50, 95)
    elif floor == "sand": [land(c, SW, 1330 + 130 * k, SH, mix(SAND, TERRA, 0.18 * k), 31 + k, 34) for k in range(4)]
    elif floor == "land": [land(c, SW, 1330 + 130 * k, SH, mix(TERRA, "#7d3018", 0.25 * k), 41 + k, 34) for k in range(4)]
    elif floor == "ice": [land(c, SW, 1330 + 130 * k, SH, mix("#eaf2ea", "#8fb6ba", 0.25 * k), 51 + k, 34) for k in range(4)]
    elif floor == "green": [land(c, SW, 1330 + 130 * k, SH, mix("#5fae7c", "#1f5a4a", 0.25 * k), 61 + k, 34) for k in range(4)]
def smap(c, s, view, y=430, w=960, **kw): return pmap(c, (SW - w) / 2, y, w, s, view=view, **kw)
def s_leave(c, t, v):
    sbg(c, t); s = 1 - 0.95 * ease(clamp((t - 0.2) / 2.4)); pg(c, 540, 790, 320, 20 - 60 * t * s, 0, s, sun=-50)
    p = clamp(t * 3 - 1); [arrow(c, 540, 790 + sg * 150, 540, 790 + sg * (300 + 14 * math.sin(t * 8)), ACCENT, 30, p) for sg in (-1, 1)]
def s_bulge(c, t, v):
    sbg(c, t); section(c, 540, 670, 250, 1 + 0.05 * math.sin(t * 3)); curve(c, arc(540, 690, 400, 100, 165, 20), ACCENT, 18, p=clamp(t * 1.5)); g = v(0.4); o = 12 * math.sin(t * 6); [arrow(c, 540 + sg * (470 + o), 640, 540 + sg * (330 + o), 640, RED, 24, g) for sg in (-1, 1)]; T(c, "8 km OF EXTRA SEA", 540, 1000, 120, ACCENT, v(0.5), 940); tag(c, "SLICE · EXAGGERATED", 540, 1105, 1, 40, "ink")
def s_slide(c, t, v):
    sbg(c, t); s = 1 - ease(clamp((t - 0.7) / 2.6)); section(c, 540, 740, 290, s); [curve(c, arc(540, 740, 430, 390, a0, a1), ACCENT, 20, p=v(0.35, 1.2)) for a0, a1 in ((-14, -66), (14, 66), (194, 246), (166, 114))]; dial(c, 540, 740, 130, s, None)
def s_north(c, t, v):
    sbg(c, t); s = 1 - 0.95 * ease(clamp((t - 0.4) / 3.2)); m = smap(c, s, (-130, 22, 140, 84), 440, 990, frame=12); [tag(c, n, *m(lo, la), v(f), 46, "terra") for n, lo, la, f in (("CANADA", -100, 58, 0.6), ("EUROPE", 8, 48, 0.75), ("RUSSIA", 84, 60, 0.9))]
    pg(c, 540, 890, 200, 20 - 40 * t * s - 5 * t, 40, s, sun=-50); tag(c, "ILLUSTRATION, AFTER ESRI'S MODEL", 540, 1120, 1, 38, "ink")
def s_mega(c, t, v):
    sbg(c, t, floor="sand"); s = 0.6 * (1 - ease(clamp(t / 2.4))); pg(c, 540, 750, 325, 60 - 34 * t, 0, s, sun=-40); p = v(0.45); T(c, "ONE CONTINENT", 540, 750, 110, CREAM, p, 900); tag(c, "ILLUSTRATION, AFTER ESRI'S MODEL", 540, 1105, 1, 38, "ink")
def s_high(c, t, v):
    sbg(c, t, "day"); g = ease(clamp((t - 0.9) / 2.8)); top = 1090 - 560 * g; pts = [(90, 1360), (170, top + 60), (230, top), (700, top), (770, top + 80), (850, 1360)]; c.drawPath(poly(pts), paint("#fffaf0", stroke=14)); c.drawPath(poly(pts), paint(SAND)); c.save(); c.clipPath(poly(pts), doAntiAlias=True); [rect(c, 50, top + 60 + j * 100, 900, 40, "#cfa565", 0.8) for j in range(9)]; c.restore()
    [house(c, X, top, 120, a, b) for X, a, b in ((330, "#fffaf0", TERRA), (480, "#cfe8e2", "#b0502f"))]; doll(c, 620, top, 170, OCHRE, "stand"); waves(c, SW, 1290, SH, t, "#1b6a72", 24, 5, 50, 100); line(c, 900, 1270, 900, top, RED, 10); [line(c, 875, y, 925, y, RED, 10) for y in (1270, top)]; T(c, f"{7 * g:.0f} km", 900, top - 60, 110, RED, 1, 300, stroke_col="#fffaf0"); tag(c, "OUR ROUGH MATH", 850, 1130, v(0.5), 40, "ink")
def s_year(c, t, v):
    if v(0.42) <= 0: sbg(c, t, "night"); cx, cy = 540, 745; oval(c, cx, cy, 400, 250, CREAM, 0.6, stroke=5, dash=([22, 16], 0)); psun(c, cx, cy, 100, t); a = math.radians(200 - 75 * t); ex, ey = cx + 400 * math.cos(a), cy + 250 * math.sin(a); pg(c, ex, ey, 96, 0, 14, 0.0, sun=math.degrees(math.atan2(cx - ex, (cy - ey) * 1.9))); T(c, "1 DAY = 1 YEAR", 540, 1075, 100, ACCENT, 1, 900)
    elif v(0.72) <= 0: b_west(c, t, v)
    else: sbg(c, t); pg(c, 540, 750, 320, 20, 8, 0.0, sun=-80 + 22 * t); dial(c, 850, 1030, 120, 0, None)

def b_west(c, t, v):
    p = ease(clamp(t / 2.2)) if v(0.72) <= 0 or t < 4 else 1; bg(c, "dusk", SW, SH); c.drawImage(bg_img("day", SW, SH), 0, 0, LINR, paint("#ffffff", 0.7 * p)); psun(c, 250 + 60 * p, 1010 - 390 * p - 5 * t, 105, t); land(c, SW, 980, SH, "#3f7f7c", 11, 30); land(c, SW, 1110, SH, "#b0502f", 12, 24); [land(c, SW, 1330 + 130 * k, SH, mix(TERRA, "#7d3018", 0.25 * k + 0.2), 41 + k, 34) for k in range(4)]
    doll(c, 560, 1130, 390, OCHRE, "point", flip=-1); x, y = 860, 640; circle(c, x + 6, y + 10, 140, "#000000", 0.25); circle(c, x, y, 140, TERRA); circle(c, x, y, 122, CREAM); [T(c, s, x + dx, y + dy, 56, RED if s == "W" else INK, stroke_col=None) for s, dx, dy in (("N", 0, -88), ("E", 88, 0), ("S", 0, 88), ("W", -88, 0))]; c.save(); c.translate(x, y); c.rotate(180 + 5 * math.sin(t * 6)); c.drawPath(poly([(58, 0), (0, -15), (0, 15)]), paint(RED)); c.drawPath(poly([(-44, 0), (0, -15), (0, 15)]), paint(INK)); c.restore()
def b_model(c, t, v):
    sbg(c, t, "cream", "land"); f = lerp(1, -1, ease(v(0.42, 0.9))); sheet(c, 110, 420, 860, 620, 40, INK); c.save(); c.clipRect(skia.Rect.MakeXYWH(140, 450, 800, 560)); bg(c, "table", SW, SH); a = 70 * t if f > 0.99 else 70 * t * f; pg(c, 375, 740, 200, 20 - (70 * min(t, 3.6) - 70 * max(0, t - 4.4)), 12); curve(c, arc(375, 745, 225, 70, 165, 20) if f > 0 else arc(375, 745, 225, 70, 15, 160), ACCENT if f > 0 else RED, 18, abs(f)); yr = int(6990 * ease(v(0.62, 2.4))); T(c, f"{yr:,}", 785, 700, 104, ACCENT, 1, 280); T(c, "MODEL YEARS", 785, 785, 42, CREAM, 1, 280); c.restore(); rrect(c, 440, 1040, 200, 50, 6, INK); tag(c, "OPPOSITE SPIN" if f < 0 else "NORMAL SPIN", 375, 495, 1, 46, "terra" if f < 0 else "cream")
def zone(c, m, pts, colr, p):
    if p > 0: q = [m(*a) for a in pts]; P = skia.Path(); P.addPoly([skia.Point(*a) for a in q], True); c.save(); c.clipRect(skia.Rect.MakeXYWH(60, 420, 960, 700)); c.drawPath(P, paint(colr, 0.92 * p, stroke=60)); c.drawPath(P, paint(colr, 0.92 * p)); c.restore()
SAHARA = [(-14, 27), (-8, 31), (8, 33), (20, 30), (31, 29), (35, 23), (33, 17), (20, 16), (5, 17), (-13, 18)]
BRAZ = [(-56, -18), (-48, -21), (-52, -28), (-59, -36), (-64, -40), (-68, -36), (-66, -26), (-61, -20)]
def b_sahara(c, t, v):
    g = ease(v(0.5, 1.2)); sbg(c, t, "table", "sand"); g > 0 and (c.saveLayerAlpha(None, int(255 * g)), sbg(c, t, "table", "green"), c.restore()); m = smap(c, 1, (-24, 4, 44, 48), 440); 
    zone(c, m, SAHARA, mix("#f0cf86", "#3f9a63", g), 1)
    for k in range(7): d = -1 if v(0.18) <= 0 else 1; q = (t * 0.6 + k * 0.29) % 1; X, Y = m(-20 + 9 * k, 10 + 6 * (k % 4) + 4); X += d * 160 * (q - 0.5); arrow(c, X - d * 60, Y, X + d * 60, Y, CREAM, 14, math.sin(math.pi * q))
    if g > 0: [tree(c, *m(lo, la), max(1, 120 * eback(clamp(g * 1.6 - 0.1 * k))), "#1f6a4a") for k, (lo, la) in enumerate(((-8, 20), (3, 26), (12, 19), (22, 26), (29, 19)))]
    tag(c, "SAHARA", *m(12, 35), 1, 60, "cream" if g < 0.5 else "terra")
def b_brazil(c, t, v):
    sbg(c, t, "table", "sand"); m = smap(c, 1, (-84, -46, -28, -8), 430); zone(c, m, BRAZ, "#f0cf86", ease(clamp((t - 0.8) / 1.0))); g = v(0.3)
    [(line(c, X, Y, X, Y - 74 * g, "#3f8f5f", 22), line(c, X - 26, Y - 30, X - 26, Y - 54 * g, "#3f8f5f", 14), line(c, X - 26, Y - 30, X, Y - 30, "#3f8f5f", 14)) for X, Y in (m(-54, -23), m(-61, -31), m(-65, -37))] if g > 0 else None; tag(c, "SOUTHERN BRAZIL", *m(-42, -18), v(0.45), 50, "terra"); tag(c, "ARGENTINA", *m(-46, -39), v(0.72), 50, "terra")
    for k in range(5): q = (t * 0.5 + k * 0.23) % 1; X, Y = m(-78 + 46 * q, -12 - 7 * k); line(c, X, Y, X + 90, Y, CREAM, 8, math.sin(math.pi * q))
def b_ice(c, t, v):
    sbg(c, t, "table", "ice"); m = smap(c, 1, (-26, 38, 26, 70), 440); g = ease(clamp((t - 0.6) / 3.0)); c.save(); c.clipRect(skia.Rect.MakeXYWH(60, 440, 960, 591)); la = lerp(70, 47.5, g); x0, y = m(-26, la); path = geo.land_path((-26, 38, 26, 70), (60, 440, 960, 590)); c.save(); c.clipPath(path, skia.ClipOp.kDifference, True)
    for k in range(9):
        for j in range(12): X, Y = 60 + 110 * k + 55 * (j % 2), y - 58 * j; Y > 380 and c.drawPath(poly([(X - 56, Y - 8), (X - 20, Y - 34), (X + 38, Y - 28), (X + 54, Y + 6), (X + 10, Y + 26), (X - 40, Y + 20)]), paint("#fffaf0", 0.95))
    c.restore(); c.restore(); tag(c, "BAY OF BISCAY", *m(-9, 44.6), v(0.62), 52, "terra"); tag(c, "WINTER SEA ICE", *m(-10, 61), v(0.35), 52, "ink"); [circle(c, (k * 137 + 20 * math.sin(t + k)) % SW, (k * 91 + 150 * t) % 1300, 8, "#ffffff", 0.9) for k in range(26)]; tag(c, "SKETCH", 940, 1000, 1, 40, "cream")
def b_moc(c, t, v):
    sbg(c, t); q = ease(v(0.55, 0.6))
    for i, (n, y, on) in enumerate((("ATLANTIC", 570, 1 - ease(v(0.3, 1.2))), ("PACIFIC", 920, 0.12 + 0.88 * q))):
        sheet(c, 90, y - 150, 900, 290, 20, "#1b6a72"); rect(c, 90, y - 150, 900, 16, "#6cb7ae"); P = arc(540, y + 5, 370, 84, 180, 540, 60); c.drawPath(poly(P), paint(CREAM, 0.25, stroke=22))
        for k in range(8): j = (t * 11 * on + k * 7.5) % 60; a = P[int(j)]; b = P[(int(j) + 1) % 60]; an = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])); c.save(); c.translate(*a); c.rotate(an); c.drawPath(poly([(30, 0), (-18, -24), (-18, 24)]), paint(TERRA if j < 30 else "#8fd0ff", 0.25 + 0.75 * on)); c.restore()
        T(c, n, 540, y - 92, 64, CREAM, 1, 560); (i == 0 and v(0.45) > 0) and stamp(c, "COLLAPSED", 540, y + 28, v(0.45), 1, "#ff8a6a", -5, 74); (i == 1 and q > 0) and tag(c, "NOW RUNNING", 540, y + 14, q, 52, "gold")
def b_less(c, t, v):
    sbg(c, t, "cream", "sand"); g = ease(v(0.15, 1.2)); 
    for i, (n, h, cl) in enumerate((("NORMAL", 520, OCHRE), ("BACKWARDS", lerp(520, 384, g), TERRA))): X = 200 + 380 * i; sheet(c, X, 985 - h, 300, h, 14, cl); [line(c, X + 30, 985 - h + 40 + 60 * k, X + 270, 985 - h + 30 + 60 * k + 12 * math.sin(k + t * 2), "#fffaf0", 7, 0.5) for k in range(int(h / 62))]; T(c, n, X + 150, 1035, 56, INK, 1, 300, stroke_col=None)
    T(c, "−25%", 730, 545, 130, RED, v(0.4), 380, stroke_col="#fffaf0"); tag(c, "DESERT AREA", 350, 430, 1, 48, "ink"); tag(c, "ONE MODEL, NOT A FORECAST", 540, 1112, v(0.72), 46, "cream")
def b_stop(c, t, v):
    sbg(c, t); st = 2.0; r = rev(t, 90, st, 0.8); f = 1 - ease(prog(t, st, 0.8)); pg(c, 540, 730, 320, 40 + r, 12, lerp(0, 1, f if t < st + 0.8 else max(0, 0)), sun=-60); curve(c, arc(540, 735, 365, 100, 15, 160), RED, 20, f); dial(c, 540, 1010, 130, f, None)
def short_scene(c, W_, H_, t, S):
    fn = globals()[S.opts["seq"][0]]; fn(c, t, lambda f, d=0.45: prog(t, S.lt(0, f), d)); hook_text(c, W_, H_, t, S, y=0.205)

SEQ = {"hook": [h_sit, h_fast, h_stop], "rules": [r_two, r_gentle, r_mess, r_keep, r_energy, r_brake], "speed": [s_ground, s_bus, s_sing, s_cities, s_lap, s_orbit],
       "air": [a_wind, a_gust, a_sea, a_pole, a_tea, a_sunc], "slow": [l_rewind, l_brake, l_days, l_year, l_west, l_stars, l_pole], "ocean": [o_watch, o_lift, o_fat, o_heap, o_north, o_drain, o_mega, o_cta],
       "mega": [m_walk, m_chim, m_town, m_air, m_coasts], "life": [f_cor, f_none, f_temp, f_wind, f_sunset, f_walk], "field": [d_shield, d_core, d_tidy, d_likely],
       "thief": [t_moon, t_tides, t_drift, t_lock, t_half, t_sun], "clock": [k_fast, k_core, k_leap, k_vote], "outro": [u_wheel, u_sea, u_q]}
PRE, WIPE = 0.28, 0.34
def runner(seq):
    def scene(c, W_, H_, t, S):
        n = len(seq); i = max([k for k in range(n) if k == 0 or t >= S.ls(k) - PRE])
        def one(k, tt): t0 = 0 if k == 0 else S.ls(k) - PRE; seq[k](c, max(0, tt - t0), lambda f, d=0.45: prog(tt, S.lt(k, f), d))
        q = 1 if i == 0 else prog(t, S.ls(i) - PRE, WIPE)
        if q < 1: one(i - 1, t); x = W_ * ease(q); rect(c, x - 14, 0, 28, H_, CREAM); c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, x, H_)); one(i, t); c.restore(); rect(c, x - 5, 0, 10, H_, TERRA)
        else: one(i, t)
    return scene
SCENES = {"ns13_card": ns13_card, "ns13_short": short_scene, "ns13_title": ns13_title, **{f"ns13_{k}": runner(v) for k, v in SEQ.items()}}
