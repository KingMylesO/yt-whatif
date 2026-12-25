"""Batch 11 Crush Files Shorts (1080x1920): #4 pupils (cf11_cafe), #5 can't stop thinking (cf11_snow).

Same "3D world, 2D character" look as Crush Files #1-#3 (scenes_cf01.py, scenes_b7_crush.py), new sets and light:
  cf11_cafe - a cosy low-poly cafe-library on a rainy blue-hour evening: teal walls, plank floor, pendant lamps,
              a big window onto a rainy street (rain streaks animate on the glass), a door the Crush walks in
              through. Each beat has its own STATIC camera (set cached with kit3d.CACHE) plus a slow 2D dolly-in.
              Props: a big 3D eye whose pupil really changes size (ring and spoke muscles drawn over the iris),
              a tablet showing dull / exciting pictures, a second eye for pupil mimicry, a crystal ball, a maths card.
  cf11_snow - a snowy town square on Christmas evening: lit house fronts, a big Christmas tree with a star,
              pines, a snowman, lamp posts, fairy lights and falling snow. The camera orbits slowly around Kai
              every frame. Props: thought bubbles, a brain scanner, a sphere brain with a glowing reward core,
              a compass that keeps swinging back to the Crush, a 3-bar schematic chart and a calendar block.
Kai is framed by scenes_b7_crush.kcam (head ~0.21H, feet ~0.57H); captions burn in at 0.635H, the CTA
button sits at 0.75H (floor only there).
"""
import math
import numpy as np
import skia
from core import *
from scenes import vis
import kit3d as K
import mc
from scenes_cf01 import _shadow
from scenes_b7_crush import kcam, _p, _rot, _label, _series

NAVY = "#0b1030"
PINK = "#ff3d6e"
TEAL = "#2f6b6a"
AMBER = "#ffb54a"


def _pt(cam, W, H, p):
    a = K.anchor(cam, W, H, p, 0.0)
    return (a[0], a[1]) if a else None


def _quad_screen(cam, W, H, pts):
    out = [_pt(cam, W, H, p) for p in pts]
    return None if any(q is None for q in out) else out


# ====================================================================== shared props
def eye3d(ctr, r, pf, yaw, iris="#7a4a22", iris_hi="#b87a3a"):
    """A big 3D eyeball facing the camera: white sphere, iris disc, pupil disc (pf = pupil / iris radius)."""
    cx, cy, cz = ctr
    d = 0.79 * r
    ball = K.sphere(cx, cy, cz, r, "#fbf6ee", 8, 16)
    ir = K.cylinder(0, 0, 0, 0.62 * r, 0.02 * r, iris, n=22, top=iris).tilted(90).moved(cx, cy, cz + d).biased(0.02)
    ring = K.cylinder(0, 0, 0, 0.5 * r, 0.03 * r, iris_hi, n=22, top=iris_hi).tilted(90).moved(cx, cy, cz + d).biased(0.04)
    pu = K.cylinder(0, 0, 0, pf * 0.62 * r, 0.04 * r, "#0d0f1c", n=22, top="#0d0f1c").tilted(90).moved(cx, cy, cz + d).biased(0.06)
    hl = K.sphere(cx - 0.2 * r, cy + 0.22 * r, cz + 0.93 * r, 0.09 * r, "#ffffff", 4, 8, bias=0.1)
    hl.glow = "#ffffff"
    return [m.turned(yaw, ctr) for m in (ball, ir, ring, pu, hl)]


def _eye_outline(c, cam, W, H, ctr, r, a=1.0):
    """Toon outline around a 3D eyeball (matches the characters' navy outlines); returns (x, y, R px)."""
    an = K.anchor(cam, W, H, (ctr[0], ctr[1] - r, ctr[2]), 2 * r)
    if not an:
        return None
    x, y, h = an[0], an[1] - an[2] / 2, an[2] / 2
    c.drawCircle(x, y, h + 1.5, paint(NAVY, a, stroke=6))
    return x, y, h


def _iris_screen(cam, W, H, ctr, r, yaw):
    """Screen centre and radius (px) of the iris disc."""
    v = _rot((0, 0, 0.8 * r), yaw)
    p = (ctr[0] + v[0], ctr[1] + v[1] - 0.62 * r, ctr[2] + v[2])
    an = K.anchor(cam, W, H, p, 1.24 * r)
    return (an[0], an[1] - an[2] / 2, an[2] / 2) if an else None


def _xmark(c, x, y, s, a):
    if a <= 0:
        return
    for sgn in (-1, 1):
        line(c, x - s, y - s * sgn, x + s, y + s * sgn, NAVY, s * 0.55, a)
        line(c, x - s, y - s * sgn, x + s, y + s * sgn, "#ff4d5e", s * 0.32, a)


# ====================================================================== #4 PUPILS: cafe-library, rainy blue hour
KP_C = (-0.2, 0.0, 0.0)
_CAFE = {}
CAFE_LIGHT = K.Light((-0.35, 0.8, 0.6), 0.62, 0.46, tint="#ffe3c0")
WIN = ((-2.3, 1.05, -3.18), (0.3, 1.05, -3.18), (0.3, 2.55, -3.18), (-2.3, 2.55, -3.18))
DOOR_AT = (1.3, 0.0, -2.85)
LAMPS = ((-1.3, -2.2), (0.9, -1.5), (2.5, -2.6))


def _table(x, z, top="#c98f5a"):
    return [K.cylinder(x, 0.0, z, 0.24, 0.03, "#3a2a2a", n=12), K.cylinder(x, 0.03, z, 0.045, 0.69, "#3a2a2a", n=8),
            K.cylinder(x, 0.72, z, 0.45, 0.05, top, n=16, top=mix(top, "#ffffff", 0.12), bias=0.2)]


def _chair(x, z, face=1, colr="#d9643f"):
    zb = z - 0.22 * face
    return [K.box(x - 0.2, 0.42, z - 0.2, x + 0.2, 0.47, z + 0.2, colr, bias=0.1),
            K.box(x - 0.2, 0.47, zb - 0.03, x + 0.2, 0.92, zb + 0.03, colr, bias=0.05),
            K.box(x - 0.18, 0.0, z - 0.18, x - 0.14, 0.42, z - 0.14, "#3a2a2a"), K.box(x + 0.14, 0.0, z - 0.18, x + 0.18, 0.42, z - 0.14, "#3a2a2a"),
            K.box(x - 0.18, 0.0, z + 0.14, x - 0.14, 0.42, z + 0.18, "#3a2a2a"), K.box(x + 0.14, 0.0, z + 0.14, x + 0.18, 0.42, z + 0.18, "#3a2a2a")]


def _cup(x, y, z, colr="#f4efe4"):
    return [K.cylinder(x, y, z, 0.09, 0.012, colr, n=10, bias=0.3), K.cylinder(x, y + 0.012, z, 0.05, 0.08, colr, n=10, r_top=0.01255, top="#6b3e22", bias=0.35)]


