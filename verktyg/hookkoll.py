import os
"""Hookkontroll (beslut med Toni 2026-12-09): körs automatiskt av rendera.py innan något renderas.
Stoppar en post vars första slide är en mall, en kopia, för lång eller saknar Du-öppning.
Kan också köras fristående: python3 verktyg/hookkoll.py slides/<datum>/posts.json"""
import sys, os, re, json, glob, difflib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Formuleringar som är mallar eller platta formatbeskrivningar. Får aldrig stå i en hook.
FORBJUDNA = [
    "myt eller fakta", "påståenden om", "gissa innan du swipear och räkna", "räkna dina rätt",
    "gör den här med mig", "den tar 40 sekunder", "visste du att", "här är", "allt du behöver veta",
    "i den här posten", "swipea för att", "lär dig mer",
]
# Exempel ur PIPELINE.md. De är förebilder, inte text att återanvända.
EXEMPEL = [
    "Du har säkert hört att psilocybin kan göra dig psykotisk för livet. Forskare gick igenom 130 000 människors svar och såg inget sådant samband",
    "Du tror säkert att FN förbjöd svamparna med psilocybin. Det gjorde de aldrig, och ändå nämner svensk lag svampen vid namn",
    "Du har hört alla de här om svamp. Två är rena lögner. Nummer 4 står i svensk lag, men nästan ingen vet om det",
    "Du som plockar svamp varje höst. Klarar du alla fem? En av dem har lurat svenskar sedan 1800-talet",
    "Forskare gick igenom 130 000 människors svar. Det de hittade förvånade dem",
    "Alkohol kan döda vid tio gånger en vanlig dos. Gissa var gränsen går för psilocybin",
    "1799 gjorde en pappa i London precis det. Det som hände sen skrevs in i läkarhistorien",
    # Öppningar ur den låsta hookbanken från november (minnesfilen hook-och-titelbank-v17). Redan använda, får inspirera men inte kopieras.
    "1963: sparkad. 2026: på FDA:s bord. Samma ämne, magiska",
    "Laglig. Narkotika. Samma tryffel med magiska",
    "Den här posten kostar oss kunder, men du behöver höra den innan magiska",
    "Alla oroar sig för huvudet inför magiska. Fel organ",
    "Du är inte ödmjuk. Du är rädd, och magiska vet skillnaden",
    "316 beslag i fjol. Flera trodde att det var lagligt",
    "Litium. Om du tar det ska du läsa det här innan du ens tänker på magiska",
    "Pausa. Var i kroppen känns det när din vän lyckas? Det är där magiska börjar",
    "Det här fick en Harvardprofessor sparken för att göra med magiska",
    "Gör aldrig magiska om du inte kan svara på fråga fyra",
    "Ingen säger det här högt om magiska, så vi gör det",
    "Det ärligaste du känner är det du skäms mest för, och magiska hittar det först",
    "Förbjudet sedan 1971. Om några veckor kan ämnet i magiska bli medicin i USA",
    "Du är inte avundsjuk på din vän. Du är avundsjuk på ett liv du aldrig vågat, och magiska visar vilket",
    "Harvard sparkade honom för magiska. Det värsta kom efteråt",
]


def ren(t):
    return re.sub(r"\s+", " ", t.replace("*", "").replace("\n", " ")).strip()


def ord_(t):
    return len(ren(t).split())


def tidigare_hooks(egen_fil):
    ut = []
    for f in glob.glob("slides/*/posts.json"):
        if os.path.abspath(f) == os.path.abspath(egen_fil):
            continue
        try:
            for p in json.load(open(f)):
                h = p.get("hook")
                if h:
                    ut.append((f, ren(h["rubrik"] + " " + h["under"])))
                elif p.get("slides"):
                    ut.append((f, ren(p["slides"][0])))
        except Exception:
            pass
    return ut


# Platta scenöppningar som bara beskriver något neutralt (Toni 2026-12-10: "för torra, ingen intrig, ingen polarisering").
PLATTA_OPPNINGAR = ["du ser en", "du ser ett", "du såg", "du läste", "du har läst", "du gick", "du sitter", "du står",
                    "du hör", "du kollar", "du tittar", "du minns", "vet du hur länge", "vet du vad"]

FYLLORD = {"säkert", "nog", "kanske", "också", "ju", "alltid", "aldrig"}


