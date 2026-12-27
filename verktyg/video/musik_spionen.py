"""Egen instrumental musik och ljudeffekter till spionen.py. Komponerad här, spelad med riktiga instrumentsamplingar (MuseScore General och FluidR3).
Arbetssätt: trummorna först, sedan basgång och ackord, sedan melodin. Ett eget tema på fyra slag går igen i varje scen i ny skepnad.
Kräver: apt-get install fluidsynth musescore-general-soundfont-lossless fluid-soundfont-gm, pip install mido scipy"""
import numpy as np, wave, math, subprocess, tempfile, os, random
import mido
from scipy.signal import butter, sosfilt, fftconvolve
SR = 44100; R = np.random.default_rng(5); RR = random.Random(3); BPM = 120; SLAG = 60 / BPM; TPB = 480
SF_A, SF_B = "/usr/share/sounds/sf2/MuseScore_General_Full.sf2", "/usr/share/sounds/sf2/FluidR3_GM.sf2"
def tid(l): return np.arange(int(l * SR)) / SR
def filt(x, f, typ="low", o=2): return sosfilt(butter(o, f, typ, fs=SR, output="sos"), x, axis=0)
def lasw(f):
    with wave.open(f) as w: return np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, w.getnchannels()).astype(float) / 32768
def under(ev, L, prog=None):
    """en rund underbas som följer basstämman, som i dub: sinus med lite värme, mjuk början"""
    ut = np.zeros(int(L * SR)); pa_ = {}
    for a, _, e in sorted((q for q in ev if q[2].type in ("note_on", "note_off")), key=lambda q: (q[0], q[1])):
        if e.type == "note_on": pa_[(e.channel, e.note)] = (a, e.velocity)
        elif (e.channel, e.note) in pa_:
            b, v = pa_.pop((e.channel, e.note)); l = max(.16, (a - b) * SLAG * 1.15); x = tid(l + .08); no = e.note
            while no > 45: no -= 12
            f = 440 * 2 ** ((no - 69) / 12) * (1 + .5 * np.exp(-x * 70)); p = 2 * np.pi * np.cumsum(f) / SR; k = np.tanh(1.5 * np.sin(p) + .25 * np.sin(2 * p)) * np.clip(x / .006, 0, 1) * np.clip((l + .08 - x) / .08, 0, 1) * (.62 + .38 * np.exp(-x * 5)) * v / 110; i = int(b * SLAG * SR); k = k[:max(0, len(ut) - i)]; ut[i:i + len(k)] += k
    return filt(ut, 260)
def kick(ev, L):
    """torr, tung kropp under varje bastrumma och ett kort papprigt klapp i virveln"""
    ut = np.zeros(int(L * SR)); x = tid(.26); k = np.sin(2 * np.pi * (52 * x + 4.2 * (1 - np.exp(-x * 34)))) * np.exp(-x * 13); y = tid(.16); v_ = filt(RB.standard_normal(len(y)), [700, 3400], "band") * np.exp(-y * 30) + .7 * np.sin(2 * np.pi * (188 * y + 1.2 * (1 - np.exp(-y * 60)))) * np.exp(-y * 26)
    for a, _, e in ev:
        if e.type == "note_on" and e.note in (36, 38) and e.velocity > 60: w = k if e.note == 36 else v_ * .55; i = int(a * SLAG * SR); w = w[:max(0, len(ut) - i)]; ut[i:i + len(w)] += w * (e.velocity / 110) ** 1.5
    return ut
