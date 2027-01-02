"""Visuellt system V4 (beslut med Toni 2026-12-16): formen följer serien.
Stilar: "bild" (A, standard), "omslag" (B), "arkiv" (C), "siffra" (D), "fraga" (E).
render_post(bg, p) -> lista med PIL-bilder (1080x1920). Se PIPELINE.md, avsnittet VISUELLT SYSTEM V4.
"""
import os, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps
from designs5 import vfont, TT, FR
from notes_render import aa_rrect, logo, logo_width, FL_DARK, FL_CREAM, CREAM

W, H = 1080, 1920
RED = (214, 48, 39)
EMBER = (232, 112, 44)
GOLD = (255, 196, 60)
INK = (24, 20, 16)
SEPIA = (70, 58, 44)
LM = "/usr/share/texmf/fonts/opentype/public/lm/"
MONO = LM + "lmmono10-regular.otf"
STILAR = ("bild", "omslag", "arkiv", "siffra", "fraga")
# SÄKER YTA (Toni 2026-12-16, skärmdumpar): TikTok beskär cirka 170 px upptill och nedtill, sökfältet täcker
# till y 265, bildräknaren "1/6" ligger uppe till höger (x>940, y 300-355) och ikonerna till höger (x>950, y>1230).
# Allt viktigt ska ligga inom x 80-920 och y 290-1470. Egna sidnummer visas inte, TikTok visar redan 1/6.
TOP, BOTTOM, RIGHT = 290, 1470, 920
# HUVUDRADEN (Toni 2026-12-27): logga, arkivrad och serierad ska ligga i linje med TikToks räknare "1/6" och aldrig
# nudda sökfältet. TikTok visar bilden i två lägen. Utan låtrad under bildtexten: sökfältet slutar vid y 286 och räknaren
# har mitten vid 347. Med låtrad (♫) flyttas bilden upp 38 px: sökfältet slutar vid 325 och räknaren har mitten vid 385.
# Toni 2027-01-02: loggan hamnade snett mot räknaren för femte gången. Räknaren FLYTTAR SIG 38 px i förhållande till bilden
# beroende på om låtraden syns, så ingen fast höjd kan vara i linje i båda lägena. Loggan och arkivraden ligger därför
# ALDRIG i räknarens rad längre, de sitter ihop med texten (LOGO_LUFT ovanför första textraden). Flytta inte tillbaka dem.
# HUVUD används bara av de vilande stilarna.
LOGO_LUFT = 62
HUVUD = 385
LOGO_Y = HUVUD - 16


def tt(size, w=700, wdth=100):
    return vfont(TT, size, wght=w, wdth=wdth, opsz=min(size, 72))


def an(size, w=700):
    """Rubriker och text i bild och arkiv: Archivo Narrow, valt av Toni 2027-01-02 ("den andas"). Loggan har ett eget typsnitt (Rozha One)."""
    return ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", f"ArchivoNarrow-{w}.ttf"), int(size))


def fr(size, w=500, ital=False):
    return vfont(FR, size, wght=w, opsz=144 if size > 60 else size, SOFT=0, WONK=1 if ital else 0)


def mono(size):
    try:
        return vfont(MONO, size)
    except Exception:
        return vfont("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", size)


def toks(text):
    """*ord* markerar. Skiljetecken efter avslutande * (*ord*?) hanteras också."""
    import re
    out, on = [], False
    for w in text.split():
        m = re.match(r"^(\*?)(.*?)(\*?)([.,!?:;]*)$", w)
        s, core, e, punct = m.group(1) == "*", m.group(2), m.group(3) == "*", m.group(4)
        if core.endswith("*"): core = core[:-1]; e = True
        out.append((core.replace("*", "") + punct, on or s))
        if s and not e: on = True
        if e and not s: on = False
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


