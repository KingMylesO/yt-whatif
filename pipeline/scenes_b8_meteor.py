"""Batch 08 scenes: What If a Meteor Storm Hit Tonight? (+ teaser and 3200 Phaethon Shorts).

Look: "pine night". Green-black night skies with a faint green airglow along the horizon (no other long-form uses
dark green), a hill-and-pine silhouette with one WATCHER lying on a blanket, and the motif: meteor streaks that all
fan out from one RADIANT point, plus a "METEORS / HOUR" counter (top right) and a clock chip (top left) that tick
through the night in the timeline chapters. Accent lime + mint streaks; coral for risk; the 1833 flashback is a
sepia engraving-style panel. short_b8_phaethon has its own "sodium" look: warm black with sodium-orange glow.
Every scene draws on a virtual 1920x1080 stage (Stage). In Shorts the stage is scaled into the 0.255H..0.58H band and
text sizes are multiplied by ts=1.75. Scenes are time-ordered panels; Shorts pick panels by name with opts["seq"].
"""
import datetime
from common2 import *
import geo
import scenes_b3_kit as kit
import scenes_b6_now as NW  # rock_img (procedural boulders) and cached Earth globe (earth_d)

VW, VH = 1920, 1080
BG_T, BG_B = "#010604", "#0a1f16"
LIME = "#c6ff5e"; MINT = "#8dffc0"; STREAK = "#d9ffe8"; HEADC = "#fffbe8"; CORAL = "#ff6f7d"; ICY = "#bfe8ff"
SEPIA = "#ecd8ad"; SEPIA_D = "#3a2a18"; SUNY = "#ffd36b"; GREEN = "#7dffb0"; RED = "#ff6b6b"; YEL = ACCENT; INK = "#0b1030"
SIL = "#010302"
PAL = dict(accent=LIME, chip="#12301f", title2=LIME)
NA_T, NA_B, NA = "#070406", "#26120a", "#ffb02e"
PAL_NA = dict(accent=NA, chip="#33200c", title2=NA)
CHIPS = {"mt": "#0f2a1c", "na": "#33200c"}
ACC = {"mt": LIME, "na": NA}
_LK = ["mt"]

def acc(): return ACC[_LK[0]]

# ------------------------------------------------------------------ stage + text helpers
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
    C(c, s, x, y, p, ts, size=size, bg=YEL, fg=INK, a=1)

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

# ------------------------------------------------------------------ backgrounds
_BG = {}
def bg_img(W, H, look="mt"):
    k = (W, H, look)
    if k not in _BG:
        surf = skia.Surface(W, H); cc = surf.getCanvas(); M = max(W, H)
        if look == "mt":
            fill_bg(cc, W, H, BG_T, BG_B)
            cc.drawPaint(paint(shader=rad(W * 0.5, H * 1.05, M * 0.75, [(0, "#2f8a55", 0.30), (0.45, "#14452c", 0.12), (1, "#000000", 0)])))
            # faint Milky Way band
            rng = random.Random(8)
            for i in range(60):
                f = i / 59; x = lerp(-0.1, 1.1, f) * W; y = lerp(0.85, -0.1, f) * H + rng.uniform(-0.06, 0.06) * H
                cc.drawCircle(x, y, M * rng.uniform(0.05, 0.11), paint("#cfe8ff", 0.022, blur=M * 0.04))
        else:
            fill_bg(cc, W, H, NA_T, NA_B)
            cc.drawPaint(paint(shader=rad(W * 0.1, H * 0.2, M * 0.8, [(0, "#ff9a2e", 0.22), (0.5, "#7a3a10", 0.08), (1, "#000000", 0)])))
            cc.drawPaint(paint(shader=rad(W * 0.9, H * 0.95, M * 0.5, [(0, "#3a1a50", 0.2), (1, "#000000", 0)])))
        _BG[k] = surf.makeImageSnapshot()
    return _BG[k]

def bg(c, W, H, t, S, look=None, star_a=0.85):
    look = look or _LK[0]
    c.drawImage(bg_img(W, H, look), 0, 0)
    stars(c, W, H, t, star_a, seed=81 if look == "mt" else 82, drift=(-2.0, 0))

def stage_fill(c, top, bot, a=1.0):
    c.drawRect(skia.Rect.MakeXYWH(-40, -40, VW + 80, VH + 80), paint(shader=lin(0, 0, 0, VH, [(0, top, a), (1, bot, a)])))

# ------------------------------------------------------------------ meteors (the motif)
SCOL = [STREAK, STREAK, STREAK, "#fff3c4", MINT, "#ffd9a8", ICY]

def streak(c, x, y, ang, L, q, colr=STREAK, w=4.0, a=1.0):
    """one meteor: starts at (x, y), travels L along ang (radians); q = 0..1 lifecycle."""
    if q <= 0 or q >= 1 or a <= 0: return
    hp = eout(q / 0.75) if q < 0.75 else 1.0
    fade = 1.0 if q < 0.6 else 1 - (q - 0.6) / 0.4
    dx, dy = math.cos(ang), math.sin(ang)
    hx, hy = x + dx * L * hp, y + dy * L * hp
    tl = L * min(hp, 0.55)
    tx, ty = hx - dx * tl, hy - dy * tl
    al = a * fade
    c.drawLine(tx, ty, hx, hy, paint(shader=lin(tx, ty, hx, hy, [(0, colr, 0), (1, colr, 0.9 * al)]), stroke=w))
    if q < 0.75:
        circle(c, hx, hy, w * 2.6, colr, 0.35 * al, blur=w * 1.5)
        circle(c, hx, hy, w * 0.75, HEADC, al)

def field(c, t, rate, rx, ry, seed=1, box=(0, 0, VW, 860), maxrate=48.0, life=0.75, dmin=40, dmax=900, lmin=90, lmax=320,
          w=4.5, a=1.0, trace=0.0):
    """meteors fanning out of a radiant at (rx, ry). rate(time) -> meteors per second (or a number)."""
    rf = rate if callable(rate) else (lambda _t, r=rate: r)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(*box))
    k0 = int(math.floor((t - life) * maxrate)); k1 = int(math.floor(t * maxrate))
    for k in range(k0, k1 + 1):
        tk = k / maxrate
        rng = random.Random(seed * 1000003 + k)
        if rng.random() > rf(tk) / maxrate: continue
        tk += rng.random() / maxrate
        q = (t - tk) / life
        if q <= 0 or q >= 1: continue
        ang = rng.uniform(0, 2 * math.pi); d0 = rng.uniform(dmin, dmax); L = rng.uniform(lmin, lmax) * (0.6 + d0 / dmax)
        x, y = rx + math.cos(ang) * d0, ry + math.sin(ang) * d0
        colr = SCOL[rng.randrange(len(SCOL))]; ww = w * rng.uniform(0.6, 1.4)
        if trace > 0:
            c.drawLine(rx, ry, x, y, paint(LIME, 0.35 * trace * a, stroke=1.6, dash=([10, 9], 0)))
        streak(c, x, y, ang, L, q, colr, ww, a)
    c.restore()

def radiant(c, x, y, t, a=1.0, label=None, ts=1.0):
    if a <= 0: return
    circle(c, x, y, 34, LIME, 0.22 * a, blur=16)
    for k in range(4):
        an = k * math.pi / 2 + t * 0.2
        line(c, x + math.cos(an) * 10, y + math.sin(an) * 10, x + math.cos(an) * 30, y + math.sin(an) * 30, LIME, 3, 0.8 * a)
    circle(c, x, y, 6, "#ffffff", a)
    c.drawCircle(x, y, 52, paint(LIME, 0.6 * a, stroke=2.5, dash=([8, 7], t * 12)))
    if label: T(c, label, x, y - 92, 30, ts, LIME, a, w=800, fam="Inter", maxw=420)

def rate_text(v):
    return f"{int(round(v)):,}"

def counter(c, ts, val, a=1.0, sub="OUR STORM · HYPOTHETICAL"):
    if a <= 0: return
    rrect(c, 1450, 36, 430, 150, 22, "#020a06", 0.82 * a); rrect(c, 1450, 36, 430, 150, 22, LIME, 0.45 * a, stroke=2.5)
    T(c, "METEORS / HOUR", 1665, 70, 24, ts, MINT, a, w=700, fam="Inter", maxw=380, shadow=0)
    T(c, rate_text(val), 1665, 122, 60, ts, LIME, a, maxw=390, shadow=0)
    T(c, sub, 1665, 166, 17, ts, "#9fbfae", a, w=600, fam="Inter", maxw=380, shadow=0)

def clock_chip(c, s, ts, a=1.0):
    C(c, s, 40, 80, a, ts, size=34, align="l", bg="#020a06", dot=LIME)

# ------------------------------------------------------------------ landscape + the watcher
def land(c, t, hy=870, a=1.0, dawn=0.0, watcher=True, colr=SIL, scope=False):
    pts = [(-40, VH + 40), (-40, hy - 10)]
    for i in range(41):
        x = VW * i / 40
        pts.append((x, hy - 40 - 55 * math.sin(i * 0.23 + 0.6) - 18 * math.sin(i * 0.9 + 1.3)))
    pts += [(VW + 40, hy - 10), (VW + 40, VH + 40)]
    lc = mix(colr, "#0c1410", dawn)
    c.drawPath(poly(pts), paint(lc, a))
    rim = mix("#3fae6e", "#ffb070", dawn)
    pth = skia.Path(); pth.moveTo(*pts[2])
    for p in pts[3:-2]: pth.lineTo(*p)
    c.drawPath(pth, paint(rim, 0.25 * a, stroke=2))
    for fx, s in [(0.05, 1.0), (0.09, 0.75), (0.13, 1.15), (0.86, 0.95), (0.9, 1.25), (0.95, 0.8)]:
        x = fx * VW; yy = hy - 40 - 55 * math.sin(fx * 40 * 0.23 + 0.6) - 18 * math.sin(fx * 40 * 0.9 + 1.3) + 12
        pine(c, x, yy, 200 * s, lc, a)
    if scope:  # observatory dome on the hill
        x, y = 420, hy - 100
        rect(c, x - 70, y - 70, 140, 80, lc, a)
        p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(x - 75, y - 140, 150, 140), 180, 180); p.close(); c.drawPath(p, paint(lc, a))
        line(c, x - 6, y - 140, x + 30, y - 70, rim, 3, 0.4 * a)
    if watcher:
        wx, wy = 1180, hy - 62
        rrect(c, wx - 150, wy + 8, 300, 22, 8, mix("#2a5a3e", "#5a3a28", dawn), 0.9 * a)
        rrect(c, wx - 120, wy - 26, 190, 40, 20, lc, a)          # body lying down
        circle(c, wx - 135, wy - 18, 26, lc, a)                  # head
        line(c, wx + 60, wy - 6, wx + 110, wy - 52, lc, 26, a)  # bent knees
        line(c, wx + 110, wy - 52, wx + 150, wy + 4, lc, 24, a)
        line(c, wx - 60, wy - 20, wx - 115, wy - 55, lc, 18, a) # arm under head
        circle(c, wx - 135, wy - 18, 27, rim, 0.25 * a, stroke=2)

def sky_scene(c, t, ts, rate, rx=1100, ry=300, seed=3, dawn=0.0, watcher=True, trace=0.0, scope=False, rad_a=0.0, maxrate=48.0):
    if dawn > 0:
        c.drawRect(skia.Rect.MakeXYWH(-40, -40, VW + 80, VH + 80), paint(shader=lin(0, 0, 0, VH, [(0, "#2a3a6a", dawn), (0.75, "#ff9a5a", dawn), (1, "#ffd08a", dawn)])))
    field(c, t, rate, rx, ry, seed=seed, trace=trace, maxrate=maxrate, a=1 - 0.8 * dawn)
    radiant(c, rx, ry, t, rad_a)
    land(c, t, dawn=dawn, watcher=watcher, scope=scope)

