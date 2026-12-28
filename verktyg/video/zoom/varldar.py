"""Tolv världar i varandra. Texten är Tonis godkända berättelse (28 dec 2026). Fakta: Marks 1979 kap 7, Hofmann kap 6."""
from figurer import *
R_ = np.random.default_rng(21); S_ = SLAG
T_ = lambda gammal, ny: gammal if SLAG == .5 else ny      # ZOOM_BPM=120 ger första versionen (v2), annars 132 slag i minuten och hela takter
def stralar(p, x, y, n, f, vr=0., r=1900, a=1.): [p.f(poly([(x, y), (x + r * math.cos(q), y + r * math.sin(q)), (x + r * math.cos(q + math.pi / n), y + r * math.sin(q + math.pi / n))]), f, None, a) for q in np.arange(n) * PI2 / n + vr]
W_, G_ = CREAM, GULD
def rad(s, f=W_): return [(o, f) for o in s.split()]
class V1(Varld):
    """hooken: en svamp med ett öga, omringad av män i hatt"""
    slag = 6; forr = 1.25; halfarg = INK
    def hal(s, t): return 540, 1122, 92
    def skak(s, t): return 0, 0, 0
    def text(s, p, t): rader(p, [rad("CIA vill göra"), rad("magisk svamp", G_) + rad("till"), rad("ett") + rad("sanningsserum", G_)], t, 222, 880, 112)
    def rita(s, p, t, sub):
        p.bg("ff4a36", ("r", 540, 1100, 200, .35, 1300, -.55)); stralar(p, 540, 1120, 14, "ff6a4a", t * .16); pu = 1 + .018 * math.sin(t * PI2 / S_)
        for i, x in enumerate((-330, 40, 1040, 1410)): v = math.atan2(540 - x, 640) + .06 * math.sin(t * 1.6 + i); q = (x, 1640); p.f(poly([q, (q[0] + math.sin(v - .13) * 1500, q[1] - math.cos(v - .13) * 1500), (q[0] + math.sin(v + .13) * 1500, q[1] - math.cos(v + .13) * 1500)]), "ffe9a8", None, .30)
        with p:
            p.flytt(540, 1640, .012 * math.sin(t * 2.2), pu, 2 - pu).flytt(-540, -1640); x, y = 540, 1640; p.f(mjuk([(440, 1700), (462, 1420), (440, 1240), (640, 1240), (622, 1420), (652, 1700)], k=.8), CREAM, (450, 0, .2, 650, 0, -.8)); p.skugga(ruta_(420, 1240, 250, 150), 0, 1240, -.85, 0, 1390, 0)
            p.f(ell(540, 1290, 420, 70), "2a1060"); [p.l(ln((540 + math.cos(a) * 90, 1290 + math.sin(a) * 16), (540 + math.cos(a) * 400, 1290 + math.sin(a) * 64)), "5a30b0", 5) for a in np.linspace(.1, 3.04, 26)]
            p.f(mjuk([(112, 1296), (150, 1120), (270, 920), (430, 770), (520, 700), (560, 700), (650, 770), (810, 920), (930, 1120), (968, 1296), (760, 1262), (540, 1252), (320, 1262)]), "7a34f0", (260, 860, .55, 900, 1260, -.95)); p.f(mjuk([(228, 1120), (300, 980), (420, 850), (470, 818), (400, 930), (310, 1060), (268, 1160)]), "ffffff", None, .22)
            bl = kl(1 - abs(t - 1.45) / .13) if t > 0 else 0; oga(p, 540, 1122, 205, G_, sub, bl * .98, .45, hud="5a20c8")
        p.f(mjuk([(-700, 1700), (-200, 1652), (300, 1640), (780, 1640), (1300, 1656), (1800, 1700), (1800, 2300), (-700, 2300)]), "3a0f2a", (0, 1640, 0, 0, 1900, -.8))
        for i, x in enumerate((-330, -120, 90, 300, 790, 990, 1200, 1410)):
            q = 1; g = 14 * abs(math.sin(t * math.pi / S_ + i * .9)); yy = 1790 - g + 30 * (i % 2)
            with p: p.flytt(x, yy, (.05 if x < 540 else -.05), 1.15); p.f(mjuk([(-120, 220), (-104, 40), (-40, -6), (40, -6), (104, 40), (120, 220)]), INK, (-100, 0, .28, 100, 60, -.2)); p.f(ell(0, -44, 44, 52), "2e2050"); hatt(p, 0, -66, .92, INK, ROD)
class V2(Varld):
    """Mexiko: orden rinner ur munnen som en snäcka"""
    slag = T_(7, 8); halfarg = TEAL
    def hal(s, t): return 742, 1085, 74
    def text(s, p, t): rader(p, [rad("CIA har läst att den"), rad("fått folk i Mexiko"), rad("att bekänna", G_)], t, 222, 880, 104)
    def rita(s, p, t, sub):
        p.bg("23209a", (0, 100, -.7, 0, 1500, .30)); [p.f(cirk(-500 + (i * 377) % 2100, 60 + (i * 211) % 900, 3 + i % 4), "fff1d6", None, .5 + .5 * math.sin(t * 3 + i)) for i in range(60)]
        p.f(cirk(300, 1060, 470), "ff8a3c", ("r", 200, 930, 100, .5, 520, -.4)); p.bild(mask("1953", 150, 0, 6), 392, 716, "8a2f10", 1, .05); [p.l(cirk(300, 1060, 500 + 46 * k + 8 * math.sin(t * 2 + k)), "ff8a3c", 9, .5 - .13 * k) for k in range(3)]
        p.f(mjuk([(-700, 1560), (-300, 1380), (0, 1500), (420, 1410), (900, 1530), (1300, 1390), (1800, 1520), (1800, 2300), (-700, 2300)]), "15126a", (0, 1400, .1, 0, 1800, -.7))
        # ansiktet i profil: en mask av lera
        a = .5 + .5 * math.sin(t * PI2 / S_ / 2); g = 26 * a
        with p:
            p.flytt(0, 0); p.f(mjuk([(-260, 2300), (-250, 1760), (-120, 1590), (60, 1560), (200, 1600), (330, 1760), (380, 2300)]), ROD, (-200, 1700, .2, 300, 1900, -.8)); [p.l(mjuk([(-200, 1720 + 60 * k), (40, 1800 + 60 * k), (300, 1730 + 60 * k)], False), GULD if k % 2 else CREAM, 14) for k in range(4)]
            p.f(mjuk([(-20, 1640), (-10, 1470), (-120, 1380), (-150, 1150), (-80, 930), (90, 850), (260, 880), (330, 960), (338, 1050), (392, 1130), (400, 1160), (350, 1182), (346, 1206), (372, 1226), (330, 1246)] + [(326, 1262 + g * .5), (362, 1284 + g), (352, 1312 + g), (330, 1370 + g), (240, 1408 + g * .6), (190, 1430), (200, 1640)], k=.72), "c9643a", (-60, 950, .30, 330, 1420, -.85))
            p.f(mjuk([(346, 1228), (300, 1236), (252, 1246 + g * .2), (300, 1262 + g * .5), (350, 1282 + g)], k=.6), "4a1420"); p.f(mjuk([(-170, 1130), (-190, 940), (-90, 800), (110, 740), (300, 800), (352, 900), (330, 960), (200, 900), (40, 930), (-40, 1040), (-60, 1240), (-130, 1330)]), INK, (0, 780, .35, -100, 1200, -.3)); p.f(mjuk([(-60, 960), (120, 868), (330, 916), (340, 972), (130, 926), (-40, 1016)]), ROD); [p.f(cirk(-14 + 62 * k, 962 - 40 * math.sin(k * .62), 14), GULD) for k in range(6)]
            p.f(mjuk([(196, 1062), (250, 1036), (306, 1052), (260, 1086)]), "fffaf0"); p.f(cirk(262, 1060, 17), INK); p.l(mjuk([(180, 1010), (250, 984), (320, 1004)], False), INK, 16); p.f(cirk(-30, 1190, 34), GULD, ("r", -38, 1180, 2, .7, 36, -.6)); p.l(cirk(-30, 1190, 15), INK, 5); [p.l(ln((120 + 40 * k, 1150), (120 + 40 * k, 1230)), CREAM, 11) for k in range(3)]
        # talet: en snäcka som växer, och små runt om
        q = ut((t + .5) / 1.3) if t > -.6 else 0; n = 70; P_ = []
        for i in range(n): u = i / (n - 1) * q; an = math.pi * .98 - u * PI2 * 1.45; rr = 330 * (1 - u * .72) ; P_.append((742 + math.cos(an) * rr * 1.0, 1085 - math.sin(an) * rr * -1.0))
        if len(P_) > 4 and q > .03: p.l(mjuk(P_, False), INK, 92); p.l(mjuk(P_, False), TEAL, 70); p.l(mjuk(P_, False), CREAM, 12, .9, True, (2, 34))
        for i, (x, y, r, f, v) in enumerate(((820, 1500, 64, GULD, 0), (600, 1560, 46, ROSA, 1), (1010, 760, 52, ROSA, 2), (1180, 1330, 70, ROD, 3), (1330, 1000, 60, GULD, 4))):
            k = fj(t - .35 - i * .12)
            if k > 0: p.l(mjuk([(x + math.cos(v + u * 9) * r * k * (1 - u * .8), y + math.sin(v + u * 9) * r * k * (1 - u * .8) - 10 * math.sin(t * 3 + i)) for u in np.linspace(0, 1, 26)], False), f, 24)
        k = fj((t + .2) / .8, 6, 9) if t > -.2 else 0; p.f(cirk(742, 1085, 96 * max(.05, k)), GULD, ("r", 720, 1060, 10, .6, 96, -.6)); k > .3 and sub()
