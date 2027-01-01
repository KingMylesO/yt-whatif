"""Batch 14 Crush Files Shorts (1080x1920): #6 forgetting words (cf14_stage), #7 love at first sight (cf14_rail).

Same "3D world, 2D character" look as the earlier Crush Files, with two new sets:
  cf14_stage - a small low-poly theatre: red curtain folds, gold trim, plank stage, a warm spotlight on Kai. Props: 3D letter
               blocks that fall, hang out of reach or spell a word, a judge's desk, a two-bar schematic, a brain, a colour-word card.
  cf14_rail  - a sunny morning railway platform: glass canopy, pillars, a mint-green train, a hanging clock. Props: a stopwatch,
               picture boards of 100 and 396 dots, a horseshoe magnet, an easel that colours in a memory.
Static camera per beat (set cached with kit3d.CACHE) plus a slow 2D push. Kai: head ~0.21H, feet ~0.57H.
"""
import math, random
import numpy as np, skia
from core import *
from scenes import vis
import kit3d as K
import mc
from scenes_cf01 import _shadow
from scenes_b7_crush import kcam, _p, _rot, _label, _series
from scenes_b11_crush import _pt, _brain

NAVY, PINK = "#0b1030", "#ff3d6e"
KP = (0.0, 0.0, 0.0)
_SETS = {}

def block(ctr, s, colr, yaw=0.0, tilt=0.0):
    x, y, z = ctr; h = s / 2
    m = K.box(x - h, y - h, z - h, x + h, y + h, z + h, colr, top=mix(colr, "#ffffff", .35))
    return (m.tilted(tilt, ctr) if tilt else m).turned(yaw, ctr)
def face_text(c, cam, W, H, ctr, s, ch, yaw, colr=NAVY, a=1.0, k=.72, rot=0.0):
    v = _rot((0, 0, s / 2), yaw); an = K.anchor(cam, W, H, (ctr[0] + v[0], ctr[1] - s / 2, ctr[2] + v[2]), s)
    if an: c.save(); c.translate(an[0], an[1] - an[2] / 2); c.rotate(rot); text(c, ch, 0, 0, an[2] * k, colr, a, w=900); c.restore()
def board_rect(cam, W, H, ctr, w, h, yaw, dz=.05):
    out = []
    for dx, dy in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)):
        v = _rot((dx, dy, dz), yaw); out.append(_pt(cam, W, H, (ctr[0] + v[0], ctr[1] + v[1], ctr[2] + v[2])))
    return out
def board(ctr, w, h, yaw, frame="#d9a63a", fill="#fbf6ea", legs=True):
    x, y, z = ctr; M = [K.box(x - w / 2 - .05, y - h / 2 - .05, z - .03, x + w / 2 + .05, y + h / 2 + .05, z + .02, frame), K.box(x - w / 2, y - h / 2, z + .02, x + w / 2, y + h / 2, z + .04, fill, bias=.1)]
    if legs: M += [K.box(x + sg * w * .35 - .03, 0, z - .08, x + sg * w * .35 + .03, y - h / 2, z - .03, "#6b4030") for sg in (-1, 1)]
    return [m.turned(yaw, ctr) for m in M]
def on_board(c, q, fn):
    """draw fn(c, w, h) in the board's own plane (0..w, 0..h with y down), mapped with a perspective matrix"""
    w = 1000.0; h = w * math.dist(q[0], q[3]) / max(1, math.dist(q[0], q[1])); m = skia.Matrix(); m.setPolyToPoly([skia.Point(0, h), skia.Point(w, h), skia.Point(w, 0), skia.Point(0, 0)], [skia.Point(*p) for p in q])
    c.save(); c.concat(m); fn(c, w, h); c.restore()
def say(c, x, y, s, txt, p, tail=-1, bg="#ffffff", fg=NAVY):
    if p <= 0: return
    k = lerp(.6, 1, eback(p)); w = tw(txt, 54 * s, 900) + 60 * s; h = 96 * s; c.save(); c.translate(x, y); c.scale(k, k); q = poly([(tail * w * .18, h / 2 - 6 * s), (tail * w * .36, h / 2 + 34 * s), (tail * w * .02, h / 2 - 6 * s)])
    r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-w / 2, -h / 2, w / 2, h / 2), 30 * s, 30 * s)
    for st in (1, 0):
        pa = paint(NAVY, 1, stroke=12 * s) if st else paint(bg); c.drawRRect(r, pa); c.drawPath(q, pa)
    text(c, txt, 0, 0, 54 * s, fg, w=900); c.restore()

