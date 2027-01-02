"""3. MICHAEL BAY: biotrailer som tar en frukost på blodigt allvar. Solnedgång, slag, tvärstopp."""
from bas import *
K = "league-gothic"; NT, TE, OR, LJ, CR = (6, 16, 24), (16, 62, 78), (255, 138, 40), (255, 226, 160), (255, 246, 226); SV = (8, 10, 14)
TT = (0, 1.1, 3.2, 5.6, 8.4, 10.2, 12.0, 13.6, 16.4, 19.4, 22.4); SLUT = 26.2; SMALL = 7.9
def skak(t, a, s=22, l=.55): u = t - a; return (0, 0) if u < 0 or u > l else (s * (1 - u / l) ** 2 * math.sin(u * 71), s * (1 - u / l) ** 2 * math.cos(u * 83))
def himmel(c, x, y, r, upp=NT, mitt=TE, ner=OR, st=1.):
    g = C.LinearGradient(0, 0, 0, 1500); g.add_color_stop_rgba(0, *f01(upp)); g.add_color_stop_rgba(.42, *f01(mitt)); g.add_color_stop_rgba(.78, *f01(ner)); g.add_color_stop_rgba(1, *f01(LJ)); c.set_source(g); c.paint()
    sken(c, x, y, r * 4.2, OR, .75 * st, .4); sken(c, x, y, r * 2, LJ, .85 * st, .5); cirkel(c, x, y, r, (255, 250, 224), st)
def stralar(c, x, y, t, a=.16):
    c.save(); c.translate(x, y); c.rotate(t * .05)
    for i in range(18): v = i * P2 / 18 + .06 * math.sin(i * 5); b = .05 + .03 * math.sin(i * 3.3); g = C.RadialGradient(0, 0, 60, 0, 0, 1700); g.add_color_stop_rgba(0, *f01(LJ, a)); g.add_color_stop_rgba(1, *f01(LJ, 0)); c.move_to(0, 0); c.arc(0, 0, 1700, v - b, v + b); c.close_path(); c.set_source(g); c.fill()
    c.restore()
def flare(c, x, y, a=1.):
    c.save(); c.translate(x, y); c.scale(1, .012); sken(c, 0, 0, 1200, (150, 220, 255), .9 * a, .6); c.restore()
    for d, r, f, al in ((.35, 46, (120, 210, 230), .16), (.62, 90, (255, 170, 90), .10), (.9, 34, (160, 230, 220), .18), (1.25, 130, (255, 150, 70), .07)): cirkel(c, x + (530 - x) * 2 * d, y + (1000 - y) * 2 * d, r, f, al * a)
def moln(c, t, y0=250, n=16, f=(20, 30, 40), a=.5, seed=2):
    R = random.Random(seed)
    for i in range(n): x = (R.uniform(-200, 1300) + t * R.uniform(10, 30)) % 1500 - 200; y = y0 + R.uniform(0, 460); b = R.uniform(160, 420); c.save(); c.translate(x, y); c.scale(1, .13); sken(c, 0, 0, b, f, a, .8); c.restore()
