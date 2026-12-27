"""Egen instrumental musik och ljudeffekter till spionen.py. Allt är syntetiserat här, inga samplingar och ingen sång."""
import numpy as np, wave, math
from scipy.signal import lfilter, butter, sosfilt, fftconvolve
SR = 44100; R = np.random.default_rng(5)
def tid(l): return np.arange(int(l * SR)) / SR
def filt(x, f, typ="low", o=2): return sosfilt(butter(o, f, typ, fs=SR, output="sos"), x)
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def env(x, a, d): return np.clip(x / a, 0, 1) * np.exp(-x * d)
def slutt(s, l=.01): n = min(len(s), int(l * SR)); s = s.copy(); s[-n:] *= np.linspace(1, 0, n); return s
# --- instrument
def kick(): x = tid(.32); return np.sin(2 * np.pi * (48 * x + 7.5 * (1 - np.exp(-x * 34)))) * np.exp(-x * 11) + .25 * R.standard_normal(len(x)) * np.exp(-x * 320)
def virvel(): x = tid(.26); return .55 * np.sin(2 * np.pi * (190 * x + 1.6 * (1 - np.exp(-x * 40)))) * np.exp(-x * 24) + .62 * filt(R.standard_normal(len(x)), [900, 8500], "band") * np.exp(-x * 19)
def hatt(l=.05): x = tid(l + .02); return filt(R.standard_normal(len(x)), 7000, "high") * np.exp(-x * 3.2 / l)
def tom(f): x = tid(.4); return np.sin(2 * np.pi * (f * x + f * .02 * (1 - np.exp(-x * 25)))) * np.exp(-x * 9) + .06 * R.standard_normal(len(x)) * np.exp(-x * 60)
def krasch(l=1.8): x = tid(l); return filt(R.standard_normal(len(x)), [2800, 13000], "band") * np.exp(-x * 2.6) * np.clip(x / .002, 0, 1)
def bas(m, l): x = tid(l + .05); f = hz(m); s = np.sin(2 * np.pi * f * x + 1.7 * np.exp(-x * 9) * np.sin(2 * np.pi * f * x)) + .30 * np.sin(4 * np.pi * f * x) * np.exp(-x * 6); return slutt(np.tanh(1.5 * s * np.clip(x / .004, 0, 1) * np.clip((l + .05 - x) / .04, 0, 1) * (.65 + .35 * np.exp(-x * 5))), .02)
def marimba(m, d=7.): x = tid(.75); f = hz(m); return env(x, .002, d) * (np.sin(2 * np.pi * f * x) + .34 * np.sin(2 * np.pi * f * 3.93 * x) * np.exp(-x * 22) + .12 * np.sin(2 * np.pi * f * 9.2 * x) * np.exp(-x * 60))
def klocka(m, l=1.6): x = tid(l); f = hz(m); return env(x, .002, 3.4) * np.sin(2 * np.pi * f * x + 1.5 * np.exp(-x * 5) * np.sin(2 * np.pi * f * 3.51 * x)) + .2 * env(x, .002, 5) * np.sin(4 * np.pi * f * 1.003 * x)
def pluck(m, l=.5, d=.994):
    n = int(SR / hz(m)); ex = np.zeros(int(l * SR)); ex[:n] = filt(R.uniform(-1, 1, n), 5200); a = np.zeros(n + 2); a[0] = 1; a[n] = -d / 2; a[n + 1] = -d / 2; return slutt(lfilter([1], a, ex), .04)
