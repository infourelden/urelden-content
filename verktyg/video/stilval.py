"""Tre stilar att välja mellan (skisser 27 dec 2026). STIL=skymning | natt | tryck, tillsammans med BIO=1"""
import os, bio, varld as v
from varld import *
from stilar import fr
from notes_render import logo, logo_width, FL_CREAM, FL_DARK, CREAM
from PIL import ImageFilter
import djur
ST = os.environ["STIL"]; v.agent, v.aventyrare, v.forskare = djur.agent, djur.aventyrare, djur.forskare; TRYCK = ST == "tryck"
INK, ROD, PAPP = np.array([24, 20, 16.]), np.array([214, 48, 39.]), np.array([233, 224, 205.])
FT = {0: INK, 1: ROD, 2: ROD, 3: ROD, 4: ROD} if TRYCK else {0: (246, 240, 226), 1: (255, 200, 104), 2: (255, 200, 104), 3: (255, 200, 104), 4: (255, 200, 104)}
def text(delar, st, bredd=850):
    f = fr(st, 600); b = sum(f.getlength(t) for t, _ in delar)
    if b > bredd: return text(delar, int(st * bredd / b) - 1, bredd)
    a, d = f.getmetrics(); p = 30; sz = (int(b) + 2 * p, a + d + 2 * p); ma = Image.new("L", sz, 0); im = Image.new("RGB", sz, (0, 0, 0)); x = p
    for t, tn in delar: ImageDraw.Draw(ma).text((x, p), t, font=f, fill=255); q = Image.new("L", sz, 0); ImageDraw.Draw(q).text((x, p), t, font=f, fill=255, stroke_width=2, stroke_fill=255); im.paste(tuple(int(i) for i in FT[tn]), (0, 0), q); x += f.getlength(t)
    m = np.asarray(ma, float) / 255; sk = 0 * m if TRYCK else np.clip(np.asarray(ma.filter(ImageFilter.GaussianBlur(14)), float) / 255 * 1.1, 0, .8); al = m + sk * (1 - m); A = np.empty((*m.shape, 4), np.uint8); A[..., :3] = np.asarray(im, float)[..., ::-1] * (m / np.maximum(al, 1e-3))[..., None]; A[..., 3] = al * 255; return A, p, p
def logga():
    im = Image.new("RGBA", (int(logo_width(46)) + 80, 130), (0, 0, 0, 0)); logo(ImageDraw.Draw(im), im, 30, 30, 46, tuple(int(q) for q in INK) if TRYCK else CREAM, FL_DARK if TRYCK else FL_CREAM); A = np.asarray(im).astype(float)
    if TRYCK: return A[..., [2, 1, 0, 3]].astype(np.uint8), 30, 30
    m = A[..., 3] / 255; sk = np.clip(cv2.GaussianBlur(np.pad(m, 30), (0, 0), 11)[30:-30, 30:-30] * 2.1, 0, .78); al = m + sk * (1 - m); A[..., :3] *= (m / np.maximum(al, 1e-3))[..., None]; A[..., 3] = al * 255; return A[..., [2, 1, 0, 3]].astype(np.uint8), 30, 30      # mjuk skugga så att märket syns även mot solstråket
