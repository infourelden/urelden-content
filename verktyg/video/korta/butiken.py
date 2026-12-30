"""Klipp 3: Svampen såldes lagligt i 400 brittiska butiker. Källor (lästa av pipelinen 28 dec 2026): Drugs Act 2005 s. 21, SI 2005/1653, Walsh i Entertainment and Sports Law Journal 4(1), Stop the Drug War Chronicle 22 juli 2005."""
from motor import *
NEON = (255, 92, 140)
class Klipp(Film):
    START = (0, 6, 12, 17, 23); LANGD = 29; SMALL = (1.0, 4.6, 6.25, 6.75, 7.25, 7.75, 10.0); TONART, NAMN = 31, "butiken"
    def bygg(s): s.v = Varld(((12, 16, 40), (26, 36, 78), (62, 62, 112), (30, 40, 80), (16, 20, 44), (255, 130, 170)), skog=False, seed=9); s.L = A.LOG; s.mini = {}
    def varld(s, i): return s.v
    def sammanhang(s, i): return False
    def butik(s, c, x, y, k, t, pa=1., lucka=0., stor=True):
        """skyltfönster med neon. y = marken, pa = ljuset, lucka = hur långt jalusin gått ner"""
        c.save(); c.translate(x, y); c.scale(k, k); L = lambda f, m=.35: tuple(int(q * (m + (1 - m) * pa)) for q in f)
        rutan(c, -370, -760, 740, 766, 14); lin(c, -370, 0, 370, 0, (0, L((120, 62, 92)), 1), (1, L((74, 36, 66)), 1)); c.fill(); c.rectangle(-386, -790, 772, 44); fyll(c, L((150, 84, 112)))
        rutan(c, -330, -470, 470, 400, 10); lin(c, 0, -470, 0, -70, (0, L((255, 214, 140), .16), 1), (1, L((224, 138, 86), .14), 1)); c.fill(); rutan(c, 176, -470, 158, 476, 8); fyll(c, L((46, 28, 52))); rutan(c, 196, -446, 118, 260, 8); fyll(c, L((255, 206, 140), .14)); c.arc(198, -130, 9, 0, 7); fyll(c, L(GOLD))
        c.save(); rutan(c, -330, -470, 470, 400, 10); c.clip()
        for r_, yy in enumerate((-262, -76)):
            c.rectangle(-330, yy, 470, 14); fyll(c, L((92, 52, 46)))
            for j in range(5 if stor else 4): svamp(c, -280 + j * (92 if stor else 122), yy + 3, 150 - 14 * ((j + r_) % 3), 72, farg=L((226, 196, 142), .3), sway=.2 * math.sin(t * 2 + j + r_ * 2) * pa)
        if lucka > 0:
            hh = 400 * lucka; c.rectangle(-330, -470, 470, hh); lin(c, 0, -470, 0, -70, (0, (112, 120, 136), 1), (1, (76, 84, 100), 1)); c.fill()
            for q in range(int(hh / 26) + 1): c.rectangle(-330, -470 + hh - q * 26 - 4, 470, 5); fyll(c, (44, 50, 64), .8)
        c.restore(); n = 8
        for q in range(n): b = 520 / n; c.move_to(-355 + q * b, -528); c.line_to(-355 + (q + 1) * b, -528); c.line_to(-355 + (q + 1) * b, -466); c.curve_to(-355 + (q + .8) * b, -436, -355 + (q + .2) * b, -436, -355 + q * b, -466); c.close_path(); fyll(c, L((250, 240, 226) if q % 2 else (224, 58, 72)))
        a = pa * (.90 + .10 * math.sin(t * 37)); sken(c, 0, -640, 470, NEON, .50 * a); rutan(c, -262, -728, 524, 168, 26); fyll(c, (26, 16, 34)); rutan(c, -248, -714, 496, 140, 20); c.set_line_width(8); c.set_source_rgba(*f01(NEON if a > .3 else (92, 66, 84), .95)); c.stroke()
        lagg(c, lapp("SVAMPAR", 98, (255, 214, 226) if a > .3 else (96, 78, 90), 900), 0, -646, mitt=True); c.restore()
    def scen(s, i, c, t):
        if i == 0:      # en butik blir fyrahundra
            q = inut((t - .95) / .9); k = 1 - .70 * q
            if q > 0:
                for rr in range(2, -1, -1):
                    for kol in range(-2, 3):
                        if (rr, kol) != (0, 0): v = fjader((t - (1.0, 1.40, 1.70)[rr] - .05 * abs(kol)) / .40); v > .02 and s.butik(c, OX + kol * 242 * (1 + (1 - q) * 1.6), MARK - 60 + 40 * (rr == 0) - rr * 240 * (1 + .25 * (1 - q)) + 20 * q, k * .92 * v, t + rr + kol, stor=False)
            s.butik(c, OX, MARK + 4 - 4 * q, 1.0 * k + (.0 if q else .015 * math.sin(kl(t / .4) * math.pi)), t)
        elif i == 1:      # färsk blir torkad
            u = kl((t - 4.6) / .55); f = tuple(int(a + (b - a) * u) for a, b in zip((232, 200, 144), (112, 84, 66))); sken(c, OX, OY, 520, GOLD if u < .5 else (255, 80, 70), .30); svamp(c, OX, MARK + 14, 690 * (1 - .24 * u), 400 * (1 - .40 * u), farg=f, vax=1 + .05 * math.sin(kl((t - 3.1) / .4) * math.pi), sway=.4 * math.sin(t * 2) + 1.7 * u, glod=1 - u)
            if t < 4.6: slastampel(c, t, 3.6, "LAGLIG", OX, OY + 70, f=(30, 150, 84), st=130)
            else: slastampel(c, t, 4.75, "NARKOTIKA", OX, OY + 70)
        elif i == 2:      # lådorna
            for j, (dx, yy, t0) in enumerate(((-190, 0, 6.25), (190, 0, 6.75), (0, -232, 7.25), (0, -464, 7.75))):
                q = kl((t - t0 + .22) / .22)
                if q <= 0: continue
                y = MARK + 6 + yy - 900 * (1 - q * q); w = 360; x = OX + dx; sq = 1 - .06 * math.sin(kl((t - t0) / .22) * math.pi)
                with Vid(c, x, y, 1):
                    c.save(); c.translate(x, y); c.scale(2 - sq, sq); [svamp(c, d, -170, 150, 84, sway=.2 * math.sin(t * 2 + d)) for d in (-110, -40, 34, 108)]; rutan(c, -w / 2, -210, w, 212, 10); lin(c, -w / 2, 0, w / 2, 0, (0, (214, 160, 104), 1), (1, (146, 98, 62), 1)); c.fill(); [(c.rectangle(-w / 2, -210 + z * 72, w, 6), fyll(c, (96, 62, 40), .7)) for z in (1, 2)]; lagg(c, lapp("4 ton", 74, VIT, 900), 0, -100, mitt=True); c.restore()
        elif i in (3, 4):
            p = 1 - kl((t - 9.7) / .06) * (1 - (.5 if 9.78 < t < 9.84 or 9.9 < t < 9.94 else 0)); s.butik(c, OX, MARK + 4, 1., t, p, .985 * kl((t - 9.45) / .55) ** 1.4)
            if i == 3: slastampel(c, t, 10.0, "FÖRBJUDET", OX, OY + 100)
    def text(s, c, t):
        r = s.rad_; b = s.st; n0 = 0 if t < 3 else 99; r(c, "Svampen såldes", 262, t, n0, b[1]); r(c, "*lagligt* i *400*", 382, t, n0, b[1]); r(c, "brittiska butiker", 502, t, n0, b[1])
        r(c, "Färsk var den *okej*", 270, t, b[1] + .05, b[2], 98); r(c, "Torkad var den !narkotika!", 390, t, 4.6, b[2], 82)
        r(c, "Bara *2004* kom", 262, t, b[2] + .05, b[3]); r(c, "upp till *16 ton*", 382, t, b[2] + .35, b[3])
        r(c, "Sommaren *2005*", 262, t, b[3] + .05, b[4]); r(c, "blev den !olaglig!", 382, t, 9.7, b[4])
        r(c, "Rätt att *stänga*", 262, t, b[4] + .05, 99, 108); r(c, "butikerna?", 392, t, b[4] + .25, 99, 108); r(c, "Toppslätskivlingen är narkotika i Sverige", 536, t, b[4] + .9, 99, 42)
        if t > b[4] + .4: lagg(c, s.L, 84, 190, inut((t - b[4] - .4) / .3) * (1 - kl((t - s.sl + .12) / .12)))
if __name__ == "__main__": kor("butiken")
