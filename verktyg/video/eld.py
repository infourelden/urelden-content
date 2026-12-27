"""Skuggspel vid elden: Ur Eldens egen stil. Samma scener som silhuetter mot rök och glöd, i svart, glöd och gräddvitt.
Bara under själva upplevelsen (scen 7) finns alla färger. Startas med BIO=1 ELD=1."""
import bio, varld as v
from varld import *
from stilar import fr
from notes_render import logo, logo_width, FL_CREAM, CREAM
from PIL import ImageFilter
bio.Bio.ELD = True; v.ELD = True
_K = np.random.default_rng(31).random((70, 5))
def glodkorn(s):
    """gnistor som stiger från elden, i rummet runt kameran"""
    t = s.t; r_ = np.cross([0, 1, 0], s.fw); r_ /= np.linalg.norm(r_); fh = np.cross(r_, [0, 1, 0]); n = len(_K); z = 1.6 + 16 * _K[:, 0] ** 1.5; u = (_K[:, 1] + t * (.10 + .16 * _K[:, 2])) % 1; x = (_K[:, 3] - .5) * z * 1.5 + .35 * np.sin(t * 1.7 + _K[:, 4] * 30 + u * 5); y = (u - .42) * z * 1.9; P = s.pos + r_ * x[:, None] + np.array([0, 1., 0]) * y[:, None] + fh * z[:, None]; k = np.sin(np.pi * u) * (.55 + .45 * np.sin(t * 9 + _K[:, 4] * 40)); R_ = .010 + .022 * _K[:, 2] ** 2 + .0012 * z; an = np.linspace(0, 6.2832, 7); c = np.array([1., .62, .30])
    for i in range(6):
        a, b = (math.cos(an[i]) * s.r + math.sin(an[i]) * s.u * 1.6), (math.cos(an[i + 1]) * s.r + math.sin(an[i + 1]) * s.u * 1.6); C = c * k[:, None] * 1.5; s.A.append((np.stack([P, P + a * R_[:, None], P + b * R_[:, None]], 1), np.stack([C, C * .25, C * .25], 1)))
bio.Bio.glodkorn = glodkorn
FT = {0: (243, 235, 217), 1: (255, 205, 122), 2: (255, 205, 122), 3: (255, 205, 122), 4: (255, 205, 122)}
def text(delar, st, bredd=850):
    """tidningstypsnittet i gräddvitt, utan kontur"""
    st = int(st * 1.0); F_ = [fr(st, 600), fr(st, 600, True)]; ff = lambda tn: F_[tn in (1, 3)]; f = F_[0]; b = sum(ff(n_).getlength(t) for t, n_ in delar)
    if b > bredd: return text(delar, int(st * bredd / b) - 1, bredd)
    a, d = f.getmetrics(); p = 30; sz = (int(b) + 2 * p, a + d + 2 * p); ma = Image.new("L", sz, 0); im = Image.new("RGB", sz, (0, 0, 0)); x = p
    for t, tn in delar: ImageDraw.Draw(ma).text((x, p), t, font=ff(tn), fill=255); q = Image.new("L", sz, 0); ImageDraw.Draw(q).text((x, p), t, font=ff(tn), fill=255, stroke_width=2, stroke_fill=255); im.paste(FT[tn], (0, 0), q); x += ff(tn).getlength(t)
    m = np.asarray(ma, float) / 255; sk = np.clip(np.asarray(ma.filter(ImageFilter.GaussianBlur(14)), float) / 255 * 1.1, 0, .85); al = m + sk * (1 - m); A = np.empty((*m.shape, 4), np.uint8); A[..., :3] = np.asarray(im, float)[..., ::-1] * (m / np.maximum(al, 1e-3))[..., None]; A[..., 3] = al * 255; return A, p, p
def logga():
    im = Image.new("RGBA", (int(logo_width(46)) + 80, 130), (0, 0, 0, 0)); logo(ImageDraw.Draw(im), im, 30, 30, 46, CREAM, FL_CREAM); return np.asarray(im)[..., [2, 1, 0, 3]].copy(), 30, 30
def rader(im, rs, t, start, slut=99., x=80, y=300, dy=None, steg=.16):
    """raderna tonar in och stiger några punkter, inget studs"""
    for i, r in enumerate(rs):
        q = t - start - i * steg
        if q > 0 and t <= slut: k = ut(q / .45); lagg(im, r, x, y + 26 * (1 - k), k * (1 - kl((t - slut + .2) / .2)))
        y += r[0].shape[0] - 60 + (dy if dy is not None else -14)
    return im
def sikte(im, x, y, r, rot, a=1., hop=0.):
    """tunt, exakt sikte"""
    x, y, r = float(x), float(y), max(20., float(r)); d = math.degrees(rot) * .35; P = lambda q: (int(q[0] * 16), int(q[1] * 16)); c = (44, 66, 232); lag = im.copy(); cv2.circle(lag, P((x, y)), int(r * 16), c, 4, cv2.LINE_AA, 4); cv2.circle(lag, P((x, y)), int(r * .62 * 16), c, 2, cv2.LINE_AA, 4)
    for k in range(4): q = math.radians(d) + k * math.pi / 2; cs, sn = math.cos(q), math.sin(q); cv2.line(lag, P((x + cs * r * .30, y + sn * r * .30)), P((x + cs * r * 1.16, y + sn * r * 1.16)), c, 4, cv2.LINE_AA, 4)
    im[:] = cv2.addWeighted(lag, .92, im, .08, 0); return im
def blixt(im, a, col=(255, 255, 255)): return im if a <= .01 else cv2.addWeighted(im, 1 - kl(a * .55), np.full_like(im, (70, 150, 246) if sum(col) > 500 and not col[0] < 226 else col if col[0] == 225 else (30, 60, 200)), kl(a * .55), 0)
v.text, v.rader, v.blixt = text, rader, blixt
import djur
v.agent, v.aventyrare, v.forskare = djur.agent, djur.aventyrare, djur.forskare
def _svart(f):
    """figurerna är bara skuggor: ingen färg, inga ögon"""
    def g(*a, **k): m = f(*a, **k); return m[0], np.full_like(m[1], .01), m[2], m[3], np.zeros(len(m[0]), np.int32)
    return g
if os.environ.get('SVART'): v.agent, v.forskare, v.aventyrare = _svart(v.agent), _svart(v.forskare), _svart(v.aventyrare)
