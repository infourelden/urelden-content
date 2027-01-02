"""2. HITCHCOCK: tittaren ser bomben först. En enda bild, en klocka och väntan. Utklippta former i fyra färger."""
from bas import *
SLUT = 32.4; RD, SV, CR, MK = (226, 74, 34), (18, 14, 16), (247, 234, 205), (150, 34, 20)
K = "londrina-solid"; UX, UY, UR = 530, 850, 408; BORD = 1345; TY = 250
TT = (0, 2.7, 5.3, 7.5, 10.0, 12.6, 15.1, 17.7, 20.6, 23.3, 25.8, 29.0)
def taggig(r, n, amp, seed): R = random.Random(seed); return [(r + R.uniform(-amp, amp)) for _ in range(n)]
_r = taggig(1, 46, .012, 3)
def visare(c, v, l, b, f):
    with Vid(c, UX, UY, 1, r=v): poly(c, [(-b * .7, 46), (b * .5, 52), (b, -l * .55), (b * .25, -l), (-b * .35, -l * .97), (-b * 1.05, -l * .5)]); fyll(c, f)
def klocka(c, tim, f, siff, sektor=0., sf=RD, s0=8., utan=None, na=1.):
    poly(c, [(UX + UR * q * math.cos(i * P2 / 46), UY + UR * q * math.sin(i * P2 / 46)) for i, q in enumerate(_r)]); fyll(c, f)
    if sektor > .01: a0 = s0 / 12 * P2 - math.pi / 2; c.move_to(UX, UY); c.arc(UX, UY, UR * .93, a0, a0 + sektor / 12 * P2); c.close_path(); fyll(c, sf)
    R = random.Random(5)
    for h in range(12):
        if h == utan: continue
        with Vid(c, UX, UY, 1, r=h * P2 / 12 + R.uniform(-.015, .015)): b = 17 if h % 3 == 0 else 10; l = 74 if h % 3 == 0 else 46; poly(c, [(-b, -UR * .91), (b * .8, -UR * .925), (b * .6, -UR * .91 + l), (-b * .7, -UR * .91 + l * .95)]); fyll(c, siff)
    txt(c, "LONDON" if f == CR else "USA", UX, UY - UR * .40, K, 50, siff, sp=5, a=na); txt(c, "1799" if f == CR else "2016", UX, UY + UR * .50, K, 74, siff, sp=5, a=na)
    visare(c, tim * P2 / 12, UR * .56, 22, siff); visare(c, (tim % 1) * P2, UR * .80, 14, siff); cirkel(c, UX, UY, 27, siff)
def person(c, x, y, k, rita, sp=1, lut=0., b=100, sk=0., f=SV, hand=True):
    c.set_source_rgba(*f01(f))
    with Vid(c, x, y, k * sp, k):
        byst(c, b, (BORD + 30 - y) / k); hand and arm(c, b * .40, 74, b * .40 + 92, (BORD - 20 - y) / k - 96 * sk, 30)
        with Vid(c, 0, 0, 1, r=lut): rita(c)
def gryta(c, x=545, y=BORD):
    for i, (dx, h, b, l) in enumerate(((-88, 74, 52, -.50), (88, 78, 52, .48), (-50, 112, 58, -.22), (52, 118, 60, .20), (0, 142, 66, .02))): svamp(c, x + dx, y - 74, h, b, l)
    c.set_source_rgba(*f01(SV)); poly(c, [(x - 142, y - 96), (x + 139, y - 92), (x + 122, y + 2), (x - 126, y + 4)]); c.fill(); poly(c, [(x + 130, y - 80), (x + 318, y - 104), (x + 322, y - 80), (x + 128, y - 48)]); c.fill(); poly(c, [(x - 146, y - 104), (x + 145, y - 100), (x + 143, y - 84), (x - 145, y - 86)]); fyll(c, CR); poly(c, [(x - 118, y - 62), (x - 60, y - 60), (x - 64, y - 50), (x - 116, y - 50)]); fyll(c, CR, .8)
