"""5. SVAMPEN BERÄTTAR: kameran står stilla vid marken i 217 år. Skorna byts, svampen är densamma. Bilderna växer fram i trådarna under jorden."""
from bas import *
K = "fraunces"; GY = 1000; MX = 530; JORD = (24, 17, 24); CR = (250, 240, 216); GL = (255, 206, 104)
TT = (0, 3.4, 6.6, 9.6, 12.0, 14.1, 17.3, 20.1, 22.9, 25.7, 28.2); SLUT = 31.2
# ---------------------------------------------------------------- trådarna
def kontur(rita, b=420, h=420, ox=210, oy=250, k=1.):
    s = C.ImageSurface(C.FORMAT_ARGB32, b * 3, h * 3); c = C.Context(s); c.scale(3, 3); c.translate(ox, oy); c.set_source_rgba(1, 1, 1, 1); rita(c); s.flush(); a = np.frombuffer(s.get_data(), np.uint8).reshape(h * 3, s.get_stride() // 4, 4)[:, :, 3]; L, _ = cv2.findContours((a > 128).astype(np.uint8).copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    p = max(L, key=len)[:, 0].astype(float) / 3 - (ox, oy); n = len(p); g = np.array([np.exp(-(i / 6.) ** 2) for i in range(-14, 15)]); g /= g.sum(); p = np.stack([np.convolve(np.r_[p[-14:, i], p[:, i], p[:14, i]], g, "valid") for i in (0, 1)], 1); return p[::4] * k
def man_hatt(c): huvud_man(c); kurva(c, [(-82, -138, 1), (-40, -152), (40, -154), (86, -136, 1), (40, -140), (-40, -138)]); c.fill(); kurva(c, [(-50, -146, 1), (-44, -196), (-46, -226, 1), (44, -228, 1), (41, -196), (48, -146, 1)]); c.fill()
def sjal(c): huvud_flicka(c, False); kurva(c, [(42, -92, 1), (46, -116), (30, -146), (-4, -156), (-44, -142), (-60, -108), (-54, -72), (-42, -52), (-28, -60, 1), (-14, -84), (12, -98)]); c.fill(); kurva(c, [(-46, -66, 1), (-66, -46), (-74, -10), (-60, 14), (-50, -8), (-38, -44, 1)]); c.fill()
KON = {}
def haren(p, seed, tat=.09, lang=24):
    R = random.Random(seed); ut = []
    for i in range(2, len(p) - 2):
        if R.random() < tat:
            d = p[i + 1] - p[i - 1]; d = d / (np.hypot(*d) + 1e-6); nrm = np.array([d[1], -d[0]]); m = p.mean(0); nrm = nrm if np.dot(nrm, p[i] - m) > 0 else -nrm; l = lang * R.uniform(.4, 1.3); b = nrm * l + d * R.uniform(-.6, .6) * l; ut.append((i / len(p), p[i], p[i] + b * .5 + d * R.uniform(-8, 8), p[i] + b))
    return ut
def bygg():
    if KON: return
    for n, r in (("pappa", huvud_man), ("son", lambda c: huvud_pojke(c, .9)), ("son2", lambda c: huvud_pojke(c, .35)), ("doktor", man_hatt), ("sjal", sjal), ("f1", lambda c: huvud_flicka(c)), ("f2", lambda c: huvud_flicka(c, False, True)), ("f3", lambda c: huvud_flicka(c, False))):
        p = kontur(r); i = int(np.argmin(p[:, 1])); p = np.roll(p, -i, 0); KON[n] = (p, haren(p, 7))
    R = random.Random(21); L = []      # nätet som alltid finns där
    def gren(x, y, v, l, b, d):
        P = [(x, y)]
        for _ in range(int(l / 16)): v += R.uniform(-.30, .30); x += math.cos(v) * 16; y += math.sin(v) * 16; P.append((x, y)); (R.random() < .13 and d < 4) and gren(x, y, v + R.choice((-1, 1)) * R.uniform(.5, 1.1), l * .55, b * .62, d + 1)
        L.append((P, b, d))
    for v in (.06, .28, .62, 1.05, 1.57, 2.05, 2.5, 2.86, 3.08): gren(MX, GY + 30, v, 760, 4.6, 0)
    KON["nat"] = L
def natet(c, a, mitt=1., varm=GL):
    c.save(); c.rectangle(0, GY + 16, W, H); c.clip()
    for P, b, d in KON["nat"]:
        c.move_to(*P[0]); [c.line_to(*q) for q in P[1:]]; c.set_line_cap(1); c.set_line_join(1); c.set_line_width(b * 3.4); c.set_source_rgba(*f01(varm, .05 * a)); c.stroke_preserve(); c.set_line_width(max(1.2, b * .62)); c.set_source_rgba(*f01(varm, .34 * a / (1 + .5 * d))); c.stroke()
    c.restore()
def teckna(c, namn, x, y, k, q, a=1., f=GL, sp=1, rot=0., bredd_=1.):
    """bilden växer fram längs tråden. q = hur mycket som är ritat"""
    if a < .01 or q <= 0: return
    p, H_ = KON[namn]; n = max(2, int(len(p) * kl(q)))
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k * sp, k); c.set_line_cap(1); c.set_line_join(1)
    c.move_to(*p[0]); [c.line_to(*z) for z in p[1:n]]; q >= 1 and c.close_path()
    for b, al in ((17, .07), (9, .15), (3.4 * bredd_, 1.)): c.set_line_width(b / k * 1.1); c.set_source_rgba(*f01(f, al * a)); c.stroke_preserve()
    c.new_path(); c.set_line_width(1.7 / k)
    for u, p0, p1, p2 in H_:
        g = kl((q * 1.0 - u) * 7)
        if g > 0: c.move_to(*p0); e = p0 + (p1 - p0) * g; z = p0 + (p2 - p0) * g; c.curve_to(*e, *e, *z); c.set_source_rgba(*f01(f, .62 * a)); c.stroke()
    c.restore()