def figur(c, x, y, k, typ, t, fas=0., f=SV):
    """framifrån, gående mot kameran"""
    g = math.sin(t * 2.6 + fas); c.set_source_rgba(*f01(f))
    with Vid(c, x + 5 * g, y - 7 * abs(g), k):
        for sg in (-1, 1): u = max(0, sg * g); kurva(c, [(sg * 10, -250, 1), (sg * 52, -250, 1), (sg * 50, -120), (sg * 46, -20 - 34 * u), (sg * 66, 0 - 34 * u, 1), (sg * 12, 0 - 34 * u, 1), (sg * 16, -120)]); c.fill()
        v = 14 * math.sin(t * 3.1 + fas)
        if typ == "pappa":
            kurva(c, [(-30, -520, 1), (30, -520, 1), (92, -486), (100, -360), (86, -270), (150 + v, -80, 1), (64, -120), (0, -250), (-64, -120), (-130 + v, -70, 1), (-86, -270), (-100, -360), (-92, -486)]); c.fill()
            c.rectangle(-17, -560, 34, 50); c.fill(); kurva(c, [(-36, -572), (-42, -616), (0, -652), (42, -616), (36, -572), (18, -540), (-18, -540)]); c.fill(); c.save(); c.translate(0, -628); c.scale(1, .22); c.arc(0, 0, 86, 0, 7); c.restore(); c.fill(); poly(c, [(-46, -630), (46, -630), (50, -736), (-50, -736)]); c.fill()
            for sg in (-1, 1): kurva(c, [(sg * 84, -480), (sg * 130, -400), (sg * 124, -290), (sg * 108, -230), (sg * 92, -240), (sg * 92, -330)]); c.fill()
            c.set_line_width(12); c.move_to(118, -240); c.line_to(122, -190); c.stroke(); poly(c, [(74, -196), (174, -196), (164, -140), (86, -140)]); c.fill(); poly(c, [(170, -186), (262, -200), (264, -186), (170, -168)]); c.fill()      # grytan i handen
        else:
            kj = typ != "pojke"; kurva(c, [(-26, -470, 1), (26, -470, 1), (72, -440), (70, -330)] + ([(118 + v, -130, 1), (0, -116), (-118 + v, -130, 1)] if kj else [(66, -230, 1), (-66, -230, 1)]) + [(-70, -330), (-72, -440)]); c.fill(); c.rectangle(-15, -510, 30, 46); c.fill(); kurva(c, [(-40, -532), (-46, -578), (0, -616), (46, -578), (40, -532), (20, -498), (-20, -498)]); c.fill()
            if typ == "knut": cirkel(c, 0, -632, 27, f)
            elif typ == "pojke": kurva(c, [(-52, -560), (-54, -616), (0, -640), (54, -616), (52, -560), (30, -596), (-30, -596)]); c.fill(); kurva(c, [(-8, -634), (-22, -672), (16, -656), (20, -630)]); c.fill()
            else: kurva(c, [(-54, -520, 1), (-62, -590), (0, -634), (62, -590), (54, -520, 1), (40, -560), (-40, -560)]); c.fill(); kurva(c, [(44, -560), (110 + 2 * v, -540), (150 + 3 * v, -490), (90 + 2 * v, -500), (48, -520)]); c.fill()
            for sg in (-1, 1): kurva(c, [(sg * 66, -436), (sg * 102, -360), (sg * 96, -270), (sg * 80, -236), (sg * 70, -300)]); c.fill()
def slag(c, r, t, t0, st=190, y=330, lh=.98, mk=OR, forsta=False, a=1.):
    u = t - t0; z = 1. if forsta else 1 + .55 * (1 - kl(u / .13)) ** 2 + .012 * u
    n = len(r); 
    while max(bredd(q, K, st, 3) for q in r) > 900: st -= 4
    dx, dy = skak(t, t0 + .10, 9, .35) if not forsta else (0, 0)
    for i, q in enumerate(r): txt(c, q, W / 2 - 10 + dx, y + (i - (n - 1) / 2) * st * lh * z + st * .34 + dy, K, st, CR, mk, a=(1. if forsta else kl(u / .07)) * a, z=z, sp=3, max_b=2000)
def bort(c, a): a > 0 and (c.set_source_rgba(0, 0, 0, kl(a)), c.paint())
ST = {}
def skugga(c): g = C.LinearGradient(0, 0, 0, 800); g.add_color_stop_rgba(0, .01, .04, .06, .72); g.add_color_stop_rgba(.6, .01, .04, .06, .42); g.add_color_stop_rgba(1, .01, .04, .06, 0); c.set_source(g); c.rectangle(0, 0, W, 800); c.fill()
def damm(c, t, n=40, f=(255, 190, 100), seed=1, upp=60):
    R = random.Random(seed)
    for i in range(n): v = (R.random() + t * R.uniform(.03, .10)) % 1; x = R.uniform(0, W) + 60 * math.sin(t * .8 + i); y = 1700 - 1300 * v; cirkel(c, x, y, R.uniform(1.5, 5), f, .7 * math.sin(math.pi * v))
