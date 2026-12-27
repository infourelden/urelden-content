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
def _texturer():
    T = np.ones((17, TS, TS, 3), np.float32); g = lambda a: a[..., None]
    b = np.ones((TS, TS, 3), np.float32) * g(.86 + .26 * _tn(4, 1)); _drag(b, 520, 26, -math.pi / 2, .35, [(.70, .84, .78), (.80, .92, .80), (1.16, 1.14, .86), (1.26, 1.20, .80), (1.02, 1.08, .92)], 3, 2); T[1] = _mj(b, .9)
    b = np.ones((TS, TS, 3), np.float32) * g(.78 + .40 * _tn(3, 3)); _drag(b, 170, 74, .06, .16, [(.66, .60, .74), (.82, .76, .86), (1.16, 1.10, 1.0), (1.26, 1.18, 1.04)], 7, 4, .18); _drag(b, 40, 40, 1.4, .5, [(.60, .52, .68)], 2, 5, .8); b = 1 + (b - b.mean()) * .72; T[2] = T[15] = _mj(b, 1.6)
    # kullersten: sömlösa celler med avrundad kant och en ljus överkant
    R = np.random.default_rng(6); n = 4; P = np.array([[(i + .5 + R.uniform(-.24, .24)) / n, (j + .5 + R.uniform(-.24, .24)) / n] for i in range(n) for j in range(n)]); x, y = np.meshgrid(np.arange(TS) / TS, np.arange(TS) / TS); dx = np.abs(x[..., None] - P[:, 0]); dy = np.abs(y[..., None] - P[:, 1]); D = np.hypot(np.minimum(dx, 1 - dx), np.minimum(dy, 1 - dy)); o = np.argsort(D, -1); d1, d2 = np.take_along_axis(D, o, -1)[..., :2].transpose(2, 0, 1); k_ = nss(.008, .040, d2 - d1); to = R.uniform(.86, 1.14, len(P))[o[..., 0]]; gy = np.gradient(_mj(k_.astype(np.float32), 4), axis=0) * 9; b = (k_ * to * (.94 + .12 * _tn(6, 7)) + gy * .8) * 1.0 + (1 - k_) * .52; T[3] = np.stack([b, b * (.94 + .06 * k_), b * (1.1 - .10 * k_)], -1)
    # svamphatt: spiraler och prickar, vårt eget mönster (u=runt, v=upp)
    b = np.ones((TS, TS, 3), np.float32) * g(.94 + .10 * _tn(6, 8))
    for q in range(4): cv2.line(b, (q * 64 + 32, 0), (q * 64 + 32, TS), (.84, .78, .86), 12, cv2.LINE_AA)
    lj_ = (1.45, 1.38, 1.15)
    for q in range(4):
        cx_ = q * 64 + 32
        for X in (cx_ - TS, cx_, cx_ + TS): p = [(int((X + (2 + 2.0 * a) * math.cos(a * 1.15 + q)) * 8), int((70 + (3 + 4.1 * a) * math.sin(a * 1.15 + q)) * 8)) for a in np.linspace(0, 8.2, 46)]; cv2.polylines(b, [np.array(p)], False, lj_, 7, cv2.LINE_AA, 3)
        for X, Y, r in ((cx_ + 32, 128, 9), (cx_, 158, 7), (cx_ + 32, 190, 6), (cx_ + 30, 30, 6)):
            for W_ in (0, -TS): cv2.ellipse(b, (X + W_, Y), (r, int(r * 1.9)), 0, 0, 360, lj_, -1, cv2.LINE_AA)
    T[4] = _mj(b, 1.0)
    b = np.ones((TS, TS, 3), np.float32) * g(.86 + .22 * _tn(4, 9)); _drag(b, 130, 90, math.pi / 2, .05, [(.74, .66, .66), (.88, .82, .78), (1.16, 1.12, 1.0)], 5, 10, .1); T[5] = _mj(b, 1.1)
    b = np.ones((TS, TS, 3), np.float32) * g(.92 + .14 * _tn(5, 11)); _drag(b, 90, 46, 1.2, .5, [(.86, .84, .92), (1.08, 1.06, 1.0)], 5, 12); T[6] = _mj(b, 2.2)
    b = np.ones((TS, TS, 3), np.float32) * g(.84 + .20 * _tn(3, 13)); w_ = _tn(5, 14, 2), _tn(5, 15, 2); r_ = np.maximum(nss(.93, 1., 1 - np.abs(2 * w_[0] - 1)), .7 * nss(.94, 1., 1 - np.abs(2 * w_[1] - 1))); T[7] = b + g(r_) * np.array([.55, .55, .40])
    b = np.ones((TS, TS, 3), np.float32) * g(.80 + .30 * _tn(4, 16)); _drag(b, 330, 40, math.pi / 2, .22, [(.68, .76, .80), (.84, .90, .88), (1.16, 1.16, .96), (1.28, 1.24, .92)], 4, 17); T[8] = _mj(b, .9)
    b = np.ones((TS, TS, 3), np.float32) * .92; _drag(b, 480, 60, math.pi / 2, .10, [(.68, .60, .56), (.86, .80, .70), (1.12, 1.08, .96), (1.24, 1.18, 1.0)], 3, 18, .1); T[9] = _mj(b, .7)
    q = np.arange(TS); T[10] = np.repeat((.80 + .24 * np.cos(q / TS * 2 * math.pi * 16))[None, :, None], TS, 0) * np.ones(3)
    b = np.ones((TS, TS, 3), np.float32) * .55; R = np.random.default_rng(19)
    for j in range(4):
        for i in range(-1, 4): c = R.uniform(.88, 1.12); x0 = i * 85 + (42 if j % 2 else 0); cv2.rectangle(b, (x0 + 4, j * 64 + 4), (x0 + 81, j * 64 + 60), (c, c * .98, c * 1.02), -1, cv2.LINE_AA); cv2.line(b, (x0 + 7, j * 64 + 7), (x0 + 78, j * 64 + 7), (c * 1.18,) * 3, 5, cv2.LINE_AA); cv2.line(b, (x0 + 7, j * 64 + 57), (x0 + 78, j * 64 + 57), (c * .80,) * 3, 5, cv2.LINE_AA)
    T[12] = cv2.GaussianBlur(b, (0, 0), 1.8) * g(.92 + .16 * _tn(5, 20)); return np.ascontiguousarray(T, np.float32)