# ================================================================= STAGE
STAGE_L = K.Light((-.2, .8, .7), .6, .5, tint="#ffe9cf")
def _stage():
    if "stage" not in _SETS:
        M = [K.quad((-5, 0, 6), (5, 0, 6), (5, 0, -3.4), (-5, 0, -3.4), "#8a5636", layer=0), K.quad((-5, 0, -3.4), (5, 0, -3.4), (5, 6, -3.4), (-5, 6, -3.4), "#5a1226", layer=0)]
        for k in range(20):
            if k % 2: M.append(K.quad((-5 + k * .5, .004, 6), (-4.5 + k * .5, .004, 6), (-4.5 + k * .5, .004, -3.4), (-5 + k * .5, .004, -3.4), "#9a6442", layer=1))
        for k in range(26):   # curtain folds
            x = -4.6 + k * .36; M.append(K.cylinder(x, .04, -3.05, .2, 4.9, ("#c2263f", "#a81c36")[k % 2], n=8, outline=.5))
        M.append(K.box(-5, .0, -3.0, 5, .12, -2.8, "#e0a83a"))
        for k in range(9):    # valance scallops
            x = -4.4 + k * 1.1; M.append(K.cylinder(0, 0, 0, .62, .14, "#d22f48", n=14, top="#d22f48").tilted(90).moved(x, 4.05, -2.55)); M.append(K.cylinder(0, 0, 0, .66, .08, "#e0a83a", n=14, top="#e0a83a").tilted(90).moved(x, 4.0, -2.62))
        M.append(K.box(-5, 4.05, -2.7, 5, 5.0, -2.35, "#d22f48"))
        for sg in (-1, 1):
            for k in range(3): M.append(K.cylinder(sg * (2.9 + .3 * k), 0, -1.9 + .25 * k, .2, 5, ("#d22f48", "#b0203a")[k % 2], n=8, outline=.6))
            M.append(K.cylinder(sg * 3.1, 1.5, -1.8, .46, .12, "#e0a83a", n=12))
        M.append(K.cylinder(0, .006, 0, .95, .004, "#f0b060", n=30, top="#b97a4c", layer=1, outline=0))
        _SETS["stage"] = M
    return _SETS["stage"]
def _stage_bg(c, W, H, cam, key):
    def d(cc):
        fill_bg(cc, W, H, "#1c0812", "#2a1016"); K.render(cc, W, H, cam, _stage(), light=STAGE_L, fog=("#2a0a18", 4.0, 12.0, .45)); f = K.anchor(cam, W, H, KP, 1.75); x, y, h = f
        cc.drawPath(poly([(x - 40, -40), (x + 40, -40), (x + h * .78, y + 20), (x - h * .78, y + 20)]), paint("#fff0c0", .15, blur=18)); oval(cc, x, y + 10, h * .72, h * .17, "#fff0c0", .33, blur=16)
        cc.drawPaint(paint(shader=rad(W / 2, H * .42, H * .72, [(0, "#000000", 0), (.45, "#000000", 0), (1, "#000000", .55)])))
    K.CACHE.draw(c, W, H, key, d)
SY = {"hook": -5, "tongue": 7, "judged": -8, "crush": 5, "busy": -4, "stroop": 8, "end": -3}
BC = ("#ffc93c", "#5fd3c4", "#ff8fb1", "#8fb3ff", "#ff9e6b")
SH = {"hook": .28, "tongue": .2, "crush": .3, "stroop": .34, "poll": .34, "team": .34, "pull": .34, "mutual": .32, "paint": .34}
def _begin(c, W, H, t, S, yaws, bgf, name):
    m = S.opts.get("mode"); yaw = yaws[m]; sh = SH.get(m, .24 if name == "cf14s" and m == "end" else 0.0); cam = kcam(_p(KP, sh, 0, 0, yaw), yaw); kx, ky, kh = K.anchor(cam, W, H, KP, 1.75); z = 1 + .045 * ease(clamp(t / max(S.dur, .1))); px, py = kx, ky - kh * .55
    c.save(); c.translate(px, py); c.scale(z, z); c.translate(-px, -py); bgf(c, W, H, cam, f"{name}_{yaw}_{sh}"); return m, yaw, cam, kx, ky, kh
def the_crush(c, cam, W, H, at, t, a, flip=True, pose="idle", hearts=True):
    q = K.anchor(cam, W, H, at, 1.75)
    if q and a > 0: c.saveLayerAlpha(None, int(255 * clamp(a))) if a < .99 else c.save(); _shadow(c, q[0], q[1], q[2], 1); mc.crush(c, q[0], q[1], q[2], t, flip=flip, pose=pose, hearts=hearts); c.restore()
    return q

