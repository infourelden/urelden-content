"""Slutbeskedet för designtestet (Toni 2027-01-01). Reglerna är bestämda INNAN siffrorna finns:
- Bara dagar där alla tre designerna gick ut, och poster som är minst 48 timmar gamla.
- Varje post jämförs med de andra två SAMMA dag, så att bra och dåliga dagar inte spelar in.
- Huvudmått: visningar. Andra mått: slutläst och följare per 1000 visningar (bara som stöd).
- En vinnare kräver minst 20 kompletta dagar och att slumptestet ger under 5 procent (1,7 per par). Annars OAVGJORT.
python3 verktyg/designtest.py   skriver bara antalet dagar tills gränsen är nådd, så att ingen dömer i förtid.
"""
import csv, math, random, statistics as S, sys, os
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import rotation
D = rotation.DESIGNER; MIN = 20


def kor(rader):
    dag = defaultdict(dict)
    for x in rader:
        if rotation.TESTSTART.isoformat() <= x["datum"] <= rotation.TESTSLUT.isoformat() and x["stil"] in D and int(x["visningar"] or 0) > 0 and "under 48" not in x["kalla"]:
            dag[x["datum"]][x["stil"]] = x
    k = [v for v in dag.values() if len(v) == len(D)]
    print(f"Kompletta dagar: {len(k)} av minst {MIN}")
    if len(k) < MIN: return print("FÖR TIDIGT, döm inte ännu.")
    L = [{d: math.log(int(v[d]["visningar"])) for d in D} for v in k]; rnd = random.Random(1)
    for d in D:
        sl = [float(v[d]["slutlast"]) for v in k if v[d]["slutlast"]]; vis = sum(int(v[d]["visningar"]) for v in k); fo = sum(int(v[d]["foljare"] or 0) for v in k)
        print(f"{d}: median {S.median(int(v[d]['visningar']) for v in k):.0f} visningar, slutläst {S.median(sl) if sl else '?'} %, {1000*fo/vis:.2f} följare per 1000")
    for i, a in enumerate(D):
        for b in D[i + 1:]:
            diff = [x[a] - x[b] for x in L]; m = S.mean(diff)
            p = sum(abs(S.mean(y * rnd.choice((1, -1)) for y in diff)) >= abs(m) for _ in range(5000)) / 5000
            print(f"{a} mot {b}: {math.exp(m):.2f} gånger så många visningar, slumpen {100*p:.1f} %:", "SÄKER SKILLNAD" if p < 0.05 / 3 else "OAVGJORT")


if __name__ == "__main__":
    kor(list(csv.DictReader(open("data/poster.csv"))))