def rader(im, rs, *a, **k): return im
def sikte(im, x, y, r, rot, a=1., hop=0.):
    x, y, r = float(x), float(y), max(20., float(r)); d = math.degrees(rot) * .35; P = lambda q: (int(q[0] * 16), int(q[1] * 16)); c = (39, 48, 214) if TRYCK else (60, 84, 246); tj = 7 if TRYCK else 4; cv2.circle(im, P((x, y)), int(r * 16), c, tj, cv2.LINE_AA, 4); cv2.circle(im, P((x, y)), int(r * .62 * 16), c, tj // 2, cv2.LINE_AA, 4)
    for k in range(4): q = math.radians(d) + k * math.pi / 2; cs, sn = math.cos(q), math.sin(q); cv2.line(im, P((x + cs * r * .30, y + sn * r * .30)), P((x + cs * r * 1.16, y + sn * r * 1.16)), c, tj, cv2.LINE_AA, 4)
    return im
v.text, v.rader = text, rader
_y = np.linspace(0, 1, H)[:, None, None]
def skymning(o, djup, nb, mt):
    """färg, men sansad: blå skuggor, glödande ljus, mörkare upptill för texten"""
    f = o[..., ::-1].astype(np.float32) / 255; l = f @ np.array([.3, .59, .11], np.float32); f = l[..., None] + (f - l[..., None]) * (.80 + .42 * ((mt == 14)[..., None])); gron = np.clip(f[..., 1] - np.maximum(f[..., 0], f[..., 2]), 0, 1)[..., None]; f -= gron * np.array([-.10, .55, -.25], np.float32); k = np.clip(l * 1.25, 0, 1)[..., None]; him = (mt == 14)[..., None]; g0 = f; f = f * (np.array([.62, .82, 1.22], np.float32) * (1 - k) + np.array([1.14, .98, .78], np.float32) * k); f = np.where(him, g0, f); f = np.clip(f, 0, 1.2) ** 1.14; f *= .66 + .34 * np.clip((_y - .02) / .34, 0, 1); return (np.clip(f, 0, 1)[..., ::-1] * 255).astype(np.uint8)
def natt(o, djup, nb, mt): f = o.astype(np.float32); f *= .60 + .40 * np.clip((_y - .02) / .34, 0, 1); return np.clip(f * 1.06, 0, 255).astype(np.uint8)
_R = np.random.default_rng(3); PAP = cv2.GaussianBlur(_R.normal(0, 1, (H, W)).astype(np.float32), (0, 0), .8) * 5 + cv2.resize(_R.normal(0, 1, (60, 34)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC) * 2.2; _yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32); PR = (np.cos((_xx + _yy) * math.pi / 7.5) * np.cos((_xx - _yy) * math.pi / 7.5) + 1) / 2
def tryck(o, djup, nb, mt):
    """som ett tryck på papper: svart färgplåt med linjer och raster, röd plåt för svampen och elden"""
    djup = djup if djup.shape == (H, W) else cv2.resize(djup, (W, H)); nb = nb if nb.shape[:2] == (H, W) else cv2.resize(nb, (W, H)); f = o[..., ::-1].astype(np.float32) / 255; l = cv2.bilateralFilter((f @ np.array([.3, .59, .11], np.float32)).astype(np.float32), 7, .12, 5); mx_, mn = f.max(-1), f.min(-1); sat = (mx_ - mn) / (mx_ + .02); rf = f[..., 0]; rod = ((mt == 4) & (l > .10) | (mt == 14) & (djup < 55) | (mt == 6) & (rf > f[..., 2] * 1.35) & (rf > .16) | (mt == 0) & (rf > f[..., 2] * 2.6) & (rf > f[..., 1] * 1.55) & (rf > .22)).astype(np.float32); him = (djup > 55).astype(np.float32); ld = np.log(np.clip(djup, .2, 200)).astype(np.float32)
    kant = np.maximum(np.abs(cv2.Sobel(ld, cv2.CV_32F, 1, 0)), np.abs(cv2.Sobel(ld, cv2.CV_32F, 0, 1))); kn = sum(np.abs(cv2.Sobel(nb[..., i], cv2.CV_32F, 1, 0)) + np.abs(cv2.Sobel(nb[..., i], cv2.CV_32F, 0, 1)) for i in range(3)); linje = np.clip((kant - .16) * 5, 0, 1); linje = np.maximum(linje, np.clip((kn - 2.6) * .5, 0, 1) * (djup < 16)); linje = cv2.GaussianBlur(cv2.dilate(linje, np.ones((3, 3))), (0, 0), .8)
    lang = np.clip((djup - 7) / 26, 0, 1); l = np.where(np.isin(mt, (3, 1, 2, 15)), .12 + l * 1.10, l); lj = l * (1 - lang) + (.50 + .5 * l) * lang; lj = np.clip((lj - .06) * 1.55, 0, 1); svart = np.clip((.30 - lj) * 14, 0, 1); ras = np.clip((PR - np.clip((lj - .22) / .46, 0, 1)) * 5, 0, 1) * (lj < .68) * .92; svart = np.maximum(np.maximum(svart, ras) * np.clip((_yy / H - .30) / .10, 0, 1), linje * np.clip((_yy / H - .24) / .08, .0, 1)) * (1 - him); rod = cv2.GaussianBlur(rod, (0, 0), 1.2) * (1 - him); rl = np.clip(rod * (1.15 - np.clip((l - .60) * 2.2, 0, .55)), 0, 1)
    P = PAPP + PAP[..., None]; ut_ = P * (1 - rl[..., None]) + (ROD + PAP[..., None]) * rl[..., None]; svart = svart * (1 - .72 * np.clip(rod, 0, 1) * (l > .22)); ut_ = ut_ * (1 - svart[..., None]) + (INK + 6) * svart[..., None]; return np.clip(ut_, 0, 255)[..., ::-1].astype(np.uint8)
bio.Bio.EFTER = staticmethod({"skymning": skymning, "natt": natt, "tryck": tryck}[ST])
if ST == "natt":
    bio.Bio.NATTSTIL = True; bio.Bio.SVAMPGLOD = 1.5; _i = bio.Bio.klar
    def klar(s, blom=.55):
        if s.himm is not None and len(s.lampor) < 3: p = s.mal + s.fw * .3; s.lampor += [[*(s.mal + np.array([0, .3, 0]) - s.fw * 1.6 + s.r * 1.3), 3.2, 1.35, .36, 3.4], [*(s.mal + s.fw * 5 + np.array([0, .4, 0])), 3.2, 1.2, .3, 9.]]
        return _i(s, blom)
    bio.Bio.klar = klar
if TRYCK: bio.Bio.SKARPA = 0.
if ST == 'skymning': bio.Bio.MALAD = 1.45
