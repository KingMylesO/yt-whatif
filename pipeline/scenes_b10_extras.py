"""Batch 10 extra Shorts (extras worker): ex10_tilt, ex10_roman, ex10_trench, ex10_sea, ex10_end.

Four separate looks, none shared with each other or with batch 09's extras (indigo ice moon, cream chart, lime lab, glacial blue):
  * tilt   : "solstice dusk": plum-to-apricot sky, gold Sun, real-coastline globes with a visible axis, teal for "zero tilt".
  * roman  : "first light": near-black violet sky, code-drawn starfields (no NASA imagery), magenta viewfinder HUD, pale gold.
  * trench : "abyss": blue-black water with marine snow, basalt rock, lava orange, sea-green work lights and a depth ruler.
  * sea    : "bright tide": turquoise-to-cobalt water, white salt crystals, coral kidneys, sand, a generic seabird.
Shorts only: content lives in the 0.215H..0.585H band (captions 0.635H, badge 0.14H, hook 0.2H, CTA 0.75H).
Scenes draw in pixel coordinates of the 1080x1920 frame.
"""
import math, random
import numpy as np
import skia
from common2 import *
import geo
import scenes_b3_kit as kit
import scenes_b6_now as k6
from scenes_b6_now import band_clip

def TX(c, s, x, y, size, *a, **k):
    k6.TX(c, s, x, y, max(size, 27), *a, **k)

def CH(c, s, x, y, p, size=34, **k):
    k6.CH(c, s, x, y, p, max(size, 26), **k)

_IMG = {}

def L_(S):
    return lambda i, f=0.0: S.lt(i, f)

def cached(W, H, key, fn):
    k = (key, W, H)
    if k not in _IMG:
        surf = skia.Surface(W, H); cc = surf.getCanvas(); cc.clear(skia.ColorTRANSPARENT); fn(cc, W, H)
        _IMG[k] = surf.makeImageSnapshot()
    return _IMG[k]

def blit(c, img, x, y, sc=1.0, a=1.0, rot=0.0):
    p = skia.Paint(); p.setAlphaf(clamp(a))
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    c.drawImage(img, -img.width() / 2, -img.height() / 2, skia.SamplingOptions(skia.FilterMode.kLinear), p)
    c.restore()

def np_img(arr):
    """float RGB(A) array 0..1 (H,W,4, premultiplied) -> skia image."""
    a8 = np.ascontiguousarray((np.clip(arr, 0, 1) * 255).astype(np.uint8))
    return skia.Image.fromarray(a8, colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)

def ringtext_bg(c, x, y, w, h, colr, a=0.85, r=18):
    rrect(c, x - w / 2, y - h / 2, w, h, r, colr, a)

# ====================================================================== TILT LOOK (solstice dusk)
P_T, P_M, P_B = "#140b2b", "#3b1a4f", "#a8475a"
SUNG, APRI, TEAL, ICEW, PLUM = "#ffc24b", "#ff9a6b", "#5ce1c6", "#eef6ff", "#2a1540"
CHIP_T = "#2a1540"

def _tbg(cc, W, H):
    cc.drawPaint(paint(shader=lin(0, 0, 0, H, [(0, P_T, 1), (0.42, P_M, 1), (0.72, P_B, 1), (1, "#e0805a", 1)])))
    cc.drawPaint(paint(shader=rad(W * 0.15, H * 0.38, H * 0.35, [(0, "#ffb070", 0.16), (1, "#000000", 0)])))
    rng = random.Random(2112)
    for _ in range(160):
        y = rng.random() * H * 0.6
        circle(cc, rng.random() * W, y, rng.uniform(0.8, 2.2), "#ffffff", rng.uniform(0.15, 0.6) * (1 - y / (H * 0.6)))

def bg_tilt(c, W, H, t, S=None):
    c.drawImage(cached(W, H, "tbg", _tbg), 0, 0)

def sun_disc(c, x, y, r, t, a=1.0):
    circle(c, x, y, r * 2.2, SUNG, 0.10 * a, blur=r * 0.8)
    circle(c, x, y, r * 1.35, "#ffd98a", 0.25 * a, blur=r * 0.3)
    c.drawCircle(x, y, r, paint(shader=rad(x - r * 0.3, y - r * 0.3, r * 1.4, [(0, "#fff6d8", a), (0.55, SUNG, a), (1, "#ff8a3c", a)])))

def tearth(c, x, y, R, tilt, rot, sun=(-1.0, 0.0, 0.25), axis_col=ICEW, axis_a=1.0, ambient=0.16, view=0, **kw):
    """globe with its spin axis drawn, tipped by `tilt` degrees (top toward +x); `sun` is the screen-space light direction."""
    th = math.radians(tilt)
    Lx, Ly, Lz = sun
    v = (Lx * math.cos(th) - Ly * math.sin(th), Lx * math.sin(th) + Ly * math.cos(th), Lz)
    c.save(); c.translate(x, y); c.rotate(tilt)
    if axis_a > 0:
        line(c, 0, -R * 1.42, 0, R * 1.42, axis_col, max(3, R * 0.025), axis_a)
    geo.globe(c, 0, 0, R, rot, tilt=view, light=v, ambient=ambient, glow=0.6, **kw)
    if axis_a > 0:
        line(c, 0, -R * 1.42, 0, -R * 1.0, axis_col, max(3, R * 0.025), axis_a)
        line(c, 0, R * 1.0, 0, R * 1.42, axis_col, max(3, R * 0.025), axis_a)
        circle(c, 0, -R * 1.42, max(5, R * 0.035), axis_col, axis_a)
    c.restore()
    if axis_a > 0 and R >= 120:
        nx_, ny_ = x + math.sin(th) * (R * 1.42 + 34), y - math.cos(th) * (R * 1.42 + 34)
        text(c, "N", nx_, ny_, 34, axis_col, axis_a * 0.9, w=900, stroke=5, stroke_col="#05060c")
        text(c, "N", nx_, ny_, 34, axis_col, axis_a * 0.9, w=900)

def angle_arc(c, x, y, r, a0, a1, colr, a=1.0, w=6):
    """arc between two directions measured from straight up, clockwise, in degrees."""
    p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), -90 + a0, a1 - a0)
    c.drawPath(p, paint(colr, a, stroke=w))

def snowflake(c, x, y, s, colr, a=1.0):
    for k in range(6):
        ang = math.radians(60 * k)
        line(c, x, y, x + math.cos(ang) * s, y + math.sin(ang) * s, colr, s * 0.14, a)
        for f in (0.55,):
            bx, by = x + math.cos(ang) * s * f, y + math.sin(ang) * s * f
            for sg in (-1, 1):
                a2 = ang + sg * 0.7
                line(c, bx, by, bx + math.cos(a2) * s * 0.3, by + math.sin(a2) * s * 0.3, colr, s * 0.1, a)

def flower(c, x, y, s, a=1.0):
    for k in range(5):
        ang = math.radians(72 * k - 90)
        circle(c, x + math.cos(ang) * s * 0.5, y + math.sin(ang) * s * 0.5, s * 0.38, "#ff8fb8", a)
    circle(c, x, y, s * 0.3, SUNG, a)

def leaf(c, x, y, s, a=1.0, colr="#e8823a"):
    p = skia.Path(); p.moveTo(x, y - s); p.quadTo(x + s, y, x, y + s); p.quadTo(x - s, y, x, y - s); p.close()
    c.drawPath(p, paint(colr, a)); line(c, x, y - s, x, y + s * 1.2, "#7a3a1a", s * 0.1, a)

def sun_icon(c, x, y, s, a=1.0):
    for k in range(8):
        ang = math.radians(45 * k)
        line(c, x + math.cos(ang) * s * 0.7, y + math.sin(ang) * s * 0.7, x + math.cos(ang) * s, y + math.sin(ang) * s, SUNG, s * 0.12, a)
    circle(c, x, y, s * 0.5, SUNG, a)

def moon_icon(c, x, y, s, a=1.0):
    p = skia.Path(); p.addCircle(x, y, s * 0.6)
    q = skia.Path(); q.addCircle(x + s * 0.3, y - s * 0.2, s * 0.5)
    r = skia.Op(p, q, skia.PathOp.kDifference_PathOp)
    c.drawPath(r, paint("#dfe6ff", a))

def mars_ball(c, x, y, R, a=1.0, tilt=25.0):
    """generic Mars: rust ball, darker patches, polar cap, with its axis (illustration)."""
    th = tilt
    c.save(); c.translate(x, y); c.rotate(th)
    line(c, 0, -R * 1.42, 0, R * 1.42, "#ffd2b8", max(3, R * 0.03), a)
    disc = skia.Path(); disc.addCircle(0, 0, R)
    c.save(); c.clipPath(disc, doAntiAlias=True)
    c.drawPaint(paint(shader=rad(-R * 0.35, -R * 0.35, R * 1.5, [(0, "#f2a070", a), (0.6, "#c8582e", a), (1, "#5a1e10", a)])))
    rng = random.Random(4)
    for _ in range(7):
        circle(c, rng.uniform(-0.7, 0.7) * R, rng.uniform(-0.6, 0.6) * R, R * rng.uniform(0.1, 0.25), "#6a2a18", 0.35 * a, blur=R * 0.05)
    oval(c, 0, -R * 0.93, R * 0.42, R * 0.14, "#f4f0ea", 0.95 * a)
    c.restore()
    c.restore()