class V3(Varld):
    """bankiren: nästa värld speglas i glasögonen"""
    slag = T_(7, 8); halfarg = "ffc83a"
    def hal(s, t): return 704, 1118, 128
    def text(s, p, t): rader(p, [rad("Bankiren"), rad("Gordon Wasson"), rad("ska dit och hämta den", G_)], t, 222, 880, 104)
    def rita(s, p, t, sub):
        p.bg("0fb8b0", (0, 200, -.35, 0, 1700, .45)); p.f(cirk(1120, 640, 210), "ffd65a", ("r", 1060, 580, 40, .5, 230, -.3))
        for i, (x, y, k) in enumerate(((-200, 760, 1.2), (330, 640, .8), (900, 880, 1.), (1400, 1040, 1.3), (-420, 1200, 1.))):
            X = x + (t * 34 * k) % 60 * 1.; [p.f(cirk(X + d * 78 * k, y + (0 if d % 2 else 22) * k, (74 if d % 2 else 54) * k), "e8fff8", (0, y - 60, .2, 0, y + 70 * k, -.35)) for d in range(-1, 3)]; p.f(ruta_(X - 130 * k, y + 10 * k, 330 * k, 66 * k, 33 * k), "e8fff8", (0, y, 0, 0, y + 76 * k, -.4))
        b = 8 * math.sin(t * PI2 / S_ / 2)
        with p:
            p.flytt(0, b); p.f(mjuk([(-140, 2300), (-60, 1740), (180, 1590), (430, 1540), (650, 1540), (900, 1590), (1140, 1740), (1220, 2300)]), "f3dfb4", (100, 1600, .2, 1000, 1950, -.9)); p.f(poly([(430, 1530), (650, 1530), (560, 1900)]), "ffffff"); p.f(poly([(505, 1590), (575, 1590), (600, 1900), (540, 1960), (480, 1900)]), BLA, (480, 0, .2, 600, 0, -.6)); [p.f(poly([(540 + k * 116, 1524), (540 + k * 230, 1570), (540 + k * 120, 1820), (540 + k * 14, 1900)]), "e6cb92", (0, 1560, 0, 0, 1900, -.8)) for k in (-1, 1)]
            p.f(ruta_(440, 1390, 200, 190, 60), mix(HUD, INK, .15), (0, 1400, -.8, 0, 1560, 0)); p.f(mjuk([(252, 1060), (270, 1300), (380, 1450), (540, 1496), (700, 1450), (810, 1300), (828, 1060), (760, 880), (540, 840), (320, 880)]), HUD, (300, 1000, .3, 830, 1420, -.8)); [p.f(ell(540 + k * 296, 1150, 34, 62), mix(HUD, ROD, .16)) for k in (-1, 1)]
            p.f(mjuk([(500, 1200), (520, 1120), (560, 1120), (588, 1240), (540, 1282), (492, 1250)]), mix(HUD, ROD, .22), (500, 1130, .2, 580, 1270, -.7)); p.l(mjuk([(430, 1366), (540, 1392), (640, 1360), (666, 1340)], False), "7a2a2a", 14); [p.l(mjuk([(540 + k * 90, 948), (540 + k * 170, 922), (540 + k * 250, 958)], False), "8a5a3a", 26) for k in (-1, 1)]
            with p: p.klipp(cirk(376, 1118, 128)); p.f(cirk(376, 1118, 130), "cdeccf"); p.l(mjuk([(240, 1230), (310, 1160), (360, 1190), (420, 1120), (430, 1070)], False), ROD, 12, 1., True, (4, 24)); [p.l(ln((430 + a * 26, 1056 - 26), (430 - a * 26, 1056 + 26)), ROD, 15) for a in (-1, 1)]; p.l(mjuk([(240, 1080), (330, 1050), (400, 1000)], False), TEAL, 22); p.f(poly([(290, 1090 + 30), (326, 1050), (362, 1120)]), GRON)
        sub()
        with p:
            p.flytt(0, b * .0); [p.l(cirk(x, 1118, 134), INK, 24) for x in (376, 704)]; p.l(mjuk([(506, 1104), (540, 1086), (574, 1104)], False), INK, 20); p.l(ln((244, 1096), (238, 1090)), INK, 18); [p.l(mjuk([(x - 84, 1070), (x - 60, 1040), (x - 30, 1026)], False), "ffffff", 13, .8) for x in (376, 704)]
            p.f(mjuk([(270, 930), (300, 740), (400, 640), (540, 676), (680, 640), (780, 740), (810, 930), (540, 900)]), "fff1d6", (300, 700, .2, 800, 900, -.75)); p.f(mjuk([(272, 852), (540, 818), (808, 852), (812, 934), (540, 896), (268, 934)]), "8a3a22"); p.f(mjuk([(60, 958), (260, 896), (540, 872), (820, 896), (1020, 958), (800, 962), (540, 942), (280, 962)]), "fff1d6", (0, 890, .2, 0, 965, -.9))
        # flygplanet drar en banderoll med årtalet framför hatten
        X = 710 + 240 * t; Y = 716 + 16 * math.sin(t * 2.2); n = 24; vag = lambda u: Y + 12 * math.sin(u * 7 - t * 7) * (.25 + u); x1 = X - 190; L_ = 560; over = [(x1 - L_ * u, vag(u) - 46) for u in np.linspace(0, 1, n)]; under = [(x1 - L_ * u, vag(u) + 46) for u in np.linspace(1, 0, n)]
        p.l(ln((X - 120, Y - 10), (x1, vag(0) - 40)), INK, 6); p.l(ln((X - 120, Y - 10), (x1, vag(0) + 40)), INK, 6); p.f(poly(over + [(x1 - L_ + 40, vag(1))] + under), "fffaf0", (0, Y - 50, .1, 0, Y + 60, -.45)); f_ = fnt(66); tx = "SOMMAREN 1956"; bredd = sum(f_.getlength(c) + 3 for c in tx); xx = x1 - 28 - bredd
        for c in tx:
            wc = f_.getlength(c) + 3; u = (x1 - xx - wc / 2) / L_; c != " " and p.bild(mask(c, 66), xx + wc / 2, vag(u), "d8341f", 1, math.atan2(vag(u - .02) - vag(u + .02), .04 * L_)); xx += wc
        with p: p.flytt(X, Y, -.08 + .05 * math.sin(t * 3), 1.25); p.f(mjuk([(-100, -6), (-70, -26), (60, -30), (106, -4), (60, 24), (-60, 18)]), ROD, (0, -30, .3, 0, 26, -.8)); p.f(poly([(-96, -8), (-128, -64), (-84, -60), (-62, -18)]), ROD); p.f(poly([(-14, 0), (-58, 74), (-18, 76), (40, 4)]), CREAM, (0, 0, -.4, 0, 70, .2)); p.f(ruta_(34, -24, 26, 16, 6), INK); p.f(ell(108, -2, 7, 46 * abs(math.sin(t * 40)) + 8), INK)
