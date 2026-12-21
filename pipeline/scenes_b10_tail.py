"""Batch 10 scenes: What If Humans Kept Their Tails? (+ teaser Short and the vestigial ear-muscle Short).

Look: "canopy night". Deep teal-green background (like a forest canopy after dusk) with faint swirling tail curves and
leaf shadows at the edges. Colour code used everywhere: TERRA (burnt orange) = TAILS, always, on every animal and person;
IVORY = bone / people (generic, faceless silhouettes); PEACH = embryo; SAGE/browns = animals; LILAC = the Alu "jumping
gene"; SKY = DNA/RNA; yellow #FFC93C chips for key numbers. Motif: the VERTEBRA CHAIN, a string of ivory bone blocks that
curls into a terra tail tip (chapter cards, title, transitions).
short_b10_earmuscles has its own "listening" look: cobalt night with magenta sound rings and a peach ear.
Every scene draws on a virtual 1920x1080 stage. In Shorts the stage is scaled into the 0.255H..0.58H band and text sizes
are multiplied by ts=1.75. Panels are time-ordered; Shorts pick panels by name through opts["seq"].
"""
import math, random
import skia
from common2 import *
import scenes_b3_kit as kit

VW, VH = 1920, 1080
BG_T, BG_B = "#08201f", "#12383a"; FIELD = "#1d5a55"
INK = "#06171a"; CHIPBG = "#0f3236"; WHITE = "#ffffff"; SOFT = "#cfe4dc"
TERRA = "#ff7a45"; TERRA_D = "#c4532a"; IVORY = "#f3e7cf"; IVORY_D = "#c9b48f"; PEACH = "#f7c4a4"; PEACH_D = "#d9937a"
SAGE = "#8fd1a8"; SAGE_D = "#4f8f6c"; SKY = "#7cc6e8"; LILAC = "#c9a7ff"; GREY = "#7d9497"; RED = "#ff5a5a"
GOLD = "#e8c27a"; BROWN = "#a8785a"; BROWN_D = "#6e4a36"; YEL = ACCENT; MINT = "#7ff0c0"
# ears Short
CO_T, CO_B = "#0a1240", "#1b2f7a"; MAG = "#ff5fa2"; EAR = "#f4b9a0"; EAR_D = "#c98670"

# ------------------------------------------------------------------ stage + text helpers
class Stage:
    def __init__(self, c, S): self.c, self.S = c, S
    def __enter__(self):
        c, S = self.c, self.S; c.save()
        if S.P:  # zoomed 1.15x around the stage centre: virtual x 90..1830 and y 60..1020 stay inside 0.235H..0.56H
            sc = S.W * 0.96 / VW * 1.15
            c.translate(S.W / 2, 0.40 * S.H); c.scale(sc, sc); c.translate(-VW / 2, -VH / 2 - 20)
        else:
            c.scale(S.W / VW, S.W / VW)
        return 1.75 if S.P else 1.0
    def __exit__(self, *e): self.c.restore()

def C(c, s, x, y, p, ts, size=34, yellow=False, **kw):
    kw.setdefault("bg", ACCENT if yellow else CHIPBG); kw.setdefault("fg", INK if yellow else WHITE); kw.setdefault("a", 0.97)
    def width(sz):
        f = sz * 1.15; return tw(s, f, 700, "Inter") + 2 * f * 0.62 + (f * 0.9 if kw.get("dot") else 0)
    sz = size * ts
    lo, hi = (110, 1810) if ts > 1 else (30, 1890)
    while width(sz) > hi - lo and sz > 12: sz *= 0.95
    wd = width(sz); al = kw.get("align", "c")
    left = x - wd / 2 if al == "c" else (x if al == "l" else x - wd)
    x += max(0, lo - left) - max(0, left + wd - hi)
    chip(c, s, x, y, p, sz, **kw)

def T(c, s, x, y, size, ts, colr=WHITE, a=1.0, w=900, maxw=1800, stroke_col=INK, **kw):
    if a <= 0: return
    fam = kw.pop("fam", "Inter Display"); al = kw.get("align", "c")
    if ts > 1 and al == "c": maxw = min(max(maxw, 600) * 1.2, 2 * min(x - 100, VW - 100 - x))
    sz = fit(s, maxw, size * ts, w, fam)
    text(c, s, x, y, sz, colr, a, w=w, fam=fam, stroke=kw.pop("stroke", 7 * ts), stroke_col=stroke_col, **kw)
    text(c, s, x, y, sz, colr, a, w=w, fam=fam, **kw)

def NOTE(c, s, x, y, ts, a=1.0, size=24, **kw):
    T(c, s, x, y, size, ts, SOFT, a, w=600, fam="Inter", maxw=1000, **kw)

def bezier(p0, p1, p2, p3, n=24):
    out = []
    for i in range(n + 1):
        u = i / n; v = 1 - u
        out.append((v ** 3 * p0[0] + 3 * v * v * u * p1[0] + 3 * v * u * u * p2[0] + u ** 3 * p3[0],
                    v ** 3 * p0[1] + 3 * v * v * u * p1[1] + 3 * v * u * u * p2[1] + u ** 3 * p3[1]))
    return out

def rot(p, o, deg):
    a = math.radians(deg); dx, dy = p[0] - o[0], p[1] - o[1]
    return (o[0] + dx * math.cos(a) - dy * math.sin(a), o[1] + dx * math.sin(a) + dy * math.cos(a))

# ------------------------------------------------------------------ backgrounds
_BG = {}
def bg_img(W, H, look="canopy"):
    k = (W, H, look)
    if k not in _BG:
        surf = skia.Surface(W, H); cc = surf.getCanvas(); M = max(W, H); rng = random.Random(7)
        if look == "canopy":
            fill_bg(cc, W, H, BG_T, BG_B)
            cc.drawPaint(paint(shader=rad(W * 0.5, H * 0.45, M * 0.6, [(0, FIELD, 0.55), (1, FIELD, 0)])))
            for k_ in range(7):  # faint swirling tail curves
                x0 = rng.uniform(-0.1, 1.1) * W; y0 = rng.uniform(0, 1) * H; L = rng.uniform(0.25, 0.5) * M; s = rng.choice([-1, 1])
                pts = bezier((x0, y0), (x0 + L * 0.4, y0 - s * L * 0.3), (x0 + L * 0.9, y0 + s * L * 0.2), (x0 + L * 0.75, y0 + s * L * 0.45), 40)
                p = skia.Path(); p.moveTo(*pts[0])
                for q in pts[1:]: p.lineTo(*q)
                cc.drawPath(p, paint(TERRA, 0.045, stroke=M / 160))
            for (bx, by) in ((0, 0), (1, 0), (0, 1), (1, 1)):  # leaf shadows in the corners
                for j in range(9):
                    lx = bx * W + (rng.uniform(-0.02, 0.14) * M) * (1 if bx == 0 else -1)
                    ly = by * H + (rng.uniform(-0.02, 0.12) * M) * (1 if by == 0 else -1)
                    r = rng.uniform(0.03, 0.06) * M; an = rng.uniform(0, 360)
                    cc.save(); cc.translate(lx, ly); cc.rotate(an)
                    p = skia.Path(); p.moveTo(-r, 0); p.quadTo(0, -r * 0.55, r, 0); p.quadTo(0, r * 0.55, -r, 0)
                    cc.drawPath(p, paint("#04120f", 0.55)); cc.restore()
            cc.drawPaint(paint(shader=rad(W / 2, H / 2, M * 0.75, [(0.5, "#000000", 0), (1, "#000000", 0.5)])))
        else:  # ears: cobalt + faint concentric rings
            fill_bg(cc, W, H, CO_T, CO_B)
            cx, cy = W * 0.5, H * 0.42
            for k_ in range(14):
                cc.drawCircle(cx, cy, M * (0.06 + k_ * 0.05), paint(MAG, 0.05 - k_ * 0.003, stroke=M / 400))
            for _ in range(60):
                cc.drawCircle(rng.random() * W, rng.random() * H, rng.uniform(0.5, 2) * M / 1920, paint("#ffffff", rng.uniform(0.1, 0.5)))
            cc.drawPaint(paint(shader=rad(W / 2, H / 2, M * 0.75, [(0.5, "#000000", 0), (1, "#000000", 0.45)])))
        _BG[k] = surf.makeImageSnapshot()
    return _BG[k]

def motes(c, W, H, t, look):
    M = max(W, H)
    for i in range(16):
        rng = random.Random(i * 11 + 3)
        x = ((rng.random() + t * 0.006 * rng.uniform(0.5, 1.5)) % 1.1 - 0.05) * W
        y = (rng.random() + 0.02 * math.sin(t * 0.4 + i)) * H
        circle(c, x, y, M * rng.uniform(0.001, 0.0026), (MINT if look == "canopy" else MAG) if i % 3 else YEL, 0.3)

def bg(c, W, H, t, look="canopy"):
    c.drawImage(bg_img(W, H, look), 0, 0); motes(c, W, H, t, look)

def run_panels(c, W, H, t, S, items, look="canopy"):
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
            with Stage(c, S) as ts:
                fn(c, ts)
    kit.hook(c, W, H, t, S)

def go(c, W, H, t, S, default, look="canopy"):
    seq = S.opts.get("seq")
    sched = [(S.dur * i / len(seq) if i else 0.0, nm) for i, nm in enumerate(seq)] if seq else default
    items = []
    for i, (t0, nm) in enumerate(sched):
        t1 = sched[i + 1][0] if i + 1 < len(sched) else S.dur
        items.append((t0, (lambda f, a, b: (lambda c, ts: f(c, ts, t - a, b - a, t, S)))(PANELS[nm], t0, t1)))
    run_panels(c, W, H, t, S, items, look)

def lsched(S, spec, lead=0.3):
    """spec: list of (panel, line, frac). Falls back to equal split when the scene has fewer lines."""
    if not spec: return []
    if S.n() < max(li for _, li, _ in spec) + 1:
        return [(S.dur * k / len(spec), nm) for k, (nm, _, _) in enumerate(spec)]
    return [(0.0 if k == 0 else max(0.0, S.lt(li, f) - lead), nm) for k, (nm, li, f) in enumerate(spec)]

PANELS = {}
def panel(fn):
    PANELS[fn.__name__[2:]] = fn; return fn

# ------------------------------------------------------------------ props
def stroke_path(c, pts, w0, w1, colr, a=1.0, outline=0.0):
    """tapered stroke along pts (width w0 -> w1); outline > 0 draws an INK rim first."""
    n = len(pts) - 1
    for pass_ in ((0, 1) if outline else (1,)):
        for i in range(n):
            w = lerp(w0, w1, i / max(n - 1, 1))
            if pass_ == 0: line(c, pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], INK, w + 2 * outline, a)
            else: line(c, pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], colr, w, a)

def tail_pts(base, L, face=1, droop=0.0, swing=0.0, curl=0.0, up=0.0):
    """tail from base, length L, going backwards (-face). droop: 0 relaxed, 1 hanging, -1 perked up.
    up -> 1 sends it straight up behind the back (for hanging from a bar)."""
    b = base; f = -face
    relaxed = [(0.2, 0.45), (0.75, 0.55), (1.0, 0.1 - curl * 0.3)]
    hang = [(0.1, 0.5), (0.25, 0.9), (0.35, 1.0)]
    perk = [(0.35, 0.1), (0.6, -0.4), (0.55, -0.85 - curl * 0.1)]
    upw = [(0.15, -0.2), (0.12, -0.7), (0.05, -1.05)]
    def blend(A, Bv, k): return [(lerp(p[0], q[0], k), lerp(p[1], q[1], k)) for p, q in zip(A, Bv)]
    sh = blend(relaxed, hang, droop) if droop >= 0 else blend(relaxed, perk, -droop)
    if up > 0: sh = blend(sh, upw, up)
    ctrl = [(b[0] + f * px * L, b[1] + py * L) for px, py in sh]
    pts = bezier(b, ctrl[0], ctrl[1], ctrl[2], 26)
    if swing: pts = [rot(p, b, swing) for p in pts]
    return pts

def draw_tail(c, pts, w0, w1, a=1.0, colr=TERRA, o=3, tuft=False, glow=0.0):
    if a <= 0 or len(pts) < 2: return
    if glow:
        for p in pts[::4]: circle(c, p[0], p[1], w0 * 1.3, colr, 0.12 * glow * a, blur=w0)
    stroke_path(c, pts, w0, w1, colr, a, outline=o)
    if tuft: circle(c, pts[-1][0], pts[-1][1], w0 * 0.9, INK, a); circle(c, pts[-1][0], pts[-1][1], w0 * 0.9 - o, mix(colr, "#ffffff", 0.2), a)

def person(c, x, y, h, t=0.0, face=1, tail=0.0, droop=0.0, swing=0.0, lean=0.0, col=IVORY, pose="stand", walk=0.0,
           arms=(0.0, 0.0), a=1.0, ape=False, tail_up=0.0, curl=0.0, tcol=TERRA, tglow=0.0):
    """generic faceless side-view figure standing with feet at (x, y). arms: near/far, 0 down, 1 forward, -1 up.
    pose: stand | sit | run. tail: length relative to 0.55 h (≈ leg length at 1)."""
    if a <= 0: return
    o = max(2.0, h * 0.012)
    with Layer(c, a):
        c.save(); c.translate(x, y); c.rotate(lean * face); c.scale(face, 1)
        tw_ = 0.26 if ape else 0.2
        if pose == "sit":
            hip = (0, -0.3 * h); sh = (0.03 * h, -0.62 * h); head = (0.05 * h, -0.74 * h)
            legs = [[hip, (0.26 * h, -0.3 * h), (0.28 * h, 0)], [(0.02 * h, -0.3 * h), (0.24 * h, -0.28 * h), (0.25 * h, 0)]]
        else:
            hip = (0, -0.5 * h)
            sh = (0.13 * h, -0.74 * h) if ape else (0.02 * h, -0.8 * h)
            head = (0.21 * h, -0.83 * h) if ape else (0.045 * h, -0.915 * h)
            st = 0.16 * h * walk * math.sin(t * 7) if pose != "run" else 0.22 * h * math.sin(t * 9)
            kn = 0.05 * h if pose == "run" else 0.02 * h
            legs = [[hip, (st * 0.6 + kn, -0.25 * h), (st, 0)], [hip, (-st * 0.6 + kn, -0.25 * h), (-st, 0)]]
        al = 0.42 if ape else 0.3
        def arm_pts(v, k):
            s0 = (sh[0] - 0.01 * h * k, sh[1] + 0.03 * h)
            if v >= 0: hand = (s0[0] + lerp(0.05, al, v) * h, s0[1] + lerp(al, 0.02, v) * h)
            else: hand = (s0[0] + 0.06 * h, s0[1] + lerp(al, -0.32, -v) * h)
            el = ((s0[0] + hand[0]) / 2 + 0.03 * h, (s0[1] + hand[1]) / 2)
            return [s0, el, hand]
        armsp = [arm_pts(arms[0], 0), arm_pts(arms[1] if len(arms) > 1 else arms[0], 1)]
        if tail > 0:
            base = (hip[0] - 0.07 * h, hip[1] + 0.02 * h)
            draw_tail(c, tail_pts(base, tail * 0.55 * h, 1, droop, swing, curl, tail_up), 0.07 * h, 0.022 * h, 1, tcol, o, glow=tglow)
        lw, aw = 0.085 * h, (0.08 if ape else 0.065) * h
        far = mix(col, INK, 0.22); near_arm = mix(col, INK, 0.08)
        def limb(L, w, colr):
            for i in range(len(L) - 1): line(c, L[i][0], L[i][1], L[i + 1][0], L[i + 1][1], INK, w + 2 * o)
            for i in range(len(L) - 1): line(c, L[i][0], L[i][1], L[i + 1][0], L[i + 1][1], colr, w)
        limb(legs[1], lw, far); limb(armsp[1], aw, far)
        line(c, hip[0], hip[1], sh[0], sh[1], INK, tw_ * h + 2 * o); line(c, hip[0], hip[1], sh[0], sh[1], col, tw_ * h)
        limb(legs[0], lw, col)
        nk = (lerp(sh[0], head[0], 0.5), lerp(sh[1], head[1], 0.5))
        line(c, sh[0], sh[1], nk[0], nk[1], INK, 0.07 * h + 2 * o); line(c, sh[0], sh[1], nk[0], nk[1], col, 0.07 * h)
        circle(c, head[0], head[1], 0.085 * h + o, INK); circle(c, head[0], head[1], 0.085 * h, col)
        limb(armsp[0], aw, near_arm)
        oval(c, sh[0] - 0.02 * h, sh[1] + 0.06 * h, 0.05 * h, 0.1 * h, "#ffffff", 0.18)
        c.restore()