TEX = _texturer(); TSK = np.ones((17, 2), np.float32); TSK[1] = .62, .62; TSK[2] = .16, .16; TSK[15] = .06, .06; TSK[3] = .46, .46; TSK[4] = 3 / 6.2832, 1.; TSK[5] = .8, .5; TSK[6] = .9, .9; TSK[7] = .11, .11; TSK[8] = .9, .8; TSK[9] = .9, .9; TSK[10] = 2 / 6.2832, 1; TSK[12] = .33, .33
# --- modeller: (hörn, färg, normal, textur, material). Kantiga med flit: få hörn, tydlig siluett, färgen ligger i hörnen.
SLAT, GRAS, STEN, KULLER, HATTM, TRA, TYG, VATTEN, BARR, HALM, SKIVOR, VIRVEL, TEGEL, BLANK, LYS, BERGM, STRA = range(17); TSK[13] = 0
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
    p = np.array(pts, float); c = np.array([hx(q) for q in cols]) if isinstance(cols, (list, tuple)) else np.tile(hx(cols), (len(p), 1)); n = len(p); T_ = [(0, i, i + 1) for i in range(1, n - 1)]; v = p[T_]; q = c[T_]; no = np.cross(v[:, 1] - v[:, 0], v[:, 2] - v[:, 0]); no /= np.linalg.norm(no, axis=1, keepdims=True) + 1e-12; no = np.repeat(no[:, None], 3, 1); m = (v, q, no, v * 1., np.full(len(v), mat, np.int32))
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
def himmel(farger, moln=(), stjarnor=0, seed=1, manar=(), n=520):
    """Himlen är en sfär av trianglar där färgen målas i hörnen (så som de gjordes på nittiotalet). Molnen får egna hörn längs
    kanten, så att trianglarna följer formen. farger nerifrån och upp, moln = [(vinkel, höjd, bredd, höjd, ljus, skugga, frö)]"""
    from scipy.spatial import Delaunay
    R = np.random.default_rng(seed); F_ = np.array([hx(c) for c in farger]); K = np.linspace(0, 1, len(F_))
    jit = lambda a, e: np.sin(a * 37.1 + e * 91.7) * np.cos(a * 53.3 - e * 71.9)
    def bas(a, e): b = .5 + .5 * np.sin(a * 2 + 1.3 * np.sin(a + seed) + e * 3.0); c = .5 + .5 * np.sin(a * 5 + seed * 2 + 4 * np.sin(e * 4 + a)); q = np.clip((e + .12) / 1.55 + .11 * (b - .5) + .05 * (c - .5), 0, 1); return np.stack([np.interp(q, K, F_[:, j]) for j in range(3)], -1) * (.93 + .13 * c + .085 * jit(a, e))[..., None]
    a_, e_ = R.uniform(-math.pi, math.pi, n), np.arcsin(np.clip(R.uniform(-.16, 1, n), -1, 1)); pts = [np.stack([a_, e_], 1)]; col = [bas(a_, e_)]; hal = []
    for az, el, bw, bh, lj, sk, fr in moln:
        r = np.random.default_rng(fr); m = 40; t = np.linspace(0, 2 * math.pi, m, endpoint=False); pu = 1 + .20 * np.abs(np.sin(t * 2.5 + fr)) + .10 * np.sin(t * 5 + fr * 2); plan = np.where(np.sin(t) < 0, .38, 1.); kx, ky = np.cos(t) * pu, np.sin(t) * pu * plan; hal.append((az, el, bw, bh))
        for sc, blend in ((1.42, None), (1.16, None), (1.0, .0), (.72, .35), (.38, .6), (.0, .5)):
            X, Y = az + bw * kx * sc, el + bh * ky * sc
            if sc == 0: X, Y = X[:1], Y[:1]
            if blend is None: C = bas(X, Y)
            else: q = np.clip((Y - el) / bh * .55 + .42 + .25 * np.sin((X - az) / bw * 5 + fr), 0, 1); C = fm(sk, lj, q) * (1.05 if blend == 0 else .98)
            pts.append(np.stack([X, Y], 1)); col.append(np.asarray(C))
    A = np.concatenate(pts); C = np.concatenate(col)
    if hal:      # ta bort slumphörn som ligger inne i molnen
        inne = np.zeros(len(A), bool)
        for az, el, bw, bh in hal: d = (A[:, 0] - az + math.pi) % (2 * math.pi) - math.pi; inne[:n] |= (d[:n] / (bw * 1.75)) ** 2 + ((A[:n, 1] - el) / (bh * 1.75)) ** 2 < 1
        A, C = A[~inne], C[~inne]
    A[:, 0] = (A[:, 0] + math.pi) % (2 * math.pi) - math.pi; W_ = np.concatenate([A - [2 * math.pi, 0], A, A + [2 * math.pi, 0]]); CC = np.concatenate([C] * 3); ok = np.abs(W_[:, 0]) < math.pi + .9; W_, CC = W_[ok], CC[ok]; T_ = Delaunay(W_ * [1., 1.35]).simplices; c = W_[T_].mean(1); T_ = T_[(c[:, 0] >= -math.pi) & (c[:, 0] < math.pi)]
    sf = lambda q, r: np.stack([np.cos(q[..., 1]) * np.sin(q[..., 0]), np.sin(q[..., 1]), np.cos(q[..., 1]) * np.cos(q[..., 0])], -1) * r; v = sf(W_, 420.)[T_]; k = CC[T_]; topp = R.uniform(0, 6.28, 14); ta = np.linspace(-math.pi, math.pi, 25); ring = sf(np.stack([ta, np.full(25, 1.30)], 1), 419.); cr = bas(ta, np.full(25, 1.30)); v2 = np.stack([ring[:-1], ring[1:], np.tile([0, 419., 0], (24, 1))], 1); k2 = np.stack([cr[:-1], cr[1:], np.tile(F_[-1], (24, 1))], 1); bo = sf(np.stack([ta, np.full(25, -.10)], 1), 421.); v3 = np.stack([bo[:-1], bo[1:], np.tile([0, -300., 0], (24, 1))], 1); k3 = np.tile(F_[0], (24, 3, 1)); ms = [(v, k), (v2, k2), (v3, k3)]
    for _ in range(stjarnor): p = sf(np.array([R.uniform(-math.pi, math.pi), R.uniform(.22, 1.35)]), 410.); q = R.uniform(.9, 2.6); x = np.cross(p, [0, 1, 0]); x = x / np.linalg.norm(x); y = np.cross(x, p); y = y / np.linalg.norm(y); f = hx("fff6d8"); m = f * .45; ms.append((np.array([[p + d * q, p + e * q * .28, p + g * q * .28] for d, e, g in ((x, x + y, x - y), (y, y - x, y + x), (-x, -x - y, y - x), (-y, x - y, -x - y))] + [[p + (x + y) * q * .28, p + (y - x) * q * .28, p - (x + y) * q * .28], [p + (x + y) * q * .28, p - (x + y) * q * .28, p + (x - y) * q * .28]]), np.array([[m, f, f]] * 4 + [[f, f, f]] * 2)))
    for az, el, r, c1, c2 in manar:
        p = sf(np.array([az, el]), 405.); x = np.cross(p, [0, 1, 0]); x = x / np.linalg.norm(x); y = np.cross(x, p); y = y / np.linalg.norm(y) * (1 if np.cross(x, p)[1] > 0 else -1); t = np.linspace(0, 2 * math.pi, 15); Q = p + r * (np.cos(t)[:, None] * x + np.sin(t)[:, None] * y); cc = fm(c2, c1, .5 + .5 * np.sin(t + .6)); ms.append((np.stack([np.tile(p, (14, 1)), Q[:-1], Q[1:]], 1), np.stack([np.tile(mx(hx(c1), hx(c2), .3), (14, 1)), cc[:-1], cc[1:]], 1)))
    v = np.concatenate([m[0] for m in ms]); return v, np.concatenate([m[1] for m in ms]), v * 0 + [0, 1, 0], v * 0, np.full(len(v), LYS, np.int32)
