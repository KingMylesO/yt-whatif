"""Batch 13 scenes: What If Another Galaxy Hit the Milky Way? (+ teaser and "Earth inside a nebula" Shorts).

Look "two swarms": every galaxy is thousands of glowing points, TEAL/violet for ours and EMBER for the intruder, on ink violet.
The collisions are real toy simulations (Toomre-style test particles around two softened, sinking centres), computed once and cached
in build/gx13_sim_*.npy. Points are splatted into a half-size HDR buffer with bloom (glowpts), so a 30k-point galaxy costs ~20 ms.
Motif: the DECKCHAIR (your front-row seat) and the GALACTIC-YEAR dial (one lap of the Sun = ~230 million years).
Long-form panels are one per narration line: fn(c, t, L) on 1920x1080, L(f) = time at fraction f of that line. Shorts draw natively.
"""
import os
import numpy as np, cv2
from common2 import *
import scenes_b3_kit as kit
import geo
cv2.setNumThreads(1)

VW, VH = 1920, 1080
INK_T, INK_B = "#070414", "#1d1142"; TEAL = "#4fe0cf"; TEAL_D = "#146a72"; EMBER = "#ff8a3d"; EMBER_D = "#a63c12"; PINK = "#ff5f9e"
PALE = "#ece6ff"; VIO = "#8d6bff"; CHIP = "#1a0f3d"; DEEP = "#0a0520"; PAL = dict(accent=ACCENT, chip=CHIP, title2=ACCENT)
LIN = skia.SamplingOptions(skia.FilterMode.kLinear); LAPG = 0.23
_ST = dict(w=VW)

def buf(W, H, opaque=False):
    """BGRA surface: skia's fast blitters only work there (4x quicker than the renderer's own RGBA canvas), so every scene draws into one"""
    return skia.Surface.MakeRaster(skia.ImageInfo.Make(int(W), int(H), skia.kBGRA_8888_ColorType, skia.kOpaque_AlphaType if opaque else skia.kPremul_AlphaType))
_BF = {}
def buffered(f):
    def g(c, W, H, t, S):
        W, H = int(W), int(H); k = (W, H)
        if k not in _BF: _BF[k] = buf(W, H, True)
        cc = _BF[k].getCanvas(); n = cc.save(); _ST["w"] = VW if W > H else W; f(cc, W, H, t, S); cc.restoreToCount(n); _BF[k].draw(c, 0, 0)
    return g
def C(c, s, x, y, p, size=38, maxw=1500, **kw):
    if p <= 0: return
    w_ = _ST["w"]; maxw = min(maxw, w_ - 60); kw.setdefault("bg", CHIP); kw.setdefault("a", 0.92)
    width = lambda z: tw(s, z * 1.15, 700, "Inter") + 2 * z * 1.15 * 0.62 + (z * 1.035 if kw.get("dot") else 0)
    while width(size) > maxw and size > 12: size *= 0.96
    wd = width(size); al = kw.get("align", "c"); left = x - wd / 2 if al == "c" else (x if al == "l" else x - wd)
    x += max(0, 24 - left) - max(0, left + wd - (w_ - 24)); chip(c, s, x, y, p, size, **kw)
def CA(c, s, x, y, p, size=42, colr=TEAL, **kw): C(c, s, x, y, p, size, bg=colr, fg=DEEP, a=1, **kw)
def RM(c, x, y, p, size=34, s="OUR ROUGH MATH"): C(c, s, x, y, p, size, dot=ACCENT)
def T(c, s, x, y, size, colr="#ffffff", a=1.0, maxw=1500, w=900, align="c", stroke=None):
    if a <= 0.003: return
    sz = fit(s, maxw, size, w); text(c, s, x, y, sz, colr, clamp(a), w=w, align=align, shadow=8, stroke=sz * 0.12 if stroke is None else stroke, stroke_col=DEEP)
def glow(c, x, y, r, colr, a, r0=0.0):
    if a <= 0.003 or r < 1: return
    c.drawCircle(x, y, r, paint(shader=rad(x, y, r, [(0, colr, a), (r0, colr, a), (r0 + (1 - r0) * 0.45, colr, a * 0.36), (1, colr, 0)])))

# ------------------------------------------------------------------ backgrounds
@lru_cache(maxsize=8)
def sky_img(W, H, top, bot, seed, dens):
    s = buf(W, H, True); c = s.getCanvas(); fill_bg(c, W, H, top, bot); c.drawImage(star_image(W, H, seed, dens), 0, 0); return s.makeImageSnapshot()
def ink(c, W, H, t, seed=131, dens=0.8, top=INK_T, bot=INK_B, v=5):
    """star field; two copies side by side so it can drift for ever at whole pixels"""
    im = sky_img(int(W), int(H), top, bot, seed, dens); o = int(t * v) % int(W); c.drawImage(im, -o, 0); c.drawImage(im, W - o, 0)
    rng = random.Random(seed)
    for i in range(14): circle(c, rng.random() * W, rng.random() * H, 2.4, "#ffffff", 0.5 + 0.5 * math.sin(t * rng.uniform(1.5, 3.5) + i))

# ------------------------------------------------------------------ glowing points
def glowpts(c, W, H, items, gain=1.0, bloom=1.0, a=1.0, q=2, fine=1.0, bc=2.2, bw=9):
    """items: [(x, y, rgb(n,3), weight(n or scalar))] in canvas pixels -> additive splat, bloom, tone map; only the used box is drawn"""
    if a <= 0.004: return
    w, h = int(W) // q, int(H) // q; got = []
    for x, y, col_, wt in items:
        m = np.flatnonzero((x > 0) & (y > 0) & (x < w * q) & (y < h * q))
        if len(m): got.append(((x[m] / q).astype(np.int32), (y[m] / q).astype(np.int32), col_[m] * (wt[m, None] if isinstance(wt, np.ndarray) else wt)))
    if not got: return
    ix, iy, cw = (np.concatenate(v) for v in zip(*got)); pad = 92 if bloom else 2
    x0, y0 = max(0, int(ix.min()) - pad) // 4 * 4, max(0, int(iy.min()) - pad) // 4 * 4; x1, y1 = min(w, int(ix.max()) + pad), min(h, int(iy.max()) + pad); bwid, bh = (x1 - x0 + 3) // 4 * 4, (y1 - y0 + 3) // 4 * 4
    k = (iy - y0) * bwid + ix - x0; F = cv2.merge([np.bincount(k, cw[:, j], bh * bwid).astype(np.float32).reshape(bh, bwid) for j in range(3)])
    S = cv2.GaussianBlur(F, (3, 3), 0.75) * (1.7 * fine)
    if bloom:
        d = cv2.resize(F, (bwid // 4, bh // 4), interpolation=cv2.INTER_AREA); d = cv2.addWeighted(cv2.GaussianBlur(d, (0, 0), bc), 1.5 * bloom, cv2.GaussianBlur(d, (0, 0), bw), 1.1 * bloom, 0)
        cv2.add(S, cv2.resize(d, (bwid, bh), interpolation=cv2.INTER_LINEAR), S)
    S = cv2.convertScaleAbs(cv2.exp(cv2.multiply(S, (-gain,) * 3)), alpha=-255, beta=255)
    r_, g_, b_ = cv2.split(S); out = cv2.merge([b_, g_, r_, cv2.max(cv2.max(r_, g_), b_)])
    im = skia.Image.fromarray(out, skia.kBGRA_8888_ColorType, skia.kPremul_AlphaType, copy=False); p = skia.Paint(); p.setAlphaf(clamp(a))
    c.save(); c.scale(q, q); c.drawImage(im, x0, y0, LIN, p); c.restore()

def cam(P, cx, cy, s, yaw=0.0, pitch=0.0, roll=0.0, d=5.0, off=(0, 0, 0)):
    """rotate about z (yaw), tip away (pitch, 0 = face-on), roll on screen; degrees. -> x, y pixels"""
    a, b, g = (math.radians(v) for v in (yaw, pitch, roll)); X, Y, Z = P[:, 0] - off[0], P[:, 1] - off[1], P[:, 2] - off[2]
    x = X * math.cos(a) - Y * math.sin(a); y = X * math.sin(a) + Y * math.cos(a); y2 = y * math.cos(b) - Z * math.sin(b); z2 = y * math.sin(b) + Z * math.cos(b)
    k = s * d / np.maximum(d + z2, 0.3); x, y2 = x * k, y2 * k
    return cx + x * math.cos(g) - y2 * math.sin(g), cy + x * math.sin(g) + y2 * math.cos(g)

RAMPS = {"teal": [(0, (1.0, .90, .72)), (.16, (.95, .86, .85)), (.34, (.36, .86, .84)), (.7, (.30, .55, 1.0)), (1, (.50, .32, .95))],
         "ember": [(0, (1.0, .93, .70)), (.16, (1.0, .74, .38)), (.4, (1.0, .45, .16)), (.75, (.95, .25, .18)), (1, (.70, .16, .34))],
         "pale": [(0, (1.0, .92, .76)), (.5, (.92, .78, .72)), (1, (.60, .52, .80))]}
def ramp(r, name):
    st = RAMPS[name]; xs = [q for q, _ in st]; return np.stack([np.interp(r, xs, [v[j] for _, v in st]) for j in range(3)], 1).astype(np.float32)

@lru_cache(maxsize=12)
def spiral(name="teal", n=15000, arms=2, seed=1, turns=0.95):
    """-> P(n,3), rgb, weight. Disc radius ~1, thin, with a bulge, dust-dark gaps between arms and pink star nurseries"""
    g = np.random.RandomState(seed); nb = n // 5; nd = n - nb
    r = np.clip(g.gamma(2.0, 0.21, nd), 0, 1.15); arm = g.randint(0, arms, nd) * 2 * np.pi / arms
    sp = 0.20 + 0.25 * g.rand(nd) ** 2; th = arm + turns * 2 * np.pi * np.log(r + 0.12) / math.log(1 / 0.12) * 1.15 + g.randn(nd) * sp / (0.35 + r)
    free = g.rand(nd) < 0.22; th[free] = g.rand(free.sum()) * 6.283
    P = np.stack([r * np.cos(th), r * np.sin(th), g.randn(nd) * 0.018], 1); rgb = ramp(r, name); w = 0.30 + 0.5 * g.rand(nd) ** 6 * 3
    hot = (g.rand(nd) < 0.028) & ~free & (r > 0.2); rgb[hot] = (1.0, .32, .60); w[hot] = 1.5
    B = g.randn(nb, 3) * np.array([0.10, 0.10, 0.07]); rb = np.linalg.norm(B, axis=1)
    return np.vstack([P, B]).astype(np.float32), np.vstack([rgb, ramp(np.clip(rb * 0.8, 0, 1), name)]), np.concatenate([w, np.full(nb, 0.30)]).astype(np.float32)

@lru_cache(maxsize=12)
def ball(name="ember", n=5000, seed=2, core=0.28):
    g = np.random.RandomState(seed); v = g.randn(n, 3); v /= np.linalg.norm(v, axis=1)[:, None]; u = g.rand(n); r = core * np.sqrt(1 / np.maximum(u ** (-2 / 3) - 1, 0.03)); r = np.minimum(r, 1.3)
    return (v * r[:, None]).astype(np.float32), ramp(np.clip(r, 0, 1), name), (0.25 + 0.9 * g.rand(n) ** 5).astype(np.float32)

def galaxy(c, W, H, t, x, y, s, name="teal", spin=8, pitch=55, roll=-20, a=1.0, gain=1.0, n=15000, extra=(), bloom=1.0, seed=1):
    P, rgb, w = spiral(name, n, seed=seed); X, Y = cam(P, x, y, s, t * spin, pitch, roll); glowpts(c, W, H, [(X, Y, rgb, w)] + list(extra), gain=gain * min(1.6, (s / 330) ** 0.9 + 0.15), a=a, bloom=bloom)
def gitem(t, x, y, s, name="teal", spin=8, pitch=55, roll=-20, k=1.0, n=9000, seed=1):
    """like galaxy() but returns an item for a shared glowpts call"""
    P, rgb, w = spiral(name, n, seed=seed); X, Y = cam(P, x, y, s, t * spin, pitch, roll); return X, Y, rgb, w * (k * min(1.6, (s / 330) ** 1.3 + 0.03) * 15000 / n)
def bitem(t, x, y, s, name="ember", k=1.0, n=5000, sq=1.0, roll=0, seed=2):
    P, rgb, w = ball(name, n, seed); X, Y = cam(P * np.array([1, sq, 1], np.float32), x, y, s, 0, 0, roll); return X, Y, rgb, w * k * min(1.5, (s / 220) ** 1.4 + 0.03)

# ------------------------------------------------------------------ toy collisions
NF = 220
def _run(kind):
    """test particles around two softened centres that sink together. kind A: Andromeda-size, kind B: small galaxy falling in"""
    g = np.random.RandomState(5); n1, n2 = (13000, 13000) if kind == "A" else (15000, 7000)
    M = (1.0, 1.25) if kind == "A" else (1.0, 0.16); size = (1.0, 1.15) if kind == "A" else (1.0, 0.42)
    def acc(d, m, s):  # bulge + halo
        r2 = (d * d).sum(-1, keepdims=True); return -m * d * (0.16 * (r2 + (0.10 * s) ** 2) ** -1.5 + 0.84 * (r2 + (0.75 * s) ** 2) ** -1.5)
    def disc(n, m, s, ang, tilt):
        r = np.clip(g.gamma(2.0, 0.22, n), 0.02, 1.2) * s; th = g.rand(n) * 6.283; P = np.stack([r * np.cos(th), r * np.sin(th), g.randn(n) * 0.015], 1)
        v = np.sqrt(np.linalg.norm(acc(P * [1, 1, 0], m, s), axis=1) * r); V = np.stack([-v * np.sin(th), v * np.cos(th), 0 * v], 1) + g.randn(n, 3) * 0.05 * v[:, None]
        a, b = math.radians(ang), math.radians(tilt); Rx = np.array([[1, 0, 0], [0, math.cos(b), -math.sin(b)], [0, math.sin(b), math.cos(b)]]); Rz = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])
        return P @ (Rz @ Rx).T, V @ (Rz @ Rx).T, r / s
    p1, v1, r1 = disc(n1, M[0], size[0], 20, 12 if kind == "A" else 0)
    p2, v2, r2 = disc(n2, M[1], size[1], 70, 62)
    c1, c2 = (np.array([[-1.7, -0.35, 0.0]]), np.array([[1.7, 0.35, 0.25]])) if kind == "A" else (np.zeros((1, 3)), np.array([[2.3, 0.5, 0.9]]))
    u1, u2 = (np.array([[0.50, 0.02, 0.0]]), np.array([[-0.40, -0.02, -0.03]])) if kind == "A" else (np.zeros((1, 3)), np.array([[-0.55, 0.13, -0.18]]))
    P = np.vstack([p1 + c1, p2 + c2]); V = np.vstack([v1 + u1, v2 + u2]); dt = 0.02; sub = 5 if kind == "A" else 5; out = np.zeros((NF, n1 + n2, 3), np.float32); cen = np.zeros((NF, 2, 3), np.float32)
    def ca():
        d = c1 - c2; r = float(np.linalg.norm(d)); f = 1.1 / (1 + (r / 0.55) ** 2) * (1.0 if kind == "A" else 0.9); rel = u1 - u2
        return acc(d, M[1], size[1]) - f * rel * M[1] / sum(M), acc(-d, M[0], size[0]) + f * rel * M[0] / sum(M)
    A = acc(P - c1, M[0], size[0]) + acc(P - c2, M[1], size[1])
    for k in range(NF):
        out[k] = P; cen[k, 0], cen[k, 1] = c1[0], c2[0]
        for _ in range(sub):
            V += A * dt / 2; P += V * dt; a1, a2 = ca(); u1 = u1 + a1 * dt; u2 = u2 + a2 * dt; c1 = c1 + u1 * dt; c2 = c2 + u2 * dt
            A = acc(P - c1, M[0], size[0]) + acc(P - c2, M[1], size[1]); V += A * dt / 2
    rgb = np.vstack([ramp(np.clip(r1, 0, 1), "teal"), ramp(np.clip(r2, 0, 1), "ember")]); w = (0.28 + 1.2 * g.rand(n1 + n2) ** 6).astype(np.float32)
    return out, cen, rgb, w
_SIM = {}
def sim(kind):
    if kind not in _SIM:
        f = f"/home/claude/proj/build/gx13_sim_{kind}.npz"
        if not os.path.exists(f):
            r = _run(kind); tmp = f"{f}.{os.getpid()}.npz"; np.savez(tmp, *r); os.replace(tmp, f)
        z = np.load(f); _SIM[kind] = [z[k] for k in z.files]
    return _SIM[kind]
def simP(kind, f):
    o, cen, rgb, w = sim(kind); x = clamp(f) * (NF - 1); i = min(int(x), NF - 2); q = x - i; return o[i] * (1 - q) + o[i + 1] * q, cen[i] * (1 - q) + cen[i + 1] * q, rgb, w
