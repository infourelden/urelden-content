"""SKUGGSPEL, prov 1 (Toni 2 jan 2027): en enda lång tagning, en mening i taget, riktig musik från samma år.
Källa: Everard Brandes brev 16 nov 1799, London Medical and Physical Journal vol. 3 (1800) s. 41 till 44, PMC5659401.
python3 frukosten.py ut.mp4          hela filmen
python3 frukosten.py prov.jpg 0,1.5  kontrollbilder"""
import sys, os, math, random, subprocess
HAR = os.path.dirname(os.path.abspath(__file__)); ROT = os.path.dirname(os.path.dirname(os.path.dirname(HAR)))
sys.path.insert(0, ROT + "/verktyg"); mal = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else ""; os.chdir(ROT)
import numpy as np, cairocffi as C, cv2
from PIL import Image, ImageDraw
from stilar import tt
from notes_render import logo, FL_CREAM
W, H, FPS = 1080, 1920, 30
B = 3.6                       # en takt i musiken
SLUT = B * 9 + 1.2; STOR = int(os.environ.get("STOR", 405))
BL = (13, 17, 27); GULD = (255, 196, 84); VIT = (255, 255, 255); CREAM = (245, 236, 215)
MARK = 1400; YO = 60       # YO = hur långt ner världen ligger i bilden
kl = lambda x, a=0., b=1.: max(a, min(b, x))
def mj(x): x = kl(x); return x * x * x * (x * (6 * x - 15) + 10)
def f01(c, a=1.): return tuple(v / 255 for v in c) + (a,)
def mix(a, b, q): return tuple(x + (y - x) * kl(q) for x, y in zip(a, b))
def fyll(c, f, a=1.): c.set_source_rgba(*f01(f, a)); c.fill()
def kurva(c, P, stangd=True, k=.5):
    """mjuk linje genom punkterna (Catmull-Rom). En punkt med en tredje siffra är ett skarpt hörn"""
    n = len(P); g = lambda i: P[i % n] if stangd else P[max(0, min(n - 1, i))]
    c.move_to(*P[0][:2])
    for i in range(n if stangd else n - 1):
        p0, p1, p2, p3 = g(i - 1), g(i), g(i + 1), g(i + 2)
        a = (0, 0) if len(p1) > 2 else ((p2[0] - p0[0]) * k / 3, (p2[1] - p0[1]) * k / 3); b = (0, 0) if len(p2) > 2 else ((p3[0] - p1[0]) * k / 3, (p3[1] - p1[1]) * k / 3)
        c.curve_to(p1[0] + a[0], p1[1] + a[1], p2[0] - b[0], p2[1] - b[1], p2[0], p2[1])
    if stangd: c.close_path()
def sken(c, x, y, r, f, a, mitt=.35):
    if a > .003: g = C.RadialGradient(x, y, 1, x, y, r); g.add_color_stop_rgba(0, *f01(f, a)); g.add_color_stop_rgba(.4, *f01(f, a * mitt)); g.add_color_stop_rgba(1, *f01(f, 0)); c.set_source(g); c.arc(x, y, r, 0, 7); c.fill()
class Vid:
    def __init__(s, c, x, y, sx=1., sy=None, r=0.): s.a = (c, x, y, sx, sx if sy is None else sy, r)
    def __enter__(s): c, x, y, sx, sy, r = s.a; c.save(); c.translate(x, y); c.rotate(r); c.scale(sx, sy)
    def __exit__(s, *a): s.a[0].restore()
def lager(b, rita, h=H): s = C.ImageSurface(C.FORMAT_ARGB32, int(b), h); rita(C.Context(s)); s.flush(); return s
def surf(im):
    a = np.asarray(im.convert("RGBA")).astype(np.uint16); al = a[..., 3:4]; rgb = a[..., :3] * al // 255; b = np.dstack([rgb[..., 2], rgb[..., 1], rgb[..., 0], a[..., 3]]).astype(np.uint8).copy(); h, w = b.shape[:2]
    s = C.ImageSurface(C.FORMAT_ARGB32, w, h); st = s.get_stride(); np.frombuffer(s.get_data(), np.uint8).reshape(h, st)[:, :w * 4] = b.reshape(h, w * 4); s.mark_dirty(); return s

# ---------------------------------------------------------------- figurerna, klippta som 1700-talets silhuetter. Alla tittar åt höger, (0, 0) = halsens fot
def huvud_man(c):
    kurva(c, [(20, 20, 1), (17, -14), (30, -19), (45, -24), (50, -38), (46, -46), (52, -53), (47, -58), (53, -66), (50, -73), (66, -82), (53, -102), (50, -116), (50, -140), (36, -166), (0, -178), (-38, -166), (-56, -134), (-54, -102), (-44, -76), (-34, -50), (-30, -14), (-36, 20, 1)]); c.fill()
    kurva(c, [(-50, -96), (-72, -84), (-74, -54), (-64, -20), (-70, 8), (-54, -14), (-50, -48), (-40, -70)]); c.fill()      # hårpiskan
    kurva(c, [(-54, -84), (-88, -98), (-84, -72), (-60, -74)]); c.fill(); kurva(c, [(-56, -76), (-90, -58), (-80, -46), (-56, -66)]); c.fill()      # rosetten