# ------------------------------------------------------------------ props
def rock_p(c, x, y, R, rot=0.0, a=1.0, glow=0.0, look=None):
    """3200 Phaethon: dark blue-grey rubble rock (procedural)."""
    if glow > 0: circle(c, x, y, R * 1.5, "#ff7a2a", glow * 0.45 * a, blur=R * 0.4)
    Rq = max(12, int(R) // 6 * 6)
    img = NW.rock_img(Rq, 83, 0.86, 0.05, light="#9aa0b4", dark="#23252e")
    sc = R / Rq; p = skia.Paint(); p.setAlphaf(clamp(a))
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    c.drawImage(img, -img.width() / 2, -img.height() / 2, skia.SamplingOptions(skia.FilterMode.kLinear), p)
    c.restore()
    if glow > 0:
        c.drawCircle(x, y, R * 0.95, paint(shader=rad(x - R * 0.5, y, R * 1.3, [(0, "#ff9a3a", 0.55 * glow * a), (1, "#ff5a1a", 0)])))

def sat(c, x, y, s, rot=0.0, edge=0.0, a=1.0, body="#e0b04a", panel="#3a6ad8", spin=None):
    """satellite: gold body, two solar wings. edge 0 = panels face us, 1 = edge-on."""
    c.save(); c.translate(x, y); c.rotate(rot)
    for sd in (-1, 1):
        c.save(); c.translate(sd * s * 1.35, 0); c.scale(1, max(0.06, 1 - 0.94 * edge))
        rect(c, -s * 0.85, -s * 0.38, s * 1.7, s * 0.76, panel, a)
        for k in range(1, 4): line(c, -s * 0.85 + k * s * 0.425, -s * 0.38, -s * 0.85 + k * s * 0.425, s * 0.38, "#0b1a40", 2, a * 0.8)
        line(c, -s * 0.85, 0, s * 0.85, 0, "#0b1a40", 2, a * 0.8)
        c.restore()
        line(c, sd * s * 0.45, 0, sd * s * 0.5, 0, "#c9ced8", 4, a)
    rrect(c, -s * 0.48, -s * 0.5, s * 0.96, s * 1.0, s * 0.08, body, a)
    for k in range(3): line(c, -s * 0.4, -s * 0.3 + k * s * 0.3, s * 0.4, -s * 0.25 + k * s * 0.3, "#9a7424", 2, a * 0.7)
    p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(-s * 0.32, -s * 0.95, s * 0.64, s * 0.5), 180, 180); p.close()
    c.drawPath(p, paint("#e8ecf2", a)); line(c, 0, -s * 0.5, 0, -s * 0.75, "#c9ced8", 3, a)
    c.restore()

def comet(c, x, y, s, sx, sy, a=1.0, colr=ICY, tail=1.0):
    ang = math.atan2(y - sy, x - sx); dx, dy = math.cos(ang), math.sin(ang); nx, ny = -dy, dx
    L = s * 9 * tail
    p = poly([(x + nx * s * 0.9, y + ny * s * 0.9), (x + dx * L + nx * s * 2.6, y + dy * L + ny * s * 2.6),
              (x + dx * L - nx * s * 2.6, y + dy * L - ny * s * 2.6), (x - nx * s * 0.9, y - ny * s * 0.9)])
    c.drawPath(p, paint(shader=lin(x, y, x + dx * L, y + dy * L, [(0, colr, 0.6 * a), (1, colr, 0)])))
    circle(c, x, y, s * 2.2, colr, 0.35 * a, blur=s); circle(c, x, y, s * 0.9, "#ffffff", a)

def orbit_el(c, cx, cy, rx, ry, colr, a=1.0, w=3, rot=0.0, dash=True, t=0.0):
    c.save(); c.translate(cx, cy); c.rotate(rot)
    c.drawOval(skia.Rect.MakeLTRB(-rx, -ry, rx, ry), paint(colr, a, stroke=w, dash=([14, 11], -t * 10) if dash else None))
    c.restore()

def el_pt(cx, cy, rx, ry, th, rot=0.0):
    x, y = rx * math.cos(th), ry * math.sin(th); r = math.radians(rot)
    return cx + x * math.cos(r) - y * math.sin(r), cy + x * math.sin(r) + y * math.cos(r)

def sun_s(c, x, y, r, t, a=1.0):
    sun(c, x, y, r, t, a=a, glow=0.9)

def cloud_icon(c, x, y, s, a=1.0, colr="#cfd8e0"):
    cloud(c, x, y, s, colr, a)

def quote_card(c, ts, q, who, x, y, w, p, colr=MINT):
    if p <= 0: return
    h = 260
    rrect(c, x - w / 2, y - h / 2, w, h, 26, "#04120b", 0.9 * p); rrect(c, x - w / 2, y - h / 2, w, h, 26, colr, 0.5 * p, stroke=3)
    T(c, "“", x - w / 2 + 60, y - h / 2 + 50, 120, ts, colr, p, maxw=120, shadow=0)
    words = q.split(); lines_ = []; cur = ""
    for wd in words:
        if tw(cur + " " + wd, 46 * ts, 800) > w - 120 and cur: lines_.append(cur); cur = wd
        else: cur = (cur + " " + wd).strip()
    lines_.append(cur)
    for k, ln in enumerate(lines_[:3]):
        T(c, ln, x, y - 50 + k * 58 * (1 if ts == 1 else 1.2) - (len(lines_) - 1) * 20, 46, ts, "#ffffff", p, w=800, maxw=w - 100, shadow=0)
    T(c, who, x, y + h / 2 - 34, 24, ts, colr, p, w=600, fam="Inter", maxw=w - 80, shadow=0)

def check_x(c, ok, x, y, s, a=1.0):
    if ok: check(c, x, y, s, a, GREEN)
    else: xmark(c, x, y, s * 0.8, a, CORAL)

# ------------------------------------------------------------------ panel runner
def run(c, W, H, t, S, P, order):
    _LK[0] = S.opts.get("look", "mt")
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

def lb(S, *spec):
    """long-form beat list from (line, frac) pairs or plain line indices."""
    out = []
    for s in spec:
        i, f = (s, 0.0) if isinstance(s, int) else s
        out.append(S.lt(i, f))
    return Bt(out)

# ------------------------------------------------------------------ title / cards / ends
def motif(c, W, H, t, S, cx, cy, s, look=None):
    u = S.u * s * (1.15 if S.P else 1.0)
    c.save(); c.translate(cx, cy); c.scale(u, u)
    field(c, t, 30, 0, 0, seed=11, box=(-900, -480, 900, 480), dmin=30, dmax=520, lmin=60, lmax=200, w=4)
    if (look or _LK[0]) == "na":
        rock_p(c, 0, 0, 120, rot=t * 8)
    else:
        radiant(c, 0, 0, t, 1.0)
    c.restore()

def bg_title(c, W, H, t, S): bg(c, W, H, t, S)
def mt8_title(c, W, H, t, S):
    _LK[0] = "mt"; kit.title(c, W, H, t, S, bg_title, motif, PAL)
def mt8_card(c, W, H, t, S):
    _LK[0] = "mt"
    def cbg(c, W, H, t, S):
        bg(c, W, H, t, S)
        with Layer(c, 0.45):
            motif(c, W, H, t, S, W / 2, H / 2, 1.2 if not S.P else 0.9)
    kit.card(c, W, H, t, S, cbg, PAL)
def mt8_end(c, W, H, t, S):
    _LK[0] = "mt"
    def ebg(c, W, H, t, S):
        bg(c, W, H, t, S)
        with Stage(c, S): land(c, t)
    kit.end(c, W, H, t, S, ebg, motif, PAL)
def mt8_endshort(c, W, H, t, S):
    look = S.opts.get("look", "mt"); _LK[0] = look
    kit.end_short(c, W, H, t, S, lambda c, W, H, t, S: bg(c, W, H, t, S, look=look),
                  lambda c, W, H, t, S, cx, cy, s: motif(c, W, H, t, S, cx, cy, s, look=look), PAL_NA if look == "na" else PAL)

# ------------------------------------------------------------------ mt8_hook
def mt8_hook(c, W, H, t, S):
    mode = S.opts.get("mode", "intro")
    long_ = S.n() >= 3
    def rate(tt):
        if not long_: return 40
        if tt < S.ls(1) - 0.3: return 40 * clamp(tt / 0.8 + 0.2)
        if tt < S.ls(2) + 1.0: return 0.25
        return 40 * clamp((tt - S.ls(2) - 1.0) / 1.5)
    def pA(c, ts, b):
        sky_scene(c, t, ts, rate, rx=1000, ry=260, seed=5, scope=not long_ or t < S.ls(1))
        if long_:
            v1 = vis(t, 0.5, S.ls(1) - 0.2)
            T(c, "40 PER SECOND", 960, 470, 120, ts, LIME, v1, stroke=8, stroke_col="#020a06")
            C(c, "LEONIDS · 17–18 NOV 1966 · KITT PEAK, ARIZONA", 960, 590, vis(t, 1.2, S.ls(1) - 0.2), ts, size=30, bg="#020a06")
            C(c, "GEMINIDS 2026: ≈1 A MINUTE (DARK SKY)", 960, 470, vis(t, S.lt(1, 0.2), S.ls(2) + 0.6), ts, size=36, bg="#020a06", dot=MINT)
            v3 = vis(t, S.lt(2, 0.55))
            T(c, "A STORM. TONIGHT?", 960, 470, 110, ts, "#ffffff", v3, stroke=8, stroke_col="#020a06")
        else:
            C(c, "≈144,000 AN HOUR · 1966", 960, 980 - 380, vis(t, 0.5), ts, size=30, bg="#020a06", dot=LIME)
    run(c, W, H, t, S, {"a": pA}, [("a", 0, Bt([0]))])

# ------------------------------------------------------------------ mt8_news
def dec_calendar(c, ts, x, y, w, p, hl=(13, 14), t=0.0):
    if p <= 0: return
    h = w * 0.86
    rrect(c, x - w / 2, y - h / 2, w, h, 24, "#f3f7f2", p); rrect(c, x - w / 2, y - h / 2, w, 110, 24, LIME, p)
    rect(c, x - w / 2, y - h / 2 + 80, w, 30, LIME, p)
    T(c, "DECEMBER 2026", x, y - h / 2 + 58, 50, 1, INK, p, maxw=w - 60, shadow=0)
    d0 = datetime.date(2026, 12, 1).weekday()  # Monday = 0
    cw = (w - 60) / 7; top = y - h / 2 + 150
    for k, dn in enumerate("MTWTFSS"):
        T(c, dn, x - w / 2 + 30 + cw * (k + 0.5), top, 26, 1, "#4a5a52", p, w=700, fam="Inter", shadow=0)
    for d in range(1, 32):
        i = d0 + d - 1; col_, row = i % 7, i // 7
        cx = x - w / 2 + 30 + cw * (col_ + 0.5); cy = top + 58 + row * cw * 0.78
        if d in hl:
            pp = eback(clamp(p * 1.2)); circle(c, cx, cy, cw * 0.42 * pp, CORAL, p)
            T(c, str(d), cx, cy, 34, 1, "#ffffff", p, shadow=0, maxw=cw)
        else:
            T(c, str(d), cx, cy, 30, 1, INK, p * 0.85, w=700, shadow=0, maxw=cw)

GEM = [(-210, -150, "CASTOR"), (-120, -100, "POLLUX"), (-250, 20, ""), (-170, 60, ""), (-90, 140, ""), (-310, 160, ""), (-30, 40, "")]
def gemini(c, x, y, s, a=1.0, ts=1.0, labels=True, t=0.0):
    pts = [(x + px * s, y + py * s) for px, py, _ in GEM]
    for i, j in [(0, 2), (2, 3), (3, 5), (1, 4), (1, 6), (2, 6)]:
        line(c, pts[i][0], pts[i][1], pts[j][0], pts[j][1], MINT, 2.5, 0.45 * a)
    for (px, py), (_, _, nm) in zip(pts, GEM):
        circle(c, px, py, 9 if nm else 6, "#ffffff", a); circle(c, px, py, 18, "#ffffff", 0.15 * a, blur=6)
        if nm and labels: T(c, nm, px, py - 40, 24, ts, MINT, a, w=700, fam="Inter", maxw=240, shadow=0)

def moon_cres(c, x, y, r, frac=0.18, a=1.0, ang=200):
    """thin crescent; lit limb points along screen angle ang (deg)."""
    circle(c, x, y, r * 2.2, "#dfe8ff", 0.10 * a, blur=r * 0.6)
    circle(c, x, y, r, "#8a96b0", 0.10 * a)  # earthshine
    c.save(); c.translate(x, y); c.rotate(ang)
    cut = skia.Path(); cut.addCircle(-r * 2 * frac * 1.2, 0, r * 1.02)
    disc = skia.Path(); disc.addCircle(0, 0, r)
    c.clipPath(cut, skia.ClipOp.kDifference, True)
    c.drawPath(disc, paint("#eef2fa", a))
    c.restore()