def streck(c, P, q, f=GL, a=1., b=5.):
    L = [math.hypot(P[i + 1][0] - P[i][0], P[i + 1][1] - P[i][1]) for i in range(len(P) - 1)]; kvar = sum(L) * kl(q)
    if kvar <= 0 or a < .01: return
    c.move_to(*P[0])
    for i, l in enumerate(L):
        u = min(1, kvar / l); c.line_to(P[i][0] + (P[i + 1][0] - P[i][0]) * u, P[i][1] + (P[i + 1][1] - P[i][1]) * u); kvar -= l
        if kvar <= 0: break
    c.set_line_cap(1); c.set_line_join(1)
    for bb, al in ((b * 4.5, .07), (b * 2.4, .15), (b, 1.)): c.set_line_width(bb); c.set_source_rgba(*f01(f, al * a)); c.stroke_preserve()
    c.new_path()
# ---------------------------------------------------------------- skorna
def sko(c, typ, x, lyft=0., rot=0., k=1., sp=1):
    """jättelika sedda från marken. (0, 0) = klacken mot marken"""
    with Vid(c, x, GY + 14 - lyft, k * sp, k, r=rot * sp):
        M, L_, S = (30, 30, 44), (62, 62, 80), (104, 104, 120)
        if typ == "spanne":
            kurva(c, [(40, -170, 1), (30, -420), (0, -700), (10, -1500, 1), (290, -1500, 1), (290, -700), (230, -420), (236, -190, 1)]); fyll(c, S); kurva(c, [(0, -6, 1), (-14, -120), (20, -214, 1), (150, -176), (236, -236, 1), (286, -190), (420, -120), (560, -92), (640, -44), (634, -10, 1), (200, -14, 1), (150, -40), (136, 0, 1)]); fyll(c, M); kurva(c, [(210, -240), (262, -262), (310, -214), (356, -130), (250, -116)]); fyll(c, M); c.rectangle(276, -196, 96, 76); c.set_line_width(15); c.set_source_rgba(*f01((196, 190, 176))); c.stroke()
        elif typ == "kjol":
            kurva(c, [(160, 0, 1), (170, -60), (330, -74), (452, -40), (470, 0, 1)]); fyll(c, M); kurva(c, [(-260, -36, 1), (-160, -500), (-40, -1500, 1), (420, -1500, 1), (470, -500), (520, -50, 1), (420, -66), (320, -40), (210, -66), (90, -40), (-30, -66), (-150, -38)]); fyll(c, L_); [(c.move_to(-130 + 130 * i, -60), c.curve_to(-80 + 110 * i, -500, 20 + 70 * i, -900, 60 + 60 * i, -1500), c.set_line_width(9), c.set_source_rgba(*f01(M, .7)), c.stroke()) for i in range(5)]
        elif typ == "kanga":
            kurva(c, [(-20, -240, 1), (-30, -700), (-20, -1500, 1), (330, -1500, 1), (310, -700), (300, -210, 1), (140, -180)]); fyll(c, L_); kurva(c, [(0, 0, 1), (-16, -120), (6, -250, 1), (250, -250, 1), (300, -170), (430, -142), (570, -110), (628, -60), (630, -30, 1), (150, -30, 1), (146, 0, 1)]); fyll(c, M); [(c.move_to(262 + 34 * i, -206 + 22 * i), c.line_to(210 + 36 * i, -150 + 18 * i), c.set_line_width(8), c.set_source_rgba(*f01(S)), c.stroke()) for i in range(3)]
        elif typ == "klack":
            kurva(c, [(40, -270, 1), (0, -560), (30, -900), (20, -1500, 1), (250, -1500, 1), (236, -900), (180, -560), (170, -290), (330, -130), (420, -70, 1), (200, -150, 1)]); fyll(c, S); kurva(c, [(18, 0, 1), (20, -140), (0, -250), (30, -300, 1), (110, -236), (230, -110), (330, -96), (440, -74), (560, -16), (540, 0, 1), (360, -8), (230, -56), (90, -170), (52, -150), (40, 0, 1)]); fyll(c, M)
        elif typ == "gympa":
            kurva(c, [(0, -230, 1), (-20, -700), (0, -1500, 1), (330, -1500, 1), (320, -700), (306, -236, 1), (140, -214)]); fyll(c, (58, 74, 104)); kurva(c, [(-6, -262, 1), (318, -262, 1), (322, -208, 1), (-4, -204, 1)]); fyll(c, (78, 96, 130)); kurva(c, [(-10, -40, 1), (-24, -130), (4, -226, 1), (130, -190), (270, -226, 1), (330, -160), (470, -118), (590, -96), (640, -40, 1)]); fyll(c, L_); kurva(c, [(-20, -60, 1), (250, -50), (520, -70), (650, -56), (654, -10), (620, 0, 1), (10, 0, 1), (-22, -16)]); fyll(c, (226, 222, 212)); [(c.move_to(284 + 40 * i, -196 + 20 * i), c.line_to(330 + 42 * i, -214 + 24 * i), c.set_line_width(13), c.set_source_rgba(*f01((226, 222, 212))), c.stroke()) for i in range(4)]
