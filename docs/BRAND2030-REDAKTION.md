# BRAND 2030: so entsteht ein Eintrag

Stand 9.12.2026. Der Bereich heißt im Kopf BRAND 2030 und liegt unter `/markenkommunikation-der-zukunft`.
Seit dem 8.12.2026 ist er indexierbar und steht in der Sitemap.
Er besteht aus sechs HTML-Seiten, die von Hand gepflegt werden, und ist als eigener Ort
gebaut: eigener Kopf mit der Marke links, dem Titel mittig und dem Weg zur Agenturseite
rechts am Rasterrand, dazu eine Fußzeile aus einer Zeile. Auf den Eintragsseiten führt der
Titel zurück aufs Brett, die Reihe steht verlinkt in der Schiene. Die Navigation der Website, das Mega-Menü und der große Footer kommen hier nicht
vor. Zurück zur Agenturseite führt der Link oben rechts.

## Die Namenslogik

Entschieden am 8.12.2026 von Wolfram, nachdem der Eigentitel BRAND 2030 als Adresse
verworfen wurde: Ein Eigentitel wird nicht gesucht. Die Adressen laufen deshalb über
Suchbegriffe, der Name BRAND 2030 bleibt im Kopf des Bereichs stehen.

Drei Ebenen, jede mit einer eigenen Aufgabe:

| Ebene | Adresse | Trägt |
| --- | --- | --- |
| Bereich | `/markenkommunikation-der-zukunft` | das Thema, sammelt die Reihen, Ziel des Footer-Links |
| Reihe | `/markenkommunikation-der-zukunft/website-der-zukunft` | das Thema der Reihe, intern Projekt Concierge |
| Eintrag | `/markenkommunikation-der-zukunft/<suchbegriff>` | einen Suchbegriff |

Pro Eintrag gilt:

- **Adresse, Title-Tag und Topline** über der Headline sagen denselben Suchbegriff.
  Google zeigt das Title-Tag, nicht die `h1`, der Begriff wirkt also voll.
- **Die `h1` bleibt redaktionell.** Die Frage, mit der der Eintrag anfängt, bleibt stehen.
  So kann Christian eine Headline ändern, ohne dass eine Adresse wandert.
- **Nicht jeder Eintrag braucht einen Suchbegriff.** `wie-die-idee-entstand` hat keinen.
  Ein solcher Eintrag darf dann aber kein Einstieg sein.
- Die Topline ist `<p class="w-label w-label--thema">`, direkt unter der Ziffer.

Zwei Generationen alter Adressen leiten weiter, beide in `tools/redirects.json` und in
`vercel.json`: die ursprünglichen fünf (`brand-2030`, `projekt-concierge`,
`zukunft-der-website`, `ai-concierge-generative-ui`, `wie-die-idee-entstand`) und die
Zwischenstufe `marken-der-zukunft` mit ihren vier Unterseiten. Der Bereich hiess am
8.12.2026 für eine Stunde so, bis Wolfram auf Markenkommunikation korrigierte: Es geht um
Kommunikation, und danach wird auch gesucht.

Offen bei Christian: ob die Beitragstitel so bleiben. Die Adressen hängen nicht daran.

## Die Dateien

| Datei | Was |
| --- | --- |
| `markenkommunikation-der-zukunft.html` | Register: Stirn, These, Liste der Einträge, Kolophon |
| `markenkommunikation-der-zukunft/website-der-zukunft.html` | Die Reihe mit Verlauf und Kolophon |
| `markenkommunikation-der-zukunft/wie-die-idee-entstand.html` | Eintrag 01, Gespräch |
| `markenkommunikation-der-zukunft/conversational-ui.html` | Eintrag 02, Recherche |
| `markenkommunikation-der-zukunft/website-ohne-navigation.html` | Eintrag 03, Gedankenspiel |
| `markenkommunikation-der-zukunft/ki-agenten-im-unternehmen.html` | Eintrag 04, Zwischenstand aus einem Kundentermin |
| `markenkommunikation-der-zukunft-feed.xml` | RSS mit allen Einträgen, neuester zuerst |
| `brand2030.css` | das gesamte Aussehen des Bereichs |
| `b30-zaehler-v1.js` | Zähler: zwei eigene Ereignisse für Vercel Web Analytics |

