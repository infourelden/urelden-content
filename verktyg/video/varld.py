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
def mx(a, b, t): a, b = (hx(q) if isinstance(q, str) else np.asarray(q) for q in (a, b)); return a * (1 - t) + b * t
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
# --- texturer: mjuka, målade, enkla motiv (256x256, sömlösa). Multipliceras med hörnfärgen.
TS = 256
def _tn(n, s, o=3):
    """sömlöst brus"""
    R = np.random.default_rng(s); ut = np.zeros((TS, TS)); a = 1.; t = 0
    for i in range(o): g = R.random((n, n)); g = np.pad(g, ((0, 1), (0, 1)), "wrap"); q = np.arange(TS) / TS * n; x, y = np.meshgrid(q, q); ix, iy = x.astype(int), y.astype(int); u, v = x - ix, y - iy; u, v = u * u * (3 - 2 * u), v * v * (3 - 2 * v); ut += a * ((g[iy, ix] * (1 - u) + g[iy, ix + 1] * u) * (1 - v) + (g[iy + 1, ix] * (1 - u) + g[iy + 1, ix + 1] * u) * v); t += a; a *= .5; n *= 2
    return ut / t
def _drag(im, n, langd, vinkel, spr, farger, tj, s, boj=.3):
    R = np.random.default_rng(s)
    for _ in range(n):
        x, y = R.uniform(0, TS, 2); a = vinkel + R.normal(0, spr); L_ = langd * R.uniform(.6, 1.3); b = R.normal(0, boj); c = farger[R.integers(len(farger))]; p = [(x + L_ * q * math.cos(a + b * q), y + L_ * q * math.sin(a + b * q)) for q in (0, .33, .66, 1)]
        for dx in (-TS, 0, TS):
            for dy in (-TS, 0, TS): cv2.polylines(im, [np.array([(int((u + dx) * 8), int((v + dy) * 8)) for u, v in p])], False, c, tj, cv2.LINE_AA, 3)
def _mj(b, s): p = 24; q = np.pad(np.asarray(b, np.float32), ((p, p), (p, p)) + ((0, 0),) * (np.ndim(b) - 2), 'wrap'); return cv2.GaussianBlur(q, (0, 0), s)[p:-p, p:-p]
def _spiral(b, cx_, cy_, r0, varv, tj, c, spegel=1, start=0.):
    p = [(int((cx_ + spegel * r0 * (a / (varv * 6.283)) * math.cos(a + start)) * 8), int((cy_ + r0 * (a / (varv * 6.283)) * math.sin(a + start)) * 8)) for a in np.linspace(.4, varv * 6.283, 60)]
    for k in range(6, 0, -1): cv2.polylines(b, [np.array(p[int(len(p) * (1 - k / 6)):])], False, c, max(1, int(tj * (.45 + .55 * k / 6))), cv2.LINE_AA, 3)
def _texturer():
    """mjuka och lugna: stora fläckar, låg kontrast, ett enkelt motiv i taget"""
    T = np.ones((17, TS, TS, 3), np.float32); g = lambda a: a[..., None]
    b = np.ones((TS, TS, 3), np.float32) * g(.84 + .26 * _tn(5, 1)); _drag(b, 420, 13, -math.pi / 2, .7, [(.70, .78, .74), (.82, .88, .84), (1.10, 1.10, .92), (1.20, 1.16, .88)], 5, 2, .5); T[1] = _mj(b, 1.5)
    b = np.ones((TS, TS, 3), np.float32) * g(.86 + .28 * _tn(3, 3)); _drag(b, 46, 120, .08, .12, [(.80, .78, .88), (.90, .88, .94), (1.10, 1.08, 1.02)], 13, 4, .15); b = _mj(b, 5); b = b * g(.95 + .10 * _tn(18, 5, 2)); T[2] = b
    R = np.random.default_rng(6); n = 3; P = np.array([[(i + .5 + R.uniform(-.22, .22)) / n, (j + .5 + R.uniform(-.22, .22)) / n] for i in range(n) for j in range(n)]); x, y = np.meshgrid(np.arange(TS) / TS, np.arange(TS) / TS); dx = np.abs(x[..., None] - P[:, 0]); dy = np.abs(y[..., None] - P[:, 1]); D = np.hypot(np.minimum(dx, 1 - dx), np.minimum(dy, 1 - dy)); o = np.argsort(D, -1); d1, d2 = np.take_along_axis(D, o, -1)[..., :2].transpose(2, 0, 1); k_ = nss(.004, .034, d2 - d1); to = R.uniform(.90, 1.10, len(P))[o[..., 0]]; ka = nss(.03, .09, d2 - d1); b = (k_ * to * (.96 + .10 * _tn(5, 7)) * (1.12 - .14 * ka)) + (1 - k_) * .66; T[3] = _mj(np.stack([b, b * .99, b * 1.03], -1), 1.2)
    b = np.ones((TS, TS, 3), np.float32) * g(.95 + .10 * _tn(5, 8)); lj_ = (1.34, 1.28, 1.10)
    for q in range(2):
        cx_ = q * 128 + 64
        for X in (cx_ - TS, cx_, cx_ + TS): _spiral(b, X, 96, 40, 1.5, 11, lj_, 1 if q else -1, .6)
        for X, Y, r_ in ((cx_ + 64, 150, 13), (cx_ + 8, 176, 9), (cx_ + 64, 58, 9), (cx_ - 20, 208, 6)):
            for W_ in (0, -TS): cv2.ellipse(b, (X + W_, Y), (r_, int(r_ * 1.5)), 0, 0, 360, lj_, -1, cv2.LINE_AA)
    T[4] = _mj(b, 1.6)
    b = np.ones((TS, TS, 3), np.float32) * g(.90 + .16 * _tn(4, 9)); _drag(b, 60, 110, math.pi / 2, .04, [(.80, .76, .76), (.92, .88, .86), (1.10, 1.08, 1.0)], 7, 10, .08); T[5] = _mj(b, 2.4)
    b = np.ones((TS, TS, 3), np.float32) * g(.88 + .20 * _tn(5, 11)); _drag(b, 26, 120, math.pi / 2 + .15, .22, [(.76, .74, .86), (.88, .86, .92), (1.10, 1.08, 1.02)], 13, 12, .4); T[6] = _mj(b, 6)
    b = np.ones((TS, TS, 3), np.float32) * g(.86 + .20 * _tn(4, 13)); w_ = _tn(7, 14, 2), _tn(7, 15, 2); r_ = np.maximum(nss(.86, 1., 1 - np.abs(2 * w_[0] - 1)), .7 * nss(.88, 1., 1 - np.abs(2 * w_[1] - 1))); T[7] = _mj(b + g(r_) * np.array([.26, .30, .26]), 1.2)
    b = np.ones((TS, TS, 3), np.float32) * g(.88 + .20 * _tn(5, 16)); _drag(b, 110, 46, math.pi / 2, .2, [(.78, .84, .88), (.92, .96, .94), (1.10, 1.10, .98)], 8, 17); T[8] = _mj(b, 2.2)
    b = np.ones((TS, TS, 3), np.float32) * .94; _drag(b, 190, 70, math.pi / 2, .08, [(.76, .70, .66), (.90, .86, .80), (1.10, 1.06, .98)], 5, 18, .08); T[9] = _mj(b, 1.4)
    q = np.arange(TS); T[10] = np.repeat((.86 + .16 * np.cos(q / TS * 2 * math.pi * 14))[None, :, None], TS, 0) * np.ones(3)
    b = np.ones((TS, TS, 3), np.float32) * .70; R = np.random.default_rng(19)
    for j in range(3):
        for i in range(-1, 3): c = R.uniform(.92, 1.08); x0 = i * 128 + (64 if j % 2 else 0); cv2.rectangle(b, (x0 + 3, int(j * 85.4) + 3), (x0 + 124, int(j * 85.4) + 82), (c, c, c * 1.02), -1, cv2.LINE_AA); cv2.line(b, (x0 + 6, int(j * 85.4) + 6), (x0 + 121, int(j * 85.4) + 6), (c * 1.12,) * 3, 6, cv2.LINE_AA)
    T[12] = _mj(b, 2.4) * g(.92 + .16 * _tn(4, 20))
    # vårt ornament: lågor och krokar i guld på ljus sten (u runt, v uppåt)
    b = np.ones((TS, TS, 3), np.float32) * g(.94 + .10 * _tn(4, 21)); gu, gm = (1.02, .60, .20), (1.30, .98, .46)
    cv2.rectangle(b, (0, 0), (TS, 34), gu, -1); cv2.rectangle(b, (0, 6), (TS, 15), gm, -1)
    for X in (0, 128, 256): pts = np.array([[X - 64, 34], [X - 40, 66], [X - 18, 112], [X, 176], [X + 18, 112], [X + 40, 66], [X + 64, 34]]); cv2.fillPoly(b, [pts], gu, cv2.LINE_AA); cv2.polylines(b, [pts], False, gm, 6, cv2.LINE_AA); _spiral(b, X - 30, 78, 24, 1.3, 8, gm, -1, 1.2); _spiral(b, X + 30, 78, 24, 1.3, 8, gm, 1, 1.2)
    T[13] = _mj(b, 1.4); return np.ascontiguousarray(T, np.float32)
