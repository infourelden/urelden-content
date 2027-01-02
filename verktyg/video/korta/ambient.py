"""Ambient ljud till de korta klippen (Toni 2027-01-02: behåll ljudet från den första videon, "det var inte ens någon riktig musik utan bara ett ambient ljud").
stil "original" är samma recept som i aret1997.py: fyra långa sinustoner per scen som andas, mjukt vinddrag i bytena, en dov duns på vändningen. STANDARD.
De andra är förslag i samma anda. Ingen takt, inga trummor, ingen melodi i någon av dem.   skriv(fil, F, stil)"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from klang import *
import wave
ACK = ((110, 164.8, 220, 261.6), (87.3, 130.8, 220, 261.6), (98, 146.8, 196, 246.9)); SIST = (110, 164.8, 220, 329.6)
STILAR = ("original", "skog", "skalar", "djup", "orgel", "eld")
def skriv(fil, F, stil="original"):
    n = int(F.sl * SR); t = np.arange(n) / SR; u = np.zeros((n, 2)); R = np.random.default_rng(1); gr = list(F.st) + [F.sl]; S = len(gr) - 1
    def lagg(s, vid, v=1., pan=0.):
        i = max(0, int(vid * SR)); s = np.asarray(s)[:max(0, n - i)]; u[i:i + len(s), 0] += s * v * (1 - pan); u[i:i + len(s), 1] += s * v * (1 + pan)
    def ton(f, l, d, a=.004): x = tid(l); return np.sin(PI2 * f * x) * np.exp(-x * d) * np.clip(x / a, 0, 1)
    def duns(): x = tid(.7); return np.sin(PI2 * (46 * x + 9 * (1 - np.exp(-x * 26)))) * np.exp(-x * 7) + .22 * filt(R.standard_normal(len(x)), 2400) * np.exp(-x * 55)
    def brus(l, mitt, bredd): m = int(l * SR); fr = np.fft.rfftfreq(m, 1 / SR); b = np.fft.irfft(np.fft.rfft(R.standard_normal(m)) * np.exp(-(np.log2(np.maximum(fr, 1) / mitt) / bredd) ** 2), m); return b / np.abs(b).max()
    def sus(l=1.3): b = brus(l, 260, .8); return b * np.sin(np.pi * np.linspace(0, 1, len(b))) ** 3
    def env(a, b, m=1.2): return np.clip((t - a) / m, 0, 1) ** 1.0 * np.clip((b - t) / m, 0, 1)
    def matta(v=.042, ok=1., ljus=.32, sv=.21, sk=.35, m=1.2):
        for j in range(S):
            a, b = gr[j] - (.4 if j else 0), gr[j + 1] + (.4 if j < S - 1 else 1.5); e = env(a, b, m) if j else np.clip((t + .5) / .9, 0, 1) * np.clip((b - t) / m, 0, 1)
            for i, f in enumerate(SIST if j == S - 1 else ACK[j % 3]):
                for d, k in ((-sk, 0), (sk, 1)): f_ = f * ok + d; u[:, k] += e * v / (1 + i * .25) * (np.sin(PI2 * f_ * t + i) + ljus * np.sin(2 * PI2 * f_ * t)) * (1 + .22 * np.sin(PI2 * sv * t + i))
    ren = 1.
    if stil == "original": matta()
    elif stil == "skog":      # nattskog: vind i trädtopparna, en mörk matta, droppar långt bort
        matta(.030, 1., .15); w = np.stack([brus(F.sl, 420, 1.1), brus(F.sl, 380, 1.1)], 1); u += w[:n] * (.085 * (1 + .6 * np.sin(PI2 * .13 * t + 1)) * (1 + .3 * np.sin(PI2 * .31 * t)))[:, None]
        for i in range(9): q = .7 + i * 1.55 + R.uniform(-.4, .4); f = R.choice((880, 987.8, 1174.7, 1318.5)); lagg(ton(f, .5, 11), q, .022, R.uniform(-.7, .7)); lagg(ton(f, .5, 11), q + .31, .009, R.uniform(-.7, .7))
    elif stil == "skalar":    # klangskålar som slås an mjukt och svävar
        for j in range(S):
            f = (110, 130.8, 98, 110, 130.8, 110)[j % 6]
            for k, (m_, v, d) in enumerate(((1, .17, .42), (2.76, .075, .62), (5.4, .022, 1.1), (1.5, .06, .5))):
                for df, pan in ((-.55, -.5), (.55, .5)): lagg(ton(f * m_ * 1.5 + df, 6., d, .05 if k else .09), gr[j] - .05, v, pan)
        matta(.018, .5, .5)
    elif stil == "djup":      # under vattnet: mörkt, långsamt, tonerna sväller
        matta(.040, .5, .7, .10, .22, 1.8); matta(.016, 1., .1, .17, .5, 1.8); w = brus(F.sl, 130, .7)[:n]; u += st2(w * .10 * (1 + .7 * np.sin(PI2 * .11 * t)))
        for i in range(7): q = 1.2 + i * 1.9; f = R.uniform(260, 420); x = tid(.16); lagg(np.sin(PI2 * (f * x + 900 * x * x)) * np.sin(np.pi * x / .16) ** 2, q, .022, R.uniform(-.6, .6))
    elif stil == "orgel":     # tramporgel och stråkar långt bort, inspelade
        L = Lat(60, int(F.sl) + 2); T = [(45, 52, 57, 60), (41, 48, 57, 60), (43, 50, 55, 59)]; sist = (45, 52, 57, 64)
        for j in range(S): a = gr[j]; c = sist if j == S - 1 else T[j % 3]; L.sf("o", (0, 20), [(max(0, a - .15), c, gr[j + 1] - a + .5, 52)], hum=0); L.sf("s", (0, 49), [(max(0, a - .3), c[1:], gr[j + 1] - a + .9, 48)], hum=0)
        y = sum(filt(x / (np.abs(x).max() + 1e-9), fc) * v for x, fc, v in ((L.st["o"], 1500, .17), (L.st["s"], 2200, .24))); y = y + L.rum(y, l=2.6, mork=2600) * .9; u += y[:n]; matta(.014, .5)
    elif stil == "eld":       # brasan: knaster, glöd och samma matta som originalet
        matta(.036); w = brus(F.sl, 180, 1.0)[:n]; u += st2(w * .07 * (1 + .5 * np.sin(PI2 * .4 * t) * np.sin(PI2 * .17 * t)))
        for i in range(95): q = R.uniform(0, F.sl - .1); l = R.uniform(.004, .022); x = tid(l); lagg(filt(R.standard_normal(len(x)), [900, 5200], "band") * np.exp(-x / l * 4), q, R.choice((.05, .09, .17), p=(.6, .3, .1)), R.uniform(-.7, .7))
    # effekterna är desamma i alla: dova och få
    f0 = 1.5 if stil in ("original", "eld", "orgel") else 1.
    lagg(duns(), 0, .30); lagg(duns(), F.SMALL[0] - .01, .62 * (.7 + .2 * f0))
    for a in gr[1:-1]: lagg(sus(), a - .6, .16)
    for i, q in enumerate(F.SMALL[1:]): any(abs(q - g) < .3 for g in gr) or lagg(ton((196, 261.6, 220, 293.7)[i % 4], 1.1, 4), q, .11, (-.3, .3)[i % 2])
    lagg(ton(392, 1.8, 2.2), gr[-2] + .3, .09); lagg(ton(587.3, 1.8, 2.2), gr[-2] + .62, .07)
    u *= np.clip((F.sl - t) / .5, .12, 1)[:, None]; u = np.tanh(u * 1.5) * .82; u = filt(u, 30, "high", 1); u *= min(.84 / np.abs(u).max(), 10 ** (-18 / 20) / u.std())
    with wave.open(fil, "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(u, -1, 1) * 32000).astype("<i2").tobytes())