def mt8_news(c, W, H, t, S):
    def pCal(c, ts, b):
        dec_calendar(c, ts, 560, 560, 760, vis(t, b(0) + 0.1, d=0.6), t=t)
        gemini(c, 1420, 470, 1.3, vis(t, b(0) + 0.6), ts)
        radiant(c, 1420 - 160 * 1.3, 470 - 150 * 1.3 + 20, t, vis(t, b(0) + 1.0))
        field(c, t, 3.0 * vis(t, b(0) + 1.0), 1420 - 210, 300, seed=7, box=(1000, 0, 1920, 1080), dmin=60, dmax=600)
        C(c, "GEMINIDS · EVERY DECEMBER", 1420, 120, vis(t, b(0) + 0.3), ts, size=34, dot=LIME)
        CY(c, "IMO: PEAK 14 DEC 2026", 1420, 760, vis(t, b(1) + 0.2), ts, size=34)
        C(c, "≈150 / HOUR (PERFECT SKY)", 1420, 870, vis(t, b(2)), ts, size=32, dot=MINT)
        C(c, "BEST NIGHT: 13 → 14 DEC (EARTHSKY)", 1420, 980, vis(t, b(3)), ts, size=30, dot=MINT)
    def pMoon(c, ts, b):
        tt = t - b(0); dusk = clamp(1 - tt / 9)
        c.drawRect(skia.Rect.MakeXYWH(-40, -40, VW + 80, VH + 80), paint(shader=lin(0, 0, 0, VH, [(0, "#1a3a6a", 0.6 * dusk), (0.8, "#d8804a", 0.55 * dusk), (1, "#ffc070", 0.5 * dusk)])))
        my = lerp(560, 860, clamp(tt / 10))
        moon_cres(c, 360, my, 60, 0.18, 1.0, ang=60)
        gemini(c, 1400, lerp(780, 460, clamp(tt / 10)), 1.0, vis(t, b(0) + 1.5), ts, labels=False)
        land(c, t, watcher=True)
        C(c, "WAXING CRESCENT · ≈18% LIT", 560, 200, vis(t, b(0) + 0.4), ts, size=34, dot="#e8ecf4")
        CY(c, "SETS IN THE EVENING", 560, 310, vis(t, b(1)), ts, size=34)
        C(c, "THE REST OF THE NIGHT: DARK", 1400, 200, vis(t, b(2)), ts, size=32, dot=LIME)
    def pUnknown(c, ts, b):
        T(c, "CONFIRMED", 480, 200, 54, ts, GREEN, vis(t, b(0)), maxw=760)
        for k, s_ in enumerate(["PEAK ≈ 14 DECEMBER", "THIN, EARLY-SETTING MOON"]):
            C(c, s_, 480, 320 + k * 110, vis(t, b(0) + 0.3 + k * 0.3), ts, size=32, dot=GREEN)
        T(c, "UNKNOWN", 1440, 200, 54, ts, CORAL, vis(t, b(0) + 0.4), maxw=760)
        cloud_icon(c, 1300, 360, 70, vis(t, b(0) + 0.6))
        T(c, "?", 1520, 350, 120, ts, CORAL, vis(t, b(0) + 0.6), maxw=200)
        C(c, "WEATHER", 1300, 470, vis(t, b(0) + 0.7), ts, size=30)
        C(c, "YOUR COUNT", 1540, 470, vis(t, b(0) + 0.9), ts, size=30)
        # city vs dark site
        for k, (lab, rate, glow) in enumerate([("CITY: A FEW", 0.25, 1.0), ("DARK SITE: 50+ / HOUR (EARTHSKY)", 11.0, 0.0)]):
            x0 = 160 + k * 820; p = vis(t, b(1) + k * 0.5)
            if p <= 0: continue
            with Layer(c, p):
                c.save(); c.clipRect(skia.Rect.MakeXYWH(x0, 600, 780, 380))
                rect(c, x0, 600, 780, 380, "#030c08")
                if not glow:
                    rng_ = random.Random(77)
                    for _ in range(90): circle(c, x0 + rng_.uniform(0, 780), 600 + rng_.uniform(0, 330), rng_.uniform(1, 2.6), "#ffffff", rng_.uniform(0.3, 0.9))
                if glow: c.drawRect(skia.Rect.MakeXYWH(x0, 600, 780, 380), paint(shader=lin(0, 600, 0, 980, [(0, "#3a2a10", 0.2), (1, "#ff9a3a", 0.7)])))
                field(c, t, rate, x0 + 390, 640, seed=20 + k, box=(x0, 600, x0 + 780, 980), dmin=40, dmax=380, lmin=60, lmax=160, maxrate=14)
                if glow: skyline(c, VW, 985, VH, 4, "#0a0806", win=0.8)
                else: hills(c, VW, 960, 25, SIL, 3, H=1000)
                c.restore()
                rrect(c, x0, 600, 780, 380, 18, "#ffffff", 0.35, stroke=3)
            C(c, lab, x0 + 390, 1015, p, ts, size=28, bg=YEL if k else CHIPS["mt"], fg=INK if k else "#ffffff", a=1 if k else 0.88)
    P = {"cal": pCal, "moon": pMoon, "unknown": pUnknown}
    order = [("cal", 0, lb(S, 0, 1, (1, 0.25), (1, 0.75))), ("moon", S.ls(2), lb(S, (2, 0.1), (2, 0.4), (2, 0.75))),
             ("unknown", S.ls(3), lb(S, 3, (3, 0.45)))]
    run(c, W, H, t, S, P, order)

# ------------------------------------------------------------------ mt8_what
US = (-126.0, 23.0, -65.0, 50.5)
def mt8_what(c, W, H, t, S):
    def pSize(c, ts, b):
        # a star, crossed out, then the speck
        p0 = vis(t, b(0)); p1 = vis(t, b(1))
        cx, cy = 480, 520
        circle(c, cx, cy, 150, "#fff6d0", 0.2 * p0 * (1 - p1), blur=40)
        c.save(); c.translate(cx, cy)
        pts = [(math.cos(-math.pi / 2 + k * math.pi / 5) * (120 if k % 2 == 0 else 50), math.sin(-math.pi / 2 + k * math.pi / 5) * (120 if k % 2 == 0 else 50)) for k in range(10)]
        c.drawPath(poly(pts), paint("#fff1b0", p0 * (1 - 0.6 * p1))); c.restore()
        xmark(c, cx, cy, 120, p1, CORAL)
        T(c, "NOT A STAR", cx, 760, 54, ts, CORAL, p1, maxw=700)
        # magnifier with sand grain and pea
        p2 = vis(t, b(2))
        mx, my = 1340, 500
        circle(c, mx, my, 290, "#061810", 0.95 * p2); circle(c, mx, my, 290, MINT, 0.7 * p2, stroke=8)
        line(c, mx + 205, my + 205, mx + 330, my + 330, MINT, 26, 0.8 * p2)
        rng = random.Random(4); pts = []
        for k in range(9):
            an = k / 9 * 6.28; r = 42 * rng.uniform(0.8, 1.05); pts.append((mx - 120 + math.cos(an) * r, my + math.sin(an) * r * 0.85))
        c.drawPath(poly(pts), paint("#d9c08a", p2)); c.drawPath(poly(pts), paint("#8a6a3a", p2, stroke=3))
        circle(c, mx + 120, my, 95, "#7a8a5a", vis(t, b(3)))
        c.drawCircle(mx + 120, my, 95, paint(shader=rad(mx + 90, my - 30, 140, [(0, "#ffffff", 0.35), (1, "#000000", 0.4)]), a=vis(t, b(3))))
        T(c, "SAND GRAIN", mx - 120, my + 140, 30, ts, SEPIA, p2, w=800, fam="Inter", maxw=300)
        T(c, "PEA", mx + 120, my + 140, 30, ts, "#c8e0a0", vis(t, b(3)), w=800, fam="Inter", maxw=300)
        CY(c, "A SPECK OF SPACE DUST", 1340, 900, vis(t, b(2) + 0.4), ts, size=36)
    def pSpeed(c, ts, b):
        rr = (260, 250, 1400, 640)
        geo.draw_map(c, US, rr, land="#1d3b2b", sea="#04100b", outline=MINT, outline_w=1.5)
        rrect(c, rr[0], rr[1], rr[2], rr[3], 14, MINT, 0.5, stroke=3)
        ny = geo.lonlat_xy(-74.0, 40.7, US, rr); la = geo.lonlat_xy(-118.24, 34.05, US, rr)
        for (px, py), nm in ((ny, "NEW YORK"), (la, "LOS ANGELES")):
            circle(c, px, py, 12, CORAL); circle(c, px, py, 24, CORAL, 0.5, stroke=3)
            T(c, nm, px, py + 46, 28, ts, "#ffffff", 1, w=800, fam="Inter", maxw=360)
        q = ((t - b(1)) / 3.2) % 1 if t > b(1) else 0
        if t > b(1):
            hx, hy = lerp(ny[0], la[0], ease(q)), lerp(ny[1], la[1], ease(q)) - 60 * math.sin(math.pi * ease(q))
            line(c, ny[0], ny[1], hx, hy, LIME, 4, 0.6)
            circle(c, hx, hy, 16, LIME, 0.5, blur=8); circle(c, hx, hy, 7, "#ffffff")
        C(c, "11 – 72 KM PER SECOND", 960, 130, vis(t, b(0)), ts, size=38, dot=LIME)
        C(c, "NEW YORK → LOS ANGELES ≈ 3,900 KM", 960, 960, vis(t, b(1)), ts, size=30)
        CY(c, "UNDER A MINUTE AT 72 KM/S (OUR ROUGH MATH)", 960, 1040, vis(t, b(1) + 0.8), ts, size=28)
    def pAir(c, ts, b):
        air_column(c, ts, t, b, show_person=False)
        C(c, "IT EXCITES A COLUMN OF ATOMS · THEY GLOW", 1380, 980, vis(t, b(1)), ts, size=28)
    def pWords(c, ts, b):
        ys = 520
        p1, p2, p3 = vis(t, b(0)), vis(t, b(1)), vis(t, b(2))
        NW.rock(c, 330, ys - 40, 70, 13, sq=0.8, rot=t * 10, a=p1)
        T(c, "METEOROID", 330, ys + 160, 60, ts, LIME, p1, maxw=560); T(c, "IN SPACE", 330, ys + 230, 30, ts, MINT, p1, w=700, fam="Inter", maxw=500)
        if p2 > 0:
            q = ((t - b(1)) / 1.6) % 1
            streak(c, 820, ys - 200, math.radians(35), 420, q, STREAK, 7, p2)
            line(c, 820, ys - 200, 1160, ys + 40, STREAK, 3, 0.25 * p2)
        T(c, "METEOR", 990, ys + 160, 60, ts, "#ffffff", p2, maxw=560); T(c, "THE STREAK OF LIGHT", 990, ys + 230, 30, ts, MINT, p2, w=700, fam="Inter", maxw=500)
        rect(c, 1400, ys + 40, 420, 30, "#2a3a2e", p3); NW.rock(c, 1610, ys + 15, 30, 5, sq=0.75, a=p3)
        T(c, "METEORITE", 1610, ys + 160, 60, ts, SEPIA, p3, maxw=560); T(c, "ON THE GROUND", 1610, ys + 230, 30, ts, MINT, p3, w=700, fam="Inter", maxw=500)
        for x0, x1, p in ((560, 760, p2), (1230, 1420, p3)):
            arrow(c, x0, ys - 20, x1, ys - 20, "#ffffff", 5, 0.5 * p)
    P = {"size": pSize, "speed": pSpeed, "air": pAir, "words": pWords}
    order = [("size", 0, lb(S, (0, 0.0), (0, 0.18), (0, 0.4), (0, 0.75))), ("speed", S.ls(1), lb(S, (1, 0.05), (1, 0.45))),
             ("air", S.ls(2), lb(S, (2, 0.0), (2, 0.45))), ("words", S.ls(3), lb(S, (3, 0.3), (3, 0.55), (3, 0.78)))]
    run(c, W, H, t, S, P, order)

def air_column(c, ts, t, b, show_person=True, shield=0.0):
    """altitude slab 0-130 km: ground, clouds, meteor glow band 80-120 km."""
    x0, x1, y0, y1 = 320, 1820, 80, 900
    def yk(km): return lerp(y1, y0, km / 130)
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), paint(shader=lin(0, y0, 0, y1, [(0, "#020806", 1), (0.7, "#0b2a3a", 1), (1, "#2a6a8a", 1)])))
    band = vis(t, b(0))
    c.drawRect(skia.Rect.MakeLTRB(x0, yk(120), x1, yk(80)), paint(LIME, 0.12 * band))
    line(c, x0, yk(120), x1, yk(120), LIME, 2, 0.5 * band, dash=([10, 8], 0)); line(c, x0, yk(80), x1, yk(80), LIME, 2, 0.5 * band, dash=([10, 8], 0))
    T(c, "80 – 120 KM", x1 - 200, yk(100), 40, ts, LIME, band, maxw=380)
    for k in range(0, 131, 20):
        line(c, x0 - 20, yk(k), x0, yk(k), "#ffffff", 3, 0.6)
        T(c, f"{k} KM", x0 - 40, yk(k), 26, ts, "#cfe3d8", 0.8, w=600, fam="Inter", align="r", maxw=200, shadow=0)
    for cx_ in (520, 900, 1300, 1600): cloud(c, cx_, yk(6), 50, "#dfe8ee", 0.6)
    T(c, "CLOUDS", 700, yk(13), 26, ts, "#dfe8ee", 0.8, w=700, fam="Inter", maxw=300, shadow=0)
    rect(c, x0, y1 - 18, x1 - x0, 18, "#0d1a12")
    # meteors burning out inside the band, with glowing ionised trails
    for k in range(5):
        tk = b(0) + 0.5 + k * 0.7; q = ((t - tk) / 1.8) % 1 if t > tk else 0
        if q <= 0: continue
        sx = 560 + k * 230; sy = yk(125)
        ex, ey = sx + 160, yk(84 + (k * 7) % 12)
        hx, hy = lerp(sx, ex, eout(min(1, q * 1.4))), lerp(sy, ey, eout(min(1, q * 1.4)))
        fade = 1 - q
        c.drawLine(sx, sy, hx, hy, paint(shader=lin(sx, sy, hx, hy, [(0, LIME, 0.0), (1, LIME, 0.9 * fade)]), stroke=10))
        for j in range(8):
            f = j / 7; circle(c, lerp(sx, hx, f), lerp(sy, hy, f), 6, MINT, 0.5 * fade * f, blur=4)
        if q < 0.7: circle(c, hx, hy, 7, "#ffffff", 1)
    if show_person:
        person(c, 1000, y1 - 18, 60, "#ffffff")
        if shield > 0:
            c.drawRect(skia.Rect.MakeLTRB(x0, yk(80), x1, y1 - 18), paint(shader=lin(0, yk(80), 0, y1, [(0, MINT, 0.0), (1, MINT, 0.18 * shield)])))