def cf14_stage(c, W, H, t, S):
    u = S.u; L = lambda f, i=0: S.lt(i, f); m, yaw, cam, kx, ky, kh = _begin(c, W, H, t, S, SY, _stage_bg, "cf14s"); s = kh / 100; P = lambda dx, dy, dz=0.0: _p(KP, dx, dy, dz, yaw); pose, expr = "idle", "neutral"; props, txts, after = [], [], []
    if m == "hook":
        q = the_crush(c, cam, W, H, P(1.12, 0, -1.5), t, 1); say(c, (kx + q[0]) / 2 + 12 * u, q[1] - q[2] * .84, u * .85, "HI!", vis(t, L(.1)), 1); drop = L(.48); expr = "happy" if t < drop - .2 else "shocked"; rng = random.Random(4); wd = "HELLOMYNAMEISKAI"
        for k, ch in enumerate(wd):
            T0 = drop + k * .07; tt = t - T0; x0 = rng.uniform(-1.05, 1.0); z0 = rng.uniform(.1, .4) if k % 2 else rng.uniform(-1.6, -.6); h0 = 2.5 + rng.uniform(0, .5)
            if abs(x0) < .32: x0 += .42 * (1 if x0 > 0 else -1)
            if tt < -.4: continue
            y = max(.11, h0 - 4.5 * max(0, tt) ** 2); ctr = P(x0, y, z0); yw = yaw + rng.uniform(-25, 25); props.append(block(ctr, .22, BC[k % 5], yw)); txts.append((ctr, .22, ch, yw, 1))
    elif m == "tongue":
        expr, pose = ("nervous", "idle") if t < L(.28) else ("curious", "think") if t < L(.68) else ("sad", "point"); w = "H E L ? ?".split(); up = ease(prog(t, L(.68), .6))
        for k, ch in enumerate(w): ctr = P(.8 + .3 * up, 1.66 - .3 * k + .02 * math.sin(t * 2 + k), .1); props.append(block(ctr, .26, BC[k] if ch != "?" else "#cfc6d8", yaw + 6 * math.sin(t + k))); txts.append((ctr, .26, ch, yaw, 1))
        after = [("STILL IN THERE", .8, .12, vis(t, L(.12), L(.62)), ACCENT, NAVY), ("JUST OUT OF REACH", .8, .12, vis(t, L(.74)), PINK, "#ffffff")]
    elif m == "judged":
        pose, expr = "idle", ("curious" if t < L(.45) else "nervous"); bc = P(-.82, .62, .1); g = ease(prog(t, L(.55), .9)); M = [K.box(bc[0] - .42, bc[1] - .06, bc[2] - .16, bc[0] + .42, bc[1], bc[2] + .16, "#3b2a4a"), K.box(bc[0] - .42, 0, bc[2] - .14, bc[0] + .42, bc[1] - .06, bc[2] + .14, "#5a3f6a")]
        for i, (hh, colr) in enumerate(((.3, "#8fb3ff"), (.3 + .38 * g, PINK))): x = bc[0] - .2 + .4 * i; M.append(K.box(x - .13, bc[1], bc[2] - .1, x + .13, bc[1] + hh, bc[2] + .1, colr, top=mix(colr, "#ffffff", .3), bias=.1))
        props += [q.turned(yaw, bc) for q in M]; dk = P(.9, .0, -.6); D = [K.box(dk[0] - .42, 0, dk[2] - .2, dk[0] + .42, .72, dk[2] + .2, "#7a4a2c", top="#a8683c")]
        for k in range(3): D.append(K.cylinder(dk[0] - .26 + .26 * k, .72, dk[2], .014, .3, "#f2e6cc", n=6, bias=.1)); D.append(K.cylinder(0, 0, 0, .125, .03, "#ffffff", n=18, top="#ffffff").tilted(90).moved(dk[0] - .26 + .26 * k, 1.13, dk[2]).biased(.2))
        jv = vis(t, L(.42)); props += [q.turned(yaw, dk).moved(0, -1.4 * (1 - eout(jv)), 0) for q in D] if jv > 0 else []
        if jv > .9:
            for k in range(3): v = _rot((-.26 + .26 * k, 1.13, .05), yaw); txts.append(((dk[0] + v[0], v[1], dk[2] + v[2]), .2, "?", yaw, 1))
        after = [("NOT JUDGED", -1.06, .46, vis(t, L(.2)), "#3d5a9a", "#ffffff"), ("JUDGED", -.66, .28, vis(t, L(.5)), PINK, "#ffffff"), ("MORE STUCK WORDS", -.72, 1.62, vis(t, L(.74)), ACCENT, NAVY), ("SCHEMATIC", -.86, .08, vis(t, L(.3)), NAVY, "#ffffff")]
    elif m == "crush":
        ct = S.n() > 1 and t > S.ls(1) - .15; pose, expr = ("cheeks", "nervous") if not ct else ("wave", "happy"); dk = P(.95, 0, -.55); q = the_crush(c, cam, W, H, P(.95, .1, -1.0), t, vis(t, .1))
        props += [x.turned(yaw, dk) for x in (K.box(dk[0] - .5, 0, dk[2] - .18, dk[0] + .5, .72, dk[2] + .18, "#7a4a2c", top="#a8683c"), K.heart(dk[0], .38, dk[2] + .2, .32, PINK, depth=.06).biased(.4))]
        after = [("THE JUDGE", .95, .1, vis(t, L(.55)), ACCENT, NAVY)]
    elif m == "busy":
        pose, expr = ("think", "nervous") if t < L(.6) else ("shrug", "sad"); b = P(.84, 1.32, .15); g = ease(prog(t, L(.42), 1.3)); props += _brain(b, .95 + .03 * math.sin(t * 6))
        mr = P(-.9, 1.05, .05); props += board(mr, .5, .8, yaw, "#e0a83a", "#bfe3f2"); qm = board_rect(cam, W, H, mr, .5, .8, yaw)
    elif m == "stroop":
        pose, expr = ("point", "curious") if t < L(.3) else ("idle", "nervous") if t < L(.8) else ("idle", "neutral"); bd = P(.94, 1.38, .05); props += board(bd, .84, .62, yaw)
        after = [("SAY THE COLOUR, NOT THE WORD", .7, .84, vis(t, L(.05), L(.4)), NAVY, "#ffffff"), ("MEN: SLOWER", .9, .84, vis(t, L(.42)), PINK, "#ffffff"), ("WOMEN: NO CHANGE", .9, .6, vis(t, L(.88)), "#2b8c86", "#ffffff")]
    elif m == "end":
        pose, expr = ("shrug", "nervous") if t < L(.45) else ("wave", "happy"); q = the_crush(c, cam, W, H, P(1.05, 0, -1.2), t, 1)
    if props: K.render(c, W, H, cam, props, light=K.Light((-.2, .8, .7), .68, .42, tint="#fff2de"))
    for ctr, sz, ch, yw, al in txts: face_text(c, cam, W, H, ctr, sz, ch, yw, a=al)
    if m == "busy":
        def mirror(cc, w, h): rect(cc, 0, 0, w, h, "#bfe3f2"); mc.kai(cc, w / 2, h * 1.42, h * 1.3, t, "idle", "nervous", bob=False, seed=3.1); cc.drawPath(poly([(0, h * .55), (w * .62, 0), (w * .85, 0), (0, h * .78)]), paint("#ffffff", .28))
        on_board(c, qm, mirror); bp = _pt(cam, W, H, (b[0], b[1], b[2] + .1))
        for k, (lab, f, colr) in enumerate((("LOOKING GOOD", lerp(.5, .9, g), PINK), ("TALKING", lerp(.5, .14, g), "#5fd3c4"))):
            yy = bp[1] + (165 + 92 * k) * u; w_ = 330 * u; x0 = min(bp[0] - w_ / 2, W - w_ - 50 * u); a = vis(t, L(.25) + .2 * k)
            if a > 0: rrect(c, x0 - 14, yy - 36 * u, w_ + 28, 78 * u, 16, NAVY, .9 * a); text(c, lab, x0, yy - 16 * u, 27 * u, "#ffffff", a, w=800, align="l"); rrect(c, x0, yy + 6 * u, w_, 22 * u, 11 * u, "#ffffff", .2 * a); rrect(c, x0, yy + 6 * u, w_ * f, 22 * u, 11 * u, colr, a)
        _label(c, "SCHEMATIC", min(bp[0], W - 150), bp[1] + 345 * u, 24 * u, vis(t, L(.35)), W=W); _label(c, "HOW DO I LOOK?", kx - 300 * u, ky - 14 * s, 30 * u, vis(t, L(.2)), bg=PINK, W=W)
    if m == "stroop":
        k = int(t / .75) % 5; wd, colr = (("RED", "#2a6fe0"), ("GREEN", "#e03a3a"), ("BLUE", "#2fa45a"), ("PINK", "#e08a1f"), ("BLACK", "#d6336c"))[k]; on_board(c, board_rect(cam, W, H, bd, .84, .62, yaw), lambda cc, w, h: text(cc, wd, w / 2, h / 2, fit(wd, w * .84, 330, 900), colr, w=900))
    _shadow(c, kx, ky, kh); mc.kai(c, kx, ky, kh, t, pose, expr, seed=6.2)
    if m == "crush" and t < S.ls(1) - .15: say(c, kx - 215 * u, ky - 103 * s, u * .9, "UM…", vis(t, L(.62)), 1)
    if m == "end": say(c, (kx + q[0]) / 2 + 12 * u, q[1] - q[2] * .84, u * .8, "HI!", vis(t, L(.03), L(.5)), 1); say(c, kx - 235 * u, ky - 64 * s, u * .7, "THANKS!", vis(t, L(.18), L(.5)), 1); _label(c, "YOUR BRAIN WAS BUSY", kx + 130 * u, ky + 14 * u, 32 * u, vis(t, L(.5)), bg=ACCENT, fg=NAVY, W=W)
    for lab, dx, dy, a, bg, fg in after:
        q_ = _pt(cam, W, H, P(dx, dy, .35))
        if q_: _label(c, lab, q_[0], q_[1], 29 * u, a, bg=bg, fg=fg, W=W)
    c.restore(); _series(c, W, H, t, S, u, m)

