"""CIA och svampen som berättelse i tre akter (Toni 2026-12-27: den förra hade ingen röd tråd och ingen filmatisering).
En man att följa, en hemlighet i väskan, en natt som går fel och ett slut som svarar på första bilden.
BIO=1 ELD=1 SKALA=1 python3 berattelsen.py ut.mp4   |   PROV=3:1.2,5:.4 python3 berattelsen.py bild.jpg   (tagning:sekund)
Fakta: John Marks 1979 kap 7, samma som p2_spionen. Inget läggs till som inte står där."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); ARG = [os.path.abspath(a) if i else a for i, a in enumerate(sys.argv)]
import spionen as S, djur
from spionen import *
from stilar import tt as grot
for k in S.T_: S.T_[k] = []
if not ELD:
    import himlar; S.KVALL = KVALL = himlar.KVALL; S.GULD = GULD = himlar.MEXIKO; S.NATT = NATT = himlar.NATT; S.DAG = DAG = himlar.SJUK; S.ALP = ALP = himlar.ALP
if ELD: S.PSI = text([("psilocybin", 1)], 150)
CREAM = (217, 235, 243)
def rad(s, st=104): return text([(q, tn) for q, tn in s], st)
def kick(s):
    """liten rad ovanför texten: var vi är"""
    f = grot(34, 700); sp = 5; b = sum(f.getlength(c) + sp for c in s); im = Image.new("RGBA", (int(b) + 60, 110), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 30
    d.line([(30, 32), (30 + 70, 32)], fill=(236, 60, 40, 255), width=5)
    for c in s: d.text((x, 44), c, font=f, fill=(24, 20, 16, 255) if os.environ.get("STIL") == "tryck" else (243, 235, 217, 255)); x += f.getlength(c) + sp
    return np.asarray(im)[..., [2, 1, 0, 3]].copy(), 30, 30
# ---------- nya tagningar
def duon(t, D):
    """sidobild: ledaren går först med blicken framåt, CIA:s man går bakom med sin väska"""
    pz = 46.4 - 1.7 * t; fa = t * math.pi / SLAG * .62; b = Bild((3.7 - .10 * t, .42, pz - 1.7 + .25 * t), (.15, 1.62, pz + .50), .02, 1.52, NOLL, ((-.45, .50, -.74), "ffe2b8", "8c8cd8"), t=t); b.himmel(KVALL, .1); b.LYFT = -.02; b.SKARPA = .5; b.rita(ALL); gm = math.sin(fa) * .55
    b.rita(tf(aventyrare(t, ((rx(gm), rx(.35)), (rx(-gm), rx(.35))), ((rx(-gm * .9), rx(-max(0, math.cos(fa)) * .7)), (rx(gm * .9), rx(-max(0, -math.cos(fa)) * .7)))), None, (-.1, pa(sth, 0, pz - .55) + .14 + .03 * abs(math.cos(fa)), pz - .55), 1.05)); b.rita(tf(agent(fa + 1.1, .75, .05, 0), None, (.15, pa(sth, 0, pz + 1.55) + .12, pz + 1.55))); return b.klar(.3)
def bergen(t, D):
    """planet som en liten skugga över bergen, rakt framför glöden"""
    b = Bild((.6 - .25 * t, -.6, -10.6), (.3, 3.0, 6), .02, 1.42, NOLL, ((-.48, .60, -.64), "fff0d0", "8490dc"), t=t); b.himmel(S.GULD if not ELD else ALP, 0); b.tk, b.SKARPA, b.LYFT, b.SKIVA = .0040, .25, .02, .24; b.rita(S.APL); x = -8.5 + 4.1 * t; p = np.array([x, 4.0 + .28 * t + .10 * math.sin(t * 2.2), 9.]); b.bfok = 19.; b.rita(tf(plan_(t * 60, 0), ry(math.pi / 2 - .35) @ rx(-.07) @ rz(.10 + .05 * math.sin(t * 1.4)), p, 1.0)); b.rita(tf(djur.drake(t, 1.75), ry(-math.pi / 2 + .25) @ rz(-.85 + .10 * math.sin(t)), (7.4 - 2.5 * t, 9.7 + .25 * t, 12.5))); return b.klar(.25)
def axeln(b, t):
    """han står utanför ringen med ryggen mot oss och ser på"""
    h_ = math.atan2(b.fw[0], b.fw[2]); fh = np.array([math.sin(h_), 0, math.cos(h_)]); r_ = np.array([math.cos(h_), 0, -math.sin(h_)]); p = b.pos + fh * 3.0 - r_ * .78; p[1] = .14 + max(0, b.pos[1] - 2.0) * .35; b.rita(tf(agent(0, 0, .02, .06 * math.sin(t * .9)), ry(h_ + math.pi), p, .98))
def natten(t, D):
    S.EXTRA.append(axeln)
    try: return S.s6(t, D)
    finally: S.EXTRA.clear()
# ---------- små hälsningar i kanterna
_g = np.random.default_rng(77); STENAR = []
for q in range(26): x = (1 if q % 2 else -1) * _g.uniform(2.3, 3.0); z = 10 + q * 1.55; x = -abs(x) if z > 36 else x; STENAR.append(tf(djur.adelsten(("e83048", "38c868", "9048e8", "f8b830")[q % 4], _g.uniform(.26, .36)), ry(_g.uniform(0, 6)) @ rz(_g.uniform(-.3, .3)), (x, pa(sth, x, z) + .20, z)))
S.ALL = ALL = cat(ALL, *STENAR)
S.PLA = cat(S.PLA, *[tf(djur.adelsten(f, .30), ry(i * 2.) @ rz(.2), (x, pa(S.plh, x, z) + .18, z)) for i, (f, x, z) in enumerate((("e83048", -2.6, -1.4), ("38c868", 2.5, -2.0), ("f8b830", -.4, -2.4)))])
def med(f, krok=None, vrid=0.):
    """kör en tagning med en krok (eldflugan) och en extra vridning på näbben"""
    def g(t, D):
        djur.VRID = vrid; Bild.KROK = krok and staticmethod(lambda b: krok(b, b.t))
        try: return f(t, D)
        finally: djur.VRID = 0.; Bild.KROK = None
    return g
fluga = lambda dx, dy, dz=0.: lambda b, t: djur.eldfluga(b, t, b.mal + b.r * dx + np.array([0, dy, 0]) - b.fw * dz)
# ---------- manus: (bild, takt i filmen, scenens tempo, plats, [(från slag, till slag, rader)])
A, B_, C_ = 0, 1, 4
MANUS = [
    (S.s1, 9, .60, None, [(-.8, 9, [rad([("CIA vill göra", 0)], 112), rad([("magisk svamp", 1)], 120), rad([("till ett ", 0), ("vapen", 4)], 112)])]),
    (med(S.s2, fluga(.80, -.75, .3), .95), 7, .66, "James Moore, kemist", [(.8, 7, [rad([("Därför betalar de", 0)]), rad([("honom i hemlighet", 1)])])]),
    (bergen, 8, 1., "Mexiko, 1956", [(.5, 8, [rad([("Han följer med", 0)]), rad([("på jakt efter svampen", 1)], 100)])]),
    (med(duon, fluga(.55, -.50, .5)), 6, 1., None, [(.4, 6, [rad([("Resans ledare", 0)]), rad([("anar ingenting", 1)])])]),
    (med(natten, None, .75), 9, .44, "Bergen i Mexiko", [(.6, 9, [rad([("När mörkret faller", 0)]), rad([("börjar ceremonin", 1)])])]),
    (S.s7, 8, .75, None, [(.8, 8, [rad([("Resans ledare får en", 0)], 96), rad([("av sitt livs starkaste", 0)], 96), rad([("upplevelser", 1)], 96)])]),
    (S.s8, 7, .46, None, [(.3, 4.2, [rad([("Men CIA:s man", 0)], 112)]), (4.2, 7, [rad([("Men CIA:s man", 0)], 112), rad([("får diarré", 1)], 112)])]),
    (med(S.s9, fluga(-1.3, .9, .6), .85), 9, .66, "Hemma i labbet", [(.5, 4.4, [rad([("Han jagar ämnet", 0)]), rad([("i svampen", 1)])]), (4.4, 9, [rad([("CIA vill ha det", 0)]), rad([("för sig självt", 1)])])]),
    (S.s10, 9, .50, "Schweiz", [(.4, 9, [rad([("Men Albert Hofmann", 0)], 100), rad([("hinner före", 1)], 100)]), (4.1, 9, [rad([("Han döper det till", 0)], 62)], 1235, 146)]),
    (med(S.s11, fluga(1.5, -2.6, 3.5)), 14, .60, None, [(.5, 5, [rad([("De ville styra", 0)], 112), rad([("svampen", 1)], 112)]), (6.0, 14, [rad([("Det gick inte", 0)], 124)]), (8.6, 14, [None, rad([("Den blev aldrig", 0)], 100), rad([("något ", 0), ("vapen", 4)], 100)])]),
]
STA = np.cumsum([0] + [m[1] for m in MANUS]) * SLAG; SLUT = float(STA[-1])
RADH = 128
def skriv_text(im, i, t):
    f, n, tempo, plats, tx = MANUS[i]; y0 = 318
    if plats: lagg(im, KI[i], 80, 286, ut((t - .05) / .4)); y0 = 352
    for a, b, rs, *yy in tx:
        a, b = a * SLAG, b * SLAG; y = yy[0] if yy else y0; sist = b >= n * SLAG - 1e-6
        if t < a or (t > b and not sist): continue
        for j, r in enumerate(rs):
            if r is None: y += RADH; continue
            fanns = any(b2 * SLAG == a and len(r2) > j and r2[j] is not None and np.array_equal(r2[j][0], r[0]) for a2, b2, r2, *_y in tx); q = 1 if fanns else (t - a - j * .16) / .45; k = ut(q) if q > 0 else 0; lagg(im, r, yy[1] if len(yy) > 1 else 80, y + 24 * (1 - k), k * (1 if sist else 1 - kl((t - b + .15) / .15) * (not any(a2 * SLAG == b and len(r2) > j for a2, b2, r2, *_y in tx)))); y += r[0].shape[0] - 74
    return im
KI = {i: kick(m[3].upper()) for i, m in enumerate(MANUS) if m[3]}
def ruta(i, t, n=None):
    f, sl, tempo, _p_, _t = MANUS[i]; D = sl * SLAG; n = n or {2: 3, 5: 3}.get(i, 2); su = np.zeros((H, W, 3), np.uint16); Bild.ramnr = int(round(t * FPS)) + 97 * i
    for k in range(n): Bild.sub = k; tt_ = max(0, t + ((k + .5) / n - .5) * (0 if i in (0, 9) else .5) / FPS); su += f(tt_ * tempo, D * tempo)
    im = (su // n).astype(np.uint8)
    if i == 0 and t < .3: im = cv2.convertScaleAbs(im, alpha=.55 + .45 * t / .3)      # ingen svart start, flödet är för snabbt för det
    if i == 5 and t > D - .25: im = cv2.addWeighted(im, 1 - ss((t - D + .25) / .25), im * 0, 0, 0)      # upplevelsen slocknar, sedan tystnad
    if i == 6 and t < .35: im = cv2.convertScaleAbs(im, alpha=ss(t / .35))
    if i == len(MANUS) - 1 and t > D - .5: im = cv2.convertScaleAbs(im, alpha=1 - .0 * t)
    return skriv_text(im, i, t)
S.KAL = (np.zeros((4, 4, 4), np.uint8), 0, 0)      # källan står i bildtexten, inte i filmen (Toni 27 dec)
def rendera(a):
    i, mapp = a; ut_, tmp = f"{mapp}/t{i:02d}.mp4", f"{mapp}/t{i:02d}.tmp.mp4"
    if os.path.exists(ut_): return
    n0, n1 = round(STA[i] * FPS), round(STA[i + 1] * FPS); p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-threads", "1", tmp], stdin=subprocess.PIPE)
    for n in range(n0, n1): p.stdin.write(cv2.cvtColor(ruta(i, (n - n0) / FPS), cv2.COLOR_BGR2RGB).tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, ut_)
if __name__ == "__main__":
    if os.environ.get("PROV"):
        ims = [cv2.resize(ruta(int(a.split(":")[0]) - 1, float(a.split(":")[1]), 1), (620, 1102), interpolation=cv2.INTER_AREA) for a in os.environ["PROV"].split(",")]; n = int(os.environ.get("N", 5)); ims += [ims[0] * 0] * (-len(ims) % n); cv2.imwrite(ARG[1], np.vstack([np.hstack(ims[k:k + n]) for k in range(0, len(ims), n)])); sys.exit()
    import musik_groove as MU, shutil; mal = ARG[1]; lager_ = mal[:-4] + "_scener"; os.makedirs(lager_, exist_ok=True)
    with Pool(2) as p: p.map(rendera, sorted([(i, lager_) for i in range(len(MANUS))], key=lambda j: -MANUS[j[0]][1]), chunksize=1)
    m = tempfile.mkdtemp(); open(f"{m}/l.txt", "w").write("".join(f"file '{lager_}/t{i:02d}.mp4'\n" for i in range(len(MANUS)))); MU.skriv(f"{m}/m.wav", [float(q) for q in STA], SLUT)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{m}/l.txt", "-i", f"{m}/m.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "aresample=176400,alimiter=limit=0.71:attack=2:release=60:level=0,aresample=44100", "-c:a", "aac", "-b:a", "224k", "-shortest", "-movflags", "+faststart", f"{m}/u.mp4"], check=True); shutil.move(f"{m}/u.mp4", mal); print("klar", mal)