class Bild:
    def __init__(s, pos, mal, roll=0., f=1.5, dimma=("ff9a6a", .004, 20), ljus=((.4, .6, -.5), "ffe2b0", "8f86c8"), fokus=None, radie=16., t=0.):
        pos, mal = np.array(pos, float), np.array(mal, float); fw = mal - pos; fw /= np.linalg.norm(fw); r = np.cross([0, 1, 0], fw); r /= np.linalg.norm(r); u = np.cross(fw, r); c, q = math.cos(roll), math.sin(roll); r, u = r * c + u * q, u * c - r * q
        s.pos, s.r, s.u, s.fw, s.f, s.t = pos, r, u, fw, f, t; s.cam = np.concatenate([pos, r, u, fw, [f]]).astype(np.float32); s.g = np.array([*hx(dimma[0]), dimma[1], dimma[2]], np.float32); l = np.array(ljus[0], float); l /= np.linalg.norm(l); s.l = np.array([*l, *(hx(ljus[1]) * .92), *(hx(ljus[2]) * .80)], np.float32); a = np.cross([0, 1, .01], l); a /= np.linalg.norm(a); b = np.cross(l, a); s.lm = np.array([*a, *b, *l, *(mal if fokus is None else fokus), radie, .05 + radie * .0022], np.float32); s.M, s.A = [], []
    def rita(s, m, skugga=True): s.M.append((m, skugga)); return s
    def himmel(s, m, vrid=0.): s.M.insert(0, (tf(m, ry(vrid), s.pos), False)); return s
    def glod(s, p, r, col, styrka=1., kant=16):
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
        zb = np.zeros((h, w), np.float32); ib = np.full((h, w), -1, np.int32); sm = np.full((SM, SM), -1e9, np.float32); fb = np.zeros((h, w, 3), np.float32); _L.ny(); k32 = lambda a: np.ascontiguousarray(a, np.float32)
        for m, sk in s.M:
            v = k32(m[0]); a = [k32(m[i]) for i in (1, 2, 3)]; mt = np.ascontiguousarray(m[4], np.int32); _L.geo(_p(v), _p(a[0]), _p(a[1]), _p(a[2]), _p(mt), len(v), _p(s.cam), w, h, _p(zb), _p(ib), _p(s.l), _f(.55))
            if sk: _L.skugga(_p(v), len(v), _p(s.lm), _p(sm), SM)
        _L.rendera(_p(fb), w, h, _p(s.cam), _p(s.g), _p(s.l), _p(zb), _p(ib), _p(sm), SM, _p(s.lm), _p(TEX), TS, _p(TSK), _f(s.t))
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