class V4(Varld):
    """skuggan på väggen betalar"""
    slag = T_(9, 10); halfarg = GRON
    def hal(s, t): return 672, 905, 74
    def text(s, p, t):
        if t < T_(4.75, 5) * S_ + s.forr: rader(p, [rad("Därför betalar CIA"), rad("en kemist för"), rad("att följa med", "ffe9a8")], t, 222, 880, 104)
        else: rader(p, [rad("Wasson"), rad("anar ingenting", "ffe9a8")], t - T_(4.75, 5) * S_ - s.forr, 222, 880, 104)
    def rita(s, p, t, sub):
        p.bg("ff9a1f", (0, 300, -.15, 0, 1600, .45)); [p.f(ruta_(-700, -300 + 170 * k, 2500, 8), "f0841a", None, .7) for k in range(12)]; b = 6 * math.sin(t * 2.4)
        with p:      # skuggan
            p.flytt(0, b); p.f(mjuk([(60, 2000), (110, 1480), (250, 1250), (420, 1150), (640, 1130), (860, 1170), (1010, 1290), (1120, 1520), (1180, 2000)]), INK, (200, 1200, .22, 1000, 1400, -.1)); p.f(poly([(440, 1190), (640, 1330), (840, 1190), (800, 1080), (480, 1080)]), "2e2050"); p.f(mjuk([(470, 860), (490, 1060), (590, 1180), (700, 1180), (800, 1060), (815, 860), (640, 800)]), "2a1d4c", (480, 900, .25, 810, 1000, -.3)); hatt(p, 640, 838, 2.75, INK, ROD, -.03)
        p.f(cirk(672, 905 + b * 0, 92), CREAM); sub(); p.l(cirk(672, 905, 86), G_, 18); p.l(mjuk([(752, 950), (800, 1060), (770, 1190)], False), G_, 6)
        p.f(mjuk([(-700, 1560), (0, 1540), (1100, 1545), (1800, 1560), (1800, 2300), (-700, 2300)]), "c8401e", (0, 1540, .25, 0, 1900, -.75)); fa = t * 2 * math.pi / S_ / 2
        for i in range(13):      # mynten regnar ner i väskan
            u = t - .05 - i * .15
            if 0 < u < .62: q = u / .62; x, y = 150 + 60 * math.sin(i * 2.1) + (235 - 150 - 60 * math.sin(i * 2.1)) * q, 760 + 700 * q * q; p.f(ell(x, y, 34 * abs(math.cos(u * 12 + i)) + 6, 36), G_, (x - 24, y - 24, .6, x + 28, y + 28, -.8)); p.l(ell(x, y, 34 * abs(math.cos(u * 12 + i)) + 6, 36), "b8720a", 5)
        w = ss((t - T_(4.6, 4.8) * S_) / .5); gubbe(p, "kemist", 330 + 20 * w, 1640, .92, fa, .9, 1, prop=vaska, nick=.05); vis = ut((t - .2) / .8); gubbe(p, "bankir", 1240 - 400 * vis, 1650, 1.0, fa + .7, .9, 1, nick=-.10, mun=.5 + .5 * math.sin(t * 9) * w, arm=2.2 + .3 * math.sin(t * 5) if w > .3 else None)
        if w > 0: [p.bild(mask("~", 120), 960 + 40 * k, 1190 - (t * 90 + k * 60) % 180, CREAM, .8, 0, w * .9) for k in range(2)]
