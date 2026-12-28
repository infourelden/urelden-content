"""Figurerna i 2D: bankiren (panamahatt och runda glasögon), kemisten (hatt och vit rock), fransmannen (basker, skägg, grön rock), Hofmann (vit rock på cykel)."""
from motor import *
INK, CREAM, ROD, GULD, TEAL, BLA, ROSA, VIO, GRON, HUD = "1b1238", "fff1d6", "ff3b2f", "ffb81c", "12b5a6", "2f4bff", "ff7ab8", "6a2ce0", "1f9d55", "f2b98a"
ln = lambda *P_: (lambda c: [c.move_to(*P_[0])] + [c.line_to(*q) for q in P_[1:]])
def svamp(p, x, y, h, b, hatt=VIO, fot=CREAM, v=0., klocka=.9, skiv=None):
    """klockformad hatt med spetsig topp, smal fot. y = marken"""
    with p:
        p.flytt(x, y, v); fb = b * .15; hy = -h * .60; hh = h * .40 * klocka + h * .05
        p.f(mjuk([(-fb * 1.25, 0), (-fb * .75, hy * .5), (-fb * .85, hy * 1.12), (fb * .85, hy * 1.12), (fb * .8, hy * .5), (fb * 1.35, 0)], k=.8), fot, (-fb, 0, .25, fb * 1.1, 0, -.75)); p.skugga(ruta_(-fb * 1.4, hy, fb * 2.8, h * .16), 0, hy, -.7, 0, hy + h * .16, 0)
        p.f(ell(0, hy, b * .5, h * .075), skiv or mix(hatt, INK, .55))
        P_ = [(-b * .5, hy + h * .015), (-b * .44, hy - hh * .34), (-b * .25, hy - hh * .74), (-b * .055, hy - hh * 1.0), (b * .055, hy - hh * 1.0), (b * .25, hy - hh * .74), (b * .44, hy - hh * .34), (b * .5, hy + h * .015), (b * .26, hy + h * .062), (0, hy + h * .078), (-b * .26, hy + h * .062)]
        p.f(mjuk(P_), hatt, (-b * .34, hy - hh * .7, .45, b * .46, hy, -.85))
        p.f(mjuk([(-b * .30, hy - hh * .30), (-b * .20, hy - hh * .62), (-b * .08, hy - hh * .84), (-b * .12, hy - hh * .58), (-b * .21, hy - hh * .28)]), "ffffff", None, .28)
def hatt(p, x, y, s=1., f=INK, band=ROD, v=0., sort="fedora"):
    with p:
        p.flytt(x, y, v, s)
        if sort == "basker": p.f(mjuk([(-74, 6), (-88, -26), (-40, -62), (30, -60), (78, -30), (64, 4), (0, 14)]), f, (-60, -50, .35, 60, 10, -.7)); p.l(ln((-6, -58), (0, -78)), f, 10); return
        p.f(mjuk([(-50, 0), (-46, -58), (-22, -82), (0, -70), (24, -82), (46, -58), (50, 0)], k=.8), f, (-50, -60, .30, 50, 0, -.6)); p.f(poly([(-50, -24), (50, -24), (51, 2), (-51, 2)]), band); p.f(mjuk([(-100, 6), (-60, -8), (0, -2), (60, -8), (100, 6), (50, 18), (0, 20), (-50, 18)]), f, (0, -10, .15, 0, 20, -.7))
