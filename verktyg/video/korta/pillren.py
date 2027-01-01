"""Klipp 5: Svampens ämne blev rosa piller på ett läkemedelsbolag.
Källor lästa 1 jan 2027: Hofmann, LSD My Problem Child kap. 5 och 6 (psilocybin publicerat mars 1958, Sandoz brev 23 augusti 1965: all tillverkning och distribution stoppas, även psilocybin),
Time 16 juni 1958 (lämnas bara ut till välrenommerade medicinska forskare), Nutt & Carhart-Harris, JAMA Psychiatry 2021 (Indocybin till psykiatrisk forskning),
Erowid Psilocybin Timeline (små rosa piller 1960), Högsta domstolen NJA 1995 s. 219 (regeringen 1966: psilocybin ska anses som narkotika, SFS 1966:694)."""
from motor import *
ROSA, ROSA2, ROSA0 = (255, 134, 168), (206, 66, 112), (255, 196, 212); HUD, GRA = (244, 200, 168), (196, 200, 206)
def piller(c, x, y, r, rot=0., a=1., platt=.60, skara=True):
    """rund rosa tablett snett ovanifrån"""
    with Vid(c, x, y, 1, rot):
        d = r * .46
        for yy, f in ((y + d, ROSA2), (y, None)):
            c.save(); c.translate(x, yy); c.scale(1, platt); c.arc(0, 0, r, 0, 7); c.restore()
            if f: fyll(c, f, a); c.rectangle(x - r, y, 2 * r, d); lin(c, x - r, 0, x + r, 0, (0, (236, 104, 146), a), (.35, (244, 120, 158), a), (1, (168, 44, 92), a)); c.fill()
            else: lin(c, x - r, y - r * platt, x + r, y + r * platt, (0, ROSA0, a), (.5, ROSA, a), (1, (240, 108, 148), a)); c.fill()
        if skara: c.move_to(x - r * .62, y + r * .10); c.line_to(x + r * .62, y - r * .10); c.set_line_width(max(2, r * .10)); c.set_line_cap(1); c.set_source_rgba(*f01(ROSA2, .75 * a)); c.stroke()
        c.save(); c.translate(x - r * .34, y - r * platt * .46); c.rotate(-.3); c.scale(1, .36); c.arc(0, 0, r * .26, 0, 7); c.restore(); fyll(c, VIT, .55 * a)
def hogen():
    """var varje piller ligger i burken, nedifrån och upp"""
    R = random.Random(12); P = []
    for rad_ in range(9):
        n = 5 if rad_ % 2 == 0 else 4
        for k in range(n): P.append(((k - (n - 1) / 2) * 78 + R.uniform(-9, 9), -44 - rad_ * 38 + R.uniform(-5, 5), R.uniform(-.5, .5)))
    return P