# ------------------------------------------------------------------ mt8_rules
def mt8_rules(c, W, H, t, S):
    def pStream(c, ts, b):
        sx, sy = 760, 560
        sun_s(c, sx, sy, 40, t)
        orbit_el(c, sx, sy, 330, 330 * 0.42, "#8fb0ff", 0.6, 3, t=t)
        # comet orbit + dust tube
        rot = -18
        for k in range(260):
            th = k / 260 * 2 * math.pi; rng = random.Random(k)
            x, y = el_pt(sx + 420, sy - 40, 760, 210, th, rot)
            circle(c, x + rng.uniform(-14, 14), y + rng.uniform(-14, 14), rng.uniform(1.5, 3.5), MINT, 0.55)
        cth = t * 0.25 + 2.6; cx, cy = el_pt(sx + 420, sy - 40, 760, 210, cth, rot)
        comet(c, cx, cy, 14, sx, sy, vis(t, b(0)))
        eth = math.radians(150) + 0.12 * clamp((t - b(0)) / 6)
        ex, ey = sx + math.cos(eth) * 330, sy + math.sin(eth) * 330 * 0.42
        NW.earth_d(c, ex, ey, 34, rot=150 + t * 5)
        hit = vis(t, b(0) + 3.0)
        if hit > 0: circle(c, ex, ey, 70, LIME, 0.5 * hit * (0.6 + 0.4 * math.sin(t * 6)), stroke=4)
        C(c, "COMET DUST STREAM", 1520, 170, vis(t, b(0) + 0.6), ts, size=32, dot=MINT)
        C(c, "EARTH", ex, ey + 80, vis(t, b(0) + 0.3), ts, size=26)
        CY(c, "EARTH PLOWS THROUGH IT", 1400, 960, vis(t, b(0) + 3.0), ts, size=34)
        C(c, "NOT TO SCALE", 1760, 1040, 1, ts, size=20)
    def pTracks(c, ts, b):
        vx, vy = 960, 600
        c.drawRect(skia.Rect.MakeLTRB(-40, vy, VW + 40, VH + 40), paint(SIL))
        for sd in (-1, 1):
            line(c, vx + sd * 6, vy, vx + sd * 520, VH + 40, "#9aa6a0", 8, 0.9)
        for k in range(1, 12):
            f = (k / 11) ** 2; y = lerp(vy, VH + 40, f); hw = lerp(6, 560, f)
            line(c, vx - hw * 1.15, y, vx + hw * 1.15, y, "#5a4a3a", max(2, 14 * f), 0.9)
        # parallel meteors converging on a radiant above
        rx, ry = 960, 250
        field(c, t, 8, rx, ry, seed=31, box=(0, 0, VW, vy), dmin=80, dmax=700, trace=vis(t, b(0) + 1.0))
        radiant(c, rx, ry, t, vis(t, b(0) + 0.5), "RADIANT", ts)
        CY(c, "ONE POINT IN THE SKY = A PERSPECTIVE TRICK", 960, 1000, vis(t, b(0) + 1.6), ts, size=30)
    def pScale(c, ts, b):
        x0, x1 = 520, 1780
        def xs(v): return lerp(x0, x1, math.log10(v) / 5.3)
        for k, lab in enumerate(["1", "10", "100", "1,000", "10,000", "100,000"]):
            x = xs(10 ** k); line(c, x, 250, x, 900, "#ffffff", 2, 0.15)
            T(c, lab, x, 940, 26, ts, "#cfe3d8", 0.85, w=600, fam="Inter", maxw=200, shadow=0)
        T(c, "METEORS PER HOUR (LOG SCALE)", 1150, 1010, 26, ts, MINT, 0.85, w=700, fam="Inter", maxw=800, shadow=0)
        rows = [("GEMINIDS AT BEST", 150, MINT, b(0)), ("STORM LINE (AMS)", 1000, YEL, b(1)), ("1966 LEONIDS", 144000, LIME, b(2))]
        for k, (lab, v, colr, tt) in enumerate(rows):
            y = 340 + k * 210; p = ease(prog(t, tt, 1.0))
            T(c, lab, x0 - 30, y, 34, ts, colr, vis(t, tt), w=800, align="r", maxw=460)
            if k == 1:
                line(c, xs(1000), 230, xs(1000), 900, YEL, 5, vis(t, tt), dash=([16, 10], 0))
                T(c, "≥ 1,000 = STORM", xs(1000) + 20, y, 34, ts, YEL, vis(t, tt), align="l", maxw=500)
            else:
                rrect(c, x0, y - 35, max(1, (xs(v) - x0) * p), 70, 35, colr, 0.9 * vis(t, tt))
                T(c, f"≈{v:,}", x0 + (xs(v) - x0) * p + 20, y, 38, ts, "#ffffff", vis(t, tt + 0.6), align="l", maxw=360)
    def pRules(c, ts, b):
        sky_scene(c, t, ts, lambda tt: 40 * clamp((tt - b(2)) / 2.0) + 0.5, rx=960, ry=300, seed=9)
        T(c, "THE RULES", 960, 120, 60, ts, LIME, vis(t, b(0)), maxw=800, stroke=6, stroke_col="#020a06")
        for k, s_ in enumerate(["1 · A DENSE RIBBON OF COMET DUST", "2 · A DARK, CLEAR SKY", "3 · 1966 LEVEL: ≈40 PER SECOND"]):
            C(c, s_, 960, 250 + k * 110, vis(t, b(k)), ts, size=36, bg="#020a06", dot=LIME)
    def pX(c, ts, b):
        sky_scene(c, t, ts, 40, rx=960, ry=300, seed=9)
        T(c, "≈1,000×", 960, 360, 220, ts, LIME, vis(t, b(0)), stroke=10, stroke_col="#020a06")
        T(c, "THE GEMINIDS AT THEIR BEST", 960, 560, 54, ts, "#ffffff", vis(t, b(0) + 0.4), stroke=6, stroke_col="#020a06", maxw=1300)
        C(c, "OUR ROUGH MATH: 144,000 ÷ 150", 960, 670, vis(t, b(0) + 0.8), ts, size=28, bg="#020a06")
    P = {"stream": pStream, "tracks": pTracks, "scale": pScale, "rules": pRules, "x1000": pX}
    order = [("stream", 0, lb(S, (0, 0.0))), ("tracks", S.ls(1), lb(S, (1, 0.0))), ("scale", S.ls(2), lb(S, (2, 0.0), (2, 0.35), (2, 0.75))),
             ("rules", S.ls(3), lb(S, (3, 0.12), (3, 0.3), (3, 0.55))), ("x1000", S.ls(4), lb(S, 4))]
    if S.opts.get("seq"):  # short: scale shows all rows quickly
        P["scale"] = lambda c, ts, b: pScale(c, ts, Bt([b(0), b(1), b(2) + 0.3]))
    run(c, W, H, t, S, P, order)

# ------------------------------------------------------------------ mt8_evening
LEO = [(0, 0), (-60, -70), (-50, -150), (10, -200), (80, -170), (60, 20), (300, 40), (330, -60), (60, 20)]
def leo(c, x, y, s, a=1.0, colr=MINT, star="#ffffff"):
    pts = [(x + px * s, y + py * s) for px, py in LEO]
    for i in range(len(pts) - 1): line(c, *pts[i], *pts[i + 1], colr, 2.5, 0.5 * a)
    for p in set(pts): circle(c, p[0], p[1], 8, star, a)

def engraving(c, ts, t, b, p):
    """1833 flashback: sepia engraving-style night with dense hatched streaks."""
    if p <= 0: return
    stage_fill(c, "#e9d3a6", "#cdb07a", p)
    rx, ry = 1100, 180
    rng = random.Random(33)
    for k in range(160):
        ang = rng.uniform(0.2, math.pi - 0.2); d0 = rng.uniform(60, 900); L = rng.uniform(60, 220)
        x, y = rx + math.cos(ang) * d0, ry + math.sin(ang) * d0 * 0.8
        if y > 800: continue
        tw_ = 0.5 + 0.5 * math.sin(t * 2 + k)
        line(c, x, y, x + math.cos(ang) * L, y + math.sin(ang) * L * 0.8, SEPIA_D, 2.5, p * (0.5 + 0.4 * tw_))
    for k in range(0, 1920, 14):  # hatching on the ground
        line(c, k, 840, k + 40, 1080, SEPIA_D, 1.5, 0.35 * p)
    hills(c, VW, 850, 40, "#5a4026", 7, a=p, H=1200)
    for hx in (300, 520, 1500):
        house(c, hx, 880, 150, wall="#4a3420", roof="#2e2012", a=p)
    for k, px in enumerate((820, 900, 960, 1180)):
        person(c, px, 900, 110 + 10 * (k % 2), "#2e2012", look_up=1, a=p, arm_up=1.0 if k in (1, 3) else 0)
    rrect(c, 20, 20, VW - 40, VH - 40, 10, SEPIA_D, 0.8 * p, stroke=10)
    rrect(c, 40, 40, VW - 80, VH - 80, 8, SEPIA_D, 0.5 * p, stroke=3)
    T(c, "NOVEMBER 1833 · NORTH AMERICA", 960, 110, 44, ts, SEPIA_D, p, shadow=0, maxw=1500)

def mt8_evening(c, W, H, t, S):
    def pDusk(c, ts, b):
        sky_scene(c, t, ts, 0.7, rx=1100, ry=330, seed=12, trace=vis(t, b(1) + 0.3), rad_a=vis(t, b(1) + 1.0))
        g = vis(t, b(1) + 0.2)
        if g > 0:
            rng = random.Random(44)
            for k in range(9):
                ang = rng.uniform(0, 6.28); d0 = rng.uniform(160, 700); L = rng.uniform(90, 200)
                x, y = 1100 + math.cos(ang) * d0, 330 + math.sin(ang) * d0
                if y > 760: continue
                line(c, x, y, x + math.cos(ang) * L, y + math.sin(ang) * L, STREAK, 4, 0.55 * g)
                pp = clamp((t - b(1) - 0.6 - k * 0.2) / 0.8)
                if pp > 0: line(c, x, y, lerp(x, 1100, pp), lerp(y, 330, pp), LIME, 2, 0.7 * g, dash=([10, 9], 0))
        clock_chip(c, "9 PM", ts, vis(t, b(0)))
        counter(c, ts, 900, vis(t, b(0) + 0.3))
        C(c, "TRACE EACH STREAK BACKWARDS…", 960, 980 - 300, vis(t, b(1) + 0.3), ts, size=32, bg="#020a06")
        CY(c, "…THEY ALL MEET AT THE RADIANT", 960, 980 - 190, vis(t, b(1) + 2.0), ts, size=32)
    def p1833(c, ts, b):
        engraving(c, ts, t, b, 1.0)
        C(c, "LEONID STORM", 960, 200, vis(t, b(0) + 0.4), ts, size=32, bg=SEPIA_D)
        CY(c, "50,000 – 150,000 / HOUR (ESTIMATES)", 960, 300, vis(t, b(0) + 1.5), ts, size=34)
        C(c, "FRIGHTENED · AN OMEN?", 960, 400, vis(t, b(1)), ts, size=32, bg=SEPIA_D)
    def pOlm(c, ts, b):
        stage_fill(c, "#e9d3a6", "#cdb07a", 1)
        # star chart with Leo; every streak traced back to one point
        lx, ly = 1250, 560
        rrect(c, 760, 160, 1000, 800, 16, "#0c1a24", 0.95)
        c.save(); c.clipRect(skia.Rect.MakeXYWH(760, 160, 1000, 800))
        rng = random.Random(5)
        for k in range(26):
            ang = rng.uniform(0, 6.28); d0 = rng.uniform(80, 420); L = rng.uniform(60, 150)
            x, y = lx - 60 + math.cos(ang) * d0, ly - 160 + math.sin(ang) * d0
            p = vis(t, b(0) + 0.6 + k * 0.08)
            line(c, x, y, x + math.cos(ang) * L, y + math.sin(ang) * L, STREAK, 4, p)
            line(c, lx - 60, ly - 160, x, y, LIME, 1.5, 0.6 * vis(t, b(0) + 2.5), dash=([8, 8], 0))
        leo(c, lx, ly, 1.3, 1.0)
        radiant(c, lx - 60, ly - 160, t, vis(t, b(0) + 2.5))
        c.restore()
        T(c, "LEO (SCHEMATIC)", lx, 920, 26, ts, MINT, 1, w=700, fam="Inter", maxw=600, shadow=0)
        # newspaper reports flying in
        for k in range(6):
            p = ease(prog(t, b(0) + k * 0.25, 0.8))
            x = lerp(-200 + (k % 3) * 120, 230 + (k % 2) * 140, p); y = lerp(1200, 260 + k * 110, p)
            c.save(); c.translate(x, y); c.rotate(-8 + k * 5)
            rect(c, -120, -60, 240, 120, "#f6efe0", 0.95); rect(c, -100, -45, 200, 16, "#3a2a18", 0.8)
            for j in range(4): rect(c, -100, -15 + j * 16, 200 - (j % 2) * 40, 7, "#7a6a58", 0.6)
            c.restore()
        C(c, "DENISON OLMSTED · YALE", 330, 100, vis(t, b(0)), ts, size=30, bg=SEPIA_D)
        CY(c, "A FIXED POINT IN LEO", 1260, 100, vis(t, b(0) + 2.5), ts, size=32)
        C(c, "NOT WEATHER: FROM SPACE", 1260, 1015, vis(t, b(1)), ts, size=32, bg=SEPIA_D)
    P = {"dusk": pDusk, "1833": p1833, "olmsted": pOlm}
    order = [("dusk", 0, lb(S, 0, 1)), ("1833", S.ls(2), lb(S, 2, 3)), ("olmsted", S.ls(4), lb(S, 4, (4, 0.7)))]
    run(c, W, H, t, S, P, order)

