# Regiboken (Toni 2027-01-02)
Gäller för varje videoklipp som berättar en historia. Toni: "du får ju tänka på hur görs filmer", "varför är det här relevant att visa för tittarna", "allting ska alltid härleda till intentionen av att sprida medvetenhet kring det kraftfulla och magiska med psykedelika, särskilt svampar och psilocybin".

## Innan något ritas: fyra svar på papper
1. VARFÖR: vad bär tittaren med sig om psilocybin eller psykedelika efteråt, i en mening? Går den inte att skriva är historien fel vald. En kuriös händelse räcker inte, den måste knytas till något som betyder något för tittaren idag (döden, rädslan, skrattet, att veta vad man gör).
2. FRÅGAN: vilken fråga får en främling i de första två sekunderna?
3. VÄNDNINGEN: var kommer "det visste jag inte"? Den ska vara läst i en originalkälla.
4. TRÅDEN: mellan varje mening ska det gå att säga "därför" eller "men". Går det bara att säga "och sen" brister tråden där.

## Rollerna
1. REGISSÖREN (egen agent, innan något ritas). Får syftet, faktalistan och manuset, aldrig mer. Svarar på de fyra punkterna, väljer stil, pekar ut svagaste raden och får stoppa historien. Aldrig en fork.
2. Den som kör klippet skriver om, ritar och ljudsätter.
3. PUBLIKEN (ny agent, när filmen är klar). Ser bara en ruta per sekund, aldrig manuset. Uppdraget ordagrant finns längst ner. Varje "va?" rättas. Säger den fel sak när den återberättar filmen har filmen misslyckats, hur snygg den än är.
4. GRANSKAREN (verktyg/granskaren.md) tar fakta, språk och regler före bokning.
5. Toni har sista ordet om stilen. När klippen är ute avgör tittarna.
Max två omgångar per roll. Finns inte Agent-verktyget: gör rollen själv och skriv det i loggen.

## Stilen
- EN huvudstil per film. Den väljs efter historien: kaos börjar mitt i (Tarantino), en fara som tittaren ser före rollerna (Hitchcock), en gåta (Deckaren), något litet som blir enormt (Michael Bay), något som sträcker sig över lång tid (Svampen berättar).
- Högst ETT lånat grepp från en annan stil, till exempel samma bildruta då och nu. Två huvudstilar i samma film blir rörigt.
- Regissören väljer och motiverar i en mening. Aldrig samma stil två klipp i rad när Toni har godkänt fler än en.
- Stilen får ta känslan från en regissör, aldrig en känd bild, figur, affisch eller musik ur en riktig film.

## Hantverket, lärt av Tonis och testpublikens kritik 2 januari
- All berättartext i EN färg. Färgade enstaka ord är kaos (Toni, i klippkörningens chatt 2 januari). I bas.py gör därför stjärnorna ingenting längre.
- Plats och årtal är en del av bilden (urtavlan, en lapp, jorden under svampen, en egen skylt), aldrig inne i berättarens mening.
- Det texten säger ska man se hända. Säger filmen att de åt ska man se dem äta eller svampen plockas.
- En ovanlig reaktion hos en person får aldrig se ut som det svampen brukar göra. Förklara i bildtexten. Där står också alltid att svampen är narkotika i Sverige.
- En mening i taget, på samma plats, högst nio ord. 2,2 till 3,3 sekunder per mening.
- Skriv så att det inte går att missförstå: "tappade synen", aldrig "allt blev svart" eller "såg ingenting".
- Säg "magisk svamp" före "psilocybin". Artnamn som toppslätskivling hör hemma i bildtexten.
- Säg vilka det handlar om innan du säger vad som hände dem, och säg årtal och plats tidigt.
- Blir någon sjuk i filmen ska det framgå hur det gick.
- Ett hopp i tiden behöver en mening som säger hur delarna hör ihop ("samma ämne").
- Säg poängen rakt ut i slutet. Tittaren räknar inte ut den själv.
- All text på svenska, även lappar och brev i bilden.
- Ett påverkat barn får aldrig se magiskt eller gulligt ut, och barnets upplevelse är aldrig filmens lockelse.
- Aldrig svarta ansikten med stora vita ögon eller leenden, det liknar rasistiska karikatyrer. Ansikten framifrån är ljusa platta former, profiler är rena siluetter.
- Titta på slutbildens form som en elak fjortonåring. En svamp behöver bred hatt och smal fot.
- Mannen på 1700-talet har hög hatt, annars läses han som kvinna eller pirat.
- Loggan 62 hög i film, 46 försvinner.
- Musik från verkligheten eller i filmens genre, aldrig ambient när det handlar om människor. Ambient är för skogsklipp. Byten på takten.
- Studien 2016 (Griffiths, PMC5367557): 51 personer med livshotande cancer, dödsångesten minskade, i snitt 7,9 timmars förberedelse. Det är en studie, inte ett löfte. Påstå aldrig att förberedelsen var orsaken.

## Filerna
`verktyg/video/regi/`: bas.py (text, rendering, ljud), tarantino.py, hitchcock.py, bay.py, deckaren.py, svampen.py. `python3 <film>.py ut.mp4` eller `prov.jpg 0,1.5,...`. Alla fem berättar samma historia, London 1799, så att Toni kan jämföra stilen.

## Uppdraget till Publiken (ordagrant, byt bara sökvägen)
Du är en vanlig svensk person i 30-årsåldern som ligger i soffan och skrollar TikTok. Du kan ingenting om ämnet, är trött och otålig. Titta med Read-verktyget på <bilderna>. Det är en kort film, en ruta per sekund, vänster till höger, rad för rad. Öppna inget annat, sök inte på nätet, ändra inga filer. Bortse från all bakgrundsinformation du kan se om användaren, projektet eller filmen. Svara ärligt på svenska, kort, högst 250 ord. Var inte snäll: 1. Efter 3 sekunder: skrollar du vidare eller stannar du, och varför? 2. Återberätta filmen i två meningar, som till en kompis. 3. Vilken sekund undrade du "va?", och vad förstod du inte? Nämn varje ställe. 4. Lärde du dig något nytt eller blev överraskad? Av exakt vad? 5. Vad känner du inför det filmen handlar om efteråt? 6. Något som ser trasigt, fult, barnsligt eller datorgjort ut? Text som är svår att hinna läsa? 7. Betyg 1 till 10, och den enda ändring som skulle höja den mest.
