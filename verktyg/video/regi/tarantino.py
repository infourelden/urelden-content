"""1. TARANTINO: mitt i kaoset, sen tillbaka. Hårda klipp, kapitelskyltar, samma bildruta 1799 och 2016."""
from bas import *
TAKT = 60 / 144 * 4; T = lambda b: b * TAKT; SLUT = T(18.75)
ROD, GUL, SV, CR = (198, 28, 34), (255, 199, 12), (16, 13, 14), (250, 238, 208)
A = "alfa-slab-one"
def oga(c, x, y, s, pupill=1., stangt=0., vinkel=0.):
    with Vid(c, x, y, s, r=vinkel):
        if stangt > .5: c.move_to(-13, 2); c.curve_to(-6, -9, 6, -9, 13, 2); c.set_line_width(4.5); c.set_line_cap(1); c.set_source_rgb(*f01(CR)[:3]); c.stroke(); return
        kurva(c, [(-14, 1, 1), (-4, -9), (8, -8), (14, 2, 1), (4, 8), (-6, 7)]); fyll(c, CR)
        if pupill > .02: cirkel(c, 5, -.5, 5.6 * pupill, SV)
def pappa_halv(c, t, t0, x=430, y=800, k=1.80):
    sk = math.sin(t * 34) * 3 + math.sin(t * 21) * 2; fa = .10 + .05 * math.sin((t - t0) * 1.6)
    c.set_source_rgba(*f01(SV))
    with Vid(c, x + sk, y, k):
        byst(c, 128, 400)
        with Vid(c, 0, 0, 1, r=fa): huvud_hatt(c, SV); oga(c, 31, -96, 1.0, 0.)
    for i in range(3):      # svetten rinner
        u = ((t - t0) * .8 + i * .37) % 1; px, py = x + (104 + 24 * i) * (1 if i else .8), y - 262 + 44 * i + 210 * u * u; c.set_source_rgba(*f01(CR, 1 - u ** 3)); c.move_to(px, py - 24); c.curve_to(px + 15, py + 2, px + 11, py + 15, px, py + 15); c.curve_to(px - 11, py + 15, px - 15, py + 2, px, py - 24); c.fill()
def son_halv(c, t, x=590, y=1610, k=2.4):
    st = abs(math.sin(t * 14.5)) * (.6 + .4 * abs(math.sin(t * 2.1))); c.set_source_rgba(*f01(SV))
    with Vid(c, x, y - 26 * st, -k, k):
        byst(c, 96, 400)
        with Vid(c, 0, 0, 1, r=-.34 - .10 * st): skrattmun(c, .55 + .45 * st, ROD); c.set_source_rgba(*f01(SV)); huvud_pojke(c, .55 + .45 * st); oga(c, 28, -104, .95, 0, 1)
def huvud_sjal(c):
    """profil med sjal, patienten"""
    huvud_flicka(c, False); kurva(c, [(42, -92, 1), (46, -116), (30, -146), (-4, -156), (-44, -142), (-60, -108), (-54, -72), (-42, -52), (-28, -60, 1), (-14, -84), (12, -98)]); c.fill(); kurva(c, [(-46, -66, 1), (-66, -46), (-74, -10), (-60, 14), (-50, -8), (-38, -44, 1)]); c.fill(); kurva(c, [(-48, -72, 1), (-82, -66), (-98, -36), (-84, -30), (-60, -50)]); c.fill()
def patient_halv(c, t, x=440, y=1580, k=2.5):
    c.set_source_rgba(*f01(SV)); an_ = math.sin(t * 1.3)
    with Vid(c, x, y + 5 * an_, k):
        byst(c, 104, 400, False)
        with Vid(c, 0, 0, 1, r=-.10 + .015 * an_): huvud_sjal(c); oga(c, 27, -78, .9, 0, 1)
