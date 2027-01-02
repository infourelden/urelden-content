"""Motor för de korta 2D-klippen (13 till 15 sekunder), byggd på aret1997.py som höll tittarna bäst.
Regler från statistiken och retentionsdata (30 dec 2026):
1. Hela påståendet syns på första bildrutan, inget tonas in.  2. Vändningen slår vid 1,0 s, folk sveper oftast vid 1,2 till 1,3 s.
3. En sak i mitten hela tiden (OX, OY), nya scener landar där blicken redan är.  4. Något nytt var 2 till 3 sekund.  5. Slutet går ihop med början."""
import sys, os, math, random, subprocess, inspect
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import aret1997 as A
import numpy as np, cairocffi as C, cv2
from aret1997 import W, H, CREAM, RED, GOLD, VIT, kl, ut, inut, fjader, f01, rad, lagg, svamp, tt
FPS, S = 60, .5; OX, OY, MARK = 500, 1090, 1420      # ett slag = en halv sekund, 120 slag i minuten
INK = (16, 22, 30); GRON = (76, 190, 120)
def fyll(c, f, a=1.): c.set_source_rgba(*f01(f, a)); c.fill()
def rutan(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2); c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2); c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()
def lin(c, x0, y0, x1, y1, *f):
    g = C.LinearGradient(x0, y0, x1, y1)
    for p, q, a in f: g.add_color_stop_rgba(p, *f01(q, a))
    c.set_source(g)
def sken(c, x, y, r, f, a):
    if a > .004: g = C.RadialGradient(x, y, 2, x, y, r); g.add_color_stop_rgba(0, *f01(f, a)); g.add_color_stop_rgba(.45, *f01(f, a * .35)); g.add_color_stop_rgba(1, *f01(f, 0)); c.set_source(g); c.arc(x, y, r, 0, 7); c.fill()
class Vid:      # with Vid(c, x, y, skala, rot): rita runt en punkt
    def __init__(s, c, x, y, k=1., r=0., dx=0., dy=0.): s.a = (c, x, y, k, r, dx, dy)
    def __enter__(s): c, x, y, k, r, dx, dy = s.a; c.save(); c.translate(x + dx, y + dy); c.rotate(r); c.scale(max(k, 1e-3), max(k, 1e-3)); c.translate(-x, -y)
    def __exit__(s, *a): s.a[0].restore()
# ---------- världen
class Varld:
    def __init__(s, farger, skog=True, seed=0):
        """farger = (himmel överst, mitten, horisont, träd bak, träd mitt, sken)"""
        h0, h1, h2, t0, t1, sk = farger
        def r(c): lin(c, 0, 0, 0, H, (0, h0, 1), (.45, h1, 1), (.76, h2, 1), (1, h0, 1)); c.paint(); sken(c, OX, OY - 60, 980, sk, .34)
        s.him = A.lager(W, r); s.trad = [(A.skog(W + 400, t0, 13, 460, 760, MARK - 150, 21 + seed), .3), (A.skog(W + 700, t1, 9, 700, 1100, MARK - 80, 32 + seed), .8)] if skog else []
        def m(c):
            R = random.Random(3 + seed); c.move_to(0, H); c.line_to(0, MARK)
            for x in range(0, W + 60, 60): c.line_to(x, MARK + 9 * math.sin(x / 210) + 5 * math.sin(x / 73))
            c.line_to(W, H); c.close_path(); g_ = tuple(int(q * 1.25) for q in t1); lin(c, 0, MARK - 20, 0, H, (0, g_, 1), (.4, t1, 1), (1, h0, 1)); c.fill()
            for _ in range(760 if skog else 0):
                x = R.uniform(0, W); y = MARK + 9 * math.sin(x / 210) + 5 * math.sin(x / 73) + R.uniform(2, 34); h = R.uniform(18, 58); l = R.uniform(-14, 14); k = R.uniform(1.3, 2.4); c.move_to(x - 3, y); c.curve_to(x - 1, y - h * .5, x + l * .4, y - h * .8, x + l, y - h); c.curve_to(x + l * .5 + 2, y - h * .7, x + 3, y - h * .4, x + 3, y); fyll(c, tuple(min(255, int(q * k)) for q in t1), .95)
        s.mark = A.lager(W, m)
    def rita(s, c, t, zoom=1.):
        c.set_source_surface(s.him, 0, 0); c.paint()
        for i, (l, p) in enumerate(s.trad):
            with Vid(c, OX, MARK, 1 + (zoom - 1) * p): c.set_source_surface(l, -200 - 150 * i - t * 9 * p, 0); c.paint()
        for i in range(26): R = i * 1.7; x = (i * 197 + 30 * math.sin(t * .8 + R)) % W; y = 1500 - (i * 131 + t * (26 + i % 5 * 9)) % 1100; c.arc(x, y, 2 + i % 3, 0, 7); fyll(c, (255, 232, 170), .20 + .14 * math.sin(t * 2 + R))
    def fram(s, c): c.set_source_surface(s.mark, 0, 0); c.paint()