def huvud_pojke(c, oppen=0.):
    """oppen = hur stort han skrattar. Underkäken är en egen del som faller ner"""
    c.save(); c.translate(0, -20 * kl(oppen * 1.4))
    kurva(c, [(14, 44, 1), (12, -14), (20, -42, 1), (43, -46), (39, -51), (53, -61), (43, -76), (46, -96), (40, -126), (10, -146), (-30, -136), (-50, -106), (-48, -72), (-36, -46), (-22, -14), (-25, 44, 1)]); c.fill()
    with Vid(c, 2, -44, 1, r=.50 * oppen): kurva(c, [(-16, 0), (22, 1, 1), (41, 5), (37, 11), (41, 17), (36, 28), (22, 32), (8, 32), (-12, 22)]); c.fill()
    kurva(c, [(47, -98, 1), (50, -128), (28, -150), (-8, -156), (-42, -140), (-60, -104), (-54, -66), (-42, -52, 1), (-30, -74), (0, -96), (30, -104)]); c.fill(); kurva(c, [(6, -150), (0, -172), (24, -166), (20, -148)]); c.fill(); c.restore()
def huvud_flicka(c, knut=True, mossa=False):
    kurva(c, [(13, 20, 1), (11, -12), (24, -16), (38, -19), (43, -31), (39, -37), (44, -43), (40, -48), (45, -54), (41, -59), (53, -67), (43, -82), (45, -98), (36, -126), (4, -142), (-34, -132), (-50, -100), (-44, -70), (-26, -46), (-17, -14), (-21, 20, 1)]); c.fill()
    if knut: kurva(c, [(-30, -128), (-60, -148), (-84, -128), (-78, -100), (-50, -94)]); c.fill(); kurva(c, [(-44, -86), (-58, -62), (-50, -38), (-60, -18), (-42, -34), (-38, -62)]); c.fill()
    if mossa: kurva(c, [(34, -104), (44, -122), (34, -150), (0, -166), (-44, -152), (-66, -116), (-58, -82), (-44, -74), (-10, -96)]); c.fill(); [(c.arc(36 - 20 * i, -101 + 6 * i, 12, 0, 7), c.fill()) for i in range(5)]
def byst(c, b=100, h=230, krage=True):
    """axlar och kropp ner bakom bordet"""
    kurva(c, [(20, -6), (30, 14), (b * .62, 40), (b * .78, 90), (b * .74, h, 1), (-b * .95, h, 1), (-b * .98, 110), (-b * .78, 44), (-36, 12), (-34, -6)]); c.fill()
    if krage: kurva(c, [(12, -18), (36, -4), (48, 24), (40, 50), (24, 26), (12, 6)]); c.fill()
def arm(c, x0, y0, x1, y1, tj=30, boj=46, sked=True):
    """arm med underarm mot bordet och sked i handen"""
    mx, my = (x0 + x1) / 2 - 6, max(y0, y1) + boj; c.set_line_cap(1); c.set_line_join(1); c.set_line_width(tj); c.move_to(x0, y0); c.curve_to(x0 + 4, my * .6 + y0 * .4, mx - 10, my, mx, my); c.line_to(x1, y1); c.stroke(); c.arc(x1, y1, tj * .46, 0, 7); c.fill()
    if sked: c.set_line_width(5); c.move_to(x1 - 8, y1 + 8); c.line_to(x1 + 34, y1 - 26); c.stroke(); c.save(); c.translate(x1 + 40, y1 - 31); c.rotate(-.6); c.scale(1, .55); c.arc(0, 0, 12, 0, 7); c.restore(); c.fill()
def ben(c, hx, hy, fas, bak=False):
    """ett ben i en gångcykel. fas 0 = hälen i backen framåt"""
    f = fas % 1.; L1, L2 = 128, 132
    if f < .6: q = f / .6; fx = 92 - 184 * q; fy = 0.; lut = -.20 + .20 * kl(q / .2) + .55 * kl((q - .72) / .28) ** 2
    else: q = (f - .6) / .4; fx = -92 + 184 * mj(q); fy = -46 * math.sin(math.pi * q) ** .9; lut = .55 * (1 - kl(q / .6)) - .24 * kl((q - .5) / .5)
    ax, ay = hx + fx, MARK - 20 + fy - (28 * kl(lut) if lut > 0 else 0); d = min(L1 + L2 - 1, math.hypot(ax - hx, ay - hy)); v = math.atan2(ay - hy, ax - hx); g = math.acos(kl((L1 * L1 + d * d - L2 * L2) / (2 * L1 * d), -1, 1)); kx, ky = hx + L1 * math.cos(v - g), hy + L1 * math.sin(v - g)
    def lem(x0, y0, b0, x1, y1, b1, vad=0.):
        q = math.atan2(y1 - y0, x1 - x0); nx, ny = -math.sin(q), math.cos(q); mx, my = x0 + (x1 - x0) * .32, y0 + (y1 - y0) * .32; bm = (b0 + b1) / 2
        kurva(c, [(x0 - nx * b0, y0 - ny * b0), (mx - nx * bm, my - ny * bm), (x1 - nx * b1, y1 - ny * b1), (x1 + nx * b1, y1 + ny * b1), (mx + nx * (bm + vad), my + ny * (bm + vad)), (x0 + nx * b0, y0 + ny * b0)]); c.fill(); c.arc(x0, y0, b0, 0, 7); c.fill(); c.arc(x1, y1, b1, 0, 7); c.fill()
    lem(hx, hy, 34, kx, ky, 21); lem(kx, ky, 19, ax, ay, 10, 9)
    c.save(); c.translate(ax, ay); c.rotate(lut); kurva(c, [(-16, -12), (12, -14), (30, 0), (56, 8), (58, 19, 1), (4, 19), (-2, 15), (-6, 20, 1), (-20, 20, 1), (-20, 2)]); c.fill(); c.restore()
