"""Batch 08 scenes: What If You Had a Bird's Lungs? (+ teaser Short and bar-headed goose Short).

Look: "anatomy notebook". The first light-background long-form on the channel: warm apricot paper with a faint dot grid,
navy ink outlines, friendly schematic anatomy (no gore). Colour code used everywhere:
  CORAL = human / tidal (in-and-out) air, TEAL = bird / one-way air, SKY = air sacs, grey = stale air,
  plum -> red = blood picking up oxygen. Yellow #FFC93C chips for key numbers.
Motif: the ONE-WAY LOOP, a glowing parcel of air travelling trachea -> rear sacs -> lung -> front sacs -> out,
against the coral back-and-forth arrows of human breathing.
short_b8_goose has its own "Himalayan dawn" look (indigo-to-apricot sky, layered ridges, gold accents).
Every scene draws on a virtual 1920x1080 stage. In Shorts the stage is scaled into the 0.255H..0.58H band and text
sizes are multiplied by ts=1.75. Panels are time-ordered; any scene can show any panel by name through opts["seq"].
"""
import math, random
import numpy as np
import skia
from common2 import *
import geo
import scenes_b3_kit as kit

VW, VH = 1920, 1080
PAPER_T, PAPER_B = "#fdf5ea", "#f5dcc5"
INK = "#1d2540"; INK2 = "#5a6178"; CORAL = "#ff6f61"; CORAL_L = "#ffb3a7"; TEAL = "#0fa3a0"; TEAL_L = "#8fe3dc"
SKY = "#7cc4f0"; SKY_D = "#3b8fc8"; STALE = "#a59c92"; PLUM = "#7b3b6b"; BLOOD = "#e0314f"; SKIN = "#ffe0cb"
LUNG = "#ff9c8f"; BLUNG = "#f7a1b6"; BIRD = "#e6eef7"; BONE = "#f4ead6"; YEL = ACCENT; GREEN = "#2fae66"; RED = "#e8443a"
PAL = dict(accent=CORAL, chip=INK, title2=TEAL)
# goose Short: Himalayan dawn
DW_T, DW_B = "#1b2450", "#f3a47e"; GOLD = "#ffcf66"; SNOW = "#f4f6ff"; RIDGE1 = "#2d3566"; RIDGE2 = "#4a4c7e"; RIDGE3 = "#7a6a8e"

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
            c.scale(S.W / VW, S.W / VW)
        return 1.75 if S.P else 1.0
    def __exit__(self, *e): self.c.restore()

def C(c, s, x, y, p, ts, size=34, yellow=False, **kw):
    kw.setdefault("bg", ACCENT if yellow else INK); kw.setdefault("fg", INK if yellow else "#ffffff"); kw.setdefault("a", 0.96)
    def width(sz):
        f = sz * 1.15; return tw(s, f, 700, "Inter") + 2 * f * 0.62 + (f * 0.9 if kw.get("dot") else 0)
    sz = size * ts
    while width(sz) > 1840 and sz > 12: sz *= 0.95
    wd = width(sz); al = kw.get("align", "c")
    left = x - wd / 2 if al == "c" else (x if al == "l" else x - wd)
    x += max(0, 30 - left) - max(0, left + wd - 1890)
    chip(c, s, x, y, p, sz, **kw)

def T(c, s, x, y, size, ts, colr=INK, a=1.0, w=900, maxw=1800, stroke_col="#fffaf2", **kw):
    if a <= 0: return
    fam = kw.pop("fam", "Inter Display"); al = kw.get("align", "c")
    if ts > 1 and al == "c": maxw = min(max(maxw, 600) * 1.2, 2 * min(x, VW - x) - 40)
    sz = fit(s, maxw, size * ts, w, fam)
    text(c, s, x, y, sz, colr, a, w=w, fam=fam, stroke=kw.pop("stroke", 6 * ts), stroke_col=stroke_col, **kw)
    text(c, s, x, y, sz, colr, a, w=w, fam=fam, **kw)

def NOTE(c, s, x, y, ts, a=1.0, size=22):
    T(c, s, x, y, size, ts, INK2, a, w=600, fam="Inter", maxw=900)

_BG = {}
def bg_img(W, H, look="paper"):
    k = (W, H, look)
    if k not in _BG:
        surf = skia.Surface(W, H); cc = surf.getCanvas(); M = max(W, H)
        if look == "paper":
            fill_bg(cc, W, H, PAPER_T, PAPER_B)
            cc.drawPaint(paint(shader=rad(W * 0.2, H * 0.1, M * 0.7, [(0, "#ffffff", 0.55), (1, "#ffffff", 0)])))
            cc.drawPaint(paint(shader=rad(W * 0.9, H * 0.95, M * 0.6, [(0, "#ffb38f", 0.25), (1, "#ffb38f", 0)])))
            g = M / 48; p = paint(INK, 0.07)
            for i in range(int(W / g) + 2):
                for j in range(int(H / g) + 2):
                    cc.drawCircle(i * g + g / 2, j * g + g / 2, M / 1100, p)
        else:  # dawn
            fill_bg(cc, W, H, DW_T, DW_B)
            cc.drawPaint(paint(shader=rad(W * 0.75, H * 0.78, M * 0.55, [(0, "#ffd89a", 0.55), (1, "#ffd89a", 0)])))
            rng = random.Random(3)
            for _ in range(int(W * H / 9000)):
                x, y = rng.random() * W, rng.random() * H * 0.45
                cc.drawCircle(x, y, rng.uniform(0.6, 1.8) * M / 1920, paint("#ffffff", rng.uniform(0.1, 0.6) * (1 - y / (H * 0.45))))
        _BG[k] = surf.makeImageSnapshot()
    return _BG[k]

def wisps(c, W, H, t, a=1.0, colr=TEAL):
    """faint drifting air streaks across the page."""
    M = max(W, H)
    for i in range(7):
        y = (0.12 + i * 0.13) * H + math.sin(t * 0.4 + i) * 0.01 * H
        x0 = ((i * 0.37 + t * 0.03) % 1.4 - 0.2) * W
        p = skia.Path(); p.moveTo(x0, y)
        p.cubicTo(x0 + 0.08 * M, y - 0.02 * M, x0 + 0.16 * M, y + 0.02 * M, x0 + 0.24 * M, y)
        c.drawPath(p, paint(colr, 0.06 * a, stroke=M * 0.0025))

def bg(c, W, H, t, look="paper"):
    c.drawImage(bg_img(W, H, look), 0, 0)
    if look == "paper": wisps(c, W, H, t)
    else: ridges(c, W, H, t)

def ridges(c, W, H, t, a=1.0):
    for k, (colr, base, amp, seed) in enumerate(((RIDGE3, 0.78, 0.16, 4), (RIDGE2, 0.86, 0.12, 7), (RIDGE1, 0.93, 0.09, 9))):
        rng = random.Random(seed); pts = [(0, H)]
        n = 14
        for i in range(n + 1):
            x = i / n * W; y = (base - amp * (0.4 + 0.6 * rng.random()) * (1 if i % 2 else 0.45)) * H
            pts.append((x, y))
        pts.append((W, H))
        c.drawPath(poly(pts), paint(colr, a))

def stage_paper(c, look="paper"):
    if look == "paper":
        c.drawRect(skia.Rect.MakeXYWH(0, 0, VW, VH), paint(shader=lin(0, 0, 0, VH, [(0, PAPER_T, 1), (1, PAPER_B, 1)])))
    else:
        c.drawRect(skia.Rect.MakeXYWH(0, 0, VW, VH), paint(shader=lin(0, 0, 0, VH, [(0, DW_T, 1), (1, DW_B, 1)])))

def run_panels(c, W, H, t, S, items, look="paper"):
    """items: [(t_on, fn(c, ts)), ...] in time order. Each later panel covers the previous one."""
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

def go(c, W, H, t, S, default, look="paper"):
    """default: [(t0, name)]; Shorts may pass opts['seq'] = [names] to share the scene evenly."""
    seq = S.opts.get("seq")
    sched = [(S.dur * i / len(seq) if i else 0.0, nm) for i, nm in enumerate(seq)] if seq else default
    items = []
    for i, (t0, nm) in enumerate(sched):
        t1 = sched[i + 1][0] if i + 1 < len(sched) else S.dur
        items.append((t0, (lambda f, a, b: (lambda c, ts: f(c, ts, t - a, b - a, t, S)))(PANELS[nm], t0, t1)))
    run_panels(c, W, H, t, S, items, look)

def lsched(S, names, lines=None, lead=0.3):
    """one panel per narration line (or per given line index); falls back to an even split when a Short has fewer lines."""
    lines = lines if lines is not None else list(range(len(names)))
    if S.n() < max(lines) + 1:
        return [(S.dur * k / len(names), nm) for k, nm in enumerate(names)]
    return [(0.0 if k == 0 else max(0.0, S.ls(li) - lead), nm) for k, (nm, li) in enumerate(zip(names, lines))]

PANELS = {}
def panel(fn):
    PANELS[fn.__name__[2:]] = fn; return fn

# ------------------------------------------------------------------ props
def particles_on(c, pts, t, n, colr, size, a=1.0, speed=0.35, seed=0, back=False):
    """dots streaming along a polyline (pts); back=True runs it in reverse."""
    if a <= 0: return
    seg = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]; L = sum(seg)
    rng = random.Random(seed)
    for k in range(n):
        q = (k / n + rng.random() * 0.02 + t * speed) % 1
        if back: q = 1 - q
        d = q * L
        for i, s_ in enumerate(seg):
            if d <= s_ or i == len(seg) - 1:
                f = d / s_ if s_ else 0
                x = lerp(pts[i][0], pts[i + 1][0], f); y = lerp(pts[i][1], pts[i + 1][1], f); break
            d -= s_
        circle(c, x, y, size, colr, a * (0.55 + 0.45 * math.sin(math.pi * q)))

def along(pts, q):
    seg = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]; L = sum(seg); d = clamp(q) * L
    for i, s_ in enumerate(seg):
        if d <= s_ or i == len(seg) - 1:
            f = d / s_ if s_ else 0
            return lerp(pts[i][0], pts[i + 1][0], f), lerp(pts[i][1], pts[i + 1][1], f)
        d -= s_

