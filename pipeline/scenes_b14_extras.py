"""Batch 14 extra Shorts (1080x1920): ex14_eclipse (the shadow parks over Luxor), ex14_mito (swapping mitochondria), ex14_end.

  eclipse: desert poster look, day blue and sand against indigo with a 360-degree sunset glow; a full-bleed real-coastline map for the path.
  mito   : deep teal cell interior with coral battery-like mitochondria and lime energy.
Content 0.20H..0.58H, captions 0.635H, CTA 0.75H. Borrows the yellow raincoat and umbrella from scenes_b14_rain and the Mars props from scenes_b14_mars.
"""
import math, random
from functools import lru_cache
import numpy as np, skia
from common2 import *
import geo
import scenes_b14_rain as R
import scenes_b14_mars as M
from scenes_b10_extras import cached
from scenes_b12_extras import TX, CH, ROUGH, pop, LT, grad

INK = "#0b1030"; W, H = 1080, 1920
SAND, GOLD, IND = "#e9b872", "#ffcf5a", "#141a4a"
def glow(c, x, y, r, colr, a):
    if a > 0.003 and r > 1: c.drawCircle(x, y, r, paint(shader=rad(x, y, r, [(0, colr, a), (0.4, colr, a * .4), (1, colr, 0)])))

# ================================================================= ECLIPSE
def sunmoon(c, x, y, r, q, t):
    """q 0 = Moon just touching, 1 = total"""
    tot = clamp((q - .97) / .03)
    glow(c, x, y, r * 4, "#ffd27a", .75 * (1 - .75 * q) * (1 - tot) + .0); glow(c, x, y, r * 3.2, "#cfdcff", .7 * tot)
    if tot > 0:
        c.save(); c.translate(x, y)
        for k in range(20):
            an = k * 6.283 / 20 + .03 * math.sin(t * .8 + k); L = r * (1.55 + .6 * abs(math.sin(k * 2.3)) + .05 * math.sin(t * 2 + k)); nx, ny = -math.sin(an) * r * .2, math.cos(an) * r * .2; dx, dy = math.cos(an), math.sin(an)
            c.drawPath(poly([(dx * r * .9 + nx, dy * r * .9 + ny), (dx * L, dy * L), (dx * r * .9 - nx, dy * r * .9 - ny)]), paint("#eef3ff", .3 * tot))
        c.restore(); circle(c, x, y, r * 1.12, "#f6f8ff", .9 * tot, blur=r * .12)
    if tot < 1: c.drawCircle(x, y, r, paint(shader=rad(x - r * .3, y - r * .3, r * 1.5, [(0, "#fffbe6", 1), (.5, "#ffe07a", 1), (1, "#ffb02e", 1)])))
    if q > 0:
        d = (1 - q) * 2.05 * r; c.save(); p = skia.Path(); p.addCircle(x, y, r * 1.02); c.clipPath(p, doAntiAlias=True) if tot < 1 else None
        circle(c, x + d * .92, y - d * .4, r * 1.02, mix("#5a86b0", "#070a1c", clamp(q * 1.3))); c.restore()
def sky(c, dark, t, hz=1000):
    grad(c, W, H, [(0, mix("#3f97cc", "#060920", dark)), (.3, mix("#8cc8e0", "#151b4c", dark)), (.47, mix("#d8e6d2", "#55335e", dark)), (hz / H, mix("#f7e3b0", "#e58a4a", dark)), (1, mix("#f7e3b0", "#e58a4a", dark))])
    stars(c, W, H, t, .8 * clamp(dark * 2 - 1), seed=8)
def dunes(c, dark, y=1000, col1="#eec07a"):
    for k, (dy, am, colr, sd) in enumerate(((0, 40, mix(col1, "#fff0c8", .25), 3), (110, 60, col1, 5), (300, 70, mix(col1, "#b5713c", .4), 9), (560, 60, mix(col1, "#8a4a2c", .6), 2))): hills(c, W, y + dy, am, mix(colr, "#15122e", .84 * dark), sd, H=H, freq=.8)
def temple(c, x, y, s, dark):
    colr = mix("#d79a58", "#120f2a", .88 * dark); dk = mix("#b0713a", "#0a0820", .88 * dark)
    for k in range(4):
        xx = x + k * s * .42; rect(c, xx, y - s, s * .2, s, colr); rect(c, xx + s * .14, y - s, s * .06, s, dk); c.drawPath(poly([(xx - s * .07, y - s * 1.16), (xx + s * .27, y - s * 1.16), (xx + s * .2, y - s), (xx, y - s)]), paint(colr))
    rect(c, x - s * .12, y - s * 1.32, s * 1.7, s * .17, colr); rect(c, x - s * .12, y - s * 1.19, s * 1.7, s * .04, dk)