def _cafe_set():
    if "M" in _CAFE:
        return _CAFE["M"], _CAFE["F"]
    M = [K.quad((-3.6, 0, 5), (3.6, 0, 5), (3.6, 0, -3.2), (-3.6, 0, -3.2), "#7a4e34", layer=0),
         K.quad((-3.6, 0, -3.2), (3.6, 0, -3.2), (3.6, 3.0, -3.2), (-3.6, 3.0, -3.2), TEAL, layer=0),
         K.quad((-3.6, 0, 5), (-3.6, 0, -3.2), (-3.6, 3.0, -3.2), (-3.6, 3.0, 5), mix(TEAL, NAVY, 0.2), layer=0),
         K.quad((3.6, 0, -3.2), (3.6, 0, 5), (3.6, 3.0, 5), (3.6, 3.0, -3.2), mix(TEAL, NAVY, 0.2), layer=0),
         K.quad((-3.6, 3.0, -3.2), (3.6, 3.0, -3.2), (3.6, 3.0, 5), (-3.6, 3.0, 5), "#2a2220", layer=0)]
    for k in range(16):                                    # planks
        x0 = -3.6 + k * 0.45
        if k % 2:
            M.append(K.quad((x0, 0.004, 5), (x0 + 0.45, 0.004, 5), (x0 + 0.45, 0.004, -3.2), (x0, 0.004, -3.2), "#8a5a3c", layer=1))
    for z in (-1.6, 0.4, 2.4):                              # plank joints across
        M.append(K.quad((-3.6, 0.006, z + 0.02), (3.6, 0.006, z + 0.02), (3.6, 0.006, z), (-3.6, 0.006, z), "#5e3a26", layer=1))
    M += [K.box(-3.6, 0, -3.2, 3.6, 0.95, -3.13, "#245453", layer=1, outline=0.5),
          K.box(-3.6, 0.93, -3.2, 3.6, 1.0, -3.09, "#e8d9b8", layer=1, outline=0.6)]
    # window (blue-hour street drawn in 2D inside it), sill
    M.append(K.quad(*WIN, "#2c4f93", layer=1, glow="#5d7fc8"))
    frames = []
    for x0, y0, x1, y1 in ((-2.38, 0.98, 0.38, 1.07), (-2.38, 2.53, 0.38, 2.62), (-2.38, 0.98, -2.28, 2.62),
                           (0.28, 0.98, 0.38, 2.62), (-1.05, 1.05, -0.95, 2.55), (-2.3, 1.84, 0.3, 1.9)):
        frames.append(K.box(x0, y0, -3.2, x1, y1, -3.1, "#f2e6cc", layer=1, outline=0.6))
    frames.append(K.box(-2.45, 0.95, -3.2, 0.45, 1.0, -2.98, "#f2e6cc", layer=1, outline=0.6))
    M += frames
    # door with a glass pane, frame and knob
    M += [K.box(0.85, 0.0, -3.2, 1.75, 2.25, -3.14, "#8a4b2f", layer=1, outline=0.8),
          K.quad((1.0, 1.25, -3.135), (1.6, 1.25, -3.135), (1.6, 2.08, -3.135), (1.0, 2.08, -3.135), "#3d63a8", layer=1, glow="#6d8fd8"),
          K.box(0.78, 0.0, -3.2, 0.86, 2.32, -3.1, "#f2e6cc", layer=1, outline=0.6),
          K.box(1.74, 0.0, -3.2, 1.82, 2.32, -3.1, "#f2e6cc", layer=1, outline=0.6),
          K.box(0.78, 2.25, -3.2, 1.82, 2.32, -3.1, "#f2e6cc", layer=1, outline=0.6),
          K.sphere(1.62, 1.05, -3.1, 0.04, ACCENT, 3, 6, layer=1)]
    # chalkboard + shelf with cups and a plant on the right of the back wall
    M += [K.box(2.05, 1.25, -3.2, 3.1, 2.15, -3.15, "#1d2a2a", layer=1, outline=0.8),
          K.box(2.0, 1.2, -3.2, 3.15, 1.26, -3.12, "#c98f5a", layer=1, outline=0.6),
          K.box(2.0, 2.35, -3.2, 3.4, 2.4, -2.95, "#c98f5a")]
    for i, colr in enumerate(("#ff8f6b", "#f4efe4", ACCENT, "#5fd3c4")):
        M.append(K.cylinder(2.15 + i * 0.22, 2.4, -3.07, 0.06, 0.11, colr, n=8, bias=0.1))
    M += [K.cylinder(3.2, 2.4, -3.07, 0.07, 0.12, "#c86b4a", n=8, bias=0.1), K.sphere(3.2, 2.6, -3.07, 0.13, "#3fae6a", 4, 7, bias=0.12)]
    # bookshelf in the back-left corner
    M.append(K.box(-3.6, 0.0, -3.2, -2.5, 2.7, -2.82, "#6b4030"))
    for row in range(5):
        y = 0.12 + row * 0.52
        M.append(K.box(-3.55, y, -2.86, -2.55, y + 0.03, -2.8, "#8a5a3c", bias=0.1))
        for j in range(7):
            colr = ("#ff6b6b", "#5fd3c4", ACCENT, "#9b8cff", "#ff9e6b", "#f4efe4", "#4f7be8")[(j + row * 3) % 7]
            hgt = 0.3 + 0.1 * ((j * 7 + row) % 3) / 2
            M.append(K.box(-3.5 + j * 0.13, y + 0.03, -2.86, -3.39 + j * 0.13, y + 0.03 + hgt, -2.79, colr, outline=0.6, bias=0.15))
    # tables, chairs, cups
    M += _table(-1.3, -2.2) + _chair(-1.95, -2.2, 1, "#d9643f") + _chair(-0.65, -2.2, 1, "#e08a3a")
    M += _cup(-1.42, 0.77, -2.12) + _cup(-1.1, 0.77, -2.3, "#ffd6a0")
    M += _table(1.5, -1.3, "#b97c4a") + _chair(2.15, -1.3, 1, "#5fa8a0")
    M += _cup(1.45, 0.77, -1.2)
    # pastry case in the back right
    M += [K.box(2.15, 0.0, -2.95, 3.5, 0.95, -2.3, "#c98f5a"),
          K.box(2.2, 0.95, -2.9, 3.45, 1.25, -2.35, "#bfe6ff", bias=0.1)]
    for i, colr in enumerate(("#ff8fb1", "#ffd27a", "#c9b8ff", "#ff8f6b")):
        M.append(K.cylinder(2.4 + i * 0.3, 0.95, -2.62, 0.1, 0.1, colr, n=10, bias=0.05))
    # plants on the floor
    for x, z in ((-2.9, -1.6), (3.0, -1.4)):
        M += [K.cylinder(x, 0.0, z, 0.2, 0.36, "#c86b4a", n=10, r_top=0.24, top="#5a3a26"),
              K.sphere(x, 0.62, z, 0.3, "#3f9e6a", 4, 8, bias=0.2), K.sphere(x + 0.12, 0.86, z, 0.2, "#4fb27a", 4, 7, bias=0.3)]
    # pendant lamps
    for x, z in LAMPS:
        M += [K.cylinder(x, 2.15, z, 0.012, 0.85, "#2a2220", n=5),
              K.cylinder(x, 1.92, z, 0.27, 0.24, AMBER, n=14, r_top=0.0127, top="#c9862a", bias=0.1)]
        b = K.sphere(x, 1.9, z, 0.08, "#fff1c8", 4, 8, bias=0.2); b.glow = "#ffd27a"; M.append(b)
    _CAFE["M"], _CAFE["F"] = M, frames
    return M, frames