def crash(c, W, H, f, cx, cy, s, yaw=0, pitch=40, roll=0, kind="A", gain=1.0, a=1.0, extra=(), burst=0.0, bloom=1.0):
    """draw the collision at sim fraction f. -> screen position of both centres"""
    P, cen, rgb, w = simP(kind, f)
    if kind == "B": P = P - cen[0]; cen = cen - cen[0]
    if burst > 0: rgb = rgb * (1 - 0.45 * burst) + np.array([.55, .75, 1.0], np.float32) * 0.45 * burst; w = w * (1 + 0.5 * burst)
    X, Y = cam(P, cx, cy, s, yaw, pitch, roll); glowpts(c, W, H, [(X, Y, rgb, w)] + list(extra), gain=gain, a=a, bloom=bloom)
    x, y = cam(cen, cx, cy, s, yaw, pitch, roll); return (x[0], y[0]), (x[1], y[1])

# ------------------------------------------------------------------ textures and props
def noise(W, H, seed, base=3, octs=5, gain=0.55):
    g = np.random.RandomState(seed); v = np.zeros((H, W), np.float32); amp = 1.0
    for o in range(octs):
        n = base * 2 ** o; v += amp * cv2.resize(g.rand(max(2, int(n * H / W) + 2), n + 2).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC); amp *= gain
    v -= v.min(); return v / v.max()
def to_img(rgb, al):
    al = np.clip(al, 0, 1)[..., None]; o = np.concatenate([np.clip(rgb[..., ::-1], 0, 1) * al, al], 2); return skia.Image.fromarray((o * 255).astype(np.uint8).copy(), skia.kBGRA_8888_ColorType, skia.kPremul_AlphaType)
@lru_cache(maxsize=12)
def puff(colr, colr2, seed, n=640):
    """one ragged gas cloud on transparent"""
    y, x = np.mgrid[-1:1:n * 1j, -1:1:n * 1j].astype(np.float32); v = noise(n, n, seed, 3, 6); r = np.sqrt(x * x + y * y); al = np.clip(1.25 - r * 1.35 + (v - 0.5) * 1.1, 0, 1) ** 1.4 * np.clip((1 - r) * 5, 0, 1)
    q = np.clip(noise(n, n, seed + 9, 4, 5) * 1.5 - 0.25, 0, 1)[..., None]; A, B = (np.array(rgb(z), np.float32) / 255 for z in (colr, colr2)); return to_img(A * (1 - q) + B * q, al * 0.92)
def put(c, im, x, y, w, h=None, a=1.0, rot=0.0):
    if a <= 0.004: return
    p = skia.Paint(); p.setAlphaf(clamp(a)); h = h or w * im.height() / im.width(); c.save(); c.translate(x, y); c.rotate(rot); c.scale(w / im.width(), h / im.height()); c.drawImage(im, -im.width() / 2, -im.height() / 2, LIN, p); c.restore()

@lru_cache(maxsize=3)
def nebsky(W, H, kind):
    """opaque nebula skies: 'photo' (what a long exposure shows), 'eye' (a pale haze), 'dust' (dark cloud with alpha)"""
    v, u, z = noise(W, H, 31, 3, 7, 0.6), noise(W, H, 52, 4, 6), noise(W, H, 77, 2, 5)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); wx, wy = (noise(W, H, q, 2, 4) - 0.5 for q in (61, 62)); v, u, z = (cv2.remap(q, xx + wx * 0.55 * W, yy + wy * 0.55 * W, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT) for q in (v, u, z))
    if kind == "dust": return to_img(np.ones((H, W, 3), np.float32) * np.array([.045, .03, .05], np.float32), np.clip(0.93 + 0.12 * v, 0, 1))
    st = np.array([[.05, .02, .16], [.32, .06, .38], [.95, .22, .45], [1.0, .62, .36], [1.0, .92, .74]], np.float32); q = np.clip((v * 0.75 + u * 0.35 - 0.18) * 1.15, 0, 1) * 4
    I = np.stack([np.interp(q, range(5), st[:, j]) for j in range(3)], 2).astype(np.float32); te = np.clip(z * 2.4 - 1.25, 0, 1)[..., None]; I = I * (1 - te * .75) + np.array([.12, .62, .72], np.float32) * te * .75; I *= np.clip(1.25 - np.clip(noise(W, H, 91, 4, 6) * 2.6 - 1.45, 0, 1), 0.12, 1)[..., None]
    if kind == "eye": I = I.mean(2, keepdims=True) * np.array([.23, .255, .26], np.float32) + np.array([.03, .025, .06], np.float32)
    return to_img(I, np.ones((H, W), np.float32))

def seat(c, x, y, s, t, a=1.0, scarf=False, flip=1):
    """you, in the front-row deckchair, looking up. (x, y) = ground under the middle, s = height of the backrest"""
    if a <= 0: return
    with Layer(c, a):
        c.save(); c.translate(x, y); c.scale(flip * s / 100, s / 100); wood = "#c98a4b"
        oval(c, 6, 0, 92, 7, "#000000", 0.45)
        line(c, -62, -100, 44, 0, wood, 6); line(c, 62, -40, -40, 0, wood, 6); line(c, -40, -56, 70, -40, wood, 5)
        sl = skia.Path(); sl.moveTo(-62, -98); sl.quadTo(-20, -18, 62, -42); c.drawPath(sl, paint("#fff1d8", 1, stroke=11, cap="butt")); c.drawPath(sl, paint(EMBER, 1, stroke=11, cap="butt", dash=([13, 13], 0)))
        line(c, 22, -46, 62, -56, "#2b2f63", 13); line(c, 62, -56, 92, -22, "#2b2f63", 11); oval(c, 98, -19, 12, 6, "#ffffff")  # legs
        line(c, -36, -80, 16, -44, TEAL_D, 26); line(c, -26, -76, 12, -78 - 2 * math.sin(t * 1.6), "#1f8f94", 9); rrect(c, 9, -92 - 2 * math.sin(t * 1.6), 13, 15, 3, "#fff1d8"); line(c, 23, -86 - 2 * math.sin(t * 1.6), 23, -82 - 2 * math.sin(t * 1.6), "#fff1d8", 3)
        for k in range(2): q = (t * 0.5 + k * 0.5) % 1; circle(c, 15 + 3 * math.sin(q * 6 + k), -97 - 16 * q, 2.5 + 2 * q, "#ffffff", 0.35 * (1 - q))
        c.save(); c.translate(-47, -100); c.rotate(-24 + 3 * math.sin(t * 0.7)); circle(c, 0, 0, 15, "#8a5a3c"); hp = skia.Path(); hp.addArc(skia.Rect.MakeLTRB(-16.5, -17, 16, 14), 120, 190); hp.close(); c.drawPath(hp, paint("#1d1420")); circle(c, 9, -3, 1.8, "#1d1420"); circle(c, 15, 1, 2.6, "#7a4d32"); c.restore()
        if scarf: line(c, -44, -86, -28, -82, PINK, 9); line(c, -40, -84, -58 + 4 * math.sin(t * 3), -58, PINK, 7)
        c.restore()

@lru_cache(maxsize=6)
def ground_img(W, H, kind, k):
    """bottom of the frame, transparent above. town roofs or the ship's viewing deck. k = scale"""
    s = buf(W, H); c = s.getCanvas(); c.clear(skia.ColorTRANSPARENT); rng = random.Random(8)
    if kind == "town":
        hills(c, W, 0.80 * H, 26 * k, "#130a35", 5, H=H)
        x = -20
        while x < W + 40:
            w, h = rng.uniform(80, 150) * k, rng.uniform(50, 130) * k; b = 0.87 * H; colr = "#0d0628"; rect(c, x, b - h, w, H, colr)
            if rng.random() < 0.7: c.drawPath(poly([(x - 8 * k, b - h), (x + w / 2, b - h - 42 * k), (x + w + 8 * k, b - h)]), paint(colr))
            for q in range(3):
                if rng.random() < 0.5: rect(c, x + w * (0.18 + 0.27 * q), b - h + 22 * k, 13 * k, 17 * k, "#ffca7a", 0.85)
            x += w + rng.uniform(4, 60) * k
        c.drawRect(skia.Rect.MakeLTRB(0, 0.86 * H, W, H), paint(shader=lin(0, 0.86 * H, 0, H, [(0, "#0a0422", 1), (1, "#04020f", 1)])))
    elif kind == "sea":
        c.drawRect(skia.Rect.MakeLTRB(0, 0.70 * H, W, H), paint(shader=lin(0, 0.7 * H, 0, H, [(0, "#2a6f8f", 1), (1, "#0a2038", 1)])))
    else:
        y0 = 0.80 * H
        c.drawRect(skia.Rect.MakeLTRB(0, y0, W, H), paint(shader=lin(0, y0, 0, H, [(0, "#2a2160", 1), (1, "#0c0726", 1)]))); rect(c, 0, y0, W, 10 * k, "#7f74c9"); rect(c, 0, y0 + 10 * k, W, 5 * k, TEAL, 0.8)
        for i in range(-8, 9): line(c, W / 2 + i * 0.07 * W, y0 + 15 * k, W / 2 + i * 0.19 * W, H, "#6a5fb5", 2 * k, 0.35)
        for xx in (0, 1): X = xx * W; rect(c, X - 24 * k, 0, 48 * k, y0, "#1b1446"); rect(c, X + (24 if xx == 0 else -28) * k, 0, 4 * k, y0, "#7f74c9", 0.7)
        rect(c, 0, 0, W, 26 * k, "#1b1446"); rect(c, 0, 26 * k, W, 4 * k, "#7f74c9", 0.7)
    return s.makeImageSnapshot()
def ground(c, W, H, kind="town", dy=0, a=1.0): put(c, ground_img(int(W), int(H), kind, min(W, H) / 1080 * (1.25 if H > W else 1)), W / 2, H / 2 + dy, W, H, a)

# ------------------------------------------------------------------ the sky from the ground, by date
@lru_cache(maxsize=1)
def band(n=20000):
    g = np.random.RandomState(12); u = np.where(g.rand(n) < 0.3, g.randn(n) * 0.22, g.uniform(-1.5, 1.5, n)); th = 0.042 + 0.07 * np.exp(-(u / 0.33) ** 2); v = g.randn(n) * th
    rift = np.abs(v - 0.018 * np.sin(u * 7) - 0.012 * np.sin(u * 17 + 1)) < 0.020 + 0.012 * np.sin(u * 11); keep = ~rift | (g.rand(n) < 0.22); u, v = u[keep], v[keep]
    col_ = ramp(np.clip(np.abs(u) * 0.75 + 0.14, 0, 1), "teal"); return u.astype(np.float32), v.astype(np.float32), col_, (0.22 + 0.9 * g.rand(len(u)) ** 7).astype(np.float32)
@lru_cache(maxsize=1)
def nurseries(n=3600):
    """star-forming clumps for the starburst sky: (u, v, which plane, rgb, w)"""
    g = np.random.RandomState(21); m = 46; cu, cv, pl = g.uniform(-1.05, 1.05, m), g.randn(m) * 0.07, g.randint(0, 2, m); k = g.randint(0, m, n); sz = g.uniform(0.012, 0.05, m)
    u, v = cu[k] + g.randn(n) * sz[k], cv[k] + g.randn(n) * sz[k] * 0.8; blue = g.rand(n) < 0.33; col_ = np.where(blue[:, None], [[.55, .8, 1.0]], [[1.0, .26, .55]]).astype(np.float32); return u, v, pl[k], col_, np.where(blue, 1.7, 0.75).astype(np.float32)
def key(g, ks): return float(np.interp(g, [k for k, _ in ks], [v for _, v in ks]))

def nightsky(c, W, H, t, g, gr="town", lmc=0.0, gain=1.0, a_band=1.0, cy=0.37, bg=True, dy=0, k=None):
    """what you'd see, g billion years from now (order of events after NASA's 2012 illustration sequence)"""
    k = k or (W / 1920 if W > H else 0.92); ox, oy = W / 2, cy * H
    b = key(g, [(3.7, 0), (3.9, 1), (4.1, 0.75), (4.6, 0)])
    if bg: ink(c, W, H, t, 133, 0.9, mix(INK_T, "#1a0626", b), mix("#24164f", "#5a1a4c", b * 0.7), v=3)
    it = []; wb = key(g, [(4.2, 1), (5.0, 0.35), (6.2, 0)]) * a_band; r1, r2 = math.radians(-27), math.radians(38 + 3 * math.sin(t * 0.1)); warp = key(g, [(3.85, 0), (4.1, 0.16), (5, 0.3)])
    if wb > 0.02:
        u, v, col_, w = band(); vv = v * (1 + b * 0.5) + warp * 0.6 * u ** 3; L_ = 1150 * k; it.append((ox + (u * math.cos(r1) - vv * math.sin(r1)) * L_, oy + (u * math.sin(r1) + vv * math.cos(r1)) * L_, col_, w * wb * 1.5))
    S = key(g, [(0, 34), (2, 165), (3.75, 640), (3.9, 760), (4.1, 860), (5, 900)]) * k; wA = key(g, [(4.1, 1), (4.9, 0.12), (5.6, 0)]); ax = lerp(0.30 * W, ox, clamp(g / 3.75)); ay = lerp(0.24 * H, oy, clamp(g / 3.75))
    if wA > 0.02:
        P, rgb, w = spiral("ember", 15000, seed=4); X, Y = cam(P, 0, 0, S, 20 + t * 1.2, 74, 0, 6); Y = Y + warp * 1.1 * (X / S) ** 3 * S; it.append((ax + X * math.cos(r2) - Y * math.sin(r2), ay + X * math.sin(r2) + Y * math.cos(r2), rgb, w * wA * min(1.35, (S / 300) ** 1.25 + 0.012)))
    if b > 0.02:
        u, v, pl, col_, w = nurseries(); an = np.where(pl == 0, r1, r2); L_ = np.where(pl == 0, 1000 * k, 900 * k); it.append((ox + (u * np.cos(an) - v * np.sin(an)) * L_, oy + (u * np.sin(an) + v * np.cos(an)) * L_, col_, w * b * (1.25 + 0.15 * math.sin(t * 2))))
    wl = key(g, [(4.2, 0), (5.1, 1), (6.0, 0.6), (6.8, 0)])
    if wl > 0.02:
        for sg, nm in ((-1, "teal"), (1, "ember")): it.append(bitem(t, ox + sg * key(g, [(5.1, 300), (6.8, 40)]) * k, oy + sg * 46 * k, 330 * k, nm, wl * 1.0, sq=0.8, roll=20, seed=3 + sg))
        it.append(bitem(t, ox, oy, 900 * k, "pale", 0.35 * wl, 7000, 0.6))
    we = key(g, [(5.6, 0), (7, 1)])
    if we > 0.02: it.append(bitem(t, ox, oy, 720 * k, "pale", we * 1.5, 15000, 0.74, -12, seed=9))
    if lmc: it.append(bitem(t, 0.72 * W, 0.30 * H, 150 * k, "teal", 0.9 * lmc, 4000, 0.55, 30, 6)); it.append(bitem(t, 0.715 * W, 0.295 * H, 60 * k, "pale", 1.2 * lmc, 1200, 0.35, 34, 7))
    glowpts(c, W, H, it, gain=gain * 0.85)
    if we > 0: glow(c, ox, oy, 420 * k, "#fff0cf", 0.45 * we)
    if gr: ground(c, W, H, gr, dy)

@lru_cache(maxsize=12)
def thumb(g, w=440, h=300, gr="town"):
    s = buf(w * 2, h * 2, True); nightsky(s.getCanvas(), w * 2, h * 2, 3.0, g, gr, k=0.62); return s.makeImageSnapshot()

def dial(c, x, y, r, laps, a=1.0):
    """galactic-year dial: the Sun laps the galaxy"""
    circle(c, x, y, r, DEEP, 0.9 * a); circle(c, x, y, r, "#ffffff", 0.25 * a, stroke=max(2, r * 0.05)); circle(c, x, y, r * 0.16, "#ffe2b0", a)
    p = skia.Path(); fr = (laps % 1) if laps % 1 or laps == 0 else 1; p.addArc(skia.Rect.MakeLTRB(x - r * 0.7, y - r * 0.7, x + r * 0.7, y + r * 0.7), -90, 360 * fr); c.drawPath(p, paint(TEAL, a, stroke=r * 0.13)); an = -math.pi / 2 + 2 * math.pi * fr
    glow(c, x + math.cos(an) * r * 0.7, y + math.sin(an) * r * 0.7, r * 0.42, ACCENT, 0.9 * a, 0.2); circle(c, x + math.cos(an) * r * 0.7, y + math.sin(an) * r * 0.7, r * 0.14, ACCENT, a)
def hud(c, g, a=1.0, s=None):
    if a <= 0: return
    rrect(c, 40, 36, 590, 128, 64, DEEP, 0.82 * a); rrect(c, 40, 36, 590, 128, 64, "#ffffff", 0.14 * a, stroke=2); dial(c, 104, 100, 54, max(0, g) / LAPG, a); v = f"+{g:.2f}".rstrip("0").rstrip(".") if g else "TODAY"
    T(c, s or (v + " BILLION YEARS" if g else v), 176, 78, 42, "#ffffff", a, 430, align="l", stroke=0); T(c, f"≈ {g / LAPG:.0f} GALACTIC YEARS" if g > 0.1 else "SUN'S LAP: ≈230 MILLION YEARS", 176, 124, 34, TEAL, a, 430, w=700, align="l", stroke=0)

