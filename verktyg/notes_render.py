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


def logo(d, img, x, y, h, color, flame):
    fl = flame.resize((int(h * 0.85), h), Image.LANCZOS)
    img.paste(fl, (int(x), int(y)), fl)
    f = vfont(FR, int(h * 0.78), wght=500, opsz=72)
    t = "U R  E L D E N"
    d.text((x + fl.width + h * 0.35, y + h * 0.08), t, font=f, fill=color)
    return fl.width + h * 0.35 + f.getlength(t)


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
        lw_tmp = vfont(FR, int(lh_logo * 0.78), wght=500).getlength("U R  E L D E N") + lh_logo * 0.85 + lh_logo * 0.35
        logo(d, img, x1 - 40 - lw_tmp, y0 + card_h - 40 - lh_logo, lh_logo, (120, 110, 95), FL_DARK)
    elif placement == "card":
        logo(d, img, x0 + 44, y0 + 98, 34, DARK, FL_DARK)
        s = f"{idx}/{total}"
        d.text((x1 - 44 - cnt.getlength(s), y0 + 102), s, font=cnt, fill=(150, 150, 150))
    else:
        d.text((x0 + 44, y0 + 98), f"{idx}/{total}", font=cnt, fill=(150, 150, 150))
        lw_tmp = vfont(FR, int(46 * 0.78), wght=500).getlength("U R  E L D E N") + 46 * 0.85 + 46 * 0.35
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


