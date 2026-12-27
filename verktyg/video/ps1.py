"""Verktygslåda för filmer i PS1-stil: egna lågpolygonmodeller, vertexfärgad himmel, dithering, text och tyngd i rörelserna."""
import os, sys, math, ctypes, subprocess, tempfile, random
HAR = os.path.dirname(os.path.abspath(__file__)); ROT = os.path.dirname(os.path.dirname(HAR)); os.chdir(ROT); sys.path.insert(0, "verktyg")
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter
from stilar import tt
W, H, FPS = 1080, 1920, 30; w, h = 540, 960
_so = os.path.join(tempfile.gettempdir(), "ps1.so")
if not os.path.exists(_so) or os.path.getmtime(_so) < os.path.getmtime(f"{HAR}/ps1.c"):
    subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-shared", "-fPIC", f"{HAR}/ps1.c", "-o", _so + str(os.getpid()), "-lm"], check=True); os.replace(_so + str(os.getpid()), _so)
_L = ctypes.CDLL(_so); _p = lambda a: a.ctypes.data_as(ctypes.c_void_p)
def kl(x, a=0., b=1.): return max(a, min(b, x))
def ss(x): x = kl(x); return x * x * (3 - 2 * x)
def ut(x): return 1 - (1 - kl(x)) ** 3
def fj(x, d=6.5, f=9.5): return 0. if x <= 0 else 1 - math.exp(-d * x) * math.cos(f * x)
def hx(s): return np.array([int(s[i:i + 2], 16) / 255 for i in (0, 2, 4)])
def mx(a, b, t): return np.asarray(a) * (1 - t) + np.asarray(b) * t
def rx(a): c, s = math.cos(a), math.sin(a); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
def ry(a): c, s = math.cos(a), math.sin(a); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
def rz(a): c, s = math.cos(a), math.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
# --- modeller: (hörn n*3*3, färg n*3*3)
def tf(m, R=None, t=(0, 0, 0), s=1.): v = m[0] * s; v = v if R is None else v @ np.asarray(R).T; return v + np.asarray(t, float), m[1]
def cat(*ms): return np.concatenate([m[0] for m in ms]), np.concatenate([m[1] for m in ms])
def ton(m, k): return m[0], m[1] * np.asarray(k)
def fyr(a, b, c, d, f): f = np.asarray(f, float); f = np.tile(f, (4, 1)) if f.ndim == 1 else f; return np.array([[a, b, c], [a, c, d]], float), np.array([[f[0], f[1], f[2]], [f[0], f[2], f[3]]])
def lat(prof, seg, col, vrid=0.):
    """rotationskropp. prof=[(r,y)], col=färg eller funktion(ring, segment)"""
    ms = []; an = [2 * math.pi * j / seg + vrid for j in range(seg + 1)]; f = col if callable(col) else (lambda i, j: col)
    P = [[(r * math.cos(a), y, r * math.sin(a)) for a in an] for r, y in prof]
    for i in range(len(prof) - 1):
        for j in range(seg): ms.append(fyr(P[i][j], P[i][j + 1], P[i + 1][j + 1], P[i + 1][j], np.array([f(i, j), f(i, j), f(i + 1, j), f(i + 1, j)])))
    v, c = cat(*ms); ok = np.linalg.norm(np.cross(v[:, 1] - v[:, 0], v[:, 2] - v[:, 0]), axis=1) > 1e-9; return v[ok], c[ok]
def lada(x, y, z, col, topp=1., mitt=(0, 0, 0)):
    x, y, z = x / 2, y / 2, z / 2; b = [(-x, -y, -z), (x, -y, -z), (x, -y, z), (-x, -y, z)]; t = [(p[0] * topp, y, p[2] * topp) for p in b]
    return tf(cat(fyr(*b, col), fyr(*t, col), *[fyr(b[i], b[(i + 1) % 4], t[(i + 1) % 4], t[i], col) for i in range(4)]), t=mitt)
def klot(r, col, seg=8, ringar=5): return lat([(r * math.sin(math.pi * i / ringar), -r * math.cos(math.pi * i / ringar)) for i in range(ringar + 1)], seg, col)
def ror(a, b, r, col, seg=6):
    a, b = np.asarray(a, float), np.asarray(b, float); d = b - a; l = np.linalg.norm(d); d = d / l; x = np.cross(d, [0.3, .1, 1]); x /= np.linalg.norm(x); return tf(lat([(r, 0), (r, l)], seg, col), np.stack([x, d, np.cross(x, d)], 1), a)