SORT = dict(bankir=("f3dfb4", "e3c78e", "fff1d6", "8a4a2a"), kemist=("fff8ec", "3a2f5c", "8a2f3a", GULD), fransman=("1f9d55", "3a2f5c", "2a3a9c", None), hofmann=("fff8ec", "4b5a8c", None, None))
def gubbe(p, sort, x, y, s=1., fas=0., steg=1., rikt=1, arm=None, prop=None, nick=0., mun=None):
    """hel figur från sidan, fötterna i y"""
    rock, byx, h_, band = SORT[sort]
    with p:
        p.flytt(x, y - abs(math.cos(fas)) * 10 * steg * s, 0, s * rikt, s); q = math.sin(fas) * steg
        for k, m in ((-1, .55), (1, 1.)):
            a = q * k * .62; kn = max(0, math.cos(fas) * k) * .75 * steg; hx_, hy_ = 6 * k, -150; kx, ky = hx_ + math.sin(a) * 76, hy_ + math.cos(a) * 76; fx, fy = kx + math.sin(a - kn) * 70, ky + math.cos(a - kn) * 70; f_ = mix(byx, INK, .35 if k < 0 else 0); p.l(ln((hx_, hy_), (kx, ky), (fx, fy)), f_, 36); p.f(mjuk([(fx - 20, fy + 12), (fx - 16, fy - 10), (fx + 14, fy - 8), (fx + 46, fy + 6), (fx + 44, fy + 14)]), INK)
        a = -q * .7; p.l(ln((-4, -282), (-4 + math.sin(a) * 62, -282 + math.cos(a) * 62), (-4 + math.sin(a + .5) * 112, -282 + math.cos(a + .3) * 112)), mix(rock, INK, .30), 32)
        p.f(mjuk([(-46, -300), (0, -318), (46, -300), (66, -210), (74, -112), (0, -100), (-78, -112), (-66, -210)], k=.8), rock, (-40, -250, .25, 74, -180, -.8)); sort != "fransman" and p.l(ln((22, -306), (34, -112)), mix(rock, INK, .4), 5)
        if sort in ("kemist", "bankir"): p.f(poly([(8, -310), (30, -308), (22, -250)]), "ffffff"); p.f(poly([(15, -304), (24, -303), (24, -262), (18, -256)]), ROD if sort == "kemist" else BLA)
        with p:
            p.flytt(4, -322, nick); p.f(ruta_(-16, -20, 34, 40, 8), mix(HUD, INK, .2)); p.f(ell(8, -46, 45, 50), HUD, (-30, -60, .2, 52, -20, -.6)); p.f(ell(54, -44, 17, 12), mix(HUD, ROD, .18), (54, -56, 0, 54, -32, -.5)); p.f(ell(-22, -42, 9, 13), mix(HUD, INK, .18))
            if sort == "fransman": p.f(mjuk([(-26, -34), (-8, -22), (20, -24), (50, -28), (56, -6), (34, 26), (6, 30), (-18, 8)]), "c65a24", (0, -20, .1, 30, 30, -.8)); hatt(p, -2, -84, .62, h_, sort="basker")
            elif sort == "hofmann": p.f(mjuk([(-40, -50), (-36, -88), (0, -104), (36, -92), (44, -72), (10, -78), (-16, -66), (-22, -40), (-34, -30)]), "b9b4c8", (0, -100, .3, -30, -40, -.6))
            else: hatt(p, 2, -80, .70, h_, band)
            sort in ("bankir", "hofmann") and p.l(cirk(28, -50, 15), INK, 5); p.f(ell(31, -50, 5.5, 8), INK); mun != None and p.f(ell(38, -20, 9, 9 * mun), "7a1c30")
        a = q * .7 if arm is None else arm; h1 = (-2 + math.sin(a) * 60, -284 + math.cos(a) * 60); h2 = (h1[0] + math.sin(a + (.4 if arm is None else .55)) * 56, h1[1] + math.cos(a + (.4 if arm is None else .55)) * 56); p.l(ln((-2, -284), h1, h2), mix(rock, INK, .10), 34); p.f(cirk(*h2, 17), HUD)
        if prop: 
            with p: p.flytt(*h2); prop(p)
def vaska(p): p.f(ruta_(-56, 14, 112, 78, 10), "8a3a22", (-56, 14, .2, 56, 92, -.8)); p.l(ruta_(-20, 0, 40, 20, 8), "5a2010", 8); p.f(ruta_(-10, 40, 20, 18, 4), GULD)
def lupp_(p, r=62, glas="bfeee8", v=.5):
    with p: p.flytt(0, 0, v); p.l(ln((0, 10), (0, -46)), "7a3a1c", 18); p.f(cirk(0, -46 - r, r), glas, None, .55); p.l(cirk(0, -46 - r, r), GULD, 13)
def oga(p, x, y, r, iris, sub=None, lock=0., pr=.42, vit="fffaf0", hud=None, bx=0., by=0.):
    """öga framifrån. sub ritar nästa värld i pupillen. lock 0 öppet, 1 stängt"""
    form = mjuk([(x - r * 1.5, y), (x - r * .75, y - r * .82), (x + r * .1, y - r * 1.0), (x + r * .95, y - r * .72), (x + r * 1.5, y), (x + r * .8, y + r * .72), (x, y + r * .9), (x - r * .85, y + r * .68)])
    p.f(form, vit, (x, y - r, -.75, x, y + r * .3, .1))
    with p: p.klipp(form); p.f(cirk(x + bx, y + by, r * .80), iris, ("r", x, y, r * .3, .7, r * .82, -.85)); [p.l(ln((x + bx + math.cos(a) * r * .46, y + by + math.sin(a) * r * .46), (x + bx + math.cos(a) * r * .72, y + by + math.sin(a) * r * .72)), mix(iris, INK, .35), r * .03) for a in np.linspace(0, PI2, 27)[:-1]]; p.f(cirk(x + bx, y + by, r * pr * 1.12), INK)
    if sub: sub()
    if lock > 0:
        with p: p.klipp(form); p.f(ruta_(x - r * 1.7, y - r * 1.1, r * 3.4, r * 2.1 * lock), hud or iris, (x, y - r, .1, x, y - r + r * 2.1 * lock, -.7))
    p.l(form, INK, r * .09)
