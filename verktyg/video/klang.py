"""Instrumenten till den nya musiken: riktiga samplingar genom en gammal konsols öron, en bas som plockas och glider, trummor slag för slag, talande trummor och dubeko.
Allt räknas i slag, tempot sätts i Lat(bpm)."""
import numpy as np, math, os, subprocess, tempfile, hashlib, random, mido, numba
from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve, resample_poly
SR = 44100; SF = "/usr/share/sounds/sf2/MuseScore_General_Full.sf2"
def tid(l): return np.arange(int(l * SR)) / SR
def filt(x, f, typ="low", o=2): return sosfilt(butter(o, f, typ, fs=SR, output="sos"), x, axis=0)
hz = lambda m: 440 * 2 ** ((np.asarray(m, float) - 69) / 12); rms = lambda x: float(np.sqrt((x ** 2).mean() + 1e-12)); st2 = lambda x: np.stack([x, x], 1) if x.ndim == 1 else x
def ton_(x, halv):
    """byt tonhöjd på ett anslag, som en sampler"""
    k = 2 ** (halv / 12); n = int(len(x) / k); i = np.arange(n) * k; a = i.astype(int).clip(0, len(x) - 2); f = (i - a)[:, None] if x.ndim > 1 else i - a; return x[a] * (1 - f) + x[a + 1] * f
