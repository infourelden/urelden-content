"""Klipp 1: Du får plocka den men inte äta den (röd flugsvamp och muskimol).
Källor lästa 30 dec 2026: regeringen.se 28 nov 2025 (träder i kraft 30 dec 2025), Drugsmart/CAN 19 okt 2026 (plocka ok, tillreda och äta förbjudet), HD NJA 1995 s. 219."""
from motor import *
class Klipp(Film):
    START = (0, 5, 10, 15, 21); LANGD = 27; SMALL = (1.0, 5.6, 8.0, 8.75, 9.6); TONART, NAMN = 28, "flugsvamp"
    def bygg(s): s.v = Varld(((8, 18, 30), (18, 48, 60), (52, 92, 86), (24, 60, 66), (12, 34, 38), (255, 190, 120))); s.L = A.LOG
    def varld(s, i): return s.v
    def sammanhang(s, i): return i == 1
    def scen(s, i, c, t):
        sw = math.sin(t * 2.1)
        if i in (0, 4):
            u = t - (0 if i == 0 else s.st[4]); [flugsvamp(c, x, MARK + 8, h, b, 1., math.sin(t * 2 + f), .2) for x, h, b, f in ((130, 250, 190, 1), (870, 300, 220, 2.4))]
            flugsvamp(c, OX, MARK + 14, 650, 560, 1 + .025 * math.sin(t * math.pi * 2) * (i == 4) + .05 * math.sin(kl(u / .4) * math.pi) * (i == 0), sw, 1.)
            if i == 0 and t > .9:      # gaffeln och förbudet
                q = fjader((t - .9) / .5); c.save(); c.translate(OX, OY + 30); c.scale(q, q); c.arc(0, 0, 236, 0, 7); c.set_line_width(46); c.set_source_rgba(*f01(RED)); c.stroke_preserve(); fyll(c, INK, .62)
                for dx, typ in ((-70, 0), (70, 1)):
                    if typ == 0: [rutan(c, dx - 42 + k * 32, -150, 14, 100, 7) or fyll(c, VIT) for k in range(3)]; rutan(c, dx - 42, -72, 78, 44, 20); fyll(c, VIT); rutan(c, dx - 14, -50, 24, 200, 12); fyll(c, VIT)
                    else: c.move_to(dx - 12, 10); c.line_to(dx - 12, -150); c.curve_to(dx + 44, -130, dx + 48, -40, dx + 30, 10); c.close_path(); fyll(c, VIT); rutan(c, dx - 14, 0, 24, 150, 12); fyll(c, VIT)
                c.rotate(math.pi / 4); c.rectangle(-236, -23, 472, 46); fyll(c, RED); c.restore()
        elif i in (1, 2):
            u = t - s.st[1]; sken(c, OX, OY, 520, (255, 140, 80), .5); flugsvamp(c, OX, MARK + 560, 1250, 1150, 1., sw * .4, 0, .55)
            c.arc(OX, OY, 300 * fjader(u / .5), 0, 7); fyll(c, (18, 24, 38), .90); c.arc(OX, OY, 300 * fjader(u / .5), 0, 7); c.set_line_width(12); c.set_source_rgba(*f01(GOLD)); c.stroke(); sken(c, OX, OY, 280, GOLD, .30 + .1 * math.sin(t * 6)); muskimol(c, OX + 6, OY + 34, .82, .10 * math.sin(t * 1.6), kl(u / .8))
            if i == 2: slastampel(c, t, 5.6, "NARKOTIKA", OX, OY + 30)
        elif i == 3: lista(c, t, [("Muskimol", 8.0, "pa", None), ("Toppslätskivling", 8.75, "pa", None), ("Röd flugsvamp", 9.6, "av", None)])
    def text(s, c, t):
        r = s.rad_; b = s.st; r(c, "Du får *plocka* den", 270, t, 0 if t < 3 else 99, b[1]); r(c, "men inte !äta! den", 400, t, 1.0, b[1])
        r(c, "Den innehåller", 270, t, b[1] + .05, b[2]); r(c, "*muskimol*", 400, t, b[1] + .35, b[2], 150)
        r(c, "Ämnet blev !narkotika!", 280, t, b[2] + .05, b[3], 98); r(c, "30 december *2025*", 400, t, b[2] + .55, b[3], 98)
        r(c, "Men svampen själv", 270, t, b[3] + .05, b[4], 104); r(c, "står *inte* på listan", 390, t, 9.6, b[4], 104)
        r(c, "Samma svamp, två *regler*", 262, t, b[4] + .05, 99, 88); r(c, "Var drar *du* gränsen?", 384, t, b[4] + .8, 99, 88); r(c, "Toppslätskivlingen är narkotika i Sverige", 520, t, b[4] + 1.3, 99, 42)
        if t > b[4] + .4: lagg(c, s.L, 84, 190, inut((t - b[4] - .4) / .3) * (1 - kl((t - s.sl + .12) / .12)))
if __name__ == "__main__": kor("flugsvamp")