def smooth_path(pts):
    p = skia.Path(); p.moveTo(*pts[0])
    for i in range(1, len(pts) - 1):
        mx, my = (pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2
        p.quadTo(pts[i][0], pts[i][1], mx, my)
    p.lineTo(*pts[-1]); return p

def arrowhead(c, x, y, ang, s, colr, a=1.0):
    c.drawPath(poly([(x + math.cos(ang) * s, y + math.sin(ang) * s),
                     (x + math.cos(ang + 2.5) * s * 0.8, y + math.sin(ang + 2.5) * s * 0.8),
                     (x + math.cos(ang - 2.5) * s * 0.8, y + math.sin(ang - 2.5) * s * 0.8)]), paint(colr, a))

def lobe(c, x, y, rx, ry, side, colr=LUNG, a=1.0, ink=INK, detail=1.0):
    """one friendly lung lobe; side -1 = viewer's left lobe."""
    p = skia.Path()
    p.moveTo(x + side * rx * 0.55, y - ry * 0.95)
    p.cubicTo(x - side * rx * 0.6, y - ry * 1.05, x - side * rx * 1.15, y + ry * 0.2, x - side * rx * 0.9, y + ry * 0.95)
    p.cubicTo(x - side * rx * 0.3, y + ry * 1.12, x + side * rx * 0.75, y + ry * 1.0, x + side * rx * 0.85, y + ry * 0.6)
    p.cubicTo(x + side * rx * 0.55, y + ry * 0.2, x + side * rx * 0.9, y - ry * 0.4, x + side * rx * 0.55, y - ry * 0.95)
    p.close()
    c.drawPath(p, paint(colr, a)); c.drawPath(p, paint(ink, a, stroke=max(2, rx * 0.06)))
    if detail > 0:
        for k in range(3):
            yy = y - ry * 0.3 + k * ry * 0.35
            c.drawArc(skia.Rect.MakeXYWH(x - rx * 0.5, yy - ry * 0.1, rx, ry * 0.25), 20, 140, False, paint(mix(colr, "#ffffff", 0.45), a * detail, stroke=max(1.5, rx * 0.035)))

def torso(c, x, y, s, t, breath=0.0, lungs=True, diaphragm=True, a=1.0, lung_col=LUNG, sacs=0.0, rigid=0.0, bones=0.0, sternum=0.0, chest=0.0):
    """front-view friendly torso. s = shoulder half-width unit. breath 0..1 inflates lungs and flattens diaphragm.
    sacs/rigid/bones/sternum/chest morph it toward the bird-breathing version (0..1)."""
    if a <= 0: return
    cw = 1.0 + 0.12 * chest
    with Layer(c, a):
        circle(c, x, y - 2.05 * s, 0.42 * s, SKIN); circle(c, x, y - 2.05 * s, 0.42 * s, INK, stroke=0.035 * s)
        rect(c, x - 0.16 * s, y - 1.72 * s, 0.32 * s, 0.3 * s, SKIN)
        body = skia.Path()
        body.moveTo(x - 0.25 * s, y - 1.5 * s)
        body.cubicTo(x - 1.1 * s * cw, y - 1.45 * s, x - 1.2 * s * cw, y - 1.3 * s, x - 1.15 * s * cw, y - 0.6 * s)
        body.lineTo(x - 0.95 * s * cw, y + 1.25 * s)
        body.quadTo(x, y + 1.45 * s, x + 0.95 * s * cw, y + 1.25 * s)
        body.lineTo(x + 1.15 * s * cw, y - 0.6 * s)
        body.cubicTo(x + 1.2 * s * cw, y - 1.3 * s, x + 1.1 * s * cw, y - 1.45 * s, x + 0.25 * s, y - 1.5 * s)
        body.close()
        c.drawPath(body, paint(SKIN)); c.drawPath(body, paint(INK, 1, stroke=0.035 * s))
        if bones > 0:  # upper-arm bones hint (hollow with air)
            for sd in (-1, 1):
                bx = x + sd * 1.05 * s
                rrect(c, bx - 0.09 * s, y - 1.05 * s, 0.18 * s, 1.0 * s, 0.09 * s, BONE, bones)
                rrect(c, bx - 0.05 * s, y - 0.95 * s, 0.10 * s, 0.8 * s, 0.05 * s, SKY, bones)
                rrect(c, bx - 0.09 * s, y - 1.05 * s, 0.18 * s, 1.0 * s, 0.09 * s, INK, bones, stroke=0.02 * s)
        if sacs > 0:
            q = eback(sacs); inf = 0.9 + 0.1 * math.sin(t * 2.2)
            for (dx, dy, rx, ry) in ((-0.55, 0.55, 0.36, 0.3), (0.55, 0.55, 0.36, 0.3), (-0.3, 0.95, 0.3, 0.22), (0.3, 0.95, 0.3, 0.22),
                                     (-0.7, -0.15, 0.2, 0.28), (0.7, -0.15, 0.2, 0.28), (0, -0.95, 0.26, 0.14)):
                oval(c, x + dx * s, y + dy * s, rx * s * q * inf, ry * s * q * inf, SKY, 0.55)
                oval(c, x + dx * s, y + dy * s, rx * s * q * inf, ry * s * q * inf, SKY_D, 0.9, stroke=0.02 * s)
            # squeezed organs
            oval(c, x - 0.05 * s, y + 0.25 * s, 0.32 * s * (1 - 0.25 * sacs), 0.18 * s, "#c98a6a", 0.85)
            oval(c, x + 0.15 * s, y + 0.62 * s, 0.22 * s * (1 - 0.25 * sacs), 0.14 * s, "#e0a27a", 0.85)
        if lungs:
            sh = 1 - 0.4 * rigid
            b = breath * (1 - rigid)
            rx, ry = 0.36 * s * (1 + 0.14 * b) * sh, 0.62 * s * (1 + 0.1 * b) * sh
            ly = y - 0.55 * s - 0.25 * rigid * s
            line(c, x, y - 1.55 * s, x, y - 1.0 * s, INK, 0.07 * s); line(c, x, y - 1.55 * s, x, y - 1.0 * s, "#ffffff", 0.035 * s)
            for sd in (-1, 1):
                line(c, x, y - 1.0 * s, x + sd * 0.3 * s, ly - ry * 0.35, INK, 0.05 * s)
                lobe(c, x + sd * (0.47 * s + 0.08 * rigid * s), ly, rx, ry, sd, lung_col if rigid < 0.5 else BLUNG)
            if rigid > 0:
                for sd in (-1, 1):
                    for k in range(3):
                        yy = ly - ry * 0.6 + k * ry * 0.6
                        line(c, x + sd * 0.95 * s, yy, x + sd * 0.82 * s, yy, INK, 0.025 * s, rigid)
        if diaphragm:
            dome = 0.28 * s * (1 - 0.65 * breath)
            p = skia.Path(); p.moveTo(x - 0.95 * s, y + 0.2 * s); p.quadTo(x, y + 0.2 * s - dome * 2, x + 0.95 * s, y + 0.2 * s)
            c.drawPath(p, paint(CORAL, 1, stroke=0.07 * s))
        if sternum > 0:
            sw = math.sin(t * 2.2) * 0.06 * s
            rrect(c, x - 0.07 * s + sw * 0.3, y - 1.35 * s, 0.14 * s, 1.15 * s + sw, 0.07 * s, BONE, sternum)
            rrect(c, x - 0.07 * s + sw * 0.3, y - 1.35 * s, 0.14 * s, 1.15 * s + sw, 0.07 * s, INK, sternum, stroke=0.02 * s)

def tidal_arrows(c, x, y, s, t, a=1.0, period=3.2):
    """coral in-and-out arrows at the mouth (human breathing)."""
    if a <= 0: return
    ph = (t / period) % 1; inn = ph < 0.5; q = (ph * 2) % 1
    for k in (-1, 1):
        x0 = x + k * 0.22 * s
        y0, y1 = (y - 0.9 * s, y - 0.1 * s) if inn else (y - 0.1 * s, y - 0.9 * s)
        yy = lerp(y0, y1, eout(q))
        line(c, x0, y0, x0, yy, CORAL, 0.07 * s, a * 0.9)
        arrowhead(c, x0, yy, math.pi / 2 if inn else -math.pi / 2, 0.13 * s, CORAL, a)

def bird_body(c, x, y, s, t, a=1.0, sac_inf=None, lung=True, sacs=True, glow_lung=0.0, show_bones=0.0, label_ts=0, ghost=False):
    """side-view friendly bird (facing left). s ~ body half-height. sac_inf: (front, rear) inflation 0..1."""
    if a <= 0: return
    if sac_inf is None: sac_inf = (0.5 + 0.5 * math.sin(t * 2.0), 0.5 + 0.5 * math.sin(t * 2.0))
    with Layer(c, a):
        fillc = BIRD if not ghost else "#ffffff"
        # tail
        c.drawPath(poly([(x + 1.15 * s, y - 0.25 * s), (x + 2.0 * s, y - 0.55 * s), (x + 2.05 * s, y + 0.05 * s), (x + 1.2 * s, y + 0.2 * s)]), paint(fillc))
        c.drawPath(poly([(x + 1.15 * s, y - 0.25 * s), (x + 2.0 * s, y - 0.55 * s), (x + 2.05 * s, y + 0.05 * s), (x + 1.2 * s, y + 0.2 * s)]), paint(INK, 1, stroke=0.03 * s))
        # legs
        for dx in (0.05, 0.35):
            line(c, x + dx * s, y + 0.75 * s, x + dx * s - 0.05 * s, y + 1.35 * s, "#e0a43a", 0.06 * s)
            line(c, x + dx * s - 0.05 * s, y + 1.35 * s, x + dx * s - 0.3 * s, y + 1.4 * s, "#e0a43a", 0.05 * s)
        # neck + head
        neck = skia.Path(); neck.moveTo(x - 0.9 * s, y - 0.45 * s); neck.quadTo(x - 1.35 * s, y - 0.8 * s, x - 1.45 * s, y - 1.25 * s)
        neck.lineTo(x - 1.05 * s, y - 1.3 * s); neck.quadTo(x - 0.95 * s, y - 0.8 * s, x - 0.5 * s, y - 0.65 * s); neck.close()
        c.drawPath(neck, paint(fillc))
        oval(c, x, y, 1.3 * s, 0.82 * s, fillc); oval(c, x, y, 1.3 * s, 0.82 * s, INK, stroke=0.035 * s)
        circle(c, x - 1.28 * s, y - 1.38 * s, 0.36 * s, fillc); circle(c, x - 1.28 * s, y - 1.38 * s, 0.36 * s, INK, stroke=0.035 * s)
        c.drawPath(neck, paint(INK, 1, stroke=0.035 * s))
        c.drawPath(poly([(x - 1.58 * s, y - 1.45 * s), (x - 2.05 * s, y - 1.32 * s), (x - 1.58 * s, y - 1.22 * s)]), paint(YEL))
        c.drawPath(poly([(x - 1.58 * s, y - 1.45 * s), (x - 2.05 * s, y - 1.32 * s), (x - 1.58 * s, y - 1.22 * s)]), paint(INK, 1, stroke=0.025 * s))
        circle(c, x - 1.33 * s, y - 1.48 * s, 0.06 * s, INK)
        # wing outline
        wp = skia.Path(); wp.moveTo(x - 0.6 * s, y - 0.55 * s); wp.cubicTo(x + 0.2 * s, y - 0.9 * s, x + 1.2 * s, y - 0.6 * s, x + 1.55 * s, y - 0.05 * s)
        wp.cubicTo(x + 0.9 * s, y - 0.15 * s, x + 0.1 * s, y - 0.1 * s, x - 0.6 * s, y - 0.55 * s)
        c.drawPath(wp, paint(INK, 0.35, stroke=0.025 * s))
        if show_bones > 0:
            rrect(c, x - 0.2 * s, y - 0.72 * s, 0.9 * s, 0.14 * s, 0.07 * s, BONE, show_bones)
            rrect(c, x - 0.15 * s, y - 0.69 * s, 0.8 * s, 0.08 * s, 0.04 * s, SKY, show_bones)
        if sacs:
            fi, ri = sac_inf
            for (dx, dy, rx, ry, k) in ((-0.75, 0.05, 0.28, 0.24, 0), (-0.95, -0.4, 0.17, 0.2, 0), (-0.45, 0.35, 0.22, 0.2, 0),
                                        (0.3, 0.3, 0.38, 0.3, 1), (0.8, 0.12, 0.3, 0.26, 1)):
                f = (0.75 + 0.25 * (fi if k == 0 else ri))
                oval(c, x + dx * s, y + dy * s, rx * s * f, ry * s * f, SKY, 0.6)
                oval(c, x + dx * s, y + dy * s, rx * s * f, ry * s * f, SKY_D, 0.9, stroke=0.02 * s)
        if lung:
            lx, ly, lw, lh = x - 0.35 * s, y - 0.55 * s, 0.75 * s, 0.24 * s
            if glow_lung > 0: rrect(c, lx - 0.05 * s, ly - 0.05 * s, lw + 0.1 * s, lh + 0.1 * s, 0.1 * s, TEAL, 0.35 * glow_lung, blur=0.06 * s)
            rrect(c, lx, ly, lw, lh, 0.08 * s, BLUNG); rrect(c, lx, ly, lw, lh, 0.08 * s, INK, stroke=0.025 * s)
            for k in range(5):
                line(c, lx + 0.06 * s, ly + (0.04 + k * 0.04) * s, lx + lw - 0.06 * s, ly + (0.04 + k * 0.04) * s, "#ffffff", 0.012 * s, 0.7)
            # trachea
            p = skia.Path(); p.moveTo(x - 1.55 * s, y - 1.28 * s); p.quadTo(x - 1.1 * s, y - 0.8 * s, x - 0.45 * s, y - 0.45 * s)
            c.drawPath(p, paint(INK, 1, stroke=0.05 * s)); c.drawPath(p, paint("#ffffff", 1, stroke=0.025 * s))

def goose(c, x, y, s, t, a=1.0, flap=True, face=1, mask=False, tag=False):
    """flying bar-headed goose (side view), face=1 -> right. s ~ body half-length."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(face, 1)
    w = math.sin(t * 6.5) if flap else 0.4
    with Layer(c, a):
        def wing(colr, k):
            p = skia.Path(); p.moveTo(-0.3 * s, -0.12 * s)
            p.quadTo(-0.15 * s, -0.15 * s - 0.8 * s * w * k, -0.65 * s, -0.2 * s - 1.0 * s * w * k)
            p.lineTo(-0.45 * s, -0.12 * s - 0.8 * s * w * k)
            p.quadTo(0.1 * s, -0.1 * s - 0.45 * s * w * k, 0.35 * s, -0.12 * s); p.close()
            c.drawPath(p, paint(colr)); c.drawPath(p, paint(INK, 1, stroke=0.025 * s))
        wing("#7e828f", 0.8)
        c.drawPath(poly([(-0.8 * s, -0.05 * s), (-1.2 * s, -0.2 * s), (-1.15 * s, 0.12 * s)]), paint("#5d606b"))
        oval(c, 0, 0, 0.92 * s, 0.3 * s, "#c4c7d0"); oval(c, 0.05 * s, 0.1 * s, 0.7 * s, 0.17 * s, "#e4e6ec")
        oval(c, 0, 0, 0.92 * s, 0.3 * s, INK, stroke=0.025 * s)
        p = skia.Path(); p.moveTo(0.7 * s, -0.08 * s); p.quadTo(1.1 * s, -0.12 * s, 1.38 * s, -0.24 * s)
        c.drawPath(p, paint(INK, 1, stroke=0.19 * s)); c.drawPath(p, paint("#6a6d78", 1, stroke=0.14 * s))
        c.drawPath(p, paint("#ffffff", 0.9, stroke=0.03 * s))
        oval(c, 1.45 * s, -0.27 * s, 0.2 * s, 0.14 * s, "#ffffff"); oval(c, 1.45 * s, -0.27 * s, 0.2 * s, 0.14 * s, INK, stroke=0.025 * s)
        c.drawArc(skia.Rect.MakeXYWH(1.3 * s, -0.42 * s, 0.14 * s, 0.2 * s), 200, 120, False, paint(INK, 1, stroke=0.04 * s))
        c.drawArc(skia.Rect.MakeXYWH(1.37 * s, -0.43 * s, 0.14 * s, 0.2 * s), 200, 120, False, paint(INK, 1, stroke=0.035 * s))
        c.drawPath(poly([(1.62 * s, -0.31 * s), (1.9 * s, -0.25 * s), (1.62 * s, -0.2 * s)]), paint("#f2b233"))
        circle(c, 1.53 * s, -0.3 * s, 0.03 * s, INK)
        if mask:
            rrect(c, 1.55 * s, -0.38 * s, 0.42 * s, 0.24 * s, 0.09 * s, "#e8f6ff", 0.95); rrect(c, 1.55 * s, -0.38 * s, 0.42 * s, 0.24 * s, 0.09 * s, INK, 1, stroke=0.025 * s)
            p = skia.Path(); p.moveTo(1.75 * s, -0.14 * s); p.quadTo(1.6 * s, 0.4 * s, 1.0 * s, 0.5 * s)
            c.drawPath(p, paint(INK, 0.8, stroke=0.03 * s))
        if tag:
            rrect(c, -0.1 * s, -0.4 * s, 0.4 * s, 0.14 * s, 0.04 * s, "#2b2f3a"); line(c, 0.05 * s, -0.4 * s, -0.15 * s, -0.7 * s, "#2b2f3a", 0.025 * s)
            circle(c, -0.15 * s, -0.7 * s, 0.035 * s, RED, 0.6 + 0.4 * math.sin(t * 8))
        wing("#a3a7b3", 1.0)
    c.restore()

def vulture(c, x, y, s, a=1.0, ang=0.0, colr="#3a3230"):
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(ang)
    p = skia.Path(); p.moveTo(-1.6 * s, 0.05 * s)
    for k in range(6): p.lineTo(-1.6 * s + k * 0.08 * s, 0.05 * s + (0.12 if k % 2 else 0) * s)
    p.quadTo(-0.6 * s, -0.25 * s, 0, -0.05 * s); p.quadTo(0.6 * s, -0.25 * s, 1.6 * s, 0.05 * s)
    for k in range(6): p.lineTo(1.6 * s - k * 0.08 * s, 0.05 * s + (0.12 if k % 2 else 0) * s)
    p.quadTo(0.5 * s, 0.25 * s, 0, 0.2 * s); p.quadTo(-0.5 * s, 0.25 * s, -1.6 * s, 0.05 * s); p.close()
    c.drawPath(p, paint(colr, a))
    oval(c, 0, 0.12 * s, 0.22 * s, 0.32 * s, colr, a)
    circle(c, 0, -0.18 * s, 0.1 * s, "#e9d2c0", a)
    c.drawPath(poly([(-0.15 * s, 0.4 * s), (0.15 * s, 0.4 * s), (0, 0.62 * s)]), paint(colr, a))
    c.restore()

def airliner(c, x, y, s, a=1.0, engine_flash=0.0):
    if a <= 0: return
    with Layer(c, a):
        rrect(c, x - 1.5 * s, y - 0.13 * s, 3.0 * s, 0.26 * s, 0.13 * s, "#f7f8fb"); rrect(c, x - 1.5 * s, y - 0.13 * s, 3.0 * s, 0.26 * s, 0.13 * s, INK, stroke=0.02 * s)
        c.drawPath(poly([(x + 1.1 * s, y - 0.1 * s), (x + 1.45 * s, y - 0.62 * s), (x + 1.55 * s, y - 0.62 * s), (x + 1.45 * s, y - 0.08 * s)]), paint("#d9dde8"))
        c.drawPath(poly([(x - 0.2 * s, y + 0.02 * s), (x + 0.5 * s, y + 0.55 * s), (x + 0.7 * s, y + 0.55 * s), (x + 0.4 * s, y + 0.02 * s)]), paint("#c9cedb"))
        for k in range(9): circle(c, x - 1.15 * s + k * 0.24 * s, y - 0.03 * s, 0.035 * s, SKY_D)
        for ex in (0.15, 0.42):
            rrect(c, x + ex * s - 0.14 * s, y + 0.2 * s + ex * 0.4 * s, 0.32 * s, 0.11 * s, 0.05 * s, "#9aa3b8")
        if engine_flash > 0:
            circle(c, x + 0.15 * s, y + 0.25 * s, 0.35 * s * engine_flash, YEL, 0.8 * engine_flash, blur=0.1 * s)
            circle(c, x + 0.15 * s, y + 0.25 * s, 0.15 * s * engine_flash, "#ffffff", engine_flash)

def mountain(c, x, base, w, h, a=1.0, snow=0.35, colr="#6a6f8e", label=None, ts=1.0):
    pts = [(x - w / 2, base), (x - w * 0.18, base - h * 0.55), (x - w * 0.08, base - h * 0.5), (x, base - h), (x + w * 0.12, base - h * 0.62),
           (x + w * 0.25, base - h * 0.66), (x + w / 2, base)]
    c.drawPath(poly(pts), paint(colr, a))
    sn = [(x - w * 0.12, base - h * 0.72), (x, base - h), (x + w * 0.1, base - h * 0.7), (x + w * 0.04, base - h * 0.76), (x - w * 0.03, base - h * 0.7)]
    c.drawPath(poly(sn), paint("#ffffff", a * snow * 2))
    c.drawPath(poly(pts), paint(INK, a, stroke=3))

def heart_icon(c, x, y, s, colr=RED, a=1.0, beat=0.0):
    s *= 1 + 0.08 * beat
    p = skia.Path(); p.moveTo(x, y + s * 0.9)
    p.cubicTo(x - s * 1.4, y - s * 0.1, x - s * 0.6, y - s * 1.1, x, y - s * 0.35)
    p.cubicTo(x + s * 0.6, y - s * 1.1, x + s * 1.4, y - s * 0.1, x, y + s * 0.9); p.close()
    c.drawPath(p, paint(colr, a)); c.drawPath(p, paint(INK, a, stroke=s * 0.08))

def muscle_icon(c, x, y, s, a=1.0):
    p = skia.Path(); p.moveTo(x - s, y); p.cubicTo(x - s * 0.5, y - s * 0.8, x + s * 0.5, y - s * 0.8, x + s, y)
    p.cubicTo(x + s * 0.5, y + s * 0.5, x - s * 0.5, y + s * 0.5, x - s, y); p.close()
    c.drawPath(p, paint("#e86a6a", a)); c.drawPath(p, paint(INK, a, stroke=s * 0.08))
    for k in range(3): line(c, x - s * 0.5 + k * s * 0.5, y - s * 0.3, x - s * 0.3 + k * s * 0.5, y + s * 0.2, "#ffffff", s * 0.05, a * 0.6)

def blood_drop(c, x, y, s, a=1.0, colr=BLOOD):
    p = skia.Path(); p.moveTo(x, y - s); p.cubicTo(x + s * 0.2, y - s * 0.4, x + s * 0.75, y, x + s * 0.7, y + s * 0.35)
    p.arcTo(skia.Rect.MakeXYWH(x - s * 0.7, y - s * 0.35, s * 1.4, s * 1.4), 0, 180, False)
    p.cubicTo(x - s * 0.75, y, x - s * 0.2, y - s * 0.4, x, y - s); p.close()
    c.drawPath(p, paint(colr, a)); c.drawPath(p, paint(INK, a, stroke=s * 0.08))

def mouse_icon(c, x, y, s, a=1.0, asleep=0.0):
    oval(c, x, y, s, s * 0.6, "#a69a94", a); circle(c, x - s * 0.95, y - s * 0.25, s * 0.38, "#a69a94", a)
    circle(c, x - s * 0.75, y - s * 0.7, s * 0.25, "#d8b4b0", a)
    p = skia.Path(); p.moveTo(x + s, y); p.quadTo(x + s * 1.8, y - s * 0.6, x + s * 2.0, y + s * 0.1)
    c.drawPath(p, paint("#a69a94", a, stroke=s * 0.08))
    if asleep > 0:
        line(c, x - s * 1.15, y - s * 0.3, x - s * 0.95, y - s * 0.3, INK, s * 0.06, a)
        for k in range(3):
            text(c, "z", x - s * 0.6 + k * s * 0.45, y - s * 1.0 - k * s * 0.45 - (math.sin(asleep * 3 + k)) * s * 0.05, s * (0.45 + 0.12 * k), INK2, a * asleep, w=800)
    else:
        circle(c, x - s * 1.08, y - s * 0.3, s * 0.06, INK, a)

def sparrow(c, x, y, s, t, a=1.0):
    w = math.sin(t * 9)
    oval(c, x, y, s, s * 0.55, "#b07a4a", a); circle(c, x + s * 0.9, y - s * 0.35, s * 0.4, "#8a5a33", a)
    c.drawPath(poly([(x + s * 1.25, y - s * 0.4), (x + s * 1.6, y - s * 0.3), (x + s * 1.25, y - s * 0.22)]), paint("#3a2a1a", a))
    circle(c, x + s * 1.0, y - s * 0.45, s * 0.07, "#000000", a)
    c.drawPath(poly([(x - s * 0.9, y), (x - s * 1.6, y - s * 0.3), (x - s * 1.6, y + s * 0.2)]), paint("#8a5a33", a))
    c.drawPath(poly([(x - s * 0.4, y - s * 0.2), (x + s * 0.4, y - s * 0.2), (x - s * 0.2, y - s * 0.2 - w * s * 1.2)]), paint("#6b4426", a))

def alligator(c, x, y, s, a=1.0, colr="#4d7a4a"):
    p = skia.Path(); p.moveTo(x - 2.2 * s, y)
    p.quadTo(x - 1.6 * s, y - 0.25 * s, x - 1.0 * s, y - 0.3 * s); p.quadTo(x, y - 0.5 * s, x + 1.0 * s, y - 0.35 * s)
    p.quadTo(x + 2.0 * s, y - 0.25 * s, x + 3.0 * s, y - 0.05 * s); p.quadTo(x + 2.0 * s, y + 0.05 * s, x + 1.0 * s, y + 0.15 * s)
    p.quadTo(x, y + 0.25 * s, x - 1.0 * s, y + 0.1 * s); p.lineTo(x - 2.2 * s, y + 0.08 * s); p.close()
    c.drawPath(p, paint(colr, a)); c.drawPath(p, paint(INK, a, stroke=0.04 * s))
    for k in range(9): c.drawPath(poly([(x - 0.8 * s + k * 0.35 * s, y - 0.38 * s + abs(k - 3) * 0.02 * s), (x - 0.65 * s + k * 0.35 * s, y - 0.5 * s + abs(k - 3) * 0.02 * s), (x - 0.5 * s + k * 0.35 * s, y - 0.37 * s + abs(k - 3) * 0.02 * s)]), paint(mix(colr, "#000000", 0.3), a))
    for dx in (-0.7, 0.8):
        line(c, x + dx * s, y + 0.12 * s, x + dx * s - 0.15 * s, y + 0.5 * s, colr, 0.16 * s, a)
    circle(c, x - 1.35 * s, y - 0.28 * s, 0.08 * s, "#f2e27a", a); circle(c, x - 1.35 * s, y - 0.28 * s, 0.035 * s, INK, a)

def loop_icon(c, x, y, r, t, a=1.0, colr=TEAL):
    """the motif in small: a circular one-way arrow with a moving parcel."""
    if a <= 0: return
    p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), -60, 300)
    c.drawPath(p, paint(colr, a, stroke=r * 0.16))
    an = math.radians(-60); arrowhead(c, x + math.cos(an) * r, y + math.sin(an) * r, an + math.pi / 2, r * 0.32, colr, a)
    q = (t * 0.5) % 1; an = math.radians(-60 + 300 * q)
    circle(c, x + math.cos(an) * r, y + math.sin(an) * r, r * 0.16, YEL, a); circle(c, x + math.cos(an) * r, y + math.sin(an) * r, r * 0.16, INK, a, stroke=r * 0.04)

def inout_icon(c, x, y, r, t, a=1.0, colr=CORAL):
    if a <= 0: return
    ph = math.sin(t * 2.2)
    line(c, x - r, y, x + r, y, colr, r * 0.16, a)
    arrowhead(c, x - r, y, math.pi, r * 0.35, colr, a); arrowhead(c, x + r, y, 0, r * 0.35, colr, a)
    circle(c, x + ph * r * 0.7, y, r * 0.16, STALE, a); circle(c, x + ph * r * 0.7, y, r * 0.16, INK, a, stroke=r * 0.04)

# ------------------------------------------------------------------ title / card / end
def motif(c, W, H, t, S, cx, cy, s):
    u = S.u * s * (1.15 if S.P else 1.0)
    torso(c, cx - 330 * u, cy + 40 * u, 120 * u, t, breath=0.5 + 0.5 * math.sin(t * 2.0))
    tidal_arrows(c, cx - 330 * u, cy + 40 * u - 2.5 * 120 * u, 120 * u, t)
    bird_body(c, cx + 300 * u, cy + 40 * u, 140 * u, t, glow_lung=1.0)
    loop_icon(c, cx + 300 * u, cy - 260 * u, 55 * u, t)
    T(c, "VS", cx, cy, 70 * u, 1.0, INK, 1.0)

def lg8_title(c, W, H, t, S):
    u = S.u; o = S.opts; bg(c, W, H, t)
    motif(c, W, H, t, S, W / 2, (0.38 if not S.P else 0.38) * H, 0.95 if not S.P else 0.7)
    p1 = prog(t, 0.15, 0.4); p2 = prog(t, 0.6, 0.4)
    sz = fit(o["l1"], W * 0.9, 100 * u, 900); yy = 0.76 * H if not S.P else 0.62 * H
    text(c, o["l1"], W / 2, yy + (1 - eout(p1)) * 30 * u, sz, INK, p1, w=900, stroke=8 * u, stroke_col="#fffaf2")
    text(c, o["l1"], W / 2, yy + (1 - eout(p1)) * 30 * u, sz, INK, p1, w=900)
    sz2 = fit(o["l2"], W * 0.9, 125 * u, 900)
    text(c, o["l2"], W / 2, yy + 130 * u + (1 - eout(p2)) * 30 * u, sz2, CORAL, p2, w=900, stroke=10 * u, stroke_col=INK)

def lg8_card(c, W, H, t, S):
    u = S.u; o = S.opts; txt = o["text"]; bg(c, W, H, t)
    c.save(); z = 1 + 0.05 * t / S.dur; c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
    with Layer(c, 0.28):
        loop_icon(c, W / 2, H / 2, 300 * u, t, colr=TEAL_L)
    big = 170 * u; p = eout(prog(t, 0.0, 0.35))
    sz = fit(txt, W * 0.86, big, 900)
    chip(c, o.get("label", ""), W / 2, H / 2 - 150 * u, prog(t, 0.05, 0.4), 30 * u, bg=INK)
    text(c, txt, W / 2, H / 2 + (1 - p) * 40 * u, sz, CORAL, p, w=900, stroke=12 * u, stroke_col=INK)
    lw = W * 0.3 * eout(prog(t, 0.2, 0.6)); line(c, W / 2 - lw / 2, H / 2 + 120 * u, W / 2 + lw / 2, H / 2 + 120 * u, TEAL, 8 * u)
    c.restore()

def lg8_end(c, W, H, t, S):
    u = S.u; o = S.opts; bg(c, W, H, t)
    motif(c, W, H, t, S, W / 2, 0.63 * H, 0.75)
    p = prog(t, 0.2, 0.5); sz = fit(o["q"], W * 0.9, 96 * u, 900)
    text(c, o["q"], W / 2, 0.16 * H, sz, CORAL, p, w=900, stroke=10 * u, stroke_col=INK)
    text(c, "Tell me in the comments", W / 2, 0.27 * H, 44 * u, INK, prog(t, 0.6, 0.5), w=700, fam="Inter")

def lg8_endshort(c, W, H, t, S):
    u = S.u; o = S.opts; look = "dawn" if o.get("look") == "goose" else "paper"
    bg(c, W, H, t, look)
    if look == "dawn":
        goose(c, W / 2 - 40 * u, 0.36 * H, 120 * u, t)
        loop_icon(c, W / 2, 0.50 * H, 70 * u, t, colr=GOLD)
    else:
        motif(c, W, H, t, S, W / 2, 0.44 * H, 0.62)
    p = prog(t, 0.1, 0.4); sz = fit(o["top"], W * 0.9, 100 * u, 900)
    text(c, o["top"], W / 2, 0.21 * H, sz, "#ffffff", p, w=900, stroke=12 * u, stroke_col=INK)
    text(c, o["top"], W / 2, 0.21 * H, sz, "#ffffff", p, w=900)
    chip(c, "FULL VIDEO ON THE CHANNEL", W / 2, 0.14 * H, vis(t, S.lt(0, 0.4)), 44 * u, bg=ACCENT, fg=INK, a=1)

# ------------------------------------------------------------------ altitude ladder helper
def alt_y(m, y0=980, y1=140, top=12000): return y0 - (y0 - y1) * m / top

def ladder(c, ts, x, a=1.0, top=12000, y0=980, y1=140, step=2000):
    line(c, x, y0, x, y1 - 20, INK, 4, a)
    for m in range(0, top + 1, step):
        yy = alt_y(m, y0, y1, top); line(c, x - 14, yy, x + 14, yy, INK, 3, a)
        T(c, f"{m // 1000} KM" if m else "SEA LEVEL", x - 30, yy, 22, ts, INK2, a, w=700, fam="Inter", align="r", maxw=300)

# ================================================================== PANELS
# hook ----------------------------------------------------------------
@panel
def p_jet(c, ts, lt, d, t, S):
    ladder(c, ts, 230)
    mountain(c, 1250, 980, 1100, 980 - alt_y(8849), colr="#8a90ad")
    line(c, 1250, alt_y(8849), 1560, alt_y(8849), INK2, 2, 0.8, dash=([10, 8], 0))
    C(c, "EVEREST 8,849 M", 1560, alt_y(8849), vis(lt, 1.0), ts, size=26, align="l") if not S.P else C(c, "EVEREST", 1500, alt_y(8849) + 70, vis(lt, 1.0), ts, size=26)
    ya = alt_y(11300); line(c, 260, ya, 1880, ya, CORAL, 3, 0.7, dash=([16, 10], 0))
    x = lerp(300, 1500, eout(prog(lt, 0.0, d * 0.9)))
    airliner(c, x, ya - 10, 130)
    C(c, "29 NOV 1973 · ABOVE IVORY COAST", 960, 70, vis(lt, 0.4), ts, size=32, yellow=True)
    C(c, "≈11,300 M", x, ya - 120, vis(lt, 1.2), ts, size=30, dot=CORAL)

@panel
def p_hit(c, ts, lt, d, t, S):
    q = eout(prog(lt, 0.2, 1.4)); hit = prog(lt, 1.5, 0.25)
    airliner(c, 960, 430, 300, engine_flash=hit * (1 - prog(lt, 2.2, 1.0)))
    if hit < 1: vulture(c, lerp(1700, 1030, q), lerp(820, 520, q), 140 * (0.6 + 0.4 * q), ang=-8)
    C(c, "A RÜPPELL'S VULTURE", 960, 860, vis(lt, 1.7), ts, size=40, yellow=True)
    NOTE(c, "SCHEMATIC", 1780, 1040, ts) if not S.P else None

@panel
def p_thin(c, ts, lt, d, t, S):
    for k, (lab, frac, colr) in enumerate((("SEA LEVEL", 1.0, TEAL), ("11,300 M", 0.21, CORAL))):
        x = 700 + k * 520; q = eout(prog(lt, 0.3 + k * 0.6, 1.0)); h = 600 * frac * q
        rrect(c, x - 110, 900 - 600, 220, 600, 20, "#ffffff", 0.6); rrect(c, x - 110, 900 - h, 220, h, 20, colr)
        rrect(c, x - 110, 900 - 600, 220, 600, 20, INK, stroke=4)
        T(c, lab, x, 960, 34, ts, INK, vis(lt, 0.3 + k * 0.6), maxw=500)
        T(c, "100%" if k == 0 else "≈22%", x, 900 - h - 50, 52, ts, colr, vis(lt, 0.8 + k * 0.6), maxw=400)
    C(c, "AIR PRESSURE", 960, 140, vis(lt, 0.2), ts, size=34)
    C(c, "THE PLANE LANDED SAFELY", 1550, 420, vis(lt, d * 0.55), ts, size=28, dot=GREEN)

@panel
def p_lungs(c, ts, lt, d, t, S):
    torso(c, 560, 640, 170, t, breath=0.5 + 0.5 * math.sin(t * 2.0), a=vis(lt, 0.1))
    tidal_arrows(c, 560, 640 - 2.5 * 170, 170, t, vis(lt, 0.3))
    bird_body(c, 1390, 600, 190, t, a=vis(lt, 0.6), glow_lung=1)
    loop_icon(c, 1390, 230, 70, t, vis(lt, 0.9))
    T(c, "YOU", 560, 1000, 50, ts, CORAL, vis(lt, 0.3)); T(c, "A BIRD", 1390, 1000, 50, ts, TEAL, vis(lt, 0.7))
    T(c, "?", 960, 560, 200, ts, INK, vis(lt, d * 0.5))

def lg8_hook(c, W, H, t, S):
    go(c, W, H, t, S, lsched(S, ["jet", "hit", "thin", "lungs"]))

# human --------------------------------------------------------------
@panel
def p_breath(c, ts, lt, d, t, S):
    torso(c, 960, 720, 190, t, breath=0.5 + 0.5 * math.sin(lt * 2.0 - 1.5))
    tidal_arrows(c, 960, 720 - 2.5 * 190, 190, lt)
    C(c, "TAKE A BREATH", 960, 70, vis(lt, 0.3), ts, size=34, yellow=True)

def airway_tree(c, x, y, ang, L, depth, w, a, grow):
    if depth == 0 or grow <= 0: return []
    g = clamp(grow); x1 = x + math.cos(ang) * L * g; y1 = y + math.sin(ang) * L * g
    line(c, x, y, x1, y1, CORAL, w, a); ends = []
    if grow < 1: return ends
    if depth == 1: return [(x1, y1)]
    for da in (-0.45, 0.45):
        ends += airway_tree(c, x1, y1, ang + da, L * 0.72, depth - 1, w * 0.72, a, grow * 1.0)
    return ends

@panel
def p_tree(c, ts, lt, d, t, S):
    g = prog(lt, 0.2, 2.0)
    line(c, 700, 110, 700, 300, INK, 22); line(c, 700, 110, 700, 300, CORAL_L, 12)
    ends = airway_tree(c, 700, 300, math.pi / 2, 170, 5, 14, 1.0, g * 1.0 if g < 1 else 1.0)
    q = prog(lt, 1.6, 0.8)
    for (ex, ey) in ends:
        for k in range(4):
            an = k * 1.6 + ex * 0.01
            circle(c, ex + math.cos(an) * 14, ey + math.sin(an) * 14, 14 * eback(q), CORAL_L, q); circle(c, ex + math.cos(an) * 14, ey + math.sin(an) * 14, 14 * eback(q), INK, q, stroke=2)
    # zoom bubble
    z = vis(lt, d * 0.35)
    if z > 0:
        circle(c, 1450, 520, 300, "#ffffff", 0.9 * z); circle(c, 1450, 520, 300, INK, z, stroke=5)
        rng = random.Random(4)
        for k in range(18):
            an = rng.random() * 6.28; r = rng.random() ** 0.6 * 200
            circle(c, 1450 + math.cos(an) * r, 520 + math.sin(an) * r, 48, CORAL_L, z); circle(c, 1450 + math.cos(an) * r, 520 + math.sin(an) * r, 48, INK, z, stroke=3)
            circle(c, 1450 + math.cos(an) * r - 12, 520 + math.sin(an) * r - 12, 10, "#ffffff", 0.6 * z)
        T(c, "ALVEOLI", 1450, 880, 46, ts, CORAL, z, maxw=600)
    C(c, "≈480 MILLION ALVEOLI", 960, 1010 if not S.P else 980, vis(lt, d * 0.6), ts, size=36, yellow=True)
    NOTE(c, "OCHS ET AL. 2004", 1700, 1050, ts, vis(lt, d * 0.6)) if not S.P else None

@panel
def p_tidal(c, ts, lt, d, t, S):
    ph = (lt / 3.2) % 1; br = math.sin(math.pi * ph)
    torso(c, 760, 720, 190, t, breath=br)
    tidal_arrows(c, 760, 720 - 2.5 * 190, 190, lt, period=3.2)
    inn = ph < 0.5
    T(c, "IN" if inn else "OUT", 1380, 420, 120, ts, CORAL, 1.0, maxw=500)
    C(c, "TIDAL BREATHING", 1380, 620, vis(lt, d * 0.55), ts, size=40, yellow=True)
    C(c, "SAME WAY IN AND OUT", 1380, 730, vis(lt, d * 0.7), ts, size=30, dot=CORAL)
    if vis(lt, d * 0.2) > 0:
        T(c, "DIAPHRAGM", 760 + 330, 720 + 0.1 * 190, 26, ts, CORAL, vis(lt, d * 0.2), w=800, fam="Inter", maxw=400)

@panel
def p_court(c, ts, lt, d, t, S):
    k = 52.0; cw, chh = 23.77 * k, 8.23 * k
    x0, y0 = 960 - cw / 2, 260
    q = vis(lt, 0.2)
    rect(c, x0, y0, cw, chh, "#4f9a6a", 0.8 * q); rect(c, x0, y0, cw, chh, "#ffffff", q, stroke=5)
    line(c, 960, y0, 960, y0 + chh, "#ffffff", 5, q); line(c, x0 + 6.4 * k, y0, x0 + 6.4 * k, y0 + chh, "#ffffff", 3, q)
    line(c, x0 + cw - 6.4 * k, y0, x0 + cw - 6.4 * k, y0 + chh, "#ffffff", 3, q); line(c, x0 + 6.4 * k, y0 + chh / 2, x0 + cw - 6.4 * k, y0 + chh / 2, "#ffffff", 3, q)
    C(c, "SINGLES COURT ≈196 M²", 960, y0 - 60, q, ts, size=30)
    stamp(c, "MYTH", 1500, 220, prog(lt, 1.4, 0.35), 1.0 * ts, color=RED, size=90, rot=-10)
    q2 = vis(lt, d * 0.45)
    for a_, colr, lab in ((140, CORAL_L, "140 M²"), (70, CORAL, "70 M²")):
        wd = a_ / 8.23 * k * eout(q2)
        rect(c, x0, y0, wd, chh, colr, 0.85 * q2); rect(c, x0, y0, wd, chh, INK, q2, stroke=3)
        T(c, lab, x0 + a_ / 8.23 * k - 70, y0 + chh + 40, 34, ts, INK, q2, maxw=300)
    C(c, "REAL ESTIMATES: 70–140 M²", 960, 860, vis(lt, d * 0.6), ts, size=32, yellow=True)
    NOTE(c, "RAO & JOHNCY 2022 REVIEW · AREAS TO SCALE", 960, 950, ts, vis(lt, d * 0.6)) if not S.P else None

@panel
def p_fold(c, ts, lt, d, t, S):
    torso(c, 960, 620, 230, t, breath=0.6 + 0.2 * math.sin(t * 2))
    for k in range(40):
        rng = random.Random(k); x = 960 + (rng.random() - 0.5) * 420 * (1 if rng.random() < 0.5 else 1); y = 500 + rng.random() * 260
        if abs(x - 960) < 40: continue
        circle(c, x, y, 9, "#ffffff", 0.45 * vis(lt, 0.2))
    C(c, "ALL FOLDED UP INSIDE YOU", 960, 1010, vis(lt, 0.3), ts, size=34, yellow=True)

def lg8_human(c, W, H, t, S):
    go(c, W, H, t, S, lsched(S, ["breath", "tree", "tidal", "court", "fold"]))

# dead space ---------------------------------------------------------
@panel
def p_dead(c, ts, lt, d, t, S):
    # airway tube from mouth (left) to alveoli (right)
    y = 420; x0, x1 = 230, 1350
    rrect(c, x0, y - 55, x1 - x0, 110, 55, "#ffffff", 0.8); rrect(c, x0, y - 55, x1 - x0, 110, 55, INK, stroke=5)
    for k in range(5):
        circle(c, x1 + 60 + (k % 2) * 70, y - 130 + k * 65, 55, CORAL_L); circle(c, x1 + 60 + (k % 2) * 70, y - 130 + k * 65, 55, INK, stroke=4)
    T(c, "MOUTH", x0, y - 110, 30, ts, INK2, 1, w=700, fam="Inter", maxw=300)
    T(c, "ALVEOLI", x1 + 100, y + 230, 30, ts, CORAL, 1, w=800, fam="Inter", maxw=400)
    ph = (lt / 4.0) % 1; inn = ph < 0.5; f = eout((ph * 2) % 1)
    fill = f if inn else 1 - f
    # dead-space slice (grey, near mouth) and useful air (coral, deeper)
    w_dead = (x1 - x0) * 0.98
    head = x0 + 20 + w_dead * fill
    if head > x0 + 30:
        rrect(c, x0 + 10, y - 40, head - x0 - 10, 80, 40, STALE, 0.85)
        useful = max(0, fill - 0.3) / 0.7
        if useful > 0:
            for k in range(int(30 * useful)):
                rng = random.Random(k)
                circle(c, x1 + 60 + rng.uniform(-40, 110), y - 150 + rng.uniform(0, 300), 10, CORAL, 0.8)
    T(c, "IN" if inn else "OUT", 790, y - 120, 60, ts, CORAL, 1.0, maxw=300)
    # bar
    q = vis(lt, d * 0.25)
    bx, by, bw = 360, 760, 1200
    rrect(c, bx, by, bw, 90, 20, CORAL, q); rrect(c, bx, by, bw * 0.3, 90, 20, STALE, q)
    rrect(c, bx, by, bw, 90, 20, INK, q, stroke=4)
    T(c, "150 ML DEAD SPACE", bx + bw * 0.15, by + 45, 28, ts, "#ffffff", q, maxw=bw * 0.28, stroke_col=INK)
    T(c, "REACHES THE ALVEOLI", bx + bw * 0.65, by + 45, 30, ts, "#ffffff", q, maxw=bw * 0.6, stroke_col=INK)
    C(c, "ONE ≈500 ML BREATH", 960, by - 60, q, ts, size=28)
    C(c, "≈30% OF EVERY BREATH", 960, 960 if not S.P else 980, vis(lt, d * 0.6), ts, size=36, yellow=True)

@panel
def p_stale(c, ts, lt, d, t, S):
    torso(c, 760, 640, 210, t, breath=0.2 + 0.25 * math.sin(lt * 2), diaphragm=True, lung_col="#cfc4bb")
    rng = random.Random(9)
    for k in range(60):
        x = 760 + (rng.random() - 0.5) * 380; y = 420 + rng.random() * 280
        if abs(x - 760) < 50: continue
        colr = CORAL if (k + int(lt * 2)) % 3 == 0 else STALE
        circle(c, x + math.sin(t * 2 + k) * 6, y + math.cos(t * 1.7 + k) * 6, 9, colr, 0.9)
    C(c, "NEVER FULLY EMPTY", 1400, 400, vis(lt, 0.3), ts, size=34)
    C(c, "FRESH + STALE AIR MIX", 1400, 520, vis(lt, d * 0.5), ts, size=32, dot=STALE)

@panel
def p_door(c, ts, lt, d, t, S):
    rrect(c, 560, 250, 800, 560, 20, "#fff6ea"); rrect(c, 560, 250, 800, 560, 20, INK, stroke=6)
    rect(c, 540, 520, 40, 200, "#c98a5a"); rect(c, 540, 520, 40, 200, INK, stroke=4)
    for k in range(14):
        ph = (t * 0.35 + k / 14) % 1; inn = int(t * 0.35 * 2 + k) % 2 == 0
        x = lerp(380, 900, ph) if inn else lerp(900, 380, ph)
        circle(c, x, 560 + (k % 5) * 30, 10, CORAL if inn else STALE, 0.85)
    T(c, "ONE DOOR", 960, 900, 60, ts, CORAL, vis(lt, 0.3), maxw=700)
    C(c, "IN AND OUT THE SAME WAY", 960, 1000, vis(lt, d * 0.45), ts, size=30)

def lg8_dead(c, W, H, t, S):
    go(c, W, H, t, S, lsched(S, ["dead", "stale", "door"], [0, 2, 3]))
PANELS["tidal"] = PANELS["tidal"]

# bird ---------------------------------------------------------------
@panel
def p_birdin(c, ts, lt, d, t, S):
    bird_body(c, 1020, 560, 250, t, lung=vis(lt, 0.0) > 0, glow_lung=0)
    C(c, "COMPLETELY DIFFERENT", 960, 90, vis(lt, 0.3), ts, size=34, yellow=True)

@panel
def p_stiff(c, ts, lt, d, t, S):
    bird_body(c, 1020, 560, 250, t, sacs=False, glow_lung=0.6 + 0.4 * math.sin(t * 3))
    C(c, "SMALL, STIFF LUNGS", 1500, 160, vis(lt, 0.3), ts, size=34, dot=BLUNG)
    C(c, "CONSTANT VOLUME", 1500, 270, vis(lt, d * 0.5), ts, size=30)
    arrow(c, 1400, 320, 1160, 420, INK, 5, vis(lt, 0.5))

@panel
def p_sacs(c, ts, lt, d, t, S):
    bird_body(c, 1020, 560, 250, t, glow_lung=0.3)
    n = int(clamp(lt / max(0.5, d * 0.45)) * 9)
    C(c, f"AIR SACS: {max(1, n)}", 1500, 830, vis(lt, 0.3), ts, size=36, dot=SKY)
    q = vis(lt, d * 0.55)
    if q > 0:
        bx, by = 1400, 140
        T(c, "TOTAL BREATHING VOLUME", 1400, 120, 26, ts, INK, q, w=800, fam="Inter", maxw=800)
        for k, (lab, f, colr) in enumerate((("MAMMAL", 0.5, CORAL), ("BIRD", 1.0, SKY_D))):
            w = 420 * f * eout(prog(lt, d * 0.55 + k * 0.3, 0.6))
            rrect(c, 1180, 170 + k * 70, w, 46, 12, colr, q)
            T(c, lab, 1170, 193 + k * 70, 24, ts, INK, q, w=800, fam="Inter", align="r", maxw=200)
        T(c, "≈2×", 1680, 270, 60, ts, SKY_D, q, maxw=200)

@panel
def p_bellows(c, ts, lt, d, t, S):
    ph = (lt / 3.0) % 1; inn = ph < 0.5; q = math.sin(math.pi * ph)
    s = 250; x, y = 1020, 560
    sw = 0.06 * s * math.sin(2 * math.pi * ph)
    c.save(); c.translate(0, sw)
    bird_body(c, x, y, s, t, sac_inf=(q, q), glow_lung=0.3)
    c.restore()
    rrect(c, x - 1.0 * s, y + 0.75 * s + sw, 1.4 * s, 0.1 * s, 0.05 * s, BONE); rrect(c, x - 1.0 * s, y + 0.75 * s + sw, 1.4 * s, 0.1 * s, 0.05 * s, INK, stroke=3)
    T(c, "BREASTBONE", x - 0.3 * s, y + 1.05 * s + sw, 26, ts, INK2, 1, w=700, fam="Inter", maxw=400)
    C(c, "NO DIAPHRAGM", 1500, 160, vis(lt, 0.3), ts, size=34, dot=CORAL)
    T(c, "IN: SACS FILL" if inn else "OUT: SACS SQUEEZED", 1500, 270, 34, ts, SKY_D, 1, maxw=650)

def lg8_bird(c, W, H, t, S):
    go(c, W, H, t, S, lsched(S, ["birdin", "stiff", "sacs", "bellows"]))

# the loop (motif) ----------------------------------------------------
LOOP_IN1 = [(470, 225), (640, 320), (700, 500), (950, 540), (1200, 610), (1340, 690)]
LOOP_OUT1 = [(1340, 690), (1380, 520), (1300, 420), (1230, 395), (760, 395)]
LOOP_IN2 = [(760, 395), (690, 500), (640, 660)]
LOOP_OUT2 = [(640, 660), (560, 520), (640, 320), (470, 225)]
STEPS = [("BREATH 1 · IN", LOOP_IN1, 1), ("BREATH 1 · OUT", LOOP_OUT1, 0), ("BREATH 2 · IN", LOOP_IN2, 1), ("BREATH 2 · OUT", LOOP_OUT2, 0)]

def loop_diagram(c, ts, t, step, sf, oneway=0.0, labels=1.0, parcel=True):
    """step 0..3 = which leg the parcel is on; sf 0..1 progress within it; oneway shows the continuous teal stream."""
    inn = STEPS[step][2] if step >= 0 else 1
    inf = (eout(sf) if inn else 1 - eout(sf)) if step >= 0 else 0.5 + 0.5 * math.sin(t * 2)
    with Layer(c, 0.35):
        bird_body(c, 1060, 600, 290, t, lung=False, sacs=False, ghost=True)
    # sacs
    for (cx, cy, rx, ry, lab, lx) in ((640, 700, 170, 140, "FRONT AIR SACS", 640), (1340, 720, 230, 170, "REAR AIR SACS", 1340)):
        f = 0.75 + 0.25 * inf
        oval(c, cx, cy, rx * f, ry * f, SKY, 0.6); oval(c, cx, cy, rx * f, ry * f, SKY_D, 1, stroke=5)
        T(c, lab, lx, cy + ry + 40, 28, ts, SKY_D, labels, w=800, fam="Inter", maxw=500)
    # lung
    rrect(c, 740, 350, 520, 90, 40, BLUNG); rrect(c, 740, 350, 520, 90, 40, INK, stroke=5)
    for k in range(4): line(c, 770, 365 + k * 20, 1230, 365 + k * 20, "#ffffff", 3, 0.7)
    T(c, "LUNG (STIFF)", 1000, 310, 30, ts, INK, labels, w=800, fam="Inter", maxw=500)
    # tubes
    for pts in (LOOP_IN1, LOOP_OUT1, LOOP_IN2, LOOP_OUT2):
        c.drawPath(smooth_path(pts), paint(INK, 0.25, stroke=26)); c.drawPath(smooth_path(pts), paint("#ffffff", 0.7, stroke=16))
    T(c, "IN / OUT", 330, 260, 28, ts, INK2, labels, w=800, fam="Inter", maxw=300)
    if oneway > 0:
        particles_on(c, [(1230, 395), (760, 395)], t, 16, TEAL, 11, oneway, speed=0.5)
        for k in range(3): arrowhead(c, 1150 - k * 160, 395, math.pi, 22, TEAL, oneway)
    if parcel and step >= 0:
        pts = STEPS[step][1]; x, y = along(pts, ease(sf))
        circle(c, x, y, 40, YEL, 0.35, blur=14); circle(c, x, y, 24, YEL); circle(c, x, y, 24, INK, stroke=4)
        # trail
        for k in range(1, 6):
            xx, yy = along(pts, ease(max(0, sf - k * 0.04))); circle(c, xx, yy, 24 - k * 3.5, YEL, 0.5 - k * 0.08)

@panel
def p_loop(c, ts, lt, d, t, S):
    n = S.n(); t_abs = t
    if n >= 6:  # long-form: one leg per narration line 1..4, line 5 = one-way summary
        step, sf = -1, 0.0
        for k in range(4):
            a, b = S.ls(k + 1), S.le(k + 1)
            if t_abs >= a: step, sf = k, clamp((t_abs - a) / max(0.5, b - a))
        oneway = vis(t_abs, S.ls(5)); parcel = t_abs < S.ls(5) + 0.4 or True
        if t_abs >= S.ls(5):  # loop the parcel continuously during the summary line
            q = ((t_abs - S.ls(5)) / 2.0) % 4; step, sf = int(q), q % 1
    else:  # Shorts: the four legs run in the first line, then loop
        L0 = max(2.0, S.le(0) - S.ls(0)); q = ((t_abs - S.ls(0)) / (L0 / 4)) % 4 if t_abs > S.ls(0) else 0
        step, sf = int(q), q % 1; oneway = vis(t_abs, S.ls(0) + L0 * 0.5)
    loop_diagram(c, ts, t, step, sf, oneway=oneway)
    if step >= 0:
        C(c, STEPS[step][0], 960, 80, 1.0, ts, size=38, yellow=True)
    else:
        C(c, "FOLLOW ONE BREATH OF AIR", 960, 80, vis(lt, 0.3), ts, size=36, yellow=True)
    if oneway > 0:
        C(c, "ONE WAY · IN OR OUT", 1560, 180, oneway, ts, size=32, dot=TEAL) if not S.P else C(c, "ONE WAY", 1500, 200, oneway, ts, size=32, dot=TEAL)

def lg8_loop(c, W, H, t, S):
    go(c, W, H, t, S, [(0.0, "loop")])

# tubes --------------------------------------------------------------
@panel
def p_para(c, ts, lt, d, t, S):
    y = 520
    rrect(c, 200, y - 90, 1520, 180, 90, "#ffe9ef"); rrect(c, 200, y - 90, 1520, 180, 90, INK, stroke=5)
    particles_on(c, [(1700, y), (220, y)], t, 30, TEAL, 10, 1.0, speed=0.25)
    q = prog(lt, 0.8, 1.5)
    for k in range(12):
        x = 300 + k * 120
        for sd in (-1, 1):
            L = 160 * eout(q)
            p = skia.Path(); p.moveTo(x, y + sd * 90)
            p.cubicTo(x + 30, y + sd * (90 + L * 0.4), x - 30, y + sd * (90 + L * 0.7), x + 10, y + sd * (90 + L))
            c.drawPath(p, paint(TEAL, 0.8, stroke=10))
    C(c, "PARABRONCHI", 960, 140, vis(lt, 0.3), ts, size=38, yellow=True)
    C(c, "+ TINY AIR CAPILLARIES", 960, 960, vis(lt, d * 0.45), ts, size=30, dot=TEAL)
    NOTE(c, "SCHEMATIC", 1780, 1050, ts) if not S.P else None

@panel
def p_cross(c, ts, lt, d, t, S):
    y = 520
    rrect(c, 160, y - 70, 1600, 140, 70, "#e6faf8"); rrect(c, 160, y - 70, 1600, 140, 70, INK, stroke=5)
    particles_on(c, [(1740, y), (180, y)], t, 34, TEAL, 10, 1.0, speed=0.2)
    T(c, "AIR", 1700, y - 120, 40, ts, TEAL, 1, maxw=200); arrowhead(c, 1600, y - 120, math.pi, 22, TEAL)
    q = prog(lt, 0.4, 1.2)
    for k in range(7):
        x = 280 + k * 200
        line(c, x, 200, x, 840, PLUM, 26, eout(q))
        # blood colour: dark plum above, bright red below (picked up oxygen)
        c.drawLine(x, y + 40, x, 840, paint(shader=lin(x, y - 40, x, y + 120, [(0, PLUM, 1), (1, BLOOD, 1)]), stroke=26, a=eout(q)))
        for j in range(3):
            yy = 200 + ((t * 120 + j * 220 + k * 40) % 640)
            circle(c, x, yy, 13, BLOOD if yy > y else PLUM, eout(q)); circle(c, x, yy, 13, INK, eout(q), stroke=2)
    T(c, "BLOOD", 280, 160, 34, ts, PLUM, eout(q), maxw=300)
    C(c, "CROSS-CURRENT EXCHANGE", 960, 960, vis(lt, d * 0.35), ts, size=34, yellow=True)
    NOTE(c, "SCHEMATIC", 1780, 1050, ts) if not S.P else None

@panel
def p_wall(c, ts, lt, d, t, S):
    for k, (lab, um, colr) in enumerate((("MAMMAL", 0.47, CORAL), ("BIRD", 0.19, TEAL))):
        x = 650 + k * 620; q = eout(prog(lt, 0.4 + k * 0.6, 0.8))
        rect(c, x - 220, 230, 440, 560, "#e6f3ff", 0.8)
        rect(c, x - 220, 520 - 400 * um / 0.47 / 2 * 0.6, 440, 400 * um / 0.47 * 0.6 * q, colr)
        rect(c, x - 220, 230, 440, 560, INK, stroke=4)
        T(c, "AIR", x, 280, 28, ts, INK2, 1, w=700, fam="Inter", maxw=200); T(c, "BLOOD", x, 750, 28, ts, BLOOD, 1, w=700, fam="Inter", maxw=300)
        T(c, lab, x, 860, 44, ts, colr, vis(lt, 0.3 + k * 0.6), maxw=500)
        T(c, f"≈{um} µm", x, 930, 36, ts, INK, vis(lt, 0.6 + k * 0.6), maxw=400)
    C(c, "THE AIR–BLOOD WALL", 960, 120, vis(lt, 0.2), ts, size=36)
    C(c, "≈2.5× THINNER", 1560, 420, vis(lt, d * 0.6), ts, size=32, yellow=True)
    NOTE(c, "AVERAGES, WEST 2009 · NOT TO SCALE", 960, 1030, ts, vis(lt, 0.5)) if not S.P else None

@panel
def p_bones(c, ts, lt, d, t, S):
    # hollow bone cross-section with struts
    q = eout(prog(lt, 0.2, 1.0))
    rrect(c, 260, 400, 1400 * q, 260, 130, BONE); rrect(c, 260, 400, 1400 * q, 260, 130, INK, stroke=6)
    rrect(c, 300, 435, max(0, 1400 * q - 80), 190, 95, SKY, 0.6)
    for k in range(9):
        x = 400 + k * 140
        if x < 260 + 1400 * q - 80:
            line(c, x, 440, x + 70, 620, BONE, 16); line(c, x + 70, 440, x, 620, BONE, 12)
    particles_on(c, [(320, 530), (1600, 530)], t, 14, TEAL, 8, q, speed=0.15)
    C(c, "HOLLOW, AIR-FILLED BONE", 960, 250, vis(lt, 0.4), ts, size=36, yellow=True)
    C(c, "CONNECTED TO THE AIR SACS", 960, 800, vis(lt, d * 0.45), ts, size=30, dot=SKY)
    NOTE(c, "SCHEMATIC", 1780, 1050, ts) if not S.P else None

def lg8_tubes(c, W, H, t, S):
    go(c, W, H, t, S, lsched(S, ["para", "cross", "wall", "bones"]))

# altitude -----------------------------------------------------------
@panel
def p_tucker(c, ts, lt, d, t, S):
    rrect(c, 360, 200, 1200, 640, 40, "#eaf6ff", 0.85); rrect(c, 360, 200, 1200, 640, 40, INK, stroke=6)
    for k in range(6): line(c, 400 + k * 220, 210, 360 + k * 220, 830, "#ffffff", 8, 0.6)
    gq = eout(prog(lt, 0.2, 1.6))
    gauge(c, 1700, 330, 110, 0.75 * gq, "", 1.0 * ts, valtxt=None, colr=CORAL)
    T(c, "≈6,100 M", 1700, 500, 34, ts, CORAL, vis(lt, 0.8), maxw=350)
    sl = vis(lt, S.ls(1) - S.ls(0) if S.n() > 1 else d * 0.45)
    mouse_icon(c, 700, 760, 70, asleep=sl + 0.001 if sl > 0 else 0.0, a=1.0)
    sparrow(c, 1200, 460 + math.sin(t * 3) * 20, 70, t)
    T(c, "MOUSE", 700, 900, 34, ts, INK2, 1, maxw=300) if not S.P else None
    C(c, "COMATOSE", 700, 600, sl, ts, size=30, dot=STALE)
    C(c, "STILL FLYING", 1200, 300, sl, ts, size=30, dot=GREEN)
    C(c, "TUCKER 1968 · SIMULATED ALTITUDE", 960, 120, vis(lt, 0.4), ts, size=30, yellow=True)

def lg8_alt(c, W, H, t, S):
    go(c, W, H, t, S, [(0.0, "tucker")])

HIMA = [(73.5, 35.5), (75.5, 34.2), (77.5, 32.5), (79.5, 30.9), (81.5, 29.9), (84.0, 28.7), (86.9, 27.99), (89.0, 27.8), (91.5, 27.8), (94.0, 28.4), (96.5, 29.0)]
MAPB = (62, 6, 110, 42)

@panel
def p_map(c, ts, lt, d, t, S):
    rr = geo.map_rect(MAPB, 960, 560, height=980)
    geo.draw_map(c, MAPB, rr, land="#efd9bd", sea="#bfe0f2", outline=INK, outline_w=1.5)
    rrect(c, *rr, 12, INK, 0.6, stroke=3)
    pts = [geo.lonlat_xy(lo, la, MAPB, rr) for lo, la in HIMA]
    c.drawPath(smooth_path(pts), paint("#8a7a9a", 0.55, stroke=46)); c.drawPath(smooth_path(pts), paint("#ffffff", 0.5, stroke=6, dash=([4, 18], 0)))
    ex, ey = geo.lonlat_xy(86.925, 27.988, MAPB, rr)
    circle(c, ex, ey, 12, CORAL); circle(c, ex, ey, 20 + 4 * math.sin(t * 4), CORAL, 1, stroke=4)
    C(c, "EVEREST", ex + 150, ey + 60, vis(lt, 0.8), ts, size=24)
    ix, iy = geo.lonlat_xy(79, 22, MAPB, rr); tx, ty = geo.lonlat_xy(88, 33.5, MAPB, rr); px_, py_ = geo.lonlat_xy(90, 37.5, MAPB, rr)
    T(c, "INDIA", ix, iy, 40, ts, INK, vis(lt, 0.3), maxw=400); T(c, "TIBETAN PLATEAU", px_, py_, 34, ts, INK, vis(lt, 0.6), maxw=600)
    T(c, "HIMALAYAS", pts[3][0] - 40, pts[3][1] - 70, 28, ts, "#6a5a7a", vis(lt, 0.5), maxw=400)
    q = eout(prog(lt, 1.0, 2.0))
    for k, off in enumerate((-2.5, 0, 2.5)):
        a0 = geo.lonlat_xy(80 + off, 23.5, MAPB, rr); a1 = geo.lonlat_xy(86 + off * 1.3, 33, MAPB, rr)
        if q > 0.02: arrow(c, a0[0], a0[1], lerp(a0[0], a1[0], q), lerp(a0[1], a1[1], q), TEAL, 7, 0.9, head=26)
    goose(c, lerp(ix, tx, q), lerp(iy, ty, q) - 40, 40, t, a=vis(lt, 1.0))
    C(c, "TWICE A YEAR", 1560, 860, vis(lt, d * 0.5), ts, size=30, yellow=True) if not S.P else C(c, "TWICE A YEAR", 960, 1000, vis(lt, d * 0.5), ts, size=30, yellow=True)
    NOTE(c, "HIMALAYA BAND SCHEMATIC", rr[0] + rr[2] - 220, rr[1] + rr[3] - 25, ts) if not S.P else None

@panel
def p_range(c, ts, lt, d, t, S):
    """side-profile mountains with a goose (CTA band 0.82H kept clear)."""
    for k, (x, w, h, colr) in enumerate(((420, 900, 420, "#a6a3c2"), (1000, 1100, 560, "#8a90ad"), (1560, 900, 380, "#a6a3c2"))):
        mountain(c, x, 800, w, h, colr=colr)
    goose(c, 600 + (lt * 40) % 700, 300 + math.sin(t * 1.5) * 15, 70, t)
    goose(c, 450 + (lt * 40) % 700, 340 + math.sin(t * 1.5 + 1) * 15, 55, t + 0.3)
    C(c, "THE BAR-HEADED GOOSE", 960, 110, vis(lt, 0.3), ts, size=36, yellow=True)

@panel
def p_climb(c, ts, lt, d, t, S):
    gx0, gy0, gw, gh = 360, 860, 1250, 640
    line(c, gx0, gy0, gx0 + gw, gy0, INK, 4); line(c, gx0, gy0, gx0, gy0 - gh, INK, 4)
    for m in (0, 2000, 4000, 6000):
        yy = gy0 - gh * m / 7000; line(c, gx0 - 10, yy, gx0 + gw, yy, INK, 1.5, 0.2)
        T(c, f"{m:,} M", gx0 - 20, yy, 24, ts, INK2, 1, w=700, fam="Inter", align="r", maxw=250)
    for h in (0, 2, 4, 6, 8):
        xx = gx0 + gw * h / 8; T(c, f"{h} H", xx, gy0 + 34, 24, ts, INK2, 1, w=700, fam="Inter", maxw=150)
    rect(c, gx0, gy0 - gh * 6000 / 7000, gw * 8 / 8, gh * 2000 / 7000, TEAL, 0.12)
    T(c, "4,000–6,000 M", gx0 + gw - 150, gy0 - gh * 5000 / 7000, 30, ts, TEAL, vis(lt, 1.0), maxw=400)
    q = eout(prog(lt, 0.3, d * 0.6))
    pts = [(gx0 + gw * (7.5 / 8) * k / 30, gy0 - gh * (5000 / 7000) * (k / 30) ** 0.85 - math.sin(k * 1.3) * 8) for k in range(31)]
    n = max(2, int(31 * q))
    c.drawPath(smooth_path(pts[:n]), paint(TEAL, 1, stroke=8))
    gx, gy = pts[n - 1]; goose(c, gx, gy - 30, 40, t)
    C(c, "SATELLITE TRACKING · HAWKES ET AL. 2011", 960, 110, vis(lt, 0.3), ts, size=28, yellow=True)
    C(c, "FLAPPING ALL THE WAY", 1350, 560, vis(lt, d * 0.4), ts, size=28, dot=TEAL)
    C(c, "EVEN AT NIGHT", 1350, 650, vis(lt, d * 0.65), ts, size=28, dot=INK2)
    NOTE(c, "SCHEMATIC CLIMB", gx0 + gw - 100, gy0 + 80, ts) if not S.P else None

@panel
def p_tunnel(c, ts, lt, d, t, S):
    rrect(c, 180, 260, 1560, 520, 260, "#e8f2f8"); rrect(c, 180, 260, 1560, 520, 260, INK, stroke=6)
    for k in range(10):
        y = 330 + k * 42; x = 1700 - ((t * 500 + k * 170) % 1400)
        line(c, x, y, x - 120, y, SKY_D, 3, 0.5)
    goose(c, 900, 520, 140, t, mask=True)
    C(c, "SIMULATED ≈9,000 M AIR", 960, 140, vis(lt, 0.4), ts, size=34, yellow=True)
    C(c, "METABOLISM SLOWS", 1450, 870, vis(lt, d * 0.55), ts, size=30, dot=TEAL)
    C(c, "MEIR ET AL. 2019", 470, 870, vis(lt, d * 0.3), ts, size=26)

@panel
def p_record(c, ts, lt, d, t, S):
    ladder(c, ts, 260)
    items = [(6100, "SPARROWS FLY (TUCKER, LAB)", 0.2), (8849, "EVEREST SUMMIT", 0.6), (9000, "GEESE IN WIND TUNNEL (SIMULATED)", 1.0), (11300, "RÜPPELL'S VULTURE · RECORD", 1.6)]
    mountain(c, 760, 980, 700, 980 - alt_y(8849), colr="#a6a3c2")
    for k, (m, lab, t0) in enumerate(items):
        yy = alt_y(m) + (28 if m == 8849 else (-28 if m == 9000 else 0)); q = vis(lt, t0)
        line(c, 280, alt_y(m), 1150, alt_y(m), [GREEN, INK, TEAL, CORAL][k], 3, q, dash=([12, 8], 0))
        C(c, lab, 1200, yy, q, ts, size=26, dot=[GREEN, INK, TEAL, CORAL][k], align="l")
    vulture(c, 1000, alt_y(11300) - 10, 70, a=vis(lt, 1.6))
    C(c, "GUINNESS WORLD RECORDS", 960, 1030, vis(lt, 2.0), ts, size=24, yellow=True) if not S.P else None

def lg8_geese(c, W, H, t, S):
    go(c, W, H, t, S, lsched(S, ["range", "map", "climb", "tunnel", "record"], [0, 1, 2, 3, 4]))

# your new body -------------------------------------------------------
@panel
def p_rebuild(c, ts, lt, d, t, S):
    n = S.n()
    def on(i): return clamp((t - S.ls(i) + 0.2) / 1.2) if i < n else 0
    br = 0.5 + 0.5 * math.sin(t * 2)
    rigid = on(1); sacs = on(2); dia = 1 - on(3); stern = on(3); bones = on(4); chest = on(5)
    torso(c, 1080 if not S.P else 960, 640, 230, t, breath=br, rigid=rigid, sacs=sacs, diaphragm=dia > 0.5, sternum=stern, bones=bones, chest=chest)
    bird_body(c, 1650, 230, 70, t, a=vis(lt, 0.2) * (1 - rigid * 0.5))
    if n >= 6:
        C(c, "STIFF LUNGS, FIXED TO RIBS", 230, 300, vis(t, S.ls(1) + 0.5), ts, size=26, dot=BLUNG, align="l") if not S.P else None
        C(c, "AIR SACS IN CHEST + BELLY", 230, 400, vis(t, S.ls(2) + 0.5), ts, size=26, dot=SKY, align="l") if not S.P else None
        C(c, "≈2× AIR (OUR ROUGH GUESS)", 230, 500, vis(t, S.ls(2) + 3.0), ts, size=26, yellow=True, align="l") if not S.P else None
        C(c, "ROCKING BREASTBONE", 230, 600, vis(t, S.ls(3) + 0.5), ts, size=26, dot=BONE, align="l") if not S.P else None
        C(c, "AIR IN SOME BONES", 230, 700, vis(t, S.ls(4) + 0.5), ts, size=26, dot=SKY_D, align="l") if not S.P else None
    C(c, "YOU, REBUILT", 960, 70, vis(lt, 0.3), ts, size=36, yellow=True)

def lg8_you(c, W, H, t, S):
    go(c, W, H, t, S, [(0.0, "rebuild")])

# everest -------------------------------------------------------------
@panel
def p_summit(c, ts, lt, d, t, S):
    mountain(c, 900, 1000, 1500, 760, colr="#8a90ad")
    for k in range(3):
        x = 1500; y = 300 + k * 0; r = 110
    donut(c, 1550, 330, 140, 0.33 * eout(prog(lt, 0.5, 1.5)), CORAL, 1.0, bg=INK)
    T(c, "≈1/3", 1550, 330, 64, ts, CORAL, vis(lt, 1.2), maxw=240)
    C(c, "OXYGEN PRESSURE vs SEA LEVEL", 1550, 540, vis(lt, 1.0), ts, size=26)
    C(c, "SUMMIT 8,849 M", 900, 160, vis(lt, 0.3), ts, size=32, yellow=True)

@panel
def p_1978(c, ts, lt, d, t, S):
    mountain(c, 960, 1000, 1500, 760, colr="#8a90ad")
    x, y = 960, 240
    line(c, x + 30, y + 10, x + 30, y - 110, INK, 6); c.drawPath(poly([(x + 30, y - 110), (x + 120, y - 85), (x + 30, y - 60)]), paint(CORAL))
    human(c, x - 10, y + 12, 110, colr=INK)
    C(c, "1978 · NO BOTTLED OXYGEN", 960, 520, vis(lt, 0.4), ts, size=34, yellow=True)
    C(c, "MESSNER & HABELER", 960, 630, vis(lt, 1.0), ts, size=30)
    C(c, "MOST CLIMBERS USE BOTTLED OXYGEN", 960, 80, vis(lt, 0.2), ts, size=26) if not S.P else None

@panel
def p_guess(c, ts, lt, d, t, S):
    for k, (lab, f, colr, icon) in enumerate((("YOUR LUNGS", 0.55, CORAL, 0), ("BIRD LUNGS", 0.8, TEAL, 1))):
        x = 620 + k * 680; q = eout(prog(lt, 0.4 + k * 0.6, 1.0))
        if icon == 0: inout_icon(c, x, 300, 80, t)
        else: loop_icon(c, x, 300, 80, t)
        rrect(c, x - 90, 450, 180, 420, 30, "#ffffff", 0.7); rrect(c, x - 90, 870 - 420 * f * q, 180, 420 * f * q, 30, colr)
        rrect(c, x - 90, 450, 180, 420, 30, INK, stroke=4)
        T(c, lab, x, 940, 36, ts, colr, 1, maxw=500)
    C(c, "OXYGEN PULLED FROM EACH BREATH", 960, 100, vis(lt, 0.2), ts, size=30)
    C(c, "OUR GUESS · ILLUSTRATIVE", 960, 1030, vis(lt, 0.8), ts, size=24, yellow=True) if not S.P else C(c, "OUR GUESS", 960, 190, vis(lt, 0.8), ts, size=26, yellow=True)

def chain(c, ts, t, lt, hi=None, a=1.0, labels=True):
    items = [("LUNGS", BLUNG), ("BLOOD", BLOOD), ("HEART", RED), ("MUSCLES", "#e86a6a")]
    for k, (lab, colr) in enumerate(items):
        x = 360 + k * 400; y = 520; q = vis(lt, 0.3 + k * 0.5)
        if k < 3: arrow(c, x + 110, y, x + 290, y, INK, 6, q * a, head=22)
        sc = 1.15 if hi == k else 1.0
        circle(c, x, y, 120 * sc, "#ffffff", 0.85 * q * a); circle(c, x, y, 120 * sc, colr if hi == k else INK, q * a, stroke=8 if hi == k else 4)
        if k == 0:
            lobe(c, x - 32, y, 30 * sc, 55 * sc, -1, BLUNG, q * a, detail=0); lobe(c, x + 32, y, 30 * sc, 55 * sc, 1, BLUNG, q * a, detail=0)
        elif k == 1: blood_drop(c, x, y, 60 * sc, q * a)
        elif k == 2: heart_icon(c, x, y, 60 * sc, a=q * a, beat=math.sin(t * 7) if hi == 2 else 0)
        else: muscle_icon(c, x, y, 70 * sc, q * a)
        if labels: T(c, lab, x, y + 170, 34, ts, INK, q * a, maxw=380)

@panel
def p_chain(c, ts, lt, d, t, S):
    chain(c, ts, t, lt)
    C(c, "ONE LINK IN THE CHAIN", 960, 160, vis(lt, 0.3), ts, size=34, yellow=True)

@panel
def p_gooseup(c, ts, lt, d, t, S):
    goose(c, 560, 470, 170, t)
    for k, lab in enumerate(("UNUSUALLY LARGE LUNGS", "STRONG URGE TO BREATHE HARDER", "EXTRA BLOOD VESSELS IN THE HEART")):
        q = vis(lt, 0.8 + k * 1.2)
        check(c, 1020, 330 + k * 150, 28, q); C(c, lab, 1080, 330 + k * 150, q, ts, size=28, align="l")
    C(c, "BAR-HEADED GOOSE UPGRADES", 960, 110, vis(lt, 0.2), ts, size=32, yellow=True)
    NOTE(c, "SCOTT ET AL. 2011", 1700, 1040, ts, vis(lt, 0.8)) if not S.P else None

def lg8_everest(c, W, H, t, S):
    go(c, W, H, t, S, lsched(S, ["summit", "1978", "guess", "chain", "gooseup"]))

# race day ------------------------------------------------------------
@panel
def p_beach(c, ts, lt, d, t, S):
    rect(c, 0, 760, VW, 320, "#f2d9a6"); rect(c, 0, 640, VW, 120, "#7cc4f0", 0.8)
    for k in range(5): line(c, (k * 420 + t * 60) % 2200 - 140, 700 + k % 2 * 25, (k * 420 + t * 60) % 2200 + 60, 700 + k % 2 * 25, "#ffffff", 5, 0.7)
    x = 300 + (lt * 90) % 1400; human(c, x, 880, 280, colr=INK)
    T(c, "RACE DAY", 960, 260, 110, ts, CORAL, vis(lt, 0.2), maxw=1200)
    C(c, "SEA LEVEL", 960, 420, vis(lt, 0.6), ts, size=32)

@panel
def p_heart(c, ts, lt, d, t, S):
    chain(c, ts, t, 10, hi=2)
    C(c, "MAIN LIMIT IN MOST HEALTHY PEOPLE: THE HEART", 960, 160, vis(lt, 0.4), ts, size=30, yellow=True)
    C(c, "DEMPSEY ET AL. 2020 REVIEW", 960, 880, vis(lt, 1.0), ts, size=26)

@panel
def p_athlete(c, ts, lt, d, t, S):
    chain(c, ts, t, 10, hi=0)
    C(c, "SOME ELITE ATHLETES", 700, 160, vis(lt, 0.3), ts, size=30, dot=BLUNG)
    C(c, "+ ALTITUDE", 1300, 160, vis(lt, 1.2), ts, size=30, dot=TEAL)
    C(c, "WHERE BIRD LUNGS WOULD SHINE", 960, 880, vis(lt, d * 0.55), ts, size=30, yellow=True)

@panel
def p_marathon(c, ts, lt, d, t, S):
    for k, (lab, look) in enumerate((("BEACH", 0), ("MOUNTAIN", 1))):
        x0 = 120 + k * 880
        rrect(c, x0, 220, 800, 560, 30, "#fff6ea" if look == 0 else "#e8eefc"); rrect(c, x0, 220, 800, 560, 30, INK, stroke=4)
        if look: mountain(c, x0 + 400, 780, 760, 420, colr="#a6a3c2")
        else: rect(c, x0 + 4, 620, 792, 156, "#f2d9a6")
        lead = 0.0 if look == 0 else 160 * eout(prog(lt, 1.0, 2.5))
        human(c, x0 + 300 + lead, 770, 190, colr=TEAL); human(c, x0 + 300, 770, 190, colr=STALE)
        T(c, lab, x0 + 400, 860, 40, ts, INK, 1, maxw=500)
        T(c, "≈ SAME" if look == 0 else "YOU, AHEAD?", x0 + 400, 300, 44, ts, TEAL if look else INK2, vis(lt, 0.6 + k * 0.8), maxw=600)
    C(c, "OUR GUESS", 960, 960, vis(lt, 1.6), ts, size=28, yellow=True)

def lg8_race(c, W, H, t, S):
    go(c, W, H, t, S, lsched(S, ["beach", "heart", "athlete", "marathon"]))

# twist ---------------------------------------------------------------
@panel
def p_flip(c, ts, lt, d, t, S):
    inout_icon(c, 600, 560, 160, t, a=vis(lt, 0.2)); loop_icon(c, 1320, 560, 160, t, a=vis(lt, 0.2))
    T(c, "STRANGE?", 600, 820, 60, ts, CORAL, vis(lt, d * 0.5), maxw=500)
    T(c, "ORIGINAL?", 1320, 820, 60, ts, TEAL, vis(lt, d * 0.5), maxw=500)
    T(c, "PLOT TWIST", 960, 180, 100, ts, INK, vis(lt, 0.1), maxw=1200)

@panel
def p_gator(c, ts, lt, d, t, S):
    alligator(c, 860, 560, 230)
    q = vis(lt, 1.0)
    rrect(c, 700, 470, 360, 70, 35, BLUNG, q); rrect(c, 700, 470, 360, 70, 35, INK, q, stroke=4)
    particles_on(c, [(1050, 505), (710, 505)], t, 10, TEAL, 8, q, speed=0.5)
    arrowhead(c, 720, 505, math.pi, 18, TEAL, q)
    C(c, "FARMER & SANDERS · SCIENCE 2010", 960, 130, vis(lt, 0.3), ts, size=30, yellow=True)
    C(c, "ONE-WAY AIRFLOW", 700, 850, vis(lt, d * 0.4), ts, size=30, dot=TEAL)
    C(c, "NO AIR SACS", 1300, 850, vis(lt, d * 0.7), ts, size=30, dot=CORAL)

@panel
def p_tree2(c, ts, lt, d, t, S):
    # simple family tree: archosaurs (crocs, dinosaurs incl. birds) vs mammals
    q = eout(prog(lt, 0.2, 1.4))
    root = (960, 900); arch = (1300, 640); mam = (560, 640)
    line(c, root[0], root[1], lerp(root[0], arch[0], q), lerp(root[1], arch[1], q), TEAL, 12)
    line(c, root[0], root[1], lerp(root[0], mam[0], q), lerp(root[1], mam[1], q), CORAL, 12)
    P_ = ts > 1
    for (tx, lab, colr, base, ly) in ((1020, "CROCS" if P_ else "CROCODILES", TEAL, arch, 285), (1330, "DINOSAURS", TEAL, arch, 215 if P_ else 285),
                                      (1650, "BIRDS", TEAL, arch, 285), (560, "MAMMALS (YOU)", CORAL, mam, 285)):
        q2 = vis(lt, 1.0 + (0.3 if lab == "DINOSAURS" else 0))
        line(c, base[0], base[1], tx, 330, colr, 10, q2)
        T(c, lab, tx, ly, 34, ts, colr, q2, maxw=420)
    loop_icon(c, 1330, 120 if ts > 1 else 175, 55, t, vis(lt, 1.8)); inout_icon(c, 560, 175, 60, t, vis(lt, 1.8))
    T(c, "ARCHOSAURS", arch[0] + 160, arch[1] + 40, 30, ts, TEAL, vis(lt, 0.8), maxw=400)
    C(c, "TRIASSIC · >200 MILLION YEARS AGO", 1300, 980, vis(lt, d * 0.55), ts, size=28, yellow=True) if not S.P else C(c, "TRIASSIC", 1300, 980, vis(lt, d * 0.55), ts, size=28, yellow=True)
    NOTE(c, "SIMPLIFIED TREE", 300, 1040, ts) if not S.P else None

@panel
def p_fossil(c, ts, lt, d, t, S):
    trex(c, 1450, 820, 300, t=0, colr="#6a6f8e", walk=False)
    # vertebra with air pockets
    x, y = 640, 520; q = eout(prog(lt, 0.3, 1.0))
    rrect(c, x - 220, y - 60, 440, 220, 50, BONE, q); rrect(c, x - 220, y - 60, 440, 220, 50, INK, q, stroke=5)
    c.drawPath(poly([(x - 60, y - 60), (x, y - 260), (x + 60, y - 60)]), paint(BONE, q)); c.drawPath(poly([(x - 60, y - 60), (x, y - 260), (x + 60, y - 60)]), paint(INK, q, stroke=5))
    for dx in (-110, 0, 110):
        oval(c, x + dx, y + 50, 40, 55, SKY, vis(lt, 1.4)); oval(c, x + dx, y + 50, 40, 55, SKY_D, vis(lt, 1.4), stroke=3)
    C(c, "AIR-SAC POCKETS IN BONE", x, 800, vis(lt, 1.4), ts, size=28, dot=SKY)
    C(c, "MAJUNGASAURUS · O'CONNOR & CLAESSENS 2005", 960, 110, vis(lt, 0.3), ts, size=28, yellow=True)
    NOTE(c, "SILHOUETTE: GENERIC THEROPOD", 1450, 900, ts) if not S.P else None

@panel
def p_mammal(c, ts, lt, d, t, S):
    torso(c, 760, 720, 190, t, breath=0.5 + 0.5 * math.sin(t * 2))
    tidal_arrows(c, 760, 720 - 2.5 * 190, 190, t)
    for k, lab in enumerate(("TIDAL LUNGS", "ALVEOLI", "DIAPHRAGM")):
        C(c, lab, 1400, 380 + k * 120, vis(lt, 0.4 + k * 0.6), ts, size=32, dot=CORAL)
    C(c, "OUR ANCESTORS' ROAD", 1400, 220, vis(lt, 0.2), ts, size=32, yellow=True)

@panel
def p_west(c, ts, lt, d, t, S):
    rrect(c, 260, 220, 1400, 380, 30, "#ffffff", 0.85); rrect(c, 260, 220, 1400, 380, 30, INK, stroke=5)
    T(c, "“EVOLUTION TOOK THE", 960, 340, 70, ts, INK, vis(lt, 0.3), maxw=1300)
    T(c, "WRONG PATH”", 960, 450, 80, ts, CORAL, vis(lt, 0.6), maxw=1300)
    C(c, "— PHYSIOLOGIST JOHN WEST (HIS VIEW)", 960, 560, vis(lt, 1.0), ts, size=26)
    trex(c, 820, 960, 220, t=0, colr="#6a6f8e", walk=False)
    loop_icon(c, 1300, 820, 70, t, vis(lt, d * 0.55))
    C(c, "BREATHING THE BIRD WAY", 1300, 960, vis(lt, d * 0.6), ts, size=26, dot=TEAL)

def lg8_twist(c, W, H, t, S):
    go(c, W, H, t, S, lsched(S, ["flip", "gator", "tree2", "fossil", "mammal", "west"]))
PANELS["tree"] = PANELS["tree"]

# ================================================================== GOOSE SHORT (Himalayan dawn)
def peaks(c, t, a=1.0, everest_lab=None, ts=1.0, lt=0.0):
    """side-profile range; Everest the tallest peak at x=1100. Heights scaled: y = 1000 - m * 0.085."""
    def Y(m): return 1000 - m * 0.085
    prof = [(0, Y(3500)), (180, Y(5200)), (330, Y(4300)), (520, Y(6900)), (700, Y(5100)), (820, Y(5400)), (960, Y(7600)),
            (1100, Y(8849)), (1240, Y(7400)), (1380, Y(5300)), (1500, Y(5000)), (1650, Y(7000)), (1800, Y(5200)), (1920, Y(4500))]
    c.drawPath(poly([(0, VH)] + prof + [(VW, VH)]), paint("#4a4c7e", a))
    for i in (3, 6, 7, 8, 11):
        x, y = prof[i]
        c.drawPath(poly([(x - 60, y + 70), (x, y), (x + 55, y + 65), (x + 20, y + 50), (x - 20, y + 60)]), paint(SNOW, a * 0.9))
    c.drawPath(poly(prof, close=False), paint("#ffffff", a * 0.35, stroke=3))
    return prof, Y

@panel
def p_intro(c, ts, lt, d, t, S):
    prof, Y = peaks(c, t)
    goose(c, lerp(200, 1300, (lt / max(d, 1)) * 0.6 + 0.2), Y(9300), 90, t)
    T(c, "?", 1500, 300, 220, ts, GOLD, vis(lt, 0.6), stroke_col=INK)

@panel
def p_legend(c, ts, lt, d, t, S):
    prof, Y = peaks(c, t)
    x = lerp(300, 1500, clamp(lt / max(d, 1)))
    goose(c, x, Y(9200), 80, t)
    line(c, 1100, Y(8849), 1100, Y(8849) - 30, GOLD, 4)
    C(c, "EVEREST 8,849 M", 1100, Y(8849) - 80, vis(lt, 0.3), ts, size=28, yellow=True)
    C(c, "MOUNTAINEERS' REPORTS", 960, 960, vis(lt, d * 0.4), ts, size=30, dot=GOLD)
    stamp(c, "UNVERIFIED", 520, 360, prog(lt, d * 0.7, 0.35), 0.9 * ts, color="#ff8a5a", size=80, rot=-8)

@panel
def p_tags(c, ts, lt, d, t, S):
    peaks(c, t, a=0.5)
    goose(c, 960, 520, 220, t, tag=True)
    C(c, "SATELLITE TAGS", 960, 160, vis(lt, 0.2), ts, size=34, yellow=True)
    C(c, "91 GEESE · HAWKES ET AL. 2013", 960, 900, vis(lt, 0.8), ts, size=30)

@panel
def p_bars(c, ts, lt, d, t, S):
    def Y(m): return 980 - m * 0.095
    for m in (0, 4000, 8000):
        line(c, 200, Y(m), 1750, Y(m), "#ffffff", 2, 0.25); T(c, f"{m:,} M", 180, Y(m), 24, ts, "#dfe3ff", 1, w=700, fam="Inter", align="r", maxw=200, stroke_col=INK)
    for k, (lab, m, colr, t0) in enumerate((("95% BELOW", 5489, TEAL_L, 0.2), ("HIGHEST", 7290, GOLD, 0.8), ("EVEREST", 8849, SNOW, 1.4))):
        x = 520 + k * 440; q = eout(prog(lt, t0, 0.8)); h = (980 - Y(m)) * q
        rrect(c, x - 110, 980 - h, 220, h, 16, colr, 0.95)
        T(c, f"{m:,} M", x, 980 - h - 40, 40, ts, "#ffffff", vis(lt, t0 + 0.5), maxw=360, stroke_col=INK)
        T(c, lab, x, 1035, 26, ts, "#ffffff", vis(lt, t0), w=800, fam="Inter", maxw=420, stroke_col=INK)

@panel
def p_valley(c, ts, lt, d, t, S):
    prof, Y = peaks(c, t)
    # route through the valleys (between peaks), a little above the ground
    pts = [(x, y - 70) for x, y in prof]
    vpts = []
    for i, (x, y) in enumerate(pts):
        vpts.append((x, max(y, Y(5600)) if i not in (2, 4, 9, 10) else y))
    q = eout(prog(lt, 0.2, d * 0.8))
    n = max(2, int(len(vpts) * q))
    c.drawPath(smooth_path(vpts[:n]), paint(GOLD, 1, stroke=8, dash=([22, 12], -t * 40)))
    gx, gy = along(vpts, q); goose(c, gx, gy - 40, 60, t)
    C(c, "UP VALLEYS, THROUGH PASSES", 960, 150, vis(lt, 0.4), ts, size=32, yellow=True)
    NOTE(c, "SCHEMATIC ROUTE", 1700, 1040, ts) if not S.P else None

@panel
def p_climb2(c, ts, lt, d, t, S):
    prof, Y = peaks(c, t, a=0.35)
    gx0, gy0, gw, gh = 300, 900, 1350, 600
    line(c, gx0, gy0, gx0 + gw, gy0, "#ffffff", 4); line(c, gx0, gy0, gx0, gy0 - gh, "#ffffff", 4)
    q = eout(prog(lt, 0.2, d * 0.7))
    pts = [(gx0 + gw * 0.9 * k / 30, gy0 - gh * 0.8 * (k / 30) ** 0.85) for k in range(31)]
    n = max(2, int(31 * q)); c.drawPath(smooth_path(pts[:n]), paint(GOLD, 1, stroke=9))
    x, y = pts[n - 1]; goose(c, x, y - 30, 50, t)
    T(c, "4,000–6,000 M", gx0 + gw - 200, gy0 - gh * 0.85, 36, ts, GOLD, vis(lt, 1.0), maxw=420, stroke_col=INK)
    T(c, "7–8 HOURS", gx0 + gw - 150, gy0 + 50, 30, ts, "#ffffff", vis(lt, 1.4), maxw=300, stroke_col=INK)
    circle(c, 1650, 200, 50, "#fff3c8", vis(lt, d * 0.55)); circle(c, 1675, 185, 46, DW_T, vis(lt, d * 0.55))
    C(c, "EVEN AT NIGHT", 1350, 210, vis(lt, d * 0.55), ts, size=28)

@panel
def p_tunnel2(c, ts, lt, d, t, S):
    PANELS["tunnel"](c, ts, lt, d, t, S)
    C(c, "EVEREST-LEVEL THIN", 960, 970, vis(lt, d * 0.6), ts, size=30, dot=GOLD)

GOOSE = {"intro": "intro", "legend": "legend", "tags": "tags", "bars": "bars", "valley": "valley", "climb": "climb2", "tunnel": "tunnel2"}

def lg8_goose(c, W, H, t, S):
    seq = [GOOSE[k] for k in S.opts.get("seq", ["intro"])]
    S2 = S; S2.opts = dict(S.opts, seq=seq)
    go(c, W, H, t, S2, [(0.0, seq[0])], look="dawn")

SCENES = {k: v for k, v in globals().items() if k.startswith("lg8_") and callable(v)}
