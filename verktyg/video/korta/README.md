# Dagens korta 2D-klipp

Beslut av Toni 2026-12-30: ett videoklipp om dagen i samma enkla stil som 1997-klippet, tillsammans med tre karuseller. Klippets tid roterar (`python3 verktyg/rotation.py <datum>`). Han vill att klippen maxas: förbättra dem hela tiden efter statistiken.

## PAUSAT 2 JANUARI 2027 (Toni, gäller före ALLT annat i filen)
Gör INGET klipp och boka inget. Toni underkände stilen ("katastrof", "AI-slop"): det gick för snabbt, var rörigt, saknade röd tråd och det ambienta ljudet passade inte en berättelse om människor. Ett nytt sätt tas fram i Content-chatten: fem stilar skickades till Toni 2 januari och reglerna står i `verktyg/video/REGI.md`, men han har inte valt än. Så länge det här avsnittet står kvar: avsluta körningen direkt med en mening till Toni om att klippen är pausade. kort_butiken, kort_bruket, kort_pillren och kort_frukosten ligger som utkast i Zernio och ska inte bokas om.

## LÅST TILL OCH MED 27 JANUARI 2027 (Toni 2026-12-31, gäller före resten av filen)
Klippen görs på samma sätt hela perioden: samma stil, längd, tempo, musikstil och uppbyggnad. Bara ämne, bilder, gång och tema varierar. Steg 2 är bara loggning, siffrorna styr inte nästa klipp. Rätta fel, men bygg inte om formatet. Rapporten till Toni är filmen, hooken och när den går ut, ingen statistik.

## Körningen, steg för steg
1. `bash verktyg/video/korta/setup.sh`. Läs PIPELINE.md (innehållsreglerna gäller även klippen), logg.md (senaste veckan), `state.json` under `forbokat` och den här filen.
2. Läs statistiken i Zernio för alla publicerade klipp (`retentionCurve`, `completionRate`, `follows`). Skriv en rad i logg.md: kvar efter 1, 3 och 10 sekunder, såg klart, följare, tid på dagen. Mål: över 56 procent kvar efter 3 sekunder (medianen på TikTok). 1997-klippet hade 49, CIA-filmen 30. Låt siffrorna styra nästa klipp.
3. Hitta första dagen från och med i morgon, högst fyra dagar fram, som saknar video i `forbokat`. Finns ingen lucka: gör inget klipp, rapportera kort. Gör ETT klipp per körning.
4. Välj ämne ur listan nedan eller ett nytt av samma sort: svensk lag, historia med en människa i, en krock som går att RITA. Aldrig samma händelse som en karusell de senaste sju dagarna. Fakta: öppna originalkällan och läs den. Bara det som står där får vara med. Klipp om lagen säger alltid att svampen är narkotika i Sverige och visar aldrig hur man hittar, plockar, odlar, köper, tillreder eller tar den.
5. Skriv manus: hook, 3 till 5 scener, en fråga. Högst sju ord per textblock.
6. Skriv `verktyg/video/korta/<namn>.py` med `class Klipp(Film)`. Utgå från flugsvamp.py, friad.py och butiken.py, återanvänd sakerna i motor.py och rita nya saker när ämnet kräver det. Kontrollera stillbilder: `python3 <namn>.py prov.jpg 0,0.5,1.05,...` (minst 20 tider, även mitt i övergångarna) och TITTA på dem.
7. Rendera `python3 <namn>.py videor/kort_<namn>.mp4` (kör från korta/, ange full sökväg). Komprimera hårt på prov (`-b:v 1300k`) och titta på rutor ur det. Mät ljudet: toppen under -1 dB.
8. Bildtext i `videor/texter/kort_<namn>.txt`: emoji och titel, kort fördjupning, fråga, Källa, fem hashtags. Kör `python3 verktyg/taggkoll.py <fil>`. Utan godkänt bokas inget.
8b. GRANSKAREN (Toni 2027-01-02, obligatorisk): en ny agent granskar hela klippet innan det bokas, fakta mot originalkällan, hooken, logiken, språket, bilderna, reglerna och bildtexten. Följ avsnittet Videoklippen i `verktyg/granskaren.md`. Fel rättas, högst två omgångar.
9. Commit och push, vänta 45 sekunder, kontrollera att raw-länken svarar 200. Boka med `posts_create_post`: media_items typ video, tiktok_settings som i de tidigare klippen (mediaType video, allowDuet, allowStitch, allowComment, PUBLIC_TO_EVERYONE, videoCoverTimestampMs på en ruta där hela hooken syns), tid från rotation.py, external_id och idempotency_key `<datum>_kort_<namn>`. Lägg in i `forbokat` med `"typ": "video"` och `"amne"`.
10. Skicka filmen till Toni med SendUserFile och skriv när den går ut, så att han kan stoppa den i tid. Håller klippet inte måttet: boka inget, skriv vad som är fel.

