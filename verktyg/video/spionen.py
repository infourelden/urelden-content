"""Film i PS1-stil: CIA och svampen (samma fakta som p2_spionen, John Marks 1979 kap 7).
python3 spionen.py ut.mp4   |   python3 spionen.py --stillbilder mapp"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); ARG = [os.path.abspath(a) if i and not a.startswith("--") else a for i, a in enumerate(sys.argv)]
from ps1 import *
from multiprocessing import Pool
TAKT = 60 / 112 * 4; SLAG = TAKT / 4
START = [b * TAKT for b in (0, 1.5, 3, 4.5, 5.5, 6.5, 7.5, 9, 10, 11.5, 12.5)]; SLUT = 14.5 * TAKT
KVALL = himmel(("ffd27a", "ff8a5c", "e0508f", "8a3fb0", "3c2a8c", "1c1a5a"), 2, 40); NATT = himmel(("7a3fa8", "4a2c9a", "2c2480", "181a5c", "0c1038"), 5, 160)
DAG = himmel(("e8e0b0", "bcd0b8", "9cbcc0", "88a8b8"), 3); ALP = himmel(("ffe0a0", "78d0f0", "2f98e8", "2a5fd0", "3038a8"), 7)
def mark(hf, cf, x0, x1, z0, z1, st):
    X, Z = np.meshgrid(np.arange(x0, x1 + st, st, float), np.arange(z0, z1 + st, st, float)); Y = hf(X, Z); C = cf(X, Y, Z); P = np.stack([X, Y, Z], -1); a, b, c, d = P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]; e, f, g, k = C[:-1, :-1], C[:-1, 1:], C[1:, 1:], C[1:, :-1]
    i, j = np.indices(a.shape[:2]); ru = np.where((i + j) % 2, 1., .86)[..., None, None]
    v = np.concatenate([np.stack([a, b, c], 2).reshape(-1, 3, 3), np.stack([a, c, d], 2).reshape(-1, 3, 3)]); q = np.concatenate([(np.stack([e, f, g], 2) * ru).reshape(-1, 3, 3), (np.stack([e, g, k], 2) * ru).reshape(-1, 3, 3)]); return v, q
def fm(a, b, k): return hx(a) * (1 - k[..., None]) + hx(b) * k[..., None]
# ---------- gläntan
def glh(X, Z): r = np.hypot(X, Z); return np.clip((r - 13) / 12, 0, 1) ** 1.5 * (5 + 2.2 * np.sin(X * .5) + 2 * np.cos(Z * .43 + 1)) + .12 * np.sin(X * 1.1) * np.cos(Z * .9)
def glc(X, Y, Z):
    c = fm("58d890", "2a8f9a", np.clip(np.hypot(X, Z) / 26, 0, 1)); st = np.abs(X - 1.4 * np.sin(Z * .35)) < 1.3; c[st & (Z < 1)] = hx("ffcf8a"); r = np.hypot(X, Z); sp = np.sin(np.arctan2(Z, X) * 3 + r * 1.5) > .35; c[sp & (r < 7.5) & ~st] = hx("8cf08a"); return c
GL = mark(glh, glc, -30, 30, -30, 30, 1.0); _R = random.Random(8); FAR = [("9af7ff", "3f9cf0", "5a35c8"), ("ffd0f5", "ff5fb0", "8a2fc0"), ("d8ffa0", "4fd08a", "1f7f9a"), ("ffe27a", "ff8a3c", "c03a78")]
KRING = []
for i in range(26):
    a = i / 26 * 6.283 + _R.uniform(-.1, .1); r = _R.uniform(9, 19); x, z = r * math.sin(a), r * math.cos(a)
    if z < -5 and abs(x) < 6: continue
    y = float(glh(np.array(x), np.array(z))) - .1; KRING.append(tf(gran(_R.uniform(4, 8), "1f6a7a", "4fc89a") if i % 3 == 0 else svamp(_R.uniform(1.6, 5), _R.uniform(1.2, 2.8), FAR[i % 3]), ry(i), (x, y, z)))
for i in range(22): a = _R.uniform(0, 6.28); r = _R.uniform(2.6, 8); KRING.append(tf(svamp(_R.uniform(.3, .9), _R.uniform(.25, .55), FAR[i % 4]), None, (r * math.sin(a), 0, r * math.cos(a))))
KRING = cat(*KRING); STOR = svamp(5.2, 4.2, ("fff08a", "ff8a3c", "c03a88"), seg=14)
S0 = np.random.default_rng(3); SPO = S0.uniform((-12, .3, -14), (12, 9, 10), (170, 3)); SPF = S0.uniform(0, 6.28, 170); SPK = np.array([hx(c) for c in ("fff0a0", "ffb0f0", "a0fff0")])[S0.integers(0, 3, 170)]
def sporer(b, t, k=1., fart=.5): P = SPO + np.stack([np.sin(t * .8 + SPF) * .5, (t * fart + SPF) % 1.5, np.cos(t * .7 + SPF) * .5], 1); return b.gnistor(P, .10 + .07 * np.sin(t * 5 + SPF * 3), SPK, k)
def glanta(b, t, puls=0., himl=KVALL, vrid=.6, k=1.): b.himmel(himl, vrid + t * .02); b.rita(GL).rita(KRING); s = 1 + .05 * math.sin(t * 4) + puls * .16; b.rita((STOR[0] * [s, 1 + puls * .12 - .03 * math.sin(t * 4), s], STOR[1])); b.glod((0, 3.4, .5), 6 + 3 * puls, "ff9a3c", .30 + .5 * puls); return sporer(b, t, k)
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
    q = ut(t / 1.5); hit = t - 3 * SLAG; z = -15 + 5.2 * q + 1.0 * ut(hit / .3) * (hit > 0); a = .22 - .30 * q; b = Bild((z * -math.sin(a), 1.7 + .5 * q, z * math.cos(a)), (0, 4.1, 0), .05 * math.sin(t), 1.45); glanta(b, t, .8 * math.exp(-5 * hit) if hit > 0 else 0); im = b.klar(); x, y, _z = b.proj((0, 3.35, 0))
    la = hit > 0; r = 560 - 340 * ss(t / (3 * SLAG)) if not la else 220 - 30 * math.exp(-6 * hit) * math.sin(hit * 26); sikte(im, x + (0 if la else 90 * math.sin(t * 5) * (1 - t / 1.7)), y, r, t * 2.4 * (not la) + (3 * SLAG * 2.4 + .3 * hit if la else 0)); im = blixt(im, .55 * math.exp(-9 * hit) if la else 0, (60, 60, 255)); im = skaka(im, 26 * math.exp(-6 * hit) if la else 0, t); return rader(im, T_[1], t, -2)
STIG = mark(lambda X, Z: np.clip((np.abs(X) - 3) / 8, 0, 1) ** 1.3 * (4 + 1.5 * np.sin(Z * .5 + X)), lambda X, Y, Z: np.where((np.abs(X) < 1.6)[..., None], hx("ffc98a") * np.where((np.floor(Z / 1.2) % 2)[..., None], 1., .82), fm("6fe07a", "2f8fa8", np.clip(Y / 5, 0, 1))), -24, 24, -10, 60, 1.2)
STIGT = cat(*[tf(svamp(_R.uniform(2.5, 6), _R.uniform(1.8, 3.4), FAR[i % 4]) if i % 2 else gran(_R.uniform(5, 9), "2a5f8a", "5fd0b0"), ry(i), ((1 if i % 4 < 2 else -1) * _R.uniform(4.2, 8), .4, i * 2.6 - 6)) for i in range(24)])
def s2(t, D):
    v = 2.6; stopp = 4.6 * SLAG; tg = min(t, stopp); pz = 26 - v * tg; g = 1 - ss((t - stopp + .1) / .2); va = .9 * math.sin((t - stopp) * 9) * (t > stopp) * kl((D - t) * 4 + .3); b = Bild((1.5 - .5 * t, .55 + .12 * t, pz - 2.75 + .3 * ss(t / D)), (.05, 1.62, pz), -.06 + .03 * t, 1.35, ljus=((-.5, .55, -.6), "ffd0a0", "8a5ab8")); b.himmel(KVALL, .2); b.rita(STIG).rita(STIGT); b.rita(tf(agent(tg * 7.5, g, vand=va), None, (0, 0, pz))); b.gnistor(SPO * [.5, .4, .4] + [0, .3 + (t * .4) % 1, pz + 1], .05, SPK, .9)
    im = b.klar(); hit = t - 5 * SLAG; im = blixt(im, .8 * math.exp(-7 * hit) if hit > 0 else 0); return rader(im, T_[2], t, .08)
# ---------- kanjonen
def cx(z): return 15 * np.sin(np.asarray(z) * .027) + 6 * np.sin(np.asarray(z) * .061 + 1)
def kh(X, Z): d = np.abs(X - cx(Z)); k = np.clip((d - 6) / 7, 0, 1); n = np.sin(X * .31 + Z * .17) * np.cos(Z * .23 - X * .11); return k ** .8 * (30 + 9 * n) + np.clip((d - 14) / 40, 0, 1) * 26 * (1 + .5 * n) + (k > 0) * 1.8 * np.sin(Z * .9 + X * .7)
def kc(X, Y, Z):
    d = np.abs(X - cx(Z)); s = np.floor(Y / 3.2 + .6 * np.sin(Z * .1)) % 3; c = np.where((s == 0)[..., None], hx("ff8a5c"), np.where((s == 1)[..., None], hx("d8507a"), hx("8a3f9a"))); c = np.where((Y > 27)[..., None], fm("6fe08a", "2f9f9a", np.clip((Y - 27) / 30, 0, 1)), c); c = np.where((d < 7)[..., None], hx("6fd87a"), c); return np.where((d < 3)[..., None], np.where((np.floor(Z / 4) % 2)[..., None], hx("48d8f0"), hx("2f9fe0")), c)
KAN = mark(kh, kc, -62, 62, -20, 420, 3.1)
def valv(z, r=11, tj=2.6):
    ms = []; n = 9
    for i in range(n):
        a, b = math.pi * i / n, math.pi * (i + 1) / n; ms.append(ror((r * math.cos(a), r * 1.25 * math.sin(a) + 1, 0), (r * math.cos(b), r * 1.25 * math.sin(b) + 1, .3), tj, lambda k, j, i=i: hx(("ff9a6a", "c8487a", "8a3f9a")[(i + j) % 3]), 6))
    return tf(cat(*ms), ry(-math.atan(float(cx(z + 1) - cx(z)))), (float(cx(z)), 0, z))
KANT = cat(KAN, *[valv(z) for z in (92, 150, 214, 300)], *[tf(svamp(_R.uniform(3, 7), _R.uniform(3, 5), FAR[i % 4]), None, (float(cx(z)) + (5.3 if i % 2 else -5.3), 0, z)) for i, z in enumerate(range(30, 400, 17))])
def flyg(z, extra=0., t=0.): d = float(cx(z + 3) - cx(z - 3)) / 6; k = float(cx(z + 14) - 2 * cx(z) + cx(z - 14)) / 196; p = np.array([float(cx(z)), 9 + 1.6 * math.sin(z * .06), z]); return p, ry(math.atan(d)) @ rx(-.05) @ rz(kl(-k * 62, -1.1, 1.1) + extra + .05 * math.sin(t * 17))
KD = ("ffa070", .0055, 25)
def s3(t, D):
    z = 34 + 58 * t; p, R = flyg(z, .10 * math.sin(t * 9), t); c, _q = flyg(z - 15 + 3 * math.sin(t * 1.3)); m, _q = flyg(z + 16); k = float(cx(z + 14) - 2 * cx(z) + cx(z - 14)) / 196; b = Bild(c + [0, 4.0 - .9 * t, 0], m * .5 + p * .5 + [0, 3.2, 0], k * 26, 1.15, KD, ((-.35, .8, -.4), "ffe0b0", "8a5ac0")); b.himmel(KVALL, 1.2); b.rita(KANT); b.rita(tf(plan_(t * 47), R, p + [0, .25 * math.sin(t * 21), 0]))
    n = np.arange(26); zz = z + 6 + (n * 7.3 - t * 40) % 60; b.gnistor(np.stack([cx(zz) + 7 * np.sin(n * 2.4), 6 + 7 * np.cos(n * 1.7) ** 2 + 1, zz], 1), .35, hx("fff0a0"), .9); im = b.klar(); s = 9 + 5 * math.sin(t * 13); return rader(skaka(im, s, t), T_[3], t, .08, steg=1.5 * SLAG)
def s4(t, D):
    zc = 262.; tp = 2.25 * SLAG; z = zc + 62 * (t - tp) * (1 if t < tp else .8); p, R = flyg(z, 0, t); sv = 1.25 * ss((t - tp + .75) / .5) * (1 - ss((t - tp - .25) / .6)); p[0] += 1.0; p[1] = 8.5 - 2.2 * math.exp(-((t - tp) / .3) ** 2); cam = np.array([float(cx(zc)) - 1.2, 2.2, zc]); mal = p + [0, .8, 0]
    b = Bild(cam, mal, .12 * math.sin(t * 3), 1.0 + .5 * ss(abs(t - tp) * 1.2), KD, ((-.35, .8, -.4) if t > tp else (.3, .7, .5), "ffe0b0", "8a5ac0")); b.himmel(KVALL, 1.2); b.rita(KANT); b.rita(tf(plan_(t * 47), R @ rz(sv), p)); im = b.klar(); return rader(skaka(im, 52 * math.exp(-((t - tp) / .22) ** 2) + 5, t), T_[4], t, .04)
LUT = .27
def lh(X, Z): return Z * LUT + np.clip((np.abs(X) - 9) / 10, 0, 1) * (7 + 3 * np.sin(Z * .3 + X * .4)) + .25 * np.sin(X * .9) * np.cos(Z * .7)
LB = mark(lh, lambda X, Y, Z: np.where((np.abs(X + .8 * np.sin(Z * .2)) < 2.2)[..., None], hx("f0b070"), fm("78e078", "2f97a0", np.clip((np.abs(X) - 4) / 22, 0, 1)) * np.where((np.sin(X * .8) * np.sin(Z * .8) > .2)[..., None], 1.12, 1.)), -40, 40, -40, 80, 2.0)
LT = cat(*[tf(gran(_R.uniform(4, 8)) if i % 3 else svamp(_R.uniform(3, 5), 3, FAR[i % 4]), None, (x, float(lh(np.array(x), np.array(z))) - .2, z)) for i, (x, z) in enumerate([((1 if i % 2 else -1) * _R.uniform(8, 20), i * 3.2 - 24) for i in range(28)])], *[tf(lat([(q, 0), (q * .5, hh * .6), (0, hh)], 7, lambda i, j: mx(hx("8a4fa8"), hx("ffd0c0"), i / 2) * (1 if j % 2 else .85)), None, (xx, 4, 120)) for q, hh, xx in ((40, 60, -45), (50, 80, 20), (36, 52, 70))])
ST = np.random.default_rng(6).uniform(-1, 1, (60, 3))
def s5(t, D):
    ln = SLAG; z = -30 + 30 * ut(t / D * 1.15) * 1.25; hj = 0. if t > ln else (ln - t) * 7
    if t > ln: q = t - ln; hj = 1.5 * abs(math.sin(q * 6.2)) * math.exp(-2.4 * q)
    y = z * LUT + 1.5 + hj; p = np.array([0, y, z]); pi = -LUT * ss((t - ln * .5) / .5) + .12 * math.sin(t * 15) * math.exp(-2 * max(0, t - ln)) * (t > ln); b = Bild((9.5 - 2 * t, y + 1.8, z + 13 - 3.0 * t), p + [0, 2.0, 0], .05, 1.35, ("ffa070", .004, 30), ((.4, .7, .5), "ffe0b0", "8a5ac0"), "ffc070"); b.himmel(KVALL, 2.6); b.rita(LB).rita(LT); b.rita(tf(plan_(t * 40), rx(pi) @ rz(.16 * math.sin(t * 11) * math.exp(-1.5 * max(0, t - ln))), p))
    if t > ln:
        for i in range(44):
            t0 = ln + (i // 11) * .17; q = t - t0
            if 0 < q < .75: zz = -30 + 37.5 * ut(t0 / D * 1.15); r = ST[i]; P = np.array([r[0] * 1.2 + r[0] * 5 * q, zz * LUT + .3 + (2 + 2 * r[1]) * q * 2 - 2 * q * q, zz + r[2] * 3 * q]); b.rita(tf(klot(.75 * (1 - q / .75) + .05, mx(hx("ffd8a0"), hx("d88a7a"), abs(r[2])), 6, 3), ry(i + q * 4), P))
    hit = t - ln; return rader(skaka(b.klar(), 44 * math.exp(-5 * hit) * (hit > 0) + 4, t), T_[5], t, .04)
# ---------- ceremonin
NGL = (GL[0], GL[1] * [.55, .62, .95]); NKR = (KRING[0], KRING[1] * [.75, .75, 1.1])
HYD = tf(cat(lat([(2.6, 0), (2.5, 2.4)], 8, lambda i, j: hx("a8684a") * (1 if j % 2 else .8)), lat([(3.5, 2.2), (0, 5.0)], 8, lambda i, j: mx(hx("7a5a30"), hx("ffc860"), i) * (1 if j % 2 else .8)), tf(lada(1.1, 1.8, .2, hx("fff0a0")), None, (0, .9, -2.5))), None, (0, 0, 7.5)); FKL = [(3.9 * math.sin(a), 3.9 * math.cos(a)) for a in np.linspace(.5, 5.78, 8)]
OFF = cat(*[tf(svamp(hh, bb, FAR[k]), rz(rr), (x, 0, z)) for hh, bb, k, rr, x, z in ((1.7, .95, 0, .06, 0, 0), (1.15, .7, 1, .2, -.6, .1), (1.25, .7, 2, -.2, .62, 0), (.8, .5, 3, .1, -.25, -.5), (.75, .45, 1, -.1, .4, -.45))])
def s6(t, D):
    a = -.55 + .6 * t / D; r = 8.6 - 1.9 * ss(t / D); b = Bild((r * math.sin(a), 2.0 + .3 * t, -r * math.cos(a)), (0, 2.35, 0), .02, 1.5, ("2a1f70", .02, 8), ((.2, .5, -.8), "ffb070", "4a48b0")); b.himmel(NATT, t * .05); b.rita(NGL).rita(NKR).rita(HYD); tn = kl((t - .1) / (D * .7)) * 8; pu = 1 + .06 * math.sin(t * 9); b.rita((OFF[0] * pu, OFF[1] * (1 + .07 * tn))); b.glod((0, 1.1, -.2), 1.4 + .16 * tn, "38b8ff", .045 * tn)
    for i, (x, z) in enumerate(FKL):
        b.rita(tf(lat([(.09, 0), (.13, 1.5)], 6, hx("7a4a30")), None, (x, 0, z))); q = kl((t - .1 - i * D * .7 / 8) / .12)
        if q > 0: fl = q * (1 + .22 * math.sin(t * 23 + i * 2)) + .9 * math.exp(-9 * (t - .1 - i * D * .7 / 8)); b.rita(tf(lat([(0, 0), (.21, .22), (.12, .5), (0, .85)], 6, lambda k, j: mx(hx("fff6b0"), hx("ff5a20"), k / 3)), ry(t * 5), (x + .05 * math.sin(t * 11 + i), 1.45, z), fl), 1); b.glod((x, 1.8, z), 1.9 * fl, "ff8a30", .26); b.glod((x, .05, z), 1.2 * fl, "ff7a20", .10)
    n = 60; f = np.arange(n) * 2.4; hh = (np.arange(n) * .37 + t * 1.3) % 6; b.gnistor(np.stack([np.sin(f + t) * (.6 + hh * .35), .6 + hh, np.cos(f + t) * (.6 + hh * .35)], 1), .10, SPK[:n], tn / 8); return rader(b.klar(.4), T_[6], t, .04)
RI, SE = 46, 16
def s7(t, D):
    f = t * 15 + 5 * t * t; vs, cs = [], []; an = np.arange(SE + 1) / SE * 2 * math.pi; zz = np.arange(RI + 1) * 1.5 - f % 1.5; k0 = math.floor(f / 1.5); ce = np.stack([1.6 * np.sin(zz * .11 + t * 1.6), 1.6 * np.cos(zz * .09 + t * 1.2)], 1); tw = (zz + f) * .055 + t * .7; ra = 3.1 + .45 * np.sin((zz + f) * .7)
    V = np.stack([ra[:, None] * np.cos(an[None] + tw[:, None]) + ce[:, :1] - ce[0, 0], ra[:, None] * np.sin(an[None] + tw[:, None]) + ce[:, 1:] - ce[0, 1], np.repeat(zz[:, None], SE + 1, 1)], -1); i, j = np.indices((RI, SE)); id_ = i + k0; pal = np.array([hx(c) for c in ("ff3f9e", "ff8a3c", "ffe25a", "3fe0a0", "38b0ff", "8a4bff")]); mo = (id_ + np.abs(j % 8 - 4)) % 6; C = pal[mo] * np.where(((id_ // 2 + j // 2) % 2)[..., None], 1.15, .60) * (1 + .5 * np.sin(id_ * .8 - t * 12))[..., None] ; C[(j % 8 == 0)] = hx("fff6d0"); C = np.clip(C, .08, 1.3)
    a, b_, c, d = V[:-1, :-1], V[:-1, 1:], V[1:, 1:], V[1:, :-1]; v = np.concatenate([np.stack([a, b_, c], 2).reshape(-1, 3, 3), np.stack([a, c, d], 2).reshape(-1, 3, 3)]); q = np.repeat(C.reshape(-1, 1, 3), 3, 1); b = Bild((0, 0, 0), (0, 0, 5), .35 * math.sin(t * 1.3), .95 + .35 * ss(t / D), ("fff0c0", .028, 14), bak="fff0c0"); b.rita((v, np.concatenate([q, q * .9])), 1)
    for n in range(9):
        z = (n * 5.4 - f * 1.0) % 48 + .6; g = n * 2.4 + t * .8; e = np.array([1.6 * math.sin(z * .11 + t * 1.6) - ce[0, 0], 1.6 * math.cos(z * .09 + t * 1.2) - ce[0, 1], z]); b.rita(tf(svamp(1.4, 1.0, FAR[n % 4], glod=.6), rz(g + math.pi / 2 + t) @ rx(t * 2 + n), e + [1.75 * math.cos(g), 1.75 * math.sin(g), 0]))
    P = np.random.default_rng(2).uniform(-1, 1, (90, 3)); z = (P[:, 2] * 20 + 20 - f * 1.6) % 40 + .5; b.gnistor(np.stack([P[:, 0] * 2.6, P[:, 1] * 2.6, z], 1), .12, hx("ffffff"), .9); im = b.klar(.5, 32); im = blixt(im, .9 * math.exp(-7 * t) + ss((t - D + .22) / .22) * .95, (225, 250, 255)); return rader(im, T_[7], t, .06)
PLA = mark(lambda X, Z: .1 * np.sin(X) * np.cos(Z), lambda X, Y, Z: fm("b8b06a", "8a9a6a", np.clip((Z + 4) / 20, 0, 1)), -24, 24, -8, 40, 1.6); BU = tf(buske(1.35), None, (1.0, 0, .6)); PTR = cat(*[tf(gran(_R.uniform(3, 6), "4a6a58", "8a9a6a"), None, (x, 0, _R.uniform(9, 16))) for x in range(-15, 16, 3)])
def s8(t, D):
    b = Bild((-.3 + .5 * ss(t / D), 1.5, -5.6 + .5 * ss(t / D)), (.15, 1.95, 0), 0, 1.4, ("b0bca0", .02, 10), ((.3, .8, -.4), "e8e0c0", "8a8a90")); b.himmel(DAG, .4); b.rita(PLA).rita(PTR); hopp = 1.75 * SLAG; x = -3.6 + 4.6 * kl(t / hopp); q = t - hopp
    if q < .2: b.rita(tf(agent(t * 27, 1.25, armar=(rx(-1.1 + .3 * math.sin(t * 30)), rx(-1.1 - .3 * math.sin(t * 30))), vaska=False), rz(-.22) @ ry(-1.35), (x, 1.5 * math.sin(math.pi * kl((q + .22) / .42)) * (q > -.22) - max(0, q) * 6, .75)))
    sk = .13 * math.sin(t * 46) * (q > .1) * (.35 + .65 * (math.sin(t * 11.7) > -.1)); b.rita((BU[0] + np.stack([BU[0][..., 1] * sk, np.abs(BU[0][..., 1] * sk) * .5, BU[0][..., 1] * 0], -1), BU[1]))
    if q > .2: u = q - .2; hy = 1.75 + max(0, 2.1 * math.sin(min(math.pi, u * 3.4)) * 1.0) + abs(sk) * 1.5; b.rita(tf(HATT, ry(u * 9 * (u < .92)) @ rz(.5 * math.sin(u * 12) * math.exp(-u)), (1.0, hy - .3, .4), 1.25))
    if q > .3:
        for i in range(12):
            u = (q - .3 - i * .09) % 1.0
            if q - .3 - i * .09 > 0: b.rita(tf(klot(.24 * math.sin(math.pi * u) + .02, mx(hx("c8f070"), hx("7ab050"), u), 6, 3), ry(i), (1.0 + 1.5 * math.sin(i * 2.1) * (.5 + u), 1.0 + 1.7 * u, .2 + .5 * math.cos(i * 1.3))))
    return rader(b.klar(.2), T_[8], t, .04, steg=2 * SLAG)
# ---------- labbet
def kolv(fa, ni=.55): fa = hx(fa); return cat(lat([(.48, 0), (.46, .1), (.30, ni), (.0, ni)], 9, lambda i, j: fa * (1.15 if j % 2 else .9)), lat([(.30, ni), (.12, .95), (.12, 1.25), (.17, 1.3)], 9, lambda i, j: hx("a8c8e8") * (1 if j % 2 else .8)))
RUM = cat(mark(lambda X, Z: 0 * X, lambda X, Y, Z: fm("5a3f8a", "3f2f70", np.clip(Z / 6, 0, 1)), -14, 14, -9, 4, 1.), *[tf(lada(1.6, 1.0, .1, hx(("4a3a90", "5a48a8")[(i + j) % 2])), None, (i * 1.6 - 12, j + .5, 4)) for i in range(16) for j in range(18)], lada(7.5, .22, 1.7, hx("b8683a"), 1, (0, 1.05, 0)), lada(7.2, 1.0, 1.3, hx("7a3f3a"), 1, (0, .5, .1)), *[tf(lada(4.4, .12, .5, hx("c87a48")), None, (x, y, 3.6)) for x, y in ((-3.4, 2.4), (-3.4, 3.6))], *[tf(kolv(("ff5fb0", "5fe0a0", "ffc04a", "5fb8ff")[i % 4]), None, (-5 + (i % 4) * 1.0, 2.46 + 1.2 * (i // 4), 3.55), .72) for i in range(8)])
KLO = cat(tf(lat([(0, 0), (1.0, 0), (1.0, .15), (.86, .17), (0, .17)], 14, lambda i, j: hx("ffcf5a") if i in (1, 2) else hx("fff6dc")), rx(-math.pi / 2)), *[tf(lada(.07, .2, .04, hx("3a2060")), rz(k * math.pi / 6), (.7 * math.sin(-k * math.pi / 6), .7 * math.cos(k * math.pi / 6), -.2)) for k in range(12)])
def s9(t, D):
    a = -.38 + .60 * ss(t / D); b = Bild(((6.2 - .5 * t) * math.sin(a), 2.4, -(6.2 - .5 * t) * math.cos(a)), (.1, 2.75, .8), .03 * math.sin(t * 2), 1.52, ("2a1a50", .015, 9), ((.3, .7, -.6), "ffd0a0", "7a62c0"), "181030"); b.rita(RUM); sh = math.sin(t * 24); v = 10 * t + 7 * t * t
    b.rita(tf(cat(KLO, *[tf(lada(tj, l, .05, hx("e8443a" if l > .6 else "3a2060")), rz(-q), (l * .45 * math.sin(q), l * .45 * math.cos(q), -.26)) for q, l, tj in ((v, .68, .07), (v / 12, .46, .1))]), None, (1.9, 4.3, 3.8), 1.15)); b.rita(tf(agent(0, 0, "e8f0ff", False, .35 * math.sin(t * 5), (rx(-1.45 + .18 * sh) , rx(-1.45 - .18 * sh)), False), None, (.1, .45 + .04 * abs(sh), 1.0), 1.55))
    for i, (x, fa, s) in enumerate(((-2.5, "5cff9a", 1.25), (-1.1, "ff6fc8", .95), (1.35, "ffd04a", 1.0), (2.7, "5cd0ff", 1.3))):
        pu = 1 + .06 * math.sin(t * 14 + i * 2) * (1 + t); b.rita(tf(kolv(fa), ry(t), (x, 1.17, -.3), s * pu)); b.glod((x, 1.5, -.5), 1.15 * s, fa, .30 + .1 * math.sin(t * 9 + i))
        for j in range(5): u = (t * (1.1 + .3 * i) + j * .2 + i * .13) % 1; b.rita(tf(klot(.14 * s * (1 - u * .6), hx(fa) * 1.1, 6, 4), ry(t * 3 + j), (x + .16 * math.sin(j * 2 + t * 6), 1.17 + 1.3 * s + 1.7 * u, -.3)), 1)
    kn = D - 1.0 * SLAG; im = b.klar(.6)
    if t > kn: im = skaka(im, 30 * (t - kn) / SLAG, t)
    return rader(im, T_[9], t, .04, steg=.75 * SLAG)
# ---------- molekylen (psilocybin: indolring, fosfatgrupp på 4, dimetylaminoetyl på 3)
AT = [("C", 0, 1), ("C", -.866, .5), ("C", -.866, -.5), ("C", 0, -1), ("C", .866, -.5), ("C", .866, .5), ("C", 1.817, .809), ("C", 2.405, 0), ("N", 1.817, -.809), ("O", 0, 2), ("P", -.85, 2.55), ("O", -1.65, 3.1), ("O", -1.5, 1.7), ("O", -.35, 3.45), ("C", 2.15, 1.78), ("C", 3.13, 1.99), ("N", 3.45, 2.95), ("C", 4.4, 3.2), ("C", 2.75, 3.68)]
BI = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (5, 6), (6, 7), (7, 8), (8, 4), (0, 9), (9, 10), (10, 11), (10, 12), (10, 13), (6, 14), (14, 15), (15, 16), (16, 17), (16, 18)]
AF = {"C": ("7a5ad0", .36), "N": ("38b8ff", .42), "O": ("ff4a5a", .42), "P": ("ffb02a", .54)}; AR_ = np.random.default_rng(12).normal(0, 1, (19, 3)); AR_ /= np.linalg.norm(AR_, axis=1)[:, None]
BERG = cat(*[tf(lat([(q, 0), (q * .62, hh * .40), (q * .42, hh * .58), (0, hh)], 7, lambda i, j: (hx("ffffff") if i >= 2 else mx(hx("4f8f8a"), hx("8a9ad8"), i)) * (1 if j % 2 else .80), i_ * .5), None, (x, -9, z)) for i_, (q, hh, x, z) in enumerate(((22, 32, -20, 44), (26, 40, 6, 52), (20, 28, 27, 42), (30, 46, 44, 74), (28, 42, -46, 70)))], tf(mark(lambda X, Z: 1.2 * np.sin(X * .16) * np.cos(Z * .2), lambda X, Y, Z: fm("8af08a", "3fb890", np.clip(Z / 60, 0, 1)), -60, 60, -10, 70, 4), None, (0, -8.6, 0)))
def s10(t, D):
    b = Bild((2.4 * math.sin(t * .6 - .5), .6, -10.2 + .6 * t), (0, 1.0, 0), .02, 1.45, ("a0e0f8", .004, 30), ((.4, .7, -.6), "e8d0c0", "6a70b8")); b.himmel(ALP, 1); b.rita(BERG); R = ry(.55 * math.sin(t * 1.5 - .6)) @ rx(.12 * math.sin(t * 2)); sn = 2 * SLAG; P = []
    for i, (e, x, y) in enumerate(AT): q = ss((t - .02 - i * .022) / (sn - .46)); q = q ** 1.5; P.append(np.array([x - .95, y - 1.05, 0]) * 1.0 + AR_[i] * 15 * (1 - q) * [1, 1, .5])
    pu = 1 + .18 * math.exp(-6 * (t - sn)) * (t > sn); P = (np.array(P) @ R.T) * pu + [0, .15, 0]
    if t > sn - .06:
        for a, c in BI: b.rita(ror(P[a], P[c], .14, hx("fff0d8"), 5))
    for i, (e, x, y) in enumerate(AT): b.rita(tf(klot(AF[e][1] * 1.22 * pu, lambda k, j, c=hx(AF[e][0]): c * (1.15 if (j + k) % 2 else .92), 8, 6), ry(t + i), P[i]))
    hit = t - sn
    if hit > 0: n = 70; a = np.arange(n) * 2.399; r = 9 * ut(hit / .9) * (.4 + .6 * (np.arange(n) % 7) / 6); b.gnistor(np.stack([np.cos(a) * r, np.sin(a) * r + .3, np.full(n, .5)], 1), .34, SPK[:n], (1 - kl(hit / 1.0))); b.glod((0, .2, 1), 6, "fff0a0", .6 * math.exp(-3 * hit))
    im = b.klar(.22); im = blixt(im, .85 * math.exp(-8 * t) + (.7 * math.exp(-9 * hit) if hit > 0 else 0)); im = skaka(im, 26 * math.exp(-6 * hit) if hit > 0 else 0, t); rader(im, T_[10], t, .04)
    if hit > 0: lagg(im, PSI, 515, 1350, kl(hit / .05), 1 + 1.1 * math.exp(-11 * hit), -.03, True)
    return im
SK = np.random.default_rng(21); SKN = 34; SKA = SK.uniform(0, 6.283, SKN); SKV = SK.uniform(2.5, 7, SKN); SKS = SK.uniform(-1, 1, (SKN, 3))
def s11(t, D):
    kr = 3 * SLAG; hit = t - kr; u = max(0, hit); q = ss((t - 4 * SLAG) / (D - 4 * SLAG)); a = -.25 + .10 * t + .25 * q; r = 10.6 + 3.4 * q; b = Bild((r * math.sin(a), 2.2 + 3.4 * q, -r * math.cos(a)), (0, 4.0 + .5 * q, 0), .02 * math.sin(t), 1.45); glanta(b, t, 1.15 * math.exp(-3 * u) * (hit > 0) + .10 * (hit > 0) * math.sin(t * 11.7), k=1.0); M = np.array([0, 3.35, 0])
    if hit > 0:
        for i in range(SKN):
            if u < 1.4: d = np.array([math.cos(SKA[i]), math.sin(SKA[i]), -.9 + .5 * SKS[i, 0]]); p = M + d * (2 + SKV[i] * u * 1.3) + [0, -4 * u * u, -2]; e = .42 * (1 - u / 1.5); b.rita(tf((np.array([[[-e, -e, 0], [e, -e * .4, 0], [0, e, .1]]]), np.array([[hx("ff5a5a"), hx("ff2a4a"), hx("ffb0a0")]])), rz(u * 9 * SKS[i, 1]) @ ry(u * 8 * SKS[i, 2]), p), 1)
        n = 240; g = np.arange(n) * 2.399; el = np.arcsin(np.linspace(-.25, 1, n)); rr = (1.5 + 13 * ut(u / 2.6)) * (.45 + .55 * ((np.arange(n) * 7) % 11) / 10); b.gnistor(M + np.stack([np.cos(el) * np.cos(g) * rr, np.sin(el) * rr * .8 + .4 * np.sin(t * 2 + g), np.cos(el) * np.sin(g) * rr], 1), .20 + .08 * np.sin(t * 9 + g), SPK[np.arange(n) % 170], min(1., 1.3 - u * .15)); b.glod(M, 4 + 14 * ut(u), "ffd060", .75 * math.exp(-1.6 * u))
        for k in range(20):
            aa = k / 20 * 6.283; R_ = 2 + 17 * ut(u / 1.2)
            if u < 1.2: b.glod((R_ * math.cos(aa), .4, R_ * math.sin(aa)), 1.6, "ffe08a", .6 * (1 - u / 1.2))
    im = b.klar(.6)
    if hit <= 0: x, y, _z = b.proj(M); k = t / kr; sikte(im, x + 70 * k * math.sin(t * 38) + 30 * math.sin(t * 7), y + 55 * k * math.cos(t * 31), 215 + 80 * k * math.sin(t * 27), t * 5 * math.sin(t * 9))
    im = blixt(im, .9 * math.exp(-6 * hit) if hit > 0 else 0, (190, 240, 255)); im = skaka(im, 38 * math.exp(-4 * hit) if hit > 0 else 6 * t, t); by = 4 * SLAG + .02; rader(im, T_[11], t, .05, by); rader(im, T_[12], t, by + .05)
    if t > 5 * SLAG: g = ss((t - 5 * SLAG) / .3); lagg(im, LOG, 80, 1325, g); lagg(im, KAL, 80, 1400, g)
    return im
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
            for k, f in enumerate((.12, .55, .93)): cv2.imwrite(f"{ARG[2]}/{i+1:02d}_{k}.jpg", bild(i, D * f))
        sys.exit()
    import musik_spionen; mal = ARG[1]; mapp = tempfile.mkdtemp(); val = [int(x) - 1 for x in os.environ.get("SCENER", "").split(",") if x]; lager_ = mal[:-4] + "_scener"; os.makedirs(lager_, exist_ok=True)
    jobb = [(i, a, b, lager_) for i, a, b in ramar() if (not val or i in val or not os.path.exists(f"{lager_}/s{i:02d}.mp4"))]
    with Pool(2) as p: p.map(rendera, sorted(jobb, key=lambda j: j[1] - j[2]), chunksize=1)
    open(f"{mapp}/l.txt", "w").write("".join(f"file '{lager_}/s{i:02d}.mp4'\n" for i in range(len(SC)))); musik_spionen.skriv(f"{mapp}/m.wav", START, SLUT, TAKT)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{mapp}/l.txt", "-i", f"{mapp}/m.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "aresample=176400,alimiter=limit=0.71:attack=2:release=60:level=0,aresample=44100", "-c:a", "aac", "-b:a", "224k", "-shortest", "-movflags", "+faststart", f"{mapp}/u.mp4"], check=True); import shutil; shutil.move(f"{mapp}/u.mp4", mal); print("klar", mal)