# ---------------------------------------------------------------- staden längst bort
def stadsbild(ar):
    R = random.Random({1799: 3, 1900: 8, 1963: 14, 2016: 5}[ar])
    def r(c):
        c.set_source_rgba(1, 1, 1, 1); x = -20; lo, hi = {1799: (40, 90), 1900: (60, 120), 1963: (70, 190), 2016: (90, 330)}[ar]
        while x < W + 20:
            w = R.uniform(40, 96) if ar != 2016 else R.uniform(44, 84); h = R.uniform(lo, hi); c.rectangle(x, GY - h, w + 1, h + 40); c.fill()
            if ar < 1963: c.move_to(x - 2, GY - h + 1); c.line_to(x + w / 2, GY - h - w * .36); c.line_to(x + w + 2, GY - h + 1); c.fill(); c.rectangle(x + w * .2, GY - h - 40, 9, 46); c.fill()
            if ar == 1900 and R.random() < .35: c.rectangle(x + 12, GY - h - 150, 22, 160); c.fill()
            if ar == 2016 and R.random() < .4: poly(c, [(x, GY - h + 1), (x + w * .5, GY - h - 90), (x + w, GY - h + 1)]); c.fill()
            x += w
        x = 250; c.rectangle(x - 60, GY - 190, 120, 200); c.fill(); kurva(c, [(x - 44, GY - 188, 1), (x - 38, GY - 236), (x, GY - 268), (x + 38, GY - 236), (x + 44, GY - 188, 1)]); c.fill(); c.rectangle(x - 3, GY - 316, 6, 54); c.fill()
    return lager(W, r)
