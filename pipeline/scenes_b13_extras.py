"""Batch 13 extra standalone Shorts: ex13_solar, ex13_memory, ex13_wood, ex13_ocean, ex13_end.

Four separate looks:
  * solar  : near-black space with a turquoise/orange particle Sun (a nod to polarised-light colours; drawn, not PUNCH data).
  * memory : mustard, plum and cream scrapbook with instant photos.
  * wood   : pale birch and forest green; tubes, planks, a tree that grows windows.
  * ocean  : chart blues and coral; real NOAA ETOPO relief (20 arc-minutes) flooded to a chosen level.
Shorts only: content 0.215H..0.585H, captions 0.635H, badge 0.14H, hook 0.2H, CTA 0.75H. Pixel coordinates of 1080x1920.
The relief grid is fetched once from GitHub (matplotlib/basemap, NOAA ETOPO5-derived, public domain) into /home/claude/data/etopo20.npz.
"""
import math, os, random
from functools import lru_cache
import numpy as np, cv2, skia
from common2 import *
import geo
import scenes_b3_kit as kit
import scenes_b13_galaxy as G
from scenes_b10_extras import cached
from scenes_b12_extras import TX, CH, ROUGH, pop, LT, grad

INK = "#0b1030"; W0, H0 = 1080, 1920
def glow(c, x, y, r, colr, a):
    if a > 0.003 and r > 1: c.drawCircle(x, y, r, paint(shader=rad(x, y, r, [(0, colr, a), (0.4, colr, a * .4), (1, colr, 0)])))
def img(arr): return skia.Image.fromarray(arr, skia.kRGBA_8888_ColorType, skia.kUnpremul_AlphaType)
def put(c, im, x, y, w, h, a=1.0):
    p = skia.Paint(); p.setAlphaf(clamp(a)); c.drawImageRect(im, skia.Rect.MakeXYWH(x, y, w, h), skia.SamplingOptions(skia.FilterMode.kLinear), p)
def quad(p0, p1, p2, q): return tuple((1 - q) ** 2 * a + 2 * q * (1 - q) * b + q * q * d for a, b, d in zip(p0, p1, p2))

# ================================================================= SOLAR WIND
TQ, OR = np.array([.18, .92, .88], np.float32), np.array([1.0, .52, .16], np.float32)
@lru_cache(maxsize=2)
def _wind(n):
    g = np.random.RandomState(5); k = 34; lob = g.rand(k) * 6.283; tq = g.rand(k) < .5; wd = .02 + .05 * g.rand(k) ** 2; lw = .35 + g.rand(k)
    j = g.choice(k, n, p=lw / lw.sum()); th = lob[j] + g.randn(n) * wd[j]; free = g.rand(n) < .16; th[free] = g.rand(free.sum()) * 6.283
    rgb = np.where(tq[j][:, None], TQ, OR).astype(np.float32); return th, g.rand(n), .75 + .5 * g.rand(n), rgb, (.35 + g.rand(n) ** 3).astype(np.float32)
def sunwind(c, W, H, t, x, y, r, far, a=1.0, n=22000, sp=.16, curl=.35, gain=1.0, extra=()):
    th, ph, v, rgb, w = _wind(n); q = (ph + t * sp * v) % 1; R = r * .95 + q ** 1.15 * far; an = th - curl * R / far + .02 * np.sin(t + th * 5)
    G.glowpts(c, W, H, [(x + np.cos(an) * R, y + np.sin(an) * R, rgb, w * (1 - q) ** .7 * np.clip(q * 14, 0, 1))] + list(extra), gain=gain, a=a, bloom=.8)
    if r > 3: sundisc(c, x, y, r, t, a)
def sundisc(c, x, y, r, t, a=1.0):
    glow(c, x, y, r * 2.4, "#ffb347", .55 * a)
    c.drawCircle(x, y, r, paint(shader=rad(x - r * .3, y - r * .3, r * 1.5, [(0, "#fffbe6", 1), (.45, "#ffd75a", 1), (1, "#ff8a1f", 1)]), a=a))
def space(c, W, H, t): G.ink(c, W, H, t, 77, .55, "#04050d", "#0a1230", 4)
def earthy(c, x, y, R, t, tilt=18): geo.globe(c, x, y, R, rot=int(20 + t * 9) , tilt=tilt, light=(-.85, .25, .45), glow=1)
def limb(c, W, H, t):
    """the Sun's edge along the bottom of the frame"""
    y = 1.02 * H + 1300; glow(c, W / 2, y, 1700, "#ff9a2e", .5); circle(c, W / 2, y, 1500, "#ffb52e"); circle(c, W / 2, y + 26, 1500, "#ffd35c")
    for k, (f, wd, hh) in enumerate(((-.19, 70, 150), (-.02, 46, 90), (.16, 95, 210))):
        q = .5 + .5 * math.sin(t * .8 + k * 2.1); an = -math.pi / 2 + f; x0, y0 = W / 2 + math.cos(an) * 1498, y + math.sin(an) * 1498; h = hh * (.8 + .4 * q)
        for lw, al, colr in ((34, .25, "#ff7a2a"), (14, .9, "#ffb547")): pp = skia.Path(); pp.moveTo(x0 - wd, y0 + 14); pp.cubicTo(x0 - wd * 1.5, y0 - h, x0 + wd * 1.1, y0 - h * 1.25, x0 + wd, y0 + 14); c.drawPath(pp, paint(colr, al, stroke=lw, blur=8 if lw > 20 else 0))
def satellite(c, x, y, s, rot=0, a=1.0):
    with Layer(c, a):
        c.save(); c.translate(x, y); c.rotate(rot); rect(c, -1.5 * s, -.3 * s, 1.0 * s, .6 * s, "#3b6fd6"); rect(c, .5 * s, -.3 * s, 1.0 * s, .6 * s, "#3b6fd6")
        for k in range(1, 4):
            for q in (-1.5, .5): line(c, (q + k * .25) * s, -.3 * s, (q + k * .25) * s, .3 * s, "#a9c6ff", 3, .7)
        rrect(c, -.45 * s, -.45 * s, .9 * s, .9 * s, .12 * s, "#e9e4d6"); circle(c, 0, 0, .25 * s, INK); circle(c, -.07 * s, -.07 * s, .08 * s, "#7fe6df"); c.restore()