class V5(Varld):
    """fransmannen med luppen: kom ihåg honom"""
    slag = T_(9, 10); halfarg = INK
    def hal(s, t): return 700, 1120, 98
    def text(s, p, t):
        if t < T_(4.9, 5) * S_ + s.forr: rader(p, [rad("Med på resan är"), rad("också en fransk"), rad("svampforskare", G_)], t, 222, 880, 104)
        else: rader(p, [rad("Kom ihåg"), rad("honom", G_)], t - T_(4.9, 5) * S_ - s.forr, 222, 880, 104)
    def rita(s, p, t, sub):
        p.bg("0e7a4a", ("r", 540, 1100, 100, .45, 1300, -.75)); vi = kl(1 - abs(t - 5.6 * S_) / .22) if t > 0 else 0
        for i in range(16): a = i * 2.4; x = -560 + (i * 487) % 2200; y = 560 + (i * 331) % 1200; v = a + .10 * math.sin(t * 1.8 + i); L_ = 260; p.f(mjuk([(x, y), (x + math.cos(v - .35) * L_ * .5, y + math.sin(v - .35) * L_ * .5), (x + math.cos(v) * L_, y + math.sin(v) * L_), (x + math.cos(v + .35) * L_ * .5, y + math.sin(v + .35) * L_ * .5)]), ("16945a", "0a6440", "25ad6c")[i % 3], (x, y, -.6, x + math.cos(v) * L_, y + math.sin(v) * L_, .1))
        with p:
            p.flytt(0, 9 * math.sin(t * PI2 / S_ / 2)); p.f(mjuk([(-200, 2300), (-90, 1800), (140, 1620), (400, 1560), (680, 1560), (940, 1620), (1170, 1800), (1280, 2300)]), "2b3fbf", (100, 1600, .25, 1050, 1950, -.9)); p.f(mjuk([(300, 1560), (540, 1640), (780, 1560), (800, 1640), (540, 1740), (280, 1640)]), ROD, (0, 1560, .2, 0, 1740, -.8))
            p.f(mjuk([(250, 1060), (270, 1280), (540, 1500), (810, 1280), (830, 1060), (760, 880), (540, 850), (320, 880)]), HUD, (300, 1000, .3, 830, 1300, -.7)); [p.f(ell(540 + k * 292, 1150, 34, 58), mix(HUD, ROD, .16)) for k in (-1, 1)]
            p.f(mjuk([(262, 1180), (330, 1270), (430, 1290), (540, 1262), (650, 1290), (750, 1270), (818, 1180), (820, 1400), (720, 1580), (600, 1670), (540, 1690), (480, 1670), (360, 1580), (260, 1400)]), "d8602a", (300, 1250, .25, 780, 1600, -.9)); [p.l(mjuk([(360 + 60 * k, 1380 + 10 * abs(k - 3)), (400 + 46 * k, 1480), (450 + 30 * k, 1590 - 14 * abs(k - 3))], False), "b04818", 9) for k in range(7)]
            p.f(mjuk([(540, 1290), (440, 1262), (330, 1310), (300, 1270), (380, 1230), (540, 1246), (700, 1230), (780, 1270), (750, 1310), (640, 1262)]), "b8481c"); le = .4 + .6 * ss((t - T_(4.9, 5) * S_) / .3); p.f(mjuk([(460, 1340), (540, 1350), (620, 1340), (540, 1350 + 52 * le)]), "5a1424")
            p.f(mjuk([(496, 1210), (516, 1120), (564, 1120), (590, 1220), (540, 1262)]), mix(HUD, ROD, .28), (500, 1130, .2, 590, 1250, -.6))
            oga(p, 366, 1096, 62, "3a8ae0", None, vi, .48, hud=HUD); p.l(mjuk([(280, 990 - 14 * vi), (366, 962 + 10 * vi), (450, 996)], False), "b8481c", 28)
            p.f(mjuk([(206, 930), (150, 800), (300, 660), (560, 610), (820, 660), (920, 800), (850, 920), (540, 872)]), "26309c", (300, 680, .3, 850, 900, -.8)); p.l(ln((560, 616), (572, 566)), "26309c", 26); p.f(mjuk([(214, 900), (540, 846), (858, 900), (846, 960), (540, 906), (222, 962)]), "1c2478")
        # luppen med jätteögat
        with p:
            p.flytt(0, 0); p.l(ln((846, 1330), (1010, 1640)), "7a3a1c", 58); p.l(ln((838, 1318), (1000, 1626)), "a85a2c", 16); p.f(mjuk([(930, 1470), (1010, 1430), (1090, 1500), (1130, 1640), (1240, 1900), (960, 1960), (900, 1640)]), HUD, (930, 1450, .2, 1100, 1700, -.8)); [p.l(ln((916 + 14 * k, 1512 + 48 * k), (1010 + 14 * k, 1480 + 48 * k)), mix(HUD, ROD, .15), 44) for k in range(3)]
            p.f(cirk(700, 1120, 236), "ffd9b0", ("r", 640, 1040, 60, .4, 240, -.5))
            with p: p.klipp(cirk(700, 1120, 232)); oga(p, 700, 1120, 208, "3a8ae0", sub, 0, .47)
            p.l(cirk(700, 1120, 238), G_, 40); p.l(cirk(700, 1120, 256), "a86a10", 8); p.l(mjuk([(540, 1010), (590, 946), (660, 912)], False), "ffffff", 18, .75)
        for i in range(9): x = -480 + i * 250 + (i % 2) * 60; k = fj(t + .25 - i * .09, 5, 9); k > 0 and svamp(p, x, 2010, 300 * k * (1.1 if i % 2 else .8), 210 * k, (ROSA, G_, "ff6a4a")[i % 3], v=.08 * math.sin(t * 2 + i))

class V6(Varld):
    """ceremonin uppifrån som blir ett kalejdoskop"""
    slag = T_(13, 14); halfarg = "e9e2d0"; dyk = 1.1
    F = (ROD, G_, TEAL, ROSA, BLA, "ff7a1f", VIO, "c8f04a")
    def hal(s, t): return 540, 1080, 84
    def text(s, p, t):
        if t < T_(4.4, 6) * S_ + s.forr: rader(p, [rad("När mörkret faller"), rad("börjar ceremonin", G_)], t, 222, 880, 104)
        else: rader(p, [rad("Wasson får en av"), rad("sitt livs starkaste"), rad("upplevelser", G_)], t - T_(4.4, 6) * S_ - s.forr, 222, 880, 104)
    def rita(s, p, t, sub):
        F = s.F; p.bg("120a30", ("r", 540, 1080, 150, .28, 900, -.4)); u = t - T_(4.0, 5.75) * S_; w = ss(u / 1.0); cx, cy = 540, 1080
        if u > -.1:      # ringarna föds i mitten och slungas utåt, i all evighet
            fas = 12.5 * ut(u / 1.25) + max(0, u) * (.9 + .14 * max(0, u)); N = 15; k0 = math.floor(fas); fr = fas - k0
            for j in range(N, -1, -1):
                q = (j + fr); r = 74 * 1.30 ** q; n_ = int(k0 - j)
                if n_ < 0 or r > 2300: continue
                v = (.55 if n_ % 2 else -.55) * u + n_ * .37; n = 12; f1, f2 = F[n_ % 8], F[(n_ * 3 + 2) % 8]; p.f(cirk(cx, cy, r * 1.32), f1, ("r", cx, cy, r * .8, .25, r * 1.32, -.8)); sl = 1 + .06 * math.sin(t * PI2 / S_ + n_)
                for m in range(n):
                    with p:
                        p.flytt(cx, cy, v + m * PI2 / n, r / 100 * sl); y = -112
                        if n_ % 4 == 0: p.f(mjuk([(0, y - 26), (25, y + 6), (0, y + 26), (-25, y + 6)]), f2, (0, y - 26, .5, 0, y + 26, -.7)); p.f(cirk(0, y + 4, 8), CREAM)
                        elif n_ % 4 == 1: p.f(mjuk([(-27, y), (0, y - 14), (27, y), (0, y + 14)]), CREAM); p.f(cirk(0, y, 11), f2, ("r", 0, y, 2, .4, 11, -.7)); p.f(cirk(0, y, 5), INK)
                        elif n_ % 4 == 2: p.flytt(0, y + 24); svamp(p, 0, 0, 56, 44, f2)
                        else: p.f(poly([(0, y - 25), (25, y + 20), (-25, y + 20)]), f2, (0, y - 25, .5, 0, y + 20, -.6)); p.f(cirk(0, y + 6, 7), f1)
        if w < 1:
            a0 = 1 - w; p.f(cirk(cx, cy, 300 * a0 + 2), "ff7a1f", ("r", cx, cy, 20, .8, 300 * a0 + 3, -.9), .95 if a0 > .6 else a0)
            for i in range(12): v = i * PI2 / 12 + .06 * t; h = 34 * (1 + .18 * math.sin(t * 9 + i * 2)); x, y = cx + math.cos(v) * 275, cy + math.sin(v) * 275; k = fj(t + .1 - i * .11, 6, 10) * a0; k > .02 and p.f(mjuk([(x, y - h * 1.7 * k), (x + 17 * k, y - 4), (x, y + 13 * k), (x - 17 * k, y - 4)]), G_, (x, y - 40, .6, x, y + 13, -.6))
            for i in range(10):
                v = (i + .5) * PI2 / 10 - .03 * t; rr = 430 + 1500 * w * w + 7 * math.sin(t * 3 + i)
                with p: p.flytt(cx + math.cos(v) * rr, cy + math.sin(v) * rr, v - math.pi / 2); p.f(ell(0, 26, 96, 62), (ROD, TEAL, ROSA, BLA, "ff7a1f")[i % 5], (0, -40, .45, 0, 90, -.9)); p.l(ln((-62, 4), (-34, -62)), HUD, 26); p.l(ln((62, 4), (34, -62)), HUD, 26); (p.f(cirk(0, 4, 70), "f3dfb4", (0, -60, .3, 0, 74, -.7)), p.l(cirk(0, 4, 40), "8a3a22", 9), p.f(cirk(0, 4, 34), "fff1d6")) if i == 2 else (p.f(cirk(0, 4, 66), "3a2f5c", (0, -60, .3, 0, 74, -.7)), p.l(cirk(0, 4, 40), ROD, 9)) if i == 7 else p.f(cirk(0, 4, 46), INK, (0, -40, .35, 0, 50, -.2))
        w > .02 and p.skymma(0, 800, .80 * w); p.f(cirk(cx, cy, 104 + 6 * math.sin(t * PI2 / S_)), CREAM, ("r", cx, cy, 80, .2, 112, -.6)); sub()