ST = {}
def himmel(c, t):
    """en lugn färg som glider med åren"""
    N = ((0, (28, 52, 74), (232, 170, 120)), (TT[4], (30, 54, 78), (224, 176, 134)), (TT[5] + .9, (58, 40, 62), (224, 120, 88)), (TT[5] + 1.9, (40, 62, 92), (176, 196, 210)), (TT[5] + 2.6, (34, 72, 82), (196, 206, 150)), (TT[6], (62, 46, 70), (236, 146, 100)), (TT[7], (34, 58, 92), (206, 176, 160)), (TT[9], (40, 66, 100), (255, 206, 140)), (99, (40, 66, 100), (255, 210, 146)))
    i = max(j for j in range(len(N)) if N[j][0] <= t); a, b = N[i], N[i + 1]; q = mj((t - a[0]) / max(.01, b[0] - a[0])) if b[0] < 90 else 1; u, n = mix(a[1], b[1], q), mix(a[2], b[2], q); g = C.LinearGradient(0, 0, 0, GY); g.add_color_stop_rgba(0, *f01(u)); g.add_color_stop_rgba(.45, *f01(mix(u, n, .28))); g.add_color_stop_rgba(1, *f01(n)); c.set_source(g); c.paint(); return u, n
def ar(t): return 1799 + (1963 - 1799) * mj((t - TT[5] - .1) / 2.8) if t < TT[6] else 1963 + 53 * mj((t - TT[7] + .1) / .9)
def staden(c, t, u, n):
    if not ST: [ST.__setitem__(a, stadsbild(a)) for a in (1799, 1900, 1963, 2016)]
    f = mix(u, n, .48); a = ar(t); S_ = (1799, 1900, 1963, 2016)
    for i, s in enumerate(S_):
        g = 1. if i == 0 else mj((a - (S_[i - 1] + (s - S_[i - 1]) * .35)) / ((s - S_[i - 1]) * .6))
        if g > 0: c.save(); c.translate(0, GY * (1 - g)); c.scale(1, max(.01, g)); c.set_source_rgba(*f01(f)); c.mask_surface(ST[s], 0, 0); c.restore()
STEG = (("kjol", 760, -1, 1.0), ("kanga", 120, 1, .95), ("klack", 860, -1, 1.0), ("kanga", 90, 1, 1.0), ("klack", 200, 1, .9))
def marken(c, t):
    g = C.LinearGradient(0, GY, 0, 1700); g.add_color_stop_rgba(0, *f01((44, 31, 36))); g.add_color_stop_rgba(.3, *f01(JORD)); g.add_color_stop_rgba(1, *f01((13, 9, 15))); c.rectangle(0, GY + 4, W, H); c.set_source(g); c.fill()
def gras(c):
    R = random.Random(4); c.set_source_rgba(*f01((38, 34, 40)))
    for _ in range(330):
        x = R.uniform(-10, W + 10); h = R.uniform(18, 74) * (1.25 - .7 * math.exp(-((x - MX) / 130) ** 2)); l = R.uniform(-22, 22); c.move_to(x - 4, GY + 16); c.curve_to(x - 2, GY - h * .5, x + l * .4, GY - h * .8, x + l, GY - h); c.curve_to(x + l * .5 + 3, GY - h * .7, x + 4, GY - h * .4, x + 4, GY + 16); c.fill()
    c.rectangle(0, GY + 2, W, 16); c.fill()
