"""Musik till skuggspelet: mörk, långsam och varm. Trummor av skinn, cello, kontrabas, låga stråkar, plockade strängar och en eld som sprakar hela vägen.
Samma eget tema som i musik_spionen, spelat i halva farten. Inga studsande effekter, bara tyngd, vind och eld."""
from musik_spionen import *
import musik_spionen as Q
def sprak(L):
    """elden: mjukt mummel och glesa, torra knäppar"""
    n = int(L * SR); R_ = np.random.default_rng(4); x = np.arange(n) / SR; ut = np.zeros((n, 2)); mu = filt(R_.standard_normal(n), [70, 420], "band") * (.6 + .4 * filt(R_.standard_normal(n), 1.2) / .008).clip(.1, 2); ut += (mu / np.abs(mu).max() * .30)[:, None]
    for _ in range(int(L * 9)):
        i = R_.integers(0, n - 4000); l = R_.integers(200, 1800); k = filt(R_.standard_normal(l), [R_.uniform(700, 1600), R_.uniform(2600, 6000)], "band") * np.exp(-np.arange(l) / l * 7); p = R_.uniform(.2, .8); ut[i:i + l] += (k * R_.exponential(.30))[:, None] * [1 - p, p]
    return ut
def slag_(l=1.8, f=46): x = tid(l); return np.sin(2 * np.pi * (f * x + 6 * (1 - np.exp(-x * 18)))) * np.exp(-x * 2.6) + .22 * filt(np.random.default_rng(2).standard_normal(len(x)), 900) * np.exp(-x * 13)
def skriv(fil, ST, SLUT, TAKT):
    sl, tr, ce, st, pl, bl = Spar(SF_A), Spar(SF_B), Spar(SF_A), Spar(SF_A), Spar(SF_A), Spar(SF_A)
    T = lambda q, n, v, p=116: sl.n(p, q, n, .8, v, .004)
    # TRUMMOR: ett hjärtslag som växer. 116 = taiko, 117 = pukor av skinn
    for b in range(0, 6, 2): T(b, 45, 112); T(b + .75, 45, 74); T(b + 1.5, 52, 46)
    T(3, 40, 124)
    for b in range(6, 11): T(b, 45, 84 if b % 2 == 0 else 58)
    T(11, 40, 122); [T(11.25 + i * .125, 48 + i, 40 + i * 12) for i in range(6)]
    for b in np.arange(12, 20.2, .25): k = int(round((b - 12) * 4)) % 8; T(b, (43, 55, 52, 45, 55, 43, 52, 55)[k], (118, 46, 70, 100, 50, 108, 76, 58)[k] * (.82 + .022 * (b - 12)))
    [T(b, 40, 124) for b in (12, 16, 20.25)]; [T(20.75 + i * .25, 45 + i % 3, 80 - i * 6) for i in range(5)]
    T(23, 38, 127); T(24.01, 40, 104); T(25.02, 42, 78)
    for b in np.arange(26, 30, .5): k = int((b - 26) * 2) % 4; T(b, (50, 57, 55, 57)[k], (74, 34, 56, 38)[k] + (b - 26) * 6)
    [T(29 + i * .125, 45 + i, 30 + i * 11) for i in range(8)]; T(30, 38, 127); T(33, 40, 112)
    for b in np.arange(30.5, 35.6, .5): T(b, 57 if (b * 2) % 2 else 52, 48)
    [T(b, n, v) for b, n, v in ((36, 48, 70), (37, 48, 60), (37.75, 42, 116), (39, 48, 58))]
    for b in np.arange(40, 46, .5): T(b, 45 if b % 1 == 0 else 57, (66 if b % 1 == 0 else 38) + (b - 40) * 8)
    [T(45 + i * .125, 45 + i, 50 + i * 9) for i in range(8)]; T(48, 38, 127); T(49, 45, 72); [T(50 + i * .5, 45, 40 + i * 13) for i in range(6)]; T(53, 36, 127); [T(b, 45, v) for b, v in ((54.5, 74), (55, 96), (55.75, 66), (57, 104), (57.75, 50))]
    for a, b, v in ((6, 11, 46), (26, 30, 34), (40, 46, 52)): [tr.n("trum", a + i * .5, 76 if i % 2 == 0 else 77, .1, v * (1 if i % 2 == 0 else .7)) for i in range(int((b - a) * 2))]
    # BAS OCH BORDUN
    for a, b, n, v in ((0, 4, 38, 92), (4, 6, 34, 92), (6, 8, 38, 78), (8, 10, 37, 78), (10, 11, 36, 80), (12, 14, 34, 104), (14, 16, 36, 104), (16, 18, 38, 108), (18, 20.2, 39, 112), (20.25, 22, 41, 116), (23, 26, 31, 112), (26, 28, 38, 80), (28, 30, 34, 88), (30, 32, 39, 116), (32, 34, 41, 116), (34, 35, 43, 116), (35, 36, 33, 116), (40, 42, 38, 88), (42, 44, 39, 96), (44, 46, 37, 106), (46, 48, 31, 92), (48, 50, 38, 114), (50, 53, 33, 96), (53, 55, 38, 120), (55, 56, 34, 112), (56, 57, 31, 112), (57, 58, 38, 108)): ce.n(43, a, n, b - a, v, .001); ce.kurva(43, a, b, 84, 116, steg=.25)
    # CELLO: temat i halva farten, sjunget
    ce.sjung(42, [(0, 57, 1.4), (1.5, 62, .9), (2.5, 64, .45), (3, 65, 1.9), (5, 64, .45), (5.5, 60, .45)], 104, .28, .5)
    ce.sjung(42, [(12, 58, 1.4), (13.5, 62, .5), (14, 64, 1.4), (15.5, 67, .5), (16, 69, 1.9), (18, 70, .9), (19, 67, .9), (20.25, 65, 1.6)], 116, .30, .5)
    ce.sjung(42, [(53, 57, .9), (54, 62, .9), (55, 65, .9), (56, 67, .45), (56.5, 64, .45), (57, 62, 1.)], 116, .28, .4)
    ce.sjung(42, [(24.5, 45, 1.4)], 80, .2, .6)
    # PLOCKADE STRÄNGAR: spionen smyger, elden får en egen figur
    [pl.n(45, 6 + i * .5, n, .3, 96 if i % 2 == 0 else 70) for i, n in enumerate((50, 57, 53, 57, 49, 56, 53, 56, 48, 55))]; [pl.n(32, 6 + i, n, .7, 88) for i, n in enumerate((38, 38, 37, 37, 36))]
    [pl.n(15, a, n, 1.4, v) for a, n, v in ((0, 62, 76), (1, 69, 62), (2, 65, 66), (3, 74, 88), (4, 62, 70), (5, 70, 62), (26, 62, 70), (26.5, 69, 56), (27, 72, 62), (27.5, 76, 58), (28, 58, 70), (28.5, 65, 58), (29, 69, 66), (29.5, 74, 74), (53, 62, 96), (53.5, 69, 78), (54, 74, 84), (55, 70, 78), (55.5, 65, 66), (56, 67, 76), (57, 62, 90), (57.25, 69, 70), (57.5, 74, 62))]
    [pl.n(45, 36 + i * .5, n, .2, 92) for i, n in enumerate((45, 44, 43, 42, 41, 40, 39, 38)) if i not in (3, 5)]; [pl.n(45, 40 + i * .25, ((62, 57, 65, 57, 69, 65, 62, 57) if i < 8 else (63, 58, 67, 58, 70, 67, 63, 58) if i < 16 else (64, 61, 69, 61, 73, 70, 64, 61))[i % 8], .15, 52 + i * 2.4) for i in range(24)]
    # STRÅKAR: låga mattor, tremolo när det blir farligt, full bredd under resan
    def matta(p, a, b, c, v0, v1, vel): st.kurva(p, a, b, v0, v1); st.n(p, a, c, b - a, vel, .001)
    matta(49, 0, 4, (50, 57), 40, 84, 66); matta(49, 4, 6, (46, 53, 58), 84, 100, 68); matta(44, 6, 11, (62, 65), 24, 70, 56); matta(44, 12, 16, (58, 65), 60, 90, 78); matta(44, 16, 20.2, (62, 69), 80, 122, 88); matta(48, 20.25, 22, (53, 60, 65), 120, 70, 92); matta(49, 26, 28, (50, 57, 64), 30, 72, 58); matta(49, 28, 30, (46, 57, 62), 70, 116, 64)
    st.kurva(48, 30, 36, 112, 124); [st.n(48, a, c, l, 106, .001) for a, c, l in ((30, (51, 58, 67, 74, 79), 1.98), (32, (53, 60, 69, 77, 81), 1.98), (34, (55, 62, 70, 77, 82), .98), (35, (57, 61, 69, 76, 85), .98))]
    matta(44, 40, 42, (62, 65), 30, 62, 74); matta(44, 42, 44, (63, 67), 62, 92, 78); matta(44, 44, 46, (64, 70, 73), 92, 127, 84); st.kurva(48, 46, 50, 70, 118); [st.n(48, a, c, l, 92, .001) for a, c, l in ((46, (55, 62, 71), 1.98), (48, (50, 57, 66, 74, 78), 1.98))]; matta(44, 50, 53, (57, 58, 64), 30, 127, 86); st.kurva(48, 53, 58, 122, 60); [st.n(48, a, c, l, 98, .001) for a, c, l in ((53, (50, 57, 65, 69), 1.98), (55, (46, 58, 65, 70), .98), (56, (43, 59, 62, 67), .98), (57, (50, 57, 62, 66), 1.))]
    [st.n(60, a, c, l, 86) for a, c, l in ((30, (51, 58, 63), 1.9), (32, (53, 60, 65), 1.9), (34, (55, 62, 67), 1.9), (53, (50, 57), 1.9))]
    # FLÖJT vid ceremonin, och en ljus röst av glas under resan
    bl.sjung(77, [(26.25, 69, .7), (27, 72, .9), (28, 74, 1.2), (29.25, 77, .7)], 96, .30, 1.0); bl.sjung(48, [(30, 81, 1.5), (31.5, 82, .5), (32, 84, 1.25), (33.25, 86, .75), (34, 89, 1.), (35, 88, 1.)], 96, .2, .3); [pl.n(46, 30 + i * .25, n, 1.2, 72) for i, n in enumerate((63, 70, 75, 79, 82, 79, 75, 70, 65, 72, 77, 81, 84, 81, 77, 72, 67, 74, 79, 82, 69, 73, 76, 81))]
    bl.sjung(70, [(36.5, 45, .4), (37.75, 38, 1.1)], 92, .1, .5)
    L_ = SLUT + 3; M = Mix(L_); X = {k: v.spela(L_) for k, v in dict(sl=sl, tr=tr, ce=ce, st=st, pl=pl, bl=bl).items()}; rms = lambda x: np.sqrt((x[np.abs(x).max(1) > .002] ** 2).mean() + 1e-12); ub = under([e for e in ce.ev if e[2].type in ("note_on", "note_off") and e[2].channel == ce.prog[43]], L_); ub = np.stack([ub, ub], 1)
    for x, niva, rum, eko, br in ((X["sl"], .150, .30, 0, 1.1), (X["tr"], .016, .30, .1, 1.2), (ub, .095, 0, 0, 0), (X["ce"], .125, .34, 0, .8), (filt(X["st"], 3400, "low", 1), .078, .42, 0, 1.4), (X["pl"], .062, .36, .14, 1.3), (X["bl"], .058, .50, .12, .8)): m_ = x.mean(1, keepdims=True); M.lagg((m_ + (x - m_) * br) / rms(x) * niva, 0, 1., 0, rum, eko)
    # LJUD MOT BILDEN
    F = lambda x, t, v=1., p=0., r=.3, e=0.: M.lagg(x, t, v * .30, p, r, e); s_ = SLAG; e = sprak(L_); en = np.interp(np.arange(len(e)) / SR, [0, ST[5] - .1, ST[5] + .3, ST[6] - .1, ST[6], ST[7], SLUT], [.8, .8, 1.7, 1.7, .5, .7, 1.1]); M.lagg(e * en[:, None], 0, .16)
    F(slag_(), 0, .9); F(slag_(2.2, 40), 3 * s_, 1.3)
    for i in range(5): F(klivljud(), ST[1] + i * s_, 1.2, .2 * (-1) ** i, .5)
    a, b = ST[2] - .3, ST[4] + s_ * 3.4; x = tid(b - a); tp = ST[3] + 2.25 * s_ - a; dop = 1 - .17 * np.tanh((x - tp) / .16); fa = np.cumsum(62 * dop * (1 + .04 * np.sin(x * 5))) / SR; mo = sum(np.sin(2 * np.pi * fa * k + k * k) / k for k in range(1, 10)); mo = filt(np.tanh(mo * .8), [60, 1100], "band") * (.14 + .6 * np.exp(-((x - tp) / .34) ** 2)) * np.clip(x / .5, 0, 1) * np.clip((b - a - x) / .9, 0, 1); F(mo, a, 1., 0, .2); F(svep(1.5, 160, 900, .52), ST[3] + 2.25 * s_ - .78, 1.7)
    for q, v in ((ST[4] + s_, 1.3), (ST[4] + s_ + .507, .6), (ST[6], 1.4), (ST[9] + 2 * s_, 1.3), (ST[10] + 3 * s_, 1.6)): F(slag_(2.2, 40), q, v)
    for i in range(8): F(eldpuff(), ST[5] + .1 + i * TAKT * .7 / 8, .55, .7 * math.sin(i * 1.3))
    for q, l in ((ST[6], 1.6), (ST[9], 1.4), (ST[10] + 3 * s_, 1.5)): F(svep(l, 140, 2200, .96), q - l, .9)
    F(svep(1.6, 1500, 220, .04), ST[10] + 3 * s_, .8); F(krossa(), ST[10] + 3 * s_, .5, 0, .5); [F(svep(.16, 500, 1100, .4), ST[7] + 2 * s_ + i * .15, .7, .2 * (-1) ** i) for i in range(6)]; t, i = ST[8], 0
    while t < ST[9] - .05: F(klivljud(), t, .8, .3, .2); t += .24 * .94 ** i + .045; i += 1
    m = M.klar(SLUT)
    with wave.open(fil, "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(m, -1, 1) * 32000).astype("<i2").tobytes())