def svamp(c, x, y, h, b, lut=0., ljus=1., a=1.):
    """det enda som har färg i hela filmen"""
    with Vid(c, x, y, 1, r=lut):
        hh = b * 1.06; s = b * .085
        f0, f1 = mix((70, 52, 40), (255, 222, 150), ljus), mix((40, 30, 30), (206, 132, 52), ljus)
        kurva(c, [(-s * 1.2, 4), (-s * 1.5, -h * .35), (-s, -h + hh * .7), (s, -h + hh * .7), (s * .6, -h * .35), (s * 1.3, 4)]); g = C.LinearGradient(-s, 0, s, 0); g.add_color_stop_rgba(0, *f01(mix((60, 48, 42), (255, 240, 206), ljus), a)); g.add_color_stop_rgba(1, *f01(f1, a)); c.set_source(g); c.fill()
        c.translate(0, -h); kurva(c, [(-b * .5, hh * .94), (-b * .44, hh * .5), (-b * .22, hh * .16), (-b * .05, hh * .03), (0, -hh * .05), (b * .05, hh * .03), (b * .22, hh * .16), (b * .44, hh * .5), (b * .5, hh * .94), (b * .2, hh * 1.01), (-b * .2, hh * 1.01)]); g = C.LinearGradient(-b * .5, 0, b * .55, hh * .5); g.add_color_stop_rgba(0, *f01(f0, a)); g.add_color_stop_rgba(.5, *f01(mix(f0, f1, .45), a)); g.add_color_stop_rgba(1, *f01(f1, a)); c.set_source(g); c.fill_preserve(); c.save(); c.clip()
        for i in range(-5, 6): c.move_to(i * b * .01, hh * .08); c.curve_to(i * b * .05, hh * .4, i * b * .085, hh * .7, i * b * .098, hh * 1.05); c.set_line_width(max(1., b * .012)); c.set_source_rgba(*f01((90, 50, 20), .28 * a)); c.stroke()
        c.restore()
def korg(c, x, y, t, ljus=1.):
    """korgen med svamparna i"""
    for i, (dx, h, b, l) in enumerate(((-34, 62, 34, -.30), (-12, 78, 38, -.08), (14, 72, 36, .12), (36, 58, 33, .32))): svamp(c, x + dx, y - 34, h, b, l + .02 * math.sin(t * 3 + i), ljus)
    c.set_source_rgba(*f01(BL)); kurva(c, [(-66 + x, y - 46, 1), (66 + x, y - 46, 1), (54 + x, y + 8), (36 + x, y + 18), (-36 + x, y + 18), (-54 + x, y + 8)]); c.fill(); c.set_line_width(7); c.move_to(x - 62, y - 44); c.curve_to(x - 60, y - 158, x + 60, y - 158, x + 62, y - 44); c.stroke()

# ---------------------------------------------------------------- världen
HX0, HX1 = 2240, 4060; RX0, RX1, RY0 = 2760, 3840, 640; DORR = 2480; RM = (RX0 + RX1) / 2; BORD = 1210
def trad(c, x, bas, h, R, tj, djup=0, v=-math.pi / 2):
    """ett kalt träd som grenar sig"""
    x1, y1 = x + math.cos(v) * h, bas + math.sin(v) * h; mx, my = (x + x1) / 2 + R.uniform(-.06, .06) * h, (bas + y1) / 2
    c.set_line_cap(1); c.set_line_width(tj); c.move_to(x, bas); c.curve_to(mx, my, mx, my, x1, y1); c.stroke()
    if djup < 6 and tj > 1.3:
        for s in ((-1, 1) if R.random() < .82 else (-1, 0, 1)): trad(c, x1, y1, h * R.uniform(.62, .80), R, tj * .64, djup + 1, v + s * R.uniform(.22, .52) + .04 * math.cos(v))
def himmel():
    def r(c):
        g = C.LinearGradient(0, 0, 0, MARK + 40)
        for p, f in ((0, (18, 30, 50)), (.34, (38, 62, 84)), (.62, (116, 120, 120)), (.82, (226, 172, 118)), (1, (255, 214, 150))): g.add_color_stop_rgba(p, *f01(f))
        c.set_source(g); c.paint(); sken(c, 690, 1330, 900, (255, 226, 160), .55)
    return lager(W, r)
def stad(farg, seed, hmin, hmax, kupol=None, b=2400):
    R = random.Random(seed)
    def r(c):
        c.set_source_rgba(*f01(farg)); x = -20
        while x < b:
            w = R.uniform(70, 170); h = R.uniform(hmin, hmax); y = MARK - h; c.rectangle(x, y, w + 2, h + 80); c.fill()
            if R.random() < .7: c.move_to(x - 4, y + 1); c.line_to(x + w / 2, y - w * R.uniform(.25, .5)); c.line_to(x + w + 4, y + 1); c.fill()
            for k in range(R.randint(1, 3)): cx = x + R.uniform(.1, .8) * w; c.rectangle(cx, y - R.uniform(34, 70), 14, 90); c.fill()
            x += w
        if kupol:
            x, y = kupol, MARK - hmax - 60; c.rectangle(x - 130, y, 260, hmax + 140); c.fill(); c.rectangle(x - 88, y - 90, 176, 100); c.fill(); kurva(c, [(x - 92, y - 84, 1), (x - 80, y - 170), (x - 34, y - 226), (x, y - 236), (x + 34, y - 226), (x + 80, y - 170), (x + 92, y - 84, 1)]); c.fill(); c.rectangle(x - 16, y - 276, 32, 50); c.fill(); c.rectangle(x - 3, y - 330, 6, 60); c.fill(); c.rectangle(x - 14, y - 316, 28, 5); c.fill()
    return lager(b, r)