def hand(c, x, y):
    """en hand uppifrån som nyper om foten"""
    c.set_source_rgba(*f01((30, 30, 44))); kurva(c, [(x + 560, y - 1000, 1), (x + 900, y - 900, 1), (x + 420, y - 210, 1), (x + 210, y - 420, 1)]); c.fill(); kurva(c, [(x + 190, y - 420, 1), (x + 440, y - 190, 1), (x + 390, y - 130, 1), (x + 140, y - 370, 1)]); fyll(c, (196, 190, 176)); c.set_source_rgba(*f01((62, 62, 80)))
    kurva(c, [(x + 160, y - 360, 1), (x + 90, y - 300), (x + 10, y - 190), (x - 34, y - 90), (x - 30, y - 30), (x - 4, y - 34), (x + 24, y - 96), (x + 70, y - 150), (x + 120, y - 160), (x + 70, y - 90), (x + 34, y - 30), (x + 40, y + 10), (x + 66, y), (x + 130, y - 70), (x + 210, y - 110), (x + 300, y - 110), (x + 370, y - 150, 1)]); c.fill()
def vaxt(t):
    """hur stor svampen är ovan jord"""
    if t < TT[5]: return 1. if t < 2.9 else 0.
    if t < TT[6]: u = (t - TT[5]) / (TT[6] - TT[5]); return .75 * abs(math.sin(u * math.pi * 3)) ** .8 * (u < .99)
    return studs((t - TT[6]) / .9)
