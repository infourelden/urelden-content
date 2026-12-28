"""Hashtagskontroll för ALLT som skickas till TikTok, även videor och inlägg som bokas för hand.
Bakgrund: Toni testade 2026-12-06 att #psilocybin inte fungerar via API:t. 2026-12-28 tog TikTok bort taggen från CIA-filmen
med hänvisning till communityreglerna. Regeln fanns redan i PIPELINE.md men videon bokades för hand utan kontroll.
Körs av hookkoll.py för karuseller. För videor: python3 verktyg/taggkoll.py bildtext.txt"""
import re, sys
STAMMAR = ["psilo", "svamp", "tryff", "truffle", "shroom", "magisk", "lsd", "dmt", "mdma", "ayahuasca", "meskalin", "mescalin",
           "peyote", "ketamin", "mikrodos", "microdos", "tripp", "drog", "drug", "knark", "narkot", "cannabis"]
def koll(text):
    """ger en lista med fel, tom lista = godkänt"""
    taggar = re.findall(r"#[^\s#]+", re.split(r"Källa:", text)[-1]); fel = []
    for t in re.findall(r"#[^\W\d][^\s#]*", text):
        s = [x for x in STAMMAR if x in t.lower()]
        if s: fel.append(f"förbjuden hashtagg {t} (innehåller \"{s[0]}\"), TikTok kan ta bort den")
    if len(taggar) != 5: fel.append(f"{len(taggar)} hashtags (ska vara exakt fem)")
    return fel
if __name__ == "__main__":
    f = koll(open(sys.argv[1], encoding="utf-8").read()); print("\n".join(f) or "Hashtags godkända"); sys.exit(bool(f))
