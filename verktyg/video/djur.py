"""Våra egna figurer, kantiga djur i en fabel: hägern (CIA:s man), valrossen (resans ledare) och bocken (schweizaren).
Få ytor, stora huvuden, breda munnar, avsmalnande lemmar, färgen målad i hörnen. Samma anrop som agent, aventyrare och forskare i varld.py."""
import varld as v
from varld import *
def G(pts, cols, mat=SLAT): return tri(pts, cols, mat)
def kil(sek, col, seg=6, mat=SLAT, e=.85): return loft(sek, col, seg, mat, e, math.pi / seg)
def oga8(p, R, w_, h_, iris, lock=.3, blick=(0, 0), hud="ffffff", bryn=0., k=1):
    """stort målat öga: vitt, iris, pupill, glimt, tungt ögonlock och bryn, på en egen plan yta"""
    t = np.linspace(0, 2 * math.pi, 11)[:-1] + .31; ms = []; f = lambda pts, c, d: ms.append(tri([(x, y, -d) for x, y in pts], c, SLAT)); lo = h_ * (1 - 2 * lock); c = hx(hud); ov = [(w_ * math.cos(a), h_ * math.sin(a)) for a in t]
    f([(x * 1.16, y * 1.16) for x, y in ov], [c * .45] * 10, 0); f([(x, min(y, lo)) for x, y in ov], [hx("ffffff") if y < 0 else hx("cdd4ee") for x, y in ov], .006); ir = min(w_, h_) * .62; ix, iy = blick[0] * w_ * .36, blick[1] * h_ * .3 - h_ * .06; I = hx(iris)
    f([(ix + ir * math.cos(a), min(lo - .002, iy + ir * math.sin(a))) for a in t], [I * (.5 if math.sin(a) > 0 else 1.3) for a in t], .010); f([(ix + ir * .5 * math.cos(a), min(lo - .002, iy + ir * .56 * math.sin(a))) for a in t], ["0c0814"] * 10, .014)
    if lo > iy + ir * .4: f([(ix - ir * .32 + ir * .2 * math.cos(a), iy + ir * .36 + ir * .2 * math.sin(a)) for a in t[::2]], ["ffffff"] * 5, .018)
    if lock > .03: f([(-w_ * 1.1, min(lo, h_ * .2)), (0, lo - .006), (w_ * 1.1, min(lo, h_ * .2)), (w_ * .8, h_ * .95), (0, h_ * 1.14), (-w_ * .8, h_ * .95)], [c * .62, c * .5, c * .62, c, c * 1.1, c], .020)
    b = bryn * k; f([(-w_ * 1.1, h_ * 1.22 + b * w_), (w_ * 1.1, h_ * 1.22 - b * w_), (w_ * 1.0, h_ * 1.50 - b * w_), (-w_ * 1.0, h_ * 1.50 + b * w_)], [c * .22] * 4, .024); return tf(cat(*ms), R, p)
VRID = 0.      # extra vridning på hägerns huvud, så att näbben syns i siluett
def vinghand(c, s=1.):
    """hand som en platt, spetsig vinge med tumme"""
    c = hx(c); return cat(kil([(0, -.26, -.02, .010, .010), (0, -.20, -.02, .070, .026), (0, -.10, 0, .085, .038), (0, .0, 0, .048, .042)], [c * .55, c * .8, c * 1.05, c], 6), kil([(.13, -.15, -.04, .006, .006), (.09, -.09, -.02, .030, .022), (.04, -.02, 0, .034, .030)], [c * .7, c, c], 5))