def park():
    """träd, staket och lyktstolpar närmast gångvägen"""
    b = HX0 + 500
    def r(c):
        c.set_source_rgba(*f01((26, 34, 46))); R = random.Random(8)
        for x, h, tj in ((-60, 250, 44), (760, 280, 50), (1420, 240, 40), (1960, 262, 44)): trad(c, x + 200, MARK + 10, h, R, tj)
        for x in range(1000, 1900, 26): c.rectangle(x + 200, MARK - 150, 5, 160); c.fill(); kurva(c, [(x + 196, MARK - 148), (x + 202.5, MARK - 170), (x + 209, MARK - 148)]); c.fill()
        for y in (-128, -30): c.rectangle(1196, MARK + y, 900, 7); c.fill()
        for x in (1060, 1840): c.rectangle(x + 194, MARK - 470, 12, 480); c.fill(); kurva(c, [(x + 174, MARK - 470, 1), (x + 166, MARK - 540, 1), (x + 234, MARK - 540, 1), (x + 226, MARK - 470, 1)]); c.fill(); kurva(c, [(x + 160, MARK - 538, 1), (x + 200, MARK - 574), (x + 240, MARK - 538, 1)]); c.fill()
    return lager(b, r)
def mark():
    b = HX0 + 500; R = random.Random(4)
    def r(c):
        kurva(c, [(-20, H, 1), (-20, MARK - 6, 1)] + [(x, MARK + 5 * math.sin(x / 150) + 3 * math.sin(x / 47)) for x in range(0, b, 60)] + [(b + 20, MARK, 1), (b + 20, H, 1)]); c.set_source_rgba(*f01(BL)); c.fill()
        for _ in range(900):
            x = R.uniform(0, 1180); y = MARK + 14; h = R.uniform(16, 50) * (1.3 if x < 700 else .8); l = R.uniform(-12, 12); c.move_to(x - 2.6, y); c.curve_to(x - 1, y - h * .5, x + l * .4, y - h * .8, x + l, y - h); c.curve_to(x + l * .5 + 2, y - h * .7, x + 2.6, y - h * .4, x + 2.6, y); c.fill()
    return lager(b, r)
def hus():
    """husets mörka fasad med rummet utskuret, som en skuggteater"""
    b = HX1 - HX0
    def r(c):
        c.set_source_rgba(*f01(BL)); c.rectangle(0, 240, b, H); c.fill(); kurva(c, [(-50, 244, 1), (150, 20, 1), (b - 150, 20, 1), (b + 50, 244, 1)]); c.fill()
        c.set_operator(C.OPERATOR_CLEAR); x0 = RX0 - HX0; c.rectangle(x0, RY0, RX1 - RX0, MARK - RY0 + 10); c.fill(); c.set_operator(C.OPERATOR_OVER)
        dx = DORR - HX0      # dörren med ett halvrunt fönster
        kurva(c, [(dx - 92, MARK, 1), (dx - 92, MARK - 420, 1), (dx - 60, MARK - 500), (dx, MARK - 524), (dx + 60, MARK - 500), (dx + 92, MARK - 420, 1), (dx + 92, MARK, 1)]); c.set_source_rgba(*f01((44, 52, 66))); c.set_line_width(7); c.stroke()
        for k in range(1, 6): v = math.pi + k * math.pi / 6; c.move_to(dx, MARK - 424); c.line_to(dx + math.cos(v) * 88, MARK - 424 + math.sin(v) * 92); c.set_line_width(4); c.stroke()
        c.move_to(dx - 92, MARK - 420); c.line_to(dx + 92, MARK - 420); c.stroke(); [(c.rectangle(dx - 66 + 74 * i, MARK - 380 + 190 * j, 58, 150), c.stroke()) for i in range(2) for j in range(2)]
    return lager(b, r)
def rum():
    """ljuset på väggen i rummet, skuggor av fönster, tavlor och boasering. Ritas i vitt och svart och färgas sen"""
    b = RX1 - RX0
    def r(c):
        c.set_source_rgba(0, 0, 0, .10)
        for x in range(0, b, 108): c.rectangle(x + 14, 500, 80, 190); c.fill()
        c.set_source_rgba(0, 0, 0, .30); c.rectangle(0, 466, b, 12); c.fill()
    return lager(b, r)
LG = {}
def bygg():
    LG.update(him=himmel(), s1=stad((120, 128, 132), 3, 90, 190, 1180), s2=stad((74, 88, 102), 5, 130, 250, None, 3200), park=park(), mark=mark(), hus=hus(), rum=rum())
def vaggklocka(c, x, y, t, tim, ljus):
    """golvklockan mellan fönstret och väggen. Pendeln är filmens hjärtslag"""
    c.set_source_rgba(*f01(BL)); c.rectangle(x - 62, y - 70, 124, MARK - y + 80); c.fill(); kurva(c, [(x - 76, y - 64, 1), (x - 50, y - 104), (x, y - 128), (x + 50, y - 104), (x + 76, y - 64, 1)]); c.fill()
    f = mix((40, 40, 50), (255, 232, 184), ljus); c.arc(x, y, 48, 0, 7); fyll(c, f)
    for q, l, b in ((tim * math.pi / 6, 25, 7), (tim * 2 * math.pi, 38, 4.5)): c.move_to(x, y); c.line_to(x + math.sin(q) * l, y - math.cos(q) * l); c.set_line_width(b); c.set_line_cap(1); c.set_source_rgba(*f01(BL)); c.stroke()
    for k in range(12): q = k * math.pi / 6; c.arc(x + math.sin(q) * 41, y - math.cos(q) * 41, 2.6, 0, 7); fyll(c, BL)
    c.rectangle(x - 36, y + 76, 72, 210); fyll(c, mix((26, 28, 38), (214, 160, 92), ljus)); v = .17 * math.sin(pend(t) * math.pi); c.save(); c.rectangle(x - 36, y + 76, 72, 210); c.clip(); c.move_to(x, y + 60); px, py = x + math.sin(v) * 190, y + 60 + math.cos(v) * 190; c.line_to(px, py); c.set_line_width(4); c.set_source_rgba(*f01(BL)); c.stroke(); c.arc(px, py, 17, 0, 7); fyll(c, mix((90, 74, 50), GULD, .25 + .75 * ljus)); c.restore()

