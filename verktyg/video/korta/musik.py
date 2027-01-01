"""Musik och ljud till de korta klippen: 120 slag i minuten, sparsam första sekund, allt slår in på vändningen vid slag 2.
Klippen fångar samma groove-språk som musik_konsol.py (lager av slagverk, bas som bär, grundtonen ligger kvar) men kortare och hårdare."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from klang import *
from musik_groove import svep, slag_, glimt, krasch, spu
import wave
GANG = {"flugsvamp": ((0, 0, .42, 114), (.75, 0, .12, 74), (1.5, 10, .2, 98), (1.75, 12, .42, 112), (2.75, 7, .2, 92), (3.5, 0, .35, 106)),
        "friad": ((0, 0, .9, 114), (1.25, 0, .2, 84), (1.5, 3, .3, 100), (2., 5, .4, 106), (2.75, 6, .2, 96), (3., 7, .5, 108), (3.75, 5, .2, 92)),
        "butiken": ((0, 0, .3, 114), (.5, 7, .2, 94), (.75, 10, .25, 100), (1.5, 12, .3, 108), (2.25, 10, .2, 94), (2.5, 7, .4, 106), (3.25, 5, .2, 94), (3.5, 4, .35, 102)),
        "bruket": ((0, 0, .4, 114), (.75, 3, .2, 90), (1., 5, .3, 102), (1.75, 0, .2, 88), (2., 7, .5, 110), (2.75, 10, .2, 94), (3.25, 7, .2, 96), (3.5, 5, .4, 104)),
        "pillren": ((0, 0, .5, 114), (.75, 4, .2, 92), (1., 7, .3, 104), (1.75, 9, .2, 90), (2., 12, .3, 108), (2.5, 9, .25, 96), (3., 7, .3, 104), (3.5, 2, .35, 100))}
TEMA = {"flugsvamp": ((2, 12, .7), (2.75, 14, .25), (3, 15, .5), (3.75, 14, .25), (4, 10, .8), (5.5, 7, .3), (6, 12, 1.4)), "friad": ((2, 12, .4), (2.5, 15, .4), (3, 17, .9), (4.25, 15, .25), (4.5, 12, .4), (5, 10, .8), (6, 7, 1.4)), "butiken": ((2, 16, .4), (2.5, 14, .25), (2.75, 12, .5), (3.5, 14, .4), (4, 19, .9), (5.25, 17, .25), (5.5, 16, .4), (6, 12, 1.4)),
        "bruket": ((2, 19, .4), (2.5, 17, .25), (2.75, 15, .5), (3.5, 12, .4), (4, 14, .5), (4.5, 15, .25), (4.75, 14, .5), (5.5, 10, .4), (6, 12, 1.4)),
        "pillren": ((2, 12, .25), (2.5, 16, .25), (3, 19, .5), (3.5, 21, .4), (4, 19, .7), (4.75, 16, .25), (5, 14, .5), (5.5, 16, .4), (6, 12, 1.4))}
SKALA = {"flugsvamp": (0, 3, 7, 10, 12), "friad": (0, 3, 7, 12, 15), "butiken": (0, 4, 7, 10, 12), "bruket": (0, 3, 5, 10, 12), "pillren": (0, 4, 7, 9, 12)}
# ---------- andra stilar, samma slag och samma ljudeffekter
def _thriller(L, N, rot, st, B, luck, kick, smack, hatt, okto, F):
    """tickande klocka, hjärtslag, stråkar som darrar och en speldosa"""
    u = rot + 24; [L.tru("tick", q * .5, 0, 76 if q % 2 else 77, 96 if q % 4 == 0 else 66, pan=.3 if q % 2 else -.3) for q in range(B * 2) if not luck(q * .5)]
    for b in range(0, B, 2): (not luck(b)) and L.tru("taiko", b, 0, 41, 92, halv=-7, l=.5); (not luck(b + .5)) and b + .5 < B and L.tru("taiko", b + .5, 0, 41, 62, halv=-7, l=.4)
    [L.sf("taiko", (0, 116), [(q / .5, 40, 1., 118)]) for q in F.SMALL]; L.sf("strak", (0, 44), [(a, (u, u + 7, u + (12 if i % 2 == 0 else 13)), b - a, 74 + 8 * i) for i, (a, b) in enumerate(zip(st[:-1], st[1:]))])
    M = (12, 15, 14, 7, 12, 19, 18, 15); L.sf("speldosa", (0, 10), [(2 + i * .5, u + 12 + M[i % 8], .5, 104 if i % 4 == 0 else 78) for i in range((B - 2) * 2) if not luck(2 + i * .5)])
    L.sf("pizz", (0, 45), [(q * .5, u + (0, 7, 3, 7, 0, 8, 6, 7)[q % 8], .3, 92 if q % 2 == 0 else 70) for q in range(st[1] * 2, B * 2) if not luck(q * .5)]); L.bas("bas", [(b, rot + (0, 0, 1, 0, 0, 3, 1)[(b // 4) % 7], 3.4, 104) for b in range(0, B, 4)], ljus=.28); L.sf("kor", (0, 52), [(st[-2], (u + 12, u + 15, u + 19), B - st[-2], 90), (2, (u + 12, u + 19), 3, 74)])
def _hiphop(L, N, rot, st, B, luck, kick, smack, hatt, okto, F):
    """halvt tempo, dov 808, dammiga ackord och vibrafon"""
    for b in range(0, B, 4):
        for q, v in ((0, 118), (1.5, 92), (2.5, 108)): x = b + q; x < B and not luck(x) and (L.tru("kick", x, 25, 36, v, l=.35), L.kickar.append(x))
        x = b + 2; x < B and (L.tru("virvel", x, 25, 40, 112, ms=12), L.tru("klapp", x, 25, 39, 104, ms=16))
        for k in range(8): x = b + k * .5 + (.08 if k % 2 else 0); 0 <= x < B and not luck(x) and L.tru("hatt", x, 25, 42, 96 if k % 2 == 0 else 64, pan=.2, l=.08)
        [L.tru("hatt", b + 3.5 + i / 6, 25, 42, 60 + 12 * i, pan=.2, l=.06) for i in range(3) if b + 3.5 + i / 6 < B and not luck(b + 3.5 + i / 6)]
    A_ = ((12, 15, 19, 22, 26), (8, 12, 15, 19, 22), (5, 12, 15, 20, 22), (7, 14, 17, 22, 24)); u = rot + 12
    L.sf("ep", (0, 4), [(b + d, tuple(u + 12 + h for h in A_[(b // 4) % 4][1:]), l, v) for b in range(0, B, 4) for d, l, v in ((.04, 1.8, 92), (2.54, 1.2, 72)) if b + d < B]); L.sf("vib", (0, 11), [(b + q, u + 24 + h, l, v) for b in range(0, B, 8) for q, h, l, v in ((.5, 15, .5, 92), (1.06, 14, .4, 78), (1.5, 12, 1.2, 96), (3.5, 10, .4, 80), (4.06, 12, 1.4, 94), (6.5, 7, 1., 82)) if b + q < B])
    L.bas("bas", [(b + q, max(26, u - 12 + A_[(b // 4) % 4][0] % 12), l, v) for b in range(0, B, 4) for q, l, v in ((0, 1.3, 114), (1.5, .4, 88), (2.5, 1.2, 106)) if b + q < B and not luck(b + q)], ljus=.24)
    R = np.random.default_rng(5); x = np.zeros(L.n); i = R.integers(0, L.n, 420); x[i] = R.uniform(-1, 1, 420); L.buss("knaster")[:] += st2(filt(x, [900, 6000], "band") * 6 + filt(R.standard_normal(L.n), [300, 3000], "band") * .02)
def _nordisk(L, N, rot, st, B, luck, kick, smack, hatt, okto, F):
    """fela över bordun, stampande fötter och ramtrumma"""
    u = rot + 24; [L.tru("stamp", b + q, 0, 41, v, halv=-5, l=.35) for b in range(0, B, 2) for q, v in ((0, 118), (.75, 84), (1.25, 72)) if b + q < B and not luck(b + q)]; [L.tru("klapp", b + 1, 0, 39, 96, ms=6) for b in range(2, B, 2) if not luck(b + 1)]; [L.tru("hand", q * .25, 0, 54, 74 if q % 4 == 2 else 40, pan=.3) for q in range(8, B * 4) if not luck(q * .25)]
    L.sf("bordun", (0, 48), [(a, (u, u + 7), b - a, 84) for a, b in zip(st[:-1], st[1:])]); L.sf("strak", (0, 42), [(a, (u - 12, u - 5), b - a, 90) for a, b in zip(st[:-1], st[1:])])
    V1 = ((0, 12, .5), (.5, 14, .25), (.75, 15, .25), (1, 17, .75), (1.75, 15, .25), (2, 14, .5), (2.5, 10, .5), (3, 12, 1.)); V2 = ((0, 19, .75), (.75, 17, .25), (1, 15, .5), (1.5, 17, .5), (2, 14, .25), (2.25, 15, .25), (2.5, 14, .5), (3, 12, 1.))
    L.sjung("fele", (0, 110), [(b + q, u + 12 + h, l, 108 if q in (0, 1, 3) else 90) for b in range(2, B, 4) for q, h, l in (V1 if (b // 4) % 2 == 0 else V2) if b + q < B and not luck(b + q)], vib=.12, scoop=.5); L.strang("gitarr", [(b + q, u + h, .4, 88) for b in range(0, B, 2) for q, h in ((0, 0), (.5, 7), (1, 12), (1.5, 7)) if b + q < B and not luck(b + q)], pan=-.3); L.bas("bas", [(b, rot, 1.6, 100) for b in range(0, B, 2) if not luck(b)], ljus=.3)
def _elektronisk(L, N, rot, st, B, luck, kick, smack, hatt, okto, F):
    """rak bastrumma, rullande syntbas och ett arpeggio som öppnar sig"""
    [kick(b, 116) for b in range(B) if not luck(b)]; [L.tru("klapp", b, 25, 39, 108) for b in range(3, B, 2) if not luck(b)]; [L.tru("hatt", b + .5, 25, 46, 88, l=.14, pan=.15) for b in range(2, B) if not luck(b + .5)]; [L.tru("hatt", q * .25, 25, 42, 70 if q % 2 else 46, l=.05, pan=-.15) for q in range(8, B * 4) if not luck(q * .25)]
    H = lambda x: (0, 0, -4, -2)[int(x // 4) % 4]; G = (0, 0, 12, 0, 0, 7, 0, 10); L.sf("synt", (0, 38), [(q * .25, rot + 12 + H(q * .25) + G[q % 8], .2, 112 if q % 4 else 84) for q in range(8, B * 4) if not luck(q * .25)]); L.bas("bas", [(b + .5, rot + H(b), .4, 104) for b in range(2, B) if not luck(b + .5)] + [(0, rot, 1.8, 96)], ljus=.2)
    P_ = (0, 7, 12, 15, 19, 15, 12, 7); L.sf("arp", (0, 81), [(q * .25, rot + 36 + H(q * .25) + P_[q % 8], .16, 58 + int(46 * min(1, q / (B * 2.4)))) for q in range(B * 4) if not luck(q * .25)]); L.sf("matta", (0, 90), [(b, tuple(rot + 24 + H(b) + h for h in (0, 7, 15)), min(4, B - b), 70) for b in range(0, B, 4)]); [L.tru("cymbal", q, 1, 49, 110, pan=-.3) for q in [2] + st[1:-1]]
GAIN = dict(groove={}, thriller=dict(bas=.5, tick=2.8, taiko=.85, speldosa=1.25), hiphop=dict(bas=.55, virvel=1.9, klapp=1.8, hatt=1.7, knaster=3., vib=1.2), nordisk=dict(bas=.4, stamp=.9, fele=1.25, klapp=1.7), elektronisk=dict(bas=.65, klapp=1.6, arp=1.35))      # telefonhögtalare tappar djup bas
STILAR = dict(thriller=_thriller, hiphop=_hiphop, nordisk=_nordisk, elektronisk=_elektronisk)
def skriv(fil, F, stammar=False, stil="groove"):
    N, rot, B = F.NAMN, F.TONART, F.LANGD; L = Lat(120, B); st = list(F.START) + [B]; R = random.Random(3); slut = st[-2]; tyst = st[-3]
    kick = lambda q, v=114: (L.tru("kick", q, 19, 36, v), L.kickar.append(q)); smack = lambda q, v=118: (L.tru("virvel", q, 1, 38, v, halv=2, ms=5), L.tru("virvel", q, 16, 38, v * .72, halv=3, l=.16, ms=5)); hatt = lambda q, v, o=False: L.tru("hatt", q, 1, 46 if o else 42, v, halv=1.5, l=.16 if o else None, pan=.22)
    okto = lambda q, hs, v=96: [L.tru("okto", q + i * .125, 3, 48, v + i * 3, halv=h, l=.17, pan=-.6 + 1.2 * i / max(1, len(hs) - 1)) for i, h in enumerate(hs)]
    luck = lambda q: any(-.55 < q - x / .5 < 0 for x in F.SMALL[1:])      # tystnad precis före varje slag gör slaget större
    if stil == "groove":
        # slag 0 till 2: puls och hattar. Från slag 2: allt
        kick(0); kick(1); [hatt(q * .25, (90, 40, 70, 50)[q % 4]) for q in range(8)]; okto(1.5, (0, 4, 7, 12))
        for bar in range(0, B, 4):
            for q, v in ((0, 118), (1.5, 104), (2.75, 100)): x = bar + q; 2 <= x < B and not luck(x) and kick(x, v)
            for q in (1, 3): x = bar + q; 2 <= x < B and not luck(x) and smack(x)
            for k in range(16):
                x = bar + k * .25
                if 2 <= x < B and not luck(x): v = (96, 36, 72, 44, 104, 30, 66, 48, 92, 40, 78, 36, 108, 34, 84, 56)[k]; hatt(x, v, k == 14); k in (6, 13) and hatt(x + .125, v * .8)
            for q, n, v, p in ((0, 63, 88, -.5), (.75, 62, 76, -.5), (1.5, 63, 84, -.5), (2.25, 60, 78, .5), (2.5, 61, 70, .5), (3., 63, 86, -.5), (3.5, 60, 80, .5)): x = bar + q; 2 <= x < B and not luck(x) and L.tru("hand", x, 0, n, v, pan=p, l=.3)
        for q in [2] + st[1:-1]: L.tru("cymbal", q, 1, 49, 116, halv=1, pan=-.35)
        for q in st[2:-1]: okto(q - .5, (12, 7, 4, 0) if q % 2 else (0, 4, 7, 12))
        [L.skak("skak", 2 + i * .25, (1., .38, .62, .45)[i % 4], .45) for i in range(int((B - 2) * 4)) if not luck(2 + i * .25)]
        bn = [(0, rot, 1.6, 100)]
        for bar in range(0, B, 4): bn += [(bar + a, rot + h, l, v) for a, h, l, v in GANG[N] if 2 <= bar + a < B and not luck(bar + a)]
        L.bas("bas", bn, ljus=.42); up = rot + 36; sk = SKALA[N]
        L.sf("kalimba", (0, 108), [(i * .25, up + sk[(0, 2, 1, 3, 2, 4)[i % 6]], .35, 84 if i % 3 == 0 else 58) for i in range(B * 4) if not luck(i * .25)])
        tema = lambda d, sl, v, o=0: [(d + a - 2, up + h + o, l, v) for a, h, l in TEMA[N]]
        L.sjung("flojt", (0, 75), tema(2, 0, 112)); L.sf("klocka", (0, 11), tema(2, 0, 96, -12)); L.sf("dragspel", (8, 107), [q for q in tema(tyst, 0, 100, -12) if q[0] < slut]); L.sjung("flojt", (0, 75), [q for q in tema(slut, 0, 110) if q[0] < B]); L.sf("klocka", (0, 11), [q for q in tema(slut, 0, 92, -12) if q[0] < B])
        L.strang("gitarr", [(q + .5, tuple(rot + 24 + h for h in sk[1:4]), .14, 92) for q in range(2, B) if q % 2 == 0 and not luck(q + .5)], ljus=.93, pan=-.35); L.sf("matta", (0, 94), [(a, (rot + 24, rot + 31, rot + 24 + sk[3]), b - a, 58) for a, b in zip(st[:-1], st[1:])], hum=0)
    else: STILAR[stil](L, N, rot, st, B, luck, kick, smack, hatt, okto, F)
    PL = dict(kick=(.200, .02, 0, 0, 0), virvel=(.105, .16, .03, .4, 0), hatt=(.040, .05, .10, 1, 0), okto=(.095, .22, .12, 1.2, 0), hand=(.056, .16, 0, 1.2, 0), skak=(.018, .05, 0, 1, 0), cymbal=(.046, .16, 0, 1.2, 0), bas=(.200, .02, 0, 0, 0), gitarr=(.060, .14, .40, 1.2, 0), kalimba=(.052, .16, .20, 1.5, 1), klocka=(.070, .24, .20, 1.4, 1), flojt=(.100, .26, .20, .8, 1), dragspel=(.084, .18, .18, 1.1, 1), matta=(.042, .30, 0, 1.6, 1), tick=(.040, .22, .10, 1.2, 0), taiko=(.210, .30, 0, .6, 0), strak=(.058, .36, 0, 1.6, 0), speldosa=(.072, .34, .30, 1.3, 0), pizz=(.074, .24, .22, 1.3, 0), kor=(.060, .40, 0, 1.6, 0), klapp=(.080, .22, .04, 1.1, 0), synt=(.130, .06, .06, .6, 0), arp=(.052, .16, .30, 1.6, 0), knaster=(.010, 0, 0, 1, 0), fele=(.092, .28, .14, .9, 0), bordun=(.050, .28, 0, 1.4, 0), vib=(.080, .26, .30, 1.4, 1), ep=(.088, .16, .14, 1.4, 1), sub=(.200, 0, 0, 0, 0), stamp=(.170, .20, 0, .6, 0))
    akt = lambda x: float(np.sqrt((x[np.abs(x).max(1) > .02 * np.abs(x).max()] ** 2).mean() + 1e-12)); torr = np.zeros((L.n, 2)); rm, ek, tr_ = torr.copy(), torr.copy(), torr.copy(); X = {}
    for k, x in L.st.items():
        niva, ru, eo, br, ko = PL[k]; niva *= GAIN[stil].get(k, 1.); x = konsol(x) if ko else x; x = filt(x, 170, "high", 1) if k == "matta" else x if k in ("kick", "bas", "okto", "taiko", "stamp", "sub") else filt(x, 95 if k == "virvel" else 130, "high", 2); x = x / akt(x) * niva; m = x.mean(1, keepdims=True); x = m + (x - m) * br; X[k] = x; rm += x * ru; ek += x * eo; (tr_ if k in ("kick", "virvel", "hatt", "okto", "hand", "skak", "cymbal", "tick", "taiko", "klapp", "stamp") else torr).__iadd__(x)
    nk = X["kick"] if "kick" in X else X["taiko"] if "taiko" in X else X["stamp"]; bx = X["bas"] if "bas" in X else X["sub"]; torr -= bx; b_ = kompa(kompa(bx, -17, 3.5, .004, .10), -26, 2.2, .002, .09, nk); torr = kompa(torr, -22, 1.8, .004, .16, nk + X.get("virvel", 0)) + b_; tr_ = kompa(tr_, -14, 2.5, .012, .09) + filt(np.tanh(filt(tr_, 60, "high", 1) * 7) * .055, 3800, "low", 1); m = (tr_ + torr + L.dub(filt(ek, 220, "high")) * .8 + L.rum(rm) * .55) * .86
    E_ = np.zeros_like(m)
    def lj(x, t, g=1., p=0.):
        i = int(t * SR); x = st2(np.asarray(x, float)); a = max(0, -i); x = x[a:]; i = max(0, i); x = x[:len(E_) - i]; E_[i:i + len(x)] += x * g * .20 * np.array([1 - max(0, p), 1 + min(0, p)])
    poff = lambda f0=420, l=.13: np.sin(PI2 * (f0 * tid(l) + f0 * 1.6 * tid(l) ** 2 / l)) * np.exp(-tid(l) * 26)
    lj(slag_(.7, 52), 0, .7)
    for q in F.st[1:]: lj(svep(.42, 260, 3000, .80), q - .33, .85); lj(slag_(.6, 48), q, .55)
    for q in F.SMALL: lj(slag_(.8, 58), q, 1.25); lj(krasch(), q, .16); lj(svep(.20, 2600, 400, .85), q - .17, .45)
    for f in getattr(F, "LJUD", ()): lj(*f(poff, glimt, svep, spu))
    m = m + E_; n = int(F.sl * SR); u = m[:n].copy(); sv = m[n:n + int(2.2 * SR)]; u[:len(sv)] += sv * .7; f = int(.012 * SR); u[:f] *= np.linspace(0, 1, f)[:, None] ** 1.5
    u = kompa(filt(u, 32, "high"), -13, 1.7, .02, .2); u -= .30 * filt(filt(u, 260, "low", 1), 160, "high", 1); u = .55 * u + .45 * filt(u, 4200, "low", 2); t = np.percentile(np.abs(u), 99.7); u = np.tanh(u / t * .95) / np.tanh(1.25) * .66
    u *= min(.80 / np.abs(u).max(), 10 ** (-15.6 / 20) / u.std())
    if stammar: return X
    with wave.open(fil, "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(u, -1, 1) * 32000).astype("<i2").tobytes())