def fagelfot(c): c = hx(c); return cat(kil([(0, -.16, 0, .036, .036), (0, .04, 0, .034, .034)], [c * .8, c * .7], 5), *[tf(kil([(0, 0, -.34, .004, .004), (0, .02, -.24, .030, .022), (0, .03, 0, .036, .040)], [c * 1.2, c, c * .7], 5), ry(a), (0, -.15, -.01), 1.25) for a in (-.55, 0, .55)], tf(kil([(0, 0, .16, .004, .004), (0, .02, 0, .030, .030)], [c, c * .7], 5), None, (0, -.15, 0)))
def plattfot(c, s=1.): c = hx(c); return kil([(0, -.16, -.16, .15 * s, .27), (0, -.12, -.17, .16 * s, .28), (0, -.03, -.08, .11 * s, .16), (0, .07, 0, .075, .075)], [c * .4, c, c * 1.25, c * .8], 6)
def hornad(x, c): return x
# ---------- hägern
BLA, LJ_, NABB = "6478a8", "dfe6f4", "f0a030"
def _hager(ogon=.55, bryn=.2, mun=0., blick=(0, 0), hatt=True, le=0.):
    b, l, n = hx(BLA), hx(LJ_), hx(NABB); lk = float(np.clip(.44 - ogon * .34, 0, .6)); ms = [kil([(0, -.16, .03, .085, .085), (0, .02, .05, .070, .070), (0, .16, .02, .072, .075), (0, .26, -.02, .10, .11)], [b * .6, l * .9, l, l * .95], 7)]
    ms.append(kil([(0, .20, -.02, .095, .12), (0, .27, -.03, .160, .20), (0, .37, -.02, .190, .225), (0, .47, .01, .165, .19), (0, .54, .03, .09, .10)], [l * .8, l, l, b * 1.05, b * .9], 8)); g = .02 + mun * .16      # huvud
    ov = lambda y0, y1, c1, c2, s: tri([], []) if False else None
    A = [(-.095, .325, -.16), (.095, .325, -.16), (0, .415, -.18)]; T_ = (0, .285, -.80); V, C = [], []      # överkäke: trekantig, lång och vass
    for i in range(3): V.append([A[i], A[(i + 1) % 3], T_]); C.append([n * (1.15 if i else .72), n * (1.15 if i else .72), n * .55])
    B_ = [(-.075, .325, -.16), (.075, .325, -.16), (0, .265, -.14)]; U = (0, .262 - g * 1.6, -.70)
    for i in range(3): V.append([B_[i], B_[(i + 1) % 3], U]); C.append([n * .62, n * .62, n * .40])
    V = np.array(V, float); no = np.cross(V[:, 1] - V[:, 0], V[:, 2] - V[:, 0]); ce = np.array([0, .31, -.42]); no = np.where(((V.mean(1) - ce) * no).sum(-1)[:, None] < 0, -no, no); no /= np.linalg.norm(no, axis=1)[:, None] + 1e-9; ms.append((V, np.array(C), np.repeat(no[:, None], 3, 1), V * 1., np.zeros(len(V), np.int32)))
    if mun > .15: ms.append(tri([(-.06, .328, -.17), (.06, .328, -.17), (0, .285, -.46)], ["5a1020", "5a1020", "c84858"], SLAT))
    for k in (-1, 1): ms.append(oga8((k * .115, .405, -.170), ry(-k * .42) @ rx(.06), .072, .086, "f2c230", lk, blick, b, bryn, k))
    for i, (a, L_) in enumerate(((.30, .40), (.05, .46), (-.2, .34))): ms.append(tf(tri([(-.035, 0, 0), (.035, 0, 0), (.01, -.02, L_)], [b * .5, b * .5, b * .25], SLAT, .012), ry(a * .4) @ rx(-.35 + a), (0, .46, .14)))      # tofs
    if hatt: ms.append(tf(HATT, rx(.10), (0, .455, .015), .74))
    return cat(*ms)