def ruta(c, t):
    bygg(); u, n = himmel(c, t); sken(c, 740, GY - 60, 620, (255, 226, 170), .42); staden(c, t, u, n)
    # skorna bakom svampen
    if t < 4.6: q = mj((t - 3.3) / 1.2); sko(c, "spanne", -150 - 300 * q, 260 * q, -.10 * q, 1.02)
    for i, (typ, x, sp, k) in enumerate(STEG):
        a = TT[5] + .15 + i * .60; v = t - a
        if -.20 < v < .60: ner = mj((v + .20) / .20); upp = mj((v - .30) / .30); sko(c, typ, x - 190 * sp * (1 - ner) + 190 * sp * upp, 620 * (1 - ner) + 760 * upp, -.20 * (1 - ner) + .22 * upp, k, sp)
    if t > TT[9] - .6: q = mj((t - TT[9] + .6) / .5); sko(c, "gympa", -130, 620 * (1 - q), -.18 * (1 - q), 1.0); q = mj((t - TT[9] + .15) / .5); sko(c, "gympa", -330, 620 * (1 - q), -.18 * (1 - q), 1.0)
    marken(c, t); liv = .55 + .10 * math.sin(t * 1.6); giftig = mj((t - TT[3]) / .5) * (1 - mj((t - TT[4]) / .6)); blom = mj((t - TT[8]) / 1.6); natet(c, liv * (1 + .9 * blom) * (1 - .55 * mj((t - TT[1]) / .5) * (1 - mj((t - TT[5] + .2) / .4))) , varm=mix(GL, (150, 200, 90), giftig))
    # bilderna under jorden
    def fram(i, l=1.3, d=.15): return mj((t - TT[i] - d) / l)
    def bort(i, l=.35): return 1 - mj((t - TT[i] + .05) / l)
    bx, by = 520, 1520
    if TT[1] < t < TT[2] + .4:
        a = bort(2); sl = 1 - .62 * mj((t - TT[1] - 1.5) / .9); teckna(c, "pappa", bx, by, 2.35, fram(1), a * sl, rot=.10 * mj((t - TT[1] - 1.4) / 1.2)); q = fram(1, .5, 1.0)
        with Vid(c, bx, by, 2.35, r=.10 * mj((t - TT[1] - 1.4) / 1.2)): streck(c, [(18, -94), (28, -101), (40, -98)], q, a=a * sl, b=2.2); streck(c, [(20, -90), (30, -86), (40, -90)], q, a=a * sl, b=2.2)
    if TT[2] < t < TT[3] + .4:
        a = bort(3); st = abs(math.sin(t * 14.5)) * mj((t - TT[2] - 1.0) / .3); teckna(c, "son", bx + 20, by - 14 * st, 2.55, fram(2, 1.1), a, sp=-1, rot=.26 + .10 * st)
        with Vid(c, bx + 20, by - 14 * st, -2.55, 2.55, r=.26 + .10 * st): streck(c, [(14, -106), (26, -116), (38, -106)], fram(2, .4, .8), a=a, b=2.2)
    if TT[3] < t < TT[4] + .4: teckna(c, "doktor", bx, by, 2.0, fram(3, 1.2), bort(4), f=(176, 214, 104))
    if TT[4] < t < TT[5] + .3:
        for i, (nn, x, k, sp) in enumerate((("pappa", 180, 1.02, 1), ("f2", 350, .98, 1), ("son2", 520, .96, 1), ("f1", 690, .96, 1), ("f3", 860, .96, 1))): teckna(c, nn, x, 1360 + 6 * math.sin(t * 2 + i), k, mj((t - TT[4] - .05 - .14 * i) / .7), bort(5), sp=sp)
    if TT[6] < t < TT[7] + .4:      # psilocybinets ringar
        a = bort(7); r = 92; cx, cy = 430, 1300; hx = [(cx + r * math.cos(math.radians(60 * i + 30)), cy + r * math.sin(math.radians(60 * i + 30))) for i in range(6)]; q = lambda d, l=.5: mj((t - TT[6] - .3 - d) / l)
        streck(c, hx + [hx[0]], q(0, .8), a=a, b=6); streck(c, [(hx[5][0], hx[5][1]), (hx[5][0] + 118, hx[5][1] - 20), (hx[5][0] + 168, cy), (hx[0][0] + 118, hx[0][1] + 20), (hx[0][0], hx[0][1])], q(.5, .7), a=a, b=6)
        streck(c, [(hx[5][0] + 118, hx[5][1] - 20), (hx[5][0] + 190, hx[5][1] - 96), (hx[5][0] + 282, hx[5][1] - 70), (hx[5][0] + 350, hx[5][1] - 140)], q(.9), a=a, b=6); streck(c, [hx[4], (hx[4][0], hx[4][1] - 74), (hx[4][0] - 86, hx[4][1] - 112)], q(.9), a=a, b=6)
        for i in (0, 2, 4): p0, p1 = hx[i], hx[(i + 1) % 6]; streck(c, [(p0[0] + (cx - p0[0]) * .2, p0[1] + (cy - p0[1]) * .2), (p1[0] + (cx - p1[0]) * .2, p1[1] + (cy - p1[1]) * .2)], q(.7), a=a, b=4)
        txt(c, "psilocybin", 530, 1500, K, 64, GL, a=a * q(1.1, .4))
        for x, y in ((hx[5][0] + 350, hx[5][1] - 140), (hx[4][0] - 86, hx[4][1] - 112), (hx[0][0] + 118, hx[0][1] + 20)): v = q(1.2, .3); cirkel(c, x, y, 17 * v, GL, a); sken(c, x, y, 70 * v + 1, GL, .4 * a)
    if t > TT[7]:
        a = 1 - .0 * t; teckna(c, "sjal", bx, by, 2.35, fram(7), 1); q = fram(7, .4, 1.1)
        with Vid(c, bx, by, 2.35): streck(c, [(18, -80), (29, -74), (39, -81)], q, b=2.2)
        sken(c, bx - 20, by - 190, 640, GL, .30 * blom + .04 * math.sin(t * 2) * blom, .45)
        R = random.Random(9)
        for i in range(46): v = (R.random() + (t - TT[8]) * R.uniform(.06, .14)) % 1; x = bx - 20 + R.uniform(-420, 420) + 20 * math.sin(t + i); y = 1700 - 700 * v; cirkel(c, x, y, R.uniform(2, 5), GL, blom * .8 * math.sin(math.pi * v))
    # svampen
    g = vaxt(t); lyft = 0 if t < 1.55 or t > 4 else 1500 * ((t - 1.55) / 1.35) ** 2.4; puls = .9 + .1 * math.sin(t * 2)
    if g > .02:
        sken(c, MX, GY - 220 * g - lyft, 420, GL, (.34 + .14 * blom) * puls * min(1, g), .42); c.save(); c.rectangle(0, -600, W, GY + 612); c.clip(); svamp(c, MX + .18 * lyft, GY + 4 - lyft, 400 * g, 205 * min(1, .35 + .65 * g), .02 * math.sin(t * 1.3) + .0003 * lyft, 1.); c.restore()
    if t < 3.: q = mj((t - .55) / .9); hand(c, MX + 20 + 520 * (1 - q) + .18 * lyft, GY - 60 - 900 * (1 - q) - lyft)
    gras(c)
    # årstiderna i tidsresan
    if TT[5] < t < TT[6] + .8:
        R = random.Random(2); a = mj((t - TT[5]) / .3) * (1 - mj((t - TT[6] + .2) / .8)); sn = mj((t - TT[5] - 1.0) / .4) * (1 - mj((t - TT[5] - 2.2) / .4))
        for i in range(70): v = (R.random() + (t - TT[5]) * R.uniform(.35, .6)) % 1; x = (R.uniform(-100, W + 100) + 90 * math.sin(t * 2 + i) - 120 * v); y = 380 + (GY - 380) * v; f = mix((226, 130, 66), (248, 248, 252), sn); c.save(); c.translate(x, y); c.rotate(t * 3 + i); c.scale(1, mix((.45,), (1,), sn)[0]); c.arc(0, 0, R.uniform(5, 11), 0, 7); c.restore(); fyll(c, f, a * .9)
    g = C.LinearGradient(0, 0, 0, 620); g.add_color_stop_rgba(0, .05, .07, .12, .55); g.add_color_stop_rgba(.6, .05, .07, .12, .30); g.add_color_stop_rgba(1, .05, .07, .12, 0); c.set_source(g); c.rectangle(0, 0, W, 620); c.fill()
    def rad(i, j, r, st=86, d=.1, mk=GL): t0, t1 = TT[i], TT[j] if j < len(TT) else 99; a = (1. if i == 0 else mj((t - t0 - d) / .35)) * (1 - mj((t - t1 + .25) / .25)); a > .01 and block(c, r, 270, st, 1.16, namn=K, farg=CR, mark=mk, a=a)
    rad(0, 1, ("En pappa och fyra barn", "åt *mig* till frukost")); rad(1, 2, ("Pappan tappade synen och", "trodde att han skulle dö")); rad(2, 3, ("Sonen skrattade så att", "ingen kunde stoppa honom")); rad(3, 4, ("Doktorn kallade", "mig *giftig*"), mk=(176, 222, 104)); rad(4, 5, ("Men alla fem", "blev friska"))
    rad(5, 6, ("Sen dröjde det", "*164 år*"))
    if TT[5] <= t < TT[6]: pass
    a_ = int(ar(t)); st_ = mj((t - TT[5]) / .3) * (1 - mj((t - TT[6]) / .5)); txt(c, ("London " if a_ == 1799 else "") + str(a_), 70, GY + 92 + 10 * st_, K, int(54 + 34 * st_), CR, a=.82, ank="l", sp=2)
    rad(6, 7, ("Sen hittade de ämnet", "som gör mig *magisk*"), d=-.1); rad(7, 8, ("51 cancersjuka fick", "samma ämne")); rad(8, 9, ("De blev *mindre rädda*", "för att dö")); rad(9, 10, ("Pappan visste inte", "vem jag var")); rad(10, 11, ("Det gjorde *de*",), 110)
    loggan(c, W / 2 - 10, 108, 62, False, mj((t - TT[10] - .9) / .4))
