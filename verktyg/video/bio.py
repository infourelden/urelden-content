"""Filmläget: tar över ritningen från varld.py när miljövariabeln BIO är satt. Samma scener, samma klipp, men ljuset räknas ut per bildpunkt.
Tio inställningar: displacement, normalkartor, råhet, skuggning i vrår, mjuka skuggor, ljus genom tunna ytor, dimma, skärpedjup, rörelseoskärpa, glöd."""
import varld as v
from varld import *
from PIL import ImageFilter
HAR = os.path.dirname(os.path.abspath(__file__))
_so = os.path.join(tempfile.gettempdir(), "bio.so")
if not os.path.exists(_so) or os.path.getmtime(_so) < max(os.path.getmtime(f"{HAR}/{f}") for f in ("bio.c", "varld.c")):
    subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-shared", "-fPIC", "-w", f"{HAR}/bio.c", "-o", _so + str(os.getpid()), "-lm"], check=True); os.replace(_so + str(os.getpid()), _so)
_p, _f = v._p, v._f; B = ctypes.CDLL(_so); FJALL = 17; NM = 20; w, h = v.w, v.h
# per material: brusets frekvens, höjd, texturens höjd, genomlysning, naturton rgb, hur mycket den tar över   +  råhet
_MP = {0: (26, .0010, 0, .12, 1, 1, 1, 0, .48), 1: (5.5, .050, .03, 0, .82, .96, .42, .80, .92), 2: (2.2, .110, .05, 0, 1.25, 1.02, .78, .86, .80), 3: (9, .010, .050, 0, 1.12, 1.0, .84, .72, .55), 4: (7, .010, .035, .85, 1, 1, 1, 0, .30), 5: (7, .022, .02, 0, 1.2, .95, .7, .7, .80), 6: (18, .0030, .004, .10, 1, 1, 1, 0, .85),
       7: (1, 1, 0, 0, .18, 1.25, 1.35, .75, .07), 8: (9, .030, .02, .45, .70, 1.0, .42, .45, .80), 9: (16, .018, .03, .15, 1.15, 1, .7, .4, .90), 10: (8, .004, .02, .7, 1, 1, 1, 0, .60), 11: (3, .02, 0, .5, 1, 1, 1, 0, .35), 12: (6, .010, .045, 0, 1.1, 1, .86, .55, .70), 13: (8, .007, .012, 0, 1.1, 1.02, .86, .45, .38),
       14: (1, 0, 0, 0, 1, 1, 1, 0, 1), 15: (3.2, .050, 0, 0, 1.18, 1.0, .70, .55, .90), 16: (6, 0, 0, .8, .85, 1.0, .30, .6, .7), 19: (1, 0, 0, .9, 1, 1, 1, 0, .16), 18: (4, .035, 0, 0, 1.15, 1.0, .82, .80, .75), 17: (.55, .50, 0, 0, 1.1, 1.02, .92, .62, .85)}
MP = np.zeros(NM * 9, np.float32)
for k, q in _MP.items(): MP[8 * k:8 * k + 8] = q[:8]; MP[8 * NM + k] = q[8]
KASTAR = np.zeros(NM, bool); KASTAR[[0, 2, 4, 5, 6, 8, 9, 10, 12, 13, 16, 18]] = True
lin = lambda c: np.maximum(np.asarray(c, float), 0) ** 2.2
_him, _sta = {}, {}
def _lut(m):
    """himlens övertoning ur den målade himlen, 16 steg från horisont till topp, dragen mot en riktig himmel"""
    if id(m) not in _him:
        p = m[0].reshape(-1, 3); e = p[:, 1] / np.linalg.norm(p, axis=1); c = m[1].reshape(-1, 3); g = np.linspace(0, 1, 16); L_ = np.array([(c * (k := np.exp(-((e - q) / .07) ** 2) + 1e-9)[:, None]).sum(0) / k.sum() for q in g]); lu = L_ @ [.3, .59, .11]; L_ = lu[:, None] + (L_ - lu[:, None]) * .92; _him[id(m)] = (np.ascontiguousarray(lin(L_), np.float32), lu[0] < .45, m, lu[0])
    return _him[id(m)][:2]
