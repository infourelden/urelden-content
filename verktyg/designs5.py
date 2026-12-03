"""Five distinct design languages for Ur Elden carousels. *word* = highlight."""
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

W, H = 1080, 1920
import os as _os
FD = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "fonts") + "/"
TT = FD + "TikTokSans[opsz,slnt,wdth,wght].ttf"
FR = FD + "Fraunces[SOFT,WONK,opsz,wght].ttf"
PF = FD + "PlayfairDisplay[wght].ttf"
AN = FD + "Anton-Regular.ttf"
RED = (255, 74, 79)
WHITE = (255, 255, 255)
EMBER = (255, 138, 61)


def vfont(path, size, **axes):
    f = ImageFont.truetype(path, size)
    try:
        info = f.get_variation_axes()
        vals = []
        for a in info:
            n = a["name"].decode() if isinstance(a["name"], bytes) else a["name"]
            key = {"Weight": "wght", "Width": "wdth", "Optical size": "opsz", "Slant": "slnt",
                   "Softness": "SOFT", "Wonky": "WONK"}.get(n, n)
            v = axes.get(key, a["default"])
            vals.append(max(a["minimum"], min(a["maximum"], v)))
        f.set_variation_by_axes(vals)
    except Exception:
        pass
    return f


def tokens(text):
    out, inside = [], False
    for w in text.split():
        start = w.startswith("*")
        end = w.endswith("*") and (len(w) > 1)
        hl = inside or start
        if start and not end:
            inside = True
        if end:
            inside = False
        out.append((w.replace("*", ""), hl or end))
    return out


def wrap(text, f, maxw):
    lines, cur = [], []
    sp = f.getlength(" ")
    for w, hl in tokens(text):
        width = sum(f.getlength(x) for x, _ in cur) + sp * len(cur) + f.getlength(w)
        if cur and width > maxw:
            lines.append(cur); cur = []
        cur.append((w, hl))
    if cur:
        lines.append(cur)
    return lines


def line_w(line, f):
    return sum(f.getlength(w) for w, _ in line) + f.getlength(" ") * (len(line) - 1)


def dark(img, a):
    return Image.blend(img, Image.new("RGB", img.size, (0, 0, 0)), a)


def gradient_shade(img, top, bottom, power=1.5):
    m = Image.linear_gradient("L").resize((W, H))
    m = m.point(lambda v: int(255 * (top + (bottom - top) * (v / 255) ** power)))
    return Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), img, m)


# 1. Anteckningen: iPhone notes card
def notes(bg, text, idx, total, hook):
    img = dark(bg.filter(ImageFilter.GaussianBlur(3)), 0.25).convert("RGBA")
    f = vfont(TT, 64 if hook else 56, wght=600)
    lines = wrap(text, f, W - 260)
    lh = int(f.size * 1.32)
    card_h = 190 + len(lines) * lh + 70
    x0, x1 = 90, W - 90
    y0 = int(H * 0.42 - card_h / 2)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([x0, y0 + 18, x1, y0 + card_h + 18], 46, fill=(0, 0, 0, 140))
    img = Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(24)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([x0, y0, x1, y0 + card_h], 46, fill=(252, 251, 247, 255))
    small = vfont(TT, 34, wght=500)
    d.text((x0 + 44, y0 + 40), "‹ Anteckningar", font=small, fill=(227, 160, 8))
    d.text((x1 - 44 - small.getlength("Klar"), y0 + 40), "Klar", font=vfont(TT, 34, wght=700), fill=(227, 160, 8))
    d.text((x0 + 44, y0 + 100), f"Ur Elden · {idx}/{total}", font=vfont(TT, 28, wght=500), fill=(150, 150, 150))
    y = y0 + 175
    sp = f.getlength(" ")
    for line in lines:
        x = x0 + 44
        for w, hl in line:
            ww = f.getlength(w)
            if hl:
                d.rectangle([x - 4, y + f.size * 0.45, x + ww + 4, y + f.size * 1.08], fill=(255, 214, 10))
            d.text((x, y), w, font=f, fill=(20, 20, 20))
            x += ww + sp
        y += lh
    return img.convert("RGB")


