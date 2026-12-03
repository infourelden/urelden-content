# Ur Elden contentmaskin, daglig körning

Den här filen är hela manualen för den dagliga körningen. Följ den steg för steg. Allt svar till Toni skrivs på svenska och börjar med "Toni,".

## Fasta uppgifter
- TikTok-konto: @urelden.se
- Publicering sker via Zernio (anslutningen Zernio), INTE Buffer. TikTok-konto i Zernio: accountId 6b118d0f942eac9e092f97b5 (urelden.se). Zernio används för att TikTok då lägger på musik automatiskt (autoAddMusic), vilket Toni kräver på varje post. Buffer (org 6b059f460a48d91fcb19a9c6) används inte längre för nya poster.
- Metricool: brandId 8333391 (bara statistik och analys, aldrig publicering).
- Publiceringstider: vi UTFORSKAR vilka tider målgruppen är vaken och aktiv. Fem poster per dag, jämnt utspridda över dagen, enligt tre scheman som roteras dag för dag (räkna (dagens nummer i året) modulo 3 för publiceringsdagen):
  - 0 = schema A: 08:00, 11:00, 14:00, 17:00, 20:00
  - 1 = schema B: 09:00, 12:00, 15:00, 18:00, 21:00
  - 2 = schema C: 07:30, 10:30, 13:30, 16:30, 19:30
  Använd `python3 -c "import datetime;d=datetime.date(ÅÅÅÅ,MM,DD);print(d.timetuple().tm_yday%3)"` för publiceringsdagen. Varje kväll: hämta visningar per post från Metricool, notera publiceringstimmen och skriv en rad i `logg.md` (tid, titel, visningar efter cirka ett dygn). Efter tre veckor (från 2026-12-04): räkna ut snittvisningar per timme, föreslå för Toni ett fast schema med de fem bästa timmarna och vänta på hans ja innan du byter.
- Bildadress för Buffer: https://raw.githubusercontent.com/infourelden/urelden-content/main/<sökväg>

## Steg för steg
1. Klona eller uppdatera repot infourelden/urelden-content och arbeta i dess rot. Installera Pillow vid behov (`pip install pillow --break-system-packages`).
2. Räkna ut morgondagens schema (A, B eller C ovan) och kolla i Zernio (posts_list med status scheduled) vilka av de fem tiderna som redan är bokade. Fyll bara de tomma.
3. Hämta statistik från Metricool för de senaste 14 dagarna (getAnalyticsDataByMetrics med TKPO01, TKPO05, TKPO07, TKPO08, TKPO09, TKPO10). Notera vad som gick bäst och sämst och låt det styra ämnesvalet. Skriv en kort rad om lärdomen i `logg.md`.
4. Läs `amnen.md` så att inget ämne upprepas. Välj nya ämnen enligt reglerna nedan.
5. Researcha varje post i originalkällor (studien, myndigheten, lagtexten) med WebSearch och WebFetch. Inga siffror från minnet. Faktakontrollen skrivs aldrig ut i posterna.
6. Skriv posterna i `slides/<datum>/posts.json` (datum = publiceringsdagen, ÅÅÅÅ-MM-DD). Format per post: `{"id": "kort_namn", "slides": [...], "title": "emoji + titel", "caption": "brödtext\n\nCTA\n\nKälla: ...\n\n#hashtags"}`. Markera nyckelord med `*ord*` eller `*flera ord*`, radbrytning inom en slide med `\n`.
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
11. Om färre än 25 bakgrunder återstår i `bakgrunder/`, säg det till Toni i slutrapporten.
12. Första dagen i varje månad: om repot närmar sig 1 GB, säg till Toni att historiken bör rensas. Rensa den aldrig själv utan hans ja.
13. Avsluta med en kort rapport till Toni: vilka fem poster som ligger i kön med tid och titel, en mening om vad statistiken visar, och eventuella problem.

Om något steg misslyckas (Buffer, GitHub, Metricool): publicera ingenting halvfärdigt, beskriv felet i rapporten.

## Innehållsregler (Sverigeformeln)
- Kanalen är Sveriges största info- och nyhetskanal om psilocybin. Den är en tratt till Ur Eldens retreats men får inte vara säljande i varje post.
- Fem poster per dag med blandning: en nyhet, en historia eller kultur, en "vad det faktiskt är" eller "vad som händer inuti", en trygghet och sanning (risker, myter), och en lågmält säljande Inifrån Ur Elden. urelden.se nämns bara i Inifrån-posten. Minst hälften utgår från tittarens eget liv.
- Hook (slide 1): en hel mening på 20 till 28 ord. Börjar med "Du" och en konkret vardagshandling eller känsla, krockar med ett överraskande svenskt faktum (svensk lag, svenska läkare, svensk historia, svensk studie, svenska institutioner) och lovar svaret sist. Ordet psilocybin står i hooken. Hooken ger aldrig svaret. Den får vara skarp, så länge det riktiga framkommer i posten.
- Svensk förankring slår amerikanska studier. Lagparadoxer och svenska auktoriteter presterar bäst. Lägst presterar varför-frågor, okända personer först, teasers utan innehåll, forskare som huvudperson, abstrakta inre övningar och diagnosspecifika poster.
- Slides: 4 till 9 st, varierat mellan korta och långa. Talat språk, korta meningar, en takeaway per post. Starkaste beviset på slide 2. Ingen slide får vara överflödig, upprepa något eller bara vara en reservation. Inga punkter i slutet av meningar på slides. Varannan post slutar med en fråga, de andra med en fristående punchline. Berättelseposter har en huvudperson och kronologisk röd tråd.
- Led med det starka resultatet, aldrig med det svaga. Posterna ska inte få tittaren att tro att forskningen är osäker, men ljug aldrig. Risker vävs in som korta bisatser.
- Inga friskrivningar som "det här är forskning, inget Ur Elden gör" på slides eller i caption.
- Caption: titel (max fem ord plus emoji, inga kommatecken, aldrig ordet "och", skriv & i stället, sökordet psilocybin gärna med), sedan brödtext i ett stycke som är en djupdykning och aldrig upprepar slidesen, sedan CTA, sedan "Källa:", sedan hashtags.
- CTA varieras: kommentera, dela, spara, följ, och urelden.se bara i Inifrån-posten. Inga konstlade CTA:er.
- Hashtags: alltid fem: #psykedeliskforskning #neurovetenskap #personligutveckling plus två ämnesvisa som hör till nischen.
- Språk: aldrig tankstreck eller em-dash, aldrig "hen", aldrig ordet "psykolog" om Ur Elden (säg guider), aldrig "trasig", undvik "kombination". Svenska bindestreck som krävs av grammatiken skrivs om i stället för att strykas. Skriv "idag" i ett ord. Inga emojis på slides (typsnittet saknar dem), bara i caption och titel.
- Ur Elden: lagliga tryffelceremonier i Nederländerna med förberedelse i Sverige och integration efteråt, tre faser: Förberedd, Prövad, Förvandlad. Öppet för alla. Lova aldrig att bota sjukdomar.
- Ge aldrig doseringsråd.
