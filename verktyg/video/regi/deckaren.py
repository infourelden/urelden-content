"""4. DECKAREN: läkarens tavla. Kameran går från lapp till lapp längs det röda snöret, och i slutet ser man vad snöret har ritat."""
from bas import *
SV, CR, RD, BRUN = (30, 24, 24), (243, 232, 206), (196, 30, 34), (74, 50, 38); HA, SK, FE = "kalam", "special-elite", "im-fell-english"
TT = (0, 3.0, 5.6, 8.1, 10.5, 12.7, 15.9, 18.9, 21.9, 99, 25.2); SLUT = 27.6
# tavlan är 3000 x 4300. Lapparna sitter på en svamps omkrets, det syns först i slutet
P = dict(son=(870, 1090), far=(1500, 560), dotter=(2130, 1090), frukost=(1500, 1560), oga=(2440, 1930), gift=(1650, 2080), ar1=(1630, 2660), ar2=(1630, 3100), lab=(1500, 3380), studie=(1370, 3100), frisk=(1350, 2080), v1=(560, 1930))
TR = ["v1", "son", "far", "dotter", "oga", "gift", "ar1", "ar2", "lab", "studie", "s2", "frisk", "v1"]; P["s2"] = (1370, 2660)
FLY = dict(gift=200, ar1=90, ar2=90, studie=-130, frisk=-160, s2=-90)      # lapparna hänger utåt från nålen
def lapp(c, n, b, h, rita, rot=None, f=CR, z=1.):
    x, y = P[n]; r = rot if rot is not None else random.Random(n).uniform(-.06, .06)
    with Vid(c, x + FLY.get(n, 0), y, z, r=r):
        c.rectangle(-b / 2 + 14, -36 + 18, b, h); fyll(c, (10, 8, 8), .35); c.rectangle(-b / 2, -36, b, h); fyll(c, f); c.rectangle(-b / 2 + 10, -26, b - 20, h - 20); c.set_line_width(2); c.set_source_rgba(*f01(BRUN, .25)); c.stroke(); rita(c)
def nal(c, x, y): cirkel(c, x + 7, y + 10, 17, (10, 8, 8), .35); cirkel(c, x, y, 18, RD); cirkel(c, x - 5, y - 6, 5.5, (255, 190, 180))
def snore(c, A, B, q):
    if q <= 0: return
    (x0, y0), (x1, y1) = A, B; l = math.hypot(x1 - x0, y1 - y0); h = .035 * l
    for dx, dy, f, a, w in ((9, 16, (10, 8, 8), .32, 9), (0, 0, RD, 1, 9), (-1.5, -2, (236, 96, 88), .8, 2.5)):
        c.move_to(x0 + dx, y0 + dy); n = 30
        for i in range(1, n + 1): u = kl(q) * i / n; c.line_to(x0 + (x1 - x0) * u + dx, y0 + (y1 - y0) * u + h * 4 * u * (1 - u) + dy)
        c.set_line_width(w); c.set_line_cap(1); c.set_line_join(1); c.set_source_rgba(*f01(f, a)); c.stroke()
def text_(c, s, x, y, st, n=HA, f=SV, mark=RD, r=0.): txt(c, s, x, y, n, st, f, mark, max_b=2000, r=r)
TAV = {}
def tavla():
    if TAV: return
    def r(c):
        c.scale(.5, .5); tackt(c, (62, 74, 62)); R = random.Random(6)
        for _ in range(5200): x, y = R.uniform(0, 3000), R.uniform(0, 4300); cirkel(c, x, y, R.uniform(2, 7), (48, 58, 50) if R.random() < .5 else (74, 86, 72), .35)
        for k, (b, f) in enumerate(((60, (58, 38, 28)), (48, (92, 60, 40)), (14, (44, 28, 22)))): c.rectangle(b / 2, b / 2, 3000 - b, 4300 - b); c.set_line_width(b); c.set_source_rgba(*f01(f)); c.stroke()
    s = C.ImageSurface(C.FORMAT_ARGB32, 1500, 2150); r(C.Context(s)); s.flush(); TAV["b"] = s
def profil(c, rita, oga_, x=0, y=420, k=1.95, sp=1, r=0., bok=None):
    c.save(); c.rectangle(-236, -10, 472, 470); c.clip(); c.set_source_rgba(*f01(SV))
    with Vid(c, x, y, k * sp, k): byst(c, 96, 200); 
    with Vid(c, x, y, k * sp, k, r=0): 
        with Vid(c, 0, 0, 1, r=r): rita(c); oga_(c)
    c.restore()