# --- figurer: egen stil. Överdrivna proportioner, få ytor, tydlig siluett, målade skuggor i hörnen, vita handskar och stora skor.
def _lem(R1, R2, l1, l2, r1, r2, r3, col, slut):
    """arm eller ben i två delar. slut = det som sitter ytterst (hand eller sko)"""
    c = hx(col); R1, R2 = np.asarray(R1), np.asarray(R2); a = loft([(0, -l1, 0, r2, r2), (0, -l1 * .5, 0, (r1 + r2) / 2 * 1.06, (r1 + r2) / 2 * 1.06), (0, .03, 0, r1, r1), (0, .10, 0, r1 * .5, r1 * .5)], [c * .72, c * .90, c * 1.08, c * 1.12], 6); b = loft([(0, -l2, 0, r3, r3), (0, -l2 * .4, 0, (r2 + r3) / 2, (r2 + r3) / 2), (0, .02, 0, r2 * 1.02, r2 * 1.02), (0, .07, 0, r2 * .5, r2 * .5)], [c * .66, c * .84, c, c], 6); return cat(a, tf(cat(b, tf(slut, t=(0, -l2, 0))), R2, R1 * 0 @ np.zeros(3) + np.array([0, -l1, 0]))) if False else tf(cat(a, tf(cat(b, tf(slut, t=(0, -l2, 0))), R2, (0, -l1, 0))), R1)
def _hand(col="fff6e6", s=1., knyt=.0):
    c = hx(col); d = c * [.78, .74, .90]; ms = [lada(.17, .17, .10, c, .85, (0, -.08, 0), SLAT, d)] + [tf(lada(.048, .15, .06, c, 1.1, (0, -.075, 0), SLAT, d), rx(knyt) @ rz(x * 1.1), (x, -.15, 0)) for x in (-.058, 0, .058)] + [tf(lada(.05, .13, .06, c, 1.1, (0, -.06, 0), SLAT, d), rz(.95), (.07, -.06, -.02)), loft([(0, -.02, 0, .09, .075), (0, .03, 0, .10, .085), (0, .05, 0, .07, .06)], [d, c, c], 6, SLAT)]; return tf(cat(*ms), None, (0, 0, 0), s)
