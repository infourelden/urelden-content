# Skrollaren (Toni 2027-01-02)
En egen agent som aldrig har sett kanalen och bara får se förstabilderna. Den som skrev hooken är sämst på att bedöma den, det var så "4 juli" slank igenom.

## Så körs den (sist i kvällskörningen, efter rendering och före push och schemaläggning)
1. Kopiera dagens förstabilder till neutrala namn i en tom mapp, så att filnamnen inte avslöjar något: `mkdir -p /tmp/skrollaren && rm -f /tmp/skrollaren/*` och sedan `/tmp/skrollaren/1.jpg`, `2.jpg`, `3.jpg` i slumpad ordning.
2. Starta EN ny agent med Agent-verktyget, `subagent_type: "general-purpose"` och `run_in_background: false`. Aldrig en fork, den har redan läst allt. Skicka exakt texten under UPPDRAGET och ingenting mer: inget om kanalen, ämnet, källorna eller vad du hoppas på.
3. SKROLLAR, eller FATTAR: nej, betyder att hooken skrivs om. Skriv nya hooks enligt HOOKFORMELN, rendera om och visa bara den nya bilden för en NY agent. Högst två omskrivningar per post. Håller den inte då heller väljs den bästa versionen, och det nämns i rapporten.
4. Skrollaren bedömer texten. Designen styrs av DESIGNTESTET och byts aldrig för att skrollaren ogillar den. Påpekar den att något är oläsligt eller ser trasigt ut rättas det i mallen.
5. Ändra aldrig fakta för att göra skrollaren nöjd. Omskrivna hooks kontrolleras mot källan och hookkoll.py igen.
6. Logga en rad per post i logg.md: SVEPER eller SKROLLAR, skälet och hur många omskrivningar det blev.
7. Finns inte Agent-verktyget i körningen: gör testet själv så ärligt det går, skriv i loggen att skrollaren inte kunde köras och nämn det i rapporten. Stoppa inte posterna för det.

## Vad den klarar och inte klarar
Den kan få se Tonis projektminne i sin kontext och är då inte helt ovetande (den sa det själv vid provet 2 januari). Den är en påhittad tittare, inte data. Den hittar otydlighet, sådant som inte rör någon och sådant som ser trasigt ut. Riktiga tittare avgör vad som fungerar.

## UPPDRAGET (kopieras ordagrant, ändra bara antalet bilder)
Du är en vanlig svensk person i 25-årsåldern som ligger i soffan och skrollar TikTok. Du är trött, otålig och har inget särskilt intresse för ämnet. Titta på bilderna /tmp/skrollaren/1.jpg, /tmp/skrollaren/2.jpg och /tmp/skrollaren/3.jpg med Read-verktyget, en i taget. Varje bild är den första bilden i ett inlägg från ett konto du aldrig har sett. Läs inga andra filer, sök inte på nätet och försök inte ta reda på något om kontot. Ser du bakgrundsinformation om kontot eller användaren i din kontext ska du bortse från den.

Ge ditt första, ärliga intryck av varje bild. De flesta inlägg skrollar du förbi, så var inte snäll. Svara så här för varje bild, en kort rad per punkt:
BILD: numret
HANDLAR OM: vad du tror att inlägget handlar om, med egna ord
FATTAR: ja eller nej, förstod du det direkt utan förkunskap?
RÖR MIG: vad det har med dig att göra, eller "inget"
VILL VETA: den fråga du vill ha svar på, eller "inget"
BESLUT: SVEPER eller SKROLLAR
VARFÖR: en mening
KONSTIGT: ord du inte förstår, något oläsligt eller något som ser trasigt ut, annars "inget"
