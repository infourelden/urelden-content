"""Fem nya visuella riktningar för Ur Elden, renderade med samma innehåll (Lund-posten) för jämförelse.
Körs: python3 framtida/nya_riktningar.py /tmp/bg /tmp/riktningar
"""
import sys, os, random, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageOps
from designs5 import vfont, TT, FR
from notes_render import aa_rrect, logo, logo_width, FL_DARK, FL_CREAM, DARK, CREAM

W, H = 1080, 1920
RED = (214, 48, 39)
EMBER = (232, 112, 44)
INK = (24, 20, 16)
MONO = "/usr/share/texmf/fonts/opentype/public/lm/lmmono10-regular.otf"
MONOB = "/usr/share/texmf/fonts/opentype/public/lm/lmmonolt10-bold.otf"
BG, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)


def cover(path):
    im = Image.open(path).convert("RGB")
    im = ImageOps.fit(im, (W, H), Image.LANCZOS)
    return im


def tt(size, w=700, wdth=100):
    return vfont(TT, size, wght=w, wdth=wdth, opsz=size if size < 72 else 72)


def fr(size, w=500, ital=False):
    return vfont(FR, size, wght=w, opsz=144 if size > 60 else size, SOFT=0, WONK=1 if ital else 0)


def toks(text):
    out, on = [], False
    for w in text.split():
        s = w.startswith("*"); e = w.endswith("*")
        clean = w.strip("*")
        out.append((clean, on or s))
        if s and not e: on = True
        if e and not s: on = False
        if s and e: pass
    return out


def wrap(text, font, maxw):
    lines, cur = [], []
    for word, hl in toks(text):
        trial = " ".join(w for w, _ in cur + [(word, hl)])
        if cur and font.getlength(trial) > maxw:
            lines.append(cur); cur = [(word, hl)]
        else:
            cur.append((word, hl))
    if cur: lines.append(cur)
    return lines


def grad(img, y0, y1, a0, a1, color=(0, 0, 0)):
    ov = Image.new("RGBA", img.size, color + (0,))
    d = ImageDraw.Draw(ov)
    for y in range(max(0, y0), min(H, y1)):
        t = (y - y0) / max(1, (y1 - y0))
        d.line([(0, y), (W, y)], fill=color + (int(a0 + (a1 - a0) * t),))
    if y1 < H:
        d.rectangle([0, y1, W, H], fill=color + (a1,))
    return Image.alpha_composite(img.convert("RGBA"), ov)


