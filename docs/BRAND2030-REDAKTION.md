# Redaktioneller Bereich: so entsteht ein Beitrag

Stand 1.12.2026. Der Bereich heißt vorläufig BRAND 2030 und liegt unter `/brand-2030`.
Er besteht aus fünf HTML-Seiten, die wie die übrigen Seiten der Website von Hand
gepflegt werden. Es gibt keinen Generator und keine Inhaltsdateien daneben: die HTML-Datei
ist der Inhalt.

## Die Dateien

| Datei | Was |
| --- | --- |
| `brand-2030.html` | Übersicht des Bereichs mit Filtern und Beitragsliste |
| `projekt-concierge.html` | Seite der Reihe mit Verlauf und Meilensteinen |
| `wie-die-idee-entstand.html` | Beitrag 001, Format Gespräch |
| `ai-concierge-generative-ui.html` | Beitrag 002, Format Recherche |
| `zukunft-der-website.html` | Beitrag 003, Format Gedankenspiel |
| `brand-2030-feed.xml`, `projekt-concierge-feed.xml` | RSS |
| `brand2030.css`, `brand2030.js` | Gestaltung und Verhalten, nur im Bereich wirksam |

## Ein neuer Beitrag

1. Christians Text aus dem Google Doc nehmen.
2. Die Beitragsseite kopieren, die dem Format am nächsten kommt. Ein Gespräch nach dem
   Muster von `wie-die-idee-entstand.html`, ein durchlaufender Text nach dem Muster von
   `zukunft-der-website.html`.
3. Dateiname ist die Adresse und bleibt nach der Veröffentlichung unverändert. Er trägt den
   Projektnamen nicht, damit eine Umbenennung keine Adresse berührt.
4. Text einsetzen, Kopf, Angaben und Schlagwörter anpassen, dazu den Block
   `data-b30-schema` am Seitenende.
5. Vier Stellen nachziehen: den Eintrag in der Liste von `brand-2030.html`, den Verlauf in
   `projekt-concierge.html`, die Segmentleiste `b30-mini` auf den anderen Beitragsseiten
   und den Feed.
6. Ansehen, Nebenzweig pushen, Christian den Vercel-Vorschaulink schicken.
7. Nach seiner Freigabe `sitemap.xml` ergänzen, im Preflight die erwartete Seitenzahl
   anheben, Preflight und Gauntlet laufen lassen, pushen.

## Die Bausteine

Die Klassen gelten nur unter `body[data-bereich]`.

| Klasse | Was |
| --- | --- |
| `b30-tray` | Ablage, trägt die Bögen eines Abschnitts |
| `b30-sheet` | Bogen, ein Stück Inhalt |
| `b30-sheet--lift` | Bogen, der anklickbar ist und sich unter dem Zeiger hebt |
| `b30-chip` | Filter, Schlagwort, kleine Schaltfläche |
| `b30-cta` | Coral-Karte am Ende eines Abschnitts |
| `b30-say`, `b30-say--maschine` | Redebeitrag im Gespräch, Variante für Generiertes |
| `b30-mini` | Segmentleiste mit fertig, jetzt und offen |
| `b30-blick` | Karte „Auf einen Blick“, ab 1000 Pixel am Titel stehend |
| `b30-facts` | Angaben einer Karte, als Mulde gesetzt |
| `b30-toc` | Inhaltsverzeichnis, ab drei Zwischentiteln sinnvoll |
| `b30-rv` über `rv` | Element, das beim Scrollen abgesetzt wird |

Aufzählungen tragen den Markenpfeil aus `assets/arrow.svg`. Coral ist Fläche, nie Linie, und
kleine Schrift steht nie in Coral.

## Zwei Regeln, die leicht untergehen

**Strukturierte Daten.** Die Seiten dieses Bereichs tragen ihr JSON-LD selbst, im Block
`data-b30-schema`. `tools/build-schema.py` überspringt sie deshalb. Umgekehrt gilt:
`tools/build-schema.py` allein ausführen löscht auf den anderen Seiten die `WebPage`-Knoten
und die Jahreszahlen der Projektseiten. Wer es laufen lässt, muss danach
`tools/webpage-schema.py` laufen lassen und den Diff ansehen.

**Cache-Buster.** `brand2030.css` trägt `?v=5`, `brand2030.js` trägt `?v=2`. Nach einer
Änderung an diesen Dateien die Zahl in allen fünf Seiten erhöhen. Beide Dateien stehen in
der Ausnahmeliste des Preflights, damit die Abfrage erlaubt ist.

## Das Material des Bereichs

Der Bereich übernimmt die Gestaltung der CONCRETE-Angebotsboards. Quelle sind
`brand/tokens.css` und `apps/board/template/board.mjs` im Repo `concrete-studio`. Vier
Ebenen tragen alles:

| Ebene | Was | Wert |
| --- | --- | --- |
| Arbeitsfläche | der Seitengrund mit Papierkorn | `--b-canvas` #e9e2d4 |
| Ablage | ein Abschnitt, Klasse `b30-tray` am `<section>` | `--b-tray`, Radius 30 |
| Bogen | ein Stück Inhalt, Klasse `b30-sheet` | `--b-sheet` #faf8f3, Radius 20 |
| Mulde | eine Angabe im Bogen, vertieft | `--b-sheet-2`, Radius 14 |

Eine Ablage trägt Bögen, ein Bogen trägt Mulden. Das ist die Modullogik der Boards, und jede
Seite des Bereichs folgt ihr. Alle Werte liegen unter `--b-` in `brand2030.css`, damit
`site.css` unberührt bleibt. Die übrige Website bleibt kantig und schattenlos.

Licht kommt von oben. Was aufliegt, hat oben eine helle Kante, unten eine warme und darunter
einen Kontaktschatten: `--b-sh-1` im Ruhezustand, `--b-sh-2` angehoben. Was vertieft liegt,
dreht die Reihenfolge um, oben dunkel und unten hell: `--b-sh-mulde`. Als Mulde gesetzt sind
die Angaben einer Karte, die Metaspalte im Verzeichnis, die Sprecherzeile im Dialog, die
Besetzung und die Rille unter der Segmentleiste. Korn und Lichtverlauf stecken im
Hintergrundbild (`--b-grain`, `--b-licht`), deshalb schaltet ein `background:none` an einer
Stelle beides zugleich ab.

Was anklickbar ist, bewegt sich zweimal: unter dem Zeiger hebt es sich um fünf Pixel, beim
Drücken sinkt es ein (`--b-sh-druck`). Beim Scrollen wird ein Bogen gekippt und etwas
kleiner eingeblendet, kurz angehoben, dann liegt er auf der Ablage
(`@keyframes b30-absetzen`, Ease `cubic-bezier(.16,1,.3,1)`). Unter
`prefers-reduced-motion` fällt die ganze Bewegung weg.

## Wenn der Name steht

Der Name steckt in den Dateinamen `brand-2030.html` und `brand-2030-feed.xml`, in den Links
der fünf Seiten und in den Titeln. Eine Umbenennung ist eine Suchen-und-Ersetzen-Runde über
diese Dateien plus die beiden neuen Dateinamen. Die Adressen der Beiträge bleiben dabei
unverändert.

## Das Modul auf der Startseite

`index.html` trägt zwischen „Wer sitzt mit am Tisch“ und den Google-Rezensionen einen
Abschnitt, der in den Bereich führt. Er steht zwischen den Markierungen `<!-- b30-modul -->`
und `<!-- /b30-modul -->` und lässt sich daran in einem Griff entfernen oder verschieben.

Das Modul trägt das Material des Bereichs, auf Wolframs Entscheidung vom 1.12.2026: eine
Sandfläche, darauf ein heller Bogen mit Marke, Überschrift und zwei Sätzen, daneben eine
Coral-Karte mit Knopf und RSS-Link. Die ältere Regel, das Modul spreche die Sprache der
Website, gilt nicht mehr. Grund: In der Sprache der Website fiel der Abschnitt zwischen den
anderen nicht auf.

Die Werte stehen in einem eigenen `<style>` im Abschnitt, unter `bp-`-Namen, kopiert aus
`brand2030.css`. `index.html` lädt dafür nichts nach und `brand2030.css` gilt weiterhin nur
im Bereich. Wer dort eine Farbe oder einen Schatten ändert, ändert ihn hier von Hand mit.

| Klasse | Was |
| --- | --- |
| `bp-flaeche` | die Sandfläche, Radius 30 |
| `bp-bogen` | der helle Bogen mit dem Text |
| `bp-marke` | die Coral-Pille mit dem Projektnamen |
| `bp-cta` | die Coral-Karte rechts |
| `bp-knopf` | der dunkle Knopf, hebt sich beim Zeigen, sinkt beim Drücken |
| `bp-abo` | der Link auf `brand-2030-feed.xml` |

Ab 900 Pixel Breite stehen Bogen und Karte nebeneinander, darunter untereinander.

## Was noch nicht gebaut ist

- Der Bereich bekommt keinen Hauptmenüpunkt. Ob ein Link in den Footer kommt, ist offen;
  der Footer wird über `tools/sync-footer.py` auf allen Seiten gleich gehalten.
- Der Eintrag in `sitemap.xml` kommt mit dem Livegang, also wenn der Name steht.
- Ein eigenes Zeichen für den Bereich fehlt. Die Boards setzen an den Abschnittsköpfen eine
  46 Pixel große Marke mit Coral-Symbol. Hier bleibt die Stelle leer, bis das Zeichen steht.
- Die Übersichtsseite aus den beiden freigegebenen Über-Texten.
