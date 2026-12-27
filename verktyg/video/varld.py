"""Den magiska världen: mjuka 3D-former med texturer, skuggor, gräs och målad himmel. Används av filmerna i den här mappen."""
import os, sys, math, ctypes, subprocess, tempfile, random
HAR = os.path.dirname(os.path.abspath(__file__)); ROT = os.path.dirname(os.path.dirname(HAR)); os.chdir(ROT); sys.path.insert(0, "verktyg")
import numpy as np, cv2
from PIL import Image, ImageDraw
from stilar import tt
W, H, FPS = 1080, 1920, 30; SKALA = float(os.environ.get("SKALA", 1.5)); w, h = int(W * SKALA) // 4 * 4, int(H * SKALA) // 4 * 4; SM = 2048
_so = os.path.join(tempfile.gettempdir(), "varld.so")
if not os.path.exists(_so) or os.path.getmtime(_so) < os.path.getmtime(f"{HAR}/varld.c"):
    subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-shared", "-fPIC", "-w", f"{HAR}/varld.c", "-o", _so + str(os.getpid()), "-lm"], check=True); os.replace(_so + str(os.getpid()), _so)
_L = ctypes.CDLL(_so); _p = lambda a: a.ctypes.data_as(ctypes.c_void_p); _f = ctypes.c_float
def kl(x, a=0., b=1.): return max(a, min(b, x))
def ss(x): x = kl(x); return x * x * (3 - 2 * x)
def ut(x): return 1 - (1 - kl(x)) ** 3
def fj(x, d=6.5, f=9.5): return 0. if x <= 0 else 1 - math.exp(-d * x) * math.cos(f * x)
def hx(s): return np.array([int(s[i:i + 2], 16) / 255 for i in (0, 2, 4)]) if isinstance(s, str) else np.asarray(s, float)
def mx(a, b, t): return np.asarray(a) * (1 - t) + np.asarray(b) * t
def nss(a, b, x): x = np.clip((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x)
def fm(a, b, k): k = np.asarray(k)[..., None]; return hx(a) * (1 - k) + hx(b) * k
_N = np.random.default_rng(77).random((256, 256))
def brus(x, y, o=4):
    s, a, n = 0., .5, 0.
    for _ in range(o):
        i, j = np.floor(x).astype(int), np.floor(y).astype(int); u, v = x - i, y - j; u, v = u * u * (3 - 2 * u), v * v * (3 - 2 * v); q = lambda p, r: _N[(i + p) & 255, (j + r) & 255]; s = s + a * ((q(0, 0) * (1 - u) + q(1, 0) * u) * (1 - v) + (q(0, 1) * (1 - u) + q(1, 1) * u) * v); n += a; a *= .5; x, y = x * 1.62 - y * 1.18 + 7.3, x * 1.18 + y * 1.62 + 3.1
    return s / n
def rx(a): c, s = math.cos(a), math.sin(a); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def ry(a): c, s = math.cos(a), math.sin(a); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
def rz(a): c, s = math.cos(a), math.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
# --- modeller: (hörn, färg, normal, textur, material)
SLAT, GRAS, STEN, KULLER, HATTM, TRA, TYG, VATTEN, BARR, HALM, SKIVOR, VIRVEL, TEGEL, BLANK, LYS, BERGM, STRA = range(17)
def tf(m, R=None, t=(0, 0, 0), s=1.):
    v, n = m[0] * s, m[2]
    if R is not None: R = np.asarray(R).T; v, n = v @ R, n @ R
    return (v + np.asarray(t, float), m[1], n, m[3], m[4])
def cat(*ms): return tuple(np.concatenate([m[i] for m in ms]) for i in range(5))
def ton(m, k): return (m[0], m[1] * np.asarray(k), m[2], m[3], m[4])
def yta(P, C, mat=0, uv=None, varv=False, upp=False):
    """rutnät (a,b,3) till mjuk yta. varv=True när b går runt ett varv (sista kolumnen = första)"""
    P = np.asarray(P, float); C = np.broadcast_to(np.asarray(C, float), P.shape); uv = P if uv is None else uv; da = np.gradient(P, axis=0)
    if varv: Q = P[:, :-1]; db = (np.roll(Q, -1, 1) - np.roll(Q, 1, 1)) / 2; db = np.concatenate([db, db[:, :1]], 1)
    else: db = np.gradient(P, axis=1)
    N = np.cross(da, db); l = np.linalg.norm(N, axis=-1, keepdims=True); N = N / np.maximum(l, 1e-12)
    for i, j in ((0, 1), (-1, -2)):
        bad = l[i, :, 0] < 1e-9 * max(1e-9, l.max()) + 1e-12
        if bad.any(): q = N[j].mean(0) if varv else N[j]; N[i] = np.where(bad[:, None], q / (np.linalg.norm(q) + 1e-9) if varv else q, N[i])
    if (N[..., 1].mean() if upp else (N * (P - P.reshape(-1, 3).mean(0))).sum(-1).mean()) < 0: N = -N
    f = lambda A: np.concatenate([np.stack([A[:-1, :-1], A[:-1, 1:], A[1:, 1:]], 2).reshape(-1, 3, 3), np.stack([A[:-1, :-1], A[1:, 1:], A[1:, :-1]], 2).reshape(-1, 3, 3)]); v = f(P); ok = np.linalg.norm(np.cross(v[:, 1] - v[:, 0], v[:, 2] - v[:, 0]), axis=1) > 1e-12
    return v[ok], f(C)[ok], f(N)[ok], f(np.broadcast_to(uv, P.shape))[ok], np.full(int(ok.sum()), mat, np.int32)
def kurva(pr, n):
    """mjuk linje genom punkterna (Catmull-Rom)"""
    p = np.array(pr, float); p = np.concatenate([2 * p[:1] - p[1:2], p, 2 * p[-1:] - p[-2:-1]]); u = np.linspace(0, len(p) - 3 - 1e-6, n); i = u.astype(int); t = (u - i)[:, None]; a, b, c, d = p[i], p[i + 1], p[i + 2], p[i + 3]; return .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)
