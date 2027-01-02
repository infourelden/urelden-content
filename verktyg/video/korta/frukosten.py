"""Klipp 6: Han trodde att det var vanlig svamp. En timme senare blev allt svart. London 1799.
Källa läst 2 jan 2027: Everard Brandes brev, daterat 16 november 1799, "On a poisonous species of Agaric", London Medical and Physical Journal vol. 3 (1800) s. 41 till 44, PMC5659401.
Brevet: J. S. plockade 3 oktober i Green Park "what he supposed to be small mushrooms". Han och fyra av barnen åt dem cirka klockan åtta, frukosten var klar cirka nio. Edward, 8, fick skrattanfall som föräldrarnas hot inte kunde stoppa.
Pappan, 40, blev yr, allt blev svart, pupillerna vida, domnad och kall, fast övertygad om att han var döende. Även Charlotte, 10, Harriet, 12, och Martha, 18, blev sjuka. Alla återhämtade sig.
Arten (toppslätskivling) är en senare bedömning, därför "troligen". Narkotika i Sverige: förordning 1992:1554."""
from motor import *
HUD, HUD2, HAR, ROCK, VAST = (250, 208, 172), (224, 168, 132), (104, 66, 42), (150, 44, 46), (226, 176, 84)
SKAL, BLA = (248, 246, 240), (58, 104, 176)
mix = lambda a, b, q: tuple(int(x + (y - x) * kl(q)) for x, y in zip(a, b))
class Klipp(Film):
    START = (0, 5, 10, 15, 20, 24); LANGD = 29; SMALL = (1.0, 3.5, 6.5, 8.0, 10.75); NAMN = "frukosten"
    def bygg(s):
        s.L = A.LOG
        s.rum = Varld(((34, 42, 30), (84, 100, 66), (196, 178, 112), (70, 88, 60), (60, 42, 30), (255, 226, 150)), skog=False, seed=5)
        def tapet(c):
            lin(c, 0, 0, 0, H, (0, (44, 56, 42), 1), (.5, (102, 122, 84), 1), (.74, (124, 138, 92), 1), (1, (60, 70, 48), 1)); c.paint()
            for k in range(0, W + 700, 92): c.rectangle(k, 0, 40, H); fyll(c, (255, 250, 210), .045)
            for k in range(0, W + 700, 92):
                for y in range(120, 1180, 150): c.save(); c.translate(k + 66, y + (k // 92 % 2) * 75); [(c.save(), c.rotate(v), c.scale(1, .42), c.arc(0, -16, 12, 0, 7), c.restore(), fyll(c, (232, 226, 166), .20)) for v in (0, 1.05, 2.1, 3.14, 4.19, 5.24)]; c.restore()
            c.rectangle(0, 1196, W + 700, 300); lin(c, 0, 1196, 0, 1420, (0, (98, 70, 48), 1), (1, (66, 46, 32), 1)); c.fill(); c.rectangle(0, 1184, W + 700, 18); fyll(c, (146, 108, 72))
            for k in range(0, W + 700, 230): rutan(c, k + 20, 1226, 190, 260, 6); c.set_line_width(6); c.set_source_rgba(*f01((136, 100, 68), .7)); c.stroke()
        s.rum.trad = [(A.lager(W + 700, tapet), .3)]
        def duk(c):
            c.move_to(-60, MARK - 14); c.line_to(W + 60, MARK - 14); c.line_to(W + 60, H); c.line_to(-60, H); c.close_path(); lin(c, 0, MARK - 14, 0, H, (0, (250, 244, 228), 1), (.14, (226, 216, 194), 1), (.16, (196, 184, 160), 1), (1, (118, 106, 90), 1)); c.fill()
            for k in range(9): x = k * 140 - 20; c.move_to(x, MARK + 66); c.curve_to(x + 20, MARK + 200, x - 20, MARK + 340, x + 14, H); c.set_line_width(20); c.set_source_rgba(*f01((110, 98, 82), .16)); c.stroke()
        s.rum.mark = A.lager(W, duk)
        s.gata = Varld(((96, 176, 222), (176, 220, 232), (255, 238, 196), (150, 178, 196), (112, 138, 164), (255, 246, 206)), skog=False, seed=9)
        def tak(farg, n, h0, h1, frO):
            def r(c):
                R = random.Random(frO); b = (W + 700) / n
                for i in range(n):
                    h = R.uniform(h0, h1); x = i * b; c.rectangle(x, MARK - h, b + 3, h + 80); fyll(c, farg); c.move_to(x - 8, MARK - h); c.line_to(x + b * .5, MARK - h - b * .30); c.line_to(x + b + 8, MARK - h); c.close_path(); fyll(c, mix(farg, (40, 44, 70), .22))
                    c.rectangle(x + b * .66, MARK - h - b * .34, b * .14, b * .34); fyll(c, farg)
                    for yy in range(int(MARK - h + 40), MARK - 60, 96): [(c.rectangle(x + b * (.18 + .38 * k), yy, b * .2, 50), fyll(c, (84, 108, 136), .34)) for k in range(2)]
            return A.lager(W + 700, r)
        s.gata.trad = [(tak((178, 200, 212), 9, 330, 620, 3), .3), (tak((132, 156, 180), 7, 200, 400, 6), .8)]
        def sten(c):
            lin(c, 0, MARK - 10, 0, H, (0, (206, 190, 172), 1), (.12, (160, 148, 146), 1), (1, (72, 76, 98), 1)); c.rectangle(-60, MARK - 10, W + 120, H); c.fill(); R = random.Random(4)
            for r_ in range(9):
                for k in range(-1, 13): rutan(c, k * 96 + (r_ % 2) * 48, MARK + 8 + r_ * 52, 88, 44, 16); fyll(c, (255, 230, 220), R.uniform(.03, .11))
        s.gata.mark = A.lager(W, sten)
    def varld(s, i): return s.gata if i == 1 else s.rum
    # ---------- saker
    def klocka(s, c, x, y, r, tim, t, a=1.):
        """väggklocka i mässing, tim = klockslag som decimaltal"""
        c.push_group(); sken(c, x, y, r * 2, GOLD, .25)
        rutan(c, x - r * .46, y, r * .92, r * 2.5, 16); fyll(c, (92, 54, 34)); rutan(c, x - r * .30, y + r * 1.1, r * .60, r * 1.22, 10); fyll(c, (40, 26, 22))
        v = .22 * math.sin(t * 2 * math.pi); c.move_to(x, y + r * .9); c.line_to(x + math.sin(v) * r * 1.1, y + r * 1.95); c.set_line_width(5); c.set_source_rgba(*f01(GOLD)); c.stroke(); c.arc(x + math.sin(v) * r * 1.1, y + r * 1.95, r * .15, 0, 7); fyll(c, GOLD)
        c.arc(x, y, r * 1.14, 0, 7); lin(c, x - r, y - r, x + r, y + r, (0, (255, 224, 130), 1), (1, (160, 104, 40), 1)); c.fill(); c.arc(x, y, r, 0, 7); fyll(c, (255, 250, 236))
        for k in range(12): q = k * math.pi / 6; c.move_to(x + math.sin(q) * r * .74, y - math.cos(q) * r * .74); c.line_to(x + math.sin(q) * r * .9, y - math.cos(q) * r * .9); c.set_line_width(7 if k % 3 == 0 else 4); c.set_line_cap(1); c.set_source_rgba(*f01(INK)); c.stroke()
        for q, l, b in ((tim * math.pi / 6, .50, 11), (tim * 2 * math.pi, .78, 7)): c.move_to(x, y); c.line_to(x + math.sin(q) * r * l, y - math.cos(q) * r * l); c.set_line_width(b); c.set_line_cap(1); c.set_source_rgba(*f01(INK)); c.stroke()
        c.arc(x, y, 8, 0, 7); fyll(c, RED); c.pop_group_to_source(); c.paint_with_alpha(a)
    def skal_(s, c, x, y, t, k=1., stor=0., glod=0.):
        """porslinsskål med små spetsiga svampar. stor = mittsvampen växer ur skålen"""
        with Vid(c, x, y, k):
            c.save(); c.translate(x, y + 2); c.scale(1, .10); c.arc(0, 0, 240, 0, 7); c.restore(); fyll(c, (60, 40, 20), .34)
            c.save(); c.translate(x, y - 150); c.scale(1, .17); c.arc(0, 0, 226, 0, 7); c.restore(); fyll(c, (196, 190, 176))
            for dx, h, b, ro in ((-120, 150, 84, -.42), (122, 156, 86, .40), (-62, 196, 92, -.20), (66, 200, 94, .20)):
                with Vid(c, x + dx, y - 130, 1, ro): svamp(c, x + dx, y - 130, h, b, sway=.12 * math.sin(t * 2 + dx))
            svamp(c, x, y - 120, 226 + 420 * stor, 104 + 190 * stor, sway=.14 * math.sin(t * 2.2), glod=max(.2, glod))
            for dx, h, b, ro in ((-96, 92, 78, -.30), (0, 88, 84, .04), (98, 94, 80, .28)):
                with Vid(c, x + dx, y - 116, 1, ro): svamp(c, x + dx, y - 116, h, b)
            def form(): c.move_to(x - 228, y - 152); c.curve_to(x - 216, y - 50, x - 120, y - 14, x - 84, y - 8); c.line_to(x + 84, y - 8); c.curve_to(x + 120, y - 14, x + 216, y - 50, x + 228, y - 152); c.curve_to(x + 120, y - 108, x - 120, y - 108, x - 228, y - 152); c.close_path()
            form(); lin(c, x - 228, 0, x + 228, 0, (0, VIT, 1), (.5, SKAL, 1), (1, (176, 176, 186), 1)); c.fill(); c.save(); form(); c.clip()
            for k_ in range(-4, 5): q = x + k_ * 52; c.arc(q, y - 78 + abs(k_) * -5, 15, 0, 7); fyll(c, BLA, .85); [(c.arc(q + math.cos(v) * 17, y - 78 + abs(k_) * -5 + math.sin(v) * 17, 7, 0, 7), fyll(c, BLA, .5)) for v in (0, 1.57, 3.14, 4.71)]
            c.restore(); rutan(c, x - 92, y - 16, 184, 20, 8); fyll(c, (206, 204, 206))
            c.move_to(x - 228, y - 152); c.curve_to(x - 120, y - 108, x + 120, y - 108, x + 228, y - 152); c.set_line_width(9); c.set_line_cap(1); c.set_source_rgba(*f01(BLA)); c.stroke()
    def ogon(s, c, x, y, t, pup, blick=(0, 0), radd=0., bara=False, stora=1.):
        """pappans ögon. y = ögonhöjd. bara = bara ögonen syns, i mörkret"""
        bl = 1. if (t * .8 + .35) % 1 > .05 else .1
        for sg in (-1, 1):
            ex = x + sg * 54; r = (36 + 10 * radd) * stora; c.save(); c.translate(ex, y); c.scale(1, bl); c.arc(0, 0, r, 0, 7); c.restore(); fyll(c, VIT)
            c.save(); c.translate(ex + blick[0], y + blick[1]); c.scale(1, bl); c.arc(0, 0, pup, 0, 7); c.restore(); fyll(c, INK); c.arc(ex + blick[0] - pup * .35, y + blick[1] - pup * .4, pup * .28 * bl, 0, 7); fyll(c, VIT)
            yb = y - 54 - 24 * radd * stora; c.move_to(ex - sg * 30, yb + 2 - 10 * radd); c.curve_to(ex - sg * 8, yb - 14 - 8 * radd, ex + sg * 14, yb - 10, ex + sg * 36, yb + 6); c.set_line_width(12); c.set_line_cap(1); c.set_source_rgba(*f01((190, 180, 170) if bara else (74, 46, 30))); c.stroke()
    def pappa(s, c, x, y, t, pup=15, blick=(0, 8), glad=1.):
        """pappan 1799: rock, väst, halsduk och håret bakbundet med rosett. y = bordets kant"""
        g = 5 * math.sin(t * math.pi * 2)
        with Vid(c, x, y, 1, .010 * math.sin(t * math.pi), 0, g * .5):
            c.move_to(x - 316, y + 120); c.curve_to(x - 322, y - 200, x - 240, y - 300, x - 96, y - 322); c.line_to(x + 96, y - 322); c.curve_to(x + 240, y - 300, x + 322, y - 200, x + 316, y + 120); c.close_path(); lin(c, x - 310, 0, x + 310, 0, (0, (186, 62, 58), 1), (.5, ROCK, 1), (1, (92, 24, 34), 1)); c.fill()
            c.move_to(x - 104, y - 318); c.line_to(x + 104, y - 318); c.line_to(x + 124, y + 120); c.line_to(x - 124, y + 120); c.close_path(); lin(c, x - 110, 0, x + 110, 0, (0, (244, 202, 110), 1), (1, (194, 140, 58), 1)); c.fill()
            for k in range(5): c.arc(x, y - 156 + k * 54, 10, 0, 7); fyll(c, (255, 236, 170)); c.arc(x, y - 156 + k * 54, 10, 0, 7); c.set_line_width(3); c.set_source_rgba(*f01((140, 92, 36))); c.stroke()
            for sg in (-1, 1): c.move_to(x + sg * 84, y - 338); c.line_to(x + sg * 176, y - 304); c.line_to(x + sg * 190, y - 150); c.line_to(x + sg * 96, y - 90); c.line_to(x + sg * 78, y - 240); c.close_path(); fyll(c, (122, 32, 40)); [(c.arc(x + sg * 206, y - 110 + k * 66, 11, 0, 7), fyll(c, GOLD)) for k in range(2)]
            for k, (b, yy) in enumerate(((74, -226), (88, -262), (98, -304))): c.move_to(x - b * .7, y + yy - 44); c.curve_to(x - b * 1.1, y + yy + 30, x - b * .3, y + yy + 46, x, y + yy + 34); c.curve_to(x + b * .3, y + yy + 46, x + b * 1.1, y + yy + 30, x + b * .7, y + yy - 44); c.close_path(); fyll(c, ((230, 226, 218), (242, 238, 230), (255, 252, 246))[k])
        with Vid(c, x, y - 330, 1., .030 * math.sin(t * math.pi + .5), 0, g):
            Y = y - 470
            rutan(c, x - 146, Y - 92, 292, 196, 84); lin(c, x - 146, 0, x + 146, 0, (0, (134, 88, 56), 1), (1, (72, 44, 30), 1)); c.fill()
            [(c.arc(x + sg * 120, Y + 16, 25, 0, 7), fyll(c, HUD2)) for sg in (-1, 1)]
            rutan(c, x - 120, Y - 118, 240, 246, 104); lin(c, x - 120, 0, x + 120, 0, (0, (255, 220, 188), 1), (.6, HUD, 1), (1, (226, 172, 136), 1)); c.fill()
            c.move_to(x - 132, Y - 14); c.curve_to(x - 168, Y - 150, x - 84, Y - 196, x, Y - 192); c.curve_to(x + 84, Y - 196, x + 168, Y - 150, x + 132, Y - 14); c.curve_to(x + 120, Y - 70, x + 88, Y - 104, x + 20, Y - 112); c.curve_to(x - 40, Y - 118, x - 108, Y - 90, x - 132, Y - 14); c.close_path(); lin(c, 0, Y - 190, 0, Y, (0, (146, 98, 62), 1), (1, HAR, 1)); c.fill()
            [(c.arc(x + sg * 78, Y + 62, 24, 0, 7), fyll(c, (240, 130, 110), .28)) for sg in (-1, 1)]
            for sg in (-1, 1):      # peruklockar vid öronen
                for k in range(2): lx, ly = x + sg * 138, Y + 22 + k * 52; c.save(); c.translate(lx, ly); c.scale(1, .68); c.arc(0, 0, 40, 0, 7); c.restore(); lin(c, lx, ly - 28, lx, ly + 28, (0, (150, 102, 66), 1), (1, (78, 48, 32), 1)); c.fill(); c.save(); c.translate(lx, ly); c.scale(1, .68); c.arc(0, 0, 18, 0, 7); c.restore(); fyll(c, (66, 40, 28))
            s.ogon(c, x, Y + 2, t, pup, blick); c.move_to(x - 4, Y + 8); c.curve_to(x + 26, Y + 48, x + 16, Y + 58, x - 14, Y + 54); c.set_line_width(8); c.set_line_cap(1); c.set_source_rgba(*f01((206, 146, 112))); c.stroke()
            c.move_to(x - 42, Y + 80); c.curve_to(x - 20, Y + 80 + 26 * glad, x + 20, Y + 80 + 26 * glad, x + 42, Y + 80); c.set_line_width(9); c.set_source_rgba(*f01((154, 72, 62))); c.stroke()
    def te(s, c, y, t):
        """tekanna till höger och ljusstake till vänster"""
        x = 872
        with Vid(c, x, y, .82):
            c.move_to(x - 96, y - 88); c.curve_to(x - 170, y - 90, x - 158, y - 150, x - 196, y - 168); c.set_line_width(26); c.set_line_cap(1); c.set_source_rgba(*f01((236, 234, 232))); c.stroke(); c.arc(x + 104, y - 96, 46, -1.6, 1.6); c.set_line_width(16); c.stroke()
            c.save(); c.translate(x, y - 84); c.scale(1, .80); c.arc(0, 0, 112, 0, 7); c.restore(); lin(c, x - 110, 0, x + 110, 0, (0, VIT, 1), (1, (182, 184, 196), 1)); c.fill(); rutan(c, x - 56, y - 188, 112, 24, 12); fyll(c, BLA); c.arc(x, y - 200, 15, 0, 7); fyll(c, BLA)
            for v in range(6): q = v * math.pi / 3; c.arc(x + math.cos(q) * 30, y - 84 + math.sin(q) * 26, 13, 0, 7); fyll(c, BLA, .8)
            c.arc(x, y - 84, 13, 0, 7); fyll(c, GOLD)
            for k in range(3): z = (t * .5 + k / 3) % 1; c.move_to(x - 196 + 10 * math.sin(t * 2 + k), y - 190 - 120 * z); c.curve_to(x - 216, y - 220 - 120 * z, x - 176, y - 240 - 120 * z, x - 196, y - 270 - 120 * z); c.set_line_width(9); c.set_source_rgba(1, 1, 1, .30 * math.sin(z * math.pi)); c.stroke()
    def hus(s, c, x, y, t):
        """tegelhuset i London, skrattet sprutar ut genom fönstret"""
        slag_ = [3.5, 4.0, 4.5]; p = max([math.exp(-(t - q) * 7) for q in slag_ if t >= q] + [0.]); w, h = 580, 606
        with Vid(c, x, y, 1 + .025 * p, .010 * p * math.sin(t * 60)):
            X, Y = x - w / 2, y - h; c.rectangle(X, Y, w, h); lin(c, X, 0, X + w, 0, (0, (206, 112, 82), 1), (1, (136, 62, 58), 1)); c.fill()
            for r_ in range(22):
                for k in range(-1, 10): qx = X + k * 62 + (r_ % 2) * 31; a, b = max(X, qx), min(X + w, qx + 56); b > a and (c.rectangle(a, Y + 8 + r_ * 33, b - a, 27), fyll(c, (255, 210, 180), .05 + .05 * ((k * 7 + r_ * 3) % 4 == 0)))
            c.rectangle(X - 26, Y - 26, w + 52, 34); fyll(c, (240, 226, 204)); rutan(c, X + 60, Y - 130, 90, 110, 6); fyll(c, (120, 56, 54)); [(rutan(c, X + 68 + k * 38, Y - 156, 30, 34, 5), fyll(c, (196, 112, 80))) for k in range(2)]
            for k in range(3): z = (t * .45 + k / 3) % 1; c.arc(X + 104 + 46 * z + 12 * math.sin(t * 2 + k), Y - 170 - 110 * z, 18 + 26 * z, 0, 7); fyll(c, (255, 240, 230), .22 * (1 - z))
            def fonster(fx, fy, b, hh, ljus):
                c.rectangle(fx - b / 2 - 14, fy - 14, b + 28, hh + 28); fyll(c, (244, 234, 216)); c.rectangle(fx - b / 2, fy, b, hh); fyll(c, mix((96, 136, 164), (255, 226, 150), ljus)); sken(c, fx, fy + hh / 2, b * 1.5, GOLD, .5 * ljus)
                for k in range(1, 3): c.rectangle(fx - b / 2 + b * k / 3 - 4, fy, 8, hh); fyll(c, (244, 234, 216))
                for k in range(1, 4): c.rectangle(fx - b / 2, fy + hh * k / 4 - 4, b, 8 if k != 2 else 12); fyll(c, (244, 234, 216))
                c.rectangle(fx - b / 2 - 26, fy + hh + 10, b + 52, 16); fyll(c, (224, 208, 186))
            [fonster(x + dx, Y + 44, 104, 122, 0) for dx in (-178, 178)]; fonster(x, Y + 44, 104, 122, 0); fonster(x + 104, y - 372, 250, 236, .30 + .5 * p); c.save(); c.rectangle(X, y - 400, 300, 398); c.clip(); rutan(c, X + 54, y - 340, 148, 420, 60); fyll(c, (244, 234, 216)); rutan(c, X + 68, y - 324, 120, 410, 50); fyll(c, (34, 66, 84)); c.restore(); c.rectangle(X + 54, y - 4, 148, 10); fyll(c, (200, 190, 176)); [(rutan(c, X + 82 + k * 50, y - 240 + q * 112, 42, 92, 6), c.set_line_width(4), c.set_source_rgba(*f01((90, 132, 150))), c.stroke()) for k in range(2) for q in range(2)]; c.arc(X + 176, y - 130, 8, 0, 7); fyll(c, GOLD)
        for j, (q, text, dx, dy, st, ro) in enumerate(((3.0, "ha", 150, -330, 110, .1), (3.5, "HA HA", -110, -350, 160, -.12), (4.0, "HA", 190, -400, 200, .16), (4.5, "HA HA HA", -90, -290, 160, -.06))):
            u = t - q
            if u > -.02: z = fjader(u / .35); ox, oy = x + 104, y - 270; c.save(); lagg(c, s.ha(text, st), ox + (dx - 0) * z * 1. + 8 * math.sin(t * 30 + j), oy + (dy + 120) * z - 40 * u, 1 - inut((u - (.3 if j == 0 else .5)) / .25), .2 + .8 * z, ro, True); c.restore()
    def ha(s, text, st):
        k = ("HA", text, st)
        if k not in PAPP:
            from PIL import Image, ImageDraw
            F = tt(st, 900); b = F.getbbox(text, stroke_width=14); im = Image.new("RGBA", (b[2] - b[0] + 20, b[3] - b[1] + 20), (0, 0, 0, 0)); ImageDraw.Draw(im).text((10 - b[0], 10 - b[1]), text, font=F, fill=GOLD + (255,), stroke_width=14, stroke_fill=(60, 30, 40, 255)); PAPP[k] = (A.surf(im), im.width, im.height, 0)
        return PAPP[k]
    def oga(s, c, x, y, t):
        """närbild på pappans öga. huden blir kall och blå, pupillen växer i slaget vid 6,5"""
        kall = inut((t - 5.3) / 1.1); q = fjader((t - 6.5) / .5) if t > 6.5 else 0; hud = mix(HUD, (150, 176, 206), kall); hud2 = mix(HUD2, (92, 118, 160), kall); sk = 3 * math.sin(t * 46) * kall
        c.rectangle(-700, -700, W + 1400, H + 1400); g = C.RadialGradient(x, y, 100, x, y, 1000); g.add_color_stop_rgba(0, *f01(hud)); g.add_color_stop_rgba(.5, *f01(mix(hud, hud2, .5))); g.add_color_stop_rgba(1, *f01(mix(hud2, (20, 24, 50), .55))); c.set_source(g); c.fill(); x += sk
        opp = 1 - .9 * math.exp(-((t - 5.95) / .05) ** 2); u, n = 250 * opp * (1 + .12 * q), 190 * opp
        def form(): c.move_to(x - 410, y + 30); c.curve_to(x - 240, y - u * 1.25, x + 210, y - u * 1.3, x + 410, y - 10); c.curve_to(x + 230, y + n * 1.2, x - 220, y + n * 1.25, x - 410, y + 30); c.close_path()
        for k, a in ((1.28, .20), (1.14, .25)):
            with Vid(c, x, y, k): form(); fyll(c, hud2, a)
        form(); fyll(c, mix(VIT, (222, 234, 248), kall)); c.save(); form(); c.clip()
        for k in range(9):      # fina ådror
            v = (-.5 + k * .12) + (math.pi if k % 2 else 0); c.move_to(x + math.cos(v) * 410, y + math.sin(v) * 130); c.curve_to(x + math.cos(v) * 350, y + math.sin(v) * 150, x + math.cos(v + .1) * 310, y + math.sin(v) * 90, x + math.cos(v) * 250, y + math.sin(v + .1) * 110); c.set_line_width(4); c.set_source_rgba(*f01((220, 80, 80), .34)); c.stroke()
        R_ = 196; g = C.RadialGradient(x, y - 6, 20, x, y - 6, R_); g.add_color_stop_rgba(0, *f01((196, 142, 62))); g.add_color_stop_rgba(.7, *f01((126, 84, 40))); g.add_color_stop_rgba(1, *f01((52, 32, 24))); c.set_source(g); c.arc(x, y - 6, R_, 0, 7); c.fill()
        for k in range(48): v = k * math.pi / 24; c.move_to(x + math.cos(v) * 60, y - 6 + math.sin(v) * 60); c.line_to(x + math.cos(v) * (R_ - 14), y - 6 + math.sin(v) * (R_ - 14)); c.set_line_width(5); c.set_source_rgba(*f01((255, 214, 130) if k % 2 else (70, 42, 24), .34)); c.stroke()
        p = 62 + 14 * kall + 96 * q + 4 * math.sin(t * 9); c.arc(x, y - 6, p, 0, 7); fyll(c, (8, 8, 14)); c.arc(x - 66, y - 82, 34, 0, 7); fyll(c, VIT, .92); c.arc(x + 62, y + 58, 16, 0, 7); fyll(c, VIT, .5)
        c.save(); c.translate(0, -30); form(); c.restore(); c.set_line_width(60); c.set_source_rgba(0, 0, 20 / 255, .18); c.stroke(); c.restore()
        form(); c.set_line_width(13); c.set_line_join(1); c.set_source_rgba(*f01((70, 44, 40))); c.stroke()
        for k in range(13):      # fransarna sitter på övre kanten
            z = (k + .8) / 13.6; m = 1 - z; bx = m ** 3 * (x - 410) + 3 * m * m * z * (x - 240) + 3 * m * z * z * (x + 210) + z ** 3 * (x + 410); by = m ** 3 * (y + 30) + 3 * m * m * z * (y - u * 1.25) + 3 * m * z * z * (y - u * 1.3) + z ** 3 * (y - 10); l = 62 + 26 * math.sin(z * math.pi); v = -math.pi / 2 + (z - .5) * 1.5; c.move_to(bx, by); c.curve_to(bx + math.cos(v) * l * .5, by + math.sin(v) * l * .4, bx + math.cos(v) * l * .8, by + math.sin(v) * l * .8, bx + math.cos(v + .12) * l, by + math.sin(v + .12) * l); c.set_line_width(11); c.set_line_cap(1); c.set_source_rgba(*f01((60, 38, 34))); c.stroke()
        c.move_to(x - 420, y - 300 - 40 * q); c.curve_to(x - 220, y - 420 - 60 * q, x + 180, y - 430 - 60 * q, x + 420, y - 290); c.set_line_width(56); c.set_line_cap(1); c.set_source_rgba(*f01(mix((98, 64, 44), (62, 62, 84), kall * .6))); c.stroke()
    def brev(s, c, t):
        """Brandes anteckning: fem namn ur brevet. GIFTIG slår vid 8,0 och bockarna vid 9,0"""
        w, h = 740, 760; x, y = OX, OY + 50; X, Y = x - w / 2, y - h / 2
        with Vid(c, x, y, 1, -.022 + .004 * math.sin(t * 2)):
            rutan(c, X + 12, Y + 20, w, h, 8); fyll(c, (0, 0, 0), .26); rutan(c, X, Y, w, h, 8); lin(c, X, Y, X + w, Y + h, (0, (255, 246, 218), 1), (1, (228, 204, 156), 1)); c.fill(); c.rectangle(X, y - 2, w, 4); fyll(c, (150, 116, 70), .22)
            lagg(c, lapp("3 oktober 1799", 66, (70, 42, 30), 900), x, Y + 78, mitt=True); c.rectangle(X + 54, Y + 130, w - 108, 5); fyll(c, (70, 42, 30), .8)
            byt = kl((t - 8.55) / .12)
            if byt < 1: c.push_group(); [svamp(c, x + dx, Y + 660, hh, bb, sway=sv) for dx, hh, bb, sv in ((-170, 300, 130, -.5), (172, 330, 140, .5), (0, 460, 200, .12))]; c.pop_group_to_source(); c.paint_with_alpha(1 - byt)
            c.push_group()
            for k, text in enumerate(("Pappan, 40 år", "Martha, 18", "Harriet, 12", "Charlotte, 10", "Edward, 8")):
                ry = Y + 200 + k * 114; lagg(c, lapp(text, 60, (70, 42, 30), 700), X + 70, ry - 38); c.rectangle(X + 54, ry + 54, w - 108, 2); fyll(c, (70, 42, 30), .25); u = t - 9.0 - k * .09; rutan(c, X + w - 144, ry - 34, 68, 68, 8); c.set_line_width(5); c.set_source_rgba(*f01((70, 42, 30), .6)); c.stroke(); u > 0 and bock(c, X + w - 110, ry, 1.25, (30, 140, 76), u / .14)
            c.pop_group_to_source(); c.paint_with_alpha(byt)
        a = 1 - kl((t - 8.55) / .10)
        if a > 0: c.push_group(); slastampel(c, t, 8.0, "GIFTIG", x, y + 70, rot=-.16, st=180); c.pop_group_to_source(); c.paint_with_alpha(a)
    # ---------- scenerna
    def scen(s, i, c, t):
        if i in (0, 5):
            T = t if i == 0 else t - s.sl; m = kl((t - .90) / .12) if i == 0 else 0; tim = 8 + (ut((t - .82) / .34) if i == 0 else 0); hopp = .25 * math.exp(-max(0, t - s.st[5]) * 6) if i == 5 else 0
            s.klocka(c, 856, 862, 80, tim, T); c.save(); c.rectangle(-900, -900, W + 1800, 900 + MARK - 12); c.clip(); s.pappa(c, OX, MARK + 26, T, blick=(0, 12) if -1.2 < T < .8 else (0, 0)); c.restore(); s.te(c, MARK + 44, T)
            s.skal_(c, OX, MARK + 66, T)
            if m > 0:      # allt blir svart: mörkret sluter sig, bara ögonen och klockan är kvar
                r = 1500 * (1 - m) ** 1.4; c.set_fill_rule(1); c.rectangle(-900, -900, W + 1800, H + 1800); c.new_sub_path(); c.arc(OX, MARK + 26 - 468, max(r, .1), 0, 7); fyll(c, (3, 4, 8), .985); c.set_fill_rule(0)
                if t > .97:
                    u = t - 1.0; z = fjader(u / .4); bl = (16 * math.sin(max(0, u - .35) * 5.2), 0); s.klocka(c, 856, 862, 80, tim, T, .62); s.ogon(c, OX, MARK + 26 - 468, t + .4, 15 + 15 * z, bl, z, True, 1.25)
        elif i == 1: sken(c, 190, 1010, 420, (255, 244, 190), .75); c.arc(150, 1010, 84, 0, 7); fyll(c, (255, 240, 176)); s.hus(c, OX + 20, MARK + 14, t)
        elif i == 2: s.oga(c, OX, OY - 10, t)
        elif i == 3: s.brev(c, t)
        elif i == 4:
            u = t - s.st[4]; sken(c, OX, OY - 60, 640, GOLD, .5); st = ut((u + .1) / .5); c.save(); c.rectangle(-900, -900, W + 1800, 900 + MARK - 14); c.clip()
            for k in range(14): v = k * math.pi / 7 + t * .22; c.move_to(OX, OY - 60); c.line_to(OX + math.cos(v) * 1100, OY - 60 + math.sin(v) * 1100); c.line_to(OX + math.cos(v + .2) * 1100, OY - 60 + math.sin(v + .2) * 1100); c.close_path(); fyll(c, GOLD, .07 * st)
            c.restore(); s.skal_(c, OX, MARK + 66, t, 1.1, st * .86, .7); slastampel(c, t, 10.75, "NARKOTIKA", OX, OY + 90)
    def text(s, c, t):
        r = s.rad_; b = s.st; n0 = 0 if t < 3 else 99; r(c, "Han trodde att det", 246, t, n0, b[1], 104); r(c, "var *vanlig svamp*", 356, t, n0, b[1], 104); r(c, "En timme senare", 474, t, 1.0, b[1], 104); r(c, "blev allt  !svart!", 584, t, 1.0, b[1], 104)
        r(c, "London *1799*", 262, t, b[1] + .05, b[2], 118); r(c, "Hans son kunde", 390, t, 3.5, b[2], 104); r(c, "inte sluta  !skratta!", 500, t, 3.5, b[2], 104)
        r(c, "Pappan blev *yr* och *kall*", 262, t, b[2] + .05, b[3], 90); r(c, "och trodde han skulle  !dö!", 378, t, 6.5, b[3], 90)
        r(c, "Han som behandlade dem", 262, t, b[3] + .05, b[4], 84); r(c, "kallade svampen  !giftig!", 370, t, 8.0, b[4], 84); r(c, "Alla *överlevde*", 490, t, 9.0, b[4], 96)
        r(c, "Det var troligen", 262, t, b[4] + .05, b[5], 112); r(c, "*toppslätskivling*", 382, t, b[4] + .05, b[5], 112); r(c, "Magisk svamp och  !narkotika!  idag", 528, t, 10.75, b[5], 78)
        r(c, "Hade du ätit svampen", 262, t, b[5] + .05, 99, 100); r(c, "*din pappa* plockat?", 378, t, b[5] + .3, 99, 100); r(c, "Toppslätskivlingen är narkotika i Sverige", 518, t, b[5] + .7, 99, 42)
        if t > b[5] + .4: lagg(c, s.L, 84, 190, inut((t - b[5] - .4) / .3) * (1 - kl((t - s.sl + .12) / .12)))
if __name__ == "__main__": kor("frukosten")
