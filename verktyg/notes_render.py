"""Ur Elden production renderer: Anteckningen design with logo."""
import sys, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from designs5 import *
from PIL import ImageEnhance

FL_DARK = Image.open(os.path.join(HERE, "flame_19140d.png")).convert("RGBA")
FL_CREAM = Image.open(os.path.join(HERE, "flame_f3ebd9.png")).convert("RGBA")
DARK = (25, 20, 13)
CREAM = (243, 235, 217)
CARD_ALPHA = round(255 * 0.85)   # slide 2 och framåt: 85 % (beslut med Toni 2026-12-06)
HOOK_ALPHA = 255                  # första sliden: 100 %, ser ut som en äkta skärmdump från Anteckningar

# Kantutjämning (beslut efter Tonis kvalitetskontroll 2026-12-07): rundade former ritas i 4x upplösning
# och skalas ner, så att kanterna blir mjuka i stället för trappstegiga.
SS = 4


def aa_mask(size, box, r, width=0):
    import math
    x0, y0, x1, y1 = box
    bx0, by0 = int(math.floor(x0)) - 4, int(math.floor(y0)) - 4
    bx1, by1 = int(math.ceil(x1)) + 4, int(math.ceil(y1)) + 4
    w, h = bx1 - bx0, by1 - by0
    m = Image.new("L", (w * SS, h * SS), 0); dd = ImageDraw.Draw(m)
    rb = [(x0 - bx0) * SS, (y0 - by0) * SS, (x1 - bx0) * SS, (y1 - by0) * SS]
    if width:
        dd.rounded_rectangle(rb, r * SS, outline=255, width=int(round(width * SS)))
    else:
        dd.rounded_rectangle(rb, r * SS, fill=255)
    full = Image.new("L", size, 0); full.paste(m.resize((w, h), Image.LANCZOS), (bx0, by0))
    return full


