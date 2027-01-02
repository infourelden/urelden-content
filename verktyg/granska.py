"""Packar ihop det som GRANSKAREN ska titta på (Toni 2027-01-02). Körs efter rendering.
python3 verktyg/granska.py slides/<datum>/posts.json
Ger /tmp/granskaren/del1 (bara förstabilderna, slumpad ordning) och /tmp/granskaren/del2 (allt, med en innehall.txt per inlägg)."""
import glob, json, os, random, re, shutil, sys
fil = sys.argv[1]; rot = os.path.dirname(os.path.abspath(fil)); posts = [p for p in json.load(open(fil)) if p.get("format") not in ("quiz", "upplev")]
ut = "/tmp/granskaren"; shutil.rmtree(ut, ignore_errors=True); os.makedirs(ut + "/del1"); os.makedirs(ut + "/del2")
glosa = {}
random.shuffle(posts)
for n, p in enumerate(posts, 1):
    bilder = {}
    for f in sorted(glob.glob(f"{rot}/{p['id']}/*.jpg")):          # 01.jpg eller 01f.jpg, den senaste versionen vinner
        m = re.match(r"(\d\d)([a-z]?)\.jpg$", os.path.basename(f))
        if m and m[2] >= bilder.get(m[1], ("", ""))[0]: bilder[m[1]] = (m[2], f)
    d = f"{ut}/del2/inlagg{n}"; os.makedirs(d)
    for nr, (_, f) in bilder.items(): shutil.copy(f, f"{d}/bild{int(nr)}.jpg")
    shutil.copy(bilder["01"][1], f"{ut}/del1/{n}.jpg"); h = p["hook"]; glosa[n] = p["id"]
    with open(f"{d}/innehall.txt", "w") as o:
        o.write(f"DESIGN: {p.get('stil')}\nÄMNE: {p.get('amne')}\nTITEL: {p['title']}\n")
        if p.get("stil") == "arkiv": o.write(f"STÄMPEL PÅ FÖRSTA BILDEN: {h['stampeltext']}\nRUBRIK: {h['rubrik']}\n")
        o.write("\nTEXT PÅ BILDERNA\n" + "\n".join(f"{i}. {s}" for i, s in enumerate(p["slides"], 1)))
        o.write("\n\nBILDTEXT\n" + p["caption"] + "\n\nLÄNKAR TILL KÄLLORNA\n" + ("\n".join(p.get("kallor", [])) or "inga angivna, leta upp dem utifrån raden Källa") + "\n")
tidigare = []
for f in sorted(glob.glob("slides/20*/posts.json"))[-15:]:
    if os.path.abspath(f) != os.path.abspath(fil):
        for p in json.load(open(f)): tidigare.append(f"{os.path.basename(os.path.dirname(f))}: {p.get('title','')} | {(p.get('slides') or [''])[0][:150]}")
open(ut + "/del2/tidigare_inlagg.txt", "w").write("\n".join(tidigare))
text = open("verktyg/granskaren.md").read()
open(ut + "/del2/uppdrag.txt", "w").write(text.split("## DEL 2")[1].split("\n", 1)[1].strip() + "\n")
print("UPPDRAG ATT SKICKA:\n" + text.split("## DEL 1")[1].split("\n", 1)[1].split("## DEL 2")[0].strip().replace("ANTAL", str(len(posts))))
print("\nVILKET INLÄGG ÄR VILKET (bara för dig):", glosa)
