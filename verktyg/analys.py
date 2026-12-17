"""Samlad analys av alla poster där tid, veckodag, design, stil och hook hålls isär.

Läser data/poster.csv (en rad per post) och skriver data/analys_senaste.md.
Körs: python3 verktyg/analys.py [--till ÅÅÅÅ-MM-DD]

Metod, så att en bra post på en dålig tid inte felbedöms (och tvärtom):
1. Varje post jämförs med en BASLINJE: medianen av visningar för poster inom tre dagar före och efter
   (posten själv exkluderad). Det tar bort det som hände med kontot just då (designbyte, frekvens, trend).
   index = visningar / baslinje. 1,0 = som vanligt, 2,0 = dubbelt så bra som posterna runt omkring.
2. TID och VECKODAG bedöms på index (geometriskt medel), eftersom index redan är rensat från perioden.
3. DESIGN, STIL och HOOK bedöms på det tittaren gör per 1000 visningar (likes, kommentarer, delningar),
   som inte beror på hur många TikTok visade posten för, plus andel strypta poster (index under 0,35).
4. Analysen varnar när två saker alltid förekommer ihop (till exempel en stil som bara postats en viss tid),
   för då går de inte att skilja åt.
Poster yngre än 48 timmar räknas inte, siffrorna hinner inte sätta sig.
"""
import csv, math, os, sys
from datetime import date, timedelta
from collections import defaultdict

ROT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV = os.path.join(ROT, "data", "poster.csv")


def tal(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def tidslucka(h):
    h = int(h)
    if h < 11: return "morgon (före 11)"
    if h < 14: return "lunch (11 till 13)"
    if h < 17: return "eftermiddag (14 till 16)"
    if h < 19: return "tidig kväll (17 till 18)"
    return "kväll (19 och senare)"


def gmean(xs):
    xs = [x for x in xs if x and x > 0]
    return math.exp(sum(math.log(x) for x in xs) / len(xs)) if xs else None


def main():
    till = None
    if "--till" in sys.argv:
        till = sys.argv[sys.argv.index("--till") + 1]
    else:
        till = (date.today() - timedelta(days=2)).isoformat()
    P = [r for r in csv.DictReader(open(CSV)) if r["datum"] <= till and tal(r["visningar"])]
    for r in P:
        r["v"] = tal(r["visningar"])
    # 1. baslinje och index
    for r in P:
        d0 = date.fromisoformat(r["datum"])
        gr = sorted(x["v"] for x in P if x is not r and abs((date.fromisoformat(x["datum"]) - d0).days) <= 3)
        r["bas"] = gr[len(gr) // 2] if gr else None
        r["index"] = r["v"] / r["bas"] if r["bas"] else None
        r["strypt"] = r["index"] is not None and r["index"] < 0.35
        r["lucka"] = tidslucka(r["timme"])

    ut = [f"# Samlad analys, {len(P)} poster till och med {till}\n"]

    def tabell(nyckel, titel, P_):
        g = defaultdict(list)
        for r in P_: g[r[nyckel] or "okänd"].append(r)
        ut.append(f"\n## {titel}\n")
        for k in sorted(g, key=lambda k: -(gmean([r['index'] for r in g[k] if not r['strypt']]) or 0)):
            rs = g[k]; n = len(rs)
            idx = gmean([r["index"] for r in rs if not r["strypt"]])
            V = sum(r["v"] for r in rs)
            per = lambda f: 1000 * sum(tal(r[f]) or 0 for r in rs) / V if V else 0
            strypt = sum(r["strypt"] for r in rs)
            topp = sum(1 for r in rs if (r["index"] or 0) >= 1.5)
            ut.append(f"- {k}: {n} poster, index {idx:.2f}" + (" (osäkert, under 8 poster)" if n < 8 else "") +
                      f", toppar (index 1,5+) {topp}, strypta {strypt}, likes/1000 {per('likes'):.1f}, kommentarer/1000 {per('kommentarer'):.2f}, delningar/1000 {per('delningar'):.2f}")

    ut.append("Index 1,00 = lika många visningar som posterna runt omkring samma dagar. Strypta poster (index under 0,35) räknas inte in i index men visas separat.")
    tabell("lucka", "Tid på dagen (rensat från period och design)", P)
    tabell("veckodag", "Veckodag (rensat från period och design)", P)
    tabell("design", "Design (jämför vad tittarna gör per 1000 visningar, inte visningarna)", P)
    if any(r.get("stil") for r in P):
        tabell("stil", "Stil i V4", [r for r in P if r.get("stil")])
    if any(r.get("serie") for r in P):
        tabell("serie", "Serie och ämne", [r for r in P if r.get("serie")])
    if any(r.get("hookord") for r in P):
        kort = [r for r in P if tal(r.get("hookord"))]
        for r in kort: r["hooklangd"] = "kort hook (högst 8 ord)" if tal(r["hookord"]) <= 8 else "lång hook (9 ord eller fler)"
        tabell("hooklangd", "Hookens längd", kort)

    # 4. sammanblandningar
    ut.append("\n## Varningar om sammanblandning\n")
    for nyckel in ("stil", "serie", "design"):
        g = defaultdict(set)
        for r in P:
            if r.get(nyckel): g[r[nyckel]].add(r["lucka"])
        for k, luckor in g.items():
            if len([r for r in P if r.get(nyckel) == k]) >= 3 and len(luckor) == 1:
                ut.append(f"- {nyckel} {k} har bara postats {list(luckor)[0]}, den kan inte skiljas från tiden.")
    ut.append("- Designversionerna följer på varandra i tid, så designens effekt på antal visningar kan inte skiljas från perioden. Därför jämförs design bara på vad tittarna gör per 1000 visningar.")

    # Bästa och sämsta poster efter rensning
    ut.append("\n## Bästa poster efter rensning för tid och period\n")
    for r in sorted(P, key=lambda r: -(r["index"] or 0))[:8]:
        ut.append(f"- {r['datum']} {r['tid']} ({r['veckodag']}, {r['design']}{', ' + r['stil'] if r.get('stil') else ''}): {int(r['v'])} visningar, index {r['index']:.2f}{', ' + r['rubrik'] if r.get('rubrik') else ''}")
    ut.append("\n## Strypta poster (TikTok visade dem knappt)\n")
    for r in [r for r in P if r["strypt"]]:
        ut.append(f"- {r['datum']} {r['tid']} ({r['veckodag']}, {r['design']}): {int(r['v'])} visningar mot baslinje {int(r['bas'])}{', ' + r['rubrik'] if r.get('rubrik') else ''}")
    txt = "\n".join(ut) + "\n"
    open(os.path.join(ROT, "data", "analys_senaste.md"), "w").write(txt)
    print(txt)


if __name__ == "__main__":
    main()
