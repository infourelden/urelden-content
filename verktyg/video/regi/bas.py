"""Gemensam grund för regifilmerna (Toni 2 jan 2027). Varje film är en egen fil med SLUT, ruta(c, t) och ljud(mix).
python3 <film>.py ut.mp4              hela filmen
python3 <film>.py prov.jpg 0,1.5,...  kontrollbilder"""
import sys, os, math, random, subprocess, tempfile, wave, re
HAR = os.path.dirname(os.path.abspath(__file__)); ROT = os.path.dirname(os.path.dirname(os.path.dirname(HAR)))
_arg, _cwd = sys.argv[:], os.getcwd(); sys.argv = ["x"]; sys.path[:0] = [os.path.join(HAR, "..", "skugg"), ROT + "/verktyg"]
import numpy as np, cairocffi as C, cv2
import frukosten as F
from frukosten import kurva, mj, kl, mix, f01, fyll, sken, Vid, svamp, lager, surf, huvud_man, huvud_pojke, huvud_flicka, byst, arm, trad
from PIL import Image, ImageDraw, ImageFont
from stilar import tt, an
from notes_render import logo, FL_CREAM, FL_DARK
sys.argv = _arg
W, H, FPS = 1080, 1920, 30; SR = 44100; P2 = 2 * math.pi
SVART, CREAM, GULD, VIT = (14, 13, 15), (245, 236, 215), (255, 196, 84), (255, 255, 255)
def lut(t, a, b): return kl((t - a) / (b - a))
def inn(t, a, l=.4): return mj((t - a) / l)
def ute(t, a, l=.3): return 1 - mj((t - a) / l)
def studs(x):
    """0 till 1 med liten överslängning"""
    x = kl(x); return 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2 if x < 1 else 1.
def tackt(c, f): c.set_source_rgb(*f01(f)[:3]); c.paint()
def poly(c, P): c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path()
def cirkel(c, x, y, r, f, a=1.): c.new_path(); c.arc(x, y, max(r, .01), 0, 7); fyll(c, f, a)
def hackig(c, P, seed=1, amp=5, steg=70):
    """saxklippt kant: raka linjer med små missar"""
    R = random.Random(seed); ut = []
    for i, p in enumerate(P):
        q = P[(i + 1) % len(P)]; d = math.hypot(q[0] - p[0], q[1] - p[1]); n = max(1, int(d / steg))
        for k in range(n): u = k / n; j = amp if k else amp * .3; ut.append((p[0] + (q[0] - p[0]) * u + R.uniform(-j, j), p[1] + (q[1] - p[1]) * u + R.uniform(-j, j)))
    poly(c, ut)
# ---------------------------------------------------------------- text
_F, _T = {}, {}
def font(namn, st):
    if (namn, st) not in _F: _F[(namn, st)] = tt(st, 800) if namn == "tt" else an(st, 700) if namn == "an" else ImageFont.truetype(f"{HAR}/fonter/{namn}.ttf", st)
    return _F[(namn, st)]
def _rad(s, namn, st, farg, mark, sp):
    k = (s, namn, st, farg, mark, sp)
    if k not in _T:
        f = font(namn, st); D = [(q.strip("*"), mark if q[0] == "*" else farg) for q in re.findall(r"\*[^*]+\*|[^*]+", s)]; a, d = f.getmetrics(); b = int(sum(f.getlength(q) + sp * len(q) for q, _ in D)) + 60
        im = Image.new("RGBA", (b, a + d + 40), (0, 0, 0, 0)); dr = ImageDraw.Draw(im); x = 30
        for q, fa in D:
            if sp:
                for ch in q: dr.text((x, 20), ch, font=f, fill=tuple(fa) + (255,)); x += f.getlength(ch) + sp
            else: dr.text((x, 20), q, font=f, fill=tuple(fa) + (255,)); x += f.getlength(q)
        _T[k] = (surf(im), b, a + d + 40, a + 20)
    return _T[k]