def delad(c, t, t0, rita_ner, r1, r2, st=84, mk=CR, lo=0.):
    c.rectangle(0, 0, W, 860); fyll(c, ROD); c.save(); c.rectangle(0, 0, W, 846); c.clip(); g = 1 + .016 * (t - t0); c.translate(430, 846); c.scale(g, g); c.translate(-430, -846); pappa_halv(c, t, t0); c.restore()
    c.rectangle(0, 860, W, 1060); fyll(c, GUL); c.save(); c.rectangle(0, 874, W, 1060); c.clip(); c.translate(540, 1500); c.scale(g, g); c.translate(-540, -1500); rita_ner(c, t); c.restore()
    c.rectangle(0, 846 - 34 * lo, W, 28 + 68 * lo); fyll(c, SV); lo > .5 and loggan(c, W / 2 - 10, 826, 62, False, lo)
    block(c, r1, 190, st, 1.12, namn=A, farg=CR, mark=GUL); block(c, r2, 1000, st, 1.12, namn=A, farg=SV, mark=ROD)
def skylt(c, t, t0, r, bg=SV, f=GUL, st=150):
    tackt(c, bg); q = studs((t - t0) / .22); n = len(r); [txt(c, s, W / 2 - 10, 900 + (i - (n - 1) / 2) * st * 1.14, A, st, f, z=.86 + .14 * q, max_b=900) for i, s in enumerate(r)]
    h = st * 1.14 * n / 2 + 60; y = 900 - st * .36; c.rectangle(90, y - h, 880, 10); fyll(c, f); c.rectangle(90, y + h, 880, 10); fyll(c, f)
# ---------------------------------------------------------------- blicken upp ur grytan
CX, CY, RR = 530, 1010, 470; HUD = (246, 214, 166)
def ansikte(c, typ, dx=0., dy=0., vit=False, blink=0., mun=0):
    """rakt framifrån, hjässan uppåt. Bara form, ögon och hår"""
    c.set_source_rgba(*f01(SV)); kurva(c, [(-40, 90), (40, 90), (60, 150, 1), (210, 200), (250, 420, 1), (-250, 420, 1), (-210, 200), (-60, 150, 1)]); c.fill()
    hud = HUD; c.save(); c.scale(.80, 1); c.arc(0, 0, 112, 0, 7); c.restore(); fyll(c, hud); [cirkel(c, sg * 88, 12, 15, hud) for sg in (-1, 1)]
    c.set_source_rgba(*f01(SV))
    if typ == "pappa": kurva(c, [(-96, 10, 1), (-112, -60), (-74, -130), (0, -146), (74, -130), (112, -60), (96, 10, 1), (80, -40), (44, -82), (0, -90), (-44, -82), (-80, -40)]); fyll(c, SV); [cirkel(c, sg * 102, yy, 20, SV) for sg in (-1, 1) for yy in (-22, 14)]
    elif typ == "pojke": kurva(c, [(-94, 0, 1), (-112, -60), (-76, -126), (0, -140), (76, -126), (112, -60), (94, 0, 1), (84, -44), (44, -34), (20, -58), (-10, -34), (-44, -56), (-84, -30)]); c.fill(); kurva(c, [(-10, -132), (-26, -168), (8, -158), (22, -130)]); c.fill()
    elif typ == "sjal": kurva(c, [(-98, 30, 1), (-116, -50), (-84, -124), (0, -146), (84, -124), (116, -50), (98, 30, 1), (80, -30), (40, -66), (0, -74), (-40, -66), (-80, -30)]); fyll(c, ROD); [(c.move_to(-90 + 20 * i, -60 - 10 * i), c.curve_to(-30, -130 + 10 * i, 40, -130 + 12 * i, 96, -50 + 8 * i), c.set_line_width(4), c.set_source_rgba(*f01((150, 18, 26))), c.stroke()) for i in range(3)]; kurva(c, [(92, 0), (140, 20), (150, 80), (120, 70), (96, 40)]); fyll(c, ROD)
    else: kurva(c, [(-90, 90, 1), (-118, 20), (-112, -66), (-70, -126), (0, -138), (70, -126), (112, -66), (118, 20), (90, 90, 1), (88, -6), (60, -62), (0, -84), (-60, -62), (-88, -6)]); c.fill(); typ == "flicka2" and [(cirkel(c, sg * 104, -104, 34, SV)) for sg in (-1, 1)]
    for sg in (-1, 1):
        if blink > .5: c.move_to(sg * 36 - 20, 0); c.curve_to(sg * 36 - 8, 10, sg * 36 + 8, 10, sg * 36 + 20, 0); c.set_line_width(6); c.set_line_cap(1); c.set_source_rgb(*f01(SV)[:3]); c.stroke(); continue
        cirkel(c, sg * 36 + dx * 7, 2 + dy * 6, 11, SV); c.move_to(sg * 36 - 20, -30); c.curve_to(sg * 36 - 8, -38, sg * 36 + 8, -38, sg * 36 + 20, -30); c.set_line_width(7); c.set_line_cap(1); c.set_source_rgba(*f01(SV)); c.stroke()
    c.set_line_width(7); c.set_line_cap(1); c.set_source_rgba(*f01(SV)); c.move_to(-22, 58 - 4 * mun); c.curve_to(-8, 62 + 14 * mun, 8, 62 + 14 * mun, 22, 58 - 4 * mun); c.stroke()
