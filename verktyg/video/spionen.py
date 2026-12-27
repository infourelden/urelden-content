"""Film i en magisk 3D-värld: CIA och svampen (samma fakta som p2_spionen, John Marks 1979 kap 7).
python3 spionen.py ut.mp4   |   python3 spionen.py --stillbilder mapp"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); ARG = [os.path.abspath(a) if i and not a.startswith("--") else a for i, a in enumerate(sys.argv)]
from varld import *
from multiprocessing import Pool
TAKT = 60 / 112 * 4; SLAG = TAKT / 4
START = [b * TAKT for b in (0, 1.5, 3, 4.5, 5.5, 6.5, 7.5, 9, 10, 11.5, 12.5)]; SLUT = 14.5 * TAKT
KVALL = himmel(("ffd98a", "ff9a6a", "f0609a", "a04ac8", "4a38a8", "221e6a"), .10); NATT = himmel(("8a4ab8", "5a38b0", "3428a0", "1e2078", "121650", "0a0c30"), .34, .8)
DAG = himmel(("e8e4c0", "c8d8c4", "a8c8cc", "90b4c4", "7ca0b8", "6890ac"), 0, .6); ALP = himmel(("fff0c8", "a8e0f8", "58b8f4", "3088e8", "2468d0", "2448a8"), 0, .8)
def lys(m): return (*m[:4], np.full(len(m[0]), LYS, np.int32))
def mark(hf, cf, x0, x1, z0, z1, st, mat=GRAS, uvs=1.):
    """landskap. mat = material eller funktion(x, y, z) för varje triangel"""
    X, Z = np.meshgrid(np.arange(x0, x1 + st, st, float), np.arange(z0, z1 + st, st, float)); Y = hf(X, Z) + 0 * X; P = np.stack([X, Y, Z], -1); m = yta(P, cf(X, Y, Z), 0, P * uvs, upp=True); c = m[0].mean(1); mt = mat(c[:, 0], c[:, 1], c[:, 2]) if callable(mat) else np.full(len(c), mat); return (*m[:4], np.asarray(mt, np.int32))
def tuvor(n, x0, x1, z0, z1, hf, ok, a="3fb060", b="a8ee78", h0=.07, h1=.24, s=1, tat=None):
    R = np.random.default_rng(s); X, Z = R.uniform(x0, x1, n), R.uniform(z0, z1, n); k = ok(X, Z); X, Z = X[k], Z[k]; Y = hf(X, Z) + 0 * X; lo = nss(.35, .7, brus(X * .5, Z * .5, 2)); return gras(np.stack([X, Y - .01, Z], 1), R.uniform(h0, h1, len(X)) * (.7 + .6 * lo), fm(a, b, np.clip(R.random(len(X)) * .7 + lo * .3, 0, 1)), s)
# ---------- gläntan
def stig(X, Z): return np.abs(X - 1.4 * np.sin(Z * .35) - .25 * (brus(X * 2, Z * 2, 2) - .5))
def glh(X, Z): r = np.hypot(X, Z); return np.clip((r - 13) / 13, 0, 1) ** 1.5 * (5.5 + 5 * (brus(X * .16 + 4, Z * .16, 4) - .3)) + .35 * brus(X * .35, Z * .35, 3) - .06 * (stig(X, Z) < 1.35)
def glc(X, Y, Z): r = np.hypot(X, Z); c = fm("46c070", "2f8f98", nss(9, 24, r)); return np.where(((stig(X, Z) < 1.3) & (Z < 1.2))[..., None], hx("f2c08a"), c)
GL = mark(glh, glc, -30, 30, -30, 30, .3, lambda x, y, z: np.where((stig(x, z) < 1.3) & (z < 1.2), KULLER, GRAS)); _R = random.Random(8); FAR = [("a8f8ff", "4aa8f4", "5a3cd0"), ("ffd8f6", "ff6ab8", "8f34c8"), ("e0ffa8", "5ad890", "1f86a0"), ("ffe88a", "ff9440", "c83e80")]
GG = tuvor(70000, -11, 11, -15, 8, glh, lambda x, z: ~((stig(x, z) < 1.25) & (z < 1.2)) & (np.hypot(x, z) > .8)); KRING = []; hoj = lambda x, z: float(glh(np.array([x]), np.array([z]))[0])
for i in range(30):
    a = i / 30 * 6.283 + _R.uniform(-.1, .1); r = _R.uniform(9, 20); x, z = r * math.sin(a), r * math.cos(a)
    if z < -5 and abs(x) < 6: continue
    KRING.append(tf(gran(_R.uniform(4.5, 9), "1f6a72", "58d0a0") if i % 3 == 0 else svamp(_R.uniform(1.8, 5.2), _R.uniform(1.3, 2.9), FAR[i % 3], seg=32), ry(i), (x, hoj(x, z) - .1, z)))
for i in range(26): a = _R.uniform(0, 6.28); r = _R.uniform(2.6, 8.5); x, z = r * math.sin(a), r * math.cos(a); KRING.append(tf(svamp(_R.uniform(.35, .95), _R.uniform(.28, .6), FAR[i % 4], seg=24), rz(_R.uniform(-.12, .12)), (x, hoj(x, z), z)))
for i in range(16): a = _R.uniform(0, 6.28); r = _R.uniform(3, 11); x, z = r * math.sin(a), r * math.cos(a); KRING.append(tf(sten(_R.uniform(.2, .6), "a494c4", i), ry(i), (x, hoj(x, z), z)))
_B = np.random.default_rng(4).uniform((-7, 0, -13), (7, 0, 5), (90, 3)); _B = _B[~((stig(_B[:, 0], _B[:, 2]) < 1.4) & (_B[:, 2] < 1.2)) & (np.hypot(_B[:, 0], _B[:, 2]) > 1.2)]; _B[:, 1] = glh(_B[:, 0], _B[:, 2]); KRING.append(blommor(_B, ("ff9ad8", "fff4fa", "ffc04a", "b8a0ff")))
KRING = cat(*KRING); STOR = svamp(5.2, 4.2, ("fff08a", "ff8a3c", "c03a88"), seg=90)
S0 = np.random.default_rng(3); SPO = S0.uniform((-12, .3, -14), (12, 9, 10), (150, 3)); SPF = S0.uniform(0, 6.28, 150); SPK = np.array([hx(c) for c in ("fff0a0", "ffb0f0", "a0fff0")])[S0.integers(0, 3, 150)]
def sporer(b, t, k=1., fart=.5): P = SPO + np.stack([np.sin(t * .8 + SPF) * .5, (t * fart + SPF) % 1.5, np.cos(t * .7 + SPF) * .5], 1); return b.gnistor(P, .09 + .06 * np.sin(t * 5 + SPF * 3), SPK, k)
def glanta(b, t, puls=0., himl=KVALL, vrid=.6, k=1.): b.himmel(himl, vrid + t * .02); b.rita(GL).rita(GG, False).rita(KRING); s = 1 + .04 * math.sin(t * 4) + puls * .16; b.rita((STOR[0] * [s, 1 + puls * .12 - .03 * math.sin(t * 4), s], *STOR[1:])); b.glod((0, 3.4, .5), 5 + 3 * puls, "ff9a3c", .10 + .5 * puls); return sporer(b, t, k)
def sikte(im, x, y, r, rot, a=1., hop=0.):
    """rött sikte: mörk kant under, rött ovanpå"""
    x, y, r = int(x), int(y), max(20, int(r)); d = math.degrees(rot)
    for tj, c in ((26, (52, 8, 26)), (13, (58, 58, 255))):
        for k in range(4): cv2.ellipse(im, (x, y), (r, r), d, k * 90 + 14 + hop * 9, k * 90 + 76 + hop * 9, c, tj, cv2.LINE_AA)
        for k in range(4): q = rot + k * math.pi / 2; cs, sn = math.cos(q), math.sin(q); cv2.line(im, (int(x + cs * r * .72), int(y + sn * r * .72)), (int(x + cs * r * 1.22), int(y + sn * r * 1.22)), c, tj, cv2.LINE_AA)
    return im
# ---------- texter
_ = lambda s, st=100: [text([(q, tn) for q, tn in rad], st) for rad in s]
T_ = {1: [text([("CIA ville göra", 0)], 116), text([("magisk svamp", 1)], 126), text([("till ett ", 0), ("vapen", 4)], 116)], 2: _([[("1956 får CIA med", 0)], [("en egen man", 1)], [("på svampresan", 0)]]), 3: _([[("Planet är ", 0), ("för tungt", 4)], [("Kanjonen är ", 0), ("trång", 4)]], 96),
      4: _([[("Piloten", 0)], [("tvärsvänger", 1)]], 120), 5: _([[("och landar på en", 0)], [("bergssluttning", 1)]], 100), 6: _([[("Efter mörkrets inbrott", 0)], [("börjar ceremonin", 1)]], 86), 7: _([[("Resans ledare får en", 0)], [("av sitt livs starkaste", 0)], [("upplevelser", 1)]], 92),
      8: _([[("CIA:s man får", 0)], [("diarré", 3)]], 118), 9: _([[("Hemma jagar han ämnet", 0)], [("CIA vill ha det", 0)], [("för sig självt", 1)]], 88), 10: _([[("Men en schweizare", 0)], [("hinner före", 1)]], 100), 11: _([[("Svampen gick inte", 0)], [("att styra", 1)]], 104), 12: _([[("Den blev aldrig", 0)], [("något ", 0), ("vapen", 4)]], 112)}
PSI = text([("PSILOCYBIN", 2)], 132); KAL = text([("Källa: John Marks, 1979", 0)], 40); LOG = text([("UR ELDEN", 1)], 58)
# ---------- scener. t = tid i scenen, D = scenens längd
def s1(t, D):
    q = ut(t / 1.5); hit = t - 3 * SLAG; z = -15 + 5.2 * q + 1.0 * ut(hit / .3) * (hit > 0); a = .22 - .30 * q; b = Bild((z * -math.sin(a), 1.7 + .5 * q, z * math.cos(a)), (0, 4.1, 0), .05 * math.sin(t), 1.45, t=t, fokus=(0, 0, -2), radie=13); glanta(b, t, .8 * math.exp(-5 * hit) if hit > 0 else 0); im = b.klar(); x, y, _z = b.proj((0, 3.35, 0))
    la = hit > 0; r = 560 - 340 * ss(t / (3 * SLAG)) if not la else 220 - 30 * math.exp(-6 * hit) * math.sin(hit * 26); sikte(im, x + (0 if la else 90 * math.sin(t * 5) * (1 - t / 1.7)), y, r, t * 2.4 * (not la) + (3 * SLAG * 2.4 + .3 * hit if la else 0)); im = blixt(im, .55 * math.exp(-9 * hit) if la else 0, (60, 60, 255)); im = skaka(im, 26 * math.exp(-6 * hit) if la else 0, t); return rader(im, T_[1], t, -2)
def sth(X, Z): return np.clip((np.abs(X) - 2.6) / 9, 0, 1) ** 1.3 * (4.5 + 5 * (brus(X * .2, Z * .2 + 3, 4) - .3)) + .18 * brus(X * .6, Z * .6, 3) - .05 * (np.abs(X) < 1.7)
def sk_(X, Z): return np.abs(X) - 1.6 - .5 * (brus(X * 1.4, Z * 1.4, 2) - .5)
STIG = mark(sth, lambda X, Y, Z: np.where((sk_(X, Z) < 0)[..., None], hx("f0be8c"), fm("4cc070", "2f8f98", nss(1, 7, Y))), -24, 24, -6, 60, .28, lambda x, y, z: np.where(sk_(x, z) < 0, KULLER, GRAS)); _h = lambda x, z: float(sth(np.array([x]), np.array([z]))[0])
STIGT = []
for i in range(30): x = (1 if i % 4 < 2 else -1) * _R.uniform(4., 9); z = i * 2.0 + 4; STIGT.append(tf(svamp(_R.uniform(2.5, 6), _R.uniform(1.8, 3.4), FAR[i % 4], seg=32) if i % 2 else gran(_R.uniform(5, 9), "235f86", "62d8b0"), ry(i), (x, _h(x, z) - .1, z)))
for i in range(34): x = (1 if i % 2 else -1) * _R.uniform(2.0, 4.2); z = i * 1.0 + 6; STIGT.append(tf(sten(_R.uniform(.15, .4), "a494c4", i) if i % 3 == 0 else svamp(_R.uniform(.3, .8), _R.uniform(.25, .5), FAR[i % 4], seg=22), ry(i), (x, _h(x, z), z)))
_B = np.random.default_rng(9).uniform((-5, 0, 8), (5, 0, 34), (110, 3)); _B = _B[np.abs(_B[:, 0]) > 2.0]; _B[:, 1] = sth(_B[:, 0], _B[:, 2]); STIGT = cat(*STIGT, blommor(_B, ("ff9ad8", "fff4fa", "ffc04a", "b8a0ff"))); STG = tuvor(80000, -8, 8, 8, 36, sth, lambda x, z: sk_(x, z) > .02, s=5)
def s2(t, D):
    v = 2.6; stopp = 4.6 * SLAG; tg = min(t, stopp); pz = 26 - v * tg; g = 1 - ss((t - stopp + .1) / .2); va = .9 * math.sin((t - stopp) * 9) * (t > stopp) * kl((D - t) * 4 + .3); b = Bild((1.5 - .5 * t, .55 + .12 * t, pz - 2.75 + .3 * ss(t / D)), (.05, 1.62, pz), -.06 + .03 * t, 1.35, ljus=((-.45, .42, -.8), "ffe6c4", "a89cd8"), t=t, fokus=(0, 0, pz + 3), radie=9); b.himmel(KVALL, .2); b.rita(STIG).rita(STG, False).rita(STIGT, False); b.rita(tf(agent(tg * 7.5, g, vand=va), None, (0, 0, pz))); b.gnistor(SPO * [.5, .4, .4] + [0, .3 + (t * .4) % 1, pz + 1], .045, SPK, .9)
    im = b.klar(); hit = t - 5 * SLAG; im = blixt(im, .8 * math.exp(-7 * hit) if hit > 0 else 0); return rader(im, T_[2], t, .08)
# ---------- kanjonen
def cx(z): return 15 * np.sin(np.asarray(z) * .027) + 6 * np.sin(np.asarray(z) * .061 + 1)
def kh(X, Z):
    d = np.abs(X - cx(Z)) + 3.2 * (brus(X * .12 + 9, Z * .12, 3) - .5); k = nss(6.2, 13.5, d); n = brus(X * .045, Z * .045 + 5, 4); q = brus(X * .22, Z * .22, 4); h = k ** .85 * (24 + 22 * n) + nss(14, 60, d) * 34 * n * 1.4 + k * 9 * (q - .45); st = np.floor(h / 5.5) * 5.5; return h * .62 + .38 * (st + 5.5 * nss(.15, .7, (h - st) / 5.5)) + .5 * nss(3.0, 4.6, d) * (1 - k) + .3 * nss(3, 4, d) * brus(X * .8, Z * .8, 2)
def kd(X, Z): return np.abs(X - cx(Z)) + 3.2 * (brus(X * .12 + 9, Z * .12, 3) - .5)
def kc(X, Y, Z):
    s = .5 + .5 * np.sin(Y * .62 + 2.4 * brus(X * .05, Z * .05, 3) * 4); c = fm("ff9a66", "b04a98", s); c = c * (1 - nss(.55, 1, s))[..., None] + fm("b04a98", "7a48b8", nss(6, 30, Y)) * nss(.55, 1, s)[..., None]; c = np.where((Y > 25)[..., None], c * (1 - nss(25, 30, Y))[..., None] + hx("58c888") * nss(25, 30, Y)[..., None], c); d = kd(X, Z); c = np.where((d < 7.0)[..., None], hx("58cc74"), c); return np.where((d < 3.6)[..., None], hx("38b8e8"), c)
KAN = mark(kh, kc, -62, 62, -20, 420, 1.15); _c = KAN[0].mean(1); _d = kd(_c[:, 0], _c[:, 2]); KAN = (*KAN[:3], np.where((_d < 3.4)[:, None, None], KAN[3], KAN[3] * np.where((_d < 7.0)[:, None, None], 1., .42)), np.where(_d < 3.4, VATTEN, np.where((_d < 7.0) | ((_c[:, 1] > 29) & (KAN[2].mean(1)[:, 1] > .72)), GRAS, STEN)).astype(np.int32))
def valv(z, r=11, tj=2.5, s=0):
    u, v = np.meshgrid(np.linspace(-.08, 1.08, 70), np.linspace(0, 2 * math.pi, 31), indexing="ij"); a = math.pi * u; q = tj * (1 + .55 * (brus(u * 9 + s, np.sin(v) * 1.5 + 3, 4) - .5) + .35 * np.abs(np.cos(a)) ** 3); R_ = np.stack([np.cos(a), 1.25 * np.sin(a), 0 * a], -1); P = np.stack([r * np.cos(a), r * 1.22 * np.sin(a) + .5, 0 * a], -1) + q[..., None] * (np.cos(v)[..., None] * R_ + np.sin(v)[..., None] * np.array([0, 0, 1.])); P[:, -1] = P[:, 0]
    C = fm("ff9a66", "9a4aa8", .5 + .5 * np.sin(P[..., 1] * 1.1 + 2 * np.sin(u * 20))); C = np.where((np.sin(a) * np.cos(v) > .72)[..., None], hx("5ccc88"), C); return tf(yta(P, C, STEN, P * .5, True), ry(-math.atan(float(cx(z + 1) - cx(z)))), (float(cx(z)), 0, z))
KANS = []; _kh = lambda x, z: float(kh(np.array([x]), np.array([z]))[0])
for i, z in enumerate(range(24, 400, 11)): x = float(cx(z)) + (1 if i % 2 else -1) * _R.uniform(4.6, 5.8); KANS.append(tf(svamp(_R.uniform(2.6, 6.2), _R.uniform(2.2, 4.2), FAR[i % 4], seg=30), rz(_R.uniform(-.1, .1)), (x, _kh(x, z) - .15, z)))
for i in range(90): z = _R.uniform(20, 400); x = float(cx(z)) + (1 if i % 2 else -1) * _R.uniform(3.6, 6.4); KANS.append(tf(sten(_R.uniform(.4, 1.1), "a888c8", i % 9), ry(i), (x, _kh(x, z), z)))
for i in range(60): z = _R.uniform(20, 410); x = float(cx(z)) + (1 if i % 2 else -1) * _R.uniform(17, 34); KANS.append(tf(gran(_R.uniform(6, 11), "1f6a72", "58d0a0", 5, 20), ry(i), (x, _kh(x, z) - .4, z)))
KANT = cat(KAN, *[valv(z, s=i * 3) for i, z in enumerate((92, 150, 214, 300))], *KANS); KGR = tuvor(130000, -26, 26, 20, 330, kh, lambda x, z: (kd(x, z) > 3.7) & (kd(x, z) < 6.8), h0=.25, h1=.8, s=7); KGR = tf(KGR)
def flyg(z, extra=0., t=0.): d = float(cx(z + 3) - cx(z - 3)) / 6; k = float(cx(z + 14) - 2 * cx(z) + cx(z - 14)) / 196; p = np.array([float(cx(z)), 9 + 1.6 * math.sin(z * .06), z]); return p, ry(math.atan(d)) @ rx(-.05) @ rz(kl(-k * 62, -1.1, 1.1) + extra + .05 * math.sin(t * 17))
KD = ("f49a90", .0042, 30)
def s3(t, D):
    z = 34 + 58 * t; p, R = flyg(z, .10 * math.sin(t * 9), t); c, _q = flyg(z - 15 + 3 * math.sin(t * 1.3)); m, _q = flyg(z + 16); k = float(cx(z + 14) - 2 * cx(z) + cx(z - 14)) / 196; b = Bild(c + [0, 4.0 - .9 * t, 0], m * .5 + p * .5 + [0, 3.2, 0], k * 26, 1.15, KD, ((-.45, .85, -.35), "ffe4b8", "8f84cc"), t=t, fokus=p + [0, 0, 14], radie=48); b.himmel(KVALL, 1.2); b.rita(KANT).rita(KGR, False); b.rita(tf(plan_(t * 47), R, p + [0, .25 * math.sin(t * 21), 0]))
    n = np.arange(26); zz = z + 6 + (n * 7.3 - t * 40) % 60; b.gnistor(np.stack([cx(zz) + 7 * np.sin(n * 2.4), 6 + 7 * np.cos(n * 1.7) ** 2 + 1, zz], 1), .35, hx("fff0a0"), .9); im = b.klar(); s = 9 + 5 * math.sin(t * 13); return rader(skaka(im, s, t), T_[3], t, .08, steg=1.5 * SLAG)
def s4(t, D):
    zc = 262.; tp = 2.25 * SLAG; z = zc + 62 * (t - tp) * (1 if t < tp else .8); p, R = flyg(z, 0, t); sv = 1.25 * ss((t - tp + .75) / .5) * (1 - ss((t - tp - .25) / .6)); p[0] += 1.0; p[1] = 8.5 - 2.2 * math.exp(-((t - tp) / .3) ** 2); cam = np.array([float(cx(zc)) - 1.2, 2.2, zc]); mal = p + [0, .8, 0]
    b = Bild(cam, mal, .12 * math.sin(t * 3), 1.0 + .5 * ss(abs(t - tp) * 1.2), KD, ((-.45, .85, -.35), "ffe4b8", "8f84cc"), t=t, fokus=(cam[0], 0, zc + (8 if t > tp else -14)), radie=46); b.himmel(KVALL, 1.2); b.rita(KANT).rita(KGR, False); b.rita(tf(plan_(t * 47), R @ rz(sv), p)); im = b.klar(); return rader(skaka(im, 52 * math.exp(-((t - tp) / .22) ** 2) + 5, t), T_[4], t, .04)
LUT = .27
def lh(X, Z): return Z * LUT + np.clip((np.abs(X) - 8) / 12, 0, 1) ** 1.4 * (9 + 9 * (brus(X * .15, Z * .15, 4) - .4)) + .30 * brus(X * .5, Z * .5, 3)
def lsp(X, Z): return np.abs(X + .8 * np.sin(Z * .2)) - 1.9 - .8 * (brus(X * .9, Z * .9, 2) - .5)
LB = mark(lh, lambda X, Y, Z: np.where((lsp(X, Z) < 0)[..., None], hx("d8a070"), fm("50c472", "2f9298", nss(6, 26, np.abs(X)))), -44, 44, -46, 90, .55, lambda x, y, z: np.where(lsp(x, z) < 0, BERGM, GRAS)); LG = tuvor(90000, -9, 13, -34, 26, lh, lambda x, z: lsp(x, z) > .05, h0=.10, h1=.34, s=11); _l = lambda x, z: float(lh(np.array([x]), np.array([z]))[0]); LT = []
for i in range(34): x = (1 if i % 2 else -1) * _R.uniform(8, 20); z = i * 2.8 - 34; LT.append(tf(gran(_R.uniform(4, 9), "1f6a72", "58d0a0") if i % 3 else svamp(_R.uniform(3, 5), 3, FAR[i % 4], seg=30), ry(i), (x, _l(x, z) - .2, z)))
for i in range(26): x = (1 if i % 2 else -1) * _R.uniform(3, 7); z = _R.uniform(-32, 24); LT.append(tf(sten(_R.uniform(.25, .7), "a494c4", i % 9), ry(i), (x, _l(x, z), z)))
_B = np.random.default_rng(14).uniform((-7, 0, -32), (11, 0, 22), (130, 3)); _B = _B[lsp(_B[:, 0], _B[:, 2]) > .3]; _B[:, 1] = lh(_B[:, 0], _B[:, 2]); LT = cat(*LT, blommor(_B, ("ff9ad8", "fff4fa", "ffc04a", "b8a0ff"), st=.13))
def alph(X, Z): r = np.abs(2 * brus(X * .022 + 3, Z * .022 + 8, 6) - 1); return -14 + nss(16, 46, Z) * (62 * (1 - r) ** 1.7 + 14 * (brus(X * .09, Z * .09, 4) - .5)) * (1 - .45 * nss(80, 130, Z))
ST = np.random.default_rng(6).uniform(-1, 1, (60, 3))
def s5(t, D):
    ln = SLAG; z = -30 + 30 * ut(t / D * 1.15) * 1.25; hj = 0. if t > ln else (ln - t) * 7
    if t > ln: q = t - ln; hj = 1.5 * abs(math.sin(q * 6.2)) * math.exp(-2.4 * q)
    y = z * LUT + 1.5 + hj; p = np.array([0, y, z]); pi = -LUT * ss((t - ln * .5) / .5) + .12 * math.sin(t * 15) * math.exp(-2 * max(0, t - ln)) * (t > ln); b = Bild((9.5 - 2 * t, y + 1.8, z + 13 - 3.0 * t), p + [0, 2.0, 0], .05, 1.35, ("ffa070", .004, 30), ((.45, .75, .5), "ffe4b8", "8f84cc"), t=t, fokus=p + [2, 0, 3], radie=20); b.himmel(KVALL, 2.6); b.rita(LB).rita(LG, False).rita(LT); b.rita(tf(plan_(t * 40), rx(pi) @ rz(.16 * math.sin(t * 11) * math.exp(-1.5 * max(0, t - ln))), p))
    if t > ln:
        for i in range(44):
            t0 = ln + (i // 11) * .17; q = t - t0
            if 0 < q < .75: zz = -30 + 37.5 * ut(t0 / D * 1.15); r = ST[i]; P = np.array([r[0] * 1.2 + r[0] * 5 * q, zz * LUT + .3 + (2 + 2 * r[1]) * q * 2 - 2 * q * q, zz + r[2] * 3 * q]); b.rita(tf(klot(.55 * (1 - q / .75) * (.5 + q * 1.6) + .03, mx(hx("f4d0a8"), hx("c89880"), abs(r[2])), SLAT, 9), ry(i + q * 4), P), False)
    hit = t - ln; return rader(skaka(b.klar(), 44 * math.exp(-5 * hit) * (hit > 0) + 4, t), T_[5], t, .04)
# ---------- ceremonin
NGL, NKR, NGG = ton(GL, [.55, .62, .95]), ton(KRING, [.72, .72, 1.05]), ton(GG, [.45, .55, .85])
def _hydda():
    v = lat([(2.62, -.1), (2.58, .3), (2.5, 2.5)], 60, lambda k, A: fm("9a6048", "c88a60", k) * (1 + .06 * np.sin(A * 23))[..., None], STEN, 12, uv=lambda k, A: np.stack([A * 2.4, k * 2, k], -1)); ta = [lat([(3.7 - q * .95, 2.05 + q * .75), (3.45 - q * .95, 2.45 + q * .75), (2.45 - q * .85, 3.35 + q * .72), (1.5 - q * .5, 4.0 + q * .6)], 64, lambda k, A, q=q: fm("a87838", "f0c060", 1 - np.abs(k - .3)), HALM, 10, lambda r, y, A, q=q: (r * (1 + .02 * np.sin(A * 31 + q)), y - .05 * np.abs(np.sin(A * 15 + q * 2))), lambda k, A: np.stack([A * 2.2, k * 2, k], -1)) for q in range(3)] + [lat([(.5, 5.1), (.35, 5.5), (.12, 5.9), (.0, 6.0)], 24, "c88a40", HALM, 8, uv=lambda k, A: np.stack([A, k, k], -1))]
    dorr = [lys(mjuk(1.15, 1.95, .12, "fff0b0", .3, .92, (0, .95, -2.56))), *[mjuk(.18, 2.1, .3, "6a4030", .4, 1, (k * .68, 1.0, -2.6), TRA) for k in (-1, 1)], mjuk(1.7, .2, .34, "6a4030", .4, 1, (0, 2.08, -2.55), TRA)] + [lys(tf(mjuk(.5, .5, .1, "ffd878", .5), ry(k * .72), (k * 1.72, 1.4, -1.94))) for k in (-1, 1)]; return tf(cat(v, *ta, *dorr), None, (0, 0, 7.5))
HYD = _hydda(); FKL = [(3.9 * math.sin(a), 3.9 * math.cos(a)) for a in np.linspace(.5, 5.78, 8)]; FSTA = cat(*[tf(cat(lat([(.075, -.05), (.06, .6), (.075, 1.25)], 14, "7a4a30", TRA, 10), lat([(.07, 1.2), (.15, 1.32), (.17, 1.5), (.13, 1.52), (.0, 1.44)], 18, "4a3040", SLAT, 12), *[lat([(.085, y), (.095, y + .03), (.085, y + .06)], 14, "e8c04a", BLANK, 5) for y in (.9, 1.1)]), None, (x, hoj(x, z), z)) for x, z in FKL])
OFF = cat(*[tf(svamp(hh, bb, FAR[k], seg=44), rz(rr), (x, .1, z)) for hh, bb, k, rr, x, z in ((1.7, .95, 0, .06, 0, 0), (1.15, .7, 1, .2, -.6, .1), (1.25, .7, 2, -.2, .62, 0), (.8, .5, 3, .1, -.25, -.5), (.75, .45, 1, -.1, .4, -.45))])
def s6(t, D):
    a = -.55 + .6 * t / D; r = 8.6 - 1.9 * ss(t / D); b = Bild((r * math.sin(a), 2.0 + .3 * t, -r * math.cos(a)), (0, 2.35, 0), .02, 1.5, ("2a1f70", .02, 8), ((.35, .7, -.6), "8890e0", "4c4cb0"), t=t, fokus=(0, 0, 1), radie=11); b.himmel(NATT, t * .05); b.rita(NGL).rita(NGG, False).rita(NKR).rita(HYD).rita(FSTA); b.glod((0, 1.3, 4.6), 3.2, 'ffc060', .22); tn = kl((t - .1) / (D * .7)) * 8; pu = 1 + .06 * math.sin(t * 9); b.rita((OFF[0] * pu, OFF[1] * (.9 + .09 * tn), *OFF[2:])); b.glod((0, 1.1, -.2), 1.4 + .16 * tn, "38b8ff", .045 * tn)
    for i, (x, z) in enumerate(FKL):
        q = kl((t - .1 - i * D * .7 / 8) / .12)
        if q > 0: fl = q * (1 + .22 * math.sin(t * 23 + i * 2)) + .9 * math.exp(-9 * (t - .1 - i * D * .7 / 8)); b.rita(tf(lat([(0, 0), (.15, .10), (.19, .26), (.12, .52), (.04, .78), (0, .92)], 20, lambda k, A: np.where((k < .4)[..., None], fm("fff8c8", "ffc040", np.clip(k * 2.5, 0, 1)), fm("ffc040", "ff5018", np.clip(k * 1.7 - .7, 0, 1))), LYS, 16, lambda r, y, A: (r * (1 + .15 * np.sin(A * 3 + y * 6 - t * 14)), y)), rz(.12 * math.sin(t * 9 + i)), (x, 1.42 + hoj(x, z), z), fl), False); b.glod((x, 1.8, z), 1.9 * fl, "ff8a30", .34); b.glod((x, .05, z), 1.2 * fl, "ff7a20", .10)
    n = 60; f = np.arange(n) * 2.4; hh = (np.arange(n) * .37 + t * 1.3) % 6; b.gnistor(np.stack([np.sin(f + t) * (.6 + hh * .35), .6 + hh, np.cos(f + t) * (.6 + hh * .35)], 1), .10, SPK[:n], tn / 8); return rader(b.klar(.4), T_[6], t, .04)
SVV = [svamp(1.4, 1.0, f, seg=36) for f in FAR]
def s7(t, D):
    f = t * 15 + 5 * t * t; an = np.linspace(0, 2 * math.pi, 73); zz = np.concatenate([np.linspace(-1, 20, 110), np.linspace(20.6, 72, 60)]); ce = np.stack([1.6 * np.sin(zz * .11 + t * 1.6), 1.6 * np.cos(zz * .09 + t * 1.2)], 1); c0 = np.array([1.6 * math.sin(t * 1.6), 1.6 * math.cos(t * 1.2)]); tw = t * .7; ra = 3.1 + .40 * np.sin((zz + f) * .7) + .12 * np.sin((zz + f) * 2.3)
    P = np.stack([ra[:, None] * (1 + .05 * np.sin(an * 8))[None] * np.cos(an + tw)[None] + ce[:, :1] - c0[0], ra[:, None] * (1 + .05 * np.sin(an * 8))[None] * np.sin(an + tw)[None] + ce[:, 1:] - c0[1], np.repeat(zz[:, None], 73, 1)], -1); uv = np.stack([np.repeat(an[None], len(zz), 0), np.repeat((zz + f)[:, None], 73, 1), np.full(P.shape[:2], t)], -1); ce = np.array([c0]); b = Bild((0, 0, 0), (0, 0, 5), .35 * math.sin(t * 1.3), .95 + .35 * ss(t / D), ("fff0c0", .030, 14), ((.2, .6, -.8), "fff0d8", "a8a0d8"), t=t, fokus=(0, -50, 0), radie=5); b.himmel(himmel(["fff0c0"] * 6, 0, 0)); b.rita(yta(P, hx("ffffff"), VIRVEL, uv, True), False)
    for n in range(9):
        z = (n * 5.4 - f * 1.0) % 48 + .6; g = n * 2.4 + t * .8; e = np.array([1.6 * math.sin(z * .11 + t * 1.6) - ce[0, 0], 1.6 * math.cos(z * .09 + t * 1.2) - ce[0, 1], z]); b.rita(tf(SVV[n % 4], rz(g + math.pi / 2 + t) @ rx(t * 2 + n), e + [1.75 * math.cos(g), 1.75 * math.sin(g), 0]))
    P = np.random.default_rng(2).uniform(-1, 1, (90, 3)); z = (P[:, 2] * 20 + 20 - f * 1.6) % 40 + .5; b.gnistor(np.stack([P[:, 0] * 2.6, P[:, 1] * 2.6, z], 1), .10, hx("ffffff"), .9); im = b.klar(.4); im = blixt(im, .9 * math.exp(-7 * t) + ss((t - D + .22) / .22) * .95, (225, 250, 255)); return rader(im, T_[7], t, .06)
def plh(X, Z): return .30 * brus(X * .4, Z * .4, 3) + nss(8, 30, Z) * 3 * brus(X * .1, Z * .1, 3)
PLA = mark(plh, lambda X, Y, Z: fm("b4a85c", "8a9a62", nss(0, 20, Z + 4)), -26, 26, -8, 40, .4); PLG = tuvor(70000, -7, 7, -5.5, 9, plh, lambda x, z: x < 99, "8a8a48", "d8c878", .08, .30, 21); BU = tf(buske(1.25), None, (1.0, .1, .6)); PTR = cat(*[tf(gran(_R.uniform(3.5, 7), "3f6a58", "9ab078"), ry(x), (x + _R.uniform(-.6, .6), .6, _R.uniform(9, 17))) for x in range(-16, 17, 2)], *[tf(sten(_R.uniform(.15, .4), "a8a090", i), ry(i), (_R.uniform(-5, 5), .12, _R.uniform(-2.5, 5))) for i in range(12)])
def s8(t, D):
    b = Bild((-.3 + .5 * ss(t / D), 1.45, -4.9 + .5 * ss(t / D)), (.10, 1.95, 0), 0, 1.4, ("b0bca0", .02, 10), ((.35, .8, -.4), "ece4c4", "9a9ca4"), t=t, fokus=(0, 0, 1), radie=9); b.himmel(DAG, .4); b.rita(PLA).rita(PLG, False).rita(PTR); hopp = 1.75 * SLAG; x = -3.6 + 4.6 * kl(t / hopp); q = t - hopp
    if q < .2: b.rita(tf(agent(t * 27, 1.25, armar=(rx(-1.1 + .3 * math.sin(t * 30)), rx(-1.1 - .3 * math.sin(t * 30))), vaska=False), rz(-.22) @ ry(-1.35), (x, 1.5 * math.sin(math.pi * kl((q + .22) / .42)) * (q > -.22) - max(0, q) * 6, .75)))
    sk = .13 * math.sin(t * 46) * (q > .1) * (.35 + .65 * (math.sin(t * 11.7) > -.1)); b.rita((BU[0] + np.stack([BU[0][..., 1] * sk, np.abs(BU[0][..., 1] * sk) * .5, BU[0][..., 1] * 0], -1), *BU[1:]))
    if q > .2: u = q - .2; hy = 1.75 + max(0, 2.1 * math.sin(min(math.pi, u * 3.4)) * 1.0) + abs(sk) * 1.5; b.rita(tf(HATT, ry(u * 9 * (u < .92)) @ rz(.5 * math.sin(u * 12) * math.exp(-u)), (1.0, hy - .3, .4), 1.1))
    if q > .3:
        for i in range(12):
            u = (q - .3 - i * .09) % 1.0
            if q - .3 - i * .09 > 0: b.rita(tf(klot(.20 * math.sin(math.pi * u) + .02, mx(hx("c8f070"), hx("7ab050"), u), SLAT, 9), ry(i), (1.0 + 1.5 * math.sin(i * 2.1) * (.5 + u), 1.0 + 1.7 * u, .2 + .5 * math.cos(i * 1.3))))
    return rader(b.klar(.2), T_[8], t, .04, steg=2 * SLAG)
# ---------- labbet
def kolv(fa, ni=.55): fa = hx(fa); return cat(lat([(0, 0), (.44, .0), (.49, .05), (.46, .16), (.31, ni), (.26, ni + .01), (0, ni + .01)], 40, lambda k, A: fm(fa * .85, np.minimum(fa * 1.15 + .08, 1.1), k), BLANK, 24), lat([(.31, ni), (.20, .80), (.13, .98), (.12, 1.20), (.15, 1.27), (.17, 1.30), (.15, 1.33), (.11, 1.31)], 40, lambda k, A: fm(mx(hx("b8d8f4"), fa, .35), "d8ecff", k), BLANK, 24))
_g = mark(lambda X, Z: 0 * X, lambda X, Y, Z: fm("8a68c8", "5a48a8", nss(-6, 5, Z)), -15, 15, -10, 4, 1.); _g = (*_g[:3], _g[3][..., [0, 2, 1]] * .8, np.full(len(_g[0]), TEGEL, np.int32)); _x, _y = np.meshgrid(np.linspace(-15, 15, 30), np.linspace(0, 20, 20)); _w = yta(np.stack([_x, _y, 0 * _x + 4], -1), fm("7a60d0", "3a2f88", nss(3, 13, _y)), TEGEL, np.stack([_x, _y, 0 * _x], -1)); _w = (_w[0], _w[1], np.broadcast_to(np.array([0, 0, -1.]), _w[2].shape).copy(), _w[3], _w[4])
RUM = cat(_g, _w, mjuk(7.6, .20, 1.8, "b8743e", .12, 1, (0, 1.06, 0), TRA, 30), *[mjuk(.24, 1.0, .24, "7a4530", .3, 1, (x, .5, z), TRA) for x in (-3.4, 3.4) for z in (-.6, .6)], mjuk(7.0, .30, .08, "8a5236", .2, 1, (0, .84, -.7), TRA), *[mjuk(4.6, .13, .6, "c08048", .2, 1, (x, y, 3.6), TRA) for x, y in ((-3.4, 2.4), (-3.4, 3.6))], *[tf(kolv(("ff5fb0", "5fe0a0", "ffc04a", "5fb8ff")[i % 4]), None, (-5 + (i % 4) * 1.0, 2.46 + 1.2 * (i // 4), 3.55), .72) for i in range(8)], *[mjuk(.22, _R.uniform(.5, .75), .4, ("c84a5a", "4a7ac8", "e0a840", "5aa878", "8a5ac0")[i % 5], .25, 1, (2.9 + i * .25, 2.78, 3.6)) for i in range(9)], mjuk(3.0, .13, .6, "c08048", .2, 1, (3.9, 2.4, 3.6), TRA))
KLO = cat(tf(lat([(0, .05), (.80, .05), (.84, .10), (.88, .17), (1.0, .17), (1.04, .10), (1.02, .0), (0, 0)], 60, lambda k, A: np.where((k > .30)[..., None], hx("e8b04a"), hx("fff8e4")), BLANK, 0), rx(-math.pi / 2)), *[tf(mjuk(.05 if k % 3 else .08, .16, .03, "3a2060", .4), rz(k * math.pi / 6), (.68 * math.sin(-k * math.pi / 6), .68 * math.cos(k * math.pi / 6), -.08)) for k in range(12)])
def s9(t, D):
    a = -.38 + .60 * ss(t / D); b = Bild(((6.2 - .5 * t) * math.sin(a), 2.4, -(6.2 - .5 * t) * math.cos(a)), (.1, 2.75, .8), .03 * math.sin(t * 2), 1.52, ("2a1a50", .015, 9), ((.35, .75, -.6), "ffdcb0", "8478c8"), t=t, fokus=(0, 1, 1), radie=8); b.rita(RUM); sh = math.sin(t * 24); v = 10 * t + 7 * t * t
    b.rita(tf(cat(KLO, *[tf(mjuk(tj, l, .04, "e8443a" if l > .6 else "3a2060", .5), rz(-q), (l * .42 * math.sin(q), l * .42 * math.cos(q), -.14 - .03 * (l > .6))) for q, l, tj in ((v, .68, .07), (v / 12, .46, .1))]), None, (1.9, 4.3, 3.8), 1.15)); b.rita(tf(agent(0, 0, False, False, .35 * math.sin(t * 5), (rx(-1.45 + .18 * sh) , rx(-1.45 - .18 * sh)), False), None, (.1, .45 + .04 * abs(sh), 1.0), 1.55))
    for i, (x, fa, s) in enumerate(((-2.5, "5cff9a", 1.25), (-1.1, "ff6fc8", .95), (1.35, "ffd04a", 1.0), (2.7, "5cd0ff", 1.3))):
        pu = 1 + .06 * math.sin(t * 14 + i * 2) * (1 + t); b.rita(tf(kolv(fa), ry(t), (x, 1.17, -.3), s * pu)); b.glod((x, 1.6, -.9), 1.15 * s, fa, .20 + .08 * math.sin(t * 9 + i))
        for j in range(5): u = (t * (1.1 + .3 * i) + j * .2 + i * .13) % 1; b.rita(tf(klot(.12 * s * (1 - u * .6), mx(hx(fa), 1, .25), BLANK, 10), None, (x + .16 * math.sin(j * 2 + t * 6), 1.17 + 1.3 * s + 1.7 * u, -.3)))
    kn = D - 1.0 * SLAG; im = b.klar(.6)
    if t > kn: im = skaka(im, 30 * (t - kn) / SLAG, t)
    return rader(im, T_[9], t, .04, steg=.75 * SLAG)
# ---------- molekylen (psilocybin: indolring, fosfatgrupp på 4, dimetylaminoetyl på 3)
AT = [("C", 0, 1), ("C", -.866, .5), ("C", -.866, -.5), ("C", 0, -1), ("C", .866, -.5), ("C", .866, .5), ("C", 1.817, .809), ("C", 2.405, 0), ("N", 1.817, -.809), ("O", 0, 2), ("P", -.85, 2.55), ("O", -1.65, 3.1), ("O", -1.5, 1.7), ("O", -.35, 3.45), ("C", 2.15, 1.78), ("C", 3.13, 1.99), ("N", 3.45, 2.95), ("C", 4.4, 3.2), ("C", 2.75, 3.68)]
BI = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (5, 6), (6, 7), (7, 8), (8, 4), (0, 9), (9, 10), (10, 11), (10, 12), (10, 13), (6, 14), (14, 15), (15, 16), (16, 17), (16, 18)]
AF = {"C": ("7a5ad0", .36), "N": ("38b8ff", .42), "O": ("ff4a5a", .42), "P": ("ffb02a", .54)}; AR_ = np.random.default_rng(12).normal(0, 1, (19, 3)); AR_ /= np.linalg.norm(AR_, axis=1)[:, None]
BERG = mark(alph, lambda X, Y, Z: X[..., None] * 0 + hx("ffffff"), -95, 95, 14, 130, .9, BERGM, .22); _n, _y = BERG[2][..., 1], BERG[0][..., 1]; _s = (nss(4, 12, _y + 5 * (brus(BERG[0][..., 0] * .2, BERG[0][..., 2] * .2, 3) - .5)) * nss(.38, .62, _n + .25 * nss(12, 30, _y)))[..., None]; BERG = (BERG[0], (hx("6a78a8") * (1 - nss(-9, 2, _y))[..., None] * .8 + hx("7a80b0") * nss(-9, 2, _y)[..., None]) * (1 - _s) + hx("f8fbff") * _s, *BERG[2:])
def aph(X, Z): return -3.3 + .5 * brus(X * .3, Z * .3, 3) + 1.6 * nss(4, 22, np.abs(X)) * brus(X * .15, Z * .15, 3) - nss(12, 26, Z) * 9
APL = mark(aph, lambda X, Y, Z: fm("5ccc68", "48b088", nss(2, 22, Z)), -34, 34, -12, 30, .4); APG = tuvor(70000, -9, 9, -9.5, 12, aph, lambda x, z: x < 99, "48b858", "b8f080", s=31); _B = np.random.default_rng(24).uniform((-8, 0, -8), (8, 0, 9), (150, 3)); _B[:, 1] = aph(_B[:, 0], _B[:, 2]); APB = cat(blommor(_B, ("ff9ad8", "fffaff", "ffd04a", "a8b0ff")), *[tf(gran(_R.uniform(3, 6), "1f6a5a", "68d088"), ry(i), ((1 if i % 2 else -1) * _R.uniform(8, 20), -3.2, _R.uniform(3, 14))) for i in range(18)])
def s10(t, D):
    b = Bild((2.4 * math.sin(t * .6 - .5), .6, -10.2 + .6 * t), (0, 1.0, 0), .02, 1.45, ("a8dcf4", .0035, 30), ((.45, .7, -.6), "fff0d8", "8494cc"), t=t, fokus=(0, -1, 0), radie=12); b.himmel(ALP, 1); b.rita(BERG, False).rita(APL).rita(APG, False).rita(APB); R = ry(.55 * math.sin(t * 1.5 - .6)) @ rx(.12 * math.sin(t * 2)); sn = 2 * SLAG; P = []
    for i, (e, x, y) in enumerate(AT): q = ss((t - .02 - i * .022) / (sn - .46)); q = q ** 1.5; P.append(np.array([x - .95, y - 1.05, 0]) * 1.0 + AR_[i] * 15 * (1 - q) * [1, 1, .5])
    pu = 1 + .18 * math.exp(-6 * (t - sn)) * (t > sn); P = (np.array(P) @ R.T) * pu + [0, .15, 0]
    if t > sn - .06:
        for a, c in BI: b.rita(ror(P[a], P[c], .12, "fff0d8", BLANK, 16))
    for i, (e, x, y) in enumerate(AT): b.rita(tf(klot(AF[e][1] * 1.22 * pu, AF[e][0], BLANK, 22), None, P[i]))
    hit = t - sn
    if hit > 0: n = 70; a = np.arange(n) * 2.399; r = 9 * ut(hit / .9) * (.4 + .6 * (np.arange(n) % 7) / 6); b.gnistor(np.stack([np.cos(a) * r, np.sin(a) * r + .3, np.full(n, .5)], 1), .34, SPK[:n], (1 - kl(hit / 1.0))); b.glod((0, .2, 1), 6, "fff0a0", .6 * math.exp(-3 * hit))
    im = b.klar(.22); im = blixt(im, .85 * math.exp(-8 * t) + (.7 * math.exp(-9 * hit) if hit > 0 else 0)); im = skaka(im, 26 * math.exp(-6 * hit) if hit > 0 else 0, t); rader(im, T_[10], t, .04)
    if hit > 0: lagg(im, PSI, 515, 1350, kl(hit / .05), 1 + 1.1 * math.exp(-11 * hit), -.03, True)
    return im
SK = np.random.default_rng(21); SKN = 34; SKA = SK.uniform(0, 6.283, SKN); SKV = SK.uniform(2.5, 7, SKN); SKS = SK.uniform(-1, 1, (SKN, 3))
def s11(t, D):
    kr = 3 * SLAG; hit = t - kr; u = max(0, hit); q = ss((t - 4 * SLAG) / (D - 4 * SLAG)); a = -.25 + .10 * t + .25 * q; r = 10.6 + 3.4 * q; b = Bild((r * math.sin(a), 2.2 + 3.4 * q, -r * math.cos(a)), (0, 4.0 + .5 * q, 0), .02 * math.sin(t), 1.45, t=t, fokus=(0, 0, -2), radie=14); glanta(b, t, 1.15 * math.exp(-3 * u) * (hit > 0) + .10 * (hit > 0) * math.sin(t * 11.7), k=1.0); M = np.array([0, 3.35, 0])
    if hit > 0:
        for i in range(SKN):
            if u < 1.4: d = np.array([math.cos(SKA[i]), math.sin(SKA[i]), -.9 + .5 * SKS[i, 0]]); p = M + d * (2 + SKV[i] * u * 1.3) + [0, -4 * u * u, -2]; e = .42 * (1 - u / 1.5); b.rita(tf(lys(mjuk(e * 1.6, e * .5, e * .35, "ff3a4a", .4, .5, n=7)), rz(u * 9 * SKS[i, 1]) @ ry(u * 8 * SKS[i, 2]), p), False)
        n = 240; g = np.arange(n) * 2.399; el = np.arcsin(np.linspace(-.25, 1, n)); rr = (1.5 + 13 * ut(u / 2.6)) * (.45 + .55 * ((np.arange(n) * 7) % 11) / 10); b.gnistor(M + np.stack([np.cos(el) * np.cos(g) * rr, np.sin(el) * rr * .8 + .4 * np.sin(t * 2 + g), np.cos(el) * np.sin(g) * rr], 1), .20 + .08 * np.sin(t * 9 + g), SPK[np.arange(n) % 150], min(1., 1.3 - u * .15)); b.glod(M, 4 + 14 * ut(u), "ffd060", .75 * math.exp(-1.6 * u))
        for k in range(20):
            aa = k / 20 * 6.283; R_ = 2 + 17 * ut(u / 1.2)
            if u < 1.2: b.glod((R_ * math.cos(aa), .4, R_ * math.sin(aa)), 1.6, "ffe08a", .6 * (1 - u / 1.2))
    im = b.klar(.6)
    if hit <= 0: x, y, _z = b.proj(M); k = t / kr; sikte(im, x + 70 * k * math.sin(t * 38) + 30 * math.sin(t * 7), y + 55 * k * math.cos(t * 31), 215 + 80 * k * math.sin(t * 27), t * 5 * math.sin(t * 9))
    im = blixt(im, .9 * math.exp(-6 * hit) if hit > 0 else 0, (190, 240, 255)); im = skaka(im, 38 * math.exp(-4 * hit) if hit > 0 else 6 * t, t); by = 4 * SLAG + .02; rader(im, T_[11], t, .05, by); rader(im, T_[12], t, by + .05)
    if t > 5 * SLAG: g = ss((t - 5 * SLAG) / .3); lagg(im, LOG, 80, 1325, g); lagg(im, KAL, 80, 1400, g)
    return im
VAL = [int(x) - 1 for x in os.environ.get('SCENER', '').split(',') if x]
SC = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]; GR = START + [SLUT]
def bild(i, t): return SC[i](t, GR[i + 1] - GR[i])
def ramar(): n = [round(g * FPS) for g in GR]; return [(i, n[i], n[i + 1]) for i in range(len(SC))]
def rendera(a):
    i, n0, n1, mapp = a; ut_, tmp = f"{mapp}/s{i:02d}.mp4", f"{mapp}/s{i:02d}.tmp.mp4"; p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p", "-threads", "1", tmp], stdin=subprocess.PIPE)
    for n in range(n0, n1): p.stdin.write(cv2.cvtColor(bild(i, (n - n0) / FPS), cv2.COLOR_BGR2RGB).tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, ut_); return ut_
if __name__ == "__main__":
    if ARG[1] == "--stillbilder":
        os.makedirs(ARG[2], exist_ok=True)
        for i in range(len(SC)):
            D = GR[i + 1] - GR[i]
            for k, f in enumerate((.12, .55, .93)): (not VAL or i in VAL) and cv2.imwrite(f"{ARG[2]}/{i+1:02d}_{k}.jpg", bild(i, D * f))
        sys.exit()
    import musik_spionen; mal = ARG[1]; mapp = tempfile.mkdtemp(); val = [int(x) - 1 for x in os.environ.get("SCENER", "").split(",") if x]; lager_ = mal[:-4] + "_scener"; os.makedirs(lager_, exist_ok=True)
    jobb = [(i, a, b, lager_) for i, a, b in ramar() if (not val or i in val or not os.path.exists(f"{lager_}/s{i:02d}.mp4"))]
    with Pool(2) as p: p.map(rendera, sorted(jobb, key=lambda j: j[1] - j[2]), chunksize=1)
    open(f"{mapp}/l.txt", "w").write("".join(f"file '{lager_}/s{i:02d}.mp4'\n" for i in range(len(SC)))); musik_spionen.skriv(f"{mapp}/m.wav", START, SLUT, TAKT)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{mapp}/l.txt", "-i", f"{mapp}/m.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "aresample=176400,alimiter=limit=0.71:attack=2:release=60:level=0,aresample=44100", "-c:a", "aac", "-b:a", "224k", "-shortest", "-movflags", "+faststart", f"{mapp}/u.mp4"], check=True); import shutil; shutil.move(f"{mapp}/u.mp4", mal); print("klar", mal)
