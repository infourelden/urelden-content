"""TEST 2 jan 2027 efter Tonis underkännande av frukosten.py. En person, ett rum, en händelse i taget. Väntar på hans ja, bokas inte.
Inga markeringar, inga stämplar, inga scenbyten. Platsen och året hänger på väggen som en tavla, berättarrösten är alltid samma vita text.
Källa: Everard Brandes brev 1799 (PMC5659401): vad han trodde var små svampar, åts cirka åtta, cirka en timme senare yrsel och vida pupiller, behandlades som förgiftning, anfallen avtog under tre till fyra timmar."""
from motor import *
from PIL import ImageFont
import klang as KL
import ambient, wave
HUD, HUD2, HAR, ROCK, VAST, BLA = (246, 204, 170), (216, 160, 126), (104, 66, 42), (142, 46, 48), (214, 168, 86), (58, 100, 166)
GAR = "/usr/share/fonts/opentype/ebgaramond/EBGaramond08-Italic.otf"; AN = os.path.join(A.ROT, "verktyg/fonts/ArchivoNarrow-600.ttf")
mix = lambda a, b, q: tuple(int(x + (y - x) * kl(q)) for x, y in zip(a, b)); O = 240      # O = marginal runt bakgrunden
def nyckel(t, K):
    """mjuk väg mellan nyckelrutor [(tid, värde eller (x, y))]"""
    if t <= K[0][0]: return K[0][1]
    for (a, p), (b, q) in zip(K, K[1:]):
        if t <= b: z = inut((t - a) / (b - a)); return tuple(u + (v - u) * z for u, v in zip(p, q)) if isinstance(p, tuple) else p + (q - p) * z
    return K[-1][1]
