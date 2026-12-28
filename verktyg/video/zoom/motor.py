"""Oändlig zoom i 2D: varje värld har en cirkel, i cirkeln ligger nästa värld. Kameran dyker utan klipp och sista världen dyker in i den första.
Platta former i cairo, skuggor som korn. Egna figurer, allt ritat i kod."""
import cairocffi as cairo, numpy as np, math, cv2, os, subprocess, ctypes, functools
from PIL import Image, ImageDraw, ImageFont
W, H, FPS, SLAG = 1080, 1920, 30, 60 / float(os.environ.get("ZOOM_BPM", 132)); HAR = os.path.dirname(os.path.abspath(__file__)); R_ALLT = math.hypot(W / 2, H / 2) + 6; PI2 = 2 * math.pi
_so = "/tmp/korn2d.so"
if not os.path.exists(_so) or os.path.getmtime(_so) < os.path.getmtime(HAR + "/korn.c"): subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-shared", "-fPIC", HAR + "/korn.c", "-o", _so], check=True)
C_ = ctypes.CDLL(_so); _p = lambda a: a.ctypes.data_as(ctypes.c_void_p)
_r = np.random.default_rng(8); BRUS = []
for _ in range(3): q = cv2.GaussianBlur(_r.normal(0, 1, (H, W)).astype(np.float32), (0, 0), .85); BRUS.append(np.ascontiguousarray((np.argsort(np.argsort(q.ravel())) / q.size * 252 + 3).astype(np.uint8)))
hx = lambda s: tuple(int(s[i:i + 2], 16) / 255 for i in (0, 2, 4)) if isinstance(s, str) else tuple(s)
mix = lambda a, b, k: tuple(x * (1 - k) + y * k for x, y in zip(hx(a), hx(b)))
kl = lambda x, a=0., b=1.: max(a, min(b, x)); ss = lambda x: (lambda q: q * q * (3 - 2 * q))(kl(x)); ut = lambda x: 1 - (1 - kl(x)) ** 3; inn = lambda x: kl(x) ** 3
def fj(x, d=6., f=11.): return 0. if x <= 0 else 1 - math.exp(-d * x) * math.cos(f * x)      # studsar in
# ---------- former
def cirk(x, y, r): return lambda c: (c.new_sub_path(), c.arc(x, y, max(.01, r), 0, PI2))
def ell(x, y, a, b, v=0., a0=0., a1=PI2):
    def f(c): c.save(); c.translate(x, y); c.rotate(v); c.scale(max(a, .01), max(b, .01)); c.new_sub_path(); c.arc(0, 0, 1, a0, a1); c.restore()
    return f
def poly(P): return lambda c: ([c.move_to(*P[0])] + [c.line_to(*q) for q in P[1:]] + [c.close_path()])
def mjuk(P, sl=True, k=.5):
    """mjuk kurva genom punkterna"""
    def f(c):
        n = len(P); G = (lambda i: P[i % n]) if sl else (lambda i: P[max(0, min(n - 1, i))]); c.move_to(*P[0])
        for i in range(n if sl else n - 1): a, b, d, e = G(i - 1), G(i), G(i + 1), G(i + 2); t = k / 3 * 1.0; c.curve_to(b[0] + (d[0] - a[0]) * t, b[1] + (d[1] - a[1]) * t, d[0] - (e[0] - b[0]) * t, d[1] - (e[1] - b[1]) * t, *d)
        sl and c.close_path()
    return f
def ruta_(x, y, w, h, r=0.):
    def f(c): q = min(r, w / 2, h / 2); c.new_sub_path(); c.arc(x + w - q, y + q, q, -math.pi / 2, 0); c.arc(x + w - q, y + h - q, q, 0, math.pi / 2); c.arc(x + q, y + h - q, q, math.pi / 2, math.pi); c.arc(x + q, y + q, q, math.pi, 1.5 * math.pi); c.close_path()
    return f