def svamp(hojd=1., b=.8, farg=("ffe27a", "ff8a3c", "b8327a"), fot="f3dcc0", seg=12, glod=0.):
    """egen fantasisvamp: klockhatt med ränder och band i vertexfärg. marken y=0"""
    a, m, u = map(hx, farg); f = hx(fot); ha = b * .95; y0 = hojd - ha
    st = lat([(b * .17, 0), (b * .11, hojd * .25), (b * .085, hojd * .6), (b * .10, y0 + ha * .35)], 8, lambda i, j: mx(f * .55, f, i / 3) * (1 if j % 2 else .88))
    pr = [(b * .56, y0 - ha * .04), (b * .53, y0 + ha * .16), (b * .44, y0 + ha * .42), (b * .30, y0 + ha * .68), (b * .15, y0 + ha * .86), (b * .05, y0 + ha * .95), (0, y0 + ha * 1.04)]
    def fa(i, j): k = i / 6; c = mx(u, m, k * 2) if k < .5 else mx(m, a, k * 2 - 1); return c * (1.0 if j % 2 else .74) * (1.22 if i == 1 else 1) + glod * .25 * c
    un = lat([(b * .56, y0 - ha * .04), (b * .30, y0 + ha * .16), (b * .09, y0 + ha * .22)], seg, lambda i, j: mx(u * .8, hx("ffd98a"), i / 2) * (1.15 if j % 2 else .7))
    return cat(st, lat(pr, seg, fa), un)
def gran(hojd, a="1f7a6b", b="5fd08a"): a, b = hx(a), hx(b); return cat(lat([(.09 * hojd, 0), (.06 * hojd, .3 * hojd)], 5, hx("5a3348")), *[lat([(hojd * r, hojd * y), (0, hojd * (y + .42))], 7, lambda i, j: mx(a, b, i) * (1 if j % 2 else .85)) for r, y in ((.32, .2), (.25, .42), (.16, .64))])
def buske(r): R = random.Random(4); return cat(*[tf(klot(r * R.uniform(.5, .7), lambda i, j: mx(hx("1d6b4f"), hx("8fe06a"), i / 4) * (1 if j % 2 else .84), 7, 4), t=(R.uniform(-.6, .6) * r, r * R.uniform(.3, .75), R.uniform(-.4, .4) * r)) for _ in range(9)])
def plan_(prop=0.):
    """litet högvingat plan med en motor. framåt = +z"""
    vit, rod, gl, mo = hx("fff0d2"), hx("e8443a"), hx("3f7fb8"), hx("3a2c4a"); se = [(3.6, .32, -.35, .25), (3.1, .52, -.52, .42), (1.8, .60, -.62, .50), (1.1, .62, -.64, 1.08), (-.7, .62, -.62, 1.12), (-1.8, .48, -.48, .70), (-4.4, .12, -.02, .38)]
    ri = [[(x * bx, (y0 + y1) / 2 + by * (y1 - y0) / 2, z) for bx, by in ((-.6, -1), (.6, -1), (1, -.35), (1, .35), (.6, 1), (-.6, 1), (-1, .35), (-1, -.35))] for z, x, y0, y1 in se]; ms = []
    for i in range(len(se) - 1):
        for j in range(8): ms.append(fyr(ri[i][j], ri[i][(j + 1) % 8], ri[i + 1][(j + 1) % 8], ri[i + 1][j], gl if (i in (2, 3) and j in (3, 5)) or (i == 2 and j == 4) else rod if j in (0, 1, 7) or i == 0 else vit))
    ms += [tf(lada(10.6, .16, 1.6, vit), t=(0, 1.16, .2)), tf(lada(1.6, .18, 1.62, rod), t=(-4.6, 1.16, .2)), tf(lada(1.6, .18, 1.62, rod), t=(4.6, 1.16, .2)), tf(lada(3.4, .1, .9, vit), t=(0, .22, -4.1)), lada(.1, 1.3, 1.0, rod, .55, (0, .9, -4.2)), klot(.3, mo, 6, 4)]
    ms[-1] = tf(ms[-1], t=(0, -.03, 3.65)); ms += [ror((s * .58, -.4, .5), (s * 2.9, 1.1, .3), .05, vit, 4) for s in (-1, 1)] + [ror((s * .4, -.5, .3), (s * 1.15, -1.15, .3), .06, vit, 4) for s in (-1, 1)] + [tf(lat([(0, -.1), (.32, -.1), (.32, .1), (0, .1)], 8, mo), rz(math.pi / 2), (x, -1.2, z)) for x, z in ((-1.15, .3), (1.15, .3), (0, 2.7))]
    ms += [tf(lada(.16, 2.3, .06, hx("ffd35a")), rz(prop + a), (0, -.03, 3.85)) for a in (0, math.pi / 2)]; return cat(*ms)