def person_back(c, x, y, h, a=1.0, spine=0.0, coccyx=0.0, t=0.0, ghost=0.0):
    """back view with the spine drawn on; coccyx glow 0..1; ghost: dashed outline of a tail."""
    if a <= 0: return
    o = max(2.0, h * 0.012)
    with Layer(c, a):
        hipy = y - 0.5 * h
        for s_ in (-1, 1):
            line(c, x + s_ * 0.07 * h, hipy, x + s_ * 0.09 * h, y, INK, 0.1 * h + 2 * o); line(c, x + s_ * 0.17 * h, y - 0.8 * h, x + s_ * 0.24 * h, y - 0.5 * h, INK, 0.07 * h + 2 * o)
        rrect(c, x - 0.17 * h - o, y - 0.86 * h - o, 0.34 * h + 2 * o, 0.42 * h + 2 * o, 0.12 * h, INK)
        circle(c, x, y - 0.95 * h, 0.085 * h + o, INK)
        for s_ in (-1, 1):
            line(c, x + s_ * 0.07 * h, hipy, x + s_ * 0.09 * h, y, IVORY, 0.1 * h); line(c, x + s_ * 0.17 * h, y - 0.8 * h, x + s_ * 0.24 * h, y - 0.5 * h, IVORY, 0.07 * h)
        rrect(c, x - 0.17 * h, y - 0.86 * h, 0.34 * h, 0.42 * h, 0.12 * h, IVORY)
        circle(c, x, y - 0.95 * h, 0.085 * h, IVORY)
        if spine > 0:
            n = 17
            for i in range(n):
                q = clamp(spine * n - i)
                yy = y - 0.84 * h + i * 0.4 * h / n
                rrect(c, x - 0.028 * h, yy - 0.009 * h, 0.056 * h, 0.019 * h, 0.008 * h, IVORY_D, q)
            # sacrum + coccyx
            c.drawPath(poly([(x - 0.06 * h, hipy - 0.06 * h), (x + 0.06 * h, hipy - 0.06 * h), (x, hipy + 0.04 * h)]), paint(IVORY_D, spine))
        if coccyx > 0:
            circle(c, x, hipy + 0.07 * h, 0.06 * h, TERRA, 0.45 * coccyx, blur=0.03 * h)
            for i in range(4):
                circle(c, x, hipy + 0.045 * h + i * 0.018 * h, 0.011 * h * (1 - i * 0.15), TERRA, coccyx)
        if ghost > 0:
            pts = bezier((x, hipy + 0.1 * h), (x + 0.04 * h, y - 0.1 * h), (x + 0.25 * h, y + 0.02 * h), (x + 0.33 * h, y - 0.22 * h), 30)
            for i in range(0, len(pts) - 1, 2):
                line(c, pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], TERRA, 0.035 * h, ghost * 0.9)

def vertebra(c, x, y, s, ang=0.0, colr=IVORY, a=1.0, o=2.5):
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(ang)
    for col_, d in ((INK, o), (colr, 0)):
        rrect(c, -s * 0.5 - d, -s * 0.36 - d, s + 2 * d, s * 0.72 + 2 * d, s * 0.22, col_, a)
        rrect(c, -s * 0.12 - d, -s * 0.62 - d, s * 0.24 + 2 * d, s * 0.3 + 2 * d, s * 0.1, col_, a)
    line(c, -s * 0.35, 0, s * 0.35, 0, mix(colr, INK, 0.25), max(1.5, s * 0.06), a)
    c.restore()

def chain(c, x0, y0, L, t, n=12, a=1.0, amp=0.12, tailk=4, grow=1.0, s=None):
    """motif: a wavy line of vertebrae; the last `tailk` turn terra and shrink into a curled tail tip."""
    s = s or L / n * 0.86
    pts = []
    for i in range(n):
        f = i / (n - 1); xx = x0 + f * L
        yy = y0 + math.sin(f * 4.2 + t * 1.2) * L * amp * (0.4 + 0.6 * f)
        pts.append((xx, yy))
    for i, (xx, yy) in enumerate(pts):
        q = clamp(grow * n - i)
        if q <= 0: break
        nx, ny = pts[min(i + 1, n - 1)]; px, py = pts[max(i - 1, 0)]
        ang = math.degrees(math.atan2(ny - py, nx - px))
        k = i - (n - tailk)
        sz = s * (1 - 0.13 * max(0, k))
        vertebra(c, xx, yy, sz * eback(q), ang + 90, TERRA if k >= 0 else IVORY, a * clamp(q * 2))

def embryo(c, x, y, s, t=0.0, tail=1.0, somites=1.0, a=1.0, glow=0.0, bubble=True, tip_fade=0.0):
    """stylised, friendly C-shaped embryo, centre (x, y), size unit s. tail 0..1 = tail length; somites 0..1 shown."""
    if a <= 0: return
    o = max(2.0, s * 0.03)
    with Layer(c, a):
        if bubble:
            circle(c, x, y, s * 1.55, "#ffd9c4", 0.08); circle(c, x, y, s * 1.55, "#ffd9c4", 0.35, stroke=max(2, s * 0.02))
        if glow: circle(c, x, y, s * 1.3, PEACH, 0.2 * glow, blur=s * 0.4)
        R = s * 0.62; th0, th1 = -70, 140; tl = 95 * tail
        def P(th, r=R): return (x + math.cos(math.radians(th)) * r, y + math.sin(math.radians(th)) * r)
        def wid(th):
            if th <= th1: return lerp(0.5, 0.26, (th - th0) / (th1 - th0)) * s
            return lerp(0.26, 0.05, (th - th1) / max(tl, 1)) * s
        ths = [th0 + i * 2.5 for i in range(int((th1 + tl - th0) / 2.5) + 1)]
        # spiral inwards for the tail
        def RR(th): return R if th <= th1 else R * (1 - 0.35 * (th - th1) / 95)
        for col_, d in ((INK, o), (PEACH, 0)):
            for th in ths:
                cc_ = col_ if d else (PEACH if th <= th1 - 10 else mix(PEACH, TERRA, 0.75 * clamp((th - th1 + 10) / 40)))
                circle(c, *P(th, RR(th)), wid(th) / 2 + d, cc_)
            circle(c, *P(-95, R * 0.95), s * 0.5 + d, col_)  # head
        c.save(); c.clipRect(skia.Rect.MakeLTRB(x - 3 * s, y - 3 * s, x + 3 * s, y + 3 * s))
        for th in ths[::2]:  # belly shading
            px_, py_ = P(th, RR(th) - wid(th) * 0.2)
            circle(c, px_, py_, wid(th) * 0.25, PEACH_D, 0.25)
        c.restore()
        oval(c, *P(-110, R * 0.9), s * 0.18, s * 0.1, "#ffffff", 0.3)
        circle(c, *P(-80, R * 0.82), s * 0.07, "#5a3a3a", 0.75)  # eye spot
        for th in (-5, 85):  # limb buds
            bx, by = P(th, R - s * 0.22)
            oval(c, bx, by, s * 0.1, s * 0.07, INK); oval(c, bx, by, s * 0.08, s * 0.05, PEACH_D)
        # somites (beads along the back)
        n = int(30 * somites)
        for i in range(n):
            th = -40 + i * (th1 + tl * 0.85 + 40) / 30
            if th > th1 + tl * 0.9: break
            fade = 1 - tip_fade * clamp((th - (th1 + tl * 0.4)) / max(tl * 0.5, 1)) if th > th1 else 1
            bx, by = P(th, RR(th) + wid(th) * 0.28)
            circle(c, bx, by, wid(th) * 0.13, TERRA if th > th1 else "#e8a184", 0.9 * fade)

def embryo_pt(x, y, s, tail=1.0, f=0.6):
    th = 140 + 95 * tail * f; r = s * 0.62 * (1 - 0.35 * (th - 140) / 95)
    return (x + math.cos(math.radians(th)) * r, y + math.sin(math.radians(th)) * r)

def coccyx_art(c, x, y, s, a=1.0, glow=0.0, t=0.0):
    """stylised pelvis (front-ish) with sacrum and a 4-piece coccyx curl."""
    if a <= 0: return
    o = max(2, s * 0.02)
    with Layer(c, a):
        for sgn in (-1, 1):  # hip bones: a wing that flares up and out, curving down to the pubic arch (no holes)
            p = skia.Path(); p.moveTo(x + sgn * s * 0.2, y - s * 0.45)
            p.cubicTo(x + sgn * s * 0.55, y - s * 0.85, x + sgn * s * 1.05, y - s * 0.7, x + sgn * s * 0.95, y - s * 0.3)
            p.cubicTo(x + sgn * s * 0.85, y - s * 0.05, x + sgn * s * 0.6, y + s * 0.1, x + sgn * s * 0.55, y + s * 0.3)
            p.cubicTo(x + sgn * s * 0.45, y + s * 0.55, x + sgn * s * 0.2, y + s * 0.55, x + sgn * s * 0.06, y + s * 0.5)
            p.cubicTo(x + sgn * s * 0.25, y + s * 0.3, x + sgn * s * 0.2, y + s * 0.0, x + sgn * s * 0.2, y - s * 0.45)
            p.close()
            c.drawPath(p, paint(INK, 1, stroke=2 * o)); c.drawPath(p, paint(IVORY, 1))
            q = skia.Path(); q.moveTo(x + sgn * s * 0.35, y - s * 0.55); q.quadTo(x + sgn * s * 0.75, y - s * 0.62, x + sgn * s * 0.85, y - s * 0.35)
            c.drawPath(q, paint(IVORY_D, 0.8, stroke=s * 0.03))
        sac = poly([(x - s * 0.22, y - s * 0.55), (x + s * 0.22, y - s * 0.55), (x + s * 0.12, y + s * 0.1), (x - s * 0.12, y + s * 0.1)])
        c.drawPath(sac, paint(INK, 1, stroke=2 * o)); c.drawPath(sac, paint(IVORY_D, 1))
        for k in range(4): line(c, x - s * 0.15 + k * 0.01 * s, y - s * 0.4 + k * s * 0.12, x + s * 0.15 - k * 0.01 * s, y - s * 0.4 + k * s * 0.12, INK, o, 0.5)
        if glow: circle(c, x, y + s * 0.3, s * 0.3, TERRA, 0.4 * glow, blur=s * 0.12)
        for k in range(4):
            yy = y + s * 0.17 + k * s * 0.085; ww = s * (0.16 - k * 0.03)
            rrect(c, x - ww / 2 - o, yy - s * 0.035 - o, ww + 2 * o, s * 0.07 + 2 * o, s * 0.03, INK)
            rrect(c, x - ww / 2, yy - s * 0.035, ww, s * 0.07, s * 0.03, mix(IVORY, TERRA, glow))

# ---------- animals (side silhouettes; tails always TERRA) ----------
def legs4(c, pts, w, colr, o, t, gait=0.0, L=1.0):
    for i, (hx, hy, ln) in enumerate(pts):
        sw = math.sin(t * 9 + i * 1.7) * gait
        fx, fy = hx + sw * ln * 0.45, hy + ln * (1 - 0.15 * abs(sw))
        kx = (hx + fx) / 2 + (0.12 if i < 2 else -0.12) * ln * abs(sw + 0.3)
        line(c, hx, hy, kx, (hy + fy) / 2, INK, w + 2 * o); line(c, kx, (hy + fy) / 2, fx, fy, INK, w * 0.8 + 2 * o)
        line(c, hx, hy, kx, (hy + fy) / 2, colr, w); line(c, kx, (hy + fy) / 2, fx, fy, colr, w * 0.8)

def cheetah(c, x, y, s, t, a=1.0, gait=1.0, swing=0.0, fur=1.0):
    """feet at y; body length ~2.2 s."""
    if a <= 0: return
    o = max(2, s * 0.03); by = y - s * 0.85
    with Layer(c, a):
        base = (x - s * 0.95, by - s * 0.05)
        pts = tail_pts(base, s * 1.5, 1, -0.15, swing, 0.6)
        if fur: draw_tail(c, pts, s * 0.16 * (1 + 0.5 * fur), s * 0.1 * (1 + 0.4 * fur), 0.35, TERRA, 0)
        draw_tail(c, pts, s * 0.12, s * 0.07, 1, TERRA, o)
        legs4(c, [(x + s * 0.75, by + s * 0.1, s * 0.75), (x - s * 0.7, by + s * 0.1, s * 0.75), (x + s * 0.6, by + s * 0.1, s * 0.75), (x - s * 0.85, by + s * 0.1, s * 0.75)], s * 0.14, GOLD, o, t, gait)
        for col_, d in ((INK, o), (GOLD, 0)):
            oval(c, x, by, s * 1.0 + d, s * 0.28 + d, col_)
            oval(c, x + s * 0.65, by - s * 0.04, s * 0.38 + d, s * 0.33 + d, col_)
            circle(c, x + s * 1.18, by - s * 0.3, s * 0.2 + d, col_)
            circle(c, x + s * 1.1, by - s * 0.5, s * 0.07 + d, col_)
        rng = random.Random(3)
        for _ in range(18): circle(c, x + rng.uniform(-0.85, 0.85) * s, by + rng.uniform(-0.18, 0.15) * s, s * 0.035, INK, 0.7)
        circle(c, x + s * 1.26, by - s * 0.34, s * 0.035, INK)
        line(c, x + s * 1.22, by - s * 0.3, x + s * 1.24, by - s * 0.16, INK, s * 0.025, 0.8)

def kangaroo(c, x, y, s, t, a=1.0, tail_on=1.0, glow=0.0):
    """pentapedal grazing stance, feet at y. size ~2 s long."""
    if a <= 0: return
    o = max(2, s * 0.03); col_ = BROWN
    with Layer(c, a):
        base = (x - s * 0.6, y - s * 0.7)
        pts = bezier(base, (x - s * 1.0, y - s * 0.5), (x - s * 1.3, y - s * 0.05), (x - s * 1.75, y - s * 0.03 * (1 - tail_on)), 24)
        draw_tail(c, pts, s * 0.24, s * 0.08, 1, TERRA, o, glow=glow)
        for cc_, d in ((INK, o), (col_, 0)):
            oval(c, x - s * 0.1, y - s * 0.75, s * 0.75 + d, s * 0.45 + d, cc_)
            oval(c, x - s * 0.45, y - s * 0.35, s * 0.42 + d, s * 0.32 + d, cc_)  # haunch
            oval(c, x - s * 0.1, y - s * 0.07, s * 0.55 + d, s * 0.09 + d, cc_)  # long foot
            line(c, x + s * 0.45, y - s * 0.8, x + s * 0.72, y - s * 0.05, cc_, s * 0.1 + 2 * d)  # arm to ground
            oval(c, x + s * 0.75, y - s * 1.05, s * 0.3 + d, s * 0.2 + d, cc_)  # head
            oval(c, x + s * 0.95, y - s * 0.95, s * 0.18 + d, s * 0.12 + d, cc_)
            oval(c, x + s * 0.6, y - s * 1.35, s * 0.07 + d, s * 0.2 + d, cc_)
        circle(c, x + s * 0.83, y - s * 1.1, s * 0.035, INK)

def spider_monkey(c, x, y, s, t, a=1.0, sway=0.0, reach=1.0):
    """hanging by the tail from a branch point (x, y); body below."""
    if a <= 0: return
    o = max(2, s * 0.03); col_ = BROWN_D
    with Layer(c, a):
        c.save(); c.translate(x, y); c.rotate(sway * 8 * math.sin(t * 1.2))
        hip = (0, s * 1.1)
        pts = bezier((s * 0.05, -s * 0.02), (s * 0.35, s * 0.08), (s * 0.25, s * 0.6), hip, 24)
        draw_tail(c, pts, s * 0.07, s * 0.1, 1, TERRA, o)
        circle(c, 0, 0, s * 0.12, TERRA, 0.9, stroke=s * 0.07)  # tail wrapped round the branch
        body = [(hip[0], hip[1]), (s * 0.05, s * 1.75)]
        for cc_, d in ((INK, o), (col_, 0)):
            line(c, *body[0], *body[1], cc_, s * 0.32 + 2 * d)
            for sgn in (-1, 1):
                line(c, s * 0.05 * sgn, hip[1] + s * 0.05, s * 0.35 * sgn, hip[1] - s * 0.35, cc_, s * 0.09 + 2 * d)  # legs up
            line(c, 0, s * 1.6, s * (0.35 + 0.4 * reach), s * (1.95 - 0.2 * reach), cc_, s * 0.08 + 2 * d)  # long arms
            line(c, 0, s * 1.6, -s * 0.45, s * 2.15, cc_, s * 0.08 + 2 * d)
            circle(c, s * 0.05, s * 2.0, s * 0.2 + d, cc_)
        oval(c, s * 0.08, s * 2.05, s * 0.13, s * 0.1, "#d8b89a")
        circle(c, s * 0.02, s * 2.0, s * 0.03, INK); circle(c, s * 0.14, s * 2.0, s * 0.03, INK)
        c.restore()

