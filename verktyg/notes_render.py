"""Ur Elden production renderer: Anteckningen design with logo."""
import sys, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from designs5 import *

FL_DARK = Image.open(os.path.join(HERE, "flame_19140d.png")).convert("RGBA")
FL_CREAM = Image.open(os.path.join(HERE, "flame_f3ebd9.png")).convert("RGBA")
DARK = (25, 20, 13)
CREAM = (243, 235, 217)
CARD_ALPHA = round(255 * 0.875)


FL_DARK_C = FL_DARK.crop(FL_DARK.getbbox())
FL_CREAM_C = FL_CREAM.crop(FL_CREAM.getbbox())
LOGO_WORDS = ("UR", "ELDEN")


def _logo_parts(h):
    """h = ungefärlig logohöjd. Returnerar typsnitt, spärrning, ordmellanrum, flamstorlek, versalhöjd."""
    f = vfont(FR, int(h * 0.78), wght=500, opsz=72)
    bb = f.getbbox("E"); cap = bb[3] - bb[1]
    track = f.size * 0.30          # luft mellan bokstäverna
    word = f.size * 0.80           # tydligt mellanrum mellan UR och ELDEN
    fh = int(cap * 1.42); fw = int(fh * FL_DARK_C.width / FL_DARK_C.height)
    return f, bb, cap, track, word, fw, fh


def logo_width(h):
    f, bb, cap, track, word, fw, fh = _logo_parts(h)
    txt = sum(f.getlength(c) for w in LOGO_WORDS for c in w) + track * (sum(len(w) for w in LOGO_WORDS) - 2) + word
    return fw + cap * 0.95 + txt


def logo(d, img, x, y, h, color, flame):
    """Flamman står på samma baslinje som texten och reser sig lite över versalerna."""
    f, bb, cap, track, word, fw, fh = _logo_parts(h)
    fl = (FL_DARK_C if flame is FL_DARK else FL_CREAM_C).resize((fw, fh), Image.LANCZOS)
    base = y + h * 0.85                       # baslinje (versalernas underkant)
    img.paste(fl, (int(x), int(base - fh + cap * 0.04)), fl)
    tx = x + fw + cap * 0.95; ty = base - bb[3]
    for wi, w in enumerate(LOGO_WORDS):
        if wi: tx += word - track
        for c in w:
            d.text((tx, ty), c, font=f, fill=color); tx += f.getlength(c) + track
    return logo_width(h)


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
    ImageDraw.Draw(sh).rounded_rectangle([x0, y0 + 18, x1, y0 + card_h + 18], 46, fill=(0, 0, 0, 140))
    img = Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(24)))
    cl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(cl).rounded_rectangle([x0, y0, x1, y0 + card_h], 46, fill=(252, 251, 247, CARD_ALPHA))
    img = Image.alpha_composite(img, cl)
    d = ImageDraw.Draw(img)
    small = vfont(TT, 34, wght=500)
    d.text((x0 + 44, y0 + 40), "‹ Anteckningar", font=small, fill=(227, 160, 8))
    d.text((x1 - 44 - small.getlength("Klar"), y0 + 40), "Klar", font=vfont(TT, 34, wght=700), fill=(227, 160, 8))
    cnt = vfont(TT, 28, wght=500)
    if placement == "corner":
        d.text((x0 + 44, y0 + 98), f"{idx}/{total}", font=cnt, fill=(150, 150, 150))
        lh_logo = 30
        lw_tmp = logo_width(lh_logo)
        logo(d, img, x1 - 40 - lw_tmp, y0 + card_h - 40 - lh_logo, lh_logo, (120, 110, 95), FL_DARK)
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
    ImageDraw.Draw(cl).rounded_rectangle([x0, y0, x1, y0 + card_h], 46, fill=(252, 251, 247, CARD_ALPHA))
    img = Image.alpha_composite(img, cl)
    d = ImageDraw.Draw(img)
    small = vfont(TT, 34, wght=500)
    d.text((x0 + 44, y0 + 40), "‹ Anteckningar", font=small, fill=(227, 160, 8))
    d.text((x1 - 44 - small.getlength("Klar"), y0 + 40), "Klar", font=vfont(TT, 34, wght=700), fill=(227, 160, 8))
    d.text((x0 + 44, y0 + 98), f"1/{total}", font=vfont(TT, 28, wght=500), fill=(150, 150, 150))
    lh_logo = 30
    logo(d, img, x1 - 40 - logo_width(lh_logo), y0 + card_h - 40 - lh_logo, lh_logo, (120, 110, 95), FL_DARK)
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