def lat(prof, seg=32, col="ffffff", mat=0, mjuk=28, form=None, uv=None):
    """rotationskropp. prof=[(r,y)], col=färg eller funktion(k 0..1, vinkel), form=funktion(r,y,vinkel)->(r,y)"""
    p = kurva(prof, mjuk) if mjuk else np.array(prof, float); an = np.linspace(0, 2 * math.pi, seg + 1); r, y = np.repeat(np.maximum(p[:, :1], 0), seg + 1, 1), np.repeat(p[:, 1:], seg + 1, 1); A = np.repeat(an[None], len(p), 0); k = np.repeat(np.linspace(0, 1, len(p))[:, None], seg + 1, 1)
    if form: r, y = form(r, y, A)
    P = np.stack([r * np.cos(A), y, r * np.sin(A)], -1); C = col(k, A) if callable(col) else hx(col); return yta(P, C, mat, uv(k, A) if uv else None, True)
def mjuk(x, y, z, col, e=.38, topp=1., mitt=(0, 0, 0), mat=SLAT, n=16):
    """låda med rundade hörn"""
    ph, th = np.meshgrid(np.linspace(-math.pi / 2, math.pi / 2, n), np.linspace(0, 2 * math.pi, 2 * n + 1), indexing="ij"); pw = lambda q: np.sign(q) * np.abs(q) ** e; Y = pw(np.sin(ph)); k = 1 + (topp - 1) * (Y + 1) / 2; return tf(yta(np.stack([x / 2 * pw(np.cos(ph)) * pw(np.cos(th)) * k, y / 2 * Y, z / 2 * pw(np.cos(ph)) * pw(np.sin(th)) * k], -1), hx(col), mat, None, True), t=mitt)
def klot(r, col, mat=SLAT, n=14): return mjuk(2 * r, 2 * r, 2 * r, col, 1., mat=mat, n=n)
def ror(a, b, r, col, mat=SLAT, seg=12, r2=None):
    a, b = np.asarray(a, float), np.asarray(b, float); d = b - a; l = np.linalg.norm(d); d = d / l; x = np.cross(d, [0.3, .1, 1]); x /= np.linalg.norm(x); return tf(lat([(r, 0), (r if r2 is None else r2, l)], seg, col, mat, 0), np.stack([x, d, np.cross(x, d)], 1), a)
def svamp(hojd=1., b=.8, farg=("ffe27a", "ff8a3c", "b8327a"), fot="f6e6cc", seg=48, sned=.0):
    """egen fantasisvamp: klockhatt med lysande prickar, vågig kant, skivor under och ring på foten"""
    a, m, u = map(hx, farg); f = hx(fot); ha = b * .95; y0 = hojd - ha
    st = lat([(b * .20, -.05), (b * .15, hojd * .10), (b * .105, hojd * .35), (b * .09, hojd * .6), (b * .12, y0 + ha * .30)], 20, lambda k, A: fm(f * .62, f, np.clip(k * 2.2, 0, 1)), TRA, 16); ri = lat([(b * .10, 0), (b * .19, -.05 * b), (b * .20, -.09 * b), (b * .10, -.03 * b)], 24, f * 1.02, 10, 10, lambda r, y, A: (r, y + .012 * b * np.sin(A * 9)), lambda k, A: np.stack([A, k, k], -1)); ri = tf(ri, t=(0, y0 - ha * .10, 0))
    va = lambda r, y, A: (r * (1 + .025 * np.sin(A * 5 + 1) * np.clip(1 - (y - y0) / ha, 0, 1)), y + .022 * b * np.sin(A * 7) * np.clip(1 - (y - y0) / ha * 2, 0, 1))
    def fa(k, A): return np.where((k < .5)[..., None], fm(u, m, np.clip(k * 2, 0, 1)), fm(m, a, np.clip(k * 2 - 1, 0, 1)))
    ht = lat([(b * .50, y0 - ha * .06), (b * .565, y0 - ha * .02), (b * .55, y0 + ha * .14), (b * .47, y0 + ha * .40), (b * .33, y0 + ha * .67), (b * .17, y0 + ha * .86), (b * .07, y0 + ha * .95), (0, y0 + ha * 1.02)], seg, fa, HATTM, 26, va, lambda k, A: np.stack([A, k, k], -1))
    un = lat([(b * .54, y0 - ha * .03), (b * .33, y0 + ha * .16), (b * .10, y0 + ha * .24)], seg, lambda k, A: fm(mx(u, "ffcf8a", .35) if False else hx(u) * .6 + hx("ffcf8a") * .4, hx("ffe6b0"), k), SKIVOR, 10, va, lambda k, A: np.stack([A, k, k], -1)); return cat(st, ri, ht, un)