def run(c, W, H, t, S, fns, hz=None):
    """fns: one panel per narration line (None = the previous panel keeps running); hz(t) -> HUD date"""
    c.save(); c.scale(W / VW, W / VW); st = [(i, f, 0 if i == 0 else S.ls(i) - 0.3) for i, f in enumerate(fns) if f]
    for k, (i, f, t0) in enumerate(st):
        t1 = st[k + 1][2] if k + 1 < len(st) else None
        if t < t0 or (t1 is not None and t >= t1 + 0.4): continue
        n = c.save()
        with Layer(c, ease(prog(t, t0, 0.35)) if k else 1.0): f(c, t, lambda q, j=0, i=i: S.lt(i + j, q))
        c.restoreToCount(n)
    if hz: hud(c, *hz(t))
    c.restore()

def bhole(c, x, y, r, t, colr=EMBER, a=1.0, tilt=0.28, spin=1.0):
    """black hole with a glowing, tilted disc"""
    if a <= 0 or r < 0.5: return
    with Layer(c, a):
        glow(c, x, y, r * 4.2, colr, 0.5, 0.1)
        def half(st, sw):
            for k, (q, w_, cc) in enumerate(((3.0, 0.5, colr), (2.4, 0.55, mix(colr, "#ffffff", 0.35)), (1.85, 0.45, "#fff3d6"))):
                p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x - r * q, y - r * q * tilt, x + r * q, y + r * q * tilt), st, sw); c.drawPath(p, paint(cc, 0.92, stroke=r * w_, cap="butt"))
        half(180, 180); circle(c, x, y, r * 1.18, "#fff3d6"); circle(c, x, y, r * 1.08, "#05020c"); half(0, 180)
        for k in range(5): an = t * spin * (2.2 - 0.2 * k) + k * 1.26; q = 2.0 + 0.25 * k; X, Y = x + math.cos(an) * r * q, y + math.sin(an) * r * q * tilt; (Y > y or abs(X - x) > r * 1.1) and circle(c, X, Y, r * 0.09, "#ffffff", 0.9)
def swirl_bg(c, t, a=0.35, name="teal", x=960, y=540, s=900): galaxy(c, VW, VH, t, x, y, s, name, 3, 60, -20, a, 0.5)
def dash_ring(c, x, y, r, t, colr=ACCENT, a=1.0, w=6): c.drawCircle(x, y, r, paint(colr, a, stroke=w, dash=([r * 0.28, r * 0.17], -t * 30)))
def bez(p0, p1, p2, u): return ((1 - u) ** 2 * p0[0] + 2 * u * (1 - u) * p1[0] + u * u * p2[0], (1 - u) ** 2 * p0[1] + 2 * u * (1 - u) * p1[1] + u * u * p2[1])
def marble(c, x, y, r, colr=ACCENT):
    oval(c, x, y + r * 0.95, r * 0.9, r * 0.16, "#000000", 0.4); c.drawCircle(x, y, r, paint(shader=rad(x - r * 0.35, y - r * 0.4, r * 1.7, [(0, "#ffffff", 1), (0.25, mix(colr, "#ffffff", 0.3), 1), (0.75, colr, 1), (1, mix(colr, "#000000", 0.5), 1)])))
    p = skia.Path(); p.moveTo(x - r * 0.55, y + r * 0.5); p.cubicTo(x - r * 0.1, y + r * 0.1, x + r * 0.1, y + r * 0.2, x + r * 0.62, y - r * 0.45); c.drawPath(p, paint(mix(colr, "#a63c12", 0.6), 0.75, stroke=r * 0.2)); circle(c, x - r * 0.36, y - r * 0.42, r * 0.13, "#ffffff", 0.95)

# ==================================================================  LONG-FORM
def gx13_card(c, W, H, t, S):
    g = S.opts["gyr"]
    def cbg(c, W, H, t, S):
        ink(c, W, H, t, 137); c.save(); c.translate(W / 2, H / 2); k = 1 + 0.05 * t; c.scale(k, k); c.translate(-W / 2, -H / 2)
        if g < 0: crash(c, W, H, 0.10 + 0.10 * t, 960, 560, 420, 15, 35, 0, "B", 1.1)
        elif g == 0: glowpts(c, W, H, [gitem(t, 620, 600, 420), gitem(t, 1500, 360, 300, "ember", pitch=66, roll=25)])
        elif g < 3: crash(c, W, H, 0.2 + 0.05 * t, 900, 560, 480, 15, 35, 0, "B", 1.1)
        else: crash(c, W, H, key(g, [(3.75, 0.17), (3.9, 0.235), (5, 0.33), (7, 0.9)]) + 0.02 * t, 960, 560, 430, 10, 35, 0, "A", 1.1)
        c.restore()
    kit.card(c, W, H, t, S, cbg, PAL)

def gx13_title(c, W, H, t, S):
    ink(c, W, H, t, 138); crash(c, W, H, 0.12 + 0.045 * t, 960, 400, 420, 5, 38, 0, "A", 1.1); c.drawRect(skia.Rect.MakeLTRB(0, 560, W, H), paint(shader=lin(0, 560, 0, H, [(0, DEEP, 0), (1, DEEP, 0.85)])))
    for s, y, z, cc, t0 in ((S.opts["l1"], 800, 112, "#ffffff", 0.15), (S.opts["l2"], 935, 140, ACCENT, 0.55)): p = prog(t, t0, 0.4); T(c, s, 960, y + (1 - eout(p)) * 30, z, cc, p, 1740)

def gx13_hook(c, W, H, t, S):
    def h0(c, t, L):
        ink(c, VW, VH, t); q = t / L(1); k = lerp(1, 1.12, ease(q)); glowpts(c, VW, VH, [gitem(t, 430, 700, 420 * k, spin=5), gitem(t, lerp(1560, 1330, q), lerp(280, 360, q), 230 * k * lerp(1, 1.25, q), "ember", 6, 64, 28, seed=4)])
        arrow(c, lerp(1420, 1190, q), 440, lerp(1060, 850, q), 545, "#ffffff", 9, prog(t, 1.0, 0.5), dash=([26, 18], -t * 80)); C(c, "THE MILKY WAY (US)", 430, 985, vis(t, 0.5), 38, dot=TEAL); C(c, "ANDROMEDA", 1560, 110, vis(t, 1.0), 38, dot=EMBER)
        T(c, "≈ 400,000 KM/H", 1390, 780, 130, ACCENT, vis(t, L(0.6)), 960); C(c, "HEADING OUR WAY, RIGHT NOW", 1390, 890, vis(t, L(0.72)), 38)
    def h1(c, t, L):
        q = prog(t, L(0) - 0.4, L(1) - L(0) + 0.6); ink(c, VW, VH, t); crash(c, VW, VH, lerp(0.10, 0.36, q), 960, 520, 560, 6, 36, 0, "A", 1.05); T(c, "HUNDREDS OF BILLIONS OF STARS", 960, 110, 96, "#ffffff", vis(t, L(0.05), L(0.5)), 1700)
        T(c, "ALMOST NO DIRECT HITS", 960, 110, 110, ACCENT, vis(t, L(0.62)), 1700); C(c, "TOY SIMULATION", 1700, 1010, 1, 34, a=0.7)
    def h2(c, t, L):
        g = lerp(0, 3.75, ease(prog(t, L(0.02), L(0.85) - L(0.02)))); nightsky(c, VW, VH, t, g, "town"); seat(c, 330, 1010, 230, t); hud(c, g)
    run(c, W, H, t, S, [h0, h1, h2])

@lru_cache(maxsize=1)
def bhb(): g = np.random.RandomState(3); P = g.randn(2600, 3) * [0.16, 0.16, 0.05]; return P.astype(np.float32), np.where(g.rand(2600)[:, None] < 0.5, [[.6, .85, 1]], [[1, .35, .6]]).astype(np.float32), (0.4 + g.rand(2600)).astype(np.float32)
def chandra(c, t, x, y, k=1.0, a=1.0, lab=True):
    """illustration of the 570-light-year pair: one bright, one wrapped in gas and dust"""
    with Layer(c, a):
        put(c, puff(PINK, EMBER_D, 5), x + 230 * k, y, 760 * k, a=0.8, rot=t * 2); bhole(c, x - 300 * k, y, 62 * k, t, "#ff8a3d"); bhole(c, x + 300 * k, y, 62 * k, t, PINK, tilt=0.4); put(c, puff("#5a2b45", "#2a1030", 8), x + 300 * k, y + 10 * k, 480 * k, a=0.72, rot=-t * 3)
        if lab:
            for sg in (-1, 1): line(c, x + sg * 300 * k, y + 150 * k, x + sg * 300 * k, y + 215 * k, "#ffffff", 5)
            arrow(c, x, y + 185 * k, x + 296 * k, y + 185 * k, "#ffffff", 5); arrow(c, x, y + 185 * k, x - 296 * k, y + 185 * k, "#ffffff", 5)

def gx13_now(c, W, H, t, S):
    def n0(c, t, L):
        ink(c, VW, VH, t); galaxy(c, VW, VH, t, 1500, 620, 520, "teal", 6, 60, -18, 0.55); p = eback(prog(t, 0.1, 0.5)); c.save(); c.translate(390, 520); c.rotate(-5); c.scale(p, p); rrect(c, -230, -270, 460, 540, 34, "#fff6e6"); rrect(c, -230, -270, 460, 130, 34, EMBER); rect(c, -230, -180, 460, 40, EMBER)
        T(c, "DECEMBER", 0, -205, 62, "#ffffff", 1, 400, stroke=0); T(c, "16", 0, 25, 290, DEEP, 1, stroke=0); T(c, "2026", 0, 205, 78, EMBER_D, 1, stroke=0); c.restore()
        q = eout(prog(t, L(0.36), 0.6))
        if q > 0:
            c.save(); c.translate(1120, 560 + 300 * (1 - q)); c.rotate(3); rrect(c, -330, -340, 660, 680, 14, "#f4f0ff", q); T(c, "MONTHLY NOTICES OF THE", 0, -285, 34, DEEP, q, 600, stroke=0); T(c, "ROYAL ASTRONOMICAL SOCIETY", 0, -243, 34, DEEP, q, 600, stroke=0); line(c, -280, -205, 280, -205, DEEP, 4, q)
            for k in range(9): rrect(c, -280, -170 + 27 * k, (560 if k % 4 != 3 else 330) * clamp(q * 9 - k), 11, 5, "#8a80b0", 0.6)
            rrect(c, -280, 85, 560, 215, 10, "#120a30", q); 
            c.clipRect(skia.Rect.MakeLTRB(-280, 85, 280, 300)); c.translate(-280, 85); crash(c, 560, 215, 0.06 + 0.03 * (t - L(0.36)), 270, 112, 88, 10, 30, 0, "B", 1.3, q); c.restore()
        C(c, "THE LAST BIG CRASH", 1110, 1000, vis(t, L(0.72)), 46, dot=PINK)
    def n1(c, t, L):
        ink(c, VW, VH, t); g = random.Random(4); mv = ease(prog(t, L(0.12), 1.2)); sw = 300 + 1400 * ((t - L(0)) * 0.16 % 1)
        for k in range(46):
            x, y = g.uniform(120, 1800), g.uniform(300, 800); e = k % 4 == 0; cc = EMBER if e else TEAL; an = g.uniform(2.6, 3.7) if e else g.uniform(-0.35, 0.35); ln = g.uniform(60, 130) * mv; hit = clamp(1 - abs(x - sw) / 130)
            if ln > 12: arrow(c, x, y, x + math.cos(an) * ln, y + math.sin(an) * ln, cc, 5, 0.75, head=18)
            glow(c, x, y, 26 + 26 * hit, cc, 0.7, 0.1); circle(c, x, y, 7 + 5 * hit, "#ffffff")
        c.drawPath(poly([(960, 175), (sw - 120, 860), (sw + 120, 860)]), paint(shader=lin(0, 175, 0, 860, [(0, "#ffffff", 0.32), (1, "#ffffff", 0.02)])))
        c.save(); c.translate(960, 140 + 6 * math.sin(t)); oval(c, 0, 24, 170, 26, "#2c2f63"); oval(c, 0, 14, 170, 26, "#d9dcf5"); rrect(c, -62, -58, 124, 76, 12, "#ffd98a"); rrect(c, -62, -58, 124, 20, 10, "#fff3d0"); c.restore(); C(c, "GAIA SPACECRAFT (ILLUSTRATION)", 960, 255, vis(t, L(0.45)), 34)
        for k, (s, f, d) in enumerate((("MOTION", 0.2, TEAL), ("AGE", 0.72, ACCENT), ("CHEMISTRY", 0.86, PINK))): C(c, s, 480 + 480 * k, 940, vis(t, L(f)), 60, dot=d)
    def n2(c, t, L):
        ink(c, VW, VH, t); q = prog(t, L(0.05), L(1.0) - L(0.05)); f = lerp(0.05, 0.62, q); b = prog(t, L(0.55), 0.8) * (1 - 0.6 * prog(t, L(0.86), 1.2)); P, rgb, w = bhb(); X, Y = cam(P * (1 + 0.5 * b), 960, 560, 560, t * 30, 40)
        crash(c, VW, VH, f, 960, 560, 560, 12, 40, 0, "B", 1.0, extra=[(X, Y, rgb, w * 1.2 * b)] if b > 0 else ()); glow(c, 960, 560, 420, PINK, 0.4 * b)
        T(c, "≈ 11 BILLION YEARS AGO", 960, 110, 104, "#ffffff", vis(t, L(0.12)), 1600); C(c, "YOUNG MILKY WAY", 560, 960, vis(t, L(0.3), L(0.56)), 40, dot=TEAL); C(c, "SMALLER GALAXY", 1460, 320, vis(t, L(0.22), L(0.42)), 40, dot=EMBER)
        C(c, "BURST OF NEW STARS", 960, 960, vis(t, L(0.6)), 50, dot=PINK); C(c, "A FEW HUNDRED MILLION YEARS", 960, 855, vis(t, L(0.85)), 36)
    def n3(c, t, L):
        ink(c, VW, VH, t, 139, 0.5); m = ease(prog(t, L(0.62), 0.7)); chandra(c, t, 960, 560, 1.15, 1 - m * 0.0, lab=t > L(0.36)); C(c, "NASA'S CHANDRA X-RAY TELESCOPE · DECEMBER 2026", 960, 90, vis(t, L(0.05)), 40, dot=VIO); T(c, "570 LIGHT-YEARS", 960, 852, 110, ACCENT, vis(t, L(0.42)))
        C(c, "ILLUSTRATION", 1740, 860, 1, 34, a=0.7); C(c, "SUSPECTED CAUSE: TWO GALAXIES MERGED", 960, 960, vis(t, L(0.72)), 42, dot=PINK)
        if m > 0: glowpts(c, VW, VH, [gitem(t, lerp(200, 480, m), 280, 170, "teal"), gitem(t, lerp(1720, 1440, m), 280, 170, "ember", roll=30)], a=m)
    def n4(c, t, L):
        nightsky(c, VW, VH, t, 0.3, "town"); T(c, "YOUR FRONT-ROW SEAT", 960, 130, 110, ACCENT, vis(t, L(0.2)), 1500); q = eback(prog(t, L(0.22), 0.5)); seat(c, 480, 1010, 380 * q, t, a=float(q > 0.02))
        for k, (s, f, d) in enumerate((("RULE 1: YOU LIVE FOREVER", 0.44, TEAL), ("RULE 2: COMFY CHAIR", 0.62, EMBER), ("RULE 3: SHOW THE DEBATES", 0.78, PINK))): p = vis(t, L(f)); C(c, s, 1000 + 60 * (1 - eout(p)), 330 + 140 * k, p, 46, dot=d, align="l")
    run(c, W, H, t, S, [n0, n1, n2, n3, n4])

def coin(c, x, y, r, ang, t):
    """two-faced coin: ember = crash, violet = miss"""
    k = math.cos(ang); face = k > 0; colr = EMBER if face else VIO; c.save(); c.translate(x, y); c.scale(1, max(0.05, abs(k))); circle(c, 0, r * 0.06, r, mix(colr, "#000000", 0.5)); circle(c, 0, 0, r, colr); circle(c, 0, 0, r * 0.86, mix(colr, "#ffffff", 0.25), stroke=r * 0.05)
    T(c, "CRASH" if face else "MISS", 0, 0, r * 0.46, "#ffffff", 1, r * 1.5); c.restore()
@lru_cache(maxsize=1)
def futures():
    g = random.Random(6); out = []
    for k in range(60):
        hit = k % 2 == 0; ln = g.uniform(1.0, 1.3); b = g.uniform(-0.3, 0.3) if hit else g.choice((-1, 1)) * g.uniform(0.7, 1.35); pts = []
        for i in range(41):
            u = i / 40; x = 1500 - 1000 * u * (1 if hit else ln); y = 330 + 280 * u + b * 330 * math.sin(min(u, 1) * math.pi * 0.62) * (1 - (0.92 * u ** 2 if hit else 0.0)); pts.append((x, y))
        out.append((hit, pts))
    return out
def fan(c, n, t, a=1.0):
    for k, (hit, pts) in enumerate(futures()[:int(n)]): m = 41 if k < n - 1 else 25; c.drawPath(poly(pts[:m], False), paint(EMBER if hit else VIO, 0.5 * a, stroke=4)); circle(c, *pts[m - 1], 7, EMBER if hit else VIO, a)