def bredd(s, namn, st, sp=0): return sum(font(namn, st).getlength(q) for q in [s.replace("*", "")]) + sp * len(s.replace("*", ""))
def txt(c, s, x, y, namn="tt", st=88, farg=VIT, mark=GULD, a=1., z=1., r=0., max_b=920, ank="m", sp=0):
    """en rad. y = baslinjen. ank m = mitten, l = vänster"""
    if a <= .003: return
    while bredd(s, namn, st, sp) > max_b: st -= 2
    su, b, h, bas = _rad(s, namn, st, farg, mark, sp); c.save(); c.translate(x, y); c.rotate(r); c.scale(z, z); c.set_source_surface(su, -b / 2 if ank == "m" else -30, -bas); c.paint_with_alpha(kl(a)); c.restore()
def block(c, rader, y, st=88, lh=1.18, **k):
    """flera rader i samma storlek, mitten av bilden något till vänster om TikToks knappar"""
    n, sp, mb = k.get("namn", "tt"), k.get("sp", 0), k.get("max_b", 920); x = k.pop("x", W / 2 - 10)
    while max(bredd(q, n, st, sp) for q in rader) > mb: st -= 2
    for i, q in enumerate(rader): txt(c, q, x, y + i * st * lh, st=st, **k)
def loggan(c, x, y, h=46, morkt=False, a=1.):
    k = ("logga", h, morkt)
    if k not in _T: im = Image.new("RGBA", (900, 220), (0, 0, 0, 0)); logo(ImageDraw.Draw(im), im, 20, 50, h, (22, 20, 20) if morkt else CREAM, FL_DARK if morkt else FL_CREAM); im = im.crop(im.getbbox()); _T[k] = (surf(im), im.width, im.height)
    s, b, hh = _T[k]; c.set_source_surface(s, x - b / 2, y); c.paint_with_alpha(kl(a))
def huvud_hatt(c, f):
    """pappan med hög hatt och hårpiska, så att man ser direkt att det är en man på 1700-talet"""
    c.set_source_rgba(*f01(f)); huvud_man(c); kurva(c, [(-92, -138, 1), (-44, -156), (44, -158), (96, -136, 1), (44, -142), (-44, -140)]); c.fill(); kurva(c, [(-54, -148, 1), (-47, -196), (-50, -240, 1), (48, -242, 1), (44, -196), (52, -148, 1)]); c.fill()
def skrattmun(c, oppen, f):
    """gommen syns när pojken skrattar. Ritas före huvudet"""
    d = -20 * kl(oppen * 1.4); r = .5 * oppen; jx, jy = 2 + 39 * math.cos(r) - 12 * math.sin(r), -44 + 39 * math.sin(r) + 12 * math.cos(r); poly(c, [(-4, -50 + d), (37, -52 + d), (37 * .5 + jx * .5 - 3, (-52 + jy) / 2 + d), (jx - 5, jy + d), (0, -30 + d)]); fyll(c, f); poly(c, [(8, -49 + d), (36, -52 + d), (34, -44 + d), (10, -42 + d)]); fyll(c, CREAM)
