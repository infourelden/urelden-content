"""Musiken till berättelsen: samma klangvärld som musik_elden, men skriven akt för akt. Tystnaden efter upplevelsen är en del av musiken."""
from musik_elden import *
def skriv(fil, ST, SLUT):
    a, b_, c, d, e, f, g, h, i_, j = [round(q / SLAG, 3) for q in ST[:10]]; slut = SLUT / SLAG
    sl, tr, ce, st, pl, bl = Spar(SF_A), Spar(SF_B), Spar(SF_A), Spar(SF_A), Spar(SF_A), Spar(SF_A)
    T = lambda q, n, v, p=116: sl.n(p, q, n, .8, v, .004); CB = lambda q, l, n, v=92: (ce.n(43, q, n, l, v, .001), ce.kurva(43, q, q + l, 82, 114, steg=.25))
    def matta(p, x, y, ton_, v0, v1, vel): st.kurva(p, x, y, v0, v1); st.n(p, x, ton_, y - x, vel, .001)
    dul = lambda L_: [pl.n(15, q, n, 1.4, v) for q, n, v in L_]; piz = lambda x, steg, ton_, v=88: [pl.n(45, x + q * steg, n, .25, v if q % 2 == 0 else v * .74) for q, n in enumerate(ton_)]
    # AKT 1. Elden tänds, siktet låser på slag 5
    for q in (1, 3): T(a + q, 45, 78 + q * 8); T(a + q + .75, 45, 52)
    T(a + 5, 38, 124); T(a + 7, 45, 88); T(a + 7.75, 45, 58); CB(a + .5, 4.5, 38, 84); CB(a + 5, 4, 34, 100); ce.sjung(42, [(a + 1, 57, 1.4), (a + 2.5, 62, .9), (a + 3.5, 64, .45), (a + 4, 65, 1.), (a + 5, 69, 1.9), (a + 7, 65, .9), (a + 8, 64, .9)], 100, .28, .5); dul([(a + 2, 74, 58), (a + 4, 69, 60), (a + 6, 70, 66), (a + 8, 65, 58)]); matta(49, a + 1, a + 5, (50, 57), 24, 76, 60); matta(49, a + 5, a + 9, (46, 53, 58), 92, 60, 70)
    # han går mot oss: ett steg per slag
    for q in range(7): T(b_ + q, 45, 80 if q % 2 == 0 else 60)
    piz(b_, .5, (50, 57, 53, 57, 49, 56, 53, 56, 48, 55, 53, 55, 46, 53), 92); [CB(b_ + q, 1.9, n, 78) for q, n in ((0, 38), (2, 37), (4, 36))]; CB(b_ + 6, 1, 34, 84); matta(44, b_, b_ + 7, (62, 65), 20, 84, 58); [T(b_ + 6 + q * .125, 48 + q, 40 + q * 9) for q in range(8)]
    # flykten genom bergen
    for q in np.arange(0, 7.9, .25): n = int(round(q * 4)) % 8; T(c + q, (43, 55, 52, 45, 55, 43, 52, 55)[n], (116, 44, 68, 98, 50, 106, 74, 58)[n])
    T(c, 38, 124); [CB(c + q, 1.95, n, 110) for q, n in ((0, 34), (2, 36), (4, 38), (6, 39))]; ce.sjung(42, [(c, 58, 1.4), (c + 1.5, 62, .5), (c + 2, 64, 1.4), (c + 3.5, 67, .5), (c + 4, 69, 1.9), (c + 6, 70, .9), (c + 7, 67, .9)], 116, .30, .5); st.kurva(48, c, c + 8, 84, 120); [st.n(48, c + q, n, 1.95, 90, .001) for q, n in ((0, (46, 58, 65, 70)), (2, (48, 60, 67, 72)), (4, (50, 57, 65, 74)), (6, (51, 58, 67, 75)))]
    # ledaren anar ingenting: musiken sänker rösten och smyger
    T(d, 45, 92); piz(d, .5, (62, None, 57, 61, None, 57, 60, None, 56, 59, 58, 57) if False else (62, 57, 61, 57, 60, 56, 59, 56, 58, 55, 57, 57), 86); CB(d, 2, 38, 70); CB(d + 2, 2, 36, 70); CB(d + 4, 2, 33, 76); bl.sjung(70, [(d + .5, 50, .4), (d + 1, 53, .4), (d + 1.5, 56, 1.2), (d + 3.5, 55, .4), (d + 4, 53, .4), (d + 4.5, 49, 1.2)], 84, .1, .4)
    # AKT 2. Natten: mjuka skinn, en flöjt, fler och fler
    for q in np.arange(0, 9, .5): n = int(q * 2) % 4; T(e + q, (50, 57, 55, 57)[n], (62, 28, 46, 30)[n] + q * 6)
    CB(e, 4, 38, 80); CB(e + 4, 3, 34, 90); CB(e + 7, 2, 33, 102); bl.sjung(77, [(e + 1, 69, .9), (e + 2, 72, .7), (e + 2.75, 74, 1.6), (e + 5, 77, .7), (e + 5.75, 76, .5), (e + 6.25, 74, .6), (e + 7, 81, 1.7)], 98, .32, 1.0); dul([(e + q * .5, n, 50 + q * 2) for q, n in enumerate((62, 69, 72, 76, 62, 69, 72, 77, 58, 65, 69, 74, 58, 65, 57, 64, 69, 73))]); matta(49, e, e + 4, (50, 57, 64), 26, 66, 56); matta(49, e + 4, e + 7, (46, 57, 62), 66, 98, 62); matta(44, e + 7, e + 9, (57, 61, 64, 69), 70, 127, 78); [T(e + 8 + q * .125, 45 + q, 34 + q * 11) for q in range(8)]
    # upplevelsen: allt öppnar sig
    T(f, 36, 127); T(f + 4, 38, 118); [T(f + .5 + q * .5, 57 if q % 2 else 52, 46) for q in range(14)]; st.kurva(48, f, f + 8, 114, 126); [st.n(48, f + q, n, 1.98, 108, .001) for q, n in ((0, (51, 58, 67, 74, 79)), (2, (53, 60, 69, 77, 81)), (4, (50, 57, 66, 74, 78)), (6, (46, 58, 65, 74, 82)))]; [CB(f + q, 1.95, n, 114) for q, n in ((0, 39), (2, 41), (4, 38), (6, 34))]; [st.n(60, f + q, n, 1.9, 88) for q, n in ((0, (58, 63, 67)), (2, (60, 65, 69)), (4, (57, 62, 66)), (6, (58, 62, 65)))]; bl.sjung(48, [(f, 82, 1.4), (f + 1.5, 84, .5), (f + 2, 86, 1.4), (f + 3.5, 89, .5), (f + 4, 90, 1.9), (f + 6, 89, .9), (f + 7, 86, .8)], 98, .2, .3); [pl.n(46, f + q * .25, n, 1.2, 74) for q, n in enumerate((63, 70, 75, 79, 82, 87, 82, 79, 65, 72, 77, 81, 84, 89, 84, 81, 62, 69, 74, 78, 81, 86, 81, 78, 58, 65, 70, 74, 77, 82, 77, 74))]
    # tystnad. Bara elden, ett hjärta och hans steg
    T(g + 1, 45, 58); T(g + 1.75, 45, 36); T(g + 3, 45, 64); T(g + 4.2, 40, 96); bl.sjung(70, [(g + 4.4, 41, .5), (g + 5, 38, 1.2)], 88, .1, .6); [pl.n(45, g + q, n, .2, 70) for q, n in ((5.5, 50), (6, 49), (6.5, 48))]
    # AKT 3. Labbet: klockan tickar och allt stiger
    for q in np.arange(0, 9, .5): tr.n("trum", h + q, 76 if q % 1 == 0 else 77, .1, 56 if q % 1 == 0 else 40); T(h + q, 45 if q % 1 == 0 else 57, (50 if q % 1 == 0 else 28) + q * 7)
    P_ = ((62, 57, 65, 57, 69, 65, 62, 57), (63, 58, 67, 58, 70, 67, 63, 58), (64, 61, 69, 61, 73, 70, 64, 61)); [pl.n(45, h + q * .25, P_[min(2, q // 12)][q % 8], .15, 46 + q * 1.8) for q in range(36)]; CB(h, 3, 38, 80); CB(h + 3, 3, 39, 92); CB(h + 6, 3, 37, 108); matta(44, h, h + 3, (62, 65), 20, 50, 70); matta(44, h + 3, h + 6, (63, 67, 70), 50, 86, 76); matta(44, h + 6, h + 9, (64, 70, 73, 76), 86, 127, 84); [T(h + 8 + q * .125, 45 + q, 50 + q * 9) for q in range(8)]
    # Schweiz: molekylen faller på plats på slag 4
    T(i_, 40, 100); CB(i_, 4, 31, 84); st.kurva(48, i_, i_ + 4, 40, 96); st.n(48, i_, (55, 62, 71), 3.95, 82, .001); [pl.n(46, i_ + q * .25, n, 1., 48 + q * 3) for q, n in enumerate((55, 59, 62, 67, 71, 74, 79, 83, 79, 83, 86, 91, 86, 91, 95, 98))]; T(i_ + 4, 36, 124); CB(i_ + 4, 5, 38, 108); st.kurva(48, i_ + 4, i_ + 9, 116, 60); st.n(48, i_ + 4, (50, 57, 66, 74, 78), 4.9, 98, .001); ce.sjung(42, [(i_ + 4.5, 62, 1.4), (i_ + 6, 66, .9), (i_ + 7, 69, 1.8)], 100, .28, .4)
    # siktet tillbaka. Det skakar, och på slag 5 går det sönder
    CB(j, 5, 33, 96); matta(44, j, j + 5, (57, 58, 64, 70), 24, 127, 88); [T(j + q * .5, 45, 36 + q * 9) for q in range(10)]; T(j + 5, 36, 127); T(j + 5.02, 40, 122); ce.sjung(42, [(j + 6, 57, 1.4), (j + 7.5, 62, .9), (j + 8.5, 64, .45), (j + 9, 65, 1.4), (j + 10.5, 64, .45), (j + 11, 62, 2.6)], 112, .28, .4); st.kurva(48, j + 5, slut, 118, 40); [st.n(48, j + q, n, l, 92, .001) for q, n, l in ((5, (50, 57, 65, 69), 2.95), (8, (46, 58, 65, 70), 1.95), (10, (43, 59, 62, 67), .98), (11, (50, 57, 62, 66), 3.))]; [CB(j + q, l, n, 104) for q, n, l in ((5, 38, 3), (8, 34, 2), (10, 31, 1), (11, 38, 3))]; [T(j + q, 45, v) for q, v in ((7, 70), (7.75, 48), (9, 74), (11, 100), (11.75, 52), (13, 60))]; dul([(j + 6, 62, 80), (j + 6.5, 69, 66), (j + 7, 74, 74), (j + 8, 70, 66), (j + 9, 65, 62), (j + 10, 67, 62), (j + 11, 62, 84), (j + 11.25, 69, 66), (j + 11.5, 74, 70), (j + 12, 78, 60)])
    L_ = SLUT + 3; M = Mix(L_); X = {k: v.spela(L_) for k, v in dict(sl=sl, tr=tr, ce=ce, st=st, pl=pl, bl=bl).items()}; rms = lambda x: np.sqrt((x[np.abs(x).max(1) > .002] ** 2).mean() + 1e-12); ub = under([e for e in ce.ev if e[2].type in ("note_on", "note_off") and e[2].channel == ce.prog[43]], L_); ub = np.stack([ub, ub], 1)
    for x, niva, rum, eko, br in ((X["sl"], .150, .30, 0, 1.1), (X["tr"], .016, .30, .1, 1.2), (ub, .095, 0, 0, 0), (X["ce"], .125, .34, 0, .8), (filt(X["st"], 3400, "low", 1), .078, .42, 0, 1.4), (X["pl"], .062, .36, .14, 1.3), (X["bl"], .058, .50, .12, .8)): m_ = x.mean(1, keepdims=True); M.lagg((m_ + (x - m_) * br) / rms(x) * niva, 0, 1., 0, rum, eko)
    F = lambda x, t, v=1., p=0., r=.3, e_=0.: M.lagg(x, t, v * .30, p, r, e_); s_ = SLAG; sp = sprak(L_); en = np.interp(np.arange(len(sp)) / SR, [0, ST[0] + 1, ST[4], ST[4] + 2, ST[5] - .1, ST[5], ST[6] - .1, ST[6], ST[7], ST[9], SLUT], [1.7, 1.0, .8, 1.6, 1.6, .4, .4, 1.5, .7, .9, 1.5]); M.lagg(sp * en[:, None], 0, .17)
    F(eldpuff(), .15, 1.); F(slag_(2.2, 40), 5 * s_, 1.3)
    for q in range(7): F(klivljud(), ST[1] + q * s_ * 1.05, 1.1, .2 * (-1) ** q, .5)
    for q in range(8): F(klivljud(), ST[3] + q * s_ * .8, .7, .3 * (-1) ** q, .4)
    x0, x1 = ST[2] - .3, ST[3] + .5; x = tid(x1 - x0); fa = np.cumsum(62 * (1 + .04 * np.sin(x * 5))) / SR; mo = sum(np.sin(2 * np.pi * fa * n + n * n) / n for n in range(1, 10)); mo = filt(np.tanh(mo * .8), [60, 1000], "band") * .26 * np.clip(x / .8, 0, 1) * np.clip((x1 - x0 - x) / 1.2, 0, 1); F(mo, x0, 1., 0, .2); F(svep(1.4, 160, 800, .5), ST[2] + .7, 1.1); F(svep(1.4, 160, 900, .5), ST[2] + 2.2, 1.2)
    for q in range(8): F(eldpuff(), ST[4] + .2 + q * 9 * s_ * .7 / 8, .55, .7 * math.sin(q * 1.3))
    for q, v in ((ST[5], 1.4), (ST[8] + 4 * s_, 1.3), (ST[9] + 5 * s_, 1.6)): F(slag_(2.2, 40), q, v)
    for q, l in ((ST[5], 1.8), (ST[8], 1.6), (ST[9] + 5 * s_, 1.8)): F(svep(l, 140, 2200, .96), q - l, .9)
    for q in range(8): F(klivljud(), ST[6] + .1 + q * .21, .8, -.5 + q * .1, .4)
    F(svep(.5, 260, 900, .4), ST[6] + 4.2 * s_, .8); [F(svep(.16, 500, 1100, .4), ST[6] + 4.6 * s_ + q * .17, .6, .2 * (-1) ** q) for q in range(5)]
    F(svep(1.6, 1500, 220, .04), ST[9] + 5 * s_, .8); F(krossa(), ST[9] + 5 * s_, .5, 0, .5); m = M.klar(SLUT); n = int(1.6 * SR); m[-n:] *= np.linspace(1, 0, n)[:, None]
    with wave.open(fil, "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(m, -1, 1) * 32000).astype("<i2").tobytes())