# ---------- saker
def flugsvamp(c, x, y, h, b, vax=1., sway=0., glod=0., gra=0., prick=1.):
    """röd flugsvamp: y = marken, b = hattens bredd. gra = 1 släcker färgen"""
    if vax < .01: return
    mx = lambda f: tuple(int(q * (1 - .75 * gra) + 46 * gra) for q in f)
    with Vid(c, x, y, vax, sway * .06):
        T = y - h; hh = b * .50; sken(c, x, T + hh * .6, b * 1.15, (255, 120, 70), .42 * glod); s_ = b * .105
        c.move_to(x - s_ * 1.7, y + 6); c.curve_to(x - s_ * 1.9, y - h * .16, x - s_, y - h * .2, x - s_ * .85, T + hh * .9); c.line_to(x + s_ * .85, T + hh * .9); c.curve_to(x + s_, y - h * .2, x + s_ * 1.9, y - h * .16, x + s_ * 1.7, y + 6); c.close_path(); lin(c, x - s_ * 1.6, 0, x + s_ * 1.6, 0, (0, mx((255, 248, 232)), 1), (.5, mx(CREAM), 1), (1, mx((164, 140, 118)), 1)); c.fill()
        ky = T + hh * 1.34; c.move_to(x - s_ * .9, ky - 20); c.curve_to(x - s_ * 2.1, ky + 26, x - s_ * 2.0, ky + 34, x - s_ * 1.9, ky + 44); [c.curve_to(x + s_ * (-1.9 + k * .76 + .2), ky + 60, x + s_ * (-1.9 + k * .76 + .55), ky + 60, x + s_ * (-1.9 + (k + 1) * .76), ky + 44) for k in range(5)]; c.curve_to(x + s_ * 2.0, ky + 34, x + s_ * 2.1, ky + 26, x + s_ * .9, ky - 20); c.close_path(); fyll(c, mx((250, 240, 220)))
        c.save(); c.translate(x, T + hh); c.scale(1, .20); c.arc(0, 0, b * .49, 0, 7); c.restore(); fyll(c, mx((232, 214, 186)))
        for k in range(-9, 10): c.move_to(x + k * 3, T + hh); c.line_to(x + k * b * .050, T + hh + b * .092 * math.sqrt(max(0, 1 - (k / 10) ** 2))); c.set_line_width(3); c.set_source_rgba(*f01(mx((180, 150, 120)), .55)); c.stroke()
        def hatt(): c.move_to(x - b * .5, T + hh * 1.02); c.curve_to(x - b * .49, T + hh * .30, x - b * .27, T, x, T); c.curve_to(x + b * .27, T, x + b * .49, T + hh * .30, x + b * .5, T + hh * 1.02); c.curve_to(x + b * .3, T + hh * 1.17, x - b * .3, T + hh * 1.17, x - b * .5, T + hh * 1.02); c.close_path()
        hatt(); lin(c, x - b * .4, T, x + b * .5, T + hh * 1.1, (0, mx((255, 96, 66)), 1), (.45, mx((222, 40, 34)), 1), (1, mx((120, 14, 26)), 1)); c.fill()
        c.save(); hatt(); c.clip()
        for px, py, r in ((-.02, .20, .062), (-.24, .36, .054), (.21, .33, .050), (-.38, .70, .044), (-.11, .62, .066), (.13, .72, .052), (.36, .66, .046), (.03, .97, .040), (-.26, .93, .038), (.27, .97, .036), (-.13, .06, .026), (.13, .08, .028), (.44, .90, .026), (-.46, .97, .024)):
            c.save(); c.translate(x + px * b, T + py * hh); c.scale(1, .74); c.arc(0, 0, r * b * prick, 0, 7); c.restore(); fyll(c, mx((255, 249, 236)))
        c.save(); c.translate(x - b * .22, T + hh * .24); c.rotate(-.5); c.scale(1, .42); c.arc(0, 0, b * .13, 0, 7); c.restore(); fyll(c, (255, 255, 255), .16 * (1 - gra)); c.restore()
