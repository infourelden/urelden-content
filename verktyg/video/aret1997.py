"""Animerad video, prov 1: Svampen i din skog blev narkotika först 1997 (samma fakta som p5_aret1997).
python3 verktyg/video/aret1997.py ut.mp4            hela filmen
python3 verktyg/video/aret1997.py --stillbilder d/  kontrollbilder"""
import sys, os, math, random, subprocess
ROT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROT); sys.path.insert(0, "verktyg")
import numpy as np, cairocffi as C, cv2
from PIL import Image, ImageDraw
from stilar import tt, mono
from notes_render import logo, FL_CREAM
W, H, FPS = 1080, 1920, 30
CREAM = (245, 236, 215); RED = (222, 52, 42); GOLD = (255, 194, 61); VIT = (255, 255, 255)
# scenernas starttider
T1, T2, T3, T4, T5, SLUT = 0.0, 3.3, 6.9, 11.6, 15.6, 19.2
STAMP = T2 + 1.55
STAPLAR = [T3 + .75 + i * .42 for i in range(4)]; GULD, KOPT = T4 + 1.35, T4 + 1.9
ROST = os.environ.get("ROST")   # mapp med 1.wav till 7.wav från rost.py: ger versionen med uppläst text
if ROST:
    T1, T2, T3, T4, T5, SLUT = 0.0, 4.4, 8.4, 17.0, 23.1, 27.4
    STAMP = 6.75; STAPLAR = [9.4, 11.4, 12.6, 15.2]; GULD, KOPT = T4 + 1.5, T4 + 3.5
    REPLIK = [.12, 4.5, 8.5, 14.2, 17.05, 20.45, 23.3]
ROLL = 1.0 if ROST else STAMP - T2 - .1; TEXT2 = T2 + 1.05 if ROST else STAMP + .12
rnd = random.Random(7)

def f01(c, a=1.0): return tuple(x / 255 for x in c) + (a,)
def kl(x, a=0.0, b=1.0): return max(a, min(b, x))
def ut(x): x = kl(x); return 1 - (1 - x) ** 3
def inut(x): x = kl(x); return x * x * (3 - 2 * x)
def fjader(x):
    if x <= 0: return 0.0
    return 1 - math.exp(-6.5 * x) * math.cos(9.5 * x)

def surf(im):
    a = np.asarray(im.convert("RGBA")).astype(np.uint16)
    al = a[..., 3:4]; rgb = a[..., :3] * al // 255
    b = np.dstack([rgb[..., 2], rgb[..., 1], rgb[..., 0], a[..., 3]]).astype(np.uint8).copy()
    h, w = b.shape[:2]
    s = C.ImageSurface(C.FORMAT_ARGB32, w, h); st = s.get_stride()
    buf = np.frombuffer(s.get_data(), np.uint8).reshape(h, st); buf[:, :w * 4] = b.reshape(h, w * 4); s.mark_dirty()
    return s

def rad(delar, font, pad=14):
    """En textrad. delar = [(text, färg, ruta)]"""
    asc, desc = font.getmetrics(); b = sum(font.getlength(t) for t, _, _ in delar)
    im = Image.new("RGBA", (int(b) + 2 * pad + 8, asc + desc + 2 * pad), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = pad
    for t, c, ruta in delar:
        l = font.getlength(t)
        if ruta: d.rounded_rectangle((x - 12, pad + asc * .16, x + font.getlength(t.rstrip()) + 12, pad + asc + desc * .85), 14, fill=ruta + (255,))
        d.text((x, pad), t, font=font, fill=c + (255,)); x += l
    return surf(im), im.width, im.height, pad

def lagg(ctx, sp, x, y, a=1.0, s=1.0, rot=0.0, mitt=False):
    if a <= 0.003: return
    su, w, h, pad = sp; ctx.save()
    if mitt: ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s); ctx.translate(-w / 2, -h / 2)
    else: ctx.translate(x - pad, y - pad); ctx.translate(0, h / 2); ctx.scale(s, s); ctx.translate(0, -h / 2)
    ctx.set_source_surface(su, 0, 0); ctx.paint_with_alpha(kl(a)); ctx.restore()

