# Ur Elden contentmaskin, daglig körning

Den här filen är hela manualen för den dagliga körningen. Följ den steg för steg. Allt svar till Toni skrivs på svenska och börjar med "Toni,".

## Fasta uppgifter
- TikTok-konto: @urelden.se
- Publicering sker via Zernio (anslutningen Zernio), INTE Buffer. TikTok-konto i Zernio: accountId 6b118d0f942eac9e092f97b5 (urelden.se). Zernio används för att TikTok då lägger på musik automatiskt (autoAddMusic), vilket Toni kräver på varje post. Buffer (org 6b059f460a48d91fcb19a9c6) används inte längre för nya poster.
- Metricool: brandId 8333391 (bara statistik och analys, aldrig publicering).
- Publiceringsfrekvens (beslut med Toni 2026-12-05, efter att räckvidden rasade när kontot gick från cirka 2 till 5 till 9 poster om dagen): frekvensen styrs av `frekvens.json` (`{"niva": 3, "sedan": "ÅÅÅÅ-MM-DD"}`). Nivåer och tider (svensk tid):
  - nivå 3: 11:00, 17:30, 20:00
  - nivå 4: 11:00, 15:00, 17:30, 20:00
  - nivå 5: 09:00, 11:00, 15:00, 17:30, 20:00
  Tidsrotationen (schema A, B, C) är pausad tills kontot ligger stabilt på nivå 5.
- Upp- och nedtrappning (kolla varje kväll): räkna snittvisningar efter cirka ett dygn för posterna de tre senaste publiceringsdagarna, och andelen nya tittare (Zernio analytics_get_analytics, `audienceTypes.newViewer`).
  - Upp ett steg (max 5) när minst 7 dagar gått sedan `sedan` OCH snittet är minst 400 visningar OCH nya tittare är över 0. Skriv ny nivå och dagens datum i `frekvens.json` och berätta det i rapporten.
  - Ner ett steg (min 3) om snittet de tre senaste dagarna ligger under 150. Skriv det i `frekvens.json` och rapporten.
  - Varje kväll: skriv en rad per post i `logg.md` (datum, tid, titel, visningar efter cirka ett dygn, andel nya tittare, andel För dig).
  - Varje kväll: logga också kontots totala följarantal (i första hand Metricool brandId 8333391, metrik TKEV07 följare och TKEV08 nya följare, som är mer aktuell än Zernio accounts_get_follower_stats) och följare per post (`follows` i analytics_get_analytics). Följare och profilbesök väger tyngre än visningar, eftersom målet är människor som stannar kvar och går vidare till Signal-gruppen. Om en post ger få visningar men många följare, skriv det i rapporten och låt det styra ämnesvalet. Ange alltid vilken designversion posten hade (se designloggen i logg.md) när resultat jämförs, så att designändringar inte blandas ihop med ämne och tidpunkt.
- Radera eller lägg aldrig om publicerade poster. Om något är fel i en publicerad post: berätta för Toni, gör ingenting själv.
- Bildadress för Buffer: https://raw.githubusercontent.com/infourelden/urelden-content/main/<sökväg>