def _sko(col, s=1.): c = hx(col); return tf(cat(loft([(0, -.13, -.13, .13, .27), (0, -.07, -.14, .135, .27), (0, .0, -.05, .10, .16), (0, .06, .01, .075, .08)], [c * .5, c * .8, c * 1.35, c], 8, SLAT), loft([(0, -.16, -.13, .14, .285), (0, -.12, -.13, .14, .285)], ["2a1c2c", "4a3440"], 8, SLAT)), None, (0, 0, 0), s)
def _ansikte(hud, form, nasa, kind="ff9a7a", mun=0., ogon=1., blick=(0, 0), bryn=0., glas=None, brynfarg="3a2030", mustasch=None):
    """huvud riktat mot -z. form = (hakbredd, kindbredd, pannbredd, höjd), nasa = (längd, bredd, hängning)"""
    c = hx(hud); hb, kb, pb, hj = form; d = c * [.70, .56, .62]; ms = [loft([(0, 0, -.02, hb * .55, hb * .5), (0, hj * .10, -.04, hb, hb * .92), (0, hj * .34, -.01, kb, kb * .95), (0, hj * .60, 0, (kb + pb) / 2, kb * .92), (0, hj * .84, .01, pb, pb * .95), (0, hj, .02, pb * .55, pb * .55)], [d, mx(d, c, .5), c, c * 1.05, c * 1.08, c], 10, SLAT, .92)]
    L_, B_, G_ = nasa; y = hj * .50; z = -kb * .86; n0, n1 = c * [1.06, .80, .74], c * [.92, .52, .50]; ms.append(cat(tri([(-B_ * .45, y + .13, z + .05), (0, y + .10, z - L_ * .35), (0, y - G_, z - L_), (-B_, y - .05, z - L_ * .30)], [c, n0, n0, n0]), tri([(B_ * .45, y + .13, z + .05), (0, y + .10, z - L_ * .35), (0, y - G_, z - L_), (B_, y - .05, z - L_ * .30)], [c, n0, n0, n0 * .9]), tri([(-B_, y - .05, z - L_ * .30), (0, y - G_, z - L_), (B_, y - .05, z - L_ * .30), (0, y - .09, z + .02)], [n1, n0, n1, n1]), tri([(-B_ * .45, y + .13, z + .05), (0, y + .10, z - L_ * .35), (B_ * .45, y + .13, z + .05), (0, y + .17, z + .06)], [c] * 4)))
    for k in (-1, 1):
        ms.append(tf(loft([(0, -.07, 0, .025, .045), (0, 0, 0, .05, .075), (0, .08, 0, .03, .05)], [d, c * [1.02, .84, .80], c], 6, SLAT), rz(-k * .35), (k * kb * 1.02, hj * .48, .05)))
        ms.append(tri([(k * kb * .78, hj * .36, -kb * .62), (k * kb * .45, hj * .30, -kb * .90), (k * kb * .52, hj * .40, -kb * .88)], [mx(c, hx(kind), .7)] * 3))
        if ogon > .05:
            ex, ey, ez = k * kb * .42, hj * .62, -kb * .93; rw, rh = kb * .30, kb * .36 * ogon; an = np.linspace(0, 2 * math.pi, 9)[:-1]; ms.append(tf(tri([(rw * math.cos(a), rh * math.sin(a), 0) for a in an], [hx("ffffff") if math.sin(a) > -.3 else hx("d8d4f0") for a in an], LYS), ry(k * -.18), (ex, ey, ez - .035))); px, py = blick; ms.append(tf(tri([(rw * .42 * math.cos(a), rh * .50 * math.sin(a), 0) for a in an], "1c1230", LYS), ry(k * -.18), (ex + px * rw * .5, ey + py * rh * .4, ez - .055))); ms.append(tf(tri([(-.02, .02, 0), (.02, .02, 0), (.02, .055, 0), (-.02, .055, 0)], "ffffff", LYS), None, (ex + px * rw * .5 + .015, ey + py * rh * .4 + .01, ez - .065)))
        ms.append(tf(tri([(-.11, -.02, 0), (.11, -.03, 0), (.10, .035, 0), (-.09, .045, 0)], brynfarg, SLAT, .03), rz(-k * bryn), (k * kb * .43, hj * (.80 + .06 * max(0, ogon - 1)) + abs(bryn) * .02, -kb * .98)))
        if glas is not None:
            gy = hj * .60 + glas; gs = 1 if glas > -.03 else .66; ms.append(tf(cat(tri([(-.125, .062, 0), (.125, .075, 0), (.105, -.065, 0), (.02, -.095, 0), (-.085, -.070, 0)][:: k], ["4a3f7a", "3a3060", "0e0a1c", "0e0a1c", "0e0a1c"], LYS, .016), tri([(-.085, .045, -.03), (-.035, .05, -.03), (-.075, -.045, -.03), (-.095, -.03, -.03)], ["b8a8ff", "9a88e8", "3a3060", "4a3f7a"], LYS)), ry(k * -.24), (k * kb * (.46 if gs == 1 else .36), gy, -kb * (1.05 if gs == 1 else 1.22)), gs)); ms.append(ror((k * kb * .86, gy + .04, -kb * .84), (k * kb * 1.02, hj * .56, .05), .012, "1c1230", SLAT, 4))
    if glas is not None: ms.append(lada(.08, .025, .03, "1c1230", 1, (0, hj * .60 + glas + .03, -kb * 1.10)))
    my = hj * .20; o = abs(mun) * .10; mz = -(hb + (kb - hb) * .42) * .93 - .055
    if mun > .25: ms.append(tri([(-.10, my + .02, 0), (.10, my + .02, 0), (.085, my - o, 0), (0, my - o * 1.35, 0), (-.085, my - o, 0)], ["6a1c30", "6a1c30", "3a0c20", "e85a6a", "3a0c20"], LYS)); ms.append(tri([(-.085, my + .02, -.006), (.085, my + .02, -.006), (.075, my - .012, -.006), (-.075, my - .012, -.006)], "ffffff", LYS)); ms[-2:] = [tf(m, t=(0, 0, mz)) for m in ms[-2:]]
    else: ms.append(tf(tri([(-.10, .012 + mun * .05, 0), (.09, .022 - mun * .02, 0), (.10, .0 - mun * .02, 0), (0, -.016, 0), (-.105, -.012 + mun * .05, 0)], "7a2c34", LYS), None, (0, my, mz)))
    if mustasch: ms.append(tf(cat(*[tri([(0, .03, 0), (k * .11, .05, .02), (k * .24, -.02 + .05, .07), (k * .13, -.05, .02), (0, -.035, 0)], [hx(mustasch), hx(mustasch), hx(mustasch) * 1.1, hx(mustasch) * .7, hx(mustasch) * .7], SLAT, .02) for k in (-1, 1)]), None, (0, hj * .31, mz - .015)))
    return cat(*ms)
def _kropp_agent(sv=0.):
    r = hx("e0a03c"); m = r * [.62, .50, .62]; L_ = r * [1.16, 1.18, 1.20]; bal = loft([(sv * .5, .40, .02, .50, .40), (sv * .3, .60, 0, .42, .34), (0, .90, -.02, .33, .27), (0, 1.12, -.05, .47, .33), (0, 1.36, -.02, .57, .33), (0, 1.50, .03, .40, .25), (0, 1.58, .04, .20, .16)], [m * .8, m, r * .92, r, L_, L_, r], 10, TYG); ms = [bal, loft([(0, .86, -.02, .355, .29), (0, .95, -.03, .365, .30)], ["3a2468", "5a3c98"], 10, SLAT), tri([(-.07, .85, -.335), (.07, .85, -.335), (.07, .97, -.335), (-.07, .97, -.335)], ["c87820", "c87820", "ffe27a", "ffe27a"], SLAT, .02)]
    ms.append(tri([(sv * .5, .40, -.41), (0, .88, -.33), (.015, .88, -.33), (sv * .5 + .05, .40, -.41)], m * .6))
    for k in (-1, 1):
        ms.append(tri([(0, 1.02, -.385), (k * .10, 1.10, -.40), (k * .30, 1.30, -.385), (k * .22, 1.36, -.40), (k * .30, 1.46, -.30), (k * .10, 1.54, -.22)][::k], [L_, r, r, L_, L_, L_], TYG, .018)); ms.append(tri([(k * .06, 1.50, -.18), (k * .22, 1.44, -.20), (k * .46, 1.72, -.05), (k * .36, 1.80, .10), (k * .16, 1.66, .14)][::k], [r * .8, r, L_ * 1.05, L_, r * .7], TYG, .02))
        for y, x in ((.74, .13), (1.10, .16)): ms.append(tf(klot(.034, "7a3a2a", SLAT, 5, 3), t=(k * x, y, -.345 - .05 * (y > 1))))
        ms.append(tf(lada(.17, .05, .03, r * 1.05, 1, mat=TYG), rz(k * -.25) @ rx(-.2), (k * .27, .70, -.31))); ms.append(tf(loft([(0, -.03, 0, .16, .13), (0, .06, 0, .13, .11), (0, .10, 0, .06, .05)], [r, L_, L_], 6, TYG), rz(k * -.25), (k * .52, 1.42, 0)))
    ms += [tri([(-.05, 1.44, -.33), (.05, 1.44, -.33), (.075, 1.16, -.40), (0, 1.07, -.405), (-.075, 1.16, -.40)], ["ff6a5a", "ff6a5a", "d82a3a", "b01c34", "d82a3a"], SLAT, .012), tri([(-.14, 1.52, -.20), (.14, 1.52, -.20), (.05, 1.24, -.375), (-.05, 1.24, -.375)], ["ffffff", "ffffff", "d8d4ec", "d8d4ec"])]; return cat(*ms)