class P:
    """penseln: samma form läggs i färgbilden och i skuggbilden"""
    def __init__(s): s.cs = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); s.ks = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); s.c, s.k = cairo.Context(s.cs), cairo.Context(s.ks); s.djup = 0; s.b = (s.c, s.k); s.skak = (0, 0)
    def f(s, form, farg, sk=None, a=1.):
        """sk = (x0, y0, v0, x1, y1, v1) rakt, eller ('r', x, y, r0, v0, r1, v1) runt. v: -1 mörkt, 0 inget, 1 ljust"""
        c, k = s.b; c.new_path(); form(c); c.set_source_rgba(*hx(farg), a); c.fill()
        if a > .6:
            k.new_path(); form(k)
            if sk is None or s.skala() < .05: k.set_source_rgb(.502, .502, .502)
            else:
                g = cairo.RadialGradient(sk[1], sk[2], sk[3], sk[1], sk[2], sk[5]) if sk[0] == "r" else cairo.LinearGradient(sk[0], sk[1], sk[3], sk[4]); v0, v1 = (sk[4], sk[6]) if sk[0] == "r" else (sk[2], sk[5])
                for o, v in ((0, v0), (1, v1)): q = .502 + .5 * v; g.add_color_stop_rgb(o, q, q, q)
                k.set_source(g)
            k.fill()
    def l(s, form, farg, br, a=1., rund=True, prick=None):
        for c, q in ((s.c, hx(farg)), (s.k, (.502,) * 3)):
            if c is s.k and a < .6: continue
            c.new_path(); form(c); c.set_source_rgba(*q, a); c.set_line_width(br); c.set_line_cap(1 if rund else 0); c.set_line_join(1); c.set_dash(prick or []); c.stroke(); c.set_dash([])
    def skugga(s, form, x0, y0, v0, x1, y1, v1):
        """bara skugga, ingen ny färg"""
        if s.skala() < .05: return
        g = cairo.LinearGradient(x0, y0, x1, y1)
        for o, v in ((0, v0), (1, v1)): g.add_color_stop_rgba(o, 0 if v < 0 else 1, 0 if v < 0 else 1, 0 if v < 0 else 1, abs(v))
        s.k.new_path(); form(s.k); s.k.set_source(g); s.k.fill()
    def spara(s): [c.save() for c in s.b]
    def ater(s): [c.restore() for c in s.b]
    def flytt(s, x=0, y=0, v=0, sx=1., sy=None):
        sy = sx if sy is None else sy; sx, sy = (q if abs(q) > 1e-3 else 1e-3 for q in (sx, sy))
        for c in s.b: c.translate(x, y); v and c.rotate(v); c.scale(sx, sy)
        return s
    def __enter__(s): s.spara(); return s
    def __exit__(s, *a): s.ater()
    def klipp(s, form): [(c.new_path(), form(c), c.clip()) for c in s.b]
    def bg(s, farg, sk=None): s.f(lambda c: c.rectangle(-700, -300, 2480, 2520), farg, sk)
    def skala(s): m = s.c.get_matrix(); return math.hypot(m.xx, m.yx)
    def bild(s, M, x, y, farg, k=1., v=0., a=1.):
        """mask (A8-yta) som färg, mitten i x, y"""
        ytan, w, h = M
        for c, q in ((s.c, hx(farg)), (s.k, (.502,) * 3)): c.save(); c.translate(x, y); c.rotate(v); c.scale(max(1e-3, k), max(1e-3, k)); c.set_source_rgba(*q, a if c is s.c else (1. if a > .5 else 0.)); c.mask_surface(ytan, -w / 2, -h / 2); c.restore()
# ---------- text
FONT = HAR + "/../../fonts/Fraunces[SOFT,WONK,opsz,wght].ttf"
@functools.lru_cache(None)
def fnt(st, vikt=900):
    f = ImageFont.truetype(FONT, st); ax = f.get_variation_axes(); v = []
    for a in ax: n = a["name"].decode() if isinstance(a["name"], bytes) else a["name"]; v.append({"Softness": 100, "Wonky": 0, "Optical Size": 144, "Weight": vikt}.get(n, a["default"]))
    f.set_variation_by_axes(v); return f
@functools.lru_cache(None)
def mask(txt, st, fet=0, sparr=0):
    f = fnt(st); pad = 30 + fet; b = f.getbbox(txt); w = int(f.getlength(txt)) + sparr * len(txt) + 2 * pad; a, d = f.getmetrics(); h = a + d + 2 * pad; w += -w % 4; im = Image.new("L", (w, h), 0); dr = ImageDraw.Draw(im)
    if sparr:
        x = pad
        for t in txt: dr.text((x, pad), t, font=f, fill=255, stroke_width=fet, stroke_fill=255); x += f.getlength(t) + sparr
    else: dr.text((pad, pad), txt, font=f, fill=255, stroke_width=fet, stroke_fill=255)
    buf = bytearray(np.ascontiguousarray(np.asarray(im)).tobytes()); return cairo.ImageSurface.create_for_data(memoryview(buf), cairo.FORMAT_A8, w, h, w), w, h