def svamp(ctx, x, y, h, bredd, farg=(226, 196, 142), vax=1.0, sway=0.0, a=1.0, glod=0.0):
    """Smal svamp med klockformad hatt. y = marken, h = full höjd."""
    if vax <= 0.01: return
    hh = h * vax; b = bredd * (0.35 + 0.65 * min(vax, 1.15)); tx = x + sway * hh * .12; topp = y - hh; hatt = b * 1.12
    if hatt > hh * .8: hatt = hh * .8
    ctx.save()
    if glod > 0:
        g = C.RadialGradient(tx, topp + hatt * .5, 4, tx, topp + hatt * .5, b * 2.3)
        g.add_color_stop_rgba(0, *f01(GOLD, .34 * glod * a)); g.add_color_stop_rgba(1, *f01(GOLD, 0)); ctx.set_source(g); ctx.arc(tx, topp + hatt * .5, b * 2.3, 0, 7); ctx.fill()
    s = max(3.0, b * .075)
    ctx.move_to(x - s * 1.25, y + 4); ctx.curve_to(x - s + sway * 26, y - hh * .4, tx - s * 1.6, topp + hh * .5, tx - s * .8, topp + hatt * .7)
    ctx.line_to(tx + s * .8, topp + hatt * .7); ctx.curve_to(tx + s * .5, topp + hh * .5, x + s + sway * 26, y - hh * .4, x + s * 1.25, y + 4); ctx.close_path()
    g = C.LinearGradient(x - s * 1.4, 0, x + s * 1.4, 0)
    g.add_color_stop_rgba(0, *f01(tuple(int(c * .95) for c in CREAM), a)); g.add_color_stop_rgba(1, *f01((142, 116, 84), a)); ctx.set_source(g); ctx.fill()
    ctx.translate(tx, topp); ctx.rotate(sway * .10)
    # undersidan
    ctx.save(); ctx.translate(0, hatt * .93); ctx.scale(1, .17); ctx.arc(0, 0, b * .5, 0, 7); ctx.restore(); ctx.set_source_rgba(*f01((66, 44, 34), a)); ctx.fill()
    # hatten
    ctx.move_to(-b * .5, hatt * .95); ctx.curve_to(-b * .48, hatt * .52, -b * .25, hatt * .17, -b * .07, hatt * .09)
    ctx.curve_to(-b * .045, -hatt * .03, b * .045, -hatt * .03, b * .07, hatt * .09); ctx.curve_to(b * .25, hatt * .17, b * .48, hatt * .52, b * .5, hatt * .95)
    ctx.curve_to(b * .3, hatt * 1.05, -b * .3, hatt * 1.05, -b * .5, hatt * .95); ctx.close_path(); kont = ctx.copy_path()
    g = C.LinearGradient(-b * .5, 0, b * .5, hatt * .4)
    g.add_color_stop_rgba(0, *f01(tuple(min(255, int(c * 1.1)) for c in farg), a)); g.add_color_stop_rgba(.55, *f01(farg, a)); g.add_color_stop_rgba(1, *f01(tuple(int(c * .5) for c in farg), a))
    ctx.set_source(g); ctx.fill()
    ctx.save(); ctx.append_path(kont); ctx.clip(); ctx.set_line_width(max(1.0, b * .009))
    for i in range(-5, 6):
        ctx.set_source_rgba(*f01((78, 50, 32), .26 * a)); ctx.move_to(i * b * .012, hatt * .1); ctx.curve_to(i * b * .05, hatt * .4, i * b * .085, hatt * .7, i * b * .096, hatt * 1.05); ctx.stroke()
    ctx.restore(); ctx.restore()

def lager(bredd, rita, hojd=H):
    s = C.ImageSurface(C.FORMAT_ARGB32, bredd, hojd); rita(C.Context(s)); return s

def himmel():
    def r(c):
        g = C.LinearGradient(0, 0, 0, H)
        for p, f in ((0, (9, 20, 27)), (.45, (20, 46, 50)), (.75, (38, 72, 66)), (1, (10, 20, 18))): g.add_color_stop_rgba(p, *f01(f))
        c.set_source(g); c.paint()
        g = C.RadialGradient(700, 800, 40, 700, 800, 700); g.add_color_stop_rgba(0, *f01(CREAM, .26)); g.add_color_stop_rgba(.3, *f01((170, 200, 180), .15)); g.add_color_stop_rgba(1, *f01(CREAM, 0)); c.set_source(g); c.paint()
    return lager(W, r)