def ex10_tilt(c, W, H, t, S):
    o = S.opts; mode = o.get("mode"); L = L_(S); d = S.dur
    bg_tilt(c, W, H, t)
    c.save(); band_clip(c, W, H)
    if mode == "hook":
        tl = 23.4 * (1 - ease(prog(t, 0.7, 1.1)))
        ex, ey, R = W / 2, 0.435 * H, 220
        sun_disc(c, 70, 0.30 * H, 70, t, 0.9)
        col_ = mix(ICEW, TEAL, ease(prog(t, 0.7, 1.1)))
        tearth(c, ex, ey, R, tl, 30 + 8 * t, axis_col=col_)
        line(c, ex, ey - R * 1.5, ex, ey - R * 1.05, "#ffffff", 3, 0.5, dash=([10, 8], 0))
        if tl > 0.5:
            angle_arc(c, ex, ey, R * 1.32, 0, tl, SUNG, 1, 6)
        TX(c, f"{tl:.1f}°", ex + 150, ey - R * 1.2, 38, SUNG if tl > 0.5 else TEAL, 1, maxw=260)
    elif mode == "solstice":
        t2 = L(0, 0.38)
        a1 = 1 - xfade(t, t2, 0.4)
        if a1 > 0.003:
            with Layer(c, a1):
                cx, cy = W / 2, 0.40 * H
                p = eback(prog(t, 0.1, 0.5))
                c.save(); c.translate(cx, cy); c.scale(max(0.01, p), max(0.01, p)); c.rotate(-3)
                rrect(c, -210, -230, 420, 460, 34, "#fff8ee", 1)
                rect(c, -210, -230, 420, 110, "#c8433f", 1)
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-210, -230, 420, 460), 34, 34), paint(PLUM, 1, stroke=6))
                for sx in (-120, 120): rrect(c, sx - 14, -258, 28, 60, 12, "#3a2a40", 1)
                text(c, "DECEMBER", 0, -172, 56, "#ffffff", 1, w=900)
                text(c, "21", 0, 30, 230, PLUM, 1, w=900)
                c.restore()
                sun_icon(c, cx + 250, cy - 210, 70, vis(t, 0.6))
                CH(c, "20:50 UTC", cx, 0.565 * H, vis(t, 0.8), 30, bg=CHIP_T, dot=SUNG)
        a2 = xfade(t, t2, 0.4)
        if a2 > 0.003:
            with Layer(c, a2):
                ex, ey, R = 600, 0.40 * H, 190
                sun_disc(c, -40, ey, 150, t)
                for k in range(7):  # sun rays from the left
                    yy = ey + (k - 3) * 70
                    q = (t * 0.8 + k * 0.13) % 1
                    line(c, 130 + q * 120, yy, 260 + q * 120, yy, SUNG, 5, 0.5 * math.sin(q * math.pi))
                tearth(c, ex, ey, R, 23.4, 20 + 4 * t)
                nv = vis(t, L(0, 0.62)); sv = vis(t, L(0, 0.86))
                moon_icon(c, 900, 0.28 * H, 40, nv)
                TX(c, "NORTH", 900, 0.315 * H, 30, "#ffffff", nv, maxw=300)
                TX(c, "SHORTEST DAY", 900, 0.345 * H, 26, "#dfe6ff", nv, w=800, maxw=320)
                sun_icon(c, 900, 0.475 * H, 42, sv)
                TX(c, "SOUTH", 900, 0.515 * H, 30, "#ffffff", sv, maxw=300)
                TX(c, "LONGEST DAY", 900, 0.545 * H, 26, SUNG, sv, w=800, maxw=320)
    elif mode == "orbit":
        t2 = L(0, 0.42)
        a1 = 1 - xfade(t, t2, 0.4)
        if a1 > 0.003:
            with Layer(c, a1):
                ex, ey, R = W / 2, 0.41 * H, 210
                tearth(c, ex, ey, R, 23.4, 10 + 6 * t, sun=(-0.6, 0.2, 0.8))
                line(c, ex, ey - R * 1.5, ex, ey + R * 1.5, "#ffffff", 3, 0.6, dash=([10, 8], 0))
                ap = ease(prog(t, 0.3, 1.0))
                angle_arc(c, ex, ey, R * 1.3, 0, 23.4 * ap, SUNG, 1, 7)
                TX(c, "≈23.4°", ex + 150, ey - R * 1.25, 44, SUNG, vis(t, 0.8), maxw=300)
                TX(c, "STRAIGHT UP", ex - 170, ey - R * 1.3, 26, "#ffffff", vis(t, 0.5), w=800, maxw=300)
        a2 = xfade(t, t2, 0.4)
        if a2 > 0.003:
            with Layer(c, a2):
                cx, cy, rx, ry = W / 2, 0.41 * H, 400, 140
                oval(c, cx, cy, rx, ry, "#ffffff", 0.35, stroke=3, dash=([10, 10], 0))
                months = [(0, "DEC"), (-math.pi / 2, "MAR"), (-math.pi, "JUNE"), (-3 * math.pi / 2, "SEPT")]
                phi = -(t - t2) * 0.62
                ex_, ey_ = cx + rx * math.cos(phi), cy + ry * math.sin(phi)
                behind = math.sin(phi) < 0
                def draw_earth():
                    sx, sz = -math.cos(phi), -math.sin(phi)
                    n_ = math.hypot(sx, sz) or 1
                    tearth(c, ex_, ey_, 64, 23.4, 20 + 30 * t, sun=(sx / n_, 0.0, sz / n_), ambient=0.15, axis_a=0.95)
                if behind: draw_earth()
                sun_disc(c, cx, cy, 70, t)
                if not behind: draw_earth()
                for ph, lab in months:
                    x, y = cx + rx * math.cos(ph), cy + ry * math.sin(ph)
                    off = {"DEC": (0, 120), "JUNE": (0, 120), "MAR": (0, -100), "SEPT": (0, 70)}[lab]
                    TX(c, lab, x + off[0], y + off[1], 28, SUNG if lab in ("DEC", "JUNE") else "#ffffff", 0.9, maxw=200)
                TX(c, "THE AXIS KEEPS POINTING THE SAME WAY", W / 2, 0.243 * H, 28, "#ffffff", vis(t, t2 + 0.3), maxw=980)
                TX(c, "SCHEMATIC, NOT TO SCALE", W / 2, 0.565 * H, 24, "#f3c9b0", vis(t, t2 + 0.8), w=800, maxw=600)
    elif mode == "upright":
        ex, ey, R = W / 2, 0.40 * H, 200
        tl = 23.4 * (1 - ease(prog(t, 0.1, 1.2)))
        tearth(c, ex, ey, R, tl, 40 + 8 * t, axis_col=mix(ICEW, TEAL, 1 - tl / 23.4), sun=(-1, 0, 0.3))
        icons = [snowflake, flower, sun_icon, leaf]
        for k in range(4):
            x = 150 + k * 260; y = 0.555 * H
            p = vis(t, 0.2 + k * 0.12)
            c.save(); c.translate(x, y)
            if k == 0: snowflake(c, 0, 0, 40, ICEW, p)
            elif k == 1: flower(c, 0, 0, 40, p)
            elif k == 2: sun_icon(c, 0, 0, 44, p)
            else: leaf(c, 0, 0, 38, p)
            c.restore()
            xp = prog(t, 1.2 + k * 0.18, 0.3)
            if xp > 0: xmark(c, x, y, 46 * xp, clamp(xp), "#ff6b6b")
        TX(c, "0°", ex + 120, ey - R * 1.3, 50, TEAL, vis(t, 1.2), maxw=200)
    elif mode == "twelve":
        t2 = L(0, 0.42)
        ex, ey, R = 290, 0.405 * H, 175
        sun_disc(c, -60, ey, 90, t, 0.9)
        tearth(c, ex, ey, R, 0, 30 + 6 * t, axis_col=TEAL, sun=(-1, 0, 0.0), ambient=0.12)
        line(c, ex, ey - R, ex, ey + R, SUNG, 3, 0.7, dash=([8, 8], 0))
        TX(c, "DAY", ex - R * 0.5, ey + R + 46, 26, SUNG, 1, maxw=200)
        TX(c, "NIGHT", ex + R * 0.5, ey + R + 46, 26, "#b9c4ff", 1, maxw=200)
        # right: 24-hour dial, half and half
        dx, dy, dr = 790, 0.33 * H, 130
        a1 = 1 - xfade(t, t2, 0.4)
        p_ = skia.Path(); p_.addArc(skia.Rect.MakeLTRB(dx - dr, dy - dr, dx + dr, dy + dr), 90, 180 * ease(prog(t, 0.2, 1.0)))
        c.drawPath(p_, paint(SUNG, 1, stroke=40, cap="butt"))
        p_ = skia.Path(); p_.addArc(skia.Rect.MakeLTRB(dx - dr, dy - dr, dx + dr, dy + dr), 270, 180 * ease(prog(t, 0.6, 1.0)))
        c.drawPath(p_, paint("#3a3f8a", 1, stroke=40, cap="butt"))
        TX(c, "12 H", dx, dy - 22, 44, "#ffffff", 1, maxw=200)
        TX(c, "+ 12 H", dx, dy + 32, 30, "#b9c4ff", 1, maxw=200)
        # day-length chart through the year: today's swing (ghost) vs flat 12 h
        cx0, cx1, cy0, cy1 = 600, 1040, 0.445 * H, 0.565 * H
        cv = vis(t, t2)
        if cv > 0:
            with Layer(c, cv):
                rrect(c, cx0 - 16, cy0 - 50, cx1 - cx0 + 32, cy1 - cy0 + 70, 16, PLUM, 0.75)
                TX(c, "DAYLIGHT AT 60°N, JAN→DEC", (cx0 + cx1) / 2, cy0 - 26, 22, "#ffffff", 1, w=800, maxw=440)
                def yh(h): return lerp(cy1, cy0 + 10, h / 19)
                pts = [(lerp(cx0, cx1, i / 60), yh(12.2 + 6.3 * -math.cos(2 * math.pi * (i / 60 * 365 - 10) / 365))) for i in range(61)]
                c.drawPath(poly(pts, close=False), paint("#f3c9b0", 0.7, stroke=4, dash=([8, 8], 0)))
                fp = ease(prog(t, t2 + 0.3, 1.0))
                line(c, cx0, yh(12), lerp(cx0, cx1, fp), yh(12), TEAL, 8, 1)
                TX(c, "TODAY", cx1 - 60, yh(18.3) - 4, 22, "#f3c9b0", 1, w=800, maxw=150)
                TX(c, "NO TILT", cx0 + 70, yh(12) - 26, 22, TEAL, fp, w=900, maxw=150)
    elif mode == "poles":
        t2 = L(0, 0.5)
        a1 = 1 - xfade(t, t2, 0.4)
        if a1 > 0.003:
            with Layer(c, a1):
                hy = 0.47 * H
                c.drawPaint(paint(shader=lin(0, 0.22 * H, 0, hy, [(0, "#1d2a5a", 1), (0.7, "#6a5a9a", 1), (1, "#f0a080", 1)])))
                q = (t * 0.16) % 1
                sx = lerp(-80, W + 80, q)
                sun_disc(c, sx, hy, 70, t)
                c.drawPaint(paint(shader=lin(0, hy - 40, 0, hy + 10, [(0, "#000000", 0), (1, "#ffb070", 0.0)])))
                rect(c, 0, hy, W, 0.6 * H - hy, "#e6eef8")
                rng = random.Random(5)
                for k in range(30):
                    x = rng.random() * W; y = hy + rng.random() * (0.11 * H)
                    oval(c, x, y, rng.uniform(30, 90), rng.uniform(3, 8), "#c3d3e8", 0.7)
                line(c, 0, hy, W, hy, "#ffffff", 2, 0.8)
                for k in range(5):  # long shadows from ice ridges
                    x = 120 + k * 210
                    c.drawPath(poly([(x - 30, hy + 60), (x, hy + 20), (x + 30, hy + 60)]), paint("#f6fbff"))
                    sh = 260 * (1 if sx < x else -1)
                    c.drawPath(poly([(x + 30 * (1 if sh > 0 else -1), hy + 60), (x + sh, hy + 70), (x, hy + 62)]), paint("#9fb3d0", 0.6))
                CH(c, "AT THE POLE: SUN ON THE HORIZON", W / 2, 0.27 * H, vis(t, 0.4), 28, bg=CHIP_T, dot=SUNG)
        a2 = xfade(t, t2, 0.4)
        if a2 > 0.003:
            with Layer(c, a2):
                ex, ey, R = W / 2, 0.41 * H, 190
                cap = lerp(72, 58, ease(prog(t, t2 + 0.3, 2.2)))
                tearth(c, ex, ey, R, 0, 60 + 5 * t, axis_col=TEAL, sun=(-0.55, 0.35, 0.75), view=28, cap_n=cap, cap_s=-cap, ambient=0.3)
                TX(c, "MORE ICE?", 860, 0.27 * H, 40, ICEW, vis(t, t2 + 0.7), maxw=360)
                CH(c, "MODEL-BASED IDEA, NOT A FORECAST", W / 2, 0.565 * H, vis(t, t2 + 1.0), 26, bg=CHIP_T, dot=TEAL)
    elif mode == "drift":
        t2 = L(0, 0.40); t3 = L(0, 0.62)
        a1 = 1 - xfade(t, t2, 0.4)
        if a1 > 0.003:
            with Layer(c, a1):
                cx, cy, r = W / 2, 0.50 * H, 330
                for v in (22.1, 23.4, 24.5):
                    ang = math.radians(-90 + (v - 23.3) * 22)
                    line(c, cx + math.cos(ang) * (r - 30), cy + math.sin(ang) * (r - 30), cx + math.cos(ang) * (r + 10), cy + math.sin(ang) * (r + 10), "#ffffff", 5, 0.8)
                    TX(c, f"{v}°", cx + math.cos(ang) * (r + 60), cy + math.sin(ang) * (r + 50), 30, SUNG if v != 23.4 else "#ffffff", 1, maxw=200)
                pa = skia.Path(); a0 = -90 + (22.1 - 23.3) * 22; a1_ = -90 + (24.5 - 23.3) * 22
                pa.addArc(skia.Rect.MakeLTRB(cx - r, cy - r, cx + r, cy + r), a0, a1_ - a0)
                c.drawPath(pa, paint(SUNG, 0.9, stroke=14))
                v = 23.3 + 1.2 * math.sin(t * 1.6)
                ang = math.radians(-90 + (v - 23.3) * 22)
                line(c, cx, cy, cx + math.cos(ang) * (r - 40), cy + math.sin(ang) * (r - 40), ICEW, 8)
                circle(c, cx, cy, 20, ICEW)
                TX(c, "ONE SWING ≈ 41,000 YEARS", W / 2, 0.555 * H, 30, "#ffffff", vis(t, 0.8), maxw=900)
        a2 = xfade(t, t2, 0.4) * (1 - xfade(t, t3, 0.4))
        if a2 > 0.003:
            with Layer(c, a2):
                ex, ey, R = 420, 0.40 * H, 150
                ang = (t - t2) * 1.1
                mx, my = ex + math.cos(ang) * 380, ey + math.sin(ang) * 120
                mfront = math.sin(ang) > 0
                if not mfront: moon(c, mx, my, 48)
                tearth(c, ex, ey, R, 23.4 + 0.4 * math.sin(t * 3), 20 + 5 * t)
                if mfront: moon(c, mx, my, 48)
                oval(c, ex, ey, 380, 120, "#ffffff", 0.25, stroke=2, dash=([8, 8], 0))
                arrow(c, mx, my, mx + (ex - mx) * 0.25, my + (ey - my) * 0.25, SUNG, 6, 0.9)
                TX(c, "THE MOON STEADIES IT", W / 2, 0.265 * H, 36, "#ffffff", 1, maxw=900)
                TX(c, "MOON", mx, my + 80, 24, "#dfe6ff", 1, w=800, maxw=200)
        a3 = xfade(t, t3, 0.4)
        if a3 > 0.003:
            with Layer(c, a3):
                ex, ey, R = 330, 0.41 * H, 130
                tearth(c, ex, ey, R, 23.4 + 0.5 * math.sin(t * 2), 20 + 5 * t)
                TX(c, "EARTH", ex, ey + R * 1.42 + 40, 30, "#ffffff", 1, maxw=300)
                mt = 25 + 18 * math.sin((t - t3) * 2.4)
                mars_ball(c, 760, ey, 110, 1, mt)
                TX(c, "MARS", 760, ey + 110 * 1.42 + 40, 30, APRI, 1, maxw=300)
                TX(c, "TILT CHANGES FAR MORE", 760, 0.27 * H, 30, APRI, vis(t, t3 + 0.3), maxw=480)
                TX(c, "(SWING EXAGGERATED)", 760, 0.565 * H, 22, "#f3c9b0", vis(t, t3 + 0.6), w=800, maxw=480)
                TX(c, "STEADY", 330, 0.27 * H, 30, TEAL, vis(t, t3 + 0.3), maxw=400)
    c.restore()
    if mode == "hook": kit.hook(c, W, H, t, S)