def _street(c, q, a=1.0):
    """Rainy blue-hour street seen through the window (2D, clipped to the window quad)."""
    xs = [p[0] for p in q]; ys = [p[1] for p in q]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys); w, h = x1 - x0, y1 - y0
    c.save(); c.clipPath(poly(q), doAntiAlias=True)
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), paint(shader=lin(0, y0, 0, y1, [(0, "#1b2a63", 1), (0.6, "#3e5fae", 1), (1, "#5b74b8", 1)])))
    rnd = np.random.default_rng(4)
    bx = x0 - 10
    while bx < x1:
        bw = w * rnd.uniform(0.12, 0.22); bh = h * rnd.uniform(0.35, 0.7)
        rect(c, bx, y1 - h * 0.2 - bh, bw, bh + h * 0.2, mix("#141d42", "#22306a", rnd.random() * 0.5))
        for i in range(int(bw // (w * 0.05))):
            for j in range(int(bh // (h * 0.09))):
                if rnd.random() < 0.45:
                    rect(c, bx + 6 + i * w * 0.05, y1 - h * 0.2 - bh + 8 + j * h * 0.09, w * 0.025, h * 0.04, "#ffd27a", 0.85)
        bx += bw + w * 0.02
    rect(c, x0, y1 - h * 0.2, w, h * 0.2, "#1e2c5c")                      # wet street
    for k in range(6):
        rx = x0 + w * (0.1 + 0.16 * k)
        rect(c, rx, y1 - h * 0.17, w * 0.02, h * 0.15, "#ffd27a", 0.25)
    lx = x0 + w * 0.72                                                     # street lamp
    line(c, lx, y1 - h * 0.2, lx, y0 + h * 0.3, "#0f1636", w * 0.012)
    c.drawCircle(lx, y0 + h * 0.3, w * 0.16, paint(shader=rad(lx, y0 + h * 0.3, w * 0.16, [(0, "#ffe2a0", 0.75), (1, "#ffe2a0", 0)])))
    circle(c, lx, y0 + h * 0.3, w * 0.012, "#fff4d0")
    c.restore()


def _rain(c, q, t, a=1.0):
    xs = [p[0] for p in q]; ys = [p[1] for p in q]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys); w, h = x1 - x0, y1 - y0
    c.save(); c.clipPath(poly(q), doAntiAlias=True)
    rnd = np.random.default_rng(8)
    for k in range(60):
        rx, ry0, sp = rnd.random(), rnd.random(), 0.9 + 0.8 * rnd.random()
        y = y0 + ((ry0 + t * sp) % 1.0) * (h + 40) - 20; x = x0 + rx * w - (y - y0) * 0.08
        line(c, x, y, x - 2.5, y + 16, "#cfe0ff", 1.6, 0.45 * a)
    for k in range(26):                                                    # drops on the glass sliding down
        rx, ry0, sp = rnd.random(), rnd.random(), 0.05 + 0.08 * rnd.random()
        x = x0 + rx * w; y = y0 + ((ry0 + t * sp) % 1.0) * h
        circle(c, x, y, 3.2 + 2 * rnd.random(), "#dfeaff", 0.55 * a)
        line(c, x, y - 2, x, y - 14, "#dfeaff", 1.2, 0.25 * a)
    c.restore()


CAFE_YAW = {"hook": -6, "muscles": 7, "study": -8, "nudge": 4, "mimic": 0, "light": -4, "end": 6}


def _cafe_bg(c, W, H, t, cam, key):
    M, frames = _cafe_set()
    q = _quad_screen(cam, W, H, WIN)

    def draw(cc):
        fill_bg(cc, W, H, "#1c1418", "#2a1c18")
        K.render(cc, W, H, cam, M, light=CAFE_LIGHT, fog=("#2a1c18", 5.0, 14.0, 0.35))
        if q:
            _street(cc, q)
            K.render(cc, W, H, cam, frames, light=CAFE_LIGHT)
        K.glow_points(cc, W, H, cam, [((x, 1.85, z), 1.1, "#ffcf7a") for x, z in LAMPS] + [((-1.0, 1.8, -3.1), 1.7, "#7f9fe8")])
        cc.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), paint(shader=rad(W / 2, H * 0.42, H * 0.75, [(0, "#000000", 0), (1, "#000000", 0.35)])))
    K.CACHE.draw(c, W, H, key, draw)
    if q:
        _rain(c, q, t)


def _tablet(ctr, yaw, colr="#2b2f45"):
    cx, cy, cz = ctr
    body = K.box(cx - 0.36, cy - 0.27, cz - 0.03, cx + 0.36, cy + 0.27, cz + 0.03, colr).turned(yaw, ctr)
    scr = K.box(cx - 0.32, cy - 0.23, cz + 0.03, cx + 0.32, cy + 0.23, cz + 0.04, "#f4f6ff", bias=0.1).turned(yaw, ctr)
    stand = K.box(cx - 0.04, cy - 0.62, cz - 0.04, cx + 0.04, cy - 0.27, cz + 0.04, "#3a2a2a").turned(yaw, ctr)
    return [stand, body, scr]


def _tablet_rect(cam, W, H, ctr, yaw):
    pts = [(-0.32, -0.23), (0.32, -0.23), (0.32, 0.23), (-0.32, 0.23)]
    out = []
    for dx, dy in pts:
        v = _rot((dx, dy, 0.045), yaw)
        p = _pt(cam, W, H, (ctr[0] + v[0], ctr[1] + v[1], ctr[2] + v[2]))
        if p is None:
            return None
        out.append(p)
    return out


def _pic(c, q, kind, t, a=1.0):
    """Picture on the tablet screen: dull (a grey mug), pleasant (fireworks), scary (a storm)."""
    xs = [p[0] for p in q]; ys = [p[1] for p in q]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys); w, h = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    c.save(); c.clipPath(poly(q), doAntiAlias=True)
    if kind == "dull":
        rect(c, x0, y0, w, h, "#c9ccd6", a)
        rrect(c, cx - w * 0.14, cy - h * 0.2, w * 0.28, h * 0.42, 8, "#9aa0b0", a); rrect(c, cx - w * 0.14, cy - h * 0.2, w * 0.28, h * 0.42, 8, NAVY, a, stroke=3)
        c.drawArc(skia.Rect.MakeLTRB(cx + w * 0.08, cy - h * 0.1, cx + w * 0.26, cy + h * 0.12), -90, 180, False, paint(NAVY, a, stroke=6))
    elif kind == "fun":
        rect(c, x0, y0, w, h, "#241a5e", a)
        for k, (fx, fy, colr) in enumerate(((0.3, 0.38, ACCENT), (0.68, 0.32, "#ff6fa5"), (0.52, 0.62, "#5fd3c4"))):
            ph = (t * 0.9 + k * 0.33) % 1.0; R = h * 0.3 * eout(ph)
            for j in range(10):
                an = j * 0.628
                line(c, x0 + fx * w + math.cos(an) * R * 0.35, y0 + fy * h + math.sin(an) * R * 0.35,
                     x0 + fx * w + math.cos(an) * R, y0 + fy * h + math.sin(an) * R, colr, 3.5, a * (1 - ph))
    else:
        rect(c, x0, y0, w, h, "#3b4566", a)
        for k in range(3):
            circle(c, cx + (k - 1) * w * 0.17, cy - h * 0.12, h * 0.2, "#59627f", a)
        fl = 1.0 if (t * 2.3) % 1.0 < 0.18 else 0.0
        bolt = poly([(cx + w * 0.02, cy - h * 0.02), (cx - w * 0.07, cy + h * 0.2), (cx, cy + h * 0.2), (cx - w * 0.06, cy + h * 0.42),
                     (cx + w * 0.1, cy + h * 0.12), (cx + w * 0.02, cy + h * 0.12), (cx + w * 0.08, cy - h * 0.02)])
        c.drawPath(bolt, paint(ACCENT, a)); c.drawPath(bolt, paint(NAVY, a, stroke=2.5))
        if fl:
            rect(c, x0, y0, w, h, "#ffffff", 0.35 * a)
    c.restore()


def _muscles(c, x, y, R, pf, which, t, a):
    """Ring (sphincter) and spoke (dilator) muscles drawn over the iris."""
    if a <= 0:
        return
    rp = R * pf
    ring_a = a * (1.0 if which == "ring" else 0.35)
    spoke_a = a * (1.0 if which == "spoke" else 0.35)
    c.drawCircle(x, y, rp + R * 0.1, paint("#ff6f91", ring_a, stroke=R * 0.12))
    for k in range(14):
        an = k * 2 * math.pi / 14
        line(c, x + math.cos(an) * (rp + R * 0.2), y + math.sin(an) * (rp + R * 0.2),
             x + math.cos(an) * R * 0.95, y + math.sin(an) * R * 0.95, ACCENT, R * 0.06, spoke_a)
    if which in ("ring", "spoke"):                                         # arrows: in (squeeze) or out (pull)
        for k in range(4):
            an = k * math.pi / 2 + math.pi / 4
            r0, r1 = (R * 1.45, R * 1.12) if which == "ring" else (R * 1.12, R * 1.45)
            ax0, ay0 = x + math.cos(an) * r0, y + math.sin(an) * r0
            ax1, ay1 = x + math.cos(an) * r1, y + math.sin(an) * r1
            line(c, ax0, ay0, ax1, ay1, "#ffffff", 7, a); line(c, ax0, ay0, ax1, ay1, NAVY, 3, a)
            hx, hy = math.cos(an), math.sin(an)
            sgn = -1 if which == "ring" else 1
            tip = poly([(ax1 + sgn * hx * 12, ay1 + sgn * hy * 12), (ax1 - hy * 10, ay1 + hx * 10), (ax1 + hy * 10, ay1 - hx * 10)])
            c.drawPath(tip, paint("#ffffff", a)); c.drawPath(tip, paint(NAVY, a, stroke=2.5))