## Steg för steg
1. Klona eller uppdatera repot infourelden/urelden-content och arbeta i dess rot. Installera Pillow vid behov (`pip install pillow --break-system-packages`).
2. Läs `frekvens.json` och avgör först om nivån ska ändras (se ovan). Ta fram morgondagens tider för nivån och kolla i Zernio (posts_list med status scheduled) vilka som redan är bokade, även poster som flyttats dit från en tidigare dag. Skriv bara så många nya poster som behövs för att fylla de tomma tiderna. Är alla bokade, skriv inga nya.
3. Hämta statistik från Metricool för de senaste 14 dagarna (getAnalyticsDataByMetrics med TKPO01, TKPO05, TKPO07, TKPO08, TKPO09, TKPO10). Notera vad som gick bäst och sämst och låt det styra ämnesvalet. Skriv en kort rad om lärdomen i `logg.md`.
4. Läs `amnen.md` så att inget ämne upprepas. Välj nya ämnen enligt reglerna nedan.
5. Researcha varje post i originalkällor (studien, myndigheten, lagtexten) med WebSearch och WebFetch. Inga siffror från minnet. Faktakontrollen skrivs aldrig ut i posterna.
6. Skriv posterna i `slides/<datum>/posts.json` (datum = publiceringsdagen, ÅÅÅÅ-MM-DD). Format per post: `{"id": "kort_namn", "hook": {"stampel": "MYT", "rubrik": "...", "under": "...", "siffra": "130 000"}, "slides": [...], "title": "emoji + titel", "caption": "brödtext\n\nCTA\n\nKälla: ...\n\n#hashtags"}`. `slides[0]` är rubrik och undertext ihopskrivna (för loggen). Sliden renderas från `hook`. `siffra` är valfri, se förstaslide-reglerna. Markera nyckelord med `*ord*` eller `*flera ord*`, radbrytning inom en slide med `\n`.
7. Bakgrunder väljs automatiskt i ordning från `bakgrundsordning.json` (färgkapitel med svampbilder i diagonalt mönster för ett snyggt rutnät på profilen). Slumpa inte och ändra inte ordningen. Rendera: `python3 verktyg/rendera.py slides/<datum>/posts.json`. Titta på minst första och sista sliden i varje post (Read på jpg) och kontrollera att texten ryms och kortet är centrerat.
8. Commit och push (`git -c push.negotiate=true push origin HEAD:main`). Kontrollera att en bild-URL svarar 200.
9. Skapa posterna i Zernio: hitta verktyget med search_tools och kör `posts_create_post` via call_tool med:
   - `content`: titeln (emoji + titel, max 90 tecken). TikTok visar den som rubrik.
   - `media_items`: alla slides i ordning, `{"type":"image","url":"<raw-URL>"}`.
   - `platforms`: `[{"platform":"tiktok","accountId":"6b118d0f942eac9e092f97b5"}]`
   - `scheduled_for`: t.ex. `2026-12-04T10:00:00+01:00`, och `timezone`: `Europe/Stockholm`
   - `tiktok_settings`: `{"privacyLevel":"PUBLIC_TO_EVERYONE","allowComment":true,"mediaType":"photo","photoCoverIndex":0,"autoAddMusic":true,"contentPreviewConfirmed":true,"expressConsentGiven":true,"description":"<caption>"}`. autoAddMusic ska ALLTID vara true.
   - `description` = captionen utan titelraden. Mellan blocken (brödtext, CTA, Källa, hashtags) ska det vara ett tomt stycke. TikToks API tar bort vanliga radbrytningar (\n och \r\n), så skriv i stället två tecken U+2028 (LINE SEPARATOR) mellan blocken, alltså "\u2028\u2028" där det annars skulle stå "\n\n". Testat 2026-12-03 och bekräftat av Toni att det ger styckesavstånd i appen. Använd aldrig \n eller ⠀ i description. Det här är viktigt för Toni.
   - Bygg strängen i Python, till exempel `desc = "\u2028\u2028".join(block)` och skicka den med `json.dumps(..., ensure_ascii=True)`, så att tecknet inte försvinner på vägen.
   - `external_id`: `<datum>/<id>` och `idempotency_key`: `urelden-<datum>-<id>` så att en omkörning inte dubbelpostar.