# ================================================================= RAILWAY PLATFORM
RAIL_L = K.Light((-.5, .8, .5), .66, .44, tint="#fff3df")
def _rail():
    if "rail" not in _SETS:
        M = [K.quad((-9, 0, 7), (9, 0, 7), (9, 0, -2.3), (-9, 0, -2.3), "#cfc8be", layer=0), K.quad((-14, -.5, -2.3), (14, -.5, -2.3), (14, -.5, -7), (-14, -.5, -7), "#8a8078", layer=0), K.quad((-30, -.5, -7), (30, -.5, -7), (30, -.5, -40), (-30, -.5, -40), "#8fc07a", layer=0),
             K.quad((-9, 0.0, -2.3), (-9, -.5, -2.3), (9, -.5, -2.3), (9, 0, -2.3), "#a89f95", layer=0), K.quad((-9, .006, -1.85), (9, .006, -1.85), (9, .006, -2.1), (-9, .006, -2.1), "#ffc93c", layer=1)]
        for k in range(10):
            for j in range(6):
                if (k + j) % 2: x, z = -5 + k, 4 - j * 1.0; M.append(K.quad((x, .003, z), (x + 1, .003, z), (x + 1, .003, z - 1), (x, .003, z - 1), "#dcd6cc", layer=1)) if z - 1 > -1.85 else None
        rng = random.Random(8)
        for k in range(11): x = -11 + 2.2 * k; h = rng.uniform(1.6, 3.6); M.append(K.box(x, -.5, -17, x + 1.7, h, -15.5, ("#f0c7a0", "#e8a98f", "#c9d4e8", "#f4dfb0")[k % 4])); [M.append(K.quad((x + .3 + .6 * i, .4 + .8 * j, -15.49), (x + .6 + .6 * i, .4 + .8 * j, -15.49), (x + .6 + .6 * i, .85 + .8 * j, -15.49), (x + .3 + .6 * i, .85 + .8 * j, -15.49), "#6f8fb0", layer=1)) for i in range(2) for j in range(int((h - .5) / .8))]
        for x in (-7.5, -4.2, 3.2, 6.8): M += [K.cylinder(x, -.5, -9.5, .14, 1.2, "#7a5236", n=6), K.sphere(x, 1.4, -9.5, .95, "#5aa860", 5, 9, bias=.2)]
        for x in (-2.5, 2.6):   # pillars and canopy
            M += [K.cylinder(x, 0, -1.3, .1, 3.3, "#2f6f78", n=10), K.cylinder(x, 0, -1.3, .17, .25, "#234f58", n=10), K.box(x - .7, 3.2, -1.38, x + .7, 3.32, -1.22, "#2f6f78")]
        M += [K.box(-9, 3.32, -2.0, 9, 3.46, .6, "#3f8f98"), K.box(-9, 3.1, -2.06, 9, 3.34, -1.98, "#f4efe2")]
        M += [K.box(-2.1, .42, -1.5, -.85, .48, -1.15, "#c9743a", bias=.2), K.box(-2.1, .48, -1.55, -.85, .9, -1.48, "#c9743a", bias=.1)] + [K.box(x - .04, 0, -1.48, x + .04, .42, -1.17, "#234f58") for x in (-1.95, -1.0)]
        M += [K.box(.98, 2.66, -1.34, 1.02, 3.32, -1.3, "#234f58"), K.cylinder(0, 0, 0, .32, .12, "#234f58", n=22, top="#fffaf0").tilted(90).moved(1.0, 2.36, -1.3).biased(.2)]
        _SETS["rail"] = M
    return _SETS["rail"]