def _hatt():
    a, b, c = hx("3c2a78"), hx("6a50b8"), hx("241848"); br = lat([(.0, .0), (.30, .0), (.62, .035), (.60, .06), (.28, .05)], 12, lambda k, A: np.array([c, c * 1.1, a, b, b * .9])[np.rint(k[:, 0] * 4).astype(int)][:, None] * np.ones(3), TYG, lambda r, y, A: (r * (1 + .10 * np.sin(A) ** 2 * (r > .4)), y + (r / .6) ** 2 * (.11 * np.cos(A) ** 2 - .09 * np.clip(-np.sin(A), 0, 1)))); kr = lat([(.31, .03), (.30, .12), (.275, .34), (.20, .40), (0, .30)], 12, lambda k, A: np.array([a * .8, a, b, b * 1.12, a])[np.rint(k[:, 0] * 4).astype(int)][:, None] * np.ones(3), TYG, lambda r, y, A: (r * (1 - .20 * np.clip(-np.sin(A), 0, 1) * (y > .25)), y)); bd = lat([(.315, .045), (.312, .125)], 12, lambda k, A: fm("c02a3a", "ff6a4a", k), SLAT); return tf(cat(br, kr, bd), rx(.10))
HATT = _hatt(); AGK, SKOA = _kropp_agent(), _sko("4a3a6a", 1.15); HAND = _hand("fff4e0", 1.15); VASKA = cat(lada(.13, .40, .60, "8a4028", .94, (0, -.38, 0), TRA, "5a2434"), lada(.14, .05, .61, "d88a3a", 1, (0, -.24, 0)), lada(.03, .10, .24, "4a2030", .8, (0, -.13, 0)), *[lada(.15, .08, .07, "ffd84a", 1, (0, -.25, z)) for z in (-.17, .17)])
def agent(gang=0., steg=0., bojd=0., vand=0., nick=0., armar=None, hatt=True, vaska=True, rockv=False, hopp=0., tryck=1., **an):
    """CIA-mannen. gang = fas i steget, steg = hur stora kliv, bojd = framåtlutning, tryck = ihoptryckt (<1) eller uttänjd (>1)"""
    s, c = math.sin(gang), math.cos(gang); by = "3a2c62"; ms = []; lyft = abs(c) * .07 * steg; an = {**dict(glas=0., ogon=0., bryn=.12, mun=.1), **an}
    for k, f in ((-1, 0), (1, math.pi)): q = math.sin(gang + f) * steg; kn = max(0, math.cos(gang + f)) * 1.25 * steg; ms.append(tf(_lem(rx(q * .85 + kn * .45), rx(-kn), .24, .24, .125, .10, .085, by, tf(SKOA, rx(kn * .45 - q * .5))), None, (k * .17, .54, 0)))
    for k, f in ((-1, math.pi), (1, 0)):
        q = math.sin(gang + f) * steg * .7; R1, R2 = (rx(q) @ rz(k * .16), rx(.35 + .3 * steg)) if armar is None else armar[(k + 1) // 2]; h_ = cat(HAND, tf(VASKA, t=(0, -.1, 0))) if vaska and k == 1 else tf(HAND, ry(0) if k == 1 else np.diag([-1., 1, 1])); ms.append(tf(_lem(R1, R2, .34, .32, .135, .115, .125, "f4f2ff" if rockv else "d8983a", h_), rx(-bojd), (k * .53, 1.40, 0 - math.sin(bojd) * 1.0)))
    kr = AGK
    if rockv: k_ = AGK[1]; w_ = (AGK[4] == TYG)[:, None, None]; kr = (AGK[0], np.where(w_, k_.mean(-1, keepdims=True) * np.array([1.45, 1.45, 1.62]), k_), *AGK[2:])
    hu = [_ansikte("f4b088", (.17, .27, .23, .60), (.30, .085, .06), **an)] + [HAR if not hatt else tf(HATT, t=(0, .50, .02))]; ov = cat(kr, tf(cat(*hu), ry(vand) @ rx(nick + bojd), (0, 1.50, -.06))); ms.append(tf(ov, rx(-bojd))); m = cat(*ms); return (m[0] * [2 - tryck, tryck, 2 - tryck] + [0, lyft + hopp, 0], *m[1:])
HAR = loft([(0, .30, .10, .24, .20), (0, .46, .06, .28, .27), (.03, .62, -.02, .25, .27), (.08, .70, -.12, .12, .16)], ["3a1c28", "5a2c30", "8a4a3a", "a86a4a"], 9, BARR)
def forskare(t=0., armar=None, **an):
    """den schweiziska kemisten: rund vit rock, vilt hår, runda glasögon, fluga"""
    v = hx("f4f4ff"); m = v * [.70, .70, .88]; ms = [loft([(0, .28, 0, .50, .44), (0, .55, -.04, .56, .50), (0, .90, -.06, .53, .47), (0, 1.18, -.01, .40, .33), (0, 1.32, .02, .22, .19)], [m * .85, m, v * .94, v, v], 10, TYG), tri([(-.02, .32, -.50), (.02, .32, -.50), (.02, .56, -.56), (-.02, .56, -.56)], m * .8)] + [tri([(0, 1.24, -.32), (k * .17, 1.31, -.31), (k * .17, 1.17, -.31)][::k], ["d82a4a", "ff6a7a", "ff6a7a"], SLAT, .02) for k in (-1, 1)] + [tf(klot(.035, "4a6ad8", SLAT, 5, 3), t=(.07, y, -.555 + .06 * (y > .9))) for y in (.55, .78, .98)]
    for k in (-1, 1): ms.append(tf(_lem(rx(0), rx(0), .15, .13, .13, .11, .10, "4a4470", tf(_sko("6a4030"))), None, (k * .22, .44, 0))); R1, R2 = (rx(.1) @ rz(k * .3), rx(.4)) if armar is None else armar[(k + 1) // 2]; ms.append(tf(_lem(R1, R2, .27, .26, .125, .11, .115, "eaeaff", HAND if k == 1 else tf(HAND, np.diag([-1., 1, 1]))), None, (k * .42, 1.18, 0)))
    har = [tf(loft([(0, -.05, 0, .10, .13), (k * .10, .08, .02, .15, .16), (k * .22, .20, .04, .08, .09), (k * .30, .30, .05, .0, .0)], ["c8c0e0", "f0ecff", "ffffff", "ffffff"], 6, BARR), None, (k * .27, .36, .05)) for k in (-1, 1)] + [loft([(0, .52, .03, .16, .16), (.02, .62, .02, .09, .09), (.06, .74, .0, .0, .0)], ["d8d0ec", "f4f0ff", "ffffff"], 6, BARR)]
    gl = [tf(cat(lat([(.105, 0), (.135, .015), (.105, .03)], 10, "ffc83a", SLAT)), rx(math.pi / 2), (k * .125, .37, -.30)) for k in (-1, 1)]; ms.append(tf(cat(_ansikte("ffc49a", (.22, .29, .25, .58), (.16, .10, .02), **{**dict(ogon=1.05, bryn=-.25, mun=.8, brynfarg="f0ecff", mustasch="f0ecff"), **an}), *har, *gl), rx(.0), (0, 1.28 + .02 * math.sin(t * 9), -.04))); return cat(*ms)
def aventyrare(t=0., armar=None, ben=None, **an):
    """resans ledare: rund äventyrare med tropikhjälm och khaki"""
    k0 = hx("c8b070"); m = k0 * [.66, .58, .66]; ms = [loft([(0, .52, 0, .36, .32), (0, .72, -.05, .48, .45), (0, .98, -.05, .46, .42), (0, 1.22, 0, .37, .29), (0, 1.36, .02, .20, .17)], [m, k0 * .86, k0, k0 * 1.15, k0], 10, TYG), loft([(0, .68, -.04, .495, .46), (0, .76, -.05, .50, .47)], ["5a2c24", "8a4a30"], 10, SLAT), tri([(-.07, .67, -.53), (.07, .67, -.53), (.07, .78, -.53), (-.07, .78, -.53)], ["d89a30", "d89a30", "ffe27a", "ffe27a"], SLAT, .02)] + [lada(.17, .15, .04, k0 * 1.1, .95, (k * .20, 1.08, -.40), TYG) for k in (-1, 1)]
    for k in (-1, 1): B1, B2 = (rx(0), rx(0)) if ben is None else ben[(k + 1) // 2]; ms.append(tf(_lem(B1, B2, .25, .24, .15, .12, .11, "a89458", _sko("7a4030", 1.05)), None, (k * .19, .60, 0))); R1, R2 = (rx(.1) @ rz(k * .3), rx(.4)) if armar is None else armar[(k + 1) // 2]; ms.append(tf(_lem(R1, R2, .28, .27, .13, .11, .11, "d8c284", HAND if k == 1 else tf(HAND, np.diag([-1., 1, 1]))), None, (k * .42, 1.22, 0)))
    hj = cat(lat([(0, .0), (.30, .0), (.47, -.05), (.45, .01), (.31, .05)], 12, lambda q, A: np.array([m, m, k0 * .8, k0 * 1.25, k0])[np.rint(q[:, 0] * 4).astype(int)][:, None] * np.ones(3), TYG, lambda r, y, A: (r, y - .05 * np.abs(np.sin(A)) * (r > .4))), lat([(.32, .02), (.31, .16), (.20, .29), (.05, .34), (0, .38)], 12, lambda q, A: fm(k0 * .9, k0 * 1.35, q), TYG), lat([(.33, .03), (.325, .09)], 12, "8a4a30", SLAT)); ms.append(tf(cat(_ansikte("f8b890", (.22, .29, .24, .58), (.18, .10, .05), **{**dict(ogon=1.25, bryn=-.3, mun=1., brynfarg="8a5a3a", mustasch="a86a3a"), **an}), tf(hj, rx(.05), (0, .47, .02))), None, (0, 1.32, -.04))); return cat(*ms)
def _pilot(): return cat(loft([(0, -.35, 0, .30, .2), (0, 0, 0, .34, .22), (0, .12, 0, .14, .12)], ["5a3428", "8a5038", "8a5038"], 8, TYG), tf(cat(_ansikte("f0a880", (.16, .24, .21, .50), (.18, .08, .02), ogon=.9, bryn=-.2, mun=.9), lat([(.255, .24), (.27, .38), (.18, .52), (0, .56)], 9, lambda k, A: fm("6a3424", "b86a40", k), TYG), *[tf(lat([(0, .02), (.08, .02), (.10, 0), (.08, -.02)], 8, lambda k, A: fm("ffd070", "8ae0ff", 1 - k), SLAT), rx(-math.pi / 2), (k * .10, .43, -.24)) for k in (-1, 1)]), None, (0, .14, 0)), tri([(-.10, .06, .12), (.10, .06, .12), (.16, .02, .55), (.05, .10, 1.0), (-.08, 0, .95), (-.12, .06, .5)], ["ff5a4a"] * 6, SLAT, .02))
PILOT = tf(_pilot(), ry(math.pi))
def plan_(prop=0., radd=0.):
    """vårt flygplan: kort, tjock kropp, stora hjul, en pilot som håller i sig"""
    v, r_, g, d = hx("fff2d4"), hx("e8402e"), hx("ffc83a"), hx("5a2c4a"); se = [(3.3, .10, .62, .64), (3.1, .14, .74, .72), (2.2, .18, .86, .82), (1.0, .20, .88, .86), (-.4, .18, .80, .84), (-2.0, .26, .54, .60), (-3.6, .46, .26, .34), (-4.5, .58, .10, .16)]; an = np.linspace(0, 2 * math.pi, 11); P = np.array([[(a * math.cos(t), y + b * math.sin(t), z) for t in an] for z, y, a, b in se]); C = np.zeros(P.shape)
    for i in range(len(se)):
        for j in range(11): u = math.sin(an[j]); C[i, j] = r_ * (1.1 if u > .5 else 1) if u > .25 or i < 2 else v * (.70 + .3 * (u + 1)) if u > -.7 else v * [.60, .54, .70]
    ms = [yta(P, C, SLAT, None, True), tf(lat([(0, 0), (.58, 0), (.64, .10), (.62, .30), (.30, .34), (0, .30)], 10, lambda k, A: fm(g * .7, g * 1.1, k), SLAT), rx(math.pi / 2), (0, .10, 3.2)), tf(lat([(.16, 0), (.18, .2), (0, .5)], 7, lambda k, A: fm(r_, g, k), SLAT), rx(math.pi / 2), (0, .10, 3.5))]
    def vinge(b, dj, tj, y, z, pil=0.):
        x_ = [-1, -.97, -.72, -.36, 0, .36, .72, .97, 1]; pr = [(.5, 0), (.25, .5), (-.1, .55), (-.5, .05), (-.1, -.4), (.3, -.35), (.5, 0)]; W_ = np.array([[(x * b / 2, y + abs(x) * .28 + tj * q[1] * (.25 if abs(x) == 1 else 1), z + dj * q[0] * (.45 if abs(x) == 1 else 1 - .22 * abs(x)) - pil * abs(x)) for q in pr] for x in x_]); K = np.zeros(W_.shape)
        for i, x in enumerate(x_):
            for j, q in enumerate(pr): K[i, j] = (r_ if abs(x) > .6 else v) * (1.08 if q[1] > .2 else .66 if q[1] < -.2 else .92)
        return yta(W_, K, SLAT, None, True)
    ms += [vinge(9.6, 2.0, .26, 1.62, .9), vinge(3.6, 1.05, .16, .56, -4.0, .1), tri([(0, .55, -3.4), (0, 1.75, -4.25), (0, 1.80, -4.75), (0, .55, -4.75)], [v, r_, r_, r_], SLAT)]; f_ = tri([(-3.3, .52, 0), (-4.2, 1.8, 0), (-4.8, 1.85, 0), (-4.75, .5, 0)], [v, r_ * 1.1, r_ * 1.1, r_], SLAT, .07); ms[-1] = tf(f_, ry(math.pi / 2) if False else np.array([[0, 0, 1.], [0, 1, 0], [1, 0, 0]]))
    for k in (-1, 1): ms += [ror((k * .72, .5, 1.3), (k * 2.7, 1.68, 1.1), .06, g, SLAT, 4), ror((k * .60, .85, .7), (k * .62, 1.62, .9), .06, d, SLAT, 4), ror((k * .5, -.45, 1.4), (k * 1.05, -1.05, 1.5), .08, r_, SLAT, 5), tf(lat([(.10, -.16), (.40, -.17), (.46, 0), (.40, .17), (.10, .16)], 10, lambda q, A: fm("2c1c34", "5c4460", np.abs(q - .5) * 2), SLAT), rz(math.pi / 2), (k * 1.12, -1.08, 1.5)), tf(lat([(0, .18), (.15, .17), (.17, .10)], 7, "ffc83a", SLAT), rz(-k * math.pi / 2), (k * 1.12, -1.08, 1.5))]
    ms += [tf(lada(.22, 2.7, .07, "8a4a30", .75, bot="ffc83a"), rz(prop + a), (0, .10, 3.75)) for a in (0, math.pi / 2)] + [tf(PILOT, rz(radd * .2), (0, 1.02, -.2), .95), loft([(0, .84, -.1, .42, .62), (0, .92, -.1, .46, .68), (0, .90, -.1, .36, .56)], ["5a2c24", "a85a38", "3a1c24"], 10, SLAT), tri([(-.42, .92, .55), (.42, .92, .55), (.30, 1.35, .40), (-.30, 1.35, .40)], ["8ad8ff", "8ad8ff", "e8faff", "e8faff"], LYS, .01)]; return tf(cat(*ms), t=(0, -.12, 0))