def gx13_odds(c, W, H, t, S):
    def o0(c, t, L):
        nightsky(c, VW, VH, t, 0.0, "town"); seat(c, 330, 1010, 230, t); x, y = 576, 259; dash_ring(c, x, y, 74, t, ACCENT, vis(t, 0.4)); T(c, "ANDROMEDA", 1300, 130, 120, "#ffffff", vis(t, L(0.12))); C(c, "2.5 MILLION LIGHT-YEARS AWAY", 1300, 240, vis(t, L(0.3)), 44, dot=EMBER)
        p = ease(prog(t, L(0.52), 0.7))
        if p > 0: line(c, x + 60, y + 44, 1080, 480, ACCENT, 5, p); circle(c, 1300, 570, 262 * p, "#0b0622"); c.save(); cp = skia.Path(); cp.addCircle(1300, 570, 255 * p); c.clipPath(cp, doAntiAlias=True); glowpts(c, VW, VH, [bitem(t, 1300, 570, 330, "pale", 0.8, 6000, 0.34, 38, 5)], gain=0.7); c.restore(); c.drawCircle(1300, 570, 258 * p, paint(ACCENT, 1, stroke=8)); C(c, "WHAT YOUR EYES SEE: A SMUDGE", 1300, 880, vis(t, L(0.82)), 40)
    def o1(c, t, L):
        ink(c, VW, VH, t); q = ease(prog(t, L(0.18), L(0.72) - L(0.18))); glowpts(c, VW, VH, [gitem(t, 560, 560, 330), gitem(t, lerp(1640, 800, q), lerp(330, 520, q), 330, "ember", 6, 64, 28, seed=4)]); arrow(c, 1500, 370, 760, 520, "#ffffff", 8, 0.7 * (1 - q), dash=([24, 18], 0))
        C(c, "NASA, 2012", 960, 100, vis(t, 0.1), 48, dot=EMBER); line(c, 360, 930, 1560, 930, "#ffffff", 6, 0.5); line(c, 360, 930, 360 + 1200 * q, 930, ACCENT, 10)
        for k in range(5): circle(c, 360 + 300 * k, 930, 12, ACCENT if q * 4 >= k - 0.01 else "#8a80b0"); T(c, "NOW" if k == 0 else f"+{k} BN YEARS", 360 + 300 * k, 990, 36, PALE, 1, w=700, stroke=0)
        stamp(c, "DESTINED TO CRASH", 960, 300, prog(t, L(0.36), 0.35), 1, EMBER, -5, 88)
    POS = [(640, 640, 330, "teal", "MILKY WAY", 0.0), (1420, 400, 330, "ember", "ANDROMEDA", 0.0), (1690, 700, 130, "ember", "TRIANGULUM", 0.72), (330, 390, 70, "teal", "LARGE MAGELLANIC CLOUD", 0.82)]
    def o2(c, t, L):
        ink(c, VW, VH, t); it = [gitem(t, x, y, s * max(0.05, eback(prog(t, L(f) if f else -1, 0.5))), nm, roll=-20 + 40 * k, seed=1 + k, k=1.3 if s < 200 else 1) for k, (x, y, s, nm, lb, f) in enumerate(POS) if not f or t > L(f)]; glowpts(c, VW, VH, it)
        for k, (x, y, s, nm, lb, f) in enumerate(POS): C(c, lb, x - (90 if k == 1 else 0), y + s * 0.62 + 60 if k < 3 else y - 95, vis(t, L(f) if f else 0.2), 34 if k > 1 else 40, dot=TEAL if nm == "teal" else EMBER)
        arrow(c, 1640, 640, 1530, 520, "#ffffff", 9, vis(t, L(0.86))); arrow(c, 385, 440, 500, 540, "#ffffff", 9, vis(t, L(0.92))); C(c, "SAWALA ET AL. · NATURE ASTRONOMY, 2025", 960, 90, vis(t, L(0.12)), 44, dot=ACCENT); C(c, "NEWER GAIA + HUBBLE MEASUREMENTS", 960, 1000, vis(t, L(0.45)), 40)
    def o3(c, t, L):
        ink(c, VW, VH, t); n = 60 * prog(t, L(0.05), L(0.75) - L(0.05)); glowpts(c, VW, VH, [gitem(t, 480, 620, 230), gitem(t, 1540, 320, 200, "ember", 6, 64, 28, seed=4)]); fan(c, n, t); C(c, "NEXT 10 BILLION YEARS · SCHEMATIC", 1480, 1010, vis(t, L(0.3)), 36)
        for s, x, cc, f in (("≈50% CRASH", 1330, EMBER, 0.24), ("≈50% MISS", 1330, "#b7a2ff", 0.80)): T(c, s, x, 760 if cc == EMBER else 890, 116, cc, vis(t, L(f)), 900)
        if t > L(0.84): c.save(); c.translate(230, 270); c.rotate(18 * math.sin(t * 9)); rrect(c, -52, -56, 104, 110, 40, "#b7a2ff"); [rrect(c, -50 + 27 * k, -128 + 8 * abs(k - 1.4), 22, 92, 11, "#b7a2ff") for k in range(4)]; c.save(); c.rotate(48); rrect(c, 14, -86, 24, 80, 12, "#b7a2ff"); c.restore(); c.restore()
    def o4(c, t, L):
        ink(c, VW, VH, t); sd = (0.10 + 0.9 * (0.5 - 0.5 * math.cos((t - L(0.6)) * 1.7))) * prog(t, L(0.42), 0.6); ax, ay = 1480, 330; miss = sd > 0.45; p2 = (820 - 700 * sd, 620 - 330 * sd + 60 * sd); glowpts(c, VW, VH, [gitem(t, 440, 700, 260), gitem(t, ax, ay, 230, "ember", 6, 64, 28, seed=4)])
        pt = [bez((ax, ay), (1000, 420 - 160 * sd), (440 - 160 * sd, 690 - 560 * sd), u / 40) for u in range(41)]; c.drawPath(poly(pt, False), paint(VIO if miss else EMBER, 0.95, stroke=9, dash=([24, 16], -t * 60)))
        arrow(c, ax - 60, ay + 40, ax - 330, ay + 145, "#ffffff", 13, vis(t, L(0.14))); C(c, "TOWARDS US: WELL KNOWN", 1000, 590, vis(t, L(0.18)), 38, dot=TEAL)
        if t > L(0.42): arrow(c, ax - 10, ay - 40, ax - 60 - 90 * sd, ay - 120 - 130 * sd, ACCENT, 13, 1)
        C(c, "SIDEWAYS: UNCERTAIN", 1530, 700, vis(t, L(0.45)), 38, dot=ACCENT); T(c, "NEAR MISS" if miss else "CRASH", 960, 900, 130, "#b7a2ff" if miss else EMBER, vis(t, L(0.72))); C(c, "SCHEMATIC", 1740, 1010, 1, 34, a=0.7)
    def o5(c, t, L):
        ink(c, VW, VH, t); q = clamp((t - L(0.05)) / (L(0.85) - L(0.05))); hh = math.sin(math.pi * q) * 330; swirl_bg(c, t, 0.45, "ember"); coin(c, 960, 640 - hh, 220 if q < 1 else 220 * (1 + 0.12 * math.sin(math.pi * prog(t, L(0.85), 0.3))), q * math.pi * 8, t); T(c, "LET'S SAY: CRASH", 960, 960, 100, ACCENT, vis(t, L(0.86)))
        if q >= 1: circle(c, 960, 640, 220 + 500 * prog(t, L(0.85), 0.6), EMBER, 0.8 * (1 - prog(t, L(0.85), 0.6)), stroke=14)
    run(c, W, H, t, S, [o0, o1, o2, o3, o4, o5])

@lru_cache(maxsize=1)
def ribbon(n=9000):
    """a shredded dwarf's stars along two wrapping loops around a disc of radius 1"""
    g = np.random.RandomState(14); u = g.uniform(-1, 1, n); u = np.sign(u) * np.abs(u) ** 1.2; an = u * 2 * np.pi * 1.15; r = 1.35 + 0.42 * np.cos(an * 0.72 + 0.6); th = g.randn(n, 3) * (0.022 + 0.055 * np.abs(u))[:, None]
    P = np.stack([r * np.cos(an), r * np.sin(an) * 0.22, r * np.sin(an)], 1) + th; P[: n // 9] = P[0] * 0 + np.array([1.35 + 0.42 * math.cos(0.6), 0, 0]) + g.randn(n // 9, 3) * 0.045; return P.astype(np.float32), ramp(np.clip(np.abs(u) * 0.75 + 0.1, 0, 1), "ember"), (0.35 + 0.8 * g.rand(n) ** 4).astype(np.float32), np.abs(u)

def gx13_lmc(c, W, H, t, S):
    def l0(c, t, L):
        ink(c, VW, VH, t); p = ease(prog(t, L(0.25), 0.8)); it = [gitem(t, 520, 420, 330)]
        if p > 0: it.append(bitem(t, 1180, 600, 130 * p, "ember", 1.1, 5000, 0.62, 25, 6))
        if p < 1: it.append(gitem(t, 1520, 330, 260, "ember", 6, 64, 28, 1 - p, seed=4))
        glowpts(c, VW, VH, it); C(c, "MILKY WAY", 520, 690, vis(t, 0.2), 38, dot=TEAL); C(c, "ANDROMEDA: NOT FIRST", 1500, 560, vis(t, 0.3, L(0.24)), 42, dot=EMBER); C(c, "LARGE MAGELLANIC CLOUD", 1290, 730, vis(t, L(0.48)), 40, dot=EMBER); q = prog(t, L(0.66), 0.8)
        if q > 0: arrow(c, 1100, 580, 1100 - 330 * q, 580 - 88 * q, "#ffffff", 7, 1, dash=([20, 14], 0)); T(c, "163,000 LIGHT-YEARS", 1330, 420, 90, ACCENT, q, 1000)
        bw = 1500
        for k, (s, fr, cc) in enumerate((("LMC", 0.0652, EMBER), ("ANDROMEDA", 1.0, VIO))): pp = eout(prog(t, L(0.76) + 0.25 * k, 0.9)); y = 880 + 90 * k; T(c, s, 60, y, 38, "#ffffff", pp, 300, align="l", stroke=0); rrect(c, 330, y - 20, max(20, bw * fr * pp), 40, 20, cc, pp)
        C(c, "DISTANCES TO SCALE", 1080, 1035, vis(t, L(0.85)), 34)
    def l1(c, t, L):
        nightsky(c, VW, VH, t, 0.0, "town", lmc=1.0); seat(c, 330, 1010, 230, t); x, y = 1380, 322; dash_ring(c, x, y, 175, t, ACCENT, vis(t, L(0.3)), 7); C(c, "SEEN FROM THE SOUTHERN HEMISPHERE", 960, 90, vis(t, L(0.05)), 42, dot=TEAL); T(c, "NO TELESCOPE NEEDED", 1330, 610, 84, "#ffffff", vis(t, L(0.38)), 1000); C(c, "LIKE A TORN-OFF PIECE OF THE MILKY WAY", 1230, 720, vis(t, L(0.65)), 38, maxw=1000)
    def l2(c, t, L):
        q = prog(t, L(-0.05), L(0.98) - L(-0.05)); ink(c, VW, VH, t); crash(c, VW, VH, lerp(0.02, 0.42, q), 960, 560, 640, 12, 42, 0, "B", 1.05); C(c, "DURHAM UNIVERSITY ESTIMATE, 2019", 1330, 100, vis(t, 0.1 + L(0)), 40, dot=ACCENT); T(c, "IMPACT IN ≈2 BILLION YEARS", 960, 970, 96, "#ffffff", vis(t, L(0.5)), 1500)
    def l3(c, t, L):
        ink(c, VW, VH, t, 139, 0.5); w = ease(prog(t, L(0.08), 1.2)); gr = ease(prog(t, L(0.5), L(0.75) - L(0.5))); r = lerp(26, 118, gr); jet = ease(prog(t, L(0.86), 0.7)); swirl_bg(c, t, 0.4)
        for k in range(26): an = k * 0.71 + t * (0.9 + 0.02 * k); q = (k * 0.137 + t * 0.16) % 1; R = lerp(620, r * 1.4, q); w > 0.1 and circle(c, 960 + math.cos(an) * R, 560 + math.sin(an) * R * 0.32, 7, mix(EMBER, "#ffffff", q), w * math.sin(q * math.pi))
        for sg in (-1, 1):
            if jet > 0: h = 480 * jet; c.drawPath(poly([(960 - 16, 560), (960 + 16, 560), (960 + 60, 560 + sg * h), (960 - 60, 560 + sg * h)]), paint(shader=lin(0, 560, 0, 560 + sg * h, [(0, "#ffffff", 0.95), (0.4, "#9fd8ff", 0.7), (1, VIO, 0)])))
        bhole(c, 960, 560, r, t, EMBER, lerp(0.35, 1, w)); C(c, "OUR BLACK HOLE: QUIET TODAY", 1400, 180, vis(t, L(0.05), L(0.3)), 40); C(c, "FRESH GAS TO EAT", 1430, 180, vis(t, L(0.36), L(0.6)), 44, dot=EMBER); T(c, "UP TO 10× BIGGER", 1470, 860, 88, ACCENT, vis(t, L(0.62)), 800); C(c, "JETS", 1180, 170, vis(t, L(0.9)), 48, dot="#9fd8ff"); C(c, "ILLUSTRATION", 1740, 1010, 1, 34, a=0.7)
    def l4(c, t, L):
        ink(c, VW, VH, t, 140, 0.6, v=10); q = ease(prog(t, L(0.40), L(0.95) - L(0.40))); galaxy(c, VW, VH, t, lerp(760, 420, q), lerp(560, 800, q), lerp(560, 300, q), "teal", 5, 64, -14); x, y = lerp(980, 1330, q), lerp(600, 400, q); s = lerp(0.35, 1.0, q)
        for k in range(12): u = k / 12 * q; circle(c, lerp(980, x, u / max(q, .01)), lerp(600, y, u / max(q, .01)), 5, ACCENT, 0.7 * q)
        for k, r in enumerate((95, 140, 195, 255)): c.drawOval(skia.Rect.MakeLTRB(x - r * s, y - r * s * 0.4, x + r * s, y + r * s * 0.4), paint("#ffffff", 0.4, stroke=3)); an = t * (1.3 - 0.25 * k) + k * 2; circle(c, x + math.cos(an) * r * s, y + math.sin(an) * r * s * 0.4, (8 + 3 * k) * s, ["#c9b8a5", "#4d96ff", "#e8895a", "#e3cf8f"][k])
        sun(c, x, y, 34 * s, t, glow=0.7); C(c, "JETS: NOT EXPECTED TO HURT EARTH", 1290, 100, vis(t, L(0.1), L(0.42)), 40, dot=TEAL); T(c, "SMALL CHANCE: KICKED OUT", 1300, 690, 84, ACCENT, vis(t, L(0.6)), 1100)
        if t > L(0.90): seat(c, 1330, 1010, 170 * eback(prog(t, L(0.90), 0.4)) + 1, t, scarf=True)
    def l5(c, t, L):
        ink(c, VW, VH, t); P, rgb, w, u = ribbon(); q = prog(t, L(0.18), L(0.8) - L(0.18)); m = np.clip((q * 1.15 - u) * 9, 0, 1).astype(np.float32); X, Y = cam(P, 960, 560, 330, 12 + t * 7, 70, -12); G = gitem(t, 960, 560, 330, pitch=70, roll=-12, spin=7); glowpts(c, VW, VH, [G, (X, Y, rgb, w * m * 1.25)])
        T(c, "SAGITTARIUS DWARF", 960, 110, 104, EMBER, vis(t, L(0.1))); C(c, "BEING PULLED APART RIGHT NOW", 960, 215, vis(t, L(0.42)), 42, dot=EMBER); C(c, "RIBBONS OF ITS STARS, WRAPPED AROUND US", 960, 1000, vis(t, L(0.68)), 42); C(c, "ILLUSTRATION", 1740, 900, 1, 34, a=0.7)
    def hz(t): return 2.0, prog(t, S.ls(2), 0.4) * (1 - prog(t, S.ls(5) - 0.4, 0.3))
    run(c, W, H, t, S, [l0, l1, l2, l3, l4, l5], hz)

def gx13_sky(c, W, H, t, S):
    def s0(c, t, L):
        ink(c, VW, VH, t); T(c, "THE SHOW, IF IT GOES AHEAD", 960, 260, 92, "#ffffff", vis(t, 0.1), 1500); line(c, 120, 800, 1800, 800, "#ffffff", 6, 0.5); q = prog(t, 0.3, L(0.8)); line(c, 120, 800, 120 + 1680 * q, 800, ACCENT, 10)
        for k, (g, lb) in enumerate(((0, "TODAY"), (2, "+2"), (3.75, "+3.75"), (5.1, "+5.1"), (7, "+7"))):
            x = 220 + 370 * k; p = eback(prog(t, 0.35 + L(0.75) * k / 5, 0.45)); circle(c, x, 800, 15, ACCENT if p > 0 else "#8a80b0")
            if p > 0: put(c, thumb(g, gr="town" if g < 3 else "ship"), x, 560, 340 * p, 232 * p); rrect(c, x - 170 * p, 560 - 116 * p, 340 * p, 232 * p, 6, "#ffffff", 0.9, stroke=5); T(c, lb, x, 870, 54, ACCENT, p, stroke=0)
        C(c, "BILLIONS OF YEARS · AFTER NASA'S 2012 SIMULATION", 960, 980, vis(t, L(0.35)), 42)
    def s1(c, t, L):
        g = lerp(1.0, 2.0, ease(prog(t, L(0), 2.4))); nightsky(c, VW, VH, t, g, "town"); seat(c, 330, 1010, 230, t); C(c, "ANDROMEDA, GETTING CLOSER", 1300, 640, vis(t, L(0.35)), 44, dot=EMBER)
    def s2(c, t, L):
        g = lerp(2.0, 3.75, ease(prog(t, L(0) - 0.2, 3.2))); nightsky(c, VW, VH, t, g, "town"); seat(c, 330, 1010, 230, t); C(c, "ANDROMEDA", 1500, 640, vis(t, L(0.5)), 44, dot=EMBER); C(c, "OUR MILKY WAY", 1500, 200, vis(t, L(0.78)), 44, dot=TEAL)
    def s3(c, t, L):
        h = ease(prog(t, L(0.12), L(0.55) - L(0.12))); m = eout(prog(t, L(0.80), 0.6))
        if m < 1:
            h1, h2 = clamp(h * 2), clamp(h * 2 - 1); fill_bg(c, VW, VH, mix(mix("#3f8fd6", "#ffe4b8", h1), "#f58a35", h2), mix(mix("#cfeaf7", "#fff1d0", h1), "#ffd58a", h2)); sun(c, 1250, 330, lerp(80, 150, h), t); dy = lerp(0, 330, ease(prog(t, L(0.48), L(0.80) - L(0.48)))); fill = mix("#b98a55", "#8a5230", h); rect(c, 0, 760, VW, 320, fill); hills(c, VW, 775, 30, mix("#c99a62", "#9a5f38", h), 9, H=1080)
            for k in range(9): line(c, 100 + 210 * k, 860 + 40 * (k % 3), 210 + 210 * k, 880 + 30 * (k % 4), "#5a3018", 5, 0.5 * h)
            c.save(); c.translate(0, dy); ground(c, VW, VH, "sea"); [oval(c, (k * 263 + t * 40) % 2000 - 40, 790 + 24 * (k % 9), 70, 4, "#ffffff", 0.35) for k in range(20)]; c.restore()
            for k in range(26): q = (t * 0.22 + k * 0.377) % 1; put(c, puff("#ffffff", "#fff4dc", 14, 200), (k * 211 + 70 * math.sin(q * 4 + k)) % 1920, 830 - 460 * q, 110 + 190 * q, a=0.75 * h * math.sin(math.pi * q) * (1 - prog(t, L(0.78), 0.5)))
            C(c, "THE SUN SLOWLY BRIGHTENS", 1250, 620, vis(t, L(0.22), L(0.52)), 44, dot=ACCENT); C(c, "≈1 BILLION YEARS: MAYBE TOO HOT FOR OCEANS", 960, 620, vis(t, L(0.54), L(0.8)), 44, dot=EMBER)
        if m > 0:
            c.save(); c.translate(0, (1 - m) * VH); nightsky(c, VW, VH, t, 3.75, "ship"); seat(c, 330, 1010, 230, t); c.restore(); C(c, "NEW FRONT ROW: A VERY GOOD SPACESHIP", 1240, 960, vis(t, L(0.86)), 42, dot=TEAL)
    def s4(c, t, L):
        ink(c, VW, VH, t); n = 16 * ease(prog(t, L(0.62), L(0.95) - L(0.62))); one = ease(prog(t, L(0.14), L(0.44) - L(0.14))); la = one if t < L(0.60) else n; galaxy(c, VW, VH, t, 620, 580, 470, "teal", 3, 28, 0); R = 270; an = -math.pi / 2 + 2 * math.pi * la; fr = min(la, 1) if t < L(0.6) else la % 1
        p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(620 - R, 580 - R * 0.88, 620 + R, 580 + R * 0.88), -90, 359.9 * fr); c.drawPath(p, paint(ACCENT, 1, stroke=9)); x, y = 620 + math.cos(an) * R, 580 + math.sin(an) * R * 0.88; glow(c, x, y, 70, ACCENT, 0.9, 0.2); circle(c, x, y, 17, "#fff6d0")
        if t < L(0.60): T(c, "230 MILLION", 1400, 420, 130, "#ffffff", vis(t, L(0.24)), 860); T(c, "YEARS PER LAP", 1400, 550, 92, "#ffffff", vis(t, L(0.3)), 860); C(c, "= 1 GALACTIC YEAR", 1400, 680, vis(t, L(0.5)), 54, dot=ACCENT)
        else: T(c, f"≈{la:.0f}", 1400, 440, 300, ACCENT, 1); T(c, "GALACTIC YEARS AWAY", 1400, 660, 80, "#ffffff", 1, 860); RM(c, 1400, 780, vis(t, L(0.66)), 40)
    def hz(t): return lerp(2.0, 3.75, ease(prog(t, S.ls(2) - 0.2, 3.2))), prog(t, S.ls(1), 0.4) * (1 - prog(t, S.ls(3) - 0.4, 0.3)) + prog(t, S.lt(3, 0.88), 0.4) * (1 - prog(t, S.ls(4) - 0.4, 0.3))
    run(c, W, H, t, S, [s0, s1, s2, s3, s4], hz)

