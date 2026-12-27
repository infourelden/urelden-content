"""Målade himlar i den gamla skolan: ett klot av trianglar där färgen bara finns i hörnen. Egna kompositioner.
Molnen räknas ut på ett plan högt ovanför, så att strimmorna samlas tätt vid horisonten och sveper uppåt åt sidorna. Berg långt bort målas i himlens egna toner."""
from varld import *
import bio
MANE = {}
def mane(b, az, el, r_, c1, c2):
    """en rund skiva i bildens eget plan, så att månen är rund hur kameran än lutar"""
    p = np.array([math.cos(el) * math.sin(az), math.sin(el), math.cos(el) * math.cos(az)]) * 390; r_ = r_ * float(p @ b.fw) / 390; an = np.linspace(0, 2 * math.pi, 33); c1, c2 = hx(c1) * 1.9, hx(c2) * 1.7; rand = p + r_ * (np.cos(an)[:, None] * b.r + np.sin(an)[:, None] * b.u); k = (.5 + .5 * np.cos(an - 2.2))[:, None]; cr = c1 * k + c2 * (1 - k)
    T = np.stack([np.tile(p, (32, 1)), rand[:-1], rand[1:]], 1); C = np.stack([np.tile(c1, (32, 1)), cr[:-1], cr[1:]], 1); return T + b.pos, C, T * 0 + [0, 1, 0], T * 0, np.full(32, LYS, np.int32)
def _himmel(s, m, vrid=0., _f=bio.Bio.himmel):
    _f(s, m, vrid)
    if s.MALAD:
        for q in MANE.get(id(m), ()): s.M.insert(1, (mane(s, q[0] + vrid, *q[1:]), True))
    return s