def ruta(c, t):
    if not ST: ST["a"] = F.stad((58, 54, 60), 3, 90, 190, 760, 1600); ST["b"] = F.stad((24, 28, 38), 5, 130, 250, None, 1700)
    if t < TT[2]:
        c.save(); dx, dy = skak(t, TT[1], 26); c.translate(dx, dy); himmel(c, 540, 1120, 250); moln(c, t); stralar(c, 540, 1120, t); z = .96 + .045 * t; c.save(); c.translate(540, 1560); c.scale(z, z); c.translate(-540, -1560)
        for x, y, k, ty, fa in ((170, 1500, .92, "har", 1.2), (910, 1500, .98, "knut", 2.9), (330, 1540, .86, "knut", .4), (742, 1540, .88, "pojke", 2.0), (535, 1590, 1.16, "pappa", 0.)): figur(c, x, y, k, ty, t, fa)
        kurva(c, [(-200, 1510, 1), (200, 1530), (540, 1560), (900, 1526), (1300, 1500, 1), (1300, 2400, 1), (-200, 2400, 1)]); fyll(c, SV); c.restore(); flare(c, 540, 1120, .9); damm(c, t); c.restore(); skugga(c)
        slag(c, ("EN PAPPA", "FYRA BARN"), t, 0, 200, 300, forsta=True) if t < TT[1] else slag(c, ("OCH *SVAMP*", "FRÅN PARKEN"), t, TT[1], 200, 300)
    elif t < TT[3]:
        u = t - TT[2]; himmel(c, 300 + 40 * u, 1040 - 30 * u, 190); moln(c, t, 420, 20, (30, 30, 36), .55, 5); stralar(c, 300 + 40 * u, 1040 - 30 * u, t, .14); c.set_source_surface(ST["a"], -240 - 26 * u, -40 + 10 * u); c.paint(); g = C.LinearGradient(0, 1050, 0, 1440); g.add_color_stop_rgba(0, 1, .6, .25, 0); g.add_color_stop_rgba(1, 1, .6, .25, .5); c.set_source(g); c.rectangle(0, 1050, W, 400); c.fill(); c.set_source_surface(ST["b"], -300 - 70 * u, 90 + 20 * u); c.paint(); c.rectangle(0, 1480 + 20 * u, W, 800); fyll(c, (24, 28, 38))
        R = random.Random(7)
        for i in range(17): x = 1150 - u * 260 + R.uniform(-60, 420); y = 640 + R.uniform(0, 260) + 20 * u; s = R.uniform(10, 20); v = math.sin(t * 11 + i) * .6; c.move_to(x - s, y - s * v); c.curve_to(x - s * .4, y - s * .3, x - s * .2, y, x, y); c.curve_to(x + s * .2, y, x + s * .4, y - s * .3, x + s, y - s * v); c.set_line_width(4); c.set_source_rgba(*f01(SV)); c.stroke()
        flare(c, 300 + 40 * u, 1040 - 30 * u, 1.); skugga(c); slag(c, ("LONDON", "*1799*"), t, TT[2] + .05, 250, 330)
    elif t < TT[4]:
        u = t - TT[3]; dx, dy = skak(t, SMALL, 46, .5); c.save(); c.translate(dx, dy); g = C.LinearGradient(0, 0, 0, 1700); g.add_color_stop_rgba(0, *f01((5, 12, 20))); g.add_color_stop_rgba(.6, *f01((14, 48, 62))); g.add_color_stop_rgba(1, *f01((170, 84, 36))); c.set_source(g); c.paint(); moln(c, t, 300, 22, (40, 66, 78), .40, 8); q = (u / (SMALL - TT[3]))
        px, py = 530, 1500; c.rectangle(-100, py + 2, W + 200, 800); fyll(c, SV); sken(c, px, py - 30, 420, OR, .45 + .4 * kl(q), .4); c.set_source_rgba(*f01(SV)); poly(c, [(px - 64, py - 46), (px + 64, py - 46), (px + 54, py + 6), (px - 54, py + 6)]); c.fill(); poly(c, [(px + 58, py - 40), (px + 150, py - 52), (px + 152, py - 40), (px + 58, py - 24)]); c.fill()
        if q < 1:
            def met(x0, y0, x1, y1, k, e, r):
                w = e ** 1.7; x, y = x0 + (x1 - x0) * w, y0 + (y1 - y0) * w; v = math.atan2(y1 - y0, x1 - x0); kk = k * (1 - .62 * w)
                with Vid(c, x, y, kk, r=v - math.pi / 2):
                    for b, l, f, a in ((150, 1500, OR, .34), (96, 1150, (255, 190, 90), .45), (46, 800, (255, 244, 210), .6)): g = C.LinearGradient(0, 60, 0, -l); g.add_color_stop_rgba(0, *f01(f, a)); g.add_color_stop_rgba(1, *f01(f, 0)); kurva(c, [(-b, 20), (0, 110), (b, 20), (b * .5, -l * .6), (0, -l, 1), (-b * .5, -l * .6)]); c.set_source(g); c.fill()
                with Vid(c, x, y, kk, r=r + 2.2 * e): sken(c, 0, 0, 340, (255, 200, 110), .8, .5); svamp(c, 0, 190, 380, 230, 0)
            met(1500, -700, px, py - 70, 1.55, q, -.6)
            for i, (x0, s) in enumerate(((-300, .12), (200, .22), (900, .06))): e = kl(q * 1.0 - s); e > 0 and met(x0, -500, px + (-30, 10, 30)[i], py - 60, .5, kl(e / (1 - s)), i * 2.)
        else:
            w = (t - SMALL); sken(c, px, py - 30, 300 + 2600 * w, (255, 236, 190), (1 - kl(w / .5)) * 1., .7); [(c.save(), c.translate(px, py - 20), c.scale(1, .22), c.arc(0, 0, (300 + 2400 * w) * s, 0, 7), c.restore(), c.set_line_width(26 * (1 - kl(w / .5)) + 1), c.set_source_rgba(*f01(LJ, 1 - kl(w / .5))), c.stroke()) for s in (1, .6)]
            R = random.Random(5)
            for i in range(60): v = R.uniform(math.pi * 1.05, math.pi * 1.95); s = R.uniform(500, 1900); x, y = px + math.cos(v) * s * w, py - 40 + math.sin(v) * s * w + 900 * w * w; c.move_to(x, y); c.line_to(x - math.cos(v) * 40, y - math.sin(v) * 40); c.set_line_width(R.uniform(3, 8)); c.set_source_rgba(*f01(OR, 1 - kl(w / .5))); c.stroke()
        c.restore(); skugga(c); slag(c, ("KLOCKAN ÅTTA", "ÅT DE *FRUKOST*"), t, TT[3] + .15, 190, 300)
        w = t - SMALL; w > 0 and (c.set_source_rgba(1, .97, .88, .75 * (1 - kl(w / .22))), c.paint())
    elif t < TT[7]:
        i = 4 if t < TT[5] else 5 if t < TT[6] else 6; u = t - TT[i]; dx, dy = skak(t, TT[i], 24, .4); c.save(); c.translate(dx, dy); z = 1.10 + .05 * u; c.translate(530, 1100); c.scale(z, z); c.translate(-530, -1100)
        if i == 4: himmel(c, 900, 900, 150, NT, (70, 40, 34), OR); stralar(c, 900, 900, t); c.set_source_rgba(*f01(SV)); c.save(); c.translate(390, 1500); c.scale(3.3, 3.3); byst(c, 128, 300); c.rotate(-.04 + .02 * math.sin(t * 3)); huvud_hatt(c, SV); kurva(c, [(17, -95, 1), (27, -106), (40, -105), (47, -94, 1), (36, -87), (25, -87)]); fyll(c, (236, 244, 246)); sken(c, 32, -96, 60, (190, 236, 255), .55); c.restore(); flare(c, 530, 1096, .9)
        elif i == 5:
            himmel(c, 200, 900, 150, NT, TE, (70, 150, 160)); stralar(c, 200, 900, t, .12); st = abs(math.sin(t * 15)); c.set_source_rgba(*f01(SV))
            with Vid(c, 640, 1500 - 46 * st, -4.2, 4.2): byst(c, 96, 300); c.rotate(-.34 - .12 * st); skrattmun(c, .6 + .4 * st, (206, 70, 50)); c.set_source_rgba(*f01(SV)); huvud_pojke(c, .6 + .4 * st); c.move_to(14, -104); c.curve_to(20, -114, 32, -114, 38, -104); c.set_line_width(4.5); c.set_line_cap(1); c.set_source_rgba(*f01(CR)); c.stroke()
        else:
            himmel(c, 540, 1000, 200, NT, (90, 34, 24), (255, 110, 40)); R = random.Random(3); c.set_source_rgba(*f01(CR, .30)); [(c.move_to(530 + math.cos(v) * 430, 1060 + math.sin(v) * 430), c.line_to(530 + math.cos(v - .012) * 1700, 1060 + math.sin(v - .012) * 1700), c.line_to(530 + math.cos(v + .012) * 1700, 1060 + math.sin(v + .012) * 1700), c.fill()) for v in [R.uniform(0, P2) for _ in range(38)]]
            c.set_source_rgba(*f01(SV)); 
            with Vid(c, 700, 1400, -3.0, 3.0): byst(c, 100, 300); huvud_flicka(c)
            p = studs(u / .25); k = .6 + 3.0 * p; x, y = 560 - 130 * p, 1330 - 100 * p; c.set_line_width(64 * k * .9); c.set_line_cap(1); c.move_to(900, 1760); c.line_to(x + 20, y + 40); c.stroke()
            with Vid(c, x, y, k): [(kurva(c, [(-62 + 31 * j, 6), (-64 + 31 * j, -34 - 5 * (j in (1, 2))), (-48 + 31 * j, -50 - 6 * (j in (1, 2))), (-33 + 31 * j, -34 - 5 * (j in (1, 2))), (-33 + 31 * j, 6), (-48 + 31 * j, 18)]), c.set_source_rgba(*f01(SV)), c.fill_preserve(), c.set_line_width(3.4), c.set_source_rgba(*f01(OR, .95)), c.stroke()) for j in range(4)]; kurva(c, [(-66, 10), (-40, 2), (10, 6), (34, 18), (30, 34), (4, 38), (-30, 40), (-58, 52), (-74, 34)]); c.set_source_rgba(*f01(SV)); c.fill_preserve(); c.set_line_width(3.4); c.set_source_rgba(*f01(OR, .95)); c.stroke()
        c.restore(); skugga(c); slag(c, (("PAPPAN TAPPADE", "*SYNEN*"), ("SONEN KUNDE INTE", "SLUTA *SKRATTA*"), ("DOTTERN", "*SLOGS*"))[i - 4], t, TT[i], 210, 320)
    elif t < TT[8]:
        u = t - TT[7]; tackt(c, (0, 0, 0)); a = mj((u - .35) / .4); sken(c, 530, 1060, 420, (255, 214, 150), .34 * a, .5); c.set_source_rgba(*f01((214, 190, 150), a)); c.rectangle(330, 1120, 400, 6); c.fill(); poly(c, [(484, 1084), (576, 1084), (568, 1120), (492, 1120)]); c.fill(); poly(c, [(570, 1090), (640, 1080), (642, 1090), (570, 1100)]); c.fill()
        r = .25 * math.exp(-max(0, u - .8) * 3) * math.sin(max(0, u - .8) * 24); 
        with Vid(c, 430, 1118, 1, r=r + math.pi / 2): c.rectangle(-4, -60, 7, 60); c.save(); c.translate(0, -68); c.scale(.65, 1); c.arc(0, 0, 16, 0, 7); c.restore(); c.set_source_rgba(*f01((214, 190, 150), a)); c.fill()
        txt(c, "Alla fem blev friska", W / 2 - 10, 900, "fraunces", 84, CR, a=mj((u - .9) / .3))
    elif t < TT[10]:
        u = t - TT[8]; v = u / (TT[10] - TT[8]); dx, dy = skak(t, TT[8], 20); c.save(); c.translate(dx, dy); sy = 1330 - 330 * mj(v); himmel(c, 560, sy, 210 + 70 * v, (8, 30, 46), (40, 96, 110), (255, 160, 70)); moln(c, t, 380, 18, (255, 190, 130), .22, 4); stralar(c, 560, sy, t, .12 + .10 * v); z = 1.06 - .04 * v; c.translate(540, 1500); c.scale(z, z); c.translate(-540, -1500)
        kurva(c, [(-200, 1600, 1), (200, 1520), (560, 1440), (900, 1530), (1300, 1620, 1), (1300, 2500, 1), (-200, 2500, 1)]); fyll(c, SV); c.set_source_rgba(*f01(SV)); w = 8 * math.sin(t * 2.4)
        with Vid(c, 520, 1452, 1.12):
            kurva(c, [(-46, 20, 1), (-52, -120), (-84, -300), (-78, -420), (-34, -462, 1), (34, -462, 1), (70, -420), (74, -300), (96, -40 + w), (60, 20, 1)]); c.fill(); c.rectangle(-16, -510, 32, 54); c.fill(); kurva(c, [(-40, -536), (-46, -584), (0, -622), (46, -584), (40, -536), (20, -500), (-20, -500)]); c.fill(); kurva(c, [(-48, -566), (-52, -604), (-30, -636), (0, -644), (30, -636), (52, -604), (48, -566), (26, -590), (0, -596), (-26, -590)]); fyll(c, (196, 62, 40)); kurva(c, [(-44, -580), (-120, -570 + w), (-210, -600 - 2 * w), (-262, -560 + 2 * w), (-190, -540 - w), (-120, -528 + w), (-44, -548)]); fyll(c, (196, 62, 40)); c.set_source_rgba(*f01(SV)); kurva(c, [(66, -430), (104, -330), (98, -230), (80, -200), (66, -300)]); c.fill(); kurva(c, [(-70, -430), (-106, -330), (-100, -230), (-82, -200), (-70, -300)]); c.fill()
        c.restore(); flare(c, 560, sy, .8); damm(c, t, 50, (255, 226, 170), 4); skugga(c); slag(c, ("2016 FICK 51 CANCERSJUKA", "*ÄMNET I SVAMPEN*"), t, TT[8] + .05, 190, 310) if t < TT[9] else slag(c, ("DE BLEV *MINDRE RÄDDA*", "FÖR ATT DÖ"), t, TT[9], 190, 310)
    else:
        u = t - TT[10]; tackt(c, (4, 9, 13)); dx, dy = skak(t, TT[10], 26); c.save(); c.translate(dx, dy); sken(c, 530, 960, 900, OR, .55, .35); stralar(c, 530, 960, t, .10); svamp(c, 530, 1330 - 6 * u, 560, 330, .01 * math.sin(t)); sken(c, 530, 960, 520, LJ, .20); z = 1 + .55 * (1 - kl(u / .13)) ** 2 + .012 * u; st = 300
        while bredd("PSILOCYBIN", K, st, 6) > 900: st -= 4
        txt(c, "PSILOCYBIN", 530 + 6, 540 + 8, K, st, (120, 54, 16), z=z, sp=6, max_b=2000); txt(c, "PSILOCYBIN", 530, 540, K, st, CR, z=z, sp=6, max_b=2000); flare(c, 300 + 200 * u, 1010, .5); c.restore(); damm(c, t, 50)
        txt(c, "ÄMNET I MAGISK SVAMP", 530, 650, K, 92, (255, 206, 140), a=mj((u - .8) / .3), sp=3, max_b=900); loggan(c, 530, 1420, 62, False, mj((u - 1.4) / .4))
    for a in (TT[4], TT[7]): abs(t - a) < .05 and None