# ====================================================================== ROMAN LOOK (first light, starfields, magenta HUD)
R_T, R_B = "#030208", "#120a1e"
MAG, PGOLD, VIOL, MINT = "#ff5fa8", "#ffd98a", "#9b7bff", "#7af0d0"
CHIP_R = "#1e0f2c"

def _rbg(cc, W, H):
    fill_bg(cc, W, H, R_T, R_B)
    cc.drawPaint(paint(shader=rad(W * 0.8, H * 0.32, H * 0.35, [(0, "#3a1050", 0.35), (1, "#000000", 0)])))
    cc.drawPaint(paint(shader=rad(W * 0.1, H * 0.55, H * 0.3, [(0, "#10284a", 0.3), (1, "#000000", 0)])))

def bg_roman(c, W, H, t, S=None):
    c.drawImage(cached(W, H, "rbg", _rbg), 0, 0)
    stars(c, W, H, t, 0.8, seed=1010, drift=(-3, 0))

def hud_frame(c, x0, y0, x1, y1, colr=MAG, a=1.0, L=60, w=5):
    for (x, y, sx, sy) in [(x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)]:
        line(c, x, y, x + sx * L, y, colr, w, a); line(c, x, y, x, y + sy * L, colr, w, a)

def starfield_img(w, h, n, seed, bulge=False, tint=None):
    k = ("sf", w, h, n, seed, bulge)
    if k in _IMG: return _IMG[k]
    rng = np.random.default_rng(seed)
    if bulge:
        xs = rng.normal(0.5, 0.33, n) * w
        ys = h / 2 + rng.normal(0, 0.16, n) * h * (1 + 0.6 * np.abs(xs / w - 0.5))
        ys += (xs / w - 0.5) * h * -0.12
    else:
        xs = rng.random(n) * w; ys = rng.random(n) * h
    keep = (xs >= 0) & (xs < w - 1) & (ys >= 0) & (ys < h - 1)
    xs, ys = xs[keep].astype(int), ys[keep].astype(int)
    m = len(xs)
    b = rng.random(m) ** 3 * 0.9 + 0.1
    temp = rng.random(m)
    colr = np.stack([0.8 + 0.2 * temp, 0.75 + 0.2 * (1 - abs(temp - 0.5)), 0.7 + 0.3 * (1 - temp)], 1)
    if bulge: colr *= np.array([1.0, 0.86, 0.66])
    img = np.zeros((h, w, 3), np.float32)
    np.add.at(img, (ys, xs), colr * b[:, None])
    bright = b > 0.75
    for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
        np.add.at(img, (np.clip(ys[bright] + dy, 0, h - 1), np.clip(xs[bright] + dx, 0, w - 1)), colr[bright] * 0.4)
    if bulge:  # dust lanes: soft dark bands
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        lane = h / 2 + (xx / w - 0.5) * h * -0.12 + 18 * np.sin(xx / w * 9)
        dust = np.exp(-((yy - lane) / (h * 0.035)) ** 2) * (0.5 + 0.5 * np.sin(xx / w * 23) ** 2)
        img *= (1 - 0.85 * dust)[:, :, None]
        glow = np.exp(-(((xx - w / 2) / (w * 0.45)) ** 2 + ((yy - h / 2) / (h * 0.2)) ** 2))
        img += glow[:, :, None] * np.array([0.22, 0.13, 0.06]) * (1 - 0.8 * dust)[:, :, None]
    a = np.clip(img.max(2), 0, 1)
    out = np.dstack([np.clip(img, 0, 1), a])
    _IMG[k] = np_img(out)
    return _IMG[k]

def nebula_img(w, h, seed=7):
    k = ("neb", w, h, seed)
    if k in _IMG: return _IMG[k]
    surf = skia.Surface(w, h); cc = surf.getCanvas(); cc.clear(skia.ColorTRANSPARENT)
    rng = random.Random(seed)
    for _ in range(46):
        x, y = rng.uniform(0, w), rng.uniform(0, h * 0.75)
        colr = rng.choice(["#ff7a3c", "#ffb35c", "#3cc6c0", "#ff5f7a", "#ffd98a", "#2f8fb0"])
        circle(cc, x, y, rng.uniform(40, 160), colr, rng.uniform(0.10, 0.28), blur=rng.uniform(25, 60))
    # a dark dusty "cliff" along the bottom
    pts = [(0, h)]
    for i in range(41):
        x = w * i / 40
        pts.append((x, h * 0.62 + 50 * math.sin(i * 0.7) + 30 * math.sin(i * 1.9 + 1) - 70 * math.exp(-((i - 22) / 6) ** 2)))
    pts.append((w, h))
    cc.drawPath(poly(pts), paint("#1a0d14", 0.96))
    cc.drawPath(poly(pts[1:-1], close=False), paint("#ffb35c", 0.55, stroke=6, blur=8))
    sf = starfield_img(w, h, 9000, seed + 3)
    cc.drawImage(sf, 0, 0)
    _IMG[k] = surf.makeImageSnapshot()
    return _IMG[k]

def telescope(c, x, y, s, a=1.0, t=0.0):
    """generic space telescope: tube, flat sunshade and a solar-panel skirt (illustration, not a technical drawing)."""
    if a <= 0.003: return
    c.save(); c.translate(x, y); c.rotate(-18)
    with Layer(c, a):
        rrect(c, -s * 1.1, -s * 0.5, s * 2.0, s * 1.0, s * 0.12, "#d9dde6")
        for k in range(1, 5): line(c, -s * 1.1 + k * s * 0.4, -s * 0.5, -s * 1.1 + k * s * 0.4, s * 0.5, "#a9b0bf", 2)
        c.drawPath(poly([(s * 0.9, -s * 0.62), (s * 1.25, -s * 0.75), (s * 1.25, s * 0.75), (s * 0.9, s * 0.62)]), paint("#2b2f3d"))
        oval(c, s * 1.08, 0, s * 0.1, s * 0.5, "#0b0d14")
        rect(c, -s * 1.5, -s * 0.85, s * 0.4, s * 1.7, "#24408f")
        for k in range(1, 6): line(c, -s * 1.5, -s * 0.85 + k * s * 0.283, -s * 1.1, -s * 0.85 + k * s * 0.283, "#7fa6ff", 1.5, 0.7)
        rect(c, -s * 1.5, -s * 0.85, s * 0.4, s * 1.7, "#c9d6ff", 0.8, stroke=2)
        rrect(c, -s * 1.25, s * 0.5, s * 0.7, s * 0.25, s * 0.05, PGOLD)
    c.restore()

