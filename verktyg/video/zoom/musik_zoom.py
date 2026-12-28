"""Musiken till den oändliga zoomen: fuzzig bas, breakbeat, orgel och blås. Under allt ligger en ton som stiger utan att någonsin komma fram, precis som bilden.
Sista takten går rakt in i den första. Allt eget."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + "/..")
from musik_groove import *
def stig(L, okt=7, SL=54.5):
    """tonen som alltid stiger"""
    x = tid(L); u = np.zeros(len(x)); N = 9
    for k in range(N): p = (k + x * okt / SL) % N; f = 32.7 * 2 ** p; u += np.sin(2 * np.pi * np.cumsum(f) / SR + k) * np.exp(-((p - 4.2) / 1.7) ** 2)
    return u / 3
def smatt(f0=900, l=.12): x = tid(l); return np.sin(2 * np.pi * (f0 * x - f0 * 1.6 * x ** 2 / l * .5)) * np.exp(-x * 34)
def ring(l=.9): x = tid(l); return (np.sin(2 * np.pi * 1180 * x) + .7 * np.sin(2 * np.pi * 1490 * x) + .4 * np.sin(2 * np.pi * 2960 * x)) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 22 * x))) * np.clip((l - x) / .12, 0, 1) * np.clip(x / .01, 0, 1)
def klick(): x = tid(.03); return filt(np.random.default_rng(1).standard_normal(len(x)), [1800, 7000], "band") * np.exp(-x * 160)
def skriv(fil, ST, SLUT, bara_mix=False):
    B = [q / SLAG for q in ST]; v1, v2, v3, v4, v5, v6, v7, v8, v9, v10, v11, v12, sl_ = B
    tr, pe, ba, ke, kl_, st, bl, tk = Spar(SF_A), Spar(SF_B), Spar(SF_A), Spar(SF_A), Spar(SF_A), Spar(SF_A), Spar(SF_A), Spar(SF_B); D = "trum"; T = lambda q, n, v: tr.n(D, q, n, .2, v); TA = lambda q, n, v: tk.n(116, q, n, .8, v)
    F1 = ((0, 36, 120), (.75, 36, 88), (1.5, 36, 104), (2.5, 36, 112), (1, 38, 118), (3, 38, 122), (1.75, 38, 36), (2.25, 38, 40), (2.75, 38, 30), (3.5, 38, 44), (3.75, 38, 66)); F2 = ((0, 36, 122), (1.25, 36, 100), (2.25, 36, 106), (2.75, 36, 92), (1, 38, 120), (3, 38, 122), (.75, 38, 40), (1.5, 38, 34), (1.75, 38, 46), (3.25, 38, 40), (3.5, 36, 90)); LATT = ((0, 36, 108), (2.5, 36, 94), (1, 37, 90), (3, 37, 94), (1.75, 37, 44), (3.75, 37, 52)); HI = (96, 40, 72, 46, 90, 36, 78, 52, 94, 40, 70, 48, 88, 36, -82, 0)
    def rulla(x, y, fig=None, hi=None, k=1.):
        t = x
        while t < y - 1e-6:
            if fig: [T(t + q, n, v_ * k) for q, n, v_ in fig if t + q < y - 1e-6]
            if hi: [T(t + q * .25 + (.02 if q % 2 else 0), 46 if v_ < 0 else 42, abs(v_) * k * .9) for q, v_ in enumerate(hi) if v_ and t + q * .25 < y - 1e-6]
            t += 4
    def fill(q, n=8): [T(q - n * .125 + k * .125, (38, 38, 48, 48, 45, 45, 41, 41)[k % 8], 60 + k * 8) for k in range(n)]
    def bas(x, y, L_, k=1.):      # L_ = [(från slag, grundton)]
        fig = ((0, 0, .45, 118), (.75, 0, .2, 96), (1, 12, .2, 104), (1.5, 10, .22, 96), (1.75, 7, .2, 90), (2.25, 0, .4, 110), (3, 3, .22, 96), (3.25, 5, .22, 96), (3.5, 7, .4, 106)); t = x
        while t < y - 1e-6:
            for q, s_, l, v_ in fig:
                if t + q < y - 1e-6: g_ = [n for a, n in L_ if a <= t + q - x + 1e-6][-1]; ba.n(34, t + q, g_ + s_, l, v_ * k, .002); ba.n(38, t + q, g_ + s_, l, v_ * k * .75, .002)
            t += 4
    STAB = {"Dm": (62, 65, 69, 74), "Bb": (62, 65, 70, 74), "C": (60, 64, 67, 72), "Gm": (62, 67, 70, 74), "A": (61, 64, 69, 73), "F": (60, 65, 69, 72), "Eb": (63, 67, 70, 75), "D": (62, 66, 69, 74), "G": (62, 67, 71, 74)}
    blas = lambda L_: [bl.n(61, q, STAB[o], l, v_, .002) for q, o, l, v_ in L_]; org = lambda x, y, L_: [ke.n(18, q, STAB[[o for a, o in L_ if a <= q - x + 1e-6][-1]], .15, 92 if (q * 2) % 2 else 74) for q in np.arange(x + .5, y - 1e-6, .5) if (q - x) % 1 > .4]
    vav = lambda x, y, prog, ton_, vel, m_=(0, 2, 1, 3, 2, 0, 3, 1): [kl_.n(prog, x + q * .25, ton_[m_[q % len(m_)]], .3, vel * (1.15 if q % 8 in (0, 3, 6) else .7)) for q in range(int(round((y - x) * 4)))]
    dela = lambda L_, prog, vel, ok=0: [kl_.n(prog, q, n + ok, l * 1.2, vel) for q, n, l in L_]; matta = lambda p, x, y, n, a, b, vel: (st.kurva(p, x, y, a, b), st.n(p, x, n, y - x, vel, .001))
    # varje landning: cymbal och tyngd
    for q in B[:-1]: q in (v7, v11) or (T(q, 49, 112), TA(q, 40, 118))
    # 1 hooken
    rulla(v1, v2, F1, HI); bas(v1, v2, ((0, 38), (4, 34), (6, 33))); blas(((v1, "Dm", .3, 118), (v1 + .75, "Dm", .2, 104), (v1 + 4, "Bb", .3, 116), (v1 + 6, "A", .3, 116), (v1 + 7, "A", .7, 120))); org(v1, v2, ((0, "Dm"), (4, "Bb"), (6, "A"))); dela(tema(FRAGA, v1, 60), 11, 104, 12); fill(v2)
    # 2 ledtråden
    rulla(v2, v3, LATT, HI, .9); bas(v2, v3, ((0, 38), (4, 36)), .9); pe_ = [pe.n(D, v2 + q * .5, (64, 63, 62, 64, 63, 63, 62, 64)[q % 8], .2, 84 - 14 * (q % 2)) for q in range(int((v3 - v2) * 2))]; bl.sjung(75, [(v2 + .5, 81, .9), (v2 + 1.5, 84, .4), (v2 + 2, 86, 1.4), (v2 + 4, 84, .4), (v2 + 4.5, 81, .4), (v2 + 5, 79, 1.6)], 108, .3, .8); vav(v2, v3, 108, (62, 69, 72, 76), 86); fill(v3)
    # 3 bankiren: soligt
    rulla(v3, v4, F2, HI); bas(v3, v4, ((0, 41), (2, 36), (4, 34), (6, 36))); org(v3, v4, ((0, "F"), (2, "C"), (4, "Bb"), (6, "C"))); dela([(v3 + a, n, l) for a, n, l in ((0, 77, .5), (.5, 81, .5), (1, 84, 1), (2.25, 82, .5), (2.75, 79, .5), (3.25, 76, .7), (4, 77, .5), (4.5, 74, .5), (5, 82, 1), (6.25, 81, .4), (6.75, 79, .3))], 11, 108); blas(((v3 + 4, "Bb", .25, 108), (v3 + 6, "C", .25, 112), (v3 + 6.5, "C", .4, 116))); fill(v4)
    # 4 skuggan betalar, sedan visslar bankiren
    rulla(v4, v4 + 4.5, LATT, HI, .95); bas(v4, v4 + 4.5, ((0, 38), (3, 37)), .95); [kl_.n(45, v4 + q * .5, n, .2, 96) for q, n in enumerate((62, 65, 69, 68, 62, 65, 68, 67, 62))]; blas(((v4 + 2, "Dm", .2, 100), (v4 + 3.5, "A", .2, 104))); rulla(v4 + 4.5, v5, LATT, None, .8); [ba.n(32, v4 + 4.5 + q * .5, n, .3, 104) for q, n in enumerate((38, 45, 41, 45, 38, 45, 36, 43, 37))]; bl.sjung(78, [(v4 + 4.75, 86, .4), (v4 + 5.25, 89, .4), (v4 + 5.75, 93, .7), (v4 + 6.75, 91, .4), (v4 + 7.25, 88, .4), (v4 + 7.75, 86, .8)], 100, .2, .5); fill(v5)
    # 5 fransmannen
    rulla(v5, v6, F2, HI, .95); bas(v5, v6, ((0, 43), (2, 36), (4, 41), (5, 38), (7, 33))); org(v5, v6, ((0, "Gm"), (2, "C"), (4, "F"), (5, "Dm"), (7, "A"))); [ke.sjung(21, [(v5 + a, n, l) for a, n, l in ((0, 74, .5), (.5, 77, .5), (1, 82, 1.), (2, 81, .5), (2.5, 79, .5), (3, 76, 1.), (5, 81, .7), (6, 77, .5), (6.5, 74, .5), (7, 73, 1.4))], 104, .12, .2)]; [kl_.n(9, v5 + 5 + q * .125, n, 1., 100 - 6 * q) for q, n in enumerate((86, 89, 93, 98))]
    # 6 ceremonin: skinn och andning, sedan exploderar allt
    [TA(v6 + q, n, v_) for q, n, v_ in ((0, 38, 122), (.75, 45, 70), (1, 38, 104), (1.75, 45, 74), (2, 38, 110), (2.5, 45, 80), (2.75, 47, 84), (3, 38, 116), (3.25, 47, 88), (3.5, 48, 96), (3.75, 50, 104))]; [kl_.n(104, v6 + q, (38, 50, 57), 2., 92) for q in (0, 2)]; bl.sjung(75, [(v6 + .5, 69, 1.4), (v6 + 2, 74, .9), (v6 + 3, 76, .9)], 104, .35, 1.); matta(44, v6 + 1, v6 + 4, (57, 61, 64, 70), 20, 126, 92); a = v6 + 4; b = v7
    T(a, 49, 127); T(a, 57, 120); TA(a, 36, 127); rulla(a, b, F1, (100, 60, 84, 60, 98, 60, 88, 64, 100, 60, 84, 60, 96, 62, -90, 0), 1.06); rulla(a, b, ((0, 36, 120), (1, 36, 116), (2, 36, 118), (3, 36, 116)), None); bas(a, b, ((0, 39), (2, 41), (4, 38), (6, 34), (8, 36))); [st.n(48, a + q, n, l, 112, .001) for q, l, n in ((0, 1.95, (63, 70, 75, 79)), (2, 1.95, (65, 72, 77, 81)), (4, 1.95, (62, 69, 74, 78)), (6, 1.95, (58, 65, 70, 74)), (8, 1., (60, 67, 72, 76)))]; [vav(a + q, a + q + l, 11, n, 104, (0, 1, 2, 3, 2, 3, 1, 3)) for q, l, n in ((0, 2, (75, 79, 82, 87)), (2, 2, (77, 81, 84, 89)), (4, 2, (74, 78, 81, 86)), (6, 2, (70, 74, 77, 82)), (8, 1, (72, 76, 79, 84)))]; bl.sjung(56, [(a, 82, 1.4), (a + 1.5, 84, .5), (a + 2, 86, 1.4), (a + 3.5, 89, .5), (a + 4, 90, 1.9), (a + 6, 89, .9), (a + 7, 86, .9), (a + 8, 88, .9)], 116, .26, .4); blas([(a + q, o, .3, 118) for q, o in ((0, "Eb"), (.75, "Eb"), (2, "F"), (2.75, "F"), (4, "D"), (4.75, "D"), (6, "Bb"), (6.75, "Bb"), (8, "C"))])
    # 7 vilsen: allt försvinner, en full fagott och en pizzicato som snubblar
    [ba.n(32, v7 + q, n, .3, 100) for q, n in ((0, 38), (1.08, 44), (2, 37), (3.1, 43), (4, 36), (5.05, 42))]; [kl_.n(45, v7 + q, n, .2, 88) for q, n in ((.55, 62), (1.6, 65), (2.5, 61), (3.6, 64), (4.45, 60), (5.55, 63))]; bl.sjung(70, [(v7 + .5, 53, .6), (v7 + 1.25, 56, .5), (v7 + 2, 55, .9), (v7 + 3, 52, .5), (v7 + 3.6, 50, .4), (v7 + 4.2, 48, 1.4)], 112, .5, 1.6); [T(v7 + q, 37, 70) for q in (1.08, 3.1, 5.05)]; fill(v8, 8)
    # 8 påsen och stämpeln
    rulla(v8, v8 + 4.5, LATT, HI, .95); bas(v8, v8 + 4.5, ((0, 38),), .95); vav(v8, v8 + 4.5, 6, (62, 65, 69, 74), 84); s0 = v8 + 4.7; T(s0, 36, 127); T(s0, 49, 118); TA(s0, 36, 127); blas(((s0, "Dm", .5, 127),)); rulla(s0 + .3, v9, F1, HI); bas(s0 + .3, v9, ((0, 34), (2, 33))); blas(((v8 + 7, "Bb", .25, 108), (v8 + 8, "A", .6, 118))); fill(v9)
    # 9 Paris
    rulla(v9, v10, F2, HI, .95); bas(v9, v10, ((0, 41), (2, 38), (4, 43), (6, 36))); org(v9, v10, ((0, "F"), (2, "Dm"), (4, "Gm"), (6, "C"))); ke.sjung(21, [(v9 + a_, n, l) for a_, n, l in ((0, 81, .5), (.5, 84, .5), (1, 89, .9), (2, 86, .5), (2.5, 84, .4), (3, 81, .9), (4.5, 82, .5), (5, 86, .5), (5.5, 91, .9), (6.5, 88, .5), (7, 84, .5), (7.5, 88, 1.2))], 106, .12, .2); fill(v10)
    # 10 Schweiz: dur
    rulla(v10, v11, F1, HI); bas(v10, v11, ((0, 38), (2, 43), (4, 38), (6, 43), (8, 33))); org(v10, v11, ((0, "D"), (2, "G"), (4, "D"), (6, "G"), (8, "A"))); dela(tema(FRAGA, v10 + .5, 60, 1, True), 14, 88, 12); s1_ = v10 + 5.3; blas(((s1_, "D", .35, 120), (s1_ + .75, "D", .2, 108), (s1_ + 1.5, "G", .4, 118), (v10 + 8, "A", .8, 120))); [kl_.n(9, s1_ + q * .125, n, 1., 104 - 5 * q) for q, n in enumerate((74, 78, 81, 86, 90, 93))]; matta(48, v10, v11, (62, 66, 69, 74), 70, 110, 78)
    # 11 telefonen: bara bas och knäpp
    [ba.n(35, v11 + 1.8 + q, n, .5, 108) for q, n in ((0, 38), (.75, 37), (1.5, 36), (2.25, 35), (3, 34), (4, 33))]; rulla(v11 + 1.8, v12, LATT, None, .85); bl.sjung(58, [(v11 + 2, 50, .5), (v11 + 2.6, 49, .5), (v11 + 3.2, 48, .5), (v11 + 3.8, 45, 1.8)], 112, .5, .8); fill(v12)
    # 12 hatten, jorden, slutet
    e = v12; [ba.n(38, e + q * .25, 38, .2, 84 + q * 1.6) for q in range(18)]; [TA(e + q * .5, 45, 60 + q * 7) for q in range(9)]; matta(44, e, e + 4.5, (57, 62, 65, 69), 30, 126, 92); [T(e + 3.5 + q * .125, 38, 60 + q * 8) for q in range(8)]; f = e + 4.6; T(f, 49, 127); T(f, 57, 118); TA(f, 36, 127); rulla(f, sl_, F1, HI, 1.04); bas(f, sl_, ((0, 38), (2, 43), (4, 34), (6, 36), (8, 38), (9.4, 33))); blas([(f + q, o, l, 118) for q, o, l in ((0, "D", .4), (.75, "D", .2), (2, "G", .4), (4, "Bb", .4), (4.75, "Bb", .2), (6, "C", .4), (8, "D", .6))]); bl.sjung(56, [(q, n + 12, l) for q, n, l in tema(FRAGA, f, 60, 1, True) + tema(SVAR, f + 4, 60, 1, True)], 112, .26, .4); org(f, sl_, ((0, "D"), (2, "G"), (4, "Bb"), (6, "C"), (8, "D"), (9.4, "A"))); vav(f, f + 8, 11, (74, 78, 81, 86), 92); matta(48, f, sl_, (62, 66, 69, 74), 100, 120, 84); fill(sl_)
    L_ = SLUT + 4; M = Mix(L_); X = {k: q.spela(L_) for k, q in dict(tr=tr, pe=pe, ba=ba, ke=ke, kl=kl_, st=st, bl=bl, tk=tk).items()}; rms = lambda x: np.sqrt((x[np.abs(x).max(1) > .002] ** 2).mean() + 1e-12)
    dr = X["tr"]; dr = dr + .8 * np.tanh(filt(dr, 90, "high") * 9) * rms(dr) * 1.3; Bq = X["ba"]; Bq = filt(Bq, 40, "high") + .7 * filt(np.tanh(Bq / rms(Bq) * 2.2), [140, 2400], "band") * rms(Bq); ub = under(ba.ev, L_); kk = kick(tr.ev, L_); ub *= 1 - .55 * np.clip(filt(np.abs(kk), 14) * 5, 0, 1); ub, kk = (np.stack([q, q], 1) for q in (ub, kk))
    for x, niva, rum, eko, br in ((ub, .140, 0, 0, 0), (kk, .125, .02, 0, 0), (dr, .115, .05, 0, 1), (X["pe"], .040, .1, .05, 1.3), (X["tk"], .070, .15, 0, 1), (Bq, .085, .02, 0, .4), (X["ke"], .060, .10, .10, 1.1), (X["kl"], .070, .15, .18, 1.4), (X["st"], .044, .25, 0, 1.3), (X["bl"], .078, .16, .08, .9)): m_ = x.mean(1, keepdims=True); M.lagg((m_ + (x - m_) * br) / rms(x) * niva, 0, 1., 0, rum, eko)
    F = lambda x, t, v_=1., p=0., r=.2, e_=0.: t >= -.5 and M.lagg(x, t, v_ * .30, p, r, e_); s_ = SLAG; sg = stig(SLUT, 7, SLUT); n = int(.04 * SR); sg[:n] *= np.linspace(0, 1, n); sg[-n:] *= np.linspace(1, 0, n); M.lagg(filt(np.tanh(sg * 1.4), [90, 3800], "band"), 0, .055, 0, .25)
    for q in ST[1:]: F(svep(1.0, 180, 3200, .86), q - .92, 1.25, 0, .3); F(virvel(.55, 900, 4600), q - .62, .22, 0, .3); q < SLUT - .1 and F(slag_(1.1, 44), q - .06, .9)
    F(smatt(500), 2.42, .6); F(svep(1.3, 300, 900, .4), ST[1] - .3, .35, .4)      # blinkningen, snäckan
    for i in range(13): F(glimt((2490, 2795, 3135, 2217)[i % 4], 1.335, .25), ST[3] + .60 + i * .15, .22, -.5 + .05 * i, .3, .2)
    for q in range(16): F(spu(klivljud()), ST[3] + .1 + q * .27, .55, .4 * (-1) ** q, .2)
    F(glimt(2093, 1.498, .5), ST[4] + 5.5 * s_, .5, .2, .4, .3); F(eldandning(1.0), ST[5] + .05, .7, 0, .3); F(krasch(), ST[5] + 4 * s_, .7, 0, .4); F(svep(1.4, 140, 2600, .95), ST[5] + 4 * s_ - 1.35, 1.0)
    for q in range(16): F(glimt(1800 * 2 ** ((q * 5 % 12) / 12), 1.26, .3), ST[5] + 4 * s_ + .2 + q * .26, .13, .8 * math.sin(q * 1.9), .5, .4)
    for q in range(9): F(spu(klivljud()), ST[6] + .1 + q * .30 + .05 * (q % 2), .8, .5 * math.sin(q), .3)
    F(svep(.22, 2200, 300, .9), ST[7] + 4.7 * s_ - .2, .8); F(slag_(.8, 58), ST[7] + 4.7 * s_, 1.5, 0, .3); F(krasch(), ST[7] + 4.7 * s_, .35, 0, .3)
    for q in range(12): F(smatt(360 + 70 * (q % 5), .10), ST[8] + .08 + q * .085, .55, .8 * math.sin(q * 2.1), .2)
    F(svep(.5, 300, 2400, .6), ST[8] + 4.4 * s_, .8); F(slag_(.35, 90), ST[8] + 4.4 * s_ + .45, .5)
    for q in (0, .16): F(glimt(2637, 1., .5), ST[9] + .5 + q, .34, -.6, .3, .2)      # ringklockan
    for q in range(18): F(smatt(700 + 60 * q, .07), ST[9] + .6 + q * .045, .28, .7 * math.sin(q * 1.7), .2)
    F(krasch(), ST[9] + 5.3 * s_, .4, 0, .4); F(spu(ring(.75)), ST[10] + .05, .42, 0, .25)
    for i in range(4): [F(klick(), ST[10] + .9 + i * .55 + q * .042, .6, .2, .1) for q in range(9)]
    F(svep(.5, 260, 3000, .3), ST[11] + 4.6 * s_, 1.2); F(smatt(300, .2), ST[11] + 4.6 * s_, .9); F(krasch(), ST[11] + 4.6 * s_ + .05, .5, 0, .4)
    for q in range(14): F(smatt(420 + 55 * ((q * 7) % 9), .09), ST[11] + 4.6 * s_ + .12 + q * .06, .45, .9 * math.sin(q * 2.4), .25)
    m = M.klar(SLUT + 3); n = int(SLUT * SR); u = m[:n].copy(); sv = m[n:]; u[:len(sv)] += sv; u = np.tanh(u * 1.05) / np.tanh(1.05) * .80      # svansen läggs i början så att slingan går ihop
    with wave.open(fil, "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(u, -1, 1) * 32000).astype("<i2").tobytes())