@lru_cache(maxsize=1)
def swarmpts(n=1500): g = np.random.RandomState(6); return g.rand(n, 3)
def swarm(c, W, H, t, y0=0.0, y1=1.0, sp=1.0, n=1500):
    """two star swarms streaming through each other, close up, with depth"""
    R = swarmpts(1500)[:n]; it = []
    for sg, nm in ((1, (.36, .92, .86)), (-1, (1.0, .52, .2))):
        half = R[: n // 2] if sg > 0 else R[n // 2:]; z = 0.25 + 1.75 * half[:, 2] ** 2; x = (half[:, 0] * 1.2 * W + sg * t * 210 * sp * z) % (1.2 * W) - 0.1 * W; y = (y0 + (y1 - y0) * half[:, 1]) * H + sg * 26 * np.sin(x / W * 5 + half[:, 0] * 6) * z; w = z ** 2 * 1.6; it.append((x, y, np.tile(np.array([nm], np.float32), (len(x), 1)), w.astype(np.float32)))
        big = np.flatnonzero(z > 1.45)
        for i in big[:26]: X, Y = float(x[i]), float(y[i]); cc = TEAL if sg > 0 else EMBER; c.drawLine(X - sg * 90 * z[i] * sp, Y, X, Y, paint(cc, 0.35, stroke=5)); glow(c, X, Y, 24 * z[i], cc, 0.9, 0.12); circle(c, X, Y, 6 * z[i], "#ffffff")
    glowpts(c, W, H, it, gain=1.1, bloom=1.2)
def gasclash(c, t, x, y, s, q, new):
    """two clouds meet (q 0..1), squeeze, glow, and light up with stars (new 0..1)"""
    d = lerp(1.05, 0.30, ease(q)); sq = lerp(1, 0.66, ease(prog(q, 0.55, 0.45))); hot = prog(q, 0.6, 0.4)
    for sg, im in ((-1, puff("#2ec4b6", "#3a5bd0", 3)), (1, puff("#ff7a3c", "#b8325a", 5))): put(c, im, x + sg * d * s, y, 1.5 * s * sq, 1.5 * s * (1 + 0.25 * (1 - sq)), rot=sg * 6 * math.sin(t * 0.4))
    glow(c, x, y, s * 1.25, PINK, 0.6 * hot); glow(c, x, y, s * 0.6, "#ffe3f0", 0.6 * hot); g = random.Random(9)
    for k in range(34):
        p = eback(prog(new * 1.15, k / 34, 0.12)); an, r = g.random() * 6.28, abs(g.gauss(0, 0.34)) * s; X, Y = x + math.cos(an) * r * 0.75, y + math.sin(an) * r * 1.15; z = g.uniform(0.7, 1.5)
        if p > 0: glow(c, X, Y, 34 * z * s / 420, "#9fd0ff", 0.9 * clamp(p), 0.1); circle(c, X, Y, 8.5 * z * p * s / 420, "#ffffff")
def nova(c, x, y, q, s=1.0):
    if not 0 < q < 1: return
    glow(c, x, y, 230 * s * eout(q * 2), "#fff4d8", (1 - q) ** 1.2, 0.05); circle(c, x, y, 16 * s * (1 - q) + 3, "#ffffff", 1 - q * 0.5); circle(c, x, y, 150 * s * eout(q), "#9fd8ff", 0.9 * (1 - q), stroke=7 * s)
    for k in range(4): a = k * math.pi / 2; line(c, x, y, x + math.cos(a) * 140 * s * (1 - q), y + math.sin(a) * 140 * s * (1 - q), "#ffffff", 4 * s, 1 - q)

def gx13_crash(c, W, H, t, S):
    def c0(c, t, L):
        ink(c, VW, VH, t); q = prog(t, 0, L(1)); crash(c, VW, VH, lerp(0.09, 0.275, q), 960, 560, 600, 8, 40, 0, "A", 1.05); T(c, "THROUGH EACH OTHER", 1290, 110, 100, "#ffffff", vis(t, L(0.45)), 1150); C(c, "ALMOST NO STARS TOUCH", 960, 990, vis(t, L(0.72)), 52, dot=ACCENT); C(c, "TOY SIMULATION", 1740, 890, 1, 34, a=0.7)
    def c1(c, t, L):
        ink(c, VW, VH, t, 141, 0.5); p = ease(prog(t, L(0.08), 1.0)); hz_ = 640; rect(c, 0, hz_, VW, 460, "#120a30"); hills(c, VW, hz_, 40, "#1a1142", 9, H=1080); c.drawPath(poly([(240, 860), (1680, 860), (1760, 960), (160, 960)]), paint("#2a2158")); dr = prog(t, L(0.40), L(0.98) - L(0.40))
        for k in range(14): x = 260 + (k * 105 - t * 160 * (dr > 0)) % 1440; line(c, x, 910, x + 52, 910, ACCENT, 7, 0.75)
        sun(c, 300, 800, lerp(190, 1, p), t, a=1 - p); p > 0.02 and marble(c, 300, 805, lerp(150, 62, p)); C(c, "THE SUN", 300, 660, vis(t, L(0.12)), 44); T(c, "SHRINK THE SUN…", 960, 420, 130, "#ffffff", vis(t, L(0.1), L(0.40)))
        q = vis(t, L(0.42)); q > 0 and marble(c, 1620, 805, 62 * eback(q), "#ff6a4a"); C(c, "THE NEXT STAR", 1610, 660, q, 44); T(c, f"{290 * ease(prog(t, L(0.44), L(0.68) - L(0.44))):.0f} KM", 960, 420, 230, "#ffffff", vis(t, L(0.44))); RM(c, 960, 580, vis(t, L(0.30)), 40)
        if dr > 0: X = lerp(380, 1540, dr); Y = 886; rrect(c, X - 62, Y - 44, 124, 38, 14, TEAL); rrect(c, X - 38, Y - 74, 74, 38, 14, "#bff5ee"); [circle(c, X + q_, Y - 6, 14, "#05020c") for q_ in (-36, 36)]
        C(c, "A 3-HOUR DRIVE BETWEEN MARBLES", 960, 1010, vis(t, L(0.80)), 44)
    def c2(c, t, L): ink(c, VW, VH, t, 142, 0.5); swarm(c, VW, VH, t); C(c, "THEIR STARS", 330, 200, vis(t, L(0.3)), 42, dot=EMBER); C(c, "OUR STARS", 1580, 200, vis(t, L(0.3)), 42, dot=TEAL); T(c, "MOSTLY GAPS", 960, 540, 190, "#ffffff", vis(t, L(0.15), L(0.6)))
    def c3(c, t, L): ink(c, VW, VH, t, 143, 0.5); q = prog(t, L(0.0), L(0.56) - L(0)); sh = 10 * math.exp(-3 * max(0, t - L(0.52))) * (t > L(0.52)); c.translate(sh * math.sin(t * 60), 0); gasclash(c, t, 960, 560, 470, q, prog(t, L(0.72), L(1.0) - L(0.72))); C(c, "GAS CLOUDS: ENORMOUS", 960, 90, vis(t, L(0.2), L(0.5)), 46, dot=TEAL); T(c, "THESE REALLY DO CRASH", 960, 110, 100, ACCENT, vis(t, L(0.52)), 1500); C(c, "NEW STARS", 960, 990, vis(t, L(0.84)), 52, dot="#9fd0ff")
    def c4(c, t, L): nightsky(c, VW, VH, t, lerp(3.75, 3.86, prog(t, L(0), 4)), "ship"); seat(c, 330, 1010, 230, t); T(c, "FRONT ROW SEATS", 1250, 660, 76, "#ffffff", vis(t, L(0.2)), 800)
    def c5(c, t, L):
        nightsky(c, VW, VH, t, lerp(3.86, 3.95, ease(prog(t, L(0), 2.5))), "ship", gain=1.35); g = random.Random(5)
        for k in range(26): p = prog(t, L(0.55) + k * 0.1, 0.4); x, y = g.uniform(90, 1830), g.uniform(210, 740); z = g.uniform(0.7, 1.5); blue = k % 2; (p > 0) and (glow(c, x, y, (60 if blue else 110) * z * eout(p), "#8fc4ff" if blue else PINK, 0.8 if blue else 0.45, 0.06), blue and circle(c, x, y, 7 * z, "#ffffff"))
        seat(c, 330, 1010, 230, t); C(c, "PINK CLOUDS", 920, 960, vis(t, L(0.60)), 46, dot=PINK); C(c, "YOUNG BLUE STARS", 1530, 960, vis(t, L(0.74)), 46, dot="#8fc4ff")
    def c6(c, t, L):
        fz = L(0.62); tt = min(t, fz); ink(c, VW, VH, tt, 144); crash(c, VW, VH, 0.30 + 0.006 * (tt - L(0)), 960, 540, 620, 8, 40, 0, "A", 1.05, burst=0.8); g = random.Random(12)
        for k in range(12): nova(c, g.uniform(420, 1500), g.uniform(290, 800), (tt - L(0.10) - k * 0.55) / 1.3, g.uniform(0.6, 1.2))
        T(c, "MORE SUPERNOVAS", 1290, 110, 100, ACCENT, vis(t, L(0.2), L(0.62)), 1100); C(c, "FOR MILLIONS OF YEARS", 1290, 220, vis(t, L(0.46), L(0.62)), 42)
        if t > fz: q = eback(prog(t, fz, 0.4)); T(c, "TO YOU: PERFECTLY STILL", 1290, 110, 92, "#ffffff", vis(t, fz), 1150); hills(c, VW, lerp(1090, 990, q), 14, "#0a0420", 5, H=1080); seat(c, 330, 1030, 230 * q + 1, t); C(c, "ONE LIFETIME: TOO SHORT TO SEE IT MOVE", 1230, 960, vis(t, L(0.80)), 44, dot=TEAL)
    def hz(t): return (3.75 if S.ls(4) - 0.3 < t < S.ls(5) else 3.9), (1 - prog(t, S.ls(1) - 0.4, 0.3)) + prog(t, S.ls(4), 0.4)
    run(c, W, H, t, S, [c0, c1, c2, c3, c4, c5, c6], hz)

@lru_cache(maxsize=1)
def drifter():
    """index of a star of ours that starts at the Sun's kind of radius and is thrown far out by the toy collision"""
    o, cen, _, _ = sim("A"); a = np.linalg.norm(o[0, :13000] - cen[0, 0], axis=1); mid = np.linalg.norm(o[int(NF * .45), :13000], axis=1); e = np.linalg.norm(o[int(NF * .7), :13000], axis=1); s = np.where((a > 0.42) & (a < 0.55) & (o[int(NF * .7), :13000, 0] > 0), -abs(mid - 1.3) - abs(e - 1.75), -99); return int(np.argmax(s))
@lru_cache(maxsize=1)
def giant_img(r=520):
    R = int(r * 1.75); s = buf(2 * R, 2 * R); c = s.getCanvas(); c.clear(skia.ColorTRANSPARENT); x = y = R; glow(c, x, y, r * 1.74, "#ff5a2a", 0.75, 0.45); c.drawCircle(x, y, r, paint(shader=rad(x - r * 0.25, y - r * 0.25, r * 1.4, [(0, "#ffd9a0", 1), (0.4, "#ff8a3d", 1), (0.8, "#d63c1c", 1), (1, "#a02410", 1)])))
    cp = skia.Path(); cp.addCircle(x, y, r); c.clipPath(cp, doAntiAlias=True); g = random.Random(3)
    for k in range(40): an, d = g.random() * 6.28, g.random() ** 0.6 * r; glow(c, x + math.cos(an) * d, y + math.sin(an) * d, r * g.uniform(0.08, 0.3), "#ffc27a" if k % 2 else "#a02410", 0.35)
    return s.makeImageSnapshot()
def redgiant(c, x, y, r, t): put(c, giant_img(), x, y, 3.5 * r * (1 + 0.006 * math.sin(t * 2)), rot=t * 1.5)

def gx13_sun(c, W, H, t, S):
    def u0(c, t, L):
        ink(c, VW, VH, t); galaxy(c, VW, VH, t, 1200, 600, 620, "teal", 2, 35, 0, seed=1); an = math.radians(150 + t * 2); x, y = 1200 + math.cos(an) * 330, 600 + math.sin(an) * 330 * 0.82; p = vis(t, 0.2); glow(c, x, y, 90, ACCENT, 0.95 * p, 0.2); circle(c, x, y, 20 * p, "#fff6d0"); q = prog(t, L(0.62), 0.8)
        if q > 0: line(c, x, y, lerp(x, 1200, q), lerp(y, 600, q), "#ffffff", 7, 0.9, dash=([20, 14], 0)); C(c, "26,000 LIGHT-YEARS", 1300, 800, vis(t, L(0.7)), 46, dot=ACCENT)
        ph = eback(prog(t, L(0.30), 0.5)); c.save(); c.translate(330, 620); c.scale(max(0.01, ph), max(0.01, ph)); rrect(c, -14, -60, 28, 430, 8, "#c98a4b"); rrect(c, -270, -190, 540, 180, 24, TEAL_D); rrect(c, -270, -190, 540, 180, 24, "#ffffff", stroke=7); T(c, "HOME: THE SUN", 0, -135, 58, "#ffffff", 1, 480, stroke=0); T(c, "ONE QUIET SUBURB", 0, -65, 44, ACCENT, vis(t, L(0.88)), 480, stroke=0); c.restore()
    def u1(c, t, L):
        ink(c, VW, VH, t); q = prog(t, L(0), L(1.0) - L(0)); f = lerp(0.16, 0.62, q); i = drifter(); (x1, y1), _ = crash(c, VW, VH, f, 960, 560, 470, 8, 30, 0, "A", 0.9); o = sim("A")[0]; ks = [f - 0.0045 * j for j in range(44)]; Q = np.stack([simP_one(o, i, k) for k in ks if k > 0.14] or [simP_one(o, i, f)]); X, Y = cam(Q, 960, 560, 470, 8, 30, 0)
        for j in range(len(X) - 1): line(c, float(X[j]), float(Y[j]), float(X[j + 1]), float(Y[j + 1]), ACCENT, 8, 0.9 * (1 - j / 44))
        glow(c, float(X[0]), float(Y[0]), 80, ACCENT, 0.95, 0.2); circle(c, float(X[0]), float(Y[0]), 15, "#fff6d0"); C(c, "THE SUN?", float(X[0]), float(Y[0]) - 75, vis(t, L(0.1)), 40, dot=ACCENT); T(c, "NEW ADDRESS: FARTHER OUT", 1290, 110, 90, "#ffffff", vis(t, L(0.72)), 1150); C(c, "TOY SIMULATION · ONE POSSIBLE PATH", 1500, 1010, 1, 34, a=0.75)
    def u2(c, t, L):
        ink(c, VW, VH, t); m = ease(prog(t, L(0.42), 0.7)); crash(c, VW, VH, 0.30 + 0.05 * prog(t, L(0), 9), lerp(960, 560, m), 560, lerp(680, 430, m), 20, 15, 0, "A", 1.05); C(c, "LONG TAILS OF STARS", 1240, 100, vis(t, L(0.15), L(0.42)), 48, dot=TEAL)
        if m > 0:
            x = 1420 + 600 * (1 - m); rrect(c, x - 400, 260, 800, 600, 20, "#05020f"); c.save(); c.clipRect(skia.Rect.MakeLTRB(x - 392, 268, x + 392, 852)); it = [gitem(t, x - 110, 640, 105, "pale", 3, 72, -24, 1.6), gitem(t, x + 105, 560, 90, "ember", 3, 35, 10, 1.3, seed=3)]
            g = np.random.RandomState(2); u = g.rand(3000) ** 1.3; X1, Y1 = x + 130 + 60 * u + g.randn(3000) * 5, 520 - 250 * u + g.randn(3000) * 4; X2, Y2 = x - 170 - 170 * u ** 1.1 + g.randn(3000) * 7, 660 + 60 * np.sin(u * 2.6) + g.randn(3000) * 7; cc = ramp(0.45 + 0.4 * u, "teal"); it += [(X1, Y1, cc, 0.7), (X2, Y2, cc, 0.7)]; glowpts(c, VW, VH, it); c.restore(); rrect(c, x - 400, 260, 800, 600, 20, "#ffffff", stroke=7)
            T(c, "“THE MICE”", x, 190, 84, ACCENT, vis(t, L(0.82))); C(c, "REAL PAIR OF GALAXIES · DRAWN IMPRESSION", x, 930, vis(t, L(0.55)), 36, maxw=860)
    def u3(c, t, L):
        ink(c, VW, VH, t, 145, 0.9, v=120); galaxy(c, VW, VH, t, 1500, 330, 520, "pale", 2, 66, 25, 0.5); x, y = 900 + 40 * math.sin(t * 0.5), 620 + 14 * math.sin(t); shp = [(150, "#c9b8a5", 13), (225, "#e8c27a", 19), (310, "#4d96ff", 21), (400, "#e8705a", 16), (560, "#d8b48a", 46), (730, "#e3cf8f", 38)]
        for sgn in (0, 1):
            for k, (r, cc, z) in enumerate(shp):
                if not sgn: c.drawOval(skia.Rect.MakeLTRB(x - r, y - r * 0.3, x + r, y + r * 0.3), paint("#ffffff", 0.32, stroke=4))
                an = t * (1.5 - 0.2 * k) + k * 1.9; Y = y + math.sin(an) * r * 0.3
                if (Y > y) == bool(sgn): X = x + math.cos(an) * r; circle(c, X, Y, z, cc); circle(c, X - z * 0.3, Y - z * 0.3, z * 0.35, "#ffffff", 0.35); k == 5 and oval(c, X, Y, z * 1.9, z * 0.45, "#fff0c4", 0.9, stroke=7); k == 2 and C(c, "YOU", X, Y - 62, vis(t, L(0.2)), 36, dot="#4d96ff")
            if not sgn: sun(c, x, y, 58, t, glow=0.8)
        T(c, "NO DANGER OF DESTRUCTION", 1240, 110, 88, "#ffffff", vis(t, L(0.22)), 1150); C(c, "NASA: EARTH AND SOLAR SYSTEM SURVIVE THE CRASH", 960, 950, vis(t, L(0.36)), 42, dot=TEAL)
    def u4(c, t, L):
        ink(c, VW, VH, t, 146, 0.7); galaxy(c, VW, VH, t, 1450, 330, 420, "pale", 2, 60, 15, 0.45); q = ease(prog(t, L(0.24), L(0.66) - L(0.24))); r = lerp(70, 520, q); x, y = 480, 640
        if q <= 0.01: sun(c, x, y, 70, t)
        else: redgiant(c, x, y, r, t)
        for k, (d, cc, z) in enumerate(((640, "#c9b8a5", 13), (800, "#e8c27a", 20), (960, "#4d96ff", 22), (1130, "#e8705a", 16))): X = x + d; Y = y + 34 * math.sin(t * 0.8 + k); circle(c, X, Y, z, cc); lerp(0, 1, q) > 0.3 and glow(c, X - z * 0.4, Y, z * 1.8, EMBER, 0.45 * q)
        C(c, "EARTH", x + 960, y + 90, vis(t, 0.3), 36); C(c, "THE SUN'S FUEL RUNS LOW", 1290, 110, vis(t, L(0.12), L(0.42)), 44, dot=ACCENT); T(c, "RED GIANT", 1390, 130, 130, EMBER, vis(t, L(0.44)), 900); C(c, "≈5 BILLION YEARS FROM NOW", 1390, 250, vis(t, L(0.46)), 42); C(c, "SIZES AND DISTANCES NOT TO SCALE", 1450, 1010, 1, 34, a=0.7); T(c, "GALAXY CRASH: SURVIVED", 1400, 860, 76, TEAL, vis(t, L(0.72)), 980)
    def hz(t): return (4.0 if t < S.ls(2) - 0.2 else 5.0), prog(t, S.ls(1), 0.4)
    run(c, W, H, t, S, [u0, u1, u2, u3, u4], hz)
def simP_one(o, i, f): x = clamp(f) * (NF - 1); k = min(int(x), NF - 2); q = x - k; return o[k, i] * (1 - q) + o[k + 1, i] * q

def gx13_bh(c, W, H, t, S):
    def b0(c, t, L):
        ink(c, VW, VH, t, 139, 0.6); p = vis(t, L(0.05)); q = eout(prog(t, L(0.58), 0.9)); a_ = 380 * q; glowpts(c, VW, VH, [gitem(t, 430, 600, 360, spin=6), gitem(t, 1330, 600, 430, "ember", 6, 60, 25, seed=4)], a=0.5); q > 0 and (glow(c, 1330, 600, a_ * 1.35, EMBER, 0.75, 0.62), circle(c, 1330, 600, a_, "#05020c"), circle(c, 1330, 600, a_, "#ffe2b0", stroke=8)); r = 380 / 25 * (1 + 0.4 * (1 - eout(p))); glow(c, 430, 600, 90, TEAL, 0.9 * p, 0.2); circle(c, 430, 600, r, "#05020c", p); circle(c, 430, 600, r, "#ffe2b0", p, stroke=4)
        T(c, "4 MILLION SUNS", 430, 790, 78, TEAL, vis(t, L(0.34)), 660); C(c, "MILKY WAY", 430, 420, p, 44, dot=TEAL); q > 0 and T(c, "100+ MILLION", 1330, 565, 100, "#ffffff", vis(t, L(0.8)), 660); T(c, "SUNS", 1330, 665, 70, "#ffffff", vis(t, L(0.84))); C(c, "ANDROMEDA", 1330, 130, vis(t, L(0.6)), 44, dot=EMBER); C(c, "WIDTHS ROUGHLY TO SCALE", 430, 1000, vis(t, L(0.66)), 34)
    def b1(c, t, L):
        ink(c, VW, VH, t, 139, 0.6); q = prog(t, L(0), L(0.95) - L(0)); swirl_bg(c, t, 0.4, "pale"); R = lerp(430, 60, ease(q)); an = t * 1.2 + 7 * q ** 2; e = prog(t, L(0.93), 0.35); g = random.Random(8)
        for k in range(16):  # slingshot stars
            q2 = (t * 0.3 + k * 0.137) % 1; a0 = k * 2.4; r0 = 560 * (1 - q2 * 1.7) if q2 < 0.5 else 90 + 1900 * (q2 - 0.5); a1 = a0 + (0 if q2 < 0.5 else 1.1); x, y = 960 + math.cos(a1) * r0, 560 + math.sin(a1) * r0 * 0.6; q2 > 0.5 and line(c, x - math.cos(a1) * 70, y - math.sin(a1) * 42, x, y, "#ffffff", 5, 0.5); circle(c, x, y, 7, "#cfe0ff", 0.9)
        for s_, cc, r in ((1, TEAL, 40), (-1, EMBER, 62)):
            for j in range(18): a2 = an - j * 0.07; rr = R * (0.62 if s_ < 0 else 1.0); circle(c, 960 + s_ * math.cos(a2) * rr, 560 + s_ * math.sin(a2) * rr * 0.55, 6, cc, 0.7 * (1 - j / 18) * (1 - e))
            rr = R * (0.62 if s_ < 0 else 1.0) * (1 - e); bhole(c, 960 + s_ * math.cos(an) * rr, 560 + s_ * math.sin(an) * rr * 0.55, r, t, cc, 1 - e * (s_ > 0))
        e > 0 and glow(c, 960, 560, 420 * e, "#ffffff", 0.7 * (1 - prog(t, L(0.96), 0.6))); C(c, "SINKING TO THE CENTRE", 1290, 100, vis(t, L(0.12), L(0.4)), 44); C(c, "STARS CARRY THEIR ENERGY AWAY", 1290, 100, vis(t, L(0.46), L(0.8)), 44, dot="#cfe0ff"); T(c, "TWO BECOME ONE", 960, 970, 100, ACCENT, vis(t, L(0.86)))
    def b2(c, t, L):
        ink(c, VW, VH, t, 147, 0.5); chandra(c, t, 960, 560, 1.0); T(c, "CLOSEST CONFIRMED PAIR", 1290, 110, 88, "#ffffff", vis(t, L(0.62)), 1150); T(c, "570 LIGHT-YEARS", 960, 800, 84, ACCENT, vis(t, 0.2 + L(0))); line(c, 260, 950, 1660, 950, "#ffffff", 7, 0.5); q = prog(t, L(0.25), 1.0); x = 260 + 1400 * 2 / 13.8 * q
        circle(c, 260, 950, 13, PINK); circle(c, 1660, 950, 13, TEAL); T(c, "BIG BANG", 260, 1010, 38, PALE, 1, w=700, stroke=0); T(c, "TODAY", 1660, 1010, 38, PALE, 1, w=700, stroke=0); circle(c, x, 950, 20, ACCENT, q); C(c, "+2 BILLION YEARS: WE SEE IT HERE", x + 40, 885, vis(t, L(0.42)), 36, dot=ACCENT, align="l"); C(c, "MG B2016+112 · FROM THAT ERA · ILLUSTRATION", 1290, 220, vis(t, L(0.7)), 36, maxw=1100)
    def b3(c, t, L):
        ink(c, VW, VH, t, 147, 0.5); q = ease(prog(t, L(0.40), L(0.8) - L(0.40))); T(c, "NOT LOCKED TOGETHER YET", 1290, 110, 88, "#ffffff", vis(t, L(0.05)), 1150); X = lambda f: 350 + 1300 * f; line(c, X(0), 520, X(1), 520, "#ffffff", 8, 0.35); rrect(c, X(0.82), 460, X(1) - X(0.82), 120, 20, TEAL, 0.28); C(c, "BOUND: UNDER ≈100 LY", X(0.86), 650, vis(t, L(0.2)), 36, dot=TEAL); C(c, "NOW: 570 LY", X(0.05), 650, 1, 36, dot=ACCENT)
        x = X(q); d = lerp(150, 0, q); bhole(c, x - d, 520, 40, t, EMBER); bhole(c, x + d * 0.4, 520, 40, t, PINK, 1 if d > 6 else 0); T(c, f"{2 * q:.1f} BILLION YEARS", 960, 330, 110, ACCENT, vis(t, L(0.4)), 1100); hx, hy = 960, 860; k = (t * 0.25) % 1
        for sg in (-1, 1): c.drawPath(poly([(hx - 80, hy + sg * 110), (hx + 80, hy + sg * 110), (hx, hy)]), paint("#ffffff", 0.16)); rrect(c, hx - 100, hy + sg * 118 - 9, 200, 18, 9, "#c98a4b")
        c.drawPath(poly([(hx - 80 * (1 - k), hy - 110 * (1 - k)), (hx + 80 * (1 - k), hy - 110 * (1 - k)), (hx, hy)]), paint(ACCENT)); c.drawPath(poly([(hx - 80, hy + 110), (hx + 80, hy + 110), (hx + 50 * k, hy + 110 - 70 * k), (hx - 50 * k, hy + 110 - 70 * k)]), paint(ACCENT)); line(c, hx, hy, hx, hy + 100, ACCENT, 5); C(c, "RESEARCHERS' ESTIMATE", 1390, 860, vis(t, L(0.55)), 38); C(c, "NO HURRY", 520, 860, vis(t, L(0.86)), 44, dot=PINK)
    def b4(c, t, L):
        fill_bg(c, VW, VH, "#0a0424", "#24164f"); t0 = L(0.18); xs, ys = np.meshgrid(np.linspace(-80, 2000, 53), np.linspace(-60, 1140, 31)); d = np.hypot(xs - 960, (ys - 420) * 1.25); v = np.clip((t - t0) * 620 - d, 0, None); amp = np.where(v > 0, np.minimum(v / 120, 1) * np.exp(-v / 1500), 0); dz = amp * 26 * np.sin(v / 46); ux = xs + dz * (xs - 960) / np.maximum(d, 60); uy = ys + dz * 1.3
        for r_ in range(0, 31): p = skia.Path(); p.addPoly([skia.Point(float(a), float(b)) for a, b in zip(ux[r_], uy[r_])], False); c.drawPath(p, paint(VIO, 0.55, stroke=3))
        for k in range(0, 53, 2): p = skia.Path(); p.addPoly([skia.Point(float(a), float(b)) for a, b in zip(ux[:, k], uy[:, k])], False); c.drawPath(p, paint(TEAL, 0.38, stroke=3))
        if t < t0: an = t * 9; R = 75 * (1 - prog(t, L(0), t0 - L(0))) + 24; [bhole(c, 960 + s_ * math.cos(an) * R, 420 + s_ * math.sin(an) * R * 0.6, 34, t, cc) for s_, cc in ((1, TEAL), (-1, EMBER))]
        else: q = prog(t, t0, 0.7); bhole(c, 960, 420, 58, t, EMBER); glow(c, 960, 420, 700 * eout(q), "#ffffff", 0.8 * (1 - q))
        T(c, "GRAVITATIONAL WAVES", 1240, 110, 96, "#ffffff", vis(t, L(0.55)), 1150); rect(c, 0, 1000, VW, 80, "#0c0726"); seat(c, 960, 1010, 250, t); C(c, "YOU: FEELING NOTHING", 1530, 790, vis(t, L(0.78)), 46, dot=ACCENT); C(c, "RIPPLES HUGELY EXAGGERATED", 420, 860, vis(t, L(0.3)), 34)
    def b5(c, t, L):
        g = lerp(5.1, 7.0, ease(prog(t, L(0), L(0.5) - L(0)))); nightsky(c, VW, VH, t, g, "ship"); seat(c, 330, 1010, 230, t); C(c, "NO SPIRAL ARMS", 1560, 600, vis(t, L(0.24), L(0.42)), 42); C(c, "NO SILVER RIVER", 1560, 600, vis(t, L(0.42), L(0.6)), 42); C(c, "ONE SMOOTH BALL OF STARS", 1470, 700, vis(t, L(0.62), L(0.84)), 42, dot="#ffe3b8"); T(c, "“MILKOMEDA”", 1360, 940, 130, ACCENT, vis(t, L(0.88)), 900)
    def hz(t): return lerp(5.1, 7, ease(prog(t, S.ls(5), S.lt(5, 0.5) - S.ls(5)))), prog(t, S.ls(5), 0.3)
    run(c, W, H, t, S, [b0, b1, b2, b3, b4, b5], hz)

@lru_cache(maxsize=1)
def motion():
    g = np.random.RandomState(4); n = 9000; a = np.stack([g.randn(n) * 0.17, 0.62 + g.randn(n) * 0.10], 1); m = 5200; b = np.stack([np.clip(g.randn(m) * 0.62, -1.35, 1.35), g.randn(m) * 0.075], 1); return a.astype(np.float32), b.astype(np.float32)
def passport(c, x, y, s, colr, born, seed, t, p, stampcol):
    if p <= 0: return
    c.save(); c.translate(x, y + (1 - eout(p)) * 400); c.rotate(-4 if seed % 2 else 4); c.scale(s, s); rrect(c, -270, -340, 540, 680, 30, mix(colr, "#000000", 0.55)); rrect(c, -245, -315, 490, 630, 20, "#fff6e6"); T(c, "STAR PASSPORT", 0, -270, 46, DEEP, 1, 440, stroke=0); rrect(c, -210, -230, 190, 200, 14, "#120a30"); glow(c, -115, -130, 90, colr, 1, 0.2); circle(c, -115, -130, 28, "#ffffff")
    T(c, "BORN IN:", 105, -190, 38, "#6a5f90", 1, 220, stroke=0); [T(c, w_, 105, -135 + 52 * i, 46, DEEP, 1, 225, stroke=0) for i, w_ in enumerate(born)]; g = random.Random(seed)
    rrect(c, -210, 5, 420, 90, 8, "#120a30"); c.drawRect(skia.Rect.MakeLTRB(-205, 10, 205, 90), paint(shader=lin(-205, 0, 205, 0, [(0, "#6a3df0", 1), (0.35, "#2fa9e0", 1), (0.6, "#7fd04a", 1), (0.8, "#ffb02e", 1), (1, "#e0372e", 1)])))
    for k in range(16): rect(c, g.uniform(-200, 195), 10, g.uniform(3, 11), 80, "#120a30", 0.9)
    T(c, "CHEMISTRY", 0, 128, 36, "#6a5f90", 1, stroke=0); rrect(c, -210, 160, 420, 90, 8, "#e8def8"); pts = [(-190 + k * 19, 205 + (24 * math.sin(k * 0.35 + t * 3) if seed % 2 == 0 else 34 * math.sin(k * 1.5 + t * 6))) for k in range(21)]; c.drawPath(poly(pts, False), paint(colr, 1, stroke=8)); T(c, "MOTION", 0, 280, 36, "#6a5f90", 1, stroke=0); c.restore()
def omega(c, W, H, t, x, y, s, a=1.0, gain=1.0): P, rgb, w = ball("ember", 15000, 11, 0.24); X, Y = cam(P, x, y, s, t * 5, 20); glowpts(c, W, H, [(X, Y, rgb * 0.6 + 0.4 * np.array([1, .9, .75], np.float32), w * 1.1)], gain=gain, a=a); glow(c, x, y, s * 0.45, "#fff0cf", 0.35 * a)

def gx13_twist(c, W, H, t, S):
    def w0(c, t, L):
        q = ease(prog(t, L(0.35), L(0.95) - L(0.35))); ink(c, VW, VH, t); s = lerp(2600, 560, q); crash(c, VW, VH, 0.62, 960, 560, s, 20 + t * 4, 55, -12, "B", lerp(0.9, 1.05, q)); (q < 0.7) and seat(c, 960, 900, lerp(420, 60, q), t, a=1 - prog(q, 0.45, 0.25)); dash_ring(c, 960, 700 if q < 0.5 else lerp(700, 660, q), 60, t, ACCENT, prog(q, 0.5, 0.3)); C(c, "YOU ARE HERE", 960, 830, prog(q, 0.8, 0.2), 44, dot=ACCENT); T(c, "IT ALREADY HAPPENED", 960, 110, 124, ACCENT, vis(t, L(0.72)))
    def w1(c, t, L):
        ink(c, VW, VH, t, 148, 0.4); a, b = motion(); cx, cy = 1230, 560; p = prog(t, L(0.36), 0.8); rrect(c, 640, 150, 1200, 780, 24, "#0d0730", 0.92); line(c, 700, cy + 100, 1780, cy + 100, "#ffffff", 4, 0.5); line(c, cx, 190, cx, 880, "#ffffff", 4, 0.3); j = 1 + 0.02 * math.sin(t * 2); it = [(cx + a[:, 0] * 400, cy + 100 - a[:, 1] * 400, np.tile(np.array([[.36, .9, .85]], np.float32), (len(a), 1)), 0.34 * prog(t, 0.2 + L(0), 0.8)), (cx + b[:, 0] * 400 * j * eout(p), cy + 100 - b[:, 1] * 400, np.tile(np.array([[1, .5, .18]], np.float32), (len(b), 1)), 0.42 * p)]; glowpts(c, VW, VH, it)
        C(c, "MOST STARS NEAR US: ORBITING", cx, 215, vis(t, L(0.05)), 36, dot=TEAL); q = ease(prog(t, L(0.42), 0.5)); q > 0 and rrect(c, cx - 500 * q, cy + 100 - 78, 1000 * q, 156, 78, EMBER, 0.95, stroke=9, dash=([26, 16], -t * 40)); T(c, "SAUSAGE", cx, 800, 110, EMBER, vis(t, L(0.44))); T(c, "MOVING IN OR OUT →", cx, 900, 36, PALE, 1, w=700, stroke=0); c.save(); c.translate(672, 540); c.rotate(-90); T(c, "GOING AROUND →", 0, 0, 36, PALE, 1, w=700, stroke=0); c.restore()
        T(c, "GAIA-", 310, 330, 100, "#ffffff", vis(t, L(0.26)), 540); T(c, "SAUSAGE-", 310, 440, 100, EMBER, vis(t, L(0.31)), 540); T(c, "ENCELADUS", 310, 550, 100, "#ffffff", vis(t, L(0.36)), 540); C(c, "SPOTTED IN 2018", 310, 700, vis(t, L(0.6)), 42, dot=ACCENT); C(c, "MOTION CHART, SIMPLIFIED", 1240, 1000, vis(t, L(0.7)), 36)
    def w2(c, t, L):
        ink(c, VW, VH, t, 149, 1.0); rect(c, 0, 0, VW, VH, "#04020c", 0.93); g = random.Random(17); mx = 60 * math.sin(t * 0.5); cp = skia.Path(); cp.addCircle(690, 540, 430); cp.addCircle(1230, 540, 430); c.save(); c.clipPath(cp, doAntiAlias=True); c.drawImage(sky_img(VW, VH, "#120a38", "#2a1a60", 149, 1.0), 0, 0); n = 25 * prog(t, L(0.30), L(0.72) - L(0.30))
        for k in range(25): x, y = g.uniform(330, 1590) + mx, g.uniform(210, 870); p = clamp(n - k); (p > 0) and (glow(c, x, y, 58 * eback(p), EMBER, 0.95, 0.1), circle(c, x, y, 11, "#fff0dc"))
        c.restore(); c.drawPath(cp, paint("#3a3170", 1, stroke=26)); rrect(c, 905, 60, 110, 110, 20, "#3a3170"); T(c, f"{math.ceil(n)}", 960, 540, 260, "#ffffff", float(n > 0), 400); C(c, "POSSIBLE IMMIGRANT STARS", 960, 720, vis(t, L(0.55)), 46, dot=EMBER); C(c, "BINOCULARS ARE ENOUGH", 960, 1020, vis(t, L(0.84)), 42)
    def w3(c, t, L):
        ink(c, VW, VH, t); swirl_bg(c, t, 0.35); T(c, "STARS REMEMBER", 960, 100, 110, "#ffffff", vis(t, L(0.1))); passport(c, 560, 600, 1.05, TEAL, ("MILKY", "WAY"), 2, t, prog(t, L(0.28), 0.6), TEAL); passport(c, 1360, 600, 1.05, EMBER, ("ANOTHER", "GALAXY"), 3, t, prog(t, L(0.40), 0.6), EMBER); stamp(c, "LOCAL", 560, 850, prog(t, L(0.90), 0.3), 1, TEAL_D, -8, 76); stamp(c, "IMMIGRANT", 1360, 850, prog(t, L(0.80), 0.3), 1, "#d6382a", 7, 76)
    def w4(c, t, L):
        z = ease(prog(t, L(0.50), L(0.68) - L(0.50)))
        if z < 1:
            nightsky(c, VW, VH, t, 0.0, "town"); seat(c, 330, 1010, 230, t); glowpts(c, VW, VH, [bitem(t, 1300, 420, 46, "pale", 6, 1600, 1, 0, 5)]); glow(c, 1300, 420, 34, "#fff0cf", 0.9); dash_ring(c, 1300, 420, 80, t, ACCENT, vis(t, L(0.22)), 7); C(c, "OMEGA CENTAURI", 1300, 560, vis(t, L(0.36)), 50, dot=EMBER); C(c, "DARK SKY · FROM THE TROPICS OR THE SOUTH", 1200, 100, vis(t, L(0.08)), 40)
        if z > 0: r = lerp(40, 1300, z); X, Y = lerp(1300, 960, z), lerp(420, 540, z); c.save(); cp = skia.Path(); cp.addCircle(X, Y, r); c.clipPath(cp, doAntiAlias=True); ink(c, VW, VH, t, 150, 0.8, "#120509", "#33161c"); omega(c, VW, VH, t, X, Y, lerp(60, 620, z)); c.restore(); z < 1 and c.drawCircle(X, Y, r, paint(ACCENT, 1, stroke=8)); T(c, "MILLIONS OF STARS", 960, 110, 110, "#ffffff", vis(t, L(0.66), L(0.84)), 1500); T(c, "HEART OF THE LOST GALAXY?", 960, 110, 110, ACCENT, vis(t, L(0.85)), 1600)
    def w5(c, t, L):
        ink(c, VW, VH, t, 150, 0.8, "#120509", "#33161c"); omega(c, VW, VH, t, 1130, 460, 480); stamp(c, "NOT PROVEN YET", 1130, 420, vis(t, L(0.05), L(0.34)), 1, "#ffffff", -8, 100); q = ease(prog(t, L(0.30), 0.7)); c.save(); c.translate(0, (1 - q) * 400); hills(c, VW, 930, 26, "#0a0410", 5, H=1080); seat(c, 400, 1010, 300, t); c.restore(); C(c, "SEEN WITH YOUR OWN EYES", 1200, 880, vis(t, L(0.48)), 46, dot=TEAL); C(c, "THE CORE OF ANOTHER GALAXY?", 1260, 985, vis(t, L(0.68)), 46, dot=EMBER)
    def w6(c, t, L):
        ink(c, VW, VH, t); it = [gitem(t, 960, 560, 480, pitch=50)]
        for k, (x, y, s, nm) in enumerate(((160, 240, 120, "ember"), (1780, 300, 130, "pale"), (1700, 900, 110, "ember"), (240, 930, 100, "pale"))):
            q = ease(prog(t, L(0) - 0.3 + 1.25 * k, 3.4)); X, Y = lerp(x, 960, q), lerp(y, 560, q); sp = 1 + 2.6 * q ** 2; it.append(bitem(t, X, Y, s * sp, nm, (1 - 0.6 * q) * 1.6, 3000, lerp(1, 0.6, q), -20, 20 + k))
        glowpts(c, VW, VH, it); T(c, "PARTLY MADE OF THEM", 960, 110, 120, ACCENT, vis(t, L(0.38)), 1500); C(c, "SOME OF YOUR NIGHT SKY WAS BORN SOMEWHERE ELSE", 960, 1000, vis(t, L(0.72)), 44, dot=EMBER)
    run(c, W, H, t, S, [w0, w1, w2, w3, w4, w5, w6])

def gx13_end(c, W, H, t, S):
    def e0(c, t, L):
        ink(c, VW, VH, t); q = prog(t, 0, L(1)); crash(c, VW, VH, lerp(0.14, 0.7, ease(q)), 960, 560, 560, 10, 36, 0, "A", 1.05)
        for s, x, y, f, d in (("THE SKY LIGHTS UP", 400, 150, 0.16, PINK), ("THE SUN MOVES HOUSE", 1500, 150, 0.30, ACCENT), ("ALMOST NO STARS TOUCH", 1470, 265, 0.42, TEAL)): C(c, s, x, y, vis(t, L(f)), 44, dot=d)
        T(c, "TWO CROWDS, ONE CITY", 960, 950, 104, "#ffffff", vis(t, L(0.80)), 1300)
    def e1(c, t, L):
        ink(c, VW, VH, t); T(c, S.opts["q"], 960, 150, 104, ACCENT, vis(t, L(0)), 1760)
        for sg, im, lb, f in ((-1, thumb(3.75, gr="ship"), "WALL OF STARS", 0.2), (1, thumb(3.92, gr="ship"), "FIREWORKS", 0.4)):
            p = eout(prog(t, L(f) - 0.4, 0.5)); x = 960 + sg * lerp(1300, 440, p); put(c, im, x, 560, 800, 545); rrect(c, x - 400, 288, 800, 545, 18, TEAL if sg < 0 else PINK, 1, stroke=10); T(c, lb, x, 890, 72, "#ffffff", p, 760)
        for k in range(5): nova(c, 1130 + (k * 137) % 560, 360 + (k * 89) % 260, ((t - L(0.55)) * 0.7 + k * 0.23) % 1.3 if t > L(0.6) else 0, 0.5)
        T(c, "Tell me in the comments", 960, 1000, 50, "#ffffff", prog(t, L(0.75), 0.5), w=700)
    run(c, W, H, t, S, [e0, e1])

# ==================================================================  SHORTS (1080x1920; content 0.20H-0.58H, captions 0.635H, CTA 0.75H)
def low(c, W, H, t, name="teal", a=0.55):
    """a huge tilted galaxy filling the lower third, so the space under the captions isn't blank"""
    galaxy(c, W, H, t, 540, 1700, 760, name, 3, 66, -10, a, 0.8, 9000, seed=6)
def home_low(c, W, H, t): ground(c, W, H, "town"); seat(c, 320, 1800, 260, t)
def gx13_s_hook(c, W, H, t, S):
    ink(c, W, H, t, 151); low(c, W, H, t); crash(c, W, H, lerp(0.06, 0.29, prog(t, 0, S.dur)), 540, 780, 330, 8, 38, 4, "A", 1.1); kit.hook(c, W, H, t, S)
def gx13_s_marble(c, W, H, t, S):
    L = lambda f: S.lt(0, f); ink(c, W, H, t, 152); low(c, W, H, t, "ember"); p = ease(prog(t, 0.05, 0.9)); A, K, B_ = (210, 520), (180, 1090), (870, 1010); road = [bez(A, K, B_, u / 30) for u in range(31)]; q = prog(t, L(0.42), 0.6)
    if q > 0: m = max(2, int(31 * q)); c.drawPath(poly(road[:m], False), paint("#372c6e", 1, stroke=74)); c.drawPath(poly(road[:m], False), paint(ACCENT, 0.9, stroke=6, dash=([28, 22], 0)))
    sun(c, *A, lerp(150, 2, p), t, a=1 - p); p > 0.02 and marble(c, *A, lerp(130, 72, p)); C(c, "THE SUN", 440, 480, vis(t, L(0.1)), 46, dot=ACCENT)
    if q > 0.6: marble(c, *B_, 72 * eback(prog(t, L(0.42) + 0.4, 0.4)), "#ff6a4a"); C(c, "THE NEXT STAR", 800, 900, vis(t, L(0.55)), 42, dot="#ff6a4a")
    d = prog(t, L(0.58), L(1) - L(0.58) + 0.3)
    if d > 0: X, Y = bez(A, K, B_, lerp(0.1, 0.88, d)); X2, Y2 = bez(A, K, B_, lerp(0.1, 0.88, d) + 0.02); c.save(); c.translate(X, Y - 14); c.rotate(math.degrees(math.atan2(Y2 - Y, X2 - X))); rrect(c, -46, -30, 92, 30, 12, TEAL); rrect(c, -26, -54, 54, 30, 12, "#bff5ee"); circle(c, -26, 2, 12, "#05020c"); circle(c, 28, 2, 12, "#05020c"); c.restore()
    T(c, f"{290 * ease(prog(t, L(0.62), 1.4)):.0f} KM", 690, 680, 170, "#ffffff", vis(t, L(0.62)), 680); RM(c, 690, 785, vis(t, L(0.30)), 40) if t > L(0.30) else None
def gx13_s_swarm(c, W, H, t, S):
    ink(c, W, H, t, 153); swarm(c, W, H, t + 3, 0.0, 1.0, 0.8); T(c, "SO MANY GAPS", 540, 760, 130, "#ffffff", vis(t, S.lt(0, 0.4)), 980); C(c, "OURS", 860, 460, vis(t, 0.2), 46, dot=TEAL); C(c, "THEIRS", 230, 460, vis(t, 0.35), 46, dot=EMBER)
def gx13_s_gas(c, W, H, t, S):
    L = lambda f: S.lt(0, f); ink(c, W, H, t, 154); low(c, W, H, t, "ember", 0.5); q = prog(t, -0.6, L(0.52) + 0.6); gasclash(c, t, 540, 750, 400, q, prog(t, L(0.66), 1.6)); C(c, "CRASH", 540, 430, vis(t, L(0.5), L(0.75)), 60, dot=PINK); C(c, "NEW STARS", 540, 1090, vis(t, L(0.8)), 54, dot="#9fd0ff")
def gx13_s_coin(c, W, H, t, S):
    L = lambda f: S.lt(0, f); ink(c, W, H, t, 155); low(c, W, H, t); q = prog(t, 0, L(0.36)); f = 1 - 0.75 * ease(prog(t, L(0.36), 0.5)); glowpts(c, W, H, [gitem(t, 270, 930, 250, k=f), gitem(t, lerp(840, 720, q), lerp(440, 530, q), 230, "ember", 6, 64, 28, f, seed=4)])
    if f > 0.9: arrow(c, lerp(740, 620, q), 610, lerp(560, 480, q), 730, "#ffffff", 11, 1, dash=([24, 16], -t * 60)); C(c, "ANDROMEDA", 700, 1010, vis(t, L(0.17)), 46, dot=EMBER); C(c, "US", 270, 720, vis(t, 0.3), 46, dot=TEAL)
    z = prog(t, L(0.38), 0.3)
    if z > 0: s_ = prog(t, L(0.38), L(0.66) - L(0.38)); hh = 170 * math.sin(math.pi * s_); c.save(); c.translate(540, 760 - hh); c.scale(z, z); c.translate(-540, -760); coin(c, 540, 760, 235, s_ * math.pi * 7.5 if s_ < 1 else math.pi * 7.5 + (t - L(0.66)) * 2.2, t); c.restore()
    C(c, "SAWALA ET AL. · NATURE ASTRONOMY, 2025", 540, 1085, vis(t, L(0.42)), 40); T(c, "NEXT 10 BILLION YEARS", 540, 455, 76, "#ffffff", vis(t, L(0.80)), 960)
def gx13_s_before(c, W, H, t, S):
    L = lambda f: S.lt(0, f); ink(c, W, H, t, 156); q = prog(t, 0, L(0.95)); (x, y), _ = crash(c, W, H, lerp(0.02, 0.62, q), 540, 760, 430, 12, 42, -6, "B", 1.1); T(c, "11 BILLION YEARS AGO", 540, 450, 84, "#ffffff", vis(t, L(0.15), L(0.60)), 980); C(c, "ITS STARS ARE STILL HERE", 540, 1080, vis(t, L(0.66)), 48, dot=EMBER); home_low(c, W, H, t)
def gx13_s_end(c, W, H, t, S):
    wall = S.opts.get("look") == "wall"; nightsky(c, W, H, t, lerp(3.0, 3.75, ease(t / 2)) if wall else 3.9 + 0.02 * t, "town" if wall else "ship", gain=1.0 if wall else 1.3, cy=0.43); seat(c, 320, 1800 if wall else 1760, 260, t); kit.end_short(c, W, H, t, S, lambda *a: None, lambda *a: None, dict(accent=ACCENT))

# ---- Earth inside a nebula
def frame_im(c, im, x0, y0, x1, y1, colr, z=1.0, a=1.0):
    c.save(); c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), 28, 28), doAntiAlias=True); put(c, im, (x0 + x1) / 2, (y0 + y1) / 2 + 40, 1080 * z, 1920 * z, a); c.restore(); rrect(c, x0, y0, x1 - x0, y1 - y0, 28, colr, a, stroke=8)