def rader(p, L, t, y=300, bredd=900, st=128, ink="1b1238", x=None, slut=None, ord_=.065, luft=.98):
    """ord för ord, studsar in med en tung skugga. L = [[(ord, färg), ...], ...]"""
    if t < 0: return y
    n = 0; x0 = 540 - bredd / 2 if x is None else x
    for rad in L:
        tx = " ".join(o for o, _ in rad); s_ = st; b = fnt(s_).getlength(tx) + .07 * s_ * (len(rad) - 1)
        if b > bredd: s_ = int(st * bredd / b)
        f = fnt(s_); xx = x0; mel = f.getlength(" ") + .07 * s_
        for o, fa in rad:
            w = f.getlength(o); q = fj(t - n * ord_, 13, 15); n += 1
            if q > 0:
                k = .35 + .65 * q; v = (1 - min(1, q)) * -.16; cx, cy = xx + w / 2, y + s_ * .62
                for d in range(1, 8, 1): p.bild(mask(o, s_, 7), cx + d * 1.0, cy + d * 1.5, ink, k, v)
                p.bild(mask(o, s_, 7), cx, cy, ink, k, v); p.bild(mask(o, s_), cx, cy, fa, k, v)
            xx += w + mel
        y += s_ * luft
    return y
def etikett(p, txt, t, y=236, farg="fff1d6", ink="1b1238", x=90):
    q = ut(t / .3)
    if q <= 0: return
    f = fnt(40, 900); w = f.getlength(txt) + 6 * len(txt) + 44
    with p: p.flytt(x, y, -.02); p.f(ruta_(0, 0, w * q, 62, 31), farg); q > .9 and p.bild(mask(txt, 40, 0, 6), w / 2 + 3, 31, ink)
# ---------- kameran
class Film:
    def __init__(s, varldar): s.v = varldar; s.st = np.cumsum([0] + [v.slag for v in varldar]) * SLAG; s.langd = float(s.st[-1]); s.n = len(varldar)
    def zoom(s, i, t):
        """hur långt in i cirkeln vi är: 0 = hela världen syns, 1 = nästa värld fyller bilden"""
        v = s.v[i]; D = v.slag * SLAG; dyk = v.dyk; q = kl((t - (D - dyk)) / dyk); e = q ** 2.6 / (q ** 2.6 + (1 - q) ** 1.9) if 0 < q < 1 else q; return .035 * kl(t / D) * (1 - e) + e, e
    def rita(s, p, i, t, djup=0):
        """värld i vid sin egen tid t, i nuvarande koordinater"""
        v = s.v[i % s.n]; x, y, r = v.hal(t); D = v.slag * SLAG
        def sub():
            sk = p.skala() * r
            if sk < 5 or djup > 2: p.f(cirk(x, y, r), v.halfarg); return
            with p: p.klipp(cirk(x, y, r)); p.flytt(x, y, 0, r / R_ALLT).flytt(-W / 2, -H / 2); s.rita(p, i + 1, t - D, djup + 1)
        v.rita(p, t, sub)
        if t < 0 and t > -v.forr and p.skala() > .05: v.text(p, t + v.forr)
    def ruta(s, T, p):
        T = T % s.langd; i = int(np.searchsorted(s.st, T + 1e-9, "right") - 1); t = T - s.st[i]; v = s.v[i]; z, e = s.zoom(i, t); x, y, r = v.hal(t); g = r / R_ALLT; w = g ** z; cx = x + (W / 2 - x) * (w - g) / (1 - g); cy = y + (H / 2 - y) * (w - g) / (1 - g); sk = v.skak(t)
        for c in p.b: c.identity_matrix(); c.reset_clip()
        with p: p.flytt(W / 2 + sk[0], H / 2 + sk[1], sk[2], 1 / w).flytt(-cx, -cy); s.rita(p, i, t)
        # texten står still medan världen glider, och kastas utåt i dyket
        k = g ** (-e * .55); a = 1 - ss((e - .10) / .22)
        if a > 0:
            with p: p.flytt(x, y, 0, k).flytt(-x, -y); v.text(p, t + v.forr)
        p.cs.flush(); p.ks.flush(); A = np.frombuffer(p.cs.get_data(), np.uint8); K = np.frombuffer(p.ks.get_data(), np.uint8); im = np.empty((H, W, 3), np.uint8); C_.korn(_p(A), _p(K), _p(BRUS[int(T * 10) % 3]), _p(im), W * H)
        zz, _ = s.zoom(i, max(0, t - 1 / FPS)); fart = (z - zz) * math.log(1 / g)      # zoomoskärpa i dyket
        if fart > .035:
            px, py = W / 2 + (x - cx) / w, H / 2 + (y - cy) / w; su = im.astype(np.uint16); n = 10
            for j in range(1, n): q = 1 + fart * .55 * j / n; su += cv2.warpAffine(im, np.float32([[q, 0, px * (1 - q)], [0, q, py * (1 - q)]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
            im = (su // n).astype(np.uint8)
        return im
class Varld:
    slag = 8; dyk = .95; halfarg = "1b1238"; forr = .30
    def hal(s, t): return 540, 1100, 90
    def skak(s, t): return 0, 0, 0
    def text(s, p, t): pass
    def rita(s, p, t, sub): pass