def oppning(rub):
    """De två första betydelsebärande orden, t.ex. "du tror" för både "Du tror att" och "Du tror säkert att"."""
    w = [x.lower().strip(",.?!") for x in ren(rub).split()]
    w = [x for x in w if x not in FYLLORD]
    return " ".join(w[:2])


def senaste_oppningar(egen_fil, antal=10):
    """Öppningarna i de senast publicerade posterna före den här dagen, i ordning."""
    ut = []
    for f in sorted(glob.glob("slides/*/posts.json")):
        if os.path.abspath(f) == os.path.abspath(egen_fil) or os.path.basename(os.path.dirname(f)).startswith("batch"):
            continue
        if os.path.basename(os.path.dirname(f)) > os.path.basename(os.path.dirname(os.path.abspath(egen_fil))):
            continue
        try:
            for p in json.load(open(f)):
                if p.get("hook"): ut.append((f, p["id"], oppning(p["hook"]["rubrik"])))
        except Exception:
            pass
    return ut[-antal:]


def kolla(pj):
    posts = json.load(open(pj)); fel = []; varn = []
    gamla = tidigare_hooks(pj)
    # VARIATION (beslut med Toni 2026-12-09, efter tre "Du tror att" i rad): samma öppning får inte förekomma
    # två gånger samma dag, och inte i någon av de tio senast publicerade posterna.
    senaste = senaste_oppningar(pj)
    sedda = {}
    for p in posts:
        h = p.get("hook")
        if not h: continue
        o = oppning(h.get("rubrik", ""))
        if o in sedda:
            fel.append(f"{p['id']}: börjar likadant som {sedda[o]} samma dag (\"{o}...\"), variera öppningen")
        sedda.setdefault(o, p["id"])
        for f, pid2, o2 in senaste:
            if o2 == o:
                fel.append(f"{p['id']}: börjar likadant som {pid2} i {f} (\"{o}...\"), en av de tio senaste posterna")
                break
    # STILMIX (V4, 2026-12-16): formen följer serien och dagen ska se varierad ut i rutnätet
    st = [p.get("stil") for p in posts if not p.get("format")]
    # FÖRBOKADE poster (t.ex. en post Toni raderat och som läggs om) räknas in i dagens stilmix
    try:
        datum = os.path.basename(os.path.dirname(os.path.abspath(pj)))
        fb = json.load(open("state.json")).get("forbokat", {}).get(datum, [])
        st += [x["stil"] for x in fb if x.get("stil")]
    except Exception:
        pass
    import rotation
    _dag = os.path.basename(os.path.dirname(os.path.abspath(pj)))
    TEST = bool(re.fullmatch(r"\d{4}-\d\d-\d\d", _dag)) and rotation.TESTSTART.isoformat() <= _dag <= rotation.TESTSLUT.isoformat()
    if TEST:      # DESIGNTESTET (Toni 2027-01-01): designen styrs av schemat, aldrig av ämnet
        _plan, _lag = rotation.testplan(_dag)
        for p in posts:
            if p.get("format"): fel.append(f"{p.get('id')}: quiz och upplev vilar under designtestet, skriv en vanlig post")
            elif p.get("tid") not in _plan: fel.append(f"{p.get('id')}: \"tid\" ska vara en av {', '.join(_plan)}")
            elif p.get("stil") != _plan[p["tid"]]: fel.append(f"{p.get('id')}: designtestet säger stil \"{_plan[p['tid']]}\" klockan {p['tid']}, inte \"{p.get('stil')}\"")
            if (p.get("amne") == "lag") != (p.get("stil") == _lag): fel.append(f"{p.get('id')}: dagens enda lagpost ska ha stil \"{_lag}\" (ämnet fördelas jämnt mellan designerna)")
    elif any(st):
        from collections import Counter
        c = Counter(x for x in st if x)
        if None in st: fel.append("alla vanliga poster ska ha \"stil\" (bild, omslag, arkiv, siffra, fraga)")
        if c["bild"] > 2: fel.append(f"{c['bild']} poster i stil bild samma dag (max 2)")
        for k in ("omslag", "siffra", "arkiv", "fraga"):
            if c[k] > 1: fel.append(f"{c[k]} poster i stil {k} samma dag (max 1)")
        if len(st) >= 4 and len(c) < 3: fel.append("färre än tre olika stilar idag, variera")
    # ÄMNE (Toni 2026-12-27, analys av 196 poster): varje dag minst en post om lagen eller svampen här, aldrig allmän psykologi
    AMNEN = ("lag", "svensk_forskning", "historia", "hjarna", "behandling", "risk", "forberedelse")
    try:
        datum = os.path.basename(os.path.dirname(os.path.abspath(pj)))
        if re.fullmatch(r"\d{4}-\d\d-\d\d", datum) and datum >= "2026-12-28":
            am = [p.get("amne") for p in posts]
            for p in posts:
                if p.get("amne") not in AMNEN:
                    fel.append(f"{p.get('id')}: fältet \"amne\" saknas eller är okänt ({p.get('amne')}). Välj ett av {', '.join(AMNEN)}. Allmän psykologi görs inte längre")
            am += [x.get("amne") for x in json.load(open("state.json")).get("forbokat", {}).get(datum, [])]
            if "lag" not in am:
                fel.append("ingen post idag har amne \"lag\" (lagen eller svampen här hemma), minst en om dagen krävs")
    except Exception as e:
        varn.append(f"ämneskollen kunde inte köras: {e}")
    # DUBBLETTER (Toni 2026-12-18): en omlagd post med samma bakgrund, titel och captionstart som en tidigare
    # post fick 32 visningar på tre timmar. TikTok straffar sådant som liknar något kontot redan publicerat.
    try:
        import glob
        egen = os.path.abspath(pj)
        tidigare = []
        rot = os.path.dirname(egen)
        while os.path.basename(rot) != "slides" and rot != "/": rot = os.path.dirname(rot)
        for f in glob.glob(os.path.join(rot, "*", "posts.json")) + glob.glob(os.path.join(rot, "*", "*", "post.json")):
            if os.path.abspath(f) == egen: continue
            try: tidigare += json.load(open(f))
            except Exception: pass
        def start(c):
            delar = [x.strip() for x in (c or "").split("\n\n") if x.strip()]
            return (delar[1] if len(delar) > 1 else (delar[0] if delar else ""))[:120].lower()
        for p in posts:
            for q in tidigare:
                if p.get("title") and p.get("title") == q.get("title"):
                    fel.append(f"{p.get('id')}: samma titel som en tidigare post ({q.get('id')}). TikTok straffar dubbletter, skriv en ny titel")
                if p.get("bakgrund") and p.get("bakgrund") == q.get("bakgrund"):
                    fel.append(f"{p.get('id')}: samma bakgrundsbild som en tidigare post ({q.get('id')}), välj en ny bild")
                if start(p.get("caption")) and start(p.get("caption")) == start(q.get("caption")):
                    fel.append(f"{p.get('id')}: captionen börjar likadant som en tidigare post ({q.get('id')}), skriv om den")
    except Exception as e:
        varn.append(f"dubblettkollen kunde inte köras: {e}")
    for p in posts:
        h = p.get("hook"); pid = p.get("id", "?")
        if not h:
            fel.append(f"{pid}: saknar hook-objekt (stämpel, rubrik, undertext)"); continue
        rub, und = ren(h.get("rubrik", "")), ren(h.get("under", ""))
        stil = p.get("stil"); fmt0 = p.get("format")
        extra = " ".join([h.get("fraga", "")] + list(h.get("svar", [])) + [h.get("rad", ""), h.get("dolt", ""), h.get("siffra", "")])
        hel = f"{rub} {und} {ren(extra)}".lower()
        if stil or fmt0:
            # V4 (Toni 2026-12-16): korta hooks som läses på en halv sekund. Du-öppning krävs inte längre.
            if not fmt0 and stil not in ("bild", "omslag", "arkiv", "siffra", "fraga", "enkel"):
                fel.append(f"{pid}: okänd stil \"{stil}\" (bild, omslag, arkiv, siffra eller fraga)")
            # HOOKFORMELN (Toni 2027-01-01): tillbaka till hela meningar som börjar i tittaren. Utseendet är oförändrat.
            ren_rub = ren(h.get("rubrik", "")).replace("&", "")
            if stil == "fraga": alltsammans = ren(h.get("fraga", "")) + " " + ren(" ".join(h.get("svar", [])))
            elif stil == "arkiv": alltsammans = ren_rub + " " + ren(h.get("rad", "")) + " " + ren(h.get("dolt", ""))
            else: alltsammans = ren(h.get("siffra", "")) + " " + ren_rub + " " + und
            n0 = ord_(alltsammans)
            if not 18 <= n0 <= 28: fel.append(f"{pid}: första sliden har {n0} ord (ska vara 18 till 28, hela meningar, se HOOKFORMELN)")
            maxr = {"omslag": 9, "arkiv": 10}.get(stil, 13)
            if stil != "fraga" and ord_(ren_rub) > maxr: fel.append(f"{pid}: rubriken har {ord_(ren_rub)} ord (max {maxr} för stil {stil})")
            if stil == "omslag" and any(len(r) > 20 for r in h.get("rubrik", "").replace("*", "").split("\n")):
                fel.append(f"{pid}: omslagets rubrik måste radbrytas med \\n, högst 20 tecken per rad")
            if not re.search(r"magisk|psykedel|psilocyb|tryff|lsd|toppis|toppslätskivling|flugsvamp|ayahuasca|dmt|mdma|narkotika|trip|rus", alltsammans.lower()):
                fel.append(f"{pid}: det kan vara vilken svamp som helst, skriv magiska svampar, psykedelisk svamp eller liknande")
            if not re.search(r"\b(du|dig|din|ditt|dina|man|någon|folk|alla|ingen|jag|svensk\w*|sverige\w*)\b", alltsammans.lower()):
                fel.append(f"{pid}: inget på första sliden rör tittaren")
            if not [u for u in p.get("kallor", []) if str(u).startswith("http")]:
                fel.append(f"{pid}: saknar \"kallor\": länkarna till originalkällorna som lästes, Granskaren öppnar dem")
            if not str(p.get("skrolltest") or "").strip():
                fel.append(f"{pid}: saknar \"skrolltest\": vad en 25-åring som aldrig sett kanalen förstår på två sekunder, och varför det rör honom eller henne")
            # Toni 2026-12-31: en mening på första sliden får aldrig bara dö, tittaren ska se att den fortsätter
            for falt in ("rubrik", "under"):
                sista = (str(h.get(falt, "")).replace("*", "").split() or [""])[-1].lower()
                if sista in ("att", "om", "och", "som", "eller", "men", "en", "ett", "sin", "sitt", "sina", "när"):
                    fel.append(f"{pid}: {falt} slutar mitt i en mening (\"{sista}\"), avsluta den eller skriv tre punkter")
            if ord_(und) > 18: fel.append(f"{pid}: undertexten har {ord_(und)} ord (max 18)")
            if stil == "siffra" and not (h.get("siffra") and len(h["siffra"]) <= 7):
                fel.append(f"{pid}: stil siffra kräver \"siffra\" på högst 7 tecken")
            if stil == "arkiv":
                for k in ("plats", "ar", "rad", "dolt", "stampeltext"):
                    if not h.get(k): fel.append(f"{pid}: stil arkiv saknar \"{k}\"")
                # Toni 2027-01-02: "vad hänger texten ihop med stämpeln? Det måste finnas en logik i den"
                if not str(h.get("stampellogik") or "").strip(): fel.append(f"{pid}: saknar \"stampellogik\": en mening om varför just den stämpeln hör till rubriken (se STÄMPELREGELN)")
                if re.fullmatch(r"[\d\s]+", str(h.get("stampeltext", "")).strip()): fel.append(f"{pid}: stämpeln är bara ett årtal, det säger inget om rubriken")
                if str(h.get("stampeltext", "")).upper() in ("INTE TESTAT", "ÖPPNAT", "ARKIV", "HEMLIGT", "DOLT"): fel.append(f"{pid}: stämpeln \"{h['stampeltext']}\" passar vad som helst, skriv vad den säger om just den här rubriken")
                if "█" in json.dumps(p, ensure_ascii=False): fel.append(f"{pid}: svarta balkar (█) är borttagna sedan 2026-12-31, skriv tre punkter")
                if ord_(h.get("dolt", "")) > 4: fel.append(f"{pid}: det dolda i arkivet är för långt (max 4 ord)")
            if stil == "fraga":
                if not h.get("fraga") or not h.get("svar"): fel.append(f"{pid}: stil fraga kräver \"fraga\" och \"svar\"")
                # skärpt 2026-12-17 efter ateisterna (25 ord på första sliden gick inte att läsa i farten)
                if ord_(h.get("fraga", "")) > 13: fel.append(f"{pid}: frågan har {ord_(h.get('fraga',''))} ord (max 13)")
                if len(h.get("svar", [])) != 1 or any(ord_(x) > 14 for x in h.get("svar", [])):
                    fel.append(f"{pid}: exakt en svarsbubbla på högst 14 ord på första sliden, resten kommer på slide 2")
        else:
            if not re.match(r"^((du|din|ditt|dina)\b|(har|vet|skulle|kan|vill|känner|minns|tror) du\b)", rub, re.I):
                fel.append(f"{pid}: rubriken börjar inte med Du/Din eller en du-fråga: \"{rub}\"")
            if ord_(rub) > 12: fel.append(f"{pid}: rubriken har {ord_(rub)} ord (max 12)")
            if ord_(und) > 16: fel.append(f"{pid}: undertexten har {ord_(und)} ord (max 16)")
            if ord_(rub) + ord_(und) > 26: fel.append(f"{pid}: hooken har {ord_(rub)+ord_(und)} ord totalt (max 25)")
        for f in FORBJUDNA:
            if f in hel: fel.append(f"{pid}: innehåller mallfrasen \"{f}\"")
        # ÄMNE (Toni 2026-12-13, efter en UPPLEV om andning utan koppling till psykedelika): varje post ska handla om
        # det kanalen står för. Hook och slides måste nämna psykedelika, svampen eller ceremonin, inte bara captionen.
        amnestext = " ".join([h.get("rubrik", ""), h.get("under", "")] + list(p.get("slides", [])[1:]) + list(p.get("steg", []))
                             + [r.get("pastaende", "") + " " + r.get("forklaring", "") for r in p.get("rundor", [])]).lower()
        AMNESORD = ["psilocyb", "psilocin", "psykedel", "svamp", "tryffel", "ceremoni", "lsd", "dmt", "ayahuasca", "mdma",
                    "meskalin", "toppslätskivling", "flugsvamp", "trip", "resan", "retreat", "ketamin", "peyote", "sklerot"]
        if not any(w in amnestext for w in AMNESORD):
            fel.append(f"{pid}: handlar inte om psykedelika, svampen eller ceremonin i hook och slides, kanalens ämne saknas")
        # BROMSORD (2026-12-14): ord som gav floppar på cirka 150 visningar
        for w in ["dos", "doser", "dosen", "droger", "drog", "drogen", "dålig tripp", "bad trip", "recept"]:
            if re.search(r"(?<![\wåäö])" + w + r"(?![\wåäö])", hel): fel.append(f"{pid}: hooken innehåller bromsordet \"{w}\"")
        # UTBILDNING (Toni 2026-12-17, efter att en gammal post sa "ska ges av utbildad personal, som en narkosläkare"):
        # Ur Eldens guider är inte formellt utbildade, de har erfarenhet. Posterna får aldrig påstå eller antyda att
        # psilocybin ska ges av utbildad eller legitimerad personal, och aldrig jämföra med narkos eller vård.
        allt = (" ".join(p.get("slides", [])) + " " + p.get("caption", "")).lower()
        for w in ["utbildad", "utbildade", "narkosläkare", "narkos", "certifierad", "certifierade", "legitimerad",
                  "legitimerade", "vårdpersonal", "professionell vägledning"]:
            if re.search(r"(?<![\wåäö])" + w + r"(?![\wåäö])", allt):
                fel.append(f"{pid}: innehåller \"{w}\". Påstå aldrig att ämnet ska ges av utbildad personal eller jämför med vård, skriv om utan det")
        # HASHTAGS (2026-12-28): TikTok tog bort #psilocybin från CIA-filmen, se taggkoll.py
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import taggkoll
        fel += [f"{pid}: {x}" for x in taggkoll.koll(p.get("caption", ""))]
        # LÄNGD OCH SLUTFRÅGA (2026-12-14): vanliga poster 5 till 6 slides, sista sliden en fråga
        fmt = p.get("format")
        if fmt == "quiz":
            if len(p.get("rundor", [])) > 3: fel.append(f"{pid}: quizet har {len(p['rundor'])} rundor (max 3)")
        elif fmt == "upplev":
            if len(p.get("steg", [])) > 3: fel.append(f"{pid}: upplev har {len(p['steg'])} steg (max 3)")
        else:
            n = len(p.get("slides", []))
            if not 5 <= n <= 6: fel.append(f"{pid}: {n} slides (ska vara 5 till 6)")
            if n and "?" not in ren(p["slides"][-1])[-3:]: fel.append(f"{pid}: sista sliden är ingen fråga till tittaren")
        # SERIENUMMER (2026-12-14): stämpeln ska ha löpnummer, till exempel "MYT #4"
        if not re.search(r"#\d+$", h.get("stampel", "")): fel.append(f"{pid}: stämpeln saknar serienummer (t.ex. \"MYT #4\")")
        for t in (h.get("rubrik", ""), h.get("under", "")):
            if t.count("*") % 2: fel.append(f"{pid}: udda antal * i \"{t}\", markeringen blir fel")
            if re.search(r"\*[^*]+\*[.,!?:;]", t): fel.append(f"{pid}: skiljetecken efter avslutande * i \"{t}\", skriv *ord.* i stället för *ord*.")
        for f in PLATTA_OPPNINGAR:
            if rub.lower().startswith(f): fel.append(f"{pid}: platt scenöppning (\"{f}...\"), rubriken måste själv ha spänning")
        # SPÄNNING (2026-12-10): varje hook ska ha ett ärligt självbetyg på stoppkraft, minst 8 av 10, med motivering
        hb = p.get("hookbetyg") or {}
        if not isinstance(hb.get("stopp"), (int, float)) or not hb.get("varfor"):
            fel.append(f"{pid}: saknar hookbetyg {{\"stopp\": 1-10, \"varfor\": \"...\"}}")
        elif hb["stopp"] < 8:
            fel.append(f"{pid}: hookbetyget är {hb['stopp']}/10, skriv om tills den är minst 8")
        for e in EXEMPEL:
            r = difflib.SequenceMatcher(None, hel, e.lower()).ratio()
            if r > 0.7: fel.append(f"{pid}: för lik ett exempel i PIPELINE.md ({r:.0%}), skriv en egen hook")
        for f, g in gamla:
            r = difflib.SequenceMatcher(None, hel, g.lower()).ratio()
            if r > 0.65: fel.append(f"{pid}: för lik en tidigare hook i {f} ({r:.0%}): \"{g[:70]}\"")
        # okända namn: versalord mitt i meningen som inte finns i listan över kända namn (bara varning)
        kanda = {"Sverige", "Sveriges", "FN", "Karolinska", "Läkemedelsverket", "Holland", "Nederländerna", "Europa",
                 "USA", "Tullverket", "Systembolaget", "Norge", "Danmark", "Finland", "London", "Stockholm", "Göteborg",
                 "Malmö", "Uppsala", "Lund", "EU", "Amerika", "Mexiko", "Kanada", "Australien", "Tyskland", "Schweiz",
                 "Spanien", "Gud", "Ur", "Elden"}
        for mening in re.split(r"[.!?]\s+", f"{rub}. {und}"):
            for w in mening.split()[1:]:
                w2 = re.sub(r"[^\wåäöÅÄÖ-]", "", w)
                if w2[:1].isupper() and w2 not in kanda and not w2.isdigit():
                    varn.append(f"{pid}: \"{w2}\" kan vara ett okänt namn, kontrollera")
    # ROTATION (2026-12-17): stilen ska ligga på den tid rotation.py anger (varning, inte stopp,
    # eftersom quiz, upplev och förbokade poster får flytta på planen)
    try:
        import rotation
        datum = os.path.basename(os.path.dirname(os.path.abspath(pj)))
        pl = rotation.plan(datum)
        for p in posts:
            st, t = p.get("stil"), p.get("tid")
            if st in ("omslag", "fraga") and t and pl.get(t) != st:
                rätt = [k for k, v in pl.items() if v == st]
                varn.append(f"{p.get('id')}: stil {st} ligger {t}, rotationen säger {rätt[0] if rätt else '?'}. Okej bara om quiz, upplev eller en förbokad post tar den tiden.")
    except Exception as e:
        varn.append(f"rotationskollen kunde inte köras: {e}")
    return fel, varn


if __name__ == "__main__":
    fel, varn = kolla(sys.argv[1])
    for v in varn: print("VARNING", v)
    for f in fel: print("FEL", f)
    print("HOOKKONTROLL:", "GODKÄND" if not fel else f"STOPPAD ({len(fel)} fel)")
    sys.exit(1 if fel else 0)
