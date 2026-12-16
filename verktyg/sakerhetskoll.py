"""Simulerar TikToks gränssnitt ovanpå en slide (sökfält, 1/6, ikoner, beskärning) så att krockar syns.
python3 verktyg/sakerhetskoll.py ut.jpg bild1.jpg bild2.jpg ..."""
import sys
from PIL import Image, ImageDraw
ZON = [(0, 0, 1080, 265), (940, 295, 1060, 360), (950, 1230, 1080, 1760), (30, 1545, 175, 1685), (0, 1755, 1080, 1920), (0, 0, 1080, 165)]
def sim(path):
    im = Image.open(path).convert("RGBA"); ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for z in ZON: d.rectangle(z, fill=(255, 0, 60, 110), outline=(255, 0, 60, 255), width=3)
    return Image.alpha_composite(im, ov).convert("RGB")
fs = sys.argv[2:]; s = 0.3; w, h = int(1080 * s), int(1920 * s); per = 6
rows = (len(fs) + per - 1) // per
o = Image.new("RGB", (min(len(fs), per) * (w + 6), rows * (h + 6)), "white")
for i, f in enumerate(fs): o.paste(sim(f).resize((w, h)), ((i % per) * (w + 6), (i // per) * (h + 6)))
o.save(sys.argv[1], quality=85)