def _train(off):
    M = []
    for k in range(3):
        x = off + k * 5.2; M += [K.box(x, -.2, -4.6, x + 5, .75, -3.2, "#5fc7a8"), K.box(x, .75, -4.6, x + 5, 1.75, -3.2, "#f6f1e4", top="#5fc7a8", bias=.05), K.box(x + .05, 1.75, -4.5, x + 4.95, 1.95, -3.3, "#3f9f86", bias=.1), K.box(x + .02, .7, -3.21, x + 4.98, .8, -3.17, "#ffc93c", bias=.3)]
        M += [K.quad((x + .3 + .78 * j, .95, -3.17), (x + .88 + .78 * j, .95, -3.17), (x + .88 + .78 * j, 1.55, -3.17), (x + .3 + .78 * j, 1.55, -3.17), "#3d6a88", layer=2, outline=.8).biased(.5) for j in range(6)]
    return M
def _rail_bg(c, W, H, cam, key):
    def d(cc):
        fill_bg(cc, W, H, "#7cc4e8", "#fbe6c0"); cc.drawPaint(paint(shader=lin(0, 0, 0, .5 * H, [(0, "#6bbbe6", 1), (1, "#fdebc8", 1)])))
        for x, y, s in ((170, 330, 90), (820, 250, 120), (560, 450, 70)): cloud(cc, x, y, s, "#ffffff", .9)
        K.render(cc, W, H, cam, _rail(), light=RAIL_L, fog=("#fdebc8", 6.0, 24.0, .5)); q = K.anchor(cam, W, H, (1.0, 2.06, -1.17), .6)
        if q:
            x, y, R_ = q[0], q[1] - q[2] / 2, q[2] * .47; circle(cc, x, y, R_, "#fffaf0"); circle(cc, x, y, R_, "#234f58", 1, stroke=7)
            for k in range(12): a = k * math.pi / 6; line(cc, x + math.cos(a) * R_ * .78, y + math.sin(a) * R_ * .78, x + math.cos(a) * R_ * .9, y + math.sin(a) * R_ * .9, NAVY, 5)
            line(cc, x, y, x - R_ * .34, y - R_ * .36, NAVY, 9); line(cc, x, y, x + R_ * .12, y - R_ * .7, NAVY, 6); circle(cc, x, y, 7, "#e2503c")
        cc.drawPaint(paint(shader=rad(W / 2, H * .42, H * .75, [(0, "#000000", 0), (.6, "#000000", 0), (1, "#3a1c30", .32)])))
    K.CACHE.draw(c, W, H, key, d)