FAM = (("pappa", 90, 372, 1.34), ("flicka", 158, 356, 1.12), ("flicka2", 22, 356, 1.10), ("pojke", 234, 350, 1.06), ("flicka", 306, 350, 1.14))
def gryta_inne(c, r=RR, kant=(44, 33, 31)):
    for i, (b, f) in enumerate(((190, (26, 20, 20)), (150, (34, 26, 25)), (96, (50, 36, 32)), (40, (88, 58, 42)), (18, (150, 98, 54)))): c.arc(CX, CY, r + b, 0, 7); fyll(c, f)
def uppat(c, t, t0, fam, tak, mork=0.):
    tackt(c, (20, 15, 16)); gryta_inne(c); c.save(); c.arc(CX, CY, RR, 0, 7); c.clip(); c.set_source_rgb(*f01(tak)[:3]); c.paint(); sken(c, CX, CY, 420, (255, 240, 190), .75, .6)
    z = 1 + .035 * (t - t0); c.translate(CX, CY); c.scale(z, z); c.translate(-CX, -CY)
    for i, (typ, v, r, k) in enumerate(fam):
        v_ = math.radians(v) ; x, y = CX + math.cos(v_) * r, CY + math.sin(v_) * r; lugn = typ == "sjal" and t > T(14.25) + .5; bl = 1. if lugn or (t * .7 + i * .37) % 1 < .07 else 0.
        with Vid(c, x, y, k, r=v_ - math.pi / 2 + .03 * math.sin(t * 2 + i * 2)): ansikte(c, typ, .3 * math.sin(t * 1.3 + i), -.9, blink=bl, mun=mj((t - T(14.25) - .3) / .6) if typ == "sjal" else 0)
    c.restore()
def sked(c, x, y, k, r):
    with Vid(c, x, y, k, r=r): c.set_source_rgba(*f01((230, 214, 176))); c.save(); c.scale(.72, 1); c.arc(0, 0, 90, 0, 7); c.restore(); c.fill(); kurva(c, [(-14, -80, 1), (14, -80, 1), (20, -560, 1), (-20, -560, 1)]); c.fill(); c.save(); c.scale(.72, 1); c.arc(0, 6, 72, 0, 7); c.restore(); fyll(c, (176, 150, 108))
def kapsel(c, x, y, k, r):
    with Vid(c, x, y, k, r=r):
        for a, b, f in ((-1, 0, GUL), (0, 1, CR)):
            c.save(); c.rectangle(-60, -130 if a < 0 else 0, 120, 130); c.clip(); c.new_path(); c.arc(0, -70, 50, math.pi, 0); c.arc(0, 70, 50, 0, math.pi); c.close_path(); fyll(c, f); c.restore()
        c.set_line_width(6); c.set_source_rgba(*f01(SV)); c.move_to(-50, 0); c.line_to(50, 0); c.stroke(); c.rectangle(-32, -88, 12, 150); fyll(c, VIT, .55)