class V7(Varld):
    """labyrinten: allt grått, en vilsen man"""
    slag = T_(6, 8); halfarg = "0f6f70"
    def hal(s, t): return 540, 1130, 84
    def text(s, p, t): rader(p, [rad("CIA:s kemist", "fffaf0"), rad("känner sig", "fffaf0"), rad("mest vilsen", "ffb81c")], t, 222, 880, 104, "1b1238")
    def rita(s, p, t, sub):
        p.bg("d9d1bd", ("r", 540, 1130, 200, .3, 1200, -.55)); g = "45405a"
        for i in range(9):
            r = 150 + i * 118; v = (1 if i % 2 else -1) * (.16 + .03 * i) * t * 2.2 + i * 1.9; n = 2 + i % 3; gap = 78 / r
            for m in range(n): a0, a1 = v + m * PI2 / n + gap, v + (m + 1) * PI2 / n; [p.l((lambda a0=a0, a1=a1, r=r, d=d: (lambda c: (c.new_sub_path(), c.arc(540, 1130 + d, r, a0, a1))))(), f_, b_) for d, f_, b_ in ((13, "a59c8c", 30), (0, g, 26))]
            if i % 2 == 0 and i < 8: a = v + gap * .2 + PI2 / n * .5; p.l(ln((540 + math.cos(a) * r, 1130 + math.sin(a) * r), (540 + math.cos(a) * (r + 118), 1130 + math.sin(a) * (r + 118))), g, 26)
        a = math.pi * .5 + 1.5 * math.sin(t * 1.5) ; x, y = 540 + math.cos(a) * 327, 1130 + math.sin(a) * 327; d = 1 if math.cos(t * 1.5) < 0 else -1; p.f(ell(x, y + 4, 66, 14), "8f8778"); gubbe(p, "kemist", x, y, .78, t * 11, .8, d, nick=.18 * math.sin(t * 7))
        for k in range(3): u = (t * .8 + k / 3) % 1; p.bild(mask("?", 120), x + 70 * math.sin(k * 2.4 + t) + 20, y - 330 - 90 * u, "ffb81c", .45 + .5 * u, .3 * math.sin(k + t * 3), 1 - u)
        p.f(cirk(540, 1130, 106), "fff1d6"); sub(); p.l(cirk(540, 1130, 96), "45405a", 22)
class V8(Varld):
    """påsen och stämpeln"""
    slag = 10; halfarg = "ff9ccb"
    def hal(s, t): return 540, 1405, 108
    def slog(s): return T_(4.7, 5) * S_
    def skak(s, t): u = t - s.slog(); return (26 * math.exp(-7 * u) * math.sin(u * 60), 34 * math.exp(-7 * u) * math.cos(u * 50), 0) if u > 0 else (0, 0, 0)
    def text(s, p, t):
        if t < s.slog() + s.forr: rader(p, [rad("Men han får med sig"), rad("en påse svamp", G_), rad("hem till labbet")], t, 222, 880, 104)
        else: rader(p, [rad("Nu vill CIA hitta"), rad("ämnet och hålla"), rad("det hemligt", "ff6a4a")], t - s.slog() - s.forr, 222, 880, 104)
    def rita(s, p, t, sub):
        u = t - s.slog(); p.bg("0d5560", ("r", 540, 1200, 200, .35, 1100, -.75)); p.f(poly([(540, -300), (-160, 1720), (1240, 1720)]), "fff1a8", None, .13); p.f(ruta_(-700, 900, 2500, 22), "083c48")
        for i, x in enumerate((-420, -250, -90, 60, 1010, 1170, 1330, 1490)): f = (ROSA, G_, TEAL, "ff6a4a")[i % 4]; p.f(mjuk([(x - 24, 790), (x - 24, 690), (x + 24, 690), (x + 24, 790), (x + 66, 896), (x - 66, 896)], k=.5), "bfe8e4", None, .5); p.f(mjuk([(x - 40, 838), (x + 40, 838), (x + 64, 896), (x - 64, 896)], k=.4), f, (x - 50, 840, .4, x + 60, 896, -.6)); [p.f(cirk(x + 12 * math.sin(t * 4 + i + m), 820 - (t * 90 + m * 50 + i * 20) % 170, 9 - m), f, None, .55) for m in range(3)]
        p.f(ruta_(-700, 1660, 2500, 900), "a8492a", (0, 1660, .3, 0, 2000, -.8)); p.f(ruta_(-700, 1660, 2500, 26), "d8703c"); k = fj(t + .55, 6, 9) if t > -.55 else .001; kn = 1 - .10 * math.exp(-9 * u) * math.cos(u * 30) if u > 0 else 1; p.f(ell(540, 1690, 360 * min(1, k), 34), "5e2414")
        with p:
            p.flytt(540, 1690, 0, k * (2 - kn), k * kn)
            for i, (x, h, b, v, f) in enumerate(((-190, 420, 260, -.22, ROSA), (170, 470, 270, .20, "ff6a4a"), (-20, 540, 320, -.02, VIO), (-105, 330, 210, -.10, G_), (90, 330, 210, .12, TEAL))): svamp(p, x, -520 + 14 * math.sin(t * 4 + i), h * .92, b, f, v=v)
            p.f(mjuk([(-290, 0), (-272, -300), (-300, -600), (-200, -570), (-100, -606), (0, -574), (100, -606), (200, -570), (300, -600), (272, -300), (290, 0)], k=.35), "d9a25c", (-260, -300, .30, 290, -100, -.85)); p.l(mjuk([(-150, -540), (-170, -300), (-150, -40)], False), "b07a3a", 7); p.l(mjuk([(190, -540), (176, -280), (200, -60)], False), "b07a3a", 7)
        if u > -.14:      # stämpeln: hela märket faller rakt ner och sitter sedan i påsens papper
            f_ = kl(-u / .14); z = 1 + .32 * f_; a = 1 - .75 * f_; Y0 = 1405
            with p:
                p.flytt(540, 1690, 0, k * (2 - kn), k * kn).flytt(-540, -1690); p.flytt(540, Y0, -.10, z).flytt(-540, -Y0); p.l(cirk(540, Y0, 189), "e02418", 20, a); p.l(cirk(540, Y0, 121), "e02418", 13, a)
                O_ = "HEMLIGT * HEMLIGT * "; [p.bild(mask(c, 49), 540 + 155 * math.cos(q), Y0 + 155 * math.sin(q), "e02418", 1, q + math.pi / 2, a) for i, c in enumerate(O_) if c != " " for q in [i / len(O_) * PI2 - 2.6]]
                p.f(cirk(540, Y0, 114), CREAM, None, max(.61, a)); sub()
        if u > 0: [p.f(cirk(540 + math.cos(q) * (215 + 600 * ut(u / .5)), 1405 + math.sin(q) * (215 + 600 * ut(u / .5)), 20 * (1 - kl(u / .5)) + .1), CREAM) for q in np.arange(14) * PI2 / 14 if u < .5]