def cf11_cafe(c, W, H, t, S):
    o = S.opts; mode = o.get("mode", "hook"); u = S.u; p = clamp(t / max(S.dur, 0.1))
    yaw = CAFE_YAW[mode]
    cam = kcam(KP_C, yaw)
    kx, ky, kh = K.anchor(cam, W, H, KP_C, 1.75); s = kh / 100.0
    z = 1.0 + 0.045 * ease(p)                                              # slow dolly-in (2D push on the static camera)
    px, py = kx, ky - kh * 0.55
    c.save(); c.translate(px, py); c.scale(z, z); c.translate(-px, -py)
    _cafe_bg(c, W, H, t, cam, f"cf11_cafe_{yaw}")

    pose, expr = "idle", "neutral"
    props, eyes = [], []                                                   # eyes: (ctr, r, pf, label)
    L = 0.42                                                               # neutral pupil fraction
    dim = 0.0

    # ---------------------------------------------------------------- the Crush
    ca_at = None
    if mode == "hook":
        wk = eout(prog(t, 0.15, 2.2)); ca_at = (lerp(DOOR_AT[0], 1.05, wk), 0.0, lerp(DOOR_AT[2], -2.4, wk))
    elif mode == "nudge":
        ca_at = (0.5, 0.0, -2.7)
    elif mode == "end":
        ca_at = (0.55, 0.0, -2.9)
    if ca_at:
        ca = K.anchor(cam, W, H, ca_at, 1.75)
        al = vis(t, 0.1, d=0.5) if mode != "end" else vis(t, S.lt(0, 0.15), d=0.6)
        if ca and al > 0:
            _shadow(c, ca[0], ca[1], ca[2], al); mc.crush(c, ca[0], ca[1], ca[2], t, a=al, flip=True)

    if mode == "hook":
        hit = S.lt(0, 0.38)
        expr = "neutral" if t < hit else ("shocked" if t < hit + 0.8 else "blush")
        ectr = _p(KP_C, -0.8, 1.5, 0.15, yaw)
        pf = lerp(L, 0.7, ease(prog(t, hit + 0.1, 1.0)))
        eyes.append((ectr, 0.27, pf, vis(t, hit - 0.1, d=0.35), None))
    elif mode == "muscles":
        f1, f2, f3 = S.lt(0, 0.3), S.lt(0, 0.52), S.lt(0, 0.74)
        ectr = _p(KP_C, 0.72, 1.45, 0.15, yaw)
        if t < f1:
            pf = L; which = None
        elif t < f2:
            pf = lerp(L, 0.22, ease(prog(t, f1, 0.8))); which = "ring"
        elif t < f3:
            pf = lerp(0.22, 0.75, ease(prog(t, f2, 0.8))); which = "spoke"
        else:
            pf = lerp(0.75, L, ease(prog(t, f3, 1.0))); which = None
        pose, expr = ("point", "curious") if t < f3 else ("shrug", "nervous")
        eyes.append((ectr, 0.29, pf, vis(t, 0.1), ("muscles", which, f1, f2, f3)))
    elif mode == "study":
        pose, expr = "point", "curious"
        tctr = _p(KP_C, -0.82, 1.3, 0.1, yaw)
        props += _tablet(tctr, yaw)
        seq = ["dull", "fun", "dull", "scary", "fun"]
        t0 = S.lt(0, 0.12); k = int(clamp((t - t0) / 1.55, 0, len(seq) - 1)) if t > t0 else 0
        kind = seq[k]
        tgt = 0.36 if kind == "dull" else 0.62
        prev = seq[max(k - 1, 0)]; prv = 0.36 if prev == "dull" else 0.62
        pf = lerp(prv, tgt, ease(prog(t, t0 + k * 1.55, 0.7))) if t > t0 else 0.36
        ectr = _p(KP_C, 0.8, 1.45, 0.15, yaw)
        eyes.append((ectr, 0.27, pf, vis(t, 0.1), ("study", kind, tctr)))
    elif mode == "nudge":
        cta_on = t >= S.ls(1) - 0.15
        pose, expr = ("wave", "happy") if cta_on else ("idle", "blush")
        ectr = _p(KP_C, -0.8, 1.5, 0.15, yaw)
        pf = lerp(L, 0.54, ease(prog(t, S.lt(0, 0.35), 1.2)))
        eyes.append((ectr, 0.27, pf, 1.0, ("nudge",)))
    elif mode == "mimic":
        pose, expr = ("think", "curious") if t < S.lt(0, 0.66) else ("idle", "happy")
        tctr = _p(KP_C, -0.82, 1.3, 0.1, yaw)
        props += _tablet(tctr, yaw, colr="#3a3f5c")
        drive = lambda tt: 0.45 + 0.2 * math.sin(tt * 1.7)
        eyes.append((_p(KP_C, -0.82, 1.3, 0.24, yaw), 0.19, drive(t), vis(t, 0.2), ("screen",)))
        eyes.append((_p(KP_C, 0.8, 1.45, 0.15, yaw), 0.27, drive(t - 0.45), vis(t, 0.5), ("you",)))
    elif mode == "light":
        f1, f2 = S.lt(0, 0.28), S.lt(0, 0.62)
        ectr = _p(KP_C, 0.8, 1.45, 0.15, yaw)
        if t < f1:
            pose, expr = "shrug", "neutral"; pf = L
            props += [K.cylinder(*_p(KP_C, -0.82, 1.0, 0.1, yaw)[:1], 1.0, _p(KP_C, -0.82, 1.0, 0.1, yaw)[2], 0.14, 0.1, "#c98f5a", n=10),
                      K.sphere(*_p(KP_C, -0.82, 1.3, 0.1, yaw), 0.22, "#9b7cff", 6, 12, bias=0.2)]
        elif t < f2:
            pose, expr = "idle", "shocked"
            dim = 0.5 + 0.5 * math.sin((t - f1) * 3.4 - math.pi / 2)
            pf = lerp(0.2, 0.8, dim)
        else:
            pose, expr = "think", "curious"
            pf = lerp(0.4, 0.55, ease(prog(t, f2 + 0.3, 1.0)))
            props += _tablet(_p(KP_C, -0.82, 1.3, 0.1, yaw), yaw, colr="#2f6b6a")
        eyes.append((ectr, 0.27, pf, vis(t, 0.1), ("light", f1, f2)))
    elif mode == "end":
        pose, expr = ("wave", "lovestruck") if t > S.lt(0, 0.6) else ("idle", "happy")

    for ectr, r, pf, al, info in eyes:
        if al > 0:
            sc_ = lerp(0.5, 1.0, eback(al))
            props += eye3d(ectr, r * sc_, pf, yaw)
    if props:
        K.render(c, W, H, cam, props, light=K.Light((-0.35, 0.75, 0.7), 0.66, 0.42, tint="#fff0dc"))
    eye_px = []
    for ectr, r, pf, al, info in eyes:
        if al > 0:
            sc_ = lerp(0.5, 1.0, eback(al))
            _eye_outline(c, cam, W, H, ectr, r * sc_, al)
            eye_px.append((_iris_screen(cam, W, H, ectr, r * sc_, yaw), pf, al, info, ectr, r))

    # ---------------------------------------------------------------- 2D layers over props (before Kai)
    if mode == "study":
        q = _tablet_rect(cam, W, H, tctr, yaw)
        if q:
            _pic(c, q, kind, t)
            xs = [a_[0] for a_ in q]; yb = max(a_[1] for a_ in q)
            _label(c, {"dull": "DULL", "fun": "EXCITING", "scary": "SCARY"}[kind], sum(xs) / 4, yb + 40 * u, 30 * u, 1.0,
                   bg="#5b6488" if kind == "dull" else PINK, W=W)
    elif mode == "mimic":
        q = _tablet_rect(cam, W, H, tctr, yaw)
        if q:
            pass
    elif mode == "light" and t >= S.lt(0, 0.62):
        q = _tablet_rect(cam, W, H, _p(KP_C, -0.82, 1.3, 0.1, yaw), yaw)
        if q:
            xs = [a_[0] for a_ in q]; ys = [a_[1] for a_ in q]
            cx_, cy_ = sum(xs) / 4, sum(ys) / 4
            pa = vis(t, S.lt(0, 0.64))
            sz = fit("17 × 24 = ?", (max(xs) - min(xs)) * 0.86, 56 * u, 900)
            text(c, "17 × 24 = ?", cx_, cy_, sz, NAVY, pa, w=900)

    if dim > 0:                                                            # the room's lights dim and brighten
        c.drawRect(skia.Rect.MakeLTRB(-50, -50, W + 50, H + 50), paint("#05060f", 0.62 * dim))

    _shadow(c, kx, ky, kh)
    mc.kai(c, kx, ky, kh, t, pose, expr, seed=4.1)

    # ---------------------------------------------------------------- labels and overlays on top
    for scr, pf, al, info, ectr, r in eye_px:
        if not scr or not info:
            continue
        ex, ey, R = scr
        if info[0] == "muscles":
            _, which, f1, f2, f3 = info
            _muscles(c, ex, ey, R, pf, which, t, vis(t, f1 - 0.2) * (1 - prog(t, f3 + 0.6, 0.4)))
            lab = {"ring": "RING: SQUEEZES", "spoke": "SPOKES: PULL WIDE"}.get(which)
            if lab:
                _label(c, lab, ex, ey + R * 2.6, 30 * u, 1.0, bg="#d6336c" if which == "ring" else NAVY,
                       fg="#ffffff" if which == "ring" else ACCENT, W=W)
            elif t >= f3:
                _label(c, "AUTOMATIC", ex, ey + R * 2.6, 30 * u, vis(t, f3 + 0.1), fg=NAVY, bg=ACCENT, W=W)
        elif info[0] == "study":
            if info[1] != "dull":
                _label(c, "WIDER", ex, ey + R * 2.4, 30 * u, vis(t, S.lt(0, 0.2)), fg=NAVY, bg=ACCENT, W=W)
        elif info[0] == "nudge":
            _label(c, "+ A LITTLE", ex, ey + R * 2.4, 30 * u, vis(t, S.lt(0, 0.45)), fg=NAVY, bg=ACCENT, W=W)
        elif info[0] == "screen":
            _label(c, "ON SCREEN", ex, ey + R * 3.0, 30 * u, al, W=W)
        elif info[0] == "you":
            _label(c, "YOU" if t < S.lt(0, 0.66) else "CAN'T FAKE IT", ex, ey + R * 2.4, 30 * u, al,
                   fg=NAVY if t < S.lt(0, 0.66) else "#ffffff", bg=ACCENT if t < S.lt(0, 0.66) else PINK, W=W)
        elif info[0] == "light":
            _, f1, f2 = info
            if t < f1:
                cb = _pt(cam, W, H, _p(KP_C, -0.82, 1.3, 0.1, yaw))
                if cb:
                    _xmark(c, cb[0], cb[1], 40 * u, vis(t, S.lt(0, 0.12)))
                    _label(c, "MIND-READING?", cb[0], cb[1] + 130 * u, 30 * u, vis(t, 0.2), W=W)
            elif t < f2:
                _label(c, "LIGHT: BIG EFFECT", ex, ey + R * 2.4, 30 * u, vis(t, f1 + 0.1), fg=NAVY, bg=ACCENT, W=W)
                for lx_, lz_ in LAMPS[:2]:
                    lp = _pt(cam, W, H, (lx_, 1.9, lz_))
                    if lp:
                        c.drawCircle(lp[0], lp[1], 90 * u, paint(shader=rad(lp[0], lp[1], 90 * u, [(0, "#fff1c8", 0.9 * (1 - dim)), (1, "#fff1c8", 0)])))
            else:
                _label(c, "EFFORT: WIDER TOO", ex, ey + R * 2.4, 30 * u, vis(t, f2 + 0.2), W=W)

    if mode == "end":
        items = [("EXCITEMENT?", S.lt(0, 0.05), -1), ("A DIM ROOM?", S.lt(0, 0.3), 1), ("A TRICKY SUM?", S.lt(0, 0.5), -1)]
        for k, (lab, t0, side) in enumerate(items):
            _label(c, lab, kx - 330 * u, ky - (80 - 15 * k) * s, 30 * u, vis(t, t0),
                   bg=(PINK, "#3d4a8a", TEAL)[k], W=W)
    c.restore()
    _series(c, W, H, t, S, u, mode)


