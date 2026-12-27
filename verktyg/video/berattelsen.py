"""CIA och svampen som berättelse i tre akter (Toni 2026-12-27: den förra hade ingen röd tråd och ingen filmatisering).
En man att följa, en hemlighet i väskan, en natt som går fel och ett slut som svarar på första bilden.
BIO=1 ELD=1 SKALA=1 python3 berattelsen.py ut.mp4   |   PROV=3:1.2,5:.4 python3 berattelsen.py bild.jpg   (tagning:sekund)
Fakta: John Marks 1979 kap 7 (samma som p2_spionen) och Hofmann, LSD My Problem Child kap 6 (Heims odling). Inget läggs till som inte står där."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); ARG = [os.path.abspath(a) if i else a for i, a in enumerate(sys.argv)]
import spionen as S, djur
from spionen import *
from stilar import tt as grot
for k in S.T_: S.T_[k] = []
if not ELD:
    import himlar; S.KVALL = KVALL = himlar.KVALL; S.GULD = GULD = himlar.MEXIKO; S.NATT = NATT = himlar.NATT; S.DAG = DAG = himlar.SJUK; S.ALP = ALP = himlar.ALP
if ELD: S.PSI = text([("psilocybin", 1)], 150)
CREAM = (217, 235, 243)
def rad(s, st=104): return text([(q, tn) for q, tn in s], st)
def kick(s):
    """liten rad ovanför texten: var vi är"""
    f = grot(34, 700); sp = 5; b = sum(f.getlength(c) + sp for c in s); im = Image.new("RGBA", (int(b) + 60, 110), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 30
    d.line([(30, 32), (30 + 70, 32)], fill=(236, 60, 40, 255), width=5)
    for c in s: d.text((x, 44), c, font=f, fill=(24, 20, 16, 255) if os.environ.get("STIL") == "tryck" else (243, 235, 217, 255)); x += f.getlength(c) + sp
    return np.asarray(im)[..., [2, 1, 0, 3]].copy(), 30, 30
# ---------- nya tagningar
def duon(t, D):
    """sidobild: ledaren går först med blicken framåt, CIA:s man går bakom med sin väska"""
    pz = 46.4 - 1.7 * t; fa = t * math.pi / SLAG * .62; b = Bild((3.7 - .10 * t, .42, pz - 1.7 + .25 * t), (.15, 1.62, pz + .50), .02, 1.52, NOLL, ((-.45, .50, -.74), "ffe2b8", "8c8cd8"), t=t); b.himmel(KVALL, .1); b.LYFT = -.02; b.SKARPA = .5; b.rita(ALL); gm = math.sin(fa) * .55
    b.rita(tf(aventyrare(t, ((rx(gm), rx(.35)), (rx(-gm), rx(.35))), ((rx(-gm * .9), rx(-max(0, math.cos(fa)) * .7)), (rx(gm * .9), rx(-max(0, -math.cos(fa)) * .7)))), None, (-.1, pa(sth, 0, pz - .55) + .14 + .03 * abs(math.cos(fa)), pz - .55), 1.05)); b.rita(tf(agent(fa + 1.1, .75, .05, 0), None, (.15, pa(sth, 0, pz + 1.55) + .12, pz + 1.55))); return b.klar(.3)
def bergen(t, D):
    """planet som en liten skugga över bergen, rakt framför glöden"""
    b = Bild((.6 - .25 * t, -.6, -10.6), (.3, 3.0, 6), .02, 1.42, NOLL, ((-.48, .60, -.64), "fff0d0", "8490dc"), t=t); b.himmel(S.GULD if not ELD else ALP, 0); b.tk, b.SKARPA, b.LYFT, b.SKIVA = .0040, .25, .02, .24; b.rita(S.APL); x = -8.5 + 4.1 * t; p = np.array([x, 4.0 + .28 * t + .10 * math.sin(t * 2.2), 9.]); b.bfok = 19.; b.rita(tf(plan_(t * 60, 0), ry(math.pi / 2 - .35) @ rx(-.07) @ rz(.10 + .05 * math.sin(t * 1.4)), p, 1.0)); b.rita(tf(djur.drake(t, 1.75), ry(-math.pi / 2 + .25) @ rz(-.85 + .10 * math.sin(t)), (7.4 - 2.5 * t, 9.7 + .25 * t, 12.5))); return b.klar(.25)
def axeln(b, t):
    """han står utanför ringen med ryggen mot oss och ser på"""
    h_ = math.atan2(b.fw[0], b.fw[2]); fh = np.array([math.sin(h_), 0, math.cos(h_)]); r_ = np.array([math.cos(h_), 0, -math.sin(h_)]); p = b.pos + fh * 3.0 - r_ * .78; p[1] = .14 + max(0, b.pos[1] - 2.0) * .35; b.rita(tf(agent(0, 0, .02, .06 * math.sin(t * .9)), ry(h_ + math.pi), p, .98))
def natten(t, D):
    S.EXTRA.append(axeln)
    try: return S.s6(t, D)
    finally: S.EXTRA.clear()
# ---------- små hälsningar i kanterna
_g = np.random.default_rng(77); STENAR = []
for q in range(26): x = (1 if q % 2 else -1) * _g.uniform(2.3, 3.0); z = 10 + q * 1.55; x = -abs(x) if z > 36 else x; STENAR.append(tf(djur.adelsten(("e83048", "38c868", "9048e8", "f8b830")[q % 4], _g.uniform(.26, .36)), ry(_g.uniform(0, 6)) @ rz(_g.uniform(-.3, .3)), (x, pa(sth, x, z) + .20, z)))
S.ALL = ALL = cat(ALL, *STENAR)
S.PLA = cat(S.PLA, *[tf(djur.adelsten(f, .30), ry(i * 2.) @ rz(.2), (x, pa(S.plh, x, z) + .18, z)) for i, (f, x, z) in enumerate((("e83048", -2.6, -1.4), ("38c868", 2.5, -2.0), ("f8b830", -.4, -2.4)))])
def med(f, krok=None, vrid=0.):
    """kör en tagning med en krok (eldflugan) och en extra vridning på näbben"""
    def g(t, D):
        djur.VRID = vrid; Bild.KROK = krok and staticmethod(lambda b: krok(b, b.t))
        try: return f(t, D)
        finally: djur.VRID = 0.; Bild.KROK = None
    return g
fluga = lambda dx, dy, dz=0.: lambda b, t: djur.eldfluga(b, t, b.mal + b.r * dx + np.array([0, dy, 0]) - b.fw * dz)
# ---------- nya tagningar efter Tonis genomläsning 28 dec: varje person presenteras innan den behövs
def bekannelsen(t, D):
    """1953: kameran smyger in mot svamparna på stenringen, facklorna brinner"""
    a = .50 - .16 * t; r = 4.7 - .30 * t; b = Bild((r * math.sin(a), .95 + .05 * t, -r * math.cos(a)), (0, 1.75, 0), .02 * math.sin(t), 1.42, NOLL, S.NL, t=t); b.himmel(NATT, .25 + t * .02); b.rita(S.NGL); b.lampor.extend([[x, 2.1 + .05 * math.sin(t * 11 + x), z, 3.2, 1.35, .35, 2.4 + .3 * math.sin(t * 13 + z * 3)] for x, z in S.FKL] + [[0, 1.6, -.5, .5, 1.5, 2.6, 1.5]]); pu = 1 + .05 * math.sin(t * 2 * math.pi / SLAG); b.rita((S.OFF[0] * [2 - pu, pu, 2 - pu], S.OFF[1] * 1.45, *S.OFF[2:])); b.glod((0, 1.1, -.2), 1.9, "38c8ff", .30)
    for i, (x, z) in enumerate(S.FKL): S.laga(b, x + .04, pa(S.glh, x, z) + 1.5, z, 1 + .16 * math.sin(t * 23 + i * 2), t, i)
    n = 50; f = np.arange(n) * 2.4; hh = (np.arange(n) * .37 + t * .8) % 5; b.gnistor(np.stack([np.sin(f + t) * (.5 + hh * .30), .6 + hh, np.cos(f + t) * (.5 + hh * .30)], 1), .10, S.SPK[:n], .9); return b.klar(.35)
def fransmannen(t, D):
    """han kommer gående med sin korg, stannar, höjer luppen och ser på oss. CIA:s man långt bakom"""
    st = 4.4 * SLAG; tg = min(t, st); g = 1 - ss((t - st + .15) / .3); u = t - st; pz = 33 - 1.35 * tg; fa = t * 2 * math.pi / SLAG * .5; w = ss((u - .05) / .35); b = Bild((-1.05 + .10 * t, .85, pz - 3.7 + .30 * ss(t / D)), (.10, 1.50, pz), .02, 1.46, NOLL, ((-.45, .50, -.74), "ffe2b8", "8c8cd8"), t=t); b.himmel(KVALL, -.15); b.rita(ALL); x = .18
    A_ = ((rx(-.35 * math.sin(fa) * g) @ rz(-.35), rx(.35)), (rx(.35 * math.sin(fa) * g * (1 - w) + 1.35 * w) @ rz(.35 + .30 * w), rx(.5 + 1.15 * w))); b.rita(tf(djur.igelkott(t, A_, fa, .62 * g, ogon=1. + .35 * w, bryn=-.15 - .25 * w, mun=.25 + .5 * w, blick=((.7 * math.sin(t * 2.2)) * (1 - w), 0), vand=(.45 * math.sin(t * 1.9)) * g + .12 * w, nick=-.04, lv=-1.3 - 1.84 * w), ry(.10), (x, pa(sth, x, pz) + .05, pz), 1.12)); b.blob((x, pa(sth, x, pz) + .13, pz), .6)
    z2 = pz + 5.2; b.rita(tf(agent(t * math.pi / SLAG, .6, .10, .5 * math.sin(t * 1.4)), None, (-.95, pa(sth, -.95, z2) + .11, z2))); b.gnistor(SPO * [.5, .4, .4] + [0, .3 + (t * .4) % 1, pz + 1], .05, SPK, .8); return b.klar(.3)
def vilse(t, D):
    """CIA:s man virrar runt på ängen, benen bär åt varsitt håll, stjärnor runt hatten"""
    b = Bild((-.25 + .4 * ss(t / D), 1.35, -5.3 + .5 * ss(t / D)), (.05, 1.80, 0), .05 * math.sin(t * 1.7), 1.36, NOLL, ((-.42, .55, -.72), "ffe8b8", "8c90c8"), t=t); b.himmel(DAG, .1 + .05 * math.sin(t)); b.LYFT = -.07; b.rita(S.PLA); a = t * 2.3; x, z = .75 * math.sin(a), .55 * math.cos(a) - .1; vag = .16 * math.sin(t * 4.1); b.blob((x, .12, z), .6)
    b.rita(tf(agent(t * 8, .55, .04 + .05 * math.sin(t * 3), .45 * math.sin(t * 5.3), .10 * math.sin(t * 6.1), armar=((rx(-.35 + .3 * math.sin(t * 5)) @ rz(-1.05 + .3 * math.sin(t * 4)), rx(-.4)), (rx(-.35 - .3 * math.sin(t * 5)) @ rz(1.05 + .3 * math.sin(t * 4 + 1)), rx(-.4))), vaska=False, ogon=.95 + .25 * math.sin(t * 6), bryn=-.40, mun=.45 + .3 * math.sin(t * 3.7), blick=(math.sin(t * 7), .8 * math.cos(t * 7)), tryck=1 + .04 * math.sin(t * 8)), rz(vag) @ ry(.9 * math.sin(a + 1.2)), (x, .10, z)))
    for i in range(5): q = t * 4.6 + i * 1.2566; p = np.array([x - vag * 2.4 + .62 * math.sin(q), 2.98 + .08 * math.sin(q * 2), z + .56 * math.cos(q)]); b.rita(tf(cat(*[lys(tri([(.13 * (1 if k % 2 == 0 else .42) * math.sin(k * math.pi / 5), .13 * (1 if k % 2 == 0 else .42) * math.cos(k * math.pi / 5), 0) for k in range(10)], ["fff4a0", "ffc030"] * 5))]), rz(q), p, 1.1), False)
    return b.klar(.15)
def vaxthuset():
    g = hx; ms = [mark(lambda X, Z: 0 * X, lambda X, Y, Z: hx("7a78a0") * pol(X, Z, .34, .20, 1, (1.25, 1.05, .80), (.50, .56, .92)), -15, 15, -10, 4, 1.25, TEGEL)]; x, y = np.meshgrid(np.linspace(-9, 9, 13), np.linspace(1.6, 13, 9)); C = fm("ffc890", "6a58c8", nss(1.6, 9, y)); w_ = yta(np.stack([x, y, 0 * x + 4.1], -1), C, LYS, None); ms.append((*w_[:2], np.broadcast_to(np.array([0, 0, -1.]), w_[2].shape).copy(), *w_[3:]))
    ms += [lada(19, 1.7, .5, "8a5060", 1, (0, .85, 3.9), TEGEL)] + [lada(.16, 12, .20, "3c7a5c", 1, (x_, 6.9, 3.9), TRA) for x_ in np.arange(-9, 9.1, 1.8)] + [lada(19, .14, .18, "3c7a5c", 1, (0, y_, 3.9), TRA) for y_ in (1.75, 3.9, 6.1, 8.3)] + [lada(7.8, .22, 1.9, "a86c3c", .97, (0, 1.05, 0), TRA, "7a4430"), *[lada(.30, 1.0, .30, "a05838", .8, (x_, .5, z), TRA) for x_ in (-3.4, 3.4) for z in (-.6, .6)]]
    ms += [tf(lada(3.4, .14, .8, "9c5830", 1, mat=TRA), None, (x_, y_, 3.3)) for x_, y_ in ((-3.7, 2.5), (3.9, 2.5))] + [tf(kruka(), None, (x_ * 1. + q * .85, 2.57, 3.25), .8) for x_ in (-4.9, 2.7) for q in range(4)] + [tf(djur.liten(.9, q), ry(q), (x_ + q * .85, 2.95, 3.25)) for x_ in (-4.9, 2.7) for q in range(4)]; return cat(*ms)
def kruka(): c = hx("c8683c"); return lat([(0, 0), (.24, 0), (.32, .36), (.37, .37), (.37, .48), (.30, .48), (.28, .42), (0, .42)], 9, lambda k, A: np.where((k > .86)[..., None], hx("3a2430"), fm(c * .55, c * 1.15, k)), SLAT)
VAX = None
def paris(t, D):
    """växthuset: svamparna skjuter upp ur krukorna, sedan står paketet där"""
    global VAX
    if VAX is None: VAX = vaxthuset()
    a = .30 - .46 * ss(t / D); sn = 4.4 * SLAG; u = t - sn; b = Bild(((6.3 - .22 * t) * math.sin(a), 2.35, -(6.3 - .22 * t) * math.cos(a)), (.0, 2.55, .8), .0, 1.45, ("14143c", 0, 9), ((-.30, .50, -.80), "ffdca8", "9890cc"), t=t); b.rita(VAX); b.lampor.extend([[-3.6, 3.6, 2.4, 3., 1.7, .9, 7.], [3.8, 3.6, 2.4, 3., 1.7, .9, 7.]]); w = ss(u / .3); hp = fj(u / .5, 5, 11) if u > 0 else 0
    for i, x in enumerate((-2.75, -1.75, 1.75, 2.75)): q = kl((t - .15 - i * .28) / .8); q = fj(q, 5, 9) if q > 0 else 0; b.rita(tf(kruka(), None, (x, 1.16, -.25), 1.05)); q > .02 and b.rita(tf(djur.liten(1.25 + .15 * (i % 2), i), ry(i), (x, 1.56, -.25), max(.02, q)))
    sv = math.sin(t * 4); b.rita(tf(djur.igelkott(t, ((rx(1.05 + .12 * sv + .15 * w) @ rz(-.15 - .25 * (1 - w)), rx(.75)), (rx(1.05 - .12 * sv + .15 * w) @ rz(.15 + .25 * (1 - w)), rx(.75))), ogon=1.05 + .3 * w, bryn=-.30, mun=.35 + .55 * w, blick=(.9 * math.sin(t * 2.4) * (1 - w), -.5), vand=.40 * math.sin(t * 2.4) * (1 - w), nick=-.08, prop=(False, False)), None, (0, .62 + .06 * abs(math.sin(t * 6.3)) * w, 1.05), 1.34))
    if u > 0: b.rita(tf((lambda m: (m[0] * [2 - hp, hp, 2 - hp], *m[1:]))(djur.paket()), ry(.12), (0, 1.17 + max(0, .5 - u * 3), -.40), .92))
    for i in range(14): q = (t * .22 + i * .137) % 1; b.gnistor(np.array([[4.5 * math.sin(i * 2.1), 1.4 + 3.4 * q, .4 * math.cos(i * 1.7)]]), .05, hx("ffe8a0")[None], .7 * math.sin(math.pi * q))
    return b.klar(.3)
def bestallningen(t, D):
    """samma labb, men nu är det han som får post"""
    sn = 3 * SLAG; u = t - sn; w = ss(u / .15); hopp = .30 * math.sin(math.pi * kl(u / .32)); b = Bild((.9 - .30 * t, 2.35, -6.2 + .22 * t), (.0, 2.62, .8), 0, 1.45, ("14143c", 0, 9), ((-.30, .50, -.80), "ffdca8", "8484cc"), t=t); b.rita(S.RUM); b.rita(tf(cat(S.KLO, tf(lada(.09, .74, .05, "e8443a", .5), rz(-6.0), (-.10, .30, -.17)), tf(lada(.13, .50, .05, "3a2060", .5), rz(1.2), (-.18, .08, -.14))), None, (1.9, 4.3, 3.7), 1.15)); suck = .5 + .5 * math.sin(t * 2.6)
    b.rita(tf(agent(0, 0, .03 * (1 - w) + .02 * suck, -.62 * (1 - w) + .30 * w, .02 - .06 * w, armar=((rx(1.15) @ rz(.35), rx(.75)), (rx(1.15) @ rz(-.35), rx(.75))), hatt=False, vaska=False, rockv=True, ogon=.34 + .12 * suck if u < 0 else 1.35 - .95 * ss((u - 1.0) / .5), bryn=-.45 + .75 * ss((u - 1.0) / .5), mun=.05 + .8 * w * (1 - ss((u - .8) / .4)), blick=(0, -.8)), None, (.05, .22 + hopp, .95), 1.32))
    for i, (x, fa, s) in enumerate(((-2.8, "5cff9a", 1.1), (2.75, "5cd0ff", 1.15))): b.rita(tf(S.kolv(fa), ry(i), (x, 1.17, -.35), s))
    if u > -.35: fall = max(0, -u) * 12; st = 1 - .28 * math.exp(-9 * max(0, u)) * math.cos(max(0, u) * 24); m = djur.paket(True); b.rita(tf((m[0] * [2 - st, st, 2 - st], *m[1:]), ry(-.10), (0, 1.17 + fall, -.42), 1.05))
    im = b.klar(.3); return skaka(im, 26 * math.exp(-7 * u) if u > 0 else 0, t)
def labbet(t, D):
    Bild.KROK = staticmethod(lambda b: (fluga(-1.3, .9, .6)(b, b.t), b.rita(tf(djur.pase(), ry(.15), (.06, 1.17, -.50), 1.15)))); djur.VRID = .85
    try: return S.s9(t, D)
    finally: Bild.KROK = None; djur.VRID = 0.
# ---------- manus: (bild, längd i slag, scenens tempo, plats, [(från slag, till slag, rader)])
A, B_, C_ = 0, 1, 4
R = lambda *r_, st=104: [rad([(q, tn) for q, tn in ((x,) if isinstance(x[0], str) else x)], st) for x in r_]
MANUS = [
    (S.s1, 9, .60, None, [(-.8, 9, [rad([("CIA vill göra", 0)], 112), rad([("magisk svamp", 1), (" till", 0)], 112), rad([("ett ", 0), ("sanningsserum", 4)], 112)])]),
    (bekannelsen, 8, .8, "CIA:s ledtråd, 1953", [(.5, 8, R(("I Mexiko har den", 0), ("använts för att få", 0), ("folk att bekänna", 1)))]),
    (bergen, 8, 1., "Mexiko, 1956", [(.5, 8, R(("Bankiren Gordon Wasson", 0), ("vet var den finns", 1)))]),
    (med(S.s2, fluga(.80, -.75, .3), .95), 8, .62, "James Moore", [(.6, 8, R(("Därför betalar CIA", 0), ("en kemist för att", 0), ("följa med", 1)))]),
    (med(duon, fluga(.55, -.50, .5)), 6, 1., None, [(.4, 6, R(("Wasson", 0), ("anar ingenting", 1), st=112))]),
    (med(fransmannen, None, .5), 9, .80, None, [(.4, 5, R(("Med på resan är också", 0), ("en fransk svampforskare", 1))), (5, 9, R(("Kom ihåg honom", 0), st=116))]),
    (med(natten, None, .75), 9, .44, "Bergen i Mexiko", [(.6, 9, R(("När mörkret faller", 0), ("börjar ceremonin", 1)))]),
    (S.s7, 8, .75, None, [(.8, 8, R(("Wasson får en av", 0), ("sitt livs starkaste", 0), ("upplevelser", 1)))]),
    (vilse, 7, .85, None, [(.6, 7, R(("CIA:s man känner sig", 0), ("mest vilsen", 1)))]),
    (labbet, 9, .62, "Hemma i labbet", [(.4, 4.6, R(("Men han får med sig", 0), ("en påse svamp hem", 1))), (4.6, 9, R(("Ämnet i den ska bli", 0), ("CIA:s hemlighet", 1)))]),
    (paris, 9, .90, "Samtidigt i Paris", [(.4, 4.6, R(("Fransmannen har", 0), ("börjat odla svampen", 1))), (4.6, 9, R(("Han skickar den till", 0), ("mannen bakom LSD", 1)))]),
    (S.s10, 9, .50, "Schweiz", [(.4, 9, R(("Albert Hofmann hittar", 0), ("ämnet först", 1))), (4.1, 9, [rad([("Han döper det till", 0)], 62)], 1235, 146)]),
    (bestallningen, 8, .85, "Tillbaka i labbet", [(.4, 8, R(("Nu får CIA:s kemist", 0), ("beställa det av honom", 1)))]),
    (med(S.s11, fluga(1.5, -2.6, 3.5)), 14, .60, None, [(.5, 5, R(("CIA ville ha svampen", 0), ("för sig själva", 1), st=108)), (5.6, 9.6, R(("Den blev känd", 0), ("i hela världen", 1), st=112)), (9.6, 14, R(("Något sanningsserum", 0), ("blev den aldrig", 1), st=108))]),
]
STA = np.cumsum([0] + [m[1] for m in MANUS]) * SLAG; SLUT = float(STA[-1])
RADH = 128
def skriv_text(im, i, t):
    f, n, tempo, plats, tx = MANUS[i]; y0 = 318
    if plats: lagg(im, KI[i], 80, 286, ut((t - .05) / .4)); y0 = 352
    for a, b, rs, *yy in tx:
        a, b = a * SLAG, b * SLAG; y = yy[0] if yy else y0; sist = b >= n * SLAG - 1e-6
        if t < a or (t > b and not sist): continue
        for j, r in enumerate(rs):
            if r is None: y += RADH; continue
            fanns = any(b2 * SLAG == a and len(r2) > j and r2[j] is not None and np.array_equal(r2[j][0], r[0]) for a2, b2, r2, *_y in tx); q = 1 if fanns else (t - a - j * .16) / .45; k = ut(q) if q > 0 else 0; lagg(im, r, yy[1] if len(yy) > 1 else 80, y + 24 * (1 - k), k * (1 if sist else 1 - kl((t - b + .15) / .15) * (not any(a2 * SLAG == b and len(r2) > j for a2, b2, r2, *_y in tx)))); y += r[0].shape[0] - 74
    return im
KI = {i: kick(m[3].upper()) for i, m in enumerate(MANUS) if m[3]}
def ruta(i, t, n=None):
    f, sl, tempo, _p_, _t = MANUS[i]; D = sl * SLAG; n = n or {2: 3, 7: 3, 12: 3}.get(i, 2); su = np.zeros((H, W, 3), np.uint16); Bild.ramnr = int(round(t * FPS)) + 97 * i
    for k in range(n): Bild.sub = k; tt_ = max(0, t + ((k + .5) / n - .5) * (0 if i in (0, 13) else .5) / FPS); su += f(tt_ * tempo, D * tempo)
    im = (su // n).astype(np.uint8)
    if i == 0 and t < .3: im = cv2.convertScaleAbs(im, alpha=.55 + .45 * t / .3)      # ingen svart start, flödet är för snabbt för det
    if i == 7 and t > D - .25: im = cv2.addWeighted(im, 1 - ss((t - D + .25) / .25), im * 0, 0, 0)      # upplevelsen slocknar, sedan tystnad
    if i == 8 and t < .35: im = cv2.convertScaleAbs(im, alpha=ss(t / .35))
    if i == len(MANUS) - 1 and t > D - .5: im = cv2.convertScaleAbs(im, alpha=1 - .0 * t)
    return skriv_text(im, i, t)
S.KAL = (np.zeros((4, 4, 4), np.uint8), 0, 0)      # källan står i bildtexten, inte i filmen (Toni 27 dec)
def rendera(a):
    i, mapp = a; ut_, tmp = f"{mapp}/t{i:02d}.mp4", f"{mapp}/t{i:02d}.tmp.mp4"
    if os.path.exists(ut_): return
    n0, n1 = round(STA[i] * FPS), round(STA[i + 1] * FPS); p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-threads", "1", tmp], stdin=subprocess.PIPE)
    for n in range(n0, n1): p.stdin.write(cv2.cvtColor(ruta(i, (n - n0) / FPS), cv2.COLOR_BGR2RGB).tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, ut_)
if __name__ == "__main__":
    if os.environ.get("PROV"):
        ims = [cv2.resize(ruta(int(a.split(":")[0]) - 1, float(a.split(":")[1]), 1), (620, 1102), interpolation=cv2.INTER_AREA) for a in os.environ["PROV"].split(",")]; n = int(os.environ.get("N", 5)); ims += [ims[0] * 0] * (-len(ims) % n); cv2.imwrite(ARG[1], np.vstack([np.hstack(ims[k:k + n]) for k in range(0, len(ims), n)])); sys.exit()
    import musik_sanning as MU, shutil; mal = ARG[1]; lager_ = mal[:-4] + "_scener"; os.makedirs(lager_, exist_ok=True)
    with Pool(2) as p: p.map(rendera, sorted([(i, lager_) for i in range(len(MANUS))], key=lambda j: -MANUS[j[0]][1]), chunksize=1)
    m = tempfile.mkdtemp(); open(f"{m}/l.txt", "w").write("".join(f"file '{lager_}/t{i:02d}.mp4'\n" for i in range(len(MANUS)))); MU.skriv(f"{m}/m.wav", [float(q) for q in STA], SLUT)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{m}/l.txt", "-i", f"{m}/m.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "aresample=176400,alimiter=limit=0.71:attack=2:release=60:level=0,aresample=44100", "-c:a", "aac", "-b:a", "224k", "-shortest", "-movflags", "+faststart", f"{m}/u.mp4"], check=True); shutil.move(f"{m}/u.mp4", mal); print("klar", mal)