class V9(Varld):
    """Paris: svampen växer, brevet flyger"""
    slag = 10; halfarg = "7cc8ff"
    def hal(s, t): return 540, 1180, 96
    def text(s, p, t):
        g = T_(4.7, 5) * S_ + s.forr;
        if t < g: rader(p, [rad("Samtidigt börjar"), rad("fransmannen odla"), rad("svampen i Paris", G_)], t, 222, 880, 104)
        else: rader(p, [rad("Han skickar den"), rad("till mannen"), rad("bakom LSD", G_)], t - g, 222, 880, 104)
    def rita(s, p, t, sub):
        p.bg("ff86b8", (0, 100, -.35, 0, 1500, .55)); p.f(cirk(760, 1040, 330), "ffd65a", ("r", 700, 960, 60, .4, 340, -.2)); u = t - T_(4.4, 4.7) * S_
        for i, (x, y, k) in enumerate(((-300, 700, 1.), (180, 820, .7), (1230, 760, 1.2))): X = x + 22 * t; [p.f(cirk(X + d * 76 * k, y, (70 - 16 * abs(d)) * k), "ffd9ea", (0, y - 60, .1, 0, y + 60, -.3)) for d in (-1, 0, 1)]
        with p:      # tornet
            p.flytt(300, 1560, 0, .98); c_ = "7a2a7a"; p.f(poly([(-10, -900), (10, -900), (26, -640), (60, -380), (200, 0), (110, 0), (30, -220), (-30, -220), (-110, 0), (-200, 0), (-60, -380), (-26, -640)]), c_, (-100, 0, .1, 160, 0, -.6)); p.f(ruta_(-92, -390, 184, 24), c_); p.f(ruta_(-46, -650, 92, 20), c_); p.f(ruta_(-140, -196, 280, 24), c_); [p.l(ln((-52 + 7 * m, -380 + 0), (44 - 4 * m, -470 - 40 * m)), "ff86b8", 5) for m in range(4)]; p.l(ln((0, -900), (0, -960)), c_, 8)
        p.f(mjuk([(-700, 1570), (-100, 1520), (540, 1560), (1100, 1510), (1800, 1570), (1800, 2300), (-700, 2300)]), "8a2a5a", (0, 1520, .2, 0, 1900, -.8))
        for rd, (y, sk_, n, f0) in enumerate(((1610, .62, 11, .0), (1760, .9, 9, .25), (2010, 1.35, 7, .5))):
            if rd == 2: gubbe(p, "fransman", 850, 1800, 1.12, 0, .0, -1, arm=1.0 + .5 * math.sin(t * 7), prop=lambda q: lupp_(q, 44)) 
            for i in range(n):
                x = -560 + i * (2200 / n) + 60 * (rd % 2); k = fj(t - f0 * .5 - .10 * ((i * 5) % n) * .6, 5, 10)
                if k > .02 and not (rd == 2 and 700 < x < 1010): svamp(p, x, y, 300 * sk_ * k * (1 + .2 * math.sin(i * 3)), 200 * sk_ * min(1.1, k), (VIO, "ff6a4a", G_, TEAL)[(i + rd) % 4], v=.05 * math.sin(t * 3 + i))
        if u > -.02:      # brevet
            k = fj(u, 5, 9); y = 1180 + 1000 * (1 - ut(u / .5)); v = -.06 + .03 * math.sin(t * 4) + (1 - ut(u / .5)) * -.8
            with p:
                p.flytt(540, y, v * 1.).flytt(-540, -1180); p.f(ruta_(196, 950, 700, 470, 16), "a01e54", None, .45); p.f(ruta_(180, 935, 720, 480, 14), "fffaf0", (180, 935, .1, 900, 1415, -.55)); [p.f(poly([(x_, y_), (x_ + 42, y_), (x_ + 22, y_ + 20), (x_ - 20, y_ + 20)]), (ROD, BLA)[m % 2]) for m in range(9) for x_, y_ in ((206 + m * 78, 937), (206 + m * 78, 1393))]; p.l(ln((190, 960), (540, 1200), (890, 960)), "d8c8b0", 9); p.f(mjuk([(540 + math.cos(q) * (132 + 13 * (m % 2)), 1180 + math.sin(q) * (132 + 13 * (m % 2))) for m, q in enumerate(np.linspace(0, PI2, 25)[:-1])]), "d81e2c", ("r", 500, 1130, 20, .5, 145, -.8)); p.l(cirk(540, 1180, 104), "8a0e1c", 12)
                sub()