RY = {"hook": -6, "fast": 7, "poll": -8, "team": 6, "pull": -5, "mutual": 4, "paint": -7, "end": 3}
def _watch(ctr, yaw):
    x, y, z = ctr; M = [K.cylinder(0, 0, 0, .4, .1, "#e0a83a", n=26, top="#fffaf0").tilted(90).moved(x, y, z), K.cylinder(0, .1, 0, .4, .02, "#e0a83a", n=26, r_top=.34, top="#fffaf0").tilted(90).moved(x, y, z).biased(.1), K.cylinder(x, y + .4, z + .05, .05, .12, "#e0a83a", n=10), K.cylinder(x, y + .5, z + .05, .09, .05, "#e2503c", n=10, bias=.05)]
    return [m.turned(yaw, ctr) for m in M]
def _magnet(ctr, yaw, t):
    x, y, z = ctr; o = [(.36 * math.cos(a), .36 * math.sin(a)) for a in np.linspace(math.pi / 2, math.pi * 1.5, 14)]; path = [(.34, .36)] + o + [(.34, -.36)]; M = [K.extrude(K.ribbon(path, .2), .2, "#e2394f", "#a8202f", outline=0.0)]
    M += [K.box(.24, sg * .36 - .1, -.1, .46, sg * .36 + .1, .1, "#eef1f8").biased(.1) for sg in (-1, 1)]; return [m.moved(x, y, z).turned(yaw, ctr) for m in M]
def dots(cc, w, h, nx, ny, on, p, c1, c0):
    g = w / (nx + 1); gy = h / (ny + 1)
    for k in range(nx * ny): i, j = k % nx, k // nx; x, y = (i + 1) * g, (j + 1) * gy; circle(cc, x, y, min(g, gy) * (.42 if k in on and p > 0 else .33), mix(c0, c1, p) if k in on else c0)
ON51 = set(range(51)); ON32 = set(random.Random(2).sample(range(396), 32))