def doktor(c, t, t0):
    tackt(c, GUL); u = t - t0
    with Vid(c, 530, 1090, 1 + .02 * u, r=-.06):
        c.rectangle(-360, -400, 740, 1100); fyll(c, SV, .22); c.rectangle(-380, -420, 740, 1100); fyll(c, CR)
        sk = lut(u, .1, 1.5); ord_ = (("Om en", -290, 92), ("*giftig*", -165, 150), ("svamp", -60, 92), ("London 1799", 40, 62)); n = 0
        for i, (s, y, st) in enumerate(ord_):
            q = kl(sk * 4 - i); b = bredd(s, "im-fell-english", st); c.save(); c.rectangle(-b / 2 - 20, y - 110, (b + 40) * q, 160); c.clip(); txt(c, s, -10, y, "im-fell-english", st, SV, ROD); c.restore()
            if 0 < q < 1 or (i == 3 and q >= 1): px, py = -b / 2 + b * q, y - 6 + 8 * math.sin(t * 40) * (q < 1)
        for k in range(8): q = .35 + .6 * random.Random(k).random(); c.rectangle(-290, 120 + k * 52, 560 * (q if k in (3, 7) else .95), 7); fyll(c, (150, 132, 110), .55)
        if sk <= 0: px, py = -100, -300
        bort = mj((u - 1.9) / .6); px, py = px + 700 * bort, py + 500 * bort
        with Vid(c, px, py, .74, r=.16):      # fjäderpennan och handen
            c.set_source_rgba(*f01(SV)); FJ = [(70, -120, 1), (40, -230), (80, -400), (190, -560), (330, -640, 1), (350, -520), (320, -420, 1), (290, -410, 1), (300, -360), (250, -280, 1), (222, -276, 1), (226, -230), (160, -150)]; kurva(c, FJ); fyll(c, VIT); kurva(c, FJ); c.set_line_width(7); c.set_line_join(1); c.set_source_rgba(*f01(SV)); c.stroke(); c.move_to(0, 0); c.curve_to(60, -120, 150, -400, 330, -640); c.set_line_width(9); c.stroke(); [(c.move_to(96 + 34 * i, -210 - 74 * i), c.line_to(60 + 40 * i, -290 - 70 * i), c.move_to(96 + 34 * i, -210 - 74 * i), c.line_to(176 + 32 * i, -250 - 66 * i), c.set_line_width(4), c.stroke()) for i in range(5)]
            kurva(c, [(22, -50), (64, -74), (120, -40), (170, 20), (260, 110), (420, 330, 1), (270, 420, 1), (150, 210), (70, 120), (40, 60), (30, 10)]); fyll(c, SV); kurva(c, [(250, 120, 1), (330, 70, 1), (520, 330, 1), (330, 460, 1)]); fyll(c, CR); kurva(c, [(300, 200, 1), (430, 130, 1), (1750, 2060, 1), (1450, 2160, 1)]); fyll(c, ROD)
    if u < T(1.5): block(c, ("Doktorn skriver att", "svampen är *giftig*"), 250, 86, 1.14, namn=A, farg=SV, mark=ROD)
    else: block(c, ("Men alla fem", "*blir friska*"), 250, 96, 1.14, namn=A, farg=SV, mark=ROD)