def konsol(x, sr=26000, driv=1.3):
    """32-bitarskonsolens korn: lägre samplingsfrekvens, lite värme, mörk topp"""
    y = resample_poly(resample_poly(x, sr // 100, 441, axis=0), 441, sr // 100, axis=0)[:len(x)]; y = np.concatenate([y, np.zeros((len(x) - len(y),) + x.shape[1:])]); t = max(1e-6, np.abs(y).max()); return np.tanh(y / t * driv) / np.tanh(driv) * t
@numba.njit(cache=True, fastmath=True)
def _strang(f, exc, damp, lp):
    n = len(f); L = 4096; b = np.zeros(L); y = np.zeros(n); z = 0.0
    for i in range(n):
        d = 44100.0 / f[i] - 1 - (1 - lp[i]) / max(.05, lp[i]) * .9; d = max(2.0, min(L - 3.0, d)); p = i - d; k = int(math.floor(p)); q = p - k; v = (b[k % L] * (1 - q) + b[(k + 1) % L] * q) if k >= 0 else 0.0; z += lp[i] * (v - z); y[i] = exc[i] + damp[i] * z; b[i % L] = y[i]
    return y
def _fil(sl, ev, bpm, tail=2.5):
    """spelar en stämma med ljudfonten. ev = [(slag, ton, längd, styrka, böj)]"""
    bank, prog = sl; nyck = hashlib.md5(repr((sl, ev, bpm)).encode()).hexdigest(); f = f"/tmp/klang_{nyck}.npy"
    if os.path.exists(f): return np.load(f)
    d = tempfile.mkdtemp(); TPB = 960; m = mido.MidiFile(ticks_per_beat=TPB); tr = mido.MidiTrack(); m.tracks.append(tr); tr.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(bpm))); c = 9 if bank == 128 else 0
    if bank != 128: tr += [mido.Message("control_change", channel=c, control=0, value=bank), mido.Message("control_change", channel=c, control=32, value=0)]
    tr.append(mido.Message("program_change", channel=c, program=prog)); E = []
    for a, t, l, v, bo in ev:
        E += [(a, 2, mido.Message("note_on", channel=c, note=int(t), velocity=int(max(1, min(127, v))))), (a + l, 1, mido.Message("note_off", channel=c, note=int(t)))]
        if bo: E += [(a + x, 0, mido.Message("pitchwheel", channel=c, pitch=int(max(-8191, min(8191, h_ / 2 * 8191))))) for x, h_ in bo]
    nu = 0
    for a, _, e in sorted(E, key=lambda q: (q[0], q[1])): t = int(round(max(0, a) * TPB)); tr.append(e.copy(time=t - nu)); nu = t
    tr.append(mido.MetaMessage("end_of_track", time=int(TPB * tail * bpm / 60))); m.save(d + "/a.mid"); subprocess.run(["fluidsynth", "-ni", "-q", "-g", "0.6", "-R", "0", "-C", "0", "-r", str(SR), "-O", "float", "-F", d + "/a.wav", SF, d + "/a.mid"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    import soundfile; x, _ = soundfile.read(d + "/a.wav"); np.save(f, x); return x
class Lat:
    def __init__(s, bpm, slag): s.bpm, s.S = bpm, 60 / bpm; s.n = int((slag * s.S + 4) * SR); s.st, s.R = {}, random.Random(11); s.tr = {}; s.kickar = []
    def buss(s, namn): return s.st.setdefault(namn, np.zeros((s.n, 2)))
    def pa(s, namn, x, slag, v=1., pan=0., ms=0.):
        i = int((slag * s.S + ms / 1000) * SR); x = st2(np.asarray(x, float)); a = 0
        if i < 0: a, i = -i, 0
        x = x[a:a + s.n - i]; s.buss(namn)[i:i + len(x)] += x * v * np.array([math.cos((pan + 1) * math.pi / 4), math.sin((pan + 1) * math.pi / 4)]) * 1.414
    # ----- samplade stämmor
    def sf(s, namn, sl, noter, hum=5, sen=0., oct_=0):
        """noter = [(slag, ton eller toner, längd, styrka)], femte värdet = böjkurva"""
        ev = []
        for q in noter:
            a, t, l, v = q[:4]; bo = q[4] if len(q) > 4 else None
            for j, u in enumerate(t if isinstance(t, (list, tuple)) else [t]): ev.append((round(max(0, a + (s.R.gauss(0, hum) + sen) / 1000 / s.S), 4), u + 12 * oct_, round(l, 3), int(v + s.R.gauss(0, 4)), bo))
        x = _fil(sl, ev, s.bpm); x = x[:s.n]; s.buss(namn)[:len(x)] += x
    def sjung(s, namn, sl, noter, vib=.18, scoop=.8):
        """melodi som andas: glider in i långa toner, vibrato som växer"""
        ut_ = []
        for a, t, l, v in noter:
            bo = [(-.002, 0.)]
            if l > .55: bo = [(x, -scoop * (1 - x / .14) ** 2) for x in np.arange(0, .14, .02)] + [(x, vib * min(1, (x - .3) / .7) * math.sin(x * s.S * PI2 * 5.3)) for x in np.arange(.3, l, .03)] + [(l, 0.)]
            ut_.append((a, t, l, v, bo))
        s.sf(namn, sl, ut_, hum=3)
    # ----- trummor
    def ljud(s, kit, ton, v, halv=0., l=None):
        k = (kit, ton, v, halv, l)
        if k not in s.tr:
            x = _fil((128, kit), [(0, ton, 1., v, None)], 120, 3.); a = np.argmax(np.abs(x).max(1) > .003); x = x[max(0, a - 20):]; x = ton_(x, halv) if halv else x
            if l: n = int(l * SR); x = x[:n] * np.minimum(1, (n - np.arange(min(n, len(x)))) / (n * .5))[:, None]
            s.tr[k] = x
        return s.tr[k]
    def tru(s, namn, slag, kit, ton, v, halv=0., l=None, pan=0., ms=0.):
        vn = min((50, 80, 105, 125), key=lambda q: abs(q - v)); s.pa(namn, s.ljud(kit, ton, vn, halv, l), slag, (v / vn) ** 1.6 * s.R.uniform(.93, 1.05), pan, ms + s.R.gauss(0, 1.6))
    # ----- bas
    def bas(s, namn, noter, ljus=.50, sen=7.):
        """noter = [(slag, ton, längd, styrka, glid från)]. En sträng: ny ton tar över den gamla"""
        N = s.n; f, damp, lp, exc, amp, sub = np.full(N, 41.), np.full(N, .0), np.full(N, ljus), np.zeros(N), np.zeros(N), np.zeros(N); R = np.random.default_rng(4); noter = sorted(noter)
        for j, q in enumerate(noter):
            a, t, l, v = q[:4]; gl = q[4] if len(q) > 4 else None; i = int((a * s.S + (sen + s.R.gauss(0, 2)) / 1000) * SR); e = i + int(l * s.S * SR); nx = int(noter[j + 1][0] * s.S * SR) if j + 1 < len(noter) else N; e = min(e, max(i + 400, nx - 250), N); nn = min(nx + 300, N)
            ff = np.full(nn - i, float(hz(t)))
            if gl is not None: g_ = int(.055 * SR); w = np.clip(np.arange(nn - i) / g_, 0, 1); ff = hz(gl + (t - gl) * w * w * (3 - 2 * w))
            f[i:nn] = ff; damp[i:e] = .9965 if t < 40 else .994; damp[e:nn] = .90; lp[i:nn] = ljus * (.62 + .38 * v / 110); p = SR / hz(t); m = int(p * 1.0); b = R.uniform(-1, 1, m); b = np.convolve(b, np.ones(7) / 7, "same") + .8 * np.sign(np.sin(np.arange(m) / m * PI2)) * np.hanning(m); c = np.zeros(m + int(p * .13)); c[:m] += b; c[-m:] -= b * .85; c = c[:N - i]
            if gl is None or v > 70: exc[i:i + len(c)] += c * (v / 110) ** 1.5
            w_ = np.zeros(nn - i); w_[:e - i] = (v / 110) * (.70 + .30 * np.exp(-np.arange(e - i) / SR * 4)); amp[i:nn] = w_
        y = _strang(f, exc, damp, lp); amp = sosfiltfilt(butter(1, 45, fs=SR, output="sos"), amp); ph = np.cumsum(f) / SR; sub = np.sin(PI2 * ph) + .28 * np.sin(PI2 * 2 * ph + .4); y = filt(y - y.mean(), 38, "high"); y = y / (np.percentile(np.abs(y), 99.5) + 1e-9); y = .50 * np.tanh(y * 1.6) + .28 * filt(np.tanh(y * 5), [420, 2600], "band") + .62 * sub * amp; s.buss(namn)[:] += st2(y) * .5
    # ----- plockad sträng med samma fysik, för klara gitarrer med liv
    def strang(s, namn, noter, ljus=.86, damp=.9968, pan=0., strum=9):
        for a, t, l, v in noter:
            for j, u in enumerate(t if isinstance(t, (list, tuple)) else [t]):
                n = int((l * s.S + .25) * SR); R = np.random.default_rng(int(a * 97 + u)); f = np.full(n, float(hz(u))) * (1 + .0012 * np.exp(-np.arange(n) / SR * 20)); d = np.full(n, damp); k = int(l * s.S * SR); d[k:] = .93; p = int(SR / hz(u)); e = np.zeros(n); b = R.uniform(-1, 1, p); b = np.convolve(b, np.ones(3) / 3, "same"); e[:p] = b; c = int(p * .19); e[c:c + p] -= b * .9; y = _strang(f, e, d, np.full(n, ljus * (.75 + .25 * v / 110))); s.pa(namn, y * (v / 110) ** 1.4, a, .5, pan + .08 * j, strum * j + s.R.gauss(0, 3))
    def tala(s, namn, slag, f0, f1, v=1., l=.34, pan=0.):
        """talande trumma: skinnet kläms och tonen kliver uppåt eller neråt"""
        x = tid(l); k = np.clip(x / (l * .55), 0, 1); f = f0 * (f1 / f0) ** (k * k * (3 - 2 * k)); p = PI2 * np.cumsum(f) / SR; y = (np.sin(p) + .30 * np.sin(1.62 * p + 1) * np.exp(-x * 16) + .14 * np.sin(2.4 * p) * np.exp(-x * 24)) * np.exp(-x * 7.5) * np.clip(x / .002, 0, 1) + .22 * filt(np.random.default_rng(int(slag * 31)).standard_normal(len(x)), [600, 3000], "band") * np.exp(-x * 90); s.pa(namn, np.tanh(y * 1.4), slag, .55 * v, pan)
    def skak(s, namn, slag, v=1., pan=0., l=.09, f=(3800, 9500)): x = tid(l); y = filt(np.random.default_rng(int(slag * 53) + 7).standard_normal(len(x)), list(f), "band") * np.minimum(x / (l * .35), 1) * np.exp(-np.maximum(0, x - l * .35) * 60); s.pa(namn, y, slag, .55 * v, pan, -6)
    # ----- rum och mix
    def dub(s, x, slag=.75, ater=.42, band=(320, 3200), n=7):
        """eko som studsar mellan sidorna, mörkare för varje varv"""
        d = int(slag * s.S * SR); ut_ = np.zeros_like(x); y = x.mean(1, keepdims=True) * [1., .25]
        for i in range(1, n): y = filt(y, list(band), "band", 1) if i > 1 else filt(y, band[0], "high", 1); y = np.concatenate([np.zeros((d, 2)), y[:-d]])[:, ::-1]; ut_ += y * ater ** (i - 1) if i == 1 else y * ater ** (i - 1) * 1.15
        return ut_
    def rum(s, x, l=1.5, mork=4200, fd=.018):
        R = np.random.default_rng(77); n = int(l * SR); t = np.arange(n) / SR; ir = R.standard_normal((n, 2)) * np.exp(-t * 6.9 / l)[:, None]; ir = .55 * filt(ir, mork) + .45 * filt(ir, mork * .42) * np.exp(-t * .2)[:, None]; ir[:int(.004 * SR)] = 0
        for k, (d, g) in enumerate(((.011, .9), (.019, .7), (.027, .6), (.041, .45))): ir[int(d * SR), k % 2] += g * 14
        ir /= np.sqrt((ir ** 2).sum(0)); y = filt(x, 180, "high", 1); y = np.concatenate([np.zeros((int(fd * SR), 2)), y])[:len(x)]; return np.stack([fftconvolve(y[:, c], ir[:, c])[:len(x)] for c in (0, 1)], 1)
PI2 = 2 * math.pi
def kompa(x, tr=-16., ra=3., at=.006, sl=.12, nyckel=None):
    k = np.abs(x if nyckel is None else nyckel).max(1); e = _folj(k, math.exp(-1 / (at * SR)), math.exp(-1 / (sl * SR))); db = 20 * np.log10(e + 1e-6); g = np.minimum(0, (tr - db) * (1 - 1 / ra)); return x * (10 ** (g / 20))[:, None]
@numba.njit(cache=True)
def _folj(k, a, r):
    e = 0.0; u = np.empty(len(k))
    for i in range(len(k)): c = a if k[i] > e else r; e = c * e + (1 - c) * k[i]; u[i] = e
    return u