10. När en post ligger i kön: flytta bakgrunden från `reserverade` till `anvanda` i `state.json`, kör `git rm bakgrunder/<fil>`, lägg till posten under `publicerat` och ämnet i `amnen.md`. Commit och push.
11. Om färre än 25 bakgrunder återstår i `bakgrunder/`, säg det till Toni i slutrapporten. Påminn honom samtidigt om att nästa omgång bilder ska innehålla breda landskapsfoton (horisont, sjö, trädrad, helst minst 4320 pixlar breda eller panoramor) för panoramakarusellen.
12. Första dagen i varje månad: om repot närmar sig 1 GB, säg till Toni att historiken bör rensas. Rensa den aldrig själv utan hans ja.
13. Avsluta med en kort rapport till Toni: vilka poster som ligger i kön med tid och titel, aktuell frekvensnivå, en mening om vad statistiken visar, och eventuella problem.

Om något steg misslyckas (Buffer, GitHub, Metricool): publicera ingenting halvfärdigt, beskriv felet i rapporten.

## Interaktiva format (beslut med Toni 2026-12-06)
Två format som får tittaren att göra något, inte bara läsa. Renderaren sköter designen när posten har `"format": "quiz"` eller `"format": "upplev"`. Fältet `slides` fylls i automatiskt.
- Veckoschema (publiceringsdagens veckodag): tisdag och fredag är en av dagens poster ett QUIZ, publicerat 17:30. Söndag är en av dagens poster en UPPLEV, publicerad 20:00. Övriga poster som vanligt.
- QUIZ (myt eller fakta), format: `{"id", "format": "quiz", "hook": {"stampel": "QUIZ", "rubrik": "Myt eller fakta? 5 påståenden om *psilocybin*", "under": "Gissa innan du swipear och räkna dina rätt"}, "rundor": [{"pastaende": "...", "svar": "MYT" eller "FAKTA", "forklaring": "..."}], "avslut": "Hur många fick du rätt?\n*Skriv 3/5 i kommentarerna*\nUtmana någon som tror att den kan allt om svamp", "title", "caption"}`.
  - 5 rundor. Blanda MYT och FAKTA, minst 2 av varje och inte i ett förutsägbart mönster.
  - Påstående max 12 ord, förklaring max 16 ord med ett markerat nyckelord. Varje påstående faktakollas i originalkälla, och alla källor står på Källa-raden i captionen.
  - Rubriken kan varieras med tema, till exempel "Myt eller fakta? 5 påståenden om svensk lag". Inga påståenden om dosering, köp eller var man får tag i något.
- UPPLEV (guidad mikroövning), format: `{"id", "format": "upplev", "hook": {"stampel": "UPPLEV", "rubrik": "Gör den här med mig. Den tar *40 sekunder*", "under": "..."}, "steg": ["...", "..."], "avslut": "Vilket *ord* beskriver vad du kände?\nSkriv det i kommentarerna", "title", "caption"}`.
  - 3 till 4 steg. Varje steg är en enkel handling och slutar med att man swipear när den är gjord. Bakgrunden går automatiskt från mörk till ljus.
  - Bara trygga övningar för alla: lugn andning med längre utandning, uppmärksamhet i kroppen, sinnena, en fråga att stanna i. Aldrig hålla andan, snabbandning, fasta eller något som kan ge yrsel.
  - Påstå aldrig något om hur Ur Eldens förberedelse eller ceremonier går till utöver de tre faserna. Sådana formuleringar ska Toni godkänna först.
  - Captionen förklarar kort varför övningen fungerar, med källa. UPPLEV räknas som dagens Inifrån-post och får ha urelden.se som CTA.

