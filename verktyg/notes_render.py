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


FL_DARK_C = FL_DARK.crop(FL_DARK.getbbox())
FL_CREAM_C = FL_CREAM.crop(FL_CREAM.getbbox())
LOGO_TEXT = "UR ELDEN"
# Mått tagna direkt från urelden.se (a.brand i sidhuvudet, 2026-12-05):
# Fraunces 400, 20px, letter-spacing 3.6px (0.18em), vanligt mellanslag mellan UR och ELDEN.
# Flamman (symbol #arch, viewBox 34x40) i en 20x24-ruta, gap 10px, samma färg som texten.
# Synlig flamma: höjd 0.825em, underkant 0.023em ovanför baslinjen, 0.735em luft till texten.
LOGO_EM = dict(track=0.18, flame_h=0.825, flame_lift=0.023, gap=0.735)


def _logo_font(h):
    fs = int(round(h * 0.78))
    return vfont(FR, fs, wght=400, opsz=20, SOFT=0, WONK=1)


def logo_width(h):
    f = _logo_font(h); em = f.size
    fh = em * LOGO_EM["flame_h"]; fw = fh * FL_DARK_C.width / FL_DARK_C.height
    txt = sum(f.getlength(c) + em * LOGO_EM["track"] for c in LOGO_TEXT) - em * LOGO_EM["track"]
    return fw + em * LOGO_EM["gap"] + txt


def logo(d, img, x, y, h, color, flame):
    """Loggan exakt som på urelden.se: flamma och text i samma färg, flamman står på baslinjen."""
    f = _logo_font(h); em = f.size
    fh = int(round(em * LOGO_EM["flame_h"])); fw = int(round(fh * FL_DARK_C.width / FL_DARK_C.height))
    src = FL_DARK_C if flame is FL_DARK else FL_CREAM_C
    alpha = src.split()[3].resize((fw, fh), Image.LANCZOS)
    fl = Image.new("RGBA", (fw, fh), tuple(color) + (255,)); fl.putalpha(alpha)
    base = y + h * 0.85
    img.paste(fl, (int(round(x)), int(round(base - em * LOGO_EM["flame_lift"] - fh))), fl)
    asc = f.getmetrics()[0]
    tx = x + fw + em * LOGO_EM["gap"]; ty = base - asc
    for c in LOGO_TEXT:
        d.text((tx, ty), c, font=f, fill=color); tx += f.getlength(c) + em * LOGO_EM["track"]
    return logo_width(h)


GLASS_VEIL = 0.72   # slide 2 och framåt: frostat glas med 72 % vit slöja (beslut med Toni 2026-12-06)


def glass_card(img, box, veil=GLASS_VEIL, r=46):
    """Frostat glas: bakgrunden bakom kortet blurras kraftigt och får mer färg och ljus,
    en vit slöja läggs över, en svag ljusreflex uppifrån och en tunn ljus kant."""
    x0, y0, x1, y1 = box
    W_, H_ = img.size
    mask = Image.new("L", (W_, H_), 0); ImageDraw.Draw(mask).rounded_rectangle(box, r, fill=255)
    back = img.convert("RGB").filter(ImageFilter.GaussianBlur(34))
    back = ImageEnhance.Color(back).enhance(1.5); back = ImageEnhance.Brightness(back).enhance(1.35)
    glass = Image.blend(back, Image.new("RGB", (W_, H_), (252, 251, 247)), veil)
    grad = Image.new("L", (1, H_), 0)
    for y in range(H_):
        t = (y - y0) / max(1, (y1 - y0))
        grad.putpixel((0, y), int(max(0, 0.30 * (1 - t) * 255)) if 0 <= t <= 1 else 0)
    glass = Image.composite(Image.new("RGB", (W_, H_), (255, 255, 255)), glass, grad.resize((W_, H_)))
    out = img.convert("RGB").copy(); out.paste(glass, (0, 0), mask)
    edge = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
    ImageDraw.Draw(edge).rounded_rectangle(box, r, outline=(255, 255, 255, 170), width=3)
    return Image.alpha_composite(out.convert("RGBA"), edge)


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
        cl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(cl).rounded_rectangle([x0, y0, x1, y0 + card_h], 46, fill=(252, 251, 247, HOOK_ALPHA))
        img = Image.alpha_composite(img, cl)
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
    chip = hook.get("stampel")
    header = 175 + (90 if chip else 0)
    card_h = header + h_stat + len(hl) * lhh + 36 + len(sl) * lhs + 110
    y0 = int(H / 2 - card_h / 2)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([x0, y0 + 18, x1, y0 + card_h + 18], 46, fill=(0, 0, 0, 140))
    img = Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(24)))
    cl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(cl).rounded_rectangle([x0, y0, x1, y0 + card_h], 46, fill=(252, 251, 247, HOOK_ALPHA))
    img = Image.alpha_composite(img, cl)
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
        d.rounded_rectangle([x0 + 44, y - 14, x0 + 44 + tw + 44, y + 56], 18, fill=CHIP_RED)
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