# ---------------------------------------------------------------- tiden
# takt:  0 hook   1 går hem   2 frukosten   3 Edward   4 svart   5 dö   6 överlevde   7 svampen   8 frågan
def T(k): return k * B
GA0, GA1, FX0, FART = .5, T(2) + .35, 470, 0.
FART = (DORR - FX0) / (GA1 - GA0 - .6)
def pappa_x(t):
    if t < GA0: return FX0
    u = t - GA0; a = 1.2; return min(DORR, FX0 + (FART * (u * u / (2 * a)) if u < a else FART * (u - a / 2)))
TICK = .5      # ett halvt sekundslag per tick
def pend(t):
    """pendelns läge i slag. Den saktar in och stannar när allt blir svart och börjar om när det ljusnar"""
    s0, s1, s2 = T(4) + .3, T(5) + 1.2, T(6) + .1
    if t <= s0: return t / TICK
    if t <= s1: u = (t - s0) / (s1 - s0); return (s0 + (s1 - s0) * (u - u * u / 2)) / TICK
    b = math.ceil((s0 + (s1 - s0) / 2) / TICK)
    return b if t < s2 else b + (t - s2) / TICK
def ljus(t):
    """ljuset i rummet: 0 = släckt"""
    a = mj((t - T(2) - .15) / .9); m = mj((t - T(4)) / 1.5); u = mj((t - T(6) + .1) / 2.0); fl = .03 * math.sin(t * 9) * math.sin(t * 5.3 + 1)
    return a * (1 - m * .985 * (1 - u)) * (1 + fl)
def gry(t): return mj((t - T(6) + .1) / 2.2)      # dagsljuset när det är över
EDW, PAP, SKA = (RX0 + 560, 890, 1.50), (RX0 + 330, 890, 1.50), (RX0 + 462, 1060, 2.20); HEL = (RM, 960, .93)
KAM = [(0, 560, 960, 1.0), (.4, 560, 960, 1.0), (T(2) - .5, 2330, 960, 1.0), (T(2) + 1.3,) + HEL, (T(3) - .25, RM, 955, .96), (T(3) + 1.6,) + EDW, (T(4) - .1, RX0 + 560, 890, 1.54), (T(4) + 1.9,) + PAP, (T(6) - .1, RX0 + 325, 888, 1.58), (T(6) + 2.0,) + HEL, (T(7) - .15, RM, 955, .95), (T(7) + 1.8,) + SKA, (T(8) - .1, RX0 + 462, 1060, 2.30), (T(8) + 1.7,) + HEL, (SLUT + .1, RM, 956, .95)]
def kamera(t):
    i = max(k for k in range(len(KAM) - 1) if KAM[k][0] <= t); a, b = KAM[i], KAM[i + 1]; q = (t - a[0]) / (b[0] - a[0]); e = mj(q) if i not in (1,) else None
    if e is None:      # följer pappan, mjukt i början
        p = pappa_x(t) + 130 - 40; e1 = mj((t - a[0]) / 2.2); return a[1] + (max(a[1], p) - a[1]) * e1, 960, 1.
    x0 = a[1] if i != 2 else pappa_x(KAM[2][0]) + 90
    return tuple(u + (v - u) * e for u, v in zip((x0,) + a[2:], b[1:]))