def gx13_n_expect(c, W, H, t, S):
    L = lambda f: S.lt(0, f); d = ease(prog(t, L(0.80), 0.35)); put(c, nebsky(W, H, "photo"), 540, 960, 1080 * (1.05 + 0.012 * t), 1920 * (1.05 + 0.012 * t)); stars(c, W, H, t, 0.7, 157)
    if d > 0: put(c, nebsky(W, H, "eye"), 540, 960, 1080 * (1.05 + 0.012 * t), 1920 * (1.05 + 0.012 * t), d); stamp(c, "NOPE", 540, 760, prog(t, L(0.84), 0.25), 1, "#ffffff", -8, 150)
    g = random.Random(4)
    for k in range(9): x, y = g.uniform(60, 1020), g.uniform(500, 1100); z = (0.5 + 0.5 * math.sin(t * 3 + k)) * (1 - d); glow(c, x, y, 60, "#ffffff", 0.7 * z, 0.05); circle(c, x, y, 6, "#ffffff", z)
    home_low(c, W, H, t); kit.hook(c, W, H, t, S)
def gx13_n_camera(c, W, H, t, S):
    L = lambda f: S.lt(0, f); ink(c, W, H, t, 158); low(c, W, H, t, "ember", 0.5); m = ease(prog(t, L(0.50), 0.5)); ph, ey = nebsky(W, H, "photo"), nebsky(W, H, "eye")
    if m < 1:
        e = prog(t, 0, L(0.30)); frame_im(c, ph, 70, 390, 1010, 735, TEAL, 0.95, 1); rrect(c, 74, 394, 932, 337, 24, "#05020f", 0.92 * (1 - e) ** 1.5); clock(c, 930, 470, 52, e); C(c, "CAMERA", 100, 690, 1, 46, dot=TEAL, align="l"); C(c, "LONG EXPOSURE", 750, 690, vis(t, L(0.15)), 40)
        p = prog(t, L(0.30), 0.4); rrect(c, 70, 765, 940, 345, 28, "#05020f"); frame_im(c, ey, 70, 765, 1010, 1110, "#cfd6e6", 0.95, max(p, 0.004)); rrect(c, 70, 765, 940, 345, 28, "#cfd6e6", stroke=8); bl = 1 if (t * 0.5) % 1 > 0.08 else 0.12
        for sg in (-1, 1): X = 540 + sg * 120; oval(c, X, 915, 88, 62 * bl, "#fff6e6"); bl > 0.5 and (circle(c, X + 14 * math.sin(t * 1.4), 908, 34, TEAL_D), circle(c, X + 14 * math.sin(t * 1.4), 908, 17, "#05020c"), circle(c, X + 10 + 14 * math.sin(t * 1.4), 898, 7, "#ffffff"))
        C(c, "YOUR EYES", 100, 1062, 1, 46, dot="#cfd6e6", align="l"); C(c, "NO SAVE BUTTON", 755, 1062, p, 40)
    if m > 0:
        with Layer(c, m):
            ink(c, W, H, t, 158); low(c, W, H, t, "ember", 0.5); q = ease(prog(t, L(0.56), L(0.98) - L(0.56))); r = lerp(60, 250, q); c.save(); cp = skia.Path(); cp.addCircle(540, 775, r); c.clipPath(cp, doAntiAlias=True); put(c, puff("#9fb0b4", "#8f9aa6", 21), 540, 775, r * 2.7, a=0.75); c.restore(); dash_ring(c, 540, 775, r + 14, t, "#cfd6e6", 0.8, 5); T(c, "CLOSER", 540, 455, 96, "#ffffff", vis(t, L(0.56)), 420); T(c, "BIGGER, NOT BRIGHTER", 540, 1085, 76, ACCENT, vis(t, L(0.72)), 960)
