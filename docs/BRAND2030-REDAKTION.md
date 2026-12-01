# Redaktioneller Bereich: so entsteht ein Beitrag

Stand 30.11.2026. Der Bereich heißt vorläufig BRAND 2030 und liegt unter `/brand-2030`.
Alles, was den Namen betrifft, steht an einer Stelle: `_inhalte/bereich.json`.

## Der kurze Weg

1. Christians Text aus dem Google Doc in eine neue Datei unter `_inhalte/beitraege/`
   kopieren, zum Beispiel `004-wie-sieht-ein-concierge-aus.md`.
2. Kopfdaten oben ausfüllen, siehe unten.
3. `python3 tools/build-brand2030.py --mit-entwuerfen`
4. Ansehen, Nebenzweig pushen, Christian den Vercel-Vorschaulink schicken.
5. Nach seiner Freigabe `status: veroeffentlicht` und ein Datum setzen, neu bauen,
   die Seite in `sitemap.xml` aufnehmen, Preflight und Gauntlet laufen lassen, pushen.

## Kopfdaten eines Beitrags

```
---
nummer: 004
titel: Wie sieht eigentlich ein Concierge aus?
untertitel: Mensch, Avatar, abstrakte Figur oder nur Text.
slug: wie-sieht-ein-concierge-aus
format: artikel
rubrik: Laut gedacht
themen: Markenerlebnis, Website der Zukunft
autoren: Christian Rosenberger
beteiligte:
einstieg: Zwei Sätze für die Übersicht und die Vorschau in Social Media.
reihe: projekt-concierge
reihenfolge: 4
schritt:
veroeffentlicht: 2027-01-12
aktualisiert:
status: entwurf
bild:
bild-alt:
bild-nachweis:
seo-titel:
seo-description:
---
```

Pflicht sind `titel`, `slug`, `format`, `einstieg` und `status`. Alles andere darf leer
bleiben, dann fällt der jeweilige Baustein auf der Seite weg und hinterlässt keine Lücke.

- `slug` ist die Adresse und darf sich nach der Veröffentlichung nicht mehr ändern.
  Er trägt den Projektnamen nicht, damit eine Umbenennung des Projekts keine Adresse
  berührt.
- `format` steuert die Darstellung und den Filter. Die erlaubten Werte und ihre sichtbaren
  Bezeichnungen stehen in `_inhalte/bereich.json` unter `formate`. Neue Formate dort
  ergänzen.
- `themen` ist eine Liste, mit Komma getrennt. Jedes Thema wird automatisch zum Filter.
  Themen ohne veröffentlichten Beitrag erscheinen nicht.
- `reihe` verweist auf eine Datei in `_inhalte/reihen/`. Ohne `reihe` funktioniert der
  Beitrag genauso, nur ohne vorheriger und nächster Beitrag.
- `reihenfolge` bestimmt die Abfolge innerhalb der Reihe. Eine Korrektur hier ändert keine
  Adresse.
- `schritt` ist die optionale Kennzeichnung wie „Tag 1“. Sie ersetzt weder Titel noch
  Datum und wird nicht gerechnet.
- `status` ist `entwurf` oder `veroeffentlicht`. Ein Entwurf bekommt `noindex`, steht nicht
  in der Übersicht, nicht im Feed und gehört nicht in die Sitemap.

## Der Text selbst

Markdown, in der Teilmenge, die das Projekt braucht:

- `## Zwischentitel` und `### Unterpunkt`. Ab drei `##` entsteht automatisch ein
  Inhaltsverzeichnis.
- Absätze durch Leerzeilen.
- `**fett**`, `*kursiv*`, `[Linktext](https://…)`.
- `- ` für Aufzählungen. Sie bekommen den Markenpfeil.
- `|` für einfache Tabellen.
- `---` für eine Trennlinie.
- `**Christian:** Text` am Absatzbeginn wird ein Dialogbeitrag. Der Name steht als Text im
  HTML, die Stimme bekommt eine eigene Farbe. Das gilt für jeden Namen, auch für ChatGPT.
- Ein Absatz, der vollständig in `*Sternchen*` steht, wird eine Regieanweisung in Grau.

Eine `# Überschrift` im Text wird ignoriert, der Titel kommt aus den Kopfdaten.

## Eine Reihe anlegen