bio.Bio.himmel = _himmel
def malad(farger, moln, skugga, berg=None, s=1, tat=.5, band=(.03, .50), vind=.25, stjarnor=0, manar=(), glans=None, drag=1., natt=False):
    """farger = nerifrån och upp. moln = ljus kant, skugga = molnens baksida, berg = färg eller None, glans = (sida, höjd, storlek, färg) för solen eller månskenet"""
    R = np.random.default_rng(s); F_ = np.array([hx(c) for c in farger]); K = np.linspace(0, 1, len(F_)) ** 1.35; nk = 132; e = np.concatenate([[-.35, -.10], np.linspace(-.02, .16, 24), np.linspace(.18, .62, 26), np.linspace(.68, 1.5, 11)]); a = np.linspace(-math.pi, math.pi, nk + 1); A, E = np.meshgrid(a, e); st = np.gradient(e)[:, None]; J, J2 = R.uniform(-1, 1, A.shape), R.uniform(-1, 1, A.shape); J[:, -1], J2[:, -1] = J[:, 0], J2[:, 0]; A2 = A + J * .012 + (np.arange(len(e)) % 2)[:, None] * math.pi / nk; E2 = E + J2 * st * .32
    C = np.stack([np.interp(np.clip(E2, 0, 1.2) / 1.2, K, F_[:, j]) for j in range(3)], -1); C *= (1 + .10 * np.sin(A2 * 2 + s))[..., None] ; h_ = 1 / np.tan(np.clip(E2, .015, 1.5) + .045); X, Z = np.sin(A2) * h_, np.cos(A2) * h_; X, Z = X + vind * Z, Z      # plan ovanför oss
    L_ = np.log(np.maximum(E2, -.03) + .09) - .62 * np.clip(np.abs(A2), 0, 1.5) ** 1.7; lut_ = vind * A2      # strimmorna är täta vid horisonten och svänger uppåt åt sidorna
    w_ = brus(A2 * 1.3 + s * 7 + 20, L_ * 1.1 + 13, 2); f1 = brus(A2 * 1.7 + w_ * 1.5 * drag + s + 20, L_ * 4.2 + lut_ + w_ * 3.2 + s * 3 + 40, 4); f2 = brus(A2 * 4.2 + 60 + w_ * 2 * drag, L_ * 11 + lut_ * 2 + w_ * 5 + 90 + s, 3); stor = brus(A2 * 1.1 + 11 * s + 20, L_ * 1.6 + 25, 2); ba = nss(band[0] - .03, band[0] + .05, E2) * (1 - nss(band[1] * .55, band[1], E2)); hog = nss(band[1] * .4, band[1] * 1.1, E2) * (1 - nss(.9, 1.3, E2))
    tr = .59 - .14 * tat; hf = 1 - nss(.24, .62, E2); lugn = brus(A2 * .9 + s * 2 + 33, L_ * 3.4 + lut_ * 1.6 + w_ * 1.2 + 70, 2); g_ = (f1 * .58 + f2 * .30) * hf + (.44 + (lugn - .5) * 1.25) * (1 - hf) + stor * .24 - .06; m1 = nss(tr, tr + .085, g_) * ba; m2 = nss(tr - .075, tr - .01, g_) * ba * (1 - m1); C = C * (1 - .85 * m1[..., None]) + hx(moln) * .85 * m1[..., None]; C = C * (1 - .62 * m2[..., None]) + hx(skugga) * .62 * m2[..., None]
    svep_ = nss(.46, .70, brus(A2 * .8 + s * 5 + 20, L_ * 3.0 + lut_ + 60, 2)) * hog * .42; C = C * (1 - svep_[..., None]) + mx(moln, F_[min(len(F_) - 1, 3)], .45) * svep_[..., None]      # stora svaga stråk högre upp
    if glans: ga, ge, gs, gc = glans; d = np.hypot((A2 - ga) * .9, (E2 - ge) * 1.15); C += hx(gc) * (np.exp(-(d / gs) ** 1.5) * .55)[..., None]
    if berg is not None:
        b = hx(berg); to_ = lambda q, fr_, h0, h1, sd: h0 + h1 * np.maximum(0, brus((q + 9) * fr_ + sd, np.zeros_like(q) + sd, 3) - .30) * 1.8; hor = F_[0]
        for lager_, (fr_, h0, h1, bl) in enumerate(((3.1, .03, .30, .50), (4.6, .0, .20, .12))): q = np.clip((to_(A2, fr_, h0, h1, s * 3 + lager_ * 11) - E2) / .010, 0, 1)[..., None]; ljus_ = 1 + .16 * np.sin(A2 * 17 + E2 * 40 + lager_)[..., None]; C = C * (1 - q) + (hor * bl + b * (1 - bl)) * ljus_ * q
    C[:, -1] = C[:, 0]; P = np.stack([np.cos(E2) * np.sin(A2), np.sin(E2), np.cos(E2) * np.cos(A2)], -1) * 420; P[:, -1] = P[:, 0]; m = yta(P, np.clip(C, 0, 1.15), LYS, None, True); ms = [(m[0], m[1])]; sf = lambda az, el, r_: np.array([math.cos(el) * math.sin(az), math.sin(el), math.cos(el) * math.cos(az)]) * r_
    for _ in range(stjarnor): az, el, r_ = R.uniform(-1.2, 1.2), R.uniform(.35, 1.2), R.uniform(.4, .95); p = sf(az, el, 400); u = np.array([math.cos(az), 0, -math.sin(az)]); v_ = np.cross(p / 400, u); q = [p + u * r_, p + v_ * r_, p - u * r_, p - v_ * r_]; k = R.uniform(.5, 1); ms.append((np.array([[q[0], q[1], q[2]], [q[0], q[2], q[3]]]), np.full((2, 3, 3), k)))
    V = np.concatenate([q[0] for q in ms]); m = (V, np.concatenate([q[1] for q in ms]), V * 0 + [0, 1, 0], V * 0, np.full(len(V), LYS, np.int32)); MANE[id(m)] = manar; g = np.clip(np.arcsin(np.linspace(0, 1, 16)), 0, 1.2) / 1.2
    ren = np.stack([np.interp(g, K, F_[:, j]) for j in range(3)], -1); lu = ren @ [.3, .59, .11]; bio._him[id(m)] = (np.ascontiguousarray(bio.lin(lu[:, None] + (ren - lu[:, None]) * .92), np.float32), natt, m, float(lu[0])); return m      # ljuset i scenen kommer ur den rena övertoningen, aldrig ur molnen eller de målade bergen
# en färgvärld per plats i berättelsen
KVALL = malad(("ffb070", "f4788c", "b04cb8", "6038b8", "3a28a0", "221a78"), "ffd8a4", "c04c90", "7a3c98", 5, .80, (.03, .98), .30, 40, (), (-.42, .12, .30, "ffb060"))
MEXIKO = malad(("ffd070", "ff9048", "e04c48", "9c2c5c", "5c1c5c", "34124c"), "ffe08c", "b0304c", "6c1c48", 11, .56, (.03, .74), -.35, 0, (), (.30, .10, .36, "ffc040"))
NATT = malad(("5060c8", "3440a8", "222a88", "161c68", "0e1248", "080a30"), "8094e8", "2c348c", "1c2470", 7, .50, (.05, .90), .40, 110, ((.34, .77, 25, "fffaf0", "c4b8d8"), (-.20, .775, 9, "e8c8f0", "8c70b8")), (.34, .77, .30, "7088ff"), natt=True)
SJUK = malad(("d8f0a0", "88dca0", "40b098", "2c7c8c", "285880", "24386c"), "eaffc0", "3c9890", "2c7078", 16, .64, (.03, 1.05), .5, 0, ((.36, .50, 13, "f4ffe0", "9cc8a8"),), (.36, .50, .22, "b0ffb0"))
ALP = malad(("ffd8e8", "f0b0e8", "a898f4", "6c80f0", "4c5ce0", "3438b0"), "fff0e4", "c090e0", "a088d8", 13, .60, (.03, .85), -.25, 0, ((.22, .84, 15, "ffffff", "b8b0f0"),), (-.30, .10, .30, "fff0c0"))