class V10(Varld):
    """Schweiz: cykeln och molekylen"""
    slag = T_(10, 12); halfarg = VIO
    AT = [("C", 0, 1), ("C", -.866, .5), ("C", -.866, -.5), ("C", 0, -1), ("C", .866, -.5), ("C", .866, .5), ("C", 1.817, .809), ("C", 2.405, 0), ("N", 1.817, -.809), ("O", 0, 2), ("P", -.85, 2.55), ("O", -1.65, 3.1), ("O", -1.5, 1.7), ("O", -.35, 3.45), ("C", 2.15, 1.78), ("C", 3.13, 1.99), ("N", 3.45, 2.95), ("C", 4.4, 3.2), ("C", 2.75, 3.68)]
    BI = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (5, 6), (6, 7), (7, 8), (8, 4), (0, 9), (9, 10), (10, 11), (10, 12), (10, 13), (6, 14), (14, 15), (15, 16), (16, 17), (16, 18)]
    def plats(s, i, t): a, x, y = s.AT[i]; q = ut((t - .15 - i * .045) / .55); k = 106; X, Y = 392 + (x + .85) * k, 1010 - (y - 2.55) * k; v = i * 2.4; return X + math.cos(v) * 1500 * (1 - q), Y + math.sin(v) * 1500 * (1 - q)
    def hal(s, t): return 392, 1010, 84
    def text(s, p, t):
        g = T_(4.7, 6) * S_ + s.forr;
        if t < g: rader(p, [rad("I Schweiz hittar"), rad("Albert Hofmann", G_), rad("ämnet först")], t, 222, 880, 104)
        else: rader(p, [rad("Han döper det till")], t - g, 222, 880, 84); rader(p, [rad("PSILOCYBIN", G_)], t - g - .30, 328, 880, 170)
    def rita(s, p, t, sub):
        p.bg("49a6ff", (0, 100, -.45, 0, 1400, .45)); [p.f(poly([(x - b, 1600), (x, 1600 - h), (x + b, 1600)]), "2f6fd8", (x - b * .4, 0, .2, x + b * .5, 0, -.8)) or p.f(poly([(x - b * .30, 1600 - h * .70), (x, 1600 - h), (x + b * .30, 1600 - h * .70), (x + b * .13, 1600 - h * .75), (x + b * .02, 1600 - h * .66), (x - b * .12, 1600 - h * .74)]), "ffffff", (x, 0, 0, x + b * .3, 0, -.5)) for x, h, b in ((-420, 760, 520), (1480, 800, 560), (180, 560, 420), (860, 640, 460), (520, 460, 380))]
        p.f(mjuk([(-700, 1590), (-100, 1530), (540, 1600), (1200, 1530), (1800, 1590), (1800, 2300), (-700, 2300)]), "2fae5c", (0, 1530, .3, 0, 1900, -.8)); [p.f(cirk(-600 + (i * 263) % 2300, 1660 + (i * 97) % 300, 11), (CREAM, ROSA, G_)[i % 3]) for i in range(34)]
        hop = 1 + .06 * math.exp(-5 * (t - T_(4.7, 6) * S_)) * math.cos((t - T_(4.7, 6) * S_) * 20) if t > T_(4.7, 6) * S_ else 1; F_ = {"C": (CREAM, 31), "N": (BLA, 40), "O": (ROD, 42), "P": (G_, 100)}
        with p:
            p.flytt(392, 1010, 0, hop).flytt(-392, -1010); Q = [s.plats(i, t) for i in range(19)]
            if t > .9: [p.l(ln(Q[a], (Q[a][0] + (Q[b][0] - Q[a][0]) * w_, Q[a][1] + (Q[b][1] - Q[a][1]) * w_)), INK, 22) for m, (a, b) in enumerate(s.BI) for w_ in [ut((t - 1.0 - m * .02) / .25)] if w_ > 0]
            for i, (e, _x, _y) in enumerate(s.AT):
                if t > -.1 or e == "P": f, r = F_[e]; x, y = Q[i] if e != "P" else (392, 1010); p.f(cirk(x, y, r + 8), INK); p.f(cirk(x, y, r), f, ("r", x - r * .3, y - r * .35, r * .1, .6, r * 1.2, -.75))
            sub()
        # cykelturen
        X = -120 + T_(300, 235) * (t + .3); Y = 1800 + 10 * math.sin(X * .02); v = t * 7
        with p:
            p.flytt(X, Y, .03 * math.sin(t * 5), 1.05)
            for wx in (-120, 130): p.l(cirk(wx, -78, 74), INK, 13); [p.l(ln((wx + math.cos(v + m * math.pi / 5) * 70, -78 + math.sin(v + m * math.pi / 5) * 70), (wx - math.cos(v + m * math.pi / 5) * 70, -78 - math.sin(v + m * math.pi / 5) * 70)), "fff1d6", 3, .8) for m in range(5)]; p.f(cirk(wx, -78, 11), INK)
            p.l(ln((-120, -78), (-56, -190), (84, -196), (0, -82), (-120, -78)), ROD, 13); p.l(ln((0, -82), (-60, -206)), ROD, 13); p.l(ln((130, -78), (92, -232), (56, -244)), ROD, 13); p.l(ln((-92, -212), (-30, -212)), INK, 18)
            for m in (0, 1): a = v + m * math.pi; fx, fy = math.cos(a) * 34, -82 + math.sin(a) * 34; kx, ky = 24 + fx * .4, -168 + (fy + 82) * .4; p.l(ln((-58, -222), (kx, ky), (fx, fy)), mix("4b5a8c", INK, .4 * (1 - m)), 28); p.l(ln((fx - 12, fy + 6), (fx + 26, fy + 6)), INK, 16)
            p.f(mjuk([(-96, -210), (-60, -330), (-10, -396), (40, -380), (34, -300), (-14, -210)]), "fff8ec", (-70, -340, .2, 30, -230, -.75)); p.f(mjuk([(-80, -250), (-150, -230 + 16 * math.sin(t * 9)), (-190, -260 + 20 * math.sin(t * 9 + 1)), (-120, -290)]), "fff8ec", (0, -290, .1, 0, -230, -.7)); p.l(ln((14, -366), (52, -300), (62, -250)), "e8e0e4", 26)
            with p: p.flytt(26, -398); p.f(ell(8, -36, 42, 46), HUD, (-20, -50, .2, 48, -10, -.6)); p.f(ell(50, -34, 15, 11), mix(HUD, ROD, .2)); p.f(mjuk([(-36, -34), (-34, -74), (0, -90), (34, -78), (40, -60), (0, -64), (-22, -40)]), "b9b4c8"); p.l(cirk(28, -40, 14), INK, 5); p.f(cirk(30, -40, 5), INK)
class V11(Varld):
    """telefonen: nu får han beställa"""
    slag = T_(7, 8); halfarg = INK
    def hal(s, t): return 540, 1235, 92
    def skak(s, t): return 5 * math.sin(t * 70) * (math.sin(t * PI2 / 1.0) > .2) * (t < 1.1), 0, 0
    def text(s, p, t): rader(p, [rad("Nu får CIA:s"), rad("kemist beställa"), rad("det av honom", G_)], t, 222, 880, 104)
    def rita(s, p, t, sub):
        p.bg("5a24d0", ("r", 540, 1200, 200, .35, 1200, -.6)); stralar(p, 540, 1235, 10, "6e38e8", -t * .12); p.f(ruta_(-700, 1640, 2500, 900), "ffb81c", (0, 1640, .3, 0, 2000, -.7)); p.f(ell(540, 1668, 520, 40), "a8640a")
        ri = math.sin(t * 60) * 7 * (math.sin(t * PI2 / 1.0) > .2) * (t < 1.1); q = t - .9; dr = 0
        for i in range(4): u = q - i * .55; dr += (1.9 * ut(u / .28) - 1.9 * ss((u - .28) / .24)) if 0 < u < .52 else 0
        p.f(mjuk([(60, 1650), (120, 1360), (240, 1080), (330, 960), (750, 960), (840, 1080), (960, 1360), (1020, 1650), (540, 1676)], k=.8), ROD, (150, 1000, .40, 960, 1640, -.9)); [p.f(ruta_(x, 900 + ri * .3, 60, 110, 12), "a81410") for x in (330, 690)]
        with p: p.flytt(540, 880 + ri, ri * .002); p.f(mjuk([(-440, 40), (-450, -50), (-380, -100), (-240, -84), (0, -96), (240, -84), (380, -100), (450, -50), (440, 40), (330, 70), (250, 20), (0, 4), (-250, 20), (-330, 70)], k=.8), "ff5040", (0, -100, .45, 0, 70, -.9))
        p.l(mjuk([(120, 1560)] + [(60 - 60 * m + 26 * (-1) ** m, 1600 + 40 * math.sin(m)) for m in range(10)], False), "a81410", 20); p.f(cirk(540, 1235, 290), "fff1d6", ("r", 480, 1150, 60, .2, 300, -.55))
        for m in range(10): a = -.9 - m * .50; p.bild(mask(str((m + 1) % 10), 60), 540 + 214 * math.cos(a), 1235 + 214 * math.sin(a), ROD)
        with p:
            p.flytt(540, 1235, dr).flytt(-540, -1235)
            for m in range(10): a = -.9 - m * .50; x, y = 540 + 214 * math.cos(a), 1235 + 214 * math.sin(a); p.l(cirk(x, y, 46), INK, 11)
        p.l(cirk(540, 1235, 292), INK, 20); p.f(ruta_(780, 1370, 60, 22, 11), INK); p.f(cirk(540, 1235, 122), G_, ("r", 500, 1190, 20, .5, 124, -.7)); sub()
        su = .5 + .5 * math.sin(t * 3); gubbe(p, "kemist", 180, 1800, 1.12, 0, 0, 1, arm=2.5 - .1 * su, nick=.16 + .10 * su, prop=lambda q: (q.flytt(0, 0, .7), q.f(ruta_(-16, -60, 32, 120, 14), "ff5040"), q.f(ruta_(-26, -76, 40, 34, 12), "ff5040"), q.f(ruta_(-26, 42, 40, 34, 12), "ff5040"))); [p.f(ell(262, 1424 + (t * 150 + 60 * m) % 170, 8, 13), "9adcff", None, .9) for m in range(2)]