Datei in `_inhalte/reihen/`, zum Beispiel `projekt-concierge.md`:

```
---
titel: Projekt Concierge
slug: projekt-concierge
untertitel: Ein Satz, der die Reihe beschreibt.
stand: Der aktuelle Stand in zwei Sätzen, jederzeit änderbar.
status: veroeffentlicht
meilensteine: wie-die-idee-entstand, zukunft-der-website
---
Einführungstext der Reihe, Markdown wie oben.
```

`meilensteine` ist die kuratierte Auswahl wichtiger Beiträge, als Liste von Slugs. Die
Reihenseite zeigt darüber hinaus immer alle zugehörigen Beiträge im Verlauf, dazu die zwei
Einstiege „Von vorne lesen“ und „Neuester Beitrag“.

## Befehle

```bash
python3 tools/build-brand2030.py --liste            # was liegt vor, ohne zu schreiben
python3 tools/build-brand2030.py                    # nur veröffentlichte Beiträge
python3 tools/build-brand2030.py --mit-entwuerfen   # Entwürfe in die Übersicht
python3 tools/technical-preflight.py
python3 tools/seo-gauntlet.py
```

Der Generator schreibt je Beitrag eine Seite, je Reihe eine Seite, die Bereichsübersicht
und die Feeds. Er fasst Sitemap und Navigation nicht an.

## Was beim Veröffentlichen dazukommt

1. `status: veroeffentlicht` und `veroeffentlicht: JJJJ-MM-TT` setzen.
2. Neu bauen.
3. In `sitemap.xml` einen `<url>`-Eintrag ergänzen.
4. In `tools/technical-preflight.py` die erwartete Seitenzahl anheben. Sie steht in der
   Zeile `if len(pages) != 164:` und einmal in der Meldung darunter.
5. Preflight und Gauntlet laufen lassen, beide müssen null Befunde zeigen.

## Zwei Regeln, die leicht untergehen

**Strukturierte Daten.** Die Seiten dieses Bereichs bringen ihr JSON-LD selbst mit, in
einem Block mit `data-b30-schema`. `tools/build-schema.py` überspringt sie deshalb. Umgekehrt
gilt: `tools/build-schema.py` allein ausführen löscht auf den anderen 164 Seiten die
`WebPage`-Knoten und die Jahreszahlen der Projektseiten. Wer es laufen lässt, muss danach
`tools/webpage-schema.py` laufen lassen und den Diff ansehen.

**Cache-Buster.** `brand2030.css` trägt `?v=5`, `brand2030.js` trägt `?v=2`. Bei einer Änderung die
Zahl in `tools/build-brand2030.py` erhöhen (Konstanten `CSS` und `JS`) und neu bauen. Die
beiden Dateien stehen in der Ausnahmeliste des Preflights, damit die Abfrage erlaubt ist.

## Das Material des Bereichs

Der Bereich übernimmt die Gestaltung der CONCRETE-Angebotsboards. Quelle sind
`brand/tokens.css` und `apps/board/template/board.mjs` im Repo `concrete-studio`. Drei
Ebenen tragen alles:

| Ebene | Was | Wert |
| --- | --- | --- |
| Arbeitsfläche | der Seitengrund mit Papierkorn | `--b-canvas` #e9e2d4 |
| Ablage | eine Sektion, Klasse `b30-tray` am `<section>` | `--b-tray`, Radius 30 |
| Bogen | ein Stück Inhalt, Klasse `b30-sheet` | `--b-sheet` #faf8f3, Radius 20 |
| Einsatz | eine Angabe in einer Karte, leicht vertieft | `--b-sheet-2`, Radius 14 |

Eine Ablage trägt Karten, eine Karte trägt Einsätze. Das ist die Modullogik der Boards, und
jede Seite des Bereichs folgt ihr. Alle Werte liegen unter `--b-` in `brand2030.css` und
gelten nur unter `body[data-bereich]`, damit `site.css` unberührt bleibt. Coral ist Fläche,
nie Linie, und kleine Schrift steht nie in Coral.