def dog_back(c, x, y, s, t, a=1.0, bias=0.0, wag=1.0):
    """dog seen from behind (so the dog's right is screen right); tail wag arc skewed by bias (-1 left .. 1 right)."""
    if a <= 0: return
    o = max(2, s * 0.03); col_ = "#e9d2a6"
    with Layer(c, a):
        ang = math.sin(t * 11) * 28 * wag + bias * 22
        base = (x, y - s * 0.95)
        pts = [rot(p, base, ang) for p in bezier(base, (x, y - s * 1.3), (x + s * 0.1, y - s * 1.6), (x + s * 0.05, y - s * 1.85), 20)]
        draw_tail(c, pts, s * 0.12, s * 0.08, 1, TERRA, o, tuft=False)
        for cc_, d in ((INK, o), (col_, 0)):
            for sgn in (-1, 1): line(c, x + sgn * s * 0.22, y - s * 0.6, x + sgn * s * 0.25, y, cc_, s * 0.16 + 2 * d)
            oval(c, x, y - s * 0.8, s * 0.42 + d, s * 0.4 + d, cc_)
            circle(c, x, y - s * 1.45, s * 0.3 + d, cc_)
            for sgn in (-1, 1): c.drawPath(poly([(x + sgn * s * 0.12, y - s * 1.65), (x + sgn * s * 0.3, y - s * 2.0), (x + sgn * s * 0.32, y - s * 1.55)]), paint(cc_, 1, stroke=2 * d) if d else paint(cc_))
        # wag arc guide
        if bias:
            p = skia.Path(); r = s * 0.95
            p.addArc(skia.Rect.MakeLTRB(base[0] - r, base[1] - r, base[0] + r, base[1] + r), -90 + bias * 22 - 32, 64)
            c.drawPath(p, paint(YEL, 0.85, stroke=s * 0.05, dash=([s * 0.1, s * 0.08], 0)))

def dog_side(c, x, y, s, t, a=1.0, col_="#6b5440", wag=0.3, face=1):
    """side-view dog, feet at y, facing right (face=1)."""
    if a <= 0: return
    o = max(2, s * 0.03); by = y - s * 0.75
    with Layer(c, a):
        c.save(); c.translate(x, 0); c.scale(face, 1); c.translate(-x, 0)
        base = (x - s * 0.7, by - s * 0.15)
        pts = [rot(p, base, 20 * math.sin(t * 8) * wag) for p in bezier(base, (x - s * 0.95, by - s * 0.35), (x - s * 1.0, by - s * 0.6), (x - s * 0.9, by - s * 0.8), 18)]
        draw_tail(c, pts, s * 0.1, s * 0.06, 1, TERRA, o)
        legs4(c, [(x + s * 0.5, by + s * 0.1, s * 0.65), (x - s * 0.5, by + s * 0.1, s * 0.65), (x + s * 0.38, by + s * 0.1, s * 0.65), (x - s * 0.62, by + s * 0.1, s * 0.65)], s * 0.14, col_, o, t, 0)
        for cc_, d in ((INK, o), (col_, 0)):
            oval(c, x, by, s * 0.75 + d, s * 0.3 + d, cc_)
            circle(c, x + s * 0.8, by - s * 0.35, s * 0.25 + d, cc_)
            oval(c, x + s * 1.05, by - s * 0.28, s * 0.18 + d, s * 0.11 + d, cc_)
            c.drawPath(poly([(x + s * 0.6, by - s * 0.5), (x + s * 0.68, by - s * 0.85), (x + s * 0.85, by - s * 0.55)]), paint(cc_, 1, stroke=2 * d) if d else paint(cc_))
        circle(c, x + s * 0.88, by - s * 0.42, s * 0.04, INK); circle(c, x + s * 1.2, by - s * 0.3, s * 0.05, INK)
        c.restore()

def monkey_side(c, x, y, s, t, a=1.0, col_="#9a8a6a"):
    """side-view monkey on all fours, feet at y, long tail curling up."""
    if a <= 0: return
    o = max(2, s * 0.03); by = y - s * 0.6
    with Layer(c, a):
        base = (x - s * 0.55, by - s * 0.1)
        pts = bezier(base, (x - s * 1.0, by - s * 0.1), (x - s * 1.25, by - s * 0.9), (x - s * 0.85, by - s * 1.1 + 0.05 * s * math.sin(t * 2)), 22)
        draw_tail(c, pts, s * 0.09, s * 0.06, 1, TERRA, o)
        legs4(c, [(x + s * 0.4, by + s * 0.05, s * 0.55), (x - s * 0.4, by + s * 0.05, s * 0.55), (x + s * 0.3, by + s * 0.05, s * 0.55), (x - s * 0.5, by + s * 0.05, s * 0.55)], s * 0.12, col_, o, t, 0)
        for cc_, d in ((INK, o), (col_, 0)):
            oval(c, x, by, s * 0.6 + d, s * 0.25 + d, cc_)
            circle(c, x + s * 0.68, by - s * 0.3, s * 0.24 + d, cc_)
        oval(c, x + s * 0.76, by - s * 0.27, s * 0.13, s * 0.12, "#e6cfae")
        circle(c, x + s * 0.8, by - s * 0.33, s * 0.035, INK)

def horse(c, x, y, s, t, a=1.0, swish=1.0):
    if a <= 0: return
    o = max(2, s * 0.03); col_ = "#b0714a"; by = y - s * 1.05
    with Layer(c, a):
        ang = math.sin(t * 3.2) * 35 * swish
        base = (x - s * 0.95, by - s * 0.12)
        pts = [rot(p, base, ang) for p in bezier(base, (x - s * 1.25, by), (x - s * 1.3, by + s * 0.5), (x - s * 1.2, by + s * 0.85), 22)]
        draw_tail(c, pts, s * 0.12, s * 0.2, 1, TERRA, o)
        legs4(c, [(x + s * 0.6, by + s * 0.2, s * 0.85), (x - s * 0.7, by + s * 0.2, s * 0.85), (x + s * 0.45, by + s * 0.2, s * 0.85), (x - s * 0.85, by + s * 0.2, s * 0.85)], s * 0.14, col_, o, t, 0.0)
        for cc_, d in ((INK, o), (col_, 0)):
            oval(c, x, by, s * 1.0 + d, s * 0.38 + d, cc_)
            line(c, x + s * 0.7, by - s * 0.1, x + s * 1.05, by - s * 0.75, cc_, s * 0.34 + 2 * d)
            c.save(); c.translate(x + s * 1.2, by - s * 0.8); c.rotate(35)
            rrect(c, -s * 0.15 - d, -s * 0.15 - d, s * 0.62 + 2 * d, s * 0.26 + 2 * d, s * 0.12, cc_); c.restore()
            c.drawPath(poly([(x + s * 1.0, by - s * 0.98), (x + s * 1.05, by - s * 1.2), (x + s * 1.12, by - s * 0.95)]), paint(cc_))
        line(c, x + s * 0.72, by - s * 0.45, x + s * 1.0, by - s * 0.95, BROWN_D, s * 0.08, 0.9)
        circle(c, x + s * 1.22, by - s * 0.82, s * 0.035, INK)

def gecko(c, x, y, s, t, a=1.0, fat=1.0, tail_off=0.0, wriggle=0.0, run=0.0):
    """top-down gecko facing right, centre (x, y). tail_off -> tail detaches and slides left; wriggle animates it."""
    if a <= 0: return
    o = max(2, s * 0.03); col_ = "#e8c35a"
    with Layer(c, a):
        bx = x + run * s * 1.5
        # tail
        tx0 = x - s * 0.75 - tail_off * s * 0.6
        pts = []
        for i in range(21):
            f = i / 20; px = tx0 - f * s * 1.2; py = y + math.sin(f * 5 + t * 14) * s * 0.18 * wriggle * f + math.sin(f * 2) * s * 0.05
            pts.append((px, py))
        w0 = s * (0.22 + 0.16 * fat)
        draw_tail(c, pts, w0, s * 0.06, 1, TERRA, o)
        for i in range(0, 20, 4): line(c, pts[i][0], pts[i][1] - w0 * 0.3, pts[i][0], pts[i][1] + w0 * 0.3, TERRA_D, s * 0.03, 0.7)
        for cc_, d in ((INK, o), (col_, 0)):
            for (lx, sgn) in ((0.35, -1), (0.35, 1), (-0.45, -1), (-0.45, 1)):
                ph = math.sin(t * 12 + lx * 3 + sgn) * run
                line(c, bx + lx * s, y, bx + (lx + 0.15 + ph * 0.2) * s, y + sgn * s * 0.42, cc_, s * 0.08 + 2 * d)
            oval(c, bx - s * 0.1, y, s * 0.65 + d, s * 0.24 + d, cc_)
            oval(c, bx + s * 0.65, y, s * 0.3 + d, s * 0.22 + d, cc_)
        rng = random.Random(4)
        for _ in range(10): circle(c, bx + rng.uniform(-0.6, 0.5) * s, y + rng.uniform(-0.15, 0.15) * s, s * 0.04, "#7a5a2a", 0.8)
        circle(c, bx + s * 0.75, y - s * 0.12, s * 0.045, INK); circle(c, bx + s * 0.75, y + s * 0.12, s * 0.045, INK)

def mouse(c, x, y, s, a=1.0, tail=1.0, kink=0.0, col_="#c9c4bd", t=0.0):
    """small side-view mouse, feet at y. tail 0..1 length, kink bends it."""
    if a <= 0: return
    o = max(1.5, s * 0.05)
    with Layer(c, a):
        if tail > 0.02:
            pts = []
            for i in range(13):
                f = i / 12 * tail
                px = x - s * 0.5 - f * s * 1.6; py = y - s * 0.3 + math.sin(f * 4 + t) * s * 0.12
                if kink and f > tail * 0.5: py -= (f - tail * 0.5) * s * 1.2 * kink
                pts.append((px, py))
            draw_tail(c, pts, s * 0.1, s * 0.05, 1, TERRA, o)
        for cc_, d in ((INK, o), (col_, 0)):
            oval(c, x, y - s * 0.32, s * 0.55 + d, s * 0.32 + d, cc_)
            circle(c, x + s * 0.5, y - s * 0.42, s * 0.22 + d, cc_)
            circle(c, x + s * 0.4, y - s * 0.68, s * 0.14 + d, cc_)
        circle(c, x + s * 0.4, y - s * 0.68, s * 0.08, "#f2b8b8")
        circle(c, x + s * 0.6, y - s * 0.46, s * 0.04, INK)

def chair(c, x, y, s, a=1.0, slot=0.0, colr="#5d8f8a"):
    """side-view chair facing right; seat front edge at x + 0.5 s, floor y. slot: gap in the back for a tail."""
    if a <= 0: return
    o = max(2, s * 0.03)
    with Layer(c, a):
        for cc_, d in ((INK, o), (colr, 0)):
            rrect(c, x - s * 0.45 - d, y - s * 0.55 - d, s * 0.95 + 2 * d, s * 0.1 + 2 * d, s * 0.04, cc_)
            for lx in (-0.4, 0.42): rect(c, x + lx * s - s * 0.04 - d, y - s * 0.5, s * 0.08 + 2 * d, s * 0.5, cc_)
            gap = s * 0.25 * slot
            rrect(c, x - s * 0.5 - d, y - s * 1.25 - d, s * 0.1 + 2 * d, s * 0.7 - gap + 2 * d, s * 0.04, cc_)
        if slot > 0:
            rrect(c, x - s * 0.52, y - s * 0.55 - s * 0.25 * slot, s * 0.14, s * 0.25 * slot, s * 0.03, YEL, slot * 0.0)

def ear_side(c, x, y, s, a=1.0, col_=EAR, muscles=0.0, which=(1, 1, 1), twitch=0.0, glow=(0, 0, 0)):
    """a big friendly outer ear (side view), centre (x, y). muscles: show the 3 small muscles (front, top, back)."""
    if a <= 0: return
    o = max(2, s * 0.035)
    with Layer(c, a):
        c.save(); c.translate(x, y); c.rotate(-6 * twitch); c.translate(0, -s * 0.06 * twitch)
        p = skia.Path(); p.moveTo(-s * 0.15, s * 0.75)
        p.cubicTo(-s * 0.75, s * 0.55, -s * 0.75, -s * 0.85, s * 0.0, -s * 0.85)
        p.cubicTo(s * 0.62, -s * 0.85, s * 0.7, -s * 0.15, s * 0.32, s * 0.15)
        p.cubicTo(s * 0.12, s * 0.35, s * 0.25, s * 0.65, -s * 0.15, s * 0.75); p.close()
        c.drawPath(p, paint(INK, 1, stroke=2 * o)); c.drawPath(p, paint(col_))
        q = skia.Path(); q.moveTo(-s * 0.3, s * 0.35); q.cubicTo(-s * 0.55, -s * 0.2, -s * 0.2, -s * 0.65, s * 0.15, -s * 0.55)
        q.cubicTo(s * 0.4, -s * 0.45, s * 0.35, -s * 0.1, s * 0.15, s * 0.02)
        c.drawPath(q, paint(EAR_D, 1, stroke=s * 0.07))
        oval(c, -s * 0.05, s * 0.12, s * 0.12, s * 0.14, "#7a3f3a")
        c.restore()
        if muscles > 0:
            spots = [(-s * 0.95, -s * 0.1, 70), (s * 0.0, -s * 1.15, 0), (s * 0.85, s * 0.05, -70)]
            for k, ((mx, my, an), on, g) in enumerate(zip(spots, which, glow)):
                if not on: continue
                c.save(); c.translate(x + mx, y + my); c.rotate(an)
                if g: oval(c, 0, 0, s * 0.42, s * 0.2, MAG, 0.35 * g * muscles, blur=s * 0.08)
                oval(c, 0, 0, s * 0.32 + o, s * 0.11 + o, INK, muscles)
                oval(c, 0, 0, s * 0.32, s * 0.11, mix("#e86a8a", MAG, g), muscles)
                for k2 in range(5): line(c, -s * 0.24 + k2 * s * 0.12, -s * 0.06, -s * 0.24 + k2 * s * 0.12, s * 0.06, "#ffffff", 2, 0.35 * muscles)
                c.restore()

def head_side(c, x, y, s, a=1.0, col_=IVORY, face=1):
    """faceless side-view head silhouette (ear drawn separately at about (x - 0.05 s, y))."""
    if a <= 0: return
    o = max(2, s * 0.03)
    with Layer(c, a):
        for cc_, d in ((INK, o), (col_, 0)):
            circle(c, x, y - s * 0.1, s * 0.9 + d, cc_)
            oval(c, x + face * s * 0.65, y + s * 0.35, s * 0.4 + d, s * 0.45 + d, cc_)
            rect(c, x - s * 0.45 - d, y + s * 0.4, s * 0.75 + 2 * d, s * 0.9, cc_)
        nx = x + face * s * 0.86
        c.drawPath(poly([(nx, y - s * 0.25), (nx + face * s * 0.2, y + s * 0.05), (nx, y + s * 0.1)]), paint(INK, 1, stroke=2 * o))
        c.drawPath(poly([(nx - face * 2, y - s * 0.25), (nx + face * s * 0.2, y + s * 0.05), (nx - face * 2, y + s * 0.1)]), paint(col_))

def sound_rings(c, x, y, t, r0, r1, a=1.0, colr=MAG, ang=0, spread=70, n=4, speed=0.8):
    for k in range(n):
        q = (t * speed + k / n) % 1
        r = lerp(r0, r1, q)
        p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), ang - spread / 2, spread)
        c.drawPath(p, paint(colr, a * (1 - q), stroke=max(3, r1 * 0.03)))

def speaker(c, x, y, s, a=1.0, face=1):
    with Layer(c, a):
        rrect(c, x - s * 0.4, y - s * 0.6, s * 0.8, s * 1.2, s * 0.12, INK); rrect(c, x - s * 0.36, y - s * 0.56, s * 0.72, s * 1.12, s * 0.1, "#2b3570")
        circle(c, x, y + s * 0.2, s * 0.25, "#141c4a"); circle(c, x, y + s * 0.2, s * 0.25, "#9fb0ff", 1, stroke=4)
        circle(c, x, y - s * 0.3, s * 0.1, "#9fb0ff")