def gran(hojd, a="1f7a6b", b="5fd08a", n=6, seg=30):
    ms = [lat([(.075 * hojd, -.1), (.055 * hojd, .12 * hojd), (.045 * hojd, .4 * hojd)], 14, "6a4038", TRA, 6)]
    for i in range(n):
        q = i / (n - 1); r = hojd * (.34 - .23 * q); y = hojd * (.17 + .60 * q); l = hojd * (.30 - .05 * q); fl = 11 - i
        ms.append(lat([(r * .35, y + l * .10), (r * .97, y - l * .10), (r, y - l * .06), (r * .58, y + l * .30), (r * .24, y + l * .66), (0, y + l)], seg, lambda k, A, q=q, fl=fl, i=i: fm(hx(a) * .8, mx(hx(a), hx(b), .75), np.clip(1 - np.abs(k - .30) * 1.6, 0, 1)) * (1 + .12 * np.cos(A * fl + i))[..., None], BARR, 12, lambda r_, y_, A, fl=fl, i=i, l=l, y=y: (r_ * (1 + .10 * np.cos(A * fl + i)), y_ - .10 * l * np.cos(A * fl + i) * np.clip(1 - (y_ - y) / l * 1.5, 0, 1)), lambda k, A: np.stack([A * 2.2, k * 1.6, k], -1)))
    return cat(*ms)
def sten(r, col="9a86b8", s=1): R = np.random.default_rng(s); f = R.uniform(0, 6, 4); return tf(lat([(0, -.35), (.8, -.3), (1.05, .05), (.75, .5), (0, .72)], 22, col, STEN, 12, lambda q, y, A: (q * (1 + .16 * np.sin(A * 2 + f[0]) + .09 * np.sin(A * 5 + f[1])), y * (1 + .12 * np.sin(A * 3 + f[2])))), t=(0, .1 * r, 0), s=r)
def buske(r, a="1d6b4f", b="8fe06a"):
    R = random.Random(4); ms = []
    for _ in range(16): q = r * R.uniform(.34, .55); f1, f2 = R.uniform(0, 6), R.uniform(0, 6); ms.append(tf(lat([(0, -1), (.75, -.65), (1, 0), (.72, .68), (0, 1)], 26, lambda k, A: fm(a, b, np.clip(k * 1.05, 0, 1) ** 1.5), BARR, 16, lambda p, y, A, f1=f1, f2=f2: (p * (1 + .09 * np.sin(A * 6 + f1 + y * 4) + .05 * np.sin(A * 11 + f2)), y), lambda k, A: np.stack([A * 1.3, k * 1.8, k], -1)), t=(R.uniform(-.75, .75) * r, r * R.uniform(.22, .85), R.uniform(-.5, .5) * r), s=q))
    return cat(*ms)
