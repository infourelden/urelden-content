"""Klipp 2: Han sålde 360 magiska svampar och friades. Källa: Högsta domstolen NJA 1995 s. 219 (läst av pipelinen 27 dec 2026), förordningsändringen oktober 1997 (Läkartidningen 1999)."""
from motor import *
BOX = [(-190, 330, 118, .1), (-110, 420, 140, .9), (-20, 500, 160, 1.7), (80, 430, 146, 2.6), (170, 350, 124, 3.3), (-150, 250, 104, 4.1), (30, 330, 128, 5.), (120, 260, 108, 5.7), (-60, 300, 116, 6.4)]
class Klipp(Film):
    START = (0, 5, 10, 15, 21, 24); LANGD = 29; SMALL = (1.0, 2.75, 3.75, 5.1, 8.9, 10.75); TONART, NAMN = 26, "friad"
    def bygg(s): s.v = Varld(((14, 14, 34), (38, 36, 74), (92, 70, 104), (48, 42, 80), (24, 22, 48), (255, 206, 130)), seed=5); s.L = A.LOG
    def varld(s, i): return s.v
    def sammanhang(s, i): return i in (0, 1, 3)
    def lada(s, c, t, x=OX, y=MARK + 6, k=1., hopp=0.):
        with Vid(c, x, y, k, 0, 0, -hopp):
            sken(c, x, y - 380, 560, GOLD, .34); c.move_to(x - 300, y - 270); c.line_to(x + 300, y - 270); c.line_to(x + 262, y - 330); c.line_to(x - 262, y - 330); c.close_path(); fyll(c, (92, 60, 38))
            for dx, h, b, f in sorted(BOX, key=lambda q: -q[1]): svamp(c, x + dx, y - 190, h, b, sway=.35 * math.sin(t * 2.2 + f) , glod=.25)
            rutan(c, x - 300, y - 272, 600, 278, 10); lin(c, x - 300, 0, x + 300, 0, (0, (214, 160, 104), 1), (1, (150, 100, 62), 1)); c.fill(); c.rectangle(x - 46, y - 272, 92, 278); fyll(c, (240, 214, 160), .55)
            for sg in (-1, 1): c.move_to(x + sg * 300, y - 270); c.line_to(x + sg * 398, y - 212); c.line_to(x + sg * 380, y - 190); c.line_to(x + sg * 296, y - 236); c.close_path(); fyll(c, (190, 136, 86))
            rutan(c, x - 132, y - 196, 264, 122, 12); fyll(c, (255, 250, 238)); lagg(c, lapp("360 st", 74, INK, 900), x, y - 136, mitt=True)
    def galler(s, c, t):
        """fängelsegaller: halva faller vid första domen, resten vid andra, allt flyger upp när han frias"""
        for k in range(9):
            t0 = 2.75 if k % 2 == 0 else 3.75; q = kl((t - t0 + .12) / .12) - ut((t - 5.1) / .34); x = OX - 384 + k * 96
            if q > .01: y1 = 720 - (1 - q) * 1300; rutan(c, x - 13, y1, 26, 720, 8); lin(c, x - 13, 0, x + 13, 0, (0, (200, 208, 220), 1), (.4, (128, 138, 154), 1), (1, (58, 64, 78), 1)); c.fill()
        for y, t0 in ((770, 2.75), (1360, 3.75)):
            q = kl((t - t0 + .12) / .12) - ut((t - 5.1) / .34)
            if q > .01: rutan(c, OX - 410, y - (1 - q) * 1300, 820, 34, 8); fyll(c, (96, 104, 120))
    def scen(s, i, c, t):
        if i in (0, 1, 2):
            s.lada(c, t, hopp=60 * math.sin(kl((t - 5.1) / .4) * math.pi) * (t > 5.1) + 18 * math.sin(kl(t / .35) * math.pi)); s.galler(c, t)
            if t < 2.75: slastampel(c, t, 1.0, "FRIAD", OX, OY - 10, f=(30, 150, 84), st=150)
            if i == 2: slastampel(c, t, 5.1, "FRIAD", OX, OY - 10, f=(30, 150, 84), st=150)
        elif i in (3, 4): lista(c, t, [("Psilocybin", 7.9, "pa", None), ("Toppslätskivling", 8.9, "av", 10.75)])
        else: s.lada(c, t)
    def text(s, c, t):
        r = s.rad_; b = s.st; r(c, "Han sålde *360*", 262, t, 0 if t < 3 else 99, b[1], 124); r(c, "magiska svampar", 392, t, 0 if t < 3 else 99, b[1]); r(c, "och blev *friad*", 512, t, 1.0, b[1])
        r(c, "Tingsrätten: !fängelse!", 280, t, 2.75, b[2], 92); r(c, "Hovrätten: !fängelse!", 400, t, 3.75, b[2], 92)
        r(c, "Men *Högsta*", 262, t, b[2] + .05, b[3]); r(c, "*domstolen* friar", 382, t, b[2] + .12, b[3]); r(c, "honom 1995", 502, t, b[2] + .8, b[3])
        r(c, "Ämnet var förbjudet", 270, t, b[3] + .05, b[4], 100); r(c, "men *inte* svampen", 390, t, 8.9, b[4], 100)
        r(c, "*1997* skrevs", 270, t, b[4] + .05, b[5]); r(c, "svampen in", 390, t, b[4] + .15, b[5])
        r(c, "Hade *du*", 270, t, b[5] + .05, 99, 124); r(c, "friat honom?", 400, t, b[5] + .3, 99, 124); r(c, "Toppslätskivlingen är narkotika i Sverige", 556, t, b[5] + .9, 99, 42)
        if t > b[5] + .4: lagg(c, s.L, 84, 190, inut((t - b[5] - .4) / .3) * (1 - kl((t - s.sl + .12) / .12)))
if __name__ == "__main__": kor("friad")