def palm(c, x, y, h, dark, t=0):
    colr = mix("#8a5a34", "#0d0b20", .9 * dark); lf = mix("#3f8f4e", "#0b1222", .9 * dark); p = skia.Path(); p.moveTo(x, y); p.quadTo(x + h * .12, y - h * .5, x + h * .04, y - h); c.drawPath(p, paint(colr, 1, stroke=h * .06))
    for k in range(7): an = math.radians(-165 + k * 25) + .04 * math.sin(t * 1.4 + k); p = skia.Path(); p.moveTo(x + h * .04, y - h); p.quadTo(x + h * .04 + math.cos(an) * h * .28, y - h + math.sin(an) * h * .3, x + h * .04 + math.cos(an) * h * .44, y - h + math.sin(an) * h * .26 + h * .14); c.drawPath(p, paint(lf, 1, stroke=h * .05))

BB, RC = (-12, -41, 56, 69), (0, 0, W, H)
TRK = [(-16, 36.6), (-5.5, 36.0), (2, 35.3), (10.5, 34.2), (20, 31.6), (27, 28.9), (32.6, 25.7), (40, 21.2), (44.5, 15.6), (50.5, 11.0), (58, 4)]
def mxy(lo, la): return geo.lonlat_xy(lo, la, BB, RC)
LUX = mxy(32.6, 25.7)
def track(f):
    f = clamp(f) * (len(TRK) - 1); i = min(int(f), len(TRK) - 2); g = f - i; P = [mxy(*TRK[max(0, min(len(TRK) - 1, i + k))]) for k in (-1, 0, 1, 2)]
    return tuple(.5 * (2 * b + (d - a) * g + (2 * a - 5 * b + 4 * d - e) * g * g + (3 * b - a - 3 * d + e) * g ** 3) for a, b, d, e in zip(*P))
NILE = [(31.2, 31.4), (31.2, 30), (30.8, 28.1), (31.7, 26.6), (32.6, 25.7), (32.9, 24.1), (31.3, 21.9), (30.5, 19.2), (33.0, 19.4), (33.9, 17.8), (32.5, 15.6), (32.7, 12), (31.5, 7), (32, 2)]
def emap(c, band=1.0):
    geo.draw_map(c, BB, RC, land=SAND, sea="#2c6f9c", outline="#7a4a22", outline_w=2)
    p = skia.Path(); p.moveTo(*mxy(*NILE[0])); [p.lineTo(*mxy(*q)) for q in NILE[1:]]; c.drawPath(p, paint("#2c6f9c", .9, stroke=3.2))
    if band > 0:
        p = skia.Path(); n = 90; p.moveTo(*track(0)); [p.lineTo(*track(k / n)) for k in range(1, int(n * band) + 1)]; c.drawPath(p, paint(INK, .38, stroke=40, cap="butt"))
def shadow(c, x, y, r=20, a=1.0): circle(c, x, y, r * 1.9, INK, .32 * a, blur=r * .4); circle(c, x, y, r, "#070a1c", .88 * a)
def bee(c, x, y, s, t, asleep=True):
    f = 0 if asleep else math.sin(t * 50) * .3
    for sg in (-1, 1): c.save(); c.translate(x - .05 * s, y - .3 * s); c.rotate(-20 * sg - 12 + f * 40); oval(c, sg * .2 * s, -.24 * s, .18 * s, .32 * s, "#dfeaff", .75); c.restore()
    oval(c, x, y, .5 * s, .34 * s, "#f6b92e")
    for dx in (-.2, .06): rrect(c, x + dx * s, y - .31 * s, .13 * s, .62 * s, .05 * s, INK)
    circle(c, x + .46 * s, y - .02 * s, .22 * s, INK)
    if asleep: p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(x + .44 * s, y - .1 * s, .14 * s, .12 * s), 20, 140); c.drawPath(p, paint("#ffffff", 1, stroke=.035 * s))
    else: circle(c, x + .52 * s, y - .06 * s, .05 * s, "#ffffff")
def flower(c, x, y0, y, s, colr, t, k=0):
    sw = 8 * math.sin(t * 1.1 + k); p = skia.Path(); p.moveTo(x, y0); p.quadTo(x - 20, (y + y0) / 2, x + sw, y); c.drawPath(p, paint("#2b6a54", 1, stroke=s * .12)); oval(c, x - s * .4, (y + y0) / 2, s * .38, s * .14, "#2b6a54")
    for j in range(8): an = j * .785; circle(c, x + sw + math.cos(an) * s * .55, y + math.sin(an) * s * .42, s * .3, colr)
    circle(c, x + sw, y, s * .34, "#d9a032"); return x + sw
def car(c, x, y, s, t):
    c.save(); c.translate(x, y); p = skia.Path(); p.moveTo(-1.5 * s, -.35 * s); p.lineTo(-1.4 * s, -.8 * s); p.lineTo(-.75 * s, -.85 * s); p.lineTo(-.4 * s, -1.35 * s); p.lineTo(.55 * s, -1.35 * s); p.lineTo(.95 * s, -.85 * s); p.lineTo(1.5 * s, -.72 * s); p.lineTo(1.55 * s, -.35 * s); p.close()
    c.drawPath(p, paint("#e2503c")); c.drawPath(p, paint(INK, 1, stroke=6)); c.drawPath(poly([(-.55 * s, -.87 * s), (-.3 * s, -1.22 * s), (.03 * s, -1.22 * s), (.03 * s, -.87 * s)]), paint("#bfe6ff")); c.drawPath(poly([(.14 * s, -.87 * s), (.14 * s, -1.22 * s), (.48 * s, -1.22 * s), (.76 * s, -.87 * s)]), paint("#bfe6ff"))
    for wx in (-.9, .95):
        circle(c, wx * s, -.3 * s, .32 * s, INK); circle(c, wx * s, -.3 * s, .17 * s, "#d8dbe6"); an = t * 9; line(c, wx * s - math.cos(an) * .15 * s, -.3 * s - math.sin(an) * .15 * s, wx * s + math.cos(an) * .15 * s, -.3 * s + math.sin(an) * .15 * s, INK, 5)
    circle(c, 1.47 * s, -.6 * s, .09 * s, "#fff3b0"); c.restore()