# ------------------------------------------------------------------ mt8_midnight
def mt8_midnight(c, W, H, t, S):
    def pBuild(c, ts, b):
        def rate_hr(tt): return 600 * (1 + 8 * clamp((tt - b(0)) / 12)) ** 2.0 if tt > b(0) else 600
        sky_scene(c, t, ts, lambda tt: min(48, rate_hr(tt) / 3600 * 6), rx=1050, ry=230, seed=14)
        clock_chip(c, "MIDNIGHT", ts, vis(t, b(0)))
        counter(c, ts, rate_hr(t), 1)
    def pColors(c, ts, b):
        cols = [("#ffffff", 1.0), ("#fff1a8", 1.4), (MINT, 1.1), ("#ffb56b", 1.6), ("#9fd8ff", 0.8), ("#ffffff", 2.2)]
        for k, (colr, wmul) in enumerate(cols):
            tk = b(0) + 0.3 + k * 0.45; q = ((t - tk) / 2.2) % 1 if t > tk else 0
            x = 200 + k * 270; y = 180 + (k % 3) * 110
            streak(c, x, y, math.radians(48), 520, q * 0.95 + 0.02, colr, 5 * wmul)
        land(c, t)
        C(c, "FAINT AND QUICK", 420, 690, vis(t, b(0) + 0.3), ts, size=30, bg="#020a06")
        C(c, "BRIGHT ENOUGH TO GASP", 1420, 690, vis(t, b(0) + 1.2), ts, size=30, bg="#020a06")
        CY(c, "GEMINIDS: BRIGHT, OFTEN COLORFUL (EARTHSKY)", 960, 790, vis(t, b(1)), ts, size=30)
    def pSpeed(c, ts, b):
        for k, (lab, v, colr) in enumerate([("LEONIDS ≈ 71 KM/S", 71, LIME), ("GEMINIDS ≈ 35 KM/S", 35, MINT)]):
            y = 380 + k * 300
            rrect(c, 160, y - 90, 1600, 180, 90, "#04120b", 0.9); rrect(c, 160, y - 90, 1600, 180, 90, colr, 0.35, stroke=3)
            tt = t - b(0) - 0.3 - k * 0.2
            if tt > 0:
                q = (tt * v / 71 / 1.4) % 1
                hx = lerp(230, 1690, q)
                c.drawLine(max(230, hx - 420), y, hx, y, paint(shader=lin(max(230, hx - 420), y, hx, y, [(0, colr, 0), (1, colr, 1)]), stroke=14))
                circle(c, hx, y, 14, "#ffffff")
            T(c, lab, 960, y - 140, 40, ts, colr, vis(t, b(0) + k * 0.4), maxw=1200)
        CY(c, "OUR STORM: THE FAST KIND", 960, 980, vis(t, b(1)), ts, size=32)
    def p1966(c, ts, b):
        sky_scene(c, t, ts, 40, rx=980, ry=240, seed=19, scope=True, watcher=False)
        C(c, "KITT PEAK, ARIZONA · 17–18 NOV 1966", 960, 640, vis(t, b(0)), ts, size=32, bg="#020a06", dot=LIME)
        CY(c, "≈40 PER SECOND · ≈144,000 / HOUR", 960, 745, vis(t, b(1)), ts, size=34)
    def pQuotes(c, ts, b):
        sky_scene(c, t, ts, 40, rx=980, ry=240, seed=19, watcher=True)
        quote_card(c, ts, "It looked like every star in the sky was falling.", "EYEWITNESS, TEXAS · VIA SPACE.COM", 960, 330, 1500, vis(t, b(0)))
        quote_card(c, ts, "The sky was full. It took your breath away.", "EYEWITNESS, MINNESOTA · VIA SPACE.COM", 960, 680, 1500, vis(t, b(1)), colr=LIME)
    P = {"build": pBuild, "colors": pColors, "speed": pSpeed, "p1966": p1966, "quotes": pQuotes}
    order = [("build", 0, lb(S, 0)), ("colors", S.ls(1), lb(S, (1, 0.0), (1, 0.55))), ("speed", S.ls(2), lb(S, (2, 0.0), (2, 0.6))),
             ("p1966", S.ls(3), lb(S, (3, 0.0), (3, 0.1))), ("quotes", S.lt(3, 0.3), lb(S, (3, 0.32), (3, 0.62)))]
    run(c, W, H, t, S, P, order)

# ------------------------------------------------------------------ mt8_peak
def mt8_peak(c, W, H, t, S):
    def pStorm(c, ts, b):
        sky_scene(c, t, ts, 40, rx=980, ry=260, seed=23)
        clock_chip(c, "3 AM", ts, vis(t, b(0)))
        counter(c, ts, 144000, 1)
        CY(c, "ALL POINTING BACK TO ONE SPOT", 960, 700, vis(t, b(0) + 3.0), ts, size=32)
    def pCount(c, ts, b):
        sky_scene(c, t, ts, 40, rx=980, ry=260, seed=24)
        tt = max(0.0, t - b(0))
        n = int(tt) + 1
        rrect(c, 260, 330, 620, 300, 26, "#020a06", 0.9); rrect(c, 1040, 330, 620, 300, 26, "#020a06", 0.9)
        T(c, "YOU COUNT", 570, 390, 34, ts, MINT, 1, w=700, fam="Inter", maxw=560, shadow=0)
        T(c, f"{n}", 570, 520, 130, ts, "#ffffff", 1, maxw=560, shadow=0)
        T(c, "THE SKY", 1350, 390, 34, ts, LIME, 1, w=700, fam="Inter", maxw=560, shadow=0)
        T(c, f"{int(tt * 40) + 40:,}", 1350, 520, 130, ts, LIME, 1, maxw=560, shadow=0)
        CY(c, "39 BEHIND, EVERY SECOND", 960, 720, vis(t, b(0) + 1.2), ts, size=38)
    def pAir(c, ts, b):
        air_column(c, ts, t, b, show_person=True, shield=vis(t, b(1)))
        CY(c, "NO REAL DANGER ON THE GROUND (AMS)", 1070, 980, vis(t, b(0) + 0.8), ts, size=30)
        C(c, "PROTECTED BY MILES OF AIR", 1070, 1050 - 0, vis(t, b(1)), ts, size=26)
    def pGrain(c, ts, b):
        # a tiny grain on a balance pan
        cx, cy = 600, 560
        line(c, cx, cy - 200, cx, cy + 220, "#cfd8d2", 10); rect(c, cx - 140, cy + 220, 280, 22, "#cfd8d2")
        tilt = 0.06 * math.sin(t * 1.3)
        c.save(); c.translate(cx, cy - 200); c.rotate(math.degrees(tilt))
        line(c, -300, 0, 300, 0, "#cfd8d2", 10)
        for sd in (-1, 1):
            line(c, sd * 300, 0, sd * 300 - 80, 180, "#cfd8d2", 3); line(c, sd * 300, 0, sd * 300 + 80, 180, "#cfd8d2", 3)
            oval(c, sd * 300, 185, 110, 18, "#9aa6a0")
        circle(c, -300, 168, 9, SEPIA); circle(c, -300, 168, 22, LIME, 0.4, stroke=3)
        c.restore()
        T(c, "< 1–2 GRAMS", 1420, 420, 120, ts, LIME, vis(t, b(0) + 0.3), maxw=740)
        C(c, "MOST VISIBLE METEORS (AMS)", 1420, 560, vis(t, b(0) + 0.8), ts, size=32)
        CY(c, "A LIGHT SHOW, NOT AN ATTACK", 1420, 700, vis(t, b(1)), ts, size=36)
    P = {"storm": pStorm, "count": pCount, "air": pAir, "grain": pGrain}
    order = [("storm", 0, lb(S, 0)), ("count", S.ls(1), lb(S, 1)), ("air", S.ls(2), lb(S, (2, 0.0), (2, 0.55))),
             ("grain", S.lt(3, 0.35), lb(S, (3, 0.35), (3, 0.8)))]
    run(c, W, H, t, S, P, order)

# ------------------------------------------------------------------ mt8_orbit
def mt8_orbit(c, W, H, t, S):
    def pGlobe(c, ts, b):
        ex, ey = 700, 450
        # parallel dust stream from the upper right
        for k in range(26):
            rng = random.Random(k); y0 = -200 + k * 40; ph = (t * 0.6 + rng.random()) % 1
            x = lerp(2100, 300, ph); y = y0 + lerp(0, 700, ph) * 0.55
            line(c, x, y, x + 90, y - 50, MINT, 3, 0.55)
            circle(c, x, y, 3, "#ffffff", 0.8)
        NW.earth_d(c, ex, ey, 230, rot=40 + t * 4)
        for k in range(9):
            th = t * (0.3 + 0.04 * k) + k * 0.7
            rx_, ry_ = 300 + k * 18, 90 + k * 8
            x, y = ex + math.cos(th) * rx_, ey + math.sin(th) * ry_ - k * 6
            if math.sin(th) < 0 and abs(x - ex) < 230: continue
            sat(c, x, y, 10, rot=th * 20)
        C(c, "SATELLITES", 1450, 210, vis(t, b(0) + 0.4), ts, size=32, dot="#e0b04a")
        CY(c, "NO AIR TO HIDE BEHIND", 1450, 330, vis(t, b(1)), ts, size=34)
    def pOly(c, ts, b):
        hitt = b(1)
        spin = 0 if t < hitt else (t - hitt) * 70
        sat(c, 960, 520, 120, rot=spin * 0.6, a=1)
        if t < hitt:
            q = clamp((t - (hitt - 1.2)) / 1.2)
            if q > 0: streak(c, 1700, 120, math.atan2(520 - 120, 960 - 1700), 860, min(0.74, q * 0.74), LIME, 6)
        fl = clamp(1 - (t - hitt) / 0.9) if t >= hitt else 0
        if fl > 0:
            circle(c, 980, 500, 200 * (1 - fl) + 40, "#e8d0ff", 0.8 * fl, blur=20)
            for k in range(10):
                an = k * 0.628; line(c, 980, 500, 980 + math.cos(an) * 220 * (1 - fl * 0.5), 500 + math.sin(an) * 220 * (1 - fl * 0.5), "#d8b8ff", 4, fl)
        C(c, "AUGUST 1993 · PERSEIDS", 420, 130, vis(t, b(0)), ts, size=32, dot=LIME)
        C(c, "ESA'S OLYMPUS", 420, 230, vis(t, b(0) + 0.6), ts, size=32, dot="#e0b04a")
        CY(c, "STRIKE → PLASMA → GYRO DOWN (NASA MEO)", 960, 930, vis(t, b(1) + 0.4), ts, size=30)
    def pFuel(c, ts, b):
        sat(c, 520, 500, 90, rot=lerp(40, 0, ease(prog(t, b(0), 2.5))))
        p = ease(prog(t, b(0) + 0.8, 5.5)); lvl = lerp(0.85, 0.04, p)
        x, y, w, h = 1150, 220, 220, 560
        rrect(c, x, y, w, h, 30, "#04120b", 0.95); rrect(c, x, y, w, h, 30, "#ffffff", 0.6, stroke=4)
        rrect(c, x + 16, y + 16 + (h - 32) * (1 - lvl), w - 32, (h - 32) * lvl, 18, mix(CORAL, LIME, lvl))
        T(c, "FUEL", x + w / 2, y - 50, 40, ts, "#ffffff", 1, maxw=300)
        C(c, "BACK UNDER CONTROL, DAYS LATER", 520, 800, vis(t, b(0) + 0.3), ts, size=30)
        CY(c, "FUEL NEARLY GONE · MISSION OVER", 1260, 900, vis(t, b(1)), ts, size=32)
    def pProtect(c, ts, b):
        e = ease(prog(t, b(1), 1.5))
        rx, ry = 1700, 160
        field(c, t, 6, rx, ry, seed=41, box=(0, 0, VW, VH), dmin=100, dmax=900, w=3)
        sat(c, 700, 560, 130, rot=-20, edge=e)
        T(c, "NASA → SHOWER FORECASTS → OPERATORS", 960, 110, 44, ts, LIME, vis(t, b(0)), maxw=1700)
        for k, s_ in enumerate(["PANELS EDGE-ON TO THE STREAM", "SENSITIVE GEAR AWAY FROM THE RADIANT", "SHUTTERS CLOSED OVER OPTICS"]):
            C(c, s_, 1380, 440 + k * 120, vis(t, b(1) + k * 1.3), ts, size=30, dot=GREEN)
    def pBusy(c, ts, b):
        for k in range(12):
            col_, row = k % 4, k // 4
            x, y = 360 + col_ * 400, 300 + row * 260
            rrect(c, x - 170, y - 110, 340, 220, 20, "#04120b", 0.9); rrect(c, x - 170, y - 110, 340, 220, 20, MINT, 0.3, stroke=2)
            e = ease(prog(t, b(0) + 0.2 + k * 0.18, 0.8))
            sat(c, x, y - 10, 34, edge=e)
            check(c, x + 130, y + 75, 18, e, GREEN)
        CY(c, "A VERY BUSY NIGHT", 960, 1020, vis(t, b(0) + 0.6), ts, size=34)
    P = {"globe": pGlobe, "olympus": pOly, "fuel": pFuel, "protect": pProtect, "busy": pBusy}
    order = [("globe", 0, lb(S, 0, 1)), ("olympus", S.ls(2), lb(S, (2, 0.05), (2, 0.6))), ("fuel", S.ls(3), lb(S, (3, 0.0), (3, 0.5))),
             ("protect", S.ls(4), lb(S, (4, 0.0), (4, 0.35))), ("busy", S.ls(5), lb(S, 5))]
    run(c, W, H, t, S, P, order)