## Innehållsregler (Sverigeformeln)
- Kanalen är Sveriges största info- och nyhetskanal om psilocybin. Den är en tratt till Ur Eldens retreats men får inte vara säljande i varje post.
- Fem kategorier som roteras så att alla förekommer jämnt över dagarna (kolla de senaste dagarna i `amnen.md`): en nyhet, en historia eller kultur, en "vad det faktiskt är" eller "vad som händer inuti", en trygghet och sanning (risker, myter), och en lågmält säljande Inifrån Ur Elden. Inifrån högst en gång per dag och högst var femte post. urelden.se nämns bara i Inifrån-posten. Minst hälften utgår från tittarens eget liv.
- Hook (slide 1): MAX 25 ord, gärna två korta meningar. Mening ett börjar med "Du" och en vardaglig tro, handling eller känsla som tittaren känner igen. Mening två krockar med ett konkret, överraskande faktum (gärna svenskt). Ordet psilocybin står i hooken. Hooken ger aldrig hela svaret men måste innehålla en konkret detalj (en siffra, ett tydligt påstående), inte bara "forskare såg något". Inga namn som en vanlig svensk inte känner igen i hooken: inga forskare, inga tidskrifter (Nature, PLoS), inga organisationer som Usona, Norrsken eller INCB. Kända namn som Karolinska, FN, Läkemedelsverket och Sverige går bra. Hooken får vara skarp, så länge det riktiga framkommer i posten.
- FÖRSTASLIDE-DESIGN (beslut med Toni 2026-12-05): första sliden byggs av `hook` i posts.json och renderas med stor fet rubrik, mindre grå undertext, en röd stämpel överst och skarpare bakgrund. Kortet är helt ogenomskinligt (100 %) på första sliden och frostat glas med 72 % vit slöja på resten (beslut 2026-12-06). Det sköts av renderaren, ändra inte.
  - `rubrik`: mening ett i hooken, max 10 ord. Börjar med "Du". Psilocybin markerat med `*psilocybin*` i rubriken eller undertexten.
  - `under`: mening två med den konkreta krocken, max 16 ord. Inga `*` här om inte psilocybin står här.
  - `stampel`: alltid med, ett ord i versaler som säger vad posten är: NYHET, MYT, SVERIGE, HISTORIA, FORSKNING, HJÄRNAN eller INIFRÅN. Variera dem.
  - `siffra` (variant C): bara när en enskild, slående siffra är själva kärnan i posten, högst en post av tre och aldrig två dagar i rad. Rubriken skrivs då så att den läses direkt efter siffran.