def jet(c, x, y, s, rot=-6):
    c.save(); c.translate(x, y); c.rotate(rot); p = skia.Path(); p.moveTo(2.3 * s, .06 * s); p.quadTo(1.5 * s, -.2 * s, .6 * s, -.2 * s); p.lineTo(-1.7 * s, -.14 * s); p.lineTo(-1.9 * s, .05 * s); p.lineTo(.8 * s, .12 * s); p.close()
    fin = poly([(-1.0 * s, -.16 * s), (-1.75 * s, -.72 * s), (-1.95 * s, -.72 * s), (-1.75 * s, -.1 * s)]); wing = poly([(.95 * s, .06 * s), (-.2 * s, .26 * s), (-1.3 * s, .62 * s), (-1.55 * s, .6 * s), (-1.5 * s, .02 * s)])
    for q, colr in ((fin, "#d5dcec"), (p, "#f4f7ff"), (wing, "#b9c4dd")): c.drawPath(q, paint(colr)); c.drawPath(q, paint(INK, 1, stroke=5))
    for k in range(9): circle(c, (-.9 + k * .22) * s, -.07 * s, .035 * s, INK)
    c.restore()

def ex14_eclipse(c, W_, H_, t, S):
    m = S.opts["mode"]; L = LT(S)
    if m == "hook":
        q = ease(prog(t, L(.05), L(.5) - L(.05))); dark = ease(clamp(q * 1.6 - .6)); sky(c, dark, t); sunmoon(c, 540, 680, 165, q, t); dunes(c, dark); temple(c, 120, 1040, 210, dark); palm(c, 800, 1075, 250, dark, t); palm(c, 930, 1100, 190, dark, t + 2)
        TX(c, S.opts["hook"], 540, 384, 92, "#ffffff", eout(t / .25), st=INK); CH(c, "TOTAL SOLAR ECLIPSE · EGYPT", 540, 1095, pop(t, L(.3)), 40, dot=GOLD)
    elif m == "map":
        z = lerp(1.0, 1.12, ease(t / S.dur)); c.save(); c.translate(540, 755); c.scale(z, z); c.translate(-540, -755); q = ease(prog(t, .2, L(.42))); f = q * .6; emap(c, .05 + .95 * ease(prog(t, .1, 1.0)))
        x, y = track(f); shadow(c, x, y, 20); pl = pop(t, L(.05)); 
        if pl > 0: circle(c, LUX[0], LUX[1], 11, "#e2503c", pl); circle(c, LUX[0], LUX[1], 11, "#ffffff", pl, stroke=4)
        c.restore(); CH(c, "LUXOR", 540 + (LUX[0] - 540) * z + 10, LUX[1] * 1.0 + 85, pl, 40, dot="#e2503c")
        q2 = ease(prog(t, L(.28), L(.62) - L(.28))); s_ = int(round(383 * q2))
        if t > L(.25): TX(c, f"{s_ // 60}:{s_ % 60:02d}", 540, 470, 210, GOLD, pop(t, L(.25)), st=INK)
        CH(c, "THE DARK PART, AT ITS LONGEST", 540, 615, pop(t, L(.4)), 36); CH(c, "LONGER ON LAND? NOT UNTIL 2114", 540, 1085, pop(t, L(.7)), 42, bg="#e2503c")
    elif m == "park":
        z = 7.0; a = ease(prog(t, 0, L(.42))); bump = math.exp(-max(0, t - L(.42)) * 7) * math.sin(max(0, t - L(.42)) * 40) * 14 if t > L(.42) else 0
        px, py = track(.6); x, y = track(lerp(.35, .6, a)); c.save(); c.translate(540 + bump, 760); c.scale(z, z); c.translate(-px, -py); emap(c, 1.0); shadow(c, x, y, 20); circle(c, LUX[0], LUX[1], 2.2, "#e2503c"); circle(c, LUX[0], LUX[1], 2.2, "#ffffff", 1, stroke=.7); c.restore()
        p = pop(t, L(.5)); 
        if p > 0:
            k = eback(p); line(c, 800, 980, 800, 600, "#d8dbe6", 16); c.save(); c.translate(800, 560); c.scale(k, k); rrect(c, -95, -95, 190, 190, 28, "#2367c9"); rrect(c, -95, -95, 190, 190, 28, "#ffffff", 1, stroke=9); text(c, "P", 0, 0, 150, "#ffffff", w=900); c.restore()
        p2 = pop(t, L(.72)); 
        if p2 > 0: wd = 140 * eout(p2); line(c, 540 - wd, 950, 540 + wd, 950, GOLD, 9); [line(c, 540 + sg * wd, 926, 540 + sg * wd, 974, GOLD, 9) for sg in (-1, 1)]
        TX(c, "≈ 260 KM", 540, 1030, 110, GOLD, p2, st=INK); CH(c, "THE SHADOW", 540, 760, pop(t, .2) * (1 - pop(t, L(.5), .3)), 34)
    elif m == "bees":
        sky(c, 1, t, 1100); sunmoon(c, 850, 560, 62, 1, t); hills(c, W, 1130, 30, "#102a33", 4, H=H); cols = ("#e87aa0", "#9f8cf0", "#f0e2c0", "#ef9a5a")
        y = 590; n = 120; B = L(.84); p = skia.Path(); rrect(c, 90, 445, 600, 230, 26, INK, .88); rrect(c, 90, 445, 600, 230, 26, "#7fe6c8", .6, stroke=4)
        for k in range(n + 1):
            f = k / n; tt = f * S.le(0); amp = 70 * math.exp(-((tt - B - .25) / .16) ** 2); yy = y + 5 * math.sin(k * 1.9) + amp * math.sin(k * 2.9); yy = yy if tt < t else None
            if yy is not None: (p.moveTo if k == 0 else p.lineTo)(120 + 540 * f, yy)
        c.drawPath(p, paint("#7fe6c8", 1, stroke=6)); text(c, "16 SITES · 2017 ECLIPSE", 390, 492, 34, "#dfe6ff", pop(t, .15), w=700)
        for k, (x, yy, s) in enumerate(((170, 960, 92), (430, 890, 112), (700, 985, 88), (930, 900, 104))):
            fx = flower(c, x, 1420, yy, s, cols[k], t, k); aw = k == 1 and B < t < B + .7; bee(c, fx, yy - s * .55 - (30 * math.sin((t - B) / .7 * 3.14) if aw else 0), s * 1.05, t, asleep=not aw)
            if not aw: [text(c, "z", fx + s * .8 + 14 * j, yy - s * (1.0 + .28 * j) - 10 * ((t * .7 + j * .3 + k * .2) % 1), 34 + 8 * j, "#dfe6ff", .8) for j in range(2)]
        TX(c, "BZZ!", 430, 765, 80, GOLD, pop(t, B, .15) * (1 - pop(t, B + 1.1, .3)), st=INK); hills(c, W, 1330, 26, "#0c1f2b", 7, H=H)
    elif m == "clouds":
        sky(c, 1, t); sunmoon(c, 540, 520, 78, 1, t); dunes(c, .86, 1010, "#8fae5a"); q = ease(prog(t, L(.05), L(.95) - L(.05)))
        for k, (x, y, s) in enumerate(((190, 700, 150), (520, 790, 180), (880, 690, 160), (330, 900, 120), (760, 900, 130))):
            d = clamp(q * 2.1 - k * .22); 
            if d < 1: cloud(c, x + 14 * math.sin(t * .6 + k), y - 20 * d, s * (1 - .45 * d), "#aeb7de", .95 * (1 - d))
        for k in range(6):
            ph = (t * .5 + k / 6) % 1; al = math.sin(3.14 * ph) * (1 - clamp(q * 2.2 - .2)); x = 130 + k * 165; 
            if al > .01: arrow(c, x, 1130 - 130 * ph, x, 1050 - 130 * ph, "#ff8a5a", 13, al)
        CH(c, "GROUND COOLS", 300, 1085, pop(t, L(.2)), 40, dot="#7fc8ff"); CH(c, "WARM AIR STOPS RISING", 660, 985, pop(t, L(.42)), 38, dot="#ff8a5a")
    elif m == "drive":
        q = ease(prog(t, L(.28), L(.86) - L(.28))); dark = 1 - .62 * ease(clamp(q * 1.5 - .5)); sky(c, dark, t, 980); sunmoon(c, 540, 660, 120, 1 - .1 * ease(clamp(q * 4 - 3)), t); off = (t * 420) 
        hills(c, W, 1000, 34, mix("#dca764", "#15122e", .84 * dark), 3, H=H); 
        for k in range(4): palm(c, (k * 400 - off * .5) % 1600 - 200, 1040, 170, dark, t + k)
        rect(c, 0, 1060, W, 190, mix("#6a6470", "#14142a", .7 * dark)); [rect(c, (k * 220 - off) % 1320 - 200, 1150, 120, 10, "#f2e6c8", .8) for k in range(6)]; rect(c, 0, 1250, W, 700, mix("#c98f4e", "#15122e", .84 * dark))
        car(c, 400, 1160 + 3 * math.sin(t * 17), 120, t); 
        if dark > .5: glow(c, 680, 1100, 170, "#fff3b0", .5)
        TX(c, f"{int(round(130 * q))} KM", 540, 450, 150, GOLD, pop(t, L(.25)), st=INK); CH(c, "OUT OF THE SHADOW", 540, 930, pop(t, L(.82)), 42, bg="#e2503c")
    elif m == "jet":
        sky(c, 1, t, 1050); sunmoon(c, 820, 560, 95, 1, t)
        for k in range(9): cloud(c, (k * 210 - t * 130) % 1900 - 300, 1060 + 55 * (k % 3), 190, mix("#8a93c8", "#e58a4a", .25 * (k % 2)), 1)
        rect(c, 0, 1190, W, 800, "#6a73ae"); q = ease(prog(t, .1, 1.2)); jet(c, lerp(-300, 470, q) + 12 * math.sin(t), 850 + 10 * math.sin(t * 1.7), 185); 
        for k in range(3): line(c, lerp(-700, 60, q) - 40 * k, 850 + 22 * k, lerp(-500, 110, q) - 40 * k, 846 + 22 * k, "#ffffff", 6, .35)
        mn = int(round(74 * ease(prog(t, L(.5), L(.92) - L(.5))))); TX(c, f"{mn} MIN", 330, 470, 150, GOLD, pop(t, L(.48)), 560, st=INK); CH(c, "IN THE DARK", 330, 585, pop(t, L(.6)), 36); CH(c, "30 JUNE 1973 · FASTER THAN SOUND", 540, 1085, pop(t, L(.15)), 38, dot="#e2503c")