TEX = _texturer(); TSK = np.ones((17, 2), np.float32); TSK[1] = .16, .16; TSK[2] = .085, .085; TSK[3] = .30, .30; TSK[4] = 2 / 6.2832, 1.; TSK[5] = .55, .35; TSK[6] = .6, .6; TSK[7] = .13, .13; TSK[8] = .5, .5; TSK[9] = .6, .6; TSK[10] = 2 / 6.2832, 1; TSK[12] = .20, .20; TSK[13] = 3 / 6.2832, 1.
PLM = np.array([.30, .10, .38, .05, .10, .20, .34, 0, .30, .20, .20, 0, .0, .10, 0, .80, .2], np.float32)
# --- modeller: (hörn, färg, normal, textur, material). Kantiga med flit: få hörn, tydlig siluett, färgen ligger i hörnen.
SLAT, GRAS, STEN, KULLER, HATTM, TRA, TYG, VATTEN, BARR, HALM, SKIVOR, VIRVEL, TEGEL, BLANK, LYS, BERGM, STRA = range(17)
ORN = 13; TATHET, BERGMAT, BIO, ELD = 1, 0, False, False
def tf(m, R=None, t=(0, 0, 0), s=1.):
    v, n = m[0] * s, m[2]
    if R is not None: R = np.asarray(R).T; v, n = v @ R, n @ R
    return (v + np.asarray(t, float), m[1], n, m[3], m[4])
def cat(*ms): return tuple(np.concatenate([m[i] for m in ms]) for i in range(5))
def ton(m, k): return (m[0], m[1] * np.asarray(k), m[2], m[3], m[4])
def lys(m): return (*m[:4], np.full(len(m[0]), LYS, np.int32))
def yta(P, C, mat=0, uv=None, varv=False, upp=False):
    """rutnät (a,b,3) till polygonyta med varannan diagonal vänd, så att det inte syns något rutmönster"""
    P = np.asarray(P, float); C = np.broadcast_to(np.asarray(C, float), P.shape)
    if uv is None: uv = np.stack([P[..., 0] + (0 if upp else P[..., 2] * .8), P[..., 2] if upp else P[..., 1], 0 * P[..., 0]], -1)
    da = np.gradient(P, axis=0)
    if varv: Q = P[:, :-1]; db = (np.roll(Q, -1, 1) - np.roll(Q, 1, 1)) / 2; db = np.concatenate([db, db[:, :1]], 1)
    else: db = np.gradient(P, axis=1)
    N = np.cross(da, db); l = np.linalg.norm(N, axis=-1, keepdims=True); N = N / np.maximum(l, 1e-12)
    for i, j in ((0, 1), (-1, -2)):
        bad = l[i, :, 0] < 1e-9 * max(1e-9, l.max()) + 1e-12
        if bad.any(): q = N[j].mean(0) if varv else N[j]; N[i] = np.where(bad[:, None], q / (np.linalg.norm(q) + 1e-9) if varv else q, N[i])
    if (N[..., 1].mean() if upp else (N * (P - P.reshape(-1, 3).mean(0))).sum(-1).mean()) < 0: N = -N
    ii, jj = np.indices((P.shape[0] - 1, P.shape[1] - 1)); od = ((ii + jj) % 2 == 1).reshape(-1)
    def f(A):
        A = np.broadcast_to(A, P.shape); a, b, c, d = A[:-1, :-1].reshape(-1, 3), A[:-1, 1:].reshape(-1, 3), A[1:, 1:].reshape(-1, 3), A[1:, :-1].reshape(-1, 3); w = od[:, None]; return np.concatenate([np.stack([a, b, np.where(w, d, c)], 1), np.stack([np.where(w, b, a), c, d], 1)])
    v = f(P); ok = np.linalg.norm(np.cross(v[:, 1] - v[:, 0], v[:, 2] - v[:, 0]), axis=1) > 1e-12; return v[ok], f(C)[ok], f(N)[ok], f(uv)[ok], np.full(int(ok.sum()), mat, np.int32)
def loft(sek, col, seg=8, mat=TYG, e=1., vrid=0.):
    """kropp av tvärsnitt nerifrån och upp: (x, y, z, radie x, radie z). col = färg, lista per snitt, eller funktion(i, j)"""
    an = np.linspace(0, 2 * math.pi, seg + 1) + vrid; pw = lambda q: np.sign(q) * np.abs(q) ** e; P = np.array([[(x + a * pw(math.cos(t)), y, z + b * pw(math.sin(t))) for t in an] for x, y, z, a, b in sek]); n = len(sek)
    C = np.array([[hx(col(i, j)) if callable(col) else hx(col[min(i, len(col) - 1)]) if isinstance(col, (list, tuple)) and isinstance(col[0], (str, np.ndarray)) else hx(col) for j in range(seg + 1)] for i in range(n)]); C[:, -1] = C[:, 0]; y = np.array([s[1] for s in sek]); return yta(P, C, mat, np.stack([np.repeat(an[None], n, 0) * .32, np.repeat(y[:, None], seg + 1, 1), 0 * P[..., 0]], -1), True)
def lat(prof, seg=10, col="ffffff", mat=0, form=None, uv=None, vrid=0.):
    p = np.array(prof, float); an = np.linspace(0, 2 * math.pi, seg + 1); r, y = np.repeat(np.maximum(p[:, :1], 0), seg + 1, 1), np.repeat(p[:, 1:], seg + 1, 1); A = np.repeat(an[None], len(p), 0); k = np.repeat(np.linspace(0, 1, len(p))[:, None], seg + 1, 1)
    if form: r, y = form(r, y, A)
    P = np.stack([r * np.cos(A + vrid), y, r * np.sin(A + vrid)], -1); C = col(k, A) if callable(col) else hx(col); return yta(P, C, mat, uv(k, A) if uv else np.stack([A, y, k], -1), True)
def lada(x, y, z, col, topp=1., mitt=(0, 0, 0), mat=SLAT, bot=None):
    """rak låda med sex sidor, topp = hur mycket den smalnar uppåt, bot = färg i nederkant"""
    x, y, z = x / 2, y / 2, z / 2; b = np.array([(-x, -y, -z), (x, -y, -z), (x, -y, z), (-x, -y, z)]); t = b * [topp, -1, topp]; c1 = hx(col); c0 = c1 * .78 if bot is None else hx(bot); ms = []
    def s(q, cc): v = np.array([[q[0], q[1], q[2]], [q[0], q[2], q[3]]]); n = np.cross(v[0, 1] - v[0, 0], v[0, 2] - v[0, 0]); n = n / (np.linalg.norm(n) + 1e-12); n = n if n @ np.mean(q, 0) > 0 else -n; c = np.array([[cc[0], cc[1], cc[2]], [cc[0], cc[2], cc[3]]]); uv = np.stack([v[..., 0] + v[..., 2], v[..., 1] + v[..., 2] * .5, v[..., 2]], -1); ms.append((v, c, np.tile(n, (2, 3, 1)), uv, np.full(2, mat, np.int32)))
    s(b, [c0] * 4); s(t, [c1 * 1.06] * 4)
    for i in range(4): j = (i + 1) % 4; s(np.array([b[i], b[j], t[j], t[i]]), [c0, c0, c1, c1])
    return tf(cat(*ms), t=mitt)
def tri(pts, cols, mat=SLAT, tjock=0.):
    """platt månghörning i ordning runt kanten, med tjocklek i z om man vill"""
    p = np.array(pts, float); c = np.array([hx(q) for q in cols]) if isinstance(cols, (list, tuple)) else np.tile(hx(cols), (len(p), 1)); n = len(p); T_ = [(0, i, i + 1) for i in range(1, n - 1)]; v = p[T_]; q = c[T_]; no = np.cross(v[:, 1] - v[:, 0], v[:, 2] - v[:, 0]); no /= np.linalg.norm(no, axis=1, keepdims=True) + 1e-12; no = np.repeat(no[:, None], 3, 1); no = np.where(no[..., 2:].mean() > 0, -no, no) if not tjock else no; m = (v, q, no, v * 1., np.full(len(v), mat, np.int32))
    if not tjock: return m
    d = np.array([0, 0, tjock]); ms = [(v - d, q, np.where(no[..., 2:] > 0, -no, no), v, m[4]), (v + d, q * .8, np.where(no[..., 2:] < 0, -no, no), v, m[4])]
    for i in range(n): j = (i + 1) % n; w = np.array([[p[i] - d, p[j] - d, p[j] + d], [p[i] - d, p[j] + d, p[i] + d]]); r = (p[i] + p[j]) / 2 - p.mean(0); r /= np.linalg.norm(r) + 1e-9; ms.append((w, np.array([[c[i], c[j], c[j]], [c[i], c[j], c[i]]]) * .88, np.tile(r, (2, 3, 1)), w, np.full(2, mat, np.int32)))
    return cat(*ms)
def klot(r, col, mat=SLAT, seg=8, ringar=5, bot=None): c1 = hx(col); c0 = c1 * .62 if bot is None else hx(bot); return lat([(r * math.sin(math.pi * i / ringar), -r * math.cos(math.pi * i / ringar)) for i in range(ringar + 1)], seg, lambda k, A: fm(c0, c1 * 1.12, k), mat)
def ror(a, b, r, col, mat=SLAT, seg=6, r2=None):
    a, b = np.asarray(a, float), np.asarray(b, float); d = b - a; l = np.linalg.norm(d); d = d / l; x = np.cross(d, [0.3, .1, 1]); x /= np.linalg.norm(x); return tf(lat([(r, 0), (r if r2 is None else r2, l)], seg, col, mat), np.stack([x, d, np.cross(x, d)], 1), a)