- INNEHÅLLSKONTROLL före rendering (obligatorisk): sök igenom slides och caption efter utbildad, utbildade, legitimerad, läkare, narkos, vårdpersonal, sjukhus och klinik. Varje träff som kan kopplas till vem som ska ge psilocybin eller till Ur Elden skrivs om (se ALDRIG utbildning ovan).
- HOOKKONTROLL före rendering (obligatorisk): räkna orden i varje hook med Python (ta bort *). Över 25 ord, okänt namn, saknad konkret detalj eller ingen tydlig krock betyder att hooken skrivs om. Läs dem högt i huvudet: skulle du sluta scrolla? Om inte, skriv om. Exempel på bra hooks: "Du har säkert hört att *psilocybin* kan göra dig psykotisk för livet. Forskare gick igenom 130 000 människors svar och såg inget sådant samband" och "Du tror säkert att FN förbjöd svamparna med *psilocybin.* Det gjorde de aldrig, och ändå nämner svensk lag svampen vid namn". Kontots bästa poster hittills (900+ visningar) var Karolinska-studien, Danmark-skandalen och intention.
- Svensk förankring slår amerikanska studier. Lagparadoxer och svenska auktoriteter presterar bäst. Lägst presterar varför-frågor, okända personer först, teasers utan innehåll, forskare som huvudperson, abstrakta inre övningar och diagnosspecifika poster.
- Slides: 4 till 9 st, varierat mellan korta och långa. Talat språk, korta meningar, en takeaway per post. Starkaste beviset på slide 2. Ingen slide får vara överflödig, upprepa något eller bara vara en reservation. Inga punkter i slutet av meningar på slides. Varannan post slutar med en fråga, de andra med en fristående punchline. Berättelseposter har en huvudperson och kronologisk röd tråd.
- Led med det starka resultatet, aldrig med det svaga. Posterna ska inte få tittaren att tro att forskningen är osäker, men ljug aldrig. Risker vävs in som korta bisatser.
- Inga friskrivningar som "det här är forskning, inget Ur Elden gör" på slides eller i caption.
- Caption: titel (max fem ord plus emoji, inga kommatecken, aldrig ordet "och", skriv & i stället, sökordet psilocybin gärna med), sedan brödtext i ett stycke som är en djupdykning och aldrig upprepar slidesen, sedan CTA, sedan "Källa:", sedan hashtags.
- CTA varieras: kommentera, dela, spara, följ, och urelden.se bara i Inifrån-posten. Inga konstlade CTA:er.
- Hashtags: alltid fem: #psykedeliskforskning #neurovetenskap #personligutveckling plus två ämnesvisa som hör till nischen. FÖRBJUDNA hashtags (Toni testade 2026-12-06: #psilocybin fungerar när man lägger upp i appen, men när den skickas via API:t blir den inte klickbar, till skillnad från de andra hashtaggarna. Den gör alltså ingen nytta från oss, och samma sak antas gälla andra substansnamn): inga hashtags med namn på substanser eller svampar, alltså aldrig #psilocybin, #psilocin, #magiskasvampar, #magiskatryfflar, #svamp, #tryffel, #lsd, #mdma eller liknande. De två sista platserna (beslut med Toni 2026-12-07): plats 4 är en publiktagg som når svenskar intresserade av välmående, roterad mellan #mentalhälsa, #psykiskhälsa, #välmående, #självutveckling och #psykologi. Plats 5 är en ämnestagg för just posten, till exempel #psykedeliskterapi, #psykedeliskhistoria, #hjärnan, #vetenskap, #historia, #setandsetting, #intention, #andning (UPPLEV) eller ämnets eget område (#veteraner, #cancerforskning). Ordet psilocybin får gärna stå i titel och brödtext, bara inte som hashtag.
- Språk: aldrig tankstreck eller em-dash, aldrig "hen", aldrig ordet "psykolog" om Ur Elden (säg guider), aldrig "trasig", undvik "kombination". Svenska bindestreck som krävs av grammatiken skrivs om i stället för att strykas. Skriv "idag" i ett ord. Inga emojis på slides (typsnittet saknar dem), bara i caption och titel.
- Ur Elden: lagliga tryffelceremonier i Nederländerna med förberedelse i Sverige och integration efteråt, tre faser: Förberedd, Prövad, Förvandlad. Öppet för alla. Lova aldrig att bota sjukdomar.
- ALDRIG utbildning eller vårdkoppling (beslut med Toni 2026-12-05): skriv aldrig, varken rakt ut eller underförstått, att psilocybin ska ges av utbildad personal, läkare eller vårdpersonal, och jämför aldrig med narkosläkare, sjukhus eller klinik. Ur Eldens guider har lång erfarenhet men är inte utbildade, och verksamheten bygger på förtroende. Ett sådant påstående får det att låta som att bara utbildade borde göra det, och det slår mot Ur Elden. Om en studie eller myndighet nämner utbildad personal, skriv det inte på slides och dra aldrig den slutsatsen i captionen. Lyft i stället erfarenhet, förberedelse, trygghet i rummet, guider som finns där hela vägen och integration efteråt. Påstå heller aldrig motsatsen. Det här gäller alla poster, inte bara Inifrån. (Fel som hände: posten "Förberedd Prövad Förvandlad" 4 dec, slide 3, "Ämnet ska ges av utbildad personal, ungefär som när en narkosläkare söver dig".)
- Ge aldrig doseringsråd.

## Planerat: panoramakarusell (beslut med Toni 2026-12-06)
Ett enda brett foto delas över alla slides så att bilden fortsätter sömlöst när man swipear. Startas först när de nuvarande bakgrunderna är slut och Toni har lagt in nya, breda bilder. Används då på poster med 4 till 5 slides när fotot passar. Mockup och kod finns i `verktyg/framtida/panorama_och_penna_mockup.py`. Bygg inte in det i den dagliga körningen förrän Toni har lagt in de nya bilderna.