## Regler för klippen
- 13 till 15 sekunder, 60 bilder per sekund, scenbyten och slag ligger på jämna halvsekunder.
- Ruta 0 visar ett färdigt påstående och en färdig bild. Inget tonas in. Vändningen SMÄLLER vid 1,0 s, för folk sveper oftast vid 1,2 till 1,3 s.
- En sak i mitten (OX, OY). Nästa scen landar där blicken redan är. Text överst, aldrig något bakom den som stör. Nederkanten hålls tom för TikToks text.
- Något nytt var 2 till 3 sekund, ingen scen över 3 sekunder. Slutet går ihop med början.
- Sista scenen är en fråga som går att svara på med ett ord eller en åsikt.
- Slät toning, inget korn (kornet blev brus på TikTok). Inga ovala flikar. Inga kända figurer eller varumärken. Ingen AI-röst.
- Alla rader i samma block lika stora om det går, inga bindestreck eller tankstreck, inga punkter i slutet.
- Ljud (Toni 2027-01-02, ersätter groove-musiken som kändes orytmisk, digital och AI-gjord): bara ambient ljud som i den allra första videon. `ambient.py`, stil "original", läggs på automatiskt av motor.py. Ingen takt, inga trummor, ingen melodi. Fem andra ambienta stilar finns (skog, skalar, djup, orgel, eld) men används bara om Toni väljer dem. GANG, TEMA och SKALA behövs inte längre. Klippen klipps fortfarande på samma tider som förut.
- Hooken får inte likna de fem senaste klippens. Variera miljö och färg i `Varld`.
- Om riskerna: skriv vad som händer i kroppen, inte bara ordet giftig (Toni 2026-12-30).

## Klippidéer (fakta redan lästa i originalkälla av pipelinen, läs om källan innan du använder dem)
- 2014: han hade 828 gram rotbark med DMT och dömdes inte för innehavet (Högsta domstolen NJA 2014 s. 259, slides/2026-12-28 p2_friad)
- Svampen som låg under på valnatten och vann på morgonen, Denver 2019 (slides/2026-12-30 p1_valnatten)
- Hofmann gav svampceremonins mästare ett piller i stället för svampen (slides/2026-12-29 p2_quizhistoria)
- Rubriken Wasson inte ville ha: Magic Mushroom, 1957 (slides/2026-12-20 p4_namnet)
- Sju svampar som startade Harvards skandal (slides/2026-12-20 p2_cuernavaca)
- Psilocybin testades i Sverige långt före förbudet (slides/2026-12-15 p1_svenskarna)
- Den falska svampresan: 33 studenter, tomma piller (slides/2026-12-31 p1_falskapillret, tidigast 8 januari)
- GJORT (kort_bruket, 3 jan): Eget bruk blev brottsligt 1988
- GJORT (kort_pillren, 4 jan): Svampens ämne blev rosa piller på ett läkemedelsbolag
- GJORT (kort_frukosten, 5 jan): Han trodde att det var vanlig svamp, London 1799