def boll(c, x, y, r, f):
    g = C.RadialGradient(x - r * .35, y - r * .4, r * .1, x, y, r * 1.1); g.add_color_stop_rgba(0, *f01(tuple(min(255, q + 70) for q in f))); g.add_color_stop_rgba(.5, *f01(f)); g.add_color_stop_rgba(1, *f01(tuple(int(q * .55) for q in f))); c.set_source(g); c.arc(x, y, r, 0, 7); c.fill()
def muskimol(c, x, y, k, rot=0., v=1.):
    """femring med O och N, OH på ena sidan och CH2NH2 på andra. v = hur många delar som satt sig"""
    P = [(math.cos(-math.pi / 2 + rot + i * 2 * math.pi / 5) * 105 * k + x, math.sin(-math.pi / 2 + rot + i * 2 * math.pi / 5) * 105 * k + y) for i in range(5)]
    utat = lambda p, d: (x + (p[0] - x) * d, y + (p[1] - y) * d); C_, O_, N_ = (92, 104, 122), (236, 70, 54), (70, 130, 240)
    oh = utat(P[2], 2.05); c1 = utat(P[4], 2.0); n1 = (c1[0] - 60 * k, c1[1] - 92 * k); lank = [(P[i], P[(i + 1) % 5]) for i in range(5)] + [(P[2], oh), (P[4], c1), (c1, n1)]
    for i, (a, b) in enumerate(lank): q = fjader((v * 9 - i) / 3); q > .02 and (c.move_to(*a), c.line_to(a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q), c.set_line_width(20 * k), c.set_line_cap(1), c.set_source_rgba(*f01((236, 226, 204))), c.stroke())
    for i, (p, r, f) in enumerate(((P[0], 44, O_), (P[1], 42, N_), (P[2], 38, C_), (P[3], 38, C_), (P[4], 38, C_), (oh, 44, O_), (c1, 38, C_), (n1, 42, N_))): q = fjader((v * 9 - i) / 2.4); q > .02 and boll(c, p[0], p[1], r * k * q, f)
PAPP = {}
def lapp(text, st, f, vikt=800):
    k = (text, st, f, vikt); PAPP.setdefault(k, None); PAPP[k] = PAPP[k] or rad([(text, f, None)], tt(st, vikt)); return PAPP[k]
def bock(c, x, y, k, f, q):
    q = kl(q); P = [(-26, 2), (-6, 22), (32, -24)]; c.set_line_width(13 * k); c.set_line_cap(1); c.set_line_join(1); c.move_to(x + P[0][0] * k, y + P[0][1] * k); a = kl(q / .4); c.line_to(x + (P[0][0] + 20 * a) * k, y + (P[0][1] + 20 * a) * k)
    if q > .4: b = (q - .4) / .6; c.line_to(x + (P[1][0] + 38 * b) * k, y + (P[1][1] - 46 * b) * k)
    c.set_source_rgba(*f01(f)); c.stroke()
def lista(c, t, rader, x=OX, y=OY - 20, rubrik="NARKOTIKALISTAN"):
    """rader = [(text, tid, 'pa' eller 'av', tid då den kommer tillbaka eller None)]. 'av' studsar mot pappret och ramlar ner"""
    w, h = 700, 640; X, Y = x - w / 2, y - h / 2
    for d, a in ((26, .10), (14, .16)): rutan(c, X + 6, Y + d, w, h, 22); fyll(c, (0, 0, 0), a)
    rutan(c, X, Y, w, h, 20); lin(c, 0, Y, 0, Y + h, (0, (255, 250, 238), 1), (1, (236, 224, 200), 1)); c.fill(); rutan(c, x - 92, Y - 28, 184, 62, 16); fyll(c, (120, 128, 140)); rutan(c, x - 46, Y - 50, 92, 44, 18); fyll(c, (92, 100, 112))
    lagg(c, lapp(rubrik, 60, INK, 900), x, Y + 104, mitt=True); c.rectangle(X + 50, Y + 156, w - 100, 5); fyll(c, INK, .85); plats = 0
    for text, t0, typ, igen in rader:
        ry = Y + 236 + plats * 122; plats += 1; u = t - t0; c.rectangle(X + 50, ry + 56, w - 100, 2); fyll(c, INK, .16)
        c.save(); rutan(c, X + 54, ry - 32, 64, 64, 12); c.set_line_width(5); c.set_source_rgba(*f01(INK, .55)); c.stroke(); c.restore()
        if typ == "pa" or (igen and t >= igen - .16):
            if typ == "av": u = t - igen
            q = kl((u + .16) / .16); q > 0 and lagg(c, lapp(text, 58, RED if u > 0 else INK, 800), X + 146, ry - 38, q, 1.5 - .5 * q)
            u > 0 and bock(c, X + 86, ry, 1., RED, u / .16)
        elif u > -.28:
            if u < 0: q = 1 - (-u / .28); dx, dy, r, a = 520 * (1 - q) ** 1.6, 0, 0, q
            else: dx, dy, r, a = 150 * u + 26 * math.sin(min(u, .3) / .3 * math.pi), -210 * u + 1500 * u * u, 1.2 * u, 1 - inut((u - .55) / .3)
            if a > .01: l = lapp(text, 58, INK, 800); c.save(); c.translate(X + 370 + dx, ry + dy); c.rotate(r); rutan(c, -l[1] / 2 - 10, -46, l[1] + 20, 92, 14); fyll(c, (255, 255, 255), a); c.restore(); lagg(c, l, X + 370 + dx, ry + dy, a, 1, r, True)