# ================================================================= MITOCHONDRIA
CORAL, LIME, TEALD = "#ff7a59", "#c9f25a", "#07343d"
def tissue(c, t, k=0):
    def f(cc, w, h):
        grad(cc, w, h, [(0, "#0b4a52"), (.5, "#0a5a60"), (1, "#06262f")] if k == 0 else [(0, "#3a1538"), (.5, "#5a1f48"), (1, "#210c26")]); rng = random.Random(3)
        for _ in range(46): x, y, r = rng.random() * w, rng.random() * h, rng.uniform(50, 190); circle(cc, x, y, r, "#8ff0dc" if k == 0 else "#ff9ab0", .045); circle(cc, x, y, r, "#8ff0dc" if k == 0 else "#ff9ab0", .07, stroke=3)
    c.drawImage(cached(W, H, f"ex14t{k}", f), 0, 0)
def mito(c, x, y, s, t=0.0, ch=1.0, rot=0.0, face=True, a=1.0, ab=False, colr=CORAL):
    """a mitochondrion as a little battery: ch = charge 0..1 (grey and sleepy when empty)"""
    if a <= 0: return
    body = mix("#7d7f8c", colr, ch); ed = mix(body, INK, .55)
    with Layer(c, a):
        if ch > .5: glow(c, x, y, s * 1.9, LIME, .28 * ch)
        c.save(); c.translate(x, y); c.rotate(rot)
        if ab:
            for an in (-60, -120, 60, 120): c.save(); c.rotate(an + 90); c.translate(0, -.56 * s); line(c, 0, 0, 0, -.24 * s, "#ffe27a", .07 * s); line(c, 0, -.24 * s, -.14 * s, -.42 * s, "#ffe27a", .07 * s); line(c, 0, -.24 * s, .14 * s, -.42 * s, "#ffe27a", .07 * s); c.restore()
        rrect(c, -s, -.55 * s, 2 * s, 1.1 * s, .55 * s, body); rrect(c, -s, -.55 * s, 2 * s, 1.1 * s, .55 * s, ed, 1, stroke=.07 * s); rrect(c, -.86 * s, -.41 * s, 1.72 * s, .82 * s, .41 * s, mix(body, "#ffffff", .35))
        for k in range(6):
            xx = (-.62 + k * .25) * s; up = k % 2; line(c, xx, (-.4 if up else .4) * s, xx, (.02 if up else -.02) * s, body, .1 * s)
        if face:
            for sg in (-1, 1):
                if ch > .4: circle(c, sg * .22 * s, -.03 * s, .085 * s, INK); circle(c, sg * .22 * s + .03 * s, -.06 * s, .03 * s, "#ffffff")
                else: line(c, sg * .22 * s - .08 * s, 0, sg * .22 * s + .08 * s, 0, INK, .05 * s)
            p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(-.11 * s, .02 * s, .22 * s, .18 * s), 20 if ch > .4 else 200, 140); c.drawPath(p, paint(INK, 1, stroke=.05 * s))
        c.restore()
