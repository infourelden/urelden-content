"""CIA och svampen, film i vår egen polygonvärld (samma fakta som p2_spionen, John Marks 1979 kap 7).
python3 spionen.py ut.mp4   |   python3 spionen.py --stillbilder mapp   (SCENER=3,4 för enskilda scener, SKALA=1 för snabba prov)"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); ARG = [os.path.abspath(a) if i and not a.startswith("--") else a for i, a in enumerate(sys.argv)]
from varld import *
from multiprocessing import Pool
TAKT = 60 / 112 * 4; SLAG = TAKT / 4; START = [b * TAKT for b in (0, 1.5, 3, 4.5, 5.5, 6.5, 7.5, 9, 10, 11.5, 12.5)]; SLUT = 14.5 * TAKT
_R = random.Random(8)
# ---------- himlar: två till tre grundfärger var
_m = lambda lj, sk, L: [(a, e, b, h_, lj, sk, i + 1) for i, (a, e, b, h_) in enumerate(L)]
KVALL = himmel(("ffd678", "ffa564", "f4708c", "b04cac", "6438a4", "2e2478"), _m("ffe8bc", "e8709c", [(.42, .36, .30, .10), (-.62, .44, .36, .11), (-.05, .74, .34, .10), (1.5, .4, .4, .12), (-1.75, .42, .42, .12), (2.6, .5, .4, .12), (-2.8, .42, .36, .11), (.95, .72, .34, .10), (-1.1, .86, .30, .09)]), 70, 3)
GULD = himmel(("fff0b0", "ffd488", "ffb088", "e88cac", "a478c4", "6858b4"), _m("fff8dc", "f0a0a8", [(.35, .34, .26, .09), (-.5, .46, .34, .10), (.0, .72, .36, .10), (1.5, .36, .4, .11), (-1.6, .4, .42, .11), (2.7, .5, .4, .12), (-2.7, .42, .36, .11)]), 0, 5)
NATT = himmel(("6c54c8", "4438a8", "2c2a8c", "1c1e70", "121654", "0a0c38"), _m("6a68d8", "3a3098", [(.5, .30, .34, .07), (-.7, .40, .40, .08), (1.6, .34, .4, .09), (-1.8, .4, .42, .09), (2.8, .4, .4, .09)]), 150, 7, [(-.36, .66, 34, "fff4cc", "e0a878"), (.30, .84, 13, "ffc0a0", "c05c84")])
DAG = himmel(("f4f0c4", "dce8c0", "bcdcc4", "98c8c4", "78acc0", "5c8cb4"), _m("fffff0", "c4d4bc", [(.38, .36, .28, .09), (-.45, .50, .36, .10), (.05, .80, .30, .09), (1.6, .4, .4, .11), (-1.7, .4, .42, .11), (2.8, .5, .4, .12)]), 0, 9)
ALP = himmel(("fff4d0", "b8ecf8", "70ccf8", "3ca0f0", "2c70dc", "2848b4"), _m("ffffff", "9cc8f0", [(.52, .40, .28, .09), (-.55, .52, .34, .10), (.0, .86, .36, .10), (1.6, .4, .4, .11), (-1.7, .4, .42, .11), (2.8, .5, .4, .12)]), 0, 11)
FAR = [("d8fff8", "48c4ec", "3850c8"), ("ffe4f4", "ff70b4", "8a34b8"), ("f4ffb0", "74d870", "1c8a88"), ("fff09a", "ff9a40", "c83c70")]
LJ = ((-.42, .62, -.62), "ffe4b0", "a090d8")
# ---------- mark, stigar och staffage
def mark(hf, cf, x0, x1, z0, z1, st, mat=GRAS, s=1, uv=None):
    R = np.random.default_rng(s); X, Z = np.meshgrid(np.arange(x0, x1 + st, st, float), np.arange(z0, z1 + st, st, float)); X, Z = X + R.uniform(-.24, .24, X.shape) * st, Z + R.uniform(-.24, .24, X.shape) * st; Y = hf(X, Z) + 0 * X; return yta(np.stack([X, Y, Z], -1), np.clip(cf(X, Y, Z) * R.uniform(.93, 1.07, X.shape)[..., None], 0, 1.2), mat, None if uv is None else uv(X, Y, Z), upp=True)
def stig(xc, z0, z1, br, hf, st=1.1, far=("f4c890", "c88468"), s=2, kant=True, mat=KULLER):
    """stig som ett band som följer marken, med ljus mitt, mörk kant och kantstenar"""
    R = np.random.default_rng(s); z = np.arange(z0, z1 + st, st); q = np.array([-1.12, -.92, -.4, .15, .55, .92, 1.12]); X = np.stack([xc(z) + br * a * (1 + .10 * np.sin(z * 1.7 + a * 3)) for a in q], 1); Z = np.repeat(z[:, None], len(q), 1); Y = hf(X, Z) + np.array([-.10, .07, .10, .11, .10, .07, -.10]); C = np.stack([fm(far[1], far[0], np.full(len(z), k)) for k in (0, .35, .95, 1., .8, .35, 0)], 1) * R.uniform(.92, 1.07, X.shape)[..., None]; ms = [yta(np.stack([X, Y, Z], -1), C, mat, np.stack([X, Z, 0 * X], -1), upp=True)]
    if kant:
        for k in (-1, 1):
            for a in np.arange(z0, z1, .95): x = float(xc(a)) + k * br * 1.12; ms.append(tf(sten(R.uniform(.17, .30), "b49cd0", int(R.integers(9))), ry(a), (x, float(hf(np.array(x), np.array(a))), a)))
    return cat(*ms)
def pa(hf, x, z): return float(np.asarray(hf(np.array([float(x)]), np.array([float(z)]))).reshape(-1)[0])
def spridd(n, x0, x1, z0, z1, hf, ok, s=1, h0=.18, h1=.42, a="24865c", b="b4ee6c", blad=5): R = np.random.default_rng(s); X, Z = R.uniform(x0, x1, n), R.uniform(z0, z1, n); k = ok(X, Z); X, Z = X[k], Z[k]; return tuva(np.stack([X, hf(X, Z) + 0 * X - .02, Z], 1), R.uniform(h0, h1, len(X)), a, b, s, blad)
def blom(n, x0, x1, z0, z1, hf, ok, s=1, st=.13, far=("ff8ad0", "fff6ea", "ffb83a", "b494ff")): R = np.random.default_rng(s); X, Z = R.uniform(x0, x1, n), R.uniform(z0, z1, n); k = ok(X, Z); X, Z = X[k], Z[k]; return blommor(np.stack([X, hf(X, Z) + 0 * X, Z], 1), far, s, st)
def berg(L, farg=("5a4a9c", "9a78c8", "ffd8c0")): a, b, c = map(hx, farg); return cat(*[tf(lat([(r, 0), (r * .66, h_ * .34), (r * .40, h_ * .62), (r * .16, h_ * .86), (0, h_)], 7, lambda k, A, i=i: np.array([a, mx(a, b, .5), b, mx(b, c, .6), c])[np.rint(k[:, 0] * 4).astype(int)][:, None] * (1 + .10 * np.cos(A * 3 + i))[..., None], BERGM, lambda r_, y_, A, i=i: (r_ * (1 + .22 * np.sin(A * 2 + i) + .10 * np.sin(A * 3)), y_), lambda k, A, h_=h_: np.stack([A * 9, k * h_, k], -1)), None, (x, y, z)) for i, (r, h_, x, y, z) in enumerate(L)])
# ---------- gläntan
xs1 = lambda z: 1.4 * np.sin(np.asarray(z) * .35)
def glh(X, Z): r = np.hypot(X, Z); return np.clip((r - 13) / 12, 0, 1) ** 1.3 * (4.5 + 2.4 * np.sin(X * .33) + 2.0 * np.cos(Z * .29 + 1)) + .30 * np.sin(X * .55) * np.cos(Z * .47)
def fri1(x, z): return ~((np.abs(x - xs1(z)) < 1.9) & (z < 1.6)) & (np.hypot(x, z) > 1.4)
def _glanta():
    g = mark(glh, lambda X, Y, Z: fm("5cc060", "1f8478", nss(3, 22, np.hypot(X, Z))) * (1 - .22 * (np.sin(X * .9 + 1) * np.cos(Z * .8) > .35))[..., None], -34, 34, -34, 34, 1.5); ms = [g, stig(xs1, -26, .6, 1.35, glh)]
    for i in range(30):
        a = i / 30 * 6.283 + _R.uniform(-.1, .1); q = _R.uniform(9, 21); x, z = q * math.sin(a), q * math.cos(a)
        if z < -4 and abs(x) < 6: continue
        ms.append(tf(gran(_R.uniform(5, 10), "14645e", "7cd878") if i % 3 == 0 else svamp(_R.uniform(2.2, 6), _R.uniform(1.6, 3.4), FAR[i % 3]), ry(i), (x, pa(glh, x, z) - .1, z)))
    for i in range(24):
        a, q = _R.uniform(0, 6.28), _R.uniform(2.6, 9); x, z = q * math.sin(a), q * math.cos(a)
        if fri1(np.array(x), np.array(z)): ms.append(tf(svamp(_R.uniform(.45, 1.1), _R.uniform(.35, .7), FAR[i % 4], seg=8), ry(i), (x, pa(glh, x, z), z)) if i % 3 else tf(sten(_R.uniform(.3, .7), "9c88c4", i % 9), ry(i), (x, pa(glh, x, z), z)))
    for x, z, h_ in ((-3.3, -2.2, 2.3), (3.6, -1.2, 2.7), (-4.6, 2.8, 3.2), (4.9, 3.4, 2.9)): ms.append(tf(eldsten(h_, int(h_ * 10)), ry(-.35 * np.sign(x) * -1), (x, pa(glh, x, z), z)))
    ms.append(berg([(9, 13, -20, 0, 38), (12, 18, -4, 0, 46), (10, 14, 14, 0, 42), (13, 20, 27, 0, 40), (12, 16, -34, 0, 34)])); return cat(*ms), cat(spridd(420, -11, 11, -14, 9, glh, fri1), blom(70, -7, 7, -13, 5, glh, fri1, 4))
GL, GLT = _glanta(); STOR = svamp(5.6, 4.4, ("fff48c", "ff9a34", "c83468"), seg=18, sned=.07)
S0 = np.random.default_rng(3); SPO = S0.uniform((-12, .3, -14), (12, 9, 10), (110, 3)); SPF = S0.uniform(0, 6.28, 110); SPK = np.array([hx(c) for c in ("fff0a0", "ffb0f0", "a0fff0")])[S0.integers(0, 3, 110)]
def sporer(b, t, k=1., fart=.5): P = SPO + np.stack([np.sin(t * .8 + SPF) * .5, (t * fart + SPF) % 1.5, np.cos(t * .7 + SPF) * .5], 1); return b.gnistor(P, .11 + .08 * np.sin(t * 5 + SPF * 3), SPK, k)
def glanta(b, t, puls=0., k=1.): b.himmel(KVALL, t * .015).rita(GL).rita(GLT, False); g = math.sin(t * 2 * math.pi / SLAG); s = 1 + .025 * g + puls * .20; b.rita((STOR[0] * [s, 1 + puls * .14 - .025 * g, s], *STOR[1:])); b.glod((0, 3.6, .5), 5 + 3 * puls, "ff9a3c", .08 + .5 * puls); return sporer(b, t, k)
def sikte(im, x, y, r, rot, a=1., hop=0.):
    x, y, r = int(x), int(y), max(20, int(r)); d = math.degrees(rot)
    for tj, c in ((26, (52, 8, 26)), (13, (58, 58, 255))):
        for k in range(4): cv2.ellipse(im, (x, y), (r, r), d, k * 90 + 14, k * 90 + 76, c, tj, cv2.LINE_AA)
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
    q = ut(t / 1.5); hit = t - 3 * SLAG; z = -15.5 + 5.0 * q + 1.0 * ut(hit / .3) * (hit > 0); a = .20 - .28 * q; b = Bild((z * -math.sin(a), 1.7 + .5 * q, z * math.cos(a)), (0, 4.0, 0), .05 * math.sin(t), 1.42, t=t, ljus=LJ, fokus=(0, 0, -2), radie=13); glanta(b, t, .8 * math.exp(-5 * hit) if hit > 0 else 0); im = b.klar(.3); x, y, _z = b.proj((0, 3.5, 0)); la = hit > 0; r = 560 - 330 * ss(t / (3 * SLAG)) if not la else 230 - 30 * math.exp(-6 * hit) * math.sin(hit * 26)
    sikte(im, x + (0 if la else 90 * math.sin(t * 5) * (1 - t / 1.7)), y, r, t * 2.4 * (not la) + (3 * SLAG * 2.4 + .3 * hit if la else 0)); im = blixt(im, .55 * math.exp(-9 * hit) if la else 0, (60, 60, 255)); im = skaka(im, 26 * math.exp(-6 * hit) if la else 0, t); return rader(im, T_[1], t, -2)
sth = lambda X, Z: np.clip((np.abs(X) - 2.4) / 8, 0, 1) ** 1.25 * (4 + 1.6 * np.sin(Z * .33 + X * .2) + 1.2 * np.cos(X * .5)) + .18 * np.sin(Z * .6)
def _allen():
    x0 = lambda z: 0 * np.asarray(z, float); fri = lambda x, z: np.abs(x) > 2.1; ms = [mark(sth, lambda X, Y, Z: fm("64c45c", "1f8478", nss(.5, 6, Y)), -26, 26, -6, 64, 1.5), stig(x0, -4, 62, 1.6, sth)]
    for i in range(30): x = (1 if i % 4 < 2 else -1) * _R.uniform(4.2, 9.5); z = i * 2.0 + 4; ms.append(tf(svamp(_R.uniform(2.8, 6.4), _R.uniform(2, 3.6), FAR[i % 4]) if i % 2 else gran(_R.uniform(5.5, 10), "14645e", "7cd878"), ry(i), (x, pa(sth, x, z) - .1, z)))
    for i in range(9): x = (1 if i % 2 else -1) * 2.9; z = 9 + i * 4.4; ms.append(tf(eldsten(2.0 + .3 * (i % 3), i), ry(-.5 * np.sign(x)), (x, pa(sth, x, z) - .05, z)))
    for i in range(26): x = (1 if i % 2 else -1) * _R.uniform(2.2, 4.4); z = i * 1.3 + 7; ms.append(tf(svamp(_R.uniform(.4, .9), _R.uniform(.35, .6), FAR[i % 4], seg=8), ry(i), (x, pa(sth, x, z), z)))
    ms.append(berg([(12, 20, -18, 0, 84), (15, 26, 2, 0, 92), (13, 21, 20, 0, 86)])); return cat(*ms), cat(spridd(360, -7.5, 7.5, 7, 34, sth, fri, 5), blom(70, -5.5, 5.5, 8, 32, sth, fri, 9))
ALL, ALLT = _allen()
def s2(t, D):
    v = 2.5; stopp = 4.6 * SLAG; tg = min(t, stopp); pz = 26 - v * tg; g = 1 - ss((t - stopp + .1) / .2); u = t - stopp; va = (.85 * math.sin(u * 9.5) if u > 0 else .30 * math.sin(t * math.pi / SLAG)) ; fa = t * math.pi / SLAG; b = Bild((1.15 - .35 * t, .75 + .10 * t, pz - 4.0 + .45 * ss(t / D)), (.02, 1.72, pz), -.06 + .03 * t, 1.42, t=t, ljus=((-.35, .42, -.84), "ffe8c0", "ac9ce0"), fokus=(0, 0, pz + 4), radie=10); b.himmel(KVALL, .1); b.rita(ALL, False).rita(ALLT, False)
    # smyger på tå, tryck och drag i takten
    tr = 1 + .055 * math.sin(2 * fa) * g + (.10 * math.exp(-8 * u) * math.cos(u * 22) if u > 0 else 0); b.rita(tf(agent(fa, 1.05 * g, .20 * g + .02, va, -.05 * g, tryck=tr, glas=-.10 * ss((u - .15) / .12) if u > 0 else 0, ogon=1.1 * ss((u - .15) / .1) if u > 0 else 0, bryn=.15 - .5 * ss(u / .2) if u > 0 else .15), None, (0, pa(sth, 0, pz) + .11, pz))); b.gnistor(SPO * [.5, .4, .4] + [0, .3 + (t * .4) % 1, pz + 1], .05, SPK, .8)
    im = b.klar(.3); hit = t - 5 * SLAG; im = blixt(im, .8 * math.exp(-7 * hit) if hit > 0 else 0); return rader(im, T_[2], t, .08)
# ---------- kanjonen, byggd av hyllor
def cx(z): return 15 * np.sin(np.asarray(z) * .027) + 6 * np.sin(np.asarray(z) * .061 + 1)
def _kanjon():
    R = np.random.default_rng(12); z = np.arange(-24, 424, 4.2); n = len(z); ms = []; X = np.stack([cx(z) + q for q in (-6.2, -3.2, 0, 3.2, 6.2)], 1); Z = np.repeat(z[:, None], 5, 1); ms.append(yta(np.stack([X, 0 * X, Z], -1), np.stack([fm("1a78c0", "48d4e8", np.full(n, k)) for k in (.1, .75, .35, .75, .1)], 1) * R.uniform(.9, 1.1, X.shape)[..., None], VATTEN, np.stack([X, Z, 0 * X], -1), upp=True)); hy = {}
    for sd in (-1, 1):
        prof = [(5.0, -.5), (5.9, .55), (7.3, .9), (7.9, 6.5), (8.7, 10.5), (10.4, 11.2), (10.9, 17), (11.8, 23), (14.2, 24), (15.0, 31), (16.6, 36), (22, 37.5), (34, 45), (60, 60)]; d, y = np.array(prof).T; w_ = np.array([.2, .3, .4, .5, .6, .9, .6, .8, 1.2, 1., 1.4, 2, 4, 6]); J = R.normal(0, 1, (n, len(d))); J = (J + np.roll(J, 1, 0) * .7) / 1.4; bulk = 1.5 * np.sin(z * .19 + sd)[:, None] * (y > 1.); Dd = d + J * w_ * .5 + bulk; Y = y + np.roll(J, 3, 1) * w_ * .6 * (y > .6) + 2.2 * np.sin(z * .11 + sd * 2)[:, None] * (y > 8); X = cx(z)[:, None] + sd * Dd; Z = z[:, None] + R.uniform(-.8, .8, X.shape); P = np.stack([X, Y, Z], -1); hy[sd] = (Dd, Y)
        rk = ["2c8a5c", "6cd068", "50b060", "9a4478", "ff9c70", "ffcf98", "b85088", "ffa478", "ffd8a4", "a04c90", "ff9e7c", "5cc468", "3c9c6c", "2c7c74"]; C = np.stack([np.tile(hx(c), (n, 1)) for c in rk], 1) * R.uniform(.90, 1.08, X.shape)[..., None]; L = np.cumsum(np.concatenate([[0], np.hypot(np.diff(d), np.diff(y))]))
        for a, b_, mt in ((0, 2, GRAS), (2, 4, STEN), (4, 5, GRAS), (5, 7, STEN), (7, 8, GRAS), (8, 10, STEN), (10, 13, GRAS)):
            uv = np.stack([Z, np.repeat(L[None], n, 0) if mt == STEN else X, 0 * X], -1); K = C.copy()
            if mt == GRAS and a in (4, 7): K[:, a], K[:, b_] = hx("e8e888"), hx("4cb060")
            if mt == STEN: K[:, a] = C[:, a] * [.62, .50, .74]
            m = yta(P[:, a:b_ + 1], K[:, a:b_ + 1], mt, uv[:, a:b_ + 1], upp=mt == GRAS)
            if mt == STEN and (m[2][..., 0] * sd).mean() > 0: m = (m[0], m[1], -m[2], *m[3:])
            ms.append(m)
    f = lambda sd, rad, zz: (float(cx(zz)) + sd * float(np.interp(zz, z, hy[sd][0][:, rad])), float(np.interp(zz, z, hy[sd][1][:, rad])))
    for i, zz in enumerate(range(20, 400, 12)): sd = 1 if i % 2 else -1; x, y = f(sd, 1, zz); ms.append(tf(svamp(_R.uniform(2.6, 5.4), _R.uniform(2, 3.6), FAR[i % 4]), rz(-sd * .14) @ ry(i), (x + sd * .7, y - .1, zz)))
    for i, zz in enumerate(range(26, 400, 21)): sd = -1 if i % 2 else 1; x, y = f(sd, 1, zz); ms.append(tf(eldsten(3.2, i), ry(-sd * 1.0), (x + sd * .5, y - .2, zz)))
    for i, zz in enumerate(range(18, 410, 8)): sd = 1 if i % 2 else -1; rad = (4, 7, 11)[i % 3]; x, y = f(sd, rad, zz); ms.append(tf(gran(_R.uniform(5, 9), "14645e", "7cd878") if i % 2 == 0 else svamp(_R.uniform(3, 5), _R.uniform(2.6, 3.8), FAR[i % 4]), rz(-sd * .08) @ ry(i), (x + sd * (.8 if rad < 11 else 2), y - .3, zz)))
    for i, zz in enumerate((58, 122, 186, 243, 330)):       # vattenfall
        sd = 1 if i % 2 else -1; rr = [10, 8, 7, 5, 4, 3, 1, 0]; pt = [f(sd, r, zz) for r in rr]; P = np.array([[(x - sd * .55, y + .15, zz + w * (1.6 + .18 * k)) for w in (-1, -.35, .35, 1)] for k, (x, y) in enumerate(pt)]); C = np.stack([fm("e8ffff", "5cc8f0", np.linspace(0, 1, len(rr)) * q + (1 - q) * .1) for q in (1, .3, .3, 1)], 1); lg = np.linspace(0, 40, len(rr)); ms.append(yta(P, C, VATTEN, np.stack([P[..., 2] * .8, np.repeat(-lg[:, None], 4, 1), 0 * P[..., 0]], -1)))
    def valv(zz, s):
        u = np.linspace(-.04, 1.04, 12); a = math.pi * u; R2 = np.random.default_rng(s); v = np.linspace(0, 2 * math.pi, 8); q = 2.5 * (1 + .35 * np.abs(np.cos(a)) ** 2) * R2.uniform(.82, 1.18, 12); Ra = np.stack([np.cos(a), 1.1 * np.sin(a), 0 * a], -1); P = np.stack([11 * np.cos(a), 18 * np.sin(a) - .5, 0 * a], -1)[:, None] + q[:, None, None] * (np.cos(v)[None, :, None] * Ra[:, None] + np.sin(v)[None, :, None] * np.array([0, 0, 1.3])); K = fm("8a3c78", "ffb888", .5 + .5 * np.cos(v)[None] * np.ones((12, 1))) * R2.uniform(.88, 1.1, (12, 8))[..., None]; K = np.where((np.cos(v)[None] * np.sin(a)[:, None] > .72)[..., None], hx("70d468"), K); K[:, -1] = K[:, 0]; return tf(yta(P, K, STEN, np.stack([np.repeat(u[:, None] * 30, 8, 1), np.repeat(v[None] * 2.4, 12, 0), 0 * P[..., 0]], -1), True), ry(-math.atan(float(cx(zz + 1) - cx(zz)))), (float(cx(zz)), 0, zz))
    return cat(*ms, *[valv(zz, i) for i, zz in enumerate((92, 150, 214, 300))])
KANT = _kanjon()
def flyg(z, extra=0., t=0.): d = float(cx(z + 3) - cx(z - 3)) / 6; k = float(cx(z + 14) - 2 * cx(z) + cx(z - 14)) / 196; p = np.array([float(cx(z)), 8 + 1.5 * math.sin(z * .06), z]); return p, ry(math.atan(d)) @ rx(-.05) @ rz(kl(-k * 62, -1.1, 1.1) + extra + .05 * math.sin(t * 17))
KD, KL = ("ffb898", .0026, 60), ((-.50, .80, -.34), "ffecc0", "a498e0")
def s3(t, D):
    z = 34 + 58 * t; p, R = flyg(z, .10 * math.sin(t * 9), t); c, _q = flyg(z - 13 + 3 * math.sin(t * 1.3)); m, _q = flyg(z + 16); k = float(cx(z + 14) - 2 * cx(z) + cx(z - 14)) / 196; b = Bild(c + [0, 3.4 - .5 * t, 0], m * .5 + p * .5 + [0, 3.2, 0], k * 26, 1.12, KD, KL, t=t, fokus=p + [0, 0, 14], radie=46); b.himmel(GULD, .2); b.rita(KANT); b.rita(tf(plan_(t * 47, math.sin(t * 13)), R, p + [0, .25 * math.sin(t * 21), 0]))
    n = np.arange(22); zz = z + 6 + (n * 7.3 - t * 40) % 60; b.gnistor(np.stack([cx(zz) + 6 * np.sin(n * 2.4), 6 + 7 * np.cos(n * 1.7) ** 2 + 1, zz], 1), .35, hx("fff0a0"), .8); im = b.klar(.25); return rader(skaka(im, 9 + 5 * math.sin(t * 13), t), T_[3], t, .08, steg=1.5 * SLAG)
def s4(t, D):
    zc = 262.; tp = 2.25 * SLAG; z = zc + 62 * (t - tp) * (1 if t < tp else .8); p, R = flyg(z, 0, t); sv = 1.25 * ss((t - tp + .75) / .5) * (1 - ss((t - tp - .25) / .6)); p[0] += .8; p[1] = 8.2 - 2.2 * math.exp(-((t - tp) / .3) ** 2); cam = np.array([float(cx(zc)) - 1.2, 1.7, zc]); mal = p + [0, .8, 0]
    b = Bild(cam, mal, .12 * math.sin(t * 3), 1.0 + .5 * ss(abs(t - tp) * 1.2), KD, KL, t=t, fokus=(cam[0], 0, zc + (8 if t > tp else -14)), radie=44); b.himmel(GULD, .2); b.rita(KANT); b.rita(tf(plan_(t * 47, math.sin(t * 15) * 2), R @ rz(sv), p)); im = b.klar(.25); return rader(skaka(im, 52 * math.exp(-((t - tp) / .22) ** 2) + 5, t), T_[4], t, .04)
LUT = .27; lh = lambda X, Z: Z * LUT + np.clip((np.abs(X) - 7) / 10, 0, 1) ** 1.3 * (6 + 2.6 * np.sin(Z * .27 + X * .3)) + .22 * np.sin(X * .7) * np.cos(Z * .5)
def _slutt():
    x0 = lambda z: -.8 * np.sin(np.asarray(z) * .2); fri = lambda x, z: np.abs(x - x0(z)) > 3.0; ms = [mark(lh, lambda X, Y, Z: fm("94cc50", "2f9068", nss(4, 20, np.abs(X))) * (1 - .18 * (np.sin(X * .7) * np.cos(Z * .6 + 1) > .3))[..., None], -46, 46, -50, 92, 2.0), stig(x0, -48, 88, 2.4, lh, 1.6, ("f0c488", "c08860"), mat=STEN)]
    for i in range(36): x = (1 if i % 2 else -1) * _R.uniform(7.5, 20); z = i * 2.7 - 36; ms.append(tf(gran(_R.uniform(5, 10), "1c6c58", "a4d868") if i % 3 else svamp(_R.uniform(3, 5.4), 3, FAR[i % 4]), ry(i), (x, pa(lh, x, z) - .2, z)))
    for i in range(7): x = -4.4; z = i * 9 - 28; ms.append(tf(eldsten(2.4, i), ry(-.8 * np.sign(x)), (x, pa(lh, x, z) - .1, z)))
    ms.append(berg([(22, 40, -58, 0, 90), (30, 54, -20, 6, 130), (26, 44, 22, 6, 128), (24, 40, 62, 0, 100), (24, 36, -86, -10, 40), (22, 34, 92, -10, 60), (30, 44, -90, -20, -20), (30, 44, 95, -20, -10)], ("8a5ca8", "d08cb4", "fff0d4"))); return cat(*ms), cat(spridd(420, -9, 13, -34, 26, lh, fri, 11, .25, .55, "4a9048", "e4f070"), blom(110, -7, 11, -32, 22, lh, fri, 14, .16))
LB, LBT = _slutt(); ST = np.random.default_rng(6).uniform(-1, 1, (60, 3))
def s5(t, D):
    ln = SLAG; z = -30 + 37.5 * ut(t / D * 1.15); u = max(0, t - ln); hj = (ln - t) * 7 if t < ln else 1.7 * abs(math.sin(u * 6.2)) * math.exp(-2.4 * u); y = pa(lh, 0, z) + 1.58 + hj; p = np.array([0, y, z]); pi = -LUT * ss((t - ln * .5) / .5) + .14 * math.sin(t * 15) * math.exp(-2 * u) * (t > ln); sq = 1 - .16 * math.exp(-9 * (u % .507)) * math.exp(-1.6 * u) * (t > ln)
    b = Bild((9.0 - 1.8 * t, y + 1.7, z + 12.5 - 3.0 * t), p + [0, 2.0, 0], .05, 1.35, ("ffc8a0", .0022, 50), ((.45, .70, .5), "ffecc0", "a498e0"), t=t, fokus=p + [2, 0, 3], radie=21); b.himmel(GULD, 2.8); b.rita(LB).rita(LBT, False); m = plan_(t * 40, math.sin(t * 11) * 2 * math.exp(-u)); b.rita(tf((m[0] * [2 - sq, sq, 1], *m[1:]), rx(pi) @ rz(.18 * math.sin(t * 11) * math.exp(-1.5 * u)), p))
    if t > ln:
        for i in range(44):
            t0 = ln + (i // 11) * .17; q = t - t0
            if 0 < q < .75: zz = -30 + 37.5 * ut(t0 / D * 1.15); r = ST[i]; P = np.array([r[0] * 1.2 + r[0] * 5 * q, pa(lh, 0, zz) + .3 + (2 + 2 * r[1]) * q * 2 - 2 * q * q, zz + r[2] * 3 * q]); b.rita(tf(klot(.75 * (1 - q / .75) * (.5 + q * 1.6) + .03, mx("fff0cc", "e0a890", abs(r[2])), SLAT, 6, 4), ry(i + q * 4) @ rz(q * 5), P), False)
    return rader(skaka(b.klar(.25), 44 * math.exp(-5 * u) * (t > ln) + 4, t), T_[5], t, .04)
# ---------- ceremonin
def _hydda(): v = hx("d88850"); return tf(cat(lat([(2.75, -.1), (2.55, .9), (2.5, 2.5)], 12, lambda k, A: fm(v * [.45, .40, .60], v, k) * (1 + .07 * np.cos(A * 6))[..., None], STEN), *[lat([(3.7 - q * .98, 2.0 + q * .85), (3.3 - q * .95, 2.6 + q * .85), (2.1 - q * .6, 3.7 + q * .75)], 14, lambda k, A: fm("a8642c", "ffd470", k), HALM, lambda r, y, A, q=q: (r * (1 + .05 * np.cos(A * 7 + q)), y), lambda k, A: np.stack([A * 1.3, k * 1.4, k], -1)) for q in range(3)], lat([(.75, 5.2), (.4, 5.8), (0, 6.6)], 8, lambda k, A: fm("c87a30", "ffe08a", k), HALM), lys(tri([(-.55, .02, -2.72), (.55, .02, -2.72), (.55, 1.6, -2.62), (0, 2.05, -2.60), (-.55, 1.6, -2.62)], ["ffb040", "ffb040", "fff4b0", "fff8d0", "fff4b0"])), *[lada(.22, 2.0, .34, "8a4a38", .8, (k * .72, .95, -2.72), TRA) for k in (-1, 1)], tf(lada(1.9, .26, .4, "a85a40", .9, mat=TRA), rz(.04), (0, 2.08, -2.65)), *[lys(tf(tri([(-.24, -.24, 0), (.24, -.24, 0), (.24, .24, 0), (-.24, .24, 0)], ["ffb040", "ffb040", "fff0a0", "fff0a0"]), ry(k * .72), (k * 1.80, 1.5, -2.0))) for k in (-1, 1)]), None, (0, 0, 8.2))
NL = ((.30, .62, -.72), "8c98f0", "6064d0"); FKL = [(4.1 * math.sin(a), 4.1 * math.cos(a)) for a in np.linspace(.55, 5.73, 8)]; NGL = cat(ton(GL, [.62, .66, .98]), ton(GLT, [.62, .66, .98]), _hydda(), *[tf(cat(ror((0, -.1, 0), (.04, 1.35, 0), .08, "8a5038", TRA, 5, .07), lat([(.08, 1.25), (.21, 1.42), (.23, 1.58), (0, 1.50)], 7, lambda k, A: fm("4a2c50", "a868a0", k)), lat([(.10, .95), (.13, 1.0), (.10, 1.05)], 6, "ffc83a")), rz(.06 * math.sin(i * 3)), (x, pa(glh, x, z), z)) for i, (x, z) in enumerate(FKL)])
OFF = cat(*[tf(svamp(hh, bb, FAR[k]), ry(rr * 9) @ rz(rr), (x, .1, z)) for hh, bb, k, rr, x, z in ((1.8, 1.1, 0, .06, 0, 0), (1.2, .8, 1, .2, -.68, .1), (1.3, .8, 2, -.2, .70, 0), (.85, .6, 3, .1, -.30, -.6), (.8, .5, 1, -.1, .45, -.55))])
def laga(b, x, y, z, fl, t, i=0): b.rita(lys(tf(lat([(0, 0), (.20, .12), (.25, .32), (.13, .62), (0, 1.05)], 6, lambda k, A: np.array([hx("fffbd0"), hx("ffe870"), hx("ffb030"), hx("ff6a20"), hx("e83818")])[np.rint(k[:, 0] * 4).astype(int)][:, None] * np.ones(3), 0, lambda r, y_, A: (r * (1 + .22 * np.sin(A * 2 + y_ * 6 - t * 15 + i)), y_)), rz(.18 * math.sin(t * 9 + i)) @ ry(t * 3 + i), (x, y, z), fl)), False); b.glod((x, y + .4, z), 2.0 * fl, "ff8a30", .30)
def s6(t, D):
    a = -.45 + .5 * t / D; r = 8.8 - 1.7 * ss(t / D); b = Bild((r * math.sin(a), 2.0 + .3 * t, -r * math.cos(a)), (0, 2.25, 0), .02, 1.45, ("3a2c90", .010, 14), NL, t=t, fokus=(0, 0, 1), radie=12); b.himmel(NATT, t * .03); b.rita(NGL); tn = kl((t - .1) / (D * .7)) * 8; pu = 1 + .05 * math.sin(t * 2 * math.pi / SLAG); b.rita((OFF[0] * [2 - pu, pu, 2 - pu], OFF[1] * (1 + .09 * tn), *OFF[2:])); b.glod((0, 1.1, -.2), 1.6 + .2 * tn, "38c8ff", .05 * tn); b.glod((0, 1.3, 5.2), 3.4, "ffc060", .22)
    w = ss(tn / 8); b.rita(tf(ton(aventyrare(t, (rx(-1.0 - 1.1 * w) @ rz(-.5), rx(.5)) and ((rx(-.9 - 1.3 * w) @ rz(-.45), rx(.5)), (rx(-.9 - 1.3 * w) @ rz(.45), rx(.5))), ogon=1.0 + .4 * w, mun=.4 + .7 * w), [1.75, 1.35, 1.15]), ry(-.95), (-1.9, pa(glh, -1.9, .3) + .04 * math.sin(t * 12), .3)))
    b.rita(tf(ton(agent(0, 0, .0, -.4 + .15 * math.sin(t * 4), armar=((rx(-1.15) @ rz(.55), rx(-1.0) @ rz(.9)), (rx(-1.15) @ rz(-.55), rx(-1.0) @ rz(-.9))), vaska=False, bryn=.35, mun=-.3), [1.75, 1.35, 1.15]), ry(1.05), (2.0, pa(glh, 2.0, .4), .4)))
    for i, (x, z) in enumerate(FKL):
        q = kl((t - .1 - i * D * .7 / 8) / .12)
        if q > 0: laga(b, x + .04, pa(glh, x, z) + 1.5, z, q * (1 + .16 * math.sin(t * 23 + i * 2)) + .9 * math.exp(-9 * (t - .1 - i * D * .7 / 8)), t, i)
    n = 50; f = np.arange(n) * 2.4; hh = (np.arange(n) * .37 + t * 1.3) % 6; b.gnistor(np.stack([np.sin(f + t) * (.6 + hh * .35), .6 + hh, np.cos(f + t) * (.6 + hh * .35)], 1), .12, SPK[:n], tn / 8); return rader(b.klar(.35), T_[6], t, .04)
RI, SE = 64, 24; PAL = np.array([hx(c) for c in ("ff3f8e", "ff8a30", "ffe04a", "48e08c", "30b8ff", "8a4bff")]); SVV = [svamp(1.4, 1.1, f) for f in FAR]
def s7(t, D):
    f = t * 13 + 4.5 * t * t; an = np.arange(SE + 1) / SE * 2 * math.pi; st = .85; zz = np.arange(RI + 1) * st * (1 + np.arange(RI + 1) * .010) - f % st - 1; k0 = math.floor(f / st); w = (zz + f); ce = np.stack([1.7 * np.sin(zz * .11 + t * 1.6), 1.7 * np.cos(zz * .09 + t * 1.2)], 1); c0 = np.array([1.7 * math.sin(t * 1.6), 1.7 * math.cos(t * 1.2)]); tw = w * .075 + t * .6; ra = 3.2 + .5 * np.sin(w * .62) + .25 * np.sin(w * 1.9); fl = 1 + .10 * np.cos(an * 6); A = an[None] + tw[:, None]; P = np.stack([ra[:, None] * fl[None] * np.cos(A) + ce[:, :1] - c0[0], ra[:, None] * fl[None] * np.sin(A) + ce[:, 1:] - c0[1], np.repeat(zz[:, None], SE + 1, 1)], -1)
    i, j = np.indices((RI + 1, SE + 1)); j = j % SE; id_ = i + k0; blad = np.abs(j % 8 - 4); mo = (id_ // 2 + blad) % 6; C = PAL[mo] * np.where((id_ + blad) % 2, 1.12, .62)[..., None]; C[(j % 4 == 0) & (id_ % 4 == 0)] = hx("fffbe0"); C = C * (1 + .28 * np.sin(id_ * .8 - t * 12))[..., None]; b = Bild((0, 0, 0), (0, 0, 5), .35 * math.sin(t * 1.3), .95 + .30 * ss(t / D), ("fff4cc", 0, 0), ((.2, .7, -.7), "fff4dc", "c8b8f0"), t=t, fokus=(0, 0, 5), radie=8); fg = np.clip((zz - 10) / 34, 0, 1)[:, None, None]; vv = lys(yta(P, C * (1 - fg) + hx("fff4cc") * fg, SLAT, None, True)); yk = vv[1].max(-1, keepdims=True).argmax(1)[:, None]; hel = np.take_along_axis(vv[1], np.repeat(yk, 3, 2), 1); b.rita((vv[0], .72 * hel + .28 * vv[1], *vv[2:]), False)
    for n in range(8): z = (n * 6.0 - f * .9) % 46 + .8; g = n * 2.4 + t * .8; e = np.array([1.7 * math.sin(z * .11 + t * 1.6) - c0[0], 1.7 * math.cos(z * .09 + t * 1.2) - c0[1], z]); b.rita(tf(SVV[n % 4], rz(g + math.pi / 2 + t) @ rx(t * 2 + n), e + [1.9 * math.cos(g), 1.9 * math.sin(g), 0]), False)
    zf = 6.6 - 1.5 * ss(t / D) + .3 * math.sin(t * 4); sv = lambda q: math.sin(t * 7 + q); fig = aventyrare(t, ((rz(-1.5 + .3 * sv(0)), rz(-.4)), (rz(1.5 + .3 * sv(1)), rz(.4))), ((rx(.5 * sv(2)) @ rz(-.4), rx(-.5)), (rx(.5 * sv(4)) @ rz(.4), rx(-.5))), ogon=1.5, mun=1.3, blick=(math.sin(t * 9), math.cos(t * 9))); fig = tf(fig, t=(0, -1.1, 0)); b.rita(tf(fig, rz(.5 * math.sin(t * 2.2) + .2) @ ry(.6 * math.sin(t * 1.9)) @ rx(-.25), (.25 * math.sin(t * 3), -.75 + .25 * math.cos(t * 2.6), zf), 1.15), False)
    Q = np.random.default_rng(2).uniform(-1, 1, (70, 3)); z = (Q[:, 2] * 20 + 20 - f * 1.6) % 40 + .5; b.gnistor(np.stack([Q[:, 0] * 2.6, Q[:, 1] * 2.6, z], 1), .12, hx("ffffff"), .9); im = b.klar(.3); im = blixt(im, .9 * math.exp(-7 * t) + ss((t - D + .22) / .22) * .95, (225, 250, 255)); return rader(im, T_[7], t, .06)
# ---------- busken
plh = lambda X, Z: .22 * np.sin(X * .5) * np.cos(Z * .4) + nss(10, 30, Z) * (3 + 1.5 * np.sin(X * .2)); _al = lambda x, z: x < 99
PLA = cat(mark(plh, lambda X, Y, Z: fm("ccc064", "78a468", nss(0, 20, Z + 4)) * (1 - .15 * (np.sin(X * .8) * np.cos(Z * .7) > .3))[..., None], -28, 28, -9, 42, 1.5), *[tf(gran(_R.uniform(4, 8), "3c7c5c", "c4d47c"), ry(x), (x * 1.1 + _R.uniform(-.6, .6), pa(plh, x, 13) - .1, _R.uniform(9, 17))) for x in range(-16, 17, 3)], *[tf(sten(_R.uniform(.25, .6), "b4a8a8", i), ry(i), (_R.uniform(-5, 5), .05, _R.uniform(-1.5, 5))) for i in range(9)], berg([(16, 22, -26, 0, 58), (20, 28, 2, 0, 66), (17, 24, 30, 0, 60)], ("88a890", "b8c8a0", "f4f0d0"))); PLT = cat(spridd(300, -7, 7, -4, 9, plh, _al, 21, .22, .5, "88944c", "f0e888"), blom(26, -5, 5, -3, 6, plh, _al, 22, .14, ("fff6ea", "ffc84a"))); BU = tf(buske(1.35, "2a7848", "a8e868"), None, (1.0, .1, .6))
def s8(t, D):
    b = Bild((-.3 + .5 * ss(t / D), 1.45, -5.2 + .5 * ss(t / D)), (.10, 1.85, 0), 0, 1.36, ("dce4c0", .004, 20), ((-.40, .52, -.80), "fff4cc", "c4c4d4"), t=t, fokus=(0, 0, 1), radie=9); b.himmel(DAG, .1); b.rita(PLA).rita(PLT, False); hopp = 1.75 * SLAG; x = -3.8 + 4.8 * kl(t / hopp); q = t - hopp; fl = lambda k: math.sin(t * 34 + k)
    if q < .2: flyg_ = q > -.24; b.rita(tf(agent(t * 25, 1.15 if not flyg_ else .3, .10, 1.0 if not flyg_ else .5, armar=((rx(-2.5 + .35 * fl(0)) @ rz(-.3), rx(.4)), (rx(-2.5 - .35 * fl(0)) @ rz(.3), rx(.4))), vaska=False, glas=None, ogon=1.5, bryn=-.45, mun=1.3, tryck=1 + .10 * math.sin(t * 25) + .12 * flyg_), rz(-.10 - .5 * flyg_) @ ry(-1.15), (x, .1 + 1.7 * math.sin(math.pi * kl((q + .24) / .46)) * flyg_ - max(0, q) * 7, .75)))
    sk = .16 * math.sin(t * 46) * (q > .1) * (.35 + .65 * (math.sin(t * 11.7) > -.1)); b.rita((BU[0] + np.stack([BU[0][..., 1] * sk, np.abs(BU[0][..., 1] * sk) * .6, BU[0][..., 1] * 0], -1), *BU[1:]))
    if q > .2: u = q - .2; hy = 1.75 + max(0, 2.2 * math.sin(min(math.pi, u * 3.4))) + abs(sk) * 1.5; b.rita(tf(HATT, ry(u * 11 * (u < .92)) @ rz(.6 * math.sin(u * 12) * math.exp(-u)), (1.0, hy - .15, .35), 1.0))
    if q > 1.0:      # två ögon tittar fram
        o = fj((q - 1.0) / .3, 6, 12) * (.12 if .28 < (q % .62) < .34 else 1)
        for k in (-1, 1): an = np.linspace(0, 6.283, 10)[:-1]; E = np.array([1.0 + k * .19, 1.18 + abs(sk) * .4, -.55]); b.rita(tf(cat(tri([(.15 * math.cos(a), .19 * o * math.sin(a), 0) for a in an], "ffffff", LYS), tri([(.065 * math.cos(a) - .03, .09 * o * math.sin(a), -.03) for a in an], "1c1230", LYS)), None, E), False)
    if q > .3:
        for i in range(10):
            u = (q - .3 - i * .11) % 1.1 / 1.1
            if q - .3 - i * .11 > 0: b.rita(tf(klot(.24 * math.sin(math.pi * u) + .02, mx("d8f078", "80b048", u), SLAT, 6, 4), ry(i + u * 3), (1.0 + 1.5 * math.sin(i * 2.1) * (.5 + u), 1.0 + 1.7 * u, .2 + .5 * math.cos(i * 1.3))), False)
    return rader(b.klar(.15), T_[8], t, .04, steg=2 * SLAG)
# ---------- labbet
def kolv(fa, ni=.55): fa = hx(fa); g = hx("d4ecff"); return cat(lat([(.0, 0), (.42, .0), (.50, .07), (.44, .20), (.30, ni), (0, ni + .01)], 9, lambda k, A: fm(fa * .62, np.minimum(fa * 1.2 + .06, 1.15), k) * (1 + .10 * np.cos(A * 2 + 2))[..., None], SLAT), lat([(.30, ni), (.13, .98), (.12, 1.20), (.18, 1.27), (.17, 1.33), (.10, 1.31)], 9, lambda k, A: mx(g, fa, .22) * (.85 + .25 * np.cos(A * 2 + 2))[..., None], SLAT))
def _rum():
    g = mark(lambda X, Z: 0 * X, lambda X, Y, Z: fm("9068c0", "4c3890", nss(-6, 5, Z)), -15, 15, -10, 4, 1.25, TEGEL); x, y = np.meshgrid(np.linspace(-15, 15, 21), np.linspace(0, 20, 14)); C = fm("8860c4", "2c2068", nss(1, 11, y)) * (1 + .35 * np.exp(-((x - 1.9) ** 2 + (y - 4.3) ** 2) / 8))[..., None]; w_ = yta(np.stack([x, y, 0 * x + 4], -1), C, TEGEL, np.stack([x, y, 0 * x], -1)); w_ = (*w_[:2], np.broadcast_to(np.array([0, 0, -1.]), w_[2].shape).copy(), *w_[3:]); ms = [g, w_, lada(7.8, .24, 1.9, "d8803c", .97, (0, 1.05, 0), TRA, "8a4030"), lada(7.0, .30, .10, "a85a34", 1, (0, .84, -.75), TRA), *[lada(.30, 1.0, .30, "a05838", .8, (x_, .5, z), TRA) for x_ in (-3.4, 3.4) for z in (-.6, .6)], *[tf(lada(4.6, .16, .7, "d8884c", 1, mat=TRA), rz(r), (x_, y_, 3.55)) for x_, y_, r in ((-3.4, 2.4, .015), (-3.4, 3.6, -.02), (4.3, 2.4, .0))]]
    ms += [tf(kolv(("ff5fb0", "5fe0a0", "ffc04a", "5fb8ff")[i % 4]), rz(_R.uniform(-.06, .06)), (-5 + (i % 4) * 1.0, 2.48 + 1.2 * (i // 4), 3.5), .74) for i in range(8)] + [tf(lada(.24, _R.uniform(.5, .8), .45, ("d84a5a", "4a7ad8", "f0b040", "5ab888", "9a5ad0")[i % 5], .95), rz(_R.uniform(-.08, .08)), (2.8 + i * .28, 2.78, 3.5)) for i in range(9)] + [tf(svamp(.75, .55, FAR[3], seg=8), None, (5.9, 2.48, 3.4)), tf(lada(1.2, .9, .05, "f4ecd4", 1), rz(.07), (-1.0, 4.4, 3.9)), tf(lag_(.30, (0, 0, 0), .9, ("c83048", "e8503a"), "ff9a50"), rz(.07), (-1.0, 4.42, 3.85))]; return cat(*ms)
RUM = _rum(); KLO = cat(tf(lat([(0, .03), (.86, .03), (.90, .16), (1.08, .16), (1.12, .05), (1.08, 0)], 16, lambda k, A: np.where((k > .30)[..., None], fm("a8582c", "ffd050", .5 + .5 * np.sin(A)), hx("fff6dc")), SLAT), rx(-math.pi / 2)), *[tf(lada(.07 if k % 3 else .11, .18, .04, "3a2060"), rz(k * math.pi / 6), (.70 * math.sin(-k * math.pi / 6), .70 * math.cos(k * math.pi / 6), -.08)) for k in range(12)], *[tf(klot(.22, "ffd050", SLAT, 7, 4), None, (k * .62, 1.05, 0)) for k in (-1, 1)])
def s9(t, D):
    a = -.34 + .54 * ss(t / D); b = Bild(((6.3 - .55 * t) * math.sin(a), 2.4, -(6.3 - .55 * t) * math.cos(a)), (.1, 2.70, .8), .03 * math.sin(t * 2), 1.45, ("2a1a50", 0, 9), ((-.22, .42, -.88), "ffe4b8", "b49ce4"), t=t, fokus=(0, 1, 1), radie=9); b.rita(RUM); sh = math.sin(t * 24); v = 10 * t + 7 * t * t; b.rita(tf(cat(KLO, *[tf(lada(tj, l, .05, "e8443a" if l > .6 else "3a2060", .5), rz(-q), (l * .42 * math.sin(q), l * .42 * math.cos(q), -.14 - .03 * (l > .6))) for q, l, tj in ((v, .74, .09), (v / 12, .50, .13))]), rz(.10 * math.sin(t * 38) * kl(t / D)), (1.9, 4.3, 3.7), 1.15))
    P = tf(kolv("6cff9a"), rz(.3 * sh) @ rx(-1.4), (0, -.22, -.1), .55); b.rita(tf(agent(0, 0, .06 * math.sin(t * 3), .45 * math.sin(t * 5), .06 * sh, armar=((rx(-1.75 + .30 * sh) @ rz(-.25), rx(-.7)), (rx(-1.75 - .30 * sh) @ rz(.25), rx(-.7))), hatt=False, vaska=False, rockv=True, glas=None, ogon=1.15 + .25 * kl(t / D), bryn=-.2 + .5 * (t > D * .5), mun=.7, tryck=1 + .03 * sh), None, (.05, .30, .95), 1.32))
    for i, (x, fa, s) in enumerate(((-2.7, "5cff9a", 1.25), (-1.35, "ff6fc8", .95), (1.45, "ffd04a", 1.0), (2.8, "5cd0ff", 1.3))):
        pu = 1 + .06 * math.sin(t * 14 + i * 2) * (1 + t); b.rita(tf(kolv(fa), ry(i) @ rz(.05 * math.sin(t * 17 + i) * kl(t)), (x, 1.17, -.35), s * pu)); b.glod((x, 1.6, -.9), 1.15 * s, fa, .20 + .08 * math.sin(t * 9 + i))
        for j in range(5): u = (t * (1.1 + .3 * i) + j * .2 + i * .13) % 1; b.rita(tf(klot(.15 * s * (1 - u * .6), mx(fa, "ffffff", .35), SLAT, 6, 4, fa), ry(j), (x + .16 * math.sin(j * 2 + t * 6), 1.17 + 1.3 * s + 1.7 * u, -.35)), False)
    kn = D - SLAG; im = b.klar(.3); im = skaka(im, 30 * (t - kn) / SLAG, t) if t > kn else im; return rader(im, T_[9], t, .04, steg=.75 * SLAG)
# ---------- molekylen (psilocybin: indolring, fosfatgrupp på 4, dimetylaminoetyl på 3)
AT = [("C", 0, 1), ("C", -.866, .5), ("C", -.866, -.5), ("C", 0, -1), ("C", .866, -.5), ("C", .866, .5), ("C", 1.817, .809), ("C", 2.405, 0), ("N", 1.817, -.809), ("O", 0, 2), ("P", -.85, 2.55), ("O", -1.65, 3.1), ("O", -1.5, 1.7), ("O", -.35, 3.45), ("C", 2.15, 1.78), ("C", 3.13, 1.99), ("N", 3.45, 2.95), ("C", 4.4, 3.2), ("C", 2.75, 3.68)]
BI = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (5, 6), (6, 7), (7, 8), (8, 4), (0, 9), (9, 10), (10, 11), (10, 12), (10, 13), (6, 14), (14, 15), (15, 16), (16, 17), (16, 18)]; AF = {"C": ("8a5ce0", .40), "N": ("38c0ff", .46), "O": ("ff4a5a", .46), "P": ("ffb82a", .60)}; AR_ = np.random.default_rng(12).normal(0, 1, (19, 3)); AR_ /= np.linalg.norm(AR_, axis=1)[:, None]; KUL = {k: klot(r, c, SLAT, 9, 6) for k, (c, r) in AF.items()}
aph = lambda X, Z: -3.3 + .3 * np.sin(X * .5) * np.cos(Z * .4) + nss(6, 24, np.abs(X)) * 2.5 - nss(12, 28, Z) * 8
APL = cat(mark(aph, lambda X, Y, Z: fm("74d054", "2c9c78", nss(2, 22, Z)) * (1 - .16 * (np.sin(X * .8) * np.cos(Z * .7 + 2) > .3))[..., None], -36, 36, -12, 34, 1.5), berg([(17, 30, -26, -12, 40), (22, 42, -4, -12, 52), (17, 31, 17, -12, 42), (22, 40, 38, -12, 54), (20, 36, -48, -12, 56), (14, 24, 6, -12, 36)], ("4c68b0", "88a4dc", "ffffff")), *[tf(gran(_R.uniform(3.5, 7), "186858", "84dc70"), ry(i), ((1 if i % 2 else -1) * _R.uniform(7.5, 20), -3.3, _R.uniform(3, 14))) for i in range(18)])
def _stuga(): return tf(cat(lada(3.0, 1.7, 2.6, "f8ecd8", 1, (0, .85, 0), SLAT, "c8a890"), lada(3.1, 1.0, 2.7, "b8683c", 1, (0, 2.1, 0), TRA, "7a3c2c"), *[tf(lada(2.5, .20, 3.5, "d84a38", 1, mat=TRA, bot="8a2434"), rz(k * -.62), (k * .95, 3.05, 0)) for k in (-1, 1)], *[tri([(x - .3, .7, -1.32), (x + .3, .7, -1.32), (x + .3, 1.35, -1.32), (x - .3, 1.35, -1.32)], ["ffd060", "ffd060", "fff4b0", "fff4b0"], LYS, .01) for x in (-.8, .8)]), ry(.5), (-6.2, -3.2, 7.5), 1.15)
APT = cat(_stuga(), spridd(330, -9, 9, -8, 12, aph, _al, 31, .22, .5, "2f9050", "c8f470"), blom(110, -8, 8, -7.5, 9, aph, _al, 24, .15, ("ff80c8", "ffffff", "ffd040", "6a8aff")))
def s10(t, D):
    b = Bild((2.0 * math.sin(t * .6 - .5), .2, -10.4 + .6 * t), (0, .9, 0), .02, 1.42, ("c8ecfc", .0012, 40), ((-.42, .72, -.55), "fff4d4", "a0b0e8"), t=t, fokus=(0, -1, 0), radie=12); b.himmel(ALP, .1); b.rita(APL).rita(APT, False); R = ry(.55 * math.sin(t * 1.5 - .6)) @ rx(.12 * math.sin(t * 2)); sn = 2 * SLAG; hit = t - sn; P = []
    for i, (e, x, y) in enumerate(AT): q = ss((t - .02 - i * .022) / (sn - .46)); q = q ** 1.5; P.append(np.array([x - .95, y - 1.05, 0]) * .92 + AR_[i] * 15 * (1 - q) * [1, 1, .5])
    pu = 1 + .22 * math.exp(-6 * hit) * math.cos(hit * 16) * (hit > 0); P = (np.array(P) @ R.T) * pu + [.2, 1.55, 0]; w = ss(hit / .12) if hit > 0 else 0; hp = abs(math.sin(hit * 2 * math.pi / SLAG)) * .22 * (hit > 0)
    b.rita(tf(forskare(t, ((rx(-1.0 - 1.9 * w) @ rz(-.35), rx(-.3)), (rx(-1.0 - 1.9 * w) @ rz(.35), rx(-.3))), mun=.5 + .8 * w, ogon=1.0 + .35 * w, bryn=-.15 - .3 * w), ry(.25 * math.sin(t * 3)), (-2.5, pa(aph, -2.5, -.6) + hp, -.6), 1.5))
    if hit > -.06:
        for a, c in BI: b.rita(ror(P[a], P[c], .13, "fff0d8", SLAT, 5))
    for i, (e, x, y) in enumerate(AT): b.rita(tf(KUL[e], ry(t * 2 + i), P[i], pu))
    if hit > 0: n = 60; a = np.arange(n) * 2.399; r = 9 * ut(hit / .9) * (.4 + .6 * (np.arange(n) % 7) / 6); b.gnistor(np.stack([np.cos(a) * r, np.sin(a) * r + 1.6, np.full(n, .5)], 1), .38, SPK[:n], (1 - kl(hit / 1.0))); b.glod((0, 1.6, 1), 6, "fff0a0", .6 * math.exp(-3 * hit))
    im = b.klar(.2); im = blixt(im, .85 * math.exp(-8 * t) + (.7 * math.exp(-9 * hit) if hit > 0 else 0)); im = skaka(im, 26 * math.exp(-6 * hit) if hit > 0 else 0, t); rader(im, T_[10], t, .04)
    if hit > 0: lagg(im, PSI, 515, 1400, kl(hit / .05), 1 + 1.1 * math.exp(-11 * hit), -.03, True)
    return im
SK = np.random.default_rng(21); SKN = 34; SKA = SK.uniform(0, 6.283, SKN); SKV = SK.uniform(2.5, 7, SKN); SKS = SK.uniform(-1, 1, (SKN, 3)); BIT = tri([(-1, -.6, 0), (.9, -.8, 0), (.2, 1, 0)], ["ff2a4a", "ff5a5a", "ffb0a0"], LYS, .12)
def s11(t, D):
    kr = 3 * SLAG; hit = t - kr; u = max(0, hit); q = ss((t - 4 * SLAG) / (D - 4 * SLAG)); a = -.25 + .10 * t + .25 * q; r = 10.8 + 3.2 * q; b = Bild((r * math.sin(a), 2.2 + 3.2 * q, -r * math.cos(a)), (0, 4.0 + .5 * q, 0), .02 * math.sin(t), 1.42, t=t, ljus=LJ, fokus=(0, 0, -2), radie=14); glanta(b, t, 1.15 * math.exp(-3 * u) * (hit > 0)); M = np.array([0, 3.5, 0])
    # CIA:s man försöker styra svampen och blåser iväg
    if hit <= 0: k = t / kr; b.rita(tf(agent(0, 0, .15, .1, armar=((rx(-1.6 + .1 * math.sin(t * 40)), rx(-.2)), (rx(-1.6 - .1 * math.sin(t * 40)), rx(-.2))), vaska=False, glas=None, ogon=.8 + .7 * k, bryn=.3 - .7 * k, mun=.9 * k, tryck=1 + .04 * math.sin(t * 40) * k), ry(math.pi - .5), (-1.9, pa(glh, -1.9, -4.2), -4.2)))
    elif u < 1.5: p = np.array([-1.9 - 6 * u, 1.0 + 9 * u - 6.5 * u * u, -4.2 - 1.0 * u]); fi = tf(agent(0, 0, armar=((rx(-2.6) @ rz(-.7), rx(0)), (rx(-2.6) @ rz(.7), rx(0))), hatt=False, vaska=False, glas=None, ogon=1.5, bryn=-.5, mun=1.3), t=(0, -1, 0)); b.rita(tf(fi, rz(u * 9) @ ry(.6), p)); b.rita(tf(HATT, rz(-u * 12), p + [1.2 * u, 1.6 + 2.2 * u, 0]))
    if hit > 0:
        for i in range(SKN):
            if u < 1.4: d = np.array([math.cos(SKA[i]), math.sin(SKA[i]), -.9 + .5 * SKS[i, 0]]); b.rita(tf(BIT, rz(u * 9 * SKS[i, 1]) @ ry(u * 8 * SKS[i, 2]), M + d * (2 + SKV[i] * u * 1.3) + [0, -4 * u * u, -2], .42 * (1 - u / 1.5)), False)
        n = 200; g = np.arange(n) * 2.399; el = np.arcsin(np.linspace(-.25, 1, n)); rr = (1.5 + 13 * ut(u / 2.6)) * (.45 + .55 * ((np.arange(n) * 7) % 11) / 10); b.gnistor(M + np.stack([np.cos(el) * np.cos(g) * rr, np.sin(el) * rr * .8 + .4 * np.sin(t * 2 + g), np.cos(el) * np.sin(g) * rr], 1), .22 + .09 * np.sin(t * 9 + g), SPK[np.arange(n) % 110], min(1., 1.3 - u * .15)); b.glod(M, 4 + 14 * ut(u), "ffd060", .75 * math.exp(-1.6 * u))
        for k in range(20):
            aa = k / 20 * 6.283; R_ = 2 + 17 * ut(u / 1.2)
            if u < 1.2: b.glod((R_ * math.cos(aa), .4, R_ * math.sin(aa)), 1.6, "ffe08a", .6 * (1 - u / 1.2))
    im = b.klar(.35)
    if hit <= 0: x, y, _z = b.proj(M); k = t / kr; sikte(im, x + 70 * k * math.sin(t * 38) + 30 * math.sin(t * 7), y + 55 * k * math.cos(t * 31), 215 + 80 * k * math.sin(t * 27), t * 5 * math.sin(t * 9))
    im = blixt(im, .9 * math.exp(-6 * hit) if hit > 0 else 0, (190, 240, 255)); im = skaka(im, 38 * math.exp(-4 * hit) if hit > 0 else 6 * t, t); by = 4 * SLAG + .02; rader(im, T_[11], t, .05, by); rader(im, T_[12], t, by + .05)
    if t > 5 * SLAG: g = ss((t - 5 * SLAG) / .3); lagg(im, LOG, 80, 1325, g); lagg(im, KAL, 80, 1400, g)
    return im
VAL = [int(x) - 1 for x in os.environ.get("SCENER", "").split(",") if x]; SC = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11]; GR = START + [SLUT]
def bild(i, t): return SC[i](t, GR[i + 1] - GR[i])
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
    import musik_spionen, shutil; mal = ARG[1]; mapp = tempfile.mkdtemp(); lager_ = mal[:-4] + "_scener"; os.makedirs(lager_, exist_ok=True); jobb = [(i, a, b, lager_) for i, a, b in ramar() if i in VAL or not os.path.exists(f"{lager_}/s{i:02d}.mp4")]
    with Pool(2) as p: p.map(rendera, sorted(jobb, key=lambda j: j[1] - j[2]), chunksize=1)
    open(f"{mapp}/l.txt", "w").write("".join(f"file '{lager_}/s{i:02d}.mp4'\n" for i in range(len(SC)))); musik_spionen.skriv(f"{mapp}/m.wav", START, SLUT, TAKT)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{mapp}/l.txt", "-i", f"{mapp}/m.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "aresample=176400,alimiter=limit=0.71:attack=2:release=60:level=0,aresample=44100", "-c:a", "aac", "-b:a", "224k", "-shortest", "-movflags", "+faststart", f"{mapp}/u.mp4"], check=True); shutil.move(f"{mapp}/u.mp4", mal); print("klar", mal)
