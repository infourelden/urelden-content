"""Ljudet till skuggspelet. Musiken: Ludwig van Beethoven, stråkkvartett op. 18 nr 1, andra satsen (Adagio affettuoso ed appassionato), komponerad 1799, fri att använda. Takt 1 till 9 för flygel.
Ljuden hör till bilden: steg på grus, dörren, klockan (pend i frukosten.py), porslinet när Edward skakar, hjärtat i mörkret."""
import os, subprocess, tempfile, random, math, warnings, wave; warnings.filterwarnings("ignore")
import numpy as np, mido, soundfile
from scipy.signal import butter, sosfilt, fftconvolve
import frukosten as F
SR = 44100; SF = "/usr/share/sounds/sf2/MuseScore_General_Full.sf2"; P2 = 2 * math.pi
filt = lambda x, f, typ="low", o=2: sosfilt(butter(o, f, typ, fs=SR, output="sos"), x, axis=0)
STYRKA = (.50, .66, .72, .80, .62, .92, .70, .72, .60)      # per takt
def flygel():
    from music21 import converter, corpus
    s = converter.parse(str([p for p in corpus.getComposer("beethoven") if str(p).endswith("opus18no1/movement2.mxl")][0])); E = []; R = random.Random(5); e = F.B / 4.5
    for i, p in enumerate(s.parts):
        oppna = {}
        for m in p.getElementsByClass("Measure")[:9]:
            k = m.number - 1
            for n in m.flatten().notes:
                o, l = float(n.offset), float(n.quarterLength)
                if l == 0 or (k == 8 and o > .6): continue
                for q in n.pitches:
                    t0 = (k * 4.5 + o) * e; t1 = t0 + l * e
                    if n.tie and n.tie.type in ("stop", "continue") and q.midi in oppna: oppna[q.midi][1] = t1; continue
                    if i: t1 = max(t1, (k * 4.5 + (math.floor(o / 1.5) + 1) * 1.5) * e - .03)      # pedalen håller ackordet
                    if k == 8: t1 = t0 + 2.6
                    v = (78 if i == 0 else 40 if i < 3 else 46) * STYRKA[k] * (1 + (.10 if i and o % 1.5 == 0 else 0)); E.append(x := [t0, t1, q.midi, v]); oppna[q.midi] = x
    m = mido.MidiFile(ticks_per_beat=1000); tr = mido.MidiTrack(); m.tracks.append(tr); tr.append(mido.MetaMessage("set_tempo", tempo=1000000)); tr.append(mido.Message("program_change", program=0)); Q = []; upptagen = {}
    for t0, t1, n, v in sorted(E):
        if n in upptagen and upptagen[n] > t0 - .01 and abs(upptagen[n + 1000] - t0) < .01: continue      # samma ton i två stämmor
        upptagen[n], upptagen[n + 1000] = t1, t0; a = max(0, t0 + R.gauss(0, .007) + (.012 if v > 40 and n > 66 else 0)); Q += [(a, 1, n, int(max(12, min(100, v + R.gauss(0, 2.2))))), (max(a + .05, t1), 0, n, 0)]
    nu = 0
    for a, pa, n, v in sorted(Q): T = int(a * 1000); tr.append(mido.Message("note_on" if pa else "note_off", note=n, velocity=v, time=T - nu)); nu = T
    d = tempfile.mkdtemp(); m.save(d + "/a.mid"); subprocess.run(["fluidsynth", "-ni", "-q", "-g", "0.7", "-R", "0", "-C", "0", "-r", str(SR), "-O", "float", "-F", d + "/a.wav", SF, d + "/a.mid"], check=True); x, _ = soundfile.read(d + "/a.wav"); return x