# ---------------------------------------------------------------- bild till film
def bild(rita, t):
    su = C.ImageSurface(C.FORMAT_RGB24, W, H); c = C.Context(su); rita(c, t); su.flush(); return cv2.cvtColor(np.frombuffer(su.get_data(), np.uint8).reshape(H, su.get_stride() // 4, 4)[:, :W], cv2.COLOR_BGRA2BGR)
def _bit(a):
    namn, n0, n1, f = a; M = __import__(namn); q = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p", "-threads", "1", f], stdin=subprocess.PIPE)
    for n in range(n0, n1): q.stdin.write(bild(M.ruta, n / FPS).tobytes())
    q.stdin.close(); assert q.wait() == 0; return f
def kor(namn):
    M = __import__(namn); mal = os.path.join(_cwd, _arg[1])
    if mal.endswith(".jpg"):
        st = int(os.environ.get("STOR", 360)); I = [cv2.resize(bild(M.ruta, float(q)), (st, st * 16 // 9), interpolation=cv2.INTER_AREA) for q in _arg[2].split(",")]; n = int(os.environ.get("KOL", 6)); I += [I[0] * 0] * (-len(I) % n); cv2.imwrite(mal, np.vstack([np.hstack(I[k:k + n]) for k in range(0, len(I), n)]), [cv2.IMWRITE_JPEG_QUALITY, 90]); return
    from multiprocessing import Pool; N = round(M.SLUT * FPS); m = tempfile.mkdtemp(); k = 8; g = np.linspace(0, N, k + 1).round().astype(int); x = Mix(M.SLUT); M.ljud(x); x.skriv(m + "/m.wav")
    if mal.endswith(".wav"): os.replace(m + "/m.wav", mal); return
    with Pool(2) as p: D = p.map(_bit, [(namn, int(g[i]), int(g[i + 1]), f"{m}/{i}.mp4") for i in range(k)], chunksize=1)
    open(m + "/l.txt", "w").write("".join(f"file '{q}'\n" for q in D)); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", m + "/l.txt", "-i", m + "/m.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-t", str(M.SLUT), "-movflags", "+faststart", mal], check=True); print("klar", mal)
# ---------------------------------------------------------------- ljud
from scipy.signal import butter, sosfilt, fftconvolve
SF = "/usr/share/sounds/sf2/MuseScore_General_Full.sf2"; G = np.random.default_rng(7)
def X(l): return np.arange(int(l * SR)) / SR
def filt(x, f, typ="low", o=2): return sosfilt(butter(o, f, typ, fs=SR, output="sos"), x, axis=0)
def brus(l): return G.standard_normal(int(l * SR))
def rumklang(x, l=1.6, mork=3200, seed=1):
    R = np.random.default_rng(seed); k = int(l * SR); ir = np.stack([filt(R.standard_normal(k), mork) for _ in "ab"], 1) * np.exp(-np.arange(k) / SR * 6.2 / l)[:, None]; ir[:int(.010 * SR)] = 0; ir /= np.sqrt((ir ** 2).sum(0)); return np.stack([fftconvolve(x[:, i], ir[:, i]) for i in (0, 1)], 1)[:len(x)]
def orkester(noter, l, gain=.7):
    """noter: (start s, längd s, midi, styrka 1 till 127, instrument). instrument "t<nr>" = trumset. Riktiga inspelade instrument ur ljudfonten"""
    import mido, soundfile
    kan = {}; fri = [0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15]; m = mido.MidiFile(ticks_per_beat=1000); tr = mido.MidiTrack(); m.tracks.append(tr); tr.append(mido.MetaMessage("set_tempo", tempo=1000000)); Q = []
    for a, d, n, v, ins in noter:
        if ins not in kan: kan[ins] = 9 if str(ins).startswith("t") else fri.pop(0); tr.append(mido.Message("program_change", channel=kan[ins], program=int(str(ins).strip("t"))))
        a = max(0, a); Q += [(a, 1, n, int(max(1, min(127, v))), kan[ins]), (a + max(.03, d), 0, n, 0, kan[ins])]
    nu = 0
    for a, pa, n, v, k in sorted(Q): T = int(a * 1000); tr.append(mido.Message("note_on" if pa else "note_off", channel=k, note=n, velocity=v, time=T - nu)); nu = T
    d = tempfile.mkdtemp(); m.save(d + "/a.mid"); subprocess.run(["fluidsynth", "-ni", "-q", "-g", str(gain), "-R", "0", "-C", "0", "-r", str(SR), "-O", "float", "-F", d + "/a.wav", SF, d + "/a.mid"], check=True); x, _ = soundfile.read(d + "/a.wav"); n = int(l * SR); return np.concatenate([x, np.zeros((max(0, n - len(x)), 2))])[:n]
def strang(f0, l, ljus=.5, seed=0, dov=.996):
    """en elgitarrsträng (Karplus Strong)"""
    n = int(l * SR); p = SR / f0; N = int(p); R = np.random.default_rng(seed); buf = R.uniform(-1, 1, N); buf = ljus * buf + (1 - ljus) * np.convolve(np.r_[buf[-8:], buf], np.ones(9) / 9, "valid")[:N]; ut = np.zeros(n); ut[:N] = buf
    fr = p - N - .5
    for k in range(N, n, N):      # blockvis, varje period är den förra genom ett mjukt filter
        b = min(N, n - k); a0 = ut[k - N:k - N + b]; a1 = np.r_[ut[k - N - 1] if k > N else 0, a0[:-1]]; ut[k:k + b] = dov * (.5 * a0 + .5 * a1)
    return ut * np.exp(-X(l)[:n] * 1.1)
def small(l=1.6, f=48, dist=1.5): x = X(l); y = np.sin(P2 * (f * x + 26 * (1 - np.exp(-x * 22)) / 22 * 4)) * np.exp(-x * 3.6) + .5 * filt(brus(l), 900) * np.exp(-x * 16) + .2 * filt(brus(l), [1500, 6000], "band") * np.exp(-x * 40); return np.tanh(y * dist)
def svep(l=.6, upp=True): x = X(l); u = x / l; y = brus(l); d = sum(filt(y, [f, f * 1.9], "band") * np.exp(-((u if upp else 1 - u) * 5 - i) ** 2) for i, f in enumerate((300, 560, 1000, 1900, 3400, 6000))); return d * np.sin(np.pi * np.clip(u, 0, 1)) ** (1.2)
def tick(j=0, mork=False): x = X(.16); f0 = (1040 if j % 2 else 860) * (.6 if mork else 1); return filt(brus(.16), [1500, 5200], "band") * np.exp(-x * 420) * 1.1 + .34 * np.sin(P2 * f0 * x) * np.exp(-x * 70) + .22 * np.sin(P2 * f0 * 2.41 * x) * np.exp(-x * 110) + .35 * np.sin(P2 * 190 * x) * np.exp(-x * 55)
def klirr(f0=2600, l=.9, d=9): x = X(l); return sum(a * np.sin(P2 * f0 * k * x) * np.exp(-x * d * q) for k, a, q in ((1, 1, 1), (1.53, .6, 1.4), (2.21, .4, 2), (2.9, .2, 3))) * .5
def hjarta(): x = X(.5); g = lambda f0, d: np.sin(P2 * (f0 * x + 2.2 * (1 - np.exp(-x * 30)))) * np.exp(-x * d); z = np.zeros(int(.75 * SR)); z[:len(x)] += g(48, 15); i = int(.24 * SR); z[i:i + len(x)] += (g(42, 17) * .7)[:len(z) - i]; return z
def papper(l=.35): x = X(l); return filt(brus(l), [900, 7000], "band") * (np.abs(filt(brus(l), 30)) * 30 + .1) * np.sin(np.pi * x / l) ** .6
def stamp_(): x = X(.5); return np.tanh(2.5 * (np.sin(P2 * (78 * x - 40 * x * x)) * np.exp(-x * 20) + .7 * filt(brus(.5), 2200) * np.exp(-x * 45)))
class Mix:
    def __init__(s, l): s.l = l; s.n = int(l * SR); s.t = np.arange(s.n) / SR; s.u = np.zeros((s.n, 2)); s.r = np.zeros((s.n, 2))
    def lagg(s, x, vid, v=1., pan=0., rum=.0):
        x = np.asarray(x, float); i = int(vid * SR)
        if x.ndim == 1: x = np.stack([x * (1 - pan), x * (1 + pan)], 1)
        if i < 0: x = x[-i:]; i = 0
        x = x[:max(0, s.n - i)]; s.u[i:i + len(x)] += x * v
        if rum: s.r[i:i + len(x)] += x * v * rum
    def skriv(s, fil):
        u = s.u + rumklang(s.r, 2.0, 3400, 5); u = filt(u, 28, "high"); tak = np.percentile(np.abs(u), 99.7); u = np.tanh(u / tak * .62); u *= np.clip(s.t / .01, 0, 1)[:, None] * np.clip((s.l - s.t) / .35, 0, 1)[:, None]; u *= .84 / np.abs(u).max()
        with wave.open(fil, "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((u * 32000).astype("<i2").tobytes())
