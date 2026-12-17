"""Rotation av stilar mellan tiderna (beslut 2026-12-17, Toni: "det som du anser är bäst").
Analysen visade att tiden på dagen betyder lite (cirka 10 procent) medan stil och hook betyder mycket.
För att kunna skilja stil från tid får omslaget, frågan och specialstilen (arkiv eller siffra) en ny tid
varje dag enligt ett rullande schema, så att varje stil hamnar på varje tid under en vecka.
python3 verktyg/rotation.py ÅÅÅÅ-MM-DD   skriver ut dagens plan.
"""
import sys, json
from datetime import date

NIVATIDER = {3: ["10:00", "17:30", "19:00"], 4: ["10:00", "15:00", "17:30", "19:00"],
             5: ["10:00", "12:00", "15:00", "17:30", "19:00"]}
START = date(2026, 12, 18)


def plan(datum, niva=None):
    if niva is None:
        niva = json.load(open("frekvens.json"))["niva"]
    tider = NIVATIDER[niva]
    k = (date.fromisoformat(datum) - START).days
    n = len(tider)
    p = {tider[k % n]: "omslag", tider[(k + 2) % n]: "fraga"}
    if n >= 4:
        p.setdefault(tider[(k + 4) % n] if (k + 4) % n not in ((k) % n, (k + 2) % n) else tider[(k + 1) % n], "arkiv eller siffra")
    for t in tider:
        p.setdefault(t, "bild (eller arkiv/siffra om serien kräver det)")
    return {t: p[t] for t in tider}


if __name__ == "__main__":
    d = sys.argv[1]
    for t, s in plan(d).items():
        print(t, s)