def skratt(c): c.move_to(14, -104); c.curve_to(20, -114, 32, -114, 38, -104); c.set_line_width(4.5); c.set_line_cap(1); c.set_source_rgba(*f01(CR)); c.stroke(); c.set_source_rgba(*f01(SV))
def blind(c): kurva(c, [(17, -95, 1), (27, -105), (39, -104), (45, -94, 1), (35, -88), (25, -88)]); fyll(c, CR); c.set_source_rgba(*f01(SV))
def arg(c): c.move_to(16, -92); c.line_to(36, -82); c.set_line_width(5); c.set_line_cap(1); c.set_source_rgba(*f01(CR)); c.stroke(); c.set_source_rgba(*f01(SV))
def nave(c, x, y, k): 
    with Vid(c, x, y, k, r=-.5): kurva(c, [(-44, 60, 1), (-46, 0), (-40, -40), (-10, -52), (30, -46), (46, -20), (44, 20), (30, 60, 1)]); c.fill(); [(c.move_to(-26 + 20 * i, -46), c.line_to(-26 + 20 * i, -8), c.set_line_width(4), c.set_source_rgba(*f01(CR)), c.stroke()) for i in range(4)]; c.set_source_rgba(*f01(SV))
def oppnad(c, t):
    """allt på tavlan, i den ordning det sätts upp"""
    sk = abs(math.sin(t * 14)) if t < 5 else .5; J = mj((t - TT[7]) / .8)
    lapp(c, "v1", 300, 300, lambda c: (text_(c, "Green Park", 0, 110, 50, FE), text_(c, "3 okt 1799", 0, 180, 42, FE)), .05)
    lapp(c, "son", 500, 600, lambda c: (profil(c, lambda c: huvud_pojke(c, .5 + .5 * sk), skratt, 40, 440 - 10 * sk, 1.95, -1, -.28 - .08 * sk), c.rectangle(-236, 452, 472, 96), fyll(c, CR), text_(c, "sonen, 8 år", 0, 526, 60)), -.04, z=1.2)
    lapp(c, "far", 500, 600, lambda c: (profil(c, lambda c: huvud_hatt(c, SV), blind, 0, 440, 1.62, 1, .03 * math.sin(t * 2)), c.rectangle(-236, 452, 472, 96), fyll(c, CR), text_(c, "pappan, 40", 0, 526, 60)), .02, z=1.2)
    def d(c): profil(c, lambda c: huvud_flicka(c), arg, 60, 440, 1.95, -1, -.05); c.set_source_rgba(*f01(SV)); s = max(0, math.sin(t * 7)) ** 3 if t < 5 else 0; c.set_line_width(70); c.set_line_cap(1); c.move_to(20, 470); c.line_to(-120 - 30 * s, 330 - 30 * s); c.stroke(); nave(c, -140 - 36 * s, 296 - 36 * s, 1.15); c.rectangle(-246, 452, 492, 96); fyll(c, CR); text_(c, "dottern, 10", 0, 526, 60)
    lapp(c, "dotter", 500, 600, d, .05, z=1.2)
    if t > TT[1] - .15:
        def f(c):
            for i in range(5): v = math.pi * (1.12 + .19 * i); x, y = math.cos(v) * 210, 330 + math.sin(v) * 190; cirkel(c, x, y, 62, (255, 250, 236)); c.arc(x, y, 62, 0, 7); c.set_line_width(4); c.set_source_rgba(*f01(SV)); c.stroke(); svamp(c, x, y + 34, 62, 34, 0)
            c.set_source_rgba(*f01(SV)); poly(c, [(-120, 300), (120, 300), (100, 400), (-100, 400)]); c.fill(); c.rectangle(110, 318, 150, 20); c.fill(); text_(c, "samma frukost", 0, 472, 62); text_(c, "London 1799", 0, 528, 46, FE)
        lapp(c, "frukost", 640, 590, f, -.02)
        for i, n in enumerate(("son", "far", "dotter")): snore(c, P[n], (P["frukost"][0] + 0, P["frukost"][1]), mj((t - TT[1] - .1 - .35 * i) / .5))
    if t > TT[2] - .4:
        def o(c):
            v = mj((t - TT[2] - .8) / .9); c.save(); kurva(c, [(-200, 190, 1), (-90, 80), (0, 56), (90, 80), (200, 190, 1), (90, 290), (0, 312), (-90, 290)]); fyll(c, (255, 252, 242)); kurva(c, [(-200, 190, 1), (-90, 80), (0, 56), (90, 80), (200, 190, 1), (90, 290), (0, 312), (-90, 290)]); c.clip(); cirkel(c, 0, 186, 118, (120, 88, 58)); cirkel(c, 0, 186, 38 + 72 * v, SV); cirkel(c, -38, 146, 17, VIT); c.restore(); kurva(c, [(-200, 190, 1), (-90, 80), (0, 56), (90, 80), (200, 190, 1), (90, 290), (0, 312), (-90, 290)]); c.set_line_width(8); c.set_source_rgba(*f01(SV)); c.stroke(); text_(c, "enorma pupiller", 0, 400, 56)
        lapp(c, "oga", 500, 480, o, .04)
    if t > TT[3] - .4:
        def g(c):
            text_(c, "Om en", 0, 110, 72, FE); text_(c, "giftig svamp", 0, 196, 84, FE); [(c.rectangle(-210, 280 + 34 * i, 420 if i < 4 else 250, 5), fyll(c, BRUN, .35)) for i in range(5)]
            u = (t - TT[3] - .9) / .12
            if u > 0: c.save(); c.translate(10, 340); c.rotate(-.18); z = 1 + 1.2 * (1 - kl(u)); c.scale(z, z); c.rectangle(-190, -84, 380, 150); c.set_line_width(13); c.set_source_rgba(*f01(RD, .92)); c.stroke(); txt(c, "GIFT", 0, 40, SK, 150, RD, a=.95); c.restore()
        lapp(c, "gift", 520, 520, g, .03)
    if t > TT[4] - .4:
        def h(c): text_(c, "alla fem", 0, 120, 76); text_(c, "friska", 0, 206, 90, f=(40, 104, 62)); c.move_to(-60, 262); c.line_to(-14, 312); c.line_to(80, 226); c.set_line_width(15); c.set_line_cap(1); c.set_line_join(1); c.set_source_rgba(*f01((40, 104, 62))); c.stroke()
        lapp(c, "frisk", 380, 380, h, -.05)
    if t > TT[5] - .4:
        lapp(c, "ar1", 250, 160, lambda c: text_(c, "1850", 0, 84, 84, SK), -.04); lapp(c, "s2", 250, 160, lambda c: text_(c, "1900", 0, 84, 84, SK), .05); lapp(c, "ar2", 250, 160, lambda c: text_(c, "1950", 0, 84, 84, SK), .03)
    if t > TT[5] + .8:
        def l(c):
            r = 62; cx, cy = -60, 220; hx = [(cx + r * math.cos(math.radians(60 * i + 30)), cy + r * math.sin(math.radians(60 * i + 30))) for i in range(6)]; c.set_line_width(8); c.set_line_cap(1); c.set_line_join(1); c.set_source_rgba(*f01(SV)); poly(c, hx); c.stroke()
            for L in ([(hx[5][0], hx[5][1]), (hx[5][0] + 76, hx[5][1] - 14), (hx[5][0] + 108, cy), (hx[0][0] + 76, hx[0][1] + 14), (hx[0][0], hx[0][1])], [(hx[5][0] + 76, hx[5][1] - 14), (hx[5][0] + 124, hx[5][1] - 64), (hx[5][0] + 184, hx[5][1] - 46)], [hx[4], (hx[4][0], hx[4][1] - 50)]): c.move_to(*L[0]); [c.line_to(*q) for q in L[1:]]; c.stroke()
            text_(c, "1963", 0, 74, 76, SK, RD); text_(c, "psilocybin", 0, 390, 78)
        lapp(c, "lab", 520, 470, l, -.02)
    if t > TT[7] - .4:
        def s(c): text_(c, "2016", 0, 74, 70, SK, RD); text_(c, "51 patienter", 0, 160, 54); text_(c, "cancer", 0, 226, 54)
        lapp(c, "studie", 340, 290, s, .04)
    # snöret längs lapparna
    q = {("v1", "son"): .2, ("son", "far"): 0., ("far", "dotter"): .3, ("dotter", "oga"): TT[2] - .3, ("oga", "gift"): TT[3] - .3, ("gift", "ar1"): TT[5] - .2, ("ar1", "ar2"): TT[5] + .5, ("ar2", "lab"): TT[5] + 1.1, ("lab", "studie"): TT[7] - .3, ("studie", "s2"): TT[7] + 1.6, ("s2", "frisk"): TT[7] + 2.0, ("frisk", "v1"): TT[7] + 2.4}
    for (a, b), t0 in q.items(): snore(c, P[a], P[b], 1 if t0 < 1 else mj((t - t0) / (.55 if b != "gift" else .6)))
    syn = {"ar1": TT[5] - .4, "s2": TT[5] - .4, "ar2": TT[5] - .4, "lab": TT[5] + .8, "studie": TT[7] - .4, "frisk": TT[4] - .4, "gift": TT[3] - .4, "oga": TT[2] - .4, "frukost": TT[1] - .15}
    for n, (x, y) in P.items(): t > syn.get(n, -1) and nal(c, x, y)