# ---------------------------------------------------------------- ljudet: trailer. Blås, pukor, kör och ett tvärstopp
def ljud(m):
    N = []
    def brum(a, rot, l=2.0, v=118): [N.append((a, l, n, v - 10 * (i > 2), ins)) for i, (n, ins) in enumerate(((rot, 58), (rot, 57), (rot + 12, 57), (rot + 7, 57), (rot + 12, 60), (rot - 12, 43), (rot, 43)))]; N.append((a, 2.5, rot + 24, 76, 52)); N.append((a, 2.5, rot + 31, 70, 52)); N.append((a, 1.5, rot, 120, 47)); m.lagg(small(2.4, 40, 1.8), a, 1.0, rum=.35)
    brum(.0, 38, 1.0, 104); brum(TT[1], 38, 1.9); brum(TT[2] + .05, 34, 2.2); brum(TT[3] + .15, 36, 2.1, 104)
    a, dt = TT[2] + .4, .30
    while a < SMALL - .15: u = kl((a - TT[2]) / (SMALL - TT[2])); [N.append((a + i * dt / 2, dt * .42, n, 52 + 50 * u, 48)) for i, n in enumerate((50, 57))]; N.append((a, .2, 41 if int(a * 3) % 2 else 38, 60 + 50 * u, 116)); a += dt      # stråkar som jagar
    m.lagg(svep(1.9), SMALL - 1.85, .8); x = X(1.6); m.lagg(np.sin(P2 * (1500 * x - 400 * x * x)) * .25 * np.clip(x / 1.2, 0, 1) ** 2, SMALL - 1.6, .45, .3); m.lagg(small(3.0, 34, 2.6), SMALL, 1.5, rum=.5)
    for i, (b, r) in enumerate(((TT[4], 38), (TT[5], 41), (TT[6], 34))):
        brum(b, r, 1.2, 122)
        for k in range(5): N.append((b + .6 + k * .2, .2, 38 + (k % 3) * 3, 92 + 5 * k, 116)); N.append((b + .6 + k * .2, .1, 50 - (k % 2) * 3, 104, "t48"))
    N.append((TT[7] - .06, .12, 38, 127, 47)); m.lagg(small(.5, 44, 2), TT[7] - .1, .6)
    m.lagg(klirr(2700, 1.6, 4.5), TT[7] + .8, .50, -.1, .5); m.lagg(klirr(2900, .9, 8), TT[7] + 1.02, .18, -.1, .5); [m.lagg(tick(i), TT[7] + 1.5 + .5 * i, .14) for i in range(2)]
    brum(TT[8] + .05, 38, 1.6, 100)
    for a, l, ns in ((TT[8] + .05, 1.55, (38, 50, 57, 62, 65)), (TT[8] + 1.6, 1.4, (34, 50, 58, 62, 65)), (TT[9], 1.5, (41, 53, 60, 65, 69)), (TT[9] + 1.5, 1.45, (36, 52, 60, 64, 67, 72)), (TT[10], 3.6, (38, 50, 57, 62, 66, 69, 74))):
        for n in ns: N += [(a, l, n, 78, 48), (a, l, n + (12 if n < 60 else 0), 66, 52)]; n < 66 and N.append((a, l, n, 82, 60))
    for i in range(int((TT[10] - TT[9]) / .25)): N.append((TT[9] + i * .25, .2, 50 if i % 2 else 45, 64 + 4 * i, 47))
    m.lagg(svep(1.4), TT[10] - 1.4, .5); brum(TT[10], 38, 3.0, 110); N.append((TT[10], 3, 49, 110, "t48"))
    x = orkester(N, m.l, .5); x /= np.abs(x).max(); x[int((TT[7] + .12) * SR):int((TT[8] - .02) * SR)] *= np.exp(-np.arange(int((TT[8] - .02) * SR) - int((TT[7] + .12) * SR)) / SR * 9)[:, None]; m.lagg(x, 0, 1., rum=.30)
if __name__ == "__main__": kor("bay")