def gx13_n_empty(c, W, H, t, S):
    L = lambda f: S.lt(0, f); put(c, nebsky(W, H, "eye"), 540, 960, 1080, 1920); stars(c, W, H, t, 0.6, 159); low(c, W, H, t, "pale", 0.45); g = random.Random(2)
    for k, (x0, lb, n, cc, f) in enumerate(((60, "LAB VACUUM", 150, "#8fd8ff", 0.62), (560, "NEBULA", 5, PINK, 0.02))):
        p = eback(prog(t, L(f) if k == 0 else 0.1, 0.4))
        if p <= 0: continue
        c.save(); c.translate(x0 + 230, 740); c.scale(p, p); rrect(c, -230, -260, 460, 560, 46, "#0b0622", 0.9); rrect(c, -230, -260, 460, 560, 46, "#ffffff", 0.75, stroke=9); k == 0 and rrect(c, -90, -318, 180, 62, 16, "#9aa3b8")
        for j in range(n): x, y = g.uniform(-1, 1), g.uniform(-1, 1); vx, vy = g.uniform(-0.5, 0.5), g.uniform(-0.5, 0.5); X, Y = (abs(((v + w * t + 1) % 4 + 4) % 4 - 2) - 1 for v, w in ((x, vx), (y, vy))); circle(c, X * 205, 20 + Y * 255, 8 if k == 0 else 11, cc); k and glow(c, X * 205, 20 + Y * 255, 40, cc, 0.8, 0.1)
        c.restore(); C(c, lb, x0 + 230, 1085, p, 46, dot=cc)
    C(c, "NOT TO SCALE", 790, 430, vis(t, L(0.66)), 40)