def bord(c, f=SV):
    c.set_source_rgba(*f01(f)); poly(c, [(-900, BORD - 4), (300, BORD + 2), (W + 900, BORD - 3), (W + 900, BORD + 38), (-900, BORD + 42)]); c.fill(); poly(c, [(70, BORD + 30), (150, BORD + 30), (118, H + 900), (64, H + 900)]); c.fill(); poly(c, [(930, BORD + 30), (1010, BORD + 30), (1016, H + 900), (962, H + 900)]); c.fill()
def tim(t):
    if t < TT[3]: return 8.
    if t < TT[5]: return 8 + .5 * mj((t - TT[3]) / .9) + .5 * mj((t - TT[4]) / .9)
    return 9 + 7 * mj((t - TT[7]) / 1.5)
def familj(c, t):
    c.save(); c.rectangle(-900, -900, 3000, BORD + 912); c.clip(); _familj(c, t); c.restore()
def _familj(c, t):
    fr = 1 - mj((t - TT[4] - .9) / .25); a = lambda f: fr * max(0, math.sin(t * 2.4 + f)) ** 2 + (1 - fr) * .9      # skedarna fryser i luften när klockan slår nio
    tappad = t > TT[5] - .12; fn = .10 * math.sin(t * 2) * fr
    person(c, 1030, 1096, 1.12, lambda c: huvud_flicka(c, False, True), -1, fn, 104, a(2.2)); person(c, 880, 1146, 1.02, lambda c: huvud_flicka(c), -1, -fn, 92, a(.7)); person(c, 356, 1172, .92, lambda c: huvud_flicka(c, True), 1, fn, 88, a(3.6))
    sk = mj((t - TT[4] - .5) / .3) * abs(math.sin(t * 15)) if t < 17 else 0.
    person(c, 738, 1172 - 16 * sk, .96, lambda c: huvud_pojke(c, sk), -1, -.30 * mj((t - TT[4] - .5) / .4) * (t < 17), 86, a(5.1))
    person(c, 165, 1078, 1.34, huvud_man, 1, -.02 + .18 * (t > TT[5] - .3) * (t < 17), 118, 0 if tappad else a(0))
def spiral(c, x, y, v, b, k, a=1.):
    """svindeln. b = hur stor del som är svart"""
    V = [i * .10 for i in range(-10, 420)]; r = lambda q: 3.2 * math.exp(.145 * q) * k
    c.new_path(); [c.line_to(x + r(q) * math.cos(q + v), y + r(q) * math.sin(q + v)) for q in V]; [c.line_to(x + r(q + b * P2) * math.cos(q + v), y + r(q + b * P2) * math.sin(q + v)) for q in reversed(V)]; c.close_path(); fyll(c, SV, a)
def rader(c, t, t0, t1, r, f=SV, m=CR, st=104, forsta=False):
    if t0 <= t < t1: block(c, r, TY + (28 if t >= TT[11] else 0), st, 1.06, namn=K, farg=f, mark=m, a=1. if forsta else mj((t - t0) / .18))
def patient(c):
    huvud_flicka(c, False); kurva(c, [(42, -92, 1), (46, -116), (30, -146), (-4, -156), (-44, -142), (-60, -108), (-54, -72), (-42, -52), (-28, -60, 1), (-14, -84), (12, -98)]); fyll(c, MK); kurva(c, [(-46, -66, 1), (-66, -46), (-74, -10), (-60, 14), (-50, -8), (-38, -44, 1)]); fyll(c, MK); c.set_source_rgba(*f01(SV))
