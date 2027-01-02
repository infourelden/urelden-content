"""Mjuk musik till de korta klippen (Toni 2027-01-02: groove-musiken var orytmisk, digital, hackig och kändes AI-gjord).
Felen som är borta: hålen före varje slag, 32-bitarskornet, sextondelarna på exakt rutnät, ett slag på varje klipp och åtta instrument samtidigt.
I stället: högst fem inspelade instrument, riktiga ackord som går någonstans, sväng, toner som får klinga ut, mjuk topp och rum.
skriv(fil, F, stil) med stil "varm" (elpiano, kontrabas, vispar), "gitarr" (nylongitarr, kontrabas, lätt bossa) eller "piano" (dämpat piano, cello)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from klang import *
import wave
# ackord i halvtoner över grundtonen: (bas, klangen i mittläget). Sista går alltid hem till första, så att klippet loopar
DUR = ((0, (4, 7, 11, 14)), (-3, (0, 4, 7, 11)), (5, (0, 4, 7, 9)), (-5, (0, 2, 5, 9)))
MOLL = ((0, (3, 7, 10, 14)), (-4, (0, 3, 7, 10)), (3, (-2, 2, 3, 7)), (-2, (2, 5, 7, 10)))
def svang(q, m=.16):
    """varannan åttondel kommer lite sent, det är det som får det att gunga"""
    return q + m * .5 if abs((q * 2) % 2 - 1) < .01 else q
def skriv(fil, F, stil="varm"):
    B = F.LANGD; L = Lat(120, B); R = random.Random(7); A = DUR if F.SKALA_DUR else MOLL; g = 48 + (F.TONART - 48) % 12; u = g if g < 55 else g - 12
    ack = lambda b: A[int(b // 4) % 4] if b < B - 1.01 else A[3]
    man = lambda v, d=6: v + R.gauss(0, d)
    basen = lambda b: (lambda t: t + 12 if t < 31 else t)(u - 12 + ack(b)[0]); klang = lambda b: tuple(u + 12 + ack(b)[0] * 0 + h for h in ack(b)[1])
    takter = range(0, B, 4)
    if stil == "varm":
        for b in takter:
            L.sf("ep", (0, 4), [(b + .02, klang(b), min(2.3, B - b), man(66)), (svang(b + 2.5), klang(b)[1:], 1.3, man(52))] if b + 2.5 < B else [(b + .02, klang(b), 1.2, 62)], hum=9)
            ba = basen(b); L.sf("kontrabas", (0, 32), [(b + q, ba + h, l, man(v)) for q, h, l, v in ((0, 0, 1.35, 92), (svang(1.5), 7, .45, 70), (2, 12 if ba < 38 else 0, 1.2, 82), (svang(3.5), 7, .45, 66)) if b + q < B - .3], hum=6)
            for q, v in ((0, 78), (svang(2.5), 58)): b + q < B and L.tru("kick", b + q, 32, 36, v, ms=4)
            for q in (1, 3): b + q < B and L.tru("visp", b + q, 40, 38, 74, ms=13, pan=-.1)
            for q in range(8): x = b + svang(q * .5); x < B and L.tru("hatt", x, 40, 42, man((62, 36, 54, 40, 60, 34, 56, 44)[q], 4), pan=.25, ms=R.gauss(3, 4))
            for q in (.5, 2.5): b + q < B and L.tru("svep", b + q, 40, 40, 44, pan=-.2, ms=8)
        M = ((4, 14, 1.4), (5.5, 11, .5), (6, 9, 1.6), (10, 11, .9), (11, 14, .9), (12, 16, 2.2), (18, 14, 1.4), (19.5, 11, .5), (20, 7, 2.2), (24, 9, .9), (25, 11, .9), (26, 14, 2.4)) if F.SKALA_DUR else ((4, 14, 1.4), (5.5, 12, .5), (6, 10, 1.6), (10, 7, .9), (11, 10, .9), (12, 15, 2.2), (18, 14, 1.4), (19.5, 12, .5), (20, 7, 2.2), (24, 10, .9), (25, 12, .9), (26, 14, 2.4))
        L.sf("vib", (0, 11), [(svang(a), u + (24 if h < 12 else 12) + h, l, man(70)) for a, h, l in M if a < B], hum=8)
        niva = dict(ep=(.125, .30), kontrabas=(.100, .06), kick=(.070, .05), visp=(.060, .28), hatt=(.030, .20), svep=(.028, .3), vib=(.074, .55))
    elif stil == "gitarr":
        for b in takter:
            k = klang(b); mo = ((0, (0, 1, 2), 62), (.75, (1, 2, 3), 54), (1.5, (1, 2, 3), 60), (2.25, (0, 1, 2), 50), (3, (1, 2, 3), 58))
            L.sf("nylon", (0, 24), [(b + q + j * .014, k[i] , .9, man(v, 4)) for q, tt, v in mo for j, i in enumerate(tt) if b + q < B - .2], hum=6)
            ba = basen(b); L.sf("kontrabas", (0, 32), [(b + q, ba + h, l, man(v)) for q, h, l, v in ((0, 0, 1.3, 90), (1.5, 7, .45, 66), (2, 7, 1.3, 80), (3.5, 0, .45, 64)) if b + q < B - .3], hum=6)
            for q in (0, 2): b + q < B and L.tru("kick", b + q, 32, 36, 62, ms=5)
            for q in (0, .75, 1.5, 2.5, 3.25): b + q < B and L.tru("kant", b + q, 40, 37, man(52, 4), pan=-.3, ms=6)
            [L.skak("skak", b + q * .5, (.62, .34, .5, .38)[q % 4], .35, l=.11, f=(3200, 7800)) for q in range(8) if b + q * .5 < B]
        M = ((4, 14, 1.9), (6, 11, 1.8), (9.5, 9, .45), (10, 11, 1.8), (12, 14, 2.6), (17.5, 9, .45), (18, 11, 1.8), (20, 7, 2.4), (25.5, 9, .45), (26, 11, 2.4)) if F.SKALA_DUR else ((4, 14, 1.9), (6, 10, 1.8), (9.5, 7, .45), (10, 10, 1.8), (12, 15, 2.6), (17.5, 10, .45), (18, 12, 1.8), (20, 7, 2.4), (25.5, 10, .45), (26, 14, 2.4))
        L.sjung("flojt", (0, 73), [(a, u + 12 + h, l, 62) for a, h, l in M if a < B], vib=.10, scoop=.25)
        niva = dict(nylon=(.135, .26), kontrabas=(.095, .06), kick=(.048, .05), kant=(.026, .25), skak=(.018, .15), flojt=(.060, .60))
    else:
        for b in takter:
            k = klang(b); mon = (0, 2, 1, 3, 2, 1, 3, 2)
            L.sf("piano", (0, 0), [(b + q * .5, k[mon[q]], 1.6, man((58, 42, 50, 46, 54, 42, 50, 44)[q], 4)) for q in range(8) if b + q * .5 < B], hum=10)
            L.sf("piano", (0, 0), [(b, basen(b) + 12, min(3.9, B - b), 52)], hum=4); L.sf("cello", (0, 48), [(max(0, b - .06), (basen(b) + 12, k[1]), min(4.25, B - b + .1), 56)], hum=0)
            b >= 4 and [b + q < B and L.tru("kick", b + q, 32, 36, v, ms=5) for q, v in ((0, 66), (2, 50))]
        M = ((4, 14, 1.9), (6, 11, 1.9), (10, 9, 1.9), (12, 14, 2.9), (18, 11, 1.9), (20, 16, 2.9), (24, 14, 1.9), (26, 11, 2.4)) if F.SKALA_DUR else ((4, 14, 1.9), (6, 10, 1.9), (10, 7, 1.9), (12, 15, 2.9), (18, 12, 1.9), (20, 14, 2.9), (24, 10, 1.9), (26, 7, 2.4))
        L.sf("topp", (0, 0), [(a, u + 24 + h, l, man(58)) for a, h, l in M if a < B], hum=9)
        niva = dict(piano=(.105, .40), topp=(.060, .60), cello=(.050, .50), kick=(.075, .10))
    akt = lambda x: float(np.sqrt((x[np.abs(x).max(1) > .02 * np.abs(x).max()] ** 2).mean() + 1e-12)); m = np.zeros((L.n, 2)); rm = m.copy()
    for k, x in L.st.items():
        v, ru = niva[k]; x = filt(x, 35 if k in ("kontrabas", "kick") else 120, "high"); x = filt(x, {"hatt": 7500, "skak": 7000, "piano": 5200, "topp": 6000, "ep": 7000}.get(k, 9000), "low", 1); x = x / akt(x) * v; m += x; rm += x * ru
    m = m + L.rum(rm, l=2.1, mork=3600, fd=.024) * .62
    # ljudeffekter: bara ett dovt, runt anslag på själva vändningarna, aldrig sus eller smällar
    dov = lambda l=.5, f=62: np.sin(PI2 * (f * tid(l) + 1.6 * (1 - np.exp(-tid(l) * 26)))) * np.exp(-tid(l) * 8.5) * np.clip(tid(l) / .004, 0, 1)
    for q in [F.SMALL[0]] + list(F.st[1:]): i = int(q * SR); x = st2(dov())[:len(m) - i]; m[i:i + len(x)] += x * .11
    n = int(F.sl * SR); y = m[:n].copy(); sv = m[n:n + int(2.4 * SR)]; y[:len(sv)] += sv * .8; f = int(.02 * SR); y[:f] *= np.linspace(.2, 1, f)[:, None]; y[-f:] *= np.linspace(1, .2, f)[:, None]      # utklingningen läggs i början, då hörs inte skarven
    y = kompa(y, -18, 1.6, .025, .25); y = np.tanh(y / np.percentile(np.abs(y), 99.8) * .8) / np.tanh(.95) * .7; y *= min(.82 / np.abs(y).max(), 10 ** (-17 / 20) / y.std())
    with wave.open(fil, "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -1, 1) * 32000).astype("<i2").tobytes())