def saw(f, x, n=16): s = np.zeros(len(x)); [s.__iadd__(np.sin(2 * np.pi * f * k * x + k) / k) for k in range(1, n) if f * k < 9000]; return s
def dyna(toner, l, ton=1400): x = tid(l); s = sum(saw(hz(m) * d, x, 12) for m in toner for d in (.996, 1.004)); return filt(s, ton) * np.clip(x / .25, 0, 1) * np.clip((l - x) / .3, 0, 1) / len(toner)
def stot(toner, l=.22): x = tid(l + .1); s = sum(saw(hz(m) * d, x, 14) for m in toner for d in (.995, 1.005)); return filt(s, 2600) * np.clip(x / .004, 0, 1) * np.exp(-x * 7) / len(toner)
def flojt(m, l): x = tid(l); v = .012 * np.sin(2 * np.pi * 5.4 * x) * np.clip(x / .25, 0, 1); s = np.sin(2 * np.pi * hz(m) * x + v * 40) + .22 * np.sin(4 * np.pi * hz(m) * x + v * 80) + .05 * filt(R.standard_normal(len(x)), [1500, 5000], "band"); return s * np.clip(x / .03, 0, 1) * np.clip((l - x) / .06, 0, 1)
def tuba(m, l=.26): x = tid(l); return filt(saw(hz(m), x, 10), 620) * np.clip(x / .015, 0, 1) * np.clip((l - x) / .08, 0, 1)
# --- effekter
def svep(l, f0, f1, topp=.7):
    n = int(l * SR); b = R.standard_normal(n); ut = np.zeros(n); B = 2048; w = np.hanning(B); fr = np.fft.rfftfreq(B, 1 / SR)
    for i in range(0, n - B, B // 2): k = i / n; fc = f0 * (f1 / f0) ** k; ut[i:i + B] += np.fft.irfft(np.fft.rfft(b[i:i + B] * w) * np.exp(-(np.log2(np.maximum(fr, 1) / fc) / .7) ** 2), B)
    x = np.linspace(0, 1, n); e = np.where(x < topp, (x / topp) ** 2, ((1 - x) / (1 - topp)) ** 1.5); return ut / (np.abs(ut).max() + 1e-9) * e
def glid(f0, f1, l): x = tid(l); f = f0 * (f1 / f0) ** (x / l); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.clip(x / .01, 0, 1) * np.clip((l - x) / .05, 0, 1)
def duns(): x = tid(1.1); return np.sin(2 * np.pi * (38 * x + 7 * (1 - np.exp(-x * 20)))) * np.exp(-x * 4.5) + .3 * filt(R.standard_normal(len(x)), 900) * np.exp(-x * 14)
def glitter(n=14, l=.8, bas_=84): s = np.zeros(int((l + 1.7) * SR)); sk = [0, 4, 7, 11, 14, 16, 19, 23, 24, 28]; [s.__setitem__(slice(int(i * l / n * SR), int(i * l / n * SR) + len(k)), s[int(i * l / n * SR):int(i * l / n * SR) + len(k)] + k * (.4 + .6 * i / n)) for i in range(n) for k in [klocka(bas_ + sk[(i * 3) % 10] % 26, 1.2)]]; return s
def krossa(): s = np.zeros(int(1.3 * SR)); [s.__setitem__(slice(a, a + len(k)), s[a:a + len(k)] + k) for a in R.integers(0, int(.35 * SR), 26) for k in [np.sin(2 * np.pi * R.uniform(2200, 7500) * tid(.25)) * np.exp(-tid(.25) * R.uniform(14, 40)) * R.uniform(.1, .35)]]; b = tid(.3); s[:len(b)] += .6 * filt(R.standard_normal(len(b)), 2500, "high") * np.exp(-b * 18); return s
class Mix:
    def __init__(s, l): s.n = int((l + 3) * SR); s.torr = np.zeros((s.n, 2)); s.rum = np.zeros((s.n, 2)); s.eko = np.zeros((s.n, 2)); s.pump = np.ones(s.n); s.under = np.zeros((s.n, 2))
    def lagg(s, x, t, v=1., pan=0., rum=0., eko=0., under=False):
        i = int(t * SR); x = x[:max(0, s.n - i)]
        if i < 0 or not len(x): return
        st = np.stack([x * math.cos((pan + 1) * math.pi / 4), x * math.sin((pan + 1) * math.pi / 4)], 1) * v * 1.414; (s.under if under else s.torr)[i:i + len(x)] += st
        if rum: s.rum[i:i + len(x)] += st * rum
        if eko: s.eko[i:i + len(x)] += st * eko
    def klar(s, slag, l):
        e = np.zeros_like(s.eko); d = int(slag * .75 * SR); k = s.eko
        for i in range(4): k = np.roll(k, d, 0)[:, ::-1] * .48; k[:d] = 0; e += k
        x = tid(1.9); ir = np.stack([filt(R.standard_normal(len(x)), 5200) * np.exp(-x * 3.4) for _ in (0, 1)], 1); ir[:int(.012 * SR)] = 0; ir /= np.sqrt((ir ** 2).sum(0)); re = np.stack([fftconvolve(s.rum[:, c] + e[:, c] * .4, ir[:, c])[:s.n] for c in (0, 1)], 1)
        m = s.torr + s.under * s.pump[:, None] + e + re * .8; m = np.stack([filt(m[:, c], 38, "high") for c in (0, 1)], 1); m = np.stack([m[:, c] - .38 * filt(m[:, c], 110) + .9 * filt(m[:, c], 900, "high", 1) + .35 * filt(m[:, c], 5000, "high", 1) for c in (0, 1)], 1); m = m[:int(l * SR)]; m /= np.percentile(np.abs(m), 99.93); m = np.tanh(m * .9) * .80; f = int(.35 * SR); m[-f:] *= np.linspace(1, 0, f)[:, None] ** 1.3; return m
def skriv(fil, ST, SLUT, TAKT):
    M = Mix(SLUT); s16 = TAKT / 16; sl = TAKT / 4; T = lambda n: n * s16 + (s16 * .14 if n % 2 else 0); KI, VI, H1, H2 = kick(), virvel(), hatt(.035), hatt(.16)
    # ackord per halvtakt (grundton, ackordtoner). e-dorisk, ljusnar i slutet
    Em, A, C, D, G, Hm, E, Cs = (40, (64, 67, 71, 74)), (45, (64, 67, 69, 73)), (36, (64, 67, 71, 76)), (38, (66, 69, 74, 78)), (43, (67, 71, 74, 78)), (47, (66, 69, 71, 74)), (40, (64, 68, 71, 78)), (37, (64, 68, 73, 76))
    AK = [Em, Em, A, A, Em, D, C, C, D, D, Em, Em, A, Em, Em, C, D, G, None, None, Em, C, Hm, D, G, C, E, Cs, E]
    def sek(n): t = n * s16 + 1e-6; return max(i for i, a in enumerate(ST) if a <= t)
    def trum(v, t, x, pan=0., rum=0.): M.lagg(x, t, v, pan, rum)
    for n in range(int(14.5 * 16)):
        s, t, h = sek(n), T(n), n % 16; ak = AK[n // 8]; r = n - round(ST[s] / s16); full = s in (0, 1, 2, 3, 4) or (s == 10 and r >= 12) or s == 9 and r >= 8
        if s == 10 and r > 26: full = False
        if full:   # breakbeat
            if h in ((0, 3, 6, 10) if s in (2, 3) else (0, 6, 10)): trum(.95, t, KI); i = int(t * SR); q = np.linspace(.45, 1, int(.16 * SR)); M.pump[i:i + len(q)] = np.minimum(M.pump[i:i + len(q)], q)
            if h in (4, 12): trum(.74, t, VI, 0, .22)
            if h in ((7, 9, 15) if s in (2, 3) else (15,)): trum(.20, t, VI, .1, .1)
            trum(.20 if n % 2 == 0 else .11, t, H1, .35); 
            if h in (2, 10): trum(.13, t, H2, .35)
            if n % 4 == 2: trum(.10, t, H1, -.5)
        if s == 5 and h in (0, 3, 6, 8, 11, 14): trum(.42, t, tom((82, 110, 98, 82, 123, 98)[(0, 3, 6, 8, 11, 14).index(h)]), (-.3, .3)[h % 2], .5)
        if s == 6:
            if r % 16 == 0: trum(.9, t, KI, 0, .2)
            if r % 16 == 8: trum(.6, t, VI, 0, .7)
            trum(.09, t, H1, .6 if n % 2 else -.6, .2)
        if s == 8: trum(.16, t, H1, .3) if n % 2 == 0 else None; (trum(.75, t, KI) if r % 4 == 0 else None); (trum(.10 + .022 * (r - 12), t, VI, 0, .2) if r >= 14 else None)
        if s == 10 and r < 12: trum(.10 + .05 * r, t, tom(70 + 6 * r), 0, .3)
        if ak is None: continue
        g, to = ak
        # basgång
        if full or s == 8:
            mon = {0: (0, .9), 3: (12, .5), 6: (7, .8), 8: (0, .8), 10: (10 if ak in (Em, A, Hm) else 7, .6), 11: (12, .5), 14: (7, .7)} if s != 8 else {k: ((0, 0, 12, 0, 3, 0, 12, 7)[k // 2], .8) for k in range(0, 16, 2)}
            if h in mon and not (s == 10 and r > 26): M.lagg(bas(g + mon[h][0], s16 * 1.5), t, .50 * mon[h][1], 0, .03)
        # marimba som driver melodin
        if s in (0, 1, 2, 3, 4) or (s == 10 and 12 <= r < 28):
            mel = (0, None, 2, 3, None, 1, 2, None, 3, None, 2, 0, None, 1, 3, 2) if s < 2 or s == 10 else (0, 2, 1, 3, 0, 2, 3, 1, 0, 3, 2, 1, 3, 2, 1, 0)
            k = mel[h]
            if k is not None: M.lagg(marimba(to[k] + (12 if (h in (3, 8, 14)) else 0)), t, .27 if s < 2 else .21, .32 * (-1) ** n, .22, .16, True)
        if s in (0, 1, 2, 3, 4) and h in (2, 5, 10, 13): M.lagg(stot(to[:3]), t, .13, -.35, .15, 0, True)
        if s in (2, 3) and n % 2 == 0: M.lagg(pluck(g + 12 + (0, 0, 7, 0, 12, 0, 7, 3)[(n // 2) % 8], .22, .985), t, .20, .5, .08, 0, True)
        # magiska delar: klockspel i sextondelar
        if s == 6 or s == 9 or s == 5: M.lagg(klocka(to[(n * 3) % 4] + (12 if n % 4 < 2 else 24), 1.1), t, {5: .05 + .003 * r, 6: .115, 9: .10}[s], .6 * math.sin(n * .8), .4, .35)
        if s == 8 and n % 2 == 0: M.lagg(marimba(to[(n // 2) % 4], 12), t, .20, -.3, .15, .1)
    # mattor och melodi
    for i, ak in enumerate(AK):
        if ak and sek(i * 8) in (0, 1, 2, 3, 5, 6, 9, 10): M.lagg(dyna([q - (0 if sek(i * 8) in (6, 9, 10) else 12) for q in ak[1]] + [ak[0] + 12], TAKT / 2 + .3, 1900 if sek(i * 8) in (6, 9, 10) else 1000), i * TAKT / 2, .20 if sek(i * 8) in (6, 9, 10) else .10, 0, .35, 0, True)
    for t0, noter in ((ST[6], ((0, 76, 3), (3, 78, 1), (4, 79, 3), (7, 83, 3), (10, 81, 2), (12, 86, 4), (16, 83, 3), (19, 81, 1), (20, 78, 4))), (ST[10] + 3 * sl, ((0, 80, 2), (2, 83, 1), (3, 85, 3), (6, 83, 2), (8, 88, 4), (12, 87, 1), (13, 85, 1), (14, 83, 2), (16, 88, 4))), (ST[1], ((8, 83, 1), (10, 81, 1), (12, 78, 1), (14, 79, 2), (18, 74, 1), (20, 76, 3)))):
        for a, m, l in noter: M.lagg(flojt(m, l * s16 + .06), t0 + a * s16, .17, .1, .4, .3)
    # komisk paus: tuba och pizzicato
    t0 = ST[7]
    for i, m in enumerate((40, 47, 39, 46)): M.lagg(tuba(m - 0), t0 + i * sl, .40, 0, .05)
    for i, m in enumerate((67, 71, 66, 70, 69, 75, 68, 74)): M.lagg(pluck(m, .25, .97), t0 + i * sl / 2 + (sl / 4 if i % 2 else 0), .34, .3 * (-1) ** i, .12)
    # ---- ljudeffekter mot bilden
    M.lagg(krasch(), 0, .26, 0, .2); M.lagg(duns(), 0, .5); M.lagg(glitter(12, .7), 0, .10, 0, .4, .2)
    for i in range(6): M.lagg(glid(1250, 1250, .05), 2 * sl * (1 - .72 ** i) / (1 - .72 ** 6) * 1.35 + .1, .13)
    la = 3 * sl; M.lagg(duns(), la, .75, 0, .2); [M.lagg(glid(1750, 1750, .09), la + i * .11, .17) for i in (0, 1)]
    for i in range(9): M.lagg(filt(R.standard_normal(2600), 1500) * np.exp(-np.arange(2600) / 420), ST[1] + .21 + i * math.pi / 7.5, .13, .25 * (-1) ** i, .15)
    M.lagg(krossa()[:int(.2 * SR)], ST[1] + 5 * sl, .30); M.lagg(svep(.35, 900, 5000, .9), ST[1] + 5 * sl - .3, .16)
    # flygmotorn med dopplereffekt
    a, b = ST[2] - .3, ST[4] + sl * 3.4; x = tid(b - a); tp = ST[3] + 2.25 * sl - a; dop = 1 + .16 * -np.tanh((x - tp) / .16); nara = np.exp(-((x - tp) / .34) ** 2); fa = np.cumsum(92 * dop * (1 + .05 * np.sin(x * 5))) / SR; mo = sum(np.sin(2 * np.pi * fa * k + k) / k ** .8 for k in range(1, 9)) * (.7 + .3 * np.sign(np.sin(2 * np.pi * fa * .5))); mo = filt(mo, 1500) * (.055 + .22 * nara) * np.clip(x / .5, 0, 1) * np.clip((b - a - x) / .9, 0, 1) * np.where((x > tp + .9) & (x < ST[4] - a - .1), .6, 1); M.lagg(mo, a, 1., 0, .15)
    M.lagg(svep(1.3, 300, 1500, .52), ST[3] + 2.25 * sl - .68, .55, 0, .25)
    for z0 in (92, 150): M.lagg(svep(.5, 350, 1100, .5), ST[2] + (z0 - 34) / 58 - .25, .30, 0, .2)
    for i, (d, v) in enumerate(((0, 1.), (.5, .5), (1.0, .3))): M.lagg(duns(), ST[4] + sl + d, .8 * v); M.lagg(svep(.6, 1600, 400, .08), ST[4] + sl + d, .26 * v)
    for i in range(8): M.lagg(svep(.55, 260, 900, .12), ST[5] + .1 + i * TAKT * .7 / 8, .30, .6 * math.sin(i * 1.3), .25)
    M.lagg(svep(1.0, 300, 3800, .95), ST[6] - .95, .34, 0, .2); M.lagg(krasch(2.4), ST[6], .34, 0, .4); M.lagg(duns(), ST[6], .8, 0, .2); M.lagg(glitter(26, 2.6), ST[6], .11, 0, .5, .3)
    M.lagg(glid(1150, 260, .36), t0 + 1.35 * sl, .22, 0, .1)
    for i in range(9): M.lagg(svep(.13, 1800, 2600, .4), t0 + 2 * sl + i * .13 + R.uniform(-.02, .02), .26, .2 * (-1) ** i)
    M.lagg(glid(300, 1100, .16), t0 + 2.15 * sl, .16); [M.lagg(glid(190 - 14 * i, 95, .15), t0 + (2.5 + .45 * i) * sl, .20) for i in range(3)]
    for i in range(34): M.lagg(glid(R.uniform(320, 620), R.uniform(800, 1500), .06), ST[8] + R.uniform(0, 6 * sl), .085, R.uniform(-.7, .7), .1)
    i, t = 0, ST[8]
    while t < ST[9] - .05: M.lagg(glid(2600 if i % 2 else 2100, 1500, .018), t, .17, .4); t += .24 * .94 ** i + .045; i += 1
    M.lagg(svep(1.5, 250, 4200, .97), ST[9] - 1.5, .34, 0, .2); M.lagg(krasch(), ST[9], .26, 0, .3)
    for i in range(19): M.lagg(marimba(76 + (0, 2, 4, 7, 9)[i % 5] + 12 * (i // 10), 16), ST[9] + .42 + i * .022, .13, R.uniform(-.6, .6), .2)
    h_ = ST[9] + 2 * sl; M.lagg(duns(), h_, .85, 0, .2); M.lagg(krasch(2.), h_, .3, 0, .4); M.lagg(glitter(18, .9), h_, .15, 0, .5, .3)
    for i in range(9): M.lagg(glid(1400 - 60 * i, 900 + 90 * i, .06), ST[10] + .1 + i * .165, .13, .4 * (-1) ** i)
    M.lagg(svep(1.5, 200, 3000, .98), ST[10] + 3 * sl - 1.5, .30); h_ = ST[10] + 3 * sl; M.lagg(krossa(), h_, .42, 0, .3); M.lagg(duns(), h_, 1., 0, .2); M.lagg(krasch(2.6), h_, .36, 0, .5); M.lagg(glitter(30, 2.0), h_, .15, 0, .5, .3)
    e_ = SLUT - sl * 1.2; M.lagg(duns(), e_, .7, 0, .2); [M.lagg(klocka(m, 2.), e_ + i * .045, .15, .2 * (i - 2), .5) for i, m in enumerate((76, 80, 83, 88, 90))]
    m = M.klar(sl, SLUT)
    with wave.open(fil, "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m * 32000).astype("<i2").tobytes())