def cellb(c, x, y, r, t, colr="#1d8f8a", a=1.0, sick=0.0, nuc=True):
    colr = mix(colr, "#6a6d78", sick); pts = [(x + math.cos(k * .3927) * r * (1 + .035 * math.sin(t * 1.5 + k * 1.7)), y + math.sin(k * .3927) * r * (1 + .035 * math.sin(t * 1.3 + k * 2.3))) for k in range(16)]; p = skia.Path(); n = 16; md = [((pts[k][0] + pts[(k + 1) % n][0]) / 2, (pts[k][1] + pts[(k + 1) % n][1]) / 2) for k in range(n)]; p.moveTo(*md[-1]); [p.quadTo(*pts[k], *md[k]) for k in range(n)]; p.close()
    c.drawPath(p, paint(colr, .88 * a)); c.drawPath(p, paint(mix(colr, "#ffffff", .5), a, stroke=max(6, r * .035)))
    if nuc: circle(c, x, y, r * .27, mix(colr, INK, .45), a); circle(c, x + r * .05, y + r * .04, r * .11, mix(colr, INK, .7), a)
def spark(c, x, y, s, a=1.0): c.drawPath(poly([(x + .1 * s, y - s), (x - .5 * s, y + .12 * s), (x - .05 * s, y + .12 * s), (x - .15 * s, y + s), (x + .5 * s, y - .2 * s), (x + .05 * s, y - .2 * s)]), paint(LIME, a))
def cracks(c, x, y, s, a):
    if a <= 0: return
    for an in (20, 140, 250): an = math.radians(an); p = skia.Path(); p.moveTo(x, y); p.lineTo(x + math.cos(an + .3) * s * .4, y + math.sin(an + .3) * s * .4); p.lineTo(x + math.cos(an - .1) * s * .7, y + math.sin(an - .1) * s * .7); p.lineTo(x + math.cos(an + .15) * s, y + math.sin(an + .15) * s); c.drawPath(p, paint(INK, a, stroke=max(4, s * .06)))
