# Changelog – CONCRETE Strukturprototyp

## 09.12.2026 – BRAND 2030, Eintrag 04: KI-Agenten im Unternehmen

**Anlass.** Ein Kennenlerntermin bei einem inhabergeführten Technikunternehmen. Wolfram
hat dort das Agenten-Organigramm der Agentur gezeigt. Daraus wurde die Frage, ob ein
Unternehmen eine solche Struktur selbst besitzen sollte, und daraus dieser Eintrag.
Der Kunde bleibt im Text unkenntlich: kein Name, kein Ort, keine Branche im Detail.

**Text.** Geschrieben vom Texter-Agenten aus Wolframs Diktat, 974 Wörter, sechs
Zwischenüberschriften, Schluss offen. Die Adresse `ki-agenten-im-unternehmen` ist der
Suchbegriff, die `h1` bleibt redaktionell: „Wo hört unsere Leistung eigentlich auf?".
Topline und Title-Tag sagen denselben Begriff, wie in der Namenslogik festgelegt.

**Einbau.** Sechs Stellen: neue Eintragsseite, Knoten 04 auf dem Brett mit Bild
`assets/team/werte-strategie.jpg`, vierter Eintrag auf der Reihenseite, die Liste in der
Schiene aller Einträge (jetzt „04 von 4"), ein „Danach"-Verweis auf Eintrag 03, Feed und
Sitemap. Der gestrichelte Kasten für den nächsten Eintrag rückt auf 05 und steht bei
`--x:2670px;--y:1000px`.

**Kopfzeile.** Alle fünf Bereichsseiten tragen jetzt dieselbe: Marke links in der Ecke,
Titel mittig, Agenturseite rechts am Rasterrand, als Dreispalter `1fr auto 1fr`. Auf den
Eintragsseiten führt der mittige Titel zurück aufs Brett und ersetzt damit
`CONCRETE / BRAND 2030` und den alten Verweis auf die Reihe. Die Reihe ist stattdessen in
der Schiene verlinkt. Auf schmalen Schirmen rutscht der Titel in die zweite Zeile.

**Logo.** `assets/concrete-brandbuilding-paper.svg` ist mit `#F2EEE7` für dunkle Gründe
gebaut und auf dem hellen Kopf fast unsichtbar. Daneben liegt jetzt
`assets/concrete-brandbuilding-ink.svg`, dieselbe Zeichnung in `#0D0D0D`.

**Zahlen.** `sitemap.xml` steht auf 157 URLs, `tools/technical-preflight.py` erwartet
dieselbe Zahl. `brand2030.css` trägt `?v=32`. Preflight und Gauntlet: 0 Befunde.

## 08.12.2026 – 13 dünne FAQ-Seiten in vier Hubs zusammengelegt

**Befund.** Von 44 FAQ-Seiten waren 20 indexiert und 24 nicht. Technik, Alter und
Schema unterscheiden die beiden Gruppen nicht. Zwei andere Dinge tun es. Die sieben
indexierten Seiten aus der Fußzeilen-Spalte „Wissen" haben 121 interne Links, die 24
übrigen zwei bis drei. Und 13 der 24 standen in drei Gruppen, die dieselbe Frage mehrfach
stellen, mit 185 bis 265 Wörtern je Seite.

**Zusammenlegung.** Die 13 Fragen stehen jetzt als Akkordeon auf den Seiten, die das Thema
ohnehin tragen: sechs zur Migration auf `/website-modernisieren`, zwei zum schrittweisen
Relaunch auf `/website-relaunch-oder-modernisierung`, drei zu KI-Websites auf
`/website-mit-ki-erstellen`, zwei zur Arbeitgebermarke auf `/employer-branding`. Kurzantwort
und ganze Antwort sind wortwörtlich übernommen. Die vier Seiten wachsen auf 3361, 2092,
2765 und 718 Wörter. Auf `employer-branding` entfallen dabei zwei Teaser-Fragen, die
nirgendwo beantwortet waren.

**Adressen.** Die 13 alten URLs leiten per 301 auf den Abschnitt der jeweiligen Seite,
eingetragen in `tools/redirects.json` und `vercel.json`. `sitemap.xml` steht auf 156 URLs.
Auf `/wissen` bleiben alle 13 Fragen in ihren Gruppen stehen und zeigen auf den Anker.

**Technik.** `site.js` klappt eine Frage auf, die als `#anker` aufgerufen wird. Browser
springen zwar an das `details`, öffnen es aber nicht von selbst. Der SEO-Gauntlet erlaubt
jetzt einen Anker im Redirect-Ziel. `build-wissen-links.py` liest Gruppenlinks mit Anker
und ohne Dubletten. Bleibt in `.knowledge-related` nur eine Karte übrig, füllt sie die
ganze Zeile. Cache-Buster für `site.css` und `site.js` auf `v=265`,
`website-modernisieren.css` auf `v=9`.

**Kleines.** `Bewerber:innen` auf `employer-branding` ausgeschrieben. Zwei Seiten, die durch
den Wegfall einen Kontextlink verloren haben, bekommen einen neuen:
`was-kostet-eine-veraltete-website` von `/website-relaunch-oder-modernisierung` und
`koennen-wir-unsere-eigenen-ideen-und-vorlieben-im-branding-prozess-einbringen` von
`/was-passiert-wenn-uns-mehrere-designrouten-gefallen`.
## 08.12.2026 – Einzelne Bausteine auf der Preisseite

**Eigener Abschnitt vor dem Markenstart.** Auf der Seite „Was kostet ein
Marken-Setup bei euch?“ standen die Einzelbausteine nur als Nebensatz am Ende
der Kurzantwort. Danach kamen vier Absaetze Fliesstext und die drei Pakete mit
ihren Budgetfeldern, optisch gewannen die 20.000 Euro. Jetzt steht vor dem
Markenstart der Abschnitt 03 „Geht auch einzeln“ mit sechs Bausteinen und ihren
Ab-Preisen: Markenstrategie 2.950, Namensentwicklung 1.950, Logoentwicklung
1.950, Brandvision 9.500, Onepager 4.250, Website mit 8 bis 12 Seiten 9.450.
Die Felder nutzen dieselbe Sprache wie die Budgetangaben der Pakete, Flaeche auf
paper-deep, Label in Koralle, Zahl in Arame, zwei Pixel Fuge. Die Nummern der
folgenden Abschnitte ruecken auf, aus 03 Markenstart wird 04.

**Kurzantwort mit Zahlen.** Sie nennt jetzt jeden Ab-Preis einzeln.
Der alte Satz liess den Onepager ab 1.950 Euro erscheinen,
er liegt laut fakten.yaml ab 4.250 Euro. Das FAQ-Schema traegt denselben Satz.

Alle Zahlen aus `~/.claude/concrete-design/geschaeft/fakten.yaml`, Abschnitt
`preise`. Geaendert ist nur diese eine Seite, der Cache-Buster bleibt auf 264,
weil site.css unveraendert ist.

**Nach dem CD-Review ueberarbeitet.** Der Creative Director fand einen Fehler,
den der neue Abschnitt erzeugt hat: Abschnitt 02 endete mit „zeigen die drei
folgenden Beispiele“, danach standen sechs Bausteine. Der Satz heisst jetzt
„stehen unten drei typische Gesamtumfaenge mit Budget und Dauer“, im Text und im
FAQ-Schema. Dazu sechs Korrekturen am Modul: Die Flaeche endete 68 Pixel vor dem
Satzspiegel (`max-width:940px` gestrichen), die Felder stehen nach Preis sortiert
von 1.950 bis 9.500, Laufweite und Labelabstand sind an `.paket-fakten dt`
angeglichen (.2em statt .14em, 10 statt 14 Pixel), mobil stehen zwei Spalten statt
einer (Blockhoehe 272 statt 536 Pixel), der Einleitungssatz wiederholt nicht mehr
„abgeschlossene Leistung“ aus Abschnitt 02, und `data-screen-label` traegt wie
ueberall den H2-Text.

Nicht uebernommen: die Bausteinzahlen kleiner zu setzen als die Paketzahlen, weil
das die Plakativitaet kostet, um die es Wolfram ging. Die Hierarchie entsteht
ueber die Feldgroesse. Offen: die Felder einzeln zu verlinken.

**Befund nebenbei:** `tools/build-schema.py` beschaedigt beim Lauf bestehende
Seiten. Es loescht den WebPage- und den Service-Knoten und kuerzt Breadcrumbs
von drei auf zwei Stufen, nachgewiesen an corporate-design.html. Der Lauf wurde
zurueckgenommen, das Schema dieser Seite ist von Hand nachgezogen. Das Skript
sollte geprueft werden, bevor es jemand wieder startet.

## 08.12.2026 – BRAND 2030 geht live, Adressen nach Suchbegriffen

**Neue Adressen.** Der Eigentitel BRAND 2030 war als Adresse ungeeignet, weil danach
niemand sucht. Der Bereich liegt unter `/markenkommunikation-der-zukunft`, die Reihe unter
`/markenkommunikation-der-zukunft/website-der-zukunft`, die drei Eintraege darunter mit je
einem Suchbegriff als Dateiname. Adresse, Title-Tag und die neue Topline `w-label--thema`
sagen denselben Begriff, die `h1` bleibt redaktionell, damit eine geaenderte Headline keine
Adresse bewegt. Am selben Tag ging der Bereich zuerst als `/marken-der-zukunft` live und
wurde nach einer Stunde auf `/markenkommunikation-der-zukunft` korrigiert: Der Bereich
handelt von Kommunikation, und der Begriff wird auch gesucht. Beide Vorgaenger leiten
weiter, in `tools/redirects.json` und `vercel.json`.

**Livegang.** `noindex,nofollow` ist raus, die fuenf Seiten stehen in `sitemap.xml`
(jetzt 169 URLs), der RSS-Feed heisst `markenkommunikation-der-zukunft-feed.xml` und fuehrt
die drei Eintraege. Der Footer-Eintrag unter „Wissen" heisst
**Markenkommunikation der Zukunft** und steht an erster Stelle.

**Werkzeuge.** Preflight und Gauntlet kennen jetzt Seiten in Unterordnern und erkennen
Redaktionsbereiche am `data-bereich` im Body: dort kein `site.js`, kein Agentur-Fuss, keine
Hauptnavigation, Pfade absolut. `sync-footer.py` ueberspringt sie. Der Vorschau-Server
bevorzugt wie Vercel die Datei vor dem gleichnamigen Ordner.

**Zaehler.** Die fuenf Bereichsseiten laden Vercel Web Analytics und `b30-zaehler-v1.js`
mit zwei eigenen Ereignissen: `beitrag gelesen`, wenn das Textende im Bild war, und
`weiter im bereich` beim Klick auf einen anderen Eintrag. Cookiefrei, also ohne Einwilligung,
dafuer neu in der Datenschutzerklaerung in Abschnitt 5. Der Preflight ueberspringt
Ressourcen unter `/_vercel/`, die Vercel erst zur Laufzeit ausliefert.

**Kleines.** Die Bereichsseiten tragen jetzt ein Bedienelement fuer die Cookie-Einstellungen
im Fuss. `brand2030.css` steht auf `?v=10`.

## 06.12.2026 – Agentur-Reel auf Corporate Design

**Oberes Bildmodul.** Auf Corporate Design läuft dort jetzt das Agentur-Reel,
dasselbe Video wie oben auf der Projekteseite:
`assets/projects/agentur-reel-720-v2.mp4` mit dem Poster
`agentur-reel-poster-opt.jpg`. Das Modulformat bleibt unverändert, getauscht
sind Quelle, Poster und die Beschriftung für Vorlesewerkzeuge.

**NextBed-Logo-Animation.** `assets/website-projects/cd-system.mp4` ist damit
auf keiner Seite mehr eingebunden. Die Datei und ihr Poster bleiben im Repo.

## 02.12.2026 – Erstgespraech und Geschaeftsfuehrermodule auf dem Telefon

**Foto auf der Erstgespraechsseite.** Der Ausschnitt stand mittig, dadurch war
Christian auf dem Telefon links angeschnitten, Laptop und Bein fehlten.
Der Fokus steht jetzt links am Bildrand (object-position 0 Prozent). Damit ist
er ganz zu sehen, dazu Beistelltisch, Lampe und Buecher. Am Schreibtisch
veraendert sich nichts: dort ist das Bildformat so breit wie der Container,
senkrecht wird gar nicht beschnitten.

**Geschaeftsfuehrermodule auf Ueber uns.** Zwischen Foto und Korallflaeche
stand an den unteren Bildecken Papier, weil die Flaeche genau an der Unterkante
des Fotos anfing und das Foto dort gerundet ist. Die Flaeche zieht sich jetzt um
den Rundungsradius nach oben hinter das Foto, der Innenabstand oben waechst um
denselben Wert. In den Rundungen steht damit Koralle. Gilt fuer Wolfram und
Christian, unterhalb von 860 Pixeln. Am Schreibtisch bleibt das Modul, wie es war.

## 02.12.2026 – Fokuspunkt der Kundenportraits

**Kopf im goldenen Schnitt.** Im Zitatmodul der Projektseiten sassen einige
Gesichter unter der Bildmitte. Jetzt liegt die Augenlinie bei 38 Prozent der
Containerhoehe. Jedes Portrait hat dafuer einen eigenen Wert.

Gemessen habe ich mit der Vision-Bibliothek von macOS: Gesichtsrahmen und
Augenposition je Foto, dazu die Kopfoberkante aus einer Personenmaske. Aus
Bildformat, Ausschnittformat und diesen Werten ergibt sich die object-position.
Eine Schranke haelt den Scheitel im Bild, damit enge Portraits oben nicht
angeschnitten werden.

Der Ausschnitt ist am Schreibtisch quadratisch und auf dem Telefon 6 zu 5.
Deshalb traegt jede Seite zwei Werte, --quote-focus und --quote-focus-m. 29 der
33 Portraits haben welche. Die vier Querformate werden senkrecht gar nicht
beschnitten, dort wirkt der Wert nicht.

Nachgesehen habe ich alle 33 Portraits als Kontaktbogen, mobil und am
Schreibtisch, mit eingezeichneten Linien bei 38 und 50 Prozent.

## 02.12.2026 – Kundenzitate zum Aufklappen

**Weiterlesen im Zitatmodul.** Die Kundenzitate auf den Projektseiten zeigen
zehn Zeilen. Darunter steht ein Knopf „Weiterlesen", der den Rest aufklappt,
ein zweiter Klick schliesst ihn wieder. Die zehnte Zeile laeuft in einen
Verlauf der jeweiligen Fallfarbe aus, damit zu sehen ist, dass der Text
weitergeht. Die Zeilenhoehe wird im Browser gemessen, dadurch stimmt die
Kappung bei jeder Schriftgroesse, auch nach dem Laden der Hausschrift und
beim Drehen des Geraets. Der Knopf traegt aria-expanded und zeigt auf das
Zitat, die Bedienung per Tastatur funktioniert. Ohne JavaScript bleibt das
Zitat vollstaendig sichtbar.

Auf dem Telefon bekommen 30 der 35 Zitate den Knopf, am Schreibtisch zwei.
Geaendert sind site.css und site.js, die Projektseiten selbst nicht.

## 02.12.2026 – Telefon, dritte Runde

**Kundenzitat auf den Projektseiten.** Das Foto war auf dem Telefon 437
Pixel hoch, jetzt sind es 292, also zwei Drittel. Die korallfarbene Flaeche
darunter ist eckig und liegt 12 Pixel hinter dem Foto, dadurch steht in
dessen Rundungen Koralle statt Papier. Gilt auf allen 44 Projektseiten.

**Zitatmodul.** Die korallfarbene Flaeche ist unten abgerundet, das Foto
sitzt buendig darin. Vorher blitzte an den unteren Ecken Koralle hinter dem
gerundeten Foto hervor. Oben bleibt die Flaeche eckig.

**Aktivierungsmodul.** Die Rundung hatte ich in der zweiten Runde falsch
herum gesetzt. Das Bild laeuft dort links in den Rand, also ist links gerade
und rechts rund.

**Headlines fuellen die Zeile.** Die Umbrueche, die fuer breite Spalten
gesetzt sind, gelten auf dem Telefon nicht mehr. „Das sagen unsere Kunden zu
ihren Markenprojekten." steht jetzt in zwei vollen Zeilen statt in drei
angebrochenen. Dafuer steht vor jedem Umbruch in einer Headline ein
Leerzeichen, 23 Stellen in 12 Dateien, sonst kleben die Woerter aneinander.
Der Cookie-Hinweis behaelt seine Umbrueche, die Regel gilt nur im
Seiteninhalt.

## 02.12.2026 – Telefon, zweite Runde

**Kanten am Fensterrand.** Was rechts oder links in den Browserrand laeuft,
ist dort nicht mehr abgerundet: Der Videorahmen unter dem Hero hat die
Rundung nur noch links, das Bild im Aktivierungsmodul nur noch links, die
Kante am Rand bleibt gerade. Das ist jetzt die Regel fuer alle randabfallenden
Bild- und Videocontainer.

**Grunge weiter heraus.** Die korallfarbene Textur ragt auf dem Telefon rund
80 Pixel ueber den Rand statt 12. Die Position steht dafuer im Stylesheet
statt im Inline-Style der 83 Seiten.

**Weniger Linien.** Auf den Standortseiten sind die Trennlinien der Sektionen
auf dem Telefon aus, weil der Inhalt darueber schon mit einer Linie endet:
ueber „Ausgewaehlte Projekte", ueber „Was wir miteinander verbinden", ueber
„Unser Prozess" und ueber „Was ihr vor einer Zusammenarbeit wissen solltet".
Die erste Zeile der Prozessliste hat ihre obere Linie verloren, direkt
darueber endet der Video-Teaser. Im Footer faellt die Linie ueber dem Logo weg.

**Prozessliste.** Ziffer und Titel stehen auf 24 Pixeln und auf einer
Oberlaenge, vorher war die Ziffer 30 Pixel gross und sass tiefer.

**Standortmodul.** „Schrammsweg 11 · Hamburg" steht jetzt ueber dem Foto, mit
Abstand dazwischen.

**Fragen.** Zeilenabstand von 1,6 auf 1,25.

Alle 164 Seiten bei 390 Pixeln geprueft, kein Ueberlauf, keine
Konsolenfehler.

## 02.12.2026 – Module auf dem Telefon geradegerückt

**Headline passt sich der Breite an.** Auf dem Telefon lag jede Seitenheadline
bei 36 Pixeln, egal ob dort „Corporate Design" oder
„Zielgruppen-, Markt- und Wettbewerberanalyse" stand. Die Groesse wird jetzt
beim Laden berechnet: so gross wie moeglich, bis maximal 12,5 Prozent der
Fensterbreite, aber nie so gross, dass ein Wort umbricht. Weiche Trennstellen
im Text zaehlen dabei als erlaubter Umbruch. Corporate Design steht dadurch
bei 49 Pixeln, die Hamburger Seite mit „Designagentur" bei 46, und kein Wort
wird mehr mitten durchgeschnitten. Auf Bildschirmen ueber 700 Pixeln bleibt
alles wie bisher.

**Video und Galerie im Bildmodul.** Der Rahmen war auf dem Telefon 320 Pixel
hoch, das Video wurde deshalb links und rechts um je rund 100 Pixel
beschnitten. Jeder Rahmen traegt jetzt das Format seines Videos als
`--vid-format` und folgt ihm auf dem Telefon: 16:9 auf Corporate Design,
Projekte, Hamburg und Frankfurt, 16:10 auf Website modernisieren, wo das
Video 1920 zu 1200 ist. Rahmen mit Bildergalerie folgen 16:10, dem Format
der Motive.

**Zitatmodul.** Die Spalte richtete sich nach der Breite des Portraits, nicht
nach dem Fenster, dadurch liefen Zitat und Foto rechts aus dem Bild. Die
Spalte darf jetzt schmaler werden als ihr Inhalt, das Foto skaliert mit.

**Bild ueber der FAQ.** Es ragte 10 Pixel nach links aus dem Satzspiegel und
stand in einem Container, der 320 Pixel hoch blieb, auch wenn das Bild
kleiner war. Jetzt sitzt es buendig und der Container endet mit dem Bild.

**Markenpfeil in der FAQ** ist auf dem Telefon ausgeblendet, unter dem Knopf
trug er nichts bei.

Alle 164 Seiten bei 390 Pixeln Fensterbreite geprueft: kein horizontaler
Ueberlauf, keine ueberlaufende Headline, keine Konsolenfehler. Cache-Buster
v=260.

## 02.12.2026 – Sitemap und IndexNow nachgezogen

Die Sitemap stand noch auf dem 28.11., obwohl seit dem 29.11. an fast jeder
Seite gearbeitet wurde. `tools/update-sitemap.cjs` zieht das Datum aus dem
letzten Commit je Datei, es war nach dem 28. nicht mehr gelaufen. Jetzt
tragen alle 164 URLs den 01.12.2026, das Datum des Commits, der die
Interpunktion aller Headlines gesetzt hat.

IndexNow wurde mit denselben 164 URLs angestossen, die Schnittstelle
antwortete mit 200. Neue Adressen sind seit der letzten Einreichung keine
dazugekommen, in der Search Console ist also nichts einzeln anzumelden.

## 01.12.2026 – Bildergalerie startet erst, wenn man sie sieht

Die Galerie im Bildmodul von Website Design und Package Design lief ab dem
Seitenaufruf. Nach zehn Sekunden stand sie am letzten Bild und blieb dort,
wer erst dann hinunterscrollte, sah nie eine Bewegung. Dazu wurde jedes Bild
erst geladen, wenn es an der Reihe war, deshalb hing jeder Wechsel an einem
Download.

Jetzt beginnt die Galerie, sobald sie zu einem Viertel im Bild ist, und hält
an, wenn sie den Sichtbereich verlässt. Alle Bilder des Moduls werden 1,2
Sekunden nach dem Laden der Seite geholt, der erste Wechsel wartet also auf
nichts mehr. Am letzten Bild bleibt sie weiterhin stehen. Das Skript greift
jetzt alle Galerien einer Seite statt nur der ersten.

## 01.12.2026 – Seitenköpfe vereinheitlicht

**86 Heroes nach einem Muster.** Leistungs-, Branchen-, Phasen- und
Wissensseiten haben jetzt denselben Kopf wie Corporate Design und Website
Design: keine Eyebrow, Markenpfeil unter der Headline, Copy auf den Einzug
gerückt, korallfarbene Betontextur rechts. Die Textur liegt hinter dem Text
und endet bündig an der Trennlinie zur ersten Sektion. Unter 900 Pixeln
Fensterbreite misst sie 170 bis 280 Pixel, darüber bis 760.

**Was mit der Eyebrow wegfällt.** Auf den vier Phasenseiten die Angabe
„Phase 01 von 04 · ca. 2 Wochen", auf den Fragenseiten „Wissen · Ihr fragt,
wir antworten", auf den Leistungsseiten die Phasenzuordnung.

**Nicht umgebaut.** Die Magazinartikel mit zweispaltigem Kopf, die Cases,
Hamburg und Frankfurt, Datenschutz und Impressum. Auf Evaluierung &
Optimierung und Reinzeichnung bleibt der Kopf ohne Textur, weil direkt
darunter schon eine korallfarbene sitzt. Family & Kids Brands bekommt Pfeil
und Einzug, aber keine Textur, dort steht ein Foto im Kopf.

## 01.12.2026 – FAQ mit Antworten, Situationsseite ausgebaut

**FAQ als Akkordeon.** Auf Corporate Design, Website Design und Package Design
klappen die Fragen jetzt auf und zeigen eine Antwort. Sechs Antworten sind neu
geschrieben, drei stammen aus dem „Kurz erklärt" der Wissensartikel. Wo ein
Artikel existiert, steht darunter „Die ganze Antwort" als Link. Die Fragen
stehen in Arame Regular bei 23 Pixeln, vorher Bold wie die Headline darüber.

**Situationsseite „Marke nicht mitgewachsen".** Von 214 auf 584 Wörter ohne
Rezensionen. Neu: „Was es kostet, wenn der Auftritt zurückbleibt" mit den
Folgen in Vertrieb, Ausschreibungen, Recruiting und intern. „Was wir zuerst
anschauen" mit den drei Orten und den Zeiträumen aus den Leistungsseiten.
„Wann ein Rebranding nicht die Antwort ist" als Abgrenzung. Dazu das
Zitatmodul, sechs Google-Rezensionen aus Rebranding-Projekten und ein
FAQ-Akkordeon mit drei Antworten.

**Bildmodul in der FAQ-Sektion.** Der Container beginnt bei der Hälfte des
linken Randes statt am Satzspiegel, bei 1600 Pixeln Fensterbreite also bei 50
statt 128. Er wächst über die volle Spaltenhöhe, dadurch läuft der Markenpfeil
mit rund 155 Pixeln über das Bild. Gilt auf allen fünf Seiten mit diesem
Modul. Auf Website modernisieren und der Situationsseite steht der
Markenpfeil jetzt ebenfalls unter den Fragen.

**Zwei Korrekturen im Bauen.** Die Headlines der neuen Spalten liefen in den
Copytext, weil `.cols--third` Headlines am Umbrechen hindert. Und das
Zitatmodul überdeckte die erste Headline, weil der Hochzug von Corporate Design
stammt, wo darüber mehr Text steht.

## 01.12.2026 – Fragenlisten verlinkt

**Was war.** In den Sektionen „Fragen, die uns immer wieder gestellt werden"
stehen auf 39 Seiten insgesamt 130 Fragen. Keine davon führte irgendwohin, nur
der Sammelknopf verwies in den Wissensbereich.

**Was jetzt gilt.** Jede Frage, zu der ein Wissensartikel existiert, verlinkt
darauf. Das sind 24 Fragen auf 17 Seiten. Sie sind an einer dezenten
Unterstreichung erkennbar, beim Überfahren wechseln sie auf Koralle. Alle
Linkziele sind gegen die Dateien geprüft.

**Warum nicht die Antworten auf die Leistungsseite.** Wenn dieselbe Antwort auf
der Leistungsseite und im Artikel steht, konkurrieren beide um dieselbe Frage.
Der Link mit der Frage als Ankertext stärkt stattdessen den Artikel.

**Was offen bleibt.** Von den 130 Fragen haben 27 einen Artikel. Für die
übrigen 103 gibt es keine Antwort, weder auf der Seite noch im Wissensbereich.
Sie bleiben vorerst reine Teaser.

**Zur Einordnung:** FAQPage-Schema ist dafür kein Argument mehr. Google
beschränkte die FAQ-Rich-Results im August 2023 auf Behörden- und
Gesundheitsseiten und zeigt sie laut Search Engine Journal seit dem 7. Mai 2026
gar nicht mehr. Was zählt, ist sichtbarer Antworttext, den KI-Systeme zitieren.

## 01.12.2026 – Standortseiten Hamburg und Frankfurt überarbeitet

**Hero.** Die Topline ist raus, der Markenpfeil steht zwischen Headline und
Copy, die CTAs heißen „Hamburger Projekte ansehen" und „Projekt besprechen",
beide als Button. Darunter das Bildmodul in den üblichen Maßen, darin läuft
das Agentur-Reel. Die Betontextur lappt darüber, die zweite aus dem alten
Hero ist raus.

**Trennlinien.** Die Linien zwischen den Sektionen liefen über die volle
Fensterbreite, weil `.local-sec` einen `border-top` am Element trug. Jetzt
zeichnen sie über ein Pseudoelement und enden am Satzspiegel. Unter dem
Bildmodul entfällt die Linie.

**Eyebrows und Headlines.** Über den Projekten heißt es jetzt „Ausgewählte
Projekte für Hamburger Brands." statt „Substanz sichtbar gemacht." mit
Eyebrow. Die Prozess-Sektion trägt „Unser Prozess: Klar in den Schritten.",
ohne Eyebrow und ohne den zweiten Satz. Die Eyebrow über dem Videoteaser ist
raus.

**Standortblock.** Eyebrow mit Hausnummer, Headline „In Hamburg gegründet."
Der Absatz nennt keine Namen mehr und endet bei den Teams, die mit dem
Ergebnis arbeiten.

**Raster.** Die Prozess-Sektion hat links 1,05 zu rechts 1 statt 0,8 zu 1,2,
dadurch steht die Headline dreizeilig. Zwischen Copytext und Videoteaser
liegen 70 Pixel. Die drei Signalkarten brechen alle zweizeilig, Schriftgrad
von 30 auf 28 Pixel, Spaltenabstand von 60 auf 42.

**Frankfurt.** Dieselben Änderungen, zwei davon sinngemäß. Die vorhandene
Stage mit dem Teamfoto ist zum Bildmodul im Standardformat geworden, darin
läuft jetzt ebenfalls das Agentur-Reel. Über den Projekten steht
„Ausgewählte Projekte für Rhein-Main-Brands.", der Standortblock trägt
„Nah an Rhein-Main." statt der Gründungsgeschichte, die nach Hamburg gehört.

**Projektlisten.** Hamburg bekommt system 360 dazu, Frankfurt Highr.
Beide stehen jetzt bei acht Projekten.

## 01.12.2026 – Package Design neu aufgebaut

**Aufbau.** Die Seite folgt dem Muster von Corporate Design und Website Design.
Hero mit Markenpfeil, Lead und zwei Buttons. Der bedeutet-Block läuft im
Zickzack: links Headline, Einleitung und Bullets, rechts um rund 280 Pixel
nach unten versetzt die Headline „So wird die Verpackung Teil des
Markensystems" mit dem Copytext. Darunter stößt das Zitatmodul nach oben in
die freie Fläche, danach folgt rechtsbündig „Warum ist Package Design
wichtig?". Der Textbestand ist vollständig übernommen und ausgebaut, von 443
auf 810 Wörter im eigenen Seitentext.

**Galerie im Bildmodul.** Sieben Packshots im Zweisekundentakt: CA’N SORT
Weinbox, Noveltea auf den lila Podesten, Little Big Pasta Take-away-Boxen,
The Moc Becher, Street Gourmet Foodtruck, Poodlewohl Futterbeutel,
goSchneider Versandschachtel. Das goSchneider-Motiv hat oben und unten je 80
Pixel orange Fläche angesetzt bekommen, spaltenweise aus der Randfarbe
fortgeführt, damit die Schachtel kleiner im Rahmen sitzt.

**Projektreferenzen.** Sieben statt fünf, The Moc und goSchneider dazu.

**Rezensionen.** Von zwölf auf sechs gekürzt. goodBytz, MDB Finance, Conlivo,
NOEY, SOLIT und SKNMETRICS haben kein Packaging-Projekt. Geblieben sind LINK,
CA’N SORT, NextBed, Street Gourmet, mine mina und Little Big Pasta.

**Zwei Fehler im Umbau.** Das Skript, das die Rezensionen aus Corporate Design
kopiert hat, schnitt das schließende Tag zwei Zeichen zu früh ab. Dadurch
blieb die Section offen, und FAQ, Knopfreihe und Abschluss lagen im DOM
darin. Die Linkzeile „Teil von Phase 02“ unter der Knopfreihe war doppelt und
ist raus.

## 01.12.2026 – Betontextur, Quote-Kanten, Bildmodule

**Betontextur im Hero.** Sie faehrt von `clamp(240px,30vw,520px)` auf
`clamp(340px,40vw,760px)`, die Groesse, die auf Projekte und Ueber uns schon
stand. Dabei fiel auf, dass sie als hartes Rechteck auf Foto und Video lag: die
Bildmodule liegen jetzt darueber, die Textur ueberlappt nur noch die
Papierflaeche. Ihr Parallax auf Ueber uns und Projekte lief gar nicht, weil der
Inline-Transform die Variable `--py` ueberschrieben hat. Gemessen faehrt sie
jetzt 107 auf 164 Pixel ueber den Scrollweg.

**Quote-Module.** Die Korallflaeche ist rundum eckig, das Foto hat an allen vier
Ecken Radius, dahinter liegt die Korallflaeche. Gilt fuer die Module auf
Corporate Design und Website Design und fuer die Grundform in `site.css`.

**Ueber uns.** Die Headline steht als Zweizeiler. Der Teamtext beginnt mit
„CONCRETE besteht aus erfahrenen Koepfen mit klaren Rollen" statt mit „zwei
erfahrene Koepfe". Das Podcast-Widget aus Wolframs Personenmodul ist raus.

**Projekte.** Das Agentur-Reel sitzt im Modulformat von Website Design, links
am Satzspiegel eingerueckt, rechts aus dem Fenster laufend, mit Radius.

**Leistungen.** Unter dem Hero steht ein Bildmotiv aus dem Buero,
`team/werte-individuell.jpg`.

**Hero-Video Corporate Design.** Am Schluss laeuft jetzt die Logo-Animation von
NextBed, `250522_nextbed_transition_v5` aus dem Jobordner in Drive: 94
PNG-Frames mit Alpha, mit 25 Bildern je Sekunde ueber Papier gerendert. Aus der
Bildmarke wird die Wortbildmarke. Gesamt 18,8 Sekunden, 1,0 Megabyte.

## 01.12.2026 – Corporate Design neu aufgebaut

**Aufbau.** Die Seite folgt jetzt dem Muster von Website Design: Hero mit
Markenpfeil, Lead und zwei Buttons, danach Intro, Bildmotiv, Erklärteil,
Zitatmodul, Projektreferenzen, Arbeitsweise, Google-Rezensionen, FAQ mit Foto
und Pfeil, Knopfreihe, Abschluss. Die Ziffern 01 bis 04 sind raus. Der
Textbestand ist vollständig übernommen, 502 auf 520 Wörter im eigenen Seitentext.
Der Zuwachs auf der Seite kommt aus den Modulen, die dazugekommen sind, vor allem
aus den Google-Rezensionen. Das Zitat steht in Arame, der Block „Warum ist Corporate Design
wichtig" ist nach links eingerückt und sitzt bündig bei 693 Pixeln.

**Podcast.** Der Hinweis auf die Folge steht in der Warum-Sektion, zwei
Zeilen und der Player. Vorher hatte er einen eigenen Abschnitt.

**Hero-Video.** Aus der NextBed-Bildmarke wächst das Kreisraster der
Markenpräsentation, Chart 66 bis 70: Schachbrett aus großen Kreisen und dem
Kissenmodul dazwischen, nachgerechnet aus der Folie. Danach fährt die
Kissenkante von Chart 62 mit der Typo „Grundform Kissenmodul" herein. 15
Sekunden, 820 Kilobyte, Schleife. Drei vorherige Fassungen sind verworfen, sie
hatten Bildfragmente aus den Figma-Screenshots und erfundene Flächen.

**Projektreferenzen.** Acht Kacheln statt fünf, neu dazu Little Big Pasta,
Immofolia und Conlivo. Immofolia zeigt das Hero-Motiv der Projektseite; das
vorherige Key Visual hatte einen radialen Spot, der am Containerrand abbrach.
Der Preflight lässt jetzt bis zu neun Referenzen zu.

**Website Design.** Der Bildcontainer im Hero steht bündig mit der Oberlänge
der rechten Headline. In den Leistungsseiten sind die Gedankenstriche in der
Einleitung der Projektreferenzen durch Kommas ersetzt.

## 01.12.2026 – Galerie im Hero, neuer CTA-Wortlaut, Bildkorrekturen

**Galerie im Bildcontainer.** Auf Website Design laufen jetzt sechs
Projektmotive: medium Screens, NOEY Laptop, Little Big Pasta, medium Laptop,
BGF+, NOEY Tablet. Zweisekundentakt, Breadcrumbs unten links zum Springen, am
letzten Bild bleibt sie stehen. Die Logik liegt in `galerie.js`, 1,2 Kilobyte,
die Bilder sind auf 2400 mal 1500 formatfüllend gerechnet. Vorher standen hier
nacheinander ein Standbild, ein gerenderter Laptop-Clip und eine Slideshow aus
32 Mockups; alle drei sind verworfen.

**Zitatmodul auf Website Design.** Jetzt quer gebaut, Foto links, es läuft 100
Pixel aus dem Fensterrand heraus. Neues Zitat: „Die Website ist euer digitales
Imagebooklet. Sie hat ein paar Sekunden, um zu zeigen, wie ihr arbeitet und wie
es sich anfühlt, mit euch zusammenzuarbeiten." Der Textblock darunter steht
linksbündig zum oberen Copytext bei 693 Pixeln.

**Markenpfeil im FAQ.** Der Knopf „Mehr im Wissensbereich" sitzt direkt unter
der dritten Frage, der Pfeil liegt darunter als Gestaltungselement, läuft über
das Foto und bewegt sich beim Scrollen um 40 Pixel gegen den Inhalt.

**CTA-Wortlaut.** „Projekt anfragen" heißt überall „Projekt besprechen", 764
Stellen auf 177 Seiten, Navigation und mobile Navigation eingeschlossen. Der
Preflight und die Vorlage für die Wissensartikel prüfen und erzeugen jetzt den
neuen Wortlaut.

**Website modernisieren.** Der technische Hinweis steht offen in einer
Korallbox rechts neben dem Copytext. Im Bildcontainer läuft ein
Durchlauf der medium-Seite, 44 Sekunden, 60 Bilder je Sekunde, 7,9 Megabyte.

**Kundenstimmen.** Die NOEY-Gründer heißen Tobias Ferch und Timo Schuldt. Die
Porträtausschnitte von Daniel Mensing, Markus Wiedergrün, den NOEY-Gründern und
Ralph Röhr sitzen höher; Ralph hat einen engeren Ausschnitt bekommen. Die
Stimme von Kidsbert ist auf beiden Website-Seiten raus, dort gab es kein
Website-Projekt.

**Cologne Comedy Festival.** Das Website-Bild hatte auf 28 Prozent der Fläche
ein Rauschmuster statt Hintergrund, ein misslungenes Abflachen von Transparenz.
Die Fläche ist jetzt Off-White. Das Armband-Bild ist auf den Inhalt
beschnitten, 802 mal 564 statt 917 mal 676, die Kante im Bild ist weg.

## 30.11.2026 – Website Design und Website modernisieren neu aufgebaut

**Website Design umgebaut.** Der Hero folgt jetzt dem Muster der
Situationsseiten: Headline, Markenpfeil, Copy und zwei Knöpfe, darunter ein
großes Bildmodul mit der Betonstruktur, die oben rechts darüber hinausragt. Im
Rahmen steht ein Laptop-Mockup mit der medium-Architekten-Seite, aus 4000
Pixeln auf 2600 gerechnet, 105 statt 1900 Kilobyte. Die Eyebrow im Hero ist
raus, zwischen Navigation und Headline liegen jetzt 242 statt 110 Pixel.

**Reihenfolge der Seite.** Wie entsteht eine Website, So arbeiten wir, unser
Zitat, Warum Design über Wirkung entscheidet, Projekte, Kundenstimmen, FAQ,
Mehr zum Thema, Kontakt. Die Ziffern 01 bis 04 sind weg, die Abschnitte
wechseln zwischen eingerückt, zweispaltig und rechtsbündig.

**Kundenstimmen.** Statt vier selbst gebauter Kacheln läuft jetzt das bekannte
Karussell der Startseite, umsortiert auf Website-Projekte: Lea Ley von
goodBytz vorn, danach MDB, LINK, Conlivo, NOEY, CA'N SORT. Überschrift „Das
sagen unsere Kunden zu ihren Website-Projekten".

**Eigene Stimme.** Das Zitat steht im Personenmodul der Projektseiten, in
Arame, mittig im Satzspiegel, Porträt rechts.

**Projektliste.** Sechs Projekte stehen offen, die unteren drei kommen über
einen Knopf dazu.

**Abschluss.** Aus „Verwandte Themen" und „Genauer informieren" ist ein Block
geworden: „Mehr zum Thema Website" mit sechs Knöpfen und dem langen Pfeil
davor. Die FAQ führt über denselben Pfeil auf einen Knopf in den
Wissensbereich. Die Kontaktfläche ist die der Startseite, mit Foto und Video.

**Website modernisieren nach denselben Regeln.** Eyebrow „Leistung · Phase 03
Umsetzen" raus, Pfeil und zwei CTAs im Hero, Bildmodul mit dem NOEY-Laptop und
Betonstruktur, Ziffern raus, Kundenstimmen und Kontaktmodul übernommen. Die
beiden Einstiegsabsätze sind zu einem zusammengefasst. „Warum ist das wichtig"
steht eine Sektion höher, der Strich über „Die richtige Eingriffstiefe" ist
weg, der technische Hinweis sitzt rechts auf der Oberlänge der Copy, und die
beiden Karten unter „Weiterdenken" liegen exakt auf der Oberlänge der Eyebrow.
Das dunkle Zitatband der Seite bleibt, wie es war.

**Abstände genormt.** Zwischen Copy und Knopfzeile im Hero liegen auf beiden
Seiten 48 Pixel, zwischen den beiden CTAs ebenfalls, beides aus dem Token
`--s5`.

**Zwei Fehler von gestern behoben.** Das Personenmodul auf den 44
Projektseiten hatte eine gerundete Bildkante neben einer eckigen Korallfläche,
dadurch lag an der Naht das Papier frei. Jetzt sind nur die Außenecken
gerundet, die Korallfläche ist von zwei auf 2,45 Teile verbreitert. Die
Bildcontainer im Projekte-Mega-Menü sind wieder eckig.

Cache-Buster v=255.

## 29.11.2026 – Zitatmodule, Preisstufen, Aktivierungsflächen

**Zitatmodule neu gebaut.** Vorbild sind die Personenmodule auf „Über uns":
Porträt groß in der rechten Spalte, farbige Karte links darübergelegt, Zitat
und Nennung in der Karte. Alle Porträts laufen im Quadrat mit Fokus im oberen
Bildviertel, damit Hoch- und Querformate gleich sitzen. Im unteren Bilddrittel
liegt die Betonstruktur, eingefärbt in der Projektfarbe und multipliziert; in
der Schnittmenge mit der Karte invertiert sie. Die Schriftgrößen der Zitate
standen auf 33 Seiten als Inline-Style im HTML und sind jetzt zentral geregelt:
Zitat in Grotesk, Name und Funktion in Arame. Poodlewohl und The MOC haben kein
Porträt und behalten die volle Breite.

**Zitat bei goSchneider nach oben.** Es stand als einzige der 35 Seiten hinter
der Bildwelt und sitzt jetzt wie überall hinter dem Ergebnis.

**Preisstufen umbenannt.** Aus „Fokussierter Markenstart", „Vollständiger
Markenaufbau" und „Neuordnung mit Rebranding" werden 01 Markenstart,
02 Markenauftritt und 03 Markenumbau, an 43 Stellen auf fünf Seiten
einschließlich der Service-Objekte in den strukturierten Daten. Neu davor
steht 00 Einzelne Bausteine ab 1.950 €, damit die erste Zahl auf der Seite
nicht 20.000 € ist. Die drei Zielgruppenzeilen benennen jetzt den Grund für
den Preisunterschied: beweisen, ausrollen, sortieren.

**Aktivierungsflächen über dem Footer.** Das Bild zog sich in die volle
Spaltenhöhe und schnitt aus dem 3:2-Original einen hochformatigen Ausschnitt.
Es ist jetzt auf 3:2 festgelegt, unten verankert und bei 560 Pixeln gedeckelt.
Auf `situation-marke-nicht-mitgewachsen` fällt die Section damit von 1024 auf
894 Pixel.

**Sprungnavigation auf der Leistungsseite.** Sie lag mit `z-index:101` über
dem Header und verdeckte ihn beim Hochscrollen. Jetzt rutscht sie unter den
Header und wandert zurück, sobald er verschwindet.

**Magazin-Pop-up stillgelegt.** `data-autostart="false"` auf allen 164 Seiten,
der seitliche Button bleibt sichtbar. Der Code bleibt liegen, reaktivierbar
durch Entfernen des Attributs.

**Mega-Menü: Anlässe als Kacheln.** Die Trennlinien sind raus. Jeder Anlass
steht jetzt als Fläche auf Paper Deep mit Pfeil oben rechts, beim Überfahren
kippt sie auf Ink mit hellem Text, wie die Leistungskacheln auf der
Leistungsseite. Dadurch ist auf den ersten Blick klar, dass die Fünf klickbar
sind.

**Bildkanten mit der Rundung aus dem Logo.** Neues Token `--radius-media`,
clamp(12px, 1vw, 18px), abgeleitet vom Button-Radius, der seinerseits aus dem
C des Logos kommt. Es liegt auf allen Bild- und Videocontainern:
Projektbilder, Galerien, Teaser, Porträts, Werte- und Personenbilder,
Zitatmodul samt farbiger Karte, Video-Standbilder im Button-Radius, die Bilder
im Rezensions-Karussell, die Stimmen-Module und die Fallbeispiele im Mega-Menü. Flächen,
die aus dem Satzspiegel laufen, bleiben an der offenen Kante gerade, Hero und
ganzseitige Galeriebilder bleiben eckig.

**Projektgalerien gerundet.** Leadbild, Mosaikkacheln und Videokacheln auf den
Projektseiten tragen dieselbe Rundung wie die übrigen Bildcontainer.

**„Wofür wir stehen“ neu aufgebaut.** Mehr Abstand zum Hero, der Titel steht
über dem Bild statt darunter und eine Stufe kleiner, die vier Kacheln stehen
auf einer Linie und faden nacheinander ein, 140 Millisekunden Versatz je
Kachel. Ein vertikaler Versatz war kurz drin und wieder raus, er hat die Reihe
auseinandergerissen. Alle vier Titel tragen jetzt einen festen Umbruch und
laufen zweizeilig, dazu hält eine Mindesthöhe die Zeile. Damit sitzen die
Bildoberkanten exakt auf einer Linie. Die vier lesen sich jetzt als Module wie
die Schritte auf der Erstgesprächsseite: Linie über der Reihe, senkrechte
Trennstriche dazwischen, gleiche Innenabstände. Gestapelt auf dem Handy
entfallen Trennstrich und Innenabstand. Die äußeren Module geben ihren
weggenommenen Rand auf die jeweils andere Seite, damit alle vier Bilder gleich
groß sind und die Reihe trotzdem am Satzspiegel bündig bleibt.

**Heroes aufgeräumt.** Auf der Projekteseite stehen Copy und Knopf jetzt
eingerückt auf der Linie des Pfeils, der Knopf unter der Copy statt daneben,
wie auf Leistungen und den Situationsseiten. Die Headline bricht nach „Vision“
um. Dafür musste das Wortmasken-Skript angepasst werden: Es las bisher nur den
Textinhalt und verwarf gesetzte Umbrüche, jetzt zerlegt es Abschnitt für
Abschnitt und setzt die Umbrüche wieder ein.

**Drei Eyebrows entfernt.** „Erstgespräch“, „Unsere Leistungen von Strategie bis
Umsetzung“ und „Wo wir helfen können · 01/05“ auf allen fünf Situationsseiten.

**Leistungs-Hero auf Fensterhöhe.** Er lief mit eigenen Abständen und war bei
1440 mal 900 Pixeln nur 551 Pixel hoch, darunter blitzte die Korallfläche des
Schnelleinstiegs ins erste Fenster. Jetzt gelten dieselben Abstände wie auf den
übrigen Seiten, dazu eine Mindesthöhe von 100svh. Im ersten Fenster steht damit
nur der Hero, geprüft bei 1280, 1440, 1920 und 390 Pixeln. Die Eyebrow
„Schnelleinstieg" ist raus.

**Passende Projekte wie auf der Projekteseite.** Die Teaser unter den
Situationsseiten standen in zwei breiten Spalten mit kleinem Namen und
Kategorie darunter. Sie stehen jetzt in drei Spalten und tragen dieselbe
Auszeichnung wie die Projektkacheln: Name in Arame, Kategorie rechts daneben in
Koralle, darunter die Beschreibung aus der Projekteseite. Die Bildcontainer
laufen alle im Verhältnis 3:2, dazu kommt der Wisch-Aufbau der Projektkacheln
mit 90 Millisekunden Versatz je Spalte. Breakpoints bei 900 und 560 Pixeln,
zwei Spalten und eine.

**Projektteaser auf den Branchenseiten.** Zehn Seiten zeigten unter „Beispiele
unserer Arbeit" drei bis fünf Bilder im 16:9 mit einem 11 Pixel großen Namen
darunter. Sie tragen jetzt dasselbe Raster wie die Situationsseiten: 3:2, Name
in Arame, Beschreibung darunter, Wisch-Aufbau beim Scrollen. Die Kategorie
bleibt weg, die Seite selbst ist die Kategorie. Die Bilderreihen auf der
Branchenübersicht sind unberührt, sie führen auf die Projekteseite und nicht
auf einzelne Projekte.

**Lieblings-Zahnarzt mit dem Motiv der Projektseite.** Der Teaser zeigte die
Wartezone, jetzt steht dort der Empfang mit dem leuchtenden Z-Signet, also das
Bild aus dem Hero. Dazu zwei Webp-Fassungen mit 800 und 1600 Pixeln Breite, 22
und 66 Kilobyte statt 492.

**Korallfläche der Leistungsseite im Satzspiegel.** Der Schnelleinstieg lief
über die volle Fensterbreite. Er steht jetzt als Fläche auf dem Satzspiegel,
mit eigenem Innenabstand und der Logo-Rundung, bündig mit allen anderen
Inhalten. Geprüft bei 390, 700, 1000, 1440 und 1920 Pixeln.

**Vier Schritte auf der Erstgesprächsseite neu getextet.** „So geht es für
euch los", „Das finden wir schnell heraus", „So geht es konkret weiter" sagten
nicht, was passiert. Jetzt stehen dort das Gespräch selbst, der Austausch, die
Reihenfolge der Schritte und das Angebot nach 24 Stunden: „Ihr schildert eure
Aufgabe", „Wir lernen uns kennen", „Die Reihenfolge wird klar", „Angebot in 24
Stunden". Der Abschnitt hatte bisher gar keine h2, zwischen der h1 und den vier
h3 klaffte eine Ebene. Eine unsichtbare Überschrift schließt sie. Alle vier
Headlines
laufen über zwei Zeilen, dazu hält eine Mindesthöhe die Zeile: Die Copy
beginnt in allen vier Spalten auf derselben Höhe, bei 1600, 1024, 820 und 390
Pixeln.

**Betonstruktur läuft in den Schnelleinstieg hinein.** Sie saß bisher ganz
innerhalb der Korallfläche. Jetzt beginnt sie im Hero darüber und läuft in die
Fläche hinein, 56 bis 130 Pixel je nach Fensterbreite. Außerhalb steht sie als
Korallstruktur auf Paper, innerhalb multipliziert sie auf Koralle, an der
Boxkante kippt sie also um. Beide Teile liegen auf derselben Geometrie, die
Struktur läuft durch. Der obere Teil liegt hinter dem Hero-Text, geprüft bei
1920, 1600, 1024, 700 und 390 Pixeln auf Überschneidung mit dem Fließtext.

**Marke in der Sprungnavigation der Leistungsseite.** Der Abschnitt, in dem man
gerade steht, steht jetzt in Koralle und bekommt einen Strich darunter.
Umgeschaltet wird dort, wo die Sprungmarke sitzt, also direkt unter der
klebenden Leiste. Nach einem Klick leuchtet genau der angesprungene Punkt, ganz
oben auf der Seite keiner. Die Leiste trägt `aria-current`.

**Trennlinie unter dem Hero auf Über uns entfernt.** „Wofür wir stehen" trug
noch `sec--line`. Die anderen Abschnitte der Seite behalten ihre Linie.

**Projekt-Fit auf Über uns gestrafft.** Die Eyebrow „Projekt-Fit" und der Satz
„Nicht jedes Unternehmen passt zu CONCRETE. Und das ist bewusst so." sind raus.
Die Headline heißt jetzt „Welche Kunden zu CONCRETE passen." und läuft
zweizeilig.

**Phasen-Abschnitt auf der Startseite.** Der Satz „Vier Phasen, ein klarer
Prozess, von der Analyse bis zur Markenführung nach dem Launch." in der rechten
Spalte ist raus. „Vier Phasen" steht jetzt in der Headline: „Vier Phasen:
Verstehen. Definieren. Umsetzen. Begleiten.", über die volle Breite und mit
festem Umbruch nach „Definieren." zweizeilig, ab 560 Pixeln aufwärts.

**Breite Linie im Footer entfernt.** Unter dem CONCRETE-Schriftzug lag eine
Linie über die ganze Breite, `border-top` auf `.footer-main`. Sie ist raus, auf
allen 164 Seiten. Die kurzen Linien unter den Spaltentiteln und die Linie über
der Rechtszeile bleiben.

**„Wie wir helfen" als Karten.** Die drei Punkte standen frei auf Paper. Jetzt
sitzt jeder in einer Korallkarte mit der Logo-Rundung, oben links die Ziffer 01
bis 03 in Arame, darunter Titel und Text. Der lange Markenpfeil, der vorher über
dem Titel lief, ist raus. Die Karten einer Reihe sind gleich hoch, der Abstand
zwischen ihnen ist von 44 auf 20 Pixel gefallen. Die Trennlinien über und unter
dem Abschnitt sind weg, auf allen fünf Situationsseiten. Die drei Karten faden
nacheinander ein, 140 Millisekunden Versatz je Karte.

**Hinweistexte aus vier Leistungs-Heroes nach unten.** Website Design,
Corporate Design, Package Design und Markenpositionierung trugen seit dem
27.11. einen dritten Absatz im Hero, der Umfang und Dauer nannte. Er steht
jetzt am Ende des ersten Inhaltsabschnitts. Die Dauer bleibt im Hero sichtbar,
sie steht in der Eyebrow. Die Heroes sind dadurch 90 bis 110 Pixel kürzer.

**Gegenüberstellungen richten sich an der Headline aus.** In den zweispaltigen
Überschriftenmodulen begann die rechte Spalte auf Höhe des Eyebrows. Sie sitzt
jetzt auf der Oberlänge der Headline, versetzt um Eyebrow-Zeile plus Abstand.
Die Regel greift nur, wo links ein Eyebrow steht, und fällt unter 820 Pixeln
weg, wo die Spalten untereinander laufen.

**Kompetenz-Headline zweizeilig.** „Alles, was eure Marke braucht. Aus einer
Hand.“ lief dreizeilig mit „Hand.“ allein in der letzten Zeile. Fester Umbruch
nach „Marke“, dazu 26 statt 20 Zeichen Zeilenbreite nur für diese Überschrift.

**Magazin-Button erst unter dem Hero.** Der seitliche Button stand bisher schon
über dem Titelbild. Er erscheint jetzt, sobald der Hero zu zwei Dritteln
durchgescrollt ist, auf Seiten ohne Hero nach 80 Prozent Fensterhöhe.

**Liste „Wir arbeiten mit Unternehmen, die“.** Sie las sich wie Fließtext in
einer Tabelle. Jetzt steht jeder Punkt in Ink, fett, eine Stufe größer, mit der
Pfeilspitze der Marke davor.

**Linien aus dem Designsystem.** Die tote Basisregel `.team article` ist raus.
Oberhalb von Bildern gibt es damit keine Linien mehr. Listentrenner und
Abschnittslinien bleiben, sie gliedern Text, nicht Bilder.

**Methodenraster mit Pfeilspitze.** Die vier Phasen auf Über uns stehen ohne
Linie, dafür folgt auf 01, 02 und 03 die Pfeilspitze der Marke aus
`assets/arrow.svg`, rund 29 Pixel groß in Koralle. Sie führt das Auge nach
rechts zur nächsten Phase. Nach 04 steht keine, dort geht es nicht weiter.
Gestapelt auf dem Handy ist sie aus, dort zeigt sie ins Leere, und die Linien
bleiben als Trennung.

**Über uns ohne Trennlinien.** Über den vier Bildern unter „Wofür wir stehen“
und über den Partnern in der Netzwerkliste standen Linien, die nichts trennen.
Beide sind raus, die Abstände bleiben.

**Hero der Startseite.** Die Headline bricht jetzt fest nach „Unternehmen“ um,
„in Bewegung.“ steht geschlossen in Zeile drei. Auf dem Handy war die Schrift
dafür zwei Prozent zu groß, sie liegt jetzt bei 12,3vw statt 13,2vw, damit es
auch dort bei drei Zeilen bleibt. Die Headline steht komplett in Weiß, der Korallakzent
auf „in Bewegung“ ist raus. Pfeil, Copy und Buttons rücken jetzt wie auf Über
uns um den Satzspiegel-Indent ein, 222 Pixel gegenüber der Headline.

**Videomodule neu sortiert.** Der Titel stand mittig neben dem Standbild, das
Wort „Video“ als eigene Spalte rechts, der Play-Knopf unten links. Jetzt steht
der Titel oben, „Video“ sitzt als Label oben links im Standbild und der
Play-Knopf unten rechts. Gilt für alle Videomodule, die Regeln liegen zentral.
Auf kleinen Schirmen war das Label bisher ausgeblendet, das entfällt. Der Titel
bricht bei 24 Zeichen um, damit neben dem Standbild keine einzelne lange Zeile
mit viel Leerraum darunter steht.

**Mega-Menü „Wo wir helfen können“ aufgeräumt.** Die Intro-Spalte „Relevanz“
belegte ein Drittel der Breite für einen Satz, der nichts erschließt. Sie ist
raus, die fünf Anlässe stehen in drei Spalten. Das Menü ist damit 454 statt
rund 700 Pixel hoch. Unter 1100 Pixeln Fensterbreite bleiben es zwei Spalten.
Das Menü „Projekte“ behält seine Intro-Spalte.

**Zitatmodule mobil ohne Überlappung.** Die Karte lag auf dem Handy mit
negativem Rand über dem Foto und schnitt das Markenlogo ab. Jetzt steht das
Foto im 4:5 oben und die Karte bündig darunter, beide über die volle Breite,
wie die Personenmodule auf Über uns. Das Parallax auf dem Zitatbild ist mobil
aus, es verschob den Anschluss um ein paar Pixel.

**Definitionssatz aus den Heroes in die strukturierten Daten.** Auf den zehn
Branchenseiten stand unter dem Lead ein vierter Textblock, der die Firmierung,
die Zielgruppe und die vier Leistungen in einem Satz zusammenfasste. Für Leser
wiederholte er den Lead. Gleichzeitig hatten alle zehn `WebPage`-Objekte eine
leere `description`. Der Satz steht jetzt dort, der Absatz ist raus, das
zugehörige CSS ebenfalls. Die Gauntlet-Regel prüft statt `.geo-def` die
`description` im Markup.

**Textbreiten auf der ganzen Seite.** Die Zeilenlängen im Fließtext lagen
zwischen 44 und 76 Zeichen und zogen den mittelachsigen Aufbau in die Länge.
407 Stellen in 151 Dateien sind jetzt um rund ein Drittel breiter, gedeckelt
bei 80 Zeichen: 44 auf 58, 52 auf 68, 62 auf 78, 76 auf 80. Maße bis 34 Zeichen
bleiben, sie steuern den Umbruch der Überschriften. Ein Absatz auf einer
Branchenseite läuft damit auf 712 statt 560 Pixel.

**Family & Kids: Hero mit ergobag-Motiv.** Rechts im Hero steht jetzt das
Kampagnenmotiv mit der Zuckerwatte, randlos nach rechts, mit Parallax und
bündigem Abschluss an der Unterkante des Heroes. Unter „Mit ergobag fing es an"
steht das Kampagnenmotiv „Aufsetzen. Durchstarten.", verlinkt auf die
Projektseite. Die Schaufensteraufnahme bleibt der Projektseite vorbehalten.

**Hochformate in den Aktivierungsflächen getauscht.** Zwei Situationsseiten
nutzten Porträts im Format 1600 mal 2405. Im 3:2-Rahmen blieb davon nur ein
Ausschnitt übrig. Beide laufen jetzt mit dem querformatigen Motiv, das auch auf
der Startseite steht. Auf „Über uns" steht in der Kontaktsektion das Foto von
Wolfram mit dem Buch.

**Family & Kids: ergobag-Motiv.** Unter „Mit ergobag fing es an" steht jetzt
das Kampagnenmotiv „Aufsetzen. Durchstarten." über die volle Satzspiegelbreite,
verlinkt auf die Projektseite. Die Seite hatte bis dahin kein einziges Bild aus
der Kinderwelt über dem Beispielraster.

**Aktivierungsfläche: der eigentliche Fehler.** Das Parallax-Skript legt einen
`div.img-plx` um jedes Bild in `.inquiry__media`. Die Regel `img{height:100%}`
griff dadurch nicht mehr auf den Rahmen, sondern auf einen Wrapper ohne feste
Höhe. Das Bild nahm seine natürliche Höhe an, bis zu 1.260 Pixel, und lief bei
`overflow:visible` bis in den Footer. Jetzt füllt der Wrapper den Rahmen
absolut, der Rahmen schneidet ab, und ein Platzhalter mit `padding-top:66.667%`
hält das 3:2 über die eigene Breite. Damit schließt das Bild oben mit dem Text
und unten mit der Korallfläche ab, bei jeder Fensterbreite. Geprüft bei 1440,
1858 und 390 Pixeln.

**Leerraum auf der Erstgesprächsseite.** Unter dem vierten Schritt standen
mobil bis zu 340 Pixel Nachlauf, damit die Karte beim Scrollen kleben kann.
Der Nachlauf liegt jetzt bei höchstens 170 Pixeln, die Lücke zwischen „Euer
Angebot kommt schnell" und „Wer euch gegenübersitzt" fällt von 326 auf 148
Pixel.

**Mobile Navigation aufgeräumt.** Der Magazin-Eintrag ist raus, ebenso das
Label „Nächster Schritt". „Projekt anfragen" steht jetzt als breiter Knopf
direkt unter „Über uns", über die volle Menübreite.

**Akkordeons laufen weich auf.** Alle FAQ- und Aufklapp-Module auf der Seite
sprangen bisher hart. Jetzt animiert `::details-content` die Höhe über 460ms
mit einer Expo-Kurve, dazu eine kurze Überblendung des Inhalts. Browser ohne
`interpolate-size` verhalten sich wie bisher.

**Mobiler Fehler in der Aktivierungsfläche.** Das `min-height` von 280 Pixeln
zwang das Bild über das Seitenverhältnis 3:2 auf 420 Pixel Breite. Auf einem
412 Pixel breiten Gerät lief es samt Textspalte aus der Korallfläche heraus.
Unter 900 Pixeln gilt jetzt nur noch das Seitenverhältnis.

**Kleinigkeiten.** Teaser-Headlines auf der Startseite laufen über zwei Zeilen
(32ch statt 26ch). „circa" ist an 51 Stellen zu „ca." geworden. Der
Praxis-Ticker läuft nach links, also mit der Leserichtung.

Cache-Buster v=211.

## 28.11.2026 – Projektjahre, Kundengrößen korrigiert, Alt-Texte

**Projektjahre auf allen Projektseiten.** Alle 44 Cases tragen jetzt ihr
Jahr, sichtbar im Projektüberblick und als `datePublished` am
CreativeWork-Objekt. ergobag steht mit „2009 bis 2021" und zusätzlich
`temporalCoverage`. Ein Datum ist einer
der vier gemessenen Faktoren, nach denen Antwortmaschinen Quellen auswählen;
bis heute trug keine Projektseite eines.

**Zwei Kundengrößen waren falsch.** Für Waldemar Link stand „rund 620 bis 640
Mitarbeitende weltweit" aus einem Datenportal. Die eigenen
Stellenausschreibungen des Unternehmens nennen rund 1.200, davon etwa 900 in
Deutschland. Für Die Haftpflichtkasse stand die Zahl aus dem Geschäftsbericht
2023 (431); der Bericht 2025 nennt 477 zum Stichtag. Beide Angaben sind auf
der Faktenseite, in der Erstgespräch-FAQ und auf der LINK-Projektseite
korrigiert, dazu in `fakten.yaml` mit neuer Quelle.

**Zitat von Lena Wilms auf der LINK-Seite.** Es lag bisher nur im
Rezensionsband. Jetzt steht es als eigenes Zitatmodul hinter dem Ergebnis,
mit Foto, Funktion und Firmierung. Die Flächenfarbe ist aus dem Hero-Bild
abgeleitet, Kontrast zum Text 7,43:1.

**Award-Logos im Footer.** Die vier Verweise trugen ihren Namen nur im
`aria-label`, das Bild war leer ausgezeichnet. Ein Crawler, der nur
Alt-Texte liest, fand sie nicht. Der Name steht jetzt im Alt-Attribut, das
doppelte `aria-label` ist entfallen. Preflight-Regel entsprechend angepasst.

**Sitemap und Indexierung.** `lastmod` stand für alle 164 Seiten auf dem
6. November, obwohl die Website seitdem umgebaut wurde. Jetzt aus der
Versionsverwaltung. IndexNow mit allen 164 URLs angestoßen, Antwort 200.

**Validierung.** Preflight und SEO-Gauntlet über 164 Seiten ohne Befund,
Desktop und Mobil geprüft. Cache-Buster auf 206.

## 27.11.2026 (abends) – Ergebnis und Stimme nach oben, Podcast, Hero-Raster

**Projektseiten, alle 44.** Das Ergebnis-Modul mit der Gegenüberstellung
Ausgangspunkt gegen Ergebnis steht jetzt an vierter Stelle statt in der
Seitenmitte, im Median nach 10 Prozent des Seitentextes statt nach 44. Die
33 Cases mit Kundenzitat zeigen es direkt danach. Reihenfolge überall: Hero,
Projektüberblick, Herausforderung, Ergebnis, Zitat. Bei `case-goschneider`
war Tag-Zählung statt Mustersuche nötig, dort steckt eine Section in der
anderen. Die LINK-Seite hat zusätzlich Eckdaten und einen Claim als Muster
für die übrigen Cases.

**Erstgesprächsseite.** Die Kundenstimmen stehen vor den Fragen statt
dahinter. Der Terminblock sitzt als Coral-Kasten rechts neben dem Akkordeon
und bleibt beim Scrollen stehen; das Muster `.next-band` lag ungenutzt im
Stylesheet. Neuer Abschnitt „Wer euch gegenübersitzt" mit Foto und Video.
Hero: Copy und Markenpfeil auf einer eingerückten Linie, Primärbutton coral
gefüllt mit Ink-Text (Kontrast 7,25:1), Wording von „Freie Termine ansehen"
auf „Termin aussuchen".

**Heroes mit Markenpfeil, 12 Seiten.** Neue Klasse `page-head--indent`:
Pfeil und Copy rücken auf `var(--indent)` ein, die Headline bleibt am
Satzspiegel. Das Grunge-Modul im Hero wuchs auf fünf Seiten von
`clamp(220px,28vw,480px)` auf `clamp(340px,40vw,760px)`.

**Faktenseite.** Herkunft und Entwicklung (2009 aus dem ergobag-Branding,
GmbH seit 2013), Handelsregister, USt-ID, Märkte, 25 bis 30 Projekte pro
Jahr, 106 Marken, 44 Projektbeispiele, Projektgrößen mit Dauer,
Schwerpunkte, Google-Bewertung. Abschnittsziffern laufen jetzt durch,
vorher trugen zwei Abschnitte die 03. Organization-Markup auf Faktenseite
und Startseite um `legalName`, `foundingDate`, `vatID`, Handelsregister und
beide Gründer als `Person` erweitert, dazu `Service` mit `offers` für die
drei Projektgrößen. Faktenseite im Footer verlinkt, auf allen 165 Seiten.

**Family und Kids.** Logoleiste mit 24 Marken nach dem Muster der
Startseite, Schwarzwaldkind aus dem Drive-Archiv ergänzt (EPS nach SVG über
Ghostscript). LÄSSIG und WiRTH laufen über `grayscale`, weil ihre Flächen
unter `brightness(0)` zu schwarzen Klötzen werden; Schwarzwaldkind bleibt
ungefiltert, damit die Negativschrift der Banderole erhalten bleibt.

**Podcast.** Die Folge „Corporate Design: Brauchts das für Behörden? #47"
aus dem Podcast Kleinstadtniveau (12.10.2023, 1:22 h) steht als Player auf
`corporate-design` und `ueber-uns`, als Zeile bei den Vertrauenssignalen
der Faktenseite und als `PodcastEpisode` an Wolframs Person-Objekt.

**Sortlist-Badge.** Es lud über ein Script von sortlist.de, das auf die
Marketing-Zustimmung wartete. Seit dem Wegfall des Cookie-Banners war es nie
sichtbar. Das SVG liegt jetzt im Projekt, ohne Drittanbieter-Request. Die
Preflight-Regel prüft entsprechend das Gegenteil von vorher.

**Korrektur.** Lena Wilms steht im Rezensionsband jetzt als Head of Human
Resources bei der Waldemar Link GmbH & Co. KG, vorher „HR, LINK GmbH + Co. KG".

**Entschieden.** Kennzahlen zur Wirkung bei Kunden gibt es nicht und wird es
nicht geben; Q18 aus Christians Audit ist damit beantwortet. Die drei
Preisgrößen bleiben im FAQ-Akkordeon der Erstgesprächsseite.

**Personenbereich mobil, Korrektur.** Auf dem Handy verdeckte das Foto den
zweiten Absatz, und das Video stand vor dem Bild. Ursache war eine Regel in
`site.css`, die `.eg-video` mit `!important` und einem negativen Rand von
268 Pixeln nach oben zieht. Sie gehört zum Klebeeffekt der vier Ablaufschritte
und galt bisher für jedes Video auf der Seite. Sie ist jetzt auf
`.eg-steps + .eg-video` begrenzt, greift also nur noch, wenn das Video direkt
auf die Schritte folgt, wie auf der Kontaktseite. Der Personenbereich stapelt
mobil über Flex in fester Reihenfolge: Headline, Text, Bild, Video. Auf dem
Desktop bleibt es bei Text und Video links, Bild rechts.

**Validierung.** Technischer Preflight und SEO-Gauntlet über 164 Seiten ohne
Befund, Desktop und Mobil im Browser geprüft, Klickwege mit echten
Mausklicks getestet. Cache-Buster auf v=202.

## 27.11.2026 – WebPage-Objekt mit Organisationsverweis und Änderungsdatum

- Jede der 164 Seiten trägt jetzt ein `WebPage`-Objekt im JSON-LD, das über
  `isPartOf` auf die Website und über `publisher` auf
  `https://www.concrete-designs.de/#organization` verweist. Die Organisation
  bleibt einmal vollständig beschrieben, statt 164 Kopien derselben Adresse.
  Vorher hatten drei Seiten ein solches Objekt.
- Dasselbe Objekt trägt `dateModified`, gefüllt aus dem letzten Git-Datum der
  Datei. Damit stimmt das Datum immer und muss nicht gepflegt werden.
- Erzeugt von `tools/webpage-schema.py`. Das Skript ist wiederholbar und
  aktualisiert vorhandene Objekte, statt sie zu verdoppeln. Probelauf mit
  `--trocken`.
- Korrektur: Die FAQ-Auszeichnung auf `was-kostet-ein-marken-setup-bei-euch`
  trug noch die alte Antwort „Es gibt keinen festen Preis“, während sichtbar
  seit heute die drei Größenordnungen stehen. Markup und Seite sind wieder
  gleich. Strukturierte Daten müssen den sichtbaren Inhalt abbilden.
- Noch offen, aus dem Bestand: Auf `ist-eine-website-nach-der-migration-wartungsfrei`
  und `uebernehmet-ihr-nur-die-strategie-oder-auch-design-und-umsetzung` weicht
  der Antworttext im Markup ebenfalls vom sichtbaren Text ab.
- Validierung: technischer Preflight und SEO-Gauntlet für 164 Seiten ohne Befund.

## 27.11.2026 – Dauern auf Phasen- und Leistungsseiten, Erstgespräch gestrafft

- Die vier Phasenseiten tragen die Dauer im Eyebrow: „Phase 01 von 04 · circa 2
  Wochen“. Für Begleiten steht dort „laufend“, weil diese Phase kein Ende hat.
  Auf der Leistungsübersicht steht die Angabe als Coral-Zeile unter jeder Phase.
- Vier Leistungsseiten nennen jetzt ihre Dauer, im Eyebrow und in einem Satz
  darunter, der die Spanne erklärt: Corporate Design circa 4 Wochen (2 bis 3 bis
  zur Präsentation), Website-Design 2 bis 6 Wochen je nach Umfang, Package Design
  circa 4 Wochen bei drei bis fünf Formaten, Markenpositionierung circa 2 Wochen.
- Grundsatz dahinter, von Wolfram am 27.11.2026: Die Arbeitszeit ist konstant, die
  Gesamtdauer schwankt mit Freigaben und Projektgröße. Deshalb steht auf jeder
  Seite neben der Zahl ein Satz dazu, wovon die Spanne abhängt.
- Damit nennen 16 Seiten eine Dauer, vorher war es eine.
- Auf der Erstgesprächsseite sind der Einleitungsabsatz und die korallfarbene
  Orientierungsbox entfernt. Der Abschnitt besteht jetzt aus Überschrift und den
  14 Fragen. Die Budgetangaben stehen weiterhin in Frage 12 und auf der
  Preisseite.
- Alle Werte in `fakten.yaml` unter `phasen` und `bearbeitungszeiten`.
- Validierung: technischer Preflight und SEO-Gauntlet für 164 Seiten ohne Befund.

## 27.11.2026 – Budget-Abschnitt auf der Leistungsübersicht ausgebaut

- Der Abschnitt 05 zeigte nur drei Zahlen. Jetzt trägt jedes der drei Felder
  Budget, Dauer und den Leistungsumfang in einem Satz.
- Darunter stehen fünf Fragen als Akkordeon, im selben Muster wie auf der
  Erstgesprächsseite: Mindestbudget, Eigenleistungen, einzelne Leistungen,
  Dauer, individuelles Angebot. Die Antworten stammen aus Christians Kurzfassung
  für das Erstgespräch.
- Der Budget-Abschnitt ist als `#budget` verankert und steht als „05 Budget“ in
  der Sprungnavigation oben auf der Seite, neben den vier Prozessschritten.
- Korrektur: Die Dauer- und Umfangszeilen in den Feldern standen in einer
  Serifenschrift, weil die Schrift dort als `"Roc"` angegeben war. Auf der
  Website heißt sie `"Grotesk"`, nur im Magazin `"Roc"`. Zwei Stellen korrigiert.
- Die Orientierungszeile im Erstgespräch sitzt jetzt auf einer Coral-Fläche und
  hat die Größe des Fließtextes. Vorher stand sie größer und nur eingerückt, was
  zusammen mit Headline, Copy und Link zu viele Stufen ergab.
- Auf `was-kostet-eine-veraltete-website` steht der Verweis auf die Preisseite
  jetzt als vierte Kachel im Block der weiterführenden Fragen. Vorher hing er
  als loser Absatz hinter diesem Block.
- Validierung: technischer Preflight und SEO-Gauntlet für 164 Seiten ohne Befund.

## 27.11.2026 – Zwei Textfehler, Einzug der Kurzantworten, Kapitelziffern

- „Übernehmet ihr“ heißt jetzt „Übernehmt ihr“, an allen fünf Stellen der Seite:
  Titel, OG-Titel, JSON-LD, Breadcrumb und Überschrift. Die URL bleibt, damit
  keine Weiterleitung nötig wird.
- In der Positionierungs-FAQ hing am Ende der Kurzantwort der Satzteil „ein Logo
  und ein Designsystem“. Entfernt, an allen vier Stellen im Dokument.
- Die Kurzantworten behalten ihren Einzug von 24 Pixeln, nachdem die
  korallfarbene Senkrechte entfernt wurde. Nur die Linie ist weg, die Einrückung
  bleibt.
- Die Kapitelziffern in den Wissensartikeln brachen zweizeilig um. Bei 1440
  Pixeln Fensterbreite brauchte die zweistellige Zahl 70 Pixel, die Spalte bot
  72, also zwei Pixel Reserve. Die Ziffer ist jetzt umbruchsicher, die Spalte
  wächst von `clamp(56px,5vw,84px)` auf `clamp(60px,5.6vw,92px)`. Cache-Buster
  für `knowledge-article.css` auf v=9, 13 Seiten.
- Validierung: technischer Preflight und SEO-Gauntlet für 164 Seiten ohne Befund.

## 27.11.2026 – Korallfarbene Senkrechte entfernt, Trennlinien ins Raster

- Die senkrechte Coral-Linie vor den Kurzantworten ist kein Gestaltungsmittel
  der Marke. Sie stand auf 45 Fragenseiten vor `.kurz` und seit heute auch vor
  der Budgetzeile im Erstgespräch. Entfernt, zusammen mit dem Einzug. Die
  Kurzantwort bleibt durch Schriftgröße und Ink-Farbe hervorgehoben.
- Die Trennlinien zwischen den Abschnitten liefen über die volle Fensterbreite,
  weil die Seiten `.sec{border-top}` lokal setzten. Auf 86 Seiten steht jetzt
  dasselbe Muster, das `section.sec--line` in `site.css` schon verwendet: die
  Linie als `::before`, begrenzt auf Satzspiegel und Innenabstand. Damit endet
  sie auf derselben Kante wie der Inhalt.
- Geprüft bei 1440 und bei 375 Pixeln Fensterbreite: Die Linie rückt links und
  rechts um `var(--pad)` ein, bei 1440 also 46 Pixel.
- Validierung: technischer Preflight und SEO-Gauntlet für 164 Seiten ohne
  Befund, `git diff --check` erfolgreich.

## 27.11.2026 – Preisangaben auf Logoseite, Leistungsübersicht und Website-Artikel

- `was-kostet-ein-logo-design.html` nennt am Artikelende erstmals einen eigenen
  Preis: 1.950 bis 5.950 Euro netto für eine einzelne Logoentwicklung, mit der
  Einordnung, dass das Zeichen in den meisten Projekten aus der Positionierung
  heraus und zusammen mit Farbe, Typografie und Bildsprache entsteht. Bisher
  endete der Artikel mit dem Marktüberblick von 5 Euro bis einer Million, ohne
  Angabe für CONCRETE. Der neue Abschnitt steht auch im Inhaltsverzeichnis.
- `leistungen.html` bekommt vor dem Prozessabschnitt den Teaser „Was kostet ein
  Markenprojekt?“ mit den drei Budgets in denselben Faktenfeldern wie auf der
  Preisseite, als Abschnitt 05 in der vorhandenen Nummerierung.
- `was-kostet-eine-veraltete-website.html` verweist am Artikelende auf die
  Preisseite, falls aus der Modernisierung ein größeres Vorhaben wird.
- Validierung: technischer Preflight und SEO-Gauntlet für 164 Seiten ohne
  Befund, `git diff --check` erfolgreich, Teaser im Browser geprüft.
- Offen: Christians Briefing schreibt für die Erstgesprächs-FAQs „keine
  Einzelpreise“. Die Zahl auf der Logoseite ist eine bewusste Ausnahme, weil die
  Seite sonst die Frage im Titel nicht beantwortet. Sie lässt sich mit einem
  Absatz wieder entfernen.

## 27.11.2026 – Preise und Projektdauer auf der vorhandenen Preisseite und im Erstgespräch

- `was-kostet-ein-marken-setup-bei-euch.html` beantwortet die Frage jetzt mit
  Zahlen. „Kurz erklärt“ beginnt mit den drei Größenordnungen statt mit „Es gibt
  keinen festen Preis“.
- Budget und Dauer stehen je Projektbeispiel in zwei Feldern auf der
  Bildflächenfarbe `--paper-deep`, mit Coral-Label und der Zahl in Arame,
  getrennt durch zwei Pixel Fuge statt durch einen Rahmen. Auf schmalen Schirmen
  stapeln die Felder. Zur Auswahl standen drei Varianten, darunter eine mit
  Coral- und Ink-Fläche; Wolfram hat die ruhige gewählt, weil die Coral-Fläche
  im CTA-Block am Seitenende bereits gesetzt ist. Darunter stehen die drei Projektbeispiele aus Christians
  Briefing mit Budget, Dauer, Leistungsumfang und Ergebnis, dazu neun Fragen zu
  Preisen und Dauer. Die Seite hat jetzt sieben Abschnitte statt drei.
- Bewusst keine neue Preisseite. Eine zweite URL zur selben Frage würde mit der
  vorhandenen konkurrieren, und Christians Briefing schließt neue Seiten für
  bereits beantwortete Fragen aus.
- `erstgespraech.html` bekommt zwischen Ablauf und Kundenstimmen den Abschnitt
  „Fragen vor dem Erstgespräch“: eine sichtbare Orientierungszeile mit den drei
  Budgets und der Dauer, darunter 14 Fragen als Akkordeon. Die Budgetzeile steht
  offen, nicht eingeklappt, damit die Zahl auch ohne Klick gelesen wird.
- Frage 15 aus Christians Entwurf ist nicht übernommen, ihr Inhalt steht bereits
  im Intro der Seite.
- Drei Angaben sind gegenüber dem Briefing ergänzt: Frage 07 nennt 2009 als
  Ursprung, 2013 als GmbH und 25 bis 30 Projekte pro Jahr. Frage 09 nennt die
  Größen von Waldemar Link, Haftpflichtkasse und ergobag. Frage 14 verweist auf
  die Care-Pakete.
- Die Dauer des fokussierten Markenstarts steht auf sechs Wochen. Die beiden
  Briefings nannten vier und sechs Wochen, Wolfram hat sechs entschieden.
- Validierung: technischer Preflight und SEO-Gauntlet für 164 Seiten ohne Befund,
  `git diff --check` erfolgreich, beide Seiten im lokalen Browser geprüft.

## 27.11.2026 – Zwei statt drei Ansprechpartner auf den Branchenseiten

- Acht Branchenseiten versprachen die Zusammenarbeit „mit uns drei“ oder „mit uns
  dreien“: Architektur und Immobilien, Consulting IT und Finance, Event und
  Entertainment, Family und Kids, Food und Beverage, Marketing und Media,
  Recruiting und Startups. Neun Stellen stehen jetzt auf „mit uns beiden“.
- Die Über-uns-Seite nannte bereits zwei zentrale Köpfe. Daniel Fatemi steht dort
  unverändert im Netzwerk, zusammen mit 21 weiteren Partnern.
- Der Satz auf der Case-Seite von MDB Finance über die drei Gründer des Kunden
  bleibt unberührt.
- Validierung: technischer Preflight und SEO-Gauntlet für 164 Seiten ohne Befund.

## 27.11.2026 – Klick im Rezensionsband und Markenpfeile in den Fragenlisten

- Das Rezensionsband fing den Zeiger schon beim Aufsetzen ein
  (`setPointerCapture` im `pointerdown`). Dadurch ging das Klickereignis an das
  Band statt an den Knopf, und „Weiterlesen“ wie „Zum Projekt“ reagierten auf
  einen echten Mausklick nicht. Mit der Tastatur und per Skript funktionierten
  sie, was den Fehler lange verdeckt hat.
- Gezogen wird jetzt erst ab sechs Pixeln Bewegung, und der Zeiger wird erst
  dann eingefangen. Das ist dasselbe Muster, das das Logoband im selben Skript
  schon verwendet. Nach einem echten Zug verwirft ein Klick-Listener in der
  Capture-Phase den folgenden Klick, damit das Ziehen kein Zitat aufklappt und
  keinem Projektlink folgt.
- Geprüft mit echten Mausklicks: Öffnen und Schließen wirken, der Projektlink
  führt auf die Case-Seite, das Band lässt sich weiterhin ziehen
  (`scrollLeft` 0 auf 320), und beim Ziehen klappt kein Zitat auf.
- Die eckigen Aufzählungszeichen in den Fragenlisten (`ul.faql`) sind durch den
  Markenpfeil aus `assets/arrow.svg` ersetzt, auf 40 Seiten. Eine Seite,
  `website-design.html`, hatte den Pfeil schon; deren Regel ist jetzt der
  Standard. Damit folgt die Liste der Vorgabe aus AGENTS.md, die für
  Aufzählungen korallfarbene Pfeile verlangt.
- Cache-Buster auf `v=189` für `site.css` und `site.js`, erwartete Version in
  `tools/technical-preflight.py` nachgezogen.
- Validierung: technischer Preflight und SEO-Gauntlet für 164 Seiten ohne
  Befund, `git diff --check` erfolgreich, `node --check site.js` sauber.

## 27.11.2026 – Projektlink in den Rezensionskarten

- Jede Rezension führt jetzt auf das zugehörige Projekt. Der Link sitzt als
  kleine Coral-Pille im Bild, unten links gegenüber der Marke, und trägt den
  Text „Zum Projekt“ mit dem Markenpfeil aus `assets/arrow.svg`.
- Form: 11px, Innenabstand 6px auf 11px, CTA-Rundung, Ink auf Coral. Beim Hover
  wechselt die Fläche auf Papier, wie beim Videoteaser. Das korallfarbene
  „Weiterlesen“ im Zitat bleibt die einzige weitere Akzentfarbe der Karte.
- Gesetzt sind 36 Links auf 18 verschiedene Case-Seiten: 11 auf `index.html`,
  11 auf `erstgespraech.html`, 9 auf `branding-designagentur-hamburg.html`,
  5 auf `branding-designagentur-frankfurt.html`.
- Ohne Link bleiben Kidsbert und goodBytz, für beide gibt es keine Case-Seite.
  Sobald eine entsteht, kommt der Link nach demselben Muster dazu.
- Im Karussell erben die geklonten Karten den Link; das vorhandene Skript nimmt
  ihn über `tabindex="-1"` aus der Tabfolge, wie die übrigen Bedienelemente.
- Cache-Buster auf `v=188` für `site.css` und `site.js`, erwartete Version in
  `tools/technical-preflight.py` nachgezogen.
- Validierung: technischer Preflight und SEO-Gauntlet für 164 Seiten ohne
  Befund, `git diff --check` erfolgreich, alle 18 Linkziele existieren als
  Datei. Im lokalen Browser auf `erstgespraech.html` optisch geprüft.

## 27.11.2026 – Rezensionszitate lassen sich wieder zuverlässig schließen

- Das Rezensionskarussell klont beim Start jede Karte einmal, damit das Band
  endlos laufen kann. Original und Klon trugen je einen eigenen
  „Weiterlesen“-Button und schalteten unabhängig voneinander. Wer ein Zitat an
  einer Stelle öffnete und an der anderen schloss, ließ die zweite Instanz
  offen. Sie kam beim Weiterlaufen des Bands aufgeklappt erneut ins Bild, und
  das wirkte wie ein Zitat, das sich nicht schließen lässt.
- `site.js` vergibt jetzt vor dem Klonen je Karte ein `data-rev-id`. Der
  delegierte Klick-Handler schaltet alle Karten mit derselben Kennung
  gemeinsam und setzt Buttontext und `aria-expanded` auf beiden.
- Betroffen waren `index.html`, `erstgespraech.html`,
  `branding-designagentur-hamburg.html` und
  `branding-designagentur-frankfurt.html` mit zusammen 41 Rezensionen, die als
  82 Karten im DOM liegen.
- Cache-Buster auf `v=187` für `site.css` und `site.js`, dazu die erwartete
  Version in `tools/technical-preflight.py`.
- Validierung: technischer Preflight und SEO-Gauntlet für 164 Seiten ohne
  Befund, `git diff --check` erfolgreich. Im lokalen Browser auf allen vier
  Seiten geprüft: Öffnen und Schließen wirken von beiden Instanzen aus, am Ende
  stehen alle Buttons wieder auf „Weiterlesen“ mit `aria-expanded="false"`.

## 19.11.2026 – Crawlbare Vercel-Alias-Domain und Projekt-Redirects bereinigt

- Die öffentliche Standard-Domain `concrete-relaunch.vercel.app` leitet jetzt
  jeden Pfad dauerhaft auf die entsprechende URL unter
  `www.concrete-designs.de` weiter. Der hostgebundene Noindex-Header bleibt als
  zusätzliche Absicherung erhalten.
- Acht alte Projektpfade erhalten vorgelagerte Vercel Project Routing Rules.
  Sie fangen Slash- und Nicht-Slash-Schreibweise vor der globalen
  `trailingSlash`-Normalisierung ab und führen direkt auf ihre bestehenden
  `/case-*`-Canonicals.
- Die sichtbare Website-Benennung bleibt „Projekte“. `case` wird nur als
  bestehender technischer URL-Bestandteil geführt; es gibt keine erneute
  URL-Migration auf `/projekt-*`.
- Der SEO-Gauntlet unterscheidet pathbasierte Legacy-Redirects von
  hostgebundenen Infrastruktur-Redirects.

## 13.11.2026 – Rezension von Dennis Schneider auf der goSchneider-Seite

- Das seit Oktober vorbereitete Zitatmodul (`template#dennis-quote-pending`)
  ist aktiviert und trägt jetzt die Google-Rezension von Dennis Schneider.
  Übernommen ist der Wortlaut ohne die Grußformel am Ende.
- Position und Aufbau entsprechen den anderen Caseseiten: Porträt links,
  Zitat rechts, Marke unten rechts im Bild, direkt vor „Warum dieses Projekt“.
- Die Bildunterschrift weist Dennis Schneider als Gründer aus; der Alt-Text des
  Porträts folgt derselben Rolle.
- Das Porträt `dennis.webp` liegt im Querformat vor. Eine seitenlokale Regel
  schneidet es im Modul auf 4:5 zu (`object-fit:cover`), damit es wie die
  Hochformate auf den übrigen Caseseiten sitzt. Keine neue Bilddatei.
- Validierung: SEO-Gauntlet und technischer Preflight ohne Befund.

## 06.11.2026 – Praxis-Cases auf der Startseite ohne doppelte Marke

- Die drei Case-Module der Startseite (Nextbed, BGF+, NOEY) nannten die Marke
  zweimal: als Label über der Trennlinie und noch einmal als Zeile über der
  Headline.
- Das Label über der Linie trägt jetzt den Markennamen, die Zeile über der
  Headline entfällt. Bei NOEY ersetzt der Markenname das bisherige „Projekt“.
- Die Laufschrift „Aus der Praxis“ über dem NOEY-Modul bleibt unverändert.
- Validierung: SEO-Gauntlet, technischer Preflight und Linkgraph ohne Befund.

## 26.10.2026 – Lead-Attribution zwischen Website, Calendly und Audit stabilisiert

- Consent-Manager auf `consent-v10.js` angehoben und eine lesbare, rein
  boolesche Consent-Schnittstelle für First-Party-Skripte ergänzt.
- Neue consent-gebundene Attribution v3 bewahrt die letzte belastbare
  Nicht-Direct-Herkunft für höchstens 90 Tage über Seitenwechsel und neue Tabs.
- Calendly-Links erhalten Quelle, Medium, Kampagne und eine pseudonyme
  Journey-ID; rohe GCLID-/GBRAID-/WBRAID-Werte werden weder gespeichert noch an
  Calendly übergeben.
- Tracking-Status und Calendly-Übergang als eigene `dataLayer`- und
  Clarity-Ereignisse ergänzt, ohne Kontakt- oder Formulardaten zu senden.
- Datenschutzerklärung um Speicherdauer, Consent-Bedingung und die
  pseudonymisierte Journey-Verarbeitung ergänzt.
- Automatischen GitHub-Preflight auf `consent-v10.js` und `attribution-v3.js`
  umgestellt; der Check validiert beide Skripte jetzt pro Seite und verhindert
  dadurch sowohl veraltete Falschmeldungen als auch künftige Auslassungen.

## 23.10.2026 – Magazin-Pop-up detailliert mit Clarity verknüpft

- Clarity-Custom-Events für automatische und manuelle Öffnungen, einzelne
  CTA-Aktionen sowie den jeweiligen Schließgrund ergänzt.
- Abbrüche ohne vorherige Aktion separat als `cbm_close_no_action` messbar
  gemacht; Schließungen nach einer Interaktion erhalten eine eigene Variante.
- Öffnungsdauer und Interaktionskontext bleiben im `dataLayer` erhalten, während
  Clarity ausschließlich technische Ereignisnamen ohne personenbezogene
  Formulardaten empfängt.

## 21.10.2026 – Magazin-Printbestellungen zuverlässig speichern

- Magazin-Pop-up und E-Paper senden Leads nicht mehr als unbestätigten
  `no-cors`-Request direkt an Apps Script, sondern über die neue serverseitige
  Route `/api/magazin-lead`.
- Die Erfolgsmeldung erscheint erst nach einem bestätigten Eintrag in Google
  Sheets; bei Netzwerk- oder Sheet-Fehlern bleibt das Formular offen und bietet
  einen erneuten Versuch an.
- Das abweichende Datenformat des E-Paper-Gates vereinheitlicht. Druckausgaben
  werden jetzt als `Post` inklusive Name, Unternehmen und Anschrift erfasst;
  Name und Anschrift sind dafür Pflichtangaben.
- Erfolgreiche und fehlgeschlagene Übermittlungen zusätzlich als
  `cbm_lead` beziehungsweise `cbm_lead_error` in Clarity und `dataLayer`
  messbar gemacht.
- Automatisierte Tests für Popup-Printdaten, das frühere E-Paper-Format,
  Pflichtfeldprüfung und die serverseitige Sheet-Bestätigung ergänzt.

## 20.10.2026 – Gesprächsdauer

- Erstgespräch: 45 statt 30 Minuten im Einführungstext, passend zur öffentlich buchbaren Calendly-Terminart. Die Zeitangabe auf der Erstgesprächsseite ist damit konsistent mit dem 45-Minuten-Termin in Calendly.
- Validierung: technischer Preflight und SEO-Gauntlet für 164 Seiten ohne Befund; `git diff --check` erfolgreich.

## 19.10.2026 – Website-Referenzen auf der Modernisierungsseite

- Unter Abschnitt 01 der Seite „Website modernisieren“ die bestehende
  Website-Projektsektion ergänzt.
- Auswahl umfasst CA’N SORT, medium Architekten, BGF+ Architekten, MDB Finance,
  LINK Karriere und goSchneider; vorhandene Screencasts, Poster, Texte und
  externe Projektlinks wiederverwendet.
- Gemeinsames Referenz-Stylesheet eingebunden und das von „Website Design“
  bekannte halbe Wiedergabetempo für die sechs Lazy-Autoplay-Videos übernommen.
- Die drei Karten unter „Die richtige Eingriffstiefe“ an die Coral-Boxen der
  Leistungsübersicht angeglichen; Nummern und Trennlinien wechseln auf dunkle
  Kontraste, die Mobile-Karten behalten einen sicheren Innenabstand.
- Die äußere Kontur der Coral-Karten entfernt; nur die inneren Trennlinien
  zwischen den drei Optionen bleiben sichtbar.

## 13.10.2026 – Anfrage-Modul im Raster ausgerichtet

- Eyebrow und Headline der abschließenden Anfrage-Module auf Desktop in ein
  12-Spalten-Raster gesetzt: Das Label beginnt in Spalte 2, die Headline in
  Spalte 4. Die mobile einspaltige Anordnung bleibt unverändert.
- Im Anfrage-Modul der Startseite das bisherige Teamfoto durch Christians
  Shootingmotiv `15` inklusive des bereits geprüften Bildfokus ersetzt.
- Globalen Cache-Buster für `site.css` und `site.js` auf `v=184` erhöht.

## 13.10.2026 – Home-Hero für MacBook-Pro-Viewports

- Die Displaygröße der Home-Hero-Headline zusätzlich an die verfügbare
  Viewport-Höhe gekoppelt. In flachen Desktop-Browserfenstern ragt die
  Headline dadurch nicht mehr in den festen Header.
- Desktop-Layouts mit ausreichender Höhe und die vorhandenen mobilen
  Breakpoints behalten ihre bisherige Skalierung.
- Globalen Cache-Buster für `site.css` und `site.js` auf `v=183` erhöht.

## 13.10.2026 – Neue Christian-Fotos

- Christians Porträt auf „Über uns“ durch das aktuelle Shootingmotiv `5`
  ersetzt und für den vorhandenen 4:5-Container ausgerichtet.
- Die Anfrage-Module auf drei der fünf Situationsseiten mit den Motiven `14`,
  `15` und `17` variiert; motivbezogene Bildfokusse halten Christian auch im
  breiten Desktop-Crop sichtbar. Zwei Seiten behalten das bisherige Teamfoto.
- Alle vier Ausgangsbilder größenreduziert als WebP eingebunden.

## 13.10.2026 – Magazin-Pop-up nur auf der Startseite

- Die Initialisierung des Magazin-Pop-ups und des seitlichen Desktop-Tabs auf
  `/` und `/index.html` begrenzt.
- Auf Unterseiten bleibt der Magazin-Eintrag im mobilen Menü als direkter Link
  zum E-Paper nutzbar, öffnet dort aber kein Pop-up mehr.

## 04.10.2026 – Clarity-basierter Conversion-Pass

- PARQ Energy als fachlich unpassende Website-Referenz aus den Projektlisten
  von „Website Design“ und „Website Konzept“ entfernt; Karte und zusätzlicher
  Textlink entfallen, die übrigen Website-Cases bleiben unverändert.
- Die beiden zentralen SEA-Einstiege führen im Hero klarer zu ihren bereits
  vorhandenen Projektsektionen und zur Projekt-Einordnung. Ein zunächst
  ergänzter früher Case-Block wurde nach Review wieder entfernt, damit sich
  die Projektbeweise auf den Seiten nicht doppeln. Auf Branding Hamburg wurde
  außerdem der frühere Workshop-Bildblock zwischen Hero und Abschnitt 01
  entfernt; die vollständige Projektliste nach Abschnitt 01 bleibt bestehen.
- Hero-Höhen und Website-Design-Copy verdichtet, damit Nutzen und nächste
  Handlung auf Mobile früher sichtbar werden.
- Leistungsübersicht visuell verkürzt: fünf Leistungen pro Phase bleiben
  direkt sichtbar, alle weiteren bleiben per zugänglichem `details`-Element
  erreichbar. Den frühen Projekt-Einordnungs-CTA hinter Phase 01 verschoben.
- Erstgespräch auf eine kompakte Projekt-Einordnung umgestellt:
  „Freie Termine ansehen“ ist die Primäraktion, „Projekt per E-Mail schildern“
  und Telefon bleiben als weitere direkte Kontaktwege sichtbar. Die zunächst
  ergänzten Hinweise „Kostenlos“, „Unverbindlich“ und „Keine Vorbereitung
  nötig“ wurden nach Review wieder entfernt.
- Magazin-Autostart für `/erstgespraech` sowie für Sitzungen mit Google-/Bing-
  Ads-Kennung oder Paid-UTM deaktiviert. Der manuelle Aufruf bleibt möglich.
- Consent-gebundene Clarity-Custom-Events für Landingpage-Views, Projektklicks,
  Erstgespräch, Calendly, E-Mail, Telefon und aufgeklappte Leistungslisten
  ergänzt. Im Clarity-Dashboard zwei URL-Trichter für Branding Hamburg bzw.
  Website Design über `/projekte` bis `/erstgespraech` angelegt. Cache-Buster
  und Preflight-Erwartung auf `v=182` angehoben.

## 02.10.2026 – SalesViewer-Trackingendpunkt repariert

- Ausfall seit dem 29.09. technisch reproduziert: Der bislang vom
  SalesViewer-Dashboard ausgegebene XHR-Endpunkt liefert nur noch eine
  Weiterleitung auf HTML und scheitert anschließend an CORS; dadurch wurde kein
  Tracking-Skript mehr ausgeführt.
- SalesViewer auf den aktuell von der offiziellen GitBook-Integration genutzten
  Script-Endpunkt `slsnlytcs.com/stm.js` umgestellt; Account-ID, Produktionshost
  und bannerunabhängige Ladebedingung bleiben unverändert.
- Consent-Gauntlet erweitert: Der Test verlangt jetzt einen exakt einmaligen
  Scriptabruf und dessen tatsächliche Ausführung, statt nur irgendeinen Request
  an eine SalesViewer-Domain zu zählen.
- Separaten Live-Gauntlet ergänzt, der Status, JavaScript-Content-Type und den
  SalesViewer-Antwortcode auf der produktiven Website prüft.

## 01.10.2026 – Aktualisiertes System360-Visitenkartenmockup

- Das Visitenkartenmotiv im System360-Case gegen das aktualisierte Mockup mit
  „system 360 AG“ und den neuen Kontaktdaten ausgetauscht.
- Das 5000 × 2800 Pixel große Ausgangsbild für die Galerie auf 2400 × 1344
  Pixel skaliert und als WebP ausgeliefert; Seitenverhältnis und Grid bleiben
  dadurch unverändert.

## 28.09.2026 – Direkter E-Mail-CTA und klarere Kontaktwege

- Den im Home-Hero eingeführten CTA „E-Mail schreiben“ auch in allen sieben
  abschließenden Anfrage-Modulen ergänzt. Der Button öffnet direkt eine neue
  Nachricht an `hallo@concrete-designs.de`.
- Die maximale Laufbreite der CTA-Headlines im abschließenden Anfrage-Modul
  von `16ch` auf `13ch` reduziert. Die Headline „Was verändert sich gerade bei
  euch?“ bleibt damit seitenübergreifend als Dreizeiler gesetzt.
- Den Home-Preloader auf den ersten Einstieg einer Browser-Sitzung begrenzt.
  Interne Rücksprünge über das Logo sowie erneute Home-Aufrufe innerhalb der
  Sitzung öffnen direkt die fertige Hero-Darstellung.
- Im Homepage-Hero neben „Projekt anfragen“ einen zweiten CTA „E-Mail
  schreiben“ ergänzt; der Link öffnet eine neue Nachricht an
  `hallo@concrete-designs.de`.
- Die beiden alternativen CTAs auf der Erstgespräch-Seite in „Telefon: 040
  36024481“ und „Per E-Mail kontaktieren“ umbenannt. Ziele und Funktion bleiben
  unverändert.

## 26.09.2026 – Preloader-Wortmarke ohne Betonstruktur

- Die maskierte Betonebene (`.hero__word span::after`) im CONCRETE-Schriftzug
  des Hero-Preloaders entfernt. Die Wortmarke erscheint in allen Farbframes als
  reine Vollfüllung; Farbwechsel und Timing bleiben unverändert.
- Cache-Buster für `site.css`/`site.js` und Preflight-Erwartung auf Version 180.
- Technischer Preflight und SEO-Gauntlet: 164 Seiten, 0 Befunde.

## 26.09.2026 – Einwilligungstext neutral formuliert

- Häkchen in Pop-up und E-Paper-Formular auf einen üblichen, neutralen Wortlaut
  umgestellt: „Ich bin einverstanden, dass CONCRETE mich per E-Mail zu Themen
  rund um Marke und Brandbuilding kontaktiert. Diese Einwilligung kann ich
  jederzeit widerrufen.“ Der Wortlaut wird weiterhin mit jedem Lead gespeichert.
- Hinweistext unter dem Formular und Entwurf der Datenschutzerklärung angepasst.

## 26.09.2026 – Einwilligung für persönliche Nachfrage

- Pop-up und E-Paper-Formular um ein freiwilliges, nicht vorausgewähltes
  Häkchen ergänzt: „Wolfram darf mich nach dem Lesen einmal persönlich per
  E-Mail fragen, ob das Magazin weitergeholfen hat. Jederzeit widerrufbar.“
- Apps Script (Version 3): Sheet-Spalten „Kontakt erlaubt“ und
  „Einwilligungstext“; die Benachrichtigung zeigt, ob nachgefasst werden darf.
- Hinweistext unter dem Formular angepasst; Entwurf für den Abschnitt der
  Datenschutzerklärung unter `docs/magazin/DATENSCHUTZ-ABSCHNITT-ENTWURF.md`.

## 26.09.2026 – Magazin-Leads ans Google Sheet angebunden

- Apps Script „CONCRETE Magazin Leads“ als Web-App bereitgestellt und als
  `LEAD_ENDPOINT` in Pop-up und E-Paper eingetragen.
- Post-Bestellung der Druckausgabe damit wieder sichtbar; PDF- und
  Post-Anfragen landen im Sheet „CONCRETE Magazin – Leads“.
- E-Mail-Benachrichtigung an wolfram@concrete-designs.de bei jedem Lead
  (Reply-To = Lead), Sheet-Zeitzone auf Europe/Berlin gesetzt.
- Live getestet: PDF-Anfrage aus dem E-Paper und Post-Anfrage aus dem Pop-up
  stehen im Sheet, die Benachrichtigung kommt an.

## 26.09.2026 – Magazin unter concrete-designs.de/magazin

- E-Paper, Seitenbilder, Download-PDF und Pop-up-Script aus dem separaten
  Vercel-Projekt `concrete-magazin` in den Ordner `magazin/` übernommen.
- Pop-up-Script, Menü-CTA und Vorschaubild verweisen auf `/magazin/…`;
  `vercel.json` liefert das PDF als Download aus und cached Seitenbilder einen
  Tag, das Script fünf Minuten.
- Post-Bestellung der Druckausgabe bleibt ausgeblendet, bis das Apps Script
  des Lead-Sheets eingetragen ist; der PDF-Download funktioniert bereits.
- Build-Script (`tools/magazin/build.py`) und Apps Script
  (`docs/magazin/apps-script.gs`) liegen außerhalb des Deploys.

## 26.09.2026 – Magazin-Pop-up als Lead-Magnet eingebunden

- Script `magazin-popup.js` auf allen 164 Seiten direkt nach `consent-v9.js`
  eingebunden.
- Pop-up erscheint einmal pro Besuch ab der dritten Section unter dem Hero,
  wartet auf die Consent-Entscheidung und ist auf Kontakt, Datenschutz und
  Impressum deaktiviert.
- Desktop: einklappbarer Magazin-Button am rechten Rand nach dem Schließen,
  per ✕ für den Besuch ausblendbar. Mobil: neuer CTA „Magazin“ im Burger-Menü
  unter „Projekt anfragen“ (`.mobile-nav__mag` in `site.css`).
- Cache-Buster für `site.css` und `site.js` sowie die Erwartung im technischen
  Preflight auf Version 179 angehoben.
- Technischer Preflight und SEO-Gauntlet: 164 Seiten, 0 Befunde.

## 25.09.2026 – Projekt-Einordnungs-CTA komprimiert

- CTA zwischen den Phasen „Definieren“ und „Umsetzen“ auf weniger als die
  Hälfte der bisherigen Desktop-Höhe reduziert.
- Gemeinsame Coral- und Porträtfläche links exakt an der Ziffernspalte der
  folgenden Leistungsabschnitte ausgerichtet und rechts bis zum Viewportrand
  weitergeführt.
- Copy vollständig auf die Coral-Fläche gesetzt, Porträt kontrolliert in den
  kompakten Container eingepasst und die CTA-Headline am Desktop durch einen
  breiteren Textcontainer als Zweizeiler gestaltet.
- Responsive Darstellung visuell geprüft; technischer Preflight und
  SEO-Gauntlet für 164 Seiten bleiben ohne Befunde.

## 25.09.2026 – Eigene Ziffernspur für Wissensartikel

- Die Kapitelnummern aller 13 Wissensartikel aus der Textspalte in eine eigene
  schmale Zwischenspalte zwischen Inhaltsnavigation und Artikel verschoben.
- Kapitelziffer und zugehörige Überschrift exakt auf derselben Oberkante
  ausgerichtet; Fließtext und weitere Inhaltselemente bleiben in der breiten
  rechten Lesespalte.
- Für Smartphones bis 560 Pixel die bewährte gestapelte Darstellung mit der
  Ziffer oberhalb der Überschrift beibehalten.
- Gemeinsame Wissensartikel-Stylesheet-Version auf Version 7 angehoben.

## 25.09.2026 – Fokuspunkte der Wissensartikel-Heroes optimiert

- Alle zehn Hero-Motive der reaktivierten Altartikel im tatsächlichen breiten
  Archiv-Container geprüft und mit bildindividuellen Fokuspunkten versehen.
- Desktop- und Mobilfokus getrennt steuerbar gemacht, damit Portrait- und
  Querformatmotive an beiden Breakpoints ihren inhaltlichen Schwerpunkt halten.
- Early-Adopter-Drohne deutlich tiefer in den Ausschnitt gerückt und das
  Porträt im Diversitätsartikel vor dem Abschneiden im Desktop-Crop geschützt.
- Gemeinsame Wissensartikel-Stylesheet-Version auf Version 6 angehoben.

## 25.09.2026 – Reaktivierte Wissensartikel inhaltlich bereinigt

- Alle zehn reaktivierten Altartikel auf unvollständige Quellenblöcke,
  fehlende Verlinkungen und fehlerhafte Kapitelstrukturen geprüft.
- Fünf leere Quellen- beziehungsweise Bildquellenblöcke entfernt und die
  bislang unverlinkten Handlungsaufforderungen in echte interne Links
  umgewandelt.
- Doppelte Kapitelnummern in Inhaltsverzeichnis und Überschriften bereinigt,
  fehlende Einstiegsabschnitte ergänzt und einzelne veraltete oder sachlich
  falsche Altformulierungen korrigiert.
- Artikelspalte bis an die rechte Content-Gridkante verbreitert und Links im
  Fließtext sichtbar ausgezeichnet. Stylesheet-Version auf Version 5 erhöht.
- Technischen Preflight um Regressionstests gegen leere Quellenlabels und
  angekündigte Links ohne Verlinkung erweitert.

## 25.09.2026 – Bildraster der historischen Wissensartikel korrigiert

- Hero-Bilder der zehn reaktivierten Altartikel auf ein eigenes, kompakteres
  Bildsystem umgestellt: links bündig mit dem Content-Grid, rechts bewusst bis
  zum Browserrand und in der Höhe auf maximal 560 Pixel begrenzt.
- Unpassendes Personenmotiv im Artikel „Was kostet ein Logo-Design?“ durch das
  vorgegebene CONCRETE-Workshopfoto `2U9A8580.jpg` ersetzt und als optimiertes
  2.000-Pixel-WebP eingebunden.
- Gemeinsame Wissensartikel-Stylesheet-Version auf Version 4 angehoben.

## 25.09.2026 – Wissensartikel redaktionell und visuell vereinheitlicht

- Hero-Aufbau der zehn reaktivierten Wissensartikel gestrafft: kurze
  Titel, eine klare Kernaussage und eine kompakte Orientierung ersetzen die
  zuvor teilweise vollständigen, im Artikel wiederholten Einleitungsabsätze.
- Gemeinsames Wissensartikel-Raster neu ausbalanciert: kontrolliertere
  Titelgröße, kompaktere Abstände und eine besser lesbare Introspalte auf
  Desktop, Tablet und Mobil.
- Stylesheet-Version aller 13 Wissensartikel auf Version 3 angehoben, damit
  das neue Raster nach dem Deployment ohne veralteten Browser-Cache erscheint.

## 25.09.2026 – Wissensartikel von Alt-Redirects befreit

- Neun permanente Redirects entfernt, die vorhandene Wissensartikel auf
  allgemeinere Leistungsseiten oder den Wissenshub überschrieben hatten.
- `vercel.json` und `tools/redirects.json` synchron bereinigt; Footerlinks,
  selbstreferenzierende Canonicals und Sitemap-Einträge bleiben unverändert.
- Generischen Link „Unser Handwerk“ in allen zehn Artikeln durch einen
  beschreibenden Link auf die jeweils passende Leistungsseite ersetzt.
- SEO-Gauntlet um eine Kollisionsprüfung erweitert: Eine lokale indexierbare
  HTML-Seite darf künftig nicht zugleich als Redirect-Quelle auftreten.

## 24.09.2026 – Typografischer Detailseiten-Pass

- Künstliche `22ch`-Begrenzung der Abschnittsüberschriften auf allen 30
  Leistungsdetailseiten entfernt und durch ausgewogene, an der verfügbaren
  Inhaltsspalte orientierte Umbrüche ersetzt.
- „Icon- und Illustration-Sets“ sowie „Illustrations- & Icon-Projekte“ stehen
  auf üblichen Desktopbreiten jeweils vollständig in einer Zeile; der gesamte
  Seitensatz wurde auf einzeln abgetrennte Restwörter geprüft.
- Wissensübersicht nachgeschärft: mehr Abstand zwischen Trennlinie und
  „Aktuell im Wissen“, breitere FAQ-Titelspalte sowie ein sauberer Umbruch von
  „Zusammenarbeit & Kosten“.
- Stylesheet-Version des 20-seitigen Website-Modernisierungs-Clusters auf
  Version 5 synchronisiert. Browserprüfung bei 1536, 1280, 390 und 320 Pixeln
  ohne horizontalen Überlauf; technischer Preflight und SEO-Gauntlet für 164
  Seiten ohne Befunde.

## 24.09.2026 – Footer-CTA und globale Cacheversion

- „Projekt anfragen“ in der Footer-Spalte „Agentur“ auf sämtlichen Seiten als
  eigenständigen Coral-Button mit sichtbarem Hover- und Fokuszustand gestaltet.
- Globale Cacheversion von `site.css` und `site.js` synchron auf Version 178
  angehoben und die Preflight-Erwartung entsprechend aktualisiert.
- Sitemap erneut geprüft: 164 kanonische, indexierbare URLs; technischer
  Preflight und SEO-Gauntlet ohne Befunde.
- Live-Abgleich am 24.09.2026: `https://www.concrete-designs.de/sitemap.xml`
  liefert HTTP 200 und dieselben 164 URLs wie der Repository-Stand. Die Google
  Search Console führt die Sitemap als erfolgreich eingereicht, zuletzt gelesen
  am 23.09.2026, jedoch noch mit 136 erkannten Seiten. Die repräsentativ geprüfte
  neue URL `/website-modernisieren` ist Google derzeit noch nicht bekannt und
  noch nicht indexiert.

## 24.09.2026 – UI-Finalisierung Website-Modernisierung

- Dekoratives Sternsignal aus dem Hero der Leistungsseite entfernt; die übrigen
  neuen Clusterseiten wurden auf vergleichbare Hero-Dekorationen geprüft.
- Überschriften und Inhalte der drei Eingriffstiefen im Kartenraster auf eine
  gemeinsame vertikale Struktur gebracht und mobile Umbrüche nachgeschärft.
- Zentrales Statement auf das etablierte Quote-Modul der Wissens- und
  Leistungsseiten umgestellt: dunkle, rechts auslaufende Fläche, weiße
  Arame-Typografie und versetzte Coral-Betontextur.
- Stylesheet-Version für alle Seiten des Website-Modernisierungs-Clusters
  synchronisiert; technischer Preflight und SEO-Gauntlet bleiben ohne Befunde.

## 24.09.2026 – Mobile Clusterseiten und fokussierte Referenzen

- Responsive Regeln der neuen Leistungs- und Wissensseiten erweitert: Grid-
  Inhalte dürfen schrumpfen, lange deutsche Begriffe umbrechen kontrolliert,
  Inhaltsnavigation und Linkgruppen werden einspaltig und Tabellen bleiben
  horizontal innerhalb ihres eigenen Scrollcontainers.
- Alle Projekt-Referenzmodule der Leistungsdetailseiten auf maximal fünf
  inhaltlich priorisierte Cases gekürzt; überzählige Karten wurden aus dem HTML
  entfernt und werden nicht lediglich ausgeblendet.
- Preflight-Regel ergänzt, die künftige Referenzmodule mit mehr als fünf Cases
  als Fehler meldet.

## 24.09.2026 – Website-Modernisierung als neuer Themencluster

- Leistungsseite „Website modernisieren“ im bestehenden CONCRETE-System
  ergänzt, inklusive Entscheidungslogik für technische Modernisierung,
  Migration, Relaunch und KI-gestützte Umsetzung.
- Drei Wissensartikel und 15 vollständige FAQ-Seiten aus dem neuen Briefing
  umgesetzt; redaktionelle Umsetzungshinweise bleiben unveröffentlicht.
- Wissens-Hub, Leistungsübersicht, Phase 03, Startseite, globaler Footer und
  vier fachlich passende Leistungsseiten intern mit dem Cluster verknüpft.
- Sitemap und Prüfroutinen auf 164 Seiten aktualisiert. Technischer Preflight
  und SEO-Gauntlet: 164 Seiten, 0 Befunde.
- Fünf bislang unverbundene Startseitenlogos mit ihren vorhandenen Cases
  verlinkt: goSchneider, PARQ Energy, Banijay/Good Humor, LINK und Die
  Haftpflichtkasse.
- Drag-Erkennung der globalen „Weitere Projekte“-Bänder korrigiert: Pointer
  Capture greift erst nach einer echten Ziehbewegung, sodass ein normaler
  Klick wieder zuverlässig auf die Projektseite führt.
- Good-Humor-Testimonial auf Heike Lutzers offizielles aktuelles Banijay-Foto
  sowie die Funktionsbezeichnung „Director Marketing & Design“ aktualisiert.

## 24.09.2026 – Wissensartikel und Footer-Verlinkung rekonstruiert

- Zehn Wissensartikel aus dem archivierten WordPress-Export in vollständiger
  Länge und mit ihren ursprünglichen Titelmotiven ins Relaunch-System übernommen.
- Gemeinsames redaktionelles Artikellayout mit Magazin-Hero, Inhaltsnavigation,
  nummerierter Kapitelstruktur und responsiver Lesetypografie ergänzt.
- Globalen Footer auf 145 Seiten synchronisiert: alle zehn Wissenseinträge
  verlinken auf ihre tatsächlichen Artikel; „Alle FAQs“ ist der hervorgehobene
  Pfeillink der Spalte.
- Sitemap um neun bislang fehlende Artikel ergänzt. Technischer Preflight und
  SEO-Gauntlet: 145 Seiten, 0 Befunde; Desktop und Mobile visuell geprüft.

## 18.09.2026 – Leistungsreferenzen systematisch ergänzt

- Gesamtumfang: 189 neue Referenzen auf 20 Leistungsdetailseiten, einschließlich der zwei PARQ-Website-Referenzen. PARQ-Video-Container ohne Beschnitt gemeinsam veröffentlicht.

- 30 Leistungsdetailseiten gegen die Leistungslinks in den Case-Projektüberblicken geprüft; 187 fehlende Referenzen auf 18 Seiten ergänzt. Namensentwicklung zeigt jetzt sechs Projekte, inklusive the moc.
- Neue Referenzsections nach Sektion 01 für Namensentwicklung, Marken-Check, Brand-Workshop und Design-Kick-off; bestehende Referenzlisten vervollständigt. Hero-Visuals, Branchen, Reveal, Parallax und Markenpfeile nach bestehender Vorlage.
- PARQ-Screencast in Website Design und Website Konzept ergänzt, unverändert ab Sekunde 2. Bestehende Website-Videos erhalten.
- Technischer und SEO-Gauntlet zweimal fehlerfrei für 136 Seiten. Erneuter Abgleich ohne weitere ergänzbare Lücken; Desktop-/Mobilprüfung von Namensentwicklung ohne horizontalen Überlauf.
- Audit-Werkzeug und Zuordnungsmatrix ergänzt. Leistungen ohne explizit belegten Case sowie Website-Cases ohne verfügbaren Screencast bleiben transparent dokumentiert.

## 17.09.2026 – PARQ-Screencast ohne Beschnitt

- Video-Container auf das native 16:9-Format abgestimmt; Website-Videos im Galerie-Raster werden vollständig statt mit `cover` angezeigt. Position im Bildraster und Start ab Sekunde 2 bleiben erhalten.

## 17.09.2026 – Sitemap-Abgleich und Live-Performance-Prüfung

- Finale Live-Sitemap bytegleich geprüft und am 17.09.2026 in der Domain-Property erfolgreich erneut eingereicht. GA4-Webstream und GTM-Live-Version 41 geprüft; neue Cases benötigen keine zusätzlichen Seitentrigger.
- 13 Lighthouse-Messungen einschließlich Startseiten-Wiederholung dokumentiert: Mobil 54–79 auf der Startseite, 86–98 auf den geprüften Case-/Leistungsseiten. Bericht: `PERFORMANCE-INDEXIERUNG-2026-09-17.md`.

- Sitemap für alle 136 kanonischen und indexierbaren Seiten regeneriert; `lastmod` stammt aus den tatsächlichen Git-Änderungsdaten.
- Vollständiger Live-Crawl aller 136 URLs: HTTP 200, selbstreferenzielle Canonicals und keine Indexierungsblockaden.
- Lighthouse-Messungen für Startseite, Website Design, PARQ Energy, LINK, medium und Haftpflichtkasse auf Mobil und Desktop durchgeführt. Startseiten-Medienlast als wesentlichen Performance-Engpass identifiziert.
- Wiederverwendbare Werkzeuge für Sitemap-Generierung und Live-Crawl ergänzt.

## 17.09.2026 – PARQ-Galerie ohne Hoodie

- Hoodie-Mockup aus der PARQ-Energy-Galerie entfernt; die übrigen Galerie-Motive bleiben erhalten.

## 17.09.2026 – PARQ-Galerie final geordnet

- Sonnenaufgang als großer Galerie-Einstieg gesetzt; Messewand, Briefpapier und Bauzaun-Mockup ins Raster weiter unten verteilt.
- Website-Screencast in einen bestehenden kleinen Bildcontainer integriert und ab Sekunde 2 gestartet; fehlerhafte Zwischen-Tags bereinigt.
- Bauzaun-Mockup vom querformatigen Bauzaun-Layout getrennt, damit die Motive nicht direkt nebeneinander kollidieren.

## 17.09.2026 – medium-Screencast komprimiert

- `medium-v2.mp4` von 55,7 MB auf 38,5 MB reduziert, bei unverändertem 1920×1080-Format und 46,6 Sekunden Laufzeit. Damit bleibt die Datei unter GitHubs empfohlener 50-MB-Grenze.

## 17.09.2026 – PARQ-Galerie: ruhige Slider und kompakter Screencast

- Die vier PARQ-Styleguide-Module wechseln jetzt automatisch als seitlicher Durchlauf von rechts nach links, ohne sichtbare Steuerungselemente. Reduced Motion und Sichtbarkeit bleiben berücksichtigt.
- Der Website-Screencast sitzt nach dem großen Galerie-Einstieg rechts in einem kleineren Container; die zusätzliche Textbeschriftung wurde entfernt.

## 17.09.2026 – Website-Screencasts erneut aktualisiert

- Die neu abgelegten Website-Videos für PARQ Energy, System 360, medium, LINK, BGF+, NOEY, Conlivo, Banijay, MDB Finance, CA’N SORT und goSchneider in allen Case- und Leistungsdetailseiten ersetzt.
- Bestehende Poster, Lazy-Loading-Logik und stumme Endlosschleifen beibehalten; die neuen Dateien liegen unter den bisher verknüpften Pfaden.

## 17.09.2026 – PARQ Energy: Vertrauen als Marke für Solarpark-Projekte

- Neuer PARQ-Energy-Case im bestehenden Projektseiten-Raster: Briefing-Inhalte, Hero-Motiv, Ergebnisvergleich, Relevanzmodul und Christians Projektstimme.
- Galerie um einzelne Mockups, vier rotierende Styleguide-Slider und den Website-Screencast ergänzt. Der Screencast startet erst bei Sekunde 2.
- PARQ Energy auf Position 4 der Projektübersicht gesetzt und in Mega-Menü, „Weitere Projekte“-Karussells sowie passende Strategie-, Corporate-Design-, Bildwelt-, Kommunikations- und Textreferenzen verankert.
- Sitemap, README und technischer Preflight auf 136 Seiten aktualisiert.

## 17.09.2026 – Schwarmmotiv als großer Galerie-Einstieg

- „Gemeinsam in Bewegung“ direkt unter der Slideshow großflächig eingesetzt,
  responsive bis 2400 Pixel. Mitarbeiter-Kit ins bestehende Galerieraster
  verschoben; Fischschwarm bleibt der Case-Hero ganz oben.

## 17.09.2026 – Einblick in die strategische Arbeit

- Auf ausdrücklichen Wunsch Strategie-Slider vor der Haftpflichtkasse-Galerie
  ergänzt: sechs Präsentationsfolien, ohne Titelblätter oder Outros.
- Manuelle Originalpfeile, Zähler, Swipe und Tastaturbedienung; kein Autoplay.
  Vollständige Folien ohne Beschnitt, mit kurzer redaktioneller Einordnung.
- Vergrößerungsdialog mit Originalgrößenansicht für kleine Texte; Reduced
  Motion berücksichtigt. Übrige Case-Module und globales Raster unverändert.

## 17.09.2026 – Haftpflichtkasse: Fischschwarm als finales Heromotiv

- Ausgewähltes Unterwasser-Fischschwarm-Visual ersetzt das Post-it als Hero
  und in allen verknüpften Projektteasern; Post-it bleibt in der Galerie.
- Responsive WebP-Dateien bis zur Originalauflösung von 1456 × 816 Pixeln;
  helle Navigation über dem dunklen Heromotiv.

## 17.09.2026 – Haftpflichtkasse: Galerie aufgeräumt

- Separates Markenlogo aus der Galerie entfernt; Logo im Projektintro bleibt.
- Bewegungskreisel und Schwarm-Pfeilschild in einem gemeinsamen Container
  nebeneinander ohne Beschnitt zusammengefasst.

## 17.09.2026 – Haftpflichtkasse: Post-it als Heromotiv

- Gelbes Post-it-Motiv als Case-Hero sowie in Projektliste, Mega-Menüs,
  Leistungsreferenzen und weiteren Projektkarussells eingesetzt.
- Kommunikationsstrategie im Case zweizeilig umbrochen, ohne Spaltenkollision.

## 17.09.2026 – Haftpflichtkasse am Ende des Mega-Menüs

- Haftpflichtkasse in allen Projekt-Mega-Menüs an die letzte Stelle verschoben.
  Projektliste (Position 7) und LINK (Position 4) unverändert.

## 17.09.2026 – Die Haftpflichtkasse: Veränderung verständlich machen

- Neue Case-Seite aus dem Briefing „Case-Haftpflichtkasse“, mit bestehender
  NextBed/NOEY-Formatierung. Kommunikationsstrategie, Change-Kommunikation
  und Rollout vor der Galerie, Ergebnisvergleich und Relevanz-Modul mit CTA.
- Alle 13 Rastermotive responsive aufbereitet, Original-SVG-Logo übernommen.
  Wallgraphic mit großem Schriftzug als Hero; Mitarbeiter-Kit als Galerie-Lead.
  Keine persönliche oder Kundenstimme erfunden; interne Redaktionshinweise
  nicht veröffentlicht, bestehende Leistungsseiten direkt verlinkt.
- Projektliste: LINK auf Position 4, Haftpflichtkasse auf Position 7.
- Mega-Menüs und beide Reihen der weiteren-Projekte-Karussells ergänzt;
  auf dem eigenen Case keinen Selbstverweis aufgenommen.
- Referenzen für Kommunikationsstrategie, internes Rollout, Change-Kommunikation,
  Textkonzept, Icons und Bildwelten ergänzt. Vorhandenes Haftpflichtkasse-
  Praxisbeispiel auf Change-Kommunikation direkt zum Case verlinkt.
- Sitemap und Medien-Quellenverzeichnis ergänzt.
- Finance-Branchenauswahl ergänzt. Desktop, Tablet und Mobil ohne horizontalen
  Überlauf geprüft; 43 Karussells mit synchronen Reihen validiert. Technischer
  Preflight und SEO-Gauntlet: 135 Seiten ohne Befunde.

## 17.09.2026 – LINK vernetzt und im oberen Drittel eingeordnet

- LINK auf Position 7 von 41 in der Projektübersicht einsortiert.
- Leistungsreferenzen für Employer Branding, Mitarbeiterbefragungen,
  Kommunikationsstrategie und internes Rollout mit Case-Hero, Branchenzeile,
  Markenpfeil, Hoverzoom und bestehendem Parallax ergänzt.
- Konkretes LINK-Beispiel auf Interne Kommunikation & Change-Kommunikation
  identifiziert und zur Case-Seite verlinkt. Praxisverknüpfung auf
  Markenverständnis im Team ergänzt; B2B-Auswahl um LINK erweitert.
- Recruiting, Text-/Icon-Referenzen, Mega-Menüs und die beiden Reihen aller
  Case-Karussells enthalten LINK bereits. Keine doppelten Karten ergänzt;
  Website-Referenzen verlinken weiterhin die tatsächliche Karrierewebsite.
- Desktop und Mobil geprüft; 42 Case-Karussells mit beiden Reihen validiert.
  Technischer Preflight und SEO-Gauntlet: 134 Seiten ohne Befunde.

## 17.09.2026 – LINK ORTHO: Employer Branding, das innen beginnt

- Neue Case-Seite `case-link.html` mit Texten und Ergebnisvergleich aus
  „Case_LINK ORTHO“. NextBed/NOEY-Struktur, Typografie, Satzbreiten, Accordion,
  Mosaic-Galerie, Relevanz-CTA, persönliche Stimme und Footer übernommen.
- „Hero LINK.jpg“ als responsive Wort-/Bildmarken-Hero verwendet. Alle 41
  Bilddateien aus dem gelieferten LINK-Ordner berücksichtigt: Hero, 27 weitere
  Motive und 13 unveränderte Einzelicons in einer gemeinsamen SVG-Übersicht.
  InDesign-Datei und temporäre Sperrdatei nicht als Webmedien importiert.
- Bestehenden optimierten LINK-Karriere-Screencast eingebunden, stumm und lazy,
  mit Poster sowie bestehender Reduced-Motion-/Save-Data-Logik.
- Christians gelieferte Projektstimme mit korrektem Portrait unter Relevanztext
  und CTA platziert. Keine zusätzliche Kundenstimme erfunden.
- LINK in Projektübersicht, Branchenfilter, Mega-Menüs, beide Karussellreihen
  der anderen Cases und passende Text-/Icon-Referenzen integriert. Recruiting-
  Branchenauswahl aktualisiert, Website-Referenzen behalten externe Website-Links.
- Sitemap und Quellen-/Medienverzeichnis ergänzt.
- Desktop-, Tablet- und Mobilansicht sowie Karrierevideo geprüft. Technischer
  Preflight und SEO-Gauntlet: 134 Seiten ohne Befunde; Diff ohne Formatfehler.
- Gemeinsam mit den akzeptierten Korrekturen an Preloader-Betonfüllung,
  Projektstimmen-Reihenfolge, goSchneider-Karussells und Referenz-Heromotiven
  für die Git-Veröffentlichung dokumentiert.

## 17.09.2026 – Case-Heromotive für Leistungsreferenzen

- Alle 55 Projektteaser der elf nicht websitebezogenen Leistungsreferenzlisten
  auf das jeweilige Heromotiv der Case-Seite umgestellt, inklusive Bildbeschreibung
  und Original-Seitenverhältnis. Vorhandene responsive Hero-Quellen übernommen.
- Website Design und Website-Konzept mit Screencasts unverändert gelassen.
- Branchenangaben, Case-Links, Copy, Reveal, Parallax und Hoverzoom erhalten;
  Motivregel für künftige Ergänzungen in AGENTS.md festgehalten.

## 17.09.2026 – goSchneider im vollständigen Projekte-Karussell

- Fehlenden goSchneider-Teaser in den Wiederholungsreihen von 39 Case-Seiten
  ergänzt: bestehendes Heromotiv, Case-Link und „Handwerk & Digital“ übernommen.
- Beide Karussellreihen auf identische Projektfolge geprüft; dadurch erscheint
  goSchneider in jedem Umlauf ohne Versatz an der Schleifengrenze.
- Auf der goSchneider-Seite bleibt der eigene Case wie bisher ausgespart.

## 17.09.2026 – Persönliche Projektstimmen nach dem Relevanzmodul

- Alle Projektseiten auf die Position der persönlichen Stimme geprüft.
  medium, BGF+ und Wackelzahn hatten diese vor dem Relevanzmodul.
- Vorhandene Stimmen mit unveränderter Copy und Porträt unter Relevanztext
  und CTA versetzt, im gemeinsamen Modul wie bei NextBed und NOEY.
- Reihenfolge aller 13 Cases mit persönlicher Stimme vereinheitlicht:
  Relevanztext/CTA → persönliche Stimme → weitere Projekte.
  Kundenstimmen bleiben ein separater Modultyp und wurden nicht verschoben.

## 17.09.2026 – Durchgehende Betonfüllung im Preloader

- Wiederholung der 500-Pixel-Betonkacheln entfernt; eine einzige HD-Textur
  füllt die vollständige Breite und Höhe der Wortmarken-Malfläche.
- Keine zusätzlichen Texturlayer. Erweiterte Malfläche für die unteren
  Arame-Glyphenkanten erhalten; erste weiße Sequenz und Frame-Farblogik unverändert.

## 17.09.2026 – Gridbreite Sektionstrenner auf allen Leistungsdetailseiten

- Alle 29 Leistungsdetailseiten auf die bestehende `sec--line`-Formatierung
  der Über-uns-Seite umgestellt: dünne Sektionstrenner laufen nur von der
  linken bis zur rechten Content-Gridkante, nicht mehr randabfallend.
- Gemeinsame Maximalbreite und responsive Container-Abstände übernehmen
  die Ausrichtung auf Desktop, Tablet und Mobil automatisch.
- Keine Änderung an Copy, Kartenlinien, Raster, Hover oder Parallax.
  Dunkles Zitatband und nachfolgende Einordnung weiterhin ohne Trennlinie.
- Veröffentlichung zusammen mit den zuvor akzeptierten Änderungen an
  Poodlewohl-Bildqualität, Case-Stimmen, Branchenzeilen und Website-Screencasts.

## 17.09.2026 – Neue Website-Screencasts auch auf den Projektseiten

- Alle Projektseiten mit vorhandenen Website-Videos geprüft. Bei BGF+,
  CA’N SORT, Conlivo, MDB Finance, medium und System 360 die heutigen
  Aufnahmen aus „Desktop/neue videos“ eingebunden, mit passenden Postern
  und Fallbacks im korrekten 16:9-Seitenverhältnis.
- Bereits optimierte gemeinsame Videodateien wiederverwendet; aktualisierte
  CA’N-SORT- und neu gelieferte System-360-Aufnahme als neue Webfassungen.
- Zwei frühere Teilaufnahmen bei Conlivo, MDB Finance, medium und System 360
  durch jeweils einen vollständigen aktuellen Screencast ersetzt.
- Stumme Lazy-Autoplay-Loops, Originaltempo und Reduced-Motion-/Save-Data-Logik
  bleiben erhalten. Logoanimationen, Markenfilme und Standbilder unverändert.
- goSchneider und NextBed behalten ihre Screencasts: keine neue Aufnahme
  im gelieferten Ordner. LINK und NOEY haben aktuell keinen Website-Videoplatz
  auf einer Case-Seite; daher dort keine bestehenden Videos auszutauschen.

## 17.09.2026 – Persönliche Case-Stimmen und Branchen in Leistungsreferenzen

- Fehlende Designstimmen bei CA’N SORT und Little Big Pasta aus dem alten
  WordPress-Export wiederhergestellt; auf Wunsch mit Wolframs Namen, Rolle und
  Porträt statt Daniel. NOEY-Zuordnung und Foto von Christian auf Wolfram korrigiert.
- CA’N SORT zusätzlich mit Julias originaler Stimme zur Fotoproduktion.
- Alle 13 heute ergänzten Leistungsdetail-Referenzmodule mit Branchenzeile
  unter dem Brandtitel, Kategorien aus der bestehenden Projektübersicht.
- Website Design und Website-Konzept mit identischer, gekürzter Teasercopy;
  externe Website-Links, Markenpfeile, Hoverzoom und Parallax bleiben erhalten.
- Gemeinsames Referenzstylesheet auf Cache-Version 2 aktualisiert.

## 17.09.2026 – Poodlewohl-Motiv hochaufgelöst und unbeschnitten

- Gelieferte „slide 335.jpg“ (5120 × 2880) als neue responsive WebP-Bildquelle
  eingesetzt, inklusive 1280-/2560-Pixel-Fassungen und Lazy Loading.
- Bestehenden `data-full`-Modus verwendet: Galerie-Leitmotiv ohne begrenzte
  Höhe, vollständig im Original-Seitenverhältnis statt abgeschnittener Ränder.
- Parallax-Vergrößerung bei Vollformat-Leitmotiven deaktiviert, damit auch der
  zusätzliche 14-Prozent-Zoom keinen Beschnitt erzeugt. Desktop/Mobil geprüft.

## 17.09.2026 – Unteren Textur-Abbruch im Preloader behoben

- Hintergrund-Malfläche der maskierten Betonebene um 0,2 em nach unten
  erweitert. Arame-Glyphen werden bis zur Unterkante texturiert, ohne glatten
  Füllstreifen. Schriftgröße, Baseline, Logo-Position und Farblogik erhalten.
- Den gemeldeten Coral-/Cologne-Comedy-Frame auf Desktop und Mobil geprüft.
- Startseiten-Asset-Version erhöht, damit Browser die Korrektur neu laden.

## 17.09.2026 – Neue Website-Aufnahmen für beide Referenzlisten

- Gelieferte Aufnahmen für NOEY, CA’N SORT, MDB Finance und LINK ersetzt;
  BGF+ Architekten, Conlivo und medium Architekten als neue Website-Teaser ergänzt.
- Website Design und Website-Konzept verwenden dieselben neun Referenzen;
  goSchneider und System 360 samt bestehender Poster bleiben unverändert.
- Sieben neue Videos als H.264 in 1280 × 720 mit Faststart ohne Ton und ohne
  Tempoänderung aufbereitet, passende WebP-Poster generiert. Neue Asset-Namen
  verhindern veraltete Cache-Versionen; bestehende Aufnahmen bleiben erhalten.
- Direktlinks zur Kundenwebsite, Masonry, ARAME, Hoverzoom und Parallax erhalten.
- Neue Videodateien zusammen 42,2 MiB statt 80,9 MiB (rund 48 Prozent weniger);
  Laufzeiten identisch zu den gelieferten Aufnahmen. Desktop/Mobil geprüft.

## 17.09.2026 – Verbindlicher Farbwechsel bei jedem Reel-Frame

- Vorherige Logo-Farbe bei jeder Auswahl ausgeschlossen, inklusive weißer
  Startsequenz; Farb- und Bildwechsel erfolgen gemeinsam ohne Farbtransition.
- Weiß und Off-White nicht direkt nacheinander, damit der Farbwechsel sichtbar ist.
- Palette um Off-White und Marken-Dunkelgrau ergänzt. Lokaler Kontrast wählt
  unter verbleibenden Farben; NextBed erhält kein Dunkelgrau.
- Helle Betonstruktur für Dunkelgrau, dunkle Struktur für die übrigen Füllungen.

## 17.09.2026 – Preloader-Maskierung und Motivkontrast

- Betonebene übernimmt explizit dieselben Schriftmaße und Abstände wie das
  Logo, ohne abweichenden Block-Zeilenkasten; Struktur bleibt bis zum Ausblenden.
- Logo-Füllung anhand lokaler Kontrastwerte gewählt, schwächere Bildbereiche
  stärker gewichtet. NextBed ohne dunkle Füllung; kein reines Schwarz.
- Dezente 97-Prozent-Deckkraft im Reel; normale weiße Startsequenz bleibt erhalten.

## 17.09.2026 – Website-Referenzen direkt verlinkt

- Alle sechs Website-Teaser auf Website Design und Website-Konzept öffnen
  die tatsächliche Kundenwebsite in einem neuen Tab statt interner Case-Seiten.
- LINK-Karriere-Teaser ebenfalls verlinkt und um den Markenpfeil ergänzt.

## 17.09.2026 – LINK-Kundenlogo in Originalfarben

- LINK-Logo in sämtlichen Rezensionsmodulen ohne Weißfilter dargestellt;
  Originalfarben, kleine Größe und Position unten rechts beibehalten.

## 17.09.2026 – CA’N SORT-Kundenlogo in Originalfarben

- CA’N SORT-Logo auf allen Kundenbildern ohne Weißfilter in Originalfarben;
  Größe und Position bleiben unverändert. Keine neue Cutout-Datei erforderlich.

## 17.09.2026 – Synchroner Coral-/Weiß-Rhythmus im Preloader

- Logo-Farbe springt bei jedem Bildwechsel in derselben Animation-Frame-Ausführung.
- Coral und Weiß alternieren; Schwarz nur optional beim hellen NextBed-Motiv.
- Betontextur deutlicher sichtbar und feiner: 1600px-Quelle auf maximal
  500 CSS-px pro Kachel, scharf bis 3×-Pixeldichte ohne Hochskalierung.
- Erste Sequenz bleibt normales weißes Logo ohne Textur.

## 17.09.2026 – Kontrastoptimierter Preloader mit Betonstruktur

- Füllfarbe anhand der relativen Bildluminanz im tatsächlich sichtbaren Bereich
  hinter der Wortmarke ausgewählt; höchster mittlerer logarithmischer Kontrast
  aus Weiß, Schwarz und Coral statt fester Farbreihenfolge.
- Separate HD-Betontextur innerhalb der Glyphen über der Vollfüllung;
  Helligkeit zur Füllung angepasst, maximal 800 CSS-px pro 1600px-Texturkachel.
- Erste Sequenz bleibt das normale weiße Logo ohne Textur; ARAME unverändert.

## 17.09.2026 – Markenlogos auf Kundenbildern

- Alle vier Rezensionskarussells und 32 Case-Kundenstimmen mit passendem
  Markenlogo unten rechts im Bildcontainer ergänzt.
- Bestehende Logos weiß dargestellt, maximal 88 × 32px, mit leichtem Schatten.
- Portrait-Zuschnitt, Reveal und Parallax erhalten; Logos dekorativ und lazy geladen.

## 17.09.2026 – Footer-Artefakte bereinigt

- Vier versehentlich nach dem HTML-Ende eingefügte goSchneider-Logo-Links
  auf der Startseite entfernt; reguläre Projektlogos bleiben erhalten.
- CSS nach dem HTML-Ende auf zwei Situationsseiten in den Styleblock verschoben.
- Regressionstest: Technical Preflight meldet Inhalte nach dem HTML-Ende.

## 17.09.2026 – Solide Logo-Füllung statt Betonmaske

- Erste Preloader-Sequenz wieder mit der normalen weißen Wortmarke.
- Folgeframes verwenden solide Weiß-, Coral- oder Schwarzfüllungen,
  passend zum jeweiligen Bild, bei unveränderter ARAME-Wortmarke.
- Texturmaskierung und zusätzlicher Textur-Preload entfernt.

## 17.09.2026 – Betontextur-Maske im Hero-Preloader

- Farbige Vollflächen durch HD-Betontextur in der originalen ARAME-Wortmaske ersetzt.
- Tonwechsel pro Frame: Coral, Weiß, Grau, Schwarz; Form und Schrift unverändert.
- Transparente Textur lässt die Motive durchscheinen; 1600px-Quelle wird
  maximal auf 800 CSS-px gekachelt statt hochskaliert.

## 17.09.2026 – Hover und Markenpfeile in Leistungsreferenzen

- Alle Leistungs-Referenzlisten: Bild-/Videozoom bei Hover um 5 Prozent,
  entsprechend der großen Projektliste, unabhängig vom Container-Parallax.
- Diagonale Pfeile durch den bestehenden SVG-Markenpfeil ersetzt.
- Touch und reduzierte Bewegung ohne Hoverzoom.

## 17.09.2026 – Einheitliche Wortmarke im Hero-Preloader

- Ursprüngliche ARAME-Wortmarke durch alle 13 Bildframes beibehalten.
- Nur die pro Motiv abgestimmte komplementäre Kontrastfarbe wechseln;
  Schrift, Größe und Laufweite bleiben konstant.
- Alte Schriftvarianten und Intro-Font-Stylesheet aus der Startseite entfernt.

## 17.09.2026 – Container-Parallax für Leistungsreferenzen

- Alle dreizehn bestehenden Leistungs-Referenzlisten verwenden Parallax
  am gesamten Teasercontainer: Motiv, Titel und Copy bewegen sich gemeinsam.
- Verschiebung auf 16px begrenzt; kein zusätzlicher Bild-Parallax. Reveal
  bleibt erhalten. Touch/Mobile und reduzierte Bewegung ohne Parallax.
- Gemeinsame Formatierung auch auf Website Design eingebunden;
  verbindliche Regel für künftige Referenzlisten in AGENTS dokumentiert.

## 17.09.2026 – Mindestens fünf Projekte je Referenzliste

- Die elf bislang dreiteiligen Leistungs-Referenzlisten um je zwei passende
  Projekte erweitert. Website Design und Website-Konzept behalten sechs.
- Corporate Design verwendet weiterhin Case-Heros; übrige Leistungen zeigen
  konkrete Anwendungen, Motion Design ergänzt medium und pause and play.
- Responsive 480/960px-WebPs, Lazy-Loading, ARAME und bestehende Bewegung
  bleiben erhalten; keine zusätzlichen Logos.

## 17.09.2026 – Case-Heros für Corporate-Design-Referenzen

- Die drei Teaser auf Corporate Design zeigen die Hero-Motive der jeweiligen
  Projektseiten statt Anwendungsmockup bzw. Styleguide-Seiten.
- Responsive 480/960px-WebPs mit Lazy-Loading; Texte, Links und Motion erhalten.

## 17.09.2026 – Copygestaltung der Sektion 01 vereinheitlicht

- Aufzählungen unter 01 auf den Leistungsdetailseiten in semantische Listen
  mit korallfarbenen Pfeilen, Trennlinien und fett gesetzten Leitbegriffen
  überführt, nach der bestehenden Website-Design-Vorlage.
- Einleitung und Abschluss bleiben Absätze; sechs erklärende Langtexte
  erhalten gezielte Hervorhebungen ohne Umwandlung in künstliche Listen.
- Nur Sektion 01 angepasst; Referenzlisten, übrige Sections und FAQ unverändert.
- Formatierungsvorlage als verbindliche Arbeitsregel in AGENTS dokumentiert.

## 17.09.2026 – Leistungsreferenzen ohne zusätzliche Logos

- Zusätzliche Markenlogos aus allen Leistungs-Referenzlisten entfernt,
  einschließlich Website Design und Website-Konzept. Titel, Copy und Motion bleiben.
- Packaging: Noveltea durch das gewünschte Rum-Tea-Motiv mit Shaker ersetzt;
  responsive WebPs in 480/960px, Lazy-Loading und vollständiger Bildausschnitt.
- Poodlewohl bleibt bis zur Auswahl eines neuen Motivs unverändert.

## 17.09.2026 – Referenzen auf visuellen Leistungsdetailseiten

- Referenzlisten nach Sektion 01 auf Corporate Design, Bildwelten, Motion
  Design, Icons/Illustrationen, Fotoproduktion, Packaging, Key Visuals,
  Kampagnenentwicklung, Retail Design, Headlines/Textkonzept und Social Media.
- Leistungsspezifische Anwendungen mit Case-Links und kleinen Original-Logos;
  gemeinsame Formatierung nach Website Design: ARAME, Dreier-Masonry,
  Reveal/Parallax sowie zwei bzw. eine Spalte auf kleineren Bildschirmen.
- Responsive WebPs in 480/960px mit Lazy-Loading; natürliche Bildproportionen
  für Plakate und Verpackungen. Motion Design nutzt echte Logo-Animationen.
- Website-Konzept erhält dieselben sechs Referenzen und 0,5-fachen
  Scroll-Videos wie Website Design, ebenfalls direkt nach Sektion 01.
- Desktop und Mobile geprüft, alle zwölf Module ohne horizontalen Überlauf;
  technischer Preflight und SEO-Gauntlet: 133 Seiten, jeweils 0 Befunde.

## 17.09.2026 – Nachprüfung von ADSUITS: Zustimmung auch in den Einstellungen

- Direkten „Alle akzeptieren“-Button im Einstellungsdialog ergänzt; beide
  Zustimmungsbuttons verwenden denselben vorhandenen Consent-Speicherpfad.
- „Nur notwendige“ und individuelles „Auswahl speichern“ bleiben verfügbar.
  Keine neue Tracking-Freigabe ohne Auswahl, kein Zurücksetzen bestehender
  Entscheidungen und keine GTM-/Ads-Kontoänderung.
- Erstbesuch und Wiederbesuch über den Einstellungsdialog sowie identische
  Zeitstempel in Local Storage und Kompatibilitätscookie als Tests ergänzt.
- Kein paralleles Arbeiten am GTM während der Agenturabnahme dokumentiert.
- Consent-Gauntlet: 17 Szenariogruppen bestanden; technischer Preflight
  und SEO-Gauntlet jeweils 133 Seiten, 0 Befunde. Externe GTM-Tags und
  tatsächliche Buchungs-Conversions sind damit nicht separat abgenommen.

## 17.09.2026 – Dennis-Preloaderbild scharf darstellen

- Ursache der Pixeligkeit korrigiert: Reel-Bild hatte versehentlich die
  `sizes`-Angabe kleiner Teaser und wählte deshalb zu geringe Auflösungen.
- Cover-gerechte `sizes` und zusätzliche 3840px-WebP-Fassung aus dem
  Original; responsive Varianten bleiben erhalten, Timing unverändert.
- Browserauswahl bei 2560px bestätigt die 3840px-Fassung; mobile Prüfung
  ohne Überlauf. Technischer Preflight und SEO-Gauntlet jeweils ohne Befunde.

## 17.09.2026 – Markenlogos an Website-Referenzen

- Original-Logos für NOEY, CA’N SORT, goSchneider, MDB Finance, LINK und
  System 360 zwischen Video und ARAME-Titel ergänzt (maximal 88×32px).
- Vorhandene SVGs wiederverwendet, PNG-Logos als kleine WebPs optimiert;
  Lazy-Loading und leere Alt-Texte vermeiden doppelte Namensansagen.
- Browserprüfung der Logos und des 3/2/1-Spaltenrasters bestanden;
  technischer Preflight und SEO-Gauntlet: 133 Seiten, jeweils 0 Befunde.

## 17.09.2026 – Ruhigere Website-Videos und dritte Referenzspalte

- Sechs Website-Referenzvideos auf 0,5-fache Wiedergabegeschwindigkeit gesetzt;
  Einstellung auch nach dem Lazy-Laden der Metadaten beibehalten.
- Desktop-Masonry auf drei Spalten erweitert, bis 1000px zwei, bis 540px eine.
  Unterschiedliche Medienhöhen, ARAME, Motion und stumme Loops ohne Controls
  bleiben erhalten; keine Änderung am Tempo der Case-Videos.

## 17.09.2026 – Gesammelte Website- und Performance-Änderungen

- Website-Referenzen, Leistungsdetail-Copy und goSchneider-Bildoptimierung
  gemeinsam zur Veröffentlichung vorbereitet; README auf Endstand korrigiert.
- Technischer Preflight und SEO-Gauntlet: 133 Seiten, jeweils 0 Befunde.
- Der Audit der übrigen Copy-Hierarchien ist eine Empfehlung; noch keine
  Umstellung ihrer Absätze in Listen oder ihrer FAQ-Bullets erfolgt.

## 17.09.2026 – Website-Projekttitel an Projektliste angeglichen

- ARAME, Schriftgröße, Gewicht, Zeilenhöhe und Bildabstand der Projektliste
  für alle sechs Website-Referenzen übernommen; Kurzcopy unverändert.

## 17.09.2026 – Drei weitere Website-Referenzen

- MDB Finance, LINK Karriere und System 360 in „Website-Projekte“ ergänzt.
- Gelieferte Videos als 1280×720-H.264 mit Faststart und WebP-Postern optimiert;
  stumme Loops ohne Steuerung, Lazy-Autoplay und bestehendes Parallax/Reveal.
- MDB und System 360 führen zu ihren Cases; LINK ohne erfundenen Case-Link.

## 17.09.2026 – Breitere Copy-Spalten auf Leistungsdetailseiten

- Auf allen 30 Leistungsdetailseiten Body von 62ch auf 72ch, FAQ von 66ch
  auf 76ch und Intro von 52ch auf 58ch verbreitert; Website-Design-Aspektliste
  ebenfalls auf 72ch angeglichen.
- `text-wrap:pretty` unterstützt natürliche Umbrüche ohne einzelne Schlusswörter;
  das responsive Raster, Schriftgrößen und Headline-Satzbreiten bleiben erhalten.

## 17.09.2026 – Website-Design-Einordnung und Listenhierarchie

- „Phase Website Design“ vor „Website-Projekte“ verschoben.
- Drei Leistungsaspekte als semantische Liste mit hervorgehobenen Begriffen
  und bestehendem Pfeil-Symbol aufbereitet; FAQ-Quadrate ebenfalls ersetzt.
- Inhaltslisten auf der gesamten Website-Design-Seite geprüft; Projektteaser
  und Navigation behalten ihre jeweiligen Link-Pfeile und Darstellungsregeln.

## 17.09.2026 – Einheitliche Copy-Farbe auf Leistungsdetailseiten

- Fließtext und FAQ-Listen auf allen 30 Leistungsdetailseiten von `--ink-60`
  auf `--ink` umgestellt, entsprechend der Leistungsübersicht.
- Sekundäre Beschriftungen und Website-Projekt-Teaser bleiben abgestuft;
  Typografie, Raster und Abstände unverändert.

## 17.09.2026 – Website-Projekte auf der Leistungsseite Website Design

- Direkt unter dem Intro eine Website-Referenzsection ergänzt: NOEY Solutions,
  CA’N SORT und goSchneider mit den drei markierten Scroll-Videos aus Downloads.
- Bestehenden Netzwerk-/Projektlistenstil mit Trennlinien, Titel, Kurzcopy und
  Case-Link übernommen; zweispaltiges Masonry mit variierenden Videoformaten,
  mobil eine Spalte. Gestaffelter Reveal und vorhandener Parallax-Loop; Touch
  und Reduced Motion ohne Parallax, Reduced Motion ohne Reveal/Autoplay.
- Videos auf 1280×720 H.264 optimiert, ohne Ton mit Faststart; lokale WebP-Poster.
  Bestehendes Lazy-Autoplay lädt in Sichtnähe und pausiert außerhalb, keine Controls.
- Desktop- und Mobile-Prüfung sowie technischer Preflight und SEO-Gauntlet:
  133 Seiten, jeweils 0 Befunde.

## 17.09.2026 – goSchneider-Medien responsiv optimiert

- Kleinere WebP-Varianten mit 480/960/1600 px ergänzt; passende Auswahl über
  `srcset`/`sizes` in Case und allen 134 Root-HTML-Seiten mit goSchneider-Bildern.
  Teaser nutzen zusätzlich eine kleinere Fallback-Datei, große Original-WebPs
  bleiben erhalten. Keine Änderung des Layouts oder der Bildmotive.
- Drei Gallery-Videos auf bestehendes `data-lazy-autoplay`, `data-src` und
  `preload="none"` umgestellt: keine initiale Videoquelle, automatischer stummer
  Loop in Sichtnähe, Pause außerhalb und bestehende Save-Data-/Reduced-Motion-Regeln.
- Regenbogen-Poster von PNG (194 KiB) auf WebP (25 KiB) umgestellt.
- Browserprüfung: mobile Auswahl der 480-px-Variante, keine Videoquellen am
  Seitenanfang, Website-Video in Sichtnähe spielend im Loop ohne Controls.
- Technischer Preflight und SEO-Gauntlet: 133 Seiten, jeweils 0 Befunde.

## 17.09.2026 – Dennis Schneider im Startseiten-Hero-Reel

- FinaPlus-Shootingmotiv im Preloader-/Hero-Reel durch das bestehende
  optimierte Werkstattmotiv von Dennis Schneider (`GoSchneider18.jpg`) ersetzt.
- Reihenfolge, Schriftwechsel, Animations-Timing und abschließendes Video
  unverändert beibehalten.

## 17.09.2026 – Klarere Consent-Beschriftungen

- Ablehnungsbutton auf beiden Ebenen von „Alle ablehnen“ in „Nur notwendige“
  umbenannt. „Alle akzeptieren“ und „Einstellungen“ bleiben die direkten
  Optionen; „Auswahl speichern“ bleibt dem Einstellungsdialog vorbehalten.
- Keine Änderung an Kategorieauswahl, Speicherlaufzeit, Overlay, Freigaben
  oder GTM. Bestehende Entscheidungen bleiben gültig.
- Beschriftungen als Assertions in den isolierten Consent-Gauntlet aufgenommen.
- Alle 15 Consent-Testgruppen bestanden; technischer Preflight und SEO-Gauntlet:
  jeweils 133 Seiten, 0 Befunde. `git diff --check` ohne Befund.

## 17.09.2026 – goSchneider-Leistungslinks aktiviert

- Alle zwölf Einträge unter „Was wir gemacht haben“ mit den passenden
  vorhandenen Leistungsseiten verknüpft; bestehende Typografie und Linkstile
  beibehalten.
- Im Browser alle zwölf Links geprüft; technischer Preflight und SEO-Gauntlet:
  jeweils 133 Seiten, 0 Befunde.

## 17.09.2026 – Doppelter Abstand zwischen Case-Hero und Headline

- Gemeinsamen oberen Abstand der ersten Headline auf allen 41 Projektseiten
  um 100 % erhöht; Desktop und mobile Clamp-Werte jeweils exakt verdoppelt.
- Case-Cache-Version und technische Erwartung auf `v=177` angehoben.
- Responsive Browserprüfung bestanden; technischer Preflight und SEO-Gauntlet:
  jeweils 133 Seiten, 0 Befunde. `git diff --check` ohne Befund.

## 17.09.2026 – Alte Good-Humor-Adresse dauerhaft weitergeleitet

- `/brandbuilding-good-humor` als permanente Vercel-Weiterleitung (308) auf
  den bestehenden Case `/case-good-humor` ergänzt.
- Redirect-Liste und Vercel-Konfiguration synchron gehalten; vorhandene
  `/good-humor`-Weiterleitung, Case-Inhalte, Canonical und Sitemap unverändert.
- Keine pauschale Weiterleitung für andere alte Brandbuilding-Adressen;
  deren jeweilige fachliche Nachfolger müssen separat abgeglichen werden.

## 17.09.2026 – Git-Stand und Consent-Vorbereitung zusammengeführt

- Bestehenden Remote-Commit zur Consent-/GTM-Vorbereitung ohne Überschreiben
  übernommen; neue goSchneider- und Change-Kommunikationsseite auf den
  Consent-v9-Loader angeglichen. Case-Cache `v=176` bleibt erhalten.
- Gemeinsamer technischer Preflight und SEO-Gauntlet: 133 Seiten, 0 Befunde.

## 17.09.2026 – goSchneider-Gallery-Intro ausgetauscht

- Das große Dennis-Werkstattmotiv am Gallery-Anfang durch `GoSchneider80.jpg`
  mit Einlage in den Händen ersetzt; optimiertes WebP, unveränderter Modultyp.
- Hero und Projektteaser nicht verändert.
- Abschließender technischer Preflight und SEO-Gauntlet einschließlich des
  ergänzten Passformmotivs: jeweils 133 Seiten, 0 Befunde.

## 17.09.2026 – Weiteres goSchneider-Passformmotiv

- `GoSchneider91.jpg` aus dem Originalshooting als optimiertes WebP-Hochformat
  in das bestehende Case-Mosaic aufgenommen; Raster und Formatierungsregeln
  unverändert beibehalten.

## 17.09.2026 – goSchneider, Case-Module und verbindliche Duplizierungsregeln

- goSchneider-Projektseite mit Christians Briefing, finalem Hero, Branding-,
  Packaging-, Produkt- und Shootingmaterial aufgebaut; Texte oben, großes
  Introbild und gemischtes gemeinsames Gallery-Raster darunter.
- Gelieferte Website-Aufnahme `goschneider-scroll.mp4` als stummer 29,63-s-Loop
  ohne Controls integriert. Markenfigur-Videos laufen ebenfalls stumm im Loop;
  vier verteilte Regenbogenflächen bewegen sich ohne weißen Vorlauf/Soft-Fade.
- Christian-Perspektive unten ergänzt; Dennis-Kundenquote bis zur Lieferung
  unsichtbar vorbereitet. Alle elf persönlichen Stimmen nach NextBed vereinheitlicht.
- goSchneider-Relevanzbereich mit Originalpfeil, Referenz-Headline, Copy-Raster
  und CTA-Abständen korrigiert. Alle 178 goSchneider-Bildteaser auf Hero umgestellt.
- Gemeinsame Mosaic-Medienhöhen stabilisiert und Herausforderung-Headlines auf
  die volle verfügbare Breite erweitert; Case-Cache-Version `v=176`.
- Neue Leistungsseite Interne Kommunikation / Change-Kommunikation vorbereitet;
  die ergänzenden LINK- und Haftpflichtkasse-Cases stehen noch aus.
- `AGENTS.md` und `CASE-FORMATIERUNGSREGELN.md` machen die 1:1-Übernahme der
  bestehenden Case-Formatierungen verbindlich; NextBed als Hauptreferenz,
  NOEY als zweite Kontrolle. Abweichungen nur nach ausdrücklicher Freigabe.
## 24.09.2026 – Leistungsübersicht und Prozessraster überarbeitet

- Sticky Sprungnavigation am oberen Viewportrand für die vier Prozessphasen
  ergänzt.
- Coral-Schnelleinstieg in den Seitencontainer begrenzt, obere Linie entfernt
  und Betontextur im Übergang per Multiply eingebunden.
- Die fünf Leistungskarten nutzen feste Textzeilen, sodass Nummern,
  Headlines und Beschreibungen spaltenübergreifend bündig beginnen.
- Der Projekt-Einstieg kombiniert Coral, Wolfram-Porträt und Betontextur als
  persönliches Modul; Headline, Eyebrow und CTA sind auf Desktop und Mobile
  responsiv angeordnet.
- Das Modul ist als enger Split-Screen umgesetzt: CTA direkt unter dem Copytext,
  Porträt vollflächig in der rechten Coral-Hälfte.
- Die Coral-Fläche beginnt auf Desktop an der äußeren Seitenrasterkante und
  läuft mobil wieder vollflächig aus; die Copy erhält einen kontrollierten
  Innenabstand.
- Die globale Abschnittslinie am Übergang zur Phase „Umsetzen“ ist für dieses
  Modul explizit deaktiviert.
- Prozessbereich als dreispaltiges Raster mit Sidezeiler, Bodytext und
  Projektablauf neu ausgerichtet; Mobile fällt auf ein einspaltiges Layout
  zurück.
- Statische Prüfung ohne Befunde.

## 16.09.2026 – Consent-Modal und Signalvorbereitung für ADSUITS

- Kompakten Eckhinweis durch ein zentriertes Modal mit dunkelgrauem Overlay
  ersetzt; gleichwertige Akzeptieren-/Ablehnen-Buttons und direkte Einstellungen.
- Hero-Reel-Ende separat signalisiert: Auswahl nach 200 ms statt erst nach dem
  vollständigen Video-Loop; Fallback von 42 auf 8 Sekunden verkürzt.
- Fokusführung, beidseitige Tab-Schleife, Escape, Footer-Wiederöffnung und
  Wiederherstellung bestehender `inert`-Zustände getestet und stabilisiert.
- Beschädigte Cookies, abgelaufene/zukünftige Auswahl, Cookie-Fallback bei
  blockiertem Local Storage sowie verzögerte Clarity-Rückmeldungen abgesichert.
- Kategoriebezogene Cookie-Bereinigung bei Teilwiderruf und Neustart bereits
  geladener optionaler Dienste; GTM-Borlabs-Brücke und Consent Mode erhalten.
- Neuer Loader `consent-v9.js`, CSS/JS aller Seiten `v=174`; Speicherversion 4
  bleibt kompatibel. SalesViewer, Ads-Kampagnen und Budgets unverändert.
- Reproduzierbarer Browser-Gauntlet unter `tools/consent-gauntlet.cjs`: 15
  Testgruppen erfolgreich, Tracking-Endpunkte dort isoliert. Technischer
  Preflight und SEO-Gauntlet: 131 Seiten, jeweils 0 Befunde.
- Übergabe und Live-Prüfmatrix unter `docs/CONSENT-ABNAHME-2026-09-16.md`.
  GTM-Preview und echte Erstgespräch-Buchung sind keine durch diese isolierten
  Tests ersetzte Abnahme.

## 15.09.2026 – Eugen Regehr im Über-uns-Netzwerk ergänzt

- Eugen Regehr mit eigenem Porträt, Rolle „Full-Stack Developer“ und direktem
  E-Mail-Link `mail@eugen.work` in der vorhandenen Netzwerkkartengestaltung ergänzt.
- Platzierung unterhalb der ersten Reihe im bestehenden Masonry-Raster;
  keine Änderungen an den beiden Inhaberprofilen.
- Browserprüfung der Platzierung und technischer Preflight: 131 Seiten, 0 Befunde.

## 15.09.2026 – Case-Intro am gemeinsamen Textraster ausgerichtet

- Intro-Copy aller 40 Projektseiten bündig an der rechten Abschnitts-Copy
  ausgerichtet: beide Module nutzen dieselbe Spaltenbreite und denselben Gap.
- Logos füllen auf Desktop die breitere linke Spalte und erscheinen dadurch
  größer. Bis 820 px werden beide Module einspaltig; Logos bleiben kompakt.
- Gemeinsame CSS-Regel und erwartete Case-Asset-Version auf `v=173` gebracht.
- Alle 40 Cases bei 1440, 1024, 821, 820, 390 und 320 px geprüft: Intro und
  Abschnittstexte bündig, Logos innerhalb ihrer Spalte und keine Überläufe.
  Technischer Preflight und SEO-Gauntlet: 131 Seiten, jeweils 0 Befunde.

## 15.09.2026 – Nextbed und NOEY in der Projektübersicht getauscht

- Die vollständigen Projektkacheln für Nextbed und NOEY in `projekte.html`
  miteinander getauscht: Nextbed auf Position 1, NOEY auf Position 3.
- Wackelzahn bleibt auf Position 2. Medien, Beschriftungen, Case-Links und
  Branchenfilter wurden unverändert mit den jeweiligen Kacheln verschoben.
- Technischer Preflight und SEO-Gauntlet: 131 Seiten, jeweils 0 Befunde.

## 15.09.2026 – Headline-Spalten auf allen Projektseiten verbreitert

- Gemeinsame Headline-Spalte aller 40 Case-Seiten auf mindestens 300 px bzw.
  25 % des Desktop-Rasters verbreitert und den Spaltenabstand reduziert.
- Abschnittsüberschriften umbrechen nur noch an Wortgrenzen; insbesondere
  „Ausgangslage“ und „Markenführung“ verlieren keine einzelnen Endbuchstaben
  mehr an eine zusätzliche Zeile. Das einspaltige Layout bis 820 px bleibt.
- Die Layout-Regel zentral in `site.css` verankert und deren Cache-Version auf
  allen Case-Seiten auf `v=172` erhöht.
- Technische Versionsprüfung für Cases gezielt auf `v=172` angepasst; alle
  übrigen Seiten bleiben bei `v=171`. CSS und JS müssen weiterhin dieselbe
  erwartete Version verwenden, der Consent-Loader bleibt im Dokument-Head.
- Browserprüfung: alle 40 Cases mit 89 Abschnittsüberschriften bei 1440, 1024,
  821, 820, 390 und 320 px ohne Überlauf oder Wortzerlegung. Technischer
  Preflight und SEO-Gauntlet: 131 Seiten, jeweils 0 Befunde.

## 14.09.2026 – Sortlist Radar integriert

- Das bereitgestellte Sortlist-Radar-Profil `roNBkiXpHEc` auf allen 130
  Sitemap-Seiten eingebunden; Sitzungs-, Formular-, Klick- und Downloadtracking
  sind entsprechend der Radar-Konfiguration aktiviert.
- Radar nur auf dem kanonischen Produktionshost und nach Einwilligung in
  „Marketing & externe Inhalte“ laden lassen. SalesViewer bleibt bis zum
  geplanten Wechsel parallel und weiterhin bannerunabhängig aktiv.
- Consent-Version auf 4 und die cache-sichere Datei auf `consent-v8.js`
  angehoben. Der Loader liegt im Dokument-Head; UI-Bindung erfolgt weiterhin
  erst nach aufgebautem DOM.
- Consent-Text, Datenschutzerklärung, README, technische Dokumentation und
  Preflight-Regeln um Sortlist Radar erweitert.

## 14.09.2026 – SalesViewer bannerunabhängig aktiviert

- SalesViewer auf dem kanonischen Produktionshost `www.concrete-designs.de`
  aus der Marketing-Einwilligungsschranke gelöst; der Tracker startet nun bei
  jedem Seitenaufruf unabhängig von einer Cookie-Banner-Entscheidung.
- Google Analytics, Clarity, Google Ads, LinkedIn, Microsoft Advertising und
  das dynamische Sortlist-Badge bleiben unverändert consent-gesteuert.
- SalesViewer aus der Borlabs-Kompatibilitätsgruppe und der sichtbaren
  Marketing-Auswahl entfernt, damit der Banner keine irreführende Sperrwirkung
  mehr behauptet.
- Datenschutzerklärung um einen eigenen SalesViewer-Abschnitt mit der
  dokumentierten Rechtsgrundlage, den cookiefreien Anbieterangaben und dem
  Opt-out ergänzt. Eine juristische Einzelfallprüfung wird dadurch nicht
  ersetzt.
- Consent-Skript cache-sicher von `consent-v6.js` auf `consent-v7.js`
  versioniert und auf allen 130 Sitemap-Seiten aktualisiert.
- README, Consent-Dokumentation und technischer Preflight an die neue
  Integrationslogik angepasst.

## 14.09.2026 – Lokale Entscheidungsseite für Frankfurt ergänzt

- Neue Unterseite `/branding-designagentur-frankfurt/` als gestalterische und
  funktionale Dublette der Hamburger Standortseite angelegt. SEO-Titel, H1,
  Meta-Daten, strukturierte Service-Daten, FAQ und lokale Copy beziehen sich
  auf Frankfurt am Main und die Rhein-Main-Region.
- Eigenes dokumentarisches Team-Hero aus dem CONCRETE-Shooting eingesetzt, als
  performantes WebP aufbereitet und den Bildfokus auf die Köpfe gelegt;
  Standortfoto und Anschrift auf Westerbachstraße 47, 60489 Frankfurt a. M.
  umgestellt.
- Das Masonry-Raster zeigt BGF+, FinaPlus, be.care, Boneß & Euteneuer,
  we:celebrate Streetfood, MDB Finance und CA'N SORT mit ihren realen Case-
  Bildern und Detailseiten.
- Kundenstimmen-Karussell der Frankfurt-Seite auf die realen Statements von
  Boneß & Euteneuer, BGF+, be.care, CA'N SORT und MDB Finance umgestellt.
- Frankfurt direkt nach Hamburg ausschließlich in der Footer-Navigation unter
  „Agentur“ ergänzt und den zentralen Footer auf alle 131 produktiven Seiten
  synchronisiert; die Hauptnavigation bleibt unverändert.
- Frankfurt-Seite als 131. URL in die Sitemap aufgenommen und den technischen
  Preflight auf 131 erwartete Seiten aktualisiert.

## 14.09.2026 – Lokale Entscheidungsseite für Hamburg ergänzt

- Neue Unterseite `/branding-designagentur-hamburg/` als hochwertige lokale
  Entscheidungsseite für organische Suche und passende Google-Ads-Anzeigengruppen
  umgesetzt, ohne die Hauptnavigation oder bestehende Ads-Ziele zu verändern.
- SEO-Titel auf „Branding- & Designagentur Hamburg | CONCRETE“, H1 auf
  „Branding- & Designagentur in Hamburg“ und den Einstieg auf das Zusammenspiel
  von Markenstrategie, Design und digitalen Anwendungen ausgerichtet.
- Reale Cases für Conlivo, Little Big Pasta, medium Architekten, NOEY, Baked,
  Immofolia und Poodlewohl in einem responsiven Masonry-Raster mit variierenden
  Bildformaten und ohne starre Rasterlücken angeordnet. Den weißen Rand des
  abgerundeten Conlivo-Originalbildes innerhalb des Containers sauber beschnitten.
- Das Rezensionskarussell auf zehn eindeutige Kundenstimmen erweitert: Conlivo,
  goodBytz, NOEY, Little Big Pasta, SKNMETRICS, Poodlewohl, Immofolia, Baked,
  Noveltea und LINK. Wiederholungen erscheinen erst nach einem vollständigen
  Karusselldurchlauf.
- Standortsektion im Schrammsweg mit gleich hoher Hausdarstellung und kompakter
  Ansprechpartner-Zeile umgesetzt. Die beiden gleich formatierten Karten für
  Wolfram Stratmann und Christian Rosenberger stehen bündig nebeneinander direkt
  unter dem Hausfoto und nehmen gemeinsam exakt dessen Breite ein. Sie enthalten
  Porträt, Funktion, direkte E-Mail und LinkedIn mit funktionierendem Hover;
  ausführliche Biografietexte wurden auf dieser Seite bewusst entfernt.
- Die rechte Standort-Copy folgt auf Desktop per Sticky-Verhalten den links
  angeordneten Bild- und Ansprechpartner-Modulen innerhalb der Sektion. Bei
  reduzierter Bewegung sowie auf Tablet und Mobile bleibt das Layout statisch.
- Das Porträt von Alexander Stade durch das aktuelle Querformat am Telefon
  ersetzt – sowohl in der Immofolia-Rezension der Hamburg-Seite als auch im
  Zitatmodul des Immofolia-Cases. Ein neuer Dateiname verhindert, dass Browser
  an dieser Stelle noch die alte Bildfassung aus dem Cache anzeigen.
- Hero-Aufbau an die bestehende Leistungsseite angeglichen, Hauptheadline auf
  maximal zwei Zeilen begrenzt und die Inhaltsüberschriften sowie Ziffern an die
  vorhandenen Typografiestufen angepasst. Projekt-Oberzeile auf „Ausgewählte
  Hamburger Projekte“ präzisiert und den Abstand zwischen Standort-Eyebrow und
  Headline auf den vertikalen Rhythmus des Designsystems gesetzt.
- Lokale Seite ausschließlich im Footer unter „Agentur“ verlinkt, in die
  `sitemap.xml` aufgenommen und die zentrale Footer-Fassung auf alle Seiten
  synchronisiert.
- Technischen Preflight auf 130 erwartete Sitemap-Seiten aktualisiert. SEO-
  Gauntlet und technischer Preflight: 130 Seiten, jeweils 0 Befunde.

## 13.09.2026 – Produktionstracking von Preview-Traffic getrennt

- GTM und SalesViewer auf den kanonischen Host `www.concrete-designs.de`
  begrenzt;
- Vercel-Previews und lokale Entwicklungsserver laden auch nach Einwilligung
  keine Analytics-, Ads-, Clarity- oder SalesViewer-Tags mehr;
- Consent-Skript als `consent-v6.js` veröffentlicht, damit bestehende Browser
  die Host-Sperre ohne veraltete Cache-Kopie erhalten;
- damit können interne Design- und Browserprüfungen die operative
  Lead-Auswertung künftig nicht mehr verfälschen.

## 13.09.2026 – SalesViewer im Relaunch aktiviert

- SalesViewer auf allen 129 Sitemap-Seiten über den zentralen Consent-Manager
  eingebunden; der öffentliche Tracker startet ausschließlich nach Einwilligung
  in „Marketing & externe Inhalte“.
- Consent-Version auf 3 und die cache-sichere Datei auf `consent-v5.js` erhöht,
  damit bestehende Entscheidungen die neue Datenkategorie nicht automatisch
  freigeben.
- Datenschutzerklärung um Verarbeitung, Anbieterhinweis und Opt-out ergänzt.
- Geheimen SalesViewer-API-Schlüssel weiterhin vom öffentlichen Website-Code
  und vom Repository getrennt; der API-Abruf bleibt Aufgabe des Audit-Workflows.
- Historisches Ads-Ziel `/tag/package-design` dauerhaft auf `/package-design`
  umgeleitet.
- Automatischen GitHub-Preflight für SEO- und Technikprüfungen ergänzt.

## 13.09.2026 – Phasenvideos auf der Leistungsübersicht ergänzt

- Die vier vorhandenen Mux-Videos für Verstehen, Definieren, Umsetzen und
  Begleiten in die jeweiligen Phasen der Leistungsübersicht eingebaut.
- Die bestehenden Poster, Playback-IDs und das gemeinsame Videoteaser-Muster
  übernommen: „Persönlich erklärt“, kompakte 16:9-Vorschau, Titel und
  korallfarbene Kennzeichnung im gewohnten CONCRETE-Look.
- Die Module jeweils zwischen dem Link zur Phasendetailseite und dem passenden
  Praxisbeispiel platziert; das vorhandene Prozessvideo bleibt unverändert.
- Alle fünf Videomodule auf Desktop und bei 390 × 844 px geprüft. Jeder Klick
  öffnet genau einen Mux-iframe, ersetzt das Poster vollständig und schließt
  einen zuvor aktiven Player. Damit umfasst die Website jetzt 18 Mux-Einbauorte
  für zehn eindeutige Videos auf elf Seiten.
- SEO-Gauntlet und technischer Preflight liefen für alle 129 Seiten ohne Befund.

## 13.09.2026 – Mobiler Leistungsstapel 02 → 03 bündig geschlossen

- Die Sonderbehandlung der letzten Kompetenzkarte entfernt: „Websites“ nutzt
  wieder dieselbe berechnete Höhe und Sticky-Oberkante wie „Strategie“ und
  „Branding“.
- Explizite Z-Ebenen für 01, 02 und 03 ergänzt, damit jede nachfolgende Karte
  die vorherige vollständig und in der richtigen Reihenfolge überdeckt.
- Den früheren zusätzlichen 200–340-px-Nachlauf nicht wieder eingeführt; nach
  Karte 03 schließt die folgende Sektion weiterhin ohne künstliche Coral-Fläche
  an.
- Beide Übergänge in einer echten 390 × 844-px-Browseremulation vermessen:
  01/02 und 02/03 liegen jeweils bündig auf der 87-px-Sticky-Oberkante.
- Globalen CSS-/JavaScript-Cache-Buster auf `v=171` erhöht.

## 13.09.2026 – BGF-Übergang zum Coral-Statement stabilisiert

- Eine sporadische große Papier-Leerfläche zwischen der BGF-Praxis-Sektion und
  dem korallfarbenen Statement reproduziert. Sie entstand, wenn der bisherige
  GSAP-Pin nach Reload oder Viewport-Wechsel seinen Endversatz vorzeitig auf
  das Statement übertrug.
- Die Positionierung des Statement-Moduls auf natives CSS-Sticky umgestellt;
  GSAP bleibt für den gescrubbten Wortaufbau zuständig. Die bestehende
  Überlagerung des BGF-Bildes in die Coral-Fläche bleibt unverändert erhalten.
- Neuberechnung bei Resize, Orientierung, Seitenwiederherstellung und am
  900-px-Breakpoint ergänzt. Einstieg, Sticky-Phase und Ausstieg wurden im
  Desktop-Browser geprüft.
- Globalen CSS-/JavaScript-Cache-Buster auf `v=170` erhöht. SEO-Gauntlet und
  technischer Preflight liefen für alle 129 Seiten ohne Befund.

## 13.09.2026 – Doppelte Darstellung der Mux-Player beseitigt

- Die gemeinsame Videoteaser-Logik so korrigiert, dass der Mux-iframe beim
  Öffnen den gesamten Poster-Inhalt inklusive Play-Badge ersetzt, statt vor das
  Vorschaubild gesetzt zu werden.
- Beim Schließen wird der ursprüngliche Teaser vollständig wiederhergestellt;
  Tastaturbedienung und die Begrenzung auf ein gleichzeitig aktives Video
  bleiben erhalten.
- Alle 14 Mux-Einbauorte auf elf Seiten gegen die zehn eindeutigen Playback-IDs
  geprüft. Kein Mux-Teaser enthält mehr eine parallele Legacy-Videoquelle.
- Öffnen und Schließen am Prozessvideo der Startseite im Browser verifiziert.
  SEO-Gauntlet und technischer Preflight liefen für alle 129 Seiten ohne Befund.
- Globalen CSS-/JavaScript-Cache-Buster auf `v=168` erhöht.

## 13.09.2026 – Home-Intro auf gemeinsamer Oberkante ausgerichtet

- Im Modul direkt unterhalb des Home-Heros den zusätzlichen oberen Abstand der
  linken Headline entfernt. Headline und rechter Body beginnen im zweispaltigen
  Desktop-Raster nun exakt auf derselben Oberkante.
- Die Anpassung ist bewusst auf dieses eine Modul begrenzt. Mobile Stapelung,
  Typografie, Spaltenbreiten, Video-Teaser und andere Split-Module bleiben
  unverändert.
- Desktop visuell geprüft sowie SEO-Gauntlet und technischer Preflight erneut
  für alle 129 Seiten ohne Befund ausgeführt.

## 13.09.2026 – Relaunch-Tracking und Search Console verifiziert

- Die neue `sitemap.xml` ist in der Google Search Console erfolgreich
  verarbeitet und weist 129 erkannte Seiten aus. Die zwei alten
  WordPress-Sitemap-Einträge bleiben als Aufräumaufgabe dokumentiert.
- Den veröffentlichten GTM-Container `GTM-N8223FX` als Live-Version 39
  bestätigt. GA4, Google Ads, Microsoft Clarity, LinkedIn und Microsoft UET
  sind darin weiterhin enthalten und werden durch den Consent-Manager erst
  nach der passenden Einwilligung geladen.
- Microsoft Clarity mit dem richtigen Projekt `wi4ewsyrmw` abgeglichen und den
  Live-Empfang durch einen Testbesuch bestätigt. Das dynamische Sortlist-Badge
  ersetzt nach Marketing-Einwilligung erfolgreich den lokalen Fallback-Link.
- SalesViewer ist weder im Relaunch-Code noch im Live-GTM vorhanden; die
  sichtbare Erfassung endet vor dem Relaunch. Die datenschutzkonforme
  Neuverknüpfung bleibt ausdrücklich offen.
- Im Google-Ads-Konto sind die technischen Conversion-Tags vorhanden, die
  Zielvorhaben melden jedoch weiterhin inaktive beziehungsweise falsch
  konfigurierte Aktionen. Diese Konto-Bereinigung bleibt eine externe Aufgabe.

## 13.09.2026 – Mux-Kontingent fachlich priorisiert und vollständig genutzt

- Den Mux-Bestand mit den tatsächlich im HTML verwendeten Playback-IDs
  abgeglichen: zehn aktive redaktionelle Videos sind vollständig und in Mux
  auf `Ready`.
- Die nicht eingebundenen, inhaltlich überlappenden Reserveassets `Was ist
  eigentlich Brand Building?` und `Warum mit CONCRETE arbeiten?` entfernt.
- Die beiden freien Plätze mit `Kann ich meine Brand auch mit KI aufbauen?`
  und `Warum Brandbuilding im B2B anders funktioniert` belegt. Beide
  Quelldateien wurden im freigegebenen Drive eindeutig verifiziert, zu Mux
  übertragen und mit eigenen lokalen Postern auf der KI-Leistungsseite und der
  B2B-Branchenseite eingebunden.
- Beide neuen HLS-Streams antworten mit HTTP 200. Die für die Übertragung
  temporär angelegten Mux-Zugänge wurden nach Abschluss widerrufen; im
  Environment verbleibt kein aktiver Access Token.

## 12.09.2026 – Consent-Banner an das Home-Intro gekoppelt

- Den initialen Consent-Hinweis auf der Startseite bis zum ersten vollständigen
  Durchlauf des rund 30 Sekunden langen Hero-Videos zurückgehalten.
- Nach dem Intro fadet die Karte mit einer kurzen, zur bestehenden Motion-Sprache
  passenden Bewegung ein; Reduced Motion deaktiviert diese Animation.
- Reduced Motion, Datensparmodus, blockierte Wiedergabe und Videofehler umgehen
  die Wartezeit. Ein 36-/42-Sekunden-Fallback verhindert, dass der Banner bei
  einem technischen Ausfall dauerhaft verborgen bleibt.
- Unterseiten und der manuell geöffnete Einstellungsdialog bleiben unmittelbar
  erreichbar; gespeicherte Consent-Entscheidungen werden unverändert angewendet.
- Globale Asset-Version auf `v=167` und Consent-Manager cache-sicher auf
  `consent-v4.js` erhöht.

## 12.09.2026 – Redaktionelle Videos auf Mux migriert

- Zwölf Gesprächsvideos aus dem freigegebenen Google-Drive-Ordner für Mux
  vorbereitet; wegen des Limits von zehn Assets im kostenlosen Tarif sind die
  acht eingebundenen Clips sowie zwei Zusatzclips im Mux-Account verfügbar.
- Alle acht auf der Website verwendeten Video-Themen mit ihren öffentlichen
  Playback-IDs verknüpft: Verstehen, Prozess, Verantwortung, Erstgespräch,
  Projekt-Fit, Definieren, Begleiten und Messbarkeit.
- Der Mux-Player wird erst nach einem bewussten Klick geladen. Bis dahin bleibt
  das vorhandene Poster sichtbar; dadurch entstehen beim Seitenaufruf keine
  konkurrierenden Video-Downloads.
- Mux Data, Mux-Cookies und gespeicherte Player-Präferenzen im Embed deaktiviert,
  damit die Videoauslieferung kein zusätzliches optionales Tracking startet.
- Öffnen und Schließen des Players lokal im Browser geprüft und alle acht
  HLS-Streams mit HTTP 200 verifiziert.
- Globalen CSS-/JavaScript-Cache-Buster auf `v=165` erhöht.

## 12.09.2026 – Unteren Homepage-CTA lokal robust verlinkt

- Den Button „Projekt anfragen“ im abschließenden Coral-Modul auf die
  vollständige kanonische URL `https://www.concrete-designs.de/erstgespraech`
  umgestellt. Damit funktioniert er auch in einfachen lokalen Previewservern,
  die Vercels extensionless `cleanUrls` nicht nachbilden.

## 12.09.2026 – Unternehmensschema und Faktenseite bereinigt

- Auf der Startseite einen verbundenen `Organization`-/`WebSite`-Graphen mit
  stabilen IDs, öffentlicher Hamburger Kontaktadresse, Telefon, E-Mail und
  Social-Profilen ergänzt.
- Den nicht existierenden Schema-Logo-Pfad durch das vorhandene quadratische
  150×150-Markenasset ersetzt und den Graphen der Faktenseite mit Homepage und
  Organisation verbunden.
- Unbelegte Selbstauszeichnungen zum „Grounding Page Standard“, KI-Systemen und
  Vektordatenbanken entfernt und die Seite als lesbare Unternehmensfakten-Seite
  formuliert.
- Die bisher verwaiste Faktenseite von der Über-uns-Seite intern verlinkt.
- Einen unbestätigten `legalName` und generische `alternateName`-Varianten nicht
  länger strukturiert ausgezeichnet; der exakte Registername bleibt zu klären.

## 12.09.2026 – Canonical-Slug für Illustrations-Sets korrigiert

- Den fehlerhaften Produktionspfad `icons-und-llustration-sets` auf
  `icons-und-illustration-sets` korrigiert und die Datei entsprechend umbenannt.
- Alle internen Links, Canonicals, Open-Graph-URLs, Sitemap- und Redirect-Ziele
  auf die korrekte Schreibweise umgestellt.
- Der bisherige Tippfehler-Pfad bleibt als permanente Weiterleitung auf die
  neue Canonical-URL erhalten.

## 12.09.2026 – Video-Ladestrategie nach Kevin-Audit gehärtet

- Die gewünschte mobile Hero-Animation bleibt aktiv; ihr 13–18 MiB großes
  Schlussvideo lädt nun erst mit Beginn der Frame-Sequenz statt parallel zu
  Poster, Fonts und den Intro-Bildern.
- Lazy-Videos und automatisch laufende Videoteaser respektieren zusätzlich den
  Datensparmodus und bleiben dort beim Poster.
- Videoteaser pausieren außerhalb des Viewports und laufen nur in Sichtnähe
  weiter. Der Vorladebereich wurde von 320 auf 160 px reduziert.
- Den direkt ladenden Video-Hero des Cases „the moc“ auf die kontrollierte
  Lazy-Strategie umgestellt; Reduced Motion und Datensparmodus verhindern dort
  jetzt Download und Autoplay.
- Globalen CSS-/JavaScript-Cache-Buster auf `v=164` erhöht und die
  Preflight-Erwartung entsprechend aktualisiert.
- Die bestehenden Vercel-CDN-URLs bleiben bis zur Lieferung und Prüfung von
  Kevins eindeutigem Cloudflare-Mapping unverändert.

## 12.09.2026 – Homepage-Anfragemodul vereinfacht

- Die vier nicht absendbaren Auswahl-/Textfelder aus dem Coral-Modul am Ende
  der Startseite entfernt. Dadurch entsteht nicht länger der Eindruck eines
  Formulars, obwohl keine E-Mail-Adresse abgefragt und nichts versendet wird.
- Videoteaser zum Erstgespräch und der direkte CTA zur Projektanfragen-Seite
  bleiben erhalten; der CTA heißt nun konsistent „Projekt anfragen“.

## 12.09.2026 – Redirect- und Canonical-Bereinigung

- Neun klar belegte historische Aliasse direkt auf ihre finalen Case-,
  Leistungs- oder Branchenseiten gemappt; sechs davon waren nach der
  WordPress-Abschaltung echte 404-Pfade.
- Fünf Kategoriearchive von der pauschalen Homepage-Weiterleitung auf
  `/branchen`, `/projekte`, `/ueber-uns`, `/wissen` und `/leistungen`
  umgestellt. Nicht ersetzte Test-/Sammelpfade bleiben bewusst 404.
- Zwölf fachlich unpassende Sammelziele präzisiert, unter anderem für
  Brandvision, Evaluation, Retail Design, Kampagnenentwicklung und den
  Projektprozess.
- 16.243 interne `.html`-Links, 128 abweichende `og:url`-Werte und eine
  JSON-LD-URL auf die direkten extensionless Canonicals umgestellt.
- Den SEO-Gauntlet um exakte Zielgleichheit, doppelte Redirect-Quellen,
  fehlende Zielseiten, Canonical-/Open-Graph-Gleichheit und `.html`-Links
  erweitert. Beide Preflights enden mit 129 Seiten und 0 Befunden.
- Sitemap-`lastmod` für die in diesem Release tatsächlich geänderten 129
  Seiten auf den 12.09.2026 gesetzt. Live-Abnahme und erneute Einreichung in
  der Google Search Console folgen nach dem Production-Deployment.

## 12.09.2026 – Mobile Kompetenzsektion und Netzwerkcopy

- Den letzten mobilen Kompetenzblock auf der Startseite aus dem Sticky-Lauf
  gelöst. Phase 01 und 02 stapeln weiterhin; Phase 03 endet nun mit ihrer
  natürlichen Inhaltshöhe ohne langen Coral-Nachlauf.
- Leo Glomanns Rollenangabe auf der Netzwerkseite zu „Managing Director at
  LINC“ aktualisiert.
- Globalen CSS-/JS-Cache-Buster auf `v=163` erhöht.

## 12.09.2026 – Produktionsindexierung freigeschaltet

- Nach der Umschaltung von `www.concrete-designs.de` auf den Relaunch das
  Vorlaunch-`noindex` aus allen öffentlichen HTML-Seiten und dem globalen
  Vercel-Header entfernt.
- Den Technical Preflight von einer Vorlaunch-Anforderung auf ein
  Production-Gate umgestellt: Robots-Meta-`noindex` und entsprechende
  `X-Robots-Tag`-Header führen nun zu einem Fehler.
- Preview-Deployments bleiben unabhängig davon durch Vercel-SSO geschützt.

## 12.09.2026 – Vercel Basic Auth entfernt, Formularanbindung geplant

- Den eigenen HTTP-Basic-Auth-Schutz aus `middleware.js` entfernt und die
  Production-Variable `PREVIEW_PASSWORD` im Vercel-Projekt gelöscht.
- Vercel-Team-SSO für individuelle Deployment-URLs unverändert gelassen; es
  ist von der öffentlichen Production-Alias-URL und der gelöschten Basic Auth
  getrennt.
- Die spätere serverseitige E-Mail-Anbindung des Homepage-Fit-Checks inklusive
  Vercel-Variablen, Validierung, Spam-Schutz, Datenschutz und Abnahmekriterien
  in `docs/KONTAKTFORMULAR-VERCEL-PLAN.md` geplant, aber nicht implementiert.
- Das Vorlaunch-`noindex` bleibt auf beiden vorgesehenen Ebenen aktiv.

## 11.09.2026 – Mobile Home: kompaktere Stapel und Hero-Intro

- Den mobilen Nachlauf unter Punkt 05 der Situationsliste sowie unter Punkt 03
  der Leistungsblöcke von bis zu 380 beziehungsweise 340 px auf 72 bis 112 px
  reduziert. Der jeweils letzte Leistungsblock nutzt wieder seine natürliche Höhe.
- Vollständigen Hero-Ablauf auch bis 700 px aktiviert: Intro-Schriften und Bildframes
  werden vorgeladen, die Frame-Sequenz läuft und geht anschließend in das stumme
  Loop-Video über. Reduced Motion und Datensparmodus behalten das statische Poster.
- Globalen CSS-/JS-Cache-Buster auf `v=162` erhöht. JavaScript-Syntax und Diff geprüft;
  mobile Abstände bei 390 und 465 px sowie laufendes Hero-Video bei 390 px verifiziert.

## 11.09.2026 – Redaktionelle mobile Netzwerk-Reihenfolge

- Joana Haars und Thomas Meuter in der regulären Listenreihenfolge getauscht.
- Bis 540 px werden zuerst Einzelpersonen in gemischter Frauen-/Männerfolge gezeigt,
  danach Partner mit Unternehmen, anschließend Studio Golden und zuletzt die
  Performance-Marketing-Agenturen.
- Desktop-Masonry bleibt abgesehen vom angeforderten Tausch unverändert; die mobile
  Reihenfolge wird breakpointabhängig wiederhergestellt und ist kein Ranking.
- Im lokalen Browser bei 390 × 844 px und 1440 × 900 px geprüft: 21 Karten in
  korrekter Reihenfolge, ein beziehungsweise drei Spalten, keine Konsolenfehler.

## 11.09.2026 – Abschluss der Abend-Iteration

- Partnerergänzungen, mobile Bildausschnitte, Gründer-Headlines, neue Scroll-Stapel
  und volle mobile Quote-Bildbreite zusammengeführt; README aktualisiert.
- Abschlussprüfung: Diff-Whitespace, JavaScript-Syntax, SEO-Gauntlet und Technical
  Preflight (129 Seiten, jeweils 0 Befunde). Kein vollständiger visueller Browser-Test.
- Formularanbindung durch Kevin und zuvor dokumentierte Motion-Befunde bleiben offen.

## 11.09.2026 – Quote-Bilder mobil über volle Rasterbreite

- Auf allen 40 Projektseiten die 320-px-Begrenzung der Quote-Bilder bis 820 px
  aufgehoben. Bilder füllen die Inhaltsspalte bei unverändertem Seitenverhältnis.
- Desktop-Darstellung unverändert.

## 11.09.2026 – Mobiler Prozessbereich auf Leistungen

- Feste Inline-Spaltenvorgabe durch responsive Regel ersetzt: Erklärung und
  Prozessschritte stehen mobil untereinander; unsichtbare Platzhalter-Headline entfällt.
- Sechs Schritte bis 700 px als nativer Scroll-Stapel mit gleichen Höhen,
  wiederverwendeter Größenberechnung und Reduced-Motion-Fallback.

## 11.09.2026 – Mobile Wertekarten als Scroll-Stapel

- Die vier Karten unter „Wofür wir stehen“ schieben sich bis 700 px beim
  Scrollen übereinander. Gleiche Kartenhöhen verhindern hervorstehende Vorgänger.
- Auf kurzen Displays wandert der Haltepunkt nach oben, sodass Text lesbar bleibt.
- Ohne zusätzlichen Leerraum; Desktop und reduzierte Bewegung bleiben ungestapelt.

## 11.09.2026 – Näherer Bildausschnitt für Stefan

- Stefans Porträt wie Fabio um 30 % im bestehenden Container vergrößert,
  mit Fokus auf Kopf und Oberkörper. Bildformate und Raster bleiben unverändert.

## 11.09.2026 – Näherer Bildausschnitt für Fabio

- Fabios Porträt innerhalb des unveränderten Containers um 30 % vergrößert,
  mit oberem Fokuspunkt. Originalbild und Raster unverändert.

## 11.09.2026 – Größere Namen in den Gründerprofilen

- Wolfram Stratmann und Christian Rosenberger auf der Über-uns-Seite einheitlich
  auf die bestehende 20–28-px-Headline-Stufe angehoben, mit passendem Zeilenabstand.
- Rollen, Fließtexte und Netzwerkpartner unverändert.

## 11.09.2026 – Mobile Porträt-Ausschnitte im Netzwerk

- Quadratische Bildboxen bleiben erhalten, Porträts werden oben statt mittig
  ausgerichtet, damit insbesondere Marleen, Concadia und Stefan nicht angeschnitten werden.
- Individuelle mobile Fokuspunkte für Thomas, Leo und Jan; Agenturmotive weiterhin
  zentriert. Desktop-Layout und Originalbilder unverändert.

## 11.09.2026 – Joana Haars im Netzwerk

- Joana Haars mit bereitgestelltem Porträt, ihren genannten Schwerpunkten,
  Instagram-Link und LinkedIn-Icon-Button ergänzt.
- Insgesamt 21 Netzwerkpartner mit Bildern; bestehendes Layout und Motion übernommen.

## 11.09.2026 – Porträt für Eric Schlottke

- Bereitgestelltes Foto in Erics bestehender Netzwerk-Karte ergänzt.
- Reguläre Bildformate und Netzwerk-Motion aktiviert; alle 20 Partner mit Bild.

## 11.09.2026 – Jan Illmer im Netzwerk

- Jan Illmer als Creative Director Copy & Concept / Creative Consultant mit
  bereitgestelltem Porträt und LinkedIn-Icon-Button ergänzt.
- Insgesamt 20 Netzwerkpartner; bestehende Bildformate und Motion übernommen.

## 11.09.2026 – Eric Schlottke im Netzwerk

- Eric Schlottke als CEO von muun.studio mit Agenturbeschreibung, Website
  und LinkedIn-Icon-Button ergänzt; insgesamt 19 Netzwerkpartner.
- Eintrag vorerst ohne Foto, da noch kein Porträt im Partnerordner vorliegt.

## 11.09.2026 – Leo Glomann im Netzwerk

- Leo Glomann als Founder & Managing Director bei LINC Interaction Architects
  mit bereitgestelltem Porträt, Website und LinkedIn-Icon-Button ergänzt.
- Insgesamt 18 Netzwerkpartner; bestehendes responsives Layout übernommen.

## 11.09.2026 – Daniel Fatemi im Netzwerk

- Daniel Fatemi als Art Director & Illustrator mit bereitgestelltem Porträt
  und LinkedIn-Icon-Button ergänzt; insgesamt 17 Netzwerkpartner.
- Bestehende Bildformate, mobile Quadratansicht und Netzwerk-Motion übernommen.

## 11.09.2026 – Seitenübergreifender Motion-Codecheck

- Gemeinsame Motion-Einbindung auf allen 129 Seiten geprüft; kein neuer
  vollständiger visueller Browserdurchlauf.
- Offene Befunde zu Startseiten-Überlagerung/Leerraum, Mobile-Parallax,
  Reduced-Motion-Ausnahmen und Netzwerk-Breakpointwechsel in README dokumentiert.
- Keine Behebung dieser Befunde im Rahmen des Checks; keine Motion-Livefreigabe.

## 11.09.2026 – Netzwerk-Motion wie in der Projektliste

- Bild-Reveal und verzögerter Textaufbau mit bestehenden Reveal-Beobachtern.
- Dezenter Bild-Parallax auf Desktop, ausgeschaltet auf Touch/Mobile und bei
  reduzierter Bewegung. Bildformate und Masonry-Reihenfolge bleiben erhalten.
- Seitenspezifische Initialisierung in `network-motion-v1.js`; keine neue Library.

## 11.09.2026 – Julia und Concadia im Netzwerk getauscht

- Julia Rosenberger übernimmt Concadias bisherige Position im Masonry-Raster;
  Concadia rückt an Julias bisherige Stelle. Inhalte und Links unverändert.

## 11.09.2026 – Quadratische Netzwerkbilder auf Mobile

- Bis 540 px erhalten alle Partnerbilder ein einheitliches 1:1-Format,
  füllen den Container vollständig und werden mittig fokussiert.
- Desktop- und Tablet-Masonry sowie deren Bildformate bleiben unverändert.

## 11.09.2026 – Linienabstand bei nummerierten Situationslisten

- Unteren Innenabstand beim ersten Eintrag wiederhergestellt. Der bisherige
  Nullwert für die obere Ziffernausrichtung hatte zugleich den unteren Abstand entfernt.
- Gemeinsame Regel für alle Situationsseiten; CSS/JS-Cache auf `v=161` erhöht.

## 11.09.2026 – Fabio Nobile und neues planinja-Motiv

- Fabio Nobile als Brand Identity & Web Designer mit bereitgestelltem Porträt,
  Website und LinkedIn-Icon ergänzt. Insgesamt 16 Partner.
- Das vom Nutzer ausgewählte planinja-Beratungsfoto ersetzt das Meeting-Motiv.
  Quelle: https://www.planinja.de/wp-content/uploads/planinja-consulting-beratung.png.
- Beide Fotos als lokale JPEGs optimiert; bisherige Bilddateien bleiben erhalten.

## 11.09.2026 – Studio Golden im Netzwerk

- Tageslicht-Mietstudio in Frankfurt-Rödelheim mit lokalem Studiofoto,
  Kurzbeschreibung und Website-CTA ergänzt. Insgesamt 15 Partner.
- Quelle: https://studiogolden.de/ (11.09.2026), Bild: `StudioGolden_Titel-768x513.jpg`.
  Nutzungsfreigabe für die Partnerdarstellung vor Veröffentlichung bestätigen.

## 11.09.2026 – Carolina Santos statt SOLIT im Netzwerk

- Bestätigtes LinkedIn-Profil als Icon-Button rechts neben dem Namen ergänzt.
- Carolina Santos mit Porträt, Website und Schwerpunkten Social Media,
  Content Creation und Influencer Marketing ergänzt. Wieder insgesamt 14 Partner.
- Quelle: https://carolinasantos.de/, abgerufen am 11.09.2026.
  Porträt lokal unter `assets/partners/carolina-santos-v1.jpg`; Bildfreigabe
  für die Partnerdarstellung vor Veröffentlichung bestätigen lassen.

## 11.09.2026 – SOLIT aus dem Netzwerk entfernt

- SOLIT Marketing aus der Partnerliste auf Über uns entfernt; verbleibend 13 Partner.
- Projektseite, Projektverweise und Bilddatei bleiben unverändert erhalten.

## 11.09.2026 – LinkedIn auf den Gründer-Profilkarten

- Mobile: LinkedIn für Wolfram und Christian als korallfarbener 44-px-Button
  unten links im Porträt. Der bisherige Button im Textbereich wird ausgeblendet.
- Desktop: LinkedIn bleibt bei der E-Mail und erhält dieselbe Button-Höhe (44 px).
  Netzwerk-Buttons bleiben unverändert. Inline-CSS, Cache `v=160` unverändert.

## 11.09.2026 – Originales CONCRETE-Favicon

- Wortmarke im Browser-Tab durch das originale korallfarbene C auf Schwarz ersetzt.
- Favicon und Apple-Touch-Icon der bisherigen Website lokal übernommen und
  in allen HTML-Seiten verlinkt, unabhängig vom alten WordPress-Uploadpfad.

## 11.09.2026 – Ausgewogener Motivmix im Netzwerk

- Hohe Porträts und flache Agenturmotive wechseln sich in der redaktionellen
  Reihenfolge ab, damit keine ausschließlich hohen oder flachen Spalten entstehen.
- Alle 14 Karten, Bildausschnitte und Links unverändert erhalten.

## 11.09.2026 – Netzwerk als Masonry-Spaltenlayout

- Karten folgen in drei, zwei beziehungsweise einer Spalte direkt untereinander.
  Unterschiedliche Bildhöhen erzeugen keine gestreckten Karten oder Leerflächen mehr.
- CSS-Spalten ohne JavaScript; zusammenhängende Karten und LinkedIn-Position bleiben
  erhalten. Inline-CSS, Cache `v=160` unverändert.

## 11.09.2026 – LinkedIn rechts neben dem Partnernamen

- Netzwerk-Buttons rechtsbündig unter den Bildern auf Höhe der Namen platziert.
  Namen, Rollen und Websites erhalten eine eigene linke Spalte ohne Überlappung.
- Bestehende Icon-Buttons und Bildformate unverändert; Inline-CSS, Cache `v=160`.

## 11.09.2026 – Agenturbilder ohne leere Containerflächen

- Agenturmotive füllen die Kartenbreite mit natürlicher Bildhöhe. Die bisher
  durch `object-fit:contain` entstandenen Hintergrundbalken entfallen.
- Personen behalten ihre 3:4-Porträts. Kontaktaktionen bleiben je Reihe auf
  gemeinsamer Achse. Inline-CSS; Cache-Buster bleibt `v=160`.

## 11.09.2026 – Hochformat und ausgerichtete LinkedIn-Icons

- Netzwerkbilder auf 3:4 umgestellt, Porträts oben beziehungsweise individuell
  mittig fokussiert. Agenturmotive bleiben vollständig im Container sichtbar.
- LinkedIn zeigt nur das Icon in einem 36-px-Button; zugängliche Namen bleiben.
  Flexible Textbereiche richten die Kontaktaktionen je Kartenreihe unten aus.
- Inline-CSS; Cache-Buster bleibt `v=160`.

## 11.09.2026 – Diemo Barz im Netzwerk ergänzt

- Porträt, Website und LinkedIn-Button ergänzt. Rolle laut seiner Website:
  Senior Art Director Motion & 3D Artist (diemobarz.com, 11.09.2026).
- Insgesamt 14 Partner; Cache-Buster bleibt `v=160`.

## 11.09.2026 – Größere Netzwerkbilder mit Text darunter

- Alle 13 Partner stehen als Bildkarten im Raster: großflächiger
  4:3-Bildcontainer, darunter Name, Kurzprofil und Kontaktlinks.
- Drei Spalten auf Desktop, zwei auf Tablet und eine auf Mobile.
  Agenturmotive bleiben vollständig sichtbar, Porträts sind oben fokussiert.
- Inline-CSS; Cache-Buster bleibt `v=160`.

- Bei der Sichtprüfung schwarze Concadia-Webfassung entdeckt und durch
  das intakte Original unter neuem Dateinamen ersetzt; Kevin mittig fokussiert.

## 11.09.2026 – LinkedIn-Buttons mit Icon

- Die fünf Netzwerkprofile erhalten kompakte LinkedIn-Buttons mit dem
  bestehenden Icon aus dem Burger-Menü. Auch die Buttons bei Wolfram und
  Christian nutzen dieses Icon. Mindesthöhe 44 px für Touch-Bedienung.
- Inline-CSS; Cache-Buster bleibt `v=160`.

## 11.09.2026 – Bildmotive statt Agenturlogos

- Digital Naturals und planinja erhalten offizielle Team-/Agenturfotos
  statt reiner Logos. Alle Agentur-Thumbnails zeigen damit Bildmotive.
- Quellen: Digital Naturals, Medienbibliothek, Datei
  `20240708_DN_Offsite_Teamfoto-2-2048x1365-2.png`; planinja-Startseite,
  Datei `planinja-agency-agentur-1.png`, abgerufen am 11.09.2026.
- Neue lokale Dateinamen, maximal 480 px Breite, Lazy Loading.

## 11.09.2026 – Sechs weitere Firmenpartner im Netzwerk

- Justaddsugar, SOLIT Marketing, AdSuits, Searchperts, planinja und moodmacher
  mit lokalem Thumbnail, Kurzprofil und Website-CTA ergänzt (13 Partner).
- Beschreibungen und Bilder stammen von den offiziellen Partnerseiten,
  gesichtet am 11.09.2026. Quellen sind die jeweiligen CTA-URLs.
- Firmen-Thumbnails bleiben vollständig sichtbar. planinja verlinkt auf
  die Agentur statt auf den Podcast; Trackingparameter entfernt.
- Inline-CSS; globaler Cache-Buster bleibt bei `v=160`.

## 11.09.2026 – Digital Naturals als Netzwerkpartner ergänzt

- Firmenpartner mit offiziellem lokalem Logo-Thumbnail, Name, Kurzbeschreibung
  und Website-CTA aufgenommen. Beschreibung anhand der Partner-Startseite:
  `https://www.digital-naturals.de/` (11.09.2026).
- Schwerpunkt: Social Media, Content-Produktion und Kampagnen.
- Inline-CSS; globaler Cache-Buster bleibt `v=160`.

## 11.09.2026 – Concadia-Bild ergänzt

- Gemeinsames Foto von Fabian Lampert und Christopher Bähr im Netzwerk
  eingebunden, als lokale JPEG-Webfassung mit 542 × 720 px und Lazy Loading.

## 11.09.2026 – LinkedIn-Profile auf Über uns ergänzt

- Marleen, Julia, Kevin, Stefan und Thomas erhalten ihre bestätigten
  LinkedIn-Links im Netzwerk; bestehende Websites bleiben zusätzlich sichtbar.
- Wolfram und Christian erhalten LinkedIn-Buttons neben ihren E-Mail-Buttons,
  auf Mobile untereinander. Externe Links öffnen beschriftet in einem neuen Tab.
- Inline-CSS; globaler Cache-Buster bleibt `v=160`.

## 11.09.2026 – Julias Website ergänzt

- Netzwerkprofil Julia Rosenberger mit `https://lieblingsbilder.net/`
  verlinkt. Cache-Buster bleibt `v=160`.

## 11.09.2026 – Concadia im Netzwerk ergänzt

- Firmenpartner Concadia mit „Marketing und Sales als ein System“ sowie
  Fabian Lampert & Christopher Bähr aufgenommen.
- Bild und Kontaktdaten stehen noch aus; vorerst reiner Texteintrag.
- Der Check zur falschen CA’N-SORT-Zitatzuordnung nimmt die Netzwerksektion
  aus: Fabian Lampert ist dort ein bestätigter Partner, kein Zitatgeber.

## 11.09.2026 – Thomas Meuter im Netzwerk ergänzt

- Thomas Meuter mit Porträt und „Videoeditor & Motion Designer“ aufgenommen.
- Lokale JPEG-Webfassung mit 480 × 720 px und Lazy Loading; Kontaktdaten
  stehen noch aus. Cache-Buster bleibt `v=160`.

## 11.09.2026 – Stefan Trocha und Partnerkontakte ergänzt

- Stefan Trocha mit Web-Porträt, „Photographer & Creative“ und Link zu
  `https://stefantrocha.com/` aufgenommen.
- Netzwerkprofile erhalten vorhandene, bestätigte Kontaktdaten als Links
  unter der Rolle. Für die bisherigen Partner liegen noch keine vor.
- Inline-CSS; Cache-Buster bleibt `v=160`.

## 11.09.2026 – Kevin Eulenberg im Netzwerk ergänzt

- Kevin Eulenberg mit lokalem WebP-Porträt und „Principal & Agentic Engineer“
  aufgenommen. Cache-Buster bleibt `v=160`.

## 11.09.2026 – Julia Rosenberger im Netzwerk ergänzt

- Julia Rosenberger mit Porträt und Fachgebiet „Fotografin“ aufgenommen.
- Das Original wurde für die kompakte Darstellung auf 720 px Höhe
  verkleinert und als lokale JPEG-Webfassung mit Lazy Loading eingebunden.

## 11.09.2026 – Marleens Fachgebiete ergänzt

- Netzwerkprofil Marleen Zepp: „Markenentwicklung, Text, Konzepte.“
  unter dem Namen ergänzt. Inline-CSS; Cache-Buster bleibt `v=160`.

## 11.09.2026 – Netzwerk auf der Über-uns-Seite

- Neue kompakte Sektion zwischen Christian und Projekt-Fit mit kurzem
  Einstieg und erweiterbarer Partnerliste. Erster Eintrag: Marleen Zepp.
- Desktop drei, Tablet zwei, Mobile eine Listenspalte; Firmenlogos können
  alternativ zu Porträts eingebunden werden. Weitere Partnerdaten folgen.
- Lokales Porträt mit Lazy Loading; Inline-CSS, Cache-Buster bleibt `v=160`.

## 11.09.2026 – Trennlinie oberhalb der ergobag-Awards entfernt

- Die durchgehende untere Rahmenlinie der Leistungsübersicht entfällt auf
  der ergobag-Seite, damit sie nicht seitlich neben dem Awardband herausragt.
- Änderung nur im Inline-CSS; globaler Cache-Buster bleibt `v=160`.

## 11.09.2026 – Footer-Partner auf schmalen Smartphones zweispaltig

- Der Wechsel auf eine Spalte unter 460 px entfällt. Design made in Germany
  und Sortlist bleiben auch auf schmalen Smartphones nebeneinander.
- Kleinere Logo-/Schriftgrößen und Abstände halten die Partner innerhalb
  ihrer Spalten. Globaler Cache-Buster auf `v=160` erhöht.

## 11.09.2026 – Beschriftungen bei „Weitere Projekte“ getrennt

- Auf allen 40 Projektseiten stehen Firmenname und Kategorie unter dem Bild
  links- beziehungsweise rechtsbündig. Der sichtbare Mittelpunkt entfällt;
  die korallfarbene Kategorie bleibt erhalten.
- Lange Angaben können innerhalb der Kartenbreite umbrechen. Die Anpassung
  betrifft auch die Wiederholungen im laufenden Projektband.
- Nur HTML und Inline-CSS geändert; globaler Cache-Buster weiterhin `v=159`.
- README dokumentiert die Beschriftungsregeln und die begrenzte ergobag-
  Awardfläche. SEO-Gauntlet und technischer Preflight: je 129 Seiten,
  keine Befunde.

## 11.09.2026 – ergobag-Awardband auf das Seitenraster begrenzt

- Der dunkle Hintergrund der Award-Banderole endet auf großen Screens jetzt
  an den Außenkanten des zentralen 1440-px-Seitenrasters statt am Viewport.
- Inhalt, Innenabstände, Logoanordnung und mobile Darstellung bleiben
  unverändert. Die Anpassung liegt ausschließlich im Inline-CSS der
  ergobag-Projektseite; der globale Cache-Buster bleibt deshalb bei `v=159`.

## 11.09.2026 – Nicht mehr verwendete GTM-Tags pausiert

- Im Live-Container `GTM-N8223FX` wurden ausschließlich `fb_main_tag`,
  `fb_contact_tag` und `hs_main_tag` pausiert und als Version 39 veröffentlicht.
  Der API-Vergleich bestätigt: Die übrigen 25 Tagstatus blieben unverändert.
- Facebook/Meta und HubSpot erscheinen nicht länger als verwendete oder noch
  zu bereinigende Dienste in Datenschutzerklärung, README und Consent-Audit.
- Der technische Preflight behandelt erneute Facebook-/HubSpot-Angaben in der
  Datenschutzerklärung künftig als veralteten Implementierungsbefund.
- Das Consent-System selbst blieb unverändert: Es gibt weiterhin nur Statistik
  sowie Marketing & externe Inhalte für die tatsächlich eingesetzten Dienste.
  Deshalb ist kein globaler Cache-Buster erforderlich.

## 11.09.2026 – Projektübersicht von WordPress-Videos entkoppelt

- Das Nextbed-Vorschauvideo auf `projekte.html` lädt jetzt von der bereits
  produktiv erreichbaren CDN-Datei `nextbed-preview.mp4` statt von der alten,
  mit 404 antwortenden WordPress-Adresse.
- Das 74-sekündige Agentur-Reel wurde aus dem vorhandenen 1080p-Master als
  1280×720-H.264-Webfassung mit Faststart neu ausgegeben. Die lokale Datei
  `agentur-reel-720-v2.mp4` reduziert den Transfer von 23,6 auf 9,0 MB und
  bleibt wie zuvor per Viewport-Nähe verzögert geladen.
- Damit enthält `projekte.html` keine Videoabhängigkeit mehr vom bisherigen
  `/wp-content/uploads/`-Pfad. Poster, Seitenaufbau und Gestaltung bleiben
  unverändert; kein globaler Cache-Buster nötig.

## 11.09.2026 – Schaufenstermotiv im ergobag-Case hochwertiger ausgeliefert

- Das großformatige Lead-Bild der ergobag-Galerie nutzt jetzt die deutlich
  weniger komprimierte 1600×1056-WebP-Fassung des identischen
  Schaufenstermotivs statt der sichtbar weichen 132-KB-JPEG-Datei.
- Der neue Dateiname `schaufenster-hq.webp` verhindert, dass Browser die alte
  Medienfassung aus dem Cache verwenden. Ausschnitt, Bildreihenfolge,
  Alternativtext und Galerie-Layout bleiben unverändert.
- Das unterhalb des sichtbaren Bereichs liegende Bild lädt nun zusätzlich mit
  `loading="lazy"` und `decoding="async"`. Kein globaler Cache-Buster nötig,
  weil `site.css` und `site.js` unverändert bleiben.

## 10.09.2026 (31) – Finaler Desktop-/Mobile-Preflight dokumentiert

- Alle 129 Sitemap-Seiten wurden auf Desktop, Mobile und 320 px geprüft. Die
  387 Seiten-/Viewport-Kombinationen blieben ohne defekte interne Links oder
  lokale Ressourcen, Konsolenfehler, fehlende Alt-Attribute, H1-Fehler und
  horizontal bedienbaren Überlauf.
- Navigation, Mega-Menü, mobiles Untermenü, Projektfilter, Case- und
  Footer-Akkordeons sowie Consent-Ablehnung, -Zustimmung und -Einstellungen
  wurden als gerenderte Nutzerwege geprüft. `seo-gauntlet.py` und
  `technical-preflight.py` enden weiterhin mit Exit 0.
- README hält den Launchstatus GELB und vier vor dem Domainwechsel zu
  schließende Gates fest: zwei alte WordPress-Videoquellen, 128 abweichende
  `og:url`-Angaben, Consent-/GTM-Freigabe sowie Auth-/Indexierungsumschaltung.
- Weitere nicht blockierende Qualitätspunkte und der öffentliche Smoke-Test
  direkt nach dem Deployment sind ebenfalls im README verankert.
- Keine produktive Freischaltung, keine Änderung an `noindex`,
  `middleware.js`, Seitencode, `site.css` oder `site.js`; deshalb bleibt der
  Cache-Buster bei `v=159`.

## 10.09.2026 (30) – Consent-Aktionen in zwei Hälften gegliedert

- In der kompakten Consent-Karte steht nur „Akzeptieren“ als Button in der
  linken Hälfte. „Ablehnen“ und „Einstellungen“ erscheinen als gleichartige
  Textaktionen übereinander in der rechten Hälfte.
- Ablehnung und Detailauswahl bleiben sichtbar, per Tastatur fokussierbar und
  jeweils mit einem Klick erreichbar. Die Consent-Logik bleibt unverändert.
- `site.css` erhält deshalb den globalen Cache-Buster `v=159`.

## 10.09.2026 (29) – Consent-Hinweis rechts unten positioniert

- Die kompakte Consent-Karte sitzt jetzt statt links in der rechten unteren
  Bildschirmecke: mit 18 px Abstand auf Desktop und 12 px auf Mobile.
- Größe, Wording, Aktionen, Einstellungsdialog und Consent-Logik bleiben
  unverändert.
- `site.css` erhält deshalb den globalen Cache-Buster `v=158`.

## 10.09.2026 (28) – ergobag-Awards als Banderole vor der Herausforderung

- Der bisherige große Award-Abschnitt nach der Bildwelt entfällt. Die vier
  Auszeichnungen stehen jetzt als kompakte, dunkle Banderole direkt zwischen
  Projektüberblick und „Die Herausforderung“.
- „Vier Awards für ergobag“ ordnet die Logos weiterhin eindeutig diesem
  Projekt zu; die Links und barrierearmen Beschriftungen bleiben erhalten.
- Desktop zeigt alle vier Logos in einer Reihe, Mobile stapelt die Banderole
  platzsparend und wechselt auf sehr schmalen Displays in ein 2x2-Raster.
- Kein Cache-Buster nötig, weil nur seitenspezifisches Inline-CSS und HTML der
  ergobag-Seite geändert wurden.

## 10.09.2026 (27) – Footer-Listen auf Wissen-Höhe verdichtet

- Die Leistungs- und Branchenspalte zeigen initial nur so viele Einträge, dass
  ihre optische Höhe die Wissen-Spalte nicht überschreitet.
- „Weitere Leistungen“ beziehungsweise „Weitere Branchen“ öffnen die übrigen
  Links direkt im Footer und wechseln danach zur jeweiligen
  „Weniger“-Variante. Die Hub-Links bleiben dauerhaft sichtbar.
- Die Lösung verzichtet bewusst auf einen verschachtelten Scrollbereich. Alle
  Links bleiben im HTML, per Tastatur bedienbar und für Suchmaschinen
  auffindbar.
- `site.css` erhält deshalb den globalen Cache-Buster `v=157`.

## 10.09.2026 (26) – ergobag als Ursprung der Auszeichnungen belegt

- Die ergobag-Projektseite enthält jetzt zwischen Bildwelt und Kundenstimme
  einen eigenen Proof-Abschnitt mit allen vier Award-Logos.
- Überschrift und Begleittext stellen ausdrücklich klar, dass sich German
  Brand Award, Deutscher Gründerpreis, Marken Award und German Design Award
  auf die gemeinsame Markenentwicklung und Markenführung für ergobag beziehen.
- Die Logos führen weiterhin barrierearm zu den offiziellen Award-Seiten. Der
  Abschnitt ist für Desktop und Mobile responsiv angelegt.
- Kein Cache-Buster nötig, weil nur das seitenspezifische Inline-CSS der
  ergobag-Seite ergänzt wurde und `site.css` sowie `site.js` unverändert bleiben.

## 10.09.2026 (25) – Betonfragment an der Hilfe-Sektion vergrößert

- Das dekorative Coral-Betonfragment am Übergang zu „Wo wir helfen können“
  ist responsiv um 70 Prozent vergrößert.
- Die obere linke Ausgangskante bleibt erhalten; die zusätzliche Fläche wächst
  gezielt nach rechts unten. Inhalte, Raster und alle übrigen Betonfragmente
  bleiben unverändert.
- Kein Cache-Buster nötig, weil `site.css` und `site.js` unverändert bleiben.

## 10.09.2026 (24) – Consent-Banner kompakt und sachlich gestaltet

- Der initiale Consent-Hinweis erscheint jetzt als kleine Karte am unteren
  linken Rand statt als seitenbreites Element über dem Hero. Schwarze Kontur,
  große Display-Headline und hervorgehobener Akzeptieren-Button entfallen.
- Das Wording ist auf einen kurzen, faktischen Hinweis reduziert. Ablehnen und
  Akzeptieren bleiben direkt erreichbar und visuell gleichwertig;
  Detailauswahl und Datenschutzerklärung bleiben zugänglich.
- Die ausführlichen Cookie-Einstellungen bleiben bewusst ein modaler Dialog,
  da sie erst nach einer aktiven Auswahl geöffnet werden.
- Das geänderte Consent-Script wird cache-sicher als `consent-v3.js`
  ausgeliefert, ohne bestehende Einwilligungen erneut abzufragen. Cache-Buster
  für `site.css` und `site.js` auf `v=156` erhöht.

## 10.09.2026 (23) – Award-Logos mit offiziellen Seiten verlinkt

- Die vier Logos im Bereich „Ausgezeichnet“ verlinken jetzt jeweils auf die
  offizielle Website des German Brand Award, Deutschen Gründerpreises,
  Marken-Award beziehungsweise German Design Award.
- Alle Logo-Links sind per Tastatur erreichbar, haben eindeutige zugängliche
  Namen und öffnen externe Ziele abgesichert in einem neuen Tab.
- Der technische Preflight prüft die vier Zieladressen künftig auf allen 129
  Seiten. Kein Cache-Buster nötig, weil `site.css` und `site.js` unverändert
  bleiben.

## 10.09.2026 (22) – Bildfokus des Standorts Frankfurt angepasst

- Der individuelle Fokus des Frankfurter Standortfotos liegt jetzt weiter
  unten. Dadurch zeigt der 4:3-Ausschnitt mehr vom Gebäude und weniger Himmel,
  ohne das Originalbild oder das globale Standortlayout zu verändern.
- Kein Cache-Buster nötig, weil `site.css` und `site.js` unverändert bleiben.

## 10.09.2026 (21) – Firmierung auf der Kontaktseite korrigiert

- Die Firmierung an den Standorten Hamburg und Frankfurt lautet jetzt
  konsistent „CONCRETE – Brandbuilding GmbH“ statt „CONCRETE. Brandbuilding
  GmbH“.
- Kein Cache-Buster nötig, weil `site.css` und `site.js` unverändert bleiben.

## 10.09.2026 (20) – Supporter, Partner und Sortlist-Badge im Footer

- Der Vertrauensbereich im Footer trennt jetzt sauber zwischen
  „Ausgezeichnet“ und „Supporter & Partner“. Design made in Germany nutzt das
  offizielle, lokal gespeicherte Signet und verlinkt direkt auf den
  CONCRETE-Eintrag im Agenturverzeichnis.
- Das offizielle Sortlist Trusted Partner Badge ergänzt den Partnerbereich.
  Ohne Einwilligung bleibt ein normaler Link zum Agenturprofil sichtbar; das
  externe Badge-Script lädt ausschließlich nach Zustimmung zu „Marketing &
  externe Inhalte“.
- Die Consent-Version steigt auf 2, damit frühere Marketingzustimmungen nicht
  stillschweigend auf das neue Sortlist-Script ausgeweitet werden. README,
  Datenschutzdokumentation und Datenschutzerklärung bilden den neuen Stand ab.
- Der technische Preflight prüft Partnerlinks, lokales Designmade-Asset,
  Sortlist-Sperre und Consent-Version auf allen 129 Seiten.
- Cache-Buster für `site.css` und `site.js` auf `v=155` erhöht.

## 10.09.2026 (19) – Consent-System und Datenschutzerklärung

- Ein eigener, barrierearm bedienbarer Consent-Dialog trennt notwendige,
  statistische und Marketing-Dienste. Ablehnen und Akzeptieren sind auf der
  ersten Ebene gleichwertig erreichbar; die Auswahl kann im Footer geändert
  werden.
- Google Consent Mode startet mit allen optionalen Signalen auf `denied`.
  `GTM-N8223FX` wird im Basic Consent Mode erst nach Zustimmung geladen;
  Microsoft Clarity erhält zusätzlich Consent API V2-Signale.
- Die Datenschutzerklärung entspricht jetzt dem Relaunch: Vercel statt 1&1,
  lokale Fonts und eigene Videos statt Google Fonts und YouTube, kein
  Kontaktformular, keine Maps-, reCAPTCHA- oder Facebook-Plugins. Search
  Console und Sortlist werden entsprechend ihrer tatsächlichen Rolle erklärt.
- Die 13 Schriften des Desktop-Intros werden mit 26 Latin-/Latin-Extended-
  WOFF2-Dateien selbst ausgeliefert. Die bisherigen Verbindungen zu
  `fonts.googleapis.com` und `fonts.gstatic.com` entfallen ohne visuelle
  Änderung.
- Die vorhandenen Facebook- und HubSpot-Tags erhalten vom Relaunch keine
  Freigabe. Ihr zusätzlicher Container-Cleanup bleibt als externer
  Vorlaunch-Schritt dokumentiert.
- Browser-Abnahme gegen den Live-GTM-Container bestätigt die Trennung:
  Ablehnung lädt keine externen Tags, Statistik nur GA4/Clarity, Marketing nur
  die vorgesehenen Kampagnendienste; Facebook und HubSpot bleiben in jedem
  Zustand aus.
- Der technische Preflight prüft Consent-Script, Ladereihenfolge,
  Footer-Einstellungen und direkte Tracker-Bypässe auf allen 129 Seiten.
- Cache-Buster für `site.css` und `site.js` auf `v=154` erhöht.

## 10.09.2026 (18) – CA’N-SORT-Quote korrekt zugeschrieben

- Die Kundenstimme von CA’N SORT wird auf Startseite und Erstgespräch-Seite
  jetzt konsistent Jochen Lampert zugeschrieben. Foto, Alternativtext und die
  ausführliche Case-Seite nannten ihn bereits korrekt; die beiden
  Figcaptions enthielten irrtümlich Fabian Lampert.
- Der technische Preflight meldet den falschen Namen künftig als Befund.
  Kein Cache-Buster nötig, weil `site.css` und `site.js` unverändert bleiben.

## 10.09.2026 (17) – Awards im Footer ergänzt

- German Brand Award, Deutscher Gründerpreis, Marken Award und German Design
  Award bilden einen eigenen Vertrauensblock neben den vier
  Navigationsspalten. Unterhalb von 1100 px steht der Block oberhalb der
  Navigation, mobil in einem kompakten 2×2-Raster.
- Das angelieferte transparente Award-Asset wird als ein cache-sicher neu
  benanntes Bild geladen und browserseitig verlustfrei in vier Logos
  aufgeteilt. Ein externes Scraping war deshalb nicht nötig.
- `_footer.partial.html` ist jetzt über `tools/sync-footer.py` reproduzierbar
  auf alle 129 Sitemap-Seiten synchronisierbar; der technische Preflight
  prüft künftig Vollständigkeit und Einheitlichkeit der Award-Auszeichnung.
- Cache-Buster für `site.css` und `site.js` auf `v=153` erhöht.

## 10.09.2026 (16) – Mobiler Menü-CTA vereinheitlicht

- Auf `erstgespraech.html` war „Projekt anfragen" im mobilen Menü als
  normaler Textlink ohne CTA-Klasse und Portraits hinterlegt. Die Seite nutzt
  jetzt dieselbe Coral-Button-Komponente wie alle übrigen Sitemap-Seiten;
  das Ziel bleibt dort bewusst der direkte Calendly-Link.
- Die Social-Links unter dem CTA sind auch auf der Erstgespräch-Seite ergänzt,
  sodass das mobile Menü auf allen Seiten gleich aufgebaut ist.
- `tools/technical-preflight.py` meldet künftig fehlende oder unvollständige
  mobile Menü-CTAs. Kein Cache-Buster nötig, weil `site.css` und `site.js`
  unverändert bleiben.

## 10.09.2026 (15) – Über-uns-Seite mobil neu geordnet

- „Wofür wir stehen" zeigt die vier Werte auf schmalen Viewports als
  vollbreite Bild-Text-Blöcke untereinander statt als vier enge Spalten.
- Die Module von Wolfram und Christian folgen mobil der Reihenfolge Portrait,
  Coral-Textfläche und E-Mail-Button. Bild und Textfläche nutzen dieselbe
  Rasterbreite; die Mail-Links sind mindestens 44 px hohe Touchziele.
- „Unsere Methode: vier Phasen" läuft mobil als klar getrennte vertikale
  Folge. Die Desktop-Raster mit vier Spalten bleiben unverändert.
- Die Anpassung liegt ausschließlich im seitenspezifischen CSS von
  `ueber-uns.html`; deshalb ist kein globaler Cache-Buster erforderlich.

## 10.09.2026 (14) – Technischer Abschlussbericht

- `docs/TECHNISCHE-OPTIMIERUNG-2026-09-10.md` dokumentiert Scope,
  Vorher-/Nachher-Lighthouse-Werte, umgesetzte Maßnahmen, Gauntlet-
  Gegenhypothesen und offene Entscheidungen.
- README um den technischen Prüfbefehl, den Bericht und den verbindlichen
  lokalen Port 4174 ergänzt.

## 10.09.2026 (13) – Case-Karussell per Tastatur bedienbar

- Das „Weitere Projekte“-Band ist als benannte Region fokussierbar, pausiert
  bei Fokus und lässt sich mit Links-/Rechts-Pfeil kartenweise bewegen.
  Pointer-, Wheel- und Autoplay-Verhalten bleiben unverändert.
- Cache-Buster für `site.js` und `site.css` auf `v=152` erhöht.

## 10.09.2026 (12) – Vercel-Deployment bereinigt

- Eine `.vercelignore` schließt vier Entwurfsseiten, zwei HTML-Partials,
  Eingangs- und Dokumentationsordner sowie ausschließlich vom Prototyp
  verwendete Ressourcen aus dem Deployment aus.
- Die Arbeitsdateien bleiben vollständig im Git erhalten, sind aber nicht
  mehr als unbeabsichtigte öffentliche URLs erreichbar.

## 10.09.2026 (11) – Dauerhafter technischer Preflight

- `tools/technical-preflight.py` prüft alle 129 Sitemap-Seiten auf fehlende
  interne Ziele und lokale Ressourcen, defekte Fragmentanker, doppelte IDs,
  Bilddimensionen, unerlaubte Medien-Querystrings, einheitliche Cache-Version
  und das verpflichtende Vorlaunch-`noindex`.
- Der Check ergänzt den bestehenden SEO-Gauntlet und verändert keine Seite.

## 10.09.2026 (10) – Technische Optimierung: größte Bilddateien

- Die 3,1-MB-Betontextur wurde bei identischem Seitenverhältnis und
  unverändertem Motiv auf die tatsächlich benötigte Retina-Auflösung
  reduziert (`beton-red-alpha-quer-hd-opt.webp`, 1,2 MB). Sie erscheint nie
  breiter als rund 900 px.
- Sechs der auf der Homepage und im Mega-Menü am häufigsten oder größten
  geladenen JPEGs liegen zusätzlich als cache-sicher benannte WebP-Dateien
  vor. Alle betroffenen Verweise nutzen die neuen Dateien; Maße und
  Bildausschnitt bleiben identisch.
- Allein die gemessene mobile Homepage spart dadurch gegenüber dem
  vorherigen Stand rund 3,0 MB Bildtransfer. Die sieben danach unreferenzierten
  Originaldateien wurden entfernt; über die Git-Historie bleiben sie
  wiederherstellbar. Der Asset-Ordner schrumpft netto um rund 3 MB.
- Cache-Buster für `site.js` und `site.css` auf `v=151` erhöht.

## 10.09.2026 (9) – Technische Optimierung: Accessibility und Favicon

- Die animierte „Aus der Praxis“-Zeile besitzt jetzt einen regulären,
  visuell verborgenen Text statt eines für Absätze unzulässigen
  `aria-label`. Ausgeblendete Marquee-Duplikate waren bereits im vorherigen
  Schritt aus der Tab-Reihenfolge genommen worden.
- Die beiden Desktop-Navigationspfeile erfüllen mit 24 px Breite die
  Mindestgröße für Touch-Ziele; Typografie und übrige Abstände bleiben
  unverändert.
- Alle Seiten verweisen auf das vorhandene offizielle CONCRETE-Wortzeichen
  als SVG-Favicon. Damit entfällt der bisherige `/favicon.ico`-404 im
  Browserprotokoll.
- Der bewusst abgenommene Coral-/Paper-Kontrast bleibt unverändert und wird
  im Abschlussbericht als offene Einschränkung ausgewiesen.
- Cache-Buster für `site.js` und `site.css` auf `v=150` erhöht.

## 10.09.2026 (8) – Technische Optimierung: JavaScript-Leerlauf

- Parallax-Berechnungen laufen nur noch für Elemente im erweiterten
  Viewport. Rezensionen und Projekt-Marquees pausieren außerhalb des
  Viewports sowie in inaktiven Browser-Tabs; Case-Galerien starten ebenfalls
  erst in Sichtweite.
- Permanente Polling-Timer für Video-Ton und Navigationskontrast wurden durch
  Ereignisse ersetzt. Resize-Messungen der Karussells und des Projektrasters
  sind per `requestAnimationFrame` gebündelt.
- Ausgeblendete Duplikate im Projekt-Marquee werden aus der Tab-Reihenfolge
  genommen. Die Projektfilter melden ihren gedrückten Zustand und die
  Ergebniszahl jetzt semantisch an Assistenztechnik.
- Cache-Buster für `site.js` und `site.css` auf `v=149` erhöht.

## 10.09.2026 (7) – Technische Optimierung: Fonts

- Die im ersten Bildschirm siteweit verwendeten Schnitte `arame-bold`,
  `rocgrotesk-regular` und `rocgrotesk-bold` werden als WOFF2 vorgeladen.
  `font-display: swap` war bereits korrekt gesetzt.
- Die 13 ausschließlich für das Desktop-Intro der Homepage benötigten
  Google-Fonts blockieren auf Viewports bis 700 px nicht länger den
  Renderpfad. Desktop lädt sie unverändert für die abgenommene Animation.
- Kein weiteres Subsetting: Die vier lokalen Schnitte liegen bereits bei nur
  16 bis 24 KB und der Zusatznutzen wäre gegenüber Zeichen- und Lizenzrisiko
  nicht belastbar. Kein Cache-Buster nötig, CSS und JS sind unverändert.

## 10.09.2026 (6) – Technische Optimierung: Galerie-Videos

- 29 Autoplay-Videos unterhalb des ersten Bildschirms tragen ihre Quelle
  jetzt als `data-src` und laden erst 320 px vor dem Viewport. Außerhalb des
  Viewports pausieren bereits geladene Clips; bei `prefers-reduced-motion`
  bleiben die Poster stehen. Das Hero-Video der the-moc-Case-Seite bleibt
  bewusst unverändert.
- Die zwei Videos ohne Poster haben neue, cache-sichere Standbilder:
  `assets/projects/agentur-reel-poster-opt.jpg` und
  `assets/cases/nextbed/nextbed-pt2-poster-opt.jpg`.
- Cache-Buster für `site.js` und `site.css` auf `v=148` erhöht.

## 10.09.2026 (5) – Technische Optimierung: mobiler Hero

- Auf Viewports bis 700 px und bei aktiviertem Datensparmodus zeigt der
  Homepage-Hero sofort das vorhandene 40-KB-Poster. Das 13,6-MB-Hero-Video
  und die 13 nur für das Desktop-Intro benötigten Zwischenbilder werden dort
  nicht mehr angefordert.
- Desktop behält die abgenommene Intro- und Video-Choreografie. Das finale
  Video lädt erst nach der mobilen/desktop Entscheidung parallel zum Intro
  statt bereits mit dem HTML-Parsing; das Poster wird über Preconnect/Preload
  priorisiert.
- Cache-Buster für `site.js` und `site.css` auf `v=147` erhöht.

## 10.09.2026 (4) – Technische Optimierung: Bilddimensionen

- Allen 5.859 bislang unbemaßten lokalen Bildern wurden ihre intrinsischen
  `width`- und `height`-Werte hinzugefügt. Das reserviert den Platz vor dem
  Download, ohne die bestehenden CSS-Größen oder Bildausschnitte zu ändern.
- 4.859 bereits lazy-geladene Bilder tragen zusätzlich
  `decoding="async"`. Die acht externen Video-Poster wurden anhand der
  tatsächlichen CDN-Maße auf 1280 × 720 ergänzt.
- Der statische Preflight meldet damit auf 129 Seiten kein einziges Bild
  mehr ohne feste Dimensionen. Kein Cache-Buster nötig, da weder `site.css`
  noch `site.js` geändert wurden.

## 10.09.2026 (3) – Technische Optimierung: Video-Teaser

- Stumme Vorschauvideos mit `data-vteaser` werden erst 320 px vor dem
  Viewport erzeugt. Zuvor lud jede Seite alle Teaser-MP4s unmittelbar beim
  Start, auf der Homepage vier Videos mit zusammen rund 13,6 MB.
- Das vorhandene Poster bleibt beim Wechsel zum Vorschauvideo erhalten;
  `preload="metadata"` begrenzt die Vorladung. Bei `prefers-reduced-motion`
  bleibt weiterhin ausschließlich das Standbild sichtbar.
- Cache-Buster für `site.js` und `site.css` auf `v=146` erhöht.

## 10.09.2026 (2) – SEO- und GEO-Grundlagen

- **Branchenseiten tragen wieder die alten Suchbegriffe.** Title und
  Footer-Ankertext lauten „Strategie und Branding für …" beziehungsweise
  „Brand Building für anspruchsvolle B2B-Marken auf Mallorca". Die URLs
  bleiben unverändert, acht von zehn entsprechen dem alten Slug.
- **Definitionssatz je Branche** (`.geo-def`) unter dem Lead, damit
  Antwortmaschinen einen zitierbaren Satz zur Entität finden.
- **meta description auf allen 129 Seiten**, eindeutig, 60 bis 170 Zeichen.
  Die Branchenseiten übernehmen die Texte aus der WordPress-Fassung, die
  übrigen werden aus Lead, Kurzantwort oder erstem Absatz abgeleitet;
  `og:description` zieht mit.
- **rel=canonical** auf allen Seiten, passend zu `cleanUrls` ohne `.html`.
- **sitemap.xml** mit 129 URLs und **robots.txt** mit Sitemap-Verweis.
- **158 Weiterleitungen** von den alten WordPress-Adressen in `vercel.json`,
  abgeleitet aus der alten `sitemap_index.xml`. Case-Seiten, Phasen,
  Übersichten und die alten FAQ-Seiten sind thematisch zugeordnet.
- **Projektkarussell**: Mobil steht „Zu allen Projekten" linksbündig direkt
  unter der Headline statt rechts daneben, das Karussell rückt nach und die
  Section hat weniger Abstand. Die Beschriftung ist global zweifarbig, der
  Markenname auf Ink, die Branche in Coral (3042 Captions, 40 Case-Seiten).
- **me**: Mobil-Hero auf `hero-sofa.jpg` gewechselt und mit
  `--hero-pos:43% 50%` auf Björn zentriert. Jens ist damit aus dem Hero raus,
  auf zwei Shootingbildern in der Galerie aber weiterhin zu sehen.
- **Offen bis zum Livegang:** Die Seite steht vollständig auf `noindex`, als
  Header in `vercel.json` und als Meta-Tag in 129 Dateien. Beides muss in dem
  Moment entfernt werden, in dem die Domain auf dieses Projekt zeigt, sonst
  wirken Titles, Descriptions, Sitemap und Grounding Page nicht. Ablauf steht
  im README unter „Vor dem Livegang".
- **`tools/seo-gauntlet.py`** prüft Description, Canonical, Title-Länge,
  Eindeutigkeit, Sitemap, robots.txt, Redirects und Ankertexte und endet
  mit Exit 1, sobald etwas fehlt.

## 10.09.2026 – Branchenseiten, Grounding Page, Mobile-Heros, Freisteller-Rückbau

- **Zehn Branchen-Detailseiten** nach dem WordPress-Vorbild neu gebaut:
  `b2b-brands`, `consulting-it-und-finance-brands`,
  `architektur-und-immobilien-brands`, `food-und-beverage-brands`,
  `event-und-entertainment-brands`, `family-und-kids-brands`,
  `marketing-und-media-brands`, `recruiting-brands`, `startups` und
  `b2b-marken-mallorca`. Aufbau je Seite: Einblicke, Herausforderungen,
  Lösungsansatz, Beispiele aus passenden Cases, häufige Fragen, Weiterführung.
  `branchen.html` verlinkt jede Branche auf ihre Detailseite und hat einen
  neuen Abschnitt Mallorca; der Footer zeigt auf die Seiten statt auf Anker.
- **Grounding Page** `fakten-zu-concrete-brandbuilding-gmbh.html` nach dem
  Grounding Page Standard v1.4, mit Organization- und WebPage-Schema.
  Nicht in der Navigation verlinkt, im Footer-Index vorhanden.
- **Projektseiten mobil**: Der Hero füllt den Screen (`100svh`, `object-fit:
  cover`), der Inhalt beginnt darunter. Fokuspunkt je Case über
  `--hero-pos` auf der Hero-Section; wo das Keyvisual im Hochformat nicht
  funktioniert, liefert ein `<picture>` mit `media="(max-width:820px)"` ein
  eigenes Mobilmotiv (Baked, SOLIT, Street Gourmet, pause/play, GET.ON).
- **Freisteller-Rückbau**: 55 umgefärbte Mockups hatten ausgefranste
  Schattenkanten aus dem Flood-Fill und liegen wieder auf ihrem Original.
  Sauber aus echten Alphaquellen gerechnete Serien bleiben (Maleco, Klang²,
  Boneß & Euteneuer, pause/play).
- **Galerie mobil**: höchstens zwei Bilder pro Zeile, größere Zielhöhe.
- **Gründer-Kommentar** auf Projektseiten: mobil Bild oben, Text darunter;
  Gesicht höher im Bild, Betonfläche nur noch im unteren Drittel, Firma in
  eigener Zeile ohne Mittelpunkt.
- **Headlines** laufen mobil nie mehr aus dem Screen: `overflow-wrap` global
  plus weiche Trennstellen (`&shy;`) in allen langen Komposita.
- **Ziffern** in nummerierten Listen sitzen exakt auf der Oberlänge des
  Textes; der Offset ist aus den Fontmetriken hergeleitet.
- Kleinteiliges: Zitat auf den Leistungsseiten mobil im schwarzen Band
  eingerückt, schräger Pfeil in den Wissen-Listen durch den Standardpfeil
  ersetzt, `was-kostet-ein-logo-design.html` inhaltlich gefüllt,
  Footer-Link „Projekt anfragen" auf `erstgespraech.html`, Aconvia-Stylescape
  entfernt, me-Hero auf das Sofa-Motiv gewechselt.

## 09.09.2026 – 40 Case-Seiten, Situationsseiten mit Bildmotiv, Textregeln

- **20 weitere Case-Seiten** aus dem WordPress-Export (ohne Eingangsordner):
  highr, aconvia, noveltea, potatohead, be-care, me, pause-play, project-haya,
  the-moc, maleco, klang2, boness-euteneuer, good-humor, lieblings-zahnarzt,
  adsuits, mine-mina, ergobag, we-celebrate, get-on, luis-lea. Damit haben alle
  40 Projekte der Übersicht eine Case-Seite; Kacheln und Marquee verlinken alle.
  Ohne echtes Kundenzitat entfällt die Zitat-Section (Highr, me, Finaplus,
  system 360 mit Christians Stimme-Modul).
- **Bildkonvertierung**: PNGs mit Alphakanal werden mit `premultiply`
  abgeflacht (sonst graue Schattenflächen), Freisteller bekommen rundum 7 %
  Rand (Alpha-Bounding-Box). 101 Bilder neu gerechnet, 45 Freisteller neu
  gesetzt; Cologne-Comedy-Freisteller auf dem Marken-Pink.
- **Header** schaltet über hellen Heros auf Ink (`data-light` auf der
  Hero-Section, automatisch per Helligkeitsmessung gesetzt) und prüft den
  Kontrast auch nach Laden, Resize und im Sekundentakt.
- **Situationsseiten 01–05**: großflächiges Shootingmotiv unter dem Intro
  (`.situation-visual`, links bündig mit dem Grid, rechts randabfallend, Coral-
  Betonfragment oben rechts, 3200 px aus den Originalen); „Woran ihr es merkt“
  als Headline links, nummerierte Liste rechts, bündig mit der zweiten Spalte
  von „Wie wir helfen“; Section-Linien laufen nur innerhalb des Grids.
- **Text**: keine Gedankenstriche mehr als Satzzeichen (1345 Ersetzungen,
  Komma oder Punkt), Firmenname „CONCRETE – Brandbuilding GmbH“ bleibt.
  Case-h1 auf 18ch mit balanciertem Umbruch. Mega-Menü-CTA als Button.
- Kundenfotos ergänzt: SOLIT (Daniel Mensing), CA'N SORT (Jochen Lampert),
  SKNMETRICS (Daria Klein), mdb finance (Markus Wiedergrün), Conlivo (Zuschreibung
  Lennart Jörn), Digital2gether (Melanie Abel), Immofolia (nur Alexander Stade).

- **Weiße Bildhintergründe abgeschafft**: Freisteller und Mockups auf Weiß
  liegen jetzt auf Markenfarben (Case-Farbe im Wechsel mit einem 55-%-Papier-
  Ton oder gemessenen Tönen aus dem Branding). Alpha-Quellen (PNG/WebP aus dem
  WordPress-Export oder dem Drive-Archiv) werden mit `premultiply` und 7 %
  Rand auf die Farbe gelegt; weiße JPG-Mockups per Flood-Fill vom Rand
  (`-c.jpg`). Brandguide-Seiten (medium, Wackelzahn, Street Gourmet), bei
  denen die Umfärbung den Inhalt auswusch, bleiben Originale. Nachgebessert
  aus Alpha-Quellen: Maleco, Klang², Boneß & Euteneuer, Noveltea, the moc,
  Lieblings-Zahnarzt.
- **Galerien erweitert**: the moc (neun Produktfotos aus dem Shooting, vier
  kurze Videos, Archivmotive; Becher-Podest als Lead), Noveltea (Flaschen-
  Freisteller, Shooting, Styleguide-Farben), Boneß & Euteneuer (sechs weitere
  Shootingfotos, Frühlingsfest als Lead), Lieblings-Zahnarzt (Hero und Lead
  aus den 6000-px-Originalen). Klang²: Mozart-Keyvisual als Hero, damit die
  Headline nicht mehr unter dem Logo liegt. Maleco-Zitat auf hellem Blau.
- **Phasenseiten** (`phase-*.html`): Leistungspunkte verlinken auf ihre
  Detailseiten (Pfeil, ohne Seite bleibt Text), Christians Video steht als
  kleiner Teaser (`data-vteaser`) direkt unter der Liste, die eigene Video-
  Section mit Trennlinie entfällt. Referenz für alle vier Phasen.
- **Über uns**: beide Porträts im 4:5-Format, E-Mail-Links auf dem Coral-
  Kasten wechseln beim Hover auf Papier statt Coral. Mega-Menü als eine Fläche
  mit dem Header (kein Schnitt mehr an der Unterkante).
- Weitere Bildtausche auf Zuruf: be.care, Highr, pause/play, Project Haya
  (Lead), Potatohead (Sven Steffensmeier), Luis + Lea (Norbert Klotz),
  AdSuits in Originalauflösung.

- **Vier neue Leistungsseiten** nach dem Muster der bestehenden Detailseiten:
  `ki-tools-analyse-strategie.html` (Phase 01), `reinzeichnung.html` (Phase 03),
  `social-media.html` und `evaluierung-optimierung.html` (Phase 04). Verlinkt
  aus `leistungen.html`, den Phasenseiten und dem Footer-Index aller Seiten.
  Damit hat jeder Leistungspunkt eine Detailseite.
- **the moc**: Markenfilm als Hero-Video (1920 px, 1,7 MB, Poster), Reel und
  Signet aus dem Mosaik entfernt, Lead-Bild aus dem HighRes-Original (2400 px).
- **Über uns**: „Wofür wir stehen“ mit vier Bildcontainern (4:3) über den
  Texten, Motive aus dem Team-Shooting August 2024 (Drive `10_Shooting`) und
  dem Brainstorming-Foto; Projekt-Fit als Headline-Block plus zwei Spalten mit
  Video-Teaser rechts unten. Boneß & Euteneuer: Alt-Texte faktisch
  („Steuerberatungskanzlei Köln“).

- **Logoband auf der Startseite** verlinkt jede Marke, zu der eine Case-Seite
  existiert (32 von 54), in allen vier Laufzeilen. Die aria-hidden-Kopien der
  Endlosschleife bekommen `tabindex="-1"`, damit der Tab-Fokus nicht mehrfach
  durch dieselben Logos läuft.
- **Rezensionskarussell**: Porträts aus den Projekten statt Platzhaltern,
  Jochen Lampert (CA’N SORT), Daniel Mensing (dasselbe Foto wie im Case),
  Lea Ley (goodBytz), Anke Reincke (kidsbert) und Eleonora Piu (Little Big
  Pasta, auch im Zitatmodul der Case-Seite, Absender von Luca auf Eleonora
  geändert). Fokuspunkte per `object-position` gesetzt, damit die Gesichter
  im 4:3-Ausschnitt sitzen. Alle Karten tragen Person, Titel und Unternehmen;
  Lena Wilms ist HR, nicht Marketing.
- **Startseite Layout**: Der Textcontainer des Coral-Statements läuft bis
  1720 px, damit „Erst verstehen. Dann entscheiden. Dann gestalten.“ auch auf
  breiten Monitoren dreizeilig bleibt. Die feine Linie über dem Prozessvideo
  ist zurück (`.phase-layout__aside .vteaser` behält `border-top`). Die
  Abschnittsköpfe (`.section-heading`) stehen enger beieinander (1,12fr statt
  1,4fr, kleinerer Spaltenabstand).

- **Video-Teaser** bekommen einen flächenabhängigen Akzent
  (`--vt-accent`): Auf Coral-Flächen laufen Label „Video“ und Hover auf Ink
  statt Coral, das Badge auf Papier. Vorher verschwand die Schrift beim Hover
  im Grund. Alle zwölf Teaser auf neun Seiten geprüft, Kontrast dort jetzt
  7,25 statt 1,0.
- **Projektübersicht**: Suchfeld entfernt (Markup, CSS, Skript und die
  `data-search`-Attribute der 40 Kacheln), die Cluster-Filter bleiben. Die
  Eyebrow der Kacheln sitzt jetzt auf Oberlänge mit dem Markennamen
  (Versalhöhe statt Grundlinie, Versatz skaliert mit der Schriftgröße).
  ergobag steht direkt vor Klang2.
- **Kontaktformular**: Investitionsrahmen als „0 bis 5.000 €“ statt mit Komma.

- **Website-Videos live aufgenommen**: BGF+ (Navigationslauf mit echten
  Mausrad-Ereignissen, 20 s), Conlivo, medium, mdb finance und system 360 mit
  je zwei Scroll-Sequenzen; hy mit der Interviewszene aus dem Erklärfilm. Die
  älteren Website-Clips aus den Projektordnern sind bei medium und system 360
  entfernt. Videodateien hängen nicht am Cache-Buster, deshalb bekommen neue
  Fassungen einen neuen Dateinamen.
- **Galerie**: Ein Bild mit `data-feature` steht in eigener Zeile auf zwei
  Dritteln der Rasterbreite (the moc, Vertriebsbroschüre). Case-Leads mit
  `data-full` wachsen mit dem Bild statt zu beschneiden (BGF+, the moc).
- **Freisteller aus Originalquellen** statt Flutfüllung: pause/play Umschlag
  und Flyer, Poodlewohl Dosen und Hoodie. be.care steht wieder auf Weiß, weil
  die Illustrationen dafür angelegt sind.
- **Branchenseite**: sechs Teaser getauscht, Überschriften zweizeilig.
  **Footer**: Rubriken in Coral. **Header-CTA**: keine dunkle Kontur im Hover.

- **Mobil überarbeitet**: Menü mit Burger und X, Kopfleiste auf Papier mit
  invertierter Wortmarke, „Projekt anfragen“ als Coral-CTA, Unterpunkte mit
  Coral-Pfeilen und Trennlinie unter der Gruppe. Akkordeon und Mega-Menü
  animieren weich (Höhe über eine auslaufende Kurve, Einträge gestaffelt).
  „Aus der Praxis“ stapelt Headline, Bild, Copy, Links über die volle Breite;
  die Galerie läuft dort ohne Parallax, sonst blitzt beim Wechsel der Grund
  durch. BGF+ überlappt das Coral-Statement nicht mehr, das Statement füllt
  den ganzen Schirm. Situationsfelder tragen den Pfeil-Link „Situation
  ansehen“, weil auf dem Handy der Hover fehlt.
- **Social-Profile**: LinkedIn und Instagram im Footer, auf der Kontaktseite
  und im mobilen Menü, einfarbige Icons, die die Farbe ihrer Fläche annehmen.
- **Preloader** ohne auffällige Typografie im Bild: Cologne Comedy zeigt den
  Running Act in der Arena, Conlivo und Finaplus ihre Shootingfotos. Bild- und
  Videodateien hängen nicht am Cache-Buster, ausgetauschte Motive bekommen
  deshalb einen neuen Dateinamen.

Cache-Buster `site.css`/`site.js` auf `v=113`.

## 08.09.2026 – Case-Module ausgerollt, zwei neue Case-Seiten, Karussell mit Shootingfotos

### Case-Module „Die Herausforderung“ und „Ergebnis der Veränderung“

- Nach dem Nextbed-Muster auf `case-bgf`, `case-noey`, `case-wackelzahn` und
  `case-medium` ausgerollt. Texte aus dem Case-Sheet (Zeilen 11, 1, 2, 5),
  Briefing im Google Doc. Modul 1 direkt nach der Meta-Zeile, das Kundenlogo
  wandert aus der Meta-Zeile ins Modul (NOEY und medium mit breiterem Logo).
  Modul 2 vor der Galerie; bei Bestandsmarken (BGF+, medium, Cologne Comedy)
  heißt es „Was sich verändert hat“ mit den Spalten Vorher/Danach, bei
  Startups „Was entstanden ist“ mit Ausgangspunkt/Ergebnis.
- Zitat-Sektionen auf BGF+, Wackelzahn und medium auf das Nextbed-Modul
  umgestellt (Christians Porträt, Markenfarbe): BGF+ `#ec6408` (Warm Orange
  aus dem Logo), Wackelzahn `#daabea` (Lila aus der Wortmarke), medium
  `#f7cfe7` (Rosa der Logobalken). Nicht bestätigte Werte, bei Bedarf tauschen.
- Alle Zitat- und Stimme-Module tragen die Titel: Wolfram Stratmann ·
  Geschäftsführer Kreation, Christian Rosenberger · Geschäftsführer Strategie.

### Neue Case-Seiten Cologne Comedy Festival und Conlivo

- `case-cologne-comedy.html` und `case-conlivo.html` nach dem BGF+-Muster,
  Inhalte aus den WordPress-Seiten gestrafft, beide Module aus dem Sheet
  (Zeilen 17 und 8). Bilder aus dem WordPress-Export ohne Hochskalieren
  nach `assets/cases/cologne-comedy/` (23) und `assets/cases/conlivo/` (26).
  Zitatfarben: CCF Pink `#fd8199`, Conlivo Orange `#ff7b57`.
- Conlivo: Kundenzitat (Lennart Jörn) ohne Foto, es gibt keins im Export;
  Christians Stimme-Modul mit seinem Zitat von der alten Seite. Cologne
  Comedy: Zitat Daniela Mayer mit Foto aus dem Export.
- Mega-Menü (alle Seiten und `_header.partial.html`), Projekt-Marquee und
  die Kacheln in `projekte.html` verlinken jetzt die beiden Seiten statt der
  Anker in der Übersicht.

### Projekt-Marquee „Weitere Projekte“

- 20 freigestellte Teaser (`*.t.png`, `be-care`, `klang`, `me`, `poodlewohl`)
  durch Shootingfotos der Projekte ersetzt, auf 64:42 vorgeschnitten
  (`assets/cases/<slug>-shooting.jpg`, 1200 px), damit im Karussell nichts
  angeschnitten wird. System 360 zeigt die Designelemente statt des
  Bürofotos, Baked bleibt (Plakatmotiv). Nur `hy.t.png` bleibt, das ist das
  Keyvisual-Foto.
- Horizontales Wischen auf dem Trackpad (Wheel-Event mit deltaX) verschiebt
  das Band, vertikales Scrollen bleibt unberührt.

### Galerie und Layout

- Justified-Galerie: Die letzte Zeile füllt die volle Breite und darf
  höher werden. Der Platzhalter `.fill` kommt per JS nur zurück, wenn die
  Zeile dadurch mehr als 1,75-mal so hoch wie die erste würde.
- Nextbed-Galerie: elf neue Motive aus `_eingang/nextbed/` (Transporter,
  Geschäftsausstattung, Messestand, Visitenkarte, Umschläge, Mappe,
  Notizbuch, Leaflet, Bett-Rendering, Social-Phones) und zwei kurze Videos
  (Moodmoment 4:5, Website-Scroll). Rollups, Rahmen, Tablet, Messefotos,
  Instagram-Kacheln und die pt1-Animation waren schon da (CDN-Preview).
- Stimme-Modul (Wolfram auf Nextbed, Christian auf Conlivo): Foto füllt die
  Spalte und nimmt ein Drittel der Modulbreite.
- Nextbed: Strategie und Designsystem stehen nebeneinander (`.case-cols`,
  Spalten ab der Einzugskante). Eine Drei-Spalten-Variante mit Ausgangslage
  (`.case-cols--full`, `--n:3`) ist vorbereitet, Entscheidung offen.
- `_eingang/` hat jetzt Unterordner für alle Projekte (gitignored).

Cache-Buster `site.css`/`site.js` auf `v=67`.

### Nachtrag 08.09.2026, zweiter Teil

- **Ergebnis-Modul** umgebaut: Eyebrow und Headline (Größe wie die Abschnitts-h2)
  stehen über einem 1px-Ink-Rahmen, rechts daneben ein großer Coral-Pfeil; im
  Rahmen nur die Tabelle (Body-Größe, beide Spalten Ink, Köpfe Ink, keine
  Linie nach der letzten Zeile). Herausforderungs-Text und Ausgangslage in
  Body-Größe. Kundenlogo im Modul auf Spaltenbreite.
- **Attributionen** zweizeilig: Name, darunter fett Titel und Firma
  („CONCRETE – Brandbuilding GmbH“). Zitat-Attribution folgt der Textfarbe
  des Moduls (`--case-ink`), damit sie auf dunklen Flächen lesbar bleibt.
- **Projektseite**: Aufbau beim Scrollen (Wörter der Headline hinter einer
  Kante, Pfeil, Chips, Kacheln je Spalte versetzt mit Bildmaske von oben).
  Galerie-Zeilen werden per JS (dynamische Programmierung) gleich hoch gepackt,
  nur die letzte Zeile darf wachsen.
- **Karussell**: alle Kacheln zeigen Shootingfotos oder Keyvisuals
  (`assets/cases/<slug>-shooting.jpg`, 64:42), Wackelzahn-Label ohne
  „Kinderzahnarzt“.
- **Header** schaltet über hellen Hero-Motiven auf Ink, wenn die Hero-Section
  `data-light` trägt (Poodlewohl, SOLIT).
- **Galerien** der sechs bestehenden Cases aus `_eingang/` ergänzt (BGF+ 11,
  Wackelzahn 10, NOEY 2, medium 4 plus 3 Videos, Conlivo 5).
- **13 neue Case-Seiten** aus einem gemeinsamen Builder (`build_case.py`,
  Vorlage case-bgf.html, Spec-JSON je Projekt): baked, can-sort,
  digital2gether, finaplus, hy, immofolia, little-big-pasta, mdb-finance,
  poodlewohl, sknmetrics, solit, street-gourmet, system-360. Übersichtskacheln
  und Marquee auf allen 20 Case-Seiten verlinken sie. Strukturprüfung
  (`gauntlet.py`) gegen Nextbed für alle 20 Seiten grün.
- Offen aus den Agentenberichten: Finaplus-Zitat ist Agenturtext (kein echtes
  Zitat der alten Seite), Titel der hy-Zitatgeberin ist Zuschreibung, kein
  Kundenfoto bei SOLIT, D2G, Poodlewohl, Little Big Pasta, CA'N SORT,
  SKNMETRICS, mdb finance; Finaplus-Material nur klein (700–1800 px).

Cache-Buster `site.css`/`site.js` auf `v=75`.

## 07.09.2026 – Logoband mit 54 Marken, Header in Papier, Hero-Ausrichtung

### Logoband

- **31 neue Marken** ergänzt: Banijay Germany, CA'N SORT, goSchneider,
  goodBytz, IHP, Kidsbert, Mischok, PARQ energy, Poodlewohl, Potatohead
  Pictures, SpaceGenie, Street Monkeys, aconvia, be.care, Assmann (aktuelles
  Lockup BKW Engineering | Assmann von assmann.info), CONBAU Nord, Fraunhofer,
  Goldmann, Good Humor, freenet, Hapag-Lloyd, Helmholtz HIDA, I-SEC, klang2,
  Maleco, minemina, Opternus, Rieckermann, ZEISS. Luis & Lea auf die
  Querformat-Vektorversion, goSchneider auf die bearbeitete Outline-Version,
  Kidsbert auf das Lockup mit Erdmännchen und Subline umgestellt.
- **Vierte Zeile**, gegenläufig mit 104 s Umlauf. Verteilung 14/14/13/13,
  vier Kopien je Zeile; Lückenprüfung bei 390, 1440, 1878 und 2560 px.
- **Gefüllte Marken** (CA'N SORT, Potatohead, Assmann, Fraunhofer, Maleco,
  Rieckermann, ZEISS, goSchneider) sind in der SVG auf Ink/Papier umgefärbt
  und vom `brightness(0)`-Filter ausgenommen; IHP läuft als PNG in Graustufen.
- **EPS-Route**: Rieckermann lag nur als Pantone-EPS vor. Export über ein
  ExtendScript in Illustrator 2026 (`do javascript` per osascript), danach
  Umfärbung wie oben. Ghostscript ist auf dem Rechner nicht vorhanden.
- **Layout-Stabilität**: Alle Band-Bilder tragen `width`/`height`, damit die
  Bandhöhe vor dem Laden feststeht.

### Header und Mega-Menü

- Träger beim Hochscrollen wieder **Papier statt Coral**, transluzent
  (`rgba(243,239,231,.72)`) mit `blur(18px)`. Mega-Menü in derselben Fläche.
- **Blur im Mega-Menü repariert**: Ein Backdrop-Filter auf dem Header bildete
  einen Backdrop-Root, dadurch konnte das Menü die Seite dahinter nicht mehr
  weichzeichnen. Bei offenem Menü trägt jetzt ein `::before` den Header-Blur.
- **Hover-Öffnen** setzte die Klasse `mega-open` nicht (nur der Klick tat
  das). `syncMega()` läuft jetzt auch in `openIt`/`closeIt`.
- Hover-Farben im Menü von Papier auf Coral, sonst wären sie auf der
  Papierfläche unsichtbar.

### Statement-Pin

- ScrollTrigger misst die Pin-Positionen nach `load`, nach `fonts.ready` und
  nachdem alle Band-Bilder geladen sind neu. Grund: Späte Layout-Änderungen
  oberhalb ließen den Coral-Block zu früh einrasten und über die BGF+-Section
  scrollen.

### Vier neue Leistungsseiten, Home-Liste bereinigt

- `kommunikationsstrategie.html` und `kampagnenentwicklung.html` aus den
  WordPress-Seiten übernommen und gestrafft; beide waren auf WordPress
  nicht in der Leistungsübersicht verlinkt und deshalb durchgerutscht.
- `bildwelten-artworks-visual-looks.html` und
  `kampagnen-design-key-visuals.html` neu getextet im Muster der anderen
  Leistungsseiten (Was / Warum / Wie wir arbeiten / Was ihr bekommt / FAQ /
  Zitat / Einordnung).
- Home-Kompetenzen: alle Punkte verlinken jetzt eine Zielseite. „Digitale
  Anwendungen“ und „Content und Aktivierung“ entfernt, Social Listening
  ergänzt. Leistungsübersicht (Definieren/Umsetzen) und Footer auf allen
  Seiten um die vier Leistungen erweitert.

### Case-Seite BGF+

- Neue Seite `case-bgf.html` nach dem Muster von `case-medium.html`, Inhalte
  aus der alten WordPress-Seite gestrafft (Ausgangslage, „+“ als
  strategisches Symbol, Designsystem mit PP Mori/Playfair und Off-White/Warm
  Orange/Schwarz, Website bgf-plus.de), acht neue Bilder aus dem
  WordPress-Export unter `assets/cases/bgf/`. „Zum Projekt“ auf der Home,
  die Mega-Menü-Kachel und die Kachel in der Übersicht führen jetzt dorthin.

### Startseite, zweiter Durchgang

- Arbeitsweise: Phasen 01 bis 04 untereinander in einer breiten Spalte,
  das Prozess-Video daneben bleibt beim Scrollen stehen (sticky), der
  Markenpfeil sitzt unter der Headline. Der freistehende Pfeil-Trenner
  darunter entfällt.
- „Aus der Praxis“ läuft als Endlos-Typo von links nach rechts.
- Kompetenz-Section liegt auf einem coralfarbenen Träger mit Betonstruktur,
  rechts eingerückt wie der Statement-Block; Farben der Listen auf Ink.
- Section „Zusammenarbeit / Direkt mit den Entscheidern“ entfernt.
- „Wer sitzt mit am Tisch?“ als zweispaltige Section-Heading mit Arame-
  Headline und Pfeil, Video und Link rechts.
- Nextbed-Proof zeigt das Bett-von-oben-Motiv aus dem Peopleshoot 2025.
- Hero-CTA und Seiten-CTAs führen auf die Erstgespräch-Seite.

### Projektseite

- Fünf Kacheln zeigen jetzt Shooting-Fotos statt Freisteller-Teaser
  (`assets/cases/*-shooting.jpg`, 1600 px, aus dem Drive): Boneß &
  Euteneuer (beide Geschäftsführer auf Gartenliegen mit Buch,
  `boness_euteneuer105.jpg` aus „Projekte Concrete/BEH plus“ – der
  ARCHIV-Ordner enthält keine Fotos mehr), AdSuits (Team-Szene aus dem
  Büroshooting, High-res-Fassung), Mine Mina (Modelshoot Frühjahr 2022,
  Loft mit Cognac-Tasche), we:celebrate (Gäste am Foodtruck aus
  „5_Website/CASES/we celebrate“), Luis + Lea (Sitzkreis mit Kindern aus
  den Shooting-Highlights).
- Mega-Menü „Projekte“: Kacheln zeigen das Hero-Motiv der jeweiligen
  Case-Seite. BGF+, Cologne Comedy und Conlivo haben noch keine Case-Seite
  und springen per Anker auf ihre Kachel in der Übersicht. Die
  Wackelzahn-Kachel in der Übersicht verlinkt jetzt ihre Case-Seite.
- Kachelraster mit rund 50 % mehr Luft: Spaltenabstand `clamp(21px,2.7vw,42px)`
  statt `clamp(14px,1.8vw,28px)`, Abstand unter jeder Kachel
  `clamp(36px,4.5vw,72px)` statt `clamp(24px,3vw,48px)`. Die feine Linie
  unter der Filterleiste ist entfernt.
- Nextbed-Kachel im Mega-Menü „Projekte“ zeigt den Transporter, der ohne
  Anschnitt in 4:3 passt.

### Hero-Video

- Das Würfel-Video lief mit 2,4 Mbit/s (CRF 25) und wirkte weich. Neu vom
  34-Mbit/s-Master encodiert: `hero-2.webm` (VP9, CRF 32, 13,6 MB) zuerst,
  `hero-2.mp4` (H.264, CRF 23, 19 MB) als Fallback. Der Master liegt nur in
  1920×1076 vor, eine höhere Auflösung gibt es nicht. Neue Dateinamen, weil
  das CDN ein Jahr immutable cacht; CDN-Header decken jetzt auch `.webm` ab.
- Der dunkle Verlauf (`hero__scrim`) endet jetzt bei 60 % Höhe und ist oben
  transparent; unten bleibt er für die Lesbarkeit der Headline.

### Startseite

- Hero auf breiten Screens: Body-Text und CTA bündig mit dem Logo
  (Container-Kante). H1 und Pfeil rücken nur einen Teil des freien Randes
  nach außen (`--hero-out`, maximal 240 px), auf 1440 px und darunter
  unverändert.
- Situationsliste: Jeder Beschreibungstext beginnt mit dem Angebotsbegriff in
  Fett und Papierfarbe (Repositionierung und Rebranding, B2B/Technologie/
  Beratung, Geschäftsfeld/Angebot/Produktmarke, Marke muss Entwicklung
  mittragen, Finance/Versicherung/Healthcare).
- Mega-Menü: Nummern 01 bis 05 in Coral.
- Situation 05 („Unser Markt lebt von Vertrauen.“) hat jetzt wie die anderen
  vier einen Beschreibungstext. Die fünf Punkte entsprechen eins zu eins dem
  Mega-Menü „Wo wir helfen können“; dort stehen Kategorie-Labels, auf der
  Home Aussagen in der Ich-Perspektive.

Cache-Buster `site.css`/`site.js` auf `v=31`.

## 04.09.2026 – Claude-Design-Export als zweite Struktur unter `website/`

Der in Claude Design gebaute Relaunch (80 Seiten, Magazin-Look) liegt jetzt
neben dem WordPress-Export im Repository, ohne den Bestand anzufassen.
Details, Änderungen gegenüber dem Export und Prüfstand: `website/README.md`.
Der Prototyp unter `konzept/` bleibt als Konzeptionsstand erhalten.

## 30.08.2026 – Footer als vollständiger Seitenindex

Auftrag: den Footer nach dem Webflow-Muster „footer-1“ mit allen SEO-Unter­seiten
aufbauen, im Footer nur die Wortmarke ohne den Zusatz „Brandbuilding“.

### Neu

- **Vier Linkspalten mit 54 echten Zielen** – Leistungen (21), Branchen (10),
  Wissen (11), Agentur (12). Die Routen stammen aus der URL-Matrix, nicht aus
  einer Wunschliste; alle 60 Footer-Links wurden gegen den laufenden Server
  geprüft und lösen mit 200 auf.
- **Aufklappbar erst unterhalb 760 px.** Umgesetzt mit `<details>`/`<summary>`,
  also ohne eigene ARIA-Konstruktion: Tastaturbedienung und Screenreader-
  Semantik kommen vom Browser. Am Desktop stehen die Spalten offen, das Label
  ist dort per `tabindex="-1"` aus der Tabfolge genommen und der Klick wird
  abgefangen — ein Label, das nichts tut, soll auch keinen Fokus fangen.
  Ohne JavaScript bleibt alles offen. Plus/Minus über zwei CSS-Striche.
- **Laufendes Logoband** mit neun Kundenlogos (`konzept/assets/clients/`,
  zusammen 55 KB WebP). Einfärbung über `brightness(0) invert(1)`.
  Bei `prefers-reduced-motion` steht das Band still.
- **Rechtszeile** mit Wortmarke, Kontakt/Impressum/Datenschutz und Copyright.

### Entscheidungen und Korrekturen

- **Wortmarke ohne „Brandbuilding“** im Footer (`concrete-paper.svg`, aus dem
  Bestand übernommen). Der Header behält weiterhin das vollständige Logo.
- **Die 97 FAQ-Seiten stehen nicht einzeln im Footer**, sondern über einen
  Sammel-Link auf `/faqs/`. Die URL-Matrix empfiehlt, 210 Seiten zu
  konsolidieren — fast alle davon FAQs, mit maximal 2 Klicks pro Seite. Sie
  jetzt vollzählig zu verlinken würde genau diese Empfehlung unterlaufen.
- **Drei Kundenlogos entfernt.** Gemessene Alphadeckung: CanSort 66 %,
  Potatohead 65 % — Logos mit gefüllter Hintergrundfläche werden durch die
  Einfärbung zum weißen Klotz. Street Gourmet fiel als zu schwache
  Badge-Form heraus.
- **Displaygröße korrigiert:** `--fs-display` von 52 px auf 44 px Untergrenze.
  Bei 390 px Viewport stehen dem Satz 342 px zur Verfügung, „BRANDBUILDING“
  misst in Arame Bold bei 46 px bereits 332 px — bei 52 px brach das Wort
  mitten im Buchstaben um.
- **Konzeptleiste erscheint nur noch mit `?konzept=1`.** Sie lag als
  schwebender Kasten über den Footer-Links.
- Der Versuch, alle „Alle …“-Links auf eine gemeinsame Grundlinie zu ziehen,
  wurde zurückgenommen: der Inhalt eines `<details>` liegt in aktuellen
  Engines in `::details-content` und ist damit kein direktes Flexkind. Ein
  Pseudoelement-Hack ohne Safari-Rückhalt war den Gewinn nicht wert.

### Geprüft

16 Seitenansichten (1440×1000 und 390×844), keine Überläufe, keine toten
internen Links. Tastatur: Label am Desktop nicht fokussierbar, im schmalen
Raster mit Enter bedienbar. Klick auf ein Label am Desktop schließt die
Spalte nicht.

## 29.08.2026 – Versuch: Referenz André Cândido, Schrifttausch, Case-Wand

Auftrag: den Ansatz challengen. Referenz analysiert, Hauptschrift getauscht,
Aufbau geändert, damit die Startseite deutlich mehr Cases zeigt.

### Referenz geprüft

Die Seite wurde live gegengelesen, nicht nur das Dokument. Die Tokens im
MD-File stimmen: H1 in Editorial New bei **160 px, Schnitt 200**, Body PP Mori
400, Radien 80 / 24 / 8 / 50 / 800 px.

**Das Dokument verfehlt aber die Dramaturgie**, und die ist der eigentliche
Punkt: Auf einen stillen Papierhero folgt unmittelbar eine vollflächige,
dichte Arbeitsfläche mit Dutzenden Kacheln. Erst danach kommt das aufgeräumte
Raster mit benannten Projekten. Dieser Kontrast trägt die Seite.

### Geändert

- **Hauptschrift getauscht.** Display und H2 laufen jetzt in **Bodoni Moda**
  (OFL, selbst gehostet, Latin-Subset 26 KB). Editorial New ist nicht
  lizenzierbar; Bodoni Moda kommt im Charakter am nächsten. Roc Grotesk bleibt
  für Fließtext und Navigation.
- **Hero ist wieder rein typografisch auf Papier.** Das Case-Reel im Hero ist
  entfallen — über einem Foto gehen die Haarlinien der Didone verloren.
- **Neue Case-Wand direkt unter dem Hero:** 18 Projekte quer durch alle
  Branchencluster, von BGF+ und NOEY über Street Gourmet und Cologne Comedy
  bis Klang² und Poodlewohl.
- Typo-Skala auf fünf Stufen: 124 / 54 / 24 / 18 / 13 px. Serif ab der
  H2-Ebene, Groteske darunter — die Referenz setzt die Serif ausdrücklich erst
  ab 48 px ein.
- Kleintext getrackt mit 0,107 em wie in der Referenz.

### Performance

Die 18 Motive wogen als Originale **5,09 MB**. Nach Konvertierung auf WebP bei
640 px Breite sind es **0,52 MB — 90 Prozent gespart.** Die Originale bleiben
unangetastet, die konvertierten Kacheln liegen unter `assets/cases/`.

### Bewusst nicht übernommen

- **Die Radien der Referenz** (80 / 24 / 8 / 800 px). Die Rundung der
  Handlungsflächen bleibt bei der Regel aus dem eigenen Logo (0,236 zur kurzen
  Achse). Der eigene Ursprung schlägt die fremde Referenz.
- **Der gelbe Akzent.** Koralle bleibt die Akzentfarbe, weiterhin nur für
  Interaktion.

### Zu entscheiden

- **Der Schrifttausch löst die Website typografisch vom gedruckten Magazin.**
  Arame trägt dort die gesamte Display-Ebene. In einem Schritt umkehrbar.

### Geprüft

- 16 Seitenansichten, 0 Überläufe, 0 Konsolenfehler, 0 defekte Links;
- fünf Schriftgrößen, Radien weiterhin nur an Aktionen.

## 29.08.2026 – Rahmenlinien, Bestandspfeile, Rundung aus dem Logo

### Entfernt

- **Rahmende Linien oben und links** an Kompetenzraster, Magazinraster und
  Situationsliste. Sie lasen sich wie ein Darstellungsfehler statt wie
  Struktur. Die Linien **zwischen** den Elementen bleiben — sie trennen,
  statt zu umranden. Zusätzlich entfällt die Linie hinter der letzten
  Situationszeile.

### Geändert

- **Pfeile aus dem ursprünglichen Website-Styling.** Die typografischen
  Zeichen → und ↗ sind an 29 Stellen durch die Pfeilform aus
  `Concrete-next.svg` ersetzt. Als CSS-Maske eingesetzt, damit sie die
  Textfarbe übernimmt und in jedem Zustand mitgeht. Externe Ziele nutzen
  denselben Pfeil, nach schräg oben gedreht. Der Pfeil im Fließtext
  („Ausgangslage → Entscheidung → Veränderung") bleibt ein Textzeichen.

- **Rundung der Handlungsflächen aus dem eigenen Logo abgeleitet.**
  Gemessen am O in Arame Bold: 144 × 196 px mit 34 px Eckradius, in beiden
  Achsen gleich. Um 90 Grad gekippt wird daraus 196 × 144 — der Radius
  verhält sich damit wie **0,236 zur kurzen Achse**. Bei 48 px hohen CTAs
  ergibt das 11,3 px. Als Token `--radius-cta` hinterlegt.

  Das ersetzt die 999-px-Pillen aus dem Referenzdokument. Der Wert stammt
  jetzt aus der eigenen Marke statt aus einer fremden Referenz.

### Geprüft

- 16 Seitenansichten, 0 Überläufe, 0 Konsolenfehler, 0 defekte Links;
- Randprüfung im DOM: nur noch Schaltflächen und Zwischenlinien tragen Kanten;
- weiterhin genau vier Schriftgrößen; Radien ausschließlich an Aktionen
  (11,3 px an CTAs, 13,2 px an der Abspielmarke — dieselbe Regel).

## 29.08.2026 – Echte Inhalte auf der Startseite

Anlass: Auf Konzepttexten lässt sich kein UI beurteilen. Die Startseite trägt
jetzt weitgehend die tatsächlichen Inhalte statt Beschreibungen des Konzepts.

### Geändert

- **Zusammenarbeit** und **Über uns** nutzen die echte Copy der Bestandsseite
  („kurze Wege, klare Verantwortungen, keine Übergaben in die zweite Reihe";
  „Echtes Handwerk aus Hamburg und Frankfurt – seit über 20 Jahren").
- **Magazin-Modul** zeigt die reale Ausgabe N°01 mit den tatsächlichen
  Artikelzeilen vom Umschlag: „Was ist eigentlich Brandbuilding?", „Warum
  Brandbuilding im B2B anders funktioniert", „Gutes Design ist keine
  Geschmacksfrage", „Wenn richtige Werte falsch ankommen".
- **Videomodul ist jetzt sichtbar** — Standbild aus dem CONCRETE-Imagefilm mit
  Abspielmarke und Verweis auf den YouTube-Kanal.
- Konzeptkommentar aus den sichtbaren Texten entfernt (Kernleistungen,
  Magazin, Videos). Es steht kein Text mehr auf der Seite, der die Seite
  erklärt statt zu wirken.

### Entschieden

- **Der Agentur-Reel wird nicht eingebettet: 23 MB.** Auch der Imagefilm
  bleibt draußen (11 MB). Beides verstößt gegen die Medienvorgabe aus
  `06-relaunch-blueprint`. Gezeigt wird ein 36 KB großes Standbild aus dem
  eigenen Film mit Abspielmarke.

### Behoben

- `.editorial-card h3` war im Prototyp auf 12ch begrenzt — bei Fließtextgröße
  132 px, die Überschrift brach auf sechs Zeilen.

### Noch nicht verbindlich

- **Die Auswahl der drei kuratierten Cases.** Sichtbar sind Conlivo, NextBed
  und medium/BGF+; die Bestandsseite zeigt SOLIT, Baked, BGF+ und NextBed.
  Welche sechs bis acht Projekte die Positionierung tragen, ist eine
  redaktionelle Entscheidung.
- **Zahl und Benennung der vier Hilfesituationen.** Ohne Entsprechung auf der
  Bestandsseite, weiterhin Konzeptvorschlag.
- **Die Leistungslisten** unter Strategie / Branding / Websites sind knapper
  als die Bestandstexte zu „Wir & Marken".

### Geprüft

- 16 Seitenansichten, 0 Überläufe, 0 Konsolenfehler, 0 defekte Links;
- weiterhin genau vier Schriftgrößen, Radien nur an Aktionen.

## 28.08.2026 – Hero mit Case-Reel, Referenz „Dash Digital Studio" übertragen

### Geändert

- **Hero zeigt jetzt ein vollflächiges Reel aus fünf Cases** — BGF+, NextBed,
  Baked, SOLIT und medium Architekten. Überblendung alle sechs Sekunden,
  30-Sekunden-Zyklus, reine CSS-Animation ohne JavaScript.
- **Eyebrow „CONCRETE Brandbuilding" entfernt.** Die Referenz fordert für
  Display-Überschriften ausdrücklich „no subheading, no eyebrow above".
- **Die drei Quick-Links Strategie / Branding / Websites im Hero entfernt**,
  ebenso die Leistungsbahn darunter.
- **Display-Behandlung nach Referenz:** Zeilenhöhe 0,85 und Laufweite
  −0,035 em auf Displaygrößen. Das lässt die Type architektonisch wirken
  statt werblich.
- **Pillen ausschließlich für Aktionen** (999 px), alles andere bleibt bei
  0 px. Der Kontrast zwischen der harten Bildkante und der Pille ist das
  Signal.
- Sektionsabstände auf den Referenzbereich 80–120 px gebracht.

### Bewusst nicht übernommen

- **Die Achromatik.** Die Referenz fordert null Farbe („the 0% colorfulness
  is the brand"). Das widerspricht der Festlegung, dass die CONCRETE-Farben
  bleiben. Übernommen wurde die Farb*disziplin*: Koralle nur als Interaktion.
- **Founders Grotesk.** Übernommen wurden die Proportionen, nicht die Schrift.

### Zu prüfen

- Das Entfernen der drei Quick-Links widerspricht der Entscheidung aus dem
  Termin mit Christian vom 27.08.2026: „Strategie, Branding und Websites
  müssen im ersten Homepage-Bildschirm erkennbar sein." Auf ausdrücklichen
  Wunsch umgesetzt. Die drei Begriffe bleiben als Kompetenzabschnitt weiter
  unten auf der Seite.
- Das Reel wiegt rund 900 KB. Nach AVIF/WebP-Konvertierung wären es etwa 350 KB.
  Bei `prefers-reduced-motion` werden die vier nicht sichtbaren Motive derzeit
  trotzdem geladen — mit reinem CSS nicht vermeidbar.

### Geprüft

- 16 Seitenansichten, 0 Überläufe, 0 Konsolenfehler, 0 defekte Links;
- fünf Motive geladen, gestaffelte Überblendung mit 0/6/12/18/24 s;
- `prefers-reduced-motion`: Animation aus, nur das erste Motiv sichtbar;
- weiterhin genau vier Schriftgrößen, Radien nur an Aktionen.

## 28.08.2026 – Aufräumen: vier Schriftgrößen, kein Farbakzent in Überschriften

Grundlage: Recherche über den Refero-MCP an drei Referenzen mit vergleichbarer
Haltung — Koto (Markenagentur), Look inc (Editorial-Agentur), Adopt (Agentur
auf Pergament). Alle drei konvergieren auf dieselben Prinzipien.

### Gemessen

- Vorher rendeten auf der Startseite **elf** verschiedene Schriftgrößen
  (158 / 95 / 72 / 52 / 43 / 32 / 24 / 18 / 16 / 14 / 13 px). Ursache: zwei
  Stylesheets, die nie aufeinander abgestimmt wurden.
- Jetzt sind es **vier**: 88 / 32 / 18 / 13 px. Die Referenzen arbeiten mit
  drei bis vier.

### Geändert

- **Typo-Skala auf vier Stufen.** Display erscheint bewusst genau zweimal pro
  Seite: als H1 und als Schlusszeile im Footer.
- **Keine eingefärbten Überschriften mehr.** Koralle hat jetzt genau eine
  Rolle: Interaktion (Hover, Fokus, aktiver Navigationspunkt). Alle drei
  Referenzen halten den Akzent aus der Typohierarchie heraus.
- **Navigation ohne Versalien und weite Laufweite**, CTA im Header als
  Haarlinie statt gefüllter Fläche. Die einzige gefüllte Fläche der Seite ist
  die primäre Handlungsaufforderung im Inhalt.
- **Module ohne Kästen.** Projektkarten haben keinen Rahmen und keine
  Oberlinie mehr, Bilder sind offene Blöcke. Kompetenzfelder ohne Rahmen und
  Mindesthöhe, Trennung nur über Raum.
- **Keine Schatten, keine Radien** mehr auf der Seite — verifiziert.
- Kartenüberschriften nutzen Fließtextgröße in der Displayschrift. Damit
  entsteht Hierarchie zur Sektionsüberschrift, ohne eine fünfte Größe.
- Zwei schwache Projektmotive (Präsentationsfolien) gegen dokumentarische
  Fotografie getauscht.

### Behoben

- **Sprungziele lagen unter dem klebenden Header.** Ankerlinks wie
  `/leistungen/#strategie` zeigten die angesteuerte Überschrift verdeckt.
  `scroll-margin-top` ergänzt.

### Unverändert

Schriften, Farben, sämtliche Inhalte und der komplette Seitenaufbau.

### Geprüft

- 16 Seitenansichten, acht Routen auf Desktop 1440 × 1000 und Mobile 390 × 844;
- 0 Überläufe, 0 Konsolenfehler, 0 defekte Bilder oder Links;
- genau vier Schriftgrößen, null Radien, null Schatten.

### Offen

- Motion. Bewusst nachgelagert, siehe README.

## 28.08.2026 – Designsystem: Proportionen, Weißraum, Betonfläche

### Geändert

- **Typo-Skala auf eine Regel gebracht.** Faktor 1,333 zwischen allen
  Textstufen, Sprung 2,25 auf die Display-Ebene. Die bisherigen Verhältnisse
  (1,42 / 1,75 / 1,32 / 1,47 / 1,31) waren gewachsen, nicht gesetzt.
- **Raum auf ein 8er-Raster gebracht**, Seitenrhythmus auf drei Werte reduziert
  (eng / normal / weit) und insgesamt großzügiger gefasst.
- **Hero ist jetzt typografiegeführt und bildlos.** Die große Korallfläche ist
  entfallen; Koralle wirkt nur noch als Akzent auf einer Headline-Zeile.
- **Betonfläche aus dem Originalauftritt aufgenommen** – als neue
  Pause-Section in der Seitenmitte, mit dem redaktionellen Kern des Magazins
  als Aussage darüber.
- Navigation in Versalien und Roc Grotesk, Header auf 72 px.

### Aufgelöst

- Die Vergleichsfassungen A, B und Hybrid und der zugehörige Umschalter. Es
  gibt einen Designstand, kein `?ui=`-Parameter mehr.

### Entschieden

- Der Beton-Clip bleibt aus dem ersten Bildschirm: 11 MB verstoßen gegen die
  Medienvorgabe aus `06-relaunch-blueprint`. Das Standbild wiegt 36 KB und
  zeigt dasselbe Motiv. Ein komprimierter Loop gehört in den Motion-Pass.

### Behoben

- Die Bildprüfung der QA meldete `loading="lazy"`-Motive unterhalb des Folds
  fälschlich als defekt. Sie lädt Bilder jetzt erzwungen, bevor sie prüft.

### Geprüft

- 16 Seitenansichten, acht Routen auf Desktop 1440 × 1000 und Mobile 390 × 844;
- 0 Überläufe, 0 Konsolenfehler, 0 defekte Bilder oder Links, genau eine H1;
- 40 Projekte, acht Branchenfilter, ein Treffer für „NOEY“.

### Offen

- Die Sections unterhalb des Heros sind noch der Strukturprototyp mit neuen
  Tokens, nicht ausgestaltet.
- Die sechs weiteren Seitentypen folgen erst, wenn die Homepage steht.

## 28.08.2026 – Richtungsentscheidung: Hybrid

### Entschieden

- **UI-Richtung: Hybrid** – der bildgeführte Hero aus B auf dem disziplinierten
  System aus A. Aufruf `?ui=h`. A und B bleiben zum Vergleich erhalten.
- **Headline und Subline bleiben vorerst unverändert** („Marken für Unternehmen
  in Bewegung.“). Der Blueprint-Nordstern wurde geprüft und nicht übernommen.
- **Hero-Motiv: Projektbild statt Teamfoto** – dokumentarische Aufnahme aus dem
  medium-Architekten-Case mit sichtbarem Markenzeichen. Beweist gestalterische
  Arbeit im ersten Bildschirm statt Agenturselbstbild.
- **Nächster Arbeitsschritt: URL-Entscheidungsmatrix**, nicht die Übertragung
  auf die weiteren Seitentypen.

### Geändert

- `ui-directions.css` neu strukturiert: Hero-Regeln und System-Regeln sind
  getrennt, damit der Hybrid B-Hero und A-System sauber kombiniert;
- Hero-Motiv erhält ein definiertes Seitenverhältnis (4:5 Desktop, 4:3 Mobile).
  Ohne das bestimmte das hochformatige Bild die Höhe des Heros und schob die
  Kernleistungsbahn unter den ersten Bildschirm.

### Geprüft

- 64 Seitenansichten: acht Routen × vier Zustände (Aktuell/A/B/Hybrid) ×
  Desktop 1440 × 1000 und Mobile 390 × 844;
- 0 Überläufe, 0 Konsolenfehler, 0 defekte Bilder oder Links, genau eine H1;
- 19 Interaktionstests bestanden; `prefers-reduced-motion` unverändert korrekt;
- Trennung verifiziert: A zeigt Projektstreifen ohne Bildhero, B zeigt Mosaik
  und Anschnitt ohne Section-Ziffern, Hybrid zeigt B-Hero mit A-Section-Ziffern.

## 28.08.2026 – UI/UX-Pass A: globaler Rahmen und zwei UI-Richtungen

### Hinzugefügt

- `assets/ui-directions.css` mit gemeinsamer Token-Grundlage und zwei
  vergleichbaren Richtungen, aufrufbar über `?ui=a` und `?ui=b`;
- **Variante A „Editorial Grid“** – reduziert und typografiegeführt: Kernleistungen
  als gerahmte Felder über die volle Breite, Projektstreifen mit drei Motiven im
  ersten Bildschirm, laufende Section-Ziffern als Übergangsmittel;
- **Variante B „Magazin-Raum“** – bildgeführt: Korallfeld mit dokumentarischer
  Fotografie im Split, Headline mit Farbwechsel auf der letzten Zeile,
  Kernleistungen als volle Bahn, asymmetrisches Mosaik im Projektbeweis;
- lizenzierte Schriftschnitte **Arame Regular/Bold** und **Roc Grotesk
  Regular/Bold** unter `assets/fonts/` (69 KB gesamt);
- echte Disclosure-Mechanik für „Wo wir helfen können“ auf allen acht Seiten:
  Klick, Enter, Escape, Klick nach außen, `aria-expanded`;
- Unterebene in der mobilen Navigation als Akkordeon – vorher existierte sie
  dort überhaupt nicht;
- Prototyp-Kontrollleiste zum Umschalten von Konzepthinweisen und UI-Richtung.

### Geändert

- Konzepthinweise (Leiste, Notizen, Reihenfolgeschalter) sind **standardmäßig
  ausgeblendet** und über die Kontrollleiste oder `?konzept=1` zuschaltbar;
- Homepage-Reihenfolge **Projekte zuerst** ist der Standard; „Wo wir helfen
  können zuerst“ bleibt über `?variante=szenarien` vergleichbar;
- Mega-Menü öffnet nicht mehr per Hover. Hover öffnete das Panel und der
  unmittelbar folgende Klick schloss es sofort wieder;
- warme Magazin-Palette statt dreier fast identischer kühler Grautöne;
- Navigation in Roc Grotesk statt Arame, Headerhöhe von 86 auf 68 px;
- Projektmotive im Hero-Streifen von Präsentationsfolien auf dokumentarische
  Fotografie getauscht.

### Behoben

- **Fake-Bold beseitigt.** `font-weight: 400 700` verwies auf eine statische
  Einzelschnitt-Datei; jedes `<strong>` wurde vom Browser synthetisiert.
  Geprüft durch Auslesen der WOFF2-Tabellenverzeichnisse: kein `fvar`.
- **Unkontrollierte Überschriftenumbrüche.** `overflow-wrap: anywhere` schlug
  `hyphens: auto` und zerlegte Wörter ohne Trennstrich. Auf Display-Größen ist
  auch Auto-Silbentrennung falsch – sie machte aus „UNTERNEHMEN“ ein
  „UNTER-NEHMEN“. Jetzt Umbruch an Wortgrenzen, `break-word` nur als Notfallnetz.
- **`line-height: 0.96` pauschal auf H1 bis H3.** Für eine 150-px-Zeile richtig,
  für eine 30-px-H3 zu eng. Jetzt je Ebene definiert.
- **Bilder mit `width`/`height`-Attributen ignorierten `aspect-ratio`.** Beide
  Dimensionen galten als gesetzt; `height: auto` in der Basisregel ergänzt.
- Uneinheitliche Lesebreiten (34/38/78ch) durch Tokens ersetzt.

### Geprüft

- 48 Seitenansichten: acht Routen × drei Zustände (Aktuell/A/B) × Desktop
  1440 × 1000 und Mobile 390 × 844;
- 0 horizontale Überläufe, 0 Konsolenfehler, 0 fehlgeschlagene Requests,
  0 defekte Bilder, 0 defekte Konzeptlinks, genau eine H1 je Seite;
- 19 Interaktionstests bestanden: Klick, Tastatur, Escape, Fokusrückgabe,
  Klick nach außen, Touch bei 1180 px, mobiles Akkordeon, 44-px-Touchziele,
  Konzeptumschaltung, Richtungsumschaltung;
- `prefers-reduced-motion`: Animation aus, Smooth-Scroll aus, Panel öffnet
  vollständig – keine Information hängt an Bewegung;
- 40 Projekte, acht Branchenfilter, ein Treffer für „NOEY“, kein sichtbarer
  Leistungsfilter, Anfrageprototyp reagiert unverändert.

### Noch offen

- Wahl der Richtung; A und B sind bewusst gleichwertig gebaut;
- Hero-Bild für Variante B (aktuell Teamfoto als Platzhalter);
- Headline und Subline – siehe Rückfrage im Übergabegespräch;
- Übertragung auf die Unterseiten erfolgt erst nach Entscheidung.

## 27.08.2026 – Übergabe für die UI/UX-Phase

### Hinzugefügt

- scoped `konzept/CLAUDE.md` mit Architektur, festen Konzeptentscheidungen,
  Arbeitsregeln, Tests und Git-/Preview-Grenzen;
- ausführliches `UI-UX-HANDOFF-CLAUDE-CODE.md` mit UI/UX-Zielbild, offenen
  Entscheidungen, vier empfohlenen Arbeitspässen und Gauntlet-Loop;
- direkt nutzbarer Startprompt für den ersten Claude-Code-Durchlauf.

### Präzisiert

- UI/UX startet mit globalem Rahmen und Homepage, nicht mit einem gleichzeitigen
  Redesign aller Seiten;
- Motion folgt erst nach Freigabe der statischen Hierarchie;
- interne Audit-Unterlagen bleiben außerhalb des teilbaren Preview-Branches;
- Produktion, SEO-Bestandstexte und validierte Informationsarchitektur sind vor
  unbeabsichtigten Änderungen geschützt.

## 27.08.2026 – Meeting-Audit mit Christian eingearbeitet

### Geändert

- Hauptnavigation auf Home, Projekte, Wo wir helfen können, Leistungen, Über uns
  und Projekt anfragen ausgerichtet;
- sichtbaren Begriff „Szenarien“ durch „Wo wir helfen können“ ersetzt;
- Dropdown und Pfeil auf den Navigationspunkt mit tatsächlicher Unterebene
  konzentriert;
- Strategie, Branding und Websites im Homepage-Hero und als drei sichtbare
  Kernleistungen priorisiert;
- Über uns und Arbeitsweise als gemeinsames Seitenziel bestätigt;
- Projektarchiv auf eine primäre Branchenperspektive reduziert;
- Leitüberschriften an zentralen Stellen verkürzt;
- Magazin, Videos und persönliche Sichtbarkeit wieder in die Homepage-Struktur
  aufgenommen.

### Dokumentiert

- bestehende SEO-Texte bleiben eine migrationskritische Quelle und werden nicht
  pauschal neu geschrieben;
- H1/Subline-Tausch, finales Interface-System und endgültiger Szenario-Slug sind
  noch keine beschlossenen Punkte;
- Meeting-Notizen wurden mit dem vollständigen Transkript gegengeprüft; im
  Dokument waren keine Kommentar-Threads vorhanden.

### Geprüft

- acht Konzeptseiten in Desktop und Mobile, insgesamt 16 Seitenansichten;
- keine kaputten Konzeptlinks, JavaScript-Fehler, fehlenden Medien oder
  horizontalen Überläufe;
- mobile Navigation, beide Homepage-Reihenfolgen und Anfrageprototyp;
- 40 Projekte, acht Branchenfilter, ein Suchergebnis für „NOEY“ und kein
  sichtbarer Leistungsfilter.

## 27.08.2026 – Branchenorientiertes Projektarchiv

### Hinzugefügt

- vollständiges Verzeichnis der 40 veröffentlichten Cases;
- acht Branchencluster mit transparenten Ergebniszahlen;
- Projektsuche über Name, Beschreibung, Branche und Leistungsbereich;
- alternative, nachgeordnete Ansicht nach Leistungsbereichen;
- gleichberechtigte Projektzeilen mit alphabetischer Standardsortierung;
- Pfeilkennzeichnung für Hauptnavigationselemente mit Unterebenen.

### Geändert

- Branchencluster sind jetzt die primäre Orientierung auf der Projekte-Seite;
- B2B, B2C, B2B2C und Startup wurden aus der sichtbaren Filterlogik entfernt;
- die Projekte-Seite trennt vollständiges Archiv und kuratierte Proof Stories;
- Einleitung und Konzeptnotiz erläutern den geprüften Arbeitsstand.

### Geprüft

- 40 von 40 Projekten werden geladen;
- alle acht Branchencluster liefern die erwarteten Case-Anzahlen;
- Filter „Technologie & Industrie“ liefert fünf Projekte;
- Suche nach „NOEY“ liefert genau den Case NOEY Solutions;
- keine JavaScript-Konsolenfehler im geprüften Ablauf;
- kein horizontaler Überlauf bei 390 × 844 Pixeln.

## 26.08.2026 – Erster Strukturprototyp

- neue Hauptnavigation mit Projekte, Szenarien, Leistungen, Über CONCRETE und
  Projektanfrage;
- vergleichbare Homepage-Reihenfolgen „Projekte zuerst“ und „Szenarien zuerst“;
- exemplarische Projekt- und Szenario-Detailseiten;
- nicht sendender Anfrageprototyp;
- bestehende Gestaltung als bewusst reduzierte Arbeitsoberfläche übernommen.