class Bio(Bild):
    ELD = False; SKIVA = .27; EXP = 1.; KVAR = .12; DIS = 1.; FIGUR = .30; KROK = None; SVAMPGLOD = 0.; MALAD = 0.; NATTSTIL = False; EFTER = None; LAMPOR = (); FOKUS = None; SKARPA = 1.; LYFT = .02; ramnr = 0; sub = 0; himm = None
    def __init__(s, pos, mal, roll=0., f=1.5, dimma=("ff9a6a", .004, 20), ljus=((.4, .6, -.5), "ffe2b0", "8f86c8"), fokus=None, radie=16., t=0.):
        Bild.__init__(s, pos, mal, roll, f, dimma, ljus, fokus, radie, t); s.mal, s.lj = np.array(mal, float), ljus; s.lampor = []; s.bfok = None; s.tk = None
    def himmel(s, m, vrid=0.):
        s.himm = m
        if s.MALAD: s.M.insert(0, (tf(m, ry(vrid), s.pos), True))      # den målade himlen: utdragna trianglar med färgen i hörnen
        return s
    def rita(s, m, skugga=False): s.M.append((m, True)); return s
    def _mat(s, ib): q = np.empty((h, w), np.uint8); B.matr(_p(ib), _p(q), w * h); return q if (w, h) == (W, H) else cv2.resize(q, (W, H), interpolation=cv2.INTER_NEAREST)
    def klar(s, blom=.55):
        if s.KROK is not None: s.KROK(s)
        inne = s.himm is None; sk, natt = (np.zeros((16, 3), np.float32) + lin(hx(s.lj[2])).astype(np.float32) * .25, False) if inne else _lut(s.himm)
        if s.NATTSTIL and not inne: natt = True; g_ = np.linspace(0, 1, 16)[:, None]; sk = np.ascontiguousarray(lin(hx('2a5a86') * (1 - g_) ** 1.6 + hx('0c1a3c') * (1 - (1 - g_) ** 1.6)) * 1.15, np.float32)
        l = np.array(s.lj[0], float)
        if not inne and not natt: l = np.array([l[0] * 1.0, l[1] * .62, -l[2]])      # motljus: solen framför oss, så att kanter och tunna ytor lyser
        if natt: l = np.array([-.42, .52, .74])
        l /= np.linalg.norm(l); sol = lin(hx(s.lj[1])); sol = sol / sol.max()
        if natt: sol = np.array([.55, .68, 1.]) * .55
        elif not inne: sol = sol * [5.2, 4.4, 3.5]
        else: sol = sol * 2.6
        if s.ELD and not inne: natt = False; q = s.mal - s.pos; q = q / np.linalg.norm(q); l = q + [0, s.LYFT, 0]; l /= np.linalg.norm(l); sol = np.array([1., .62, .32]) * 5.0; sk = np.ascontiguousarray(np.linspace(1, 0, 16)[:, None] ** 2 * np.array([.20, .11, .05]) * s.DIS, np.float32)
        if s.ELD and inne: sol = np.array([1., .6, .3]) * .22; sk = sk * 0
        am = lin(hx(s.lj[2])) * (1. if inne else .6); L6 = np.array([*l, *sol, *am], np.float32); a = np.cross([0, 1, .01], l); a /= np.linalg.norm(a); b = np.cross(l, a); fh = s.fw * [1, 0, 1]; fh /= np.linalg.norm(fh) + 1e-6; ra = 11. if inne else 30.; ce = s.mal if inne else s.pos + fh * 20; stp = ra * 2 / SM; ce = a * round(float(ce @ a) / stp) * stp + b * round(float(ce @ b) / stp) * stp + l * (ce @ l); lm = np.array([*a, *b, *l, *ce, ra, 0], np.float32)
        jx, jy = ((.25, -.25), (-.25, .25), (.25, .25), (-.25, -.25))[s.sub % 4]; fw = s.fw + s.r * jx * 2 / (w * s.f) + s.u * jy * 2 / (w * s.f); cam = np.concatenate([s.pos, s.r, s.u, fw, [s.f]]).astype(np.float32); f = s.f * w / 2
        zb = np.zeros((h, w), np.float32); ib = np.full((h, w), -1, np.int32); sm = np.full((SM, SM), -1e9, np.float32); fb = np.zeros((h, w, 3), np.float32); nb = np.zeros((h, w, 3), np.float32); B.ny(); k32 = lambda q: np.ascontiguousarray(q, np.float32)
        for m, _ in s.M:
            q = _sta.get(id(m)) if len(m[0]) > 2500 else None
            if q is None:
                ka = KASTAR[m[4]]; q = (k32(m[0]), k32(m[1]), k32(m[2]), k32(m[3]), np.ascontiguousarray(m[4], np.int32), k32(m[0][ka]), m)
                if len(m[0]) > 2500 and len(_sta) < 24: _sta[id(m)] = q
            B.geo2(_p(q[0]), _p(q[1]), _p(q[2]), _p(q[3]), _p(q[4]), len(q[0]), _p(cam), w, h, _p(zb), _p(ib)); len(q[5]) and B.skugga(_p(q[5]), len(q[5]), _p(lm), _p(sm), SM)
        if s.ELD and not inne and s.tk is None: s.tk = .015
        la = np.ascontiguousarray(s.lampor if s.lampor else np.zeros((1, 7)), np.float32); tk = s.tk if s.tk is not None else (.003 if inne else .011 if natt else .0085 * float(np.clip(.62 / _him[id(s.himm)][3], .5, 1))); par = np.array([inne, natt, tk, s.t, len(s.lampor), s.sub * 2.1 + s.ramnr * 1.3, 1., s.ELD, s.SKIVA, s.FIGUR, s.SVAMPGLOD, 0. if s.ELD else s.MALAD], np.float32); ca = (_p(cam),)
        B.bild2(_p(fb), _p(nb), w, h, _p(cam), _p(L6), _p(zb), _p(ib), _p(sm), SM, _p(lm), _p(TEX), TS, _p(TSK), _p(MP), _p(sk), _p(la), _p(par))
        w2, h2 = w // 2, h // 2; ao = np.empty((h2, w2), np.float32); B.vra(_p(zb), _p(nb), w, h, _f(f), _p(cam), _p(ao), w2, h2, _f(s.sub * 1.7)); ao = cv2.resize(cv2.GaussianBlur(ao, (0, 0), 1.6), (w, h), interpolation=cv2.INTER_LINEAR)
        w4, h4 = w // 4, h // 4; vo = np.empty((h4, w4, 4), np.float32); B.dis(_p(zb), w, h, _p(cam), _p(L6), _p(sm), SM, _p(lm), _p(sk), _p(par), _p(vo), w4, h4, _p(la)); vo = np.ascontiguousarray(cv2.resize(cv2.GaussianBlur(vo, (0, 0), 1.8), (w, h), interpolation=cv2.INTER_LINEAR)); hm = (zb < 2e-4) if s.MALAD and not s.ELD and not inne else None; hk = fb[hm] if hm is not None else None; B.blanda(_p(fb), _p(vo), _p(ao), w * h)
        if hm is not None: fb[hm] = hk * .86 + fb[hm] * .14      # den målade himlen ska synas, inte dränkas i dimman
        if s.ELD and not inne: s.glodkorn()
        if s.A: V_, c = k32(np.concatenate([q[0] for q in s.A])), k32(np.concatenate([q[1] for q in s.A]) ** 1.6 * 1.7); g0 = np.zeros(5, np.float32); B.ljus(_p(V_), _p(c), len(V_), _p(cam), _p(g0), _p(fb), _p(zb), w, h, 0)
        # skärpedjup
        zf = float((s.mal - s.pos) @ s.fw) if s.bfok is None else s.bfok; co = np.empty((h, w), np.float32); B.suddmatt(_p(zb), _p(co), w * h, _f(zf), _f(.48 * s.SKARPA)); co = cv2.GaussianBlur(cv2.dilate(cv2.resize(co, (w4, h4), interpolation=cv2.INTER_AREA), np.ones((3, 3))), (0, 0), 2); co = np.ascontiguousarray(cv2.resize(co, (w, h))); kv = cv2.resize(fb, (w2, h2), interpolation=cv2.INTER_AREA); b1 = np.ascontiguousarray(cv2.resize(cv2.GaussianBlur(kv, (0, 0), 2.0), (w, h))); b2 = np.ascontiguousarray(cv2.resize(cv2.GaussianBlur(cv2.resize(kv, (w4, h4), interpolation=cv2.INTER_AREA), (0, 0), 3.4), (w, h))); hk = fb[hm] if hm is not None else None; B.djup(_p(fb), _p(b1), _p(b2), _p(co), w * h)
        if hm is not None: fb[hm] = hk
        # glöd och exponering
        li = cv2.resize(fb, (w // 8, h // 8), interpolation=cv2.INTER_AREA); lu = li @ np.array([.3, .59, .11], np.float32); mi = lu[h // 24:]; ex = float(np.clip(.205 / np.exp(np.log(mi + .004).mean()), .45, 1.5 if natt else 4.5)) ** .85 * (.62 if natt else 1.); ex = s.EXP if s.ELD else ex; tr = 1.05 / ex; bl = li * (np.clip(lu - tr, 0, 6) / np.maximum(lu, 1e-3))[..., None]; bl = sum(k * cv2.GaussianBlur(bl, (0, 0), q) for q, k in ((2, .30), (6, .22), (18, .16))); fb += cv2.resize(bl, (w, h)); fb = np.ascontiguousarray(fb)
        if s.ELD: o = np.empty((h, w, 3), np.uint8); B.ton3(_p(fb), _p(o), w, h, _f(s.EXP), s.ramnr * 4 + s.sub, _f(s.KVAR)); return o if (w, h) == (W, H) else cv2.resize(o, (W, H), interpolation=cv2.INTER_AREA)
        o = np.empty((h, w, 3), np.uint8); B.ton2(_p(fb), _p(o), w, h, _f(ex), s.ramnr * 4 + s.sub); o = o if (w, h) == (W, H) else cv2.resize(o, (W, H), interpolation=cv2.INTER_AREA); return o if s.EFTER is None else s.EFTER(o, 1 / np.maximum(zb, 1e-4), nb, s._mat(ib))
FT = {0: "ffffff", 1: "ffc458", 2: "ffc458", 3: "a8d86a", 4: "ff6248"}
def text(delar, st, bredd=850):
    """filmens text: ren, vit, med en mjuk skugga"""
    st = int(st * .88); f = tt(st, 800); b = sum(f.getlength(t) for t, _ in delar)
    if b > bredd: return text(delar, int(st / .88 * bredd / b) - 1, bredd)
    a, d = f.getmetrics(); p = 30; st_ = (int(b) + 2 * p, a + d + 2 * p); ma = Image.new("L", st_, 0); x = p; im = Image.new("RGB", st_, (0, 0, 0))
    for t, tn in delar: ImageDraw.Draw(ma).text((x, p), t, font=f, fill=255); q = Image.new("L", st_, 0); ImageDraw.Draw(q).text((x, p), t, font=f, fill=255, stroke_width=2, stroke_fill=255); im.paste(tuple(int(i * 255) for i in hx(FT[tn])), (0, 0), q); x += f.getlength(t)
    m = np.asarray(ma, float) / 255; sk = np.clip(np.asarray(ma.filter(ImageFilter.GaussianBlur(9)), float) / 255 * .75 + np.roll(np.asarray(ma.filter(ImageFilter.GaussianBlur(3)), float) / 255, 3, 0) * .55, 0, .85); A = np.empty((*m.shape, 4), np.uint8); al = m + sk * (1 - m); A[..., :3] = (np.asarray(im, float)[..., ::-1] * (m / np.maximum(al, 1e-3))[..., None]); A[..., 3] = al * 255; return A, p, p
def gran(hojd, a="1f7a6b", b="5fd08a", n=13, seg=22):
    """tätare gran: många tunna, taggiga, hängande lager"""
    a, b = hx("16301c"), hx("5c7c38"); R = np.random.default_rng(int(hojd * 97)); ms = [loft([(0, -.4, 0, .055 * hojd, .055 * hojd), (0, .3 * hojd, 0, .030 * hojd, .030 * hojd), (0, .96 * hojd, 0, .004 * hojd, .004 * hojd)], ["2c1c14", "4a3424", "3a2a1c"], 6, TRA)]
    for i in range(n): q = i / (n - 1); r = hojd * (.235 * (1 - q) ** .82 + .018) * R.uniform(.88, 1.1); y = hojd * (.12 + .82 * q); l = hojd * .115 * (1.25 - .5 * q); f0 = R.uniform(0, 6); ms.append(lat([(r * .15, y + l * .30), (r * .62, y - l * .04), (r, y - l * .55), (r * .55, y + l * .22), (0, y + l * .95)], seg, lambda k, A: np.array([a * .35, a * .6, mx(a, b, .9), mx(a, b, .45), mx(a, b, .3)])[np.rint(k[:, 0] * 4).astype(int)][:, None] * (1 + .25 * np.cos(A * 5 + f0))[..., None], BARR, lambda r_, y_, A, f0=f0, l=l: (r_ * (1 + .24 * np.cos(A * seg / 2) + .14 * np.sin(A * 3 + f0)), y_ - .16 * l * np.cos(A * seg / 2) + .15 * l * np.sin(A * 2 + f0)), lambda k, A: np.stack([A * 1.4, k * 2, k], -1), f0))
    return cat(*ms)
def sten(r, col="9a86b8", s=1, _g=v.sten): m = _g(r, col, s); return (*m[:4], np.full(len(m[0]), 18, np.int32))
v.sten = sten; v.Bild, v.text, v.gran, v.TATHET, v.BERGMAT, v.BIO, v.BioK = Bio, text, gran, 34, FJALL, True, Bio