Licht kommt von oben. Was aufliegt, hat oben eine helle Kante, unten eine warme und darunter
einen Kontaktschatten: `--b-sh-1` im Ruhezustand, `--b-sh-2` angehoben. Was vertieft liegt,
dreht die Reihenfolge um, oben dunkel und unten hell: `--b-sh-mulde`. Als Mulde gesetzt sind
die Angaben einer Karte, die Metaspalte im Verzeichnis, die Sprecherzeile im Dialog, die
Besetzung und die Rille unter der Segmentleiste. Korn und Lichtverlauf stecken im Hintergrundbild
(`--b-grain`, `--b-licht`), deshalb schaltet ein `background:none` an einer Stelle beides
zugleich ab.

Was anklickbar ist, bewegt sich zweimal: unter dem Zeiger hebt es sich um fünf Pixel, beim
Drücken sinkt es ein (`--b-sh-druck`). Beim Scrollen wird ein Bogen hingelegt, gekippt und
etwas kleiner, kurz angehoben, dann liegt er auf der Ablage (`@keyframes b30-absetzen`,
Ease `cubic-bezier(.16,1,.3,1)`). Unter `prefers-reduced-motion` fällt die ganze Bewegung weg.
Die Karte „Auf einen Blick" bleibt ab 1000 Pixel Breite beim Scrollen am Titel stehen.

Die Bausteine im Generator:

| Helfer | Erzeugt |
| --- | --- |
| `marke(symbol)` | die 46 Pixel große Marke mit Coral-Symbol, Symbole in `SYMBOLE` |
| `sektionskopf(symbol, titel, satz)` | Marke, Überschrift und ein Satz daneben |
| `fakten([(name, wert)])` | die Einsätze einer Karte |
| `verlaufsleiste(beitraege, aktuell)` | die Segmentleiste: fertig, jetzt, offen |
| `blick(titel, angaben, leiste)` | die Karte „Auf einen Blick" |

Dazu `b30-sheet--lift` für Bögen, die anklickbar sind, `b30-chip` für Filter, Schlagwörter
und kleine Schaltflächen, und `b30-cta` für die Coral-Karte am Ende eines Abschnitts.

Ein Gespräch (`format: konversation`) bekommt pro Redebeitrag einen Bogen, das Generierte
liegt versetzt und höher. Ein Artikel bekommt einen einzigen breiten Bogen für den
Fließtext.

## Seitennavigation

`seiten_groesse` in `_inhalte/bereich.json` steht auf 12. Sobald mehr Beiträge
veröffentlicht sind, entstehen Folgeseiten unter `brand-2030-2`, `brand-2030-3` und so
weiter, jede mit echten Links vor und zurück. Der hervorgehobene Beitrag und der
Reihenblock stehen nur auf Seite 1. Die Filter arbeiten innerhalb der angezeigten Seite.

## Modul auf der Startseite

Das Modul steht in der Sprache der Website, nicht in der des Bereichs: `section`,
`container split`, `eyebrow`, `big-copy`, `link-arrow`, alles aus `site.css`. Seine vier
Abstandsregeln bringt es in einem eigenen `<style>` mit, damit `index.html` nichts
nachladen muss.

Die Felder liegen in `_inhalte/bereich.json` unter `startseiten_modul`. Es erscheint nur,
wenn `aktiv` auf `true` steht, ein `titel` gesetzt ist und `ziel` auf einen
veröffentlichten Beitrag oder eine veröffentlichte Reihe zeigt. Fehlt eines davon, bleibt
es aus. `vor_sektion` bestimmt, vor welchem Abschnitt der Startseite es sitzt, über das
`data-screen-label` des Abschnitts; derzeit vor „Google-Rezensionen".

Ein- und Ausschalten verändert `index.html`. Beim Ausschalten wird die Datei zeichengenau
in den Zustand davor zurückgebracht, geprüft am 30.11.2026.

## Was noch nicht gebaut ist

- Der Bereich bekommt keinen Hauptmenüpunkt. Der Weg dorthin ist das Modul auf der
  Startseite. Ob zusätzlich ein Link in den Footer kommt, ist offen; der Footer wird über
  `tools/sync-footer.py` auf allen Seiten gleich gehalten.
- Der Eintrag in `sitemap.xml` kommt mit dem Livegang, also wenn der Name steht.
- Ein eigenes Zeichen für den Bereich fehlt. Die Boards setzen an den Sektionsköpfen eine
  46 Pixel große Marke mit Coral-Symbol. Hier bleibt die Stelle leer, bis das Zeichen
  steht.