def gras(P, hojd, farg, s=1, bredd=.013):
    """grässtrån. P n*3, hojd n, farg n*3"""
    R = np.random.default_rng(s); n = len(P); a = R.uniform(0, 6.283, n); r = np.stack([np.cos(a), 0 * a, np.sin(a)], 1) * (bredd * R.uniform(.7, 1.4, n))[:, None]; b = np.stack([np.sin(a), 0 * a, -np.cos(a)], 1) * (hojd * R.uniform(-.55, .55, n))[:, None]; up = np.array([0, 1., 0]); hh = hojd[:, None]; m = P + up * hh * .55 + b * .3; t = P + up * hh + b
    # fyra leder ger mjukt böjda strån
    nv = [0, .3, .58, .82, 1.]; bd = [1., .86, .62, .34, 0.]; pk = [P + up * hh * (q - .12 * q * q) + b * q ** 1.8 for q in nv]; vs, ks = [], []
    for i in range(4):
        A, B, C_, D_ = pk[i] - r * bd[i], pk[i] + r * bd[i], pk[i + 1] + r * bd[i + 1], pk[i + 1] - r * bd[i + 1]; vs.append(np.stack([A, B, C_], 1)); ks.append([nv[i], nv[i], nv[i + 1]])
        if i < 3: vs.append(np.stack([A, C_, D_], 1)); ks.append([nv[i], nv[i + 1], nv[i + 1]])
    v = np.concatenate(vs); m_ = len(vs); c = np.repeat(np.tile(farg, (m_, 1))[:, None], 3, 1); k = np.concatenate([np.tile(q, (n, 1)) for q in ks]); uv = np.stack([k * 0, k, k * 0], -1); no = np.zeros_like(v); no[..., 1] = 1; no[..., 0] = np.tile(np.cos(a) * .3, m_)[:, None]; no[..., 2] = np.tile(np.sin(a) * .3, m_)[:, None]; return v, c, no, uv, np.full(m_ * n, STRA, np.int32)
def blommor(P, farg, s=1, st=.10):
    ms = []; R = random.Random(s); bl = {}
    for i, p in enumerate(P):
        k = i % len(farg)
        if k not in bl: c = hx(farg[k]); bl[k] = cat(ror((0, 0, 0), (0, 2.6, 0), .10, "4fae5a", 0, 5), tf(lat([(0, 0), (.6, .10), (1, .32), (.96, .36), (.5, .16), (0, .1)], 20, lambda q, A: fm(c * 1.0, c * .8, q), 0, 7, lambda r, y, A: (r * (.68 + .38 * np.abs(np.cos(A * 2.5))), y)), t=(0, 2.6, 0)), tf(klot(.24, "ffe25a", 0, 7), t=(0, 2.8, 0)))
        ms.append(tf(bl[k], rx(R.uniform(-.35, .1)) @ ry(R.uniform(0, 6)), p, st * R.uniform(.7, 1.3)))
    return cat(*ms)