def plain(line):
    return " ".join(w for w, _ in line)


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
    n = Image.effect_noise((W // 2, H // 2), amt).resize((W, H)).convert("L")
    return Image.blend(img.convert("RGB"), Image.merge("RGB", (n, n, n)), 0.06)


def _hand(img, x0, y0, x1, y1, fill, amp, seed):
    """Ruta eller markering som ser dragen ut för hand: ojämna kanter och lite lutning, aldrig en perfekt rundad ruta
    (Toni 2027-01-02: bort från standardinställningarna som avslöjar AI)."""
    r = random.Random(seed); S = 3; n = max(4, int((x1 - x0) / 70)); lut = r.uniform(-1, 1) * amp * 0.8
    topp = [(x0 + (x1 - x0) * i / n, y0 + r.uniform(-amp, amp) + lut * (i / n - 0.5) * 2) for i in range(n + 1)]
    bott = [(x0 + (x1 - x0) * i / n, y1 + r.uniform(-amp, amp) + lut * (i / n - 0.5) * 2) for i in range(n, -1, -1)]
    topp[0] = (topp[0][0] + r.uniform(-amp, amp) * 1.4, topp[0][1]); bott[0] = (bott[0][0] + r.uniform(-amp, amp) * 1.4, bott[0][1])
    bx = (int(x0 - 3 * amp), int(y0 - 3 * amp)); w, h = int(x1 - x0 + 6 * amp) + 2, int(y1 - y0 + 6 * amp) + 2
    m = Image.new("L", (w * S, h * S), 0)
    ImageDraw.Draw(m).polygon([((px - bx[0]) * S, (py - bx[1]) * S) for px, py in topp + bott], fill=fill[3])
    lag = Image.new("RGBA", (w, h), fill[:3] + (0,)); lag.putalpha(m.resize((w, h), Image.LANCZOS))
    full = Image.new("RGBA", img.size, (0, 0, 0, 0)); full.paste(lag, bx); img.alpha_composite(full)


def draw_lines(img, lines, font, x, y, color, lh, hl=None):
    """hl: ('box', bg, fg) | ('marker', färg) | ('text', färg)."""
    d = ImageDraw.Draw(img)
    asc, desc = font.getmetrics()
    sp = font.getlength(" ")
    text = []      # alla rutor ritas först och all text sist, annars täcker en ruta j, g och y på raden ovanför (2027-01-02)
    for line in lines:
        cx = x; i = 0
        while i < len(line):
            w, h = line[i]
            if h and hl and hl[0] in ("box", "marker"):
                j = i; seg = []
                while j < len(line) and line[j][1]:
                    seg.append(line[j][0]); j += 1
                s = " ".join(seg); sw = font.getlength(s)
                if hl[0] == "box":
                    pad = font.size * 0.16
                    if i: cx += font.size * 0.07          # luft mellan rutan och orden bredvid
                    _hand(img, cx - pad, y + font.size * 0.1, cx + sw + pad, y + asc + desc * 0.5, hl[1] + (255,), font.size * 0.028, s)
                    col = hl[2]
                else:
                    _hand(img, cx - 5, y + asc * 0.42, cx + sw + 11, y + asc + desc * 0.3, hl[1] + (205,), font.size * 0.05, s)
                    col = color
                text.append((cx, y, s, col))
                cx += sw + sp + (font.size * 0.09 if hl[0] == "box" else 0); i = j
            else:
                col = hl[1] if (h and hl and hl[0] == "text") else color
                text.append((cx, y, w, col))
                cx += font.getlength(w) + sp; i += 1
        y += lh
    d = ImageDraw.Draw(img)
    for tx, ty, t, c in text: d.text((tx, ty), t, font=font, fill=c)
    return y


def fit_font(make, text, maxw, maxlines, start, stop=40, step=4):
    s = start
    while s > stop:
        f = make(s)
        if all(len(wrap(p, f, maxw)) <= maxlines for p in [text]):
            return f
        s -= step
    return make(stop)


def paras_fit(text, make, maxw, max_h, start, lh_k=1.42, gap_k=0.6):
    """Störst möjliga storlek där alla stycken ryms inom max_h."""
    s = start
    while s >= 40:
        f = make(s); lh = int(s * lh_k)
        blocks = [wrap(p, f, maxw) for p in text.split("\n")]
        h = sum(len(b) for b in blocks) * lh + (len(blocks) - 1) * int(s * gap_k)
        if h <= max_h:
            for i, p in enumerate(text.split("\n")):            # inget ensamt ord sist (2027-01-02)
                w_ = maxw
                while len(blocks[i]) > 1 and len(blocks[i][-1]) == 1 and w_ > maxw * 0.72:
                    w_ -= 15; ny = wrap(p, f, w_)
                    if len(ny) > len(blocks[i]): break
                    if len(ny[-1]) > 1: blocks[i] = ny; break
            return f, lh, blocks, h
        s -= 2
    return f, lh, blocks, h


def sidnr(d, nr, tot, col, x=80, y=175):
    d.text((x, y), f"{nr}/{tot}", font=tt(34, 700), fill=col)


# ================= A: RUBRIKEN PÅ BILDEN =================
# ================= LAPP OCH PIL =================
def _penna(img, pts, fill, w, seed=1, jit=2.2):
    """tuschdrag med ojämn bredd"""
    import math
    r = random.Random(seed); S = 2; m = Image.new("L", (img.width * S, img.height * S), 0); d = ImageDraw.Draw(m); n = len(pts)
    for i, (x, y) in enumerate(pts):
        ww = w * (.72 + .28 * math.sin(i * .09 + seed)) * (.6 + .4 * min(1, (n - i) / (n * .18))) + r.uniform(-.5, .5)
        x += math.sin(i * .07 + seed) * jit; y += math.cos(i * .05 + seed) * jit
        d.ellipse([(x - ww / 2) * S, (y - ww / 2) * S, (x + ww / 2) * S, (y + ww / 2) * S], fill=255)
    lag = Image.new("RGBA", img.size, fill + (255,)); lag.putalpha(m.resize(img.size, Image.LANCZOS)); img.alpha_composite(lag)


def pil(img, a, b, c, d, fill, w, s=54):
    import math
    P = [tuple((1 - t) ** 3 * a[k] + 3 * (1 - t) ** 2 * t * b[k] + 3 * (1 - t) * t * t * c[k] + t ** 3 * d[k] for k in (0, 1)) for t in [i / 260 for i in range(261)]]
    _penna(img, P, fill, w); v = math.atan2(d[1] - P[-30][1], d[0] - P[-30][0])
    for o in (2.5, -2.5): _penna(img, [(d[0] + math.cos(v + o) * s * t / 40, d[1] + math.sin(v + o) * s * t / 40) for t in range(41)], fill, w, 3, .6)


def klisterlapp(img, x, y, rader=(("DIN", 60, 40), ("TUR", 90, 165)), w=360, h=300, farg=(250, 222, 92), ang=5):
    import numpy as np
    f = ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", "PermanentMarker-400.ttf"), 118); r = np.random.RandomState(3)
    P = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0)); _hand(P, 20, 20, 20 + w, 20 + h, farg + (255,), 1.4, 3)
    a = np.asarray(P).astype(float).copy(); yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    n = np.asarray(Image.fromarray((r.rand(a.shape[0] // 40 + 2, a.shape[1] // 40 + 2) * 255).astype("uint8")).resize((a.shape[1], a.shape[0]), Image.BICUBIC), float) / 255 - .5
    a[..., :3] *= (1.03 - .10 * (yy / a.shape[0]) ** 2.2 + .05 * (xx / a.shape[1] - .5) + n * .045 - .07 * np.exp(-((yy - 26) / 26.) ** 2))[..., None]
    P = Image.fromarray(a.clip(0, 255).astype("uint8"))
    for t, lx, ly in rader:
        b = f.getbbox(t); l = Image.new("RGBA", (b[2] - b[0] + 12, b[3] - b[1] + 12), (0, 0, 0, 0)); ImageDraw.Draw(l).text((6 - b[0], 6 - b[1]), t, font=f, fill=(26, 26, 30)); P.alpha_composite(l.rotate(4, expand=True, resample=Image.BICUBIC), (lx, ly))
    P = P.rotate(ang, expand=True, resample=Image.BICUBIC); al = P.split()[3]
    for o, dx, dy, bl in ((.45, 4, 8, 7), (.35, 10, 26, 20)):
        m = Image.new("L", img.size, 0); m.paste(al.point(lambda v: int(v * o)), (int(x + dx), int(y + dy))); s = Image.new("RGBA", img.size, (0, 0, 0, 0)); s.putalpha(m.filter(ImageFilter.GaussianBlur(bl))); img.alpha_composite(s)
    img.alpha_composite(P, (int(x), int(y)))


# ================= A: RUBRIKEN PÅ BILDEN =================
def bild_hook(bg, h):
    img = ImageEnhance.Brightness(bg).enhance(0.8).convert("RGBA")
    img = grad(img, 0, 1500, 0, 210)      # börjar på 0 överst, annars syns en hård kant (2027-01-02)
    f = fit_font(lambda s: an(s), h["rubrik"], 840, 4, 150, 92)
    lines = wrap(h["rubrik"], f, 840)
    lh = int(f.size * 1.17)      # så att j och g inte nuddar den röda rutan under (Granskaren 2027-01-02)
    uf = an(52, 500)
    uw = 840
    ulines = wrap(h.get("under", ""), uf, uw) if h.get("under") else []
    while len(ulines) > 1 and len(ulines[-1]) == 1 and uw > 560:
        uw -= 30; ulines = wrap(h.get("under", ""), uf, uw)
    y = BOTTOM - 20 - lh * len(lines) - 66 * len(ulines) - 40
    d = ImageDraw.Draw(img); topp = y
    y = draw_lines(img, lines, f, 80, y, (255, 255, 255), lh, ("box", RED, (255, 255, 255)))
    d = ImageDraw.Draw(img); y += 30
    for l in ulines:
        d.text((80, y), plain(l), font=uf, fill=(255, 255, 255)); y += 66
    logo(d, img, 80, topp - LOGO_LUFT - 2, 40, (255, 255, 255), FL_CREAM)
    return img


def bild_fraga(bg, text):
    """Sista sliden när den är en fråga (Toni 2026-12-27): ska bryta mönstret så att tittaren stannar och tänker ut
    ett svar. Fotot är skarpt och mörkt, frågan är stor utan svarta rutor och nyckelorden ligger i en gul ruta."""
    img = ImageEnhance.Color(ImageEnhance.Brightness(bg).enhance(0.40)).enhance(0.55).convert("RGBA")
    f, lh, blocks, th = paras_fit(text.replace("*", ""), lambda s: an(s), 840, 640, 128, 1.17, 0.4)
    topp = max(HUVUD + 400, (HUVUD + 400 + BOTTOM - th) / 2 - 20); y = topp
    for b in blocks: y = draw_lines(img, b, f, 80, y, (255, 255, 255), lh) + int(f.size * 0.4)
    # DIN TUR på en gul klisterlapp, tuschpil ner till frågan (Toni 2027-01-02, i stället för den röda ovala fliken)
    dl = 80 + f.getlength(plain(blocks[0][0])); px = min(830, max(620, dl - 90))
    klisterlapp(img, 72, topp - 405); pil(img, (478, topp - 245), (640, topp - 268), (px + 42, topp - 170), (px, topp - 22), (255, 255, 255), 15, 54)
    return img


def bild_slide(bg, text, nr, tot):
    if nr == tot and text.strip().endswith("?"): return bild_fraga(bg, text)
    img = ImageEnhance.Brightness(bg).enhance(0.62).filter(ImageFilter.GaussianBlur(3)).convert("RGBA")
    f, lh, blocks, th = paras_fit(text, lambda s: an(s, 600), 840, 1000, 70, 1.46, 0.6)
    y = int((TOP + 80 + BOTTOM - th) / 2); topp = y
    for b in blocks:
        for line in b:
            lw = f.getlength(plain(line))
            aa_rrect(img, (62, y - 4, 98 + lw, y - 4 + lh), 14, fill=(0, 0, 0, 190))
            draw_lines(img, [line], f, 80, y - 5, (255, 255, 255), lh)
            y += lh
        y += int(f.size * 0.66)
    d = ImageDraw.Draw(img)
    logo(d, img, 80, topp - LOGO_LUFT - 10, 36, (255, 255, 255), FL_CREAM)
    return img


# ================= B: TIDNINGSOMSLAGET =================
MANADER = ["JANUARI", "FEBRUARI", "MARS", "APRIL", "MAJ", "JUNI", "JULI", "AUGUSTI", "SEPTEMBER", "OKTOBER", "NOVEMBER", "DECEMBER"]


def omslag_hook(bg, h, datum):
    img = ImageEnhance.Contrast(ImageEnhance.Brightness(bg).enhance(0.85)).enhance(1.1).convert("RGBA")
    img = grad(img, 0, 720, 210, 0)
    img = grad(img, 900, 1560, 0, 225)
    d = ImageDraw.Draw(img)
    mf = fr(146, 600); tr = 14; txt = "UR ELDEN"
    tw = sum(mf.getlength(c) + tr for c in txt) - tr
    x = (W - tw) / 2
    for c in txt:
        d.text((x, 360), c, font=mf, fill=CREAM); x += mf.getlength(c) + tr
    d.line([(80, 555), (W - 80, 555)], fill=CREAM, width=2)
    sf = tt(30, 700)
    serie = h["stampel"].split("#")[0]
    d.text((80, 569), serie.strip(), font=sf, fill=CREAM)
    y_, m_, _ = datum.split("-")
    s2 = f"{MANADER[int(m_) - 1]} {y_}"
    d.text((W - 80 - sf.getlength(s2), 569), s2, font=sf, fill=CREAM)
    lines = h["rubrik"].replace("*", "").split("\n")
    sz = 168
    while max(fr(sz, 600, True).getlength(l) for l in lines) > RIGHT - 90: sz -= 6
    hf = fr(sz, 600, True)
    cf = tt(46, 600)
    cw = RIGHT - 80
    clines = wrap(h.get("under", ""), cf, cw)
    while len(clines) > 1 and len(clines[-1]) == 1 and cw > 560:   # inget ensamt ord sist
        cw -= 30; clines = wrap(h.get("under", ""), cf, cw)
    # Luft under rubriken (Toni 2026-12-16): serifens nedstaplar (p, y, j) får aldrig nudda omslagsraden.
    asc, desc = hf.getmetrics()
    lh = int(sz * 0.98)
    gap = int(desc * 0.9) + 44
    y = BOTTOM - 20 - lh * (len(lines) - 1) - asc - gap - 60 * len(clines)
    for l in lines:
        d.text((76, y), l, font=hf, fill=CREAM); y += lh
    y += asc - lh + gap
    for l in clines:
        d.text((80, y), plain(l), font=cf, fill=(255, 255, 255)); y += 60
    return img


def med_punkt(text):
    """Tidningsstilen skriver hela meningar med punkt (Toni 2026-12-27)."""
    return "\n".join(r if not r.strip() or r.strip()[-1] in ".?!:]…" else r.rstrip() + "." for r in text.split("\n"))


def omslag_slide(bg, h, text, nr, tot):
    img = grain(Image.new("RGB", (W, H), (240, 232, 214)), 40).convert("RGBA")
    strip = ImageOps.fit(bg, (W, 460), Image.LANCZOS, centering=(0.5, 0.6))
    img.paste(strip, (0, H - 460))
    d = ImageDraw.Draw(img)
    sf = tt(30, 700)
    serie = h["stampel"].split("#")[0]
    d.text((80, HUVUD - 19), serie.strip(), font=sf, fill=INK)
    d.line([(80, HUVUD + 27), (RIGHT - 20, HUVUD + 27)], fill=INK, width=2)
    y0 = HUVUD + 72; y = y0
    text = med_punkt(text)
    if text.startswith("["):                                 # [1962] ger ett stort tal överst
        big, text = text[1:].split("]", 1); text = text.strip()
        d.text((70, y0 - 30), big, font=fr(260, 700), fill=RED); y = y0 + 320
    f, lh, blocks, th = paras_fit(text, lambda s: fr(s, 450), RIGHT - 80, H - 460 - 60 - y, 76, 1.3, 0.55)
    if y == y0: y = max(y0, (y0 + H - 460 - th) / 2 - 30)
    for b in blocks:
        y = draw_lines(img, b, f, 80, y, INK, lh, ("marker", (255, 214, 92))) + int(f.size * 0.55)
    return img


# ================= C: ARKIVET =================
PAPPER = [(229, 228, 222), (221, 226, 221), (226, 222, 212), (219, 223, 228), (233, 229, 226)]


def paper_bg(seed="", nr=1):
    """Kopierat papper med egen nyans per post, vikning, fläckar och kopieringsdamm (2027-01-02).
    Den gräddgula ytan med mjuk skugga i kanterna var en av sakerna som såg ut som AI."""
    import numpy as np
    r = random.Random(str(seed)); farg = PAPPER[r.randrange(len(PAPPER))]; rs = np.random.RandomState(r.randrange(10 ** 6) + nr)
    a = np.ones((H, W, 3)) * np.array(farg, float)
    for sk, amp in ((6, 5.0), (40, 3.0), (270, 2.6)):      # ojämn ton, pappersfiber
        n = np.asarray(Image.fromarray((rs.rand(H // sk + 2, W // sk + 2) * 255).astype("uint8")).resize((W, H), Image.BICUBIC), float) / 255 - 0.5
        a += (n * 2 * amp)[..., None]
    a += rs.randn(H, W)[..., None] * 2.2
    yy, xx = np.mgrid[0:H, 0:W]
    vy, vx = r.randint(900, 1010), r.randint(480, 600)     # vikt en gång på längden och en gång på bredden
    for d0, styrka in ((yy - vy - (xx - W / 2) * 0.006, 1), (xx - vx - (yy - H / 2) * 0.004, 0.6)):
        a -= (np.exp(-(d0 / 2.2) ** 2) * 15 * styrka)[..., None]; a += (np.exp(-((d0 - 7) / 5.0) ** 2) * 7 * styrka)[..., None]
    img = Image.fromarray(a.clip(0, 255).astype("uint8")).convert("RGBA"); d = ImageDraw.Draw(img, "RGBA")
    for _ in range(95):                                    # damm och prickar från kopiatorn
        px, py, s = rs.randint(0, W), rs.randint(0, H), rs.choice([1, 1, 2, 2, 3])
        if 36 < px < 1010 and 330 < py < 1500: continue      # aldrig i texten, där ser en prick ut som ett skiljetecken
        d.ellipse([px, py, px + s, py + s], fill=(40, 40, 42, int(rs.randint(60, 170))))
    return img


def stamp(img, text, cx, cy, ang=-12, size=70, col=RED, seed=7):
    f4 = tt(size * 4, 900, 90)
    tw = f4.getlength(text)
    s = Image.new("RGBA", (int(tw + 200), int(size * 1.9) * 4), (0, 0, 0, 0))
    ds = ImageDraw.Draw(s)
    ds.rounded_rectangle([12, 12, s.width - 12, s.height - 12], radius=40, outline=col + (255,), width=26)
    ds.text((100, size * 0.32 * 4), text, font=f4, fill=col + (255,))
    s = s.resize((s.width // 4, s.height // 4), Image.LANCZOS)
    random.seed(seed)
    a = s.split()[3]
    n = Image.effect_noise(s.size, 90).point(lambda v: 255 if v > 70 else 0)
    a = Image.composite(a, Image.new("L", s.size, 0), n)
    s.putalpha(a.point(lambda v: int(v * 0.85)))
    s = s.rotate(ang, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(s, (int(cx - s.width / 2), int(cy - s.height / 2)))


def polaroid(img, bg, x, y, w, ang):
    ph = ImageEnhance.Color(ImageOps.fit(bg, (w, int(w * 0.8)), Image.LANCZOS)).enhance(0.55)
    fr_ = Image.new("RGBA", (w + 40, int(w * 0.8) + 110), (250, 247, 240, 255))
    fr_.paste(ph, (20, 20))
    sh = Image.new("RGBA", (fr_.width + 60, fr_.height + 60), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle([30, 36, fr_.width + 30, fr_.height + 36], fill=(0, 0, 0, 90))
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    sh.alpha_composite(fr_, (30, 30))
    sh.alpha_composite(Image.new("RGBA", (170, 48), (236, 226, 190, 200)), (sh.width // 2 - 85, 12))
    img.alpha_composite(sh.rotate(ang, expand=True, resample=Image.BICUBIC), (x, y))


PSYK = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "bakgrunder", "psykedeliska")


def inramad_bild(h):
    """Bilden i polaroiden. Toni 2026-12-17: när en svamp ramas in ska det vara en psykedelisk svamp.
    Därför visas bara bilder ur bakgrunder/psykedeliska/ (fältet "polaroidbild" i hook). Finns ingen,
    visas ingen ram alls, så att polaroiden aldrig visar en annan sorts svamp."""
    namn = h.get("polaroidbild")
    if namn and os.path.exists(os.path.join(PSYK, namn)):
        return ImageOps.fit(Image.open(os.path.join(PSYK, namn)).convert("RGB"), (W, H), Image.LANCZOS)
    return None


def ram(img, h, x, y, w, ang):
    """Polaroid bara med en psykedelisk svampbild. Finns ingen visas ingenting alls
    (Toni 2026-12-18: inget arkivkort, inget gem, ingen slumpad svamp)."""
    pb = inramad_bild(h)
    if pb is not None:
        polaroid(img, pb, x, y, w, ang)
        return True
    return False


def arkiv_header(d, h, size=36, y=464):
    d.text((80, y), "Ur Eldens arkiv", font=mono(size), fill=SEPIA)


def typed(img, rad, dolt, y, size, reveal):
    """Skriver rad med skrivmaskin. Första sliden (reveal=False) slutar med tre punkter och raden
    "Fortsätter på nästa bild", slide 2 (reveal=True) skriver hela meningen med slutet i gult.
    Toni 2026-12-31: den svarta balken är BORTTAGEN, den såg ut som ett fel och meningen bara dog."""
    tf = mono(size)
    d = ImageDraw.Draw(img)
    rad = rad.rstrip(" .…")
    lines, cur = [], ""
    for w in (rad if reveal else rad + "...").split():
        t = (cur + " " + w).strip()
        if tf.getlength(t) > RIGHT - 80: lines.append(cur); cur = w
        else: cur = t
    lines.append(cur)
    lh = int(size * 1.4)
    for i, l in enumerate(lines):
        d.text((80, y), l, font=tf, fill=(40, 32, 24))
        if i < len(lines) - 1: y += lh
    if not reveal:
        y += int(lh * 1.45)
        d.text((80, y), "Fortsätter på nästa bild", font=mono(int(size * 0.84)), fill=RED)
        return y + lh
    x = 80 + tf.getlength(lines[-1] + " ")
    dw = tf.getlength(dolt)
    if x + dw > RIGHT: y += lh; x = 80
    _hand(img, x - 9, y + size * 0.32, x + dw + 11, y + size * 1.16, (250, 208, 70, 205), size * 0.05, dolt)
    ImageDraw.Draw(img).text((x, y), dolt, font=tf, fill=(40, 32, 24))
    return y + lh


ARKIV_RAD = 1.16                                          # lite mer luft mellan raderna (Toni 2027-01-02, var 1.04)
ARKIV_FONT = lambda s: ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", "LibreFranklin-800.ttf"), int(s * 0.95))   # valt av Toni 2027-01-02


def arkiv_hook(bg, h):
    img = paper_bg(h["rubrik"], 1)
    ram(img, h, 540, TOP + 80, 340, -6)
    arkiv_header(ImageDraw.Draw(img), h)
    f = fit_font(ARKIV_FONT, h["rubrik"], RIGHT - 80, 3, 112, 80)
    y = draw_lines(img, wrap(h["rubrik"], f, RIGHT - 80), f, 80, 800, INK, int(f.size * ARKIV_RAD))
    y = typed(img, h["rad"], h["dolt"], y + 50, 50, False)
    # Stämpeln ligger alltid uppe till vänster bredvid polaroiden, så den aldrig krockar med rubrik
    # eller överstrykning hur många rader de än blir (rättat 2026-12-17)
    sz = 80
    while tt(sz, 900, 90).getlength(h["stampeltext"]) > 400 and sz > 44: sz -= 4
    stamp(img, h["stampeltext"], 290, TOP + 388, ang=random.Random(h["rubrik"]).choice([-11, -7, -5, 4]), size=sz)
    return img


def arkiv_slide(bg, h, text, nr, tot, reveal=False):
    img = paper_bg(h["rubrik"], nr)
    d = ImageDraw.Draw(img)
    y = 550; rad = lambda yy: ImageDraw.Draw(img).text((80, yy), "Ur Eldens arkiv", font=mono(36), fill=SEPIA)
    if reveal:
        rad(y - 86)
        y = typed(img, h["rad"], h["dolt"], y, 54, True) + 90
    f, lh, blocks, th = paras_fit(text, lambda s: an(s, 600), RIGHT - 80, BOTTOM - y - (60 if reveal else 0), 74 if reveal else 80, 1.32, 0.55)
    if not reveal: y = max(550, (TOP + 140 + BOTTOM - th) / 2 - 40); rad(y - 86)
    for b in blocks:
        y = draw_lines(img, b, f, 80, y, INK, lh, ("marker", (255, 214, 92))) + int(f.size * 0.55)
    if reveal:                                            # stämpeln "ÖPPNAT" togs bort 2027-01-02: inget är förseglat längre, så den betydde ingenting
        ram(img, h, 540, min(max(y + 20, 1000), BOTTOM - 420), 300, 5)
    return img


# ================= D: SVART SIFFRA =================
def svart():
    return grain(Image.new("RGB", (W, H), (13, 11, 9)), 30).convert("RGBA")


def siffra_hook(bg, h):
    img = svart(); d = ImageDraw.Draw(img)
    d.text((80, 500), h["stampel"].split("#")[0].strip(), font=tt(36, 800), fill=EMBER)
    sz = 380
    while tt(sz, 900, 85).getlength(h["siffra"]) > RIGHT - 70: sz -= 10
    d.text((62, 520 + (380 - sz) * 0.6), h["siffra"], font=tt(sz, 900, 85), fill=CREAM)
    lf = tt(66, 800)
    y = draw_lines(img, wrap(h["rubrik"], lf, RIGHT - 80), lf, 80, 990, (255, 255, 255), 80, ("text", EMBER))
    d = ImageDraw.Draw(img); y += 26
    uf = tt(46, 500)
    for l in wrap(h.get("under", ""), uf, RIGHT - 80):
        d.text((80, y), plain(l), font=uf, fill=(170, 160, 148)); y += 60
    logo(d, img, 80, LOGO_Y, 34, CREAM, FL_CREAM)
    return img


def siffra_slide(bg, text, nr, tot):
    if nr == tot and text.strip().endswith("?"): return bild_fraga(bg, text)
    img = svart()
    img.alpha_composite(ImageOps.fit(bg, (W, 700), Image.LANCZOS).convert("RGBA"), (0, 0))
    skugga = Image.new("L", (W, H), 0); ImageDraw.Draw(skugga).rounded_rectangle((-60, LOGO_Y - 40, 340, LOGO_Y + 70), 50, fill=190)   # loggan ska synas även över en ljus svamp
    img.paste((8, 7, 6, 255), (0, 0), skugga.filter(ImageFilter.GaussianBlur(38)))
    img = grad(img, 340, 700, 0, 255, (13, 11, 9))
    f, lh, blocks, th = paras_fit(text, lambda s: tt(s, 700), RIGHT - 80, BOTTOM - 760, 62, 1.36, 0.65)
    y = 760
    for b in blocks:
        y = draw_lines(img, b, f, 80, y, (255, 255, 255), lh, ("text", EMBER)) + int(f.size * 0.65)
    d = ImageDraw.Draw(img)
    logo(d, img, 80, LOGO_Y, 30, CREAM, FL_CREAM)
    return img


# ================= E: FRÅGAN =================
def bubble(img, text, y, right, f, maxw=700):
    lines = wrap(text, f, maxw)
    lh = int(f.size * 1.3)
    tw = max(f.getlength(plain(l)) for l in lines)
    bw, bh = tw + 64, lh * len(lines) + 40
    x = RIGHT - bw if right else 80
    aa_rrect(img, (x, y, x + bw, y + bh), 42, fill=(EMBER if right else (58, 58, 60)) + (255,))
    draw_lines(img, lines, f, x + 32, y + 18, (255, 255, 255), lh, ("text", (60, 22, 6) if right else GOLD))
    return y + bh + 22


def chat_bg(bg, skarp=False):
    # Första sliden (skarp): fotot ska synas och stoppa tummen, bara lätt mörkat (Toni 2026-12-17)
    if skarp:
        img = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(2))).enhance(0.62).convert("RGBA")
        return grad(img, 0, 700, 140, 0)
    return ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(28))).enhance(0.45).convert("RGBA")


def chat_head(img, sub):
    cx = W // 2   # mitten av bilden (rättat 2026-12-17, låg 40 px till vänster)
    aa_rrect(img, (cx - 46, TOP + 48, cx + 46, TOP + 140), 46, fill=CREAM + (255,))
    fl = FL_DARK.crop(FL_DARK.getbbox()); fl = fl.resize((int(46 * fl.width / fl.height), 46))
    img.alpha_composite(fl, (int(cx - fl.width / 2), TOP + 70))
    d = ImageDraw.Draw(img)
    hf, sf = tt(40, 800), tt(30, 500)
    d.text((cx - hf.getlength("Fråga Ur Elden") / 2, TOP + 156), "Fråga Ur Elden", font=hf, fill=(255, 255, 255))
    d.text((cx - sf.getlength(sub) / 2, TOP + 206), sub, font=sf, fill=(200, 200, 200))


def dots(img, y):
    aa_rrect(img, (RIGHT - 170, y, RIGHT, y + 92), 42, fill=EMBER + (255,))
    for i in range(3):
        cx = RIGHT - 130 + i * 45
        aa_rrect(img, (cx - 12, y + 34, cx + 12, y + 58), 12, fill=(255, 255, 255, 255 - i * 60))


def fraga_hook(bg, h):
    img = chat_bg(bg, skarp=True)
    chat_head(img, h.get("etikett", "Du frågar, vi svarar"))
    f = tt(62, 650)
    y = bubble(img, h["fraga"], TOP + 316, False, f) + 30
    for a in h["svar"]:
        y = bubble(img, a, y, True, f)
    dots(img, y)
    return img


def fraga_slide(bg, h, text, nr, tot, sista):
    img = chat_bg(bg)
    chat_head(img, h.get("etikett", "Du frågar, vi svarar"))
    paras = text.split("\n")
    f = tt(62, 650)
    while True:
        tot_h = sum(len(wrap(p, f, 700)) * int(f.size * 1.3) + 62 for p in paras)
        if tot_h < BOTTOM - TOP - 420 or f.size <= 46: break
        f = tt(f.size - 2, 650)
    y = TOP + 316
    # Logiken i chatten (Toni 2026-12-17): grått = den som frågar, orange = Ur Elden. Prickarna betyder att
    # Ur Elden skriver mer, så sista sliden är Ur Eldens egen fråga i orange, och sedan tittarens tur:
    # ett tomt svarsfält med markör som pekar mot kommentarerna.
    for p in paras:
        y = bubble(img, p, y, True, f)
    if not sista:
        dots(img, y)
    else:
        # Svarsfältet ligger längst ner, precis ovanför TikToks prickar (Toni 2026-12-27): lika mycket luft mellan
        # fältet och prickarna som mellan prickarna och kontonamnet. Prickarna ligger vid y 1636 utan låtrad, 1599 med.
        fx0, fx1 = 80, RIGHT
        fy = 1562 - 116
        d = ImageDraw.Draw(img)
        d.text((fx0 + 10, fy - 62), "Din tur", font=tt(38, 700), fill=(225, 225, 225))
        aa_rrect(img, (fx0, fy, fx1, fy + 116), 58, fill=(255, 255, 255, 238))
        d = ImageDraw.Draw(img)
        d.text((fx0 + 46, fy + 34), "Skriv ditt svar i kommentarerna", font=tt(42, 500), fill=(120, 120, 124))
        aa_rrect(img, (fx0 + 30, fy + 30, fx0 + 36, fy + 86), 3, fill=EMBER + (255,))
        # skicka-knapp
        bx = fx1 - 18 - 80
        aa_rrect(img, (bx, fy + 18, bx + 80, fy + 98), 40, fill=EMBER + (255,))
        d = ImageDraw.Draw(img)
        cx, cy = bx + 40, fy + 58
        d.line([(cx, cy + 20), (cx, cy - 20)], fill=(255, 255, 255), width=8)
        d.line([(cx - 17, cy - 3), (cx, cy - 20), (cx + 17, cy - 3)], fill=(255, 255, 255), width=8, joint="curve")
    return img


# ================= Dispatch =================
ROD = (214, 48, 39)


def _rod_rader(text, f, maxw):
    """Bryter så att raderna blir ungefär lika långa, aldrig ett ensamt ord sist."""
    def wrap(mw):
        ut, cur = [], ""
        for w in text.split():
            t = (cur + " " + w).strip()
            if cur and f.getlength(t) > mw: ut.append(cur); cur = w
            else: cur = t
        return ut + [cur]
    n = len(wrap(maxw)); mw = maxw
    while mw > maxw * 0.6 and len(wrap(mw - 10)) == n: mw -= 10
    return wrap(mw)


def rod_block(img, rader, cy, f, size, bg, alpha=255, cx=500):
    """TikToks egen textruta: raderna ligger i mitten och rutorna sitter ihop."""
    lh, px, r, S = int(size * 1.36), int(size * .42), int(size * .24), 2
    lag = Image.new("L", (W * S, H * S), 0); d = ImageDraw.Draw(lag)
    y0 = cy - lh * len(rader) / 2
    bx = [(cx - f.getlength(t) / 2 - px, y0 + i * lh, cx + f.getlength(t) / 2 + px, y0 + (i + 1) * lh) for i, t in enumerate(rader)]
    for i, b in enumerate(bx):
        d.rounded_rectangle([v * S for v in b], r * S, fill=255)
        if i:
            a = bx[i - 1]; d.rectangle([max(a[0], b[0]) * S, (b[1] - r) * S, min(a[2], b[2]) * S, (b[1] + r) * S], fill=255)
    lag = lag.resize((W, H), Image.LANCZOS).point(lambda v: int(v * alpha / 255))
    img.paste(Image.new("RGB", (W, H), bg), (0, 0), lag)
    d = ImageDraw.Draw(img)
    for b, t in zip(bx, rader): d.text((cx, (b[1] + b[3]) / 2), t, font=f, fill=(255, 255, 255), anchor="mm")
    return lh * len(rader)


def enkel_post(bg, p):
    """Stil "enkel" (designtestet 2027-01-01): fotot och TikToks egna textrutor, som om någon gjort det i appen.
    Första sliden: rubriken i röda rutor, undertexten i svarta. Ingen logga, stämpel eller markering."""
    bg = bg.convert("RGB"); ut = []; ren = lambda t: t.replace("*", "").replace("\n", " ").strip()

    def rita(block):   # block: [(text, storlek, färg, alpha)]
        im = bg.copy(); rs = []
        for t, size, farg, al in block:
            f = tt(size, 700); rs.append((_rod_rader(t, f, 780), f, size, farg, al))
        h = sum(len(r) * int(s * 1.36) for r, _, s, _, _ in rs) + 44 * (len(rs) - 1); y = 820 - h / 2
        for r, f, s, farg, al in rs:
            hh = len(r) * int(s * 1.36); rod_block(im, r, y + hh / 2, f, s, farg, al); y += hh + 44
        return im
    h = p["hook"]; forsta = [(ren(h["rubrik"]), 74, ROD, 255)]
    if h.get("under"): forsta.append((ren(h["under"]), 54, (0, 0, 0), 175))
    ut.append(rita(forsta))
    for t in p["slides"][1:]:
        ut.append(rita([(ren(x), 54, (0, 0, 0), 175) for x in t.split("\n") if x.strip()]))
    return ut


def render_post(bg, p, datum):
    h = p["hook"]; stil = p.get("stil", "bild")
    rest = p["slides"][1:]
    tot = len(p["slides"])
    if stil == "enkel":
        return enkel_post(bg, p)
    if stil == "bild":
        ims = [bild_hook(bg, h)] + [bild_slide(bg, t, i, tot) for i, t in enumerate(rest, 2)]
    elif stil == "omslag":
        ims = [omslag_hook(bg, h, datum)] + [omslag_slide(bg, h, t, i, tot) for i, t in enumerate(rest, 2)]
    elif stil == "arkiv":
        ims = [arkiv_hook(bg, h)] + [arkiv_slide(bg, h, t, i, tot, reveal=(i == 2)) for i, t in enumerate(rest, 2)]
    elif stil == "siffra":
        ims = [siffra_hook(bg, h)] + [siffra_slide(bg, t, i, tot) for i, t in enumerate(rest, 2)]
    elif stil == "fraga":
        ims = [fraga_hook(bg, h)] + [fraga_slide(bg, h, t, i, tot, i == tot) for i, t in enumerate(rest, 2)]
    else:
        raise ValueError(f"okänd stil {stil}")
    return ims