class V12(Varld):
    """jorden under hatten, sedan flyger hatten"""
    slag = T_(15, 16); halfarg = "ff4a36"; dyk = 1.1
    def hal(s, t): return 540, 1190, 84
    G1, G2 = T_(4.6, 4) * SLAG, T_(9.2, 9) * SLAG
    def text(s, p, t):
        a, b = s.G1 + s.forr, s.G2 + s.forr
        if t < a: rader(p, [rad("CIA ville ha"), rad("svampen för"), rad("sig själva", "ff6a4a")], t, 222, 880, 104)
        elif t < b: rader(p, [rad("Den blev känd"), rad("i hela världen", G_)], t - a, 222, 880, 104)
        else:
            rader(p, [rad("Något sanningsserum"), rad("blev den aldrig", G_)], t - b, 222, 880, 104); q = ut((t - b - .7) / .4)
            if q > 0: s.logga(p, 92, 520, q)
    def logga(s, p, x, y, a):
        if not hasattr(s, "L"):
            import sys; sys.path.insert(0, HAR + "/../.."); from notes_render import logo, logo_width, FL_CREAM, CREAM as CR
            im = Image.new("RGBA", (int(logo_width(52)) + 40, 110), (0, 0, 0, 0)); logo(ImageDraw.Draw(im), im, 12, 26, 52, CR, FL_CREAM); A = np.asarray(im)[..., 3]; w = A.shape[1] + (-A.shape[1] % 4); B = np.zeros((110, w), np.uint8); B[:, :A.shape[1]] = A; s.L = (cairo.ImageSurface.create_for_data(memoryview(bytearray(B.tobytes())), cairo.FORMAT_A8, w, 110, w), w, 110)
        [p.bild(s.L, x + s.L[1] * .65 + d * .8, y + 48 + d, INK, 1.3, 0, a) for d in (2, 4)]; p.bild(s.L, x + s.L[1] * .65, y + 48, CREAM, 1.3, 0, a)
    def rita(s, p, t, sub):
        p.bg("171044", ("r", 540, 1190, 300, .30, 1200, -.6)); u = t - s.G1; w = ss(u / .5); cx, cy, R0 = 540, 1190, 330
        for i in range(90): x, y = -640 + (i * 541) % 2400, -200 + (i * 307) % 2300; p.f(cirk(x, y, 3 + i % 4), CREAM, None, .5 + .5 * math.sin(t * 4 + i * 1.7))
        if w > 0:
            for m in range(16): q = m * PI2 / 16 + t * .22; f = (ROD, G_, TEAL, ROSA, VIO, "ff7a1f", BLA, "c8f04a")[m % 8]; L_ = 2000 * ut(u / .8); p.f(poly([(cx, cy), (cx + L_ * math.cos(q - .10), cy + L_ * math.sin(q - .10)), (cx + L_ * math.cos(q + .10), cy + L_ * math.sin(q + .10))]), f, ("r", cx, cy, 300, .1, 1500, -.7))
        w > .02 and p.skymma(0, 760, .72 * w, "171044")
        for m in range(18):      # svampar runt hela jorden
            q = m * PI2 / 18 + t * .30; k = fj(u - .08 - .05 * ((m * 7) % 18), 5, 10)
            if k > .02:
                with p: p.flytt(cx + math.cos(q) * (R0 - 12), cy + math.sin(q) * (R0 - 12), q + math.pi / 2); svamp(p, 0, 0, (210 if m % 2 else 150) * k, (150 if m % 2 else 110) * min(1.1, k), (VIO, ROSA, G_, "ff6a4a", TEAL)[m % 5])
        p.f(cirk(cx, cy, R0), "2f8cff", ("r", cx - 110, cy - 130, 40, .55, R0 * 1.08, -.9))
        with p:
            p.klipp(cirk(cx, cy, R0)); g = "35c46a"
            for m, (la, br, fm_) in enumerate(((-.35, 150, ((-1, -.5), (-.2, -1), (.7, -.7), (.9, .1), (.2, .5), (.1, 1.1), (-.4, .7), (-.6, .1))), (.10, 120, ((-.7, -.9), (.5, -.8), (.8, -.1), (.3, .9), (-.2, 1.0), (-.4, .2), (-.9, -.3))), (-.45, 170, ((-1, -.3), (-.3, -.8), (.8, -.7), (1.2, 0), (.5, .5), (-.2, .3), (-.7, .4))), (.45, 90, ((-.9, -.2), (0, -.7), (.9, -.3), (.6, .6), (-.4, .6))))):
                lo = (m * 1.62 + t * .55) % PI2; z = math.cos(lo)
                if z > -.25: X = cx + math.sin(lo) * R0 * math.cos(la); Y = cy + math.sin(la) * R0; p.f(mjuk([(X + a * br * max(.12, z), Y + b * br) for a, b in fm_]), g, (cx - 200, cy - 200, .35, cx + 260, cy + 260, -.9))
        p.l(cirk(cx, cy, R0 + 2), INK, 10)
        # hatten som gömmer allt
        hq = kl(u / 1.1); hy = -1500 * inn(hq) - 330 * math.sin(math.pi * kl(u / .35)) * (u > 0) * .4; hy = hy if u > 0 else 6 * math.sin(t * PI2 / S_)
        if hq < 1: hatt(p, cx + 500 * hq * hq, 1080 + hy, 5.0, "43308c", ROD, 1.6 * hq * hq)
        p.f(cirk(cx, cy, 104), CREAM); sub(); p.l(cirk(cx, cy, 94), INK, 16)
        if t < s.G1: p.f(mjuk([(cx - 60, cy + 150), (cx, cy + 176), (cx + 60, cy + 150), (cx, cy + 162)]), INK)