def emg(c, x0, y0, w, h, t, spikes=(), a=1.0, colr=MAG, amp=0.12):
    """an EMG trace scrolling left; spikes: list of (time, height 0..1)."""
    if a <= 0: return
    rrect(c, x0, y0, w, h, 18, "#081032", 0.92 * a); rrect(c, x0, y0, w, h, 18, "#9fb0ff", 0.4 * a, stroke=3)
    p = skia.Path(); n = 120
    for i in range(n + 1):
        f = i / n; tt = t - (1 - f) * 3.0
        v = math.sin(tt * 61) * 0.5 + math.sin(tt * 97 + 1) * 0.5
        v *= amp
        for (ts_, hgt) in spikes:
            d = tt - ts_
            if 0 < d < 0.6: v += hgt * math.sin(d * 70) * math.exp(-d * 6)
        px = x0 + 20 + f * (w - 40); py = y0 + h / 2 - v * h * 0.42
        p.moveTo(px, py) if i == 0 else p.lineTo(px, py)
    c.drawPath(p, paint(colr, a, stroke=4))

def gene_bar(c, x0, y0, w, a=1.0, alu=0.0, alu_old=0.0, skip=0.0, labels=True, ts=1.0, exons=8):
    """TBXT: exons (boxes) joined by introns; alu (0..1) drops the new Alu into intron 6; alu_old = the older reversed one in intron 5."""
    if a <= 0: return
    ex = [x0 + w * (k + 0.5) / exons for k in range(exons)]; ew = w / exons * 0.42; eh = 70
    line(c, x0, y0, x0 + w, y0, SKY, 8, a)
    for k, xx in enumerate(ex):
        sk = skip if k == 5 else 0
        rrect(c, xx - ew / 2, y0 - eh / 2, ew, eh, 12, INK, a); rrect(c, xx - ew / 2 + 4, y0 - eh / 2 + 4, ew - 8, eh - 8, 10, mix(SKY, GREY, sk), a)
        if labels: T(c, str(k + 1), xx, y0, 30, ts, INK, a, stroke=0, maxw=80)
    gx = (ex[5] + ex[6]) / 2; gy = y0 - 90 + (1 - eout(alu)) * -260
    if alu > 0:
        rrect(c, gx - 70, gy - 32, 140, 64, 16, INK, a * clamp(alu * 3)); rrect(c, gx - 66, gy - 28, 132, 56, 14, LILAC, a * clamp(alu * 3))
        T(c, "Alu", gx, gy, 30, ts, INK, a * clamp(alu * 3), stroke=0, maxw=124)
        arrow(c, gx - 40, gy + 46, gx - 40, y0 - 14, LILAC, 5, a * clamp(alu * 3 - 2))
    if alu_old > 0:
        ox = (ex[4] + ex[5]) / 2
        rrect(c, ox - 70, y0 + 58, 140, 64, 16, INK, a * alu_old); rrect(c, ox - 66, y0 + 62, 132, 56, 14, "#9ad7c0", a * alu_old)
        T(c, "OLD Alu", ox, y0 + 90, 24, ts, INK, a * alu_old, stroke=0, maxw=124)
        arrow(c, ox + 40, y0 + 52, ox + 40, y0 + 14, "#9ad7c0", 5, a * alu_old)
    return ex

def dna_helix(c, x0, x1, y, amp, t, a=1.0, mark=None):
    if a <= 0: return
    n = 60
    for strand, colr in ((0, SKY), (math.pi, LILAC)):
        p = skia.Path()
        for i in range(n + 1):
            xx = lerp(x0, x1, i / n); yy = y + math.sin(i / n * 12 + t * 1.5 + strand) * amp
            p.moveTo(xx, yy) if i == 0 else p.lineTo(xx, yy)
        c.drawPath(p, paint(colr, a, stroke=8))
    for i in range(0, n, 2):
        xx = lerp(x0, x1, i / n); y1 = y + math.sin(i / n * 12 + t * 1.5) * amp; y2 = y + math.sin(i / n * 12 + t * 1.5 + math.pi) * amp
        line(c, xx, y1, xx, y2, "#ffffff", 3, 0.35 * a)
    if mark is not None:
        xx = lerp(x0, x1, mark); circle(c, xx, y, amp * 1.4, YEL, 0.25 * a, blur=amp * 0.4); circle(c, xx, y, amp * 1.2, YEL, a, stroke=6)

def seat(c, x, y, s, kind="car", slot=1.0, a=1.0):
    """front-ish icon of a seat with a tail slot at the bottom of the backrest."""
    if a <= 0: return
    col_ = {"car": "#3f6f8a", "cinema": "#a33a4a", "plane": "#5a6f9a"}[kind]
    with Layer(c, a):
        for cc_, d in ((INK, 4), (col_, 0)):
            rrect(c, x - s * 0.45 - d, y - s * 1.0 - d, s * 0.9 + 2 * d, s * 0.9 + 2 * d, s * (0.3 if kind == "car" else 0.12), cc_)
            rrect(c, x - s * 0.55 - d, y - s * 0.15 - d, s * 1.1 + 2 * d, s * 0.3 + 2 * d, s * 0.1, cc_)
            if kind == "car": rrect(c, x - s * 0.22 - d, y - s * 1.3 - d, s * 0.44 + 2 * d, s * 0.28 + 2 * d, s * 0.1, cc_)
            if kind == "cinema":
                for sgn in (-1, 1): rrect(c, x + sgn * s * 0.6 - s * 0.08 - d, y - s * 0.5 - d, s * 0.16 + 2 * d, s * 0.6 + 2 * d, s * 0.06, cc_)
        rrect(c, x - s * 0.08, y - s * 0.38, s * 0.16, s * 0.24 * slot, s * 0.06, INK, slot)
        line(c, x, y - s * 0.3, x, y - s * 0.3 + s * 0.4 * slot, TERRA, s * 0.08, slot)

def scale_balance(c, x, y, s, tilt, a=1.0):
    with Layer(c, a):
        c.drawPath(poly([(x - s * 0.3, y + s * 0.9), (x + s * 0.3, y + s * 0.9), (x, y)]), paint(IVORY_D))
        c.save(); c.translate(x, y); c.rotate(tilt)
        line(c, -s, 0, s, 0, IVORY, s * 0.06)
        for sgn in (-1, 1):
            line(c, sgn * s, 0, sgn * s - s * 0.25, s * 0.45, IVORY, 3); line(c, sgn * s, 0, sgn * s + s * 0.25, s * 0.45, IVORY, 3)
            c.save(); c.translate(sgn * s, s * 0.45); c.rotate(-tilt)
            p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(-s * 0.32, -s * 0.15, s * 0.64, s * 0.3), 0, 180); c.drawPath(p, paint(IVORY_D)); c.restore()
        c.restore()

def counter(lt, t0, d, v0, v1): return int(round(lerp(v0, v1, eout(prog(lt, t0, d)))))

def branch(c, x0, x1, y, a=1.0):
    line(c, x0, y, x1, y + 20, "#5b4130", 34, a); line(c, x0, y, x1, y + 20, "#7a5a40", 22, a)
    for k in range(5):
        lx = lerp(x0, x1, (k + 0.5) / 5)
        c.save(); c.translate(lx, y - 10); c.rotate(-30 + k * 17)
        p = skia.Path(); p.moveTo(0, 0); p.quadTo(40, -30, 90, 0); p.quadTo(40, 30, 0, 0); c.drawPath(p, paint(SAGE_D, a)); c.restore()

# ------------------------------------------------------------------ title / card / end
def tl10_title(c, W, H, t, S):
    u = S.u; o = S.opts; bg(c, W, H, t)
    with Stage(c, S) as ts:
        cy = 560 if not S.P else 620
        circle(c, 960, cy - 120, 360, TERRA, 0.08, blur=120)
        person(c, 1010, cy + 260, 640, t, face=1, tail=1.15, swing=12 * math.sin(t * 2.2), droop=-0.35, arms=(0.2, 0.0), tglow=0.6)
    p1 = prog(t, 0.15, 0.4); p2 = prog(t, 0.6, 0.4)
    yy = 0.78 * H if not S.P else 0.62 * H
    sz = fit(o["l1"], W * 0.9, 96 * u, 900)
    text(c, o["l1"], W / 2, yy + (1 - eout(p1)) * 30 * u, sz, WHITE, p1, w=900, stroke=10 * u, stroke_col=INK)
    text(c, o["l1"], W / 2, yy + (1 - eout(p1)) * 30 * u, sz, WHITE, p1, w=900)
    sz2 = fit(o["l2"], W * 0.92, 116 * u, 900)
    text(c, o["l2"], W / 2, yy + 120 * u + (1 - eout(p2)) * 30 * u, sz2, TERRA, p2, w=900, stroke=12 * u, stroke_col=INK)
    text(c, o["l2"], W / 2, yy + 120 * u + (1 - eout(p2)) * 30 * u, sz2, TERRA, p2, w=900)

def tl10_card(c, W, H, t, S):
    u = S.u; o = S.opts; txt = o["text"]; bg(c, W, H, t)
    c.drawPaint(paint("#000000", 0.25))
    c.save(); z = 1 + 0.05 * t / S.dur; c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
    big = 160 * u; p = eout(prog(t, 0.0, 0.35))
    sz = fit(txt, W * 0.86, big, 900)
    chip(c, o.get("label", ""), W / 2, H / 2 - 150 * u, prog(t, 0.05, 0.4), 30 * u, bg=CHIPBG)
    text(c, txt, W / 2, H / 2 + (1 - p) * 40 * u, sz, WHITE, p, w=900, stroke=12 * u, stroke_col=INK)
    text(c, txt, W / 2, H / 2 + (1 - p) * 40 * u, sz, WHITE, p, w=900)
    chain(c, W * 0.22, H / 2 + 150 * u, W * 0.56, t, n=16, a=1, amp=0.03, tailk=5, grow=prog(t, 0.15, 0.9), s=34 * u)
    c.restore()

def tl10_end(c, W, H, t, S):
    u = S.u; o = S.opts; bg(c, W, H, t)
    with Stage(c, S) as ts:
        chair(c, 900, 1000, 420)
        person(c, 930, 1000, 560, t, pose="sit", tail=0.0)
        coccyx_art(c, 1450, 760, 190, glow=0.6 + 0.4 * math.sin(t * 2))
        line(c, 905, 745, 1290, 820, TERRA, 4, 0.8, dash=([16, 12], 0))
        circle(c, 905, 745, 16, TERRA, 0.9)
    p = prog(t, 0.2, 0.5); sz = fit(o["q"], W * 0.9, 96 * u, 900)
    text(c, o["q"], W / 2, 0.16 * H, sz, TERRA, p, w=900, stroke=10 * u, stroke_col=INK); text(c, o["q"], W / 2, 0.16 * H, sz, TERRA, p, w=900)
    text(c, "Tell me in the comments", W / 2, 0.27 * H, 44 * u, WHITE, prog(t, 0.6, 0.5), w=700, fam="Inter")

def tl10_endshort(c, W, H, t, S):
    u = S.u; o = S.opts; look = "ears" if o.get("look") == "ears" else "canopy"
    bg(c, W, H, t, look)
    with Stage(c, S) as ts:
        if look == "ears":
            head_side(c, 520, 560, 300, col_=IVORY, face=-1)
            ear_side(c, 560, 530, 150, twitch=0.5 + 0.5 * math.sin(t * 5))
            person(c, 1500, 1000, 600, t, tail=1.1, swing=10 * math.sin(t * 2.5), droop=-0.3, tglow=0.5)
        else:
            circle(c, 960, 560, 330, TERRA, 0.1, blur=100)
            person(c, 1300, 1020, 700, t, tail=1.15, swing=12 * math.sin(t * 2.4), droop=-0.4, arms=(-0.6, 0), tglow=0.7)
            embryo(c, 470, 420, 160, t, tail=1, glow=0.6)
    p = prog(t, 0.1, 0.4); sz = fit(o["top"], W * 0.9, 92 * u, 900)
    text(c, o["top"], W / 2, 0.21 * H, sz, WHITE, p, w=900, stroke=12 * u, stroke_col=INK)
    text(c, o["top"], W / 2, 0.21 * H, sz, WHITE, p, w=900)
    chip(c, "FULL VIDEO ON THE CHANNEL", W / 2, 0.14 * H, vis(t, S.lt(0, 0.4)), 44 * u, bg=ACCENT, fg=INK, a=1)

# ================================================================== PANELS (virtual 1920x1080 stage)
# hook -------------------------------------------------------------------
@panel
def p_back(c, ts, lt, d, t, S):
    z = lerp(1.0, 1.35, ease(prog(lt, d * 0.35, d * 0.6)))
    c.save(); c.translate(960, 600); c.scale(z, z); c.translate(-960, -600)
    person_back(c, 960, 1060, 860, spine=prog(lt, 0.3, 2.0), coccyx=prog(lt, 2.6, 0.8) * (0.7 + 0.3 * math.sin(t * 3)))
    c.restore()
    C(c, "THE BOTTOM OF YOUR SPINE", 960, 80, vis(lt, 0.3), ts, size=34)
    C(c, "A FEW TINY FUSED VERTEBRAE", 1460, 900, vis(lt, 3.0), ts, size=32, yellow=True)

@panel
def p_hooktail(c, ts, lt, d, t, S):
    es = 300 if ts > 1 else 260
    embryo(c, 960, 560, es, t, tail=eout(prog(lt, 0.2, 1.5)), glow=0.5 + 0.3 * math.sin(t * 2))
    if not S.opts.get("hook"): C(c, "YOU, ≈ 5 WEEKS AFTER CONCEPTION", 960, 70, vis(lt, 0.4), ts, size=32, yellow=True)
    tx, ty = embryo_pt(960, 560, es)
    C(c, "A REAL TAIL", 480, 920, vis(lt, 1.2), ts, size=34, dot=TERRA)
    arrow(c, 520, 860, tx - 50, ty + 40, WHITE, 5, vis(lt, 1.2))

@panel
def p_takeback(c, ts, lt, d, t, S):
    k = ease(prog(lt, 0.3, d * 0.75))
    embryo(c, 960, 560, 300 if ts > 1 else 260, t, tail=lerp(1, 0.12, k), tip_fade=k, glow=0.3)
    C(c, "…THEN YOUR BODY TOOK IT BACK", 960, 70, vis(lt, 0.2), ts, size=32)

@panel
def p_whatif(c, ts, lt, d, t, S):
    person(c, 900, 1030, 760, t, tail=eout(prog(lt, 0.3, 1.4)) * 1.1, swing=8 * math.sin(t * 2.5), droop=-0.3, tglow=0.6)
    T(c, "?", 1480, 420, 260, ts, YEL, vis(lt, 0.9))
    C(c, "WHAT IF IT STAYED?", 960, 70, vis(lt, 0.4), ts, size=36, yellow=True)

def tl10_hook(c, W, H, t, S):
    go(c, W, H, t, S, lsched(S, [("back", 0, 0), ("hooktail", 1, 0.35), ("takeback", 2, 0), ("whatif", 3, 0)]))

# embryo chapter ------------------------------------------------------------
@panel
def p_blocks(c, ts, lt, d, t, S):
    # schematic body axis seen from above: a midline with somite pairs appearing head -> tail
    x0, x1, y = 300, 1620, 470
    rrect(c, x0 - 60, y - 150, x1 - x0 + 120, 300, 150, PEACH, 0.22); rrect(c, x0 - 60, y - 150, x1 - x0 + 120, 300, 150, PEACH, 0.7, stroke=5)
    line(c, x0, y, x1, y, SKY, 10, 0.9)
    n = 16; shown = prog(lt, 0.4, d * 0.5) * n
    for i in range(n):
        q = clamp(shown - i)
        if q <= 0: break
        xx = lerp(x0 + 40, x1 - 40, i / (n - 1))
        for sgn in (-1, 1):
            rrect(c, xx - 30, y + sgn * 70 - 28, 60, 56, 14, INK, q); rrect(c, xx - 26, y + sgn * 70 - 24, 52, 48, 12, TERRA if i >= n - 4 else "#e8a184", q)
    T(c, "HEAD", x0 - 20, y - 200, 30, ts, SOFT, 1, w=700, fam="Inter", maxw=300); T(c, "TAIL END", x1, y - 200, 30, ts, SOFT, 1, w=700, fam="Inter", maxw=300)
    C(c, "SOMITES", 960, 70, vis(lt, 0.2), ts, size=36, yellow=True)
    clock(c, 1660, 850, 70, (lt * 0.25) % 1, vis(lt, 1.2)); T(c, "≈ 7 HOURS EACH", 1660, 960, 30, ts, WHITE, vis(lt, 1.2), maxw=420)
    q = vis(lt, d * 0.62)
    chain(c, 420, 860, 900, t, n=12, a=q, amp=0.02, tailk=0, grow=prog(lt, d * 0.62, 1.2))
    C(c, "BUILDING BLOCKS OF YOUR SPINE", 870, 980, q, ts, size=30, dot=IVORY)