def ruta(c, t):
    if t < T(2): delad(c, t, 0, son_halv, ("Pappan tror", "att han ska dö"), ("Sonen kan inte", "sluta skratta"))
    elif t < T(3): skylt(c, t, T(2), ("EN", "TIMME", "TIDIGARE"))
    elif t < T(5.25):
        uppat(c, t, T(3), FAM, (240, 178, 74)); u = t - T(3)
        for i, (x, y, k, r) in enumerate(((130, 1600, 2.5, -.30), (300, 1740, 2.9, -.05), (900, 1690, 2.7, .25))): svamp(c, x, y + 8 * math.sin(t * 2 + i), 150 * k * .6, 70 * k * .6, r)
        q = mj((u - 1.2) / .8) * (1 - mj((u - 2.7) / .7)); sked(c, 1500 - 880 * q, 1060 + 30 * math.sin(u * 3), 1.15, math.pi / 2 - .12)
        block(c, ("London 1799",) if u < T(.85) else ("De äter svamp", "från parken"), 250, 92, 1.12, namn=A, farg=GUL)
    elif t < T(7.25):
        u = t - T(5.25); tackt(c, (0, 0, 0)); r = RR * (1 - mj(u / .9)) 
        if r > 2: c.save(); c.arc(CX, CY, r + 150 * (1 - mj(u / .9)), 0, 7); c.clip(); uppat(c, t, T(3), FAM, (240, 178, 74)); c.restore()
        k = 1.9; a = mj((u - .7) / .3); bl = 1 if 1.75 < u < 1.87 or 2.6 < u < 2.7 else 0      # bara ögonen kvar
        for sg in (-1, 1):
            c.save(); c.translate(CX + sg * 36 * k * 1.5, CY); c.scale(1, .82 if not bl else .05); c.arc(0, 0, 23 * k * 1.5, 0, 7); c.restore(); fyll(c, CR, a)
            pu = 1 - mj((u - 1.2) / .5); cirkel(c, CX + sg * 36 * k * 1.5 + 14 * math.sin(u * 9), CY, 20 * k * pu, SV, a if pu > .02 and not bl else 0)
        block(c, ("En timme senare", "tappar pappan *synen*"), 250, 84, 1.14, namn=A, farg=CR, mark=GUL, a=mj((u - .35) / .2))
    elif t < T(10.25): doktor(c, t, T(7.25))
    elif t < T(11.25): skylt(c, t, T(10.25), ("217", "ÅR", "SENARE"), ROD, CR, 190)
    elif t < T(15.75):
        uppat(c, t, T(11.25) if t < T(12.75) else T(12.75), (("sjal", 90, 250, 1.75),), (250, 232, 190)); u = t - T(11.25)
        if u < T(1.5): kapsel(c, 560 + 30 * math.sin(u * 2), 560 + 560 * (u / T(1.5)) ** 1.3, 1.1 + 1.0 * u / T(1.5), .5 + 1.1 * u); r = ("*51 cancersjuka*", "fick samma ämne")
        elif u < T(3): r = ("*Psilocybin*, det som", "finns i magisk svamp")
        else: r = ("De blev *mindre*", "*rädda* för att dö")
        block(c, r, 250, 88, 1.14, namn=A, farg=CR, mark=GUL)
    else:
        t0 = T(15.75); delad(c, t, t0, patient_halv, ("Pappan visste inte", "vad han åt"), ("De *förbereddes*", "i nästan 8 timmar") if t > t0 + T(1) else (" ", " "), 84, lo=mj((t - t0 - T(1.4)) / .3))
# ---------------------------------------------------------------- ljudet: surfgitarr, bas och trummor
def gitarr(f0, l, v, trem=0., seed=0):
    x = strang(f0, l + .4, .8, seed, .9975); t = X(l + .4)[:len(x)]; x *= np.clip((l + .35 - t) / .12, 0, 1); x = x * (1 - trem * .5 * (1 + np.sin(P2 * 7.2 * t))); return np.tanh(x * 2.4) * v