def skriv(fil):
    n = int(F.SLUT * SR); t = np.arange(n) / SR; G = np.random.default_rng(3); T = F.T
    def rum(x, l, mork, seed): R = np.random.default_rng(seed); k = int(l * SR); ir = np.stack([filt(R.standard_normal(k), mork) for _ in "ab"], 1) * np.exp(-np.arange(k) / SR * 6.2 / l)[:, None]; ir[:int(.012 * SR)] = 0; ir /= np.sqrt((ir ** 2).sum(0)); return np.stack([fftconvolve(x[:, i], ir[:, i]) for i in (0, 1)], 1)[:len(x)]
    p = flygel(); p = np.concatenate([p, np.zeros((max(0, n - len(p)), 2))])[:n]; p /= np.abs(p).max(); p = p + .34 * rum(p, 2.4, 3200, 1)
    dov = filt(p, 420, o=2) * 1.5; m = np.clip((t - T(4)) / .9, 0, 1) * (1 - np.clip((t - T(5)) / (F.B * .95), 0, 1) ** 1.6); p = p * (1 - m)[:, None] + dov * m[:, None]      # i mörkret hörs musiken som genom en vägg
    f = np.zeros((n, 2))
    def lagg(s, vid, v=1., pan=0.):
        i = int(vid * SR); s = np.asarray(s, float)[:max(0, n - i)]; i >= 0 and len(s) and f.__setitem__((slice(i, i + len(s)), 0), f[i:i + len(s), 0] + s * v * (1 - pan)); i >= 0 and len(s) and f.__setitem__((slice(i, i + len(s)), 1), f[i:i + len(s), 1] + s * v * (1 + pan))
    X = lambda l: np.arange(int(l * SR)) / SR
    def steg(): x = X(.22); b = filt(G.standard_normal(len(x)), [700, 4200], "band"); korn = (G.random(len(x)) < .012) * G.uniform(.3, 1, len(x)); korn = filt(korn, [900, 6000], "band") * 6; return (b * .30 + korn) * np.exp(-x * 24) * np.clip(x / .012, 0, 1) + .75 * np.sin(P2 * (66 * x - 60 * x * x)) * np.exp(-x * 34)
    def tick(j): x = X(.16); b = filt(G.standard_normal(len(x)), [1500, 5200], "band") * np.exp(-x * 420); f0 = 1040 if j % 2 else 860; return b * 1.1 + .34 * np.sin(P2 * f0 * x) * np.exp(-x * 70) + .22 * np.sin(P2 * f0 * 2.41 * x) * np.exp(-x * 110) + .35 * np.sin(P2 * 190 * x) * np.exp(-x * 55)
    def klirr(): x = X(.5); f0 = G.uniform(2100, 3300); return sum(a * np.sin(P2 * f0 * k * x + G.uniform(0, 6)) * np.exp(-x * d) for k, a, d in ((1, 1, 15), (1.53, .6, 20), (2.21, .4, 28), (2.9, .2, 40)))
    def hjarta(): x = X(.5); g = lambda f0, d: np.sin(P2 * (f0 * x + 2.2 * (1 - np.exp(-x * 30)))) * np.exp(-x * d); y = g(48, 15); z = np.zeros(len(x) + int(.24 * SR)); z[:len(x)] += y; z[int(.24 * SR):] += g(42, 17) * .7; return z
    vind = filt(G.standard_normal((n, 2)), [160, 700], "band"); f += vind * (.030 * (1 + .5 * np.sin(P2 * .17 * t)) * (1 - np.clip((t - T(2) + .9) / .8, 0, 1)))[:, None]; f += filt(G.standard_normal((n, 2)), 300) * (.010 * np.clip((t - T(2)) / 1, 0, 1))[:, None]
    fa = lambda q: (F.pappa_x(q) - F.FX0) / 306.; q0 = F.GA0 + .25
    for i in range(int(q0 * 200), int(F.GA1 * 200)):
        a, b = fa(i / 200), fa((i + 1) / 200)
        for d in (.20, .70):
            if math.floor(a - d) != math.floor(b - d): u = i / 200; lagg(steg(), u, .30 * (1 - .35 * kl((u - 6) / 2)), -.1)
    x = X(.5); lagg(np.sin(P2 * (88 * x - 30 * x * x)) * np.exp(-x * 13) + .12 * filt(G.standard_normal(len(x)), 900) * np.exp(-x * 30), F.GA1 + .30, .34, -.2); lagg(filt(G.standard_normal(2200), [1200, 4000], "band") * np.exp(-np.arange(2200) / 300), F.GA1 + .38, .18, -.2)
    for i in range(int((T(2) + .3) * 400), int(F.SLUT * 400)):
        a, b = F.pend(i / 400), F.pend((i + 1) / 400)
        if math.floor(a + .5) != math.floor(b + .5): u = i / 400; lagg(tick(math.floor(a + .5)), u, (.16 + .10 * kl((u - T(8) - .5) / 1) + .06 * (T(4) < u < T(6))) * kl((u - T(2)) / 1), -.35 * (1 - kl((u - T(4)) / 2) * (u < T(6))))
    u = T(3) + 1.0
    while u < T(4) + .2: lagg(klirr(), u, G.uniform(.006, .020), G.uniform(-.3, .3)); u += G.uniform(.10, .26)
    u = T(4) + .9
    while u < T(6) - .2: lagg(hjarta(), u, .50 * kl((u - T(4)) / 1.5), 0); u += .98
    f = f + .16 * rum(f, .8, 2600, 2); ljus = np.clip(t / .02, 0, 1) * np.clip((F.SLUT - t) / .6, 0, 1)
    def rms(x): return np.sqrt((x ** 2).mean())
    u = (p * .10 / rms(p) + f) * ljus[:, None]; u = filt(u, 28, "high", 2); u = np.tanh(u * 1.25) / 1.25; u *= .86 / np.abs(u).max()
    with wave.open(fil, "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((u * 32000).astype("<i2").tobytes())
kl = F.kl