# ------------------------------------------------------------------ mt8_fireball
CHB = (15.0, 38.0, 105.0, 66.0)
def mt8_fireball(c, W, H, t, S):
    def pVenus(c, ts, b):
        land(c, t)
        vx, vy = 420, 520
        circle(c, vx, vy, 40, "#fff8e0", 0.35, blur=18); circle(c, vx, vy, 10, "#ffffff")
        T(c, "VENUS", vx, vy + 60, 28, ts, "#fff1c8", 1, w=700, fam="Inter", maxw=300, shadow=0)
        tt = t - b(0) - 1.0
        if tt > 0:
            q = (tt / 2.6) % 1
            hx, hy = lerp(1800, 900, q), lerp(120, 560, q)
            c.drawLine(lerp(1800, 900, max(0, q - 0.35)), lerp(120, 560, max(0, q - 0.35)), hx, hy, paint(shader=lin(1800, 120, hx, hy, [(0, "#ffd9a0", 0), (1, "#fff3d0", 1)]), stroke=14))
            circle(c, hx, hy, 70, "#ffe6b0", 0.45, blur=30); circle(c, hx, hy, 18, "#ffffff")
        CY(c, "BRIGHTER THAN VENUS = A FIREBALL", 960, 120, vis(t, b(0) + 1.0), ts, size=34)
        C(c, "BIG ONES ARE RARE", 960, 230, vis(t, b(1)), ts, size=30)
    def pChel(c, ts, b):
        stage_fill(c, "#1a2a4a", "#c87a5a", 1)
        tt = t - b(0); q = clamp(tt / 3.0)
        x0, y0, x1, y1 = 1900, 60, 700, 520
        hx, hy = lerp(x0, x1, q), lerp(y0, y1, q)
        c.drawLine(x0, y0, hx, hy, paint(shader=lin(x0, y0, hx, hy, [(0, "#f0e8e0", 0.25), (1, "#fff8e8", 0.9)]), stroke=26))
        for k in range(14):
            f = k / 13; circle(c, lerp(x0, hx, f), lerp(y0, hy, f) + 6, 22 + 10 * f, "#e8e0d8", 0.18, blur=8)
        if q >= 1:
            fl = clamp(1 - (tt - 3.0) / 1.2)
            circle(c, x1, y1, 160 - 60 * fl, "#fff6e0", 0.3 + 0.6 * fl, blur=40)
        else:
            circle(c, hx, hy, 50, "#fff6e0", 0.8, blur=16); circle(c, hx, hy, 16, "#ffffff")
        skyline(c, VW, 1000, VH, 12, "#0c0d12", win=0.6, maxh=0.22)
        rect(c, -40, 1000, VW + 80, 100, "#dfe6ee", 0.9)
        C(c, "2013 · CHELYABINSK, RUSSIA", 420, 110, vis(t, b(0) + 0.2), ts, size=32, dot=LIME)
        C(c, "HOUSE-SIZED · 18+ KM/S", 420, 210, vis(t, b(0) + 1.0), ts, size=30)
        C(c, "BURST ≈23 KM UP", 420, 310, vis(t, b(1)), ts, size=30, dot=CORAL)
        CY(c, "≈440,000 TONS OF TNT", 420, 410, vis(t, b(2)), ts, size=32)
    def pMap(c, ts, b):
        rr = geo.map_rect(CHB, 960, 560, height=760)
        geo.draw_map(c, CHB, rr, land="#26402f", sea="#06131c", outline=MINT, outline_w=1.5)
        rrect(c, rr[0], rr[1], rr[2], rr[3], 12, MINT, 0.5, stroke=3)
        for lon, lat, nm, big in [(61.4, 55.15, "CHELYABINSK", True), (37.62, 55.75, "MOSCOW", False)]:
            x, y = geo.lonlat_xy(lon, lat, CHB, rr)
            if big:
                r = 40 + 18 * math.sin(t * 3)
                c.drawCircle(x, y, r, paint(CORAL, 0.7 * vis(t, b(0)), stroke=4, dash=([10, 8], t * 20)))
            circle(c, x, y, 11 if big else 7, CORAL if big else "#ffffff")
            T(c, nm, x, y - 44, 30 if big else 24, ts, "#ffffff", 1, w=800, fam="Inter", maxw=420)
        C(c, "WINDOWS BROKEN OVER 500+ KM²", 960, 110, vis(t, b(0) + 0.3), ts, size=32, dot=CORAL)
        C(c, "1,600+ HURT, MOSTLY BY BROKEN GLASS", 960, 1010, vis(t, b(0) + 1.6), ts, size=30)
    def pCompare(c, ts, b):
        p = vis(t, b(0))
        circle(c, 480, 520, 200, "#061810", 0.95); circle(c, 480, 520, 200, MINT, 0.6, stroke=6)
        circle(c, 480, 520, 18, SEPIA)
        T(c, "SHOWER CRUMB", 480, 800, 44, ts, MINT, 1, maxw=600); T(c, "SAND GRAIN TO PEA", 480, 860, 28, ts, "#cfe3d8", 1, w=700, fam="Inter", maxw=600)
        NW.rock(c, 1400, 500, 230, 5, sq=0.85, rot=t * 4)
        T(c, "CHELYABINSK ROCK", 1400, 800, 44, ts, SEPIA, 1, maxw=700); T(c, "HOUSE-SIZED", 1400, 860, 28, ts, "#cfe3d8", 1, w=700, fam="Inter", maxw=600)
        T(c, "≠", 940, 520, 160, ts, "#ffffff", 1, maxw=200)
        CY(c, "A STORM DOESN'T BRING A CHELYABINSK", 960, 990, vis(t, b(1)), ts, size=32)
    P = {"venus": pVenus, "chel": pChel, "map": pMap, "compare": pCompare}
    order = [("venus", 0, lb(S, (0, 0.0), (0, 0.65))), ("chel", S.ls(1), lb(S, (1, 0.0), (1, 0.55), (1, 0.75))), ("map", S.ls(2), lb(S, 2)),
             ("compare", S.ls(3), lb(S, (3, 0.0), (3, 0.6)))]
    run(c, W, H, t, S, P, order)

# ------------------------------------------------------------------ mt8_forecast
def mt8_forecast(c, W, H, t, S):
    def pQ(c, ts, b):
        sky_scene(c, t, ts, 1.5, rx=980, ry=260, seed=50)
        T(c, "A SURPRISE STORM?", 960, 420, 120, ts, "#ffffff", vis(t, b(0) + 0.2), stroke=8, stroke_col="#020a06")
        CY(c, "THESE DAYS: PROBABLY NOT", 960, 580, vis(t, b(0) + 2.0), ts, size=36)
    def pComet(c, ts, b):
        sx, sy = 640, 560
        sun_s(c, sx, sy, 36, t)
        orbit_el(c, sx, sy, 300, 300 * 0.45, "#8fb0ff", 0.55, 3, t=t)
        rot = 12
        for k in range(320):
            th = k / 320 * 2 * math.pi; rng = random.Random(k + 9)
            x, y = el_pt(sx + 520, sy + 20, 900, 260, th, rot)
            circle(c, x + rng.uniform(-10, 10), y + rng.uniform(-10, 10), rng.uniform(1.5, 3), "#ffd9a8", 0.5 * vis(t, b(0) + 0.6))
        cx, cy = el_pt(sx + 520, sy + 20, 900, 260, t * 0.18 + 3.4, rot)
        comet(c, cx, cy, 14, sx, sy)
        NW.earth_d(c, sx + math.cos(2.3) * 300, sy + math.sin(2.3) * 135, 26, rot=150)
        CY(c, "1860s: SHOWERS FOLLOW COMETS", 1300, 120, vis(t, b(0)), ts, size=34)
        C(c, "SCHIAPARELLI: PERSEIDS ↔ COMET SWIFT-TUTTLE", 1100, 1000, vis(t, b(1)), ts, size=30, dot="#ffd9a8")
        C(c, "NOT TO SCALE", 1760, 220, 1, ts, size=20)
    def pTrails(c, ts, b):
        # several ribbons (one per past return), drifting apart; Earth's orbit cuts through
        base = [(-140, 0.55, "OLD, SPREAD OUT"), (-60, 0.8, ""), (40, 1.0, ""), (120, 1.2, "YOUNG, DENSE")]
        for k, (off, dens, lab) in enumerate(base):
            p = vis(t, b(0) + k * 0.5)
            young = k == 3
            colr = LIME if young else MINT
            wid = 26 if young else 60 - k * 8
            pth = skia.Path()
            for i in range(41):
                x = lerp(80, 1840, i / 40); y = 420 + off + 70 * math.sin(i / 40 * 3.0 + k * 0.6) + (k - 1.5) * 30 * math.sin(i / 40 * 6)
                (pth.moveTo if i == 0 else pth.lineTo)(x, y)
            c.drawPath(pth, paint(colr, (0.12 + 0.05 * dens) * p, stroke=wid * 2.2))
            c.drawPath(pth, paint(colr, 0.55 * p, stroke=3, dash=([12, 10], -t * 20)))
            if lab: C(c, lab, 380 if not young else 1500, 420 + off - (110 if not young else -110) + (k - 1.5) * 0, p, ts, size=26)
        # Earth's orbit (vertical arc) crossing the young trail
        ex = 1120; line(c, ex, 100, ex, 980, "#8fb0ff", 4, 0.6, dash=([14, 10], -t * 12))
        ep = ease(prog(t, b(1), 3.5)); ey = lerp(120, 940, ep)
        NW.earth_d(c, ex, ey, 34, rot=150 + t * 5)
        ycross = 420 + 120 + 70 * math.sin((ex - 80) / 1760 * 3.0 + 3 * 0.6) + 1.5 * 30 * math.sin((ex - 80) / 1760 * 6)
        if abs(ey - ycross) < 60: circle(c, ex, ey, 90, LIME, 0.6, stroke=6)
        T(c, "EARTH'S PATH", ex + 40, 130, 26, ts, "#8fb0ff", 1, w=700, fam="Inter", align="l", maxw=400, shadow=0)
        CY(c, "EACH PASS OF THE COMET = A NEW TRAIL", 960, 70 + 920, vis(t, b(0)), ts, size=30)
        C(c, "SCHEMATIC", 1780, 1040, 1, ts, size=20)
    def p1999(c, ts, b):
        cx, cy = 560, 540
        clock(c, cx, cy, 250, (2 + 8 / 60) / 12)
        T(c, "02:08 UT", cx, cy + 330, 64, ts, LIME, 1, maxw=600)
        T(c, "18 NOV 1999", cx, cy + 400, 30, ts, MINT, 1, w=700, fam="Inter", maxw=600)
        C(c, "ASHER & McNAUGHT", 1340, 300, vis(t, b(0)), ts, size=36, dot=LIME)
        C(c, "FORECAST: LEONID STORM", 1340, 420, vis(t, b(0) + 0.6), ts, size=32)
        CY(c, "ROYAL ASTRONOMICAL SOCIETY: “SPOT ON”", 1340, 560, vis(t, b(1)), ts, size=30)
    def pToday(c, ts, b):
        for k, (lab, ok) in enumerate([("WHICH NIGHT? OFTEN TO THE HOUR", True), ("HOW STRONG? STILL HARD", False)]):
            y = 330 + k * 300; p = vis(t, b(k))
            rrect(c, 260, y - 100, 1400, 200, 30, "#04120b", 0.9 * p); rrect(c, 260, y - 100, 1400, 200, 30, GREEN if ok else CORAL, 0.5 * p, stroke=3)
            check_x(c, ok, 380, y, 50, p)
            T(c, lab, 1010, y, 52, ts, "#ffffff", p, maxw=1100)
        C(c, "RATE FORECASTS CAN BE OFF SEVERAL-FOLD", 960, 960, vis(t, b(1) + 0.6), ts, size=28)
    P = {"q": pQ, "comet": pComet, "trails": pTrails, "1999": p1999, "today": pToday}
    order = [("q", 0, lb(S, 0)), ("comet", S.ls(1), lb(S, (1, 0.0), (1, 0.55))), ("trails", S.ls(2), lb(S, (2, 0.0), (2, 0.5))),
             ("1999", S.ls(3), lb(S, (3, 0.15), (3, 0.7))), ("today", S.ls(4), lb(S, (4, 0.0), (4, 0.55)))]
    run(c, W, H, t, S, P, order)