HOG = hogen()
class Klipp(Film):
    START = (0, 5, 10, 15, 20, 24); LANGD = 29; SMALL = (1.0, 3.5, 6.5, 8.0, 10.75); TONART, NAMN = 27, "pillren"
    LJUD = [(lambda q: lambda poff, glimt, svep, spu: (poff(210, .10), q, 1.5, 0))(5.25 + .5 * k) for k in range(5) if k != 2] + [lambda poff, glimt, svep, spu: (glimt(1480), 3.5, .8, 0)]
    def bygg(s):
        s.v = Varld(((6, 34, 44), (14, 74, 84), (64, 148, 144), (16, 78, 86), (8, 50, 60), (190, 255, 236)), skog=False, seed=21); s.L = A.LOG
        def hyllor(farg, ys, n, frO, sk, a):
            """laboratoriets hyllor med kolvar och flaskor, bara silhuetter"""
            def r(c):
                R = random.Random(frO)
                for y in ys:
                    c.rectangle(0, y, W + 700, 16 * sk); fyll(c, farg); x = 20
                    while x < W + 660:
                        b = R.uniform(50, 96) * sk; h = R.uniform(90, 170) * sk; typ = R.choice((0, 1, 2)); ft = tuple(int(q * R.uniform(.86, 1.14)) for q in farg)
                        if typ == 0: rutan(c, x, y - h, b, h, 12); fyll(c, ft); rutan(c, x + b * .25, y - h - 22 * sk, b * .5, 30 * sk, 5); fyll(c, ft)
                        elif typ == 1: c.move_to(x + b * .36, y - h); c.line_to(x + b * .64, y - h); c.line_to(x + b * .64, y - h * .6); c.line_to(x + b * 1.1, y); c.line_to(x - b * .1, y); c.line_to(x + b * .36, y - h * .6); c.close_path(); fyll(c, ft)
                        else: c.arc(x + b * .5, y - b * .55, b * .55, 0, 7); fyll(c, ft); c.rectangle(x + b * .36, y - h, b * .28, h * .6); fyll(c, ft)
                        R.random() < .5 and (c.rectangle(x + b * .2, y - h * .34, b * .5, h * .16), fyll(c, (200, 240, 230), a)); x += b + R.uniform(26, 70) * sk
            return A.lager(W + 700, r)
        s.v.trad = [(hyllor((24, 98, 104), (900, 1130, 1360), 12, 4, 1., .22), .3), (hyllor((10, 58, 68), (MARK - 4,), 9, 8, 1.5, .16), .8)]
        def bank(c):
            lin(c, 0, MARK - 14, 0, H, (0, (150, 214, 206), 1), (.022, (150, 214, 206), 1), (.024, (30, 104, 108), 1), (.5, (12, 60, 70), 1), (1, (6, 34, 44), 1)); c.rectangle(-60, MARK - 14, W + 120, H); c.fill()
            for k in range(5): rutan(c, -30 + k * 232, MARK + 70, 208, 620, 12); c.set_line_width(4); c.set_source_rgba(*f01((120, 196, 190), .16)); c.stroke()
        s.v.mark = A.lager(W, bank)
    def varld(s, i): return s.v
    def sammanhang(s, i): return i == 2
    # ---------- saker
    def burk(s, c, x, y, t, niva=41, svampen=0., fall=None, etikett="PSILOCYBIN", eslag=-9., ljus=1.):
        """apoteksburk av glas. niva = antal piller, svampen = hur mycket svamp som sticker upp, fall = tid då pillren började falla"""
        sken(c, x, y - 260, 520, (255, 170, 196), .36 * ljus); w, h = 470, 440
        c.save(); c.translate(x, y + 2); c.scale(1, .10); c.arc(0, 0, w * .56, 0, 7); c.restore(); fyll(c, (0, 20, 26), .45)
        rutan(c, x - w / 2, y - h, w, h, 54); fyll(c, (210, 250, 244), .20)
        bak = [q for q in range(niva) if q % 3 == 0]; fram = [q for q in range(niva) if q % 3]
        def rita(L):
            for q in L:
                px, py, r = HOG[q]; dy = 0
                if fall is not None:
                    u = t - fall - q * .013; z = kl(u / .24)
                    if z <= 0: continue
                    dy = -440 * (1 - z * z)
                    if z >= 1: dy = -16 * math.sin(kl((u - .24) / .14) * math.pi)
                piller(c, x + px, y + py + dy, 46, r, kl(z / .3) if fall is not None else 1.)
        rita(bak)
        if svampen > .01: [svamp(c, x + dx, y - 60, h_, b_, vax=svampen, sway=.30 * math.sin(t * 2.1 + f_), glod=g_) for dx, h_, b_, f_, g_ in ((-132, 610, 158, 1.2, 0), (138, 640, 166, 2.6, 0), (0, 752, 270, 0, .8))]
        rita(fram)
        rutan(c, x - w / 2, y - h, w, h, 54); c.set_line_width(9); c.set_source_rgba(*f01((226, 255, 250), .62)); c.stroke()
        rutan(c, x - w / 2 + 26, y - h + 50, 22, h - 150, 11); fyll(c, VIT, .42); rutan(c, x + w / 2 - 44, y - h + 60, 12, h - 220, 6); fyll(c, VIT, .22)
        rutan(c, x - w / 2 - 12, y - h - 26, w + 24, 46, 20); fyll(c, (214, 250, 244), .34); rutan(c, x - w / 2 - 12, y - h - 26, w + 24, 46, 20); c.set_line_width(6); c.set_source_rgba(*f01((232, 255, 250), .66)); c.stroke()
        q = kl((t - eslag + .10) / .10)
        if etikett and q > 0:
            with Vid(c, x, y - 190, 1.9 - .9 * q * q):
                rutan(c, x - 196, y - 262, 392, 144, 14); fyll(c, (255, 250, 238), q); rutan(c, x - 184, y - 250, 368, 120, 8); c.set_line_width(5); c.set_source_rgba(*f01(ROSA2, q)); c.stroke(); lagg(c, lapp(etikett, 58, INK, 900), x, y - 190, q, mitt=True)
    def skur(s, c, t, t0, x, y):
        """pillren sprutar ut i en kaskad när svampen försvinner"""
        u = t - t0; R = random.Random(8)
        if not 0 <= u < 1.3: return
        for k in range(22):
            v = -math.pi / 2 + R.uniform(-1.15, 1.15); f = R.uniform(760, 1560); px = x + math.cos(v) * f * u; py = y + math.sin(v) * f * u + 1750 * u * u; r = R.uniform(34, 62)
            py < 1900 and piller(c, px, py, r, R.uniform(-3, 3) + u * R.uniform(-7, 7), 1 - inut((u - .8) / .4))
    def kemist(s, c, x, y, t, glad=0.):
        """en kemist i vit rock bakom bänken. y = bänkens kant"""
        g = 5 * math.sin(t * math.pi * 2)
        with Vid(c, x, y, 1, .010 * math.sin(t * math.pi), 0, g * .5):
            c.move_to(x - 300, y + 90); c.curve_to(x - 310, y - 250, x - 230, y - 336, x - 90, y - 356); c.line_to(x + 90, y - 356); c.curve_to(x + 230, y - 336, x + 310, y - 250, x + 300, y + 90); c.close_path(); lin(c, x - 300, 0, x + 300, 0, (0, (255, 255, 255), 1), (.6, (228, 238, 242), 1), (1, (166, 190, 200), 1)); c.fill()
            c.move_to(x - 78, y - 360); c.line_to(x + 78, y - 360); c.line_to(x, y - 150); c.close_path(); fyll(c, (120, 176, 214)); c.move_to(x - 20, y - 352); c.line_to(x + 20, y - 352); c.line_to(x + 28, y - 220); c.line_to(x, y - 176); c.line_to(x - 28, y - 220); c.close_path(); fyll(c, (176, 50, 62))
            for sg in (-1, 1): c.move_to(x + sg * 74, y - 366); c.line_to(x + sg * 136, y - 336); c.line_to(x + sg * 96, y - 226); c.line_to(x, y - 130); c.close_path(); fyll(c, (246, 250, 252)); c.set_line_width(4)
        with Vid(c, x, y - 360, 1., .035 * math.sin(t * math.pi + .5), 0, g):
            Y = y - 492; rutan(c, x - 38, Y + 86, 76, 66, 18); fyll(c, (220, 170, 138))
            [(c.arc(x + sg * 124, Y + 10, 26, 0, 7), fyll(c, (230, 180, 148))) for sg in (-1, 1)]
            rutan(c, x - 124, Y - 128, 248, 256, 108); lin(c, x - 124, 0, x + 124, 0, (0, (255, 216, 186), 1), (1, (230, 180, 148), 1)); c.fill()
            for sg in (-1, 1): c.move_to(x + sg * 128, Y + 4); c.curve_to(x + sg * 150, Y - 90, x + sg * 110, Y - 130, x + sg * 84, Y - 124); c.curve_to(x + sg * 112, Y - 80, x + sg * 108, Y - 40, x + sg * 106, Y + 4); c.close_path(); fyll(c, GRA)
            c.move_to(x - 96, Y - 96); c.curve_to(x - 70, Y - 160, x + 60, Y - 166, x + 98, Y - 96); c.curve_to(x + 40, Y - 124, x - 40, Y - 118, x - 96, Y - 96); c.close_path(); fyll(c, (214, 218, 224))
            bl = 1 if (t * .9) % 1 > .07 else .1
            for sg in (-1, 1):
                ex, ey = x + sg * 52, Y + 2; c.arc(ex, ey, 42, 0, 7); fyll(c, (255, 255, 255), .92); c.save(); c.translate(ex, ey + 16); c.scale(1, bl); c.arc(0, 0, 15, 0, 7); c.restore(); fyll(c, INK); c.arc(ex - 5, ey + 9, 4.5 * bl, 0, 7); fyll(c, VIT); c.arc(ex, ey, 42, 0, 7); c.set_line_width(9); c.set_source_rgba(*f01((38, 46, 58))); c.stroke()
                c.move_to(ex - 30, Y - 58 - 16 * glad); c.curve_to(ex - 10, Y - 72 - 18 * glad, ex + 10, Y - 72 - 18 * glad, ex + 30, Y - 58 - 16 * glad); c.set_line_width(11); c.set_line_cap(1); c.set_source_rgba(*f01((168, 172, 180))); c.stroke()
            c.move_to(x - 10, Y); c.line_to(x + 10, Y); c.set_line_width(8); c.set_source_rgba(*f01((38, 46, 58))); c.stroke()
            if glad > .1: c.save(); c.translate(x, Y + 76); c.scale(1, .55 + .45 * glad); c.arc(0, 0, 24, 0, 7); c.restore(); fyll(c, (124, 44, 48))
            else: c.move_to(x - 30, Y + 76); c.curve_to(x - 10, Y + 86, x + 12, Y + 86, x + 30, Y + 74); c.set_line_width(9); c.set_line_cap(1); c.set_source_rgba(*f01((156, 82, 72))); c.stroke()
    def kolv(s, c, x, y, t):
        """glaskolv: svampen löses upp och blir vita kristaller vid 3,5"""
        q = ut((t - 3.42) / .22); sken(c, x, y - 200, 430, GOLD if q < .5 else (220, 255, 250), .30 + .3 * q)
        def form(): c.move_to(x - 62, y - 520); c.line_to(x + 62, y - 520); c.line_to(x + 62, y - 350); c.curve_to(x + 90, y - 270, x + 250, y - 70, x + 236, y - 30); c.curve_to(x + 232, y, x + 210, y, x + 196, y); c.line_to(x - 196, y); c.curve_to(x - 210, y, x - 232, y, x - 236, y - 30); c.curve_to(x - 250, y - 70, x - 90, y - 270, x - 62, y - 350); c.close_path()
        form(); fyll(c, (200, 244, 240), .34); c.save(); form(); c.clip(); yt = y - 224
        if q < 1: svamp(c, x, y - 18, 312, 168, sway=.3 * math.sin(t * 3), vax=1 - .9 * q, a=1 - q, glod=.3)
        c.move_to(x - 300, y + 10); [c.line_to(x + d, yt + 6 * math.sin(d / 30 + t * 8)) for d in range(-300, 301, 12)]; c.line_to(x + 300, y + 10); c.close_path(); f = tuple(int(a + (b - a) * q) for a, b in zip((214, 160, 84), (190, 240, 244))); lin(c, 0, yt, 0, y, (0, f, .62), (1, f, .82)); c.fill()
        for k in range(14): z = (t * (.7 + k % 4 * .12) + k * .37) % 1; c.arc(x - 150 + (k * 67) % 300, y - 10 - 215 * z, 5 + k % 4 * 2, 0, 7); fyll(c, VIT, .5 * (1 - z) * (1 - q))
        R = random.Random(5)
        for k in range(26):      # kristallerna växer som nålar
            z = fjader((t - 3.46 - k * .008) / .4)
            if z > .02: kx, ky, v, l = x + R.uniform(-170, 170), y - 14 - R.uniform(0, 70), R.uniform(-1.1, 1.1), R.uniform(60, 128) * z; c.move_to(kx - math.cos(v) * 10, ky - math.sin(v) * 10); c.line_to(kx + math.sin(v) * l, ky - math.cos(v) * l); c.line_to(kx + math.cos(v) * 10, ky + math.sin(v) * 10); c.close_path(); fyll(c, VIT if k % 3 else (196, 232, 240), .96)
        c.restore(); form(); c.set_line_width(10); c.set_line_join(1); c.set_source_rgba(*f01((232, 255, 252), .85)); c.stroke(); rutan(c, x - 82, y - 540, 164, 32, 14); fyll(c, (232, 255, 252), .9)
        c.move_to(x - 78, y - 290); c.line_to(x - 178, y - 110); c.set_line_width(14); c.set_line_cap(1); c.set_source_rgba(1, 1, 1, .5); c.stroke()
    def press(s, c, t):
        """tablettpressen: stampar ett piller varje halv sekund tills någon trycker på stoppknappen vid 8,0"""
        x, by = OX, MARK - 150; T = min(t, 8.0); fas = (T - 5.25) / .5; n = math.floor(fas); u = (fas - n) * .5      # u = tid sedan senaste slaget
        av = kl((t - 8.0) / .05); flytt = (n + inut((u - .12) / .26)) * 250; L = lambda f: tuple(int(q * (1 - .34 * av)) for q in f)
        sken(c, x, OY - 40, 560, (255, 170, 196) if av < .5 else (255, 70, 60), .34 + .2 * av * (.5 + .5 * math.sin(t * 14)))
        for dx in (-330, 330): rutan(c, x + dx - 30, by + 30, 60, 180, 8); fyll(c, L((66, 92, 104)))
        for sg in (-1, 1): rutan(c, x + sg * 216 - 36, by - 560, 72, 590, 14); lin(c, x + sg * 216 - 36, 0, x + sg * 216 + 36, 0, (0, L((232, 240, 244)), 1), (1, L((134, 156, 168)), 1)); c.fill()
        ned = math.exp(-((u) / .05) ** 2) + math.exp(-((u - .5) / .09) ** 2) * (av < .5); ned = kl(ned) if t < 8.0 else .0; hy = by - 262 + 168 * ned      # stämpeln
        rutan(c, x - 46, by - 560, 92, hy - by + 470, 10); lin(c, x - 46, 0, x + 46, 0, (0, L((244, 248, 250)), 1), (.5, L((170, 190, 200)), 1), (1, L((98, 120, 134)), 1)); c.fill()
        rutan(c, x - 118, hy - 92, 236, 92, 18); lin(c, x - 118, 0, x + 118, 0, (0, L((255, 214, 92)), 1), (1, L((206, 140, 40)), 1)); c.fill()
        rutan(c, x - 300, by - 640, 600, 150, 30); lin(c, 0, by - 640, 0, by - 490, (0, L((250, 252, 252)), 1), (1, L((176, 196, 204)), 1)); c.fill(); lagg(c, lapp("PSILOCYBIN", 66, INK, 900), x - 46, by - 566, mitt=True); c.arc(x + 236, by - 566, 28, 0, 7); fyll(c, GRON if av < .5 else RED); sken(c, x + 236, by - 566, 90, GRON if av < .5 else (255, 80, 60), .6)
        for k in range(-3, 5):      # pillren på bandet, pressade till höger om stämpeln
            nr = math.floor(flytt / 250) - k; px = x + flytt - nr * 250; gjord = px > x + 2 or (abs(px - x) <= 2 and u >= 0 and t >= 5.25)
            if -140 < px < W + 140: gjord and piller(c, px, by - 42, 92, 0) or (not gjord and [(c.arc(px + dx, by - 12 - dy, 15, 0, 7), fyll(c, L((255, 222, 232)))) for dx, dy in ((-34, 0), (-12, 0), (12, 0), (34, 0), (-22, 20), (0, 22), (22, 20), (0, 40))])
        rutan(c, -60, by, W + 120, 62, 31); lin(c, 0, by, 0, by + 62, (0, L((72, 82, 96)), 1), (1, L((30, 36, 48)), 1)); c.fill()
        for k in range(-2, 12): qx = k * 120 + flytt % 120; c.arc(qx, by + 31, 15, 0, 7); fyll(c, L((150, 166, 176)))
        if u < .2 and t < 8.0 and t >= 5.2:
            for k in range(8): v = k * math.pi / 4 + .3; d = 110 + 330 * u; c.arc(x + math.cos(v) * d, by - 40 + math.sin(v) * d * .4, 11 * (1 - u / .2), 0, 7); fyll(c, ROSA0, .9)
    def kedja(s, c, x, y, t, t0):
        """en kedja smäller runt burken"""
        q = kl((t - t0 + .12) / .12)
        if q <= 0: return
        for sg in (-1, 1):
            for k in range(-6, 7):
                z = k / 6; px, py = x + z * 262 * (1 + 1.6 * (1 - q)), y - 236 + sg * z * 190
                with Vid(c, px, py, 1, sg * .627): hl = 17 if k % 2 else 9; rutan(c, px - 36, py - hl, 72, 2 * hl, hl); c.set_line_width(12); c.set_source_rgba(*f01((62, 72, 88), q)); c.stroke_preserve(); c.set_line_width(5); c.set_source_rgba(*f01((190, 204, 214), q)); c.stroke()
    # ---------- scenerna
    def scen(s, i, c, t):
        if i in (0, 5):
            y = MARK + 24
            if i == 0 and t >= .94:
                v = 1 - ut((t - .94) / .12); hopp = 40 * math.sin(kl((t - 1.0) / .30) * math.pi); s.burk(c, OX, y - hopp, t, 41, v, eslag=1.0); s.skur(c, t, 1.0, OX, y - 420)
            else: tt_ = t if i == 0 else t - s.sl; s.burk(c, OX, y, tt_, 41, 1., etikett=None if i == 0 else "PSILOCYBIN") if i == 0 or t < s.sl - .10 else s.burk(c, OX, y, tt_, 41, 1., etikett=None)
        elif i == 1:
            c.save(); c.rectangle(-400, 0, W + 800, MARK - 12); c.clip(); s.kemist(c, OX, MARK - 64, t, ut((t - 3.5) / .2)); c.restore()
            with Vid(c, OX, MARK + 62, .86): s.kolv(c, OX, MARK + 62, t); slastampel(c, t, 3.5, "PSILOCYBIN", OX, MARK - 232, rot=-.06, f=(20, 120, 126), st=96)
        elif i in (2, 3):
            s.press(c, t)
            if t < 7.9: slastampel(c, t, 6.5, "BARA FORSKARE", OX, MARK + 20, rot=-.05, f=(20, 120, 126), st=84)
            slastampel(c, t, 8.0, "STOPP", OX, OY + 30, st=190)
        elif i == 4:
            s.burk(c, OX, MARK + 24, t, 41, 0., fall=s.st[4] - .28, etikett=None if t > 10.7 else "PSILOCYBIN"); s.kedja(c, OX, MARK + 24, t, 10.75); slastampel(c, t, 10.75, "NARKOTIKA", OX, MARK - 205, rot=-.08)
    def text(s, c, t):
        r = s.rad_; b = s.st; n0 = 0 if t < 3 else 99; r(c, "Svampens ämne", 262, t, n0, b[1], 122); r(c, "blev *rosa piller*", 392, t, n0, b[1], 122); r(c, "på ett *läkemedelsbolag*", 534, t, 1.0, b[1], 86)
        r(c, "*1958* hittade en kemist", 270, t, b[1] + .05, b[2], 88); r(c, "ämnet i *svampen*", 386, t, b[1] + .25, b[2], 104)
        r(c, "*1960* kom pillren", 262, t, b[2] + .05, b[3], 108); r(c, "Bara för !forskare!", 386, t, 6.5, b[3], 100)
        r(c, "*1965* slutade bolaget", 270, t, b[3] + .05, b[4], 92); r(c, "att göra !pillren!", 388, t, 8.0, b[4], 100)
        r(c, "*1966* blev ämnet", 262, t, b[4] + .05, b[5], 108); r(c, "!narkotika! i Sverige", 386, t, 10.75, b[5], 96)
        r(c, "*Medicin* eller", 262, t, b[5] + .05, 99, 122); r(c, "!narkotika!?", 400, t, b[5] + .3, 99, 122); r(c, "Ämnet och svampen är narkotika i Sverige", 556, t, b[5] + .9, 99, 42)
        if t > b[5] + .4: lagg(c, s.L, 84, 190, inut((t - b[5] - .4) / .3) * (1 - kl((t - s.sl + .12) / .12)))
if __name__ == "__main__": kor("pillren")