def skog(bredd, farg, n, hmin, hmax, bas, seed):
    R = random.Random(seed)
    def r(c):
        c.set_source_rgba(*f01(farg))
        for i in range(n):
            x = (i + R.uniform(.1, .9)) * bredd / n; h = R.uniform(hmin, hmax); b = h * R.uniform(.15, .2); y0 = bas + 60
            c.rectangle(x - b * .06, y0 - h * .4, b * .12, h * .4 + 400); c.fill()
            v = 9
            for k in range(v):
                y = y0 - h + k * h * .86 / v; bb = b * (.22 + .78 * (k + 1) / v)
                c.move_to(x, y - h * .05); c.curve_to(x + bb * .3, y + h * .06, x + bb * .7, y + h * .10, x + bb, y + h * .145)
                c.curve_to(x + bb * .4, y + h * .125, x - bb * .4, y + h * .125, x - bb, y + h * .145); c.curve_to(x - bb * .7, y + h * .10, x - bb * .3, y + h * .06, x, y - h * .05); c.fill()
        c.move_to(0, H)
        for x in range(0, bredd + 40, 40): c.line_to(x, bas + 34 + 14 * math.sin(x / 170 + seed) + 6 * math.sin(x / 61))
        c.line_to(bredd, H); c.fill()
    return lager(bredd, r)

MARK = 1360
def mark():
    bredd = 4 * W + 300; R = random.Random(3)
    def r(c):
        c.move_to(0, H); c.line_to(0, MARK)
        for x in range(0, bredd + 60, 60): c.line_to(x, MARK + 9 * math.sin(x / 210) + 5 * math.sin(x / 73))
        c.line_to(bredd, H); c.close_path()
        g = C.LinearGradient(0, MARK - 20, 0, H); g.add_color_stop_rgba(0, *f01((22, 38, 27))); g.add_color_stop_rgba(.35, *f01((11, 20, 15))); g.add_color_stop_rgba(1, *f01((5, 9, 8))); c.set_source(g); c.fill()
        for _ in range(2600):
            x = R.uniform(0, bredd); y = MARK + 9 * math.sin(x / 210) + 5 * math.sin(x / 73) + R.uniform(2, 34); h = R.uniform(18, 62); l = R.uniform(-14, 14); k = R.uniform(.6, 1.35)
            c.set_source_rgba(*f01((int(34 * k), int(62 * k), int(40 * k)), .9)); c.move_to(x - 2.4, y); c.curve_to(x - 1, y - h * .5, x + l * .4, y - h * .8, x + l, y - h); c.curve_to(x + l * .5 + 2, y - h * .7, x + 2.4, y - h * .4, x + 2.4, y); c.fill()
    return lager(bredd, r)