def agent(t=0., gang=1., rock="c9a066", hatt=True, vand=0., armar=None, vaska=True):
    """liten man i rock, hatt och solglasögon. y=0 vid fötterna, tittar mot -z"""
    ro, mo, hud, sk = hx(rock), hx("2b2140"), hx("f0b58a"), hx("1a1428"); s = math.sin(t) * gang; ms = []
    for k, q in ((-1, s), (1, -s)): ms.append(tf(cat(lada(.17, .62, .19, mo, 1, (0, -.31, 0)), lada(.19, .11, .36, sk, 1, (0, -.62, -.07))), rx(q * .75), (k * .13, .68, 0)))
    g = abs(math.cos(t)) * .05 * gang; kr = [lat([(.40, .48), (.34, .8), (.27, 1.0), (.35, 1.32), (.30, 1.45), (.10, 1.52)], 8, lambda i, j: mx(ro * .7, ro * 1.1, i / 5) * (1 if j % 2 else .9), math.pi / 8), lat([(.285, .97), (.285, 1.04)], 8, mo, math.pi / 8), lada(.10, .30, .04, hx("e8443a"), .6, (0, 1.25, -.33))]
    for k, q in ((-1, -s), (1, s)):
        a = rx(q * .8) if armar is None else armar[(k + 1) // 2]; ar = [lada(.14, .52, .16, ro * .92, .9, (0, -.26, 0)), lada(.12, .12, .13, hud, 1, (0, -.56, 0))]
        if vaska and k == 1: ar += [lada(.14, .34, .5, hx("7a3b2a"), 1, (0, -.80, 0)), lada(.15, .05, .1, hx("ffd35a"), 1, (0, -.70, -.22))]
        ms.append(tf(cat(*ar), a, (k * .40, 1.38, 0)))
    hu = [lada(.36, .38, .36, hud, .92, (0, .2, 0)), lada(.40, .11, .06, sk, 1, (0, .25, -.18)), lada(.07, .09, .08, hud * .9, 1, (0, .15, -.2)), lada(.14, .025, .02, hx("8a3b3a"), 1, (0, .07, -.185))]
    hu += [HATT] if hatt else [lada(.38, .10, .38, hx("4a2c20"), .85, (0, .42, .02))]; ms.append(tf(cat(*hu), ry(vand), (0, 1.52, 0))); return tf(cat(*(ms + kr)), t=(0, g, 0))
HATT = tf(cat(lat([(.36, 0), (.35, .03), (.20, .035)], 10, hx("4b3a6b")), lat([(.205, .03), (.205, .09)], 10, hx("e8443a")), lat([(.205, .09), (.18, .24), (.08, .22), (0, .2)], 10, lambda i, j: hx("5d4a85") * (1 if j % 2 else .88))), rx(.06), (0, .38, .01))
def himmel(farger, seed=1, stjarnor=0):
    """vertexfärgad himmelssfär med målade molnfält. farger nerifrån och upp"""
    R = np.random.default_rng(seed); F_ = [hx(c) for c in farger]; n, r_ = 26, 15; N = R.random((r_ + 1, n)); N = (N + np.roll(N, 1, 1) + np.roll(N, 2, 1) * .6) / 2.6
    def fa(i, j): k = kl(i / r_ * 1.02) * (len(F_) - 1); a = int(min(k, len(F_) - 2)); c = mx(F_[a], F_[a + 1], k - a); return c * (.78 + .5 * N[i, j % n])
    pr = [(400 * math.cos(e), 400 * math.sin(e)) for e in np.linspace(-.12, math.pi / 2, r_ + 1)]; ms = []; an = [2 * math.pi * j / n for j in range(n + 1)]
    for i in range(r_):
        for j in range(n):
            P = [(pr[a][0] * math.cos(an[b]), pr[a][1], pr[a][0] * math.sin(an[b])) for a, b in ((i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j))]; ms.append(fyr(*P, np.array([fa(i, j), fa(i, j + 1), fa(i + 1, j + 1), fa(i + 1, j)])))
    for _ in range(stjarnor):
        a, e = R.uniform(0, 6.28), R.uniform(.15, 1.4); p = np.array([math.cos(e) * math.cos(a), math.sin(e), math.cos(e) * math.sin(a)]) * 385; q = R.uniform(.8, 2.2); x = np.cross(p, [0, 1, 0]); x = x / np.linalg.norm(x) * q; y = np.array([0, q, 0]); ms.append(fyr(p - x, p - y, p + x, p + y, hx("fff3c8")))
    return cat(*ms)
class Bild:
    def __init__(s, pos, mal, roll=0., f=1.5, dimma=("ff9a6a", .004, 20), ljus=((.4, .6, -.5), "ffd9a0", "7a5ab0"), bak="000000"):
        pos, mal = np.array(pos, float), np.array(mal, float); fw = mal - pos; fw /= np.linalg.norm(fw); r = np.cross([0, 1, 0], fw); r /= np.linalg.norm(r); u = np.cross(fw, r); c, q = math.cos(roll), math.sin(roll); r, u = r * c + u * q, u * c - r * q
        s.pos, s.r, s.u, s.fw, s.f = pos, r, u, fw, f; s.cam = np.concatenate([pos, r, u, fw, [f]]).astype(np.float32); s.g = np.array([*hx(dimma[0]), dimma[1], dimma[2]], np.float32)
        l = np.array(ljus[0], float); l /= np.linalg.norm(l); s.l = np.array([*l, *(hx(ljus[1]) * 1.05), *(hx(ljus[2]) * .9)], np.float32); s.fb = np.zeros((h, w, 3), np.float32); s.fb[:] = hx(bak); s.zb = np.zeros((h, w), np.float32)
    def rita(s, m, lage=0, dimma=True):
        v, c = np.ascontiguousarray(m[0], np.float32), np.ascontiguousarray(m[1], np.float32); g = s.g if dimma else np.zeros(5, np.float32); _L.rast(_p(s.fb), _p(s.zb), w, h, _p(v), _p(c), len(v), _p(s.cam), _p(g), _p(s.l), lage); return s
    def himmel(s, m, vrid=0.): s.rita(tf(m, ry(vrid), s.pos), 1, False); s.zb[:] = 0; return s
    def glod(s, p, r, col, styrka=1., kant=9):
        """mjuk ljusblomma (additiv skiva) som alltid är vänd mot kameran"""
        p = np.asarray(p, float); c = np.asarray(hx(col) if isinstance(col, str) else col) * styrka; an = np.linspace(0, 2 * math.pi, kant + 1); P = p + r * (np.cos(an)[:, None] * s.r + np.sin(an)[:, None] * s.u)
        v = np.stack([np.tile(p, (kant, 1)), P[:-1], P[1:]], 1); f = np.zeros((kant, 3, 3)); f[:, 0] = c; return s.rita((v, f), 2)
    def gnistor(s, P, r, col, styrka=1.):
        """många fyruddiga gnistor. P n*3, r n, col n*3"""
        P = np.asarray(P, float); r = np.broadcast_to(np.asarray(r, float), (len(P),))[:, None]; col = np.broadcast_to(np.asarray(col, float), (len(P), 3)) * np.broadcast_to(np.asarray(styrka, float), (len(P),))[:, None]; vs, cs = [], []
        for a, b in ((s.r, s.u), (s.u, -s.r), (-s.r, -s.u), (-s.u, s.r)):
            m_ = P + (a + b) * r * .16
            for q in (a, b): vs.append(np.stack([P, P + q * r, m_], 1)); cs.append(np.stack([col, col * 0, col * .5], 1))
        return s.rita((np.concatenate(vs), np.concatenate(cs)), 2)
    def proj(s, p): a = np.asarray(p, float) - s.pos; z = a @ s.fw; return W / 2 + a @ s.r * s.f * W / 2 / z, H / 2 - a @ s.u * s.f * W / 2 / z, z
    def klar(s, blom=.55, niv=40):
        o = np.zeros((h, w, 3), np.uint8); _L.ut8(_p(s.fb), _p(o), w, h, ctypes.c_float(niv)); im = cv2.resize(o, (W, H), interpolation=cv2.INTER_NEAREST)
        q = cv2.resize(o, (w // 2, h // 2), interpolation=cv2.INTER_AREA); q = cv2.subtract(q, (150, 150, 150)); q = cv2.GaussianBlur(q, (0, 0), 7); return cv2.addWeighted(im, 1, cv2.resize(q, (W, H)), blom * 2, 0)
# --- text: tjock, blank och lätt att läsa
TON = {0: ("ffffff", "ffe9c8"), 1: ("fff08a", "ff9a1f"), 2: ("ffb3f0", "ff3f9e"), 3: ("d6ff9a", "35c96b"), 4: ("ff9a86", "ff2f2f")}
def text(delar, st, bredd=850):
    """delar=[(text, ton)] på en rad"""
    f = tt(st, 900); b = sum(f.getlength(t) for t, _ in delar)
    if b > bredd: return text(delar, int(st * bredd / b) , bredd)
    a, d = f.getmetrics(); p = 30; im = Image.new("RGBA", (int(b) + 2 * p, a + d + 2 * p), (0, 0, 0, 0)); k = max(7, st // 11)
    for steg in (0, 1, 2):
        x = p
        for t, tn in delar:
            if steg == 0: ImageDraw.Draw(im).text((x, p + k * .9), t, font=f, fill=(26, 8, 52, 255), stroke_width=k, stroke_fill=(26, 8, 52, 255))
            elif steg == 1: ImageDraw.Draw(im).text((x, p), t, font=f, fill=(58, 20, 104, 255), stroke_width=k - 2, stroke_fill=(58, 20, 104, 255))
            else:
                ma = Image.new("L", im.size, 0); ImageDraw.Draw(ma).text((x, p), t, font=f, fill=255); g = np.zeros((im.height, 1, 4), np.uint8); q = np.clip((np.arange(im.height) - p - a * .28) / (a * .72), 0, 1)[:, None]; g[:, 0, :3] = (mx(hx(TON[tn][0])[None], hx(TON[tn][1])[None], q) * 255); g[:, 0, 3] = 255; im.paste(Image.fromarray(np.repeat(g, im.width, 1)), (0, 0), ma)
            x += f.getlength(t)
    A = np.asarray(im).copy(); return A[..., [2, 1, 0, 3]], p, p
def lagg(im, sp, x, y, a=1., s=1., rot=0., mitt=False):
    A, px, py = sp; hh, ww = A.shape[:2]
    if a <= .01 or s <= .02: return im
    if not mitt: x, y = x - px + ww / 2, y - py + hh / 2
    M = cv2.getRotationMatrix2D((ww / 2, hh / 2), math.degrees(rot), s); r = int(math.hypot(ww, hh) * s / 2) + 2 if rot else 0; bw, bh = (2 * r, 2 * r) if rot else (int(ww * s) + 2, int(hh * s) + 2); M[0, 2] += bw / 2 - ww / 2; M[1, 2] += bh / 2 - hh / 2
    P = A if abs(s - 1) < 1e-3 and not rot else cv2.warpAffine(A, M, (bw, bh), flags=cv2.INTER_LINEAR if s > .6 else cv2.INTER_AREA); bh, bw = P.shape[:2]; x0, y0 = int(round(x - bw / 2)), int(round(y - bh / 2)); a0, b0, a1, b1 = max(0, x0), max(0, y0), min(W, x0 + bw), min(H, y0 + bh)
    if a1 <= a0 or b1 <= b0: return im
    P = P[b0 - y0:b1 - y0, a0 - x0:a1 - x0]; al = P[..., 3:4].astype(np.uint16) * int(a * 256) >> 8; d = im[b0:b1, a0:a1]; d[:] = (d.astype(np.uint16) * (255 - al) + P[..., :3].astype(np.uint16) * al) // 255; return im
def rader(im, rs, t, start, slut=99., x=80, y=310, dy=None, steg=.10):
    for i, r in enumerate(rs):
        q = t - start - i * steg
        if q <= 0 or t > slut: continue
        s = .55 + .45 * fj(q / .55, 6, 11); lagg(im, r, x, y, kl(q / .07) * (1 - kl((t - slut + .12) / .12)), s); y += r[0].shape[0] - 60 + (dy or 6)
    return im
def skaka(im, k, t):
    if k < .3: return im
    x, y = k * math.sin(t * 97), k * math.cos(t * 83); return cv2.warpAffine(im, np.float32([[1.03, 0, x - W * .015], [0, 1.03, y - H * .015]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
def blixt(im, a, col=(255, 255, 255)): return im if a <= .01 else cv2.addWeighted(im, 1 - kl(a), np.full_like(im, col), kl(a), 0)