# ---------------------------------------------------------------- en ruta
def rumscen(c, t):
    L = ljus(t); G = gry(t)
    if t < T(2) - 2.4: return
    c.save(); c.rectangle(RX0, RY0, RX1 - RX0, MARK - RY0 + 10); c.clip()
    varm = ((96, 52, 34), (238, 158, 82), (255, 214, 142)); dag = ((120, 124, 132), (232, 214, 186), (255, 244, 214)); s = [mix(a, b, G) for a, b in zip(varm, dag)]; natt = (9, 12, 22)
    c.set_source_rgba(*f01(natt)); c.paint(); g = C.LinearGradient(0, RY0, 0, MARK); g.add_color_stop_rgba(0, *f01(s[0], kl(L))); g.add_color_stop_rgba(.55, *f01(s[1], kl(L))); g.add_color_stop_rgba(1, *f01(mix(s[1], s[0], .5), kl(L))); c.set_source(g); c.paint()
    fx = RX1 - 300      # fönstret, där gryningen kommer in
    sken(c, RM, 1010, 620, s[2], .75 * L * (1 - .5 * G), .5)
    c.rectangle(fx - 104, RY0 + 62, 208, 318); fyll(c, mix(mix((16, 22, 36), (255, 214, 158), L), (255, 246, 220), G)); sken(c, fx, RY0 + 220, 560, (255, 240, 200), .8 * G, .5)
    if G > .01:      # ljuset faller in över bordet
        c.move_to(fx - 100, RY0 + 70); c.line_to(fx + 100, RY0 + 70); c.line_to(RX0 + 760, MARK); c.line_to(RX0 - 60, MARK); c.close_path(); g = C.LinearGradient(fx, RY0, RX0 + 200, MARK); g.add_color_stop_rgba(0, *f01((255, 248, 222), .50 * G)); g.add_color_stop_rgba(1, *f01((255, 240, 200), 0)); c.set_source(g); c.fill()
    c.set_source_surface(LG["rum"], RX0, RY0); c.paint_with_alpha(kl(L + .2))
    VG = mix(BL, mix((128, 70, 42), (136, 120, 106), G), kl(L) * .92)      # det som hänger på väggen är ljusare än människorna
    c.set_source_rgba(*f01(VG)); [c.rectangle(fx - 4 + d, RY0 + 62, 8, 318) for d in (-104, -35, 35, 104)]; [c.rectangle(fx - 106, RY0 + 58 + d, 212, 8) for d in (0, 106, 212, 318)]; c.fill()
    for sg in (-1, 1): kurva(c, [(fx + sg * 84, RY0 + 20, 1), (fx + sg * 170, RY0 + 20, 1), (fx + sg * 176, RY0 + 200), (fx + sg * 168, RY0 + 470, 1), (fx + sg * 118, RY0 + 470, 1), (fx + sg * 138, RY0 + 260), (fx + sg * 96, RY0 + 120)]); c.fill()
    c.rectangle(fx - 190, RY0 + 8, 380, 16); c.fill()
    for x, y, b, h in ((RX0 + 330, RY0 + 96, 116, 146), (RX0 + 494, RY0 + 120, 92, 112)): c.set_line_width(13); c.set_source_rgba(*f01(VG)); c.rectangle(x, y, b, h); c.stroke(); c.save(); c.translate(x + b / 2 - 4, y + h * .84); c.scale(h / 250, h / 250); huvud_man(c) if b > 100 else huvud_flicka(c); c.restore()
    tim = 8 + mj((t - T(3) + .5) / 1.5) + 3.5 * mj((t - T(6)) / 3.); vaggklocka(c, RX0 + 84, RY0 + 170, t, tim, kl(L + .10))
    bx = RX0 + 462; by = BORD + 4; fokus = mj((t - T(7)) / 1.6) * (1 - mj((t - T(8)) / 1.4)); dl = .55 + .45 * kl(L); pulsa = .5 + .5 * math.sin(t * 1.9)
    sken(c, bx, by - 70, 260, GULD, (.30 + .10 * pulsa) * dl, .4)
    m = mj((t - T(4)) / 1.5) * (1 - mj((t - T(6) + .1) / 2.)); sken(c, RX0 + 300, 960, 560, (92, 116, 160), .62 * m, .55)      # kallt ljus bakom pappan i mörkret
    # familjen. Alla sitter bakom bordet
    skr = mj((t - T(3) - .9) / .5) * (1 - mj((t - T(4) - .2) / 1.)); sj = mj((t - T(4) - .5) / 1.6) * (1 - mj((t - T(6) + .1) / 1.8)); an = math.sin(t * 1.7)
    at = lambda f: (1 - mj((t - T(3)) / .6)) * max(0, math.sin(t * 2.1 + f)) ** 3
    c.set_source_rgba(*f01(BL))
    def person(x, y, k, rita, sp=1, lut=0., b=100, sked=0., mot=1.):
        with Vid(c, x, y, k * sp, k):
            byst(c, b, (BORD + 60 - y) / k); arm(c, b * .40, 70, b * .40 + 74, (BORD - 16 - y) / k - 74 * sked, 30)
            with Vid(c, 0, 0, 1, r=lut + .05 * sked): rita(c)
    person(RX0 + 980, 1010 + 2 * an, .98, lambda c: huvud_flicka(c, False, True), -1, -.02 + .05 * skr, 104, at(2.2))
    person(RX0 + 856, 1046 - 2 * an, .90, lambda c: huvud_flicka(c), -1, .04 * an + .05 * skr, 92, at(.7))
    person(RX0 + 750, 1070 + 2 * an, .84, lambda c: huvud_flicka(c, True), -1, .03 - .10 * skr, 88, at(3.6))
    st = abs(math.sin(t * 15.5)) * (.55 + .45 * abs(math.sin(t * 2.3)))      # Edward skakar av skratt
    person(RX0 + 594 + 3 * skr * math.sin(t * 31), 1092 - 24 * skr * st, .88, lambda c: huvud_pojke(c, skr * (.5 + .5 * st)), -1, -.33 * skr - .10 * skr * st, 86, at(5.1))
    sv = .02 * math.sin(t * 2.2) * sj
    person(RX0 + 256 - 8 * sj, 984 + 46 * sj + 2 * an, 1.12, huvud_man, 1, -.02 + .46 * sj + sv, 118, at(0))
    if sj > .02:      # armbågen på bordet och handen mot pannan
        x, y = RX0 + 256 - 8 * sj, 984 + 46 * sj; ex, ey = x + 168, BORD + 6; hx, hy = x + 120 + 30 * (1 - sj), y - 52 + 190 * (1 - sj); c.push_group(); c.set_source_rgba(*f01(BL)); q = math.atan2(hy - ey, hx - ex); nx, ny = -math.sin(q), math.cos(q)
        kurva(c, [(ex - nx * 30, ey - ny * 30, 1), (ex + (hx - ex) * .45 - nx * 25, ey + (hy - ey) * .45 - ny * 25), (hx - nx * 14, hy - ny * 14), (hx + nx * 14, hy + ny * 14), (ex + (hx - ex) * .45 + nx * 22, ey + (hy - ey) * .45 + ny * 22), (ex + nx * 30, ey + ny * 30, 1)]); c.fill()
        c.move_to(x + 60, y + 90); c.line_to(ex - 10, ey - 20); c.set_line_width(56); c.set_line_cap(1); c.stroke(); kurva(c, [(hx - 16, hy + 14), (hx - 22, hy - 10), (hx - 34, hy - 34), (hx - 44, hy - 48), (hx - 30, hy - 54), (hx - 12, hy - 42), (hx + 8, hy - 26), (hx + 18, hy), (hx + 14, hy + 16)]); c.fill(); c.pop_group_to_source(); c.paint_with_alpha(kl(sj * 2))
    # bordet, skålen och allt på det
    
    if fokus > .01: c.set_source_rgba(*f01((8, 10, 18), .84 * fokus)); c.rectangle(RX0 - 50, RY0 - 50, 1300, 1000); c.fill(); sken(c, bx, by - 70, 330, GULD, .62 * fokus, .4)
    for i, (dx, h, b, l) in enumerate(((-58, 66, 38, -.42), (58, 68, 39, .40), (-32, 88, 42, -.20), (34, 92, 43, .18), (0, 108, 47, .02))): svamp(c, bx + dx, by - 30, h, b, l + .015 * math.sin(t * 1.6 + i), dl)
    c.set_source_rgba(*f01(BL)); kurva(c, [(bx - 100, by - 46, 1), (bx + 100, by - 46, 1), (bx + 86, by - 14), (bx + 44, by + 4, 1), (bx - 44, by + 4, 1), (bx - 86, by - 14)]); c.fill()
    for i, (dx, h, b, l) in enumerate(((-44, 44, 36, -.5), (46, 46, 36, .5), (2, 52, 40, 0.))): svamp(c, bx + dx, by - 34, h, b, l, dl)
    c.set_source_rgba(*f01(BL)); kurva(c, [(bx - 104, by - 46, 1), (bx - 50, by - 37), (bx, by - 34), (bx + 50, by - 37), (bx + 104, by - 46, 1), (bx + 90, by - 12), (bx + 44, by + 6, 1), (bx - 44, by + 6, 1), (bx - 90, by - 12)]); c.fill()
    for x in (RX0 + 640, RX0 + 766, RX0 + 890): kurva(c, [(x - 30, by - 36, 1), (x + 30, by - 36, 1), (x + 22, by - 6), (x, by + 2), (x - 22, by - 6)]); c.fill(); c.arc(x + 32, by - 22, 9, 0, 7); c.set_line_width(5); c.stroke()
    c.set_source_rgba(*f01(BL)); c.rectangle(RX0 - 10, BORD, RX1 - RX0 + 20, 26); c.fill(); kurva(c, [(RX0 + 60, BORD + 20, 1)] + [(RX0 + 60 + i * 96, BORD + (96 if i % 2 else 84)) for i in range(11)] + [(RX1 - 40, BORD + 20, 1)]); c.fill(); [(c.rectangle(RX0 + q, BORD + 20, 30, 220), c.fill()) for q in (110, RX1 - RX0 - 150)]
    c.restore()
