"""Klipp 4: Att vara hög var inte ett brott i Sverige före 1988.
Källor lästa 31 dec 2026: prop. 1992/93:142 s. 1, 7, 9 och 11 (eget bruk brottsligt 1 juli 1988, bara böter, tvångsmedel saknades, fängelse 1 juli 1993 gör urinprov möjligt),
prop. 1987/88:71 (innehav redan straffbart, konsumtionen inte), Brå Kortanalys 1/2016 (prov sedan 1993). Svampen 1997: Läkartidningen 96(7):746."""
from motor import *
HUD, HAR, JEANS, GUL = (246, 200, 164), (232, 184, 92), (74, 118, 176), (246, 206, 70)
class Klipp(Film):
    START = (0, 5, 10, 15, 20, 24); LANGD = 29; SMALL = (1.0, 3.5, 5.5, 6.5, 8.0, 9.0, 10.75); TONART, NAMN = 29, "bruket"
    def bygg(s):
        s.v = Varld(((26, 12, 34), (78, 32, 62), (186, 92, 76), (56, 26, 54), (36, 18, 40), (255, 176, 110)), skog=False, seed=13); s.L = A.LOG
        def stad(farg, n, h0, h1, frO, a):
            def r(c):
                R = random.Random(frO); b = (W + 700) / n
                for i in range(n):
                    h = R.uniform(h0, h1); x = i * b; c.rectangle(x, MARK - h, b + 3, h + 60); kk = R.uniform(.80, 1.16); fyll(c, tuple(int(q * kk) for q in farg))
                    for yy in range(int(MARK - h + 34), MARK - 40, 58):
                        for k in range(3):
                            if R.random() < .34: c.rectangle(x + b * (.16 + .26 * k), yy, b * .13, 28); fyll(c, (255, 204, 120), a)
            return A.lager(W + 700, r)
        s.v.trad = [(stad((74, 34, 66), 11, 300, 640, 4, .35), .3), (stad((50, 24, 50), 8, 140, 420, 8, .55), .8)]
    def varld(s, i): return s.v
    def virvel(s, c, x, y, r, t, a=1.):
        """färgad spiral och svampar som snurrar bakom huvudet"""
        sken(c, x, y, r * 1.5, GOLD, .34 * a)
        for arm, f in enumerate((GOLD, (240, 104, 92), (120, 210, 190))):
            c.new_path()
            for k in range(70):
                q = k / 69; v = q * 5.4 + arm * 2.094 - t * 2.4; c.line_to(x + math.cos(v) * r * (.30 + .70 * q), y + math.sin(v) * r * (.30 + .70 * q))
            c.set_line_width(24); c.set_line_cap(1); c.set_line_join(1); c.set_source_rgba(*f01(f, .80 * a)); c.stroke()
        for k in range(5):
            v = k * 2 * math.pi / 5 + t * .9; px, py = x + math.cos(v) * r * 1.30, y + math.sin(v) * r * .70
            with Vid(c, px, py, 1., .35 * math.sin(t * 2 + k)): svamp(c, px, py + 58, 118, 70, sway=.3 * math.sin(t * 3 + k), glod=.35)
    def kille(s, c, x, y, *a):
        with Vid(c, x, y, .92): s._kille(c, x, y, *a)
    def _kille(s, c, x, y, t, hog=1., blick=(0, 0), radd=0.):
        """en kille i jeansjacka 1988. y = marken, hog = snurrande ögon, radd = öppen mun"""
        g = 7 * math.sin(t * math.pi * 2)
        for sg in (-1, 1):
            rutan(c, x + sg * 58 - 44, y - 210, 88, 200, 20); lin(c, x + sg * 58 - 44, 0, x + sg * 58 + 44, 0, (0, (54, 60, 92), 1), (1, (32, 36, 62), 1)); c.fill(); rutan(c, x + sg * 66 - 58, y - 36, 116, 44, 20); fyll(c, (244, 240, 232)); c.rectangle(x + sg * 66 - 54, y - 6, 108, 12); fyll(c, (190, 60, 56))
        with Vid(c, x, y - 200, 1., .012 * math.sin(t * math.pi), 0, g * .4):
            for sg in (-1, 1):      # armarna
                c.move_to(x + sg * 118, y - 408); c.curve_to(x + sg * 178, y - 360, x + sg * 176, y - 280, x + sg * 158, y - 214); c.set_line_width(66); c.set_line_cap(1); c.set_source_rgba(*f01((58, 96, 148))); c.stroke(); c.arc(x + sg * 156, y - 186, 32, 0, 7); fyll(c, HUD)
            rutan(c, x - 138, y - 452, 276, 280, 52); lin(c, x - 138, 0, x + 138, 0, (0, (92, 140, 200), 1), (1, (52, 88, 140), 1)); c.fill()
            c.move_to(x - 46, y - 452); c.line_to(x + 46, y - 452); c.line_to(x + 34, y - 172); c.line_to(x - 34, y - 172); c.close_path(); fyll(c, (250, 244, 232))
            for sg in (-1, 1):
                c.move_to(x + sg * 30, y - 456); c.line_to(x + sg * 104, y - 446); c.line_to(x + sg * 62, y - 366); c.close_path(); fyll(c, (112, 160, 216)); rutan(c, x + sg * 88 - 32, y - 356, 64, 58, 8); fyll(c, (58, 96, 148)); c.arc(x + sg * 88, y - 344, 5, 0, 7); fyll(c, GOLD)
        with Vid(c, x, y - 450, 1., .05 * math.sin(t * math.pi + .6), 0, g):
            Y = y - 560
            rutan(c, x - 136, Y - 60, 272, 214, 70); lin(c, x - 136, 0, x + 136, 0, (0, (214, 160, 70), 1), (1, (168, 118, 48), 1)); c.fill()      # hockeyfrillan
            rutan(c, x - 34, Y + 80, 68, 56, 16); fyll(c, (222, 170, 134)); [(c.arc(x + sg * 112, Y + 14, 24, 0, 7), fyll(c, (232, 182, 146))) for sg in (-1, 1)]
            rutan(c, x - 112, Y - 104, 224, 218, 98); lin(c, x - 112, 0, x + 112, 0, (0, (255, 214, 180), 1), (1, (232, 180, 144), 1)); c.fill()
            c.move_to(x - 122, Y - 24); c.curve_to(x - 142, Y - 150, x - 60, Y - 176, x, Y - 166); c.curve_to(x + 80, Y - 182, x + 144, Y - 130, x + 122, Y - 24); c.curve_to(x + 100, Y - 66, x + 74, Y - 88, x + 44, Y - 62); c.curve_to(x + 18, Y - 92, x - 16, Y - 88, x - 40, Y - 60); c.curve_to(x - 70, Y - 90, x - 104, Y - 70, x - 122, Y - 24); c.close_path(); lin(c, 0, Y - 176, 0, Y - 20, (0, (255, 216, 124), 1), (1, HAR, 1)); c.fill()
            for sg in (-1, 1):
                ex, ey = x + sg * 48, Y + 4; c.arc(ex, ey, 37, 0, 7); fyll(c, VIT)
                if hog > .5:
                    c.new_path(); [c.line_to(ex + math.cos(q * .42 - t * 7 * sg) * q * 1.12, ey + math.sin(q * .42 - t * 7 * sg) * q * 1.12) for q in range(29)]; c.set_line_width(6.5); c.set_line_cap(1); c.set_line_join(1); c.set_source_rgba(*f01(INK)); c.stroke()
                else: c.arc(ex + blick[0], ey + blick[1], 17, 0, 7); fyll(c, INK); c.arc(ex + blick[0] - 6, ey + blick[1] - 7, 5, 0, 7); fyll(c, VIT)
                c.move_to(ex - 30, Y - 48 - 12 * radd); c.curve_to(ex - 12, Y - 62 - 14 * radd, ex + 12, Y - 62 - 14 * radd, ex + 30, Y - 48 - 12 * radd); c.set_line_width(10); c.set_line_cap(1); c.set_source_rgba(*f01((176, 122, 50))); c.stroke()
            if radd > .1: c.save(); c.translate(x, Y + 76); c.scale(1, .5 + .5 * radd); c.arc(0, 0, 21, 0, 7); c.restore(); fyll(c, (120, 40, 44))
            else: c.move_to(x - 34, Y + 68); c.curve_to(x - 16, Y + 86, x + 2, Y + 62, x + 34, Y + 74); c.set_line_width(9); c.set_line_cap(1); c.set_source_rgba(*f01((150, 70, 62))); c.stroke()
    def ficka(s, c, t):
        """närbild på jackfickan i polisens ljuskägla, en påse sticker upp"""
        u = t - s.st[1]; x, y = OX, OY + 40; c.rectangle(-600, -600, W + 1200, H + 1200); lin(c, 0, 500, 0, H, (0, (64, 104, 158), 1), (.55, (58, 96, 148), 1), (1, (18, 30, 56), 1)); c.fill()
        for k in range(-20, 60): c.move_to(k * 34, -600); c.line_to(k * 34 - 300, H + 600); c.set_line_width(3); c.set_source_rgba(1, 1, 1, .035); c.stroke()
        [(c.rectangle(xx, 700 + k * 34, 6, 20), fyll(c, GOLD, .5 * kl(k / 5))) for xx in (x - 400, x - 376) for k in range(50)]
        upp = 170 * fjader((u - .15) / .5); g = 6 * math.sin(t * 5)
        with Vid(c, x, y, 1, .05 * math.sin(t * 3)):
            Y = y - 60 - upp + g; rutan(c, x - 120, Y, 240, 240, 18); lin(c, 0, Y, 0, Y + 240, (0, (236, 246, 250), .92), (1, (170, 196, 214), .92)); c.fill(); rutan(c, x - 128, Y - 12, 256, 34, 10); fyll(c, (232, 78, 66))
            R = random.Random(2)
            for k in range(12): boll(c, x - 84 + (k % 4) * 56 + R.uniform(-8, 8), Y + 92 + (k // 4) * 44 + R.uniform(-6, 6), 21, ((250, 246, 238), (240, 150, 130), (130, 200, 220))[k % 3])
        c.move_to(x - 210, y - 40); c.line_to(x + 210, y - 40); c.line_to(x + 210, y + 210); c.line_to(x, y + 280); c.line_to(x - 210, y + 210); c.close_path(); lin(c, 0, y - 40, 0, y + 280, (0, (84, 130, 190), 1), (1, (60, 100, 154), 1)); c.fill_preserve(); c.set_line_width(6); c.set_dash([18, 12]); c.set_source_rgba(*f01(GOLD, .8)); c.stroke(); c.set_dash([]); rutan(c, x - 226, y - 66, 452, 84, 14); fyll(c, (98, 146, 206)); c.arc(x, y - 22, 17, 0, 7); fyll(c, GOLD)
        q = ut(u / .35); lx, ly = x + 400 + 500 * (1 - q), y + 300      # ficklampan
        c.move_to(lx - 34, ly - 40); c.line_to(x + 30, y - 330); c.line_to(x - 300, y + 60); c.line_to(lx - 66, ly + 6); c.close_path(); g_ = C.LinearGradient(lx, ly, x - 60, y - 120); g_.add_color_stop_rgba(0, *f01((255, 244, 190), .60 * q)); g_.add_color_stop_rgba(.7, *f01((255, 244, 190), .20 * q)); g_.add_color_stop_rgba(1, *f01((255, 244, 190), 0)); c.set_source(g_); c.fill()
        with Vid(c, lx, ly, 1.25, .62): rutan(c, lx - 70, ly - 44, 60, 88, 12); fyll(c, (52, 58, 72)); c.rectangle(lx - 74, ly - 38, 10, 76); fyll(c, (255, 244, 190)); rutan(c, lx - 14, ly - 28, 190, 56, 14); fyll(c, (34, 38, 50)); rutan(c, lx + 40, ly - 44, 96, 88, 34); fyll(c, HUD); rutan(c, lx + 120, ly - 62, 330, 124, 20); fyll(c, (28, 44, 92)); c.rectangle(lx + 136, ly - 62, 12, 124); fyll(c, GOLD)
    def mugg(s, c, x, y, k, niva, t):
        """provmugg med blankt lock. niva = hur full den är"""
        with Vid(c, x, y, k):
            f = lambda m: (c.move_to(x - 130 * m, y - 320 * m), c.line_to(x + 130 * m, y - 320 * m), c.line_to(x + 106 * m, y), c.line_to(x - 106 * m, y), c.close_path())
            f(1.); lin(c, x - 130, 0, x + 130, 0, (0, (250, 252, 255), .96), (.5, (226, 236, 244), .92), (1, (176, 192, 210), .96)); c.fill()
            if niva > .01:
                c.save(); f(1.); c.clip(); yt = y - 230 * niva; c.move_to(x - 140, y + 4); [c.line_to(x + d, yt + 7 * math.sin(d / 34 + t * 9)) for d in range(-140, 141, 10)]; c.line_to(x + 140, y + 4); c.close_path(); lin(c, 0, yt, 0, y, (0, (255, 224, 104), .96), (1, (226, 164, 40), .96)); c.fill(); c.restore()
            for q in range(4): c.rectangle(x + 58, y - 70 - q * 52, 40, 6); fyll(c, INK, .45)
            rutan(c, x - 96, y - 214, 134, 96, 10); fyll(c, (255, 250, 238)); lagg(c, lapp("PROV", 42, INK, 900), x - 29, y - 166, mitt=True); rutan(c, x - 146, y - 362, 292, 58, 16); lin(c, x - 146, 0, x + 146, 0, (0, (240, 96, 80), 1), (1, (180, 44, 44), 1)); c.fill()
    def boteslapp(s, c, x, y, t, rot):
        with Vid(c, x, y, 1, rot):
            w, h = 500, 470; X, Y = x - w / 2, y - h / 2; rutan(c, X + 10, Y + 18, w, h, 14); fyll(c, (0, 0, 0), .22); rutan(c, X, Y, w, h, 14); lin(c, 0, Y, 0, Y + h, (0, (255, 250, 238), 1), (1, (236, 224, 200), 1)); c.fill(); c.rectangle(X, Y + 40, w, 122); fyll(c, RED); lagg(c, lapp("BÖTER", 96, VIT, 900), x, Y + 101, mitt=True); lagg(c, lapp("Eget bruk", 62, INK, 800), x, Y + 236, mitt=True); lagg(c, lapp("1 juli 1988", 54, INK, 700), x, Y + 316, mitt=True)
            for k in range(2): c.rectangle(X + 60, Y + 384 + k * 40, w - 120 - 90 * (k == 1), 8); fyll(c, INK, .20)
    def galler(s, c, t, t0):
        q = kl((t - t0 + .14) / .14); dy = 1000 * (1 - q * q)
        if q <= 0: return
        for k in range(8): x = OX - 350 + k * 100; rutan(c, x - 14, 700 + dy, 28, 732, 8); lin(c, x - 14, 0, x + 14, 0, (0, (206, 212, 224), 1), (.4, (134, 142, 158), 1), (1, (62, 66, 82), 1)); c.fill()
        for y in (744, 1384): rutan(c, OX - 400, y + dy, 800, 36, 8); fyll(c, (104, 110, 128))
    def scen(s, i, c, t):
        if i in (0, 5):
            u = t - s.st[i]; s.virvel(c, OX, MARK - 508, 226, t if i == 0 else t - s.sl); hopp = 46 * math.sin(kl((t - 1.0) / .34) * math.pi) * (1.0 < t < 1.4)
            s.kille(c, OX, MARK + 10 - hopp, t if i == 0 else t - s.sl)
            if i == 0: slastampel(c, t, 1.0, "STRAFFRITT", OX, OY + 150, f=(30, 150, 84), st=126)
        elif i == 1: s.ficka(c, t); slastampel(c, t, 3.5, "BROTT", OX, OY + 40, st=170)
        elif i == 2:
            q = kl((t - 5.5 + .16) / .16); k = ut((t - 6.3) / .25)
            if t < 5.5: s.kille(c, OX, MARK + 10, t, 0, (0, -14), .9 * kl((t - 5.2) / .2))
            else:
                s.kille(c, OX, MARK + 10, t, 0, (0, 14), .5)
            if q > 0:
                c.push_group()
                with Vid(c, OX, OY + 130, 1.7 - .7 * q ** 2): s.boteslapp(c, OX - 90 * k, OY + 130, t, -.06 - .08 * k)
                c.pop_group_to_source(); c.paint_with_alpha(q)
            m = kl((t - 6.5 + .18) / .18)
            if m > 0:
                y = MARK + 50 - 330 * (1 - m * m); s.mugg(c, OX + 120, y, 1.16, 0, t); z = fjader((t - 6.52) / .4)
                if z > .02: c.save(); c.translate(OX + 120, y - 200); c.scale(z, z); c.arc(0, 0, 200, 0, 7); c.set_line_width(38); c.set_source_rgba(*f01(RED)); c.stroke(); c.rotate(math.pi / 4); c.rectangle(-190, -20, 380, 40); fyll(c, RED); c.restore()
        elif i == 3:
            s.kille(c, OX, MARK + 10, t, 0, (0, -12 if t < 8.9 else 15), 1. if t > 8.0 else .3); s.galler(c, t, 8.0); m = kl((t - 9.0 + .18) / .18)
            if m > 0: s.mugg(c, OX, MARK + 70 - 330 * (1 - m * m), 1.0, 1.08 * ut((t - 9.02) / .6), t)
        elif i == 4:
            u = t - s.st[4]; sken(c, OX, OY, 560, GOLD if t < 10.75 else (255, 90, 80), .34); [svamp(c, x, MARK + 8, h, b, sway=.4 * math.sin(t * 2 + f)) for x, h, b, f in ((190, 300, 170, 1), (820, 340, 190, 2.4))]
            svamp(c, OX, MARK + 14, 680, 390, vax=1 + .05 * math.sin(kl(u / .4) * math.pi), sway=.4 * math.sin(t * 2), glod=.6); slastampel(c, t, 10.75, "NARKOTIKA", OX, OY + 70)
    def text(s, c, t):
        r = s.rad_; b = s.st; n0 = 0 if t < 3 else 99; r(c, "Att vara *hög*", 262, t, n0, b[1], 124); r(c, "var *inte* ett brott", 392, t, n0, b[1], 104); r(c, "i Sverige före *1988*", 504, t, 1.0, b[1], 96)
        r(c, "Narkotika i *fickan*?", 270, t, b[1] + .05, b[2], 94); r(c, "Det var ett !brott!", 390, t, 3.5, b[2], 94)
        r(c, "*1988* blev det !böter!", 270, t, b[2] + .05, b[3], 90); r(c, "Polisen fick *inte* ta prov", 384, t, 6.5, b[3], 80)
        r(c, "*1993* kom !fängelse!", 270, t, b[3] + .05, b[4], 90); r(c, "Då fick polisen *ta prov*", 384, t, 9.0, b[4], 80)
        r(c, "*1997* blev svampen", 270, t, b[4] + .05, b[5], 98); r(c, "också !narkotika!", 390, t, 10.75, b[5], 98)
        r(c, "Ska man *straffas*", 262, t, b[5] + .05, 99, 108); r(c, "för att vara hög?", 386, t, b[5] + .3, 99, 108); r(c, "Eget bruk är ett brott och svampen är narkotika", 516, t, b[5] + .9, 99, 40)
        if t > b[5] + .4: lagg(c, s.L, 84, 190, inut((t - b[5] - .4) / .3) * (1 - kl((t - s.sl + .12) / .12)))
if __name__ == "__main__": kor("bruket")