def grain(img, amt=10, seed=1):
    random.seed(seed)
    n = Image.effect_noise((W // 2, H // 2), amt).resize((W, H)).convert("L")
    n = n.point(lambda v: 128 + (v - 128))
    base = img.convert("RGB")
    return Image.blend(base, Image.merge("RGB", (n, n, n)), 0.06)


def draw_lines(img, lines, font, x, y, color, lh, hl_style=None, align="left", maxw=None):
    """hl_style: ('box', color) eller ('marker', color) eller ('text', color)."""
    d = ImageDraw.Draw(img)
    asc, desc = font.getmetrics()
    sp = font.getlength(" ")
    for line in lines:
        lw = sum(font.getlength(w) for w, _ in line) + sp * (len(line) - 1)
        cx = x if align == "left" else x + (maxw - lw) / 2
        # markera sammanhängande highlight-sekvenser
        i = 0
        while i < len(line):
            w, hl = line[i]
            if hl and hl_style and hl_style[0] in ("box", "marker"):
                j = i; seg = []
                while j < len(line) and line[j][1]:
                    seg.append(line[j][0]); j += 1
                s = " ".join(seg); sw = font.getlength(s)
                if hl_style[0] == "box":
                    pad = font.size * 0.16
                    aa_rrect(img, (cx - pad, y + font.size * 0.08, cx + sw + pad, y + asc + desc * 0.55), font.size * 0.12, fill=hl_style[1] + (255,))
                else:
                    aa_rrect(img, (cx - 6, y + asc * 0.45, cx + sw + 6, y + asc + desc * 0.35), 4, fill=hl_style[1] + (255,))
                d = ImageDraw.Draw(img)
                tcol = hl_style[2] if len(hl_style) > 2 else color
                d.text((cx, y), s, font=font, fill=tcol)
                cx += sw + sp; i = j
            else:
                col = hl_style[1] if (hl and hl_style and hl_style[0] == "text") else color
                d.text((cx, y), w, font=font, fill=col)
                cx += font.getlength(w) + sp; i += 1
        y += lh
    return y


def save(img, name):
    img.convert("RGB").save(os.path.join(OUT, name), quality=95, subsampling=0)


# ---------------- Innehåll (Lund-posten) ----------------
BGF = os.path.join(BG, "aldo-houtkamp-ToAky2Cc3iI-unsplash.jpg")


# ================= A: RUBRIKEN PÅ BILDEN =================
def A1(bg, kicker, head, under):
    img = ImageEnhance.Brightness(bg).enhance(0.8).convert("RGBA")
    img = grad(img, 250, 1500, 40, 210)
    d = ImageDraw.Draw(img)
    f = tt(122, 900, 92)
    lines = wrap(head, f, 900)
    lh = 136
    y = 1430 - lh * len(lines) - 160
    kf = tt(36, 800)
    d.text((80, y - 78), kicker, font=kf, fill=(255, 255, 255))
    d.line([(80, y - 24), (180, y - 24)], fill=RED, width=6)
    y = draw_lines(img, lines, f, 80, y, (255, 255, 255), lh, ("box", RED, (255, 255, 255)))
    uf = tt(46, 500)
    for l in wrap(under, uf, 860):
        ImageDraw.Draw(img).text((80, y + 30), " ".join(w for w, _ in l), font=uf, fill=(255, 255, 255, 230)); y += 60
    logo(ImageDraw.Draw(img), img, 80, 175, 30, (255, 255, 255), FL_CREAM)
    return img


def A2(bg, text, nr, tot):
    img = ImageEnhance.Brightness(bg).enhance(0.62).filter(ImageFilter.GaussianBlur(3)).convert("RGBA")
    f = tt(60, 700)
    blocks = [wrap(p, f, 900) for p in text.split("\n")]
    lh = 92
    total_h = sum(len(b) for b in blocks) * lh + (len(blocks) - 1) * 40
    y = (H - total_h) / 2 - 80
    for b in blocks:
        for line in b:
            s = " ".join(w for w, _ in line)
            lw = f.getlength(s)
            aa_rrect(img, (80 - 18, y - 4, 80 + lw + 18, y + 80), 14, fill=(0, 0, 0, 190))
            draw_lines(img, [line], f, 80, y + 4, (255, 255, 255), lh, ("text", (255, 196, 60)))
            y += lh
        y += 40
    d = ImageDraw.Draw(img)
    d.text((80, 175), f"{nr}/{tot}", font=tt(34, 700), fill=(255, 255, 255, 200))
    logo(d, img, W - 80 - logo_width(30), 175, 30, (255, 255, 255), FL_CREAM)
    return img


# ================= B: TIDNINGSOMSLAGET =================
def B1(bg, issue, head, cover_line):
    img = ImageEnhance.Contrast(ImageEnhance.Brightness(bg).enhance(0.85)).enhance(1.1).convert("RGBA")
    img = grad(img, 0, 520, 200, 0)
    img = grad(img, 900, 1560, 0, 225)
    d = ImageDraw.Draw(img)
    mf = fr(146, 600)
    txt = "UR ELDEN"
    tr = 14
    tw = sum(mf.getlength(c) + tr for c in txt) - tr
    x = (W - tw) / 2
    for c in txt:
        d.text((x, 205), c, font=mf, fill=CREAM); x += mf.getlength(c) + tr
    d.line([(80, 400), (W - 80, 400)], fill=CREAM, width=2)
    sf = tt(30, 700)
    d.text((80, 414), issue, font=sf, fill=CREAM)
    s2 = "DECEMBER 2026"
    d.text((W - 80 - sf.getlength(s2), 414), s2, font=sf, fill=CREAM)
    lines = [l for l in head.split("\n")]
    sz = 168
    while max(fr(sz, 600, ital=True).getlength(l) for l in lines) > 920: sz -= 6
    hf = fr(sz, 600, ital=True)
    y = 1020
    for l in lines:
        d.text((76, y), l, font=hf, fill=CREAM); y += sz
    cf = tt(46, 600)
    y += 26
    for l in wrap(cover_line, cf, 880):
        d.text((80, y), " ".join(w for w, _ in l), font=cf, fill=(255, 255, 255)); y += 60
    return img


def B2(bg, issue, big, text, nr, tot):
    paper = Image.new("RGB", (W, H), (240, 232, 214))
    paper = grain(paper, 40)
    img = paper.convert("RGBA")
    # bildremsa nederst
    strip = ImageOps.fit(bg, (W, 520), Image.LANCZOS, centering=(0.5, 0.6))
    img.paste(strip, (0, H - 520))
    d = ImageDraw.Draw(img)
    sf = tt(30, 700)
    d.text((80, 170), issue, font=sf, fill=INK)
    d.text((W - 80 - sf.getlength(f"{nr}/{tot}"), 170), f"{nr}/{tot}", font=sf, fill=INK)
    d.line([(80, 216), (W - 80, 216)], fill=INK, width=2)
    bf = fr(300, 700)
    d.text((70, 250), big, font=bf, fill=RED)
    f = fr(62, 450)
    y = 640
    for p in text.split("\n"):
        y = draw_lines(img, wrap(p, f, 900), f, 80, y, INK, 80, ("marker", (255, 214, 92))) + 34
    return img


# ================= C: ARKIVET =================
def paper_bg(seed=3):
    p = Image.new("RGB", (W, H), (233, 222, 196))
    p = grain(p, 60, seed)
    # vinjett
    v = Image.new("L", (W, H), 0); dv = ImageDraw.Draw(v)
    dv.ellipse([-300, -200, W + 300, H + 200], fill=255)
    v = v.filter(ImageFilter.GaussianBlur(260))
    dark = Image.new("RGB", (W, H), (150, 120, 80))
    p = Image.composite(p, Image.blend(p, dark, 0.55), v)
    d = ImageDraw.Draw(p)
    d.line([(0, H * 0.52), (W, H * 0.52 + 6)], fill=(210, 196, 166), width=3)  # vikning
    return p.convert("RGBA")


def stamp(img, text, cx, cy, ang=-12, size=70, col=RED):
    f = tt(size, 900, 90)
    tw = f.getlength(text)
    s = Image.new("RGBA", (int(tw + 80) * 4, int(size * 1.9) * 4), (0, 0, 0, 0))
    ds = ImageDraw.Draw(s)
    ff = tt(size * 4, 900, 90)
    ds.rounded_rectangle([12, 12, s.width - 12, s.height - 12], radius=40, outline=col + (255,), width=26)
    ds.text((40 * 4 / 2 + 20, size * 0.32 * 4), text, font=ff, fill=col + (255,))
    s = s.resize((s.width // 4, s.height // 4), Image.LANCZOS)
    # slitage
    random.seed(7)
    a = s.split()[3]
    n = Image.effect_noise(s.size, 90).point(lambda v: 255 if v > 70 else 0)
    a = Image.composite(a, Image.new("L", s.size, 0), n)
    s.putalpha(a.point(lambda v: int(v * 0.85)))
    s = s.rotate(ang, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(s, (int(cx - s.width / 2), int(cy - s.height / 2)))


def polaroid(img, bg, x, y, w, ang):
    ph = ImageOps.fit(bg, (w, int(w * 0.8)), Image.LANCZOS)
    ph = ImageEnhance.Color(ph).enhance(0.55)
    fr_ = Image.new("RGBA", (w + 40, int(w * 0.8) + 110), (250, 247, 240, 255))
    fr_.paste(ph, (20, 20))
    sh = Image.new("RGBA", (fr_.width + 60, fr_.height + 60), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle([30, 36, fr_.width + 30, fr_.height + 36], fill=(0, 0, 0, 90))
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    sh.alpha_composite(fr_, (30, 30))
    tape = Image.new("RGBA", (170, 48), (236, 226, 190, 200))
    sh.alpha_composite(tape, (sh.width // 2 - 85, 12))
    sh = sh.rotate(ang, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(sh, (x, y))


def C1(bg, header, head, typed, redacted):
    img = paper_bg()
    polaroid(img, bg, 560, 210, 400, -6)
    d = ImageDraw.Draw(img)
    mf = vfont(MONO, 42)
    y = 260
    for l in header.split("\n"):
        d.text((80, y), l, font=mf, fill=(70, 58, 44)); y += 46
    hf = tt(112, 900, 92)
    y = 800
    y = draw_lines(img, wrap(head, hf, 920), hf, 80, y, INK, 116)
    tf = vfont(MONO, 50)
    y += 50
    d = ImageDraw.Draw(img)
    d.text((80, y), typed, font=tf, fill=(40, 32, 24))
    y += 70
    d.text((80, y), "reserverat för", font=tf, fill=(40, 32, 24))
    x0 = 80 + tf.getlength("reserverat för ")
    d.rectangle([x0, y + 4, x0 + tf.getlength(redacted) + 10, y + 58], fill=(18, 16, 14))
    stamp(img, "STÄNGT 1967", 640, 1430, ang=-9, size=84)
    logo(ImageDraw.Draw(img), img, 80, 1560, 30, (70, 58, 44), FL_DARK)
    return img


def C2(bg, header, typed, revealed, more):
    img = paper_bg(5)
    d = ImageDraw.Draw(img)
    mf = vfont(MONO, 40)
    d.text((80, 260), header, font=mf, fill=(70, 58, 44))
    polaroid(img, bg, 520, 1180, 420, 5)
    stamp(img, "ÖPPNAT", 300, 1450, ang=-7, size=72)
    tf = vfont(MONO, 54)
    y = 420
    d.text((80, y), typed, font=tf, fill=(40, 32, 24)); y += 76
    d.text((80, y), "reserverat för", font=tf, fill=(40, 32, 24)); y += 76
    rw = tf.getlength(revealed)
    aa_rrect(img, (72, y + 18, 88 + rw, y + 62), 6, fill=(255, 214, 92, 255))
    ImageDraw.Draw(img).text((80, y), revealed, font=tf, fill=(40, 32, 24)); y += 150
    bf = tt(56, 600)
    for p in more.split("\n"):
        y = draw_lines(img, wrap(p, bf, 900), bf, 80, y, INK, 76) + 30
    return img


# ================= D: SVART SIFFRA =================
def D1(kicker, big, line, under):
    img = Image.new("RGB", (W, H), (13, 11, 9))
    img = grain(img, 30).convert("RGBA")
    d = ImageDraw.Draw(img)
    kf = tt(36, 800)
    d.text((80, 520), kicker, font=kf, fill=EMBER)
    bf = tt(380, 900, 85)
    d.text((62, 540), big, font=bf, fill=CREAM)
    lf = tt(66, 800)
    y = 1010
    y = draw_lines(img, wrap(line, lf, 900), lf, 80, y, (255, 255, 255), 80, ("text", EMBER))
    uf = tt(46, 500)
    y += 26
    for l in wrap(under, uf, 900):
        ImageDraw.Draw(img).text((80, y), " ".join(w for w, _ in l), font=uf, fill=(170, 160, 148)); y += 60
    logo(ImageDraw.Draw(img), img, 80, 175, 30, CREAM, FL_CREAM)
    return img


def D2(bg, text, nr, tot):
    img = Image.new("RGB", (W, H), (13, 11, 9)).convert("RGBA")
    ph = ImageOps.fit(bg, (W, 760), Image.LANCZOS).convert("RGBA")
    img.alpha_composite(ph, (0, 0))
    img = grad(img, 380, 760, 0, 255, (13, 11, 9))
    d = ImageDraw.Draw(img)
    f = tt(62, 700)
    y = 820
    for p in text.split("\n"):
        y = draw_lines(img, wrap(p, f, 900), f, 80, y, (255, 255, 255), 84, ("text", EMBER)) + 40
    d = ImageDraw.Draw(img)
    d.text((80, 175), f"{nr}/{tot}", font=tt(34, 700), fill=CREAM)
    return img


# ================= E: FRÅGAN =================
def bubble(img, text, y, right, col, tcol, f, maxw=760):
    lines = wrap(text, f, maxw)
    lh = int(f.size * 1.3)
    tw = max(f.getlength(" ".join(w for w, _ in l)) for l in lines)
    bw, bh = tw + 64, lh * len(lines) + 40
    x = W - 70 - bw if right else 70
    aa_rrect(img, (x, y, x + bw, y + bh), 42, fill=col + (255,))
    draw_lines(img, lines, f, x + 32, y + 18, tcol, lh, ("text", (255, 230, 150) if right else RED))
    return y + bh + 22


def E1(bg, asker, q, answers):
    img = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(28))).enhance(0.45).convert("RGBA")
    d = ImageDraw.Draw(img)
    # rubrikrad
    hf = tt(40, 800)
    aa_rrect(img, (W / 2 - 46, 200, W / 2 + 46, 292), 46, fill=CREAM + (255,))
    fl = FL_DARK.crop(FL_DARK.getbbox()); fl = fl.resize((int(46 * fl.width / fl.height), 46))
    img.alpha_composite(fl, (int(W / 2 - fl.width / 2), 222))
    d = ImageDraw.Draw(img)
    t = "Fråga Ur Elden"
    d.text(((W - hf.getlength(t)) / 2, 310), t, font=hf, fill=(255, 255, 255))
    sf = tt(30, 500)
    d.text(((W - sf.getlength(asker)) / 2, 362), asker, font=sf, fill=(200, 200, 200))
    f = tt(62, 650)
    y = 600
    y = bubble(img, q, y, False, (58, 58, 60), (255, 255, 255), f)
    y += 30
    for a in answers:
        y = bubble(img, a, y, True, EMBER, (255, 255, 255), f)
    # skriver...
    aa_rrect(img, (W - 70 - 170, y, W - 70, y + 92), 42, fill=EMBER + (255,))
    for i in range(3):
        cx = W - 70 - 130 + i * 45
        aa_rrect(img, (cx - 12, y + 34, cx + 12, y + 58), 12, fill=(255, 255, 255, 255 - i * 60))
    return img


# ---------------- Rendera Lund-posten i alla riktningar ----------------
bg = cover(BGF)
T = 6
save(A1(bg, "HISTORIA #10", "Sverige hade ett eget *rum för LSD*", "Ingen pratar om varför det stängdes"), "A1.jpg")
save(A2(bg, "I början av sextiotalet började psykiatrin i Lund behandla patienter med *LSD*\nFrämst mot tvångssyndrom, tankar som inte går att stänga av", 2, T), "A2.jpg")
save(B1(bg, "HISTORIA · NR 10", "Rummet\ni Lund", "Sverige behandlade patienter med LSD. Sen blev det tyst."), "B1.jpg")
save(B2(bg, "HISTORIA · NR 10", "1962", "Psykiatern Lennart Kaij reser till England i några veckor\nTill Powick, världens första avdelning *byggd för LSD*", 2, T), "B2.jpg")
save(C1(bg, "UR ELDENS ARKIV\nPLATS: LUND\nÅR: 1965", "Det här rummet finns inte längre", "Ett rum på avdelningen var", "behandling med LSD"), "C1.jpg")
save(C2(bg, "UR ELDENS ARKIV · LUND · 1965", "Ett rum på avdelningen var", "behandling med LSD.", "Främst mot tvångssyndrom, tankar som inte går att stänga av\nMetoden hade psykiatern hämtat i England 1962"), "C2.jpg")
save(D1("HISTORIA #10", "1967", "Året ett svenskt sjukhus *slutade ge patienter LSD*", "Ingen tog reda på om det hade fungerat"), "D1.jpg")
save(D2(bg, "I början av sextiotalet började psykiatrin i Lund behandla patienter med *LSD*\nFrämst mot tvångssyndrom, tankar som inte går att stänga av", 2, T), "D2.jpg")
save(E1(bg, "Vanlig fråga i kommentarerna", "Har Sverige nånsin använt psykedelika i vården?", ["Ja. På riktigt. I Lund", "Det fanns till och med ett eget rum för det"]), "E1.jpg")
print("klart")


# ---------------- Profilrutnät: nuvarande mot nytt system ----------------
if len(sys.argv) > 3:
    REPO = sys.argv[3]
    b = lambda n: cover(os.path.join(BG, n))
    nya = [
        D1("NYHET #9", "2,5 %", "av unga britter tog *magiska svampar* senaste året", "Ett år tidigare var det 0,9. Vad hände?"),
        A1(b("ahmet-yuksek-spIYLKp1SOQ-unsplash.jpg"), "HJÄRNAN #5", "Nästan alla ser *samma fyra* mönster", "En forskare sorterade dem redan 1928"),
        B1(b("dave-hoefler-M50vhfv8eqg-unsplash.jpg"), "MYT · NR 7", "Hjärtat &\npsykedelika", "Karolinska gick igenom 375 000 svar. Det blev inte som någon trodde."),
        C1(bg, "UR ELDENS ARKIV\nPLATS: LUND\nÅR: 1965", "Det här rummet finns inte längre", "Ett rum på avdelningen var", "behandling med LSD"),
        E1(b("september-5th-3WK6REM4z-E-unsplash.jpg"), "Vanlig fråga i kommentarerna", "Hur mår man dagen efter en resa?", ["Forskare har gått igenom 48 studier om just det", "De hittade två sidor"]),
        A1(b("ethan-zheng-0tRGeqvBxZo-unsplash.jpg"), "SVERIGE #4", "Olagligt i Sverige. Ändå testat på *svenskar*", "Fyra svenska städer var med"),
    ]
    for i, im in enumerate(nya):
        save(im, f"nytt_{i+1}.jpg")
    nu = [Image.open(os.path.join(REPO, p, "01.jpg")) for p in [
        "2026-12-16/p1_britterna", "2026-12-16/p2_spiralerna", "2026-12-16/p3_hjartat",
        "2026-12-16/p4_lund", "2026-12-16/p5_dagenefter", "2026-12-15/p1_svenskarna"]]

    def grid(ims, title, path):
        tw = 340; th = int(tw * 4 / 3)
        g = Image.new("RGB", (tw * 3 + 8, th * 2 + 4 + 90), (18, 18, 18))
        ImageDraw.Draw(g).text((24, 24), title, font=tt(40, 800), fill=(255, 255, 255))
        # TikTok visar senaste först: vänd ordningen
        for i, im in enumerate(reversed(ims)):
            im = im.convert("RGB").crop((0, 240, 1080, 1680)).resize((tw, th), Image.LANCZOS)
            g.paste(im, ((i % 3) * (tw + 4), 90 + (i // 3) * (th + 4)))
        g.save(path, quality=92)

    grid(nu, "Profilen idag", os.path.join(OUT, "rutnat_idag.jpg"))
    grid(nya, "Profilen med nytt system", os.path.join(OUT, "rutnat_nytt.jpg"))