# kameran: mitten x, y och zoom
KAM = [(0, 1500, 1040, .565), (2.5, 1500, 1040, .585), (3.5, 1500, 1610, .90), (4.8, 1500, 1625, .93), (5.8, 2400, 1950, 1.15), (7.5, 2405, 1960, 1.2), (8.7, 1850, 2130, 1.12), (10.1, 1850, 2140, 1.16), (11.0, 1190, 2130, 1.25), (12.5, 1190, 2140, 1.29), (13.3, 1690, 2520, .95), (14.4, 1620, 2990, .95), (15.3, 1500, 3400, 1.1), (18.6, 1500, 3425, 1.2), (19.5, 1240, 3090, 1.2), (21.7, 1235, 3095, 1.24), (23.6, 1500, 2030, .345), (99, 1500, 2030, .355)]
def kam(t):
    i = max(j for j in range(len(KAM) - 1) if KAM[j][0] <= t); a, b = KAM[i], KAM[i + 1]; q = mj((t - a[0]) / (b[0] - a[0])) if b[0] < 90 else 0; z = math.exp(math.log(a[3]) + (math.log(b[3]) - math.log(a[3])) * q); return a[1] + (b[1] - a[1]) * q, a[2] + (b[2] - a[2]) * q, z
def ruta(c, t):
    tavla(); x, y, z = kam(t); tackt(c, (30, 22, 20)); c.save(); c.translate(530, 1010); c.scale(z, z); c.translate(-x + 4 * math.sin(t * .9) / z, -y + 3 * math.sin(t * .7) / z)
    c.save(); c.scale(2, 2); c.set_source_surface(TAV["b"], 0, 0); c.paint(); c.restore(); oppnad(c, t); sl = mj((t - TT[8] - .5) / 1.2)
    if sl > 0:      # allt utom snöret tonas ner, och snöret visar svampen
        c.rectangle(0, 0, 3000, 4300); fyll(c, (14, 12, 12), .74 * sl); F_ = [P[n] for n in TR]
        F_ = [(*P[n], 1) if n in ("gift", "frisk", "far") else P[n] for n in TR[:-1]]
        for w, a in ((110, .10), (60, .18), (26, 1.)): kurva(c, F_, k=.9); c.set_line_width(w); c.set_line_join(1); c.set_source_rgba(*f01((255, 84, 66), a * sl)); c.stroke()
        c.move_to(*P["frisk"]); c.curve_to(1420, 2110, 1580, 2110, *P["gift"]); c.set_line_width(24); c.set_source_rgba(*f01((255, 84, 66), sl)); c.stroke()
    c.restore()
    g = C.RadialGradient(530, 960, 360, 530, 960, 1250); g.add_color_stop_rgba(0, 1, .9, .6, .10 * (1 - sl)); g.add_color_stop_rgba(.35, 0, 0, 0, 0); g.add_color_stop_rgba(1, .02, .01, .01, .80); c.set_source(g); c.paint()
    g = C.LinearGradient(0, 0, 0, 640); g.add_color_stop_rgba(0, .05, .04, .04, .97); g.add_color_stop_rgba(.64, .05, .04, .04, .93); g.add_color_stop_rgba(1, .05, .04, .04, 0); c.set_source(g); c.rectangle(0, 0, W, 640); c.fill()
    GU = (255, 206, 104)
    def rad(a, b, r, st=84): al = (1. if a == 0 else mj((t - a) / .22)) * (1 - mj((t - b + .18) / .18)); a <= t < b and block(c, r, 260 - (40 if len(r) > 2 else 0), st, 1.2, namn=SK, farg=CR, mark=GU, a=al)
    rad(0, TT[1], ("En *skrattar*", "En har tappat *synen*", "En *slår* omkring sig"), 80); rad(TT[1] + .1, TT[2], ("De har ätit", "*samma frukost*")); rad(TT[2] + .2, TT[3], ("Doktorn ser", "*enorma pupiller*")); rad(TT[3] + .2, TT[4], ("Han skriver", "att de har ätit *gift*")); rad(TT[4] + .2, TT[5], ("Alla fem", "blir *friska*")); rad(TT[5] + .1, TT[6], ("Svaret kom", "*164 år* senare")); rad(TT[6], TT[7], ("De hade ätit", "*magisk svamp*")); rad(TT[7], TT[8], ("De hade ätit", "*magisk svamp*") if False else ("2016 fick 51 cancersjuka", "*samma ämne*")); rad(TT[8] + .1, 99, ("De blev *mindre rädda*", "för att dö"), 90)
    loggan(c, W / 2 - 10, 92, 62, False, mj((t - TT[10] - .6) / .4))