_HC = {}
def agent(gang=0., steg=0., bojd=0., vand=0., nick=0., armar=None, hatt=True, vaska=True, rockv=False, hopp=0., tryck=1., glas=None, **an):
    """CIA:s man: hägern i rock och hatt"""
    c = math.cos(gang); ms = []; lyft = abs(c) * .06 * steg; an = {**dict(ogon=.55, bryn=.2, mun=0.), **an}; fot = v._MEMO.setdefault("ff", fagelfot("d88a28")); hd = v._MEMO.setdefault("vh", vinghand(BLA))
    for k, f in ((-1, 0), (1, math.pi)): q = math.sin(gang + f) * steg; kn = max(0, math.cos(gang + f)) * 1.3 * steg; ms.append(tf(_lem2(rx(q * .80 + kn * .45), rx(-kn), .30, .30, .070, .040, .034, "d88a28", tf(fot, rx(kn * .45 - q * .5))), None, (k * .115, .77, 0)))
    kp = v.AGK[0].copy(); ned = np.clip((.98 - kp[..., 1]) / .45, 0, 1)
    for k, f in ((-1, 0), (1, math.pi)): a_ = math.sin(gang + f) * steg * .80 + max(0, math.cos(gang + f)) * .58 * steg; fram = kp[..., 2] < 0 if a_ > 0 else kp[..., 2] > 0; kp[..., 2] -= math.sin(a_) * .46 * ned * fram * np.clip(.5 + k * kp[..., 0] / .22, 0, 1)
    ov = [(kp, *v.AGK[1:])]
    for k, f in ((-1, math.pi), (1, 0)): q = math.sin(gang + f) * steg * .7; R1, R2 = (rx(q) @ rz(k * .12), rx(.35 + .35 * steg)) if armar is None else armar[(k + 1) // 2]; h_ = hd if k == 1 else tf(hd, np.diag([-1., 1, 1])); ov.append(tf(_lem2(R1, R2, .36, .34, .100, .070, .086, "e8e8fa" if rockv else "d08426", cat(h_, tf(VASKA, t=(0, -.05, 0), s=1.12)) if vaska and k == 1 else h_), None, (k * .325, 1.38, 0)))
    if rockv: k_ = ov[0][1]; w_ = (ov[0][4] == TYG)[:, None, None]; gr = k_ @ np.array([.30, .59, .11]); ov[0] = (ov[0][0], np.where(w_, gr[..., None] * np.array([1.62, 1.64, 1.90]), k_), *ov[0][2:])
    ov.append(tf(_hager(hatt=hatt, **an), ry(vand + VRID) @ rx(nick + bojd * .8), (0, 1.58, -.01), 1.42)); hv = np.array([0, .75, 0]); o = cat(*ov); o = tf(tf(o, t=-hv), rx(-bojd), hv); m = cat(o, *ms); return (m[0] * [2 - tryck, tryck, 2 - tryck] + [0, .165 + lyft + hopp, 0], *m[1:])
def _lem2(R1, R2, l1, l2, r1, r2, r3, col, slut, col2=None):
    """arm eller ben med sex sidor och tydliga kanter"""
    c = hx(col); c2 = c if col2 is None else hx(col2); a = kil([(0, -l1, 0, r2, r2), (0, -l1 * .4, 0, (r1 + r2) * .52, (r1 + r2) * .54), (0, .02, 0, r1, r1), (0, .08, 0, r1 * .6, r1 * .6)], [c * [.60, .54, .74], c * .88, c * 1.08, c * 1.1], 6); b = kil([(0, -l2, 0, r3, r3), (0, -l2 * .35, 0, (r2 + r3) * .50, (r2 + r3) * .50), (0, .03, 0, r2, r2)], [c2 * [.58, .52, .72], c2 * .85, c2], 6); return tf(cat(a, tf(cat(b, tf(slut, t=(0, -l2, 0))), R2, (0, -l1, 0))), R1)
# ---------- valrossen
def aventyrare(t=0., armar=None, ben=None, ogon=1., bryn=-.2, mun=.5, le=1., blick=(0, 0)):
    """resans ledare: valross i tropikhjälm"""
    h_, d, m_ = hx("a86848"), hx("6a3838"), hx("d8a888"); k0 = hx("c4a05c"); ms = [kil([(0, .42, 0, .30, .28), (0, .56, -.02, .44, .40), (0, .80, -.05, .50, .47), (0, 1.02, -.03, .43, .38), (0, 1.22, .02, .33, .27), (0, 1.36, .03, .22, .19)], [k0 * [.4, .34, .5], k0 * .72, k0, k0 * 1.05, k0 * 1.12, h_], 8), kil([(0, .66, -.03, .515, .485), (0, .77, -.045, .535, .505)], ["2c140e", "8a5028"], 8), G([(-.07, .65, -.53), (.07, .65, -.53), (.07, .78, -.555), (-.07, .78, -.555)], ["a86018", "a86018", "ffe08a", "ffe08a"])]
    hd = v._MEMO.setdefault("vv", vinghand("a86848")); ft = v._MEMO.setdefault("pf", plattfot("7a4430", 1.15))
    for k in (-1, 1): B1, B2 = (rx(0), rx(0)) if ben is None else ben[(k + 1) // 2]; ms.append(tf(_lem2(B1, B2, .20, .20, .17, .12, .095, "8a7038", ft, "a86848"), None, (k * .20, .57, 0))); R1, R2 = (rx(.1) @ rz(k * .4), rx(.4)) if armar is None else armar[(k + 1) // 2]; ms.append(tf(_lem2(R1, R2, .30, .28, .125, .095, .080, "ccaa66", hd if k == 1 else tf(hd, np.diag([-1., 1, 1])), "a86848"), None, (k * .40, 1.16, 0)))
    lk = float(np.clip(.40 - ogon * .34, 0, .6)); H_ = [kil([(0, .0, .03, .22, .21), (0, .12, .0, .31, .29), (0, .27, .0, .315, .29), (0, .40, .02, .24, .23), (0, .47, .03, .13, .13)], [d, h_ * .9, h_, h_ * 1.1, h_], 8)]; g = mun * .13
    H_ += [kil([(k * .10, .075, -.27, .115, .10), (k * .11, .14, -.31, .155, .13), (k * .10, .22, -.27, .10, .09)], [m_ * .7, m_, m_ * 1.08], 7) for k in (-1, 1)] + [kil([(0, .20, -.36, .055, .04), (0, .245, -.34, .075, .05), (0, .28, -.29, .04, .04)], ["3a1c20", "5a2c30", "7a4444"], 6), kil([(0, -.02 - g, -.20, .13, .09), (0, .05 - g * .4, -.24, .17, .11)], [h_ * .8, h_ * .9], 7)]
    if mun > .15: H_.append(tri([(-.15, .085, -.30), (.15, .085, -.30), (.10, .04 - g, -.335), (-.10, .04 - g, -.335)], ["5a1020", "5a1020", "c84858", "c84858"], SLAT))
    H_ += [tf(kil([(0, -.36, -.04, .004, .004), (0, -.20, -.02, .030, .030), (0, 0, 0, .046, .044)], ["ffffff", "fff4d8", "e8d0a0"], 6), rz(k * .10), (k * .095, .09, -.36)) for k in (-1, 1)] + [tf(tri([(0, -.012, 0), (k * .30, y_, .10), (0, .012, 0)][::k], [m_ * .5, m_ * .3, m_ * .5], SLAT, .006), None, (k * .14, .13 + .03 * i, -.38)) for k in (-1, 1) for i, y_ in enumerate((-.10, -.02, .07))]
    H_ += [oga8((k * .125, .315, -.262), ry(-k * .32) @ rx(-.10), .070, .080, "4a90d8", lk, blick, h_, bryn, k) for k in (-1, 1)]; hj = v._MEMO.setdefault("hj", cat(lat([(0, 0), (.27, 0), (.42, -.06), (.41, -.03), (.28, .03), (.25, .05)], 10, lambda q, A: np.array([k0 * .4, k0 * .5, k0 * .8, k0 * 1.3, k0 * 1.1, k0])[np.rint(q[:, 0] * 5).astype(int)][:, None] * np.ones(3)), lat([(.27, .02), (.265, .13), (.20, .25), (.08, .31), (0, .32)], 10, lambda q, A: fm(k0 * .85, k0 * 1.35, q)), lat([(.278, .03), (.276, .085)], 10, lambda q, A: fm("5a1c1c", "a83a2c", q)))); H_.append(tf(hj, rx(.08), (0, .40, .03), .92)); ms.append(tf(cat(*H_), rx(.03 * math.sin(t * 8)), (0, 1.31, -.02), 1.30)); return cat(*ms)
# ---------- bocken
def forskare(t=0., armar=None, ogon=1., bryn=-.2, mun=.4, le=1., blick=(0, 0)):
    """schweizaren: en bock i vit rock"""
    r_ = hx("f0f0fc"); d = r_ * [.46, .46, .72]; p = hx("e8dcc4"); ms = [kil([(0, .26, 0, .36, .33), (0, .32, 0, .39, .36), (0, .56, -.03, .40, .37), (0, .84, -.03, .35, .31), (0, 1.06, 0, .27, .22), (0, 1.20, .02, .13, .12)], [d * .8, d, mx(d, r_, .6), r_ * .92, r_, p], 8)] + [tri([(0, 1.10, -.235), (k * .13, 1.17, -.225), (k * .13, 1.03, -.225)][::k], ["8a1830", "ff5a6a", "ff5a6a"], SLAT, .014) for k in (-1, 1)] + [tf(klot(.026, "3a58c0", SLAT, 5, 3), t=(.05, y, z)) for y, z in ((.50, -.41), (.68, -.40), (.86, -.36))]
    hd = v._MEMO.setdefault("bh", vinghand("d8c8a8")); ft = v._MEMO.setdefault("bf", plattfot("3a2a28", .8))
    for k in (-1, 1): ms.append(tf(_lem2(rx(0), rx(0), .15, .14, .09, .07, .06, "d8c8a8", ft), None, (k * .16, .44, 0))); R1, R2 = (rx(.1) @ rz(k * .3), rx(.4)) if armar is None else armar[(k + 1) // 2]; ms.append(tf(_lem2(R1, R2, .27, .25, .10, .075, .085, "e6e6f8", hd if k == 1 else tf(hd, np.diag([-1., 1, 1]))), None, (k * .29, 1.03, 0)))
    lk = float(np.clip(.40 - ogon * .34, 0, .6)); g = mun * .10; H_ = [kil([(0, .02, .03, .14, .14), (0, .14, .02, .20, .20), (0, .28, .02, .225, .215), (0, .40, .03, .17, .17), (0, .46, .04, .08, .08)], [p * .7, p * .95, p, p * 1.06, p], 8), tf(kil([(0, 0, 0, .13, .13), (0, .14, .0, .125, .115), (0, .27, .01, .105, .085), (0, .32, .015, .06, .05)], [p * .95, p * 1.02, p * 1.08, "c89080"], 7), rx(-math.pi / 2 - .30), (0, .20, -.10)), tf(kil([(0, 0, 0, .10, .08), (0, .20, 0, .09, .05), (0, .25, 0, .05, .03)], [p * .7, p * .75, p * .7], 6), rx(-math.pi / 2 - .42 - g * 3), (0, .10, -.10))]
    H_.append(tf(kil([(0, -.34, -.03, .004, .004), (0, -.20, 0, .055, .040), (0, 0, 0, .080, .055)], ["fffff4", p * 1.1, p * .95], 5), rx(-.12), (0, .02 - g, -.26)))      # skägg
    for k in (-1, 1): H_ += [cat(*[ror((k * a0, b0, c0), (k * a1, b1, c1), r0, lambda q, A, i=i: fm(hx("5a4030") * (.8 + .12 * i), hx("a88860") * (.8 + .12 * i), q), SLAT, 6, r1) for i, ((a0, b0, c0, r0), (a1, b1, c1, r1)) in enumerate(zip(HO[:-1], HO[1:]))]), tf(kil([(0, 0, 0, .012, .03), (0, .10, 0, .025, .065), (0, .26, 0, .004, .006)], [p * .7, p * .9, p], 5), rz(-k * 1.95), (k * .19, .30, .05)), oga8((k * .115, .315, -.170), ry(-k * .45) @ rx(-.05), .066, .078, "58a8e8", lk, blick, p, bryn, k)]
    ms.append(tf(cat(*H_), rx(.03 * math.sin(t * 9)), (0, 1.15, 0), 1.42)); return cat(*ms)
HO = [(.09, .40, .02, .058), (.13, .56, .07, .048), (.20, .68, .19, .036), (.29, .70, .32, .022), (.36, .62, .40, .004)]
v._MEMO = {}
# ---------- små hälsningar till den gamla skolan: ädelstenar, en eldfluga och en drake långt borta. Egna former
def adelsten(farg, s_=1.):
    c = hx(farg); return tf(lat([(0, -.5), (.40, .05), (.30, .26), (0, .27)], 6, lambda k, A: np.array([c * .5, c, c * 1.4, c * 1.7])[np.rint(k[:, 0] * 3).astype(int)][:, None] * (.75 + .35 * np.cos(A * 3))[..., None], 19 if BIO else SLAT), None, (0, 0, 0), s_)
def eldfluga(b, t, p, s_=1.):
    """en liten eldfluga som håller sig nära honom"""
    p = np.asarray(p, float) + [.10 * math.sin(t * 2.3) + .03 * math.sin(t * 7.1), .10 * math.sin(t * 3.1 + 1), .08 * math.cos(t * 1.9)]; f_ = .55 * math.sin(t * 46); c = np.array([1., .80, .34]); b.glod(p, .34 * s_, c, .55 + .12 * math.sin(t * 9), 10); b.glod(p, .085 * s_, c, 2.4, 8)
    for k in (-1, 1): r_, u_ = b.r * k, b.u; q = math.cos(f_), math.sin(f_); d = (r_ * q[0] + u_ * (.45 + q[1])) * .15 * s_; e = (r_ * q[0] * .8 + u_ * (.05 + q[1] * .8)) * .13 * s_; b.A.append((np.array([[p, p + d, p + e]]), np.array([[c * .9, c * .35, c * .35]])))
def drake(t, s_=1.):
    """en drake på långt håll: lång hals, breda vingar, sakta slag"""
    c = hx("1a1014"); sl = .42 * math.sin(t * 4.2); ms = [kil([(0, -1.2, 0, .02, .02), (0, -.5, 0, .10, .09), (0, .1, 0, .17, .15), (0, .55, 0, .11, .10), (0, .95, .10, .06, .06), (0, 1.25, .16, .075, .08), (0, 1.52, .13, .012, .014)], [c] * 7, 6)]
    for k in (-1, 1): z = lambda q: q * math.sin(sl + .25) ; ms += [tri([(0, .42, 0), (k * .75, .62, z(.75)), (k * 1.65, .18, z(1.5)), (k * 1.18, -.08, z(1.1)), (k * .95, .08, z(.9)), (k * .62, -.22, z(.6)), (k * .42, -.05, z(.4)), (0, -.25, 0)][::k], [c] * 8, SLAT, .012), tri([(k * .05, 1.22, .2), (k * .10, 1.02, .42), (k * .02, 1.14, .24)][::k], [c] * 3, SLAT, .01)]
    ms.append(tri([(-.12, -1.22, 0), (0, -1.46, 0), (.12, -1.22, 0), (0, -1.12, 0)], [c] * 4, SLAT, .01)); return tf(cat(*ms), rx(math.pi / 2), (0, 0, 0), s_)