def ex10_roman(c, W, H, t, S):
    o = S.opts; mode = o.get("mode"); L = L_(S); d = S.dur
    bg_roman(c, W, H, t)
    c.save(); band_clip(c, W, H)
    if mode == "hook":
        img = starfield_img(1600, 1000, 260000, 31, bulge=True)
        z = 0.9 + 0.25 * t / d
        blit(c, img, W / 2, 0.43 * H, z, 1)
        hud_frame(c, 60, 0.27 * H, W - 60, 0.575 * H, MAG, vis(t, 0.3))
        n = int(300e6 * eout(prog(t, 0.3, 2.2)))
        ringtext_bg(c, W / 2, 0.50 * H, 760, 110, R_T, 0.7 * vis(t, 0.4))
        TX(c, f"{n:,}", W / 2, 0.50 * H, 72, PGOLD, vis(t, 0.3), maxw=740)
    elif mode == "reveal":
        t2 = L(0, 0.62)
        a1 = 1 - xfade(t, t2, 0.4)
        if a1 > 0.003:
            with Layer(c, a1):
                telescope(c, W / 2 + 30 * math.sin(t * 0.5), 0.39 * H, 160, 1, t)
                for k in range(4):
                    q = (t * 0.5 + k / 4) % 1
                    circle(c, W / 2 + 170, 0.39 * H - 60, 30 + q * 260, PGOLD, 0.35 * (1 - q), stroke=4)
                CH(c, "NANCY GRACE ROMAN SPACE TELESCOPE", W / 2, 0.265 * H, vis(t, 0.3), 26, bg=CHIP_R, dot=MAG)
                TX(c, "LAUNCHED 30 AUG 2026", W / 2, 0.545 * H, 34, "#ffffff", vis(t, L(0, 0.3)), maxw=900)
        a2 = xfade(t, t2, 0.4)
        if a2 > 0.003:
            with Layer(c, a2):
                TX(c, "FIRST VIEWS, SHOWN AT AGU26", W / 2, 0.265 * H, 34, "#ffffff", 1, maxw=960)
                tiles = [("bulge", 0), ("neb", 1), ("cl", 2), ("gal", 3), ("neb", 4), ("cl", 5)]
                for k, (kind, sd) in enumerate(tiles):
                    col_, row = k % 3, k // 3
                    x = 205 + col_ * 335; y = 0.36 * H + row * 0.11 * H
                    p = eback(prog(t, t2 + 0.15 + k * 0.18, 0.35))
                    if p <= 0: continue
                    c.save(); c.translate(x, y); c.scale(max(0.01, p), max(0.01, p))
                    cl = skia.Rect.MakeXYWH(-150, -95, 300, 190)
                    c.save(); c.clipRect(cl); rect(c, -150, -95, 300, 190, "#06040c")
                    if kind == "bulge": blit(c, starfield_img(1600, 1000, 260000, 31, bulge=True), 0, 0, 0.3)
                    elif kind == "neb": blit(c, nebula_img(900, 600, 7 + sd), 0, 0, 0.36)
                    elif kind == "cl":
                        blit(c, starfield_img(600, 400, 4000, 50 + sd), 0, 0, 0.6)
                        rng = random.Random(sd)
                        for j in range(70):
                            rr = abs(rng.gauss(0, 38)); aa = rng.uniform(0, 6.3)
                            circle(c, math.cos(aa) * rr * 1.4, math.sin(aa) * rr, rng.uniform(1.5, 4), rng.choice(["#ffffff", "#bfd8ff", "#ffe2b8"]), 0.9)
                        circle(c, 0, 0, 40, "#bfd8ff", 0.25, blur=20)
                    else:
                        for j in range(5): oval(c, 0, 0, 30 + j * 22, 18 + j * 13, "#ffe2b8", 0.25 - j * 0.04, stroke=5, blur=4)
                        circle(c, 0, 0, 22, "#fff4dc", 0.9, blur=6)
                    c.restore()
                    rect(c, -150, -95, 300, 190, MAG, 0.7, stroke=3)
                    c.restore()
                TX(c, "ILLUSTRATIONS, NOT NASA IMAGES", W / 2, 0.565 * H, 24, "#cfc3e8", vis(t, t2 + 1.0), w=800, maxw=900)
    elif mode == "fov":
        t2 = L(0, 0.30)
        a1 = 1 - xfade(t, t2, 0.4)
        if a1 > 0.003:
            with Layer(c, a1):
                for k, (lab, xx) in enumerate([("HUBBLE", 290), ("ROMAN", 790)]):
                    p = eback(prog(t, 0.1 + k * 0.35, 0.4))
                    if p <= 0: continue
                    c.save(); c.translate(xx, 0.40 * H); c.scale(max(0.01, p), max(0.01, p))
                    c.drawCircle(0, 0, 160, paint(shader=rad(-50, -50, 230, [(0, "#ffffff", 1), (0.5, "#c9cfe0", 1), (1, "#6a7088", 1)])))
                    circle(c, 0, 0, 160, PGOLD, 0.9, stroke=6); circle(c, 0, 0, 40, "#20232e")
                    c.restore()
                    TX(c, lab, xx, 0.40 * H + 210, 34, "#ffffff", clamp(p), maxw=400)
                TX(c, "=", W / 2 + 5, 0.40 * H, 90, PGOLD, vis(t, 0.8), maxw=120)
                TX(c, "SAME MIRROR SIZE · 2.4 M", W / 2, 0.265 * H, 34, PGOLD, vis(t, 0.9), maxw=900)
        a2 = xfade(t, t2, 0.4)
        if a2 > 0.003:
            with Layer(c, a2):
                blit(c, starfield_img(1100, 760, 5000, 77), W / 2, 0.40 * H, 1)
                deg = 560  # pixels per degree (schematic scale)
                mx, my = 800, 0.355 * H
                moon(c, mx, my, 0.26 * deg)
                TX(c, "FULL MOON", mx, my + 0.26 * deg + 34, 24, "#dfe6ff", vis(t, t2 + 0.2), w=800, maxw=300)
                tile = math.sqrt(0.281 / 18) * deg
                gx0, gy0 = 80, 0.33 * H
                n = int(18 * ease(prog(t, t2 + 0.6, 1.4)))
                for k in range(n):
                    col_, row = k % 6, k // 6
                    x = gx0 + col_ * (tile + 6); y = gy0 + row * (tile + 6) + (abs(col_ - 2.5) ** 2) * 3
                    rect(c, x, y, tile, tile, MAG, 0.28); rect(c, x, y, tile, tile, MAG, 1, stroke=3)
                TX(c, "ROMAN: ONE SHOT", gx0 + 3 * (tile + 6), gy0 - 34, 28, MAG, vis(t, t2 + 0.8), align="c", maxw=420)
                hs = math.sqrt(0.0031) * deg
                hx, hy = 800, 0.515 * H
                hv = vis(t, L(0, 0.72))
                rect(c, hx - hs / 2, hy - hs / 2, hs, hs, MINT, hv * 0.3); rect(c, hx - hs / 2, hy - hs / 2, hs, hs, MINT, hv, stroke=4)
                TX(c, "HUBBLE'S WIDEST", hx, hy + 52, 26, MINT, hv, w=900, maxw=420)
                TX(c, "AREAS ROUGHLY TO SCALE", gx0 + 3 * (tile + 6), 0.49 * H, 22, "#cfc3e8", vis(t, t2 + 1.0), w=800, maxw=440)
    elif mode == "bulge":
        img = starfield_img(1600, 1000, 260000, 31, bulge=True)
        z = 0.72 + 0.06 * t / d
        cx, cy = W / 2, 0.41 * H
        blit(c, img, cx, cy, z, 1)
        gw, gh = 1600 * z * 0.62, 1000 * z * 0.5
        x0, y0 = cx - gw / 2, cy - gh / 2
        n = int(28 * ease(prog(t, 0.2, 2.4)))
        for k in range(28):
            col_, row = k % 7, k // 7
            tw_, th_ = gw / 7, gh / 4
            x, y = x0 + col_ * tw_, y0 + row * th_
            if k < n: rect(c, x + 3, y + 3, tw_ - 6, th_ - 6, PGOLD, 0.55 * (1 - prog(t, 3.0, 1.0)), stroke=2)
        TX(c, "28 SHOTS → 1 MOSAIC", W / 2, 0.265 * H, 34, PGOLD, vis(t, 0.4, L(0, 0.95)), maxw=900)
        TX(c, "≈300 MILLION STARS", W / 2, 0.555 * H, 50, "#ffffff", vis(t, L(0, 0.55)), maxw=900)
        TX(c, "OUR GALAXY'S CENTRE (ILLUSTRATION)", W / 2, 0.265 * H, 26, "#cfc3e8", vis(t, L(0, 1.0)), w=800, maxw=900)
    elif mode == "carina":
        img = nebula_img(900, 600, 7)
        z = 1.25 * (1 + 2.2 * ein(prog(t, 0.8, d - 1.2)))
        fx, fy = 0.58, 0.62
        c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0.22 * H, W, 0.585 * H))
        blit(c, img, W / 2 - (fx - 0.5) * 900 * (z - 1.25), 0.40 * H - (fy - 0.5) * 600 * (z - 1.25), z, 1)
        gp = prog(t, 2.2, 1.0)
        if gp > 0:
            step = 40
            for i in range(0, W, step): line(c, i, 0.22 * H, i, 0.585 * H, "#ffffff", 1, 0.18 * gp)
            for j in range(int(0.22 * H), int(0.585 * H), step): line(c, 0, j, W, j, "#ffffff", 1, 0.18 * gp)
        c.restore()
        hud_frame(c, 60, 0.25 * H, W - 60, 0.575 * H, MAG, 1)
        TX(c, "1,000,000,000+ PIXELS", W / 2, 0.545 * H, 44, PGOLD, vis(t, 0.6), maxw=900)
        CH(c, "A NEBULA (ILLUSTRATION)", W / 2, 0.265 * H, vis(t, 0.3), 26, bg=CHIP_R, dot=MAG)
    elif mode == "corona":
        t2 = L(0, 0.30); t3 = L(0, 0.62)
        cx, cy = W / 2, 0.39 * H
        blit(c, starfield_img(1100, 760, 3000, 88), W / 2, 0.40 * H, 1)
        mask = ease(prog(t, t2, 1.4))
        glare = 1 - 0.97 * mask
        circle(c, cx, cy, 300, "#fff4dc", 0.35 * glare, blur=120)
        circle(c, cx, cy, 120, "#ffffff", 0.6 * glare, blur=40)
        for k in range(4):
            ang = math.radians(45 * k)
            line(c, cx - math.cos(ang) * 420 * glare, cy - math.sin(ang) * 420 * glare, cx + math.cos(ang) * 420 * glare,
                 cy + math.sin(ang) * 420 * glare, "#ffffff", 6, 0.5 * glare, blur=3)
        circle(c, cx, cy, 34, "#ffffff", glare)
        if mask > 0:
            mxp = lerp(-200, cx, eout(prog(t, t2, 0.9)))
            circle(c, mxp, cy, 90, "#000000", 1)
            circle(c, mxp, cy, 90, MAG, 0.9, stroke=5)
        if t < t3:
            TX(c, "A BRIGHT NEARBY STAR", W / 2, 0.265 * H, 32, "#ffffff", vis(t, 0.2), maxw=900)
        mv = vis(t, t3)
        if mv > 0:
            with Layer(c, mv):
                ringtext_bg(c, W / 2, 0.525 * H, 900, 120, R_T, 0.8)
                TX(c, ">99.9999% BLOCKED", W / 2, 0.508 * H, 50, MAG, 1, maxw=860)
                TX(c, "UNDER 1 IN A MILLION GETS THROUGH", W / 2, 0.555 * H, 24, "#ffffff", 1, w=800, maxw=860)
                TX(c, "STAR: BETA CARINAE", W / 2, 0.265 * H, 30, PGOLD, 1, maxw=900)
    elif mode == "planets":
        t2 = L(0, 0.32); t3 = L(0, 0.55)
        a1 = 1 - xfade(t, t2, 0.4)
        if a1 > 0.003:
            with Layer(c, a1):
                cx, cy = W / 2, 0.40 * H
                circle(c, cx, cy, 150, "#fff4dc", 0.06, blur=60)
                circle(c, cx, cy, 90, "#000000", 1); circle(c, cx, cy, 90, MAG, 0.9, stroke=5)
                for k, (r, sp, colr) in enumerate([(170, 0.5, "#8fd3ff"), (250, 0.33, "#ffb37a"), (330, 0.22, "#c9a7ff")]):
                    oval(c, cx, cy, r, r * 0.42, "#ffffff", 0.15, stroke=2)
                    ang = t * sp + k * 2
                    circle(c, cx + math.cos(ang) * r, cy + math.sin(ang) * r * 0.42, 14 - k * 2, colr, vis(t, 0.4 + k * 0.4))
                TX(c, "GOAL: PICTURES OF PLANETS", W / 2, 0.265 * H, 34, "#ffffff", vis(t, 0.2), maxw=900)
        a2 = xfade(t, t2, 0.4) * (1 - xfade(t, t3, 0.4))
        if a2 > 0.003:
            with Layer(c, a2):
                cx, cy = W / 2, 0.40 * H
                p = eback(prog(t, t2 + 0.1, 0.4))
                c.save(); c.translate(cx, cy); c.scale(max(0.01, p), max(0.01, p))
                rrect(c, -200, -220, 400, 440, 30, "#fff8ee", 1)
                rect(c, -200, -220, 400, 100, MAG, 1)
                text(c, "JANUARY 2027", 0, -168, 44, "#ffffff", 1, w=900)
                text(c, "1", 0, 40, 220, "#1e0f2c", 1, w=900)
                c.restore()
                TX(c, "FULL SCIENCE BY", W / 2, 0.265 * H, 34, "#ffffff", 1, maxw=900)
        a3 = xfade(t, t3, 0.4)
        if a3 > 0.003:
            with Layer(c, a3):
                rng = random.Random(9)
                n = int(1000 * eout(prog(t, t3 + 0.1, 2.2)))
                for k in range(n):
                    col_, row = k % 50, k // 50
                    x = 90 + col_ * 18.4; y = 0.30 * H + row * 16
                    circle(c, x, y, 5.5, rng.choice(["#8fd3ff", "#ffb37a", "#c9a7ff", "#7af0d0"]), 0.9)
                TX(c, "EACH DOT = 100 PLANETS", W / 2, 0.265 * H, 28, "#cfc3e8", 1, w=800, maxw=900)
                ringtext_bg(c, W / 2, 0.535 * H, 860, 100, R_T, 0.8 * vis(t, t3 + 1.0))
                TX(c, "≈100,000 PLANETS? (ESTIMATE)", W / 2, 0.535 * H, 40, PGOLD, vis(t, t3 + 1.0), maxw=840)
    c.restore()
    if mode == "hook": kit.hook(c, W, H, t, S)