# ------------------------------------------------------------------ mt8_dust
_GI = {}
def globe_c(R, rot, tilt):
    k = (R, rot, tilt)
    if k not in _GI:
        img = geo.globe_img(R, rot, tilt, light=(0.3, 0.5, 0.8), ambient=0.4)
        _GI[k] = skia.Image.fromarray(img, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
    return _GI[k]

def mt8_dust(c, W, H, t, S):
    def pDawn(c, ts, b):
        dawn = ease(prog(t, b(0), 4.0))
        sky_scene(c, t, ts, lambda tt: 3 * (1 - dawn), rx=980, ry=260, seed=60, dawn=dawn)
        rng = random.Random(3)
        for k in range(60):
            x = rng.uniform(0, VW); y = (rng.uniform(0, VH) + t * 25 * rng.uniform(0.5, 1.2)) % 860
            circle(c, x, y, rng.uniform(1.5, 3), "#ffffff", 0.35 * dawn)
        clock_chip(c, "SUNRISE", ts, vis(t, b(0)))
        counter(c, ts, 1000 * (1 - dawn), 1)
    def pRange(c, ts, b):
        x0, x1 = 260, 1660
        def xs(v): return lerp(x0, x1, math.log10(v) / 3)
        line(c, x0, 560, x1, 560, "#ffffff", 4, 0.6)
        for v in (1, 10, 100, 1000):
            line(c, xs(v), 540, xs(v), 580, "#ffffff", 3, 0.6)
            T(c, f"{v:,}", xs(v), 620, 30, ts, "#cfe3d8", 0.9, w=600, fam="Inter", maxw=200, shadow=0)
        T(c, "TONNES OF SPACE MATERIAL PER DAY (LOG SCALE)", 960, 690, 28, ts, MINT, 0.9, w=700, fam="Inter", maxw=1300, shadow=0)
        p = ease(prog(t, b(1), 1.2))
        lo, hi = xs(5), xs(300)
        rrect(c, lo, 470, (hi - lo) * p, 50, 25, LIME, 0.35 + 0.4 * p)
        T(c, "≈5 TO ≈300 (ONE MAJOR REVIEW)", (lo + hi) / 2, 410, 40, ts, LIME, vis(t, b(1) + 0.6), maxw=1200)
        pn = vis(t, b(0) + 0.6); xn = xs(48)
        c.drawPath(poly([(xn, 600 - 60), (xn - 18, 600 - 100), (xn + 18, 600 - 100)]), paint(YEL, pn))
        C(c, "NASA: ≈48 TONS", xn, 790, pn, ts, size=30, bg=YEL, fg=INK, a=1)
        T(c, "NOBODY KNOWS EXACTLY", 960, 200, 70, ts, "#ffffff", vis(t, b(0)), maxw=1500)
    def pAnt(c, ts, b):
        R = 380; gx, gy = 760, 560
        circle(c, gx, gy, R * 1.06, "#8fd0ff", 0.25, blur=20)
        c.drawImageRect(globe_c(R, 120, -62), skia.Rect.MakeXYWH(gx - R, gy - R, 2 * R, 2 * R), skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint())
        x, y, v = geo.globe_xy(123.35, -75.1, gx, gy, R, 120, -62)
        r = 26 + 8 * math.sin(t * 3)
        circle(c, x, y, r, CORAL, 0.8, stroke=4); circle(c, x, y, 9, CORAL)
        T(c, "DOME C", x, y - 50, 30, ts, "#ffffff", 1, w=800, fam="Inter", maxw=300)
        C(c, "ANTARCTICA · ≈20 YEARS OF SNOW", 1480, 300, vis(t, b(0)), ts, size=30, dot=ICY)
        CY(c, "≈5,200 TONNES A YEAR", 1480, 440, vis(t, b(1)), ts, size=38)
        C(c, "REACH THE GROUND, ALMOST ALL AS DUST", 1480, 560, vis(t, b(1) + 0.6), ts, size=28)
        C(c, "ROJAS ET AL. 2021 (CNRS)", 1480, 670, vis(t, b(1) + 1.0), ts, size=24)
    def pRain(c, ts, b):
        land(c, t, watcher=True)
        rng = random.Random(9)
        for k in range(160):
            x = rng.uniform(0, VW); sp = rng.uniform(20, 50)
            y = (rng.uniform(0, 900) + t * sp) % 900
            circle(c, x, y, rng.uniform(2.2, 4.5), MINT, 0.7)
        CY(c, "A GENTLE, INVISIBLE RAIN", 960, 300, vis(t, b(0)), ts, size=40)
        C(c, "A STORM JUST MAKES IT VISIBLE", 960, 420, vis(t, b(0) + 1.4), ts, size=32)
    P = {"dawn": pDawn, "range": pRange, "ant": pAnt, "rain": pRain}
    order = [("dawn", 0, lb(S, 0)), ("range", S.ls(1), lb(S, (1, 0.0), (1, 0.4))), ("ant", S.ls(2), lb(S, (2, 0.0), (2, 0.5))), ("rain", S.ls(3), lb(S, 3))]
    run(c, W, H, t, S, P, order)

# ------------------------------------------------------------------ mt8_phaethon (long-form chapter + standalone Short)
def probe(c, x, y, s, a=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    for sd in (-1, 1):
        rect(c, sd * s * 0.6 if sd > 0 else -s * 2.4, -s * 0.35, s * 1.8, s * 0.7, "#2a4aa8", a)
        for k in range(1, 6): line(c, (s * 0.6 if sd > 0 else -s * 2.4) + k * s * 0.3, -s * 0.35, (s * 0.6 if sd > 0 else -s * 2.4) + k * s * 0.3, s * 0.35, "#0b1a40", 2, a)
    rrect(c, -s * 0.55, -s * 0.55, s * 1.1, s * 1.1, s * 0.1, "#d9dde6", a)
    rrect(c, -s * 0.3, -s * 0.8, s * 0.6, s * 0.3, s * 0.06, "#c9a24a", a)
    circle(c, s * 0.62, s * 0.6, s * 0.1, NA, a * (0.5 + 0.5 * math.sin(x * 0.05)))
    c.restore()

def mt8_phaethon(c, W, H, t, S):
    look = S.opts.get("look", "mt"); A = NA if look == "na" else LIME; DUST = "#ffd9a8" if look == "na" else MINT
    def pCometVs(c, ts, b):
        comet(c, 520, 480, 22, 120, 120, 1.0)
        T(c, "MOST SHOWERS", 520, 760, 50, ts, ICY, 1, maxw=700); T(c, "COMET DUST", 520, 830, 34, ts, "#cfe3d8", 1, w=700, fam="Inter", maxw=600)
        rock_p(c, 1400, 470, 160, rot=t * 6)
        T(c, "GEMINIDS", 1400, 760, 50, ts, A, vis(t, b(0) + 1.2), maxw=700); T(c, "…A ROCK?", 1400, 830, 34, ts, "#ffffff", vis(t, b(0) + 1.6), w=700, fam="Inter", maxw=600)
    def pHookNa(c, ts, b):
        sun_s(c, 140, 140, 90, t)
        field(c, t, 30, 1100, 500, seed=71, box=(0, 0, VW, VH), dmin=230, dmax=900, w=5)
        rock_p(c, 1100, 500, 220, rot=t * 6)
    def pRock(c, ts, b):
        rock_p(c, 640, 520, 300, rot=t * 5)
        C(c, "3200 PHAETHON", 1420, 300, vis(t, b(0)), ts, size=40, dot=A)
        C(c, "≈5 KM WIDE", 1420, 430, vis(t, b(1)), ts, size=36)
        CY(c, "FOUND 1983 · IRAS SATELLITE", 1420, 560, vis(t, b(2)), ts, size=32)
    def pGem(c, ts, b):
        sx, sy = 420, 560
        sun_s(c, sx, sy, 40, t)
        rot = 8
        for k in range(300):
            th = k / 300 * 2 * math.pi; rng = random.Random(k + 3)
            x, y = el_pt(sx + 560, sy - 20, 720, 230, th, rot)
            circle(c, x + rng.uniform(-12, 12), y + rng.uniform(-12, 12), rng.uniform(1.5, 3.2), DUST, 0.55)
        px, py = el_pt(sx + 560, sy - 20, 720, 230, t * 0.3 + 2.0, rot)
        rock_p(c, px, py, 26, rot=t * 20)
        orbit_el(c, sx, sy, 380, 380 * 0.42, "#8fb0ff", 0.55, 3, t=t)
        eth = 1.0; ex, ey = sx + math.cos(eth) * 380, sy + math.sin(eth) * 380 * 0.42
        NW.earth_d(c, ex, ey, 30, rot=150 + t * 5)
        circle(c, ex, ey, 60, A, 0.5 + 0.3 * math.sin(t * 5), stroke=4)
        CY(c, "GEMINIDS = PHAETHON'S DEBRIS", 1240, 120, vis(t, b(0)), ts, size=32)
        C(c, "PEAK NIGHT: 13 → 14 DEC 2026", 1240, 990, vis(t, b(1)), ts, size=30, dot=A)
        C(c, "NOT TO SCALE", 1780, 1045, 1, ts, size=20)
    def pOrbit(c, ts, b):
        sx, sy = 760, 540
        sun_s(c, sx, sy, 34, t)
        for r, nm, colr in [(150, "MERCURY", "#c9b8a8"), (280, "VENUS", "#ffe0a0"), (390, "EARTH", "#8fb0ff")]:
            orbit_el(c, sx, sy, r, r * 0.9, colr, 0.5, 2.5, t=t)
            T(c, nm, sx, sy - r * 0.9 - 26, 24, ts, colr, 0.95, w=700, fam="Inter", maxw=420, shadow=0)
        # Phaethon: perihelion ~0.14 AU, aphelion ~2.4 AU (scaled: 1 AU = 390 px)
        q_, Q_ = 0.14 * 390, 2.4 * 390; a_ = (q_ + Q_) / 2; e_ = (Q_ - q_) / (Q_ + Q_ * 0 + q_); bb = a_ * math.sqrt(1 - e_ ** 2)
        cx_ = sx + (a_ - q_)  # perihelion on the left of the Sun
        c.save(); c.clipRect(skia.Rect.MakeXYWH(-40, -40, VW + 80, VH + 80))
        orbit_el(c, cx_, sy, a_, bb * 0.9, A, 0.9, 4, t=t)
        c.restore()
        ph = (t * 0.25) % (2 * math.pi)
        px, py = cx_ + a_ * math.cos(ph + math.pi), sy + bb * 0.9 * math.sin(ph + math.pi)
        rock_p(c, px, py, 20, rot=t * 30)
        line(c, sx, sy, sx - q_, sy, A, 3, vis(t, b(1)))
        ya, yb_ = (900, 1010) if S.P else (110, 220)
        CY(c, "CLOSER TO THE SUN THAN MERCURY", 1400 if not S.P else 960, ya, vis(t, b(0)), ts, size=32)
        C(c, "≈21 MILLION KM AT CLOSEST", 1400 if not S.P else 960, yb_, vis(t, b(1)), ts, size=30, dot=A)
        C(c, "SCALED (1 AU = EARTH'S ORBIT)", 1700, 1040 if not S.P else 60, 1, ts, size=20)
    def pHot(c, ts, b):
        if S.P: sun_s(c, 330, 540, 150, t)
        else: sun_s(c, 260, 540, 260, t)
        g = vis(t, b(0), d=1.5)
        rock_p(c, 1060, 540, 220, rot=t * 6, glow=g)
        thermometer(c, 1600, 520, 460, lerp(20, 750, g), tmax=800, tmin=-100, label=False)
        T(c, "700 °C+", 1600, 180, 80, ts, NA if look == "na" else CORAL, g, maxw=500)
        C(c, "SURFACE AT CLOSEST APPROACH (DLR)", 1060, 900, vis(t, b(0) + 0.6), ts, size=28)
    def pTail(c, ts, b):
        sun_s(c, 200, 300, 160, t)
        x, y = 1000, 560; ang = math.atan2(y - 300, x - 200)
        L = 900 * vis(t, b(0), d=2.0)
        for k in range(5):
            w_ = 40 + k * 30
            p_ = poly([(x, y - 14), (x + math.cos(ang) * L - math.sin(ang) * w_, y + math.sin(ang) * L + math.cos(ang) * w_),
                       (x + math.cos(ang) * L + math.sin(ang) * w_, y + math.sin(ang) * L - math.cos(ang) * w_), (x, y + 14)])
            c.drawPath(p_, paint(shader=lin(x, y, x + math.cos(ang) * L, y + math.sin(ang) * L, [(0, "#ffb02e", 0.25), (1, "#ffb02e", 0)])))
        rock_p(c, x, y, 90, rot=t * 10, glow=0.6)
        C(c, "A FAINT TAIL NEAR THE SUN", 600, 900, vis(t, b(0) + 0.6), ts, size=32, dot=NA)
    def pFilters(c, ts, b):
        for k, (lab, ok) in enumerate([("SODIUM FILTER", True), ("DUST FILTER", False)]):
            x0 = 180 + k * 820; p = vis(t, b(0) + k * 0.6)
            rrect(c, x0, 220, 740, 520, 24, "#050302", 0.95 * p); rrect(c, x0, 220, 740, 520, 24, NA if ok else "#9aa6a0", 0.6 * p, stroke=4)
            c.save(); c.clipRect(skia.Rect.MakeXYWH(x0, 220, 740, 520))
            if ok:
                for j in range(4):
                    c.drawPath(poly([(x0 + 260, 480 - 6), (x0 + 760, 340 - 60 - j * 30), (x0 + 760, 340 + 60 + j * 30), (x0 + 260, 480 + 6)]),
                               paint(shader=lin(x0 + 260, 480, x0 + 760, 340, [(0, NA, 0.35 * p), (1, NA, 0)])))
            circle(c, x0 + 260, 480, 18, "#ffffff", p)
            c.restore()
            T(c, lab, x0 + 370, 180, 40, ts, NA if ok else "#cfd8d2", p, maxw=700)
            T(c, "TAIL ✓" if ok else "NOTHING", x0 + 370, 690, 40, ts, GREEN if ok else CORAL, p, maxw=600)
        CY(c, "SODIUM GAS, NOT DUST · CALTECH-LED STUDY, 2023", 960, 900, vis(t, b(1) + 0.4), ts, size=28)
    def pBurst(c, ts, b):
        rock_p(c, 760, 540, 230, rot=t * 4)
        tt = t - b(0) - 0.4
        if tt > 0:
            rng = random.Random(7)
            for k in range(70):
                an = rng.uniform(-0.9, 0.9); sp = rng.uniform(80, 420)
                d = sp * min(tt, 4.0); x = 960 + math.cos(an) * d; y = 480 + math.sin(an) * d
                circle(c, x, y, rng.uniform(3, 10), "#8a8fa0", clamp(1 - tt / 6))
            fl = clamp(1 - tt / 0.8)
            if fl > 0: circle(c, 960, 480, 140, "#fff2d0", 0.8 * fl, blur=30)
        CY(c, "≈1 BILLION TONS THROWN OFF?", 1360, 160, vis(t, b(0) + 0.5), ts, size=34)
        C(c, "A FEW THOUSAND YEARS AGO", 1360, 280, vis(t, b(0) + 1.1), ts, size=30)
        C(c, "CAUSE: STILL UNKNOWN", 1360, 940, vis(t, b(1)), ts, size=32, dot=CORAL)
    def pGrow(c, ts, b):
        for k, (lab, v0, v1) in enumerate([("MID-1800s", 10, 20), ("TODAY", 120, 120)]):
            x = 640 + k * 640; h1 = v1 * 5.0; h0 = v0 * 5.0; p = ease(prog(t, b(0) + k * 0.8, 1.2))
            rrect(c, x - 130, 900 - h1 * p, 260, h1 * p, 20, A if k else MINT, 0.9)
            if k == 0: rrect(c, x - 130, 900 - h0 * p, 260, h0 * p, 20, "#ffffff", 0.35)
            T(c, lab, x, 950, 40, ts, "#ffffff", 1, maxw=500)
            T(c, "10–20 / HOUR" if k == 0 else "UP TO 120 / HOUR", x, 900 - h1 * p - 60, 44, ts, A if k else MINT, vis(t, b(0) + k * 0.8 + 0.6), maxw=600)
        T(c, "THE GEMINIDS HAVE GROWN (NASA)", 960, 130, 50, ts, "#ffffff", vis(t, b(0)), maxw=1500)
    def pDest(c, ts, b):
        rock_p(c, 1450, 560, 210, rot=t * 6)
        tt = max(0.0, t - b(0))
        px = lerp(300, 1120, clamp(tt / 6)); py = lerp(260, 330, clamp(tt / 6))
        probe(c, px, py, 70)
        line(c, px - 420, py + 6, px - 190, py + 2, "#9fd8ff", 6, 0.4)
        C(c, "JAXA DESTINY+", 520, 650, vis(t, b(0) + 0.2), ts, size=36, dot=A)
        CY(c, "LAUNCH: 2028 (PLANNED)", 520, 770, vis(t, b(0) + 0.8), ts, size=34)
        C(c, "PHAETHON FLYBY: ≈2030", 520, 890, vis(t, b(0) + 1.4), ts, size=32)
    P = {"cometvs": pCometVs, "hookna": pHookNa, "rock": pRock, "geminids": pGem, "orbit": pOrbit, "hot": pHot, "tail": pTail,
         "filters": pFilters, "burst": pBurst, "grow": pGrow, "destiny": pDest}
    order = [("cometvs", 0, lb(S, 0)), ("rock", S.ls(1), lb(S, (1, 0.05), (1, 0.4), (1, 0.7))), ("orbit", S.ls(2), lb(S, (2, 0.0), (2, 0.35))),
             ("hot", S.lt(2, 0.62), lb(S, (2, 0.62))), ("tail", S.ls(3), lb(S, 3)), ("filters", S.lt(3, 0.45), lb(S, (3, 0.45), (3, 0.75))),
             ("burst", S.ls(4), lb(S, (4, 0.2), (4, 0.8))), ("grow", S.ls(5), lb(S, (5, 0.0))), ("destiny", S.lt(5, 0.5), lb(S, (5, 0.5)))]
    run(c, W, H, t, S, P, order)

# ------------------------------------------------------------------ mt8_twist
def mt8_twist(c, W, H, t, S):
    def pCal(c, ts, b):
        sx, sy = 560, 560
        sun_s(c, sx, sy, 34, t)
        orbit_el(c, sx, sy, 230, 100, "#8fb0ff", 0.55, 3, t=t)
        rot = -10
        orbit_el(c, sx + 560, sy + 60, 640, 200, ICY, 0.45, 3, rot=rot, t=t)
        cx, cy = el_pt(sx + 560, sy + 60, 640, 200, t * 0.15 + 3.6, rot)
        comet(c, cx, cy, 12, sx, sy)
        T(c, "55P/TEMPEL-TUTTLE", 1380, 230, 36, ts, ICY, vis(t, b(1)), maxw=700)
        C(c, "BACK EVERY ≈33 YEARS", 1380, 330, vis(t, b(1) + 0.6), ts, size=30)
        T(c, "A STORM ON THE CALENDAR?", 960, 110, 64, ts, "#ffffff", vis(t, b(0)), maxw=1700)
        CY(c, "2034: UP TO ≈2,000 / HOUR? (VAUBAILLON, VIA SPACE.COM)", 960, 990, vis(t, b(1) + 2.5), ts, size=28)
    def pFc(c, ts, b):
        x0, x1 = 420, 1760
        def xs(v): return lerp(x0, x1, math.log10(v) / 5)
        for v, lab in [(10, "10"), (100, "100"), (1000, "1,000"), (10000, "10,000"), (100000, "100,000")]:
            line(c, xs(v), 230, xs(v), 820, "#ffffff", 2, 0.15); T(c, lab, xs(v), 860, 26, ts, "#cfe3d8", 0.9, w=600, fam="Inter", maxw=200, shadow=0)
        line(c, xs(1000), 230, xs(1000), 820, YEL, 4, 0.8, dash=([14, 10], 0))
        T(c, "STORM", xs(1000), 200, 26, ts, YEL, 1, w=800, fam="Inter", maxw=200, shadow=0)
        for k, (yr, v, lo, hi) in enumerate([("2033", 1409, 158, 13917), ("2034", 1401, 158, 13824)]):
            y = 380 + k * 250; p = vis(t, b(0) + 0.4 + k * 0.5)
            T(c, yr, x0 - 40, y, 50, ts, "#ffffff", p, align="r", maxw=300)
            line(c, xs(lo), y, xs(hi), y, CORAL, 6, p); line(c, xs(lo), y - 30, xs(lo), y + 30, CORAL, 5, p); line(c, xs(hi), y - 30, xs(hi), y + 30, CORAL, 5, p)
            circle(c, xs(v), y, 20, LIME, p)
            T(c, "≈1,400 / HOUR", xs(v), y - 60, 32, ts, LIME, p, maxw=400)
        C(c, "NEW PREPRINT (ABE 2026) · NOT YET PEER-REVIEWED", 960, 960, vis(t, b(0)), ts, size=28, dot=CORAL)
        CY(c, "HUGE ERROR BARS", 960, 1040 - 0, vis(t, b(0) + 2.5), ts, size=30)
    def pJup(c, ts, b):
        jx, jy = 1350, 500
        for k, colr in enumerate(["#d9b48a", "#c48a5a", "#e8d0a8", "#b87a4a", "#e0c090"]):
            pass
        c.save(); pth = skia.Path(); pth.addCircle(jx, jy, 220); c.clipPath(pth, doAntiAlias=True)
        rect(c, jx - 220, jy - 220, 440, 440, "#d9b48a")
        for k in range(9):
            rect(c, jx - 220, jy - 220 + k * 50, 440, 26, ["#c48a5a", "#e8d0a8", "#b87a4a"][k % 3], 0.8)
        oval(c, jx + 70, jy + 70, 50, 26, "#c0503a", 0.9)
        c.drawCircle(jx, jy, 220, paint(shader=rad(jx - 80, jy - 80, 360, [(0, "#ffffff", 0.15), (1, "#000000", 0.5)])))
        c.restore()
        tt = max(0.0, t - b(0) - 0.5); bend = ease(clamp(tt / 3))
        pth = skia.Path(); pth.moveTo(100, 900)
        pth.cubicTo(500, 700, 900, lerp(300, 180, bend), 1000, lerp(160, 60, bend))
        c.drawPath(pth, paint(ICY, 0.8, stroke=5, dash=([14, 10], -t * 15)))
        p0 = skia.Path(); p0.moveTo(100, 900); p0.cubicTo(500, 700, 900, 300, 1000, 160)
        c.drawPath(p0, paint(ICY, 0.25, stroke=3))
        comet(c, 560, 680, 12, 100, 980)
        arrow(c, 1150, 420, 1000, lerp(230, 130, bend), CORAL, 6, vis(t, b(0) + 0.8))
        C(c, "2029: JUPITER NUDGES THE COMET", 600, 200, vis(t, b(0) + 0.4), ts, size=32, dot=CORAL)
        CY(c, "40-PER-SECOND STORM: NOT UNTIL THE 2100s? (SPACE.COM)", 960, 1000, vis(t, b(1)), ts, size=28)
    def pWait(c, ts, b):
        x0, x1, y = 160, 1760, 560
        def xs(yr): return lerp(x0, x1, (yr - 1800) / 330)
        line(c, x0, y, x1, y, "#ffffff", 4, 0.5)
        for yr in range(1800, 2131, 50):
            line(c, xs(yr), y - 14, xs(yr), y + 14, "#ffffff", 3, 0.5)
            T(c, str(yr), xs(yr), y + 50, 26, ts, "#cfe3d8", 0.9, w=600, fam="Inter", maxw=200, shadow=0)
        for k, yr in enumerate([1833, 1966]):
            p = vis(t, b(0) + 0.3 + k * 0.6)
            circle(c, xs(yr), y, 18, LIME, p)
            field(c, t, 10 * p, xs(yr), y - 200, seed=90 + k, box=(xs(yr) - 200, y - 360, xs(yr) + 200, y - 40), dmin=20, dmax=170, lmin=30, lmax=90, maxrate=12)
            T(c, str(yr), xs(yr), y - 400, 50, ts, LIME, p, maxw=300)
        pn = vis(t, b(0) + 1.6)
        c.drawRect(skia.Rect.MakeLTRB(xs(2026), y - 30, xs(2110), y + 30), paint(CORAL, 0.25 * pn))
        T(c, "≈100 YEARS TO WAIT?", (xs(2026) + xs(2110)) / 2, y - 120, 48, ts, CORAL, pn, maxw=700)
        circle(c, xs(2026), y, 12, "#ffffff", pn); T(c, "NOW", xs(2026), y + 100, 30, ts, "#ffffff", pn, w=800, fam="Inter", maxw=200)
    P = {"cal": pCal, "fc": pFc, "jup": pJup, "wait": pWait}
    order = [("cal", 0, lb(S, 0, 1)), ("fc", S.ls(2), lb(S, 2)), ("jup", S.ls(3), lb(S, (3, 0.0), (3, 0.5))), ("wait", S.ls(4), lb(S, 4))]
    run(c, W, H, t, S, P, order)

SCENES = {k: v for k, v in globals().items() if k.startswith("mt8_") and callable(v)}