## Ein neuer Eintrag

1. Christians Text aus dem Google Doc nehmen.
2. Eine vorhandene Eintragsseite kopieren. Ein Gespräch nach `markenkommunikation-der-zukunft/wie-die-idee-entstand.html`,
   einen durchlaufenden Text nach `markenkommunikation-der-zukunft/website-ohne-navigation.html`.
3. Dateiname ist die Adresse und bleibt nach der Veröffentlichung unverändert. Er ist der
   Suchbegriff des Eintrags. Der Titel steht in der `h1`. Siehe „Die Namenslogik".
4. Im Kopf der Datei Titel, Beschreibung, `canonical`, `og:`-Angaben und den Block
   `data-b30-schema` anpassen. Der Titel bleibt unter 70 Zeichen, sonst meldet es der Gauntlet.
5. Inhalt einsetzen: `h1`, `w-deck`, Text in `w-text`. Die Schiene darunter bekommt die
   Angaben, bei längeren Texten das Inhaltsverzeichnis und immer die Liste der Einträge mit
   `aria-current="true"` auf dem eigenen.
6. Sechs Stellen nachziehen: den Knoten im Register von `markenkommunikation-der-zukunft.html`
   samt dem gestrichelten Kasten, der eine Nummer weiterrückt, dieselbe Zeile im Verlauf von
   `markenkommunikation-der-zukunft/website-der-zukunft.html`, die Liste der Einträge in der
   Schiene jedes Eintrags mitsamt „NN von M", den „Danach"-Verweis im vorigen Eintrag und den
   Feed. Ein Modul auf der Startseite gibt es nicht.
7. Ansehen, Nebenzweig pushen, Christian den Vercel-Vorschaulink schicken.
8. Nach seiner Freigabe `sitemap.xml` ergänzen, im Preflight die erwartete Seitenzahl
   anheben, Preflight und Gauntlet laufen lassen, pushen.

## Die Bausteine

Alle Klassen gelten nur unter `body[data-bereich]`.

| Klasse | Was |
| --- | --- |
| `w-gitter` | das sichtbare Zwölfspaltenraster, liegt fest hinter der Seite und läuft über den ganzen Bildschirm |
| `w-bahn`, `w-zwoelf` | Seitenrand und ein Raster aus zwölf Spalten ohne Spaltenabstand |
| `w-kopf`, `w-haus`, `w-wort`, `w-nav`, `w-raus` | Kopfzeile des Bereichs |
| `w-stirn`, `w-titanfeld`, `w-titan`, `w-lead` | Titelblock einer Übersichtsseite. Das Titelfeld läuft über die ganze Fensterbreite, der Lead steht im Raster |
| `w-koloss`, `w-titan--koloss` | die bildschirmfüllende Riesenfassung als SVG, nur im Register |
| `w-band`, `w-band__kopf`, `w-band__gehe` | die These: Coralfläche über acht Spalten, Text rechts daneben |
| `w-kap` | Abschnittskopf: Rubrik links, Zusatz rechts |
| `w-index`, `w-stueck` | die Einträge, jeder mit eigener Lage: `--links`, `--rechts`, `--eingerueckt` |
| `w-zeile`, `w-fenster`, `w-nr` | Titel in Anzeigegröße, das Bildfenster darin, die Ziffer |
| `w-unten`, `w-satz`, `w-stand` | der Apparat unter dem Titel |
| `w-kolophon` | die Angaben zum Bereich am Seitenende |
| `w-seite`, `w-haupt`, `w-schiene` | Eintragsseite: Text und die stehende Spalte links |
| `w-ziffer` | die große Coralziffer über dem Titel eines Eintrags |
| `w-text` | Fließtext mit dem Apparat in der Spalte links davon |
| `w-turn`, `w-turn--christian`, `w-turn--wolfram`, `w-turn--maschine`, `w-wer` | Redebeiträge. Die Rollenklasse setzt den Versatz |
| `w-regie` | Regieanweisung im Gespräch |
| `w-weiter`, `w-echo` | Nachbarn und die Rückmeldezeile am Seitenende |
| `w-fuss` | die einzeilige Fußzeile |