def svamp(hojd=1., b=.8, farg=("ffe27a", "ff8a3c", "b8327a"), fot="ffeccc", seg=12, sned=.12):
    """vår svamp: vriden fot, bred hatt med uppvikt kant och spets, spiralmönster"""
    a, m, u = map(hx, farg); f = hx(fot); ha = b * .92; y0 = hojd - ha; bx = lambda y: sned * hojd * math.sin(y / hojd * 2.6) * .5
    st = loft([(bx(y), y, 0, r, r) for y, r in ((-.1, b * .24), (hojd * .08, b * .17), (hojd * .35, b * .105), (hojd * .62, b * .10), (y0 + ha * .3, b * .13))], [f * [.52, .46, .66], f * [.70, .62, .76], f * [.88, .84, .86], f, f * .8], 8, TRA); kr = tf(lat([(b * .09, .02 * b), (b * .20, -.07 * b), (b * .23, -.13 * b), (b * .10, -.05 * b)], 8, lambda k, A: fm(f, f * [.74, .66, .8], k), SKIVOR, uv=lambda k, A: np.stack([A, k, k], -1)), t=(bx(y0), y0 - ha * .10, 0))
    va = lambda r, y, A: (r * (1 + .05 * np.cos(A * 3 + 1) * (y < y0 + ha * .2)), y + .035 * b * np.sin(A * 3) * (y < y0 + ha * .2)); pr = [(b * .50, y0 - ha * .10), (b * .60, y0 - ha * .02), (b * .555, y0 + ha * .16), (b * .43, y0 + ha * .42), (b * .27, y0 + ha * .66), (b * .11, y0 + ha * .86), (0, y0 + ha * 1.05)]; hc = [u * .75, u, mx(u, m, .45), m, mx(m, a, .5), a, a * 1.1]
    ht = lat(pr, seg, lambda k, A: np.array(hc)[np.rint(k[:, 0] * 6).astype(int)][:, None] * (1 + .07 * np.cos(A * seg / 2))[..., None], HATTM, va, lambda k, A: np.stack([A, .06 + k * .86, k], -1)); un = lat([(b * .56, y0 - ha * .07), (b * .32, y0 + ha * .10), (b * .10, y0 + ha * .20)], seg, lambda k, A: fm(mx(u, "ffb878", .45), "fff0c0", k), SKIVOR, va, lambda k, A: np.stack([A, k, k], -1)); return cat(st, kr, tf(cat(ht, un), rz(-sned * .55), (bx(y0) - sned * .55 * y0 * -0, 0, 0)))