@lru_cache(maxsize=1)
def _bow(): g = np.random.RandomState(3); n = 9000; return g.rand(n), g.rand(n) * 2 - 1, .6 + .7 * g.rand(n), (.3 + g.rand(n) ** 3).astype(np.float32), np.where(g.rand(n)[:, None] < .5, TQ, OR).astype(np.float32)
def ex13_solar(c, W, H, t, S):
    m = S.opts["mode"]; L = LT(S); space(c, W, H, t)
    if m not in ("urchin", "hook", "earth"): limb(c, W, H, t)
    if m == "hook":
        q = ease(pop(t, .25, 1.0)); sunwind(c, W, H, t + 3, 540, 800, 120, lerp(60, 1250, q), gain=1.15)
    elif m == "earth":
        ph, y0, v, w, rgb = _bow(); q = (ph + t * .45 * v) % 1; X = q * 1500 - 220; ex, ey, R = 620, 790, 150; Y = 960 + y0 * 1080
        dx = X - (ex - 330); d = Y - ey; push = np.sqrt(np.clip(dx, 0, None)) * 15 * np.exp(-(np.abs(d) / 420)); Y2 = Y + np.where(d >= 0, 1, -1) * np.minimum(push, 330)
        G.glowpts(c, W, H, [(X.astype(np.float32), Y2.astype(np.float32), rgb, w * 2.2)], gain=1.5, bloom=.7)
        for k in range(46):
            f = (math.sin(k * 78.233) * 43758.5) % 1; qq = (f + t * (.42 + .3 * f)) % 1; xx = qq * 1500 - 200; yy = 60 + (k * 41.3) % 1820; d_ = yy - ey; yy += (1 if d_ >= 0 else -1) * min(330, math.sqrt(max(0, xx - (ex - 330))) * 15 * math.exp(-abs(d_) / 420)); line(c, xx - 80, yy, xx, yy, ("#2ee8dd", "#ff9a3c")[k % 2], 5, .55)
        p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(ex - 330, ey - 330, ex + 560, ey + 330), 95, 170); c.drawPath(p, paint("#8fd8ff", .45 + .12 * math.sin(t * 3), stroke=10)); glow(c, ex, ey, 330, "#3b8dff", .3)
        earthy(c, ex, ey, R, t); TX(c, "> 1.5 MILLION KM/H", 540, 455, 82, ACCENT, pop(t, L(.62)), st="#04050d"); CH(c, "ELECTRIC PARTICLES, NOT AIR", 540, 1085, pop(t, L(.3)), 40, dot="#2ee8dd")
    elif m == "faint":
        p1 = pop(t, .05, .5); n = 1000
        for k in range(n):
            i, j = k % 40, k // 40; q = clamp(p1 * 2 - (i + j) / 65); circle(c, 75 + i * 23.8, 500 + j * 16.6, 7.2 * q, ("#cfe0ff", "#ffffff", "#ffe9c4")[k % 3], .95 * q)
        TX(c, "THE MILKY WAY", 540, 445, 62, "#ffffff", p1, st="#04050d"); p2 = pop(t, L(.5)); TX(c, "THE SOLAR WIND", 400, 1010, 62, "#7ff0e6", p2, 640, st="#04050d"); circle(c, 830, 1010, 7.2, "#2ee8dd", p2)
        if p2 > 0: circle(c, 830, 1010, 46 + 8 * math.sin(t * 5), "#2ee8dd", .9 * p2, stroke=6)
        CH(c, "ABOUT 1,000× FAINTER", 540, 1105, pop(t, L(.68)), 38, dot=ACCENT)
    elif m == "punch":
        ex, ey = 540, 760; q = ease(pop(t, L(.62), .7)); earthy(c, ex, ey, 108, t)
        c.drawOval(skia.Rect.MakeLTRB(ex - 330, ey - 260, ex + 330, ey + 260), paint("#a9c6ff", .35, stroke=4, dash=([18, 14], 0)))
        for k in range(4):
            p = pop(t, L(.42) + .13 * k, .35); an = math.radians(45 + 90 * k + t * 10); x, y = ex + math.cos(an) * 330, ey + math.sin(an) * 260; dx, dy = math.cos(an), math.sin(an); wd = 150
            c.drawPath(poly([(x, y), (x + dx * 520 - dy * wd * 1.6, y + dy * 520 + dx * wd * 1.6), (x + dx * 520 + dy * wd * 1.6, y + dy * 520 - dx * wd * 1.6)]), paint(shader=rad(x, y, 520, [(0, ("#2ee8dd", "#ff9a3c")[k % 2], .5), (1, "#ffffff", 0)]), a=p * (.5 + .5 * q)))
            if p > 0: satellite(c, x, y, 62 * eback(p), math.degrees(an) + 90)
        CH(c, "NASA'S PUNCH MISSION", 540, 425, pop(t, L(.12)), 44, dot="#ff9a3c"); CH(c, "4 SATELLITES = 1 CAMERA", 540, 1105, pop(t, L(.74)), 42, dot="#2ee8dd")
    elif m == "urchin":
        z = 1 + .12 * ease(t / S.dur); sunwind(c, W, H, t + 6, 540, 780, 95 * z, 1150 * z, gain=1.3, n=30000, curl=.22); th, _, _, rgb, _ = _wind(22000); q = ease(pop(t, L(.32), .8))
        for k in range(26):
            an = k * 6.283 / 26 + .06 * math.sin(t * .7 + k); L2 = (330 + 110 * ((k * 7) % 5) / 4) * q; colr = ("#2ee8dd", "#ff9a3c")[k % 2]
            if L2 > 5: x, y = 540 + math.cos(an) * 92 * z, 780 + math.sin(an) * 92 * z; nx, ny = -math.sin(an) * 11, math.cos(an) * 11; c.drawPath(poly([(x + nx, y + ny), (540 + math.cos(an) * L2, 780 + math.sin(an) * L2), (x - nx, y - ny)]), paint(colr, .55))
        CH(c, "ILLUSTRATION, NOT PUNCH DATA", 540, 1118, pop(t, .3), 34)
    elif m == "storm":
        sx, sy = 90, 560; sunwind(c, W, H, t, sx, sy, 130, 1000, gain=.85); q = ease(prog(t, L(.12), max(.5, L(.66) - L(.12)))); ex, ey = 850, 940
        if q > 0:
            x, y = lerp(sx + 100, ex - 130, q), lerp(sy + 40, ey - 60, q); s = lerp(50, 300, q); g = np.arange(5200); an = g * .0052 + t * .8; rr = s * (.16 + .84 * (g / 5200) ** .7); jit = np.sin(g * 12.9898) * 43758.5; jit = (jit - np.floor(jit) - .5) * s * .17
            G.glowpts(c, W, H, [(x + np.cos(an) * (rr + jit), y + np.sin(an) * (rr + jit) * .8, np.where((g // 900 % 2)[:, None] == 0, OR, np.array([1, .3, .35], np.float32)).astype(np.float32), .9)], gain=1.3)
        geo.globe(c, ex, ey, 120, rot=30, tilt=32, light=(-.85, .25, .45)); p = pop(t, L(.76), .6)
        if p > 0:
            c.save(); c.clipRect(skia.Rect.MakeXYWH(ex - 200, ey - 260, 400, 260))
            for k in range(20):
                a_ = math.pi + math.pi * k / 19; h = 40 + 22 * math.sin(t * 4 + k * 1.3); x, y = ex + math.cos(a_) * 62, ey - 88 + math.sin(a_) * 20 ; line(c, x, y, x, y - h, ("#5cf2a5", "#8affc8", "#b58cff")[k % 3], 9, .75 * p, blur=3)
            c.restore()
        CH(c, "SOLAR STORM", 640, 440, pop(t, L(.3)), 46, dot="#ff5a4c"); CH(c, "AURORA", 850, 1105, pop(t, L(.8)), 42, dot="#5cf2a5")
    elif m == "days":
        y = 760; q = ease(prog(t, L(.1), max(.5, L(.62) - L(.1)))); line(c, 170, y, 930, y, "#ffffff", 6, .25, dash=([6, 22], 0)); sunwind(c, W, H, t, 110, y, 105, 620, gain=.8); earthy(c, 940, y, 76, t); x = lerp(220, 860, q)
        g = np.arange(1600); f = np.sin(g * 78.233) * 43758.5; f -= np.floor(f); f2 = np.sin(g * 12.99) * 43758.5; f2 -= np.floor(f2); G.glowpts(c, W, H, [(x - f ** 2 * 260, y + (f2 - .5) * 46 * (1 - f), np.where((g % 2)[:, None] == 0, TQ, OR).astype(np.float32), .9)], gain=1.4)
        for k in range(1, 5):
            p = pop(t, L(.1) + (L(.62) - L(.1)) * (k / 4) * .9, .3); xx = lerp(220, 860, k / 4)
            if p > 0: circle(c, xx - 40, y + 150, 44 * eback(p), INK); circle(c, xx - 40, y + 150, 44 * eback(p), "#2ee8dd", stroke=6); TX(c, str(k), xx - 40, y + 150, 54, "#ffffff", p, st=INK)
        TX(c, "≈ 4 DAYS", 540, 500, 130, ACCENT, pop(t, L(.4)), st="#04050d"); ROUGH(c, 540, 1050, pop(t, L(.05)))

# ================================================================= MEMORY
MUST, PLUM, CREAM, ROSE, TEA = "#f0b63c", "#4a2145", "#fff4df", "#e8604c", "#2b8c86"
def mbg(c, W, H, t, k=0):
    def f(cc, w, h):
        grad(cc, w, h, [(0, "#f6c65a", ), (.62, "#e79b3c"), (1, "#c9672f")] if k == 0 else [(0, "#6b3160"), (.62, "#4a2145"), (1, "#2c1230")]); rng = random.Random(4)
        for _ in range(420): circle(cc, rng.random() * w, rng.random() * h, rng.uniform(1, 3), "#ffffff" if rng.random() < .5 else "#000000", .06)
        for j in range(9): rect(cc, 0, j * h / 9, w, 3, "#ffffff", .05)
    c.drawImage(cached(W, H, f"ex13m{k}", f), 0, 0)
def pic(c, k, w, h):
    """tiny scenes for the instant photos, drawn in 0,0..w,h"""
    k %= 8; u = w / 100
    if k == 0: rect(c, 0, 0, w, h, "#8fd3f0"); rect(c, 0, .6 * h, w, h, "#f3d58a"); rect(c, 0, .45 * h, w, .18 * h, "#2b8cc4"); circle(c, 76 * u, 22 * u, 12 * u, "#fff3b0"); line(c, 30 * u, .8 * h, 34 * u, .4 * h, "#8a5a3c", 3 * u); c.drawPath(poly([(12 * u, .46 * h), (34 * u, .28 * h), (56 * u, .46 * h)]), paint(ROSE))
    elif k == 1: rect(c, 0, 0, w, h, "#f6c9d4"); rrect(c, 22 * u, 45 * u, 56 * u, 34 * u, 5 * u, "#ffffff"); rect(c, 22 * u, 58 * u, 56 * u, 7 * u, ROSE); [(line(c, (32 + 18 * j) * u, 45 * u, (32 + 18 * j) * u, 30 * u, TEA, 4 * u), circle(c, (32 + 18 * j) * u, 25 * u, 4 * u, "#ffcf4a")) for j in range(3)]
    elif k == 2: rect(c, 0, 0, w, h, "#cfe6c4"); face(c, 50 * u, 52 * u, 30 * u)
    elif k == 3: rect(c, 0, 0, w, h, "#bfe3ee"); rect(c, 0, .72 * h, w, h, "#6fae5c"); tree2(c, 50 * u, .86 * h, 74 * u)
    elif k == 4: rect(c, 0, 0, w, h, "#e9dcf4"); circle(c, 50 * u, 56 * u, 25 * u, "#6a5a6e"); c.drawPath(poly([(28 * u, 46 * u), (30 * u, 18 * u), (48 * u, 34 * u)]), paint("#6a5a6e")); c.drawPath(poly([(72 * u, 46 * u), (70 * u, 18 * u), (52 * u, 34 * u)]), paint("#6a5a6e")); [circle(c, x * u, 54 * u, 4.5 * u, "#ffe27a") for x in (41, 59)]
    elif k == 5: rect(c, 0, 0, w, h, "#7c93b8"); [line(c, (12 + j * 13) * u, 8 * u, (6 + j * 13) * u, 30 * u, "#dbe8ff", 2.4 * u) for j in range(7)]; p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(20 * u, 34 * u, 80 * u, 94 * u), 180, 180); p.close(); c.drawPath(p, paint(ROSE)); line(c, 50 * u, 62 * u, 50 * u, 90 * u, INK, 3 * u)
    elif k == 6: rect(c, 0, 0, w, h, "#ffe2a8"); c.drawPath(poly([(18 * u, 26 * u), (82 * u, 26 * u), (50 * u, 90 * u)]), paint("#f2a93b")); [circle(c, x * u, y * u, 6 * u, ROSE) for x, y in ((38, 38), (60, 40), (50, 58))]
    else: rect(c, 0, 0, w, h, "#24365e"); [circle(c, (17 * j * j % 97) * u, (31 * j % 60) * u, 1.6 * u, "#ffffff") for j in range(14)]; circle(c, 70 * u, 28 * u, 13 * u, "#fff1c4"); hills(c, w, .78 * h, 8 * u, "#13203e", 4, H=h)
def face(c, x, y, r, skin="#8a5a3c", hair="#22141c", mouth=1, eyes=1.0):
    circle(c, x, y - .22 * r, 1.1 * r, hair); oval(c, x, y, .88 * r, r, skin)
    for s in ((-1, 1) if eyes > .3 else ()): circle(c, x + s * .34 * r, y - .08 * r, .11 * r * max(.15, eyes), "#1a0e14")
    p = skia.Path(); p.moveTo(x - .34 * r, y + .4 * r); p.quadTo(x, y + (.4 + .32 * mouth) * r, x + .34 * r, y + .4 * r); c.drawPath(p, paint("#1a0e14", 1, stroke=.09 * r))
def _photo(k):
    def f(c, W, H): rrect(c, 6, 10, W - 10, H - 12, 8, "#000000", .28, blur=5); rrect(c, 4, 4, W - 12, H - 14, 8, CREAM); c.save(); c.translate(22, 22); c.clipRect(skia.Rect.MakeWH(W - 48, W - 48)); pic(c, k, W - 48, W - 48); c.restore()
    return f
def photo(c, k, x, y, w, rot=0.0, a=1.0):
    if a <= .004: return
    im = cached(340, 400, f"ex13ph{k % 8}", _photo(k)); p = skia.Paint(); p.setAlphaf(clamp(a)); s = w / 340; c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.drawImage(im, -170, -200, skia.SamplingOptions(skia.FilterMode.kLinear), p); c.restore()
def desk(c, W, H, t, k=0):
    rng = random.Random(9 + k); rect(c, 0, .705 * H, W, H, "#2c1230" if k else "#5a2a4e"); rect(c, 0, .705 * H, W, 10, "#ffffff", .16)
    for j in range(9): photo(c, j * 3 + k, 90 + (j % 5) * 225 + rng.uniform(-30, 30), .80 * H + (j // 5) * 230 + rng.uniform(-20, 20), 210, rng.uniform(-25, 25) + 1.5 * math.sin(t + j), .92)
def headshape(c, x, y, s, colr, a=1.0):
    p = skia.Path(); p.moveTo(x - .28 * s, y + 1.0 * s); p.lineTo(x - .30 * s, y + .62 * s); p.cubicTo(x - .85 * s, y + .35 * s, x - .85 * s, y - .85 * s, x + .05 * s, y - .88 * s); p.cubicTo(x + .62 * s, y - .88 * s, x + .74 * s, y - .42 * s, x + .70 * s, y - .12 * s); p.lineTo(x + .86 * s, y + .16 * s); p.lineTo(x + .70 * s, y + .24 * s); p.lineTo(x + .70 * s, y + .50 * s); p.quadTo(x + .68 * s, y + .66 * s, x + .34 * s, y + .62 * s); p.lineTo(x + .36 * s, y + 1.0 * s); p.close(); c.drawPath(p, paint(colr, a))
def brainy(c, x, y, s, t):
    for dx, dy, r in ((-.35, -.2, .3), (-.1, -.42, .32), (.22, -.38, .3), (.4, -.12, .24), (.05, -.08, .34), (-.3, .1, .22)): circle(c, x + dx * s, y + dy * s, r * s, "#f2a5a0")
    for k in range(6): p = skia.Path(); yy = y - .5 * s + k * .12 * s; p.moveTo(x - .45 * s, yy + .1 * s); p.cubicTo(x - .2 * s, yy - .12 * s, x + .1 * s, yy + .16 * s, x + .45 * s, yy); c.drawPath(p, paint("#c96b72", .8, stroke=.03 * s))
def ex13_memory(c, W, H, t, S):
    m = S.opts["mode"]; L = LT(S); dk = m in ("tired", "gate", "cells"); mbg(c, W, H, t, int(dk))
    if m != "hook": desk(c, W, H, t, int(dk))
    if m == "hook":
        n = 40
        for k in range(n):
            p = pop(t, -.9 + .05 * k, .35); i, j = k % 5, k // 5; x, y = 110 + i * 215 + (j % 2) * 20, 560 + j * 200
            if p > 0: photo(c, k * 5 + j, x, y - 90 * (1 - eout(p)), 235, ((k * 37) % 21 - 10) + 2 * math.sin(t * 2 + k), p)
        rect(c, 0, 300, W, 170, "#4a2145", .0); CH(c, "EVERY SINGLE DAY", 540, 1105, pop(t, L(.62)), 48, bg=PLUM, dot=MUST)
    elif m == "date":
        q = pop(t, .05, .4); w, h = 620, 500; x, y = 230, 420 + 40 * (1 - q); rrect(c, x + 10, y + 14, w, h, 26, "#000000", .25, blur=10); rrect(c, x, y, w, h, 26, CREAM); rrect(c, x, y, w, 120, 26, ROSE); rect(c, x, y + 70, w, 50, ROSE)
        for k in (0, 1): rrect(c, x + 150 + k * 290, y - 26, 26, 66, 13, PLUM)
        TX(c, "MARCH 2006", 540, y + 62, 66, "#ffffff", 1, st="#a8372a"); fl = pop(t, L(.52), .35); TX(c, "14", 540, y + 246, 200, PLUM, 1, st=CREAM)
        if fl > 0: c.save(); c.translate(540, y + 420); c.scale(1, eback(fl)); rrect(c, -230, -44, 460, 88, 20, TEA); text(c, "A TUESDAY", 0, 0, 62, "#ffffff", 1, w=900); c.restore()
        for k, (kk, xx) in enumerate(((5, 210), (6, 540), (4, 870))): p = pop(t, L(.68) + .16 * k, .4); photo(c, kk, xx, 1045 + 60 * (1 - p), 200, (-7, 3, 8)[k], p)
        CH(c, "EXAMPLE", 960, 440, q, 30, bg=PLUM)
    elif m == "tired":
        for k in range(16):
            an = k * 6.283 / 16 + t * (1.0 if k % 2 else .8); r = 360 + 60 * (k % 2); x, y = 540 + math.cos(an) * r * 1.15, 790 + math.sin(an) * r * .82; photo(c, k * 3, x, y, 170, 20 * math.sin(an * 2 + t), .95)
        blink = 1 - .85 * ease(pop(t, L(.5), .4)); face(c, 540, 800, 165, mouth=lerp(1, -.7, ease(pop(t, L(.45), .4))), eyes=blink)
        for k in (-1, 1): p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(540 + k * 56 - 30, 795, 540 + k * 56 + 30, 835), 20, 140); c.drawPath(p, paint("#4a2a1c", ease(pop(t, L(.6))), stroke=9))
        for k, s in enumerate(("NON-STOP", "UNCONTROLLABLE", "EXHAUSTING")):
            p = pop(t, L((.55, .72, .88)[k]), .25)
            if p > 0: c.save(); c.translate(540, (505, 985, 1090)[k]); c.rotate((-4, 2, -2)[k]); z = lerp(1.5, 1, eout(p)); c.scale(z, z); wd = tw(s, 74, 900) + 70; rrect(c, -wd / 2, -50, wd, 100, 18, "#ffcf4a", p); rrect(c, -wd / 2, -50, wd, 100, 18, PLUM, p, stroke=6); text(c, s, 0, 0, 74, PLUM, p, w=900); c.restore()
    elif m == "false":
        CH(c, "WORDS THEY NEVER SAW, BUT “REMEMBERED”", 540, 430, pop(t, .15), 36, bg=PLUM); base = 1010
        for k, (v, a_, b, colr) in enumerate(((.703, "SUPER MEMORY", "20 PEOPLE", TEA), (.708, "EVERYONE ELSE", "38 PEOPLE", ROSE))):
            p = eout(pop(t, L(.35 + .12 * k), .7)); x = 300 + 480 * k; h = 560 * v * p; rrect(c, x - 120, base - 420, 240, 420, 22, PLUM, .18); rrect(c, x - 120, base - h, 240, h + .1, 22, colr)
            if p > .02: TX(c, f"{round(v * 100 * p)}%", x, base - h - 50 if h < 330 else base - h + 62, 92, "#ffffff", 1, st=PLUM)
            TX(c, a_, x, base + 44, 48, "#ffffff", 1, 460, st=PLUM); TX(c, b, x, base + 96, 38, CREAM, 1, 400, st=PLUM)
        CH(c, "ONE STUDY · PNAS, 2013", 540, 505, pop(t, L(.6)), 34, bg=INK, dot=MUST)
    elif m == "gate":
        headshape(c, 560, 790, 390, "#8d5a86"); brainy(c, 520, 740, 330, t); g = pop(t, L(.4)); ax, ay = 590, 800
        if g > 0: glow(c, ax, ay, 130 + 20 * math.sin(t * 6), "#fff07a", .9 * g); oval(c, ax, ay, 46 * eback(g), 32 * eback(g), "#ffcf4a"); CH(c, "AMYGDALA", 800, 905, g, 40, bg=INK, dot="#ffcf4a")
        for k in range(7):
            q = (t * .33 + k / 7) % 1; keep = k % 3 == 0; x0, y0 = -90, 560 + (k * 131) % 380
            if q < .5: r = q / .5; photo(c, k * 3 + 2, lerp(x0, ax - 60, ease(r)), lerp(y0, ay, ease(r)), lerp(230, 70, r), 14 * math.sin(k + t), 1)
            elif keep: r = (q - .5) / .5; photo(c, k * 3 + 2, lerp(ax, 480, r), lerp(ay, 640, r), lerp(70, 150, ease(min(1, r * 2))), 6, 1 - ein(r)); circle(c, lerp(ax, 480, r), lerp(ay, 640, r), 105, "#fff07a", (1 - r) * .8, stroke=7)
            else: r = (q - .5) / .5; photo(c, k * 3 + 2, lerp(ax, 420, r), lerp(ay, 1230, ein(r)), 70, 70 * r, 1 - r)
        CH(c, "SIMPLIFIED", 540, 1118, pop(t, .2), 34, bg=INK)
    elif m == "cells":
        for k, (kk, y, rate, a_) in enumerate(((2, 565, 1, "LIKELY TO STICK"), (3, 905, 0, "LIKELY TO FADE"))):
            p = pop(t, .1 if k == 0 else L(.2), .4); fd = 1 - .6 * ease(pop(t, L(.8), .6)) * k; photo(c, kk, 180 + 0 * k, y, 250, -5 + 9 * k, p * fd); x0 = 350; rrect(c, x0, y - 110, 670, 220, 24, "#1c0d22", .9 * p)
            if p > 0:
                pts = []; rng = random.Random(3)
                for i in range(168):
                    xx = i / 167; ph = (i - int(t * 60)) ; h_ = (math.sin(ph * 12.9898) * 43758.5) % 1; on = (h_ > (.55 if rate else .955)); pts.append((x0 + 20 + xx * 630, y + 20 - (95 * (.7 + .3 * h_) if on else 5 * h_)))
                c.save(); c.clipRect(skia.Rect.MakeXYWH(x0, y - 110, 670 * p, 220)); c.drawPath(poly(pts, False), paint("#ffcf4a" if rate else "#a98cb0", 1, stroke=5)); c.restore()
            CH(c, a_, 685, y + 148, pop(t, L(.82)), 38, bg=TEA if k == 0 else "#7a4a72", dot="#ffffff")
        CH(c, "ONE “FACE” CELL · SKETCH", 540, 420, pop(t, .1), 36, bg=INK)
    elif m == "picky":
        cx = (285, 795)
        for k, (s, colr) in enumerate((("KEEP", TEA), ("LET GO", ROSE))):
            x = cx[k]; rrect(c, x - 200, 860, 400, 220, 22, colr); rrect(c, x - 220, 830, 440, 56, 18, mix(colr, "#ffffff", .25)); TX(c, s, x, 985, 88, "#ffffff", 1, 380, st=PLUM)
        for k in range(9):
            q = (t * .42 + k / 9) % 1; tgt = cx[0] if k % 4 == 0 else cx[1]; x, y = quad((540, 380), (540 + (tgt - 540) * .8, 420), (tgt, 830), ease(q)); c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 300, W, 842)); photo(c, k * 3 + 1, x, y, lerp(210, 150, q), 24 * math.sin(k * 2 + t * 2), min(1, q * 6)); c.restore()

# ================================================================= WOOD
BIR, PINE, LEAF, OAK, PALE = "#f3eee2", "#1f4a3c", "#5c9a66", "#b9824e", "#fbf8ef"
def wbg(c, W, H, t, floor=True):
    def f(cc, w, h):
        grad(cc, w, h, [(0, "#dfeee6"), (.45, "#f3eee2"), (.7, "#e4ead9"), (1, "#c5d6bd")]); rng = random.Random(6)
        for k in range(9):
            x = 40 + k * 128 + rng.uniform(-25, 25); ww = rng.uniform(26, 48); rect(cc, x, 0, ww, .72 * h, "#ffffff", .55)
            for j in range(16): line(cc, x + rng.uniform(0, 8), rng.random() * .7 * h, x + rng.uniform(12, ww), 0 + rng.random() * 0 + (j * 82 + rng.uniform(0, 30)), "#8d9a8e", 0 + 5, .0)
            for j in range(13): y = j * 105 + rng.uniform(0, 60); line(cc, x + 2, y, x + rng.uniform(10, ww * .7), y + 3, "#6c776e", 5, .28)
        hills(cc, w, .70 * h, 30, "#7fae7c", 2, H=h); hills(cc, w, .76 * h, 26, "#4f8a62", 3, H=h); hills(cc, w, .85 * h, 20, "#2f6a50", 5, H=h); hills(cc, w, .93 * h, 16, PINE, 7, H=h)
        for k in range(26): conifer(cc, rng.uniform(0, w), rng.uniform(.80, 1.0) * h, rng.uniform(60, 130), rng.choice(["#2c5e49", "#3b7557", "#24503f"]))
    c.drawImage(cached(W, H, "ex13w", f), 0, 0)
def window(c, x, y, w, h, a=1.0, rot=0.0):
    if a <= 0: return
    with Layer(c, a): c.save(); c.translate(x, y); c.rotate(rot); rrect(c, -w / 2, -h / 2, w, h, 10, "#8a5a34"); rect(c, -w / 2 + 12, -h / 2 + 12, w - 24, h - 24, "#bfe6f2"); c.drawPath(poly([(-w / 2 + 12, h / 2 - 12), (-w / 2 + 12, 0), (0, -h / 2 + 12), (w / 4, -h / 2 + 12)]), paint("#ffffff", .5)); line(c, 0, -h / 2, 0, h / 2, "#8a5a34", 9); line(c, -w / 2, 0, w / 2, 0, "#8a5a34", 9); c.restore()
def scenery(c, x, y, w, h):
    """what sits behind the plank: a bright cabin scene that shows through once the wood is clear"""
    c.save(); c.clipRect(skia.Rect.MakeXYWH(x, y, w, h)); rect(c, x, y, w, h, "#7cc7e8"); circle(c, x + .8 * w, y + .25 * h, .1 * w, "#ffe27a"); hills(c, 1080, y + .75 * h, 30, "#4f9a5c", 8, H=y + h); house(c, x + .34 * w, y + .86 * h, .34 * h, "#ffffff", "#d8503f"); conifer(c, x + .62 * w, y + .9 * h, .55 * h, PINE); conifer(c, x + .74 * w, y + .92 * h, .4 * h, "#2f6a50"); c.restore()
def plank(c, x, y, w, h, white, clear, t=0.0):
    """brown wood -> white -> see-through"""
    base = mix(OAK, "#fffdf6", white); al = 1 - .86 * clear; rrect(c, x + 8, y + 12, w, h, 14, "#000000", .18 * al, blur=8); rrect(c, x, y, w, h, 14, base, al)
    for k in range(9):
        yy = y + (k + .6) * h / 9.4; p = skia.Path(); p.moveTo(x + 14, yy); p.cubicTo(x + .3 * w, yy - 16 * math.sin(k), x + .6 * w, yy + 14 * math.cos(k * 2), x + w - 14, yy + 4); c.drawPath(p, paint(mix("#7a4c26", "#d8d2c2", white), .55 * (1 - clear) + .12, stroke=5))
    rrect(c, x, y, w, h, 14, mix("#6f4524", "#ffffff", max(white, clear)), .9, stroke=7)
    if clear > 0: c.drawPath(poly([(x + .1 * w, y + h - 6), (x + .3 * w, y + 6), (x + .4 * w, y + 6), (x + .2 * w, y + h - 6)]), paint("#ffffff", .4 * clear))
def _tubes(c, W, H):
    rect(c, 0, 0, W, H, "#5d3517"); r = 52
    for j in range(-1, int(H / 88) + 2):
        for i in range(-1, int(W / 100) + 2):
            x, y = i * 102 + (j % 2) * 51, j * 88; hx = [(x + math.cos(math.radians(60 * k + 30)) * r, y + math.sin(math.radians(60 * k + 30)) * r) for k in range(6)]; c.drawPath(poly(hx), paint("#e3bb85")); hx2 = [(x + (px - x) * .66, y + (py - y) * .66) for px, py in hx]; c.drawPath(poly(hx2), paint("#3a1f0c")); c.drawPath(poly(hx), paint("#a26a35", 1, stroke=5))
def cup(c, x, y, s):
    """clear box with fruit"""
    for k, (dx, dy) in enumerate(((-.5, -.25), (0, -.22), (.5, -.25), (-.25, -.6), (.25, -.6))): circle(c, x + dx * s, y + dy * s, .27 * s, "#e8443a"); leaf_icon(c, x + dx * s, y + (dy - .27) * s, .1 * s, LEAF)
    rrect(c, x - .9 * s, y - 1.0 * s, 1.8 * s, 1.05 * s, 16, "#bfe6f2", .22); rrect(c, x - .9 * s, y - 1.0 * s, 1.8 * s, 1.05 * s, 16, "#5aa9c4", .95, stroke=8); c.drawPath(poly([(x - .7 * s, y - .1 * s), (x - .35 * s, y - .9 * s), (x - .15 * s, y - .9 * s), (x - .5 * s, y - .1 * s)]), paint("#ffffff", .45))
def ex13_wood(c, W, H, t, S):
    m = S.opts["mode"]; L = LT(S); ST = PINE; wbg(c, W, H, t)
    if m == "hook":
        g = lerp(.55, 1, eout(pop(t, 0, .7))); x, y = 540, 1130; rect(c, x - 40, y - 520 * g, 80, 540 * g, "#7a4c2a"); spots = [(-300, -330, 170), (300, -350, 170), (-150, -560, 180), (165, -570, 180), (-350, -110, 140), (350, -130, 140), (0, -300, 150)]
        for dx, dy, r in spots: line(c, x, y - 220 * g, x + dx * g, y + dy * g, "#7a4c2a", 24)
        for k, (dx, dy, r) in enumerate(spots): circle(c, x + dx * g, y + dy * g, r * g, ("#4f8f5c", "#5c9a66", "#417d52")[k % 3])
        for k, (dx, dy, r) in enumerate(spots): p = pop(t, .1 + .16 * k, .45); s = eback(p) if p > 0 else 0; window(c, x + dx, y + dy + 6, 150 * s, 176 * s, min(1, p * 3), 5 * math.sin(t * 1.8 + k))
    elif m == "tubes":
        z = ease(pop(t, .0, 1.1)); c.save(); q = skia.Path(); R = lerp(120, 372, z); q.addCircle(540, 760, R); c.clipPath(q, doAntiAlias=True); s = lerp(.35, 1.15, z) + .02 * t; c.translate(540, 760); c.scale(s, s); im = cached(1000, 1000, "ex13tubes", _tubes); c.drawImage(im, -500, -500); g = pop(t, L(.5))
        if g > 0:
            for k in range(90): j, i = divmod(k, 10); xx, yy = i * 102 - 510 + (j % 2) * 51, j * 88 - 420 + 58; circle(c, xx, yy, 9 + 3 * math.sin(t * 5 + k), "#ff9a3c", .95 * g)
        c.restore(); circle(c, 540, 760, R, PALE, stroke=20); circle(c, 540, 760, R + 10, PINE, stroke=6); b = pop(t, L(.76))
        if b > 0:
            for k in (-1, 0, 1): line(c, 0, 640 + k * 90, lerp(0, 205, b), 690 + k * 70, "#ffd84a", 20, .95)
            xmark(c, 215, 760, 46, b, ROSE)
        CH(c, "TINY TUBES", 270, 1110, pop(t, L(.22)), 42, bg=PINE, dot="#e3bb85"); CH(c, "GLUE: LIGNIN", 790, 1110, g, 42, bg=PINE, dot="#ff9a3c")
    elif m == "wash":
        q = ease(prog(t, L(.25), max(.4, L(.9) - L(.25)))); rrect(c, 110, 560, 860, 470, 40, "#ffffff", .75); rrect(c, 130, 640, 820, 370, 30, mix("#bfe6ee", "#c9a06a", .55 * math.sin(math.pi * min(1, q * .8)))); plank(c, 230, 700, 620, 230, q, 0)
        rng = random.Random(2)
        for k in range(46): f = (rng.random() + t * .35) % 1; on = clamp(q * 5) * clamp((1.05 - q) * 5 + .15); circle(c, 200 + rng.random() * 680 + 20 * math.sin(t * 3 + k), 930 - f * 270, rng.uniform(6, 15), "#8a4f1f", .85 * on * (1 - f))
        for k in range(3): c.drawPath(poly([(130 + i * 41, 652 + 10 * math.sin(i * .9 + t * 3 + k)) for i in range(21)], False), paint("#ffffff", .6, stroke=5))
        rrect(c, 110, 560, 860, 470, 40, PINE, stroke=12); CH(c, "LIGNIN OUT", 240, 470, pop(t, L(.35)), 44, bg=PINE, dot="#8a4f1f"); CH(c, "NOW IT'S WHITE", 780, 470, pop(t, L(.72)), 44, bg=PINE, dot="#ffffff"); CH(c, "SKETCH", 540, 1090, 1, 30, bg=PINE)
    elif m == "dry":
        q = ease(prog(t, L(.38), max(.4, L(.62) - L(.38)))); cl = ease(prog(t, L(.62), .9)); x, y, w, h = 150, 460, 780, 560; scenery(c, x, y, w, h); rrect(c, x, y, w, h, 18, PINE, stroke=12); pw, ph = lerp(700, 590, q), lerp(470, 340, q); plank(c, 540 - pw / 2, 740 - ph / 2, pw, ph, 1, cl)
        if 0 < q and cl < .6:
            for sx, sy in ((-1, 0), (1, 0), (0, -1), (0, 1)): d = 60 * (1 - (t * 1.4) % 1); x1, y1 = 540 + sx * (pw / 2 + 14), 740 + sy * (ph / 2 + 14); arrow(c, x1 + sx * (40 + d) * .8, y1 + sy * (40 + d) * .8, x1, y1, ROSE, 14, min(1, q * 4) * (1 - cl))
        for k in range(5):
            f = (t * .5 + k / 5) % 1; dr = clamp(prog(t, L(.3), .4) * 1.0) * (1 - cl); p = skia.Path(); xx = 300 + k * 120; yy = 560 - f * 130; p.moveTo(xx, yy); p.cubicTo(xx - 24, yy - 24, xx + 24, yy - 44, xx, yy - 70); c.drawPath(p, paint("#7fb8c9", .9 * dr * (1 - f), stroke=8))
        CH(c, "SEE-THROUGH", 540, 1085, pop(t, L(.68)), 50, bg=PINE, dot="#7cc7e8")
    elif m == "strong":
        def strip(cc, amp, y):
            pts = [(170 + i * 18.5, y + amp * math.sin(i / 40 * math.pi)) for i in range(41)]; pth = poly(pts, False); cc.drawPath(pth, paint(PINE, .25, stroke=66)); cc.drawPath(pth, paint("#d6f1f5", .95, stroke=54)); cc.drawPath(poly([(px, py - 14) for px, py in pts], False), paint("#ffffff", .9, stroke=8))
        p = pop(t, L(.36), .5); sy = lerp(800, 560, ease(p)); strip(c, lerp(210, 100, ease(p)) * math.sin(t * 3.0), sy)
        for x, s in ((160, 1), (920, -1)): rrect(c, x - 45, sy - 48, 90, 96, 22, OAK); rrect(c, x - 45, sy - 48, 90, 96, 22, PINE, stroke=8)
        if p > 0:
            c.save(); c.translate(0, 40 * (1 - eout(p))); TX(c, "STRENGTH FOR ITS WEIGHT", 540, 755, 50, PINE, p, st=PALE)
            for k, (s, v, colr) in enumerate((("WOOD FILM", 1.0, "#7cc7e8"), ("ALUMINIUM", 1.0, "#a9b3bd"), ("NYLON", .3, "#e8b48c"))):
                g = eout(pop(t, L(.48 + .13 * k), .6)); y = 845 + k * 100; TX(c, s, 370, y, 48, PINE, p, 330, align="r", st=PALE); rrect(c, 400, y - 34, 560, 68, 20, PINE, .12 * p); rrect(c, 400, y - 34, max(1, 560 * v * g), 68, 20, colr, p)
            CH(c, "ROUGHLY, FROM THE TEAM'S COMPARISON", 540, 1128, p, 30, bg=PINE); c.restore()
    elif m == "picture":
        p1 = pop(t, .05, .45); p2 = pop(t, L(.62), .5); e = ease(p2); s0 = eback(p1); cup(c, 540, lerp(1060, 706, e), max(1, lerp(300, 118, e) * s0 * (1 + .015 * math.sin(t * 4))))
        if p2 > 0:
            with Layer(c, 1):
                y = 1110 + 60 * (1 - eout(p2)); rect(c, 180, y - 330 * eout(p2), 720, 330 * eout(p2), "#f8f3e6"); window(c, 350, y - 165, 210, 210, p2); window(c, 730, y - 165, 210, 210, p2); rect(c, 480, y - 220 * eout(p2), 110, 220 * eout(p2), OAK); rect(c, 140, y - 372, 800, 46, "#d8503f", p2)
        CH(c, "CLEAR BOX, NO OIL", 540, 445, pop(t, L(.3)), 44, bg=PINE, dot=ROSE); 
    elif m == "lab":
        rrect(c, 170, 470, 740, 560, 40, "#ffffff", .92); rrect(c, 170, 470, 740, 560, 40, PINE, stroke=10)
        for k in range(8): line(c, 170, 540 + k * 62, 910, 540 + k * 62, "#cfe0d8", 3); line(c, 240 + k * 88, 470, 240 + k * 88, 1030, "#cfe0d8", 3)
        b = 26 * math.sin(t * 2.2); p = skia.Path(); p.moveTo(400, 700); p.quadTo(540, 700 + b, 680, 700); p.lineTo(680, 900); p.quadTo(540, 900 + b, 400, 900); p.close(); c.drawPath(p, paint("#bfe6f2", .75)); c.drawPath(p, paint("#5aa9c4", 1, stroke=7)); line(c, 440, 880, 520, 720, "#ffffff", 16, .8)
        for s in (-1, 1): c.drawPath(poly([(540 + s * 8, 712), (540 + s * 46, 500), (540 + s * 26, 490)]), paint("#8b98a3"))
        CH(c, "THIN FILM", 540, 965, pop(t, L(.25)), 42, bg=PINE, dot="#7cc7e8"); q = pop(t, L(.35), .3)
        if q > 0: stamp(c, "LAB ONLY", 760, 610, q, 1, ROSE, 9, 80)
        CH(c, "NEXT: SIMPLER, GREENER, BIGGER", 540, 1095, pop(t, L(.68)), 38, bg=PINE, dot=LEAF)

# ================================================================= OCEAN
CORAL = "#ff7a59"
@lru_cache(maxsize=1)
def topo():
    p = "/home/claude/data/etopo20.npz"
    if not os.path.exists(p):
        import gzip, io, urllib.request; b = "https://raw.githubusercontent.com/matplotlib/basemap/v1.2.2rel/examples/"; A = [np.loadtxt(io.BytesIO(gzip.decompress(urllib.request.urlopen(b + f + ".gz", timeout=60).read()))) for f in ("etopo20data", "etopo20lats", "etopo20lons")]; np.savez_compressed(p, z=A[0].astype(np.float32), la=A[1], lo=A[2])
    z = np.load(p)["z"][::-1, :1080]  # north on top; columns 20.17E .. 379.8E
    return np.ascontiguousarray(np.roll(z, 600, axis=1))  # column 0 = 180W (380.2 - 360 = 20.17E sits at column 600)
@lru_cache(maxsize=40)
def relief(sea, lon0, lat0, lon1, lat1, w, h):
    z = topo(); xs = ((np.linspace(lon0, lon1, w) + 180) * 3 - .5).astype(np.float32); ys = ((90 - np.linspace(lat1, lat0, h)) * 3 - .5).astype(np.float32); X, Y = np.meshgrid(xs, ys); Z = cv2.remap(z, X, Y, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    d = Z - sea; st = [-9000, -5500, -3000, -1200, -150, -1]; dc = np.array([[8, 28, 74], [13, 48, 112], [20, 78, 152], [32, 112, 184], [58, 158, 208], [112, 205, 224]], float); ls = [0, 300, 1200, 2600, 4200]; lc = np.array([[242, 220, 160], [150, 190, 110], [196, 168, 100], [168, 112, 78], [250, 248, 240]], float); q = d if sea == 0 else d * 1.6
    O = np.stack([np.where(d < 0, np.interp(d, st, dc[:, j]), np.interp(q, ls, lc[:, j])) for j in range(3)], 2); gx = cv2.Sobel(Z, cv2.CV_32F, 1, 0, ksize=3); gy = cv2.Sobel(Z, cv2.CV_32F, 0, 1, ksize=3); sh = np.clip(1 + (gx + gy) / 9000 * (w / (lon1 - lon0)) / 3, .72, 1.25)[..., None]
    O = np.clip(O * np.where(d[..., None] < 0, 1 + (sh - 1) * .35, sh), 0, 255); return img(np.dstack([O, np.full(d.shape, 255.)]).astype(np.uint8).copy())
def obg(c, W, H, t, top="#0d3b66", bot="#0a2748"):
    fill_bg(c, W, H, top, bot)
    for k in range(6): x = (k * 230 + t * 9) % 1300 - 100; c.drawPath(poly([(x, 0), (x + 90, 0), (x - 170, .7 * H), (x - 360, .7 * H)]), paint("#ffffff", .03))
def waves(c, W, H, t, y0=.71, cols=("#2f9fc6", "#1f7fae", "#17638f", "#104a72", "#0b355a"), amp=16):
    for k, colr in enumerate(cols): y = y0 * H + k * 118; c.drawPath(poly([(x, y + amp * math.sin(x / 90 + t * (1.6 - .2 * k) + k * 1.7)) for x in range(-20, W + 40, 20)] + [(W + 20, H + 10), (-20, H + 10)]), paint(colr)); c.drawPath(poly([(x, y + amp * math.sin(x / 90 + t * (1.6 - .2 * k) + k * 1.7)) for x in range(-20, W + 40, 20)], False), paint("#ffffff", .35, stroke=6))
LV = [0, 60, 200, 450, 800, 1200, 1700, 2250, 2840]
def floodmap(c, x, y, w, h, bb, f):
    """crossfade through pre-computed sea levels, f 0..1"""
    q = clamp(f) * (len(LV) - 1); i = min(int(q), len(LV) - 2); r = q - i; iw, ih = int(w), int(h); put(c, relief(LV[i], *bb, iw, ih), x, y, w, h); put(c, relief(LV[i + 1], *bb, iw, ih), x, y, w, h, r) if r > .01 else None; return lerp(LV[i], LV[i + 1], r)
def pin(c, x, y, s, colr, p):
    if p > 0: s *= eback(p); c.drawPath(poly([(x, y), (x - .36 * s, y - .62 * s), (x + .36 * s, y - .62 * s)]), paint(colr)); circle(c, x, y - .78 * s, .42 * s, colr); circle(c, x, y - .78 * s, .17 * s, "#ffffff")
WB = (-170.0, -58.0, 170.0, 76.0)
def ex13_ocean(c, W, H, t, S):
    m = S.opts["mode"]; L = LT(S); obg(c, W, H, t); ST = "#06203c"
    if m == "hook":
        r = ease(pop(t, .5, 1.2)); geo.globe(c, 540, 770, 300, rot=int(10 + t * 16), tilt=14); q = skia.Path(); q.addCircle(540, 770, 300); c.save(); c.clipPath(q, doAntiAlias=True); y = 1080 - 330 * r; c.drawPath(poly([(x, y + 14 * math.sin(x / 55 + t * 4)) for x in range(230, 860, 12)] + [(860, 1090), (230, 1090)]), paint("#2aa3d9", .82)); c.drawPath(poly([(x, y + 14 * math.sin(x / 55 + t * 4)) for x in range(230, 860, 12)], False), paint("#ffffff", .8, stroke=8)); c.restore(); circle(c, 540, 770, 303, "#ffffff", .85, stroke=8); TX(c, "×2", 850, 1030, 170, ACCENT, pop(t, .9), st=ST)
        waves(c, W, H, t)
    elif m == "column":
        waves(c, W, H, t); x0, x1 = 130, 700; bed = 1100; k = 92; now = 3.7 * k; q = ease(prog(t, L(.52), max(.4, L(.92) - L(.52)))); top = bed - now - 2.8 * k * q
        rect(c, x0, 440, x1 - x0, bed - 440, "#bfe4ee"); c.save(); c.clipRect(skia.Rect.MakeLTRB(x0, 440, x1, bed)); c.drawPath(poly([(x0, bed), (x0, bed - now - 20), (x0 + 60, bed - now - 95), (x0 + 130, bed - now - 60), (x0 + 215, bed - now + 40), (x0 + 330, bed - 36), (x1, bed - 20), (x1, bed)]), paint("#c99a5c")); house(c, x0 + 66, bed - now - 78, 62, "#ffffff", CORAL)
        c.drawPath(poly([(x, top + 8 * math.sin(x / 40 + t * 3)) for x in range(x0 - 10, x1 + 20, 10)] + [(x1 + 10, bed), (x0 - 10, bed)]), paint("#1f7fae", .68)); c.drawPath(poly([(x, top + 8 * math.sin(x / 40 + t * 3)) for x in range(x0 - 10, x1 + 20, 10)], False), paint("#ffffff", .9, stroke=7)); c.restore(); rrect(c, x0, 440, x1 - x0, bed - 440, 12, "#ffffff", stroke=9)
        p = pop(t, L(.22)); line(c, 745, bed, 745, bed - now * eout(p), "#ffffff", 10, p); TX(c, "3.7 KM", 895, bed - now / 2, 84, "#ffffff", p, 300, st=ST); TX(c, "TODAY", 895, bed - now / 2 + 66, 46, "#a9dcef", p, 300, st=ST)
        if q > 0: line(c, 745, bed - now - 8, 745, top, CORAL, 14); TX(c, "+2.8 KM", 900, bed - now - 150, 88, CORAL, clamp(q * 3), 330, st=ST); ROUGH(c, 830, 1140, clamp(q * 3), dot=CORAL)
        CH(c, "CLIFF: SKETCH", 250, 1140, 1, 34)
    elif m in ("flood", "islands"):
        waves(c, W, H, t)
        if m == "flood":
            f = ease(prog(t, L(.08), max(.5, L(.8) - L(.08)))); x, y, w = 20, 570, 1040; h = 430; lev = floodmap(c, x, y, w, h, WB, f); rrect(c, x, y, w, h, 14, "#ffffff", .95, stroke=8)
            for k, (lo, la, s, dx, dy) in enumerate(((-74, 40.7, "NEW YORK", -30, -96), (3.4, 6.5, "LAGOS", -70, 62), (-.1, 51.5, "LONDON", 10, -96), (139.7, 35.7, "TOKYO", -20, 62))): p = pop(t, L(.02 + .11 * k), .3); px, py = geo.lonlat_xy(lo, la, WB, (x, y, w, h)); pin(c, px, py, 46, CORAL, p); CH(c, s, px + dx, py + dy, p, 30)
            TX(c, f"+{int(round(lev / 10) * 10):,} M", 540, 425, 104, ACCENT, pop(t, L(.15)), st=ST); TX(c, "≈94% OF LAND GONE", 540, 1058, 80, CORAL, pop(t, L(.66)), st=ST); ROUGH(c, 540, 1138, pop(t, L(.7)))
        else:
            q = pop(t, L(.52), .5); b1, b2 = (60.0, 18.0, 112.0, 46.0), (-86.0, -30.0, -58.0, 14.0); w1, h1 = 1000, 540
            if q < 1: put(c, relief(2840, *b1, 1000, 540), 40, 500, w1, h1); px, py = geo.lonlat_xy(88, 32, b1, (40, 500, w1, h1)); TX(c, "TIBET", px, py, 110, "#ffffff", pop(t, L(.2)), st=ST); px, py = geo.lonlat_xy(77.2, 28.6, b1, (40, 500, w1, h1)); p = pop(t, L(.32)); pin(c, px, py, 48, CORAL, p); CH(c, "DELHI: UNDER", px, py + 50, p, 32); rrect(c, 40, 500, w1, h1, 14, "#ffffff", stroke=8)
            if q > 0:
                with Layer(c, q): rect(c, 0, 470, W, 600, "#0c3258"); put(c, relief(2840, *b2, 420, 640), 100, 450, 420, 640); rrect(c, 100, 450, 420, 640, 14, "#ffffff", stroke=8); TX(c, "THE ANDES", 790, 560, 84, "#ffffff", 1, 480, st=ST); [(pin(c, *geo.lonlat_xy(lo, la, b2, (100, 450, 420, 640)), 44, CORAL, pop(t, L(.6 + .08 * k)))) for k, (lo, la) in enumerate(((-78.5, -.2), (-68.1, -16.5)))]; CH(c, "QUITO: JUST ABOUT", 790, 690, pop(t, L(.62)), 34, dot=CORAL); CH(c, "LA PAZ: DRY", 790, 790, pop(t, L(.7)), 34, dot=CORAL); mt = pop(t, L(.76), .5); c.save(); c.clipRect(skia.Rect.MakeLTRB(570, 840, 1010, 1070)); c.drawPath(poly([(600, 1100), (790, 1090 - 220 * eout(mt)), (985, 1100)]), paint("#a8704e")); c.drawPath(poly([(745, 1100 - 172 * eout(mt)), (790, 1090 - 220 * eout(mt)), (836, 1100 - 172 * eout(mt)), (800, 1112 - 172 * eout(mt)), (775, 1094 - 172 * eout(mt))]), paint("#ffffff")); c.restore()
            CH(c, "REAL HEIGHTS, WATER +2.8 KM · OUR ROUGH MATH", 540, 1132, pop(t, .1), 30)
    elif m == "quito":
        grad(c, W, H, [(0, "#f9b27c"), (.35, "#fbd7a0"), (.62, "#ffe9c2"), (1, "#ffe9c2")]); circle(c, 840, 560, 80, "#fff6d6"); q = ease(prog(t, L(.3), max(.4, L(.72) - L(.3))))
        for k, (x, w, h, colr) in enumerate(((180, 620, 440, "#b98b86"), (620, 760, 560, "#a3726f"), (980, 560, 380, "#8c5f63"))): c.drawPath(poly([(x - w / 2, 1120), (x, 1120 - h), (x + w / 2, 1120)]), paint(colr)); c.drawPath(poly([(x - w * .1, 1120 - h * .8), (x, 1120 - h), (x + w * .1, 1120 - h * .8), (x + w * .03, 1120 - h * .74), (x - w * .04, 1120 - h * .77)]), paint("#ffffff"))
        c.drawPath(poly([(0, 1000), (300, 950), (640, 985), (1080, 930), (1080, H), (0, H)]), paint("#6f9a5a")); rng = random.Random(5)
        for k in range(30): x = 30 + (k % 15) * 72 + rng.uniform(-14, 14); y = 1000 + (k // 15) * 62 - 22 * math.sin(x / 200); rect(c, x - 28, y - 58, 56, 60, rng.choice(["#fff3e0", "#ffd9c2", "#ffe9a8", "#d9ecf2"])); c.drawPath(poly([(x - 36, y - 56), (x, y - 88), (x + 36, y - 56)]), paint("#c9553d")); rect(c, x - 9, y - 38, 18, 20, "#5a7a9a")
        c.drawPath(poly([(0, 1090), (W, 1075), (W, H), (0, H)]), paint("#f3d58a")); waves(c, W, H, t, lerp(1.02, .705, q))
        s = pop(t, L(.75), .4)
        if s > 0: x, y = 830, 1200; k = eback(s); line(c, x, y, x + 18, y - 190 * k, "#ffffff", 12); p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x + 18 - 130 * k, y - 270 * k, x + 18 + 130 * k, y - 100 * k), 180, 180); p.close(); c.drawPath(p, paint(CORAL)); pass
        rr = pop(t, L(.12)); TX(c, "2,850 M UP", 540, 430, 112, "#ffffff", rr, st="#7a3b2a")
    elif m == "trench":
        fill_bg(c, W, H, "#0d4a78", "#020a18"); c.drawPath(poly([(0, 520), (260, 640), (380, 1000), (470, 1300), (560, 1420), (640, 1310), (730, 980), (840, 620), (1080, 540), (1080, H), (0, H)]), paint("#12161f")); c.drawPath(poly([(0, 520), (260, 640), (380, 1000), (470, 1300), (560, 1420), (640, 1310), (730, 980), (840, 620), (1080, 540)], False), paint("#3f5f7a", 1, stroke=8))
        for k in range(1, 9):
            o = k * 92; c.drawPath(poly([(0, 520 + o), (260, 640 + o), (380 - k * 6, 1000 + o), (470 - k * 4, 1300 + o), (560, 1420 + o), (640 + k * 4, 1310 + o), (730 + k * 6, 980 + o), (840, 620 + o), (1080, 540 + o)], False), paint(("#1d2a3a", "#223246")[k % 2], 1, stroke=26))
        d = ease(prog(t, 0, max(.6, L(.4)))); y = lerp(560, 960, d) + 8 * math.sin(t * 2); x = 555
        for k in range(20): q = (t * .3 + k * .37) % 1; circle(c, 470 + (k * 53) % 180, 1100 - q * 700, 4 + k % 4, "#bfe9ff", .5 * (1 - q), stroke=3)
        c.drawPath(poly([(x - 40, y + 20), (x - 150, y + 330), (x + 150, y + 330), (x + 40, y + 20)]), paint(shader=lin(0, y, 0, y + 330, [(0, "#fff2b0", .5), (1, "#fff2b0", 0)]))); rrect(c, x - 95, y - 60, 190, 116, 56, ACCENT); circle(c, x, y, 42, INK); circle(c, x, y, 32, "#9fe3ff"); rrect(c, x - 26, y - 92, 52, 40, 10, "#e09a1f")
        p = pop(t, L(.35)); r = 150; gx, gy = 220, 880; f = .62 + .16 * ease(pop(t, L(.8), .5)); c.save(); c.translate(gx, gy); circle(c, 0, 0, r + 14, INK, p); circle(c, 0, 0, r, "#fff4df", p)
        for k in range(11): an = math.radians(-220 + 26 * k); line(c, math.cos(an) * r * .78, math.sin(an) * r * .78, math.cos(an) * r * .92, math.sin(an) * r * .92, INK if k < 8 else CORAL, 7, p)
        an = math.radians(-220 + 260 * f * eout(p) + math.sin(t * 22)); line(c, 0, 0, math.cos(an) * r * .72, math.sin(an) * r * .72, CORAL, 11, p); circle(c, 0, 0, 15, INK, p); c.restore(); TX(c, ">1,000×", gx, 1085, 72, "#ffffff", p, st="#020a18"); TX(c, "+25%", 850, 700, 130, CORAL, pop(t, L(.8)), 400, st="#020a18"); ROUGH(c, 850, 800, pop(t, L(.84)), dot=CORAL)
    elif m == "past":
        fill_bg(c, W, H, "#1a1030", "#0a2748"); stars(c, W, 1250, t, .7, 8); waves(c, W, H, t, .71, ("#2c8f86", "#207a78", "#1a6468", "#134e56", "#0d3a45")); q = ease(prog(t, L(.35), max(.4, L(.8) - L(.35)))); x, y, R = 540, 770, 300; glow(c, x, y, R * 1.35, "#7fd9d0", .35)
        c.drawCircle(x, y, R, paint(shader=rad(x - R * .4, y - R * .45, R * 1.9, [(0, "#7fe0d4", 1), (.4, "#2b9a9a", 1), (.8, "#0f4a5c", 1), (1, "#06202e", 1)]))); cp = skia.Path(); cp.addCircle(x, y, R); c.save(); c.clipPath(cp, doAntiAlias=True); rng = random.Random(7)
        for k in range(9): xx = x - R + ((k * 97 + t * 26) % (2 * R + 200)) - 100; yy = y - R * .75 + (k * 173) % int(1.5 * R); rr = rng.uniform(26, 62) * (1 - .9 * q); oval(c, xx, yy, rr * 1.7, rr, "#6e4a34"); circle(c, xx, yy, rr * .35, "#ff7a3c", .9 * (1 - q))
        for k in range(12): xx = x - R + ((k * 131 + t * 40) % (2 * R + 300)) - 150; yy = y - R * .85 + (k * 89) % int(1.7 * R); oval(c, xx, yy, 110, 13, "#ffffff", .22)
        c.restore(); circle(c, x, y, R, "#c8fff6", .7, stroke=6); CH(c, "OVER 3 BILLION YEARS AGO", 540, 425, pop(t, L(.3)), 42, dot="#7fe0d4"); CH(c, "MAYBE UP TO 2× TODAY'S OCEAN", 540, 1100, pop(t, L(.72)), 40, dot=CORAL)

# ================================================================= END CARDS
def ex13_end(c, W, H, t, S):
    lk = S.opts["look"]; L = LT(S)
    if lk == "solar": space(c, W, H, t); G.galaxy(c, W, H, t + 2, lerp(900, 600, ease(t / S.dur)), 800, lerp(330, 560, ease(t / S.dur)), "ember", 6, 58, -28, n=18000); earthy(c, 540, 1640, 330, t)
    elif lk == "memory": mbg(c, W, H, t, 1); desk(c, W, H, t, 1); s = eback(pop(t, .1, .5)); c.save(); c.translate(540, 790); c.rotate(-4 + 1.5 * math.sin(t)); c.scale(s, s); rrect(c, -330, -330, 660, 760 - 90, 16, CREAM); c.save(); c.clipRect(skia.Rect.MakeXYWH(-296, -296, 592, 540)); rect(c, -300, -300, 610, 560, "#0a0722"); c.restore(); c.restore()
    if lk == "memory" and t > .45:
        c.save(); c.translate(540, 790); c.rotate(-4 + 1.5 * math.sin(t)); c.translate(-540, -790); c.clipRect(skia.Rect.MakeXYWH(244, 494, 592, 540)); a = pop(t, .45, .3); G.galaxy(c, W, H, t, 440, 850, 190, "teal", 8, 55, 18, n=9000, a=a); G.galaxy(c, W, H, t, lerp(760, 640, ease(t / S.dur)), lerp(560, 650, ease(t / S.dur)), 150, "ember", -8, 50, -30, n=9000, a=a, seed=4); c.restore()
    if lk in ("wood", "ocean"):
        if lk == "wood": wbg(c, W, H, t)
        else: obg(c, W, H, t); waves(c, W, H, t)
        st = L(.45) if lk == "wood" else L(.6); r = 60 * (t if t < st else st + (lambda q: q - q * q / 2.4)(min(t - st, 1.2))); R = 280; geo.globe(c, 540, 800, R, rot=int(-10 - r) % 360, tilt=12); f = 1 - ease(prog(t, st, 1.2)); circle(c, 540, 800, R + 6, "#ffffff", .8, stroke=7)
        if f > .02: p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(540 - 370, 730, 540 + 370, 960), 20, 140); c.drawPath(p, paint(ACCENT, f, stroke=18)); an = (t * 260) % 130; x, y = 540 + math.cos(math.radians(150 - an)) * 370, 845 + math.sin(math.radians(150 - an)) * 115; circle(c, x, y, 24, ACCENT, f)
        elif lk == "ocean" or lk == "wood": stamp(c, "STOPPED", 540, 1050, pop(t, st + 1.15, .3), 1, "#ff5a4c", -7, 92)
        if lk == "ocean":
            q = pop(t, L(.3), .5)
            for sg in (-1, 1): arrow(c, 540 + sg * 0, 800 + sg * 60, 540, 800 + sg * lerp(60, 235, eout(q)), "#7ff0ff", 26, q * f)
    kit_top(c, W, H, t, S)
def kit_top(c, W, H, t, S):
    o = S.opts; sz = fit(o["top"], W * .9, 100, 900); p = prog(t, .1, .4)
    for st in (12, 0): text(c, o["top"], W / 2, .215 * H, sz, "#ffffff", p, w=900, stroke=st, stroke_col=INK)
    chip(c, "FULL VIDEO ON THE CHANNEL", W / 2, .14 * H, vis(t, S.lt(0, .55)), 44, bg=ACCENT, fg=INK, a=1)

def _hooked(fn):
    def f(c, W, H, t, S):
        fn(c, W, H, t, S)
        if S.opts.get("hook"): kit.hook(c, W, H, t, S)
    f.__name__ = fn.__name__; return f
SCENES = {"ex13_solar": _hooked(ex13_solar), "ex13_memory": _hooked(ex13_memory), "ex13_wood": _hooked(ex13_wood), "ex13_ocean": _hooked(ex13_ocean), "ex13_end": ex13_end}