@panel
def p_ucl(c, ts, lt, d, t, S):
    q = eout(prog(lt, 0.0, 0.8)); x0, y0 = 520, 150 + (1 - q) * 120
    rrect(c, x0, y0, 880, 700, 24, "#f4efe4", 0.97 * q); rrect(c, x0, y0, 880, 700, 24, INK, q, stroke=5)
    T(c, "eLIFE · 2024", 960, y0 + 70, 32, ts, INK, q, w=800, fam="Inter", stroke=0, maxw=700)
    for k, ln in enumerate(("Spinal neural tube formation", "and tail development", "in human embryos")):
        T(c, ln, 960, y0 + 150 + k * 54, 42, ts, INK, q, w=800, stroke=0, maxw=780)
    for k in range(5): rrect(c, x0 + 60, y0 + 340 + k * 34, 420 + (k % 2) * 60, 12, 6, "#c9c7bf", q)
    rrect(c, x0 + 600, y0 + 320, 220, 220, 16, BG_B, q)
    embryo(c, x0 + 710, y0 + 430, 62, t, a=q, bubble=False)
    C(c, "UNIVERSITY COLLEGE LONDON", 960, y0 + 620, vis(lt, 0.8), ts, size=30, dot=SKY)
    C(c, "EMBRYOS DONATED FOR RESEARCH", 960, 960, vis(lt, d * 0.45), ts, size=30)

@panel
def p_weeks(c, ts, lt, d, t, S):
    x0, x1, y = 260, 1660, 130
    line(c, x0, y, x1, y, WHITE, 5, 0.8)
    for k, wk in enumerate(range(3, 9)):
        xx = lerp(x0, x1, k / 5); line(c, xx, y - 18, xx, y + 18, WHITE, 4)
        T(c, f"WEEK {wk}", xx, y + 55, 28, ts, WHITE if 4 <= wk <= 7 else SOFT, 1, w=700, fam="Inter", maxw=240)
    rrect(c, lerp(x0, x1, 0.2), y - 14, lerp(x0, x1, 0.8) - lerp(x0, x1, 0.2), 28, 14, TERRA, 0.8 * vis(lt, 0.3))
    f = clamp(lt / max(d * 0.7, 0.1)); mk = lerp(0.2, 0.75, f)
    circle(c, lerp(x0, x1, mk), y, 20, YEL); circle(c, lerp(x0, x1, mk), y, 20, INK, 1, stroke=4)
    tl = clamp(f * 1.4)
    embryo(c, 900, 600, 230, t, tail=tl, glow=0.3)
    tx, ty = embryo_pt(900, 600, 230, tl)
    C(c, "ITS OWN SEGMENTS", 380, 420, vis(lt, d * 0.55), ts, size=30, dot=TERRA)
    C(c, "ITS OWN BIT OF SPINAL CORD", 1450, 880, vis(lt, d * 0.7), ts, size=30, dot=SKY)
    arrow(c, 450, 470, tx - 40, ty - 20, WHITE, 5, vis(lt, d * 0.55)); arrow(c, 1150, 860, tx + 30, ty + 40, WHITE, 5, vis(lt, d * 0.7))

@panel
def p_peak(c, ts, lt, d, t, S):
    embryo(c, 620, 560, 240, t, tail=1, somites=1, glow=0.2)
    v = counter(lt, 0.3, 1.6, 0, 36)
    T(c, f"{v}–37" if v >= 36 else str(v), 1360, 440, 190, ts, YEL, vis(lt, 0.2), maxw=700)
    T(c, "SOMITE PAIRS AT THE PEAK", 1360, 590, 40, ts, WHITE, vis(lt, 0.4), maxw=700)
    stamp(c, "STOPS GROWING", 1360, 820, prog(lt, d * 0.62, 0.4), 1.0 * (1.3 if ts > 1 else 1), TERRA, -6, 64)

@panel
def p_regress(c, ts, lt, d, t, S):
    k = ease(prog(lt, 0.3, d * 0.85))
    embryo(c, 960, 560, 300 if ts > 1 else 260, t, tail=lerp(1, 0.35, k), tip_fade=k, glow=0.2)
    rng = random.Random(5)
    for i in range(14):  # cells at the tip fading out
        ph = (lt * 0.5 + rng.random()) % 1
        ex_, ey_ = embryo_pt(960, 560, 300 if ts > 1 else 260, lerp(1, 0.35, k), 1.0)
        circle(c, ex_ + rng.uniform(-60, 60), ey_ + rng.uniform(-40, 40) - ph * 60, 9, PEACH, (1 - ph) * 0.7 * vis(lt, 0.4))
    C(c, "CELLS AT THE TIP DIE OFF ON SCHEDULE", 960, 70, vis(lt, 0.2), ts, size=30)
    C(c, "SHRINKS TIP-FIRST", 1500, 900, vis(lt, d * 0.45), ts, size=32, yellow=True)

@panel
def p_stump(c, ts, lt, d, t, S):
    embryo(c, 960, 560, 290 if ts > 1 else 250, t, tail=lerp(0.35, 0.1, ease(prog(lt, 0, d * 0.6))), tip_fade=1, glow=0.2)
    C(c, "≈ DAY 45: A SHORT, CURVED STUMP", 960, 70, vis(lt, 0.2), ts, size=32, yellow=True)
    C(c, "SOON, GONE FROM THE OUTSIDE", 960, 980, vis(lt, d * 0.55), ts, size=30)

@panel
def p_coccyx(c, ts, lt, d, t, S):
    coccyx_art(c, 960, 520, 380, glow=prog(lt, 0.8, 0.8) * (0.7 + 0.3 * math.sin(t * 3)))
    C(c, "YOUR TAILBONE (COCCYX)", 960, 70, vis(lt, 0.2), ts, size=34, yellow=True)
    C(c, "3–5 VERTEBRAE · USUALLY 4", 960, 1000, vis(lt, 1.0), ts, size=32, dot=TERRA)

@panel
def p_tripod(c, ts, lt, d, t, S):
    split = d * 0.45
    if lt < split + 0.4:
        q = 1 - prog(lt, split, 0.4)
        with Layer(c, q):
            coccyx_art(c, 960, 520, 360, glow=0.5)
            for k, (lab, x, y, tx, ty) in enumerate((("BIGGEST BUTTOCK MUSCLE", 1520, 260, 1060, 640), ("PELVIC FLOOR", 400, 860, 900, 680))):
                C(c, lab, x, y, vis(lt, 0.4 + k * 1.2), ts, size=30, dot=RED)
                line(c, x + (-160 if x > 960 else 160), y + 20, tx, ty, RED, 5, vis(lt, 0.4 + k * 1.2), dash=([14, 10], 0))
            C(c, "ANCHORS", 960, 70, vis(lt, 0.2), ts, size=34, yellow=True)
    if lt > split:
        q = prog(lt, split, 0.4)
        with Layer(c, q):
            chair(c, 760, 1000, 440)
            person(c, 790, 1000, 600, t, pose="sit", lean=-8)
            # tripod schematic (front view of the pelvis): 2 sitting bones + tailbone
            cx, cy = 1450, 600
            coccyx_art(c, cx, cy - 60, 200, a=0.6)
            pts = [(cx - 110, cy + 60), (cx + 110, cy + 60), (cx, cy + 8)]
            for i in range(3): line(c, *pts[i], *pts[(i + 1) % 3], YEL, 6, vis(lt, split + 0.6))
            for p_ in pts: circle(c, *p_, 18, YEL, vis(lt, split + 0.6))
            C(c, "ONE LEG OF A TRIPOD", 1450, 850, vis(lt, split + 0.8), ts, size=32, yellow=True)

@panel
def p_builtit(c, ts, lt, d, t, S):
    embryo(c, 620, 520, 200, t, tail=1, glow=0.5)
    arrow(c, 900, 520, 1100, 520, WHITE, 8, vis(lt, 0.4))
    coccyx_art(c, 1380, 470, 230, a=vis(lt, 0.6), glow=0.6)
    C(c, "BUILT IT. TOOK IT APART.", 960, 960, vis(lt, 0.8), ts, size=38, yellow=True)

def tl10_embryo(c, W, H, t, S):
    go(c, W, H, t, S, lsched(S, [("hooktail", 0, 0), ("blocks", 1, 0), ("ucl", 2, 0), ("weeks", 3, 0), ("peak", 4, 0), ("regress", 5, 0),
                                 ("stump", 6, 0), ("coccyx", 7, 0), ("tripod", 8, 0), ("builtit", 9, 0)]))

# jobs ------------------------------------------------------------------------
@panel
def p_lineup(c, ts, lt, d, t, S):
    cheetah(c, 420, 640, 130, t, gait=0, a=vis(lt, 0.1)); kangaroo(c, 1020, 640, 150, t, a=vis(lt, 0.4))
    horse(c, 1560, 640, 120, t, a=vis(lt, 0.7), swish=0.4)
    mouse(c, 700, 900, 60, a=vis(lt, 1.0), t=t); gecko(c, 1250, 880, 80, t, a=vis(lt, 1.2))
    C(c, "TAILS AT WORK", 960, 80, vis(lt, 0.2), ts, size=36, yellow=True)

@panel
def p_cheetah(c, ts, lt, d, t, S):
    for k in range(6):  # speed lines
        yy = 300 + k * 90; xx = (1900 - (lt * 1400 + k * 330) % 2100)
        line(c, xx, yy, xx + 260, yy, WHITE, 4, 0.25)
    cheetah(c, 900, 760, 230, t, gait=1.0, swing=28 * math.sin(t * 2.6), fur=1)
    C(c, "SWINGS ITS TAIL TO TURN AND BRAKE", 960, 80, vis(lt, 0.3), ts, size=30, yellow=True)
    C(c, "UNIVERSITY OF CAPE TOWN · WIND TUNNEL", 960, 990, vis(lt, d * 0.55), ts, size=28, dot=SKY)

@panel
def p_fur(c, ts, lt, d, t, S):
    for k, (x, furk, lab) in enumerate(((620, 0, "BARE TAIL"), (1300, 1, "FURRY TAIL"))):
        q = vis(lt, 0.2 + k * 0.8)
        if furk:
            rng = random.Random(2)
            for i in range(80):
                an = i / 80 * 6.28; r = 175 + rng.uniform(-15, 25)
                line(c, x + math.cos(an) * 85, 520 + math.sin(an) * 85, x + math.cos(an) * r, 520 + math.sin(an) * r, GOLD, 6, q * 0.85)
        circle(c, x, 520, 92, INK, q); circle(c, x, 520, 86, TERRA, q)
        T(c, lab, x, 790, 40, ts, WHITE, q, maxw=560)
    for k in range(5):  # airflow
        yy = 330 + k * 95; xx = (lt * 500 + k * 170) % 1900
        arrow(c, xx - 150, yy, xx, yy, SKY, 4, 0.35)
    C(c, "FUR ≈ DOUBLES THE AREA", 960, 80, vis(lt, 1.2), ts, size=34, yellow=True)
    C(c, "WORKS ON THE AIR, LIKE A RUDDER", 960, 960, vis(lt, d * 0.55), ts, size=30, dot=SKY)

@panel
def p_kangaroo(c, ts, lt, d, t, S):
    rect(c, 0, 880, 1920, 200, "#0a2a22", 0.8)
    kangaroo(c, 1000, 880, 260, t, glow=0.5 + 0.5 * math.sin(t * 3))
    C(c, "RED KANGAROO, GRAZING", 960, 80, vis(lt, 0.2), ts, size=34)
    C(c, "TAIL = FIFTH LEG", 520, 960, vis(lt, 1.0), ts, size=34, yellow=True)

@panel
def p_force(c, ts, lt, d, t, S):
    rrect(c, 300, 860, 1000, 40, 10, "#9fb0b0", 0.9); T(c, "FORCE PLATE", 800, 940, 28, ts, SOFT, 1, w=700, fam="Inter", maxw=400)
    kangaroo(c, 820, 860, 200, t)
    for (x, lab) in ((480, "TAIL"), (800, "LEGS"), (980, "ARMS")):
        arrow(c, x, 860, x, 860 - 160 * eout(prog(lt, 0.5, 0.8)), YEL, 7, vis(lt, 0.5))
    bx = 1430; base = 820
    hh = 380 * eout(prog(lt, d * 0.35, 1.0))
    for k, (lab, colr) in enumerate((("TAIL", TERRA), ("FRONT + BACK\nLEGS", BROWN))):
        xx = bx + k * 220
        rrect(c, xx - 70, base - hh, 140, hh, 12, colr, vis(lt, d * 0.35))
        for j, ln in enumerate(lab.split("\n")): T(c, ln, xx, base + 40 + j * 36, 28, ts, WHITE, vis(lt, d * 0.35), maxw=240)
    C(c, "THE SAME PUSH", 1540, 330, vis(lt, d * 0.55), ts, size=32, yellow=True)
    C(c, "5 KANGAROOS · 2014", 960, 80, vis(lt, 0.2), ts, size=32)

@panel
def p_monkey(c, ts, lt, d, t, S):
    branch(c, 200, 1300, 170)
    spider_monkey(c, 760, 180, 240, t, sway=1, reach=0.5 + 0.5 * math.sin(t))
    q = vis(lt, d * 0.45)
    cx, cy, r = 1480, 520, 230
    circle(c, cx, cy, r + 8, INK, q); circle(c, cx, cy, r, "#7a5a48", q)
    c.save(); c.clipPath(blobpath(cx, cy, r), doAntiAlias=True)
    for k in range(9):
        p = skia.Path(); yy = cy - r + 60 + k * 45
        p.moveTo(cx - r, yy); p.quadTo(cx, yy - 40, cx + r, yy); c.drawPath(p, paint("#3a2418", q, stroke=8))
    c.restore()
    line(c, 860, 230, cx - r * 0.7, cy - r * 0.7, WHITE, 4, q, dash=([12, 10], 0))
    C(c, "LONGER THAN ITS BODY", 760, 1000, vis(lt, 0.6), ts, size=30, yellow=True)
    C(c, "RIDGES, LIKE A FINGERPRINT", 1480, 830, q, ts, size=30, dot=TERRA)

@panel
def p_hands(c, ts, lt, d, t, S):
    branch(c, 300, 1500, 170)
    spider_monkey(c, 960, 180, 260, t, sway=0.6, reach=1.0)
    for (x, y) in ((1300, 720), (1380, 640), (1260, 600)): circle(c, x, y, 34, "#ff9f43", vis(lt, 0.3)); circle(c, x, y, 34, INK, vis(lt, 0.3), stroke=4)
    C(c, "HOLDS ITS ENTIRE WEIGHT", 960, 1000, vis(lt, 0.3), ts, size=32, yellow=True)

def tl10_jobs(c, W, H, t, S):
    go(c, W, H, t, S, lsched(S, [("lineup", 0, 0), ("cheetah", 1, 0), ("fur", 2, 0), ("kangaroo", 3, 0), ("force", 4, 0), ("monkey", 5, 0), ("hands", 6, 0)]))