def himmel(farger, stjarnor=0., moln=1.): return np.concatenate([np.concatenate([hx(c) for c in farger]), [stjarnor, 0, 0, moln]]).astype(np.float32)
class Bild:
    def __init__(s, pos, mal, roll=0., f=1.5, dimma=("ff9a6a", .004, 20), ljus=((.4, .6, -.5), "ffe2b0", "8f86c8"), fokus=None, radie=16., t=0.):
        pos, mal = np.array(pos, float), np.array(mal, float); fw = mal - pos; fw /= np.linalg.norm(fw); r = np.cross([0, 1, 0], fw); r /= np.linalg.norm(r); u = np.cross(fw, r); c, q = math.cos(roll), math.sin(roll); r, u = r * c + u * q, u * c - r * q
        s.pos, s.r, s.u, s.fw, s.f, s.t = pos, r, u, fw, f, t; s.cam = np.concatenate([pos, r, u, fw, [f]]).astype(np.float32); s.g = np.array([*hx(dimma[0]), dimma[1], dimma[2]], np.float32); l = np.array(ljus[0], float); l /= np.linalg.norm(l); s.l = np.array([*l, *(hx(ljus[1]) * 1.12), *hx(ljus[2])], np.float32); a = np.cross([0, 1, .01], l); a /= np.linalg.norm(a); b = np.cross(l, a); s.lm = np.array([*a, *b, *l, *(mal if fokus is None else fokus), radie, .05 + radie * .0022], np.float32); s.M, s.A, s.sky = [], [], himmel(["000000"] * 6, 0, 0)
    def rita(s, m, skugga=True): s.M.append((m, skugga)); return s
    def himmel(s, m, vrid=0.): s.sky = m.copy(); s.sky[19] = vrid; s.sky[20] = s.t; return s
    def glod(s, p, r, col, styrka=1., kant=40):
        p = np.asarray(p, float); c = hx(col) * styrka; an = np.linspace(0, 2 * math.pi, kant + 1); rg = np.cos(an)[:, None] * s.r + np.sin(an)[:, None] * s.u; nv = [(0, 1.), (.18, .62), (.42, .25), (.7, .07), (1, 0)]
        for (a, x), (b, y) in zip(nv[:-1], nv[1:]): A, B = p + rg * r * a, p + rg * r * b; s.A.append((np.concatenate([np.stack([A[:-1], B[:-1], B[1:]], 1), np.stack([A[:-1], B[1:], A[1:]], 1)]), np.concatenate([np.tile(np.stack([c * x, c * y, c * y]), (kant, 1, 1)), np.tile(np.stack([c * x, c * y, c * x]), (kant, 1, 1))])))
        return s
    def gnistor(s, P, r, col, styrka=1.):
        P = np.asarray(P, float); n = len(P); r = np.broadcast_to(np.asarray(r, float), (n,))[:, None]; col = np.broadcast_to(np.asarray(col, float), (n, 3)) * np.broadcast_to(np.asarray(styrka, float), (n,))[:, None]
        for a, b in ((s.r, s.u), (s.u, -s.r), (-s.r, -s.u), (-s.u, s.r)):
            m_ = P + (a + b) * r * .13
            for q in (a, b): s.A.append((np.stack([P, P + q * r, m_], 1), np.stack([col, col * 0, col * .35], 1)))
        an = np.linspace(0, 6.2832, 9)
        for i in range(8): s.A.append((np.stack([P, P + r * .55 * (math.cos(an[i]) * s.r + math.sin(an[i]) * s.u), P + r * .55 * (math.cos(an[i + 1]) * s.r + math.sin(an[i + 1]) * s.u)], 1), np.stack([col * .38, col * 0, col * 0], 1)))
        return s
    def proj(s, p): a = np.asarray(p, float) - s.pos; z = a @ s.fw; return W / 2 + a @ s.r * s.f * W / 2 / z, H / 2 - a @ s.u * s.f * W / 2 / z, z
    def klar(s, blom=.55):
        zb = np.zeros((h, w), np.float32); ib = np.full((h, w), -1, np.int32); sm = np.full((SM, SM), -1e9, np.float32); fb = np.zeros((h, w, 3), np.float32); ao = np.ones((h // 4, w // 4), np.float32); _L.ny(); k32 = lambda a: np.ascontiguousarray(a, np.float32)
        for m, sk in s.M:
            v = k32(m[0]); a = [k32(m[i]) for i in (1, 2, 3)]; mt = np.ascontiguousarray(m[4], np.int32); _L.geo(_p(v), _p(a[0]), _p(a[1]), _p(a[2]), _p(mt), len(v), _p(s.cam), w, h, _p(zb), _p(ib))
            if sk: _L.skugga(_p(v), len(v), _p(s.lm), _p(sm), SM)
        _L.aog(_p(zb), _p(ao), w, h, _f(s.f * w / 2)); ao = np.ascontiguousarray(cv2.blur(ao, (5, 5))); _L.rendera(_p(fb), w, h, _p(s.cam), _p(s.g), _p(s.l), _p(s.sky), _p(zb), _p(ib), _p(ao), _p(sm), SM, _p(s.lm), _f(s.t))
        if s.A: v, c = k32(np.concatenate([a[0] for a in s.A])), k32(np.concatenate([a[1] for a in s.A])); _L.ljus(_p(v), _p(c), len(v), _p(s.cam), _p(s.g), _p(fb), _p(zb), w, h)
        o = np.empty((h, w, 3), np.uint8); _L.ut8(_p(fb), _p(o), w * h); im = o if (w, h) == (W, H) else cv2.resize(o, (W, H), interpolation=cv2.INTER_AREA); q = cv2.resize(im, (W // 4, H // 4), interpolation=cv2.INTER_AREA); q = cv2.subtract(q, (165, 165, 165, 0)); q = cv2.GaussianBlur(q, (0, 0), 9); return cv2.addWeighted(im, 1, cv2.resize(q, (W, H)), blom * 2, 0)
# --- text: tjock, blank och lätt att läsa
TON = {0: ("ffffff", "ffe9c8"), 1: ("fff08a", "ff9a1f"), 2: ("ffb3f0", "ff3f9e"), 3: ("d6ff9a", "35c96b"), 4: ("ff9a86", "ff2f2f")}
def text(delar, st, bredd=850):
    """delar=[(text, ton)] på en rad"""
    f = tt(st, 900); b = sum(f.getlength(t) for t, _ in delar)
    if b > bredd: return text(delar, int(st * bredd / b) , bredd)
    a, d = f.getmetrics(); p = 30; im = Image.new("RGBA", (int(b) + 2 * p, a + d + 2 * p), (0, 0, 0, 0)); k = max(7, st // 11)
    for steg in (0, 1, 2):
        x = p
        for t, tn in delar:
            if steg == 0: ImageDraw.Draw(im).text((x, p + k * .9), t, font=f, fill=(26, 8, 52, 255), stroke_width=k, stroke_fill=(26, 8, 52, 255))
            elif steg == 1: ImageDraw.Draw(im).text((x, p), t, font=f, fill=(58, 20, 104, 255), stroke_width=k - 2, stroke_fill=(58, 20, 104, 255))
            else:
                ma = Image.new("L", im.size, 0); ImageDraw.Draw(ma).text((x, p), t, font=f, fill=255); g = np.zeros((im.height, 1, 4), np.uint8); q = np.clip((np.arange(im.height) - p - a * .28) / (a * .72), 0, 1)[:, None]; g[:, 0, :3] = (mx(hx(TON[tn][0])[None], hx(TON[tn][1])[None], q) * 255); g[:, 0, 3] = 255; im.paste(Image.fromarray(np.repeat(g, im.width, 1)), (0, 0), ma)
            x += f.getlength(t)
    A = np.asarray(im).copy(); return A[..., [2, 1, 0, 3]], p, p
def lagg(im, sp, x, y, a=1., s=1., rot=0., mitt=False):
    A, px, py = sp; hh, ww = A.shape[:2]
    if a <= .01 or s <= .02: return im
    if not mitt: x, y = x - px + ww / 2, y - py + hh / 2
    M = cv2.getRotationMatrix2D((ww / 2, hh / 2), math.degrees(rot), s); r = int(math.hypot(ww, hh) * s / 2) + 2 if rot else 0; bw, bh = (2 * r, 2 * r) if rot else (int(ww * s) + 2, int(hh * s) + 2); M[0, 2] += bw / 2 - ww / 2; M[1, 2] += bh / 2 - hh / 2
    P = A if abs(s - 1) < 1e-3 and not rot else cv2.warpAffine(A, M, (bw, bh), flags=cv2.INTER_LINEAR if s > .6 else cv2.INTER_AREA); bh, bw = P.shape[:2]; x0, y0 = int(round(x - bw / 2)), int(round(y - bh / 2)); a0, b0, a1, b1 = max(0, x0), max(0, y0), min(W, x0 + bw), min(H, y0 + bh)
    if a1 <= a0 or b1 <= b0: return im
    P = P[b0 - y0:b1 - y0, a0 - x0:a1 - x0]; al = P[..., 3:4].astype(np.uint16) * int(a * 256) >> 8; d = im[b0:b1, a0:a1]; d[:] = (d.astype(np.uint16) * (255 - al) + P[..., :3].astype(np.uint16) * al) // 255; return im
def rader(im, rs, t, start, slut=99., x=80, y=310, dy=None, steg=.10):
    for i, r in enumerate(rs):
        q = t - start - i * steg
        if q <= 0 or t > slut: continue
        s = .55 + .45 * fj(q / .55, 6, 11); lagg(im, r, x, y, kl(q / .07) * (1 - kl((t - slut + .12) / .12)), s); y += r[0].shape[0] - 60 + (dy or 6)
    return im
def skaka(im, k, t):
    if k < .3: return im
    x, y = k * math.sin(t * 97), k * math.cos(t * 83); return cv2.warpAffine(im, np.float32([[1.03, 0, x - W * .015], [0, 1.03, y - H * .015]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
def blixt(im, a, col=(255, 255, 255)): return im if a <= .01 else cv2.addWeighted(im, 1 - kl(a), np.full_like(im, col), kl(a), 0)
# --- figurer
def plan_(prop=0.):
    """litet högvingat propellerplan. framåt = +z"""
    vit, rod, gl, mo = "fff4dc", hx("e8443a"), hx("4fa0d8"), "3a3048"; se = kurva([(4.0, .16, -.16, .10), (3.6, .36, -.38, .28), (2.9, .54, -.56, .46), (1.8, .62, -.66, .54), (1.15, .64, -.68, .98), (.4, .64, -.68, 1.14), (-.7, .60, -.64, 1.10), (-1.8, .46, -.48, .74), (-3.2, .25, -.20, .50), (-4.6, .08, .06, .36)], 60); an = np.linspace(0, 2 * math.pi, 41); pw = lambda q: np.sign(q) * np.abs(q) ** .72
    z, x, y0, y1 = [se[:, i:i + 1] for i in range(4)]; P = np.stack([x * pw(np.cos(an))[None], (y0 + y1) / 2 + (y1 - y0) / 2 * pw(np.sin(an))[None], z + 0 * an[None]], -1); C = np.empty(P.shape); C[:] = hx(vit); sa = np.repeat(pw(np.sin(an))[None], len(z), 0); C[(sa < .02) & (sa > -.42)] = rod; C[P[..., 2] > 3.35] = rod; Y, Z = P[..., 1], P[..., 2]; f = (Y > .50) & (Y < .98) & (Z < 1.55) & (Z > -1.15) & (np.abs(Z - .15) > .06) & (np.abs(Z + .62) > .05); C[f] = gl; C[Y < -.5] = hx("c8b8a8")
    ms = [yta(P, C, BLANK, None, True)]
    def vinge(b, dj, tj, col, ty): s_ = np.linspace(-1, 1, 41)[:, None]; q = np.linspace(0, 2 * math.pi, 25)[None]; k = np.sqrt(np.clip(1 - (np.abs(s_)) ** 14, 0, 1)) * (1 - .12 * np.abs(s_)); P = np.stack([s_ * b / 2 + 0 * q, tj / 2 * np.sin(q) * k * (1 - .5 * np.cos(q) * -1 * .6), dj / 2 * np.cos(q) * k], -1); C = np.empty(P.shape); C[:] = hx(col); C[np.abs(P[..., 0]) > b * ty] = rod; return yta(P, C, BLANK, None, True)
    ms += [tf(vinge(10.8, 1.65, .20, vit, .40), rx(-.04), (0, 1.17, .25)), tf(vinge(3.5, .95, .11, vit, .42), None, (0, .26, -4.05)), mjuk(.12, 1.5, 1.05, rod, .6, .6, (0, .85, -4.25), BLANK), tf(klot(.24, "e8c04a", BLANK, 9), t=(0, -.03, 4.0))]
    ms += [ror((k * .60, -.42, .5), (k * 3.0, 1.12, .35), .045, vit, BLANK, 8) for k in (-1, 1)] + [ror((k * .4, -.5, .3), (k * 1.15, -1.12, .3), .055, vit, BLANK, 8) for k in (-1, 1)] + [ror((0, -.4, 2.7), (0, -1.05, 2.8), .05, vit, BLANK, 8)] + [tf(lat([(.10, -.10), (.28, -.10), (.34, 0), (.28, .10), (.10, .10)], 22, lambda k, A: fm(mo, "5a5068", np.abs(k - .5) * 2), 0, 14), rz(math.pi / 2), (x, -1.18, zz)) for x, zz in ((-1.15, .3), (1.15, .3), (0, 2.8))]
    ms += [tf(mjuk(.15, 2.3, .05, "5a4a58", .6, mat=BLANK, n=8), rz(prop + a), (0, -.03, 3.92)) for a in (0, math.pi / 2)]; return cat(*ms)
def _del():
    ro, mk, hud, sk, ljusr = hx("c99a5c"), hx("2b2444"), hx("f2b890"), hx("1c1626"), hx("e6bd82"); D = {}
    el = lambda k: (lambda r, y, A: (r * (1 - .20 * np.abs(np.sin(A)) ** 1.5) * k, y))
    D["ben"] = cat(ror((0, .02, 0), (0, -.58, 0), .105, mk, TYG, 16, .085), mjuk(.20, .14, .38, sk, .55, .8, (0, -.61, -.07), BLANK), mjuk(.21, .04, .39, "4a3a30", .5, 1, (0, -.675, -.07)))
    def rockf(k, A): c = fm(ro * .78, ro * 1.05, np.clip(k * 1.6, 0, 1)); fr = np.abs(((A + math.pi / 2 + math.pi) % (2 * math.pi)) - math.pi); c[(fr < .045) & (k < .97)] = ro * .55; return c
    rock = [lat([(.40, .44), (.415, .47), (.375, .66), (.325, .86), (.285, 1.0), (.315, 1.14), (.35, 1.30), (.335, 1.40), (.23, 1.48), (.12, 1.53)], 48, rockf, TYG, 40, lambda r, y, A: (r * (1 - .22 * np.abs(np.sin(A)) ** 1.5) * (1 + .035 * np.sin(A * 7) * np.clip((.9 - y) * 2, 0, 1)), y)), lat([(.292, .965), (.31, .975), (.31, 1.035), (.292, 1.045)], 40, mk * 1.3, BLANK, 8, el(1.)), mjuk(.11, .09, .04, "ffd35a", .4, 1, (0, 1.005, -.255), BLANK)]
    rock += [tf(mjuk(.16, .40, .035, ljusr, .5, .5, mat=TYG), rx(-.10) @ rz(k * .30), (k * .10, 1.30, -.27)) for k in (-1, 1)] + [mjuk(.085, .30, .035, "e8443a", .5, .6, (0, 1.27, -.285), TYG), mjuk(.075, .07, .045, "ff5a4a", .6, 1, (0, 1.43, -.255), TYG)] + [tf(klot(.022, "5a3a28", BLANK, 7), t=(k * .085, y, -.275 - .04 * (y < .9))) for k in (-1, 1) for y in (1.12, .88, .74)] + [tf(mjuk(.17, .20, .07, ro * 1.08, .5, .8, mat=TYG), rz(k * .5) @ rx(.2), (k * .15, 1.50, -.10)) for k in (-1, 1)] + [tf(mjuk(.13, .035, .04, ro * .8, .5, mat=TYG), rz(k * -.12), (k * .21, .80, -.27)) for k in (-1, 1)]; D["rock"] = cat(*rock)
    arm = lambda c: [tf(lat([(.02, .06), (.095, .02), (.10, -.12), (.082, -.38), (.095, -.50), (.06, -.52)], 22, lambda k, A: fm(c * 1.05, c * .82, k), TYG, 20)), lat([(.10, -.455), (.107, -.47), (.107, -.505), (.09, -.515)], 22, c * .75, TYG, 8), mjuk(.115, .14, .13, hud, .8, 1, (0, -.58, -.005))]
    D["arm"] = cat(*arm(ro)); D["vaska"] = cat(mjuk(.15, .36, .54, "7a3f2a", .30, 1, (0, -.84, 0), TRA), mjuk(.16, .035, .55, "4a2418", .4, 1, (0, -.72, 0)), lat([(.018, -.09), (.018, .09)], 8, "4a2418", 0, 0) if False else tf(mjuk(.03, .05, .20, "4a2418", .6), None, (0, -.645, 0)), *[mjuk(.17, .06, .06, "ffd35a", .4, 1, (0, -.72, z), BLANK) for z in (-.15, .15)])
    huv = [lat([(.0, -.02), (.12, .0), (.165, .10), (.19, .22), (.185, .32), (.13, .42), (0, .46)], 36, lambda k, A: fm(hud * .92, hud * 1.02, np.clip(k * 2, 0, 1)), 0, 26, lambda r, y, A: (r * (1 + .06 * np.abs(np.cos(A))), y)), ror((0, -.12, .01), (0, .06, .01), .085, hud * .85, 0, 16), tf(mjuk(.075, .13, .11, hud * .97, .8, .6), rx(.15), (0, .185, -.205))] + [mjuk(.05, .10, .07, hud * .92, .9, 1, (k * .20, .20, .02)) for k in (-1, 1)] + [tf(mjuk(.15, .105, .05, sk, .55, mat=BLANK), ry(k * -.22), (k * .085, .255, -.185)) for k in (-1, 1)] + [mjuk(.06, .025, .03, sk, .6, 1, (0, .275, -.205), BLANK)] + [ror((k * .155, .265, -.16), (k * .20, .255, .02), .010, sk, 0, 6) for k in (-1, 1)] + [tf(mjuk(.11, .022, .03, "4a2c20", .7), rz(k * -.12), (k * .085, .335, -.185)) for k in (-1, 1)] + [mjuk(.095, .022, .03, "9a4a42", .8, 1, (0, .095, -.165)), mjuk(.07, .018, .03, hud * .86, .8, 1, (0, .062, -.158))]
    har = lat([(.196, .20), (.205, .30), (.17, .42), (0, .49)], 32, "4a2c20", BARR, 14, lambda r, y, A: (r * np.where(np.sin(A) < -.45, .90, 1.02), y + .05 * np.clip(-np.sin(A), 0, 1))); D["huvud"] = cat(*huv, tf(har, None, (0, 0, .012))); hs = lambda k, A: fm("4a3c74", "6a5a9c", k)
    D["hatt"] = tf(cat(lat([(.0, .0), (.20, .0), (.345, .025), (.36, .035), (.345, .042), (.20, .03), (.19, .04)], 44, "57487f", TYG, 26, lambda r, y, A: (r * (1 + .05 * np.cos(2 * A)), y + .05 * (r / .36) ** 2 * np.abs(np.cos(A)) ** 2)), lat([(.202, .02), (.205, .04), (.202, .09), (.198, .095)], 40, "e8443a", TYG, 10), lat([(.198, .08), (.192, .15), (.168, .235), (.10, .235), (0, .185)], 40, hs, TYG, 24, lambda r, y, A: (r * (1 - .14 * np.clip(-np.sin(A), 0, 1) * (y > .15)), y))), rx(.05), (0, .375, .0)); vr = hx("eef4ff")
    D["rockv"] = ton(D["rock"], 1.); c = D["rockv"][1].copy(); tan = np.abs(c / (c.sum(-1, keepdims=True) + 1e-9) - ro / ro.sum()).sum(-1) < .05; c[tan] = vr * (c[tan].sum(-1, keepdims=True) / ro.sum()) * .92; D["rockv"] = (D["rockv"][0], c, *D["rockv"][2:]); D["armv"] = cat(*arm(vr)); return D
AG = _del(); HATT = AG["hatt"]
def agent(t=0., gang=1., rock=True, hatt=True, vand=0., armar=None, vaska=True, nick=0.):
    """man i trenchcoat, hatt och solglasögon (rock=False ger labbrock). fötter på y=0, tittar mot -z"""
    s = math.sin(t) * gang; ms = [AG["rock" if rock else "rockv"]]; g = abs(math.cos(t)) * .05 * gang; arm = AG["arm" if rock else "armv"]
    for k, q in ((-1, s), (1, -s)): ms.append(tf(AG["ben"], rx(q * .75), (k * .125, .69, 0)))
    for k, q in ((-1, -s), (1, s)): ms.append(tf(cat(arm, AG["vaska"]) if vaska and k == 1 else arm, (rx(q * .8) if armar is None else armar[(k + 1) // 2]) @ rz(k * .06), (k * .365, 1.385, 0)))
    ms.append(tf(cat(AG["huvud"], HATT) if hatt else AG["huvud"], ry(vand) @ rx(nick), (0, 1.55, 0))); return tf(cat(*ms), t=(0, g, 0))