## Das Material

Grundlage sind die Referenzen in Savee, Ordner „CONCRETE Concierge / 06 Wikipedia modern
gedacht". Die Fassung vom 7.12.2026 folgt General Admission (savee.com/i/l_Bru1f, Wolframs
Auswahl), dazu Mellon Foundation für das durchlaufende Raster und Made Index für den Sprung
zwischen Anzeigegröße und Apparat.

Der Grund ist Weiß. Die Website behält ihr warmes Papier, der Bereich ist der hellere, kühlere
Ort. Hinter der Seite liegt ein Raster aus zwölf Spalten in `rgba(13,13,13,.065)`, über die ganze
Höhe, ab 780 Pixeln aufwärts. Es beginnt zwei Parzellen rechts vom Seitenrand und endet am rechten
Rand: `--w-einzug` rechnet diese Parzelle aus der eigenen Breite, deshalb liegen Gitter,
Kopfzeile, Inhalt und Fußzeile genau aufeinander. Einen Satzspiegel gibt es nicht mehr.

Drei Schriftrollen: Arame für Anzeige und Wortmarke, Grotesk für den Lesetext, eine Systemschrift
mit fester Breite für den Apparat. Was eine Maschine gesagt hat, steht in der festen Breite auf
einer hellgrauen Fläche `#f1f1ee`.

**Die Anzeigezeile füllt das Fenster von Kante zu Kante.** Sie ist das einzige Element, das
Einzug und Seitenränder ignoriert; sie sitzt dafür in einem eigenen Feld `w-titanfeld`. Ihre
Größe ist im Browser gemessen. `--w-zeile` trägt die Breite des Titels in Arame Bold bei einer
Laufweite von `-.03em`, angegeben in `cqw` des Titelfelds. „Projekt Concierge" braucht 10.897cqw.
Die negativen Ränder von rund einem halben Prozent gleichen Vor- und Nachbreite der Schrift aus,
damit der Stamm des ersten Buchstabens auf der Fensterkante steht. Eine neue Übersichtsseite
bekommt dafür einen eigenen Modifier.

**Das Register trägt die Riesenfassung.** „BRAND" und „2030" stehen dort als SVG und kleben an
allen vier Kanten des Bildschirms. `preserveAspectRatio="none"` lässt die Schrift mit dem Format
mitwachsen: auf einem breiten flachen Fenster staucht sie, auf einem hohen zieht sie sich.
Die viewBox 1000 zu 613.4 sind gemessene Maße in Arame Bold. Beide Zeilen sind gleich breit,
Versalhöhe steht auf Versalhöhe, und die Laufweite ist mit -.0991em genau so eng wie Vor- plus
Nachbreite einer Glyphe: die Buchstaben stoßen aneinander, Lücken gibt es keine. Wer den Text
ändert, rechnet die Werte neu, die Formel steht im Kommentar der CSS.

Die Zeile bleibt beim Blättern stehen, der Inhalt läuft darüber. Deshalb bringt jede Fläche
ihren eigenen weißen Grund mit, und das Gitter liegt mit `z-index:5` darüber. Die Kopfzeile
liegt auf den Buchstaben und kehrt sich dort um (`mix-blend-mode:difference`). Damit das greift,
haben `header`, `main` und `footer` im Bereich keinen eigenen `z-index`. Projekt Concierge bleibt
bei der einzeiligen Fassung (Wolfram, 7.12.2026).

Jeder Eintrag im Register ist eine Anzeigezeile mit einem Bildfenster mitten im Satz, Seitenverhältnis
16 zu 10, so hoch wie die Zeile. Die drei Einträge liegen verschieden im Satz: der erste links,
der zweite rechtsbündig, der dritte um zwei Spalten eingerückt. Satz und Stand darunter wechseln
die Spalte mit. Beim Überfahren tritt die Coralfläche hinter dem Bild durch.