def dimma():
    b = np.zeros((H // 4, (W + 900) // 4), np.uint8); R = random.Random(5)
    for _ in range(38): cv2.ellipse(b, (R.randint(0, b.shape[1]), R.randint(int(900 / 4), int(1330 / 4))), (R.randint(50, 130), R.randint(8, 20)), 0, 0, 360, R.randint(40, 100), -1)
    b = cv2.resize(cv2.GaussianBlur(b, (0, 0), 16), (W + 900, H), interpolation=cv2.INTER_CUBIC)
    im = np.zeros(b.shape + (4,), np.uint8); im[..., 0], im[..., 1], im[..., 2], im[..., 3] = 176, 204, 192, (b * .62).astype(np.uint8)
    return surf(Image.fromarray(im))

def stampel():
    f = tt(118, 900); t = "NARKOTIKA"; w = int(f.getlength(t)) + 90; h = 210
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((8, 8, w - 9, h - 9), 18, outline=RED + (255,), width=13); a, ds = f.getmetrics(); d.text((45, (h - a - ds) / 2), t, font=f, fill=RED + (255,))
    br = np.random.default_rng(2).random((h // 2, w // 2)).astype(np.float32); br = cv2.resize(cv2.GaussianBlur(br, (0, 0), .8), (w, h))
    A = np.asarray(im).copy(); A[..., 3] = (A[..., 3] * np.where(br < .36, .35, 1)).astype(np.uint8); return surf(Image.fromarray(A)), w, h, 0

def logga():
    im = Image.new("RGBA", (520, 110), (0, 0, 0, 0)); d = ImageDraw.Draw(im); logo(d, im, 10, 24, 52, CREAM, FL_CREAM)
    im = im.crop(im.getbbox()); return surf(im), im.width, im.height, 0

L = dict(himmel=himmel(), fjarran=skog(W + 700, (24, 52, 52), 17, 520, 860, 1190, 11), mellan=skog(W + 1400, (15, 35, 34), 14, 760, 1240, 1230, 12), nara=skog(W + 2300, (8, 19, 18), 9, 1250, 1750, 1330, 14), mark=mark(), dimma=dimma())
rub, sm = tt(112, 900), tt(56, 700); mb, ar_, tal_ = tt(66, 800), tt(46, 700), tt(84, 900)
HOOK = [rad([("Svampen i", VIT, None)], rub), rad([("din skog blev", VIT, None)], rub), rad([("narkotika", VIT, RED)], rub), rad([("först 1997", VIT, None)], rub)]
S2T = [rad([("Då hamnar toppslätskivlingen", VIT, None)], sm), rad([("på ", VIT, None), ("narkotikalistan", GOLD, None)], sm)]
S3T = [rad([("Frågor om magiska svampar", VIT, None)], mb), rad([("till ", VIT, None), ("Giftinformationscentralen", GOLD, None)], tt(62, 800))]
S4T = [rad([("Bara ", VIT, None), ("4 av 21", GOLD, None)], tt(104, 900)), rad([("användare hade plockat själva", VIT, None)], tt(59, 800))]
S4B = [rad([("De flesta hade  ", VIT, None), ("köpt på nätet", VIT, RED)], tt(60, 800))]
S5T = [rad([("Hade ", VIT, None), ("kunskap", GOLD, None)], tt(100, 900)), rad([("hjälpt mer än", VIT, None)], tt(100, 900)), rad([("ett förbud?", VIT, None)], tt(100, 900))]
KOM = rad([("Skriv vad du tror", CREAM, None)], tt(52, 700)); KALLA = rad([("Svampen är fortfarande narkotika i Sverige", CREAM, None)], tt(34, 600)); KALLA2 = rad([("Källa: Läkartidningen 1999", (190, 205, 195), None)], tt(30, 500))
AR = {y: rad([(str(y), VIT, None)], tt(250, 900)) for y in range(1988, 1998)}; AR97 = rad([("1997", RED, None)], tt(250, 900))
STP, LOG = stampel(), logga()
DATA = [(1995, 22), (1996, 21), (1997, 39), (1998, 96)]
SIFF = {n: rad([(str(n), GOLD if n >= 60 else VIT, None)], tal_) for n in range(0, 97)}; ARTAL = [rad([(str(a), CREAM, None)], ar_) for a, _ in DATA]
SPORER = [(rnd.uniform(0, W), rnd.uniform(200, 1700), rnd.uniform(1.5, 4.5), rnd.uniform(8, 30), rnd.uniform(0, 6)) for _ in range(70)]
KLUNGA = [(250, 300, 118, .25), (410, 410, 150, .10), (650, 545, 205, 0.0), (830, 380, 140, .18), (950, 230, 96, .32), (120, 200, 84, .38)]

def kam(t):
    x = 0.0
    for start, mal in ((T3 - .35, 1), (T4 - .35, 2), (T5 - .35, 3)): x += W * inut((t - start) / .8)
    return x

def textrader(ctx, rader, x, y, dy, t, start, slut, steg=.09, mitt=False):
    for i, r in enumerate(rader):
        a = ut((t - start - i * steg) / .22) * (1 - inut((t - slut) / .25)); s = .86 + .14 * fjader((t - start - i * steg) / .5)
        if mitt: lagg(ctx, r, x, y + i * dy + (1 - a) * 18, a, s, mitt=True)
        else: lagg(ctx, r, x, y + i * dy + (1 - a) * 18, a, s)

def bild(t):
    s = C.ImageSurface(C.FORMAT_RGB24, W, H); c = C.Context(s); k = kam(t); c.save()
    if t >= STAMP and t < STAMP + .45:
        q = (1 - (t - STAMP) / .45) ** 2 * 24; c.translate(q * math.sin(t * 95), q * math.cos(t * 81))
    zoom = 1 + .035 * inut(t / T2) + .10 * inut((t - T2) / 1.4) - .135 * inut((t - T3 + .35) / .8)
    c.set_source_surface(L["himmel"], 0, 0); c.paint(); c.translate(640, 1150); c.scale(zoom, zoom); c.translate(-640, -1150)
    for n, p, d in (("fjarran", .13, .8), ("mellan", .30, .3)):
        c.set_source_surface(L[n], -k * p - 60, 0); c.paint(); c.set_source_surface(L["dimma"], -260 + 90 * math.sin(t * .22 + d) - k * .1, 0); c.paint_with_alpha(d)
    c.set_source_surface(L["nara"], -k * .55 - 80, 0); c.paint_with_alpha(.96)
    for x, y, r, v, f in SPORER:
        yy = (y - v * t * 1.6) % 1500 + 150; xx = (x + 26 * math.sin(t * .7 + f) - k * .4) % W
        c.arc(xx, yy, r, 0, 7); c.set_source_rgba(*f01((255, 232, 170), .20 + .16 * math.sin(t * 1.6 + f))); c.fill()
    sw = lambda f: .28 * math.sin(t * 1.25 + f)
    if k < W * 1.05:   # scen 1 och 2, svampklungan
        for i, (x, h, b, dr) in enumerate(KLUNGA):
            svamp(c, x - k, MARK + 16, h, b, vax=.30 + .70 * fjader((t - dr) / 1.15), sway=sw(i * 1.3), glod=.9 if i == 2 else .35)
    if 0 < k < 2 * W:  # scen 3, staplarna är svampar
        for i, (ar, n) in enumerate(DATA):
            x = W + 165 + i * 218; t0 = STAPLAR[i]; v = fjader((t - t0) / 1.0); hg = n / 96 * 690
            svamp(c, x - k, MARK + 16, hg, 62 + n * 1.12, farg=(236, 150, 66) if n == 96 else (226, 196, 142), vax=v, sway=sw(i) * .45, glod=1.0 if n == 96 else .3)
            if t > t0:
                m = min(n, int(round(n * ut((t - t0) / .8)))); lagg(c, SIFF[m], x - k, MARK + 16 - hg * v - 62, ut((t - t0) / .2), mitt=True)
    if k > W * 1.0:    # scen 4, 21 svampar
        for i in range(21):
            r, kol = divmod(i, 7); x = 2 * W + 146 + kol * 118; y = 890 + r * 200; t0 = T4 + .55 + i * .035; gul = i in (3, 8, 12, 19); tg = kl((t - GULD) / .35)
            f = tuple(int(a + (b - a) * tg) for a, b in zip((196, 176, 140), GOLD if gul else (92, 98, 90)))
            svamp(c, x - k, y, 146, 74, farg=f, vax=fjader((t - t0) / .7) * (1 + (.12 * math.sin(math.pi * tg) if gul else 0)), sway=sw(i * .8) * .5, glod=tg if gul else 0)
    c.set_source_surface(L["mark"], -k, 0); c.paint()
    for i, sp in enumerate(ARTAL):
        x = W + 165 + i * 218 - k
        if -200 < x < W + 200: lagg(c, sp, x, MARK + 76, ut((t - STAPLAR[i] + .15) / .3), mitt=True)
    if t >= STAMP - .12 and k < W:
        q = kl((t - STAMP + .12) / .12); lagg(c, STP, 560 - k, 985, q, 2.5 - 1.5 * q ** 2, -.16, True)
    c.restore()
    # mörkare bakom texten så att den alltid går att läsa
    g = C.LinearGradient(0, 0, 0, 1050); g.add_color_stop_rgba(0, .02, .04, .05, .74); g.add_color_stop_rgba(.55, .02, .04, .05, .46); g.add_color_stop_rgba(1, .02, .04, .05, 0); c.set_source(g); c.paint()
    if t >= T5 - .2: c.set_source_rgba(.02, .05, .05, .50 * inut((t - T5 + .2) / .5)); c.paint()
    if t >= T5 - .4:
        for i, (x, h, bb) in enumerate(((800, 400, 160), (655, 215, 88), (905, 170, 70))): svamp(c, 3 * W + x - k, MARK + 6, h, bb, vax=fjader((t - T5 - .25 - i * .14) / 1.1), sway=sw(i * 1.7), glod=.9 if i == 0 else .3)
        c.set_source_surface(L["mark"], -k, 0); c.paint_with_alpha(.75)
    # texterna
    for i, r in enumerate(HOOK):
        a = 1 - inut((t - T2 + .15) / .2); p = fjader((t + .30 - i * .10) / .5); lagg(c, r, 80, 310 + i * 124, a, .9 + .1 * p)
    if T2 - .05 <= t < T3:
        ar = 1988 + 9 * ut((t - T2) / ROLL); y = min(1997, int(ar + .02)); a = ut((t - T2) / .2) * (1 - inut((t - T3 + .45) / .25))
        lagg(c, AR97 if t >= STAMP - .12 else AR[y], 366, 440, a, 1 + .14 * (1 - ut((t - STAMP + .12) / .3)) * (t >= STAMP - .12), mitt=True); textrader(c, S2T, 80, 590, 72, t, TEXT2, T3 - .45)
    textrader(c, S3T, 80, 310, 80, t, T3 + .1, T4 - .4); textrader(c, S4T[:1], 80, 330, 0, t, T4 + .1, T5 - .4); textrader(c, S4T[1:], 80, 470, 0, t, T4 + .25, T5 - .4); textrader(c, S4B, 80, 610, 0, t, KOPT, T5 - .4)
    textrader(c, S5T, 80, 560, 120, t, T5 + .1, 99, .16); textrader(c, [KOM], 80, 960, 0, t, T5 + .95, 99)
    if t > T5 + .5: lagg(c, LOG, 80, 330, inut((t - T5 - .5) / .5)); lagg(c, KALLA, 80, 1382, inut((t - T5 - .8) / .5)); lagg(c, KALLA2, 80, 1428, inut((t - T5 - .8) / .5))
    s.flush(); return cv2.add(cv2.cvtColor(np.frombuffer(s.get_data(), np.uint8).reshape(H, s.get_stride() // 4, 4)[:, :W], cv2.COLOR_BGRA2BGR), KORN)

KORN = cv2.merge([np.random.default_rng(9).integers(0, 5, (H, W), dtype=np.uint8)] * 3)  # döljer ränder i mörka toningar

def ljud(fil):
    sr = 44100; n = int(SLUT * sr); t = np.arange(n) / sr; ut_ = np.zeros((n, 2)); R = np.random.default_rng(1)
    for ack, a, b in (((110, 164.8, 220, 261.6), 0, T3 + .3), ((87.3, 130.8, 220, 261.6), T3 - .5, T4 + .4), ((98, 146.8, 196, 246.9), T4 - .4, T5 + .4), ((110, 164.8, 220, 329.6), T5 - .4, SLUT + 1)):
        e = np.clip((t - a) / 1.2, 0, 1) * np.clip((b - t) / 1.2, 0, 1)
        for i, f in enumerate(ack):
            for d, kan in ((-.35, 0), (.35, 1)): ut_[:, kan] += e * .042 / (1 + i * .25) * (np.sin(2 * np.pi * (f + d) * t + i) + .32 * np.sin(4 * np.pi * (f + d) * t)) * (1 + .22 * np.sin(2 * np.pi * .21 * t + i))
    def lagg_(s, vid, v=1.0, pan=0.0):
        i = int(vid * sr); s = s[:max(0, n - i)]; ut_[i:i + len(s), 0] += s * v * (1 - pan); ut_[i:i + len(s), 1] += s * v * (1 + pan)
    def ton(f, l, d): x = np.arange(int(l * sr)) / sr; return np.sin(2 * np.pi * f * x) * np.exp(-x * d) * np.clip(x / .004, 0, 1)
    def duns(): x = np.arange(int(.7 * sr)) / sr; return np.sin(2 * np.pi * (46 * x + 9 * (1 - np.exp(-x * 26)))) * np.exp(-x * 7) + .5 * R.standard_normal(len(x)) * np.exp(-x * 55)
    def sus(l=1.3):  # mjukt vinddrag: brus bara i låga register, mjuk in- och uttoning, ingen skarp diskant
        m = int(l * sr); F = np.fft.rfft(R.standard_normal(m)); fr = np.fft.rfftfreq(m, 1 / sr)
        b = np.fft.irfft(F * np.exp(-(np.log2(np.maximum(fr, 1) / 260) / .8) ** 2), m); x = np.linspace(0, 1, m)
        return b / np.abs(b).max() * np.sin(np.pi * x) ** 3
    lagg_(duns(), 0, .35)
    for i, (x, h, b, d) in enumerate(KLUNGA): lagg_(ton(330 + 1000 * (1 - h / 700) * .5, .5, 9), d + .05, .07, (x - 540) / 900)
    p = -1
    for i in range(int(ROLL * 200) + 10):
        q = i / 200; ar = int(1988 + 9 * ut(q / ROLL) + .02)
        if ar != p and ar <= 1997: lagg_(ton(1500, .06, 90), T2 + q, .12)
        p = ar
    lagg_(duns(), STAMP - .01, .95)
    for a in (T3, T4, T5): lagg_(sus(), a - .6, .16)
    for i, (_, m) in enumerate(DATA): lagg_(ton(196 * 2 ** ((0, 0, 5, 12)[i] / 12), 1.1, 4), STAPLAR[i], .20, (i - 1.5) * .3)
    for i in range(21): lagg_(ton(520 + 22 * i, .12, 34), T4 + .55 + i * .035, .055, (i % 7 - 3) * .2)
    for i, f in enumerate((523.3, 659.3, 784, 1046.5)): lagg_(ton(f, .9, 5), GULD + .05 + i * .06, .085)
    lagg_(ton(392, 1.8, 2.2), T5 + .3, .11); lagg_(ton(587.3, 1.8, 2.2), T5 + .62, .09)
    if ROST:   # bakgrunden sänks under talet, rösten ligger i mitten
        tal = np.zeros(n)
        slut_forra = 0
        for i, st in enumerate(REPLIK):
            r = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f"{ROST}/{i+1}.wav", "-af", "highpass=f=75,lowpass=f=9500,equalizer=f=220:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120", "-ar", str(sr), "-ac", "1", "-f", "f32le", "-"], capture_output=True).stdout
            r = np.frombuffer(r, np.float32).astype(float).copy(); r *= .13 / np.sqrt((r[np.abs(r) > .02] ** 2).mean()); f = min(300, len(r)); r[:f] *= np.linspace(0, 1, f); r[-f:] *= np.linspace(1, 0, f)
            k = int(st * sr); assert k >= slut_forra, f'replik {i+1} krockar'; slut_forra = k + len(r); r = r[:n - k]; tal[k:k + len(r)] += r
        env = np.convolve((np.abs(tal) > .01).astype(float), np.ones(sr // 3) / (sr // 3), "same"); ut_ *= (.62 - .30 * np.clip(env * 1.6, 0, 1))[:, None]; ut_ += tal[:, None]
    ut_ *= np.clip((SLUT - t) / .7, 0, 1)[:, None]; ut_ = np.tanh(ut_ * 1.5) * .82
    import wave
    with wave.open(fil, "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((ut_ * 32000).astype("<i2").tobytes())

if __name__ == "__main__":
    if sys.argv[1] == "--stillbilder":
        os.makedirs(sys.argv[2], exist_ok=True)
        for t in (0.0, 1.6, T2 + .6, STAMP + 1.0, T3 + 1.5, T3 + 3.6, T4 + .9, T4 + 3.0, T5 + 2.6): cv2.imwrite(f"{sys.argv[2]}/{t:05.2f}.jpg", bild(t))
        sys.exit()
    mal = sys.argv[1]; tmp = mal[:-4] + ".tmp.mp4"; wav = mal[:-4] + ".wav"; ljud(wav)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
    for i in range(int(SLUT * FPS)): p.stdin.write(cv2.cvtColor(bild(i / FPS), cv2.COLOR_BGR2RGB).tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, mal); os.remove(wav); print("klar", mal)