def gran(hojd, a="1f7a6b", b="5fd08a", n=4, seg=9):
    a, b = hx(a), hx(b); ms = [loft([(0, -.2, 0, .10 * hojd, .10 * hojd), (0, .10 * hojd, 0, .055 * hojd, .055 * hojd), (0, .3 * hojd, 0, .05 * hojd, .05 * hojd)], ["4a2c40", "7a4a48", "5a3444"], 6, TRA)]
    for i in range(n):
        q = i / (n - 1); r = hojd * (.36 - .22 * q); y = hojd * (.14 + .54 * q); l = hojd * (.36 - .04 * q); bo = .03 * hojd * math.sin(q * 5)
        ms.append(tf(lat([(r * .30, y + l * .06), (r, y - l * .08), (r * .52, y + l * .34), (r * .20, y + l * .70), (0, y + l)], seg, lambda k, A, i=i: np.array([a * .55, mx(a, b, .95), mx(a, b, .55), mx(a, b, .30), b])[np.rint(k[:, 0] * 4).astype(int)][:, None] * (1 + .10 * np.cos(A * seg / 2 + i))[..., None], BARR, lambda r_, y_, A, i=i, y=y, l=l: (r_ * (1 + .16 * np.cos(A * seg // 1 * 0 + A * 3 + i)), y_ - .07 * l * np.cos(A * 3 + i) * (y_ < y)), lambda k, A: np.stack([A * .9, k * 1.4, k], -1), i * .5), t=(bo, 0, 0)))
    return cat(*ms)
def sten(r, col="9a86b8", s=1): R = np.random.default_rng(s); f = R.uniform(0, 6, 4); c = hx(col); return tf(lat([(0, -.3), (.85, -.3), (1.05, .08), (.72, .52), (0, .68)], 7, lambda k, A: fm(c * [.55, .5, .75], c * 1.18, k), STEN, lambda q, y, A: (q * (1 + .22 * np.sin(A * 2 + f[0]) + .10 * np.sin(A * 3 + f[1])), y * (1 + .22 * np.sin(A + f[2])))), t=(0, .1 * r, 0), s=r)
LAGA = [(0, 1.0), (-.10, .72), (-.33, .40), (-.40, .08), (-.30, -.24), (0, -.42), (.30, -.24), (.40, .08), (.26, .30), (.17, .16), (.12, .52)]
def lag_(s, t, glod=1., kant=("ff7a28", "ffb040"), mitt="fff8c0"):
    n = len(LAGA); P = np.array([(x * s + t[0], y * s + t[1], t[2]) for x, y in LAGA]); c = np.array([.03 * s + t[0], -.12 * s + t[1], t[2]]); k = [hx(kant[0]) * glod if y > .5 else hx(kant[1]) * glod for x, y in LAGA]; v = np.array([[c, P[i], P[(i + 1) % n]] for i in range(n)]); q = np.array([[hx(mitt) * glod, k[i], k[(i + 1) % n]] for i in range(n)]); return v, q, np.tile([0, 0, -1.], (n, 3, 1)), v * 0, np.full(n, LYS, np.int32)
def eldsten(hj=2.2, s=1, glod=1.):
    """rest sten med vår låga inhuggen, som lyser. Vårt eget märke i världen"""
    R = np.random.default_rng(s); c = hx("8a7cb4"); q = R.uniform(-.06, .06, 6); st = loft([(0, -.3, 0, .62, .34), (q[0], hj * .3, 0, .56, .30), (q[1], hj * .7, 0, .50, .26), (q[2] + .1, hj * .93, 0, .34, .20), (q[3] + .14, hj, 0, .08, .08)], [c * [.5, .46, .7], c * .8, c, c * 1.2, c * 1.3], 7, STEN, .8); la = lag_(.62, (0, hj * .56, -.40), glod); return cat(tf(st, ry(.0)), lys(la))
def buske(r, a="1d6b4f", b="8fe06a"):
    R = random.Random(4); a, b = hx(a), hx(b); ms = []
    for _ in range(13): q = r * R.uniform(.42, .62); f1 = R.uniform(0, 6); ms.append(tf(lat([(.25, -.9), (.95, -.3), (.80, .35), (.35, .80), (0, 1.1)], 7, lambda k, A: fm(a * .75, b * 1.05, np.clip(k * 1.1, 0, 1)), BARR, lambda p, y, A, f1=f1: (p * (1 + .14 * np.sin(A * 2 + f1)), y), lambda k, A: np.stack([A * .8, k * 1.3, k], -1)), rz(R.uniform(-.5, .5)) @ rx(R.uniform(-.4, .4)), (R.uniform(-.75, .75) * r, r * R.uniform(.25, .75), R.uniform(-.5, .5) * r), q))
    return cat(*ms)
def tuva(P, hojd, farg0, farg1, s=1, blad=5):
    """tuvor av några få breda, spetsiga blad"""
    R = np.random.default_rng(s); vs, cs, ns = [], [], []; f0, f1 = hx(farg0), hx(farg1)
    for p, hh in zip(P, hojd):
        for i in range(blad): a = i / blad * 6.283 + R.uniform(-.4, .4); l = hh * R.uniform(.7, 1.15); ut_ = np.array([math.cos(a), 0, math.sin(a)]); si = np.array([-math.sin(a), 0, math.cos(a)]) * hh * .17; m = p + ut_ * l * .28 + [0, l * .58, 0]; t = p + ut_ * l * .72 + [0, l * .92, 0]; k = R.uniform(.9, 1.12); vs += [[p - si, p + si, m + si * .7], [p - si, m + si * .7, m - si * .7], [m - si * .7, m + si * .7, t]]; cs += [[f0 * k, f0 * k, mx(f0, f1, .6) * k], [f0 * k, mx(f0, f1, .6) * k, mx(f0, f1, .6) * k], [mx(f0, f1, .6) * k, mx(f0, f1, .6) * k, f1 * k]]; ns += [[[ut_[0] * .3, 1, ut_[2] * .3]] * 3] * 3
    v = np.array(vs); return v, np.array(cs), np.array(ns, float), v * 0, np.full(len(v), SLAT, np.int32)
def blommor(P, farg, s=1, st=.12):
    ms = []; R = random.Random(s); bl = []
    for f in farg: c = hx(f); bl.append(cat(tri([(-.10, 0, 0), (.10, 0, 0), (.04, 2.4, 0)], ["2f8a58", "2f8a58", "6fd070"]), *[tf(tri([(0, 0, 0), (-.42, .30, .62), (0, .42, 1.15), (.42, .30, .62)], [c * .75, c, c * 1.1, c]), ry(q * 6.283 / 5), (0, 2.4, 0)) for q in range(5)], tf(klot(.24, "ffd84a", SLAT, 5, 3), t=(0, 2.5, 0))))
    for i, p in enumerate(P): ms.append(tf(bl[i % len(bl)], rx(R.uniform(-.5, -.1)) @ ry(R.uniform(0, 6)), p, st * R.uniform(.7, 1.3)))
    return cat(*ms)
def himmel(farger, ljus="ffc8a0", skugga="8a4a90", tat=.5, stjarnor=0, seed=1, manar=(), hojd=.60, sol=None):
    """Himlen är ett klot av utdragna trianglar med färgen målad i hörnen: en övertoning och långa molnstrimmor. farger nerifrån och upp"""
    R = np.random.default_rng(seed); F_ = np.array([hx(c) for c in farger]); K = np.linspace(0, 1, len(F_)) ** 1.15; nr, nk = 34, 60; e = np.concatenate([[-.30, -.10], np.linspace(-.02, 1, nr) ** 1.0 * 1.50]); e[2:] = np.sign(np.linspace(-.02, 1, nr)) * np.abs(np.linspace(-.02, 1, nr)) ** 1.35 * 1.50; a = np.linspace(-math.pi, math.pi, nk + 1); A, E = np.meshgrid(a, e); J = R.uniform(-1, 1, A.shape); J[:, -1] = J[:, 0]; J2 = R.uniform(-1, 1, A.shape); J2[:, -1] = J2[:, 0]; st = np.gradient(e)[:, None]; A2 = A + J * .038 + (np.arange(len(e)) % 2)[:, None] * math.pi / nk; E2 = E + J2 * st * .34; E2[0], E2[-1] = E[0], E[-1]
    q = np.clip(E2 / 1.45, 0, 1); C = np.stack([np.interp(q, K, F_[:, c]) for c in range(3)], -1); X, Y = np.cos(A2) * 1.7 + 9, np.sin(A2) * 1.7 + 9; lu = E2 * 9 + .8 * np.sin(A2 * 2 + seed); s1 = brus(X + seed, Y + lu * 1.25, 3) * .62 + brus(X * 1.9 + lu * .3, Y * .6 + lu * 2.1 + seed, 2) * .38; tk = nss(.60 - .22 * tat, .74 - .16 * tat, s1) * nss(-.01, .07, E2) * (1 - nss(hojd * .75, hojd * 1.45, E2)); lj = nss(.42, .66, brus(X * 1.3 + 4, Y + lu * 1.9 + 3, 3)); C = C * (1 - tk[..., None]) + fm(skugga, ljus, lj) * tk[..., None]; C = C * (1 + .05 * J2)[..., None]
    if sol: az, el, r_, sc = sol; d = np.hypot((A2 - az), (E2 - el)); C = C + (np.exp(-(d / r_) ** 2) * .9)[..., None] * hx(sc)
    C[:, -1] = C[:, 0]; P = np.stack([np.cos(E2) * np.sin(A2), np.sin(E2), np.cos(E2) * np.cos(A2)], -1) * 420; P[:, -1] = P[:, 0]; m = yta(P, np.clip(C, 0, 1.1), LYS, None, True); sf = lambda q_, r__: np.array([math.cos(q_[1]) * math.sin(q_[0]), math.sin(q_[1]), math.cos(q_[1]) * math.cos(q_[0])]) * r__; ms = [(m[0], m[1])]
    for _ in range(stjarnor): p = sf((R.uniform(-math.pi, math.pi), R.uniform(.45, 1.35)), 410.); q_ = R.uniform(.5, 1.3); x = np.cross(p, [0, 1, 0]); x = x / np.linalg.norm(x); y = np.cross(x, p); y = y / np.linalg.norm(y); f = hx("fff6e0") * R.uniform(.6, 1); ms.append((np.array([[p + x * q_, p + y * q_, p - x * q_], [p + x * q_, p - x * q_, p - y * q_]]), np.tile(f, (2, 3, 1))))
    for az, el, r_, c1, c2 in manar:
        p = sf((az, el), 405.); x = np.cross(p, [0, 1, 0]); x = x / np.linalg.norm(x); y = np.cross(x, p); y = y / np.linalg.norm(y); y = y if y[1] > 0 else -y; t = np.linspace(0, 2 * math.pi, 21)
        for rr, c_in, c_ut in ((r_ * 2.6, None, None), (r_, c1, c2)):
            Q = p + rr * (np.cos(t)[:, None] * x + np.sin(t)[:, None] * y) - p / np.linalg.norm(p) * (0 if c_in is None else 1)
            if c_in is None: continue
            cc = fm(c_ut, c_in, .5 + .5 * np.sin(t + .7)); ms.append((np.stack([np.tile(p * .997, (20, 1)), Q[:-1], Q[1:]], 1), np.stack([np.tile(mx(c_in, c_ut, .15), (20, 1)), cc[:-1], cc[1:]], 1)))
    v = np.concatenate([m_[0] for m_ in ms]); return v, np.concatenate([m_[1] for m_ in ms]), v * 0 + [0, 1, 0], v * 0, np.full(len(v), LYS, np.int32)
def pol(x, z, lo=.34, sk=.13, s=0, var=(1.26, 1.14, .84), kall=(.52, .62, .98)):
    """ljusfläckar på marken: varm där solen når, kall och mörk där den inte gör det"""
    q = nss(.36, .64, brus(np.asarray(x) * sk + 7 + s, np.asarray(z) * sk + 3, 2)); return (np.array(kall) * lo * 1.6) * (1 - q)[..., None] + np.array(var) * q[..., None]
def eldtrad(hj=5., farg=("8a2418", "f07828", "ffd860"), s=0):
    """vårt eget träd: kronan är formad som en låga, vriden och lite på sned"""
    a, b, c = map(hx, farg); y0 = hj * .26; h_ = hj * .74; R_ = hj * .27; st = loft([(0, -.2, 0, .085 * hj, .085 * hj), (0, .06 * hj, 0, .050 * hj, .050 * hj), (0, y0 + .1 * hj, 0, .042 * hj, .042 * hj)], ["2c1420", "7a4438", "4a2430"], 7, TRA); pr = [(.18, .02), (.72, .02), (1.0, .16), (.96, .32), (.70, .52), (.42, .70), (.20, .86), (0, 1.0)]; return cat(st, lat([(q * R_, y0 + y * h_) for q, y in pr], 12, lambda k, A: np.array([a * .5, a * .7, mx(a, b, .5), b, mx(b, c, .45), c, c * 1.08, c * 1.12])[np.rint(k[:, 0] * 7).astype(int)][:, None] * (1 + .10 * np.cos(A * 3 + k * 5 + s))[..., None], BARR, lambda r_, y, A: (r_ * (1 + .13 * np.cos(A * 3 + (y - y0) / h_ * 4.5 + s)), y), lambda k, A: np.stack([A * 1.2, k * 2, k], -1)))
def pelare(hj=6., r_=.9, col="cfc4f0", s=0):
    """hög avsmalnande pelare med vårt lågornament i guld längst ner och en krans upptill"""
    c = hx(col); kr = loft([(0, hj, 0, r_ * .62, r_ * .62), (0, hj + .22, 0, r_ * .95, r_ * .95), (0, hj + .5, 0, r_ * .98, r_ * .98), (0, hj + .72, 0, r_ * .60, r_ * .60), (0, hj + 1.5, 0, 0, 0)], ["8a4a24", "f0a83c", "ffd878", "a89ce0", "f4ecff"], 10, SLAT); return cat(lat([(r_ * 1.25, -.4), (r_ * 1.12, .0), (r_ * 1.0, hj * .3), (r_ * .80, hj * .65), (r_ * .66, hj)], 12, lambda k, A: fm(c * [.42, .40, .72], c, k ** .7) * (1 + .10 * np.cos(A + 2.2))[..., None], ORN, None, lambda k, A: np.stack([A, .02 + k * 1.02, k], -1)), kr)
class Bild:
    def __init__(s, pos, mal, roll=0., f=1.5, dimma=("ff9a6a", .004, 20), ljus=((.4, .6, -.5), "ffe2b0", "8f86c8"), fokus=None, radie=16., t=0.):
        pos, mal = np.array(pos, float), np.array(mal, float); fw = mal - pos; fw /= np.linalg.norm(fw); r = np.cross([0, 1, 0], fw); r /= np.linalg.norm(r); u = np.cross(fw, r); c, q = math.cos(roll), math.sin(roll); r, u = r * c + u * q, u * c - r * q
        s.pos, s.r, s.u, s.fw, s.f, s.t = pos, r, u, fw, f, t; s.cam = np.concatenate([pos, r, u, fw, [f]]).astype(np.float32); s.g = np.array([*hx(dimma[0]), dimma[1], dimma[2]], np.float32); l = np.array(ljus[0], float); l /= np.linalg.norm(l); s.l = np.array([*l, *(hx(ljus[1]) * .92), *(hx(ljus[2]) * .80)], np.float32); a = np.cross([0, 1, .01], l); a /= np.linalg.norm(a); b = np.cross(l, a); s.lm = np.array([*a, *b, *l, *(mal if fokus is None else fokus), radie, .05 + radie * .0022], np.float32); s.M, s.A, s.K = [], [], []
    def rita(s, m, skugga=False): s.M.append((m, skugga)); return s
    def himmel(s, m, vrid=0.): s.M.insert(0, (tf(m, ry(vrid), s.pos), False)); return s
    def glod(s, p, r, col, styrka=1., kant=16):
        p = np.asarray(p, float); c = hx(col) * styrka; an = np.linspace(0, 2 * math.pi, kant + 1); rg = np.cos(an)[:, None] * s.r + np.sin(an)[:, None] * s.u; nv = [(0, 1.), (.18, .62), (.42, .25), (.7, .07), (1, 0)]
        for (a, x), (b, y) in zip(nv[:-1], nv[1:]): A, B = p + rg * r * a, p + rg * r * b; s.A.append((np.concatenate([np.stack([A[:-1], B[:-1], B[1:]], 1), np.stack([A[:-1], B[1:], A[1:]], 1)]), np.concatenate([np.tile(np.stack([c * x, c * y, c * y]), (kant, 1, 1)), np.tile(np.stack([c * x, c * y, c * x]), (kant, 1, 1))])))
        return s
    def blob(s, p, r, k=.62, n=(0, 1, 0)):
        """rund mjuk skugga på marken under en figur"""
        p = np.asarray(p, float); n = np.asarray(n, float); n = n / np.linalg.norm(n); a = np.cross(n, [0, 0, 1.]); a /= np.linalg.norm(a); b = np.cross(n, a); an = np.linspace(0, 6.2832, 17); rg = np.cos(an)[:, None] * a + np.sin(an)[:, None] * b
        for (u, x), (v_, y) in (((0, k), (.55, k * .80)), ((.55, k * .80), (1., 0.))): A, B = p + rg * r * u, p + rg * r * v_; X, Y = np.full(3, x), np.full(3, y); s.K.append((np.concatenate([np.stack([A[:-1], B[:-1], B[1:]], 1), np.stack([A[:-1], B[1:], A[1:]], 1)]), np.concatenate([np.tile(np.stack([X, Y, Y]), (16, 1, 1)), np.tile(np.stack([X, Y, X]), (16, 1, 1))])))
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
        zb = np.zeros((h, w), np.float32); ib = np.full((h, w), -1, np.int32); sm = np.full((SM, SM), -1e9, np.float32); fb = np.zeros((h, w, 3), np.float32); _L.ny(); k32 = lambda a: np.ascontiguousarray(a, np.float32)
        for m, sk in s.M:
            v = k32(m[0]); a = [k32(m[i]) for i in (1, 2, 3)]; mt = np.ascontiguousarray(m[4], np.int32); _L.geo(_p(v), _p(a[0]), _p(a[1]), _p(a[2]), _p(mt), len(v), _p(s.cam), w, h, _p(zb), _p(ib), _p(s.l), _p(PLM))
            if sk: _L.skugga(_p(v), len(v), _p(s.lm), _p(sm), SM)
        _L.rendera(_p(fb), w, h, _p(s.cam), _p(s.g), _p(s.l), _p(zb), _p(ib), _p(sm), SM, _p(s.lm), _p(TEX), TS, _p(TSK), _f(s.t))
        if s.K: v, c = k32(np.concatenate([a[0] for a in s.K])), k32(np.concatenate([a[1] for a in s.K])); _L.ljus(_p(v), _p(c), len(v), _p(s.cam), _p(s.g), _p(fb), _p(zb), w, h, 1)
        if s.A: v, c = k32(np.concatenate([a[0] for a in s.A])), k32(np.concatenate([a[1] for a in s.A])); _L.ljus(_p(v), _p(c), len(v), _p(s.cam), _p(s.g), _p(fb), _p(zb), w, h, 0)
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
    t = round(t * FPS) / FPS; x, y = k * math.sin(t * 97), k * math.cos(t * 83); return cv2.warpAffine(im, np.float32([[1.03, 0, x - W * .015], [0, 1.03, y - H * .015]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
def blixt(im, a, col=(255, 255, 255)): return im if a <= .01 else cv2.addWeighted(im, 1 - kl(a), np.full_like(im, col), kl(a), 0)

# --- figurer: skulpterade, mjuka övergångar, avsmalnande armar och ben, ansiktet målat direkt på huvudet med levande ögon
def _lem(R1, R2, l1, l2, r1, r2, r3, col, slut, col2=None):
    c = hx(col); c2 = c if col2 is None else hx(col2); a = loft([(0, -l1, 0, r2, r2), (0, -l1 * .72, .0, r2 * 1.12, r2 * 1.12), (0, -l1 * .35, 0, (r1 + r2) * .54, (r1 + r2) * .56), (0, .0, 0, r1, r1), (0, .09, 0, r1 * .62, r1 * .62)], [c * [.62, .56, .78], c * .82, c * .95, c * 1.08, c * 1.12], 8); b = loft([(0, -l2, 0, r3, r3), (0, -l2 * .75, 0, r3 * 1.05, r3 * 1.05), (0, -l2 * .3, 0, (r2 + r3) * .54, (r2 + r3) * .54), (0, .0, 0, r2, r2), (0, .06, 0, r2 * .6, r2 * .6)], [c2 * [.60, .54, .76], c2 * .82, c2 * .95, c2, c2], 8); return tf(cat(a, tf(cat(b, tf(slut, t=(0, -l2, 0))), R2, (0, -l1, 0))), R1)
def _hand(col="f0b080", s=1., bred=0.):
    """riktig hand: smal handled, handflata och fyra avsmalnande fingrar"""
    c = hx(col); d = c * [.72, .54, .60]; ms = [loft([(0, -.17, 0, .082, .036), (0, -.12, 0, .088, .046), (0, -.05, 0, .062, .046), (0, .02, 0, .046, .044)], [c, c * 1.04, c * .92, d], 8, SLAT)]
    for i, x in enumerate((-.055, 0., .055)): l = (.12, .145, .125)[i]; p0 = np.array([x, -.145, 0]); p1 = p0 + np.array([x * .30 * (1 + bred), -l * .52, -.010]); p2 = p1 + np.array([x * .10, -l * .50, -.045]); ms += [ror(p0, p1, .034, lambda k, A: fm(c, c * .96, k), SLAT, 6, .031), ror(p1, p2, .031, lambda k, A: fm(c * .96, c * 1.1, k), SLAT, 6, .013)]
    p0 = np.array([.066, -.06, -.01]); p1 = p0 + [.055, -.06, -.02]; ms += [ror(p0, p1, .033, c * .92, SLAT, 6, .029), ror(p1, p1 + [.012, -.06, -.02], .029, c, SLAT, 6, .013)]; return tf(cat(*ms), None, (0, 0, 0), s)
def _sko(col, s=1.): c = hx(col); return tf(cat(loft([(0, -.14, -.14, .10, .24), (0, -.09, -.15, .115, .25), (0, -.03, -.10, .095, .185), (0, .03, -.02, .075, .10), (0, .09, .01, .07, .075)], [c * .45, c * .85, c * 1.5, c * 1.1, c * .8], 10, SLAT), loft([(0, -.165, -.14, .112, .255), (0, -.13, -.14, .115, .26)], ["1a1220", "2c2030"], 10, SLAT)), None, (0, 0, 0), s)
class Huvud:
    """huvud byggt av tvärsnitt, riktat mot -z. måla() lägger ytor direkt på huvudets rundning"""
    def __init__(s, sn, hud, seg=14):
        s.sn = np.array(sn, float); s.c = hx(hud); s.ms = []; c = s.c; y0, y1 = s.sn[0, 0], s.sn[-1, 0]; k = (s.sn[:, 0] - y0) / (y1 - y0); s.hud = lambda y: np.stack([np.interp(y, s.sn[:, 0], np.interp(k, (0, .22, .5, 1), v)) for v in (c * [.66, .74, .72], c * [.94, .92, .92], c * 1.0, c * 1.06)], 0) if False else None
        kol = [np.array([np.interp(q, (0, .20, .5, 1), (c[j] * (.60, .46, .52)[j], c[j] * (.96, .86, .84)[j], c[j], c[j] * 1.05)) for j in range(3)]) for q in k]; s.ms.append(loft([(0, y, z, rx_, rz_) for y, z, rx_, rz_ in s.sn], lambda i, j: kol[i] * (1 + .07 * math.cos(j / seg * 6.283 + 2.4)), seg, SLAT, .94))
    def z(s, x, y): y = np.clip(y, s.sn[0, 0], s.sn[-1, 0]); cz, a, b = (np.interp(y, s.sn[:, 0], s.sn[:, i]) for i in (1, 2, 3)); return cz - b * np.sqrt(np.clip(1 - np.abs(x / a) ** 2.1, .02, 1))
    def mala(s, pts, cols, off=.004, mitt=None, mat=SLAT, delar=2):
        p = np.array(pts, float); n = len(p); c = np.array([hx(q) for q in cols]) if isinstance(cols, (list, tuple)) else np.tile(hx(cols), (n, 1)); m = p.mean(0); cm = c.mean(0) if mitt is None else hx(mitt); lev = [(m + (p - m) * q, cm + (c - cm) * q) for q in np.linspace(0, 1, delar + 1)]; f = lambda q: np.stack([q[..., 0], q[..., 1], s.z(q[..., 0], q[..., 1]) - off], -1); V, K = [], []
        for (a, ca), (b, cb) in zip(lev[:-1], lev[1:]):
            for i in range(n): j = (i + 1) % n; V += [[a[i], b[i], b[j]], [a[i], b[j], a[j]]]; K += [[ca[i], cb[i], cb[j]], [ca[i], cb[j], ca[j]]]
        v = f(np.array(V)); s.ms.append((v, np.array(K), np.tile([0, .2, -1.], (len(v), 3, 1)), v * 0, np.full(len(v), mat, np.int32))); return s
    def oga(s, k, x, y, w_, h_, iris, lock=.25, blick=(0, 0), bryn=0., brynf="3a2030", tjock=1., lutn=0.):
        bryn = -bryn      # plus = arg, minus = rädd eller glad
        """vitt, iris med övertoning, pupill, glimt, tungt ögonlock, frans och ögonbryn"""
        X = k * x; t = np.linspace(0, 2 * math.pi, 17)[:-1]; ct, st = np.cos(t), np.sin(t); lo = (1 - 2 * lock); yy = np.minimum(h_ * st, h_ * lo); c, d = s.c, s.c * [.70, .52, .56]; vr = lambda px, py: (X + px, y + py + lutn * k * px)
        s.mala([vr(w_ * 1.16 * a, h_ * 1.20 * b) for a, b in zip(ct, st)], [c * [.80, .62, .64] if b > 0 else c * [.90, .76, .76] for b in st], .003, c * .8); s.mala([vr(w_ * a, b) for a, b in zip(ct, yy)], [hx("ffffff") if b < h_ * .3 else hx("c4c8e8") for b in yy], .007, "ffffff", LYS)
        ix, iy, ir = blick[0] * w_ * .42, blick[1] * h_ * .35 - h_ * .02, min(w_ * .60, h_ * .62); cl = lambda q: np.minimum(q, h_ * lo - .001); I = hx(iris); s.mala([vr(ix + ir * a, cl(iy + ir * b)) for a, b in zip(ct, st)], [I * .45 if b > .2 else I * 1.35 for b in st], .011, I * .9, LYS); s.mala([vr(ix + ir * .50 * a, cl(iy + ir * .54 * b)) for a, b in zip(ct, st)], "100a18", .014, None, LYS, 1)
        if lo * h_ > iy + ir * .3: s.mala([vr(ix - ir * .30 + ir * .20 * a, cl(iy + ir * .36 + ir * .20 * b)) for a, b in zip(ct[::2], st[::2])], "ffffff", .017, None, LYS, 1)
        if lock > .02: ox = w_ * math.sqrt(max(0, 1 - min(1, abs(lo)) ** 2)); L_ = [(-w_ * 1.12, h_ * min(lo, .1)), (-ox, h_ * lo), (0, h_ * lo - h_ * .05), (ox, h_ * lo), (w_ * 1.12, h_ * min(lo, .1)), (w_ * .8, h_ * .86), (0, h_ * 1.16), (-w_ * .8, h_ * .86)]; s.mala([vr(a, b) for a, b in L_], [d, d * .8, d * .75, d * .8, d, c, c * 1.05, c], .019, c * .92)
        s.mala([vr(-w_ * 1.16, h_ * min(lo, .1) - .004), vr(0, h_ * lo - h_ * .06), vr(w_ * 1.18, h_ * min(lo, .1) - .004), vr(w_ * 1.12, h_ * min(lo, .1) + .012), vr(0, h_ * lo + .012), vr(-w_ * 1.10, h_ * min(lo, .1) + .012)], "281420", .022, None, SLAT, 1)
        by = y + h_ * 1.42 + abs(bryn) * .015; bl = lambda px, py: (X + px, by + py - k * px * bryn * 1.1 * 1.0); i_, u_ = -k * w_ * 1.05, k * w_ * 1.35; s.mala([bl(i_, -.022 * tjock), bl(0, -.004), bl(u_, -.004), bl(u_ * .98, .010), bl(0, .034 * tjock), bl(i_, .022 * tjock)], brynf, .016, None, SLAT, 1); return s
    def nasa(s, y, lang, bred, hang, farg=None):
        c = s.c; n = c * [1.04, .78, .70] if farg is None else hx(farg); z0 = float(s.z(np.array(0.), np.array(y))); s.ms.append(tf(loft([(0, -.03, .02, bred * .8, bred * .9), (0, lang * .35, 0, bred * .72, bred * .8), (0, lang * .75, .0, bred * .82, bred * .85), (0, lang, .0, bred * .50, bred * .5), (0, lang * 1.05, 0, 0, 0)], [c, c * [1.02, .92, .88], n, n * [1.05, .92, .9], n * 1.15], 8, SLAT), rx(-math.pi / 2 - hang), (0, y, z0 + .03))); return s
    def mun_(s, y, w_, oppen=0., le=.3, lapp=None, tand=True):
        """bred mun med läpp, mörkt svalg, tandrad och tunga"""
        L_ = s.c * [.82, .42, .42] if lapp is None else hx(lapp); t = np.linspace(-1, 1, 9); up = y + le * .06 * t ** 2 + .006 * (1 - t ** 2); ne = up - (.012 + oppen * .13) * (1 - np.abs(t) ** 2.4); P = [(w_ * a, b) for a, b in zip(t, up)] + [(w_ * a, b) for a, b in zip(t[::-1], ne[::-1])][1:-1]
        ut = [(w_ * 1.12 * a, b + .012) for a, b in zip(t, up)] + [(w_ * 1.12 * a, b - .017) for a, b in zip(t[::-1], ne[::-1])][1:-1]; s.mala(ut, [L_ * 1.05] * 9 + [L_ * .85] * 7, .006, L_)
        if oppen > .12:
            s.mala(P, ["5a1020"] * 9 + ["2a0814"] * 7, .010, "2a0814"); tu = [(w_ * .5 * a, float(np.interp(a * .5, t, ne)) + .006 + oppen * .035 * (1 - a * a)) for a in np.linspace(-1, 1, 7)] + [(w_ * .5 * a, float(np.interp(a * .5, t, ne)) + .004) for a in (.5, 0, -.5)]; s.mala(tu, "e0586a", .013, "f07a88", SLAT, 1)
            if tand: q = np.linspace(-.82, .82, 8); s.mala([(w_ * a, float(np.interp(a, t, up)) - .001) for a in q] + [(w_ * a, float(np.interp(a, t, up)) - .004 - .028 * min(1, oppen * 2) * (1 - a * a * .8)) for a in q[::-1]], "fff6e4", .014, None, LYS, 1)
        else: s.mala(P, "4a1420", .010, None, SLAT, 1)
        return s
    def ora(s, y, st=1., spets=0.):
        for k in (-1, 1): a = float(np.interp(y, s.sn[:, 0], s.sn[:, 2])); c = s.c; s.ms.append(tf(loft([(0, -.075, 0, .012, .022), (0, -.03, 0, .022, .042), (0, .03, 0, .026, .055), (0, .075 + spets, .01, .012, .022)], [c * .8, c * [.98, .74, .70], c * [1.0, .82, .78], c * 1.05], 7, SLAT), rz(-k * .40), (k * a * .98, y, .03), st))
        return s
    def klar(s): return cat(*s.ms)
def _hatt():
    a, b, c = hx("382878"), hx("7058c8"), hx("180f38"); br = lat([(.0, .0), (.26, .0), (.44, .010), (.56, .035), (.55, .055), (.42, .04), (.25, .045)], 20, lambda k, A: np.array([c, c, c * 1.3, a, b * 1.1, b * .8, a])[np.rint(k[:, 0] * 6).astype(int)][:, None] * np.ones(3), TYG, lambda r, y, A: (r * (1 + .10 * np.sin(A) ** 2 * (r > .4)), y + (r / .55) ** 2 * (.10 * np.cos(A) ** 2 - .10 * np.clip(-np.sin(A), 0, 1)))); kr = lat([(.265, .03), (.262, .12), (.245, .26), (.205, .36), (.12, .375), (0, .30)], 20, lambda k, A: np.array([a * .7, a, mx(a, b, .5), b, b * 1.1, a])[np.rint(k[:, 0] * 5).astype(int)][:, None] * np.ones(3), TYG, lambda r, y, A: (r * (1 - .22 * np.clip(-np.sin(A), 0, 1) * np.clip((y - .15) * 5, 0, 1)), y)); bd = lat([(.274, .04), (.278, .08), (.272, .125)], 20, lambda k, A: fm("a82234", "ff7a40", k), SLAT); return tf(cat(br, kr, bd), rx(.08))
HATT = _hatt(); HUD = "eca878"
def _agenthuvud(ogon=.55, bryn=-.25, mun=.0, blick=(0, 0), hatt=True, le=.0):
    H_ = Huvud([(-.02, -.09, .055, .05), (.03, -.075, .105, .105), (.10, -.045, .145, .155), (.19, -.02, .180, .185), (.29, .0, .195, .205), (.38, .01, .190, .205), (.47, .02, .170, .19), (.54, .03, .11, .13), (.57, .03, .03, .04)], HUD); lk = float(np.clip(.52 - ogon * .42, 0, .6)); st = 1 + .22 * max(0, ogon - 1)
    H_.mala([(-.11, .13), (-.05, .06), (.05, .06), (.11, .13), (.06, .16), (-.06, .16)], [hx(HUD) * [.62, .56, .66]] * 6, .002, hx(HUD) * [.70, .62, .70])
    for k in (-1, 1): H_.oga(k, .082, .315, .056 * st, .058 * st, "3aa888", lk, blick, bryn, "4a2418", 1.15, -.10)
    return cat(H_.nasa(.235, .21, .042, .32).mun_(.115, .085, mun, le).ora(.27).klar(), tf(HATT, t=(0, .445, .02)) if hatt else HAR)
HAR = cat(loft([(0, .30, .09, .155, .125), (0, .40, .06, .195, .18), (.0, .50, .03, .195, .205), (.02, .58, -.02, .165, .20), (.05, .64, -.06, .10, .14), (.07, .67, -.10, .03, .05)], ["3a1a18", "5a2c20", "7a3c28", "9a5434", "b86c40", "c87c48"], 12, BARR), tri([(-.10, .52, -.17), (.0, .60, -.20), (.14, .62, -.24), (.20, .54, -.22), (.06, .50, -.20)], ["7a3c28", "b86c40", "c87c48", "9a5434", "7a3c28"], BARR, .02))
def _kropp_agent():
    r_ = hx("d88c28"); sk = r_ * [.44, .34, .58]; L_ = r_ * [1.18, 1.22, 1.35]; bal = loft([(0, .40, .02, .37, .30), (0, .43, .02, .385, .31), (0, .62, .01, .315, .255), (0, .82, 0, .250, .205), (0, .95, -.01, .225, .185), (0, 1.10, -.02, .275, .205), (0, 1.26, -.02, .330, .215), (0, 1.40, .0, .345, .195), (0, 1.48, .02, .24, .15), (0, 1.54, .03, .12, .10)], [sk, sk * 1.25, mx(sk, r_, .55), r_ * .92, r_ * .80, r_, r_ * 1.08, L_, L_, r_], 16, TYG); fz = lambda x, y: -np.interp(y, (.40, .62, .82, .95, 1.10, 1.26, 1.40), (.28, .245, .205, .195, .225, .235, .195)) * math.sqrt(max(.1, 1 - (x / np.interp(y, (.4, .62, .95, 1.26, 1.4), (.37, .315, .225, .33, .345))) ** 2)) - .012; Y = lambda L, c, m=TYG, o=0.: tri([(x, y, fz(x, y) - o) for x, y in L], c, m)
    ms = [bal, loft([(0, .895, -.005, .243, .200), (0, .95, -.01, .240, .200), (0, 1.0, -.012, .252, .205)], ["221440", "4a3490", "3a2870"], 16, SLAT), Y([(-.045, .90), (.045, .90), (.045, 1.0), (-.045, 1.0)], ["a86018", "a86018", "ffe08a", "ffe08a"], SLAT, .016), Y([(-.006, .42), (.010, .42), (.010, .89), (-.006, .89)], sk * .8, TYG, .004)]
    for k in (-1, 1):
        ms += [Y([(0, 1.03), (k * .09, 1.10), (k * .20, 1.24), (k * .145, 1.29), (k * .22, 1.36), (k * .10, 1.45), (0, 1.12)][::k], [L_ * .9, r_, r_, L_, L_ * 1.1, L_ * 1.1, r_ * .7], TYG, .012), tri([(k * .03, 1.45, -.13), (k * .13, 1.40, -.16), (k * .30, 1.58, -.08), (k * .27, 1.70, .02), (k * .15, 1.64, .12), (k * .06, 1.52, .10)][::k], [r_ * .6, r_, L_ * 1.1, L_ * 1.15, r_ * .8, sk], TYG, .014)]
        for y, x in ((.72, .09), (1.08, .11)): ms.append(tf(klot(.022, "5a2a1c", SLAT, 7, 4), t=(k * x, y, fz(k * x, y) - .006)))
        ms.append(Y([(k * .12, .70), (k * .25, .74), (k * .25, .77), (k * .12, .73)][::k], [r_ * .6, r_ * .6, L_, L_], TYG, .010))
    ms += [Y([(-.05, 1.40), (.05, 1.40), (.05, 1.22), (0, 1.13), (-.05, 1.22)], ["ffffff", "ffffff", "c8c4e4", "c8c4e4", "c8c4e4"], SLAT, .006), Y([(-.024, 1.40), (.024, 1.40), (.036, 1.22), (0, 1.14), (-.036, 1.22)], ["ff5a4a", "ff5a4a", "b01c30", "8a1428", "b01c30"], SLAT, .018)]; return cat(*ms)
AGK, SKOA, HAND = _kropp_agent(), _sko("3a2430"), _hand(HUD); VASKA = tf(cat(lada(.10, .34, .52, "7a3820", .95, (0, -.42, 0), TRA, "3a1820"), lada(.11, .04, .53, "c07830", 1, (0, -.30, 0)), tf(lat([(.09, -.012), (.10, 0), (.09, .012)], 8, "3a1820"), rz(math.pi / 2) @ rx(0), (0, -.23, 0)), *[lada(.115, .06, .05, "ffd860", 1, (0, -.31, z)) for z in (-.15, .15)]))
def agent(gang=0., steg=0., bojd=0., vand=0., nick=0., armar=None, hatt=True, vaska=True, rockv=False, hopp=0., tryck=1., glas=None, **an):
    """CIA-mannen: lång och gänglig, vid rock, uppfälld krage, tunga ögonlock"""
    c = math.cos(gang); ms = []; lyft = abs(c) * .06 * steg; an = {**dict(ogon=.55, bryn=-.28, mun=0.), **an}
    for k, f in ((-1, 0), (1, math.pi)): q = math.sin(gang + f) * steg; kn = max(0, math.cos(gang + f)) * 1.3 * steg; ms.append(tf(_lem(rx(q * .80 + kn * .45), rx(-kn), .30, .30, .125, .085, .062, "30285a", tf(SKOA, rx(kn * .45 - q * .5))), None, (k * .125, .77, 0)))
    kp = AGK[0].copy(); ned = np.clip((.98 - kp[..., 1]) / .45, 0, 1)      # rocken följer med benet som går fram
    for k, f in ((-1, 0), (1, math.pi)): a_ = math.sin(gang + f) * steg * .80 + max(0, math.cos(gang + f)) * .58 * steg; fram = kp[..., 2] < 0 if a_ > 0 else kp[..., 2] > 0; kp[..., 2] -= math.sin(a_) * .46 * ned * fram * np.clip(.5 + k * kp[..., 0] / .22, 0, 1); kp[..., 1] += abs(math.sin(a_)) * .05 * ned * fram
    ov = [(kp, *AGK[1:])]
    for k, f in ((-1, math.pi), (1, 0)): q = math.sin(gang + f) * steg * .7; R1, R2 = (rx(q) @ rz(k * .12), rx(.35 + .35 * steg)) if armar is None else armar[(k + 1) // 2]; hd = HAND if k == 1 else tf(HAND, np.diag([-1., 1, 1])); ov.append(tf(_lem(R1, R2, .36, .34, .105, .080, .078, "e8e8fa" if rockv else "d08426", cat(hd, tf(VASKA, t=(0, -.03, 0))) if vaska and k == 1 else hd), None, (k * .335, 1.38, 0)))
    if rockv: k_ = ov[0][1]; w_ = (ov[0][4] == TYG)[:, None, None]; gr = k_ @ np.array([.30, .59, .11]); ov[0] = (ov[0][0], np.where(w_, gr[..., None] * np.array([1.62, 1.64, 1.90]), k_), *ov[0][2:])
    ov.append(tf(cat(ror((0, -.10, .02), (0, .10, .0), .075, hx(HUD) * [.72, .60, .66], SLAT, 9), _agenthuvud(hatt=hatt, **an)), ry(vand) @ rx(nick + bojd * .8), (0, 1.56, -.01))); hv = np.array([0, .75, 0]); o = cat(*ov); o = tf(tf(o, t=-hv), rx(-bojd), hv); m = cat(o, *ms); return (m[0] * [2 - tryck, tryck, 2 - tryck] + [0, .165 + lyft + hopp, 0], *m[1:])
def forskare(t=0., armar=None, ogon=1., bryn=-.2, mun=.4, le=1., blick=(0, 0)):
    """den schweiziska kemisten: kort och rund, vit rock, vilt hår, buskig mustasch"""
    v = hx("f0f0fc"); d = v * [.46, .46, .72]; ms = [loft([(0, .26, 0, .36, .33), (0, .30, 0, .375, .345), (0, .50, -.03, .42, .39), (0, .72, -.05, .43, .41), (0, .94, -.03, .37, .33), (0, 1.12, 0, .285, .225), (0, 1.22, .02, .15, .13)], [d * .8, d, mx(d, v, .5), v * .88, v * .96, v, v], 16, TYG)]; hd = _hand("f0b488")
    for k in (-1, 1): ms.append(tf(_lem(rx(0), rx(0), .15, .14, .10, .085, .07, "3a3460", _sko("5a3424")), None, (k * .17, .44, 0))); R1, R2 = (rx(.1) @ rz(k * .3), rx(.4)) if armar is None else armar[(k + 1) // 2]; ms.append(tf(_lem(R1, R2, .27, .25, .10, .078, .080, "e6e6f8", hd if k == 1 else tf(hd, np.diag([-1., 1, 1]))), None, (k * .30, 1.05, 0)))
    ms += [tri([(0, 1.12, -.235), (k * .12, 1.18, -.225), (k * .12, 1.06, -.225)][::k], ["8a1830", "ff5a6a", "ff5a6a"], SLAT, .014) for k in (-1, 1)] + [tf(klot(.024, "3a58c0", SLAT, 7, 4), t=(.05, y, z)) for y, z in ((.50, -.42), (.68, -.46), (.86, -.415))]; H_ = Huvud([(-.02, -.04, .08, .08), (.03, -.04, .16, .16), (.12, -.02, .215, .21), (.22, 0, .235, .225), (.32, .01, .220, .215), (.42, .02, .185, .185), (.50, .02, .11, .11), (.53, .02, .03, .03)], "f4b48a"); lk = float(np.clip(.42 - ogon * .40, 0, .6))
    for k in (-1, 1): H_.oga(k, .088, .285, .062, .070, "4a8ae0", lk, blick, bryn, "e8e4f8", 2.0)
    H_.nasa(.205, .10, .055, .05).mun_(.075, .10, mun, le).ora(.23, 1.2); vit = ["b0a8d0", "ffffff", "ffffff", "d8d0f0", "a89cc8"]; ms_ = [tf(tri([(0, .175, 0), (k * .09, .20, .012), (k * .20, .175, .06), (k * .25, .205, .10), (k * .19, .125, .06), (k * .08, .115, .01), (0, .130, 0)][::k], vit + ["a89cc8", "b0a8d0"], BARR, .022), t=(0, 0, -.262)) for k in (-1, 1)]; hr = [loft([(k * .20, .16, .07, .05, .10), (k * .27, .28, .06, .10, .14), (k * .31, .40, .05, .10, .12), (k * .37, .52, .04, .05, .06), (k * .42, .60, .03, 0, 0)], ["a89cc8", "d8d0f0", "ffffff", "ffffff", "ffffff"], 8, BARR) for k in (-1, 1)] + [loft([(0, .47, .03, .10, .10), (.01, .56, .02, .06, .06), (.05, .68, 0, 0, 0)], ["d8d0f0", "ffffff", "ffffff"], 8, BARR)]; ms.append(tf(cat(H_.klar(), *ms_, *hr), rx(.02 * math.sin(t * 9)), (0, 1.22, 0))); return tf(cat(*ms), t=(0, .0, 0))
def aventyrare(t=0., armar=None, ben=None, ogon=1., bryn=-.2, mun=.5, le=1., blick=(0, 0)):
    """resans ledare: äventyrare i khaki med tropikhjälm och halsduk"""
    k0 = hx("c4a05c"); d = k0 * [.46, .38, .56]; ms = [loft([(0, .56, 0, .27, .23), (0, .66, -.01, .32, .28), (0, .82, -.03, .345, .315), (0, 1.0, -.02, .32, .275), (0, 1.18, 0, .33, .225), (0, 1.30, .01, .29, .185), (0, 1.38, .02, .15, .12)], [d, d * 1.3, k0 * .84, k0 * .95, k0 * 1.08, k0 * 1.18, k0], 16, TYG), loft([(0, .70, -.015, .343, .300), (0, .775, -.025, .357, .320)], ["2c140e", "7a4024"], 16, SLAT), tri([(-.05, .69, -.325), (.05, .69, -.325), (.05, .785, -.355), (-.05, .785, -.355)], ["a86018", "a86018", "ffe08a", "ffe08a"], SLAT, .014), loft([(0, 1.29, .0, .20, .16), (0, 1.36, .0, .165, .14), (0, 1.43, .01, .11, .11)], ["8a1c2c", "e84a3a", "ff7a50"], 12, TYG)]; hd = _hand("f0a878")
    for k in (-1, 1): B1, B2 = (rx(0), rx(0)) if ben is None else ben[(k + 1) // 2]; ms.append(tf(_lem(B1, B2, .27, .27, .125, .088, .072, "a07c44", _sko("5a2c1c"), "6a3420"), None, (k * .15, .70, 0))); R1, R2 = (rx(.1) @ rz(k * .3), rx(.4)) if armar is None else armar[(k + 1) // 2]; ms.append(tf(_lem(R1, R2, .30, .28, .105, .078, .066, "ccaa66", hd if k == 1 else tf(hd, np.diag([-1., 1, 1])), "f0a878"), None, (k * .33, 1.21, 0))); ms.append(tri([(k * .08, 1.02, -.285), (k * .20, 1.02, -.245), (k * .20, 1.14, -.215), (k * .08, 1.14, -.245)][::k], [k0 * .8, k0 * .8, k0 * 1.2, k0 * 1.2], TYG, .012))
    H_ = Huvud([(-.02, -.06, .08, .07), (.03, -.05, .145, .14), (.12, -.03, .195, .19), (.22, 0, .215, .21), (.32, .01, .205, .205), (.42, .02, .18, .185), (.50, .02, .10, .11)], "f0a878"); lk = float(np.clip(.42 - ogon * .40, 0, .6)); st = 1 + .20 * max(0, ogon - 1)
    for k in (-1, 1): H_.oga(k, .086, .275, .060 * st, .070 * st, "8a5a2c", lk, blick, bryn, "7a4424", 1.5)
    H_.nasa(.20, .13, .050, .12).mun_(.075, .115, mun, le).ora(.23); mu = [tf(tri([(0, .165, 0), (k * .08, .18, .01), (k * .17, .15, .05), (k * .21, .175, .09), (k * .16, .115, .05), (k * .07, .118, .01), (0, .125, 0)][::k], ["8a4c24", "c87c3c", "c87c3c", "d88c48", "6a3418", "6a3418", "6a3418"], BARR, .018), t=(0, 0, -.245)) for k in (-1, 1)]; hj = cat(lat([(0, .0), (.23, .0), (.36, -.05), (.35, -.02), (.25, .02), (.22, .05)], 18, lambda q, A: np.array([d * .8, d, d * 1.4, k0 * 1.35, k0 * 1.15, k0])[np.rint(q[:, 0] * 5).astype(int)][:, None] * np.ones(3), TYG), lat([(.238, .02), (.236, .12), (.19, .22), (.10, .275), (0, .29)], 18, lambda q, A: fm(k0 * .95, k0 * 1.38, q), TYG), lat([(.246, .025), (.246, .075)], 18, lambda q, A: fm("5a1c1c", "a83a2c", q), SLAT)); ms.append(tf(cat(H_.klar(), *mu, tf(hj, rx(.05), (0, .40, .02))), rx(.03 * math.sin(t * 8)), (0, 1.40, 0))); return cat(*ms)
def _pilot():
    H_ = Huvud([(-.02, -.05, .07, .06), (.04, -.04, .13, .13), (.14, -.01, .175, .175), (.26, 0, .18, .185), (.36, .01, .15, .16), (.44, .02, .05, .05)], "e8a070")
    for k in (-1, 1): H_.oga(k, .072, .215, .050, .056, "4a9ad8", 0., (0, 0), -.3, "4a2418", 1.4)
    H_.nasa(.155, .11, .04, .1).mun_(.055, .09, .7, .2); return cat(loft([(0, -.35, 0, .26, .18), (0, 0, 0, .29, .19), (0, .10, 0, .12, .10)], ["2c1812", "8a4c2c", "a86038"], 12, TYG), tf(cat(H_.klar(), lat([(.19, .20), (.205, .30), (.17, .42), (.08, .49), (0, .50)], 14, lambda k, A: fm("4a2014", "b86a3c", k), TYG, lambda r, y, A: (r, y + .08 * np.clip(-np.sin(A), 0, 1) * (y < .25)))), None, (0, .12, 0)), tri([(-.10, .06, .12), (.10, .06, .12), (.16, .02, .55), (.05, .10, 1.0), (-.08, 0, .95), (-.12, .06, .5)], ["ff5a4a", "ff5a4a", "c82a34", "ff7a5a", "c82a34", "8a1828"], SLAT, .02))
PILOT = tf(_pilot(), ry(math.pi))
def plan_(prop=0., radd=0.):
    v, r_, g, d = hx("f4e4c0"), hx("d83424"), hx("f0b030"), hx("3a1c34"); se = [(3.3, .10, .60, .62), (3.1, .13, .73, .72), (2.4, .17, .84, .82), (1.2, .20, .87, .86), (0, .19, .82, .84), (-1.4, .24, .62, .68), (-2.8, .38, .36, .44), (-4.0, .52, .17, .24), (-4.6, .60, .07, .12)]; n = 18; an = np.linspace(0, 2 * math.pi, n + 1); P = np.array([[(a * math.cos(t), y + b * math.sin(t), z) for t in an] for z, y, a, b in se]); C = np.zeros(P.shape)
    for i in range(len(se)):
        for j in range(n + 1): u = math.sin(an[j]); lj = np.interp(u, (-1, -.3, .5, 1), (.38, .62, 1.0, 1.15)); C[i, j] = (r_ if u > .12 or i < 2 else v) * lj * np.interp(u, (-1, 0), (.8, 1)) * (np.array([.85, .85, 1.2]) if u < -.3 else 1)
    ms = [yta(P, C, SLAT, None, True), tf(lat([(0, 0), (.56, 0), (.63, .08), (.63, .24), (.40, .34), (0, .30)], 16, lambda k, A: fm(g * .5, g * 1.15, k) * (1 + .15 * np.sin(A))[..., None], SLAT), rx(math.pi / 2), (0, .10, 3.2)), tf(lat([(.15, 0), (.17, .2), (.10, .4), (0, .5)], 9, lambda k, A: fm(r_, g, k), SLAT), rx(math.pi / 2), (0, .10, 3.5))]
    def vinge(b, dj, tj, y, z, pil=0.):
        x_ = np.array([-1, -.985, -.94, -.7, -.36, 0, .36, .7, .94, .985, 1]); pr = [(.5, 0), (.36, .42), (.05, .60), (-.3, .28), (-.5, .03), (-.1, -.34), (.3, -.34), (.5, 0)]; W_ = np.array([[(x * b / 2, y + abs(x) * .28 + tj * q[1] * math.sqrt(max(.02, 1 - abs(x) ** 14)), z + dj * q[0] * math.sqrt(max(.08, 1 - abs(x) ** 9)) * (1 - .18 * abs(x)) - pil * abs(x)) for q in pr] for x in x_]); K = np.zeros(W_.shape)
        for i, x in enumerate(x_):
            for j, q in enumerate(pr): K[i, j] = (r_ if abs(x) > .62 else v) * (1.12 if q[1] > .2 else (np.array([.42, .40, .58])) if q[1] < -.2 else .85)
        return yta(W_, K, SLAT, None, True)
    ms += [vinge(9.6, 2.0, .26, 1.62, .9), vinge(3.6, 1.05, .16, .56, -4.0, .1)]; f_ = tri([(-3.1, .56, 0), (-3.9, 1.35, 0), (-4.35, 1.85, 0), (-4.8, 1.85, 0), (-4.85, 1.2, 0), (-4.7, .5, 0)], [v, r_, r_ * 1.15, r_ * 1.15, r_ * .8, r_ * .5], SLAT, .06); ms.append(tf(f_, np.array([[0, 0, 1.], [0, 1, 0], [1, 0, 0]])))
    for k in (-1, 1): ms += [ror((k * .72, .5, 1.3), (k * 2.7, 1.68, 1.1), .05, g * .9, SLAT, 6), ror((k * .60, .85, .7), (k * .62, 1.62, .9), .05, d * 2, SLAT, 6), ror((k * .5, -.45, 1.4), (k * 1.05, -1.05, 1.5), .10, r_ * .8, SLAT, 7, .06), tf(lat([(.10, -.14), (.34, -.16), (.44, -.08), (.46, 0), (.44, .08), (.34, .16), (.10, .14)], 14, lambda q, A: fm("140c1c", "4a3a52", 1 - np.abs(q - .5) * 2), SLAT), rz(math.pi / 2), (k * 1.12, -1.08, 1.5)), tf(lat([(0, .20), (.12, .19), (.17, .10)], 9, lambda q, A: fm(g * 1.1, g * .6, q), SLAT), rz(-k * math.pi / 2), (k * 1.12, -1.08, 1.5))]
    ms += [tf(lada(.20, 2.7, .06, "5a2c18", .75, bot="f0b030"), rz(prop + a), (0, .10, 3.75)) for a in (0, math.pi / 2)] + [tf(PILOT, rz(radd * .2), (0, 1.02, -.2), 1.25), loft([(0, .84, -.1, .42, .62), (0, .93, -.1, .47, .69), (0, .92, -.1, .38, .58)], ["3a1810", "b86a3c", "2a1010"], 14, SLAT), tri([(-.40, .92, .58), (.40, .92, .58), (.34, 1.22, .48), (.20, 1.38, .42), (-.20, 1.38, .42), (-.34, 1.22, .48)], ["4a90c8", "4a90c8", "9ad8f8", "e8faff", "e8faff", "9ad8f8"], LYS, .01)]; return tf(cat(*ms), t=(0, -.12, 0))