def cf14_rail(c, W, H, t, S):
    u = S.u; L = lambda f, i=0: S.lt(i, f); m, yaw, cam, kx, ky, kh = _begin(c, W, H, t, S, RY, _rail_bg, "cf14r"); s = kh / 100; P = lambda dx, dy, dz=0.0: _p(KP, dx, dy, dz, yaw); pose, expr = "idle", "neutral"; props, after = [], []; LT_ = K.Light((-.4, .8, .6), .7, .4, tint="#fff6e8")
    off = {"hook": lerp(3.5, -3.0, eout(prog(t, 0, 1.3)))}.get(m, -3.0 - (10 * max(0, t - .5) ** 1.5 if m in ("fast", "mutual") else 0)); tr = _train(off) if off > -19 else []
    if tr: K.render(c, W, H, cam, tr, light=RAIL_L, fog=("#fdebc8", 6.0, 24.0, .5))
    if m == "hook":
        q = the_crush(c, cam, W, H, P(1.15, 0, -1.3), t, vis(t, .5)); pose, expr = ("idle", "shocked") if t < L(.2) else ("cheeks", "lovestruck") if t < L(.6) else ("think", "curious")
    elif m == "fast":
        w = P(.82, 1.4, -.1); props += _watch(w, yaw); pose, expr = "point", "shocked" if t > L(.84) else "curious"; the_crush(c, cam, W, H, P(-1.1, 0, -1.6), t, 1, flip=False, hearts=False)
        after = [("FIRST IMPRESSION: DONE", .55, .68, vis(t, L(.9)), ACCENT, NAVY)]
    elif m in ("poll", "team"):
        ct = S.n() > 1 and t > S.ls(1) - .15; pose, expr = ("point", "curious") if not ct else ("wave", "happy"); bd = P(.94, 1.36, .0); props += board(bd, .92, 1.0, yaw, "#2f6f78")
        if m == "poll": after = [("HALF SAY YES", .94, .46, vis(t, L(.55)), PINK, "#ffffff"), ("AMERICANS, 2015", .94, .7, vis(t, .2), NAVY, "#ffffff")]
        else: after = [("396 PEOPLE", .94, .7, vis(t, L(.42)), NAVY, "#ffffff"), ("32 SAID IT HAPPENED", .84, .46, vis(t, L(.72)), PINK, "#ffffff")]
    elif m == "pull":
        pose, expr = "idle", "curious" if t < L(.72) else "lovestruck"; mg = P(1.12, 1.35, .1); props += _magnet(mg, yaw + 180, t); f = prog(t, L(.1), .4)
        for k in range(4): ph = (t * .6 + k / 4) % 1; x = lerp(.3, .8, ph); props.append(K.heart(*P(x, 1.35 + .16 * math.sin(k * 2 + t), .45), .17, PINK, depth=.06, turn=yaw).biased(1.0)) if t > L(.66) else None
        after = [("EXTRA CLOSENESS? NO", .84, .7, vis(t, L(.3)), NAVY, "#ffffff"), ("STRONG PULL? YES", .84, .46, vis(t, L(.74)), PINK, "#ffffff")]
    elif m == "mutual":
        q = the_crush(c, cam, W, H, P(1.28, 0, -.9), t, 1, hearts=False); pose, expr = ("idle", "lovestruck") if t < L(.62) else ("shrug", "sad")
    elif m == "paint":
        bd = P(.94, 1.34, .0); props += board(bd, .88, .82, yaw, "#8a5636"); pose, expr = "point", "happy"; after = [("TODAY'S FEELINGS", .9, .5, vis(t, L(.5)), PINK, "#ffffff"), ("DAY ONE", .94, .74, vis(t, .25), NAVY, "#ffffff")]
    elif m == "end":
        q = the_crush(c, cam, W, H, P(-1.1, 0, -1.3), t, 1, flip=False, hearts=False); pose, expr = ("think", "curious") if t < L(.3) else ("idle", "blush") if t < L(.62) else ("wave", "happy"); g = lerp(.12, .55, ease(prog(t, L(.36), 1.2))); props.append(K.heart(*P(.84, 1.5, .1), g, PINK, depth=g * .3, turn=yaw + 18 * math.sin(t * 1.6)))
        after = [("FIRST, A SPARK", .76, .98, vis(t, L(.25), L(.44)), ACCENT, NAVY), ("LOVE COMES LATER", .68, .98, vis(t, L(.5)), PINK, "#ffffff")]
    if props: K.render(c, W, H, cam, props, light=LT_)
    if m == "fast":
        an = _pt(cam, W, H, (lambda v: (w[0] + v[0], w[1], w[2] + v[2]))(_rot((0, 0, .14), yaw))); r = K.anchor(cam, W, H, (w[0], w[1] - .34, w[2]), .68)[2] / 2; go = prog(t, L(.82), .12); a_ = -math.pi / 2 + 2 * math.pi * .1 * go
        for k in range(20): b = k * math.pi / 10; line(c, an[0] + math.cos(b) * r * .84, an[1] + math.sin(b) * r * .84, an[0] + math.cos(b) * r * .95, an[1] + math.sin(b) * r * .95, NAVY, 5)
        p = skia.Path(); p.moveTo(*an); p.arcTo(skia.Rect.MakeLTRB(an[0] - r * .8, an[1] - r * .8, an[0] + r * .8, an[1] + r * .8), -90, 36 * go + .01, False); p.close(); c.drawPath(p, paint(PINK, .75)); line(c, an[0], an[1], an[0] + math.cos(a_) * r * .78, an[1] + math.sin(a_) * r * .78, NAVY, 11); circle(c, *an, 12, PINK)
        text(c, "0.1 s", an[0], an[1] + r * .48, r * .36, NAVY, vis(t, L(.84), d=.15), w=900); rect(c, -99, -99, W + 200, H + 200, "#ffffff", .5 * max(0, 1 - abs(t - L(.86)) / .12))
    if m in ("poll", "team"):
        qd = board_rect(cam, W, H, bd, .92, 1.0, yaw)
        on_board(c, qd, (lambda cc, w, h: dots(cc, w, h, 10, 10, ON51, ease(prog(t, L(.45), .6)), PINK, "#c9c2d4")) if m == "poll" else (lambda cc, w, h: dots(cc, w, h, 18, 22, ON32, ease(prog(t, L(.68), .5)), PINK, "#8fa6c8")))
    if m == "paint":
        f = ease(prog(t, L(.42), L(.9) - L(.42)))
        def pic(cc, w, h):
            def scene(k): rect(cc, 0, 0, w, h, mix("#c4c4c8", "#ffb3c4", k)); circle(cc, w * .76, h * .24, h * .13, mix("#dcdcde", "#ffe08a", k)); rect(cc, 0, h * .74, w, h * .3, mix("#a5a5aa", "#c77fb0", k)); mc.crush(cc, w * .34, h * .95, h * .72, t * .3, hearts=k > .5, glow=k) ; person(cc, w * .64, h * .95, h * .62, mix("#6d6d74", "#3a4fd0", k))
            scene(0); x = w * 1.15 * f
            if f > 0: cc.save(); cc.clipPath(poly([(0, 0), (x + 40 * math.sin(t * 11), 0), (x - 60, h * .35), (x + 50, h * .6), (x - 40, h), (0, h)])); scene(1); cc.restore(); line(cc, x - 10, h * .5, x + 230, h * .22, "#7a4a2c", 34) if f < 1 else None; circle(cc, x - 20, h * .53, 44, PINK) if f < 1 else None
        on_board(c, board_rect(cam, W, H, bd, .88, .82, yaw), pic)
    if m == "mutual":
        x0, y0, x1, y1 = kx + 30 * s, ky - 66 * s, q[0] - 105 * u, ky - 66 * s; f = ease(prog(t, L(.12), .7))
        if f > 0: arr = lambda a, b, col_, al=1: (line(c, *a, *b, NAVY, 24, al), line(c, *a, *b, col_, 13, al), c.drawPath(mc.heart_path(b[0], b[1], 46 * u), paint(col_, al)), c.drawPath(mc.heart_path(b[0], b[1], 46 * u), paint(NAVY, al, stroke=5))); arr((x0, y0), (lerp(x0, x1, f), lerp(y0, y1, f)), PINK)
        g = vis(t, L(.5)); yb = y0 + 190 * u
        if g > 0: line(c, x1, yb, x0 + 10 * u, yb, "#ffffff", 12, .9 * g, dash=([20, 18], 0)); k = eback(vis(t, L(.68))) if t > L(.68) else 0; mx = (x0 + x1) / 2; [line(c, mx - 42 * u * k, yb - 42 * u * k * d_, mx + 42 * u * k, yb + 42 * u * k * d_, col_, w_) for col_, w_ in ((NAVY, 30), ("#ff4d5e", 17)) for d_ in (-1, 1)] if k else None
        after = [("SPEED DATES: 0 MUTUAL", .6, .12, vis(t, L(.74)), ACCENT, NAVY)]
    _shadow(c, kx, ky, kh); mc.kai(c, kx, ky, kh, t, pose, expr, seed=7.7)
    for lab, dx, dy, a, bg, fg in after:
        q_ = _pt(cam, W, H, P(dx, dy, .35))
        if q_: _label(c, lab, q_[0], q_[1], 29 * u, a, bg=bg, fg=fg, W=W)
    c.restore(); _series(c, W, H, t, S, u, m)

SCENES = {"cf14_stage": cf14_stage, "cf14_rail": cf14_rail}
