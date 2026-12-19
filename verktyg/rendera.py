"""Renderar en dags poster. Körs från repots rot:
   python3 verktyg/rendera.py slides/<datum>/posts.json
posts.json: lista av {"id", "hook": {"stampel","rubrik","under","siffra"?}, "slides": [...], "title", "caption"}. Markera ord med *ord* eller *flera ord*, radbrytning med \n.
Väljer en slumpad, oanvänd bakgrund per post och skriver slides/<datum>/<id>/01.jpg ...
"""
import sys, os, json, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from notes_render import slide, hook_slide, W, H
from format_render import quiz_slides, upplev_slides
from stilar import render_post               # visuellt system V4 (2026-12-16)
from PIL import Image, ImageOps
pj = sys.argv[1]; d = os.path.dirname(pj)
from hookkoll import kolla                                 # stoppar mallar, kopior och för långa hooks
_fel, _varn = kolla(pj)
for _v in _varn: print("VARNING", _v)
if _fel and "--tvinga" not in sys.argv:
    for _f in _fel: print("FEL", _f)
    sys.exit("HOOKKONTROLLEN STOPPADE RENDERINGEN. Skriv om hooksen och kör igen.")
alla = json.load(open(pj)); state = json.load(open("state.json"))
# Redan renderade poster (reserverad bakgrund och 01.jpg finns) rörs inte, de kan redan ligga schemalagda
# i Zernio med de bilderna (2026-12-19: en extrapost byggde om två schemalagda poster med nya bakgrunder).
# Vill du rendera om en post: ta bort dess mapp först.
klara = {p["id"] for p in alla if f"{d}/{p['id']}" in state["reserverade"] and os.path.exists(f"{d}/{p['id']}/01.jpg")}
for _id in sorted(klara): print("HOPPAR ÖVER (redan renderad):", _id)
posts = [p for p in alla if p["id"] not in klara]
taken = set(state["anvanda"]) | set(state["reserverade"].values())
finns = set(os.listdir("bakgrunder"))
# Bakgrunderna används i en kurerad ordning (bakgrundsordning.json): färgkapitel om 9 poster
# som bildar band i TikTok-rutnätet, med en svampbild på plats 1, 5 och 9 i varje kapitel (diagonalt mönster).
ordning = json.load(open("bakgrundsordning.json")) if os.path.exists("bakgrundsordning.json") else []
pool = [f for f in ordning if f in finns and f not in taken]
pool += sorted(f for f in finns if f not in taken and f not in pool)  # nya bilder hamnar sist
if len(pool) < len(posts): sys.exit(f"FÖR FÅ BAKGRUNDER KVAR: {len(pool)}")
for p, bgf in zip(posts, pool[:len(posts)]):
    bg = ImageOps.fit(Image.open(f"bakgrunder/{bgf}").convert("RGB"), (W, H), Image.LANCZOS)
    out = f"{d}/{p['id']}"; os.makedirs(out, exist_ok=True)
    fmt = p.get("format")
    if fmt in ("quiz", "upplev"):                         # interaktiva format, se PIPELINE.md
        ims = quiz_slides(bg, p) if fmt == "quiz" else upplev_slides(bg, p)
        p["slides"] = [p["hook"]["rubrik"] + ". " + p["hook"]["under"]] + (
            [x for r in p["rundor"] for x in (r["pastaende"], r["svar"] + ": " + r["forklaring"])] if fmt == "quiz" else list(p["steg"])) + [p["avslut"]]
        for i, im in enumerate(ims, 1):
            im.save(f"{out}/{i:02d}.jpg", quality=97, subsampling=0)
        p["bakgrund"] = bgf; state["reserverade"][f"{d}/{p['id']}"] = bgf
        continue
    if p.get("stil"):                                    # V4: formen följer serien, se PIPELINE.md
        for i, im in enumerate(render_post(bg, p, os.path.basename(d)), 1):
            im.convert("RGB").save(f"{out}/{i:02d}.jpg", quality=97, subsampling=0)
        p["bakgrund"] = bgf; state["reserverade"][f"{d}/{p['id']}"] = bgf
        continue
    for i, t in enumerate(p["slides"], 1):
        if i == 1 and p.get("hook"):
            im = hook_slide(bg, p["hook"], len(p["slides"]))   # ny förstaslide: stämpel + rubrik + undertext
        else:
            im = slide(bg, t, i, len(p["slides"]), i == 1, "corner")
        im.save(f"{out}/{i:02d}.jpg", quality=97, subsampling=0)
    p["bakgrund"] = bgf; state["reserverade"][f"{d}/{p['id']}"] = bgf
json.dump(alla, open(pj, "w"), indent=2, ensure_ascii=False)
json.dump(state, open("state.json", "w"), indent=2, ensure_ascii=False)
print(f"Klart. Bakgrunder kvar efter detta: {len(pool) - len(posts)}")