TEXT = ((-1, 4.3, "Han trodde att det", "var vanlig svamp"), (4.8, 8.3, "En timme senare", "blev han yr"), (8.8, 12.3, "Man trodde att han", "hade blivit förgiftad"), (12.9, 15.9, "Efter några timmar", "släppte det"), (16.4, 18.7, "Idag tror man att det", "var toppslätskivling"), (19.1, 99, "En magisk svamp som", "är narkotika i Sverige"))
SKED = [(-.2, (560, 1215)), (.75, (604, 1106)), (1.15, (604, 1106)), (1.95, (640, 1262)), (2.25, (600, 1284)), (3.05, (604, 1106)), (3.45, (604, 1106)), (4.3, (650, 1270)), (5.4, (660, 1280)), (6.6, (700, 1350)), (16.0, (700, 1350)), (17.2, (742, 1120)), (99, (742, 1120))]
TUGG = ((1.05, 2.5), (3.35, 5.0))
class Klipp(Film):
    START = (0, 9, 17, 25, 32); LANGD = 43; SMALL = (); NAMN = "berattelse1799"
    def bygg(s):
        F = ImageFont.truetype(AN, 98); s.T = [(a, b, rad([(x, VIT, None)], F), rad([(y, VIT, None)], F)) for a, b, x, y in TEXT]
        g = lambda st: ImageFont.truetype(GAR, st); s.tavla = [rad([("London", (70, 46, 34), None)], g(62)), rad([("1799", (70, 46, 34), None)], g(62))]
        def vagg(c):
            c.translate(O, O); c.rectangle(-O, -O, W + 2 * O, H + 2 * O); lin(c, 0, 0, 0, 1250, (0, (52, 68, 58), 1), (.6, (104, 126, 98), 1), (1, (116, 134, 100), 1)); c.fill(); R = random.Random(2)
            for k in range(-3, 15): c.rectangle(k * 92, -O, 40, 1500); fyll(c, (255, 250, 210), .04)
            for k in range(-3, 15):
                for y in range(-180, 1180, 150): c.save(); c.translate(k * 92 + 66, y + (k % 2) * 75); [(c.save(), c.rotate(v), c.scale(1, .42), c.arc(0, -16, 12, 0, 7), c.restore(), fyll(c, (232, 226, 176), .17)) for v in (0, 1.05, 2.1, 3.14, 4.19, 5.24)]; c.restore()
            c.rectangle(-O, 1196, W + 2 * O, 900); lin(c, 0, 1196, 0, 1420, (0, (96, 68, 48), 1), (1, (62, 44, 32), 1)); c.fill(); c.rectangle(-O, 1184, W + 2 * O, 18); fyll(c, (140, 104, 70))
            for k in range(-1, 6): rutan(c, k * 230 + 20, 1226, 190, 300, 6); c.set_line_width(5); c.set_source_rgba(*f01((134, 98, 68), .6)); c.stroke()
            x, y = 218, 846      # tavlan med plats och år
            for d, a in ((14, .10), (8, .16)): rutan(c, x - 112, y - 130 + d, 228, 264, 6); fyll(c, (10, 14, 10), a)
            rutan(c, x - 114, y - 134, 228, 264, 6); lin(c, x - 138, y - 150, x + 138, y + 150, (0, (196, 146, 82), 1), (1, (112, 72, 40), 1)); c.fill(); c.rectangle(x - 92, y - 112, 184, 220); fyll(c, (242, 230, 204)); c.rectangle(x - 82, y - 102, 164, 200); c.set_line_width(2); c.set_source_rgba(*f01((120, 84, 56), .5)); c.stroke()
            lagg(c, s.tavla[0], x, y - 32, mitt=True); lagg(c, s.tavla[1], x, y + 34, mitt=True)
        s.vagg = A.lager(W + 2 * O, vagg, H + 2 * O)
        def duk(c):
            c.translate(O, O); c.rectangle(-O, MARK - 14, W + 2 * O, H); lin(c, 0, MARK - 14, 0, H, (0, (246, 238, 220), 1), (.14, (224, 212, 190), 1), (.16, (194, 180, 156), 1), (1, (112, 100, 86), 1)); c.fill()
            for k in range(-2, 11): x = k * 140 - 20; c.move_to(x, MARK + 74); c.curve_to(x + 20, MARK + 200, x - 20, MARK + 340, x + 14, H + O); c.set_line_width(20); c.set_source_rgba(*f01((110, 98, 82), .14)); c.stroke()
        s.duk = A.lager(W + 2 * O, duk, H + 2 * O); yy, xx = np.mgrid[0:H + 2 * O, 0:W + 2 * O].astype(np.float32); s.xx, s.yy = xx, yy
    def gung(s, t): return inut((t - 5.0) / 2.6) * (1 - inut((t - 12.6) / 2.6))
    def klocka(s, c, x, y, r, tim, t):
        for d, a in ((12, .10), (6, .14)): c.arc(x, y + d, r * 1.16, 0, 7); fyll(c, (10, 14, 10), a)
        rutan(c, x - r * .46, y, r * .92, r * 2.5, 14); fyll(c, (88, 54, 36)); rutan(c, x - r * .30, y + r * 1.1, r * .60, r * 1.22, 10); fyll(c, (40, 28, 24))
        v = .22 * math.sin(t * math.pi); c.move_to(x, y + r * .9); c.line_to(x + math.sin(v) * r * 1.1, y + r * 1.95); c.set_line_width(4); c.set_source_rgba(*f01((214, 170, 90))); c.stroke(); c.arc(x + math.sin(v) * r * 1.1, y + r * 1.95, r * .14, 0, 7); fyll(c, (214, 170, 90))
        c.arc(x, y, r * 1.14, 0, 7); lin(c, x - r, y - r, x + r, y + r, (0, (226, 186, 112), 1), (1, (142, 96, 46), 1)); c.fill(); c.arc(x, y, r, 0, 7); fyll(c, (248, 240, 222))
        for k in range(12): q = k * math.pi / 6; c.move_to(x + math.sin(q) * r * .78, y - math.cos(q) * r * .78); c.line_to(x + math.sin(q) * r * .9, y - math.cos(q) * r * .9); c.set_line_width(6 if k % 3 == 0 else 3); c.set_source_rgba(*f01(INK)); c.stroke()
        for q, l, b in ((tim * math.pi / 6, .50, 9), (tim * 2 * math.pi, .78, 6)): c.move_to(x, y); c.line_to(x + math.sin(q) * r * l, y - math.cos(q) * r * l); c.set_line_width(b); c.set_line_cap(1); c.set_source_rgba(*f01(INK)); c.stroke()
        c.arc(x, y, 7, 0, 7); fyll(c, INK)
    def kropp(s, c, x, y, t):
        g = 3 * math.sin(t * 1.9)
        with Vid(c, x, y, 1, 0, 0, g):
            c.move_to(x - 306, y + 160); c.curve_to(x - 312, y - 200, x - 236, y - 296, x - 96, y - 318); c.line_to(x + 96, y - 318); c.curve_to(x + 236, y - 296, x + 312, y - 200, x + 306, y + 160); c.close_path(); lin(c, x - 310, 0, x + 310, 0, (0, (178, 66, 62), 1), (.5, ROCK, 1), (1, (92, 28, 38), 1)); c.fill()
            c.move_to(x - 104, y - 314); c.line_to(x + 104, y - 314); c.line_to(x + 124, y + 160); c.line_to(x - 124, y + 160); c.close_path(); lin(c, x - 110, 0, x + 110, 0, (0, (230, 190, 108), 1), (1, (182, 134, 62), 1)); c.fill()
            for k in range(4): c.arc(x, y - 156 + k * 54, 9, 0, 7); fyll(c, (246, 226, 168))
            for sg in (-1, 1): c.move_to(x + sg * 84, y - 334); c.line_to(x + sg * 172, y - 300); c.line_to(x + sg * 184, y - 150); c.line_to(x + sg * 96, y - 90); c.line_to(x + sg * 78, y - 240); c.close_path(); fyll(c, (116, 34, 42))
            for k, (b, yy) in enumerate(((74, -226), (88, -262), (98, -300))): c.move_to(x - b * .7, y + yy - 44); c.curve_to(x - b * 1.1, y + yy + 30, x - b * .3, y + yy + 46, x, y + yy + 34); c.curve_to(x + b * .3, y + yy + 46, x + b * 1.1, y + yy + 30, x + b * .7, y + yy - 44); c.close_path(); fyll(c, ((228, 222, 212), (240, 234, 226), (252, 248, 242))[k])
    def huvud(s, c, x, y, t, pup, blick, oro, gap, tugg, luta):
        g = 3 * math.sin(t * 1.9 + .3)
        with Vid(c, x, y - 330, 1., luta, 0, g):
            Y = y - 470; rutan(c, x - 144, Y - 92, 288, 190, 84); lin(c, x - 146, 0, x + 146, 0, (0, (128, 84, 56), 1), (1, (70, 44, 30), 1)); c.fill()
            rutan(c, x - 118, Y - 118, 236, 246 + 5 * tugg, 102); lin(c, x - 120, 0, x + 120, 0, (0, (252, 214, 182), 1), (.6, HUD, 1), (1, (218, 164, 130), 1)); c.fill()
            for sg in (-1, 1): c.save(); c.translate(x + sg * 76, Y + 60); c.scale(1, .7); c.arc(0, 0, 27, 0, 7); c.restore(); fyll(c, (232, 126, 104), .20)
            c.move_to(x - 130, Y - 14); c.curve_to(x - 166, Y - 150, x - 84, Y - 194, x, Y - 190); c.curve_to(x + 84, Y - 194, x + 166, Y - 150, x + 130, Y - 14); c.curve_to(x + 120, Y - 70, x + 88, Y - 104, x + 20, Y - 112); c.curve_to(x - 40, Y - 118, x - 108, Y - 90, x - 130, Y - 14); c.close_path(); lin(c, 0, Y - 190, 0, Y, (0, (140, 94, 62), 1), (1, HAR, 1)); c.fill()
            for sg in (-1, 1):
                for k in range(2): lx, ly = x + sg * 136, Y + 22 + k * 50; c.save(); c.translate(lx, ly); c.scale(1, .68); c.arc(0, 0, 38, 0, 7); c.restore(); lin(c, lx, ly - 28, lx, ly + 28, (0, (144, 98, 64), 1), (1, (76, 48, 32), 1)); c.fill(); c.save(); c.translate(lx, ly); c.scale(1, .68); c.arc(0, 0, 16, 0, 7); c.restore(); fyll(c, (66, 42, 30))
            bl = (t + .9) % 3.4; lock = max(0, 1 - abs(bl - .1) / .1)
            for sg in (-1, 1):
                ex, ey = x + sg * 51, Y + 4; r = 29 + 3 * oro
                if lock > .45: c.move_to(ex - 28, ey + 4); c.curve_to(ex - 12, ey + 15, ex + 12, ey + 15, ex + 28, ey + 4); c.set_line_width(6); c.set_line_cap(1); c.set_source_rgba(*f01((92, 58, 42))); c.stroke(); yb = Y - 46; c.move_to(ex - sg * 30, yb - 12 * oro); c.curve_to(ex - sg * 8, yb - 12, ex + sg * 14, yb - 9, ex + sg * 34, yb + 5); c.set_line_width(11); c.set_source_rgba(*f01((78, 50, 34))); c.stroke(); continue
                c.save(); c.arc(ex, ey, r, 0, 7); c.clip(); c.rectangle(ex - 40, ey - 40, 80, 80); fyll(c, (253, 251, 246)); c.arc(ex + blick[0], ey + blick[1], 18 + 2 * oro, 0, 7); fyll(c, (122, 84, 50)); c.arc(ex + blick[0], ey + blick[1], pup, 0, 7); fyll(c, INK); c.arc(ex + blick[0] - 5, ey + blick[1] - 6, 4.5, 0, 7); fyll(c, VIT)
                topp = ey - r + (11 - 8 * oro) + (1.4 * r) * lock; c.rectangle(ex - 50, ey - 60, 100, topp - ey + 60); fyll(c, mix((252, 214, 182), HUD2, .30)); c.restore()
                c.move_to(ex - math.sqrt(max(1, r * r - (topp - ey) ** 2)), min(topp, ey + r)); c.line_to(ex + math.sqrt(max(1, r * r - (topp - ey) ** 2)), min(topp, ey + r)); c.set_line_width(5); c.set_line_cap(1); c.set_source_rgba(*f01((92, 58, 42))); c.stroke()
                yb = Y - 48 - 9 * oro; c.move_to(ex - sg * 30, yb - 14 * oro); c.curve_to(ex - sg * 8, yb - 12 - 6 * oro, ex + sg * 14, yb - 9, ex + sg * 34, yb + 5 + 6 * oro); c.set_line_width(11); c.set_source_rgba(*f01((78, 50, 34))); c.stroke()
            c.move_to(x - 4, Y + 10); c.curve_to(x + 24, Y + 46, x + 15, Y + 56, x - 12, Y + 52); c.set_line_width(7); c.set_source_rgba(*f01((200, 142, 110))); c.stroke(); M = Y + 88 + 4 * tugg
            if gap > .05: c.save(); c.translate(x, M); c.scale(1, .25 + .62 * gap); c.arc(0, 0, 27, 0, 7); c.restore(); fyll(c, (112, 44, 44))
            else: d = 15 * (1 - oro) - 9 * oro; sx = 5 * tugg; c.move_to(x - 36 + sx, M - d * .3); c.curve_to(x - 16 + sx, M + d, x + 16 + sx, M + d, x + 36 + sx, M - d * .3); c.set_line_width(8); c.set_line_cap(1); c.set_source_rgba(*f01((150, 74, 64))); c.stroke()
    def skal_(s, c, x, y, t):
        """soppskålen: några små hattar sticker upp ur buljongen"""
        c.save(); c.translate(x, y + 2); c.scale(1, .10); c.arc(0, 0, 230, 0, 7); c.restore(); fyll(c, (60, 40, 20), .30)
        c.save(); c.translate(x, y - 146); c.scale(1, .20); c.arc(0, 0, 216, 0, 7); c.restore(); fyll(c, (206, 200, 188)); c.save(); c.translate(x, y - 136); c.scale(1, .17); c.arc(0, 0, 196, 0, 7); c.restore(); fyll(c, (164, 120, 70))
        for dx, dy, b, ro in ((-118, -4, 66, -.5), (-44, -18, 60, .2), (40, -16, 64, -.15), (112, -2, 62, .55), (-74, 12, 70, -.2), (4, 16, 74, .1), (78, 14, 66, .35)):
            with Vid(c, x + dx, y - 128 + dy, 1, ro, 0, 2 * math.sin(t * 1.6 + dx)): svamp(c, x + dx, y - 128 + dy, 84, b)
        for k in range(3): z = (t * .28 + k / 3) % 1; q = x - 90 + k * 80 + 16 * math.sin(t * 1.1 + k * 2 + z * 4); yy = y - 210 - 170 * z; c.move_to(q, yy); c.curve_to(q - 26, yy - 34, q + 26, yy - 66, q, yy - 104); c.set_line_width(13); c.set_line_cap(1); c.set_source_rgba(1, 1, 1, .13 * math.sin(z * math.pi) * (1 - inut((t - 5) / 3))); c.stroke()
        def form(): c.move_to(x - 218, y - 146); c.curve_to(x - 206, y - 50, x - 120, y - 14, x - 84, y - 8); c.line_to(x + 84, y - 8); c.curve_to(x + 120, y - 14, x + 206, y - 50, x + 218, y - 146); c.curve_to(x + 120, y - 92, x - 120, y - 92, x - 218, y - 146); c.close_path()
        form(); lin(c, x - 218, 0, x + 218, 0, (0, (255, 255, 252), 1), (.5, (242, 238, 230), 1), (1, (176, 172, 172), 1)); c.fill(); c.move_to(x - 218, y - 146); c.curve_to(x - 120, y - 92, x + 120, y - 92, x + 218, y - 146); c.set_line_width(8); c.set_line_cap(1); c.set_source_rgba(*f01(BLA)); c.stroke(); c.move_to(x - 190, y - 92); c.curve_to(x - 110, y - 54, x + 110, y - 54, x + 190, y - 92); c.set_line_width(4); c.set_source_rgba(*f01(BLA, .8)); c.stroke(); rutan(c, x - 92, y - 16, 184, 20, 8); fyll(c, (204, 198, 192))
    def arm(s, c, x, y, t):
        """höger i bild: överarm, underarm och hand med sked, sedan en svamp mellan fingrarna"""
        h = nyckel(t, SKED); a = (x + 208, y - 214 + 3 * math.sin(t * 1.9)); e = (858 + .12 * (h[0] - 606), 1306 + .36 * (h[1] - 1100)); d = math.hypot(h[0] + 30 - e[0], h[1] + 14 - e[1]); ux, uy = (h[0] + 30 - e[0]) / d, (h[1] + 14 - e[1]) / d; hl = (h[0] + 30 - ux * 50, h[1] + 14 - uy * 50); vv = math.atan2(uy, ux)
        for p, r, b, f in ((a, e, 104, (128, 38, 44)), (e, hl, 86, (160, 54, 54))): c.move_to(*p); c.line_to(*r); c.set_line_width(b); c.set_line_cap(1); c.set_source_rgba(*f01(f)); c.stroke()
        c.save(); c.translate(*hl); c.rotate(vv); rutan(c, -2, -47, 40, 94, 14); fyll(c, (250, 246, 238)); c.restore()
        sked = 1 - inut((t - 6.2) / .5)
        gr = nyckel(t, [(-.2, 3.30), (.75, 3.40), (1.15, 3.40), (1.95, 2.75), (2.25, 2.70), (3.05, 3.40), (3.45, 3.40), (4.3, 2.9), (5.4, 2.9), (6.6, 3.1)])
        if sked > .01:
            sx, sy = h[0] + math.cos(gr) * 104, h[1] + math.sin(gr) * 104; c.move_to(h[0] + 30, h[1] + 4); c.line_to(sx, sy); c.set_line_width(11); c.set_line_cap(1); c.set_source_rgba(*f01((176, 182, 192), sked)); c.stroke()
            full = (t < .98) or (2.1 < t < 3.28)
            if full:
                with Vid(c, sx - 14, sy, 1, -.25): svamp(c, sx - 14, sy + 6, 46, 42)
            c.save(); c.translate(sx - 12, sy + 2); c.rotate(gr - math.pi); c.scale(1, .46); c.arc(0, 0, 34, 0, math.pi); c.close_path(); c.restore(); lin(c, sx - 40, sy, sx + 20, sy + 16, (0, (236, 240, 246), sked), (1, (140, 146, 158), sked)); c.fill()
        if t > 16.2:
            z = inut((t - 16.3) / .5)
            with Vid(c, h[0] - 12, h[1] - 8, 1, -.12 + .05 * math.sin(t * 1.5)): svamp(c, h[0] - 12, h[1] + 20, 210, 96, a=z, glod=.35 * z)
        c.save(); c.translate(h[0] + 34, h[1] + 14); c.rotate(vv + math.pi); c.scale(1, .82); c.arc(0, 0, 44, 0, 7); c.restore(); lin(c, h[0], h[1] - 30, h[0] + 70, h[1] + 50, (0, (252, 212, 180), 1), (1, (214, 158, 124), 1)); c.fill()
        for k in range(4): c.save(); c.translate(h[0] + 2 + 3 * k, h[1] - 14 + k * 17); c.rotate(-.1); rutan(c, -14, -8, 52, 17, 8); c.restore(); fyll(c, (248, 206, 174)); c.save(); c.translate(h[0] + 2 + 3 * k, h[1] - 14 + k * 17); c.rotate(-.1); rutan(c, -14, -8, 52, 17, 8); c.restore(); c.set_line_width(2.5); c.set_source_rgba(*f01((196, 138, 106), .7)); c.stroke()
    def kamera(s, t):
        k = nyckel(t, [(0, 1.05), (4.4, 1.12), (8.3, 1.18), (10.2, 1.46), (12.5, 1.50), (15.0, 1.10), (16.2, 1.10), (21.5, 1.20)]); f = nyckel(t, [(0, 1090.), (4.4, 1080.), (8.3, 1060.), (10.2, 1000.), (12.5, 1000.), (15.0, 1080.), (21.5, 1060.)]); m = nyckel(t, [(0, 1100.), (8.3, 1090.), (10.2, 1085.), (12.5, 1085.), (15, 1095.), (21.5, 1095.)]); return k, f, m
    def ruta(s, n): return s.bild(n / FPS)
    def bild(s, t):
        g = s.gung(t); k, f, m = s.kamera(t); x, y = OX, MARK + 26; rot = .030 * g * math.sin(t * 1.25); tim = nyckel(t, [(4.5, 8.), (6.0, 9.), (12.8, 9.), (14.8, 13.)])
        # väggen, som andas när han är yr
        v = C.ImageSurface(C.FORMAT_ARGB32, W + 2 * O, H + 2 * O); c = C.Context(v); c.set_source_surface(s.vagg, 0, 0); c.paint(); c.translate(O, O); s.klocka(c, 866, 820, 74, tim, t); v.flush(); b = np.frombuffer(v.get_data(), np.uint8).reshape(v.get_height(), v.get_stride() // 4, 4)[:, :v.get_width()]
        if g > .003: b = cv2.remap(b, s.xx + 20 * g * np.sin(s.yy / 190 + t * 1.5) + 7 * g * np.sin(s.yy / 71 - t * 1.1), s.yy + 15 * g * np.sin(s.xx / 210 + t * 1.2), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        b = np.ascontiguousarray(b).copy(); vs = C.ImageSurface.create_for_data(memoryview(b.reshape(-1)), C.FORMAT_ARGB32, v.get_width(), v.get_height(), v.get_width() * 4)
        su = C.ImageSurface(C.FORMAT_RGB24, W, H); c = C.Context(su); c.save(); c.translate(OX, m); c.scale(k, k); c.translate(-OX, -f)
        with Vid(c, OX, 1100, 1 + .02 * g, rot): c.set_source_surface(vs, -O, -O); c.paint()
        q = nyckel(t, [(0, 0.), (12.8, 0.), (15, 1.)]); c.move_to(-400, 300 + 120 * q); c.line_to(W + 400, 900 + 60 * q); c.line_to(W + 400, 1380); c.line_to(-400, 860 + 120 * q); c.close_path(); lin(c, -200, 500, 1000, 1200, (0, mix((255, 240, 190), (255, 206, 130), q), .24), (1, (255, 236, 190), .02)); c.fill()
        oro = nyckel(t, [(4.6, 0.), (6.4, .65), (8.6, .8), (10., 1.), (12.6, .9), (14.6, 0.), (16.6, .25), (21.5, .25)]); pup = nyckel(t, [(4.8, 9.), (7.5, 18.), (12.6, 19.), (15.2, 9.)]); gap = max(kl(1 - abs(t - .82) / .32), kl(1 - abs(t - 3.10) / .32)); tugg = 0
        for a, z in TUGG:
            if a < t < z: tugg = math.sin((t - a) * 11) * min(1, (z - t) / .4)
        bl = nyckel(t, [(0, (3., 12.)), (.8, (2., 10.)), (1.6, (0., 3.)), (2.2, (3., 13.)), (3., (2., 10.)), (4., (0., 2.)), (5.4, (0., 13.)), (6.4, (10., 0.)), (7.4, (-10., 0.)), (8.6, (0., 0.)), (12.8, (0., 0.)), (14.6, (0., 4.)), (16.6, (0., 4.)), (17.3, (11., 7.)), (19.6, (11., 7.)), (20.1, (0., 0.))])
        luta = .05 * math.sin(t * 1.25 + .6) * g + nyckel(t, [(16.6, 0.), (17.4, .05), (19.6, .05), (20.2, 0.)]); dx = 10 * g * math.sin(t * 1.25)
        with Vid(c, x, y, 1, -.012 * g * math.sin(t * 1.25), dx): s.kropp(c, x, y, t); s.huvud(c, x, y, t, pup, bl, oro, gap if t < 4.5 else .22 * oro * (g > .8) * 0, tugg, luta)
        c.set_source_surface(s.duk, -O, -O); c.paint(); s.skal_(c, OX - 40, MARK + 62, t); s.arm(c, x, y, t); c.restore()
        kall = nyckel(t, [(5., 0.), (9., .20), (12.6, .20), (15., 0.)]); c.rectangle(0, 0, W, H); fyll(c, (40, 60, 110), kall * .8); lin(c, 0, 0, 0, 760, (0, (8, 12, 12), .74), (.62, (8, 12, 12), .40), (1, (8, 12, 12), 0)); c.paint(); lin(c, 0, 1450, 0, H, (0, (10, 8, 6), 0), (1, (10, 8, 6), .42)); c.paint()
        for a, z, r1, r2 in s.T: al = (1. if a < 0 else inut((t - a) / .45)) * (1 - inut((t - z) / .35)); lagg(c, r1, 84, 268, al); lagg(c, r2, 84, 374, al)
        su.flush(); return cv2.cvtColor(np.frombuffer(su.get_data(), np.uint8).reshape(H, su.get_stride() // 4, 4)[:, :W], cv2.COLOR_BGRA2BGR)
def ljud(fil, F, *_):
    """rummets egna ljud: klockan, skeden, fåglar utanför. Under det långa stråktoner, låga"""
    SR, PI2 = KL.SR, KL.PI2; n = int(F.sl * SR); u = np.zeros((n, 2)); R = np.random.default_rng(3); tt_ = np.arange(n) / SR
    def lg(x, vid, v, pan=0.): i = int(vid * SR); x = np.asarray(x)[:max(0, n - i)]; u[i:i + len(x), 0] += x * v * (1 - pan); u[i:i + len(x), 1] += x * v * (1 + pan)
    def res(l, toner, d): x = KL.tid(l); return sum(a * np.sin(PI2 * f * x + i) * np.exp(-x * d * (1 + i * .5)) for i, (f, a) in enumerate(toner))
    def klick(f): x = KL.tid(.09); return KL.filt(R.standard_normal(len(x)), [f * .6, f * 1.7], "band") * np.exp(-x * 85) * 2 + res(.09, ((f * .31, .7), (f * .52, .3)), 60)
    for k in range(22): q = .5 + k; g = F.gung(q); lg(klick(1900 if k % 2 else 1500), q, .15 * (1 + .5 * g), .35)
    for q in (2.0, 2.25, 4.35, 6.65): lg(res(.5, ((2310, 1), (3720, .6), (5480, .35), (7100, .2)), 15), q, .045, .1)
    for q in (0.9, 3.2): x = KL.tid(.05); lg(KL.filt(R.standard_normal(len(x)), 900) * np.exp(-x * 70), q, .25)
    for q in (.9, 2.9, 4.1, 13.6, 15.2, 17.0, 18.3, 20.2):
        for j in range(R.integers(2, 5)): x = KL.tid(.10); f = R.uniform(3100, 4200); lg(np.sin(PI2 * (f * x + R.uniform(-3500, 3500) * x * x)) * np.sin(np.pi * x / .10) ** 2, q + j * .15, .011, -.6)
    b = KL.filt(R.standard_normal((n, 2)), 420); u += b * .010
    L = KL.Lat(60, int(F.sl) + 2); L.sf("s", (0, 42), [(0., (45,), 4.9, 44), (4.6, (43, 50), 4.2, 46), (8.5, (41, 48), 4.4, 48), (12.6, (48, 55), 3.9, 46), (16.3, (45, 52, 57), 5.6, 46)], hum=0); y = L.st["s"][:n]; y = KL.filt(y, 1500); y = y / np.abs(y).max() * .20; r = L.rum(np.vstack([y, np.zeros((L.n - len(y), 2))]), l=2.2, mork=2600)[:n]; u += y + r * .8
    u *= (np.clip(tt_ / .15, 0, 1) * np.clip((F.sl - tt_) / .9, 0, 1))[:, None]; u *= min(.80 / np.abs(u).max(), 10 ** (-21 / 20) / u.std())
    with wave.open(fil, "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(u, -1, 1) * 32000).astype("<i2").tobytes())
if __name__ == "__main__": ambient.skriv = ljud; kor("berattelse1799")
