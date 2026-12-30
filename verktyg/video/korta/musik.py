"""Musik och ljud till de korta klippen: 120 slag i minuten, sparsam första sekund, allt slår in på vändningen vid slag 2.
Klippen fångar samma groove-språk som musik_konsol.py (lager av slagverk, bas som bär, grundtonen ligger kvar) men kortare och hårdare."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from klang import *
from musik_groove import svep, slag_, glimt, krasch, spu
import wave
GANG = {"flugsvamp": ((0, 0, .42, 114), (.75, 0, .12, 74), (1.5, 10, .2, 98), (1.75, 12, .42, 112), (2.75, 7, .2, 92), (3.5, 0, .35, 106)),
        "friad": ((0, 0, .9, 114), (1.25, 0, .2, 84), (1.5, 3, .3, 100), (2., 5, .4, 106), (2.75, 6, .2, 96), (3., 7, .5, 108), (3.75, 5, .2, 92)),
        "butiken": ((0, 0, .3, 114), (.5, 7, .2, 94), (.75, 10, .25, 100), (1.5, 12, .3, 108), (2.25, 10, .2, 94), (2.5, 7, .4, 106), (3.25, 5, .2, 94), (3.5, 4, .35, 102))}
TEMA = {"flugsvamp": ((2, 12, .7), (2.75, 14, .25), (3, 15, .5), (3.75, 14, .25), (4, 10, .8), (5.5, 7, .3), (6, 12, 1.4)), "friad": ((2, 12, .4), (2.5, 15, .4), (3, 17, .9), (4.25, 15, .25), (4.5, 12, .4), (5, 10, .8), (6, 7, 1.4)), "butiken": ((2, 16, .4), (2.5, 14, .25), (2.75, 12, .5), (3.5, 14, .4), (4, 19, .9), (5.25, 17, .25), (5.5, 16, .4), (6, 12, 1.4))}
SKALA = {"flugsvamp": (0, 3, 7, 10, 12), "friad": (0, 3, 7, 12, 15), "butiken": (0, 4, 7, 10, 12)}
def skriv(fil, F, stammar=False):
    N, rot, B = F.NAMN, F.TONART, F.LANGD; L = Lat(120, B); st = list(F.START) + [B]; R = random.Random(3); slut = st[-2]; tyst = st[-3]
    kick = lambda q, v=114: (L.tru("kick", q, 19, 36, v), L.kickar.append(q)); smack = lambda q, v=118: (L.tru("virvel", q, 1, 38, v, halv=2, ms=5), L.tru("virvel", q, 16, 38, v * .72, halv=3, l=.16, ms=5)); hatt = lambda q, v, o=False: L.tru("hatt", q, 1, 46 if o else 42, v, halv=1.5, l=.16 if o else None, pan=.22)
    okto = lambda q, hs, v=96: [L.tru("okto", q + i * .125, 3, 48, v + i * 3, halv=h, l=.17, pan=-.6 + 1.2 * i / max(1, len(hs) - 1)) for i, h in enumerate(hs)]
    luck = lambda q: any(-.55 < q - x / .5 < 0 for x in F.SMALL[1:])      # tystnad precis före varje slag gör slaget större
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
    PL = dict(kick=(.200, .02, 0, 0, 0), virvel=(.105, .16, .03, .4, 0), hatt=(.040, .05, .10, 1, 0), okto=(.095, .22, .12, 1.2, 0), hand=(.056, .16, 0, 1.2, 0), skak=(.018, .05, 0, 1, 0), cymbal=(.046, .16, 0, 1.2, 0), bas=(.200, .02, 0, 0, 0), gitarr=(.060, .14, .40, 1.2, 0), kalimba=(.052, .16, .20, 1.5, 1), klocka=(.070, .24, .20, 1.4, 1), flojt=(.100, .26, .20, .8, 1), dragspel=(.084, .18, .18, 1.1, 1), matta=(.042, .30, 0, 1.6, 1))
    akt = lambda x: float(np.sqrt((x[np.abs(x).max(1) > .02 * np.abs(x).max()] ** 2).mean() + 1e-12)); torr = np.zeros((L.n, 2)); rm, ek, tr_ = torr.copy(), torr.copy(), torr.copy(); X = {}
    for k, x in L.st.items():
        niva, ru, eo, br, ko = PL[k]; x = konsol(x) if ko else x; x = filt(x, 170, "high", 1) if k == "matta" else x if k in ("kick", "bas", "okto") else filt(x, 95 if k == "virvel" else 130, "high", 2); x = x / akt(x) * niva; m = x.mean(1, keepdims=True); x = m + (x - m) * br; X[k] = x; rm += x * ru; ek += x * eo; (tr_ if k in ("kick", "virvel", "hatt", "okto", "hand", "skak", "cymbal") else torr).__iadd__(x)
    nk = X["kick"]; torr -= X["bas"]; b_ = kompa(kompa(X["bas"], -17, 3.5, .004, .10), -26, 2.2, .002, .09, nk); torr = kompa(torr, -22, 1.8, .004, .16, nk + X["virvel"]) + b_; tr_ = kompa(tr_, -14, 2.5, .012, .09) + filt(np.tanh(filt(tr_, 60, "high", 1) * 7) * .055, 3800, "low", 1); m = (tr_ + torr + L.dub(filt(ek, 220, "high")) * .8 + L.rum(rm) * .55) * .86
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
    if stammar: return X
    with wave.open(fil, "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(u, -1, 1) * 32000).astype("<i2").tobytes())