RB = np.random.default_rng(8)
class Spar:
    """en grupp instrument som spelas in för sig och mixas för sig"""
    def __init__(s, sf=SF_A): s.ev, s.prog, s.sf = [], {}, sf
    def kan(s, prog):
        if prog == "trum": return 9
        if prog not in s.prog: s.prog[prog] = [c for c in range(16) if c != 9][len(s.prog)]
        return s.prog[prog]
    def n(s, prog, slag, ton, langd, vel, hum=.004):
        c = s.kan(prog); a = max(0, slag + RR.gauss(0, hum) / SLAG); v = int(max(1, min(127, vel + RR.gauss(0, 3))))
        for t in (ton if isinstance(ton, (list, tuple)) else [ton]): s.ev += [(a, 2, mido.Message("note_on", channel=c, note=int(t), velocity=v)), (a + langd, 1, mido.Message("note_off", channel=c, note=int(t)))]
    def cc(s, prog, slag, nr, v): s.ev.append((slag, 0, mido.Message("control_change", channel=s.kan(prog), control=nr, value=int(max(0, min(127, v))))))
    def kurva(s, prog, a, b, v0, v1, nr=11, steg=.125):
        for x in np.arange(a, b + 1e-6, steg): s.cc(prog, x, nr, v0 + (v1 - v0) * (x - a) / max(1e-6, b - a))
    def boj(s, prog, slag, halvtoner): s.ev.append((slag, 0, mido.Message("pitchwheel", channel=s.kan(prog), pitch=int(max(-8191, min(8191, halvtoner / 2 * 8191))))))
    def sjung(s, prog, noter, vel=90, vib=.22, glid=.6, legato=1.02):
        """melodi med anblåsning, glidning in i tonen, vibrato som växer och dynamik i varje ton. noter = [(slag, ton, längd)]"""
        for a, t, l in noter:
            s.n(prog, a, t, l * legato, vel, .002); s.boj(prog, a - .001, -glid if l > .4 else 0)
            for x in np.arange(.03, .16, .03): s.boj(prog, a + x, (-glid if l > .4 else 0) * (1 - x / .16))
            for x in np.arange(.16, l, .04): s.boj(prog, a + x, vib * min(1, (x - .16) / .6) * math.sin(x * SLAG * 2 * math.pi * 5.6))
            s.boj(prog, a + l - .005, 0); s.kurva(prog, a, a + l * .45, 82, 122, steg=.06); s.kurva(prog, a + l * .5, a + l, 122, 92, steg=.06)
    def spela(s, langd):
        d = tempfile.mkdtemp(); m = mido.MidiFile(ticks_per_beat=TPB); tr = mido.MidiTrack(); m.tracks.append(tr); tr.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(BPM)))
        for p, c in s.prog.items(): tr.append(mido.Message("program_change", channel=c, program=p))
        nu = 0
        for a, _, e in sorted(s.ev, key=lambda q: (q[0], q[1])): t = int(round(max(0, a) * TPB)); tr.append(e.copy(time=t - nu)); nu = t
        tr.append(mido.MetaMessage("end_of_track", time=TPB * 6)); m.save(f"{d}/a.mid"); subprocess.run(["fluidsynth", "-ni", "-q", "-g", "0.7", "-R", "0", "-C", "0", "-r", str(SR), "-F", f"{d}/a.wav", s.sf, f"{d}/a.mid"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        x = lasw(f"{d}/a.wav"); n = int(langd * SR); x = x[:n]; return np.concatenate([x, np.zeros((n - len(x), 2))])
# ---------- effekter (egna)
def svep(l, f0, f1, topp=.7, bredd=.7):
    n = int(l * SR); b = R.standard_normal(n + 4096); ut = np.zeros(n + 4096); B = 2048; w = np.hanning(B); fr = np.fft.rfftfreq(B, 1 / SR)
    for i in range(0, n + 1024, B // 4): k = min(1, i / n); fc = f0 * (f1 / f0) ** k; ut[i:i + B] += np.fft.irfft(np.fft.rfft(b[i:i + B] * w) * np.exp(-(np.log2(np.maximum(fr, 1) / fc) / bredd) ** 2), B) * w
    ut = ut[:n]; x = np.linspace(0, 1, n); return ut / (np.abs(ut).max() + 1e-9) * np.where(x < topp, (x / topp) ** 2, ((1 - x) / (1 - topp)) ** 1.5)
def glid(f0, f1, l, vib=0): x = tid(l); f = f0 * (f1 / f0) ** (x / l) * (1 + vib * np.sin(2 * np.pi * 17 * x)); p = 2 * np.pi * np.cumsum(f) / SR; return (np.sin(p) + .25 * np.sin(2 * p) + .1 * np.sin(3 * p)) * np.clip(x / .01, 0, 1) * np.clip((l - x) / .05, 0, 1)
def duns(l=1.2): x = tid(l); return np.sin(2 * np.pi * (40 * x + 7 * (1 - np.exp(-x * 22)))) * np.exp(-x * 4.5) + .30 * filt(R.standard_normal(len(x)), 1400) * np.exp(-x * 16)
def kristall(m, l=1.1):
    """glasklar klang: otonala övertoner som i ett kristallglas, med ett kort anslag"""
    x = tid(l); f = 440 * 2 ** ((m - 69) / 12); return sum(a * np.sin(2 * np.pi * f * k * x + i) * np.exp(-x * d) for i, (k, a, d) in enumerate(((1, 1, 4.2), (2.0, .30, 7), (2.76, .26, 9), (5.40, .10, 16), (1.004, .5, 3.6)))) * np.clip(x / .0015, 0, 1) + .05 * filt(R.standard_normal(len(x)), 3000, "high", 1) * np.exp(-x * 140)
def plock(m): m = m - 7; a, b = kristall(m, .5), kristall(m + 7, 1.2); s = np.zeros(int(1.4 * SR)); s[:len(a)] += a * .7; i = int(.055 * SR); s[i:i + len(b)] += b; c = kristall(m + 12, 1.); i = int(.11 * SR); s[i:i + len(c)] += c * .6; return s
def eldpuff(): x = tid(.75); return svep(.75, 260, 1300, .10, .9) + .35 * filt(R.standard_normal(len(x)) * (R.random(len(x)) > .994), [900, 7000], "band") * np.exp(-x * 3) * 6
def krossa(): s = np.zeros(int(1.8 * SR)); [s.__setitem__(slice(a, a + len(k)), s[a:a + len(k)] + k * v) for a, m, v in zip((R.exponential(.16, 34) * SR).astype(int).clip(0, int(.65 * SR)), R.integers(84, 112, 34), R.uniform(.10, .34, 34)) for k in [kristall(m, 1.0)]]; b = tid(.35); s[:len(b)] += .8 * filt(R.standard_normal(len(b)), [900, 5000], "band") * np.exp(-b * 16); return s
def klivljud(): x = tid(.09); return filt(R.standard_normal(len(x)), [140, 1100], "band") * np.exp(-x * 55) + .5 * np.sin(2 * np.pi * (95 * x + 1.5 * (1 - np.exp(-x * 60)))) * np.exp(-x * 45)
class Mix:
    def __init__(s, l): s.n = int(l * SR); s.b = {k: np.zeros((s.n, 2)) for k in ("torr", "rum", "eko")}
    def lagg(s, x, t, v=1., pan=0., rum=0., eko=0.):
        i = int(t * SR); x = np.asarray(x)
        if i < 0: x = x[-i:]; i = 0
        x = x[:max(0, s.n - i)]
        if not len(x): return
        st = x * v if x.ndim == 2 else np.stack([x * math.cos((pan + 1) * math.pi / 4), x * math.sin((pan + 1) * math.pi / 4)], 1) * v * 1.414
        for k, g in (("torr", 1), ("rum", rum), ("eko", eko)):
            if g: s.b[k][i:i + len(x)] += st * g
    def klar(s, l):
        e = np.zeros_like(s.b["eko"]); d = int(SLAG * .75 * SR); k = filt(s.b["eko"], 5500)
        for i in range(5): k = np.roll(k, d, 0)[:, ::-1] * .46; k[:d] = 0; e += k
        x = tid(2.4); ir = np.stack([(filt(R.standard_normal(len(x)), 6500) * np.exp(-x * 2.9) + .5 * filt(R.standard_normal(len(x)), 2400) * np.exp(-x * 1.9)) for _ in (0, 1)], 1); ir[:int(.018 * SR)] = 0
        for q in (.021, .029, .041, .053): ir[int(q * SR), RR.randrange(2)] += 9
        ir /= np.sqrt((ir ** 2).sum(0)); re = np.stack([fftconvolve(s.b["rum"][:, c] + e[:, c] * .35, ir[:, c])[:s.n] for c in (0, 1)], 1); m = (s.b["torr"] + e + filt(re, 180, "high") * .75)[:int(l * SR)]; m = filt(m, 34, "high"); m = filt(m, 9000, "low", 1)
        # lim i mixen: långsam kompressor, sedan mjuk toppbegränsning
        nv = np.sqrt(np.maximum(filt((m ** 2).mean(1), 5), 1e-9)); r = np.median(nv[nv > 1e-4]); m = m * (np.maximum(nv / (r * 1.25), 1) ** -.28)[:, None]; m /= np.percentile(np.abs(m), 99.97); m = np.tanh(m * .85) / np.tanh(.85) * .74; f = int(.30 * SR); m[-f:] *= np.linspace(1, 0, f)[:, None] ** 1.2; return m
# ---------- temat: fyra slag, vårt eget. Två fraser, fråga och svar. (slag, steg i skalan, längd)
FRAGA = ((0, 9, .75), (.75, 14, .5), (1.25, 16, .25), (1.5, 17, 1.), (2.5, 16, .5), (3., 12, .5), (3.5, 14, .5)); SVAR = ((0, 17, .75), (.75, 19, .5), (1.25, 21, 1.25), (2.5, 24, .5), (3., 21, .5), (3.5, 19, .5))
def tema(fras, t0, grund=60, skala=1., dur=False): return [(t0 + a * skala, grund + (s + 1 if dur and s in (17, 24 + 5) else s), l * skala) for a, s, l in fras]
def skriv(fil, ST, SLUT, TAKT):
    S = [round(a / SLAG, 3) for a in ST]; tr, pe, ba, ke, kl_, st, bl = Spar(SF_A), Spar(SF_B), Spar(SF_A), Spar(SF_A), Spar(SF_A), Spar(SF_A), Spar(SF_A); D = "trum"
    # ===== TRUMMOR. Hi-haten berättar, virveln är hårt spänd, bastrumman ligger där man inte väntar sig den.
    def hh(a, b, monster, bas_=1.):
        n = int(round((b - a) * 4))
        for i in range(n):
            v = monster[i % len(monster)]
            if v: tr.n(D, a + i / 4, 46 if v < 0 else 42, .2 if v > 0 else .22, abs(v) * bas_)
            if v and v < 0: tr.n(D, a + i / 4 + .25, 44, .1, 60)
    HA = (96, 0, 58, 40, 88, 34, 64, 0, 96, 46, 58, 0, 84, 0, -88, 0); HB = (92, 52, 72, 0, 84, 0, 70, 58, 92, 0, 74, 50, -86, 0, 66, 60); HS = (70, 0, 46, 30, 0, 38, 62, 0, 74, 0, 0, 44, 0, 34, -64, 0)
    def grupp(a, b, slag, prog=D, sp=None):
        t = a
        while t < b - 1e-6:
            for x, n, v in slag:
                if t + x < b - 1e-6: (sp or tr).n(prog, t + x, n, .2, v)
            t += 4
    GA = ((0, 36, 112), (1.5, 36, 98), (2.75, 36, 104), (1, 38, 112), (3, 38, 116), (.75, 38, 30), (1.75, 38, 26), (2.25, 38, 36), (3.75, 38, 42), (3.5, 55, 74)); GC = ((0, 36, 116), (.75, 36, 96), (1.5, 36, 104), (2, 36, 108), (2.75, 36, 98), (3.5, 36, 104), (1, 38, 116), (3, 38, 120), (.5, 53, 82), (1.5, 53, 92), (2.5, 53, 82), (3.25, 53, 96), (1.75, 38, 40), (2.25, 38, 34), (3.75, 38, 52))
    tr.n(D, 0, 49, 2, 112); tr.n(D, 0, 57, 2, 86); hh(0, 5.5, HA); grupp(0, 5.5, GA); [tr.n(D, 5.5 + i * .125, (50, 48, 47, 43)[i], .2, 84 + i * 9) for i in range(4)]
    # smygande: kantslag, en ensam bastrumma på trean, haten viskar
    hh(6, 11, HS); [tr.n(D, 6 + q, n, .2, v) for q, n, v in ((0, 55, 60), (1, 37, 92), (2, 36, 112), (3, 37, 96), (3.75, 37, 48), (4, 36, 84), (4.5, 37, 60), (4.75, 37, 82))]; tr.n(D, 11, 81, 1.5, 100); [tr.n(D, 11.25 + i * .125, (50, 50, 48, 47, 45, 43)[i], .2, 70 + i * 10) for i in range(6)]
    # flykten
    tr.n(D, 12, 49, 2, 118); hh(12, 20, HB); grupp(12, 20, GC); [tr.n(D, q, 55, 1, 86) for q in (13.5, 15.25, 17.5)]; [tr.n(D, 17 + i * .25, (65, 65, 66, 48)[i], .2, 96) for i in range(4)]; tr.n(D, 18, 57, 2, 112); [tr.n(D, 19.5 + i * .125, (38, 38, 50, 48, 47, 43)[i], .2, 66 + i * 10) for i in range(6)]; tr.n(D, 20.25, 49, 2.5, 124); tr.n(D, 20.25, 36, .3, 124); hh(20.75, 22, HB, .9); [tr.n(D, q, n, .2, v) for q, n, v in ((21, 38, 112), (21.5, 36, 96), (21.75, 38, 70))]
    # landningen: slagen följer studsarna
    for q, v in ((23, 124), (24.01, 104), (25.02, 80)): tr.n(D, q, 36, .3, v); tr.n(D, q, 43, .3, v); tr.n(D, q, 49 if v > 110 else 55, 1.5, v - 6)
    hh(22, 23, HB); [tr.n(D, q, 37, .2, v) for q, v in ((25.25, 70), (25.5, 84), (25.75, 60))]
    # virveln: halvfart, stora pukor
    tr.n(D, 30, 49, 3, 122); tr.n(D, 30, 57, 3, 108); [tr.n(D, q, n, .3, v) for q, n, v in ((30, 36, 122), (31.5, 36, 104), (32, 38, 122), (32.75, 36, 92), (33.5, 36, 108), (34, 36, 116), (35, 38, 118), (31.75, 41, 94), (33, 43, 90), (33.25, 41, 100), (34.5, 45, 90), (34.75, 43, 98))]; hh(30, 35.5, (74, 40, 56, 40, 66, 44, -70, 0), 1.); [tr.n(D, 35.5 + i * .125, 38, .1, 60 + i * 16) for i in range(4)]
    # labbet: klockan tickar, virveln växer
    hh(40, 46, (84, 30, 42, 80, 34, 40, 82, 36), .8); grupp(40, 45, ((0, 36, 100), (.75, 36, 80), (1.5, 36, 92), (2.25, 36, 78), (3, 36, 94))); [tr.n(D, 43 + i * .25, 38, .1, 24 + i * 7.5) for i in range(12)]
    tr.n(D, 46, 57, 2, 104); hh(46, 48, HA); [tr.n(D, q, n, .2, v) for q, n, v in ((46, 36, 110), (47, 38, 106), (47.5, 36, 96), (47.75, 38, 88))]; tr.n(D, 48, 49, 2.5, 124); hh(48, 50, HB); [tr.n(D, q, n, .2, v) for q, n, v in ((48, 36, 122), (48.75, 36, 96), (49, 38, 114), (49.5, 36, 100), (49.75, 38, 60))]
    # slutet
    [tr.n(D, 50 + i * .25, (41, 41, 43, 41)[i % 4], .2, 46 + i * 6.5) for i in range(12)]; tr.n(D, 53, 49, 3, 127); tr.n(D, 53, 57, 3, 120); hh(53, 57, HA); grupp(53, 57, GA); [tr.n(D, q, 55, 1, 82) for q in (54.5, 55.25, 56.5)]; tr.n(D, 57, 49, 2, 96); tr.n(D, 57, 36, .3, 100)
    # ===== UDDA SLAGVERK
    BELL = ((0, 67, 78), (.75, 68, 66), (1.5, 67, 74), (2, 68, 60), (2.75, 67, 72), (3.5, 68, 70)); KON = ((0, 64, 88), (.5, 63, 60), (.75, 62, 78), (1.25, 63, 66), (1.5, 64, 84), (2, 62, 62), (2.25, 63, 82), (2.75, 64, 88), (3, 63, 58), (3.25, 62, 72), (3.5, 63, 90), (3.75, 63, 66))
    for a, b in ((0, 6), (12, 22), (53, 57)): grupp(a, b, BELL, sp=pe); grupp(a, b, KON, sp=pe); [pe.n(D, a + i * .25, 69, .1, (66, 34, 50, 34)[i % 4]) for i in range(int((b - a) * 4))]
    grupp(6, 11, ((.5, 76, 70), (1.5, 77, 64), (2.5, 76, 74), (3.25, 77, 58), (3.5, 74, 74)), sp=pe); grupp(26, 30, ((0, 64, 60), (1.5, 64, 48), (2.5, 63, 42), (.75, 81, 58), (2.75, 81, 50), (3.5, 63, 54)), sp=pe); [pe.n(D, 26 + i * .5, 70, .1, 30 + 5 * (i % 2)) for i in range(8)]; grupp(30, 36, KON, sp=pe); [pe.n(D, 30 + i * .5, 54, .1, 62 if i % 2 else 44) for i in range(12)]
    [pe.n(D, q, n, .3, v) for q, n, v in ((36, 56, 84), (36.5, 56, 60), (37, 56, 84), (37.75, 58, 112), (38.5, 78, 90), (38.75, 79, 96), (39.25, 78, 80), (39.5, 79, 98))]; [pe.n(D, 40 + i * .5, 76 if i % 2 == 0 else 77, .1, 72 + i * 2.6) for i in range(12)]; pe.n(D, 46, 81, 1, 90)
    # ===== BAS
    def riff(prog, t0, g, slag, vel=100): [ba.n(prog, t0 + a, g + s, l, vel * v, .002) for a, s, l, v in slag]
    R1 = ((0, 0, .70, 1.12), (1., 0, .22, .84), (1.25, 3, .22, .9), (1.75, 7, .55, 1.), (2.75, 10, .2, .9), (3., 7, .4, .94), (3.5, 5, .22, .86), (3.75, 3, .2, .84)); R2 = ((0, 0, .2, 1.12), (.25, 0, .15, .7), (.5, 12, .2, .92), (.75, 0, .2, .86), (1.25, 7, .2, .86), (1.5, 0, .3, 1.02), (1.75, 10, .2, .84)); R3 = ((0, 0, .70, 1.12), (1, 0, .22, .84), (1.25, 4, .22, .9), (1.75, 7, .55, 1.), (2.25, 9, .2, .84), (2.5, 12, .22, .95), (2.75, 7, .2, .82), (3.25, 5, .2, .85), (3.5, 4, .4, .9))
    riff(33, 0, 38, R1); riff(33, 4, 34, R1[:5])
    for i, g in enumerate((50, 49, 48, 47, 46, 45)): ba.n(35, 6 + i, g, .55 if i < 5 else .9, 104, .002); ba.boj(35, 6 + i - .01, -1.2); [ba.boj(35, 6 + i + x, -1.2 * (1 - x / .15)) for x in (.03, .06, .09, .12, .15)]; (ba.n(35, 6 + i + .75, g - 5 if i % 2 else g + 7, .2, 74) if i < 5 else None)
    for t, g in ((12, 34), (14, 36), (16, 38), (18, 39)): riff(36, t, g, R2)
    ba.n(36, 20, 41, .2, 108); ba.n(33, 20.25, 29, 1.2, 118); riff(36, 21.5, 41, R2[:2]); [ba.n(33, q, g, l, v) for q, g, l, v in ((22, 38, .5, 104), (22.5, 40, .4, 100), (23, 31, .7, 118), (24.01, 36, .6, 104), (25.02, 33, .7, 92))]
    ba.n(35, 26, 38, 1.9, 84); ba.n(35, 28, 34, 1.9, 84); [ba.n(38, q, g, l, v) for q, g, l, v in ((30, 39, 1.4, 112), (31.5, 39, .4, 96), (32, 41, 1.4, 112), (33.5, 41, .4, 98), (34, 43, .9, 112), (35, 33, .9, 116))]; [ba.n(38, 40 + i * .25, (38, 38, 50, 38, 38, 45, 38, 38)[i % 8] + (1 if 8 <= i < 16 else 0) - (5 if i >= 16 else 0), .16, 72 + i * 1.7) for i in range(24)]
    [ba.n(33, q, g, l, v) for q, g, l, v in ((46, 43, .7, 106), (47, 47, .4, 98), (47.5, 45, .4, 100))]; riff(36, 48, 38, R2); ba.n(38, 50, 33, 2.9, 90); riff(33, 53, 38, R3[:4], 108); riff(33, 55, 34, R3[:4], 108); ba.n(33, 57, 38, 1, 92)
    # ===== TANGENTER: orgeln hugger på baktakten, cembalon retas
    ORG = {"Dm": (65, 69, 72, 76), "Bb": (65, 69, 70, 74), "C": (64, 67, 72, 76), "Eb": (67, 70, 74, 79), "F": (65, 69, 72, 77), "G": (67, 71, 74, 79), "D": (66, 69, 74, 78), "A": (64, 69, 73, 79)}
    for t, a in [(.5, "Dm"), (1.25, "Dm"), (2.5, "Dm"), (3.25, "Dm")] + [(4.5, "Bb"), (5.25, "Bb")] + [(12.5, "Bb"), (13.25, "Bb"), (14.5, "C"), (15.25, "C"), (16.5, "Dm"), (17.25, "Dm"), (18.5, "Eb"), (19.25, "Eb")] + [(53.5, "D"), (54.25, "D"), (55.5, "Bb"), (56.5, "G")]: ke.n(16, t, ORG[a], .20, 100)
    for i in range(5): ke.n(17, 6.5 + i, [(65, 69, 74), (65, 69, 73), (64, 69, 72), (65, 68, 71), (65, 70, 74)][i], .12, 86); ke.n(7, 6.25 + i, (62, 65, 69, 74, 69)[i], .1, 60)
    for i in range(24): ke.n(6, 40 + i * .25, ([74, 69, 77, 74, 69, 81, 74, 77] if i < 8 else [75, 70, 79, 75, 70, 82, 75, 79] if i < 16 else [76, 73, 82, 76, 73, 85, 79, 82])[i % 8], .2, (100 if (i % 8) in (0, 3, 6) else 62) + i * .6)
    ke.kurva(18, 40, 46, 30, 118); [ke.n(18, a, c, l, 84) for a, c, l in ((40, (50, 57, 62, 65), 1.95), (42, (51, 58, 63, 67), 1.95), (44, (49, 57, 64, 70), 1.95))]; ke.kurva(18, 50, 53, 50, 124); ke.n(18, 50, (57, 58, 64, 69), 2.9, 88)
    for t, c in ((30, (63, 67, 70, 74)), (32, (65, 69, 72, 77)), (34, (67, 70, 74, 77)), (35, (64, 67, 69, 74))): ke.n(16, t, c, 1.9 if t < 34 else .9, 70)
    # ===== KLOCKSPEL OCH KLUBBOR: temat i speldosa och hackbräda, marimban väver i 3+3+2
    for a, t, l in tema(FRAGA, 0, 60): kl_.n(12, a, t + 12, l, 116, .001); kl_.n(11, a, t, l * 1.4, 104, .003)
    for a, t, l in tema(SVAR[:4], 4, 60)[:3]: kl_.n(12, a, t + 12, l, 116, .001); kl_.n(11, a, t, l * 1.4, 104, .003)
    def vav(a, b, prog, toner, vel, mon=(0, 2, 1, 3, 2, 0, 3, 1), ok=0): [kl_.n(prog, a + i * .25, toner[mon[i % len(mon)]] + ok, .3, vel * (1.18 if i % 8 in (0, 3, 6) else .72), .003) for i in range(int(round((b - a) * 4)))]
    vav(0, 4, 12, (62, 65, 69, 76), 84); vav(4, 6, 12, (62, 65, 70, 77), 74); [kl_.n(12, 6 + i * .5, (62, 74, 61, 73, 60, 72, 59, 71, 58, 70)[i], .2, 82 if i % 2 == 0 else 60) for i in range(10)]
    for a, b, c in ((12, 14, (62, 65, 70, 74)), (14, 16, (64, 67, 72, 76)), (16, 18, (62, 65, 69, 76)), (18, 20, (63, 67, 70, 77)), (20.5, 22, (65, 69, 72, 79))): vav(a, b, 12, c, 84, ok=12)
    vav(26, 28, 108, (62, 69, 72, 76), 84, (0, 1, 2, 3, 1, 2, 3, 2)); vav(28, 30, 108, (58, 65, 69, 74), 88, (0, 1, 2, 3, 1, 2, 3, 2)); vav(26, 30, 11, (74, 77, 81, 84), 34, (0, None, 2, 1, 3, 2, 0, 1) if False else (0, 2, 1, 3))
    for a, b, c in ((30, 32, (75, 79, 82, 86)), (32, 34, (77, 81, 84, 88)), (34, 35, (74, 79, 82, 86)), (35, 36, (76, 81, 85, 88))): vav(a, b, 11, c, 92, (0, 1, 2, 3, 2, 1, 3, 2), -12)
    [kl_.n(15, 46 + a, t, .4, 104) for a, t in ((0, 74), (.25, 79), (.5, 83), (.75, 79), (1, 86), (1.25, 83), (1.5, 79), (1.75, 81))]; [kl_.n(11, 48 + i * .125, t - 12, .5, 106 - i * 4) for i, t in enumerate((86, 90, 93, 98, 93, 90, 98, 102))]; kl_.n(14, 48, (62, 74), 3, 108); kl_.n(14, 53, (50, 62, 74), 4, 118)
    vav(53, 55, 12, (66, 69, 74, 81), 86, ok=12); vav(55, 56, 12, (65, 70, 74, 82), 86, ok=12); vav(56, 57, 12, (67, 71, 74, 83), 84, ok=12)
    for a, t, l in tema(FRAGA, 53, 60, 1, True): kl_.n(12, a, t + 12, l, 118, .001); kl_.n(11, a, t + 12, l * 1.3, 96, .002)
    [kl_.n(11, a, t - 12, 1.5, v, .001) for a, t, v in ((57., 86, 104), (57.25, 81, 84), (57.5, 78, 78), (57.75, 88, 92))]
    [kl_.n(46, -.0 + i * .045, 50 + s, 1, 60 + i * 4) for i, s in enumerate((0, 7, 12, 15, 19, 24, 26, 31, 36, 38, 43))]; [kl_.n(46, 52.4 + i * .055, 45 + s, 1.5, 56 + i * 6) for i, s in enumerate((0, 4, 7, 12, 16, 19, 24, 28, 31, 36, 40))]; [kl_.n(46, 29.3 + i * .064, 58 + s, 1.2, 54 + i * 5) for i, s in enumerate((0, 4, 7, 11, 12, 16, 19, 23, 24, 28, 31))]
    # ===== STRÅKAR OCH BLECK
    def matta(prog, a, b, c, v0, v1, vel=84): st.kurva(prog, a, b, v0, v1); st.n(prog, a, c, b - a, vel, .001)
    matta(49, 0, 4, (50, 57, 65, 72), 60, 104, 74); matta(49, 4, 6, (46, 58, 65, 74), 90, 112, 78); [st.n(45, 6 + i * .5, t, .2, 92 if i % 2 == 0 else 72) for i, t in enumerate((74, 69, 73, 69, 72, 69, 71, 65, 70, 65))]
    for a, t, l in tema(FRAGA, 12, 58) + tema(SVAR[:4], 16, 60)[:3]: st.n(48, a, (t, t + 12), l * 1.04, 112, .001)
    st.kurva(48, 12, 20, 92, 124); [st.n(60, a, c, l, 98) for a, c, l in ((12, (53, 58, 62), 1.9), (14, (55, 60, 64), 1.9), (16, (53, 57, 62), 1.9), (18, (55, 58, 63), 1.5))]; [st.n(48, 18.5 + i * .125, 67 + s, .14, 88 + i * 2) for i, s in enumerate((0, 2, 3, 5, 7, 8, 10, 12, 14, 15, 17, 19, 20, 22))]; st.n(48, 20.25, (53, 65, 72, 77, 81), 1.6, 122); st.n(60, 20.25, (53, 60, 65), 1.6, 116); st.n(61, 20.25, (65, 69, 72), .4, 110)
    for q, c, v in ((23, (55, 62, 67, 71), 118), (24.01, (52, 60, 64, 67), 100), (25.02, (57, 62, 64, 69), 82)): st.n(48, q, c, .35, v); st.n(47, q, c[0] - 12, .5, v)
    [st.n(48, 22 + i * .25, (86, 84, 81, 79)[i], .24, 96) for i in range(4)]; [st.n(45, 25.25 + i * .25, (69, 65, 62)[i], .2, 84) for i in range(3)]; matta(49, 26, 28, (50, 57, 64, 65), 40, 84, 66); matta(49, 28, 30, (46, 57, 62, 65), 80, 116, 72)
    st.kurva(48, 30, 36, 104, 126); [st.n(48, a, c, l, 114, .001) for a, c, l in ((30, (51, 58, 67, 74), 1.98), (32, (53, 60, 69, 77), 1.98), (34, (55, 62, 70, 77), .98), (35, (57, 64, 67, 74), .98))]
    for a, t, l in ((30, 81, 1.5), (31.5, 82, .5), (32, 84, 1.25), (33.25, 86, .75), (34, 89, 1.), (35, 88, .5), (35.5, 85, .5)): st.n(48, a, t, l * 1.05, 118, .001); st.n(60, a, t - 12, l * 1.05, 104, .001)
    st.kurva(44, 40, 46, 30, 124); [st.n(44, a, c, 1.95, 92) for a, c in ((40, (74, 77)), (42, (75, 79)), (44, (76, 82)))]; [st.n(60, 46 + a, t, l, 112) for a, t, l in ((0, 62, .5), (.5, 67, .5), (1, 71, .75), (1.75, 69, .25))]; st.n(48, 48, (50, 62, 69, 74, 78), 1.9, 122); st.n(60, 48, (57, 62, 66), 1.9, 116); st.n(56, 48, (74, 78), .5, 104)
    st.kurva(44, 50, 53, 40, 127); st.n(44, 50, (69, 70, 76, 82), 2.95, 104); st.kurva(47, 50, 53, 40, 124); [st.n(47, 50 + i * .125, 45, .14, 60 + i * 2.4) for i in range(24)]
    st.kurva(48, 53, 57, 126, 108); [st.n(48, a, c, l, 118, .001) for a, c, l in ((53, (50, 57, 62, 66), 1.98), (55, (46, 58, 62, 65), .98), (56, (43, 59, 62, 67), .98))]
    for a, t, l in tema(FRAGA, 53, 60, 1, True): st.n(48, a, (t, t + 12), l * 1.05, 122, .001)
    st.n(60, 53, (54, 57, 62), 1.9, 114); st.n(60, 55, (53, 58, 62), .95, 108); st.n(60, 56, (55, 59, 62), .95, 106); st.n(49, 57, (50, 57, 64, 66, 74), 1.6, 84); st.kurva(49, 57, 58, 110, 50)
    # ===== BLÅS: panflöjten sjunger vid elden, fagotten smyger
    bl.sjung(70, [(7, 50, .4), (7.5, 53, .4), (8, 57, .75), (9.25, 56, .4), (9.75, 53, .25), (10, 50, .75)], 96, .12, .3); bl.sjung(75, [(26., 69, .9), (26.9, 72, .35), (27.25, 74, 1.25), (28.5, 77, .4), (28.9, 76, .35), (29.25, 74, .30), (29.55, 81, .45)], 112, .32, 1.1); bl.sjung(77, [(16.5, 81, .4), (16.9, 84, .3), (17.2, 86, .8)], 92, .3, .8)
    [bl.n(58, 36 + i * .5, (33, 45, 40, 45, 32, 44, 39, 43)[i], .22, 104) for i in range(4)]; [bl.n(71, 36 + i * .125, 76 + (0, 1, 0, 1, 2, 1, 2, 3, 4, 3, 4, 5, 6, 7)[i], .12, 84 + i * 2) for i in range(14)]; [bl.n(70, 38.25 + a, t, l, v) for a, t, l, v in ((0, 36, .18, 116), (.35, 34, .14, 100), (.6, 33, .5, 120), (1.3, 40, .12, 90))]; [bl.boj(70, 38.85 + x, -2 * x / .5) for x in (.1, .2, .3, .4, .5)]; bl.boj(70, 39.5, 0)
    bl.sjung(73, [(a, t + 12, l) for a, t, l in tema(FRAGA, 53, 60, 1, True)], 104, .22, .4); bl.sjung(73, [(55, 86, .5), (55.5, 89, .5), (56, 91, .5), (56.5, 86, .45)], 100, .22, .4); kl_.n(104, 30, (39, 51), 2, 100); [kl_.n(104, 30.5 + i * .5, t, .5, 96) for i, t in enumerate((63, 70, 69, 65, 72, 70, 67, 74, 70, 69))]
    # ===== MIX
    L_ = SLUT + 3; M = Mix(L_); X = {k: v.spela(L_) for k, v in dict(tr=tr, pe=pe, ba=ba, ke=ke, kl=kl_, st=st, bl=bl).items()}; rms = lambda x: np.sqrt((x[np.abs(x).max(1) > .002] ** 2).mean() + 1e-12)
    dr = X["tr"]; dr = dr + .5 * np.tanh(filt(dr, 90, "high") * 7) * rms(dr) * 1.2; b_ = X["ba"]; b_ = filt(b_, 42, "high") + .50 * filt(np.tanh(b_ / rms(b_) * 1.1), [160, 1300], "band") * rms(b_); ub = under(ba.ev, L_); kk = kick(tr.ev, L_); ub *= 1 - .55 * np.clip(filt(np.abs(kk), 14) * 5, 0, 1); ub = np.stack([ub, ub], 1); kk = np.stack([kk, kk], 1); dr = filt(dr, 7500, "low", 1); X["ke"], X["kl"], X["st"] = filt(X["ke"], 4200, "low", 1), filt(X["kl"], 5200, "low", 1), filt(X["st"], 3000, "low", 1)      # basen får övertoner så att den hörs i en mobil
    for x, niva, rum, eko, bredd in ((ub, .150, 0, 0, .0), (kk, .105, .02, 0, .0), (dr, .100, .07, 0, 1), (X["pe"], .042, .14, .08, 1.3), (b_, .085, .02, 0, .4), (X["ke"], .062, .16, .16, 1.1), (X["kl"], .088, .22, .24, 1.4), (X["st"], .056, .30, 0, 1.3), (X["bl"], .075, .34, .16, .8)): m_ = x.mean(1, keepdims=True); M.lagg((m_ + (x - m_) * bredd) / rms(x) * niva, 0, 1., 0, rum, eko)
    # ===== LJUDEFFEKTER MOT BILDEN
    s_ = SLAG; F = lambda x, t, v=1., p=0., r=.2, e=0.: M.lagg(x, t, v * .30, p, r, e)
    F(duns(), 0, .8); [F(glid(1150, 1250, .05), 2 * s_ * (1 - .72 ** i) / (1 - .72 ** 6) * 1.35 + .1, .22) for i in range(6)]; la = 3 * s_; F(duns(), la, 1.1); [F(kristall(100, .3), la + i * .09, .30) for i in (0, 1)]
    for i, q in enumerate((ST[1] + .08, ST[1] + .18, ST[1] + .28, ST[2] + .08, ST[2] + .08 + 1.5 * s_, ST[3] + .04, ST[4] + .04, ST[5] + .04, ST[7] + .04, ST[8] + .04, ST[9] + .04, ST[10] + .05, ST[10] + 4 * s_ + .07)): F(plock((86, 88, 91, 93, 86, 91, 88, 81, 74, 86, 93, 81, 90)[i]), q, .26, .3 * (-1) ** i, .4, .25)
    for i in range(5): F(klivljud(), ST[1] + i * s_, .8, .25 * (-1) ** i)
    F(krossa()[:int(.35 * SR)], ST[1] + 5 * s_, .55); F(svep(.35, 900, 5000, .9), ST[1] + 5 * s_ - .3, .4)
    a, b = ST[2] - .3, ST[4] + s_ * 3.4; x = tid(b - a); tp = ST[3] + 2.25 * s_ - a; dop = 1 + .17 * -np.tanh((x - tp) / .16); na = np.exp(-((x - tp) / .34) ** 2); fa = np.cumsum(88 * dop * (1 + .06 * np.sin(x * 5) + .015 * np.sin(x * 41))) / SR; mo = sum(np.sin(2 * np.pi * fa * k + k * k) / k ** .7 for k in range(1, 14)) * (.6 + .4 * np.sin(2 * np.pi * fa * .5) ** 3); mo = filt(np.tanh(mo * .8), [120, 2600], "band") * (.10 + .62 * na) * np.clip(x / .5, 0, 1) * np.clip((b - a - x) / .9, 0, 1); F(mo, a, 1., 0, .12); F(svep(1.3, 300, 1700, .52), ST[3] + 2.25 * s_ - .68, 1.5, 0, .3)
    for z0 in (92, 150): F(svep(.5, 380, 1300, .5), ST[2] + (z0 - 34) / 58 - .25, .9)
    for d, v in ((0, 1.), (.507, .55), (1.01, .3)): F(duns(), ST[4] + s_ + d, 1.0 * v); F(svep(.6, 1600, 400, .08), ST[4] + s_ + d, .7 * v)
    for i in range(8): F(eldpuff(), ST[5] + .1 + i * TAKT * .7 / 8, .62, .7 * math.sin(i * 1.3), .3)
    F(svep(1.1, 300, 4200, .95), ST[6] - 1.05, .8); F(duns(), ST[6], 1.2); x = tid(ST[7] - ST[6]); F(filt(R.standard_normal(len(x)), [500, 2600], "band") * (.5 + .5 * np.sin(2 * np.pi * (1.5 * x + .5 * x * x))) * np.clip(x / .3, 0, 1) * np.clip((x[-1] - x) / .3, 0, 1), ST[6], .30, 0, .5); [F(kristall(R.integers(84, 104), 1.), ST[6] + i * .12, .11, R.uniform(-.9, .9), .6, .3) for i in range(24)]
    t0 = ST[7]; [F(klivljud(), t0 + i * .126, .9, -.5 + i * .12) for i in range(7)]; F(glid(420, 1500, .30), t0 + 1.30 * s_, .35); F(glid(1500, 240, .30), t0 + 1.30 * s_ + .30, .35); [F(svep(.13, 1500, 2700, .4), t0 + 2 * s_ + i * .13 + R.uniform(-.02, .02), .8, .2 * (-1) ** i) for i in range(8)]; F(glid(260, 900, .20, .04), t0 + 1.75 * s_ + .25, .35); [F(kristall(m, .25), t0 + 1.75 * s_ + 1.02 + i * .10, .25) for i, m in enumerate((91, 91))]
    [F(glid(R.uniform(300, 560), R.uniform(800, 1500), .07), ST[8] + R.uniform(0, 6 * s_), .16, R.uniform(-.7, .7), .2) for _ in range(34)]; i, t = 0, ST[8]
    while t < ST[9] - .05: F(kristall(103 if i % 2 else 98, .06) + .3 * np.pad(klivljud(), (0, max(0, int(.06 * SR) - int(.09 * SR))))[:int(.06 * SR)], t, .42, .4, .1); t += .24 * .94 ** i + .045; i += 1
    F(svep(1.4, 250, 4600, .97), ST[9] - 1.4, .85); [F(kristall(76 + (0, 2, 4, 7, 9)[i % 5] + 12 * (i // 10), .5), ST[9] + .42 + i * .022, .15, R.uniform(-.6, .6), .3) for i in range(19)]; q = ST[9] + 2 * s_; F(duns(), q, 1.2); F(plock(86), q, .5, 0, .5, .3)
    [F(glid(1500 - 70 * i, 800 + 90 * i, .07, .03), ST[10] + .1 + i * .165, .24, .4 * (-1) ** i) for i in range(9)]; F(svep(1.5, 200, 3600, .98), ST[10] + 3 * s_ - 1.5, .85); q = ST[10] + 3 * s_; F(krossa(), q, 1.0, 0, .4); F(duns(1.6), q, 1.6, 0, .3); F(svep(1.4, 2600, 500, .04), q, .7, 0, .4); F(glid(500, 1700, .5, .05), q + .05, .20, -.4); F(glid(1700, 300, .7, .05), q + .55, .15, -.8); [F(kristall(m, 1.4), q + .5 + i * .14, .12, R.uniform(-.8, .8), .6, .3) for i, m in enumerate((86, 90, 93, 98, 102, 98, 93, 105, 98, 102))]
    m = M.klar(SLUT)
    with wave.open(fil, "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(m, -1, 1) * 32000).astype("<i2").tobytes())