# ---------------------------------------------------------------- ljudet: gående bas, vispar och dämpad trumpet
def ljud(m):
    bt = 60 / 112; N = []; R = random.Random(8); sw = .64
    gang = ((38, 41, 45, 47), (48, 47, 45, 41), (43, 46, 50, 46), (45, 43, 40, 37)); ack = ((53, 60, 64), (53, 59, 64), (53, 58, 62), (52, 55, 61)); b = 0; bp = 0
    while b * 4 * bt < SLUT - 2.2:
        a = b * 4 * bt; g_ = gang[b % 4]
        for i, n in enumerate(g_):
            N.append((a + i * bt + R.gauss(0, .006), bt * .92, n - 0, 92 - 8 * (i % 2), 32)); N.append((a + i * bt, .1, 51, 50 + 16 * (i % 2), "t40"))
            if i % 2: N.append((a + i * bt + sw * bt, .1, 51, 34, "t40")); N.append((a + i * bt, .1, 44, 44, "t40"))
            N.append((a + i * bt, .25, 40, 26 + 18 * (i % 2), "t40"))
        for n in ack[b % 4]: N.append((a + sw * bt, .22, n + 12, 42, 11)); b % 2 and N.append((a + (2 + sw) * bt, .18, n + 12, 36, 11))
        b += 1
    mel = ((0, ((0, 1.6, 69), (1.64, .3, 72), (2, 1.9, 74))), (1, ((1.64, .3, 72), (2, .6, 69), (2.64, 1.3, 65))), (4, ((0, 1.6, 69), (1.64, .3, 72), (2, .6, 75), (2.64, 1.3, 74))), (5, ((1, .6, 72), (1.64, .3, 69), (2, 1.9, 67))), (8, ((0, 2.6, 74), (2.64, .3, 72), (3, .9, 69))), (9, ((0, 2.9, 65),)), (11, ((1.64, .3, 69), (2, .6, 72), (2.64, 1.2, 74))), (12, ((0, 1.6, 77), (1.64, .3, 76), (2, 1.9, 74))))
    for b, L in mel:
        for p, l, n in L: N.append((b * 4 * bt + p * bt + .012, l * bt, n, 66, 59))
    e = SLUT - 2.1; [N.append((e, 2.0, n, v, i)) for n, v, i in ((38, 96, 32), (65, 46, 11), (69, 46, 11), (72, 46, 11), (76, 46, 11), (74, 58, 59))]; N.append((e, 1.8, 49, 40, "t40"))
    x = orkester(N, m.l); x /= np.abs(x).max(); m.lagg(x, 0, .9, rum=.28)
    for a in (TT[1] - .15, TT[2] - .4, TT[3] - .4, TT[4] - .4, TT[5] + .8, TT[7] - .4): m.lagg(papper(.28), a, .40); m.lagg(tick(1, True), a + .22, .55)
    m.lagg(stamp_(), TT[3] + .98, 1.25, rum=.25); [m.lagg(svep(.9), a, .16) for a in (2.5, 4.9, 7.5, 10.1, 12.4, 13.4, 21.8)]
if __name__ == "__main__": kor("deckaren")