# ====================================================================== TRENCH LOOK (abyss)
A_T, A_B = "#04263a", "#010509"
LAVA, LAVA2, BASALT, SEAG, SNOWA = "#ff6a2b", "#ffb347", "#2c3036", "#57e8b0", "#cfe6ee"
CHIP_A = "#06202e"

def _abg(cc, W, H):
    fill_bg(cc, W, H, A_T, A_B)
    cc.drawPaint(paint(shader=rad(W * 0.5, 0, H * 0.4, [(0, "#1a6a8a", 0.35), (1, "#000000", 0)])))

def bg_trench(c, W, H, t, S=None):
    c.drawImage(cached(W, H, "abg", _abg), 0, 0)
    rng = random.Random(61)
    for k in range(90):
        x0 = rng.random() * W; sp = rng.uniform(10, 30); ph = rng.random()
        y = ((ph + t * sp / H) % 1) * H
        circle(c, (x0 + 10 * math.sin(t * 0.7 + k)) % W, y, rng.uniform(1.2, 3.2), SNOWA, rng.uniform(0.15, 0.45))

def depth_ruler(c, x, y0, y1, d_max, cur, a=1.0, label=True):
    """vertical depth ruler from 0 at y0 to d_max metres at y1, with a marker at `cur` metres."""
    if a <= 0.003: return
    line(c, x, y0, x, y1, "#ffffff", 3, 0.6 * a)
    for m in range(0, int(d_max) + 1, 1000):
        y = lerp(y0, y1, m / d_max)
        line(c, x, y, x + 16, y, "#ffffff", 3, 0.6 * a)
        if label: TX(c, f"{m // 1000} KM", x + 30, y, 22, "#cfe6ee", 0.8 * a, w=800, align="l", maxw=140)
    y = lerp(y0, y1, clamp(cur / d_max))
    c.drawPath(poly([(x - 4, y), (x - 30, y - 14), (x - 30, y + 14)]), paint(SEAG, a))

def rov(c, x, y, s, a=1.0, t=0.0, light=1.0, tether=True, ang=0.0):
    """generic deep-sea robot: boxy frame, float block, thrusters, lights (illustration)."""
    if a <= 0.003: return
    c.save(); c.translate(x, y); c.rotate(ang)
    with Layer(c, a):
        if tether: line(c, 0, -s * 0.6, s * 0.3, -s * 6, "#d9c27a", 3, 0.8)
        if light > 0:
            beam = poly([(s * 0.95, s * 0.05), (s * 6.0, -s * 1.6), (s * 6.0, s * 2.4)])
            c.drawPath(beam, paint(shader=lin(s, 0, s * 6, 0, [(0, SEAG, 0.32 * light), (1, SEAG, 0.0)])))
        rrect(c, -s, -s * 0.6, s * 2, s * 0.45, s * 0.1, "#f2c230")
        rect(c, -s, -s * 0.15, s * 2, s * 0.75, "#c8ccd4", 1, stroke=s * 0.08)
        rect(c, -s * 0.6, 0, s * 1.2, s * 0.45, "#5a6270")
        for sx in (-1, 1): circle(c, sx * s * 1.05, s * 0.2, s * 0.16, "#3a4048")
        circle(c, s * 0.9, s * 0.05, s * 0.12, "#ffffff", light)
        circle(c, s * 0.9, s * 0.05, s * 0.3, SEAG, 0.5 * light, blur=s * 0.1)
        line(c, s * 0.5, s * 0.55, s * 1.1, s * 0.85, "#9aa2ae", s * 0.08)
    c.restore()

def magma_chamber(c, x, y, w, h, t, squeeze=0.0, a=1.0, burst=0.0):
    """magma pocket with gas bubbles; squeeze 0..1 shrinks bubbles and adds pressure arrows."""
    oval(c, x, y, w, h, LAVA, a); oval(c, x, y, w * 0.8, h * 0.7, LAVA2, 0.6 * a, blur=10)
    rng = random.Random(8)
    for k in range(16):
        bx = x + rng.uniform(-0.75, 0.75) * w; by = y + rng.uniform(-0.6, 0.6) * h
        g = (1 - squeeze) * (0.6 + 0.4 * math.sin(t * 2 + k)) + 0.15
        circle(c, bx, by - (t * 30 * (1 - squeeze) % 30), 6 + 18 * g * (1 + burst), "#fff1d6", 0.85 * a, stroke=3)