def ruta(c, t):
    if t < TT[5] + 2.2 or TT[7] <= t < TT[8] or t >= TT[11]:
        sist = t >= TT[11]; tackt(c, RD); c.save(); z = 1 + 1.75 * (1 - mj((t - 2.45) / 1.3)) if t < TT[5] else 1.; z *= 1 + .05 * kl((t - 5) / 7.6) if t < TT[5] else 1.05 if t < 17 else 1.
        fx, fy = 545, 1262; oy = 1010 + (fy - 1010) * (1 - kl((z - 1) / 1.75)); c.translate(530 + (fx - 530) * (1 - kl((z - 1) / 1.75)), oy); c.scale(z, z); c.translate(-fx, -fy)
        klocka(c, 8. if sist else tim(t), CR, SV, na=mj((t - 3.6) / .3))
        if sist: c.save(); c.rectangle(-900, -900, 3000, BORD + 912); c.clip(); person(c, 205, 1078, 1.34, huvud_man, 1, .02 * math.sin(t * 1.4), 118, 0); c.restore()
        else: familj(c, t)
        gryta(c); bord(c); c.restore()
        if TT[5] <= t < 17: u = t - TT[5]; tackt(c, RD) if False else None; spiral(c, 330, 1000, -u * 3.2, min(1.02, .10 + .55 * u), 1.); 
    if TT[5] <= t < TT[7]:
        u = t - TT[5]; a = mj((u - 1.25) / .5); c.set_source_rgba(*f01(SV, a)); c.paint() if a > 0 else None
    if TT[8] <= t < TT[11]:      # samma bild 2016
        tackt(c, CR); c.save(); z = 1 + .04 * (t - TT[8]) / 8.4; c.translate(530, 1010); c.scale(z, z); c.translate(-530, -1010); sek = 8 * mj((t - TT[10] - .3) / 2.0); klocka(c, 8 + sek if t >= TT[10] else 10.2, RD, SV, sek, (255, 190, 60), utan=6) ; f2 = (18, 14, 16)
        person(c, 250, 1100, 1.26, patient, 1, -.05 + .02 * math.sin(t * 1.3), 104, 0, hand=False); person(c, 850, 1110, 1.18, lambda c: huvud_flicka(c, True), -1, .02 * math.sin(t * 1.1 + 1), 100, 0, hand=False); bord(c)
        x, y = 530, BORD; c.set_source_rgba(*f01(SV)); poly(c, [(x - 52, y - 130), (x + 50, y - 128), (x + 38, y), (x - 40, y)]); c.fill(); poly(c, [(x - 42, y - 118), (x + 41, y - 118), (x + 31, y - 8), (x - 32, y - 8)]); fyll(c, CR); poly(c, [(x - 39, y - 78), (x + 38, y - 76), (x + 31, y - 8), (x - 32, y - 8)]); fyll(c, (150, 190, 196)); c.restore()
    rader(c, t, 0, TT[1], ("I grytan ligger", "*magisk svamp*"), m=RD, forsta=True); rader(c, t, TT[1] + .95, TT[2], ("De vet", "inte om det")); rader(c, t, TT[2], TT[3], ("08.00", "De äter")); rader(c, t, TT[3], TT[4], ("*08.30*", "Ingenting händer")); rader(c, t, TT[4], TT[5], ("*09.00*", "Nu händer det"))
    rader(c, t, TT[5] + 1.3, TT[6], ("Pappan tappar", "*synen*"), CR, RD); rader(c, t, TT[6], TT[7] - .1, ("Han är säker på", "att han ska *dö*"), CR, RD); rader(c, t, TT[7] + .5, TT[8], ("Åtta timmar senare är", "alla fem *utom fara*"))
    rader(c, t, TT[8], TT[9], ("217 år senare fick 51", "cancersjuka *samma ämne*"), SV, RD); rader(c, t, TT[9], TT[10], ("De blev *mindre rädda*", "för att dö"), SV, RD); rader(c, t, TT[10], TT[11], ("De hade förberetts", "i *nästan åtta timmar*"), SV, RD); rader(c, t, TT[11], 99, ("Pappan visste inte", "vad han åt"))
    if t > TT[11]: loggan(c, W / 2 - 10, 108, 62, True, mj((t - TT[11] - 1.0) / .3))