# ====================================================================== #5 THINKING: snowy square, Christmas evening
KP_S = (0.0, 0.0, 0.0)
_SNOW = []
NIGHT_LIGHT = K.Light((0.5, 0.7, 0.6), 0.6, 0.45, tint="#d6defc")
TREE_AT = (1.5, -5.6)
LAMP_POSTS = ((-2.0, -2.8), (3.0, -3.6))
SNOWMAN = (-1.75, -2.1)


def _pine(x, z, h, leaf="#2f6b55", snow=True):
    M = [K.cylinder(x, 0, z, 0.08 * h / 2, 0.2 * h, "#5a3a2a", n=6)]
    for k in range(3):
        y0 = 0.18 * h + k * 0.25 * h; r = (0.42 - 0.1 * k) * h * 0.55
        M.append(K.cylinder(x, y0, z, r, 0.38 * h, mix(leaf, "#ffffff", 0.05 * k), n=9, r_top=0.012, bias=0.1 + 0.1 * k))
        if snow:
            M.append(K.cylinder(x, y0 + 0.25 * h, z, r * 0.36, 0.13 * h, "#eef3ff", n=9, r_top=0.012, bias=0.15 + 0.1 * k))
    return M


def _star_mesh(x, y, z, r, colr):
    pts = []
    for k in range(10):
        an = math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.45
        pts.append((rr * math.cos(an), rr * math.sin(an)))
    m = K.extrude(pts, r * 0.3, colr, mix(colr, "#ffffff", 0.3), outline=0.0).moved(x, y, z)
    m.glow = "#ffe9a0"
    return m