def gx13_n_grey(c, W, H, t, S):
    z = 1.04 + 0.01 * t; put(c, nebsky(W, H, "eye"), 540 + 12 * math.sin(t * 0.4), 960, 1080 * z, 1920 * z); stars(c, W, H, t, 0.8, 160); L = lambda f: S.lt(0, f)
    for k in range(5): put(c, puff("#a9b4b6", "#8a93a0", 21), (k * 330 + t * 26) % 1500 - 200, 520 + 130 * (k % 4), 620, a=0.22)
    C(c, "COLOUR? BARELY", 540, 520, vis(t, L(0.35)), 58, dot="#a9b4b6"); C(c, "YOUR EYES GO GREY IN DIM LIGHT", 540, 660, vis(t, L(0.7)), 42, maxw=980); home_low(c, W, H, t)
@lru_cache(maxsize=1)
def dustfield():
    v = noise(216, 384, 64, 3, 6, 0.62); y, x = np.mgrid[-1:1:384j, -1:1:216j].astype(np.float32); return np.clip(v * 0.75 + 0.42 * np.sqrt((x * 0.8) ** 2 + (y + 0.2) ** 2), 0, 1.3)
@lru_cache(maxsize=2)
def mist(kind):
    """cached cloud banks: 'ring' presses in on the Sun's bubble, 'bank' is the wisp we're drifting through"""
    w, h = (1160, 1160) if kind == "ring" else (1500, 900); s = buf(w, h); c = s.getCanvas(); c.clear(skia.ColorTRANSPARENT)
    for k in range(11):
        if kind == "ring": an = k * 0.571; put(c, puff("#5f86c9", "#38406f", 30 + k % 3), w / 2 + math.cos(an) * 325, h / 2 + math.sin(an) * 325, 480, a=0.85, rot=k * 37)
        else: put(c, puff("#8fb4d8", "#6f7fc0", 40 + k % 2), 160 + 118 * k, h / 2 + 130 * math.sin(k * 2.1), 600, a=0.42, rot=k * 50)
    return s.makeImageSnapshot()
def gx13_n_dust(c, W, H, t, S):
    L = lambda f: S.lt(0, f); nightsky(c, W, H, t, 0.0, None, cy=0.40); g = random.Random(7)
    for k in range(26): x, y = g.uniform(30, 1050), g.uniform(330, 1100); circle(c, x, y, g.uniform(4, 9), "#ffffff")
    q = ease(prog(t, L(0.05), L(0.90) - L(0.05))); F = dustfield(); al = np.clip((F - 1.3 + 1.75 * q) * 3.2, 0, 1) * 0.985; put(c, to_img(np.ones(F.shape + (3,), np.float32) * np.array([.075, .045, .06], np.float32) * (0.55 + 0.9 * F[..., None] * (1 - 0.6 * q)), al), 540, 960, W, H); T(c, "NO STARS", 540, 740, 150, "#ffffff", vis(t, L(0.84)), 900); C(c, "THICK DUST BLOCKS STARLIGHT", 540, 470, vis(t, L(0.36)), 46, dot="#8a5a4a"); home_low(c, W, H, t)
def gx13_n_helio(c, W, H, t, S):
    L = lambda f: S.lt(0, f); ink(c, W, H, t, 161); low(c, W, H, t, "ember", 0.3); q = ease(prog(t, L(0.24), L(0.56) - L(0.24))); r = lerp(330, 78, q); x, y = 540, 760
    put(c, mist("ring"), x, y, 1160 * lerp(2.6, 1.0, q), a=clamp(q * 3 + 0.25), rot=t * 4)
    c.drawCircle(x, y, r, paint(shader=rad(x, y, r, [(0, ACCENT, 0.35), (0.7, "#7fd8ff", 0.18), (1, "#7fd8ff", 0.6)]))); c.drawCircle(x, y, r + 4 * math.sin(t * 8) * q, paint("#bff0ff", 1, stroke=9)); c.drawCircle(x, y, 190, paint("#ffffff", 0.45, stroke=4, dash=([14, 14], 0))); sun(c, x, y, 40, t, glow=0.6); an = t * 0.8; ex, ey = x + math.cos(an) * 190, y + math.sin(an) * 190; geo.globe(c, ex, ey, 32, rot=t * 30, tilt=15); q > 0.95 and circle(c, ex, ey, 52 + 5 * math.sin(t * 6), "#ff6a4a", stroke=7)
    C(c, "THE SUN'S BUBBLE", 540, 420, vis(t, 0.2, L(0.45)), 48, dot="#7fd8ff"); C(c, "EARTH: OUTSIDE THE BUBBLE", 540, 420, vis(t, L(0.56)), 46, dot="#ff6a4a"); C(c, "OPHER ET AL., 2024 · NOT TO SCALE", 540, 1085, vis(t, L(0.66)), 40)
def gx13_n_local(c, W, H, t, S):
    L = lambda f: S.lt(0, f); ink(c, W, H, t, 162); low(c, W, H, t, "teal", 0.5); m = ease(prog(t, L(0.48), 0.45))
    if m < 1:
        put(c, mist("bank"), 640 - 40 * t, 740, 1500)
        sun(c, 540, 740, 60, t); c.drawCircle(540, 740, 150, paint("#ffffff", 0.5, stroke=4)); geo.globe(c, 540 + 150 * math.cos(t), 740 + 150 * math.sin(t), 30, rot=t * 30, tilt=15); T(c, "YOU, RIGHT NOW", 540, 450, 92, ACCENT, vis(t, L(0.22)), 960); C(c, "THE LOCAL INTERSTELLAR CLOUD", 540, 1070, vis(t, L(0.32)), 44, dot="#8fb4d8")
    if m > 0:
        with Layer(c, m):
            ink(c, W, H, t, 162); low(c, W, H, t, "teal", 0.5)
            for k in range(3):
                x, y, s = 190 + 335 * k, 830, 125; d = 52; P = lambda a, b, z: (x + a * s + (d if z else 0), y + b * s - (d if z else 0))
                for z in (1, 0): c.drawPath(poly([P(-1, -1, z), P(1, -1, z), P(1, 1, z), P(-1, 1, z)]), paint("#bcd4ff", 0.10 if not z else 0.05)); c.drawPath(poly([P(-1, -1, z), P(1, -1, z), P(1, 1, z), P(-1, 1, z)]), paint("#bcd4ff", 0.95 if not z else 0.45, stroke=6))
                for a_, b_ in ((-1, -1), (1, -1), (1, 1), (-1, 1)): line(c, *P(a_, b_, 0), *P(a_, b_, 1), "#bcd4ff", 5, 0.6)
                C(c, "1 CM", x, y + 190, 1, 40)
            p = eback(prog(t, L(0.66), 0.35)); u = (t * 0.22) % 2; X = lerp(110, 960, u if u < 1 else 2 - u); Y = 830 + 80 * math.sin(t * 1.9); glow(c, X, Y, 80 * p, PINK, 0.9, 0.1); circle(c, X, Y, 20 * p, "#ffffff"); T(c, "ABOUT 1 ATOM", 540, 470, 116, ACCENT, vis(t, L(0.66)), 960); C(c, "IN ALL THREE CUBES", 540, 585, vis(t, L(0.8)), 46)

SCENES = {k: buffered(v) for k, v in list(globals().items()) if k.startswith("gx13_") and callable(v)}