def ship(c, x, y, s, rot):
    c.save(); c.translate(x, y); c.rotate(rot); flame(c, 0, .9 * s, .0001, 0); c.drawPath(poly([(-.3 * s, .8 * s), (0, 1.5 * s), (.3 * s, .8 * s)]), paint("#ffb02e")); p = skia.Path(); p.moveTo(0, -1.3 * s); p.cubicTo(.6 * s, -.7 * s, .5 * s, .4 * s, .38 * s, .85 * s); p.lineTo(-.38 * s, .85 * s); p.cubicTo(-.5 * s, .4 * s, -.6 * s, -.7 * s, 0, -1.3 * s); p.close()
    for sg in (-1, 1): c.drawPath(poly([(sg * .4 * s, .2 * s), (sg * .85 * s, .95 * s), (sg * .36 * s, .85 * s)]), paint("#e2503c"))
    c.drawPath(p, paint("#f4f1ea")); c.drawPath(p, paint(INK, 1, stroke=6)); circle(c, 0, -.3 * s, .24 * s, "#7fd8ff"); circle(c, 0, -.3 * s, .24 * s, INK, 1, stroke=6); c.restore()

def ex14_mito(c, W_, H_, t, S):
    m = S.opts["mode"]; L = LT(S)
    if m == "hook":
        tissue(c, t); q1 = ease(prog(t, L(.35), .5)); q2 = ease(prog(t, L(.62), .5)); sk, dk = "#e9a27a", "#c27a55"; ch = lerp(.12, 1, clamp(q2 * 2 - 1))
        rrect(c, 210, 800, 660, 1200, 190, mix("#4a5578", "#2f9fb0", ch)); rrect(c, 490, 690, 100, 150, 30, dk); circle(c, 540, 610, 128, sk); p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(405, 465, 270, 240), 180, 180); p.close(); c.drawPath(p, paint("#2b1c2e"))
        for sg in (-1, 1):
            if ch > .5: circle(c, 540 + sg * 48, 622, 13, INK)
            else: line(c, 540 + sg * 48 - 18, 626, 540 + sg * 48 + 18, 626, INK, 8)
        p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(500, 645, 80, 50), 20 if ch > .5 else 200, 140); c.drawPath(p, paint(INK, 1, stroke=8))
        rrect(c, 340, 880, 400, 240, 34, "#0b1a26"); rrect(c, 340, 880, 400, 240, 34, mix("#9aa4b8", LIME, ch), 1, stroke=10)
        if q1 < 1: mito(c, 540 - 620 * q1, 1000 - 120 * q1, 130, t, .1, -25 * q1)
        if q2 > 0: mito(c, 540 + 620 * (1 - q2), 1000 - 120 * (1 - q2), 130, t, 1, 25 * (1 - q2))
        if ch > .9: [spark(c, 540 + sg * 285, 960 + 14 * math.sin(t * 9 + sg), 48) for sg in (-1, 1)]
        TX(c, S.opts["hook"], 540, 384, 92, "#ffffff", eout(t / .25), st=INK)
    elif m == "power":
        tissue(c, t); z = lerp(.86, 1.0, ease(t / 2)); cellb(c, 540, 770, 430 * z, t)
        for k in range(10):
            an = k * .6283 + .2 + .1 * math.sin(t * .6 + k); rr = (300 if k % 2 else 215) * z; x, y = 540 + math.cos(an) * rr, 770 + math.sin(an) * rr * .95; mito(c, x, y, 56 * eback(pop(t, .1 + .09 * k, .35)) if t > .1 + .09 * k else 0, t, 1, k * 47 % 60 - 30, face=k % 3 == 0)
            ph = (t * .8 + k * .17) % 1
            if t > L(.45): spark(c, lerp(x, 540, ph), lerp(y, 1010, ph), 24, math.sin(3.14 * ph))
        TX(c, "90%+", 540, 975, 170, LIME, pop(t, L(.66)), st=INK); CH(c, "OF YOUR BODY'S ENERGY", 540, 1100, pop(t, L(.82)), 38)
    elif m == "swallow":
        tissue(c, t, 1); q = ease(prog(t, .2, L(.56) - .2)); g = pop(t, L(.56), .5); x = 470; cellb(c, x, 780, 320, t, "#8a5ac0"); bx, by = lerp(1150, x + 150, q), 780 + 16 * math.sin(t * 5) * (1 - g)
        if g < 1:   # open mouth facing the bacterium
            op = math.radians(8 + 34 * clamp(q * 2) * (1 - g)); c.drawPath(poly([(x + 60, 780), (x + 360 * math.cos(op), 780 - 360 * math.sin(op)), (x + 400, 780), (x + 360 * math.cos(op), 780 + 360 * math.sin(op))]), paint("#4a1a42"))
        circle(c, x - 30, 610, 30, "#ffffff"); circle(c, x - 20, 610, 15, INK); circle(c, x + 80, 590, 30, "#ffffff"); circle(c, x + 90, 590, 15, INK)
        if g < 1: microbe(c, bx, by, 82, t, 1 - g)
        mito(c, x + 130 - 110 * g, 820 + 40 * g, 105, t, 1, 6 * math.sin(t * 2), a=g)
        CH(c, "BACTERIUM", min(bx, 860), by - 130, pop(t, .2) * (1 - pop(t, L(.5), .2)), 36, dot="#7ee081"); TX(c, "MOVED IN. STAYED.", 540, 1085, 92, LIME, pop(t, L(.72)), st=INK)
    elif m == "mars":
        fill_bg(c, W, H, "#070a1c", "#1a1338"); stars(c, W, H, t, 1, seed=12, drift=(-8, 4)); M.mars(c, 850, 560, 150, t * 4); q = ease(t / S.dur); x, y = lerp(200, 470, q), lerp(900, 700, q); rng = random.Random(6)
        for k in range(16):
            ph = (rng.random() + t * (.35 + .3 * rng.random())) % 1; x0 = rng.uniform(100, 1400); xx, yy = x0 - 1200 * ph, 260 + 1000 * ph; line(c, xx, yy, xx + 90, yy - 75, ("#b58cff", "#7fd8ff", "#ffffff")[k % 3], 7, .75 * math.sin(3.14 * ph))
        ship(c, x, y, 100, 52); p = pop(t, L(.25)); ix, iy, r = 790, 905, 165
        if p > 0: line(c, x + 20, y + 20, ix - 90, iy - 90, "#ffffff", 5, .6 * p); circle(c, ix, iy, r * eback(p), TEALD); circle(c, ix, iy, r * eback(p), "#ffffff", 1, stroke=8); d = ease(prog(t, L(.38), .8)); mito(c, ix, iy, 105 * p, t, 1 - .9 * d, 5 * math.sin(t * 9) * (1 - d)); cracks(c, ix + 20, iy - 10, 80, .8 * d)
        CH(c, "SPACE RADIATION", 300, 480, pop(t, L(.2)), 38, dot="#b58cff"); CH(c, "NASA'S PLAN: MITOMARS", 290, 1108, pop(t, L(.66)), 32, bg="#e2503c")
    elif m == "pack":
        tissue(c, t); h = pop(t, L(.46), .35)
        if h < 1:
            with Layer(c, 1 - h):
                q = ease(prog(t, L(.36), .3)); rrect(c, 170, 680, 740, 400, 40, "#e9e4d6"); rrect(c, 170, 680, 740, 400, 40, INK, 1, stroke=10); rrect(c, 210, 720, 660, 320, 26, "#12424a")
                for k in range(6): mito(c, 330 + (k % 3) * 210, 800 + (k // 3) * 160, 78 * eback(pop(t, .1 + .1 * k, .3)) if t > .1 + .1 * k else 0, t, 1, 0)
                lid = lerp(0, 1, q); rrect(c, 170, 680 - 210 * (1 - lid) - 20, 740, 60 + 360 * lid, 40, "#f4f1ea"); rrect(c, 170, 680 - 210 * (1 - lid) - 20, 740, 60 + 360 * lid, 40, INK, 1, stroke=10)
                if lid > .9: text(c, "MY SPARES", 540, 870, 100, "#e2503c", w=900)
        if h > 0:
            with Layer(c, h):
                f = ease(prog(t, L(.72), .9)); cellb(c, 690, 780, 290, t, sick=1 - f); cracks(c, 760, 720, 150, .7 * (1 - f)); mito(c, 590, 900, 62, t, .1 + .9 * f, 20); mito(c, 810, 890, 62, t, .1 + .9 * f, -25)
                c.save(); c.translate(250, 560); c.rotate(38); rrect(c, -190, -48, 300, 96, 18, "#dff3f7", .9); rrect(c, -190, -48, 300, 96, 18, INK, 1, stroke=8); px = lerp(-170, 50, f); rect(c, px, -40, 100 - px, 80, "#ffb59e", .9); rect(c, -290 + 200 * f, -12, 110 + px + 180 - 200 * f, 24, "#8a93a8"); rect(c, -310 + 200 * f, -46, 26, 92, "#8a93a8"); rect(c, 108, -14, 30, 28, "#8a93a8"); line(c, 138, 0, 250, 0, "#d8dbe6", 9, cap="butt"); c.restore()
                for k in range(3): a_ = clamp(f * 1.5 - k * .2); mito(c, lerp(450, 640 + 50 * k, a_), lerp(715, 640 + 80 * k, a_), 50, t, 1, 20, a=clamp(a_ * 6))
        CH(c, "SAVED BEFORE LAUNCH", 540, 385, pop(t, .2) * (1 - h), 42, dot=LIME); CH(c, "HURT CELLS, FRESH POWER", 540, 1095, pop(t, L(.76)), 42, dot=LIME)
    elif m == "guide":
        tissue(c, t); q = ease(prog(t, .2, L(.46) - .2)); cellb(c, 800, 690, 200, t, sick=1 - .9 * pop(t, L(.5), .6))
        for k, (dx, dy) in enumerate(((-195, -70), (-205, 20), (-170, 110))): c.save(); c.translate(800 + dx, 690 + dy); line(c, 0, 0, -36, 0, "#ffe27a", 14); circle(c, -40, 0, 15, "#ffe27a"); c.restore()
        for k in range(3): f = clamp(q * 1.25 - .12 * k); x = lerp(90, 520 - 20 * (k % 2), f); y = lerp(900 - 130 * k, 790 - 110 * k, f) + 20 * math.sin(f * 9 + k); mito(c, x, y, 80, t, 1, 8 * math.sin(t * 2 + k), ab=True)
        CH(c, "ANTIBODIES = ADDRESS LABELS", 540, 440, pop(t, L(.05)), 40, dot="#ffe27a")
        for k, (lab, t0, colr, mk) in enumerate((("LAB CELLS", L(.55), "#2fb46a", "TRIED"), ("MICE", L(.84), "#d99a1f", "NEXT"), ("PEOPLE", L(.93), "#7a5a8a", "NOT YET"))):
            p = pop(t, t0, .3); x = 200 + 340 * k
            if p > 0: k_ = eback(p); c.save(); c.translate(x, 1040); c.scale(k_, k_); rrect(c, -152, -72, 304, 144, 24, INK, .92); rrect(c, -152, -72, 304, 144, 24, colr, 1, stroke=7); text(c, lab, 0, -24, fit(lab, 260, 44, 900), "#ffffff", w=900); text(c, mk, 0, 30, 40, mix(colr, "#ffffff", .35), w=900); c.restore()
    elif m == "heart":
        tissue(c, t, 1); b = 1 + .05 * max(0, math.sin(t * 5)) ** 3; f = ease(prog(t, L(.3), L(.75) - L(.3))); s = 300 * b
        import mc; p = mc.heart_path(540, 830, s * 1.02); glow(c, 540, 740, 520, "#ff5a6e", .35 + .3 * f); c.drawPath(p, paint(mix("#8a5566", "#ef4a5e", .25 + .75 * f))); c.drawPath(p, paint(INK, 1, stroke=12)); q = skia.Path(); q.moveTo(380, 640); q.quadTo(400, 580, 455, 575); c.drawPath(q, paint("#ffffff", .5, stroke=20))
        for k in range(9): a_ = clamp(f * 1.9 - k * .1); an = k * .698 + .4; mito(c, 540 + math.cos(an) * lerp(660, 150, ease(a_)), 735 + math.sin(an) * lerp(660, 110, ease(a_)), 52, t, 1, k * 40 % 70 - 35, face=False, a=clamp(a_ * 5))
        CH(c, "BOSTON · SINCE 2014", 540, 470, pop(t, .15), 42, dot=LIME); stamp(c, "STILL AN EXPERIMENT", 540, 1065, pop(t, L(.72), .25), 1, GOLD, -4, 72)

# ================================================================= END
def ex14_end(c, W_, H_, t, S):
    o = S.opts; L = LT(S)
    if o["look"] == "rain":
        grad(c, W, H, [(0, "#27363f"), (.55, "#5f7a80"), (.56, "#3d5a48"), (1, "#16241f")]); R.deck(c, t, 330, 190); R.rings(c, t, 60, 1020, 1120, 1750, 12, 1.6); R.you(c, 500, 1120, 470, "hold", t, umb=GOLD); R.frog(c, 850, 1115, 120, t, max(0, math.sin(t * 2.2)) if math.sin(t * 2.2) > 0 else 0); R.rain(c, t, 1.3)
    else:
        fill_bg(c, W, H, "#1a0f26", "#3a1420"); stars(c, W, H, t, 1, seed=14, drift=(-6, 0)); M.mars(c, 540, 1500, 760, t * 2); M.suit(c, 400, 830, 300, wave=1.0); p = eback(pop(t, L(.35))) if t > L(.35) else 0
        if p: M.bug(c, 740, 860 - 60 * p, 90 * p, t, awake=1.0)
    TX(c, o["top"], 540, 270, 100, "#ffffff", eout(t / .3), st=INK); CH(c, "FULL VIDEO ON THE CHANNEL", 540, 400, pop(t, L(.5)), 44, bg=ACCENT, fg=INK, a=1)

SCENES = {"ex14_eclipse": ex14_eclipse, "ex14_mito": ex14_mito, "ex14_end": ex14_end}