def _snow_set():
    if _SNOW:
        return _SNOW
    M = [K.quad((-30, 0, 10), (30, 0, 10), (30, 0, -30), (-30, 0, -30), "#e8eefc", layer=0),
         K.quad((-30, 0.005, -6.2), (30, 0.005, -6.2), (30, 0.005, -7.6), (-30, 0.005, -7.6), "#9aa6c8", layer=1),
         K.quad((-1.0, 0.004, 4), (1.0, 0.004, 4), (1.2, 0.004, -6.2), (-1.2, 0.004, -6.2), "#cdd6ef", layer=1)]
    rnd = np.random.default_rng(31)
    for k in range(22):                                                     # snow ripples and footprints
        x, zz = rnd.uniform(-3.5, 3.5), rnd.uniform(-5.5, 3.5)
        w = rnd.uniform(0.25, 0.7)
        M.append(K.quad((x - w, 0.003, zz + w * 0.3), (x + w, 0.003, zz + w * 0.3), (x + w * 0.8, 0.003, zz - w * 0.3),
                        (x - w * 0.7, 0.003, zz - w * 0.3), "#d3dcf4" if k % 2 else "#f7f9ff", layer=1))
    for k in range(9):
        zz = 3.2 - k * 0.55
        for sx in (-0.12, 0.12):
            xx = 0.55 + sx + 0.06 * math.sin(k * 1.7)
            M.append(K.quad((xx - 0.05, 0.004, zz + 0.1 + sx), (xx + 0.05, 0.004, zz + 0.1 + sx), (xx + 0.05, 0.004, zz - 0.06 + sx),
                            (xx - 0.05, 0.004, zz - 0.06 + sx), "#b9c4e6", layer=1))
    for gx, gz, gw, colr, rib in ((-1.25, -2.75, 0.3, "#e8344e", ACCENT), (-0.9, -3.05, 0.22, "#2fb7a5", "#ffffff"),
                                  (0.95, -3.3, 0.28, "#4f7be8", ACCENT), (1.2, -2.95, 0.2, ACCENT, "#e8344e")):
        M += [K.box(gx - gw / 2, 0, gz - gw / 2, gx + gw / 2, gw * 0.9, gz + gw / 2, colr),
              K.box(gx - 0.035, 0, gz - gw / 2 - 0.005, gx + 0.035, gw * 0.9 + 0.005, gz + gw / 2 + 0.005, rib, bias=0.05),
              K.box(gx - gw / 2 - 0.005, 0, gz - 0.035, gx + gw / 2 + 0.005, gw * 0.9 + 0.006, gz + 0.035, rib, bias=0.06)]
    # house fronts along the back
    hx = -11.0; k = 0
    cols = ("#b5473f", "#3f6f8f", "#e6c98a", "#5a8a6a", "#8a5a8a", "#c46a3a", "#3f5f9f")
    while hx < 11:
        w = 2.6 + 0.6 * ((k * 5) % 3); h = 2.2 + 0.6 * ((k * 7) % 3)
        colr = cols[k % len(cols)]; z0 = -11.0
        M.append(K.box(hx, 0, z0 - 1.5, hx + w, h, z0, colr))
        roof = K.extrude([(0, 0), (w + 0.3, 0), ((w + 0.3) / 2, 1.1)], 1.7, "#4a3a4a", "#3a2a3a").moved(hx - 0.15, h, z0 - 0.75)
        M.append(roof)
        M.append(K.extrude([(0.05, 0.05), (w + 0.25, 0.05), ((w + 0.3) / 2, 1.08)], 1.72, "#f3f6ff", "#e3e9fb").moved(hx - 0.15, h + 0.08, z0 - 0.75).biased(0.2))
        for i in range(int(w // 1.0)):
            for j in range(int((h - 0.6) // 1.2)):
                wx = hx + 0.45 + i * 1.0; wy = 0.7 + j * 1.2
                lit = ((i + j + k) % 3) != 0
                M.append(K.quad((wx, wy, z0 + 0.01), (wx + 0.55, wy, z0 + 0.01), (wx + 0.55, wy + 0.7, z0 + 0.01), (wx, wy + 0.7, z0 + 0.01),
                                "#ffd27a" if lit else "#2a3466", layer=1, glow="#ffcf70" if lit else None))
        hx += w + 0.15; k += 1
    # the big Christmas tree with a star
    tx, tz = TREE_AT
    M.append(K.cylinder(tx, 0, tz, 0.18, 0.5, "#5a3a2a", n=8))
    for k in range(4):
        y0 = 0.4 + k * 0.75; r = 1.25 - 0.27 * k
        M.append(K.cylinder(tx, y0, tz, r, 1.15, mix("#1f6b4f", "#2f8a60", k / 4), n=12, r_top=0.012, bias=0.1 * k))
    M.append(_star_mesh(tx, 3.9, tz, 0.32, ACCENT).biased(1.0))
    # pines
    for x, zz, h in ((4.2, -4.8, 2.6), (-5.2, -5.2, 2.9), (5.6, -2.6, 2.2), (-4.6, -0.8, 2.1), (6.5, -6.0, 3.0)):
        M += _pine(x, zz, h)
    # lamp posts
    for lx, lz in LAMP_POSTS:
        M += [K.cylinder(lx, 0, lz, 0.06, 2.6, "#1f2440", n=8),
              K.cylinder(lx, 2.55, lz, 0.17, 0.25, "#1f2440", n=8, r_top=0.0126, bias=0.1)]
        b = K.sphere(lx, 2.5, lz, 0.13, "#fff0c0", 4, 8, bias=0.2); b.glow = "#ffd27a"; M.append(b)
    # bench with snow
    bx, bz = -0.6, -4.2
    M += [K.box(bx - 0.75, 0.42, bz - 0.2, bx + 0.75, 0.48, bz + 0.2, "#7a4e34", bias=0.2),
          K.box(bx - 0.75, 0.48, bz - 0.2, bx + 0.75, 0.55, bz + 0.2, "#f3f6ff", bias=0.3),
          K.box(bx - 0.75, 0.55, bz - 0.24, bx + 0.75, 0.85, bz - 0.18, "#7a4e34", bias=0.15),
          K.box(bx - 0.7, 0, bz - 0.18, bx - 0.62, 0.42, bz + 0.18, "#1f2440"),
          K.box(bx + 0.62, 0, bz - 0.18, bx + 0.7, 0.42, bz + 0.18, "#1f2440")]
    # snowman
    sx, sz = SNOWMAN
    M += [K.sphere(sx, 0.32, sz, 0.36, "#f7f9ff", 6, 12), K.sphere(sx, 0.86, sz, 0.25, "#f7f9ff", 6, 12, bias=0.1),
          K.sphere(sx, 1.26, sz, 0.18, "#f7f9ff", 6, 12, bias=0.2),
          K.cylinder(sx, 1.42, sz, 0.15, 0.03, "#1f2440", n=10, bias=0.3), K.cylinder(sx, 1.44, sz, 0.1, 0.18, "#1f2440", n=10, bias=0.35),
          K.cylinder(0, 0, 0, 0.035, 0.18, "#ff8a3a", n=6, r_top=0.012).tilted(90).moved(sx, 1.25, sz + 0.15).biased(0.5),
          K.box(sx - 0.2, 1.04, sz - 0.2, sx + 0.2, 1.1, sz + 0.2, "#e8344e", bias=0.25)]
    _SNOW.extend(M)
    return _SNOW


def _snow_bg(c, W, H, t, cam):
    fill_bg(c, W, H, "#0f1640", "#3a3c8a")
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, 0.35 * H), paint(shader=lin(0, 0, 0, 0.35 * H, [(0, "#0b1030", 1), (1, "#41408f", 1)])))
    rnd = np.random.default_rng(12)
    for k in range(40):
        x, y = rnd.random() * W, rnd.random() * 0.22 * H
        circle(c, x, y, (1.4 + 1.8 * rnd.random()), "#f4f1ff", 0.3 + 0.35 * math.sin(t * 2.2 + k * 1.3))
    mp = _pt(cam, W, H, (8.0, 14.0, -40.0))
    if mp:
        c.drawCircle(mp[0], mp[1], 0.2 * W, paint(shader=rad(mp[0], mp[1], 0.2 * W, [(0, "#dfe6ff", 0.35), (1, "#dfe6ff", 0)])))
        circle(c, mp[0], mp[1], 0.05 * W, "#f4f4ff")
        circle(c, mp[0] + 0.012 * W, mp[1] - 0.008 * W, 0.009 * W, "#d6daf0")
    K.render(c, W, H, cam, _snow_set(), light=NIGHT_LIGHT, fog=("#4a4c96", 7.0, 26.0, 0.45))
    K.glow_points(c, W, H, cam, [((lx, 2.5, lz), 1.3, "#ffd27a") for lx, lz in LAMP_POSTS] +
                  [((TREE_AT[0], 3.9, TREE_AT[1]), 1.1, "#ffe9a0"), ((TREE_AT[0], 1.6, TREE_AT[1]), 2.2, "#ffcf70")])
    # ornaments and fairy lights (2D dots at projected 3D points)
    tx, tz = TREE_AT
    rnd = np.random.default_rng(5)
    for k in range(34):
        hh = rnd.uniform(0.6, 3.2); frac = (hh - 0.4) / 3.4
        rr = 1.2 * (1 - frac) * 0.95; an = rnd.uniform(-1.4, 1.4)
        q = _pt(cam, W, H, (tx + rr * math.sin(an), hh, tz + rr * math.cos(an)))
        if q:
            colr = ("#ff4d6d", ACCENT, "#7fd8ff", "#ffffff")[k % 4]
            circle(c, q[0], q[1], 5.5, colr, 0.55 + 0.45 * math.sin(t * 3 + k))
    for (a0, a1) in (((LAMP_POSTS[0][0], 2.35, LAMP_POSTS[0][1]), (4.8, 2.9, -11.0)),
                     ((LAMP_POSTS[1][0], 2.35, LAMP_POSTS[1][1]), (-6.0, 2.9, -11.0)),
                     ((LAMP_POSTS[0][0], 2.35, LAMP_POSTS[0][1]), (TREE_AT[0] + 0.3, 3.2, TREE_AT[1]))):
        for k in range(1, 18):
            f = k / 18
            pnt = (lerp(a0[0], a1[0], f), lerp(a0[1], a1[1], f) - 0.55 * math.sin(math.pi * f), lerp(a0[2], a1[2], f))
            q = _pt(cam, W, H, pnt)
            if q:
                colr = ("#ffd27a", "#ff7a9a", "#9fe3ff")[k % 3]
                tw_ = 0.55 + 0.45 * math.sin(t * 2.6 + k * 1.9)
                c.drawCircle(q[0], q[1], 13, paint(colr, 0.25 * tw_, blur=5)); circle(c, q[0], q[1], 4.5, colr, tw_)


def _snowfall(c, W, H, t, yaw):
    rnd = np.random.default_rng(77)
    for k in range(90):
        x0, y0, sp, sz = rnd.random(), rnd.random(), 0.04 + 0.06 * rnd.random(), 2 + 5 * rnd.random() ** 2
        x = ((x0 - yaw * 0.004 * sz + 0.015 * math.sin(t * 1.3 + k)) % 1.0) * W
        y = ((y0 + t * sp * (0.6 + sz / 6)) % 1.0) * H
        circle(c, x, y, sz, "#ffffff", 0.5 + 0.3 * (sz / 7))


def _bubble(c, x, y, r, a, t, inner=True):
    if a <= 0:
        return
    sc = lerp(0.5, 1.0, eback(a))
    rr = r * sc
    circle(c, x, y, rr, "#ffffff", a); circle(c, x, y, rr, NAVY, a, stroke=5)
    if inner:
        c.save(); c.clipPath(skia.Path().addCircle(x, y, rr - 4), doAntiAlias=True)
        rect(c, x - rr, y - rr, 2 * rr, 2 * rr, "#e9ddff", a)
        mc.crush(c, x, y + rr * 0.95, rr * 1.55, t, a=a, hearts=False, glow=0.8)
        c.restore()


def _scanner(ctr, yaw, slide):
    cx, cy, cz = ctr
    ring = K.cylinder(0, -0.22, 0, 0.42, 0.44, "#eef1fa", n=22, top="#dfe4f2").tilted(90).moved(cx, cy, cz)
    bore = K.cylinder(0, 0.22, 0, 0.25, 0.012, "#1f2440", n=22, top="#1f2440").tilted(90).moved(cx, cy, cz).biased(0.1)
    trim = K.cylinder(0, 0.212, 0, 0.34, 0.01, "#7fd8ff", n=22, top="#7fd8ff").tilted(90).moved(cx, cy, cz).biased(0.05)
    base = K.box(cx - 0.36, cy - 0.62, cz - 0.24, cx + 0.36, cy - 0.38, cz + 0.24, "#c9cfe2")
    bed = K.box(cx - 0.13, cy - 0.2, cz + 0.1 + 0.5 * (1 - slide), cx + 0.13, cy - 0.12, cz + 0.6 + 0.5 * (1 - slide), "#7fa8ff", bias=0.3)
    return [m.turned(yaw, ctr) for m in (base, ring, trim, bore, bed)]


def _brain(ctr, k=1.0, t=0.0):
    cx, cy, cz = ctr
    pts = [(-0.17, 0.06, 0.0, 0.17), (0.0, 0.12, 0.02, 0.19), (0.17, 0.05, 0.0, 0.17), (-0.11, -0.08, 0.05, 0.15),
           (0.11, -0.08, 0.05, 0.15), (0.0, 0.0, -0.1, 0.2), (0.22, -0.11, -0.02, 0.1), (-0.22, -0.1, -0.02, 0.1)]
    return [K.sphere(cx + dx * k, cy + dy * k, cz + dz * k, r * k, ("#c8b5ff", "#b39cff")[i % 2], 5, 9) for i, (dx, dy, dz, r) in enumerate(pts)]


def _compass(ctr, yaw, ang):
    cx, cy, cz = ctr
    base = K.cylinder(0, -0.04, 0, 0.34, 0.08, "#d9a63a", n=20, top="#f6efe0")
    rim = K.cylinder(0, 0.04, 0, 0.34, 0.03, "#b8862a", n=20, r_top=0.3, top="#f6efe0").biased(0.05)
    nd = K.extrude([(0.0, 0.27), (0.06, 0.0), (0.0, -0.27), (-0.06, 0.0)], 0.03, "#e8344e", "#b02238").tilted(-90).turned(ang).moved(0, 0.075, 0).biased(0.2)
    tail = K.extrude([(0.0, 0.0), (0.06, 0.0), (0.0, -0.27), (-0.06, 0.0)], 0.032, "#f4f1ea", "#c9c4b8").tilted(-90).turned(ang).moved(0, 0.077, 0).biased(0.25)
    hub = K.cylinder(0, 0.09, 0, 0.03, 0.02, ACCENT, n=8).biased(0.3)
    return [m.tilted(62).turned(yaw).moved(cx, cy, cz) for m in (base, rim, nd, tail, hub)]


def _bars(ctr, yaw, h_love, a=1.0):
    """Schematic three-bar chart: usual / in love / OCD."""
    cx, cy, cz = ctr
    M = [K.box(cx - 0.52, cy - 0.06, cz - 0.16, cx + 0.52, cy, cz + 0.16, "#3d4a8a")]
    for i, (hh, colr) in enumerate(((0.62, "#9aa6c8"), (h_love, PINK), (0.4, "#9b7cff"))):
        x = cx - 0.32 + 0.32 * i
        M.append(K.box(x - 0.1, cy, cz - 0.09, x + 0.1, cy + hh, cz + 0.09, colr, top=mix(colr, "#ffffff", 0.2), bias=0.1))
    return [m.turned(yaw, ctr) for m in M]


def _calendar(ctr, yaw):
    cx, cy, cz = ctr
    M = [K.box(cx - 0.26, cy - 0.3, cz - 0.05, cx + 0.26, cy + 0.26, cz + 0.05, "#f6f3ec"),
         K.box(cx - 0.26, cy + 0.14, cz - 0.05, cx + 0.26, cy + 0.3, cz + 0.06, "#e8344e", bias=0.1)]
    for sx in (-0.13, 0.13):
        M.append(K.cylinder(cx + sx, cy + 0.26, cz, 0.025, 0.1, "#1f2440", n=6, bias=0.2))
    return [m.turned(yaw, ctr) for m in M]


SNOW_YAW = {"hook": -12, "scan": 6, "reward": -6, "drive": 10, "sero": -10, "later": 4, "end": -2}
CRUSH_FAR = (0.6, 0.0, -5.0)


def cf11_snow(c, W, H, t, S):
    o = S.opts; mode = o.get("mode", "hook"); u = S.u; p = clamp(t / max(S.dur, 0.1))
    yaw = SNOW_YAW[mode] + 10 * (p - 0.5)                                   # slow orbit
    cam = kcam(KP_S, yaw, push=1.05 - 0.04 * ease(p))
    _snow_bg(c, W, H, t, cam)
    kx, ky, kh = K.anchor(cam, W, H, KP_S, 1.75); s = kh / 100.0
    pose, expr = "idle", "neutral"
    props = []

    if mode in ("drive", "end"):
        at = CRUSH_FAR if mode == "drive" else (-1.35, 0.0, -2.6)
        ca = K.anchor(cam, W, H, at, 1.75)
        al = vis(t, 0.2, d=0.6) if mode == "drive" else vis(t, S.lt(0, 0.2), d=0.7)
        if ca and al > 0:
            _shadow(c, ca[0], ca[1], ca[2], al); mc.crush(c, ca[0], ca[1], ca[2], t, a=al, flip=(mode == "drive"))

    if mode == "hook":
        pose = "think"
        expr = "curious" if t < S.lt(0, 0.5) else "nervous"
    elif mode == "scan":
        pose, expr = "point", "curious"
        sc_ctr = _p(KP_S, 0.92, 1.2, 0.1, yaw)
        props += _scanner(sc_ctr, yaw, ease(prog(t, 0.4, 2.0)))
    elif mode == "reward":
        pose, expr = ("idle", "curious") if t < S.lt(0, 0.3) else ("cheeks", "lovestruck")
        bctr = _p(KP_S, 0.9, 1.5, 0.15, yaw)
        beat = max(0.0, math.sin(t * 6.5)) ** 4
        props += _brain(bctr, 0.95 + 0.05 * beat)
        fctr = _p(KP_S, -0.95, 1.35, 0.1, yaw)
        props += [K.box(fctr[0] - 0.3, fctr[1] - 0.36, fctr[2] - 0.03, fctr[0] + 0.3, fctr[1] + 0.36, fctr[2] + 0.03, "#d9a63a").turned(yaw, fctr),
                  K.box(fctr[0] - 0.25, fctr[1] - 0.31, fctr[2] + 0.03, fctr[0] + 0.25, fctr[1] + 0.31, fctr[2] + 0.04, "#f4e9ff", bias=0.1).turned(yaw, fctr)]
    elif mode == "drive":
        cta_on = t >= S.ls(1) - 0.15
        pose, expr = ("wave", "happy") if cta_on else ("think", "curious")
        cctr = _p(KP_S, -0.8, 1.15, 0.15, yaw)
        cp = _pt(cam, W, H, cctr); tp = _pt(cam, W, H, (CRUSH_FAR[0], 1.0, CRUSH_FAR[2]))
        tgt = math.degrees(math.atan2(tp[0] - cp[0], -(tp[1] - cp[1]))) if (cp and tp) else 60
        cyc = (t % 2.4) / 2.4
        off = 150 * math.sin(cyc * 2 * math.pi * 2.0) * math.exp(-cyc * 4.0) * (1 if int(t / 2.4) % 2 else -1)
        props += _compass(cctr, yaw, -(tgt + off))
    elif mode == "sero":
        pose, expr = "point", "curious"
        bctr = _p(KP_S, -0.74, 1.0, 0.15, yaw)
        props += _bars(bctr, yaw, lerp(0.62, 0.4, ease(prog(t, S.lt(0, 0.55), 1.2))))
    elif mode == "later":
        pose, expr = ("shrug", "neutral") if t < S.lt(0, 0.4) else ("wave", "happy")
        bctr = _p(KP_S, -0.74, 1.0, 0.15, yaw)
        props += _bars(bctr, yaw, lerp(0.4, 0.62, ease(prog(t, S.lt(0, 0.6), 1.2))))
        props += _calendar(_p(KP_S, 0.92, 1.4, 0.15, yaw), yaw)
    elif mode == "end":
        pose, expr = ("idle", "happy") if t < S.lt(0, 0.45) else ("wave", "lovestruck")

    if props:
        K.render(c, W, H, cam, props, light=K.Light((0.4, 0.8, 0.6), 0.66, 0.42, tint="#eef0ff"))

    # ---------------------------------------------------------------- 2D layers before Kai
    if mode == "scan":
        a1 = K.anchor(cam, W, H, (sc_ctr[0], sc_ctr[1] - 0.62, sc_ctr[2]), 1.04)
        if a1:
            _label(c, "17 PEOPLE", a1[0], a1[1] + 40 * u, 30 * u, vis(t, S.lt(0, 0.6)), fg=NAVY, bg=ACCENT, W=W)
            _label(c, "NEWLY, INTENSELY IN LOVE", a1[0], a1[1] + 105 * u, 26 * u, vis(t, S.lt(0, 0.75)), W=W)
            ring = _pt(cam, W, H, _p(KP_S, 0.92, 1.2, 0.35, yaw))
            if ring:
                pl = 0.5 + 0.5 * math.sin(t * 4)
                c.drawCircle(ring[0], ring[1], 60 * u, paint(shader=rad(ring[0], ring[1], 60 * u, [(0, "#7fd8ff", 0.5 * pl), (1, "#7fd8ff", 0)])))
    elif mode == "reward":
        fq = [(-0.25, -0.31), (0.25, -0.31), (0.25, 0.31), (-0.25, 0.31)]
        q = []
        for dx, dy in fq:
            v = _rot((dx, dy, 0.045), yaw); q.append(_pt(cam, W, H, (fctr[0] + v[0], fctr[1] + v[1], fctr[2] + v[2])))
        if all(q):
            xs = [a_[0] for a_ in q]; ys = [a_[1] for a_ in q]
            c.save(); c.clipPath(poly(q), doAntiAlias=True)
            fh = max(ys) - min(ys)
            mc.crush(c, sum(xs) / 4, max(ys) + fh * 0.32, fh * 1.25, t, hearts=False)
            c.restore()
            _label(c, "THEIR PHOTO", sum(xs) / 4, max(ys) + 44 * u, 28 * u, vis(t, 0.3), W=W)
        core = _pt(cam, W, H, (bctr[0], bctr[1] - 0.05, bctr[2] + 0.1))
        if core:
            gx, gy = core; on = vis(t, S.lt(0, 0.2)); pulse = 0.6 + 0.4 * math.sin(t * 6.5)
            c.drawCircle(gx, gy, 75 * u, paint(shader=rad(gx, gy, 75 * u, [(0, ACCENT, 0.95 * pulse * on), (1, ACCENT, 0)])))
            for k in range(8):
                ph = (t * 0.7 + k / 8) % 1.0
                x = lerp(gx, kx + 6 * s, ph); y = lerp(gy, ky - 88 * s, ph) - math.sin(math.pi * ph) * 60 * u
                mc.sparkle(c, x, y, 14 * u, ACCENT, on * math.sin(math.pi * ph))
            _label(c, "REWARD AREAS", gx, gy + 150 * u, 28 * u, on, fg=NAVY, bg=ACCENT, W=W)
            _label(c, "DOPAMINE-RICH", gx, gy + 210 * u, 26 * u, vis(t, S.lt(0, 0.45)), W=W)
    elif mode == "drive":
        cp = _pt(cam, W, H, cctr)
        if cp:
            _label(c, "GOAL: THEM", cp[0], cp[1] + 120 * u, 30 * u, vis(t, S.lt(0, 0.6)), fg=NAVY, bg=ACCENT, W=W)
    elif mode in ("sero", "later"):
        a1 = _pt(cam, W, H, (bctr[0], bctr[1] - 0.06, bctr[2]))
        if a1:
            labs = (("USUAL", "#5b6488"), ("IN LOVE", PINK), ("OCD", "#6a4fd0"))
            for i, (lab, colr) in enumerate(labs):
                v = _rot((-0.32 + 0.32 * i, 0, 0.12), yaw)
                q = _pt(cam, W, H, (bctr[0] + v[0], bctr[1] - 0.06, bctr[2] + v[2]))
                if q:
                    chip(c, lab, q[0], q[1] + 34 * u, vis(t, 0.2 + 0.25 * i), 21 * u, bg=colr, fg="#ffffff", a=1)
            _label(c, "SCHEMATIC, NOT TO SCALE", a1[0], a1[1] + 96 * u, 21 * u, vis(t, 0.9), bg="#3d4a8a", W=W)
        if mode == "later":
            cal = _pt(cam, W, H, _p(KP_S, 0.92, 1.36, 0.22, yaw))
            if cal:
                pc_ = vis(t, S.lt(0, 0.35))
                text(c, "+1", cal[0], cal[1] - 8 * u, 64 * u, NAVY, pc_, w=900)
                text(c, "YEAR", cal[0], cal[1] + 44 * u, 30 * u, NAVY, pc_, w=900)
            _label(c, "≠ A DISORDER", kx - 290 * u, ky - 100 * s, 30 * u, vis(t, 0.2, S.lt(0, 0.42)), bg="#3d4a8a", W=W)
            _label(c, "BACK TO NORMAL", kx - 290 * u, ky - 100 * s, 30 * u, vis(t, S.lt(0, 0.72)), fg=NAVY, bg=ACCENT, W=W)

    _shadow(c, kx, ky, kh)
    mc.kai(c, kx, ky, kh, t, pose, expr, seed=5.3)

    if mode == "hook":                                                      # thought bubbles, counting up to 11
        t0 = S.lt(0, 0.55); n = 1 + int(10 * clamp((t - t0) / max(S.le(0) - t0, 0.1))) if t > t0 else 0
        hx, hy = kx + 16 * s, ky - 92 * s
        for k in range(3):
            circle(c, hx + (4 + 5 * k) * s, hy - (1 + 3 * k) * s, (1.6 + 1.0 * k) * s, "#ffffff", vis(t, 0.2 + 0.15 * k))
            circle(c, hx + (4 + 5 * k) * s, hy - (1 + 3 * k) * s, (1.6 + 1.0 * k) * s, NAVY, vis(t, 0.2 + 0.15 * k), stroke=3)
        bx, by = hx + 34 * s, hy - 6 * s
        _bubble(c, bx, by, 13 * s, vis(t, 0.65), t)
        slots = [(-34, -90), (-40, -66), (-30, -42), (36, -54), (-56, -80), (44, -34), (-56, -56), (30, -14), (-32, -18), (-54, -32)]
        for k in range(min(n, 11) - 1):                                     # older thoughts piling up around Kai
            dx, dy = slots[k]
            _bubble(c, kx + dx * s + 2 * s * math.sin(t * 1.3 + k), ky + dy * s + 2 * s * math.cos(t * 1.1 + k), 7 * s,
                    vis(t, t0 + 0.25 * (k + 1)) * 0.9, t + k)
        if n > 0:
            text(c, f"×{n}", bx, by + 24 * s, 72 * u, ACCENT, 1.0, w=900, stroke=10 * u, stroke_col=NAVY)
    _snowfall(c, W, H, t, yaw)
    _series(c, W, H, t, S, u, mode)


SCENES = {"cf11_cafe": cf11_cafe, "cf11_snow": cf11_snow}