def ljud(m):
    s8 = TAKT / 8; hz = lambda n: 440 * 2 ** ((n - 69) / 12); N = []; g = np.zeros(m.n + SR); R = random.Random(4)
    riff = {0: [(0, 40, 1.5), (1.5, 40, .5), (2, 43, 1), (3, 45, 1), (4, 46, 1.5), (5.5, 45, .5), (6, 43, 2)], 1: [(0, 40, 1.5), (1.5, 40, .5), (2, 38, 1), (3, 40, 1), (4, 35, 3.6)], 2: [(0, 45, 1.5), (1.5, 45, .5), (2, 48, 1), (3, 50, 1), (4, 51, 1.5), (5.5, 50, .5), (6, 48, 2)], 3: [(0, 47, 1.5), (1.5, 47, .5), (2, 46, 1), (3, 45, 1), (4, 43, 1), (5, 42, 1), (6, 40, 2)]}
    def takt(b, r, full=1., git=1.):
        t0 = T(b); rot = {0: 28, 1: 28, 2: 33, 3: 35}[r]
        for a, n, l in riff[r]:
            if git: x = gitarr(hz(n + 12), l * s8, .5 * git, 0, R.randrange(99)); i = int((t0 + a * s8 + .004 * R.gauss(0, 1)) * SR); i = max(i, 0); g[i:i + len(x)] += x[:len(g) - i]
        for k in range(8): N.append((t0 + k * s8, s8 * .85, rot + 12 - (5 if k in (3, 7) else 0), 96 if k % 2 == 0 else 78, 33))
        if full:
            for k in (0, 3, 4): N.append((t0 + k * s8, .1, 36, 112 * full, "t0"))
            for k in (2, 6): N.append((t0 + k * s8, .1, 38, 118 * full, "t0"))
            N.append((t0 + 3 * s8, .1, 38, 84 * full, "t0"))
            for k in range(8): N.append((t0 + k * s8, .1, 42 if k != 7 else 46, (80 if k % 2 == 0 else 56) * full, "t0"))
    takt(0, 0); takt(1, 1)
    for b, r in ((3, 0), (4, 1)): takt(b, r, .85)
    N.append((T(3), 2, 49, 92, "t0"))
    for k in range(8): N.append((T(5.25) + k * TAKT / 4, .5, 28, 92 - 4 * k, 33))      # mörkret: bara en baston och hjärtat
    for k in range(4): m.lagg(hjarta(), T(5.25) + .6 + k * .72, .95)
    for b, r in ((7.25, 2), (8.25, 3)): takt(b, r, .8, .8)
    takt(9.25, 1, .9)
    for b in (7.25, 15.75): N.append((T(b), 2, 49, 100, "t0"))
    for i, (b, n) in enumerate(((11.25, (52, 59, 64, 67)), (12.75, (48, 55, 64, 67)), (14.25, (43, 55, 62, 67, 71)))):      # 2016: samma gitarr, mjuka ackord med darr
        for j, q in enumerate(n): x = gitarr(hz(q), T(1.45), .30, .55, i * 9 + j); k = int((T(b) + .035 * j) * SR); g[k:k + len(x)] += x
        for k in range(6): N.append((T(b) + k * TAKT / 4, .4, n[0] - 12, 82, 33)); N.append((T(b) + k * TAKT / 4, .1, 51, 52, "t0"))
    for b, r in ((15.75, 0), (16.75, 3)): takt(b, r)
    N += [(T(17.75), 2.2, 28, 110, 33), (T(17.75), 2, 36, 120, "t0"), (T(17.75), 2, 49, 112, "t0")]; x = sum(gitarr(hz(q), 1.9, .3, .3, q) for q in (40, 47, 52, 55, 59, 64)); k = int(T(17.75) * SR); g[k:k + len(x)] += x
    b = orkester(N, m.l); b /= np.abs(b).max(); m.lagg(b, 0, .78, rum=.05); g = g[:m.n]; g = filt(filt(g, 140, "high"), 4600); g /= np.abs(g).max(); m.lagg(g, 0, .62, -.12, .45)
    for b in (2, 10.25): m.lagg(small(1.8), T(b), .95, rum=.3)
    x = X(.42); skr = filt(brus(.42), [500, 5200], "band") * np.abs(np.sin(P2 * (9 * x + 26 * x * x))) ** .6 * np.clip((.42 - x) / .05, 0, 1); m.lagg(skr, T(2) - .30, .55)      # nålen dras över skivan
    m.lagg(klirr(2300, .5, 14), T(3) + 2.1, .30, .2); m.lagg(klirr(2750, .4, 16), T(3) + 2.5, .22, .2)
    for k in range(9): m.lagg(papper(.13), T(7.25) + .15 + k * .155, .16, .15)
    m.lagg(svep(.7), T(12.75) - .6, .30)
if __name__ == "__main__": kor("tarantino")