def ex10_trench(c, W, H, t, S):
    o = S.opts; mode = o.get("mode"); L = L_(S); d = S.dur
    bg_trench(c, W, H, t)
    c.save(); band_clip(c, W, H)
    if mode == "hook":
        sy = 0.27 * H
        rect(c, 0, 0.22 * H, W, sy - 0.22 * H, "#2a7fa6", 0.35)
        line(c, 0, sy, W, sy, "#9fdcff", 4, 0.8)
        fl = [(0, 0.40 * H), (260, 0.43 * H), (420, 0.53 * H), (520, 0.585 * H), (620, 0.53 * H), (820, 0.44 * H), (W, 0.42 * H), (W, 0.6 * H), (0, 0.6 * H)]
        c.drawPath(poly(fl), paint(BASALT)); c.drawPath(poly(fl[:7], close=False), paint("#5a6470", 1, stroke=4))
        bx, by = 470, 0.505 * H
        bp = prog(t, 0.6, 1.4)
        for k in range(14):
            ang = math.radians(-160 + k * 10 + 6 * math.sin(k)); r_ = 40 + 210 * eout(bp) * (0.6 + 0.4 * ((k * 7) % 5) / 5)
            circle(c, bx + math.cos(ang) * r_, by + math.sin(ang) * r_ * 0.8, 26 * (1 - bp * 0.5), "#6a6a70", 0.75 * bp * (1 - 0.6 * bp))
        circle(c, bx, by, 60 + 60 * bp, LAVA, 0.5 * bp, blur=30)
        circle(c, bx, by, 24 + 20 * bp, LAVA2, bp)
        depth_ruler(c, 960, sy, sy + (0.585 * H - sy) * (7 / 7.0) * 0.95, 7000, 6148 * eout(prog(t, 0.2, 1.5)))
        TX(c, "6 KM", 880, by, 40, SEAG, vis(t, 1.4), maxw=200)
    elif mode == "pressure":
        dep = 6148 * ease(prog(t, 0.1, d - 1.2))
        depth_ruler(c, 120, 0.25 * H, 0.57 * H, 7000, dep)
        atm = 1 + dep / 10.06
        cx, cy = 600, 0.42 * H
        s = 150 * (1 - 0.18 * dep / 6148)
        for k in (0, 1, 3, 4, 5, 7):
            ang = math.radians(45 * k)
            r0 = 300
            arrow(c, cx + math.cos(ang) * r0, cy + math.sin(ang) * r0, cx + math.cos(ang) * (s + 30), cy + math.sin(ang) * (s + 30), SEAG, 10,
                  0.4 + 0.6 * dep / 6148, head=26)
        rrect(c, cx - s, cy - s, 2 * s, 2 * s, 18, "#cfe6ee", 0.95)
        text(c, f"{int(atm):,}×", cx, cy - 14, fit(f"{int(atm):,}×", 2 * s - 30, 84, 900), A_B, 1, w=900)
        text(c, "SURFACE", cx, cy + 44, 30, "#06202e", 1, w=800)
        text(c, "PRESSURE", cx, cy + 78, 30, "#06202e", 1, w=800)
        TX(c, f"{int(dep):,} M DOWN", cx, 0.565 * H, 40, "#ffffff", 1, maxw=700)
        TX(c, "ROUGH MATH: ≈1 ATMOSPHERE PER 10 M", cx, 0.265 * H, 24, "#cfe6ee", vis(t, 1.0), w=800, maxw=720)
    elif mode == "squeeze":
        t2 = L(0, 0.40); t3 = L(0, 0.78)
        a1 = 1 - xfade(t, t2, 0.4)
        if a1 > 0.003:
            with Layer(c, a1):
                TX(c, "SHALLOW: GAS EXPANDS", W / 2, 0.265 * H, 36, LAVA2, 1, maxw=900)
                bp = prog(t, 1.2, 1.0)
                magma_chamber(c, W / 2, 0.47 * H, 260, 90, t, 0.0, 1, burst=bp * 1.5)
                if bp > 0:
                    for k in range(12):
                        ang = math.radians(-170 + k * 14); r_ = 80 + 260 * eout(bp)
                        circle(c, W / 2 + math.cos(ang) * r_, 0.43 * H + math.sin(ang) * r_ * 0.6, 22, "#8a8a90", 0.8 * (1 - bp * 0.5))
                    TX(c, "BOOM", W / 2, 0.34 * H, 90 * eback(bp), LAVA, clamp(bp * 2), maxw=600)
        a2 = xfade(t, t2, 0.4)
        if a2 > 0.003:
            with Layer(c, a2):
                TX(c, "6 KM DOWN: GAS STAYS SQUEEZED", W / 2, 0.265 * H, 32, SEAG, 1, maxw=960)
                sq = ease(prog(t, t2 + 0.2, 1.4))
                magma_chamber(c, W / 2, 0.42 * H, 260, 90, t, sq, 1)
                for k in range(10):
                    ang = math.radians(36 * k)
                    rx, ry = 420, 200
                    x0, y0 = W / 2 + math.cos(ang) * rx, 0.42 * H + math.sin(ang) * ry
                    x1, y1 = W / 2 + math.cos(ang) * (290 - 20 * sq), 0.42 * H + math.sin(ang) * (110 - 10 * sq)
                    arrow(c, x0, y0, x1, y1, SEAG, 8, 0.4 + 0.6 * sq, head=22)
                stamp(c, "THOUGHT IMPOSSIBLE", W / 2, 0.54 * H, prog(t, t3, 0.35), 0.62, color=LAVA, size=74, rot=-4)
    elif mode == "rov":
        t2 = L(0, 0.42)
        a1 = 1 - xfade(t, t2, 0.4)
        if a1 > 0.003:
            with Layer(c, a1):
                bbox = (139.0, 9.0, 149.0, 16.5)
                r = geo.map_rect(bbox, W / 2, 0.41 * H, width=900)
                geo.draw_map(c, bbox, r, land="#c9b98a", sea="#0b3a5a", outline="#ffffff", outline_w=2)
                rect(c, r[0], r[1], r[2], r[3], "#9fdcff", 0.7, stroke=3)
                trench = [(148.6, 16.5), (148.0, 15.0), (147.4, 13.6), (146.6, 12.4), (145.6, 11.7), (144.4, 11.3), (143.0, 11.3), (141.8, 11.5), (140.6, 11.9), (139.5, 12.3)]
                pts = [geo.lonlat_xy(lo, la, bbox, r) for lo, la in trench]
                k = max(2, int(len(pts) * ease(prog(t, 0.2, 1.5)) + 0.999))
                c.drawPath(poly(pts[:k], close=False), paint("#02101a", 0.9, stroke=26))
                c.drawPath(poly(pts[:k], close=False), paint(SEAG, 0.8, stroke=4, dash=([12, 8], 0)))
                gx, gy = geo.lonlat_xy(144.78, 13.45, bbox, r)
                TX(c, "GUAM", gx - 20, gy - 40, 26, "#ffffff", 1, maxw=200)
                cx_, cy_ = geo.lonlat_xy(142.4, 11.35, bbox, r)
                for kk in range(2):
                    q = (t * 0.7 + kk / 2) % 1
                    circle(c, cx_, cy_, 14 + 40 * q, LAVA2, vis(t, 1.0) * (1 - q), stroke=4)
                circle(c, cx_, cy_, 13, LAVA2, vis(t, 1.0))
                TX(c, "CHALLENGER DEEP", cx_, cy_ + 50, 28, LAVA2, vis(t, 1.2), maxw=440)
                TX(c, "MARIANA TRENCH (APPROX.)", r[0] + r[2] - 20, r[1] + 40, 24, SEAG, vis(t, 0.8), w=900, align="r", maxw=520)
        a2 = xfade(t, t2, 0.4)
        if a2 > 0.003:
            with Layer(c, a2):
                wall = [(W, 0.22 * H), (780, 0.22 * H), (720, 0.32 * H), (760, 0.42 * H), (690, 0.52 * H), (720, 0.6 * H), (W, 0.6 * H)]
                c.drawPath(poly(wall), paint(BASALT))
                c.drawPath(poly(wall[1:-1], close=False), paint("#5a6470", 1, stroke=4))
                yy = lerp(0.24 * H, 0.40 * H, ease(prog(t, t2, 2.2)))
                rov(c, 330, yy, 70, 1, t, light=vis(t, t2 + 0.6))
                CH(c, "ROBOT SUB JASON · 2024 DIVES", 330, 0.50 * H, vis(t, t2 + 0.5), 26, bg=CHIP_A, dot=SEAG)
                TX(c, "REPORTED NOV 2026", 330, 0.545 * H, 30, "#ffffff", vis(t, t2 + 0.9), maxw=600)
    elif mode == "layers":
        t2 = L(0, 0.55)
        wall_x = 520
        c.drawPath(poly([(wall_x, 0.22 * H), (W, 0.22 * H), (W, 0.6 * H), (wall_x - 40, 0.6 * H)]), paint(BASALT))
        lit = vis(t, 0.3)
        c.save(); c.clipPath(poly([(wall_x, 0.22 * H), (W, 0.22 * H), (W, 0.6 * H), (wall_x - 40, 0.6 * H)]))
        for k in range(14):
            y = 0.28 * H + k * 0.02 * H + 4 * math.sin(k * 1.7)
            colr = ["#4a4f58", "#6a6a62", "#3a3e46", "#7a7466"][k % 4]
            rect(c, wall_x - 60, y, W, 0.012 * H + (k % 3) * 6, colr, 0.95)
        rng = random.Random(14)
        for k in range(60):  # glinting glass shards
            x = rng.uniform(wall_x, W); y = rng.uniform(0.27 * H, 0.57 * H)
            g = 0.5 + 0.5 * math.sin(t * 3 + k)
            c.drawPath(poly([(x, y - 6), (x + 5, y + 4), (x - 4, y + 3)]), paint("#bfffe8", 0.5 * g * lit))
        c.drawPaint(paint(shader=rad(760, 0.42 * H, 420, [(0, SEAG, 0.12 * lit), (1, "#000000", 0.45)])))
        c.restore()
        rov(c, 160, 0.40 * H, 55, 1, t, light=lit, ang=4)
        dv = vis(t, 0.8)
        ringtext_bg(c, 250, 0.27 * H, 380, 80, CHIP_A, 0.85 * dv)
        TX(c, "6,148 M", 250, 0.27 * H, 50, SEAG, dv, maxw=360)
        zp = eback(prog(t, L(0, 0.3), 0.5))
        if zp > 0:
            zx, zy, zr = 260, 0.48 * H, 120 * zp
            circle(c, zx, zy, zr, "#1a1d22", 1)
            c.save(); pth = skia.Path(); pth.addCircle(zx, zy, max(1, zr)); c.clipPath(pth, doAntiAlias=True)
            rng = random.Random(3)
            for k in range(22):
                x = zx + rng.uniform(-1, 1) * zr; y = zy + rng.uniform(-1, 1) * zr; s = rng.uniform(8, 22) * zp
                pts = [(x + s * math.cos(a_), y + s * 0.7 * math.sin(a_)) for a_ in (rng.uniform(0, 2), rng.uniform(2, 4), rng.uniform(4, 6.2))]
                c.drawPath(poly(pts), paint(rng.choice(["#8fe8cf", "#6a6f78", "#a49a86", "#2a2e34"]), 0.95))
            c.restore()
            circle(c, zx, zy, zr, SEAG, 1, stroke=5)
            TX(c, "GLASS + BROKEN ROCK", zx, zy + zr + 32, 24, "#ffffff", clamp(zp), w=900, maxw=420)
        sv = vis(t, t2)
        if sv > 0:
            ringtext_bg(c, 760, 0.55 * H, 560, 76, CHIP_A, 0.85 * sv)
            TX(c, "= AN EXPLOSIVE ERUPTION", 760, 0.55 * H, 30, LAVA2, sv, maxw=540)
    elif mode == "record":
        sy = 0.25 * H; scale_ = (0.57 * H - sy) / 7000
        line(c, 80, sy, 1000, sy, "#9fdcff", 4, 0.8)
        TX(c, "SEA SURFACE", 540, sy - 20, 22, "#9fdcff", 1, w=800, maxw=400)
        bars = [("BEFORE", 4000, "#7c8796", 290), ("NEW", 6148, LAVA, 620)]
        for k, (lab, dm, colr, x) in enumerate(bars):
            g = ease(prog(t, 0.1 + k * 0.5, 0.9))
            hh = dm * scale_ * g
            rrect(c, x - 90, sy, 180, hh, 14, colr, 0.95)
            TX(c, lab, x, sy + 40, 28, "#ffffff", g, maxw=200)
            TX(c, ("≈4 KM" if k == 0 else "6,148 M"), x + 110, sy + hh - 24, 36, colr if k else "#cfe6ee", g, align="l", maxw=300)
        line(c, 80, sy + 6500 * scale_, 1000, sy + 6500 * scale_, SEAG, 3, vis(t, 1.2), dash=([10, 8], 0))
        TX(c, "JASON'S LIMIT ≈6,500 M", 900, sy + 6500 * scale_ + 30, 22, SEAG, vis(t, 1.2), w=900, maxw=360)
    elif mode == "unknown":
        t2 = L(0, 0.45)
        a1 = 1 - xfade(t, t2, 0.4)
        if a1 > 0.003:
            with Layer(c, a1):
                fl = [(0, 0.46 * H), (300, 0.48 * H), (500, 0.44 * H), (760, 0.50 * H), (W, 0.47 * H), (W, 0.6 * H), (0, 0.6 * H)]
                c.drawPath(poly(fl), paint(BASALT))
                sx_ = W / 2 + 360 * math.sin(t * 0.9)
                c.drawPath(poly([(W / 2, 0.25 * H), (sx_ - 90, 0.50 * H), (sx_ + 90, 0.50 * H)]), paint(SEAG, 0.16))
                rov(c, W / 2, 0.25 * H, 40, 1, t, light=0, tether=True)
                text(c, "?", sx_, 0.40 * H, 150, LAVA2, 0.9, w=900, stroke=8, stroke_col="#020a10")
                CH(c, "NOBODY SAW IT · VENT NOT FOUND", W / 2, 0.555 * H, vis(t, 0.5), 26, bg=CHIP_A, dot=LAVA)
        a2 = xfade(t, t2, 0.4)
        if a2 > 0.003:
            with Layer(c, a2):
                cx, cy = W / 2, 0.39 * H
                c.save(); c.translate(cx, cy); c.rotate(180 * ease(prog(t, t2 + 0.6, 0.8)))
                c.drawPath(poly([(-90, -130), (90, -130), (10, 0), (90, 130), (-90, 130), (-10, 0)]), paint("#cfe6ee", 0.9, stroke=8))
                fill = 1 - prog(t, t2 + 1.4, 3.0)
                c.drawPath(poly([(-70 * fill, -120 + 110 * (1 - fill)), (70 * fill, -120 + 110 * (1 - fill)), (0, -10)]), paint(LAVA2, 0.9))
                c.restore()
                TX(c, "AGE: NOT DATED YET", W / 2, 0.265 * H, 40, "#ffffff", 1, maxw=900)
                TX(c, "LOOKS YOUNG, GEOLOGICALLY", W / 2, 0.55 * H, 32, LAVA2, vis(t, t2 + 1.0), maxw=900)
    c.restore()
    if mode == "hook": kit.hook(c, W, H, t, S)

# ====================================================================== SEAWATER LOOK (bright tide)
S_T, S_B = "#1fb0c8", "#08386e"
SALT, CORAL, SAND, NAVYS, AQUA = "#ffffff", "#ff7a6b", "#f4d9a0", "#062a50", "#8ff0ff"
CHIP_S = "#073a66"

def _sbg(cc, W, H):
    cc.drawPaint(paint(shader=lin(0, 0, 0, H, [(0, S_T, 1), (0.5, "#0e6fa0", 1), (1, S_B, 1)])))
    for k in range(9):
        y = 0.2 * H + k * 0.05 * H
        pts = [(x, y + 10 * math.sin(x / 70 + k)) for x in range(0, W + 20, 20)]
        cc.drawPath(poly(pts, close=False), paint("#ffffff", 0.06, stroke=3))