def ruta(t):
    su = C.ImageSurface(C.FORMAT_RGB24, W, H); c = C.Context(su); cx, cy, z = kamera(t); c.set_source_surface(LG["him"], 0, YO); c.paint(); c.rectangle(0, 0, W, YO + 1); fyll(c, (18, 30, 50))
    def plan(p, f):
        c.save(); c.translate(W / 2, 960 + YO); zz = 1 + (z - 1) * p; c.scale(zz, zz); c.translate(-W / 2 - (cx - W / 2) * p, -960 - (cy - 960) * p); f(); c.restore()
    plan(.12, lambda: (c.set_source_surface(LG["s1"], -300, 0), c.paint())); plan(.30, lambda: (c.set_source_surface(LG["s2"], -260, 0), c.paint()))
    g = C.LinearGradient(0, 1050 + YO, 0, MARK + YO); g.add_color_stop_rgba(0, 1, .86, .66, 0); g.add_color_stop_rgba(1, 1, .86, .66, .42); c.set_source(g); c.rectangle(0, 1050 + YO, W, MARK - 1050); c.fill()
    def nara():
        if cx < HX0 + 700: 
            c.set_source_surface(LG["park"], -200, 0); c.paint(); [sken(c, x, MARK - 90, 230, GULD, .34 + .06 * math.sin(t * 2 + x), .4) for x in (700, 760, 890)]; c.set_source_surface(LG["mark"], -40, 0); c.paint()
        for i, (x, h, b, l) in enumerate(((690, 110, 50, .10), (752, 150, 62, -.06), (812, 96, 46, .14), (904, 124, 54, -.10))):
            svamp(c, x, MARK + 10, h, b, l + .02 * math.sin(t * 1.5 + i))
        rumscen(c, t); c.set_source_surface(LG["hus"], HX0, 0); c.paint()
        if cx > HX0 + 400: c.rectangle(HX0 - 20, MARK, 2400, 900); fyll(c, BL); c.rectangle(HX0 + 180, -900, 2400, 1160); fyll(c, BL); c.rectangle(HX1 - 4, 200, 1400, 2000); fyll(c, BL)
        px = pappa_x(t); inne = mj((t - GA1 + .25) / .5)
        oppn = mj((t - GA1 + 1.5) / .7) * (1 - mj((t - GA1 - .5) / .6))      # dörren lyser när han kommer hem
        if oppn > .01: kurva(c, [(DORR - 86, MARK, 1), (DORR - 86, MARK - 414, 1), (DORR + 86, MARK - 414, 1), (DORR + 86, MARK, 1)]); fyll(c, (255, 190, 104), oppn); sken(c, DORR, MARK - 200, 420, (255, 196, 110), .35 * oppn)
        if inne < 1:
            c.push_group(); pappa(c, px, t); c.pop_group_to_source(); c.paint_with_alpha(1 - inne)
            if inne > 0: pass
    plan(1., nara)
    g = C.LinearGradient(0, 0, 0, 720); g.add_color_stop_rgba(0, *f01((8, 12, 22), .66)); g.add_color_stop_rgba(.6, *f01((8, 12, 22), .34)); g.add_color_stop_rgba(1, *f01((8, 12, 22), 0)); c.set_source(g); c.paint(); text(c, t); su.flush()
    return cv2.cvtColor(np.frombuffer(su.get_data(), np.uint8).reshape(H, su.get_stride() // 4, 4)[:, :W], cv2.COLOR_BGRA2BGR)
def pappa(c, x, t):
    """pappan på väg hem med korgen"""
    v = (x - FX0) / 306.; g = kl((t - GA0) / .9); fas = v; dy = -7 * abs(math.sin(2 * math.pi * fas)) * g; hy = MARK - 268 + dy; stil = 1 - g
    c.set_source_rgba(*f01(BL))
    if g < .02: ben2 = ((.12, 1), (.46, 1))
    for d in (.5, 0.): ben(c, x, hy, (fas + d + .30) if g > 0 else (.20 if d else .36))
    lut = .05 * g + (1 - g) * .0
    with Vid(c, x, hy, 1, r=lut):
        kurva(c, [(-20, -262), (16, -266), (44, -232), (52, -150), (44, -70), (50, 10), (20, 34), (-16, 30), (-44, 70), (-92, 128), (-112, 120), (-84, 40), (-66, -40), (-62, -140), (-50, -230)]); c.fill()      # frack med skört
        nick = .16 * (1 - g) * (1 - .5 * kl(t / 1.5))
        with Vid(c, 0, -250, .86, r=nick - .03):
            huvud_man(c); kurva(c, [(-82, -138, 1), (-40, -152), (40, -154), (86, -136, 1), (40, -140), (-40, -138)]); c.fill(); kurva(c, [(-50, -146, 1), (-44, -196), (-46, -226, 1), (44, -228, 1), (41, -196), (48, -146, 1)]); c.fill()      # hög hatt
        sv = .22 * math.sin(2 * math.pi * fas) * g; hx, hh = 78 + 20 * sv, -56 - 6 * g; c.set_line_cap(1); c.set_line_join(1); c.set_line_width(34); c.move_to(4, -222); c.curve_to(8, -150, 20, -120, 34, -108); c.line_to(hx, hh); c.stroke(); c.arc(hx, hh, 17, 0, 7); c.fill()
        with Vid(c, hx, hh, .92, r=-.5 * sv): sken(c, 0, 60, 150, GULD, .40, .4); korg(c, 0, 122, t)
# ---------------------------------------------------------------- texten: en mening i taget, samma plats, samma storlek
RADER = [(0, T(1) - .15, ("Han trodde att det", "var *vanlig svamp*")), (T(1), T(2) - .15, ("En morgon i London *1799*", "tog han hem den")), (T(2) + .1, T(3) - .15, ("Fyra av hans barn", "åt med honom")), (T(3) + .1, T(4) - .15, ("En timme senare kunde", "*Edward* inte sluta skratta")),
         (T(4) + .2, T(5) - .1, ("Sen blev allt *svart*", "för pappan")), (T(5) + .1, T(6) - .1, ("Han var säker på", "att han skulle dö")), (T(6) + .3, T(7) - .15, ("Men alla fem", "*överlevde*")), (T(7) + .2, T(8) - .1, ("Troligen *toppslätskivling*", "narkotika i Sverige idag")), (T(8) + .95, 99, ("Hade du ätit svampen", "*din pappa* plockat?"))]
TX = {}
def rad(delar, st):
    if (delar, st) not in TX:
        F = tt(st, 800); D = [(q.strip("*"), GULD if q[0] == "*" else VIT) for q in __import__("re").findall(r"\*[^*]+\*|[^*]+", delar)]; b = int(sum(F.getlength(q) for q, _ in D)) + 30; a, d = F.getmetrics(); im = Image.new("RGBA", (b, a + d + 20), (0, 0, 0, 0)); dr = ImageDraw.Draw(im); x = 15
        for q, f in D: dr.text((x, 10), q, font=F, fill=f + (255,)); x += F.getlength(q)
        TX[(delar, st)] = (surf(im), b, a + d + 20)
    return TX[(delar, st)]
def text(c, t):
    for t0, t1, rr in RADER:
        a = (1. if t0 == 0 else mj((t - t0) / .45)) * (1 - mj((t - t1 + .35) / .35))
        if a < .004: continue
        st = 88
        while max(rad(q, st)[1] for q in rr) > 950: st -= 2
        for i, q in enumerate(rr): s, b, h = rad(q, st); c.set_source_surface(s, (W - b) / 2 - 20, 330 + i * st * 1.20 + 10 * (1 - (1. if t0 == 0 else mj((t - t0) / .45)))); c.paint_with_alpha(a)
    a = mj((t - T(8) - 1.5) / .6)
    if a > 0:
        if "logga" not in TX: im = Image.new("RGBA", (520, 110), (0, 0, 0, 0)); logo(ImageDraw.Draw(im), im, 10, 24, 46, CREAM, FL_CREAM); im = im.crop(im.getbbox()); TX["logga"] = (surf(im), im.width, im.height)
        s, b, h = TX["logga"]; c.set_source_surface(s, (W - b) / 2 - 20, 240); c.paint_with_alpha(a)
def _del(a):
    n0, n1, f = a; bygg(); q = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-threads", "1", f], stdin=subprocess.PIPE)
    for n in range(n0, n1): q.stdin.write(ruta(n / FPS).tobytes())
    q.stdin.close(); assert q.wait() == 0; return f
if __name__ == "__main__":
    if mal.endswith(".jpg"):
        bygg(); I = [cv2.resize(ruta(float(q)), (STOR, STOR * 16 // 9), interpolation=cv2.INTER_AREA) for q in sys.argv[2].split(",")]; n = 5; I += [I[0] * 0] * (-len(I) % n); cv2.imwrite(mal, np.vstack([np.hstack(I[k:k + n]) for k in range(0, len(I), n)]))
    else:
        import tempfile; from multiprocessing import Pool; sys.path.insert(0, HAR); import ljud; N = round(SLUT * FPS); m = tempfile.mkdtemp(); g = np.linspace(0, N, 7).round().astype(int)
        with Pool(2) as p: D = p.map(_del, [(int(g[i]), int(g[i + 1]), f"{m}/{i}.mp4") for i in range(6)], chunksize=1)
        open(m + "/l.txt", "w").write("".join(f"file '{q}'\n" for q in D)); ljud.skriv(m + "/m.wav"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", m + "/l.txt", "-i", m + "/m.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-t", str(SLUT), "-movflags", "+faststart", mal], check=True); print("klar", mal)
