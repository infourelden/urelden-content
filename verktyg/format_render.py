"""Interaktiva format (beslut med Toni 2026-12-06): QUIZ (myt eller fakta) och UPPLEV (guidad mikroövning).
Anropas av rendera.py när en post har "format": "quiz" eller "upplev"."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from notes_render import *
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

RED = (214, 48, 39); GREEN = (36, 138, 61)


def _bg(bg, darkk=0.25, blur=3, bright=1.0):
    b = bg.filter(ImageFilter.GaussianBlur(blur)) if blur else bg
    b = dark(b, darkk)
    if bright != 1.0: b = ImageEnhance.Brightness(b).enhance(bright)
    return b.convert("RGBA")


def _frame(img, card_h, idx, total, white=False):
    x0, x1 = 90, W - 90; y0 = int(H / 2 - card_h / 2)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([x0, y0 + 18, x1, y0 + card_h + 18], 46, fill=(0, 0, 0, 140 if white else 110))
    img = Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(24)))
    if white:
        aa_rrect(img, (x0, y0, x1, y0 + card_h), 46, fill=(252, 251, 247, HOOK_ALPHA))
    else:
        img = glass_card(img, (x0, y0, x1, y0 + card_h))
    d = ImageDraw.Draw(img); s = vfont(TT, 34, wght=500)
    d.text((x0 + 44, y0 + 40), "‹ Anteckningar", font=s, fill=(227, 160, 8))
    d.text((x1 - 44 - s.getlength("Klar"), y0 + 40), "Klar", font=vfont(TT, 34, wght=700), fill=(227, 160, 8))
    d.text((x0 + 44, y0 + 98), f"{idx}/{total}", font=vfont(TT, 28, wght=500), fill=(130, 130, 130))
    logo(d, img, x1 - 40 - logo_width(30), y0 + card_h - 70, 30, DARK, FL_DARK)
    return img, d, x0 + 44, y0 + 175


def _h(txt, f, lh=1.3):
    n = g = 0
    for pi, para in enumerate(txt.split("\n")):
        if pi: g += 1
        n += len(wrap(para, f, W - 260))
    return int(n * f.size * lh + g * f.size * lh * 0.45)


def _text(d, x, y, txt, f, col=(20, 20, 20), lh=1.3):
    sp = f.getlength(" ")
    for pi, para in enumerate(txt.split("\n")):
        if pi: y += int(f.size * lh * 0.45)
        for line in wrap(para, f, W - 260):
            xx = x
            for w, hl in line:
                ww = f.getlength(w)
                if hl: d.rectangle([xx - 4, y + f.size * 0.45, xx + ww + 4, y + f.size * 1.08], fill=(255, 214, 10))
                d.text((xx, y), w, font=f, fill=col); xx += ww + sp
            y += int(f.size * lh)
    return y


def _pill(img, d, x, y, t):
    f = vfont(TT, 42, wght=800); w = f.getlength(t) + 70
    aa_rrect(img, (x, y, x + w, y + 76), 38, outline=(40, 40, 40), width=4); d.text((x + 35, y + 14), t, font=f, fill=(40, 40, 40))
    return w


def claim_slide(bg, idx, total, n, rounds, txt):
    big = vfont(TT, 44, wght=800); f = vfont(TT, 62, wght=700); hint = vfont(TT, 34, wght=500)
    ch = 175 + 70 + _h(txt, f, 1.25) + 40 + 76 + 40 + 50 + 100
    img, d, x, y = _frame(_bg(bg), ch, idx, total)
    d.text((x, y), f"PÅSTÅENDE {n} AV {rounds}", font=big, fill=(227, 160, 8)); y += 70
    y = _text(d, x, y, txt, f, lh=1.25) + 40
    w = _pill(img, d, x, y, "MYT"); _pill(img, d, x + w + 24, y, "FAKTA"); y += 116
    d.text((x, y), "Gissa innan du swipear", font=hint, fill=(110, 105, 98))
    return img.convert("RGB")


def answer_slide(bg, idx, total, txt, verdict, expl):
    small = vfont(TT, 40, wght=500); f = vfont(TT, 52, wght=600)
    col = RED if verdict == "MYT" else GREEN
    ch = 175 + _h(txt, small) + 40 + 150 + 30 + _h(expl, f) + 110
    img, d, x, y = _frame(_bg(bg), ch, idx, total)
    y = _text(d, x, y, txt, small, (120, 115, 108)) + 40
    k = SS                                   # stämpeln ritas i 4x och skalas ner för mjuka kanter
    st = Image.new("RGBA", (560 * k, 180 * k), (0, 0, 0, 0)); sd = ImageDraw.Draw(st); sf = vfont(TT, 110 * k, wght=900)
    tw = sf.getlength(verdict); sd.rounded_rectangle([8 * k, 8 * k, tw + 60 * k, 160 * k], 22 * k, outline=col, width=10 * k); sd.text((34 * k, 14 * k), verdict, font=sf, fill=col)
    st = st.rotate(-6, expand=True, resample=Image.BICUBIC); st = st.resize((st.width // k, st.height // k), Image.LANCZOS)
    img.alpha_composite(st, (int(x - 6), int(y - 14)))
    d = ImageDraw.Draw(img); _text(d, x, y + 180, expl, f)
    return img.convert("RGB")


def plain_slide(bg, idx, total, txt, bright=1.0, darkk=0.25, bold=False):
    f = vfont(TT, 58, wght=700 if bold else 600)
    img, d, x, y = _frame(_bg(bg, darkk, 3, bright), 175 + _h(txt, f) + 110, idx, total)
    _text(d, x, y, txt, f)
    return img.convert("RGB")


def quiz_slides(bg, p):
    """p: {"hook": {...}, "rundor": [{"pastaende","svar":"MYT"|"FAKTA","forklaring"}], "avslut": "..."}"""
    R = p["rundor"]; total = 2 + 2 * len(R); out = [hook_slide(bg, p["hook"], total)]
    for i, r in enumerate(R):
        out.append(claim_slide(bg, 2 + 2 * i, total, i + 1, len(R), r["pastaende"]))
        out.append(answer_slide(bg, 3 + 2 * i, total, r["pastaende"], r["svar"], r["forklaring"]))
    out.append(plain_slide(bg, total, total, p["avslut"], bold=True))
    return out


def upplev_slides(bg, p):
    """p: {"hook": {...}, "steg": ["...", ...], "avslut": "..."}. Bakgrunden går från mörk till ljus."""
    steps = p["steg"] + [p["avslut"]]; total = 1 + len(steps)
    darkbg = ImageEnhance.Brightness(bg).enhance(0.35)
    out = [hook_slide(darkbg, p["hook"], total)]
    for i, t in enumerate(steps):
        k = i / max(1, len(steps) - 1)                     # 0 → 1 genom karusellen
        out.append(plain_slide(bg, i + 2, total, t, bright=0.45 + 0.75 * k, darkk=0.45 * (1 - k), bold=(i == len(steps) - 1)))
    return out