def bg_sea(c, W, H, t, S=None):
    c.drawImage(cached(W, H, "sbg", _sbg), 0, 0)
    for k in range(5):
        q = (t * 0.12 + k / 5) % 1
        circle(c, (k * 233 + 80) % W, lerp(0.6 * H, 0.22 * H, q), 6 + 4 * (k % 2), "#ffffff", 0.25 * math.sin(q * math.pi), stroke=2)

def salt_cube(c, x, y, s, a=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    rect(c, -s, -s, 2 * s, 2 * s, SALT, 0.95 * a); rect(c, -s, -s, 2 * s, 2 * s, "#9fd8ff", 0.9 * a, stroke=max(1.5, s * 0.15))
    line(c, -s * 0.6, -s * 0.6, s * 0.2, -s * 0.6, "#bfe8ff", s * 0.18, 0.8 * a)
    c.restore()

def glass(c, x, y, s, fill, a=1.0, salty=True, t=0.0):
    """drinking glass of height 2s; fill 0..1."""
    w0, w1 = s * 0.62, s * 0.5
    body = poly([(x - w0, y - s), (x + w0, y - s), (x + w1, y + s), (x - w1, y + s)])
    if fill > 0:
        c.save(); c.clipPath(body, doAntiAlias=True)
        fy = y + s - 2 * s * fill
        pts = [(x - w0 - 5, fy)] + [(x - w0 + i * 2 * w0 / 10, fy + 5 * math.sin(t * 4 + i)) for i in range(11)] + [(x + w0 + 5, y + s + 5), (x - w0 - 5, y + s + 5)]
        c.drawPath(poly(pts), paint("#3fc4e0", 0.9 * a))
        if salty:
            rng = random.Random(2)
            for k in range(10):
                salt_cube(c, x + rng.uniform(-0.8, 0.8) * w1, lerp(fy + 15, y + s - 12, rng.random()), s * 0.06, a, rng.uniform(0, 45))
        c.restore()
    c.drawPath(body, paint("#ffffff", 0.9 * a, stroke=6))
    line(c, x - w0 * 0.7, y - s * 0.8, x - w1 * 0.7, y + s * 0.6, "#ffffff", 5, 0.35 * a)

def kidney(c, x, y, s, a=1.0, flip=False):
    sg = -1 if flip else 1
    p = skia.Path()
    p.moveTo(x, y - s)
    p.cubicTo(x + sg * s * 1.2, y - s * 1.1, x + sg * s * 1.2, y + s * 1.1, x, y + s)
    p.cubicTo(x - sg * s * 0.6, y + s * 1.0, x - sg * s * 0.55, y + s * 0.35, x - sg * s * 0.2, y + s * 0.15)
    p.cubicTo(x - sg * s * 0.05, y, x - sg * s * 0.05, y, x - sg * s * 0.2, y - s * 0.15)
    p.cubicTo(x - sg * s * 0.55, y - s * 0.35, x - sg * s * 0.6, y - s * 1.0, x, y - s)
    p.close()
    c.drawPath(p, paint(shader=rad(x + sg * s * 0.2, y - s * 0.4, s * 1.5, [(0, "#ffb0a4", a), (0.6, CORAL, a), (1, "#c0443a", a)])))
    c.drawPath(p, paint("#7a1f1a", 0.6 * a, stroke=4))

def drop_(c, x, y, s, colr, a=1.0):
    p = skia.Path(); p.moveTo(x, y - s * 1.3)
    p.cubicTo(x + s * 0.2, y - s * 0.9, x + s, y - s * 0.2, x + s * 0.95, y + s * 0.25)
    p.cubicTo(x + s * 0.9, y + s * 0.85, x + s * 0.4, y + s * 1.05, x, y + s * 1.05)
    p.cubicTo(x - s * 0.4, y + s * 1.05, x - s * 0.9, y + s * 0.85, x - s * 0.95, y + s * 0.25)
    p.cubicTo(x - s, y - s * 0.2, x - s * 0.2, y - s * 0.9, x, y - s * 1.3)
    p.close(); c.drawPath(p, paint(colr, a))
    oval(c, x - s * 0.38, y + s * 0.1, s * 0.15, s * 0.3, "#ffffff", 0.5 * a)

def seabird(c, x, y, s, a=1.0, t=0.0, gland=0.0, brine=0.0):
    """generic seabird head-and-body side view (illustration), facing right."""
    if a <= 0.003: return
    with Layer(c, a):
        oval(c, x - s * 0.9, y + s * 0.55, s * 1.3, s * 0.62, "#f4f6fa")
        c.drawPath(poly([(x - s * 1.6, y + s * 0.25), (x - s * 0.3, y + s * 0.15), (x - s * 0.6, y + s * 0.75), (x - s * 2.2, y + s * 0.7)]), paint("#9aa6b8"))
        circle(c, x, y, s * 0.55, "#ffffff")
        c.drawPath(poly([(x + s * 0.45, y - s * 0.08), (x + s * 1.45, y + s * 0.02), (x + s * 1.5, y + s * 0.12), (x + s * 1.3, y + s * 0.2), (x + s * 0.45, y + s * 0.18)]), paint("#f2b33a"))
        circle(c, x + s * 1.32, y + s * 0.16, s * 0.05, "#d0502a")
        circle(c, x + s * 0.18, y - s * 0.08, s * 0.08, "#1a1f2a")
        oval(c, x + s * 0.72, y + s * 0.0, s * 0.07, s * 0.03, "#7a5a20")   # nostril
        if gland > 0:
            oval(c, x + s * 0.05, y - s * 0.3, s * 0.28, s * 0.1, CORAL, 0.9 * gland)
            oval(c, x + s * 0.05, y - s * 0.3, s * 0.28, s * 0.1, "#7a1f1a", 0.8 * gland, stroke=3)
            line(c, x + s * 0.3, y - s * 0.28, x + s * 0.72, y - s * 0.02, CORAL, 4, 0.8 * gland, dash=([6, 5], 0))
        if brine > 0:
            q = (t * 0.8) % 1
            drop_(c, x + s * 0.78, y + s * 0.15 + q * s * 0.9, s * 0.07, "#bfe8ff", brine * (1 - q))
            drop_(c, x + s * 0.76, y + s * 0.12, s * 0.05, "#bfe8ff", brine)

def person_drop(c, x, y, h, level, a=1.0):
    """generic person outline filled with water to `level` (0..1)."""
    body = skia.Path()
    body.addCircle(x, y - h * 0.86, h * 0.11)
    body.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - h * 0.17, y - h * 0.72, h * 0.34, h * 0.42), h * 0.08, h * 0.08))
    body.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - h * 0.15, y - h * 0.34, h * 0.13, h * 0.34), h * 0.05, h * 0.05))
    body.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + h * 0.02, y - h * 0.34, h * 0.13, h * 0.34), h * 0.05, h * 0.05))
    c.drawPath(body, paint(NAVYS, 0.55 * a))
    c.save(); c.clipPath(body, doAntiAlias=True)
    fy = y - h * level * 0.98
    rect(c, x - h, fy, 2 * h, h * 1.2, "#3fc4e0", 0.95 * a)
    c.restore()
    c.drawPath(body, paint("#ffffff", 0.9 * a, stroke=5))