# ---------------------------------------------------------------- ljudet: Edvard Griegs I bergakungens sal (1875, fri), som går fortare och fortare tills allt tystnar
def ljud(m):
    N = []; A = [(0, 1, 47), (1, 1, 49), (2, 1, 50), (3, 1, 52), (4, 1, 54), (5, 1, 50), (6, 2, 54), (8, 1, 53), (9, 1, 49), (10, 2, 53), (12, 1, 52), (13, 1, 48), (14, 2, 52), (16, 1, 47), (17, 1, 49), (18, 1, 50), (19, 1, 52), (20, 1, 54), (21, 1, 50), (22, 1, 54), (23, 1, 59), (24, 1, 57), (25, 1, 54), (26, 1, 50), (27, 1, 54), (28, 4, 57)]
    tot = 64.; v0, v1 = 1., 2.35; slut = TT[5]; f = lambda e: (v1 - v0 + 0) and (math.log(1 + (v1 / v0 - 1) * e / tot) / math.log(v1 / v0)) * slut      # jämnt ökande tempo
    def spela(e, l, n, v, ins): a, b = f(e), f(e + l * .8); N.append((a, b - a, n, v, ins))
    for d, tr, st in ((0, 0, 52), (32, 7, 74)):
        for e, l, n in A:
            st2 = st + 26 * (d + e) / 64
            spela(d + e, l, n + tr, st2, 70); spela(d + e, l * .7, n + tr, st2 + 4, 45); d and spela(d + e, l * .7, n + tr + 12, st2, 45); d and e > 15 and spela(d + e, l, n + tr + 24, st2, 48)
        for e in range(0, 32, 2): spela(d + e, .6, (35 if e % 4 == 0 else 42) + (tr if tr < 7 else -5) if d == 0 else (30 if e % 4 == 0 else 37) + 12, st + 6, 43 if d else 45)
    for n in (35, 47, 54, 59, 62, 66, 71): N.append((slut - .10, .22, n, 118, 48)); 
    N.append((slut - .10, .5, 35, 120, 47))
    for a, l, ns, v in ((TT[5] + .1, 4.9, (35, 36, 42), 54),): [N.append((a, l, n, v, 44)) for n in ns]      # mörkret: låga strängar som darrar
    dur = ((TT[7], 2.9, (35, 54, 59, 63)), (TT[8], 2.7, (40, 56, 59, 64)), (TT[9], 2.5, (42, 54, 58, 61)), (TT[10], 3.2, (44, 56, 59, 63)))
    for a, l, ns in dur: [N.append((a, l, n, 50, 48)) for n in ns]
    M = ((0, 59), (1, 61), (2, 63), (3, 64), (4, 66), (5, 63), (6, 66)); s = (TT[8] - TT[7]) / 8
    for k, (a, l, tr) in enumerate(((TT[7], 2.9, 0), (TT[8], 2.7, 5), (TT[9], 2.5, 7 - 12 + 0), (TT[10], 3.2, 0))):
        for e, n in M: N.append((a + e * l / 8, l / 8 * (1.9 if e == 6 else .9), n + tr + 12, 62, 73)); N.append((a + e * l / 8, .2, n + tr, 50, 45))
    N += [(TT[11] + .02, .25, n, 90, 45) for n in (35, 47, 54)]
    x = orkester(N, m.l); x /= np.abs(x[:int(slut * SR)]).max(); m.lagg(x, 0, .85, rum=.35)
    k = 0; u = .0
    while u < SLUT - .3:
        if not (TT[5] - .2 < u < TT[7]): m.lagg(tick(k), u, .30 if u < TT[11] else .55)
        k += 1; u += .5
    for b in (TT[4],): [m.lagg(klirr(520, 1.6, 2.2) + .4 * klirr(1040, 1.6, 4), b + .0, .0)]
    m.lagg(klirr(2500, .9, 8), TT[5] + .12, .42, -.3); m.lagg(klirr(2900, .6, 11), TT[5] + .34, .24, -.3); m.lagg(klirr(2700, .5, 14), TT[5] + .46, .14, -.3)      # skeden faller
    for q in range(5): m.lagg(hjarta(), TT[5] + .9 + q * .86, .9)
if __name__ == "__main__": kor("hitchcock")