def aa_rrect(img, box, r, fill=None, outline=None, width=0):
    """Rundad rektangel med mjuka kanter, ritas direkt på en RGBA-bild."""
    col = fill if fill is not None else outline
    a = col[3] if len(col) == 4 else 255
    m = aa_mask(img.size, box, r, width if outline is not None else 0)
    if a < 255: m = m.point(lambda v: v * a // 255)
    layer = Image.new("RGBA", img.size, tuple(col[:3]) + (0,)); layer.putalpha(m)
    img.alpha_composite(layer)



FL_DARK_C = FL_DARK.crop(FL_DARK.getbbox())
FL_CREAM_C = FL_CREAM.crop(FL_CREAM.getbbox())
LOGO_TEXT = "UR ELDEN"
# Mått tagna direkt från urelden.se (a.brand i sidhuvudet, 2026-12-05):
# Fraunces 400, 20px, letter-spacing 3.6px (0.18em), vanligt mellanslag mellan UR och ELDEN.
# Flamman (symbol #arch, viewBox 34x40) i en 20x24-ruta, gap 10px, samma färg som texten.
# Synlig flamma: höjd 0.825em, underkant 0.023em ovanför baslinjen, 0.735em luft till texten.
LOGO_EM = dict(track=0.18, flame_h=0.825, flame_lift=0.023, gap=0.735)


# LOGGAN (Toni 2027-01-02): Syncopate fet, valt av Toni. Luften mellan lågan och UR är EXAKT lika stor som mellan UR och ELDEN,
# mätt från bläck till bläck. Alla mått är i versalhöjder. Ändra inte avstånden var för sig.
LOGO_MATT = dict(lucka=0.72, mellan=0.30, flamma=1.36)


def _logo_font(h):
    return ImageFont.truetype(os.path.join(HERE, "fonts", "Syncopate-700.ttf"), max(8, int(round(h * 0.90))))


def _logo_plan(h):
    """[(bokstav, x)] från lågans vänsterkant, lågans storlek, versalhöjd, total bredd"""
    f = _logo_font(h); eb = f.getbbox("E"); cap = eb[3] - eb[1]
    fh = int(round(cap * LOGO_MATT["flamma"])); fw = int(round(fh * FL_DARK_C.width / FL_DARK_C.height)); lucka = cap * LOGO_MATT["lucka"]
    x = fw + lucka; ut = []
    for ord_ in LOGO_TEXT.split():
        for i, c in enumerate(ord_):
            l, _, r, _ = f.getbbox(c); ut.append((c, x - l)); x += (r - l) + (cap * LOGO_MATT["mellan"] if i < len(ord_) - 1 else lucka)
    return f, ut, fw, fh, eb[3], x - lucka


def logo_width(h): return _logo_plan(h)[5]


def logo(d, img, x, y, h, color, flame):
    """Lågan och texten i samma färg, lågan står på baslinjen. Ritas i fyra gånger storleken så att kanterna och avstånden blir rena."""
    S = 4; f, bok, fw, fh, bas, w = _logo_plan(h * S); base = int(round((y + h * 0.85) * S)) / S
    m = Image.new("L", (int(w) + 8 * S, fh + 8 * S), 0)
    src = (FL_DARK_C if flame is FL_DARK else FL_CREAM_C).split()[3].resize((fw, fh), Image.LANCZOS); m.paste(src, (0, 4 * S))
    dm = ImageDraw.Draw(m)
    for c, bx in bok: dm.text((bx, 4 * S + fh - bas), c, font=f, fill=255)
    m = m.resize((m.width // S, m.height // S), Image.LANCZOS); lag = Image.new("RGBA", m.size, tuple(color) + (255,)); lag.putalpha(m)
    img.paste(lag, (int(round(x)), int(round(base - fh / S - 4))), lag)
    return logo_width(h)



GLASS_VEIL = 0.72   # slide 2 och framåt: frostat glas med 72 % vit slöja (beslut med Toni 2026-12-06)


def glass_card(img, box, veil=GLASS_VEIL, r=46):
    """Frostat glas: bakgrunden bakom kortet blurras kraftigt och får mer färg och ljus,
    en vit slöja läggs över, en svag ljusreflex uppifrån och en tunn ljus kant."""
    x0, y0, x1, y1 = box
    W_, H_ = img.size
    mask = aa_mask((W_, H_), box, r)
    back = img.convert("RGB").filter(ImageFilter.GaussianBlur(34))
    back = ImageEnhance.Color(back).enhance(1.5); back = ImageEnhance.Brightness(back).enhance(1.35)
    glass = Image.blend(back, Image.new("RGB", (W_, H_), (252, 251, 247)), veil)
    grad = Image.new("L", (1, H_), 0)
    for y in range(H_):
        t = (y - y0) / max(1, (y1 - y0))
        grad.putpixel((0, y), int(max(0, 0.30 * (1 - t) * 255)) if 0 <= t <= 1 else 0)
    glass = Image.composite(Image.new("RGB", (W_, H_), (255, 255, 255)), glass, grad.resize((W_, H_)))
    out = img.convert("RGB").copy(); out.paste(glass, (0, 0), mask)
    out = out.convert("RGBA")
    # ingen vit kant (Toni 2026-12-09: den vita ramen ska inte finnas)
    return out


def slide(bg, text, idx, total, hook, placement="card"):
    img = dark(bg.filter(ImageFilter.GaussianBlur(3)), 0.25).convert("RGBA")
    f = vfont(TT, 64 if hook else 56, wght=600)
    lines = []
    for pi, para in enumerate(text.split("\n")):
        if pi: lines.append(None)
        lines += wrap(para, f, W - 260)
    lh = int(f.size * 1.32)
    header = 175
    nlines = sum(1 for l in lines if l is not None); ngap = len(lines) - nlines
    card_h = header + nlines * lh + int(ngap * lh * 0.45) + (110 if placement == "corner" else 70)
    x0, x1 = 90, W - 90
    y0 = int(H / 2 - card_h / 2)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([x0, y0 + 18, x1, y0 + card_h + 18], 46, fill=(0, 0, 0, 140 if idx == 1 else 110))
    img = Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(24)))
    if idx == 1:
        aa_rrect(img, (x0, y0, x1, y0 + card_h), 46, fill=(252, 251, 247, HOOK_ALPHA))
    else:
        img = glass_card(img, (x0, y0, x1, y0 + card_h))
    d = ImageDraw.Draw(img)
    small = vfont(TT, 34, wght=500)
    d.text((x0 + 44, y0 + 40), "‹ Anteckningar", font=small, fill=(227, 160, 8))
    d.text((x1 - 44 - small.getlength("Klar"), y0 + 40), "Klar", font=vfont(TT, 34, wght=700), fill=(227, 160, 8))
    cnt = vfont(TT, 28, wght=500)
    if placement == "corner":
        d.text((x0 + 44, y0 + 98), f"{idx}/{total}", font=cnt, fill=(150, 150, 150))
        lh_logo = 30
        lw_tmp = logo_width(lh_logo)
        logo(d, img, x1 - 40 - lw_tmp, y0 + card_h - 40 - lh_logo, lh_logo, DARK, FL_DARK)
    elif placement == "card":
        logo(d, img, x0 + 44, y0 + 98, 34, DARK, FL_DARK)
        s = f"{idx}/{total}"
        d.text((x1 - 44 - cnt.getlength(s), y0 + 102), s, font=cnt, fill=(150, 150, 150))
    else:
        d.text((x0 + 44, y0 + 98), f"{idx}/{total}", font=cnt, fill=(150, 150, 150))
        lw_tmp = logo_width(46)
        logo(d, img, (W - lw_tmp) / 2, y0 - 110, 46, CREAM, FL_CREAM)
    y = y0 + header
    sp = f.getlength(" ")
    for line in lines:
        if line is None:
            y += int(lh * 0.45); continue
        x = x0 + 44
        for w, hl in line:
            ww = f.getlength(w)
            if hl:
                d.rectangle([x - 4, y + f.size * 0.45, x + ww + 4, y + f.size * 1.08], fill=(255, 214, 10))
            d.text((x, y), w, font=f, fill=(20, 20, 20))
            x += ww + sp
        y += lh
    return img.convert("RGB")




CHIP_RED = (214, 48, 39)


def hook_slide(bg, hook, total):
    """Första sliden i ny design (beslut med Toni 2026-12-05).
    hook = {"stampel": "MYT", "rubrik": "...", "under": "...", "siffra": "130 000" (valfri)}
    Stor fet rubrik, mindre grå undertext, röd stämpel överst och skarpare bakgrund.
    Med "siffra" visas en stor siffra ovanför rubriken (variant C, bara när siffran är postens kärna)."""
    img = dark(bg, 0.15).convert("RGBA")
    x0, x1 = 90, W - 90
    stat = hook.get("siffra")
    fh = vfont(TT, 84, wght=800); fs = vfont(TT, 50, wght=500); statf = vfont(TT, 190, wght=900)
    hl = wrap(hook["rubrik"], fh, W - 260); sl = wrap(hook["under"], fs, W - 260)
    lhh = int(fh.size * 1.18); lhs = int(fs.size * 1.34)
    h_stat = int(statf.size * 1.05) if stat else 0
    chip = (hook.get("stampel") or "").split("#")[0].strip()      # numren visas aldrig (Toni 2027-01-02)
    header = 175 + (90 if chip else 0)
    card_h = header + h_stat + len(hl) * lhh + 36 + len(sl) * lhs + 110
    y0 = int(H / 2 - card_h / 2)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([x0, y0 + 18, x1, y0 + card_h + 18], 46, fill=(0, 0, 0, 140))
    img = Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(24)))
    aa_rrect(img, (x0, y0, x1, y0 + card_h), 46, fill=(252, 251, 247, HOOK_ALPHA))
    d = ImageDraw.Draw(img)
    small = vfont(TT, 34, wght=500)
    d.text((x0 + 44, y0 + 40), "‹ Anteckningar", font=small, fill=(227, 160, 8))
    d.text((x1 - 44 - small.getlength("Klar"), y0 + 40), "Klar", font=vfont(TT, 34, wght=700), fill=(227, 160, 8))
    d.text((x0 + 44, y0 + 98), f"1/{total}", font=vfont(TT, 28, wght=500), fill=(150, 150, 150))
    lh_logo = 30
    logo(d, img, x1 - 40 - logo_width(lh_logo), y0 + card_h - 40 - lh_logo, lh_logo, DARK, FL_DARK)
    y = y0 + 175
    if chip:
        cf = vfont(TT, 40, wght=800); tw = cf.getlength(chip)
        aa_rrect(img, (x0 + 44, y - 14, x0 + 44 + tw + 44, y + 56), 18, fill=CHIP_RED)
        d.text((x0 + 66, y - 4), chip, font=cf, fill=(255, 255, 255)); y += 90
    if stat:
        d.text((x0 + 40, y - 20), stat, font=statf, fill=(20, 20, 20))
        sw = statf.getlength(stat)
        d.rectangle([x0 + 44, y + h_stat - 48, x0 + 44 + sw, y + h_stat - 22], fill=(255, 214, 10))
        y += h_stat

    def lines_(lines, f, y, lh, color):
        sp = f.getlength(" ")
        for line in lines:
            x = x0 + 44
            for w, hl_ in line:
                ww = f.getlength(w)
                if hl_:
                    d.rectangle([x - 4, y + f.size * 0.45, x + ww + 4, y + f.size * 1.08], fill=(255, 214, 10))
                d.text((x, y), w, font=f, fill=color); x += ww + sp
            y += lh
        return y
    y = lines_(hl, fh, y, lhh, (20, 20, 20)) + 36
    lines_(sl, fs, y, lhs, (85, 80, 72))
    return img.convert("RGB")