ST_ = {}
def stampel(text, f=RED, st=118):
    if (text, f, st) not in ST_:
        from PIL import Image, ImageDraw
        F = tt(st, 900); w = int(F.getlength(text)) + 90; h = int(st * 1.78); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((8, 8, w - 9, h - 9), 18, fill=(255, 250, 238, 238), outline=f + (255,), width=13); a, ds = F.getmetrics(); d.text((45, (h - a - ds) / 2), text, font=F, fill=f + (255,)); ST_[(text, f, st)] = (A.surf(im), w, h, 0)
    return ST_[(text, f, st)]
def slastampel(c, t, t0, text, x=OX, y=OY + 40, rot=-.13, f=RED, st=118):
    q = kl((t - t0 + .10) / .10); q > 0 and lagg(c, stampel(text, f, st), x, y, q, 2.3 - 1.3 * q ** 2 + .05 * math.sin(kl((t - t0) / .3) * math.pi) * (t > t0), rot, True)
# ---------- film
class Film:
    """subklassa: START = scenernas starter i slag, LANGD, SMALL = tider för kameraslag, text(c, t), scen(i, c, t)"""
    SMALL = (); TON = .30
    def __init__(s): s.st = [q * S for q in s.START]; s.sl = s.LANGD * S; s.bygg()
    def i(s, t): return max(k for k, a in enumerate(s.st) if t >= a - 1e-9)
    def rad_(s, c, delar, y, t, t0, t1=99., st=122, x=84):
        """textrad som slår in på t0 och är borta vid t1. delar = 'vanlig *guld* !röd ruta!'"""
        k = ("R", delar, st)
        if k not in PAPP:
            D = []; [D.append((q[1:-1], GOLD, None) if q[0] == "*" else (q[1:-1], VIT, RED) if q[0] == "!" else (q, VIT, None)) for q in __import__("re").findall(r"\*[^*]+\*|![^!]+!|[^*!]+", delar)]; PAPP[k] = rad(D, tt(st, 900)); PAPP[k] = rad(D, tt(int(st * 912 / PAPP[k][1]), 900)) if PAPP[k][1] > 940 else PAPP[k]
        a = 1. if t0 <= 0 else kl((t - t0 + .02) / .09); a *= 1 - kl((t - t1 + .12) / .12)
        if a > .003: k_ = 1. if t0 <= 0 else .80 + .20 * fjader((t - t0) / .42); sp = PAPP[k]; assert sp[1] < 1000, (delar, sp[1]); lagg(c, sp, x, y, a, k_)
    def bild(s, t):
        """en ruta. Vid scenbyte: den gamla växer förbi kameran, den nya landar på samma ställe"""
        t = t % s.sl; su = C.ImageSurface(C.FORMAT_RGB24, W, H); c = C.Context(su); i = s.i(t); puls = 0.; c.save()
        for q in s.SMALL:
            u = t - q
            if 0 <= u < .5: puls = max(puls, math.exp(-u * 9)); c.translate(18 * math.exp(-u * 10) * math.sin(u * 92), 13 * math.exp(-u * 10) * math.cos(u * 77))
        with Vid(c, OX, OY, 1.0 + .05 * puls):
            s.varld(i).rita(c, t, 1 + .10 * ((t - s.st[i]) / 3)); s.varld(i).fram(c); n = s.st[i + 1] if i + 1 < len(s.st) else s.sl; H_ = s.TON
            if i > 0 and t - s.st[i] < H_ * .5: s._lager(c, i - 1, t, .5 + (t - s.st[i]) / H_)
            if n < s.sl and n - t < H_ * .5: s._lager(c, i, t, .5 - (n - t) / H_); s._ny(c, i + 1, t, .5 - (n - t) / H_)
            elif i > 0 and t - s.st[i] < H_ * .5: s._ny(c, i, t, .5 + (t - s.st[i]) / H_)
            else: s.scen(i, c, t)
        c.restore(); lin(c, 0, 0, 0, 900, (0, (5, 8, 14), .72), (.6, (5, 8, 14), .44), (1, (5, 8, 14), 0)); c.paint(); s.text(c, t); su.flush()
        return cv2.add(cv2.cvtColor(np.frombuffer(su.get_data(), np.uint8).reshape(H, su.get_stride() // 4, 4)[:, :W], cv2.COLOR_BGRA2BGR), A.KORN)
    def _lager(s, c, i, t, q):      # på väg ut, q 0 till 1
        if s.sammanhang(i): return
        c.push_group()
        with Vid(c, OX, OY, 1 + 1.5 * q ** 2): s.scen(i, c, t)
        c.pop_group_to_source(); c.paint_with_alpha(1 - inut((q - .15) / .6))
    def _ny(s, c, i, t, q):
        if s.sammanhang(i - 1): s.scen(i, c, t); return
        c.push_group()
        with Vid(c, OX, OY, .35 + .65 * ut(q)): s.scen(i, c, t)
        c.pop_group_to_source(); c.paint_with_alpha(inut((q - .25) / .45))
    def sammanhang(s, i): return False      # True = scen i och i + 1 visar samma sak, inget dyk emellan
    def ruta(s, n):
        """rörelseoskärpa: flera delbilder när kameran dyker eller slår"""
        t = n / FPS; snabb = any(abs(t - q) < s.TON * .5 + .02 for q in s.st[1:]) or any(-.12 < t - q < .1 for q in s.SMALL)
        if not snabb: return s.bild(t)
        return np.mean([s.bild(t + d / FPS * .6) for d in (-.375, -.125, .125, .375)], 0, dtype=np.float32).astype(np.uint8)
def _del(a):
    mod, i, n0, n1, ut_ = a; F = __import__(mod).Klipp(); q = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-maxrate", "14M", "-bufsize", "20M", "-pix_fmt", "yuv420p", "-threads", "1", ut_], stdin=subprocess.PIPE)
    for n in range(n0, n1): q.stdin.write(cv2.cvtColor(F.ruta(n), cv2.COLOR_BGR2RGB).tobytes())
    q.stdin.close(); assert q.wait() == 0; return ut_
def kor(mod):
    """python3 klipp.py ut.mp4   eller   python3 klipp.py prov.jpg 0,1.2,3"""
    sys.modules.setdefault(mod, sys.modules["__main__"]); K = sys.modules["__main__"].Klipp; mal = sys.argv[1]
    if mal.endswith(".jpg"):
        F = K(); I = [cv2.resize(F.ruta(int(float(q) * FPS)), (432, 768), interpolation=cv2.INTER_AREA) for q in sys.argv[2].split(",")]; n = 7; I += [I[0] * 0] * (-len(I) % n); cv2.imwrite(mal, np.vstack([np.hstack(I[k:k + n]) for k in range(0, len(I), n)])); return
    import tempfile; from multiprocessing import Pool; import musik, ambient; F = K(); N = round(F.sl * FPS); m = tempfile.mkdtemp(); g = np.linspace(0, N, 7).round().astype(int)
    with Pool(2) as p: L = p.map(_del, [(mod, i, int(g[i]), int(g[i + 1]), f"{m}/{i}.mp4") for i in range(6)], chunksize=1)
    open(m + "/l.txt", "w").write("".join(f"file '{q}'\n" for q in L)); ambient.skriv(m + "/m.wav", F)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", m + "/l.txt", "-i", m + "/m.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-t", str(F.sl), "-movflags", "+faststart", mal], check=True); print("klar", mal)
SLUT_SMA = [("Toppslätskivlingen är narkotika i Sverige", 34, 1.0)]