# talk ------------------------------------------------------------------------
@panel
def p_dogs(c, ts, lt, d, t, S):
    for i in range(30):
        x = 330 + (i % 10) * 140; y = 400 + (i // 10) * 200
        dog_back(c, x, y + 80, 55, t + i * 0.3, a=vis(lt, 0.1 + i * 0.03), wag=0.6)
    C(c, "30 PET DOGS · ITALY · 2007", 960, 90, vis(lt, 0.2), ts, size=34, yellow=True)

@panel
def p_wag(c, ts, lt, d, t, S):
    sw = d * 0.48; right = lt < sw
    dog_back(c, 960, 960, 230, t, bias=1 if right else -1)
    if right:
        person(c, 960, 400, 240, t, a=vis(lt, 0.2), arms=(-0.5, 0))
        C(c, "SEES A PERSON → WAG LEANS RIGHT", 960, 70, vis(lt, 0.3), ts, size=30, yellow=True)
    else:
        q = vis(lt, sw)
        with Layer(c, q):
            dog_side(c, 1000, 470, 170, t, face=-1, wag=0.0)
        C(c, "BIG, UNFAMILIAR DOG → LEANS LEFT", 960, 70, q, ts, size=30, dot=RED)
    T(c, "DOG'S LEFT", 560, 960, 30, ts, SOFT, 1, w=700, fam="Inter", maxw=300); T(c, "DOG'S RIGHT", 1360, 960, 30, ts, SOFT, 1, w=700, fam="Inter", maxw=300)

@panel
def p_horse(c, ts, lt, d, t, S):
    horse(c, 900, 900, 260, t, swish=1)
    for k, lab in enumerate(("HORSES", "ZEBRAS", "GIRAFFES", "ELEPHANTS")):
        C(c, lab, 1620, 300 + k * 110, vis(lt, 0.6 + k * 0.5), ts, size=28, dot=TERRA)
    C(c, "GEORGIA TECH · 2018", 960, 80, vis(lt, 0.2), ts, size=32, yellow=True)

@panel
def p_breeze(c, ts, lt, d, t, S):
    c.save(); c.translate(380, 0); c.scale(-1, 1); c.translate(-380, 0)
    horse(c, 380, 980, 300, t, swish=1)
    c.restore()
    for k in range(6):  # breeze
        yy = 360 + k * 80; ph = (lt * 0.8 + k * 0.17) % 1
        p = skia.Path(); x0 = 640 + ph * 500
        p.moveTo(x0, yy); p.quadTo(x0 + 120, yy - 30, x0 + 240, yy)
        c.drawPath(p, paint(SKY, 0.6 * (1 - ph), stroke=6))
    rng = random.Random(9)
    for i in range(12):  # mosquitoes approach, half veer away
        ph = (lt * 0.25 + rng.random()) % 1; y0 = rng.uniform(300, 800)
        x = lerp(1800, 760, ph); y = y0
        if i % 2 == 0 and ph > 0.55: x = lerp(1800, 760, 0.55) + (ph - 0.55) * 900; y = y0 - (ph - 0.55) * 900
        circle(c, x, y, 9, "#e6e6e6", 0.9); line(c, x - 14, y - 10, x + 14, y - 10, "#e6e6e6", 3, 0.6)
    C(c, "A SWISH PUSHES A LITTLE BREEZE", 960, 80, vis(lt, 0.2), ts, size=30)
    C(c, "ROBOT TAIL: ≈ HALF THE MOSQUITOES TURNED AWAY", 1100, 980, vis(lt, d * 0.4), ts, size=26, yellow=True)

@panel
def p_gecko(c, ts, lt, d, t, S):
    gecko(c, 1080, 560, 330, t, fat=1)
    C(c, "FAT STORE", 560, 380, vis(lt, 0.6), ts, size=32, dot=TERRA)
    arrow(c, 600, 420, 650, 520, WHITE, 5, vis(lt, 0.6))
    C(c, "LEOPARD GECKO", 960, 80, vis(lt, 0.2), ts, size=34)
    C(c, "STORES FAT IN ITS TAIL", 960, 960, vis(lt, 0.8), ts, size=32, yellow=True)

@panel
def p_drop(c, ts, lt, d, t, S):
    off = ease(prog(lt, 1.0, 0.6)); run = ease(prog(lt, 1.4, d * 0.6))
    gecko(c, 760, 560, 220, t, fat=0.2, tail_off=off, wriggle=off, run=run)
    if off < 0.5:
        line(c, 760 - 220 * 0.75, 470, 760 - 220 * 0.75, 650, YEL, 5, 0.9 * (1 - off * 2), dash=([12, 8], 0))
    C(c, "BREAKS ALONG BUILT-IN WEAK LINES", 960, 80, vis(lt, 0.3), ts, size=30)
    clock(c, 330, 880, 70, clamp(lt / max(d, 1)) * 0.5, vis(lt, d * 0.4))
    C(c, "WRIGGLES FOR UP TO 30 MIN", 900, 960, vis(lt, d * 0.4), ts, size=30, yellow=True)

@panel
def p_toolkit(c, ts, lt, d, t, S):
    labs = ["BALANCE POLE", "FIFTH LEG", "THIRD HAND", "MOOD FLAG", "FLY SWATTER", "LUNCH BOX"]
    per = d * 0.85 / 6
    for k, lab in enumerate(labs):
        x = 420 + (k % 3) * 540; y = 360 + (k // 3) * 340
        q = vis(lt, 0.1 + k * per)
        pts = tail_pts((x - 120, y - 40), 220, -1, droop=[-0.2, 0.6, -0.9, -1.0, 0.2, 0.3][k], swing=10 * math.sin(t * 2 + k), curl=0.6)
        draw_tail(c, pts, 26 if k != 5 else 44, 10, q, TERRA, 3)
        C(c, lab, x, y + 110, q, ts, size=30, yellow=(k % 2 == 0))

@panel
def p_why(c, ts, lt, d, t, S):
    person(c, 760, 1000, 620, t, tail=0.9 * (1 - ease(prog(lt, 0.3, 1.5))), droop=0.2)
    T(c, "WHY?", 1350, 520, 220, ts, YEL, vis(lt, 0.4))

def tl10_talk(c, W, H, t, S):
    go(c, W, H, t, S, lsched(S, [("dogs", 0, 0), ("wag", 1, 0), ("horse", 2, 0), ("breeze", 3, 0), ("gecko", 4, 0), ("drop", 5, 0), ("toolkit", 6, 0), ("why", 7, 0)]))

# gene -------------------------------------------------------------------------
@panel
def p_paper(c, ts, lt, d, t, S):
    q = eout(prog(lt, 0.0, 0.8)); x0, y0 = 480, 140 + (1 - q) * 120
    rrect(c, x0, y0, 960, 680, 24, "#f4efe4", 0.97 * q); rrect(c, x0, y0, 960, 680, 24, INK, q, stroke=5)
    T(c, "NATURE · 28 FEBRUARY 2024", 960, y0 + 70, 32, ts, INK, q, w=800, fam="Inter", stroke=0, maxw=800)
    for k, ln in enumerate(("On the genetic basis of", "tail-loss evolution", "in humans and apes")):
        T(c, ln, 960, y0 + 160 + k * 56, 46, ts, INK, q, w=800, stroke=0, maxw=820)
    for k in range(4): rrect(c, x0 + 70, y0 + 370 + k * 34, 460 + (k % 2) * 80, 12, 6, "#c9c7bf", q)
    dna_helix(c, x0 + 620, x0 + 900, y0 + 420, 40, t, a=q)
    C(c, "NYU", x0 + 200, y0 + 590, vis(lt, 0.8), ts, size=32, dot=LILAC)
    C(c, "BO XIA · ITAI YANAI + COLLEAGUES", 960, 960, vis(lt, d * 0.45), ts, size=30, yellow=True)

def ape_icon(c, x, y, h, t, a=1.0, tail=0.0, kind="ape"):
    if kind == "human": person(c, x, y, h, t, tail=tail, a=a)
    else: person(c, x, y, h * 0.85, t, tail=tail, ape=True, lean=12, col=BROWN if kind == "ape" else "#c9a27e", a=a, arms=(0.1, 0.1), droop=-0.2)

@panel
def p_compare(c, ts, lt, d, t, S):
    for k, (kind, x) in enumerate((("human", 260), ("ape", 470), ("ape", 680))):
        ape_icon(c, x, 640, 330, t, vis(lt, 0.2 + k * 0.2), 0, kind)
    T(c, "HUMANS + APES: NO TAIL", 470, 720, 34, ts, WHITE, vis(lt, 0.5), maxw=700)
    for k, x in enumerate((1240, 1470, 1700)):
        monkey_side(c, x - 20, 640, 120, t + k, a=vis(lt, 0.9 + k * 0.2))
    T(c, "MONKEYS: TAIL", 1470, 720, 34, ts, TERRA, vis(lt, 1.2), maxw=700)
    q = vis(lt, d * 0.4)
    for i in range(140):
        x = 380 + (i % 28) * 42; y = 820 + (i // 28) * 42
        rrect(c, x, y, 32, 32, 6, YEL if i == 77 else SKY, q * (1 if i == 77 else 0.45))
    C(c, "140 TAIL GENES COMPARED", 960, 80, q, ts, size=32, yellow=True)

@panel
def p_tbxt(c, ts, lt, d, t, S):
    T(c, "TBXT", 960, 160, 90, ts, SKY, vis(lt, 0.1))
    C(c, "HELPS BUILD THE TAIL", 960, 270, vis(lt, 0.5), ts, size=30)
    gene_bar(c, 260, 600, 1400, a=vis(lt, 0.2), alu=prog(lt, d * 0.3, 0.9), ts=ts)
    C(c, "APES + HUMANS: YES", 640, 920, vis(lt, d * 0.5), ts, size=30, dot=MINT)
    C(c, "MONKEYS: NO", 1300, 920, vis(lt, d * 0.6), ts, size=30, dot=RED)

@panel
def p_jump(c, ts, lt, d, t, S):
    dna_helix(c, 160, 1760, 560, 70, t * 0.4)
    # copy-paste: a lilac block lifts from the left and lands to the right
    f = prog(lt, 0.6, 2.2); x = lerp(520, 1380, ease(f)); y = 560 - math.sin(f * math.pi) * 330
    rrect(c, 460, 525, 120, 70, 14, LILAC, 0.95); T(c, "Alu", 520, 560, 30, ts, INK, 1, stroke=0, maxw=110)
    if f > 0:
        rrect(c, x - 60, y - 35, 120, 70, 14, LILAC, 0.95); T(c, "Alu", x, y, 30, ts, INK, 1, stroke=0, maxw=110)
    C(c, "JUMPING GENES: COPY + PASTE", 960, 90, vis(lt, 0.2), ts, size=32, yellow=True)
    C(c, "THIS ONE: AN Alu ELEMENT", 960, 960, vis(lt, d * 0.4), ts, size=30, dot=LILAC)

@panel
def p_intron(c, ts, lt, d, t, S):
    gene_bar(c, 260, 520, 1400, alu=1, ts=ts)
    q = vis(lt, 0.4)
    xa = 260 + 1400 * 6.5 / 8 - 1400 / 8 * 0.21; xb = 260 + 1400 * 6.5 / 8 + 1400 / 8 * 0.21 - 1400 / 8 * 0.0
    rrect(c, 260 + 1400 * 6.5 / 8 - 1400 / 8 * 0.29, 480, 1400 / 8 * 0.58, 80, 16, YEL, q * 0.35)
    arrow(c, 960, 160, 260 + 1400 * 6 / 8, 400, WHITE, 5, q)
    C(c, "LANDED BETWEEN THE INSTRUCTIONS", 960, 120, q, ts, size=30, yellow=True)
    C(c, "PROTEIN INSTRUCTIONS", 960, 820, vis(lt, 0.9), ts, size=28, dot=SKY)

@panel
def p_hairpin(c, ts, lt, d, t, S):
    k = ease(prog(lt, d * 0.3, 1.6))
    if k < 0.02:
        gene_bar(c, 260, 520, 1400, alu=1, alu_old=vis(lt, 0.3), ts=ts)
    else:
        # the RNA folds: exons 5-7 region pulls down into a hairpin; exon 6 sits in the loop and is skipped
        x0, w = 260, 1400; ex = [x0 + w * (i + 0.5) / 8 for i in range(8)]
        y0 = 420
        pts = []
        for i in range(8):
            if i == 5: continue
            pts.append(ex[i])
        line(c, x0, y0, ex[4], y0, SKY, 8); line(c, ex[6], y0, x0 + w, y0, SKY, 8)
        # loop
        lx = (ex[4] + ex[6]) / 2; depth = 380 * k
        p = skia.Path(); p.moveTo(ex[4], y0); p.cubicTo(ex[4] + 40, y0 + depth * 0.7, lx - 160, y0 + depth, lx, y0 + depth)
        p.cubicTo(lx + 160, y0 + depth, ex[6] - 40, y0 + depth * 0.7, ex[6], y0)
        c.drawPath(p, paint(SKY, 1, stroke=8))
        for i in range(8):
            if i == 5:
                xx, yy = lx, y0 + depth
            else:
                xx, yy = ex[i], y0
            ew = w / 8 * 0.42
            rrect(c, xx - ew / 2, yy - 35, ew, 70, 12, INK); rrect(c, xx - ew / 2 + 4, yy - 31, ew - 8, 62, 10, GREY if i == 5 else SKY)
            T(c, str(i + 1), xx, yy, 30, ts, INK, 1, stroke=0, maxw=80)
        for sgn, colr, lab in ((-1, "#9ad7c0", "OLD Alu"), (1, LILAC, "NEW Alu")):
            bx = lx + sgn * 70 * (1 - 0.35 * k); by = y0 + depth * 0.55
            bx = lx + sgn * 110 * (1 - 0.3 * k)
            rrect(c, bx - 95, by - 32, 190, 64, 14, INK); rrect(c, bx - 91, by - 28, 182, 56, 12, colr)
            T(c, lab, bx, by, 26, ts, INK, 1, stroke=0, maxw=170)
        xmark(c, lx + 110, y0 + depth + 10, 34, prog(lt, d * 0.65, 0.4))
    C(c, "AN OLDER Alu, FACING THE OTHER WAY", 960, 90, vis(lt, 0.3), ts, size=30)
    C(c, "THEY PAIR UP: A HAIRPIN. ONE CHUNK SKIPPED", 960, 1000, vis(lt, d * 0.55), ts, size=28, yellow=True)

@panel
def p_isoform(c, ts, lt, d, t, S):
    for row, (skip, lab, y) in enumerate(((False, "NORMAL MESSAGE", 380), (True, "SHORTER VERSION", 700))):
        q = vis(lt, 0.2 + row * 0.9)
        xs = [i for i in range(8) if not (skip and i == 5)]
        x0 = 960 - len(xs) * 75
        for j, i in enumerate(xs):
            rrect(c, x0 + j * 150, y - 40, 140, 80, 14, INK, q); rrect(c, x0 + j * 150 + 4, y - 36, 132, 72, 12, SKY if not skip else LILAC, q)
            T(c, str(i + 1), x0 + j * 150 + 70, y, 32, ts, INK, q, stroke=0, maxw=80)
        C(c, lab, 960, y - 110, q, ts, size=30, yellow=skip)
    C(c, "MADE SIDE BY SIDE", 960, 960, vis(lt, 1.6), ts, size=28)

def tl10_gene(c, W, H, t, S):
    go(c, W, H, t, S, lsched(S, [("paper", 0, 0), ("compare", 1, 0), ("tbxt", 2, 0), ("jump", 3, 0), ("intron", 3, 0.55), ("hairpin", 4, 0), ("isoform", 5, 0)]))

# mice -----------------------------------------------------------------------------
@panel
def p_lab(c, ts, lt, d, t, S):
    # CTA plays during this panel: keep everything above y≈760 (button sits at 0.82H)
    circle(c, 960, 460, 300, SKY, 0.08, blur=60)
    mouse(c, 980, 620, 210, t=t)
    dna_helix(c, 560, 1360, 220, 34, t, a=0.8)
    C(c, "THE MOUSE TEST", 960, 80, vis(lt, 0.2), ts, size=32, yellow=True)

@panel
def p_engineer(c, ts, lt, d, t, S):
    mouse(c, 620, 700, 220, t=t, tail=lerp(1, 0.4, ease(prog(lt, 1.2, 1.5))))
    gene_bar(c, 1000, 450, 760, a=vis(lt, 0.2), ts=ts, labels=False)
    C(c, "+ THE SHORTER VERSION", 1380, 620, vis(lt, 0.6), ts, size=30, dot=LILAC)
    C(c, "ENGINEERED MICE", 960, 80, vis(lt, 0.2), ts, size=32)

@panel
def p_grid(c, ts, lt, d, t, S):
    rng = random.Random(21); hit = set(rng.sample(range(63), 21))
    for i in range(63):
        x = 150 + (i % 9) * 115; y = 260 + (i // 9) * 105
        q = vis(lt, 0.1 + i * 0.015)
        aff = i in hit and lt > 1.6
        k = (i * 7) % 3
        mouse(c, x, y, 36, a=q, tail=([0.0, 0.35, 0.8][k] if aff else 1.0), kink=(1.0 if aff and k == 2 else 0.0), t=t * 0.5)
        if aff: circle(c, x - 10, y - 18, 46, YEL, 0.85 * q, stroke=4)
    v = counter(lt, 1.6, 1.4, 0, 21)
    T(c, f"{v} / 63", 1500, 380, 120, ts, YEL, vis(lt, 1.6), maxw=600)
    T(c, "NO, SHORT OR KINKED TAILS", 1500, 500, 32, ts, WHITE, vis(lt, 1.8), maxw=600)
    q2 = vis(lt, d * 0.55)
    T(c, "0 / 35", 1500, 720, 100, ts, MINT, q2, maxw=600)
    T(c, "ORDINARY LITTERMATES", 1500, 820, 32, ts, WHITE, q2, maxw=600)
    C(c, "MICE WITH ONE COPY OF THE CHANGE", 650, 80, vis(lt, 0.2), ts, size=28)

@panel
def p_tree(c, ts, lt, d, t, S):
    rx, ry = 260, 560; sx, sy = 760, 560
    line(c, rx, ry, sx, sy, IVORY, 10, vis(lt, 0.1))
    q1 = vis(lt, 0.4); q2 = vis(lt, 0.8)
    p = skia.Path(); p.moveTo(sx, sy); p.cubicTo(sx + 200, sy, sx + 250, 300, 1300, 300); c.drawPath(p, paint(IVORY, q1, stroke=10))
    p = skia.Path(); p.moveTo(sx, sy); p.cubicTo(sx + 200, sy, sx + 250, 820, 1300, 820); c.drawPath(p, paint(IVORY, q2, stroke=10))
    monkey_side(c, 1480, 380, 110, t, a=q1)
    T(c, "OLD WORLD MONKEYS", 1650, 210, 30, ts, TERRA, q1, maxw=500)
    ape_icon(c, 1430, 900, 220, t, q2, 0, "ape"); ape_icon(c, 1600, 900, 220, t, q2, 0, "human")
    T(c, "APES + HUMANS", 1650, 950, 30, ts, WHITE, q2, maxw=500)
    q3 = vis(lt, 1.6)
    circle(c, 1000, 700, 34, LILAC, q3); circle(c, 1000, 700, 34, INK, q3, stroke=5)
    C(c, "JUMPING GENE LANDS", 1000, 610, q3, ts, size=28, dot=LILAC)
    C(c, "≈ 25 MILLION YEARS AGO", 520, 470, vis(lt, 0.3), ts, size=32, yellow=True)

@panel
def p_known(c, ts, lt, d, t, S):
    for k, (head, items, x, colr, icon) in enumerate((("CONFIRMED", ["THE INSERTION IS IN OUR DNA", "IT SHORTENS MOUSE TAILS"], 520, MINT, "check"),
                                                    ("NOT SETTLED", ["THE WHOLE STORY?", "OTHER GENES PROBABLY HELPED"], 1400, YEL, "q"))):
        q = vis(lt, 0.2 + k * (d * 0.45))
        rrect(c, x - 400, 220, 800, 640, 28, CHIPBG, 0.9 * q); rrect(c, x - 400, 220, 800, 640, 28, colr, q, stroke=5)
        T(c, head, x, 310, 54, ts, colr, q, maxw=700)
        for j, it in enumerate(items):
            qq = vis(lt, 0.6 + k * (d * 0.45) + j * 0.7)
            if icon == "check": check(c, x - 330, 470 + j * 170, 30, qq)
            else: T(c, "?", x - 330, 470 + j * 170, 70, ts, YEL, qq, maxw=80)
            T(c, it, x + 30, 470 + j * 170, 34, ts, WHITE, qq, w=800, maxw=620)

@panel
def p_ground(c, ts, lt, d, t, S):
    branch(c, 120, 820, 260)
    person(c, 470, 640, 330, t, tail=1.0, ape=True, lean=10, col=BROWN, tail_up=0.0, arms=(-1, -1), a=vis(lt, 0.1))
    rect(c, 1000, 900, 920, 180, "#0a2a22", 0.8)
    ape_icon(c, 1420, 900, 420, t, vis(lt, 0.8), 0, "ape")
    arrow(c, 860, 600, 1120, 700, WHITE, 6, vis(lt, 0.6))
    C(c, "ONE IDEA: BETTER FOR LIFE ON THE GROUND", 960, 80, vis(lt, 0.4), ts, size=28, yellow=True)
    C(c, "STILL DEBATED", 1420, 990, vis(lt, d * 0.5), ts, size=30)

def tl10_mice(c, W, H, t, S):
    go(c, W, H, t, S, lsched(S, [("lab", 0, 0), ("engineer", 1, 0), ("grid", 2, 0), ("tree", 3, 0), ("known", 4, 0), ("ground", 5, 0)]))

def blobpath(x, y, r, n=48):
    pts = [(x + math.cos(k / n * 6.2832) * r, y + math.sin(k / n * 6.2832) * r) for k in range(n)]
    return poly(pts)

# your tail ------------------------------------------------------------------------
@panel
def p_undo(c, ts, lt, d, t, S):
    k = ease(prog(lt, 0.5, 1.4))
    gene_bar(c, 260, 600, 1400, alu=1 - k, ts=ts)
    C(c, "UNDO", 960, 200, vis(lt, 0.2), ts, size=40, yellow=True)
    stamp(c, "PURE WHAT-IF", 960, 900, prog(lt, 1.2, 0.4), 1.0 * (1.3 if ts > 1 else 1), TERRA, -6, 70)

@panel
def p_grow(c, ts, lt, d, t, S):
    k = eout(prog(lt, 0.5, 2.5))
    person(c, 1000, 1020, 760, t, tail=k, swing=6 * math.sin(t * 2), droop=0.1, tglow=0.4)
    q = vis(lt, d * 0.4)
    line(c, 1180, 1020, 1180, 640, YEL, 5, q); line(c, 1160, 640, 1200, 640, YEL, 5, q); line(c, 1160, 1020, 1200, 1020, YEL, 5, q)
    C(c, "≈ AS LONG AS YOUR LEG", 1520, 820, q, ts, size=30, yellow=True)
    C(c, "STRONG ENOUGH TO MOVE ON ITS OWN", 960, 80, vis(lt, d * 0.6), ts, size=30)

@panel
def p_lean(c, ts, lt, d, t, S):
    k = ease(prog(lt, 0.3, 1.2))
    person(c, 900, 1000, 720, t, tail=1.0, lean=28 * k, arms=(0.9 * k, 0.6 * k), droop=lerp(0.1, -0.3, k), swing=-25 * k)
    circle(c, 1350, 820, 40, "#ff9f43", vis(lt, 0.2))
    arrow(c, 600, 560, 420, 560, YEL, 7, vis(lt, 1.2)); arrow(c, 1150, 560, 1330, 560, YEL, 7, vis(lt, 1.2))
    C(c, "A COUNTERWEIGHT", 960, 80, vis(lt, 0.3), ts, size=34, yellow=True)

@panel
def p_sprint(c, ts, lt, d, t, S):
    oval(c, 960, 640, 820, 300, "#c2573a", 0.9, stroke=150)
    for k in range(3): oval(c, 960, 640, 820 - 75 + k * 75, 300 - 75 + k * 75, WHITE, 0.45, stroke=3)
    oval(c, 960, 640, 640, 150, "#1f5a3a", 0.9)
    with Layer(c, 0.45): cheetah(c, 1250, 600, 80, t, gait=1, swing=30 * math.sin(t * 2.6))
    person(c, 960, 1000, 520, t, pose="run", lean=-12, tail=1.0, swing=30 * math.sin(t * 3), arms=(0.8, -0.2))
    C(c, "WHIP THE TAIL ON THE BEND", 960, 80, vis(lt, 0.3), ts, size=32, yellow=True)

@panel
def p_beam(c, ts, lt, d, t, S):
    rrect(c, 360, 860, 1200, 40, 12, "#d8c29a"); rect(c, 520, 900, 30, 180, "#8a7a5a"); rect(c, 1370, 900, 30, 180, "#8a7a5a")
    person(c, 960, 860, 560, t, tail=1.0, arms=(-0.4, -0.4), swing=22 * math.sin(t * 1.8), droop=-0.2, lean=4 * math.sin(t * 1.8 + 1))
    C(c, "A BUILT-IN BALANCE POLE", 960, 80, vis(lt, 0.3), ts, size=32, yellow=True)

@panel
def p_hang(c, ts, lt, d, t, S):
    split = d * 0.42
    if lt < split + 0.4:
        with Layer(c, 1 - prog(lt, split, 0.4)):
            line(c, 520, 220, 1400, 220, IVORY_D, 26)
            person(c, 900, 920, 560, t, tail=1.25, tail_up=1.0, arms=(0.9, 0.5))
            circle(c, 870, 222, 22, TERRA, 1, stroke=14)
            C(c, "HANG BY THE TAIL, BOTH HANDS FREE", 960, 1000, vis(lt, 0.3), ts, size=28, yellow=True)
    if lt > split:
        q = prog(lt, split, 0.4)
        with Layer(c, q):
            person(c, 820, 1000, 620, t, tail=1.0, swing=-20, droop=-0.2)
            bx = lerp(1500, 640, ease(prog(lt, split + 0.2, 0.8))); by = 760
            circle(c, bx, by, 48, WHITE); circle(c, bx, by, 48, INK, 1, stroke=5)
            for k in range(5): line(c, bx - 30 + k * 15, by - 40, bx - 30 + k * 15, by + 40, INK, 2, 0.4)
            C(c, "TAIL BALL?", 1400, 360, vis(lt, split + 1.0), ts, size=44, yellow=True)
            T(c, "!", 1560, 520, 160, ts, RED, vis(lt, split + 1.0))

def tl10_you(c, W, H, t, S):
    go(c, W, H, t, S, lsched(S, [("undo", 0, 0), ("grow", 1, 0), ("lean", 2, 0), ("sprint", 3, 0), ("beam", 3, 0.6), ("hang", 4, 0)]))

# everyday life ----------------------------------------------------------------------
@panel
def p_squash(c, ts, lt, d, t, S):
    k = ease(prog(lt, 0.6, 1.0))
    chair(c, 860, 1000, 460)
    person(c, 890, lerp(980, 1000, k), 620, t, pose="sit", tail=1.0, droop=lerp(-0.2, 0.9, k), swing=lerp(0, -40, k))
    for j in range(4):
        an = j * 1.6 + t; circle(c, 560 + math.cos(an) * 60, 820 + math.sin(an) * 40, 8, RED, 0.8 * k)
    C(c, "SQUASHED", 1450, 600, vis(lt, 1.4), ts, size=40, dot=RED)
    C(c, "YOUR TAILBONE TAKES A LITTLE WEIGHT", 960, 80, vis(lt, 0.2), ts, size=28)

@panel
def p_slot(c, ts, lt, d, t, S):
    k = ease(prog(lt, 0.2, 0.8))
    chair(c, 860, 1000, 460, slot=k)
    person(c, 890, 1000, 620, t, pose="sit", tail=1.0, droop=lerp(0.4, 0.75, k), swing=lerp(-30, -10, k))
    C(c, "CHAIRS WITH A TAIL SLOT", 960, 80, vis(lt, 0.3), ts, size=34, yellow=True)

@panel
def p_seats(c, ts, lt, d, t, S):
    for k, (kind, lab, x) in enumerate((("car", "CAR SEATS", 480), ("cinema", "CINEMA SEATS", 960), ("plane", "AIRPLANE SEATS", 1440))):
        q = vis(lt, 0.2 + k * 0.6)
        seat(c, x, 720, 300, kind, slot=prog(lt, 0.5 + k * 0.6, 0.6), a=q)
        T(c, lab, x, 860, 36, ts, WHITE, q, maxw=440)

@panel
def p_trousers(c, ts, lt, d, t, S):
    x, y = 960, 300
    p = poly([(x - 260, y), (x + 260, y), (x + 300, y + 620), (x + 60, y + 620), (x, y + 220), (x - 60, y + 620), (x - 300, y + 620)])
    c.drawPath(p, paint(INK, 1, stroke=12)); c.drawPath(p, paint("#3f6f8a"))
    rect(c, x - 260, y, 520, 50, "#2f5a72")
    k = ease(prog(lt, 0.4, 0.6))
    oval(c, x, y + 140, 50 * k, 40 * k, INK)
    line(c, x, y + 140, x - 40, y + 140 + 420 * prog(lt, 0.9, 1.0), TERRA, 46, 1)
    q = vis(lt, d * 0.45)
    rrect(c, 1340, 300, 60, 520, 10, YEL, q)
    for k2 in range(12): line(c, 1340, 320 + k2 * 42, 1370, 320 + k2 * 42, INK, 3, q)
    C(c, "ONE MORE MEASUREMENT", 1370, 900, q, ts, size=30, yellow=True)
    C(c, "+ TAIL HOLE", 600, 450, vis(lt, 0.6), ts, size=32, dot=TERRA)

@panel
def p_wag2(c, ts, lt, d, t, S):
    person(c, 700, 1000, 640, t, tail=1.0, droop=-0.5, swing=30 * math.sin(t * 9))
    dog_back(c, 1400, 1000, 180, t, wag=1)
    C(c, "CAN'T HIDE A WAG", 960, 80, vis(lt, 0.3), ts, size=36, yellow=True)

@panel
def p_mood(c, ts, lt, d, t, S):
    person(c, 560, 1000, 560, t, tail=1.0, droop=-1.0, swing=8 * math.sin(t * 6), a=vis(lt, 0.1))
    q = vis(lt, 0.5)
    for k in range(3):
        hx, hy = 760 + k * 40, 380 - ((lt * 60 + k * 50) % 160)
        p = skia.Path(); s_ = 26
        p.moveTo(hx, hy + s_ * 0.9); p.cubicTo(hx - s_ * 1.4, hy - s_ * 0.2, hx - s_ * 0.6, hy - s_ * 1.2, hx, hy - s_ * 0.4)
        p.cubicTo(hx + s_ * 0.6, hy - s_ * 1.2, hx + s_ * 1.4, hy - s_ * 0.2, hx, hy + s_ * 0.9); c.drawPath(p, paint("#ff6b8a", q))
    C(c, "PERKS UP", 560, 1000, q, ts, size=30, dot=MINT)
    q2 = vis(lt, d * 0.45)
    rect(c, 1250, 720, 520, 26, "#7a5a40", q2); rect(c, 1270, 746, 20, 254, "#7a5a40", q2); rect(c, 1730, 746, 20, 254, "#7a5a40", q2)
    person(c, 1400, 1000, 560, t, tail=1.0, droop=1.0, a=q2, pose="sit")
    C(c, "DROOPS IN THE INTERVIEW", 1450, 300, q2, ts, size=28, dot=RED)

@panel
def p_poker(c, ts, lt, d, t, S):
    split = d * 0.45
    if lt < split + 0.4:
        with Layer(c, 1 - prog(lt, split, 0.4)):
            oval(c, 1250, 760, 520, 120, "#1f6b4a"); oval(c, 1250, 760, 520, 120, INK, 1, stroke=8)
            for k in range(3):
                c.save(); c.translate(1150 + k * 90, 740); c.rotate(-10 + k * 10)
                rrect(c, -36, -52, 72, 104, 10, WHITE); rrect(c, -36, -52, 72, 104, 10, INK, 1, stroke=4); c.restore()
            chair(c, 560, 1000, 420)
            person(c, 590, 1000, 580, t, pose="sit", tail=1.0, droop=1.0, swing=-50, arms=(0.9, 0.7))
            C(c, "SIT ON IT", 560, 300, vis(lt, 0.4), ts, size=36, yellow=True)
    if lt > split:
        with Layer(c, prog(lt, split, 0.4)):
            person(c, 960, 1000, 680, t, tail=1.0, droop=0.0)
            C(c, "KEEP A STILL TAIL", 960, 80, vis(lt, split + 0.3), ts, size=36, yellow=True)
            C(c, "LIKE A STRAIGHT FACE", 960, 1000, vis(lt, split + 1.0), ts, size=30)

def tl10_life(c, W, H, t, S):
    go(c, W, H, t, S, lsched(S, [("squash", 0, 0), ("slot", 1, 0), ("seats", 1, 0.5), ("trousers", 2, 0), ("wag2", 3, 0), ("mood", 4, 0), ("poker", 5, 0)]))

# evolution ----------------------------------------------------------------------------
@panel
def p_clock(c, ts, lt, d, t, S):
    clock(c, 560, 540, 240, clamp(lt / max(d, 1)) * 0.95, vis(lt, 0.1))
    T(c, "25 MILLION YEARS", 560, 880, 52, ts, YEL, vis(lt, 0.4), maxw=760)
    person(c, 1350, 900, 520, t, tail=1.1, ape=True, lean=14, col=BROWN, droop=-0.3, swing=10 * math.sin(t * 2), arms=(0.2, 0.2), a=vis(lt, 0.6))
    C(c, "GUESSWORK, WITH CLUES", 1350, 120, vis(lt, d * 0.5), ts, size=32)

@panel
def p_thirdhand(c, ts, lt, d, t, S):
    branch(c, 300, 1500, 190)
    person(c, 900, 960, 580, t, tail=1.35, tail_up=1.0, ape=True, col=BROWN, arms=(0.9, 0.7))
    circle(c, 900, 192, 24, TERRA, 1, stroke=16)
    circle(c, 1180, 700, 34, "#a0703a"); circle(c, 1180, 700, 34, INK, 1, stroke=4)
    C(c, "A THIRD HAND", 1450, 500, vis(lt, 0.3), ts, size=36, yellow=True)
    C(c, "CLUE: SPIDER MONKEYS", 960, 1010, vis(lt, 1.0), ts, size=28, dot=TERRA)

@panel
def p_stool(c, ts, lt, d, t, S):
    k = ease(prog(lt, 0.3, 1.2))
    person(c, 900, 960, 600, t, tail=1.0, ape=True, col=BROWN, lean=-14 * k, droop=lerp(0.0, 0.85, k), swing=lerp(0, 35, k), arms=(0.1, 0.1))
    rect(c, 0, 960, 1920, 120, "#0a2a22", 0.8)
    C(c, "A BUILT-IN STOOL", 1450, 500, vis(lt, 0.5), ts, size=36, yellow=True)
    C(c, "CLUE: KANGAROOS", 960, 1010, vis(lt, 1.0), ts, size=28, dot=TERRA)

@panel
def p_pantry(c, ts, lt, d, t, S):
    person(c, 760, 960, 600, t, tail=1.0, ape=True, col=BROWN, lean=10, droop=0.2, a=1)
    f = 0.5 + 0.45 * math.sin(lt * 1.6)
    rrect(c, 1280, 300, 120, 520, 24, INK); rrect(c, 1290, 310 + 500 * (1 - f), 100, 500 * f, 18, YEL)
    T(c, "ENERGY", 1340, 880, 32, ts, WHITE, 1, maxw=300)
    C(c, "A PANTRY FOR LEAN SEASONS", 960, 80, vis(lt, 0.3), ts, size=32, yellow=True)
    C(c, "CLUE: GECKOS", 1560, 1010, vis(lt, 0.8), ts, size=28, dot=TERRA)

@panel
def p_shrink(c, ts, lt, d, t, S):
    k = ease(prog(lt, d * 0.35, 2.0))
    rect(c, 0, 960, 1920, 120, "#0a2a22", 0.8)
    for k2, x in enumerate((700, 1150)):
        person(c, x, 960, 560, t + k2, tail=1.0 * (1 - k), ape=True, col=BROWN, lean=12, walk=0.6, arms=(0.2, 0.2))
    C(c, "IN THE WAY ON THE GROUND?", 960, 80, vis(lt, 0.3), ts, size=32, yellow=True)
    C(c, "SHRUNK ANYWAY", 1500, 400, vis(lt, d * 0.6), ts, size=32, dot=TERRA)

def tl10_evo(c, W, H, t, S):
    go(c, W, H, t, S, lsched(S, [("clock", 0, 0), ("thirdhand", 1, 0), ("stool", 2, 0), ("pantry", 3, 0), ("shrink", 4, 0)]))

# twist -----------------------------------------------------------------------------------
@panel
def p_price(c, ts, lt, d, t, S):
    person(c, 760, 1000, 620, t, tail=0.9 * (1 - ease(prog(lt, 0.3, 1.5))), droop=0.2)
    q = vis(lt, 0.8)
    c.save(); c.translate(1300, 520); c.rotate(-12)
    p = poly([(-180, -90), (140, -90), (220, 0), (140, 90), (-180, 90)])
    c.drawPath(p, paint(IVORY, q)); c.drawPath(p, paint(INK, q, stroke=6)); circle(c, 150, 0, 16, INK, q)
    T(c, "PRICE: ?", -30, 0, 60, ts, INK, q, stroke=0, maxw=320)
    c.restore()
    C(c, "NOT FREE?", 960, 80, vis(lt, 0.3), ts, size=36, yellow=True)

def neural_tube(c, x, y, w, h, close=1.0, gap=0.0, a=1.0):
    """schematic: the developing spinal cord as a long groove whose two edges zip shut from head to tail."""
    if a <= 0: return
    with Layer(c, a):
        rrect(c, x - w / 2, y - h / 2, w, h, w / 2, PEACH, 0.25); rrect(c, x - w / 2, y - h / 2, w, h, w / 2, PEACH, 0.8, stroke=5)
        n = 30
        for i in range(n):
            f = i / (n - 1); yy = y - h / 2 + 40 + f * (h - 80)
            zip_ = clamp(close * 1.3 - f * 0.3)
            if gap and f > 0.78: zip_ = min(zip_, 0.15)
            off = lerp(w * 0.3, w * 0.04, zip_)
            for sgn in (-1, 1): circle(c, x + sgn * off, yy, 9, SKY, 1)
        if gap: circle(c, x, y + h * 0.4, w * 0.4, YEL, 0.9, stroke=6)

@panel
def p_cord(c, ts, lt, d, t, S):
    neural_tube(c, 760, 560, 200, 760, close=prog(lt, 0.2, d * 0.8))
    mouse(c, 1350, 700, 180, t=t, tail=0.4)
    C(c, "THE DEVELOPING SPINAL CORD", 960, 80, vis(lt, 0.3), ts, size=32)
    C(c, "IT ZIPS SHUT", 760, 1010, vis(lt, 1.0), ts, size=28, dot=SKY)

@panel
def p_closure(c, ts, lt, d, t, S):
    neural_tube(c, 560, 560, 200, 760, close=1.0)
    neural_tube(c, 1360, 560, 200, 760, close=1.0, gap=1.0, a=vis(lt, d * 0.35))
    T(c, "CLOSED", 560, 1010, 34, ts, MINT, 1, maxw=400)
    T(c, "NOT FULLY CLOSED", 1360, 1010, 34, ts, YEL, vis(lt, d * 0.35), maxw=500)
    C(c, "2 COPIES: DIDN'T SURVIVE", 960, 80, vis(lt, 0.3), ts, size=30)
    C(c, "2 MICE: LIKE SPINA BIFIDA", 960, 160, vis(lt, d * 0.45), ts, size=30, yellow=True)

@panel
def p_dots(c, ts, lt, d, t, S):
    q = vis(lt, 0.2)
    for i in range(1000):
        x = 240 + (i % 50) * 29; y = 220 + (i // 50) * 29
        hl = i == 613
        circle(c, x, y, 9 if hl else 7, YEL if hl else IVORY, (1 if hl else 0.4) * q)
    circle(c, 240 + (613 % 50) * 29, 220 + (613 // 50) * 29, 30, YEL, vis(lt, 1.0), stroke=5)
    C(c, "NEURAL TUBE DEFECTS: ≈ 1 IN 1,000 NEWBORNS", 960, 90, vis(lt, 0.4), ts, size=28, yellow=True)
    C(c, "A POSSIBLE TRADE-OFF (RESEARCHERS' IDEA)", 960, 1000, vis(lt, d * 0.5), ts, size=28)

@panel
def p_hypo(c, ts, lt, d, t, S):
    q = eout(prog(lt, 0.1, 0.6))
    rrect(c, 460, 260, 1000, 520, 30, CHIPBG, 0.95 * q); rrect(c, 460, 260, 1000, 520, 30, YEL, q, stroke=6)
    T(c, "HYPOTHESIS", 960, 400, 110, ts, YEL, q, maxw=900)
    T(c, "NOT A SETTLED FACT", 960, 540, 48, ts, WHITE, vis(lt, 0.7), maxw=860)
    T(c, "MORE EXPERIMENTS NEEDED", 960, 650, 38, ts, SOFT, vis(lt, 1.4), maxw=860)

@panel
def p_balance(c, ts, lt, d, t, S):
    tilt = 10 * math.sin(lt * 0.9)
    scale_balance(c, 960, 380, 440, tilt)
    c.save(); c.translate(960, 380); c.rotate(tilt)
    c.save(); c.translate(-440, 198); c.rotate(-tilt)
    draw_tail(c, tail_pts((60, -10), 150, 1, droop=-1.0, swing=0, curl=0.5), 26, 10, 1, TERRA, 3)
    c.restore()
    c.save(); c.translate(440, 198); c.rotate(-tilt)
    dna_helix(c, -110, 110, -40, 22, t, a=1)
    c.restore()
    c.restore()
    C(c, "BALANCE POLE + FIFTH LIMB", 520, 960, vis(lt, 0.4), ts, size=28, dot=TERRA)
    C(c, "ONE LESS TRADE-OFF?", 1400, 960, vis(lt, d * 0.4), ts, size=28, yellow=True)

@panel
def p_youhad(c, ts, lt, d, t, S):
    embryo(c, 960, 540, 280, t, tail=1, glow=0.6 + 0.3 * math.sin(t * 2))
    with Layer(c, vis(lt, d * 0.3) * 0.8):
        mouse(c, 380, 760, 110, t=t); monkey_side(c, 1560, 860, 160, t)
    C(c, "YOU REALLY DID HAVE ONE", 960, 70, vis(lt, 0.3), ts, size=34, yellow=True)
    C(c, "BUILT IT. TOOK IT BACK.", 960, 1010, vis(lt, d * 0.7), ts, size=32)

def tl10_twist(c, W, H, t, S):
    go(c, W, H, t, S, lsched(S, [("price", 0, 0), ("cord", 1, 0), ("closure", 2, 0), ("dots", 3, 0), ("hypo", 4, 0), ("balance", 5, 0), ("youhad", 6, 0)]))

# ears Short ("listening" look) ---------------------------------------------------------------
def cat_head(c, x, y, s, t, turn=0.0, a=1.0):
    """front view cat; turn (-1..1) swivels both ears toward that side."""
    if a <= 0: return
    o = max(2, s * 0.03); col_ = "#e0a36a"
    with Layer(c, a):
        for sgn in (-1, 1):
            c.save(); c.translate(x + sgn * s * 0.55, y - s * 0.6); c.rotate(sgn * 12 + turn * 38)
            sx = 1 - 0.45 * abs(turn) * (1 if sgn * turn < 0 else 0.3)
            c.scale(sx, 1)
            for cc_, d in ((INK, o), (col_, 0)): c.drawPath(poly([(-s * 0.3 - d, s * 0.15), (0, -s * 0.55 - d), (s * 0.3 + d, s * 0.15)]), paint(cc_))
            c.drawPath(poly([(-s * 0.16, s * 0.08), (0, -s * 0.35), (s * 0.16, s * 0.08)]), paint("#f2b8b8"))
            c.restore()
        circle(c, x, y, s * 0.82 + o, INK); circle(c, x, y, s * 0.82, col_)
        for sgn in (-1, 1):
            oval(c, x + sgn * s * 0.3, y - s * 0.1, s * 0.12, s * 0.16, "#ffe08a"); oval(c, x + sgn * s * 0.3 + turn * s * 0.04, y - s * 0.1, s * 0.04, s * 0.13, INK)
            for k in (-1, 0, 1): line(c, x + sgn * s * 0.35, y + s * 0.25 + k * s * 0.06, x + sgn * s * 0.95, y + s * 0.2 + k * s * 0.12, WHITE, 3, 0.6)
        c.drawPath(poly([(x - s * 0.08, y + s * 0.12), (x + s * 0.08, y + s * 0.12), (x, y + s * 0.22)]), paint("#e07a8a"))

@panel
def p_cat(c, ts, lt, d, t, S):
    turn = ease(prog(lt, 0.4, 0.5))
    cat_head(c, 760, 600, 360, t, turn=turn)
    speaker(c, 1620, 560, 260)
    sound_rings(c, 1480, 560, t, 40, 440, vis(lt, 0.2), MAG, ang=180, spread=70)

@panel
def p_you(c, ts, lt, d, t, S):
    head_side(c, 760, 560, 400, col_=IVORY, face=-1)
    ear_side(c, 810, 530, 180)
    speaker(c, 1620, 560, 260)
    sound_rings(c, 1480, 560, t, 40, 440, vis(lt, 0.2), MAG, ang=180, spread=70)
    T(c, "?", 1180, 250, 170, ts, YEL, vis(lt, 0.6))

@panel
def p_muscles(c, ts, lt, d, t, S):
    head_side(c, 700, 600, 440, col_=IVORY, face=-1)
    ear_side(c, 760, 540, 250, muscles=prog(lt, 0.4, 1.0))
    labs = (("FRONT", 1500, 300), ("TOP", 1500, 540), ("BACK", 1500, 780))
    for k, (lab, x, y) in enumerate(labs): C(c, lab, x, y, vis(lt, 0.8 + k * 0.4), ts, size=36, dot=MAG)

@panel
def p_fade(c, ts, lt, d, t, S):
    q = 1 - 0.75 * ease(prog(lt, 0.8, 2.0))
    cat_head(c, 500, 520, 290, t, turn=math.sin(t * 2) * q)
    arrow(c, 830, 540, 1050, 540, WHITE, 10, vis(lt, 0.4))
    head_side(c, 1400, 540, 340, col_=IVORY, face=-1)
    ear_side(c, 1440, 510, 150)
    C(c, "FADED ≈ 25 MILLION YEARS AGO", 960, 950, vis(lt, 0.6), ts, size=34, yellow=True)

@panel
def p_sensors(c, ts, lt, d, t, S):
    head_side(c, 700, 600, 440, col_=IVORY, face=-1)
    ear_side(c, 760, 540, 250)
    for k, (ex, ey) in enumerate(((760, 250), (1080, 540), (450, 540))):
        q = vis(lt, 0.3 + k * 0.3)
        circle(c, ex, ey, 22, "#d8dee9", q); circle(c, ex, ey, 22, INK, q, stroke=5)
        p = skia.Path(); p.moveTo(ex, ey); p.cubicTo(ex + 200, ey - 200, 1400, 200, 1600, 260); c.drawPath(p, paint("#9fb0ff", q * 0.7, stroke=4))
    C(c, "SAARLAND UNIVERSITY", 1400, 120, vis(lt, 0.3), ts, size=34, yellow=True)
    C(c, "SENSORS BY THE EAR", 1400, 960, vis(lt, 1.2), ts, size=34, dot=MAG)

@panel
def p_sound(c, ts, lt, d, t, S):
    head_side(c, 600, 560, 400, col_=IVORY, face=-1)
    ear_side(c, 650, 520, 210)
    speaker(c, 1650, 500, 240)
    if lt > 0.8: sound_rings(c, 1520, 500, t, 40, 560, 1.0, MAG, ang=180, spread=60)
    emg(c, 980, 760, 780, 220, t, spikes=[(S.lt(0, 0) + 1.0 + k * 1.6, 0.8) for k in range(8)], a=vis(lt, 0.5))
    C(c, "SURPRISE SOUNDS", 1300, 120, vis(lt, 0.3), ts, size=36, yellow=True)

@panel
def p_twitch(c, ts, lt, d, t, S):
    tw_ = max(0.0, math.sin(t * 3.4)) ** 6
    ear_side(c, 620, 540, 380, twitch=tw_, muscles=1, which=(1, 1, 1), glow=(tw_, 0.3 * tw_, tw_))
    sound_rings(c, 1650, 480, t, 40, 560, 0.9, MAG, ang=180, spread=60, speed=0.55)
    emg(c, 1000, 720, 780, 240, t, spikes=[(k * 1.848 + 0.46, 1.0) for k in range(10)], a=vis(lt, 0.3))
    C(c, "MAGNIFIED VIDEO", 1400, 150, vis(lt, 0.4), ts, size=34, dot=MAG)

@panel
def p_effort(c, ts, lt, d, t, S):
    head_side(c, 560, 600, 420, col_=IVORY, face=-1)
    k = ease(prog(lt, 0.8, d * 0.6))
    ear_side(c, 610, 540, 230, muscles=1, which=(0, 1, 0), glow=(0, k, 0))
    for j in range(5):
        bx = 1100 + (j % 3) * 230; by = 280 + (j // 3) * 170
        rrect(c, bx, by, 200, 110, 24, "#3a4a90", vis(lt, 0.3 + j * 0.2)); T(c, "blah", bx + 100, by + 55, 34, ts, WHITE, vis(lt, 0.3 + j * 0.2), stroke=0, maxw=170)
    rrect(c, 1100, 720, 660, 60, 30, "#081032"); rrect(c, 1100, 720, 660 * (0.2 + 0.8 * k), 60, 30, MAG)
    T(c, "EFFORT", 1430, 840, 34, ts, WHITE, 1, maxw=560)
    C(c, "TOP MUSCLE", 560, 140, vis(lt, 0.6), ts, size=34, yellow=True)

@panel
def p_fossil(c, ts, lt, d, t, S):
    rrect(c, 520, 130, 880, 760, 60, "#8a7f70"); rrect(c, 520, 130, 880, 760, 60, INK, 1, stroke=8)
    rng = random.Random(3)
    for _ in range(40): circle(c, rng.uniform(560, 1360), rng.uniform(170, 850), rng.uniform(4, 14), "#6e6458", 0.8)
    with Layer(c, 0.85): ear_side(c, 960, 510, 300, col_="#b5a894")
    C(c, "TOO SMALL TO HELP", 960, 970, vis(lt, 0.3), ts, size=34)

def tl10_ears(c, W, H, t, S):
    go(c, W, H, t, S, [(0.0, "cat")], look="ears")

SCENES = {k: v for k, v in globals().items() if k.startswith("tl10_") and callable(v)}