# 2. Tidningsklippet: newspaper clipping
def clipping(bg, text, idx, total, hook):
    img = dark(bg, 0.35).convert("RGBA")
    f = vfont(PF, 72 if hook else 60, wght=800 if hook else 600)
    cw = W - 240
    lines = wrap(text, f, cw - 120)
    lh = int(f.size * 1.18)
    ch = 170 + len(lines) * lh + 110
    card = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    d = ImageDraw.Draw(card)
    d.rectangle([0, 0, cw, ch], fill=(243, 237, 224, 255))
    # paper grain
    noise = Image.effect_noise((cw, ch), 14).convert("L").point(lambda v: int(v * 0.12))
    card = Image.composite(Image.new("RGBA", (cw, ch), (120, 100, 70, 255)), card, noise)
    d = ImageDraw.Draw(card)
    kick = vfont(TT, 28, wght=800)
    label = "UR ELDEN GRANSKAR" if hook else f"DEL {idx} AV {total}"
    d.text((60, 55), label, font=kick, fill=RED)
    d.line([60, 105, cw - 60, 105], fill=(40, 40, 40), width=3)
    y = 135
    sp = f.getlength(" ")
    for line in lines:
        x = 60
        for w, hl in line:
            ww = f.getlength(w)
            d.text((x, y), w, font=f, fill=RED if hl else (25, 22, 20))
            if hl:
                d.line([x, y + f.size * 1.12, x + ww, y + f.size * 1.12], fill=RED, width=5)
            x += ww + sp
        y += lh
    d.line([60, ch - 55, cw - 60, ch - 55], fill=(40, 40, 40), width=1)
    card = card.rotate(-2.2, resample=Image.BICUBIC, expand=True)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    px = (W - card.width) // 2
    py = int(H * 0.42 - card.height / 2)
    sh.paste((0, 0, 0, 150), (px + 14, py + 22, px + card.width + 14, py + card.height + 22), card.split()[3])
    img = Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(18)))
    img.paste(card, (px, py), card)
    # tape
    tape = Image.new("RGBA", (220, 64), (235, 225, 200, 170))
    tape = tape.rotate(6, expand=True)
    img.paste(tape, (W // 2 - 110, py - 28), tape)
    return img.convert("RGB")


# 3. Stora siffran: bold condensed impact
def bignum(bg, text, idx, total, hook, number=None):
    img = gradient_shade(bg, 0.35, 0.85, 1.2).convert("RGBA")
    d = ImageDraw.Draw(img)
    if hook:
        f = ImageFont.truetype(AN, 104)
        lines = wrap(text.upper(), f, W - 150)
        lh = int(f.size * 1.08)
        y = max(330, int(H * 0.42 - len(lines) * lh / 2))
        for line in lines:
            x = 75
            for w, hl in line:
                d.text((x, y), w, font=f, fill=RED if hl else WHITE)
                x += f.getlength(w) + f.getlength(" ")
            y += lh
    else:
        nf = ImageFont.truetype(AN, 420)
        d.text((75, 330), number, font=nf, fill=RED)
        f = vfont(TT, 66, wght=700)
        lines = wrap(text, f, W - 170)
        y = 330 + 540
        for line in lines:
            x = 80
            for w, hl in line:
                d.text((x, y), w, font=f, fill=WHITE)
                x += f.getlength(w) + f.getlength(" ")
            y += int(f.size * 1.25)
    sm = vfont(TT, 30, wght=700)
    d.rectangle([75, 250, 75 + 70, 258], fill=RED)
    d.text((165, 236), f"{idx}/{total}", font=sm, fill=(255, 255, 255))
    return img.convert("RGB")


# 4. Glöden: Ur Elden brand, serif with ember glow
def ember(bg, text, idx, total, hook):
    img = gradient_shade(bg, 0.45, 0.8, 1.0)
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([-200, H - 700, W + 200, H + 500], fill=(255, 110, 30))
    glow = glow.filter(ImageFilter.GaussianBlur(220))
    img = Image.blend(img, ImageOps.screen(img, glow) if hasattr(ImageOps, "screen") else glow, 0.35).convert("RGBA")
    d = ImageDraw.Draw(img)
    wm = vfont(TT, 30, wght=700)
    t = "U R   E L D E N"
    d.text(((W - wm.getlength(t)) / 2, 230), t, font=wm, fill=(255, 220, 190))
    f = vfont(FR, 76 if hook else 72, wght=650, opsz=72, SOFT=50)
    lines = wrap(text, f, W - 200)
    lh = int(f.size * 1.2)
    y = int(H * 0.43 - len(lines) * lh / 2)
    d.line([W / 2 - 40, y - 60, W / 2 + 40, y - 60], fill=EMBER, width=4)
    sp = f.getlength(" ")
    for line in lines:
        x = (W - line_w(line, f)) / 2
        for w, hl in line:
            d.text((x, y), w, font=f, fill=EMBER if hl else (255, 248, 240))
            x += f.getlength(w) + sp
        y += lh
    sm = vfont(TT, 28, wght=600)
    s = f"{idx} / {total}"
    d.text(((W - sm.getlength(s)) / 2, y + 40), s, font=sm, fill=(255, 220, 190))
    return img.convert("RGB")


# 5. Dokumentären: cinematic letterbox, subtitle text
def cinema(bg, text, idx, total, hook):
    img = dark(bg, 0.25).convert("RGBA")
    d = ImageDraw.Draw(img)
    bar = 330
    d.rectangle([0, 0, W, bar], fill=(0, 0, 0, 255))
    d.rectangle([0, H - bar, W, H], fill=(0, 0, 0, 255))
    lab = vfont(TT, 28, wght=600)
    t = f"K A P I T E L   {idx}"
    d.text(((W - lab.getlength(t)) / 2, bar - 80), t, font=lab, fill=(200, 200, 200))
    f = vfont(TT, 66 if hook else 58, wght=600)
    lines = wrap(text, f, W - 180)
    lh = int(f.size * 1.25)
    y = int(H * 0.47 - len(lines) * lh / 2)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    yy = y
    for line in lines:
        x = (W - line_w(line, f)) / 2
        sd.text((x, yy + 3), " ".join(w for w, _ in line), font=f, fill=(0, 0, 0, 230))
        yy += lh
    img = Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(5)))
    d = ImageDraw.Draw(img)
    sp = f.getlength(" ")
    for line in lines:
        x = (W - line_w(line, f)) / 2
        for w, hl in line:
            d.text((x, y), w, font=f, fill=(255, 226, 120) if hl else WHITE)
            x += f.getlength(w) + sp
        y += lh
    return img.convert("RGB")