Coral kommt an drei Stellen vor. Die Ziffern der Einträge stehen darin. Hinter den Bildfenstern
liegt sie und zeigt sich beim Überfahren. Und der Thesenkopf steht auf einer eckigen Coralfläche
über acht Spalten, deren Headline zwei Zeilen lang ist. Der Text rechts daneben sitzt mit seiner
Versalhöhe auf der Oberkante der Fläche.

## Drei Regeln, die leicht untergehen

**Verboten sind Kuben und senkrechte Striche.** Also kein kleines Quadrat vor der Wortmarke
und keine senkrechte Linie vor Zitaten oder Redebeiträgen (Wolfram, 2.12.2026). Wer spricht,
zeigt der Versatz: Christian steht am Satz, Wolfram eine Spalte weiter innen, die Maschine zwei.
Ihre graue Fläche endet mit ihrem Text. Der Sprecher steht als Zeile im Apparat links daneben.

**Strukturierte Daten.** Die Seiten tragen ihr JSON-LD selbst, im Block `data-b30-schema`.
`tools/build-schema.py` überspringt sie deshalb. Umgekehrt gilt: `tools/build-schema.py`
allein ausführen löscht auf den anderen Seiten die `WebPage`-Knoten und die Jahreszahlen der
Projektseiten. Wer es laufen lässt, muss danach `tools/webpage-schema.py` laufen lassen und
den Diff ansehen.

**Cache-Buster.** `brand2030.css` trägt `?v=32`. Nach einer Änderung die Zahl in allen Bereichsseiten
erhöhen. Die Datei steht in der Ausnahmeliste des Preflights.

## Der Zugang von der Website

Die Startseite hat kein eigenes Modul, das in den Bereich führt. Der Zugang steht im Footer
in der Spalte „Wissen" an erster Stelle: **Markenkommunikation der Zukunft**, verlinkt auf
`markenkommunikation-der-zukunft`. Geändert wird der Eintrag in `_footer.partial.html`, danach
`python3 tools/sync-footer.py`. Das Skript überspringt Seiten mit `data-bereich`, weil der
Bereich seinen eigenen schmalen Fuß trägt.

## Der Zähler

Der Zähler läuft nur auf den fünf Bereichsseiten. Sie laden zwei
Skripte: `/_vercel/insights/script.js` liefert Vercel zur Laufzeit aus und zählt die
Seitenaufrufe mit Herkunft, Land und Gerät. `/b30-zaehler-v1.js` meldet zwei eigene
Ereignisse:

| Ereignis | Wann | Daten |
| --- | --- | --- |
| `beitrag gelesen` | `.w-echo` am Textende war zu 60 Prozent im Bild | `seite` |
| `weiter im bereich` | Klick auf einen anderen Eintrag des Bereichs | `von`, `nach` |

Das Register und die Reihe haben kein `.w-echo`, dort fällt das erste Ereignis also weg.
Eine neue Eintragsseite braucht nichts weiter als die beiden Skript-Zeilen im Kopf und das
`.w-echo` am Ende des Artikels.

Die Messung ist cookiefrei und läuft deshalb ohne Einwilligung, anders als Google Analytics
hinter `consent-v10.js`. Sie steht in der Datenschutzerklärung in Abschnitt 5.

Ablesen im Vercel-Dashboard unter Analytics, gefiltert auf den Pfad
`/markenkommunikation-der-zukunft`. Daten kommen erst, wenn Web Analytics im Projekt
eingeschaltet ist. Eigene Ereignisse zählt Vercel ab dem Pro-Tarif.

## Was noch nicht gebaut ist

- Der Bereich bekommt keinen Hauptmenüpunkt. Der Footer-Eintrag unter „Wissen" steht seit
  7.12.2026, seit 8.12.2026 an erster Stelle.
- Ein eigenes Zeichen für den Bereich. Bisher gibt es nur die Wortmarke als Schriftzug.
- Die Übersichtsseite aus den beiden freigegebenen Über-Texten.