# ---------------------------------------------------------------- ljudet: Erik Saties Gymnopédie nr 1 (1888, fri) på flygel, och naturen runt svampen
def ljud(m):
    TK = 2.34; N = []; R = random.Random(3); G2, D2 = (43, (59, 62, 66)), (38, (57, 61, 66))
    mel = {2: ((1, 1, 78), (2, 1, 81)), 3: ((0, 1, 79), (1, 1, 78), (2, 1, 73)), 4: ((0, 1, 71), (1, 1, 73), (2, 1, 74)), 5: ((0, 3, 69),), 6: ((0, 6, 66),), 8: ((1, 1, 78), (2, 1, 81)), 9: ((0, 1, 79), (1, 1, 78), (2, 1, 73)), 10: ((0, 1, 71), (1, 1, 73), (2, 1, 74)), 11: ((0, 3, 69),), 12: ((0, 3, 73),), 13: ((0, 3, 78),)}
    for b in range(14):
        bas_, ack = G2 if b % 2 == 0 else D2; a = b * TK / 1.0 - 0; s = TK / 3; v = 1. if b < 10 else 1.12
        if b == 13: bas_, ack = 38, (57, 62, 66)
        N.append((a + R.gauss(0, .008), TK * (1 if b < 13 else 1.9), bas_, 50 * v, 0)); [N.append((a + s + .012 * i + R.gauss(0, .006), s * (2 if b < 13 else 4), q, 34 * v, 0)) for i, q in enumerate(ack)]
        for p, l, q in mel.get(b, ()): N.append((a + p * s + R.gauss(0, .010), l * s * 1.06, q, 66 * v, 0))
    for a, n in ((TT[6] + .1, (78, 85, 90)), (TT[8] + .1, (81, 86, 90, 93))): [N.append((a + .13 * i, 1.6, q, 44, 8)) for i, q in enumerate(n)]      # celesta när tråden tänds
    for a, l, ns in ((TT[7], 5.6, (50, 57, 62, 66)), (TT[9], 4.6, (43, 50, 59, 62, 66))): [N.append((a, l, q, 34, 48)) for q in ns]
    x = orkester(N, m.l); x /= np.abs(x).max(); m.lagg(x, 0, .95, rum=.30)
    vind = filt(G.standard_normal((m.n, 2)), [180, 800], "band") * (.05 * (1 + .5 * np.sin(P2 * .15 * m.t)) * (1 + 1.6 * np.clip((m.t - TT[5]) / .5, 0, 1) * (1 - np.clip((m.t - TT[6]) / .6, 0, 1))))[:, None]; m.lagg(vind, 0, .55)
    def fagel(f0): x = X(.16); return np.sin(P2 * (f0 * x + 900 * np.sin(x * 40) / 40)) * np.sin(np.pi * x / .16) ** 2
    for a in (.3, .55, 2.9, 3.2, 27.9, 28.2, 30.4, 30.7): m.lagg(fagel(3300 + 300 * math.sin(a * 9)), a, .05, .4 * math.sin(a * 5), .6)
    m.lagg(filt(brus(.3), [300, 2200], "band") * np.exp(-X(.3) * 14), 1.55, .30); x = X(.10); m.lagg(np.sin(P2 * 320 * x * (1 + 2 * x)) * np.exp(-x * 50), 1.57, .5)
    def duns(v=1.): x = X(.5); return v * (np.sin(P2 * (70 * x - 40 * x * x)) * np.exp(-x * 12) + .3 * filt(brus(.5), 700) * np.exp(-x * 22))
    for i in range(5): m.lagg(duns(), TT[5] + .15 + i * .60, .62, (-.3, .3)[i % 2], .1)
    m.lagg(duns(), TT[9] - .1, .45, -.3, .1); m.lagg(duns(), TT[9] + .35, .40, -.35, .1)
if __name__ == "__main__": kor("svampen")