def ex10_sea(c, W, H, t, S):
    o = S.opts; mode = o.get("mode"); L = L_(S); d = S.dur
    bg_sea(c, W, H, t)
    c.save(); band_clip(c, W, H)
    if mode == "hook":
        hy = 0.47 * H
        for k in range(3):
            pts = [(x, hy + k * 28 + 16 * math.sin(x / 90 + t * 2 + k)) for x in range(0, W + 30, 30)]
            c.drawPath(poly(pts + [(W, 0.6 * H), (0, 0.6 * H)]), paint(["#0e7fb0", "#0a5f92", "#08447a"][k], 0.9))
        fill = ease(prog(t, 0.3, 1.8))
        glass(c, W / 2, 0.40 * H, 165, fill, 1, True, t)
        text(c, "?", W / 2 + 250, 0.33 * H, 200 * vis(t, 1.2) + 1, SAND, vis(t, 1.2), w=900, stroke=10, stroke_col=NAVYS)
    elif mode == "salt":
        t2 = L(0, 0.48)
        a1 = 1 - xfade(t, t2, 0.4)
        if a1 > 0.003:
            with Layer(c, a1):
                gx0, gy0, cs = 320, 0.275 * H, 52
                n = int(100 * ease(prog(t, 0.1, 1.0)))
                for k in range(n):
                    col_, row = k % 10, k // 10
                    x = gx0 + col_ * (cs + 4) - 5 * (cs + 4); y = gy0 + row * (cs + 4)
                    salty = k >= 96 and False
                    rect(c, x, y, cs, cs, "#3fc4e0", 0.85)
                sp = prog(t, 1.2, 0.6)
                for k in range(4):
                    x = gx0 + (6 + k) * (cs + 4) - 5 * (cs + 4) - 4 * (cs + 4) + (k) * 0; y = gy0 + 9 * (cs + 4)
                    x = gx0 + (6 + k) * (cs + 4) - 5 * (cs + 4)
                    wfrac = 1.0 if k < 3 else 0.5
                    rect(c, x, y, cs * wfrac, cs, SALT, sp)
                TX(c, "100 PARTS SEAWATER", 820, 0.33 * H, 30, "#ffffff", vis(t, 0.6), maxw=420)
                TX(c, "3.5 PARTS SALT", 820, 0.40 * H, 44, SAND, vis(t, 1.4), maxw=420)
                TX(c, "BY WEIGHT", 820, 0.44 * H, 24, "#ffffff", vis(t, 1.6), w=800, maxw=420)
        a2 = xfade(t, t2, 0.4)
        if a2 > 0.003:
            with Layer(c, a2):
                for k, (lab, n, x, colr) in enumerate([("YOUR BLOOD", 1, 290, "#d8324a"), ("SEAWATER", 3, 790, "#3fc4e0")]):
                    p = eback(prog(t, t2 + 0.1 + k * 0.4, 0.4))
                    if p <= 0: continue
                    c.save(); c.translate(x, 0.38 * H); c.scale(max(0.01, p), max(0.01, p))
                    drop_(c, 0, 0, 150, colr, 1)
                    c.restore()
                    for j in range(n):
                        sp = prog(t, t2 + 0.6 + k * 0.4 + j * 0.2, 0.3)
                        salt_cube(c, x - (n - 1) * 45 + j * 90, 0.40 * H, 34 * eback(sp), clamp(sp), 10 * j)
                    TX(c, lab, x, 0.52 * H, 34, "#ffffff", clamp(p), maxw=420)
                TX(c, "MORE THAN 3× AS SALTY", W / 2, 0.265 * H, 38, SAND, vis(t, t2 + 1.4), maxw=900)
    elif mode == "kidney":
        t2 = L(0, 0.52)
        a1 = 1 - xfade(t, t2, 0.4)
        if a1 > 0.003:
            with Layer(c, a1):
                kidney(c, 380, 0.39 * H, 130); kidney(c, 700, 0.39 * H, 130, flip=True)
                for k in range(6):
                    q = (t * 0.6 + k / 6) % 1
                    salt_cube(c, lerp(380, 540, q), 0.39 * H + 160 * q, 12, math.sin(q * math.pi), 30 * k)
                    salt_cube(c, lerp(700, 540, q), 0.39 * H + 160 * q, 12, math.sin(q * math.pi), 30 * k)
                drop_(c, 540, 0.53 * H, 34, "#f2d84a", vis(t, 0.8))
                TX(c, "EXTRA SALT OUT IN URINE", W / 2, 0.265 * H, 34, "#ffffff", vis(t, 0.3), maxw=900)
        a2 = xfade(t, t2, 0.4)
        if a2 > 0.003:
            with Layer(c, a2):
                TX(c, "HOW SALTY?", W / 2, 0.265 * H, 40, "#ffffff", 1, maxw=900)
                by = 0.54 * H
                for k, (lab, hh, colr) in enumerate([("SALTIEST URINE\nYOUR KIDNEYS CAN MAKE", 260, "#f2d84a"), ("SEAWATER", 380, "#3fc4e0")]):
                    x = 330 + k * 420
                    g = ease(prog(t, t2 + 0.2 + k * 0.5, 0.8))
                    rrect(c, x - 90, by - hh * g, 180, hh * g, 16, colr, 1)
                    for j, ln in enumerate(lab.split("\n")):
                        TX(c, ln, x, by + 32 + j * 36, 27 if k == 0 else 32, "#ffffff", g, w=900, maxw=460)
                line(c, 200, by - 380, 900, by - 380, SAND, 4, vis(t, t2 + 1.4), dash=([10, 8], 0))
                TX(c, "ALWAYS BELOW THIS", 330, by - 410, 28, SAND, vis(t, t2 + 1.4), maxw=420)
                TX(c, "SCHEMATIC", 960, by - 60, 22, "#cfeeff", 1, w=800, maxw=200)
    elif mode == "balance":
        tilt_ = 14 * ease(prog(t, 1.4, 1.2))
        cx, cy = W / 2, 0.30 * H
        c.drawPath(poly([(cx - 40, 0.555 * H), (cx + 40, 0.555 * H), (cx, cy + 10)]), paint(SAND))
        c.save(); c.translate(cx, cy); c.rotate(tilt_)
        line(c, -360, 0, 360, 0, SAND, 14)
        c.restore()
        th = math.radians(tilt_)
        for k, sg in enumerate((-1, 1)):
            px, py = cx + sg * 360 * math.cos(th), cy + sg * 360 * math.sin(th)
            line(c, px, py, px - 90, py + 120, "#ffffff", 3, 0.8); line(c, px, py, px + 90, py + 120, "#ffffff", 3, 0.8)
            oval(c, px, py + 125, 120, 22, SAND)
            if sg < 0:
                glass(c, px, py + 60, 55, 1.0, 1, True, t)
                TX(c, "DRANK", px, py + 190, 32, "#ffffff", 1, maxw=300)
            else:
                drop_(c, px - 40, py + 60, 38, "#f2d84a", vis(t, 0.6)); drop_(c, px + 40, py + 60, 38, "#f2d84a", vis(t, 1.0))
                drop_(c, px, py + 20, 34, "#f2d84a", vis(t, 1.3))
                TX(c, "PEED OUT", px, py + 190, 32, "#ffffff", 1, maxw=300)
        TX(c, "OUT > IN", 270, 0.52 * H, 56, CORAL, vis(t, 2.2), maxw=400)
    elif mode == "drier":
        for k in range(3):
            x = 200 + k * 330
            lv = 0.82 - 0.18 * k - 0.06 * ease(prog(t, 0.3 + k * 0.6, 0.8))
            pv = vis(t, 0.1 + k * 0.5)
            person_drop(c, x, 0.55 * H, 470, lv, pv)
            glass(c, x + 125, 0.45 * H, 36, 0.8, pv, True, t)
            TX(c, ["SIP 1", "SIP 2", "SIP 3"][k], x, 0.265 * H, 30, "#ffffff", pv, maxw=200)
        TX(c, "SCHEMATIC", 980, 0.57 * H, 22, "#cfeeff", 1, w=800, maxw=200)
    elif mode == "bird":
        t2 = L(0, 0.30)
        z = 1.0 + 0.35 * ease(prog(t, t2, 1.2))
        c.save(); c.translate(430, 0.40 * H); c.scale(z, z)
        seabird(c, 0, 0, 160, 1, t, gland=vis(t, t2), brine=vis(t, L(0, 0.75)))
        c.restore()
        gv = vis(t, t2 + 0.3)
        line(c, 430 + 8 * z, 0.40 * H - 48 * z, 700, 0.29 * H, "#ffffff", 3, gv)
        TX(c, "SALT GLAND", 820, 0.29 * H, 34, CORAL, gv, maxw=420)
        TX(c, "ABOVE THE EYE", 820, 0.325 * H, 24, "#ffffff", gv, w=800, maxw=420)
        bv = vis(t, L(0, 0.75))
        TX(c, "SALTY BRINE OUT", 800, 0.50 * H, 32, AQUA, bv, maxw=440)
        TX(c, "GENERIC SEABIRD", W / 2, 0.57 * H, 22, "#cfeeff", 1, w=800, maxw=400)
    elif mode == "cant":
        t2 = L(0, 0.42)
        a1 = 1 - xfade(t, t2, 0.4)
        if a1 > 0.003:
            with Layer(c, a1):
                hx, hy = 470, 0.40 * H
                p = skia.Path()
                p.moveTo(hx - 120, hy + 200); p.cubicTo(hx - 170, hy + 40, hx - 160, hy - 170, hx, hy - 180)
                p.cubicTo(hx + 120, hy - 185, hx + 165, hy - 90, hx + 150, hy - 20); p.lineTo(hx + 185, hy + 40)
                p.lineTo(hx + 150, hy + 60); p.cubicTo(hx + 160, hy + 110, hx + 120, hy + 140, hx + 60, hy + 140); p.lineTo(hx + 40, hy + 200); p.close()
                c.drawPath(p, paint(NAVYS, 0.8)); c.drawPath(p, paint("#ffffff", 0.9, stroke=5))
                circle(c, hx + 60, hy - 60, 30, "#ffffff", 0.25, stroke=4, dash=([6, 5], 0))
                xmark(c, hx + 60, hy - 60, 40 * vis(t, 0.6), vis(t, 0.6), CORAL)
                TX(c, "NO SALT GLANDS", 820, 0.33 * H, 34, CORAL, vis(t, 0.8), maxw=420)
        a2 = xfade(t, t2, 0.4)
        if a2 > 0.003:
            with Layer(c, a2):
                hy = 0.42 * H
                for k in range(4):
                    pts = [(x, hy + k * 30 + 12 * math.sin(x / 80 + t * 1.6 + k)) for x in range(0, W + 30, 30)]
                    c.drawPath(poly(pts + [(W, 0.6 * H), (0, 0.6 * H)]), paint(["#2fb7d8", "#1490c0", "#0a6aa0", "#084c84"][k], 0.95))
                sun_disc(c, 860, 0.31 * H, 60, t, 0.9)
                TX(c, "WATER YOU CAN SEE", W / 2, 0.29 * H, 40, "#ffffff", vis(t, t2 + 0.2), maxw=900)
                TX(c, "BUT YOUR BODY CAN'T USE", W / 2, 0.545 * H, 36, SAND, vis(t, L(0, 0.75)), maxw=900)
    c.restore()
    if mode == "hook": kit.hook(c, W, H, t, S)

# ====================================================================== END CARDS
def quasimoon_motif(c, W, H, t, S, cx, cy, s):
    """Earth with a tiny rock tracing a lopsided loop around it (schematic quasi-moon path), for the quasi-moon long-form."""
    R = int(170 * s)
    geo.globe(c, cx, cy, R, 120 + 4 * t, tilt=12)
    pts = []
    for i in range(121):
        a_ = 2 * math.pi * i / 120
        pts.append((cx + 330 * s * math.cos(a_) + 40 * s * math.cos(2 * a_), cy + 190 * s * math.sin(a_)))
    c.drawPath(poly(pts), paint(PGOLD, 0.6, stroke=4 * s, dash=([12, 10], 0)))
    a_ = t * 0.9
    rx, ry = cx + 330 * s * math.cos(a_) + 40 * s * math.cos(2 * a_), cy + 190 * s * math.sin(a_)
    blit(c, k6.rock_img(24, 1007, 0.8, 0.1, light="#b9a48a", dark="#3a3028"), rx, ry, s, 1, t * 40)

def tail_motif(c, W, H, t, S, cx, cy, s):
    """generic person silhouette with a swishing tail (illustration), for the tails long-form."""
    h = 560 * s
    col_ = "#f4d9a0"
    sw = math.sin(t * 2.2)
    p = skia.Path()
    x0, y0 = cx + h * 0.08, cy + h * 0.12
    p.moveTo(x0, y0)
    p.cubicTo(x0 + h * 0.35, y0 + h * 0.15, x0 + h * (0.45 + 0.08 * sw), y0 - h * 0.25, x0 + h * (0.3 + 0.1 * sw), y0 - h * 0.42)
    c.drawPath(p, paint(col_, 1, stroke=h * 0.06))
    circle(c, x0 + h * (0.3 + 0.1 * sw), y0 - h * 0.42, h * 0.055, col_)
    circle(c, cx, cy - h * 0.38, h * 0.1, col_)
    rrect(c, cx - h * 0.11, cy - h * 0.26, h * 0.22, h * 0.42, h * 0.08, col_)
    line(c, cx - h * 0.05, cy + h * 0.12, cx - h * 0.07, cy + h * 0.5, col_, h * 0.075)
    line(c, cx + h * 0.05, cy + h * 0.12, cx + h * 0.07, cy + h * 0.5, col_, h * 0.075)
    line(c, cx - h * 0.1, cy - h * 0.18, cx - h * 0.18, cy + h * 0.1, col_, h * 0.06)
    line(c, cx + h * 0.1, cy - h * 0.18, cx + h * 0.16, cy + h * 0.1, col_, h * 0.06)

def tilt_motif(c, W, H, t, S, cx, cy, s):
    sun_disc(c, cx - 330 * s, cy - 40 * s, 70 * s, t)
    tearth(c, cx + 60 * s, cy, 190 * s, 23.4, 20 + 5 * t)

def trench_motif(c, W, H, t, S, cx, cy, s):
    R = int(220 * s)
    geo.globe(c, cx, cy, R, 142, tilt=8)
    x, y, v = geo.globe_xy(142.4, 11.35, cx, cy, R, 142, tilt=8)
    for k in range(2):
        q = (t * 0.7 + k / 2) % 1
        circle(c, x, y, 12 + 40 * q, LAVA2, 1 - q, stroke=4)
    circle(c, x, y, 12, LAVA2)

def ex10_end(c, W, H, t, S):
    look = S.opts.get("look", "tilt")
    if look == "tilt":
        bgf, motif, acc = bg_tilt, tilt_motif, SUNG
    elif look == "roman":
        bgf, motif, acc = bg_roman, quasimoon_motif, MAG
    elif look == "trench":
        bgf, motif, acc = (lambda c, W, H, t, S=None: bg_trench(c, W, H, t)), trench_motif, SEAG
    else:
        bgf, motif, acc = bg_sea, tail_motif, SAND
    kit.end_short(c, W, H, t, S, bgf, motif, dict(accent=acc))

SCENES = {k: v for k, v in globals().items() if k.startswith("ex10_") and callable(v)}
