"""CIA och svampen, film i vår egen polygonvärld (samma fakta som p2_spionen, John Marks 1979 kap 7).
python3 spionen.py ut.mp4   |   python3 spionen.py --stillbilder mapp   (SCENER=3,4 för enskilda scener, SKALA=1 för snabba prov)"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); ARG = [os.path.abspath(a) if i and not a.startswith("--") else a for i, a in enumerate(sys.argv)]
if os.environ.get("BIO"): import bio
if os.environ.get("ELD"): import eld
if os.environ.get("STIL"): import stilval as eld
from varld import *
from multiprocessing import Pool
TAKT = 60 / 120 * 4; SLAG = TAKT / 4; START = [b * TAKT for b in (0, 1.5, 3, 4.5, 5.5, 6.5, 7.5, 9, 10, 11.5, 12.5)]; SLUT = 14.5 * TAKT
_R = random.Random(8)
# ---------- himlar: övertoning och långa strimmor, två till tre grundfärger var
KVALL = himmel(("ffb870", "f47c80", "9a4cb4", "4c38ac", "2c2494", "181660"), "ffcca0", "7c4498", .55, 50, 3)
GULD = himmel(("ffc480", "f88c6c", "b85494", "6a3ca0", "3a2c90", "221c68"), "ffd8a8", "a0508c", .7, 0, 12)
NATT = himmel(("4a50b8", "2c3490", "1c2070", "14164e", "0e0e38", "080824"), "6878d8", "2a2c80", .35, 130, 7, [(-.33, .62, 30, "fff4d0", "c8a0a8"), (.30, .84, 11, "ffb898", "a04c78")])
DAG = himmel(("f0dc88", "b0b088", "747898", "505084", "36366c", "242450"), "c8b890", "4c4c80", .75, 0, 9)
ALP = himmel(("e4f4ff", "98c4f8", "5080ec", "3454d4", "2438b0", "1a2480"), "ffffff", "88a8ec", .65, 0, 21)
FAR = [("a8f4ff", "2c98dc", "2c2c9c"), ("ffc4ec", "e84c9c", "5c2090"), ("d8f890", "3cac58", "104c60"), ("ffdc70", "f07c28", "98204c")]
LJ = ((-.45, .60, -.66), "ffe0b0", "8486d4"); NOLL = ("6a4a9c", 0, 0)
# ---------- mark, stigar och staffage
def mark(hf, cf, x0, x1, z0, z1, st, mat=GRAS, s=1, uv=None, klippa=None, kant=.62):
    """landskap i stora trianglar. Branta ytor blir klippa, mörk nertill och upplyst i överkanten"""
    R = np.random.default_rng(s); X, Z = np.meshgrid(np.arange(x0, x1 + st, st, float), np.arange(z0, z1 + st, st, float)); X, Z = X + R.uniform(-.22, .22, X.shape) * st, Z + R.uniform(-.22, .22, X.shape) * st; Y = hf(X, Z) + 0 * X; m = yta(np.stack([X, Y, Z], -1), np.clip(cf(X, Y, Z) * R.uniform(.96, 1.04, X.shape)[..., None], 0, 1.25), mat, None if uv is None else uv(X, Y, Z), upp=True)
    if klippa is None: return m
    v = m[0]; n = np.cross(v[:, 1] - v[:, 0], v[:, 2] - v[:, 0]); n = np.abs(n[:, 1]) / (np.linalg.norm(n, axis=1) + 1e-9); b = n < kant; a_, b_ = klippa; y = v[b][..., 1]; lo, hi = np.percentile(y, 5), np.percentile(y, 97); c = m[1].copy(); c[b] = fm(a_, b_, nss(lo, hi, y)); u = m[3].copy(); u[b] = np.stack([v[b][..., 0] + v[b][..., 2], v[b][..., 1], 0 * y], -1); mt = m[4].copy(); mt[b] = STEN; return v, c, m[2], u, mt
def stig(xc, z0, z1, br, hf, st=1.3, far=("e0b898", "8a6878"), s=2, kant=True, mat=KULLER, lj=None):
    """stig av stora plattor, med ljus kant mot gräset"""
    R = np.random.default_rng(s); z = np.arange(z0, z1 + st, st); q = np.array([-1.18, -1.04, -.94, -.35, .35, .94, 1.04, 1.18]); X = np.stack([xc(z) + br * a * (1 + .04 * np.sin(z * 1.3 + a * 3)) for a in q], 1); Z = np.repeat(z[:, None], len(q), 1); Y = hf(X, Z) + np.array([-.12, .13, .10, .10, .10, .10, .13, -.12]); lj = lj or (lambda x, z_: pol(x, z_, .40, .16, 2)); C = np.stack([np.tile(hx(c), (len(z), 1)) for c in ("4a3860", "ffe0c0", far[0], far[0], far[0], far[0], "ffe0c0", "4a3860")], 1) * lj(X, Z); return yta(np.stack([X, Y, Z], -1), np.clip(C, 0, 1.2), mat, np.stack([X, Z, 0 * X], -1), upp=True)
def pa(hf, x, z): return float(np.asarray(hf(np.array([float(x)]), np.array([float(z)]))).reshape(-1)[0])
def spridd(n, x0, x1, z0, z1, hf, ok, s=1, h0=.14, h1=.26, a="1c6a34", b="8cd850", blad=4):
    if BIO: n, h0, h1, a, b, blad = n * TATHET, h0 * .6, h1 * 1.05, "26401a", "7c9440", 5
    R = np.random.default_rng(s); X, Z = R.uniform(x0, x1, n), R.uniform(z0, z1, n); k = ok(X, Z); X, Z = X[k], Z[k]; g = tuva(np.stack([X, hf(X, Z) + 0 * X - .02, Z], 1), R.uniform(h0, h1, len(X)), a, b, s, blad); return (*g[:4], np.full(len(g[0]), STRA, np.int32)) if BIO else g
def blom(n, x0, x1, z0, z1, hf, ok, s=1, st=.10, far=("ff70b8", "fff0dc", "ffb030", "9a80f0")): R = np.random.default_rng(s); X, Z = R.uniform(x0, x1, n), R.uniform(z0, z1, n); k = ok(X, Z); X, Z = X[k], Z[k]; return blommor(np.stack([X, hf(X, Z) + 0 * X, Z], 1), far, s, st)
def berg(L, farg=("38347c", "a878b0", "ffd0a8"), snabb=0):
    """bleka toppar långt bort: ljus på solsidan, blå i skuggan, snö eller kvällssol högst upp"""
    a, b, c = map(hx, farg); ms = []
    for i, (r_, h_, x, y, z) in enumerate(L): ms.append(tf(lat([(r_, 0), (r_ * .70, h_ * .30), (r_ * .44, h_ * .58), (r_ * .20, h_ * .82), (0, h_)], 6, lambda k, A, i=i: (np.array([a * .7, a, mx(a, b, .7), mx(b, c, .5), c])[np.rint(k[:, 0] * 4).astype(int)][:, None]) * (.80 + .42 * nss(-.2, .9, -np.cos(A + i + .8) * .5 - np.sin(A + i) * .7))[..., None], BERGMAT, lambda q_, y_, A, i=i: (q_ * (1 + .26 * np.sin(A * 2 + i) + .10 * np.sin(A * 3)), y_), None, i), None, (x, y, z)))
    return cat(*ms)
# ---------- gläntan: en rund plats med pelare, svampen i mitten
xs1 = lambda z: 1.2 * np.sin(np.asarray(z) * .30)
def glh(X, Z): X, Z = np.asarray(X, float), np.asarray(Z, float); r_ = np.hypot(X, Z) + 2.2 * np.sin(np.arctan2(X, Z) * 5) + 1.2 * np.sin(np.arctan2(X, Z) * 3 + 1); op = nss(4.5, 7.5, np.abs(X - xs1(Z)) + 20 * (Z > -4)); return (nss(13.5, 15.2, r_) * 3.6 + nss(19, 21, r_) * 3.8 + nss(26, 40, r_) * 5) * op + .10 * np.sin(X * .5) * np.cos(Z * .4)
FKL = [(4.6 * math.sin(a), 4.6 * math.cos(a)) for a in np.linspace(.62, 5.66, 8)]
def natt(x, z):
    x, z = np.asarray(x, float), np.asarray(z, float); L = sum(np.exp(-((x - a) ** 2 + (z - b) ** 2) / 5.0) for a, b in FKL) + 1.1 * np.exp(-(x ** 2 + (z - 5.6) ** 2) / 6) + .45 * np.exp(-(x ** 2 + z ** 2) / 5); return np.array([.26, .32, .74]) + np.clip(L, 0, 1.0)[..., None] * np.array([.62, .30, .02])
def rund(x, z, y, ringar, lj):
    """rund stenläggning i ringar. ringar = [(radie, höjd, färg)]"""
    an = np.linspace(0, 2 * math.pi, 25); P = np.array([[(x + q * math.cos(a), y + h_, z + q * math.sin(a)) for a in an] for q, h_, c in ringar]); C = np.array([[hx(c)] * 25 for q, h_, c in ringar]) * lj(P[..., 0], P[..., 2]) * (1 + .10 * np.cos(an * 12))[None, :, None]; return yta(P, np.clip(C, 0, 1.2), KULLER, np.stack([P[..., 0], P[..., 2], 0 * P[..., 0]], -1), True, upp=True)
def _glanta(n=False):
    lj = natt if n else (lambda x, z: pol(x, z, .34, .12)); gr, kl_ = ("2c8848", ("141448", "4c4c9c")) if n else ("46b03c", ("2a2468", "b48cc8")); ms = [mark(glh, lambda X, Y, Z: hx(gr) * lj(X, Z), -40, 40, -40, 40, 1.6, klippa=kl_), stig(xs1, -30, -3.6, 1.5, glh, lj=lj), rund(0, 0, 0, [(0, .16, "4a7a94"), (1.2, .16, "5c90a4"), (2.6, .16, "3c6484"), (2.75, .24, "ffe4c4"), (3.4, .24, "dca4b4"), (4.2, .24, "dca4b4"), (4.35, .20, "ffe4c4"), (4.6, -.1, "3c2c58")], lj)]; to = np.array([.50, .56, .98]) if n else 1.
    pr = [(-5.6, -4.6, 5.4), (5.6, -4.6, 5.4), (-7.4, 1.2, 6.6), (7.4, 1.2, 6.6), (-5.2, 7.2, 7.6), (5.2, 7.2, 7.6)]; ms += [ton(tf(pelare(h_, .78), None, (x, pa(glh, x, z), z)), to) for x, z, h_ in pr]
    for i, (x, z, h_) in enumerate(((-10.5, -5, 6.5), (10.8, -3, 7.5), (-11, 5, 8), (11.5, 6, 7), (-8.4, 11.5, 8.5), (8.6, 12, 9))): ms.append(ton(tf(eldtrad(h_, s=i) if i % 2 == 0 else gran(h_ * 1.15, "0c4840", "50b058"), ry(i), (x, pa(glh, x, z), z)), to))
    for i, (x, z, h_) in enumerate(((-8.6, -8.5, 2.2), (8.8, -8, 2.6), (-3.6, -9.5, 1.0), (4.2, -7.6, 1.2), (-6.6, -2, 1.3), (6.9, -1.4, 1.1), (9.4, 3, 3.2), (-9.2, 2.4, 3.0))): ms.append(ton(tf(svamp(h_, h_ * .66, FAR[i % 3]), ry(i), (x, pa(glh, x, z), z)), to))
    for i in range(12): a = i / 12 * 6.283 + .3; q = 23; x, z = q * math.sin(a), q * math.cos(a); ms.append(ton(tf((eldtrad if i % 3 == 0 else gran)(7 + i % 4, *(() if i % 3 == 0 else ("0c4840", "50b058"))), ry(i), (x, pa(glh, x, z) - .2, z)), to))
    ms.append(ton(berg([(20, 34, -34, 0, 78), (24, 46, -8, 0, 92), (20, 36, 18, 0, 84), (24, 42, 46, 0, 80), (22, 36, -62, 0, 66)]), [.42, .50, 1.0] if n else 1.)); fri = lambda x, z: (np.hypot(x, z) > 5) & (np.abs(x - xs1(z)) > 2.1) & (np.hypot(x, z) < 12); return cat(*ms, ton(cat(spridd(60, -11, 11, -13, 9, glh, fri), blom(34, -8, 8, -13, 5, glh, fri, 4)), to))
GL, NGL0 = _glanta(), _glanta(True); STOR = svamp(5.6, 4.6, ("ffe880", "f88828", "a01c50"), seg=22, sned=.05)
S0 = np.random.default_rng(3); SPO = S0.uniform((-12, .3, -14), (12, 9, 10), (70, 3)); SPF = S0.uniform(0, 6.28, 70); SPK = np.array([hx(c) for c in ("fff0a0", "ffd070", "a0fff0")])[S0.integers(0, 3, 70)]
def sporer(b, t, k=1., fart=.5): P = SPO + np.stack([np.sin(t * .8 + SPF) * .5, (t * fart + SPF) % 1.5, np.cos(t * .7 + SPF) * .5], 1); return b.gnistor(P, .09 + .07 * np.sin(t * 5 + SPF * 3), SPK, k)
def glanta(b, t, puls=0., k=1.): b.himmel(KVALL, t * .012).rita(GL); g = math.sin(t * 2 * math.pi / SLAG); q = 1 + .025 * g + puls * .20; b.blob((0, .27, 0), 2.7, .55); b.rita(tf((STOR[0] * [q, 1 + puls * .14 - .025 * g, q], *STOR[1:]), None, (0, .18, 0))); b.glod((0, 3.6, .5), 5 + 3 * puls, "ff9a3c", .06 + .5 * puls); return sporer(b, t, k)
def sikte(im, x, y, r, rot, a=1., hop=0.):
    x, y, r = int(x), int(y), max(20, int(r)); d = math.degrees(rot)
    for tj, c in ((26, (52, 8, 26)), (13, (58, 58, 255))):
        for k in range(4): cv2.ellipse(im, (x, y), (r, r), d, k * 90 + 14, k * 90 + 76, c, tj, cv2.LINE_AA)
        for k in range(4): q = rot + k * math.pi / 2; cs, sn = math.cos(q), math.sin(q); cv2.line(im, (int(x + cs * r * .72), int(y + sn * r * .72)), (int(x + cs * r * 1.22), int(y + sn * r * 1.22)), c, tj, cv2.LINE_AA)
    return im
if ELD or os.environ.get("STIL"): sikte = eld.sikte
# ---------- texter
_ = lambda s, st=100: [text([(q, tn) for q, tn in rad], st) for rad in s]
T_ = {1: [text([("CIA ville göra", 0)], 116), text([("magisk svamp", 1)], 126), text([("till ett ", 0), ("vapen", 4)], 116)], 2: _([[("1956 får CIA med", 0)], [("en egen man", 1)], [("på svampresan", 0)]]), 3: _([[("Planet är ", 0), ("för tungt", 4)], [("Kanjonen är ", 0), ("trång", 4)]], 96),
      4: _([[("Piloten", 0)], [("tvärsvänger", 1)]], 120), 5: _([[("och landar på en", 0)], [("bergssluttning", 1)]], 100), 6: _([[("Efter mörkrets inbrott", 0)], [("börjar ceremonin", 1)]], 86), 7: _([[("Resans ledare får en", 0)], [("av sitt livs starkaste", 0)], [("upplevelser", 1)]], 92),
      8: _([[("CIA:s man får", 0)], [("diarré", 3)]], 118), 9: _([[("Hemma jagar han ämnet", 0)], [("CIA vill ha det", 0)], [("för sig självt", 1)]], 88), 10: _([[("Men en schweizare", 0)], [("hinner före", 1)]], 100), 11: _([[("Svampen gick inte", 0)], [("att styra", 1)]], 104), 12: _([[("Den blev aldrig", 0)], [("något ", 0), ("vapen", 4)]], 112)}
PSI = text([("PSILOCYBIN", 2)], 132); KAL = text([("Källa: John Marks, 1979", 0)], 40); LOG = eld.logga() if ELD or os.environ.get("STIL") else text([("UR ELDEN", 1)], 58)
# ---------- scener. t = tid i scenen, D = scenens längd
def s1(t, D):
    q = ut(t / 1.5); hit = t - 3 * SLAG; z = -15.5 + 5.0 * q + 1.0 * ut(hit / .3) * (hit > 0); a = .20 - .28 * q; b = Bild((z * -math.sin(a), 1.7 + .5 * q, z * math.cos(a)), (0, 4.0, 0), .05 * math.sin(t), 1.42, t=t, ljus=LJ, dimma=NOLL); glanta(b, t, .8 * math.exp(-5 * hit) if hit > 0 else 0); im = b.klar(.3); x, y, _z = b.proj((0, 3.5, 0)); la = hit > 0; r = 560 - 330 * ss(t / (3 * SLAG)) if not la else 230 - 30 * math.exp(-6 * hit) * math.sin(hit * 26)
    sikte(im, x + (0 if la else 90 * math.sin(t * 5) * (1 - t / 1.7)), y, r, t * 2.4 * (not la) + (3 * SLAG * 2.4 + .3 * hit if la else 0)); im = blixt(im, .55 * math.exp(-9 * hit) if la else 0, (60, 60, 255)); im = skaka(im, 26 * math.exp(-6 * hit) if la else 0, t); return rader(im, T_[1], t, -2)
def sth(X, Z): X, Z = np.asarray(X, float), np.asarray(Z, float); a = np.abs(X) + .8 * np.sin(Z * .35 + (X > 0) * 2); return nss(5.4, 6.4, a) * 2.6 + nss(10.5, 11.8, a) * 3.6 + nss(16, 26, a) * 4 + .08 * np.sin(Z * .5)
def _allen():
    x0 = lambda z: 0 * np.asarray(z, float); lj = lambda x, z: pol(x, z, .34, .11, 5); ms = [mark(sth, lambda X, Y, Z: hx("46b03c") * lj(X, Z), -34, 34, -6, 74, 1.7, klippa=("2a2468", "b48cc8")), stig(x0, -4, 72, 1.75, sth, lj=lambda x, z: pol(x, z, .56, .13, 9, (1.30, 1.08, .84), (.66, .60, .86)))]
    for i in range(12): x = (1 if i % 2 else -1) * 3.5; z = 9 + (i // 2) * 7.5; ms.append(tf(pelare(4.4 + .5 * (i % 3), .62), None, (x, pa(sth, x, z) - .05, z)))
    for i in range(20): x = (1 if i % 2 else -1) * (8.4 if i % 4 < 2 else 13.8); z = i * 3.3 + 5; ms.append(tf([lambda: eldtrad(6.5 + i % 3, s=i), lambda: gran(8 + i % 3, "0c4840", "50b058"), lambda: svamp(4.4, 3.0, FAR[i % 3])][i % 3](), ry(i), (x, pa(sth, x, z) - .1, z)))
    for i in range(14): x = (1 if i % 2 else -1) * _R.uniform(2.6, 4.8); z = i * 2.6 + 9; ms.append(tf(svamp(_R.uniform(.5, .9), _R.uniform(.40, .6), FAR[i % 4], seg=9), ry(i), (x, pa(sth, x, z), z)))
    ms += [berg([(22, 40, -30, 0, 104), (26, 54, 0, 0, 118), (22, 42, 28, 0, 108)]), spridd(50, -5, 5, 8, 34, sth, lambda x, z: np.abs(x) > 2.2, 5), blom(30, -5, 5, 8, 32, sth, lambda x, z: np.abs(x) > 2.2, 9)]; return cat(*ms)
ALL = _allen()
def s2(t, D):
    v = 2.5; stopp = 4.6 * SLAG; tg = min(t, stopp); pz = 26 - v * tg; g = 1 - ss((t - stopp + .1) / .2); u = t - stopp; va = (.85 * math.sin(u * 9.5) if u > 0 else .30 * math.sin(t * math.pi / SLAG)) ; fa = t * math.pi / SLAG; b = Bild((1.15 - .35 * t, .75 + .10 * t, pz - 4.0 + .45 * ss(t / D)), (.02, 1.72, pz), -.06 + .03 * t, 1.42, t=t, ljus=((-.45, .50, -.74), "ffe2b8", "8c8cd8"), dimma=NOLL); b.himmel(KVALL, .1); b.rita(ALL)
    # smyger på tå, tryck och drag i takten
    tr = 1 + .055 * math.sin(2 * fa) * g + (.10 * math.exp(-8 * u) * math.cos(u * 22) if u > 0 else 0); b.rita(tf(agent(fa, 1.05 * g, .20 * g + .02, va, -.05 * g, tryck=tr, ogon=.50 + .75 * ss((u - .10) / .12) if u > 0 else .50 + .08 * math.sin(t * 3), bryn=.30 - .75 * ss(u / .2) if u > 0 else .30, blick=(-va * 1.2 if u > 0 else .6 * math.sin(t * 2.6), 0)), None, (0, pa(sth, 0, pz) + .11, pz))); b.blob((0, pa(sth, 0, pz) + .13, pz), .62); b.gnistor(SPO * [.5, .4, .4] + [0, .3 + (t * .4) % 1, pz + 1], .05, SPK, .8)
    im = b.klar(.3); hit = t - 5 * SLAG; im = blixt(im, .8 * math.exp(-7 * hit) if hit > 0 else 0); return rader(im, T_[2], t, .08)
# ---------- kanjonen, byggd av hyllor
def cx(z): return 15 * np.sin(np.asarray(z) * .027) + 6 * np.sin(np.asarray(z) * .061 + 1)
def _kanjon():
    R = np.random.default_rng(12); z = np.arange(-24, 424, 4.2); n = len(z); ms = []; X = np.stack([cx(z) + q for q in (-6.2, -3.2, 0, 3.2, 6.2)], 1); Z = np.repeat(z[:, None], 5, 1); ms.append(yta(np.stack([X, 0 * X, Z], -1), np.stack([fm("1838a8", "3c9cf0", np.full(n, k)) for k in (.1, .8, .45, .8, .1)], 1) * R.uniform(.9, 1.1, X.shape)[..., None], VATTEN, np.stack([X, Z, 0 * X], -1), upp=True)); hy = {}
    for sd in (-1, 1):
        prof = [(5.0, -.5), (5.9, .55), (7.3, .9), (7.9, 6.5), (8.7, 10.5), (10.4, 11.2), (10.9, 17), (11.8, 23), (14.2, 24), (15.0, 31), (16.6, 36), (22, 37.5), (34, 45), (60, 60)]; d, y = np.array(prof).T; w_ = np.array([.2, .3, .4, .5, .6, .9, .6, .8, 1.2, 1., 1.4, 2, 4, 6]); J = R.normal(0, 1, (n, len(d))); J = (J + np.roll(J, 1, 0) * .7) / 1.4; bulk = 1.5 * np.sin(z * .19 + sd)[:, None] * (y > 1.); Dd = d + J * w_ * .5 + bulk; Y = y + np.roll(J, 3, 1) * w_ * .6 * (y > .6) + 2.2 * np.sin(z * .11 + sd * 2)[:, None] * (y > 8); X = cx(z)[:, None] + sd * Dd; Z = z[:, None] + R.uniform(-.8, .8, X.shape); P = np.stack([X, Y, Z], -1); hy[sd] = (Dd, Y)
        rk = ["143c30", "3c9c3c", "287034", "241c58", "8a4470", "f0a070", "4c2c70", "a85070", "ffb888", "5c3478", "e08068", "58a840", "2c7440", "1c5048"]; C = np.stack([np.tile(hx(c), (n, 1)) for c in rk], 1) * R.uniform(.94, 1.06, X.shape)[..., None] * (.74 + .52 * nss(.32, .68, brus(Z * .06 + sd * 9, 0 * Z + 3, 2)))[..., None]; L = np.cumsum(np.concatenate([[0], np.hypot(np.diff(d), np.diff(y))]))
        for a, b_, mt in ((0, 2, GRAS), (2, 4, STEN), (4, 5, GRAS), (5, 7, STEN), (7, 8, GRAS), (8, 10, STEN), (10, 13, GRAS)):
            uv = np.stack([Z, np.repeat(L[None], n, 0) if mt == STEN else X, 0 * X], -1); K = C.copy()
            if mt == GRAS and a in (4, 7): K[:, a], K[:, b_] = hx("d0d868"), hx("348c3c")
            if mt == STEN: K[:, a] = C[:, a] * [.80, .74, .92]
            m = yta(P[:, a:b_ + 1], K[:, a:b_ + 1], mt, uv[:, a:b_ + 1], upp=mt == GRAS)
            if mt == STEN and (m[2][..., 0] * sd).mean() > 0: m = (m[0], m[1], -m[2], *m[3:])
            ms.append(m)
        if BIO:      # samma normal på båda sidor om en skarv, annars spricker den när ytan får djup
            K7 = ms[-7:]; al = np.concatenate([m[0].reshape(-1, 3) for m in K7]); no = np.concatenate([m[2].reshape(-1, 3) for m in K7]); no = no * np.where(no @ [-sd, .6, 0] < 0, -1, 1)[:, None]; _u, iv = np.unique(np.round(al, 3), axis=0, return_inverse=True); iv = iv.reshape(-1); su = np.zeros((len(_u), 3)); np.add.at(su, iv, no); su /= np.linalg.norm(su, axis=1, keepdims=True) + 1e-9; no = su[iv].reshape(-1, 3, 3); i0 = 0
            for q in range(-7, 0): m = ms[q]; ms[q] = (m[0], m[1], no[i0:i0 + len(m[0])], *m[3:]); i0 += len(m[0])
    f = lambda sd, rad, zz: (float(cx(zz)) + sd * float(np.interp(zz, z, hy[sd][0][:, rad])), float(np.interp(zz, z, hy[sd][1][:, rad])))
    for i, zz in enumerate(range(24, 400, 26)): sd = 1 if i % 2 else -1; x, y = f(sd, 1, zz); ms.append(tf(svamp(_R.uniform(3.4, 5.4), _R.uniform(2.6, 3.8), FAR[i % 4]), rz(-sd * .12) @ ry(i), (x + sd * .7, y - .1, zz)))
    for i, zz in enumerate(range(36, 400, 34)): sd = -1 if i % 2 else 1; x, y = f(sd, 1, zz); ms.append(tf(pelare(7.5, .85), rz(-sd * .04), (x + sd * .6, y - .3, zz)))
    for i, zz in enumerate(range(18, 410, 15)): sd = 1 if i % 2 else -1; rad = (4, 7, 11)[i % 3]; x, y = f(sd, rad, zz); ms.append(tf(gran(_R.uniform(6, 9), "0c4840", "50b058") if i % 2 == 0 else eldtrad(_R.uniform(6, 9), s=i), rz(-sd * .06) @ ry(i), (x + sd * (.8 if rad < 11 else 2), y - .3, zz)))
    for i, zz in enumerate((58, 122, 186, 243, 330)):       # vattenfall
        sd = 1 if i % 2 else -1; rr = [10, 8, 7, 5, 4, 3, 1, 0]; pt = [f(sd, r, zz) for r in rr]; P = np.array([[(x - sd * .55, y + .15, zz + w * (1.6 + .18 * k)) for w in (-1, -.35, .35, 1)] for k, (x, y) in enumerate(pt)]); C = np.stack([fm("e8ffff", "5cc8f0", np.linspace(0, 1, len(rr)) * q + (1 - q) * .1) for q in (1, .3, .3, 1)], 1); lg = np.linspace(0, 40, len(rr)); ms.append(yta(P, C, VATTEN, np.stack([P[..., 2] * .8, np.repeat(-lg[:, None], 4, 1), 0 * P[..., 0]], -1)))
    def valv(zz, s):
        u = np.linspace(-.04, 1.04, 12); a = math.pi * u; R2 = np.random.default_rng(s); v = np.linspace(0, 2 * math.pi, 8); q = 2.5 * (1 + .35 * np.abs(np.cos(a)) ** 2) * R2.uniform(.82, 1.18, 12); Ra = np.stack([np.cos(a), 1.1 * np.sin(a), 0 * a], -1); P = np.stack([11 * np.cos(a), 18 * np.sin(a) - .5, 0 * a], -1)[:, None] + q[:, None, None] * (np.cos(v)[None, :, None] * Ra[:, None] + np.sin(v)[None, :, None] * np.array([0, 0, 1.3])); K = fm("38246c", "f0986c", .5 + .5 * np.cos(v)[None] * np.ones((12, 1))) * R2.uniform(.88, 1.1, (12, 8))[..., None]; K = np.where((np.cos(v)[None] * np.sin(a)[:, None] > .72)[..., None], hx("48a040"), K); K[:, -1] = K[:, 0]; return tf(yta(P, K, STEN, np.stack([np.repeat(u[:, None] * 30, 8, 1), np.repeat(v[None] * 2.4, 12, 0), 0 * P[..., 0]], -1), True), ry(-math.atan(float(cx(zz + 1) - cx(zz)))), (float(cx(zz)), 0, zz))
    return cat(*ms, *[valv(zz, i) for i, zz in enumerate((92, 150, 214, 300))])
KANT = _kanjon()
def flyg(z, extra=0., t=0.): d = float(cx(z + 3) - cx(z - 3)) / 6; k = float(cx(z + 14) - 2 * cx(z) + cx(z - 14)) / 196; p = np.array([float(cx(z)), 8 + 1.5 * math.sin(z * .06), z]); return p, ry(math.atan(d)) @ rx(-.05) @ rz(kl(-k * 62, -1.1, 1.1) + extra + .05 * math.sin(t * 17))
KD, KL = ("b85c90", .0016, 80), ((-.50, .72, -.42), "ffe0b0", "8482d4")
def s3(t, D):
    z = 34 + 58 * t; p, R = flyg(z, .10 * math.sin(t * 9), t); c, _q = flyg(z - 13 + 3 * math.sin(t * 1.3)); m, _q = flyg(z + 16); k = float(cx(z + 14) - 2 * cx(z) + cx(z - 14)) / 196; b = Bild(c + [0, 3.4 - .5 * t, 0], m * .5 + p * .5 + [0, 3.2, 0], k * 26, 1.12, KD, KL, t=t); b.bfok = float((p - b.pos) @ b.fw); b.tk, b.DIS = (.040, 3.2) if ELD else (None, 1.); b.himmel(GULD, .2); b.rita(KANT); b.rita(tf(plan_(t * 47, math.sin(t * 13)), R, p + [0, .25 * math.sin(t * 21), 0]))
    n = np.arange(22); zz = z + 6 + (n * 7.3 - t * 40) % 60; b.gnistor(np.stack([cx(zz) + 6 * np.sin(n * 2.4), 6 + 7 * np.cos(n * 1.7) ** 2 + 1, zz], 1), .35, hx("fff0a0"), .8); im = b.klar(.25); return rader(skaka(im, 9 + 5 * math.sin(t * 13), t), T_[3], t, .08, steg=1.5 * SLAG)
def s4(t, D):
    zc = 262.; tp = 2.25 * SLAG; z = zc + 62 * (t - tp) * (1 if t < tp else .8); p, R = flyg(z, 0, t); sv = 1.25 * ss((t - tp + .75) / .5) * (1 - ss((t - tp - .25) / .6)); p[0] += .8; p[1] = 8.2 - 2.2 * math.exp(-((t - tp) / .3) ** 2); cam = np.array([float(cx(zc)) - 1.2, 1.7, zc]); mal = p + [0, .8, 0]
    b = Bild(cam, mal, .12 * math.sin(t * 3), 1.0 + .5 * ss(abs(t - tp) * 1.2), KD, KL, t=t); b.bfok = float((p - b.pos) @ b.fw); b.tk, b.DIS = (.040, 3.2) if ELD else (None, 1.); b.himmel(GULD, .2); b.rita(KANT); b.rita(tf(plan_(t * 47, math.sin(t * 15) * 2), R @ rz(sv), p)); im = b.klar(.25); return rader(skaka(im, 52 * math.exp(-((t - tp) / .22) ** 2) + 5, t), T_[4], t, .04)
LUT = .27; lh = lambda X, Z: np.asarray(Z, float) * LUT + nss(10, 11.8, np.abs(X) + 1.6 * np.sin(np.asarray(Z) * .16)) * 5.5 + nss(18, 20, np.abs(X) + 1.6 * np.sin(np.asarray(Z) * .13 + 2)) * 6.5 + .16 * np.sin(np.asarray(X) * .5) * np.cos(np.asarray(Z) * .4)
def _slutt():
    x0 = lambda z: 0 * np.asarray(z, float); lj = lambda x, z: pol(x, z, .42, .09, 3, (1.18, 1.08, .92), (.62, .46, .72)); ms = [mark(lh, lambda X, Y, Z: hx("e8a450") * lj(X, Z), -50, 50, -54, 96, 2.0, BERGM, klippa=("2c1c54", "c47c9c")), stig(x0, -50, 92, 2.8, lh, 1.8, ("e8b478", "a87048"), lj=lj)]
    for i in range(16): x = (1 if i % 2 else -1) * (15.4 if i % 4 < 2 else 25); z = i * 6 - 40; ms.append(tf([lambda: eldtrad(6 + i % 3, s=i), lambda: svamp(5, 3.4, FAR[i % 3]), lambda: pelare(7, .9)][i % 3](), ry(i), (x, pa(lh, x, z) - .5, z)))
    for i in range(6): x = -4.9; z = i * 11 - 28; ms.append(tf(pelare(4.6, .62), None, (x, pa(lh, x, z) - .1, z)))
    for i in range(12): x = (1 if i % 2 else -1) * _R.uniform(5, 9); z = _R.uniform(-32, 24); ms.append(tf(sten(_R.uniform(.5, 1.1), "7c5c98", i % 9), ry(i), (x, pa(lh, x, z), z)))
    ms.append(berg([(26, 52, -62, 0, 100), (34, 66, -20, 6, 140), (30, 54, 26, 6, 138), (28, 50, 68, 0, 110), (28, 46, -96, -10, 44), (26, 44, 104, -10, 66), (34, 54, -100, -20, -20), (34, 54, 108, -20, -10)], ("342868", "a86ca0", "ffc49c"))); return cat(*ms, spridd(40, -8, 9, -34, 26, lh, lambda x, z: np.abs(x) > 3.6, 11, .3, .55, "7a5420", "e8c860"))
LB = _slutt(); ST = np.random.default_rng(6).uniform(-1, 1, (60, 3))
def s5(t, D):
    ln = SLAG; z = -30 + 37.5 * ut(t / D * 1.15); u = max(0, t - ln); hj = (ln - t) * 7 if t < ln else 1.7 * abs(math.sin(u * 6.2)) * math.exp(-2.4 * u); y = pa(lh, 0, z) + 1.58 + hj; p = np.array([0, y, z]); pi = -LUT * ss((t - ln * .5) / .5) + .14 * math.sin(t * 15) * math.exp(-2 * u) * (t > ln); sq = 1 - .16 * math.exp(-9 * (u % .507)) * math.exp(-1.6 * u) * (t > ln)
    b = Bild((6.9 - .9 * t, y + 2.7, z + 12.5 - 3.0 * t), p + [0, 2.0, 0], .05, 1.35, NOLL, ((.50, .62, .56), "ffe0b0", "8886d4"), t=t); b.himmel(GULD, 2.8); b.LYFT = -.10; b.tk, b.DIS = (.030, 2.2) if ELD else (None, 1.); b.rita(LB); b.blob((0, pa(lh, 0, z) + .16, z), 3.4 / (1 + hj * .5), .60 / (1 + hj * .3), (0, 1, -LUT)); m = plan_(t * 40, math.sin(t * 11) * 2 * math.exp(-u)); b.rita(tf((m[0] * [2 - sq, sq, 1], *m[1:]), rx(pi) @ rz(.18 * math.sin(t * 11) * math.exp(-1.5 * u)), p))
    if t > ln:
        for i in range(44):
            t0 = ln + (i // 11) * .17; q = t - t0
            if 0 < q < .75: zz = -30 + 37.5 * ut(t0 / D * 1.15); r = ST[i]; P = np.array([r[0] * 1.2 + r[0] * 5 * q, pa(lh, 0, zz) + .3 + (2 + 2 * r[1]) * q * 2 - 2 * q * q, zz + r[2] * 3 * q]); b.rita(tf(klot(.75 * (1 - q / .75) * (.5 + q * 1.6) + .03, mx("f4d0a0", "a87870", abs(r[2])), SLAT, 6, 4), ry(i + q * 4) @ rz(q * 5), P), False)
    return rader(skaka(b.klar(.25), 44 * math.exp(-5 * u) * (t > ln) + 4, t), T_[5], t, .04)
# ---------- ceremonin
def _hydda(): v = hx("b07044"); return tf(cat(lat([(2.75, -.1), (2.55, .9), (2.5, 2.5)], 12, lambda k, A: fm(v * [.45, .40, .60], v, k) * (1 + .07 * np.cos(A * 6))[..., None], STEN), *[lat([(3.7 - q * .98, 2.0 + q * .85), (3.3 - q * .95, 2.6 + q * .85), (2.1 - q * .6, 3.7 + q * .75)], 14, lambda k, A: fm("4c2c1c", "e0a850", k), HALM, lambda r, y, A, q=q: (r * (1 + .05 * np.cos(A * 7 + q)), y), lambda k, A: np.stack([A * 1.3, k * 1.4, k], -1)) for q in range(3)], lat([(.75, 5.2), (.4, 5.8), (0, 6.6)], 8, lambda k, A: fm("c87a30", "ffe08a", k), HALM), lys(tri([(-.55, .02, -2.72), (.55, .02, -2.72), (.55, 1.6, -2.62), (0, 2.05, -2.60), (-.55, 1.6, -2.62)], ["ffb040", "ffb040", "fff4b0", "fff8d0", "fff4b0"])), *[lada(.22, 2.0, .34, "8a4a38", .8, (k * .72, .95, -2.72), TRA) for k in (-1, 1)], tf(lada(1.9, .26, .4, "a85a40", .9, mat=TRA), rz(.04), (0, 2.08, -2.65)), *[lys(tf(tri([(-.24, -.24, 0), (.24, -.24, 0), (.24, .24, 0), (-.24, .24, 0)], ["ffb040", "ffb040", "fff0a0", "fff0a0"]), ry(k * .72), (k * 1.80, 1.5, -2.0))) for k in (-1, 1)]), None, (0, 0, 8.2))
NL = ((.10, .55, -.80), "ffc890", "7078d0"); NGL = cat(NGL0, _hydda(), *[tf(cat(ror((0, -.1, 0), (.04, 1.35, 0), .08, "8a5038", TRA, 5, .07), lat([(.08, 1.25), (.21, 1.42), (.23, 1.58), (0, 1.50)], 7, lambda k, A: fm("4a2c50", "a868a0", k)), lat([(.10, .95), (.13, 1.0), (.10, 1.05)], 6, "ffc83a")), rz(.06 * math.sin(i * 3)), (x, pa(glh, x, z), z)) for i, (x, z) in enumerate(FKL)])
OFF = cat(*[tf(svamp(hh, bb, FAR[k]), ry(rr * 9) @ rz(rr), (x, .16, z)) for hh, bb, k, rr, x, z in ((1.8, 1.1, 0, .06, 0, 0), (1.2, .8, 1, .2, -.68, .1), (1.3, .8, 2, -.2, .70, 0), (.85, .6, 3, .1, -.30, -.6), (.8, .5, 1, -.1, .45, -.55))])
def laga(b, x, y, z, fl, t, i=0): b.rita(lys(tf(lat([(0, 0), (.20, .12), (.25, .32), (.13, .62), (0, 1.05)], 6, lambda k, A: np.array([hx("fffbd0"), hx("ffe870"), hx("ffb030"), hx("ff6a20"), hx("e83818")])[np.rint(k[:, 0] * 4).astype(int)][:, None] * np.ones(3), 0, lambda r, y_, A: (r * (1 + .22 * np.sin(A * 2 + y_ * 6 - t * 15 + i)), y_)), rz(.18 * math.sin(t * 9 + i)) @ ry(t * 3 + i), (x, y, z), fl)), False); b.glod((x, y + .4, z), 2.0 * fl, "ff8a30", .30)
EXTRA = []      # berättelsen kan lägga in egna figurer i ceremonin
def s6(t, D):
    a = -.45 + .5 * t / D; r = 8.8 - 1.7 * ss(t / D); b = Bild((r * math.sin(a), 2.0 + .3 * t, -r * math.cos(a)), (0, 2.25, 0), .02, 1.45, NOLL, NL, t=t); b.himmel(NATT, t * .03); b.rita(NGL); BIO and b.lampor.extend([[x, 2.1 + .05 * math.sin(t * 11 + x), z, 3.2, 1.35, .35, 2.4 + .3 * math.sin(t * 13 + z * 3)] for x, z in FKL] + [[0, 1.5, -.3, .5, 1.5, 2.6, 1.2], [0, 1.4, 4.2, 3., 1.5, .5, 1.6]]); tn = kl((t - .1) / (D * .7)) * 8; pu = 1 + .05 * math.sin(t * 2 * math.pi / SLAG); b.rita((OFF[0] * [2 - pu, pu, 2 - pu], OFF[1] * (1 + .09 * tn), *OFF[2:])); b.glod((0, 1.1, -.2), 1.6 + .2 * tn, "38c8ff", .05 * tn); b.glod((0, 1.3, 5.2), 3.4, "ffc060", .22)
    w = ss(tn / 8); [b.blob((x, .28, z), .6) for x, z in ((-1.9, .3), (2.0, .4))]; b.blob((0, .20, 0), 1.3, .4); b.rita(tf(ton(aventyrare(t, (rx(-1.0 - 1.1 * w) @ rz(-.5), rx(.5)) and ((rx(-.9 - 1.3 * w) @ rz(-.45), rx(.5)), (rx(-.9 - 1.3 * w) @ rz(.45), rx(.5))), ogon=1.0 + .4 * w, mun=.4 + .7 * w), [1.05, .90, .92]), ry(-.95), (-1.9, .24 + .04 * math.sin(t * 12), .3)))
    for g in EXTRA: g(b, t)
    if not EXTRA: b.rita(tf(ton(agent(0, 0, .0, -.4 + .15 * math.sin(t * 4), armar=((rx(-1.15) @ rz(.55), rx(-1.0) @ rz(.9)), (rx(-1.15) @ rz(-.55), rx(-1.0) @ rz(-.9))), vaska=False, bryn=.45, ogon=.42, mun=0), [1.05, .90, .92]), ry(1.05), (2.0, .24, .4)))
    for i, (x, z) in enumerate(FKL):
        q = kl((t - .1 - i * D * .7 / 8) / .12)
        if q > 0: laga(b, x + .04, pa(glh, x, z) + 1.5, z, q * (1 + .16 * math.sin(t * 23 + i * 2)) + .9 * math.exp(-9 * (t - .1 - i * D * .7 / 8)), t, i)
    n = 50; f = np.arange(n) * 2.4; hh = (np.arange(n) * .37 + t * 1.3) % 6; b.gnistor(np.stack([np.sin(f + t) * (.6 + hh * .35), .6 + hh, np.cos(f + t) * (.6 + hh * .35)], 1), .12, SPK[:n], tn / 8); return rader(b.klar(.35), T_[6], t, .04)
RI, SE = 64, 24; PAL = np.array([hx(c) for c in ("e02878", "f07020", "f8c030", "28b068", "2080e8", "6030d0")]); SVV = [svamp(1.4, 1.1, f) for f in FAR]
def s7(t, D):
    if ELD: Bild.ELD = False
    try: return s7_(t, D)
    finally: Bild.ELD = ELD
def s7_(t, D):
    f = t * 13 + 4.5 * t * t; an = np.arange(SE + 1) / SE * 2 * math.pi; st = .85; zz = np.arange(RI + 1) * st * (1 + np.arange(RI + 1) * .010) - f % st - 1; k0 = math.floor(f / st); w = (zz + f); ce = np.stack([1.7 * np.sin(zz * .11 + t * 1.6), 1.7 * np.cos(zz * .09 + t * 1.2)], 1); c0 = np.array([1.7 * math.sin(t * 1.6), 1.7 * math.cos(t * 1.2)]); tw = w * .075 + t * .6; ra = 3.2 + .5 * np.sin(w * .62) + .25 * np.sin(w * 1.9); fl = 1 + .10 * np.cos(an * 6); A = an[None] + tw[:, None]; P = np.stack([ra[:, None] * fl[None] * np.cos(A) + ce[:, :1] - c0[0], ra[:, None] * fl[None] * np.sin(A) + ce[:, 1:] - c0[1], np.repeat(zz[:, None], SE + 1, 1)], -1)
    i, j = np.indices((RI + 1, SE + 1)); j = j % SE; id_ = i + k0; blad = np.abs(j % 8 - 4); mo = (id_ // 2 + blad) % 6; C = PAL[mo] * np.where((id_ + blad) % 2, 1.10, .48)[..., None]; C[(j % 4 == 0) & (id_ % 4 == 0)] = hx("fffbe0"); C = C * (1 + .28 * np.sin(id_ * .8 - t * 12))[..., None]; b = Bild((0, 0, 0), (0, 0, 5), .35 * math.sin(t * 1.3), .95 + .30 * ss(t / D), ("fff4cc", 0, 0), ((.2, .7, -.7), "fff0d0", "a098e0"), t=t); fg = np.clip((zz - 14) / 34, 0, 1)[:, None, None]; vv = lys(yta(P, C * (1 - fg) + hx("fff4cc") * fg, SLAT, None, True)); yk = vv[1].max(-1, keepdims=True).argmax(1)[:, None]; hel = np.take_along_axis(vv[1], np.repeat(yk, 3, 2), 1); b.rita((vv[0], (.40 * hel + .60 * vv[1]) if not ELD else np.minimum(vv[1], 1) ** 1.25 * .80, *vv[2:]), False); b.SKARPA = 1.6 if ELD else 1.
    for n in range(8): z = (n * 6.0 - f * .9) % 46 + .8; g = n * 2.4 + t * .8; e = np.array([1.7 * math.sin(z * .11 + t * 1.6) - c0[0], 1.7 * math.cos(z * .09 + t * 1.2) - c0[1], z]); b.rita(tf(SVV[n % 4], rz(g + math.pi / 2 + t) @ rx(t * 2 + n), e + [1.9 * math.cos(g), 1.9 * math.sin(g), 0]), False)
    zf = 6.6 - 1.5 * ss(t / D) + .3 * math.sin(t * 4); sv = lambda q: math.sin(t * 7 + q); fig = aventyrare(t, ((rz(-1.5 + .3 * sv(0)), rz(-.4)), (rz(1.5 + .3 * sv(1)), rz(.4))), ((rx(.5 * sv(2)) @ rz(-.4), rx(-.5)), (rx(.5 * sv(4)) @ rz(.4), rx(-.5))), ogon=1.5, mun=1.3, blick=(math.sin(t * 9), math.cos(t * 9))); fig = tf(ton(fig, .02) if ELD else fig, t=(0, -1.1, 0)); b.rita(tf(fig, rz(.5 * math.sin(t * 2.2) + .2) @ ry(.6 * math.sin(t * 1.9)) @ rx(-.25), (.25 * math.sin(t * 3), -.75 + .25 * math.cos(t * 2.6), zf), 1.15), False)
    Q = np.random.default_rng(2).uniform(-1, 1, (70, 3)); z = (Q[:, 2] * 20 + 20 - f * 1.6) % 40 + .5; b.gnistor(np.stack([Q[:, 0] * 2.6, Q[:, 1] * 2.6, z], 1), .12, hx("ffffff"), .9); im = b.klar(.3); im = blixt(im, .9 * math.exp(-7 * t) + ss((t - D + .22) / .22) * .95, (225, 250, 255)); return rader(im, T_[7], t, .06)
# ---------- busken
plh = lambda X, Z: .14 * np.sin(np.asarray(X) * .5) * np.cos(np.asarray(Z) * .4) + nss(11, 12.6, np.asarray(Z, float) + 2 * np.sin(np.asarray(X) * .3)) * 3.2 + nss(20, 22, np.asarray(Z, float)) * 4
PLA = cat(mark(plh, lambda X, Y, Z: hx("4cac34") * pol(X, Z, .46, .16, 11), -34, 34, -10, 44, 1.6, klippa=("28245c", "8c84b0")), *[tf([lambda: eldtrad(6 + x % 3, s=x), lambda: gran(8, "0c4840", "50b058"), lambda: pelare(6.5, .8)][x % 3](), ry(x), (x * 3.4 - 17, pa(plh, x * 3.4 - 17, 15), 15 + (x % 2) * 3)) for x in range(11)], *[tf(sten(q, "6c6c94", i), ry(i), (x, .05, z)) for i, (x, z, q) in enumerate(((-3.4, 1.8, .55), (-2.2, -.6, .3), (3.6, 2.4, .8), (3.0, -.9, .34)))], berg([(20, 34, -34, 0, 70), (26, 46, 0, 0, 84), (20, 36, 34, 0, 74)], ("2c2c60", "68688c", "d8cc94")), spridd(46, -6, 6, -3.4, 8, plh, lambda x, z: x < 99, 21), blom(20, -5, 5, -3, 6, plh, lambda x, z: x < 99, 22, .12)); BU = tf(buske(1.35, "124c2c", "78c83c"), None, (1.0, .1, .6))
def s8(t, D):
    b = Bild((-.3 + .5 * ss(t / D), 1.45, -5.2 + .5 * ss(t / D)), (.10, 1.85, 0), 0, 1.36, NOLL, ((-.42, .55, -.72), "ffe8b8", "8c90c8"), t=t); b.himmel(DAG, .1); b.LYFT = -.07; b.tk, b.DIS = (.030, 2.) if ELD else (None, 1.); b.rita(PLA); b.blob((1.0, .12, .55), 1.9, .5); hopp = 1.75 * SLAG; x = -3.8 + 4.8 * kl(t / hopp); q = t - hopp; fl = lambda k: math.sin(t * 34 + k)
    if q < .2: flyg_ = q > -.24; b.blob((x, .12, .75), .6, .6 - .35 * flyg_); b.rita(tf(agent(t * 25, 1.15 if not flyg_ else .3, .10, 1.0 if not flyg_ else .5, armar=((rx(-2.5 + .35 * fl(0)) @ rz(-.3), rx(.4)), (rx(-2.5 - .35 * fl(0)) @ rz(.3), rx(.4))), vaska=False, glas=None, ogon=1.5, bryn=-.45, mun=1.3, tryck=1 + .10 * math.sin(t * 25) + .12 * flyg_), rz(-.10 - .5 * flyg_) @ ry(-1.15), (x, .1 + 1.7 * math.sin(math.pi * kl((q + .24) / .46)) * flyg_ - max(0, q) * 7, .75)))
    sk = .16 * math.sin(t * 46) * (q > .1) * (.35 + .65 * (math.sin(t * 11.7) > -.1)); b.rita((BU[0] + np.stack([BU[0][..., 1] * sk, np.abs(BU[0][..., 1] * sk) * .6, BU[0][..., 1] * 0], -1), *BU[1:]))
    if q > .2: u = q - .2; hy = 1.75 + max(0, 2.2 * math.sin(min(math.pi, u * 3.4))) + abs(sk) * 1.5; b.rita(tf(HATT, ry(u * 11 * (u < .92)) @ rz(.6 * math.sin(u * 12) * math.exp(-u)), (1.0, hy - .15, .35), 1.0))
    if q > 1.0 and not ELD:      # två ögon tittar fram
        o = fj((q - 1.0) / .3, 6, 12) * (.12 if .28 < (q % .62) < .34 else 1)
        for k in (-1, 1): an = np.linspace(0, 6.283, 10)[:-1]; E = np.array([1.0 + k * .19, 1.18 + abs(sk) * .4, -.55]); b.rita(tf(cat(tri([(.15 * math.cos(a), .19 * o * math.sin(a), 0) for a in an], "ffffff", LYS), tri([(.065 * math.cos(a) - .03, .09 * o * math.sin(a), -.03) for a in an], "1c1230", LYS)), None, E), False)
    if q > .3 and not ELD:
        for i in range(10):
            u = (q - .3 - i * .11) % 1.1 / 1.1
            if q - .3 - i * .11 > 0: b.rita(tf(klot(.24 * math.sin(math.pi * u) + .02, mx("d8f078", "80b048", u), SLAT, 6, 4), ry(i + u * 3), (1.0 + 1.5 * math.sin(i * 2.1) * (.5 + u), 1.0 + 1.7 * u, .2 + .5 * math.cos(i * 1.3))), False)
    return rader(b.klar(.15), T_[8], t, .04, steg=2 * SLAG)
# ---------- labbet
def kolv(fa, ni=.55): fa = hx(fa); g = hx("d4ecff"); return cat(lat([(.0, 0), (.42, .0), (.50, .07), (.44, .20), (.30, ni), (0, ni + .01)], 9, lambda k, A: fm(fa * .62, np.minimum(fa * 1.2 + .06, 1.15), k) * (1 + .10 * np.cos(A * 2 + 2))[..., None], 19 if ELD else SLAT), lat([(.30, ni), (.13, .98), (.12, 1.20), (.18, 1.27), (.17, 1.33), (.10, 1.31)], 9, lambda k, A: mx(g, fa, .22) * (.85 + .25 * np.cos(A * 2 + 2))[..., None], 19 if ELD else SLAT))
def _rum():
    g = mark(lambda X, Z: 0 * X, lambda X, Y, Z: hx("6c68b0") * pol(X, Z, .34, .20, 1, (1.25, 1.02, .78), (.44, .48, .92)), -15, 15, -10, 4, 1.25, TEGEL); x, y = np.meshgrid(np.linspace(-15, 15, 21), np.linspace(0, 20, 14)); C = fm("4c4c94", "14143c", nss(2, 9, y)) * (1 + np.exp(-((x - 1.5) ** 2 + (y - 3.6) ** 2) / 9)[..., None] * np.array([1.0, .62, .30]) + np.exp(-((x + 3.6) ** 2 + (y - 3) ** 2) / 5)[..., None] * np.array([.5, .30, .2])); w_ = yta(np.stack([x, y, 0 * x + 4], -1), C, TEGEL, np.stack([x, y, 0 * x], -1)); w_ = (*w_[:2], np.broadcast_to(np.array([0, 0, -1.]), w_[2].shape).copy(), *w_[3:]); ms = [g, w_, lada(7.8, .24, 1.9, "a85c2c", .97, (0, 1.05, 0), TRA, "8a4030"), lada(7.0, .30, .10, "a85a34", 1, (0, .84, -.75), TRA), *[lada(.30, 1.0, .30, "a05838", .8, (x_, .5, z), TRA) for x_ in (-3.4, 3.4) for z in (-.6, .6)], *[tf(lada(4.6, .16, .7, "9c5830", 1, mat=TRA), rz(r), (x_, y_, 3.55)) for x_, y_, r in ((-3.4, 2.4, .015), (-3.4, 3.6, -.02), (4.3, 2.4, .0))]]
    ms += [tf(kolv(("ff5fb0", "5fe0a0", "ffc04a", "5fb8ff")[i % 4]), rz(_R.uniform(-.06, .06)), (-5 + (i % 4) * 1.0, 2.48 + 1.2 * (i // 4), 3.5), .74) for i in range(8)] + [tf(lada(.24, _R.uniform(.5, .8), .45, ("d84a5a", "4a7ad8", "f0b040", "5ab888", "9a5ad0")[i % 5], .95), rz(_R.uniform(-.08, .08)), (2.8 + i * .28, 2.78, 3.5)) for i in range(9)] + [tf(svamp(.75, .55, FAR[3], seg=8), None, (5.9, 2.48, 3.4)), tf(lada(1.2, .9, .05, "f4ecd4", 1), rz(.07), (-1.0, 4.4, 3.9)), tf(lag_(.30, (0, 0, 0), .9, ("c83048", "e8503a"), "ff9a50"), rz(.07), (-1.0, 4.42, 3.85))]; return cat(*ms)
RUM = _rum(); KLO = cat(tf(lat([(0, .03), (.86, .03), (.90, .16), (1.08, .16), (1.12, .05), (1.08, 0)], 16, lambda k, A: np.where((k > .30)[..., None], fm("a8582c", "ffd050", .5 + .5 * np.sin(A)), hx("fff6dc")), SLAT), rx(-math.pi / 2)), *[tf(lada(.07 if k % 3 else .11, .18, .04, "3a2060"), rz(k * math.pi / 6), (.70 * math.sin(-k * math.pi / 6), .70 * math.cos(k * math.pi / 6), -.08)) for k in range(12)], *[tf(klot(.22, "ffd050", SLAT, 7, 4), None, (k * .62, 1.05, 0)) for k in (-1, 1)])
def s9(t, D):
    a = -.34 + .54 * ss(t / D); b = Bild(((6.3 - .55 * t) * math.sin(a), 2.4, -(6.3 - .55 * t) * math.cos(a)), (.1, 2.70, .8), .03 * math.sin(t * 2), 1.45, ("14143c", 0, 9), ((-.30, .50, -.80), "ffdca8", "8484cc"), t=t); b.rita(RUM); ELD and b.lampor.extend([[.1, 3.3, 2.7, 3.0, 1.6, .7, 26.0 + .5 * math.sin(t * 13)], [-3.8, 2.0, 2.6, 3., 1.4, .5, 7.], [4.6, 2.0, 2.6, 3., 1.4, .5, 5.]]); sh = math.sin(t * 24); v = 10 * t + 7 * t * t; b.rita(tf(cat(KLO, *[tf(lada(tj, l, .05, "e8443a" if l > .6 else "3a2060", .5), rz(-q), (l * .42 * math.sin(q), l * .42 * math.cos(q), -.14 - .03 * (l > .6))) for q, l, tj in ((v, .74, .09), (v / 12, .50, .13))]), rz(.10 * math.sin(t * 38) * kl(t / D)), (1.9, 4.3, 3.7), 1.15))
    P = tf(kolv("6cff9a"), rz(.3 * sh) @ rx(-1.4), (0, -.22, -.1), .55); b.rita(tf(agent(0, 0, .06 * math.sin(t * 3), .45 * math.sin(t * 5), .06 * sh, armar=((rx(-1.75 + .30 * sh) @ rz(-.25), rx(-.7)), (rx(-1.75 - .30 * sh) @ rz(.25), rx(-.7))), hatt=False, vaska=False, rockv=True, glas=None, ogon=1.15 + .25 * kl(t / D), bryn=-.2 + .5 * (t > D * .5), mun=.7, tryck=1 + .03 * sh), None, (.05, .30, .95), 1.32))
    for i, (x, fa, s) in enumerate(((-2.7, "5cff9a", 1.25), (-1.35, "ff6fc8", .95), (1.45, "ffd04a", 1.0), (2.8, "5cd0ff", 1.3))):
        pu = 1 + .06 * math.sin(t * 14 + i * 2) * (1 + t); b.rita(tf(kolv(fa), ry(i) @ rz(.05 * math.sin(t * 17 + i) * kl(t)), (x, 1.17, -.35), s * pu)); b.glod((x, 1.6, -.9), 1.15 * s, fa, .20 + .08 * math.sin(t * 9 + i))
        for j in range(5): u = (t * (1.1 + .3 * i) + j * .2 + i * .13) % 1; b.rita(tf(klot(.15 * s * (1 - u * .6), mx(fa, "ffffff", .35), SLAT, 6, 4, fa), ry(j), (x + .16 * math.sin(j * 2 + t * 6), 1.17 + 1.3 * s + 1.7 * u, -.35)), False)
    kn = D - SLAG; im = b.klar(.3); im = skaka(im, 30 * (t - kn) / SLAG, t) if t > kn else im; return rader(im, T_[9], t, .04, steg=.75 * SLAG)
# ---------- molekylen (psilocybin: indolring, fosfatgrupp på 4, dimetylaminoetyl på 3)
AT = [("C", 0, 1), ("C", -.866, .5), ("C", -.866, -.5), ("C", 0, -1), ("C", .866, -.5), ("C", .866, .5), ("C", 1.817, .809), ("C", 2.405, 0), ("N", 1.817, -.809), ("O", 0, 2), ("P", -.85, 2.55), ("O", -1.65, 3.1), ("O", -1.5, 1.7), ("O", -.35, 3.45), ("C", 2.15, 1.78), ("C", 3.13, 1.99), ("N", 3.45, 2.95), ("C", 4.4, 3.2), ("C", 2.75, 3.68)]
BI = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (5, 6), (6, 7), (7, 8), (8, 4), (0, 9), (9, 10), (10, 11), (10, 12), (10, 13), (6, 14), (14, 15), (15, 16), (16, 17), (16, 18)]; AF = {"C": ("8a5ce0", .40), "N": ("38c0ff", .46), "O": ("ff4a5a", .46), "P": ("ffb82a", .60)}; AR_ = np.random.default_rng(12).normal(0, 1, (19, 3)); AR_ /= np.linalg.norm(AR_, axis=1)[:, None]; KUL = {k: klot(r, c, 19 if ELD else SLAT, 9, 6) for k, (c, r) in AF.items()}
aph = lambda X, Z: -3.3 + .16 * np.sin(np.asarray(X) * .4) * np.cos(np.asarray(Z) * .35) + nss(9, 10.6, np.abs(X) + 1.5 * np.sin(np.asarray(Z) * .3)) * 2.6 + nss(17, 19, np.abs(X)) * 3 - nss(14, 30, np.asarray(Z, float)) * 9; _al = lambda x, z: x < 99
APL = cat(mark(aph, lambda X, Y, Z: hx("48b43c") * pol(X, Z, .48, .12, 6), -40, 40, -13, 36, 1.6, klippa=("2c3468", "a8b0d0")), berg([(24, 42, -34, -12, 56), (30, 58, -6, -12, 70), (24, 44, 22, -12, 58), (30, 54, 50, -12, 72), (28, 50, -64, -12, 74), (18, 30, 6, -12, 48)], ("3044a0", "7c98dc", "ffffff")), *[tf(gran(7 + i % 4, "0c4840", "58bc50") if i % 3 else eldtrad(7, s=i), ry(i), ((1 if i % 2 else -1) * (11.5 + (i % 4) * 2), pa(aph, (1 if i % 2 else -1) * (11.5 + (i % 4) * 2), i * 1.7 - 4), i * 1.7 - 4)) for i in range(10)])
def _stuga(): return tf(cat(lada(3.0, 1.7, 2.6, "f8ecd8", 1, (0, .85, 0), SLAT, "c8a890"), lada(3.1, 1.0, 2.7, "b8683c", 1, (0, 2.1, 0), TRA, "7a3c2c"), *[tf(lada(2.5, .20, 3.5, "d84a38", 1, mat=TRA, bot="8a2434"), rz(k * -.62), (k * .95, 3.05, 0)) for k in (-1, 1)], *[tri([(x - .3, .7, -1.32), (x + .3, .7, -1.32), (x + .3, 1.35, -1.32), (x - .3, 1.35, -1.32)], ["ffd060", "ffd060", "fff4b0", "fff4b0"], LYS, .01) for x in (-.8, .8)]), ry(.5), (-6.2, -3.2, 7.5), 1.15)
APT = cat(*([] if ELD else [_stuga()]), spridd(50, -9, 9, -8, 12, aph, _al, 31), blom(44, -8, 8, -7.5, 9, aph, _al, 24, .13, ("ff70b8", "ffffff", "ffc030", "6a8aff")))
def s10(t, D):
    b = Bild((2.0 * math.sin(t * .6 - .5), .2, -10.4 + .6 * t), (0, .9, 0), .02, 1.42, NOLL, ((-.48, .60, -.64), "fff0d0", "8490dc"), t=t); b.himmel(ALP, .1); b.tk, b.SKARPA, b.LYFT, b.SKIVA = (.0035, .35, -.16, .17) if ELD else (None, 1., 0, 0); b.rita(APL).rita(APT); b.blob((-2.5, pa(aph, -2.5, -.6) + .06, -.6), 1.0); b.blob((.2, pa(aph, .2, 0) + .06, 0), 2.2, .35); R = ry(.55 * math.sin(t * 1.5 - .6)) @ rx(.12 * math.sin(t * 2)); sn = 2 * SLAG; hit = t - sn; P = []
    for i, (e, x, y) in enumerate(AT): q = ss((t - .02 - i * .022) / (sn - .46)); q = q ** 1.5; P.append(np.array([x - .95, y - 1.05, 0]) * .92 + AR_[i] * 15 * (1 - q) * [1, 1, .5])
    pu = 1 + .22 * math.exp(-6 * hit) * math.cos(hit * 16) * (hit > 0); P = (np.array(P) @ R.T) * pu + [.2, 1.55, 0]; w = ss(hit / .12) if hit > 0 else 0; hp = abs(math.sin(hit * 2 * math.pi / SLAG)) * .22 * (hit > 0)
    b.rita(tf(forskare(t, ((rx(-1.0 - 1.9 * w) @ rz(-.35), rx(-.3)), (rx(-1.0 - 1.9 * w) @ rz(.35), rx(-.3))), mun=.5 + .8 * w, ogon=1.0 + .35 * w, bryn=-.10 - .3 * w), ry(.25 * math.sin(t * 3)), (-2.5, pa(aph, -2.5, -.6) + hp, -.6), 1.5))
    if hit > -.06:
        for a, c in BI: b.rita(ror(P[a], P[c], .13, "fff0d8", SLAT, 5))
    for i, (e, x, y) in enumerate(AT): b.rita(tf(KUL[e], ry(t * 2 + i), P[i], pu))
    if hit > 0: n = 60; a = np.arange(n) * 2.399; r = 9 * ut(hit / .9) * (.4 + .6 * (np.arange(n) % 7) / 6); b.gnistor(np.stack([np.cos(a) * r, np.sin(a) * r + 1.6, np.full(n, .5)], 1), .38, SPK[:n], (1 - kl(hit / 1.0))); b.glod((0, 1.6, 1), 6, "fff0a0", .6 * math.exp(-3 * hit))
    im = b.klar(.2); im = blixt(im, .85 * math.exp(-8 * t) + (.7 * math.exp(-9 * hit) if hit > 0 else 0)); im = skaka(im, 26 * math.exp(-6 * hit) if hit > 0 else 0, t); rader(im, T_[10], t, .04)
    if hit > 0: lagg(im, PSI, 515, 1400, kl(hit / .05), 1 + (.05 if ELD else 1.1) * math.exp(-11 * hit), 0 if ELD else -.03, True)
    return im
SK = np.random.default_rng(21); SKN = 34; SKA = SK.uniform(0, 6.283, SKN); SKV = SK.uniform(2.5, 7, SKN); SKS = SK.uniform(-1, 1, (SKN, 3)); BIT = tri([(-1, -.6, 0), (.9, -.8, 0), (.2, 1, 0)], ["ff2a4a", "ff5a5a", "ffb0a0"], LYS, .12)
def s11(t, D):
    kr = 3 * SLAG; hit = t - kr; u = max(0, hit); q = ss((t - 4 * SLAG) / (D - 4 * SLAG)); a = -.25 + .10 * t + .25 * q; r = 10.8 + 3.2 * q; b = Bild((r * math.sin(a), 2.2 + 3.2 * q, -r * math.cos(a)), (0, 4.0 + .5 * q, 0), .02 * math.sin(t), 1.42, t=t, ljus=LJ, dimma=NOLL); glanta(b, t, 1.15 * math.exp(-3 * u) * (hit > 0)); M = np.array([0, 3.5, 0])
    # CIA:s man försöker styra svampen och blåser iväg
    if hit <= 0: k = t / kr; b.rita(tf(agent(0, 0, .15, .1, armar=((rx(-1.6 + .1 * math.sin(t * 40)), rx(-.2)), (rx(-1.6 - .1 * math.sin(t * 40)), rx(-.2))), vaska=False, glas=None, ogon=.8 + .7 * k, bryn=.3 - .7 * k, mun=.9 * k, tryck=1 + .04 * math.sin(t * 40) * k), ry(math.pi - .5), (-1.9, pa(glh, -1.9, -4.2), -4.2)))
    elif u < 1.5: p = np.array([-1.9 - 6 * u, 1.0 + 9 * u - 6.5 * u * u, -4.2 - 1.0 * u]); fi = tf(agent(0, 0, armar=((rx(-2.6) @ rz(-.7), rx(0)), (rx(-2.6) @ rz(.7), rx(0))), hatt=False, vaska=False, glas=None, ogon=1.5, bryn=-.5, mun=1.3), t=(0, -1, 0)); b.rita(tf(fi, rz(u * 9) @ ry(.6), p)); b.rita(tf(HATT, rz(-u * 12), p + [1.2 * u, 1.6 + 2.2 * u, 0]))
    if hit > 0:
        for i in range(SKN):
            if u < 1.4: d = np.array([math.cos(SKA[i]), math.sin(SKA[i]), -.9 + .5 * SKS[i, 0]]); b.rita(tf(BIT, rz(u * 9 * SKS[i, 1]) @ ry(u * 8 * SKS[i, 2]), M + d * (2 + SKV[i] * u * 1.3) + [0, -4 * u * u, -2], .42 * (1 - u / 1.5)), False)
        n = 200; g = np.arange(n) * 2.399; el = np.arcsin(np.linspace(-.25, 1, n)); rr = (1.5 + 13 * ut(u / 2.6)) * (.45 + .55 * ((np.arange(n) * 7) % 11) / 10); b.gnistor(M + np.stack([np.cos(el) * np.cos(g) * rr, np.sin(el) * rr * .8 + .4 * np.sin(t * 2 + g), np.cos(el) * np.sin(g) * rr], 1), .22 + .09 * np.sin(t * 9 + g), SPK[np.arange(n) % 70], min(1., 1.3 - u * .15)); b.glod(M, 4 + 14 * ut(u), "ffd060", .75 * math.exp(-1.6 * u))
        for k in range(20):
            aa = k / 20 * 6.283; R_ = 2 + 17 * ut(u / 1.2)
            if u < 1.2: b.glod((R_ * math.cos(aa), .4, R_ * math.sin(aa)), 1.6, "ffe08a", .6 * (1 - u / 1.2))
    im = b.klar(.35)
    if hit <= 0: x, y, _z = b.proj(M); k = t / kr; sikte(im, x + 70 * k * math.sin(t * 38) + 30 * math.sin(t * 7), y + 55 * k * math.cos(t * 31), 215 + 80 * k * math.sin(t * 27), t * 5 * math.sin(t * 9))
    im = blixt(im, .9 * math.exp(-6 * hit) if hit > 0 else 0, (190, 240, 255)); im = skaka(im, 38 * math.exp(-4 * hit) if hit > 0 else 6 * t, t); by = 4 * SLAG + .02; rader(im, T_[11], t, .05, by); rader(im, T_[12], t, by + .05)
    if t > 5 * SLAG: g = ss((t - 5 * SLAG) / .3); lagg(im, LOG, 80, 1325, g); lagg(im, KAL, 80, 1400, g)
    return im
VAL = [int(x) - 1 for x in os.environ.get("SCENER", "").split(",") if x]; SC = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]; GR = START + [SLUT]
def bild(i, t):
    if not BIO: return SC[i](t, GR[i + 1] - GR[i])
    n = int(os.environ.get("DEL", {2: 3, 3: 4, 6: 3}.get(i, 2))); su = np.zeros((H, W, 3), np.uint16); Bild.ramnr = int(round(t * FPS))
    for k in range(n): Bild.sub = k; su += SC[i](max(0, t + ((k + .5) / n - .5) * (0 if i in (0, 10) else .5) / FPS), GR[i + 1] - GR[i])
    return (su // n).astype(np.uint8)
def ramar(): n = [round(g * FPS) for g in GR]; return [(i, n[i], n[i + 1]) for i in range(len(SC))]
def rendera(a):
    i, n0, n1, mapp = a; ut_, tmp = f"{mapp}/s{i:02d}.mp4", f"{mapp}/s{i:02d}.tmp.mp4"; p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-threads", "1", tmp], stdin=subprocess.PIPE)
    for n in range(n0, n1): p.stdin.write(cv2.cvtColor(bild(i, (n - n0) / FPS), cv2.COLOR_BGR2RGB).tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, ut_); return ut_
if __name__ == "__main__":
    if ARG[1] == "--stillbilder":
        os.makedirs(ARG[2], exist_ok=True)
        for i in range(len(SC)):
            for k, f in enumerate((.12, .55, .93)): (not VAL or i in VAL) and cv2.imwrite(f"{ARG[2]}/{i+1:02d}_{k}.jpg", bild(i, (GR[i + 1] - GR[i]) * f))
        sys.exit()
    import shutil, importlib; musik_spionen = importlib.import_module("musik_elden" if ELD else "musik_spionen"); mal = ARG[1]; mapp = tempfile.mkdtemp(); lager_ = mal[:-4] + "_scener"; os.makedirs(lager_, exist_ok=True); jobb = [(i, a, b, lager_) for i, a, b in ramar() if i in VAL or not os.path.exists(f"{lager_}/s{i:02d}.mp4")]
    with Pool(2) as p: p.map(rendera, sorted(jobb, key=lambda j: j[1] - j[2]), chunksize=1)
    open(f"{mapp}/l.txt", "w").write("".join(f"file '{lager_}/s{i:02d}.mp4'\n" for i in range(len(SC)))); musik_spionen.skriv(f"{mapp}/m.wav", START, SLUT, TAKT)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{mapp}/l.txt", "-i", f"{mapp}/m.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "aresample=176400,alimiter=limit=0.71:attack=2:release=60:level=0,aresample=44100", "-c:a", "aac", "-b:a", "224k", "-shortest", "-movflags", "+faststart", f"{mapp}/u.mp4"], check=True); shutil.move(f"{mapp}/u.mp4", mal); print("klar", mal)
