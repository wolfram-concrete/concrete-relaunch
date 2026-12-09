# CONCRETE Relaunch

## 09.12.2026 – BRAND 2030: Eintrag 04 und eine Kopfzeile für alle

- Vierter Eintrag `markenkommunikation-der-zukunft/ki-agenten-im-unternehmen`:
  „Wo hört unsere Leistung eigentlich auf?" über unser Agenten-Organigramm und die
  Frage, ob ein Unternehmen so eine Struktur selbst besitzen sollte.
- Eingehängt in Brett, Reihenseite, Schienen der drei anderen Einträge, Feed und
  Sitemap. Auf dem Brett steht 04 jetzt als Knoten mit Bild, der gestrichelte
  Kasten rückt auf 05.
- Alle fünf Bereichsseiten tragen dieselbe Kopfzeile: Marke links, Titel mittig,
  Agenturseite rechts am Rasterrand. Auf den Eintragsseiten führt der Titel zurück
  aufs Brett, die Reihe ist dafür in der Schiene verlinkt.
- Das Logo lag nur in Papier, Koralle und Weiß vor. Für helle Gründe liegt es
  jetzt als `assets/concrete-brandbuilding-ink.svg` daneben.
- Sitemap steht auf 157 URLs, der Preflight erwartet dieselbe Zahl.

## 08.12.2026 – Einzelne Bausteine auf der Preisseite

- „Was kostet ein Marken-Setup bei euch?“ hat vor dem Markenstart den Abschnitt
  03 „Geht auch einzeln“ mit sechs Bausteinen und Ab-Preisen.
- Die Kurzantwort nennt die Ab-Preise einzeln. Der Onepager stand faelschlich
  ab 1.950 Euro, er liegt ab 4.250 Euro.
- Nach dem CD-Review korrigiert: Abschnitt 02 kuendigte „die drei folgenden
  Beispiele“ an, danach standen sechs Bausteine. Der Satz nennt die Pakete jetzt
  ohne Positionsangabe, im Text und im FAQ-Schema.
- Dazu am Modul: Die Flaeche sitzt auf dem Satzspiegel, vorher endete sie 68
  Pixel davor. Die Felder stehen nach Preis sortiert, Laufweite und Labelabstand
  folgen `.paket-fakten dt`, mobil stehen zwei Spalten.
- `tools/build-schema.py` nicht starten: Der Lauf loescht WebPage- und
  Service-Knoten und kuerzt Breadcrumbs.

## 06.12.2026 – Agentur-Reel auf Corporate Design

- Oberes Bildmodul auf Corporate Design zeigt das Agentur-Reel der
  Projekteseite, `assets/projects/agentur-reel-720-v2.mp4`.
- `cd-system.mp4` ist auf keiner Seite mehr eingebunden, die Datei bleibt
  liegen.

## 02.12.2026 – Erstgespraech und Geschaeftsfuehrermodule auf dem Telefon

- Erstgespraech: Das Foto von Christian steht links am Bildrand, auf dem Telefon
  wird er nicht mehr angeschnitten.
- Ueber uns: Die Korallflaeche der Geschaeftsfuehrermodule zieht sich hinter die
  Rundung des Fotos, die Luecke an den unteren Bildecken ist weg.
- Beides nur unterhalb von 860 Pixeln, am Schreibtisch unveraendert.

## 02.12.2026 – Fokuspunkt der Kundenportraits

- Im Zitatmodul der Projektseiten liegt die Augenlinie bei 38 Prozent der
  Containerhoehe, der Kopf steht ueber der Bildmitte.
- Der Wert ist je Portrait gemessen, aus Gesichtsrahmen und Kopfoberkante, und
  getrennt gesetzt fuer Schreibtisch (1:1) und Telefon (6:5).
- 29 der 33 Portraits tragen --quote-focus und --quote-focus-m. Die vier
  Querformate werden senkrecht nicht beschnitten.

## 02.12.2026 – Kundenzitate zum Aufklappen

- Kundenzitate auf den Projektseiten zeigen zehn Zeilen, darunter ein Knopf
  „Weiterlesen", der den Rest aufklappt.
- Die zehnte Zeile laeuft in einen Verlauf der Fallfarbe aus. Ohne JavaScript
  bleibt das Zitat vollstaendig sichtbar.
- Telefon: 30 von 35 Zitaten bekommen den Knopf, am Schreibtisch zwei.

## 02.12.2026 – Telefon, dritte Runde

- Kundenzitat auf den Projektseiten: Foto zwei Drittel so hoch, Korallflaeche
  eckig und hinter dem Foto.

- Zitatmodul unten abgerundet, Foto buendig, keine Koralle mehr an den Ecken.
- Aktivierungsmodul: links gerade, rechts rund (zweite Runde war gedreht).
- Headlines ignorieren auf dem Telefon die gesetzten Umbrueche und fuellen
  die Zeilen; vor jedem `<br>` in einer Headline steht jetzt ein Leerzeichen.

## 02.12.2026 – Telefon, zweite Runde

- Randabfallende Bild- und Videocontainer sind nur an der Kante im Grid
  gerundet, am Fensterrand gerade.
- Grunge ragt auf dem Telefon rund 80 statt 12 Pixel ueber den Rand.
- Sektionslinien auf den Standortseiten, Linie ueber der Prozessliste und
  Linie ueber dem Footer-Logo auf dem Telefon entfernt.
- Prozessliste: Ziffer und Titel gleich gross, gleiche Oberlaenge.
- Standortmodul: Eyebrow ueber dem Foto. FAQ-Zeilenabstand 1,25.

## 02.12.2026 – Mobile Module geradegerückt

- Seitenheadline auf dem Telefon wird passend zur Breite berechnet (bis 12,5
  Prozent der Fensterbreite), ohne Wortumbruch. Logik in `site.js`.
- Bildmodul: Rahmen mit Video 16:9, mit Galerie 16:10 statt fester Hoehe.
- Zitatmodul, FAQ-Bild und Markenpfeil auf dem Telefon korrigiert.
- Cache-Buster v=260.

## 02.12.2026 – Sitemap und IndexNow nachgezogen

- Sitemap neu gebaut, alle 164 URLs tragen das Commit-Datum 01.12.2026.
  Davor stand dort der 28.11., obwohl seitdem fast jede Seite geaendert wurde.
- IndexNow mit allen 164 URLs angestossen, Antwort 200.

## 01.12.2026 – Bildergalerie startet im Sichtbereich

- Galerie in Website Design und Package Design laeuft erst, wenn das Modul zu
  einem Viertel im Bild ist, und pausiert beim Wegscrollen.
- Alle Slides werden kurz nach dem Seitenaufruf vorgeladen, damit kein
  Wechsel auf einen Download wartet.

## 01.12.2026 – Seitenkoepfe vereinheitlicht

- 86 Heroes auf das Muster von Corporate Design gebracht: ohne Eyebrow, mit
  Markenpfeil, eingerueckter Copy und korallfarbener Textur rechts.
- Betrifft Leistungs-, Branchen-, Phasen- und Wissensseiten. Ausgenommen sind
  Magazinartikel, Cases, Hamburg, Frankfurt, Datenschutz und Impressum.

## 01.12.2026 – FAQ mit Antworten, Situationsseite ausgebaut

- FAQ als Akkordeon auf Corporate Design, Website Design, Package Design und
  der Situationsseite; Fragen in Arame Regular, Antwort plus Artikel-Link.
- Situationsseite „Marke nicht mitgewachsen" von 214 auf 584 Woerter, mit
  Zitatmodul, Rezensionen und FAQ.
- FAQ-Bildcontainer ragt links aus dem Grid und unterlappt den Markenpfeil,
  auf allen fuenf Seiten mit diesem Modul.
- Markenpfeil in der FAQ-Sektion jetzt auch auf Website modernisieren und der
  Situationsseite „Marke nicht mitgewachsen".

## 01.12.2026 – Fragenlisten verlinkt

- 24 Fragen auf 17 Seiten verlinken jetzt auf ihren Wissensartikel,
  erkennbar an dezenter Unterstreichung.
- Von 130 Teaser-Fragen haben 27 einen Artikel; fuer 103 fehlen Antworten.
- FAQPage-Schema bringt keine Rich Results mehr (Google, Mai 2026).

## 01.12.2026 – Standortseiten Hamburg und Frankfurt überarbeitet

- Hero ohne Topline, mit Markenpfeil und zwei Buttons.
- Bildmodul unter dem Hero mit dem Agentur-Reel, Textur lappt darueber.
- Trennlinien der `local-sec` am Satzspiegel statt ueber volle Breite.
- Eyebrows raus, Projekt-Headline „Ausgewaehlte Projekte fuer Hamburger
  Brands.", Prozess-Headline „Unser Prozess: Klar in den Schritten.".
- Standortblock neu getextet, Headline „In Hamburg gegruendet.".
- Prozessraster 1,05 zu 1, Signalkarten alle zweizeilig.
- Frankfurt gleichgezogen: Stage wird Bildmodul mit Reel, Headlines
  „Ausgewaehlte Projekte fuer Rhein-Main-Brands." und „Nah an Rhein-Main.".
- Projektlisten auf acht: system 360 in Hamburg, Highr. in Frankfurt.

## 01.12.2026 – Package Design neu aufgebaut

- Aufbau nach dem Muster von Corporate Design, bedeutet-Block im Zickzack,
  Zitatmodul stoesst nach oben in die freie Flaeche.
- Textbestand uebernommen und ausgebaut, 443 auf 810 Woerter.
- Galerie aus sieben Packshots im Bildmodul (`galerie-pack/`).
- Projektreferenzen sieben statt fuenf, Rezensionen zwoelf auf sechs.
- Repariert: abgeschnittenes `</section>` im Rezensionsblock, doppelte
  Linkzeile unter der Knopfreihe.

## 01.12.2026 – Betontextur, Quote-Kanten, Bildmodule

- Betontextur im Hero auf `clamp(340px,40vw,760px)`, Bildmodule liegen darueber
  (z-index 3), Parallax repariert (Inline-Transform rechnet `--py` mit).
- Quote-Module: Korallflaeche eckig, Foto rundum mit Radius, Koralle dahinter.
- Ueber uns: Headline als Zweizeiler, Teamtext neu, Podcast-Widget raus.
- Projekte: Agentur-Reel im Modulformat von Website Design.
- Leistungen: Bildmotiv aus dem Buero unter dem Hero.
- Hero-Video Corporate Design endet mit der NextBed-Logo-Animation,
  18,8 Sekunden, 1,0 Megabyte.
- Cache-Buster 256.

## 01.12.2026 – Corporate Design neu aufgebaut

- Aufbau nach dem Muster von Website Design: Hero mit Markenpfeil, Lead und
  zwei Buttons, Ziffern raus, Zitatmodul, FAQ mit Foto und Pfeil.
- Textbestand vollstaendig uebernommen, 502 auf 520 Woerter im eigenen Seitentext;
  der Rest des Zuwachses kommt aus den neuen Modulen, vor allem den Rezensionen.
- Podcast-Hinweis kompakt in der Sektion „Warum ist Corporate Design wichtig".
- Hero-Video: aus der NextBed-Bildmarke waechst das Kreisraster der
  Praesentation (Chart 66 bis 70), danach die Kissenkante mit der Typo von
  Chart 62. 15 Sekunden, 820 Kilobyte.
- Projektreferenzen auf acht: Little Big Pasta, Immofolia und Conlivo dazu.
  Immofolia mit dem Hero-Motiv der Projektseite. Preflight laesst neun zu.
- Website Design: Bildcontainer buendig mit der Oberlaenge der Headline.

## 01.12.2026 – Galerie im Hero, Projekt besprechen, Bildkorrekturen

- Website Design: Bildcontainer im Hero ist eine Galerie aus sechs
  Projektmotiven, Zweisekundentakt, Breadcrumbs, haelt am letzten Bild
  (`galerie.js`).
- Zitatmodul quer, Foto links, laeuft aus dem Fensterrand; neues Zitat zum
  digitalen Imagebooklet.
- „Warum Design hier ueber Wirkung entscheidet" linksbuendig zum oberen
  Textblock.
- Markenpfeil im FAQ als grosses Gestaltungselement mit Parallax, Knopf steht
  direkt unter der dritten Frage.
- Kundenstimme Kidsbert auf beiden Website-Seiten raus.
- Website modernisieren: technischer Hinweis als feste Korallbox, medium im
  Bildcontainer, 60 Bilder je Sekunde.
- CTA-Wortlaut site-weit „Projekt besprechen" statt „Projekt anfragen", 764
  Stellen, Preflight und Wissensartikel-Vorlage mitgezogen.
- NOEY-Gruender: Tobias Ferch und Timo Schuldt.
- Portraetausschnitte in den Kundenstimmen korrigiert.
- Cologne Comedy Festival: Rauschen im Website-Bild entfernt, Armband-Bild
  beschnitten.

## 30.11.2026 – Website Design und Website modernisieren

- Website Design: Hero nach dem Muster der Situationsseiten, Bildmodul mit
  Laptop-Mockup und Betonstruktur, keine Eyebrow.
- Reihenfolge neu, Ziffern raus, Abschnitte wechseln zwischen eingerückt,
  zweispaltig und rechtsbündig.
- Kundenstimmen im Karussell der Startseite, auf Website-Projekte umsortiert.
- Eigenes Zitat im Personenmodul, in Arame, mittig im Satzspiegel.
- Projektliste zeigt sechs, drei weitere per Knopf.
- „Mehr zum Thema Website" als Knopfreihe mit Pfeil statt zweier Linklisten.
- Website modernisieren nach denselben Regeln, Einstiegsabsätze
  zusammengefasst, Zitatband der Seite bleibt.
- Personenmodul auf den Projektseiten: Rundung nur außen, Korallfläche breiter.
- Mega-Menü: Projektbilder wieder eckig.
- Cache-Buster v=255.

## 29.11.2026 – Zitatmodule, Preisstufen, Aktivierungsflächen

- Zitatmodule nach dem Muster der Personenmodule: quadratisches Porträt,
  farbige Karte darüber, Betonstruktur im unteren Bilddrittel.
- Preisstufen heißen 01 Markenstart, 02 Markenauftritt, 03 Markenumbau, davor
  neu 00 Einzelne Bausteine ab 1.950 €.
- Aktivierungsflächen über dem Footer: Bild im 3:2, maximal 560 Pixel hoch.
- Sprungnavigation der Leistungsseite verdeckt den Header nicht mehr.
- Magazin-Pop-up aus, seitlicher Button bleibt.
- Projekte-Hero eingerückt, Knopf unter der Copy, Umbruch nach „Vision".
- Eyebrows auf Erstgespräch, Leistungen und den fünf Situationsseiten entfernt.
- „Wofür wir stehen": Titel über dem Bild, Kacheln auf einer Linie, gestaffeltes Einfaden.
- Bild- und Videocontainer tragen die Logo-Rundung, Token --radius-media.
- Mega-Menü: Anlässe als klickbare Kacheln statt Listenzeilen.
- Über uns: Linien über den Werte-Bildern und in der Netzwerkliste entfernt.
- Startseite: Hero-Headline ganz in Weiß, Pfeil, Copy und Buttons eingerückt.
- Videomodule: Titel oben, „Video" oben links im Bild, Play-Knopf unten rechts.
- Mega-Menü „Wo wir helfen können“: Relevanz-Spalte raus, fünf Anlässe in drei Spalten.
- Zitatmodule mobil ohne Überlappung, Foto oben, Karte bündig darunter.
- Definitionssatz der zehn Branchenseiten aus dem Hero in die WebPage-description.
- Fließtextbreiten site-weit um rund ein Drittel erhöht, Deckel bei 80 Zeichen.
- Family & Kids: ergobag-Motiv im Hero rechts, Kampagnenmotiv unter den Wurzeln.
- Hochformatige Christian-Porträts in den Aktivierungsflächen gegen das
  querformatige Motiv getauscht, Über uns zeigt Wolfram mit Buch.
- Family & Kids: großes ergobag-Kampagnenmotiv unter „Unsere Wurzeln".
- Aktivierungsfläche: Bild lief über den Parallax-Wrapper aus dem Rahmen bis in
  den Footer. Rahmen schneidet jetzt ab, 3:2 über einen Platzhalter.
- Erstgesprächsseite mobil: Lücke unter den vier Schritten halbiert.
- Mobile Navigation ohne Magazin-Eintrag, „Projekt anfragen" als breiter Knopf.
- Akkordeons klappen weich auf statt hart zu springen.
- Mobiler Breakpoint der Aktivierungsfläche korrigiert, nichts läuft mehr aus
  der Fläche heraus.
- „ca." statt „circa", Praxis-Ticker läuft nach links.
- Leistungs-Hero auf Fensterhöhe, Eyebrow „Schnelleinstieg" raus.
- Passende Projekte auf den Situationsseiten: drei Spalten, Auszeichnung und
  Wisch-Aufbau der Projektkacheln, Bilder einheitlich im 3:2.
- Branchenseiten: Projektteaser im Raster der Projekteseite, 3:2 mit
  Beschreibung und Wisch-Aufbau.
- Lieblings-Zahnarzt-Teaser zeigt das Heromotiv der Projektseite.
- Leistungen: Korallfläche des Schnelleinstiegs im Satzspiegel statt randlos.
- Erstgespräch: vier Schritte neu getextet, Headlines zweizeilig, Copy auf
  einer Linie.
- Leistungen: Betonstruktur läuft aus dem Hero in die Korallfläche hinein und
  kippt an der Boxkante.
- Leistungen: Sprungnavigation markiert den Abschnitt, in dem man steht.
- Über uns: Trennlinie unter dem Hero entfernt.
- Über uns: Eyebrow und Vorspann im Projekt-Fit entfernt, Headline gekürzt.
- Startseite: Phasen-Headline nennt die vier Phasen, Copy rechts entfällt.
- Footer: breite Linie unter dem Schriftzug entfernt.
- Situationsseiten: „Wie wir helfen" als Korallkarten, Trennlinien weg.
- Vier Leistungsseiten: Umfangs- und Dauerhinweis aus dem Hero in den Text.
- Cache-Buster v=254.

## 28.11.2026 – Projektjahre und Korrekturen

- Alle 44 Projektseiten tragen ihr Jahr, sichtbar und als `datePublished`.
- Waldemar Link rund 1.200 statt 620 bis 640 Mitarbeitende, Die
  Haftpflichtkasse 477 statt 431. Beide Quellen in `fakten.yaml` erneuert.
- Zitat von Lena Wilms auf der LINK-Seite.
- Award-Logos im Footer tragen ihren Namen jetzt im Alt-Text.
- Sitemap-`lastmod` aus Git, IndexNow mit 164 URLs angestoßen.
- Cache-Buster v=206.

## 27.11.2026 (abends) – Ergebnis und Stimme nach oben

- Auf allen 44 Projektseiten steht das Ergebnis-Modul an vierter Stelle, die
  33 Kundenzitate direkt danach. Reihenfolge: Hero, Projektüberblick,
  Herausforderung, Ergebnis, Zitat.
- Erstgesprächsseite: Stimmen vor den Fragen, Terminblock sticky daneben,
  neuer Abschnitt „Wer euch gegenübersitzt".
- Neue Klasse `page-head--indent` für die 12 Heroes mit Markenpfeil: Pfeil
  und Copy auf `var(--indent)`, Headline am Satzspiegel.
- Faktenseite gefüllt: Herkunft, Register, Zahlen, Projektgrößen, Märkte,
  Bewertung. Im Footer verlinkt. Organization-Markup um Gründer, Register und
  Service mit Offer erweitert.
- Logoleiste mit 24 Marken auf Family und Kids.
- Podcastfolge als Player auf zwei Seiten und als `PodcastEpisode` im Markup.
- Sortlist-Badge liegt lokal statt über ein Script von sortlist.de.
- Faktenseite zweiter Durchgang: Anschriften, Telefon, E-Mail, neuer
  Abschnitt „Technik und Betrieb" mit den Care-Paketen, Referenzgrößen
  mit Quelle. Ziffern 01 bis 12.
- Personenbereich stapelt mobil Headline, Text, Bild, Video. Die Regel
  für den Klebeeffekt der Ablaufschritte ist auf `.eg-steps + .eg-video`
  begrenzt, sie zog das Video vorher überall nach oben.
- Cache-Buster v=204.

## 27.11.2026 – Organisationsverweis und Änderungsdatum auf allen Seiten

- `tools/webpage-schema.py` ergänzt auf jeder Seite ein WebPage-Objekt, das auf
  Website und Organisation verweist und das Git-Änderungsdatum trägt.
- Das Markup der Preisseite trug noch die alte Antwort und ist korrigiert.

## 27.11.2026 – Projektdauern auf den Leistungs- und Phasenseiten

- Die vier Phasen und vier Leistungsseiten nennen ihre Dauer, jeweils mit einem
  Satz dazu, wovon die Spanne abhängt. 16 Seiten statt einer.
- Das Erstgespräch zeigt im FAQ-Abschnitt nur noch Überschrift und Fragen.

## 27.11.2026 – Coral-Senkrechte raus, Trennlinien im Raster

- Die senkrechte Coral-Linie vor den Kurzantworten ist auf 46 Seiten entfernt.
  Sie gehört nicht zur Gestaltung der Marke.
- Die Trennlinien zwischen Abschnitten liefen randlos über das Fenster. Auf 86
  Seiten enden sie jetzt am Satzspiegel, wie bei `section.sec--line`.

## 27.11.2026 – Preise auf Logoseite, Leistungen und Website-Artikel

- Die Logoseite nennt jetzt 1.950 bis 5.950 Euro netto für eine einzelne
  Logoentwicklung und verweist auf die Preisseite.
- Die Leistungsübersicht hat einen Teaser mit den drei Budgets.
- Der Artikel zur veralteten Website verlinkt auf die Preisseite.

## 27.11.2026 – Preise und Projektdauer

- Die vorhandene Preisseite nennt jetzt drei Projektbeispiele mit Budget und
  Dauer, dazu neun Fragen. Keine neue URL.
- Das Erstgespräch hat einen FAQ-Abschnitt mit 14 Fragen und einer sichtbaren
  Orientierungszeile zu Budget und Dauer.

## 27.11.2026 – Zwei statt drei Ansprechpartner

- Neun Stellen auf acht Branchenseiten sprachen von „uns drei“. Jetzt steht dort
  „uns beiden“, passend zur Über-uns-Seite und zu Christians FAQ-Entwurf.

## 27.11.2026 – Klick im Rezensionsband, Markenpfeile in Fragenlisten

- „Weiterlesen“ und „Zum Projekt“ reagierten auf einen echten Mausklick nicht:
  Das Band fing den Zeiger sofort ein und bekam das Klickereignis. Gezogen wird
  jetzt erst ab sechs Pixeln Bewegung.
- Die eckigen Aufzählungszeichen in den Fragenlisten sind auf 40 Seiten durch
  den Markenpfeil ersetzt.
- Cache-Buster auf `v=189`.

## 27.11.2026 – Projektlink in den Rezensionskarten

- Jede Rezension führt auf ihr Projekt. Der Link sitzt als kleine Coral-Pille
  im Bild, unten links gegenüber der Marke, Text „Zum Projekt“ mit Markenpfeil.
- 36 Links auf 18 Projekte, verteilt auf Startseite, Erstgespräch sowie die
  Standortseiten Hamburg und Frankfurt. Kidsbert und goodBytz haben noch keine
  Case-Seite und bleiben ohne Link.
- Cache-Buster auf `v=188`.

## 27.11.2026 – Rezensionsband, Zitate schließen

- Die aufklappbaren Zitate im Rezensionsband ließen sich nicht zuverlässig
  schließen. Ursache sind die Klone, die das Karussell für den Endlauf anlegt:
  Original und Klon einer Rezension schalteten getrennt.
- `site.js` paart beide über `data-rev-id` und schaltet sie gemeinsam, samt
  Buttontext und `aria-expanded`.
- Betroffen waren Startseite, Erstgespräch sowie die Standortseiten Hamburg und
  Frankfurt. Der Cache-Buster steht jetzt auf `v=187`.

## 13.11.2026 – goSchneider, Kundenstimme

- Die Projektseite goSchneider zeigt die Rezension von Dennis Schneider an
  derselben Stelle wie die übrigen Caseseiten, mit Porträt aus der Werkstatt.
- Der Platzhalter `template#dennis-quote-pending` ist damit aufgelöst.
- Nur `case-goschneider.html`, keine Änderung an `site.css` oder `site.js`.
  Der Cache-Buster bleibt bei `v=186`.

## 06.11.2026 – Startseite, Praxis-Cases

- In den drei Case-Modulen steht der Markenname jetzt im Label über der
  Trennlinie. Die gleichlautende Zeile über der Headline ist entfallen.
- Betroffen sind Nextbed, BGF+ und NOEY; bei NOEY ersetzt der Markenname das
  bisherige Label „Projekt“.
- Nur Text und Struktur in `index.html`, keine Änderung an `site.css` oder
  `site.js`. Der Cache-Buster bleibt bei `v=186`.

## 20.10.2026 – Gesprächsdauer

- Erstgespräch: 45 statt 30 Minuten im Einführungstext, passend zur öffentlich buchbaren Calendly-Terminart. Die Zeitangabe auf der Erstgesprächsseite ist damit konsistent mit dem 45-Minuten-Termin in Calendly.
- Validierung: technischer Preflight und SEO-Gauntlet für 164 Seiten ohne Befund; `git diff --check` erfolgreich.

## Aktualisierung · 19.10.2026

- Die Leistungsseite „Website modernisieren“ zeigt direkt unter Abschnitt 01
  eine Website-Projektsektion im bestehenden Referenzstil. Enthalten sind
  CA’N SORT, medium Architekten, BGF+ Architekten, MDB Finance, LINK Karriere
  und goSchneider mit den vorhandenen Screencasts, Postern, Kurztexten und
  externen Projektlinks.
- Reveal, dezentes Parallax, Hoverzoom, Lazy-Autoplay mit halbem Tempo sowie
  die vorhandenen 3/2/1-Spalten-Breakpoints werden unverändert übernommen.
- Die drei Entscheidungskarten unter „Die richtige Eingriffstiefe“ verwenden
  die Coral-Fläche und dunklen Trennlinien der Leistungsübersicht. Die äußere
  Kontur entfällt; sichtbar bleiben nur die Linien zwischen den Karten.

## Aktualisierung · 13.10.2026

- Christians Porträt auf „Über uns“ wurde durch das neue Shootingmotiv
  `christian_rosenberger5` ersetzt.
- Drei der fünf Situationsseiten verwenden in ihrem abschließenden
  Anfrage-Modul neue Christian-Motive (`14`, `15` und `17`) mit einem je Motiv
  gesetzten Bildfokus. Zwei Situationsseiten behalten bewusst das bisherige
  Teamfoto, damit die wiederkehrenden Module nicht vollständig gleich wirken.
- Das Magazin-Pop-up einschließlich des seitlichen Desktop-Tabs initialisiert
  ausschließlich auf der Startseite. Auf allen Unterseiten führt der
  Magazin-Eintrag im mobilen Menü direkt zum E-Paper.
- Die Home-Hero-Headline berücksichtigt neben der Viewport-Breite auch die
  verfügbare Höhe. Dadurch bleibt auf flacheren MacBook-Pro-Browserfenstern
  ein stabiler Abstand zum Header erhalten; hohe Desktop- und Mobile-Layouts
  bleiben unverändert.
- Die Anfrage-Module verwenden im Kopf ein 12-Spalten-Raster: Eyebrow und
  Headline beginnen auf Desktop jeweils eine Rasterspalte weiter innen. Mobile
  bleibt die bündige einspaltige Anordnung erhalten. Das Home-Modul verwendet
  nun ebenfalls Christians Shootingmotiv `15`. Globaler Cache-Buster: `v=184`.

## Aktualisierung · 04.10.2026

- PARQ Energy wurde aus den fachlichen Projektlisten der Leistungsseiten
  „Website Design“ und „Website Konzept“ entfernt. Die übrigen
  Website-Referenzen und das globale Projektmenü bleiben unverändert.
- Clarity-basierter Conversion-Pass für die zentralen SEA- und Anfragepfade:
  Die Einstiegsseiten „Branding- & Designagentur Hamburg“ und „Website Design“
  führen im Hero klarer zu ihren bestehenden Projektsektionen und zur
  Projekt-Einordnung. Die vorhandenen Projektbereiche bleiben dabei bewusst
  die einzigen Case-Strecken der Seiten. Auf Branding Hamburg folgt auf den
  Hero direkt Abschnitt 01; die vollständige Projektliste bleibt danach
  erhalten.
- Die Leistungsübersicht ist kompakter: Pro Phase bleiben fünf direkte
  Leistungseinstiege sichtbar, weitere Einträge lassen sich vollständig
  aufklappen. Der Projekt-Einordnungs-CTA steht bereits nach Phase 01.
- Die Erstgespräch-Seite formuliert den Einstieg kompakt und bietet „Freie
  Termine ansehen“, „Projekt per E-Mail schildern“ und Telefon als direkt
  erreichbare Kontaktwege an. Zusätzliche Vertrauens-Badges wurden nach Review
  bewusst wieder entfernt.
- Das Magazin-Pop-up unterbricht weder bezahlte Sitzungen noch die
  Erstgespräch-Seite automatisch. Der manuelle Magazin-Einstieg im mobilen
  Menü bleibt erhalten.
- Clarity-Custom-Events bilden Landingpage-Aufruf, Projektinteresse,
  Erstgespräch-Aufruf sowie Calendly-, E-Mail- und Telefon-Klicks ab. Events
  werden erst nach Statistik-Einwilligung gesendet. Im Clarity-Projekt
  „Website CONCRETE“ sind zusätzlich die URL-Trichter „SEA Branding zu
  Erstgespräch“ und „SEA Website Design zu Erstgespräch“ angelegt. Globaler
  Cache-Buster: `v=182`.

## Aktualisierung · 01.10.2026

- Im System360-Case wurde das Visitenkartenmotiv durch das aktualisierte Mockup
  mit den neuen Unternehmens- und Kontaktdaten ersetzt. Das Asset liegt
  weboptimiert als WebP in unverändertem Seitenverhältnis vor.

## Aktualisierung · 28.09.2026

- Das abschließende Anfrage-Modul bietet jetzt auf allen betroffenen Seiten
  neben „Projekt anfragen“ auch den direkten CTA „E-Mail schreiben“ an
  `hallo@concrete-designs.de`.
- Die Headline-Laufbreite des abschließenden Anfrage-Moduls ist zentral enger
  gefasst. „Was verändert sich gerade bei euch?“ bleibt dadurch auf allen
  betroffenen Seiten stabil als Dreizeiler gesetzt.
- Das Home-Intro läuft nur beim ersten Einstieg einer Browser-Sitzung. Wer von
  einer Unterseite über das Logo zur Startseite zurückkehrt, sieht sofort den
  fertigen Hero statt eines erneut startenden Preloaders.
- Im Homepage-Hero steht neben „Projekt anfragen“ jetzt der direkte CTA
  „E-Mail schreiben“ mit Verlinkung auf `hallo@concrete-designs.de`.
- Die alternativen Kontaktwege auf der Erstgespräch-Seite sind eindeutiger als
  „Telefon: 040 36024481“ und „Per E-Mail kontaktieren“ beschriftet.

## Aktualisierung · 26.09.2026

- Der CONCRETE-Schriftzug im Hero-Preloader zeigt keine Betonstruktur mehr,
  sondern nur noch die flächige Wortmarke in den jeweiligen Farbframes.
  Globaler Cache-Buster: `v=180`.
- Das CONCRETE Brandbuilding Magazin ist als Lead-Magnet auf allen 164 Seiten
  eingebunden. Das Pop-up (Heft-Animation, „11 B2B-Situationen. 11 Wege, sie
  zu lösen.“, Zitat Wolfram Stratmann) wird als eigenständiges Script von
  `/magazin/embed/magazin-popup.js` direkt nach
  `consent-v10.js` geladen und läuft gekapselt im Shadow DOM, ohne Einfluss auf
  `site.css`.
- Auslöser: einmal pro Website-Besuch, sobald die dritte Section unterhalb des
  Heroes ins Bild kommt (auf Seiten ohne Hero ab 45 % Scrolltiefe). Solange das
  Consent-Modal offen ist, wartet das Pop-up. Nicht auf Kontakt, Datenschutz
  und Impressum.
- Nach dem Schließen bleibt am Desktop ein schmaler Magazin-Button am rechten
  Browserrand (nur Cover im Paper-Rahmen, bei Hover fährt der Text in Coral
  heraus, ✕ blendet ihn für den Besuch aus). Mobil entfällt der Button; das
  Magazin steht stattdessen im Burger-Menü unter „Projekt anfragen“
  (`.mobile-nav__mag`, öffnet über `data-cbm-open` das Pop-up).
- Das E-Paper ist frei lesbar. PDF-Download und Versand der Druckausgabe fragen
  Ansprechpartner, Unternehmen, E-Mail und „Wo steht ihr gerade?“ ab; die
  Einträge landen im Google Sheet „CONCRETE Magazin – Leads“ (Apps-Script-
  Web-App, Code unter `docs/magazin/apps-script.gs`).
- Globaler Cache-Buster für `site.css`/`site.js` auf Version 179 angehoben.
- Das E-Paper ist aus dem separaten Vercel-Projekt ins Repo umgezogen und läuft
  jetzt unter `concrete-designs.de/magazin` (Ordner `magazin/`). Pop-up-Script,
  mobiler Menü-CTA und Download-PDF verweisen auf die eigene Domain.

## Aktualisierung · 25.09.2026

- Der Projekt-Einordnungs-CTA der Leistungsübersicht wurde kompakt neu
  ausbalanciert: Coral- und Bildfläche starten bündig an der Ziffernspalte,
  laufen rechts bis zum Viewportrand und sind gegenüber der bisherigen Fassung
  deutlich niedriger. Die Copy liegt vollständig auf Coral; die Headline steht
  am Desktop kontrolliert als Zweizeiler.
- Die Kapitelstruktur aller 13 Wissensartikel ist jetzt dreistufig aufgebaut:
  links die Inhaltsnavigation, mittig eine eigene schmale Ziffernspur und
  rechts der eigentliche Artikel. Kapitelnummer und Überschrift stehen auf
  derselben Oberkante; auf kleinen Smartphones wechselt die Darstellung wieder
  in die platzsparende gestapelte Reihenfolge.
- Die Hero-Motive der zehn reaktivierten Wissensartikel besitzen jetzt
  bildindividuelle Fokuspunkte für Desktop und Mobil. Motive wie die Drohne im
  Early-Adopter-Artikel und das Porträt im Diversitätsartikel bleiben damit
  auch im sehr breiten Archiv-Crop vollständig im relevanten Bildausschnitt.
- Die reaktivierten Wissensartikel wurden vollständig auf unvollständige
  Altinhalte geprüft: leere Quellenblöcke entfernt, angekündigte Verweise in
  echte Links umgewandelt, doppelte Kapitelnummern bereinigt und fehlende
  Hauptabschnitte in der Inhaltsnavigation ergänzt. Die Lesespalte reicht nun
  bis an die rechte Gridkante; Links im Fließtext sind klar erkennbar.
- Der technische Preflight erkennt künftig leere Quellenüberschriften und
  angekündigte, aber nicht verlinkte „folgende Links“ als Fehler.
- Die zehn reaktivierten Altartikel verwenden ein kompakteres, asymmetrisches
  Hero-Bildraster: linke Kante am Content-Grid, rechte Kante am Browserrand und
  eine kontrollierte Maximalhöhe. Im Logo-Kosten-Artikel ersetzt das
  vorgegebene CONCRETE-Workshopfoto das zuvor fachlich unpassende Personenfoto.
- Die zehn reaktivierten Wissensartikel folgen jetzt einem einheitlichen,
  redaktionell klaren Hero-Prinzip: kurze Headline, prägnante Kernaussage und
  eine kompakte Einordnung statt doppelter oder konkurrierender Langtexte.
  Titelmaß, Spaltenbalance und vertikale Abstände wurden im gemeinsamen
  Artikel-Stylesheet für Desktop und Mobil nachgeschärft.
- Neun veraltete WordPress-Redirects entfernt, die bereits wiederhergestellte
  Wissensartikel trotz eigener HTML-Datei, Canonical und Sitemap-Eintrag auf
  Leistungsseiten oder den Wissenshub umgeleitet hatten.
- Die zehn Wissenslinks im Footer führen damit auf ihre jeweiligen
  Einzelartikel. Jeder Artikel führt im Modul „Weiterdenken“ auf die fachlich
  passende Leistungsseite. Der SEO-Gauntlet verhindert künftig
  Redirect-Quellen, für die gleichzeitig eine lokale, indexierbare Seite
  existiert.

## Aktualisierung · 24.09.2026

- Typografischer Detailseiten-Pass: Auf allen 30 Leistungsdetailseiten nutzen
  Abschnittsüberschriften jetzt die verfügbare Inhaltsspalte und umbrechen
  ausgewogen statt durch eine feste `22ch`-Grenze. Die beiden Überschriften
  „Icon- und Illustration-Sets“ und „Illustrations- & Icon-Projekte“ bleiben
  am Desktop einzeilig.
- Wissen/FAQ feinjustiert: mehr vertikaler Abstand in „Aktuell im Wissen“, eine
  breitere FAQ-Titelspalte und ein kontrollierter Umbruch für „Zusammenarbeit &
  Kosten“. Cluster-Stylesheet auf Version 5 aktualisiert; 320- und
  390-Pixel-Prüfung ohne horizontalen Überlauf, Preflight und SEO-Gauntlet mit
  164 Seiten ohne Befunde.
- Footer-CTA „Projekt anfragen“ in der Agenturspalte websiteweit als klarer
  Coral-Button hervorgehoben. Globale CSS-/JS-Cacheversion synchronisiert;
  die neue Sitemap umfasst weiterhin 164 indexierbare URLs.
- Live-Sitemap und Search Console am 24.09.2026 abgeglichen: Die öffentlich
  erreichbare Sitemap enthält alle 164 URLs. Google führt die Einreichung als
  erfolgreich, hat sie zuletzt am 23.09. gelesen und weist aktuell noch 136
  erkannte Seiten aus; neue Clusterseiten sind daher noch nicht verarbeitet.
- Leistungsseite „Website modernisieren“ gestalterisch finalisiert: dekoratives
  Hero-Signal entfernt, die drei Eingriffstiefen typografisch sauber
  ausgerichtet und das zentrale Statement als systemkonformes Quote-Modul mit
  dunkler Fläche und versetzter Coral-Betontextur umgesetzt.
- Mobile Darstellung des neuen Website-Modernisierungs-Clusters nachgeschärft:
  Grid-Kinder, lange Überschriften, Inhaltsnavigation, Tabellen und Karten
  bleiben auch auf schmalen Smartphones innerhalb des Viewports.
- Projekt-Referenzmodule auf sämtlichen Leistungsdetailseiten auf höchstens fünf
  inhaltlich priorisierte Cases reduziert. Der technische Preflight sichert
  diese Obergrenze künftig als feste Qualitätsregel ab.
- Neue Leistungsseite „Website modernisieren“ mit drei vertiefenden
  Wissensartikeln und 15 eigenständigen FAQ-Seiten umgesetzt. Leistungs-,
  Wissens-, Phasen- und Footer-Navigation sowie relevante interne Querverweise
  bilden jetzt einen zusammenhängenden Modernisierungs-Cluster.
- Sitemap auf 164 indexierbare Seiten erweitert; technischer Preflight und
  SEO-Gauntlet bleiben ohne Befunde.
- Projektlinks repariert: vorhandene Case-Logos auf der Startseite sind
  vollständig verlinkt und normale Klicks in allen „Weitere Projekte“-Bändern
  funktionieren wieder neben der Drag-Geste.
- Good-Humor-Projektstimme verwendet Heike Lutzers aktuelles Teamfoto und ihre
  aktuelle Funktionsbezeichnung von der offiziellen Banijay-Germany-Website.
- Zehn Wissensartikel aus dem früheren WordPress-Bestand vollständig in das
  aktuelle Magazinlayout übertragen. Eigene Canonicals, Metadaten,
  Inhaltsnavigation und Originalmotive ergänzt.
- Sämtliche Wissenslinks im globalen Footer führen jetzt auf die jeweiligen
  Artikel statt pauschal auf die Wissensübersicht. „Alle FAQs“ ist als
  gefetteter Pfeillink analog zu „Alle Branchen“ ausgezeichnet.
- Vorherige Ausbaustufe der Sitemap: 145 indexierbare Seiten; technischer
  Preflight und SEO-Gauntlet ohne Befunde.

## Aktualisierung · 18.09.2026

- Insgesamt 189 Referenzen auf 20 Leistungsdetailseiten ergänzt (187 Case-Referenzen plus zwei PARQ-Website-Referenzen). PARQ-Galerievideo vollständig im nativen 16:9-Container ohne seitlichen Beschnitt.

- 30 Leistungsdetailseiten gegen die expliziten Leistungslinks der Cases abgeglichen. 187 fehlende Projektreferenzen auf 18 Seiten ergänzt, darunter sechs Naming-Cases inklusive the moc. Bestehende kuratierte Referenzen bleiben erhalten.
- PARQ-Website-Screencast zusätzlich in Website Design und Website Konzept integriert; Hero-Motive für alle anderen Referenzen. Offene Leistungen ohne belegten Case sind im [Referenzabgleich](docs/LEISTUNGSREFERENZEN-2026-09-18.md) dokumentiert.
- Gauntlet erneut fehlerfrei: technische und SEO-Prüfung für 136 Seiten, erneuter Zuordnungsabgleich sowie Desktop-/Mobilkontrolle des neuen Referenzrasters.

## Aktueller Stand · 17.09.2026

- PARQ-Website-Screencast im Galerie-Raster mit nativem 16:9-Seitenverhältnis und ohne seitlichen Beschnitt.

- Finale Sitemap live veröffentlicht und in Google Search Console erneut erfolgreich eingereicht. GA4/GTM decken neue Cases über das bestehende All-Pages-Tracking ab. Messwerte und offene Medienoptimierungen: [Performance- und Indexierungsbericht](docs/PERFORMANCE-INDEXIERUNG-2026-09-17.md).

- Sitemap mit 136 kanonischen, indexierbaren URLs und Änderungsdaten aus Git final abgeglichen. Vollständiger Live-Crawl: 136 HTTP-200-Seiten ohne Canonical- oder Indexierungsfehler. Performance-Messungen auf sechs Seitentypen, jeweils Mobil und Desktop, dokumentieren weiteren Optimierungsbedarf auf der Startseite.

- Hoodie-Mockup aus der PARQ-Energy-Galerie entfernt.

- PARQ-Galerie finalisiert: Sonnenaufgang als Hero, Screencast kompakt im Raster ab Sekunde 2, Messewand und Briefpapier weiter unten sowie getrennte Bauzaun-Motive. Technische Preflight- und SEO-Prüfung bleiben ohne Befunde.

- Der medium-Website-Screencast ist auf 38,5 MB komprimiert und bleibt damit unter GitHubs empfohlener 50-MB-Grenze; Auflösung, Format und Laufzeit bleiben unverändert.


- PARQ-Galerie verfeinert: Styleguide-Slider laufen automatisch als seitlicher Bildwechsel ohne sichtbare Steuerung; der Website-Screencast steht kompakt rechts unter dem großen Galerie-Einstieg.


- Website-Screencasts erneut mit den aktuellen Dateien ausgetauscht: PARQ Energy, System 360, medium, LINK, BGF+, NOEY, Conlivo, Banijay, MDB Finance, CA’N SORT und goSchneider. Alle bestehenden Case- und Leistungsdetail-Verwendungen zeigen weiterhin dieselben Poster und Lazy-Loading-Pfade.


- Neuer PARQ-Energy-Case auf Position 4: Solarpark-Projektentwicklung als Vertrauensaufgabe, mit gelieferten Mockups, vier rotierenden Styleguide-Gruppen und Website-Screencast ab Sekunde 2. In passende „Weitere Projekte“-Karussells, Projektmenü und Leistungsreferenzen integriert; Preflight und SEO für 136 Seiten ohne Befunde.


- Unter dem Strategie-Slider startet die Haftpflichtkasse-Galerie mit dem
  großen „Gemeinsam in Bewegung“-Schwarmmotiv; Mitarbeiter-Kit im Bildraster.

- Haftpflichtkasse: manuelles Strategie-Folienkarussell vor der Bildgalerie
  (09, 10, 18, 21, 31, 38), mit Einordnung, Swipe und Vergrößerung.

- Haftpflichtkasse-Galerie ohne separates Logo; Bewegungskreisel und
  Schwarm-Pfeilschild gemeinsam in einem Bildcontainer.

- Haftpflichtkasse verwendet das blaue Fischschwarm-Motiv als Hero und in allen
  Projektteasern. Kommunikationsstrategie ist zweizeilig ohne Spaltenkollision.

- Haftpflichtkasse steht in den Projekt-Mega-Menüs an letzter Stelle;
  die Reihenfolge der Projektübersicht bleibt unverändert.

- Neuer Haftpflichtkasse-Case aus Christians Briefing, im bestehenden
  Case-Raster mit gelieferten Bildmotiven, Fischschwarm als Hero,
  Schwarmmotiv als Galerie-Einstieg und Ergebnisvergleich. Keine
  ungelieferte Projektstimme ergänzt. LINK auf Position 4, Haftpflichtkasse
  auf Position 7; globale Karussells und passende Leistungsreferenzen ergänzt.
  Finance-Branchenauswahl ergänzt; Desktop/Tablet/Mobil, 43 Karussells und
  technische/SEO-Prüfungen für 135 Seiten ohne Befunde.

- LINK ORTHO auf Position 7 der Projektliste (oberes Drittel). Konkrete
  Referenzen für Employer Branding, Mitarbeiterbefragungen, Kommunikationsstrategie,
  internes Rollout und Markenverständnis ergänzt. Christians vorhandenes
  LINK-Beispiel auf Interne Kommunikation & Change-Kommunikation direkt verlinkt;
  Recruiting-/B2B-Verknüpfungen und alle Case-Karussells berücksichtigt.
  Desktop/Mobil sowie 42 Karussells geprüft; Preflight und SEO ohne Befunde.

- Neuer LINK-ORTHO-Case aus dem freigegebenen Google-Dokument, mit unveränderter
  NextBed/NOEY-Formatierung. „Hero LINK“ als Hero, alle 41 gelieferten Bilddateien
  aufgenommen (13 Icons in einer Gesamtübersicht), aktueller Karriere-Screencast
  und Christians persönliche Stimme unter dem Relevanzmodul. Responsive WebP-
  Medien; Projektübersicht, Mega-Menü, Karussells und passende Referenzen ergänzt.
  Desktop, Tablet, Mobil und Videowiedergabe geprüft; technischer Preflight
  und SEO-Prüfung für alle 134 Seiten ohne Befunde.

- 55 Projektteaser auf elf Leistungsdetailseiten verwenden die jeweiligen
  Case-Heromotive samt Original-Seitenverhältnis. Website Design und
  Website-Konzept behalten ihre Website-Screencasts als bewusste Ausnahme.

- goSchneider erscheint auch in der Wiederholungsreihe aller „Weitere Projekte“-
  Karussells. Beide Reihen haben dieselbe Projektfolge für einen nahtlosen
  Endloslauf; der eigene Case bleibt auf der goSchneider-Seite ausgespart.

- Persönliche Projektstimmen stehen einheitlich unter Relevanztext und CTA,
  vor „Weitere Projekte“. Reihenfolge bei medium, BGF+ und Wackelzahn korrigiert;
  alle Case-Seiten mit vorhandener persönlicher Stimme geprüft.

- Preloader-Wortmarke mit einer einzigen durchgehenden HD-Betontextur über
  die gesamte Glyphen-Malfläche, ohne wiederholte Kacheln oder sichtbare Nähte.

- Alle 29 Leistungsdetailseiten verwenden für Sektionstrenner die gemeinsame
  `sec--line`-Regel von „Über uns“: Linien nur innerhalb der Content-Gridbreite,
  mit responsiven Außenabständen. Zitatband und anschließende Einordnung
  behalten ihre bewusst linienlose Gestaltung.

- Website-Screencasts auf den Cases BGF+, CA’N SORT, Conlivo, MDB Finance,
  medium und System 360 durch die heutigen Aufnahmen ersetzt, mit passenden
  Postern und Originaltempo. Je Case ein vollständiger Durchlauf statt
  doppelter alter Ausschnitte; goSchneider und NextBed unverändert.

- Alle 13 Leistungsdetail-Referenzmodule zeigen die Branche unter dem
  Projekttitel, konsistent zur Projektübersicht; Website-Teaser mit kürzerer Copy.
- Persönliche Stimmen aus dem WordPress-Export bei CA’N SORT und Little Big
  Pasta ergänzt, mit Wolfram statt Daniel und Wolframs Porträt. NOEY ebenfalls
  korrekt Wolfram zugeordnet; bei CA’N SORT zusätzlich Julias Fotografie-Stimme.

- Poodlewohl: neues 5120 × 2880-Motiv „Ein Rudel. Eine Familie.“ vollständig
  ohne 74-vh-Beschnitt, responsive WebP-Fassungen für 1280, 2560 und 5120 Pixel.

- Preloader-Textur: Malfläche unterhalb des Arame-Zeilenkastens erweitert;
  kein glatter Streifen mehr an der unteren Glyphenkante. Größe, Position
  und Frame-Farblogik unverändert, Desktop und Mobil geprüft.

- Website Design und Website-Konzept: neue Aufnahmen aus „Desktop/neue videos“
  für NOEY, CA’N SORT, MDB und LINK; ergänzt um BGF+, Conlivo und medium.
  Beide Listen zeigen neun Websites. goSchneider und System 360 unverändert;
  neue H.264-Faststart-Dateien in 1280 × 720, WebP-Poster und Lazy-Autoplay.

- Preloader: deckungsgleiche Schrift-/Textur-Metrik, Beton bis zum Ausblenden;
  bei jedem Bildframe eine andere Farbe aus Weiß, Off-White, Coral, Soft Coral
  und Dunkelgrau, kontrastabhängig und synchron; NextBed ohne Dunkelgrau. Leichte
  Transparenz statt kontrastschwachem Multiply, erste Sequenz unverändert weiß.

- Website-Teaser auf Website Design und Website-Konzept öffnen direkt die
  jeweilige Kundenwebsite in einem neuen Tab statt der internen Case-Seite.

- Kundenstimmen: dezente weiße Markenlogos rechts unten innerhalb der
  Kundenbilder, in allen vier Karussells und den 32 Case-Kundenstimmen.
  CA’N SORT verwendet bis zur weißen Cutout-Fassung das farbige Original-Logo.
  Auch LINK bleibt in den Originalfarben, ohne Weißfilter.
- Footer bereinigt: versehentliche goSchneider-Logos nach dem HTML-Ende
  entfernt, ausgelagerten CSS-Code auf zwei Situationsseiten korrekt eingeordnet.
  Technical Preflight erkennt jetzt Inhalte nach dem schließenden HTML-Tag.
- Preloader: erste Sequenz mit normaler weißer ARAME-Wortmarke.
  Jeder Bildwechsel erhält synchron einen harten Coral-/Weiß-Farbwechsel;
  Schwarz bleibt optional auf das helle NextBed-Motiv beschränkt.
  Dezente HD-Betontextur separat innerhalb der Glyphen, über der soliden Füllung;
  keine Schriftwechsel; 1600px-Textur auf maximal 500 CSS-px, auch für 3×-Displays
  ohne Hochskalierung, mit stärker sichtbaren feinen Details.
- Leistungs-Referenzlisten übernehmen den Bild-Hover der Projektliste
  (1,05-facher Zoom, gleiche Übergangskurve) und verwenden den Markenpfeil
  aus `assets/arrow.svg` statt diagonaler Pfeile. Container-Parallax bleibt erhalten.
- Hero-Preloader: ursprüngliche ARAME-Wortmarke in allen Frames unverändert;
  zusätzliche Intro-Schriften werden nicht mehr geladen.

- Leistungs-Referenzlisten: Parallax am gesamten Teasercontainer; Bild, Titel
  und Copy scrollen gemeinsam. Touch/Mobile und reduzierte Bewegung bleiben
  ohne Parallax. Verbindlich in AGENTS festgehalten.
- Alle bestehenden Leistungs-Referenzlisten zeigen mindestens fünf Projekte:
  elf visuelle Leistungen je fünf, Website Design und Website-Konzept je sechs.
  Neue Motive als responsive WebPs; Motion Design mit fünf echten Animationen.
- Corporate-Design-Referenzen verwenden die tatsächlichen Case-Hero-Motive
  von goSchneider, NOEY und NextBed, als responsive 480/960px-WebPs.
- Sektion 01 der Leistungsdetailseiten folgt Website Design: echte
  Aufzählungen mit Pfeilen, Trennlinien und fett gesetzten Leitbegriffen;
  Einleitung/Abschluss als Fließtext. Erklärende Langtexte mit gezielten
  Hervorhebungen statt künstlicher Aufzählungen. Vorlage in AGENTS festgehalten.
- Leistungs-Referenzlisten jetzt ohne zusätzliche Markenlogos; Noveltea zeigt
  auf Packaging das Rum-Tea-Motiv mit Shaker statt der isolierten Whisky-Flasche.
- Zwölf visuelle Leistungsdetailseiten zeigen direkt nach Sektion 01 passende
  Projektreferenzen im bestehenden Dreier-Masonry mit ARAME,
  Reveal und Parallax. Motive zeigen die jeweilige Leistung; responsive,
  lazy geladene WebPs statt allgemeiner Case-Heros.
- Website-Konzept übernimmt die sechs Website-Design-Referenzen inklusive
  Scroll-Videos mit halbem Tempo. Motion Design zeigt echte Logo-Animationen.
- Nachprüfung zur ADSUITS-Sprachnachricht: direkte Option „Alle akzeptieren“
  zusätzlich im Einstellungsdialog ergänzt. Dort bleiben „Nur notwendige“
  und „Auswahl speichern“ für individuelle Kategorien verfügbar.
  Auswahl und Zeitstempel bleiben in Local Storage / Kompatibilitätscookie;
  gespeicherte Entscheidungen werden nicht zurückgesetzt. Keine GTM-Änderung.
  GTM-Prüfung und Veröffentlichung künftig nicht parallel bearbeiten.
- Consent-Gauntlet: 17 Szenariogruppen bestanden, einschließlich Erst- und
  Wiederbesuch, Zeitstempel, Cookie-Fallback und Widerruf. Technischer
  Preflight und SEO-Gauntlet: jeweils 133 Seiten, 0 Befunde. Die Ausführung
  externer GTM-Tags bleibt eine separate Live-Abnahme durch ADSUITS.
- Dennis-Preloaderbild: fehlerhafte 400px-Teaser-Satzbreite durch viewport-
  und Cover-gerechte Bildauswahl ersetzt; zusätzliche 3840px-WebP-Fassung
  aus dem Original für große und hochauflösende Displays.
- Dennis-Bildauswahl auf großem Bildschirm und mobil geprüft;
  technischer Preflight und SEO-Gauntlet: 133 Seiten, 0 Befunde.
- Alle sechs Website-Referenzen mit kleinen Original-Markenlogos unter dem Video;
  vier SVGs, zwei verkleinerte WebPs, lazy geladen ohne zusätzliche Namensansage.
- Website-Referenzen laufen mit halbem Tempo im dreispaltigen Masonry;
  bis 1000px zwei Spalten, bis 540px eine. Case-Videos unverändert.
- Referenzliste auf Desktop, Tablet und Mobile geprüft: 3/2/1 Spalten,
  alle sechs Logos geladen, Video-Tempo 0,5 und kein horizontaler Überlauf.
- Website-Projektunterschriften folgen der Projektliste: ARAME-Titel
  (18–22px, bold, Zeilenhöhe 1), 12px Bildabstand und bestehende Kurzcopy.
- Website-Projekte um MDB Finance, LINK Karriere und System 360 erweitert;
  sechs optimierte Scroll-Videos im bestehenden Masonry-/Motion-Format.
  LINK vorerst ohne Case-Link, da keine Projektseite im Bestand vorhanden ist.
- Leistungsdetailseiten: breitere Copy-Satzbreiten (Body 72ch, FAQ 76ch,
  Intro 58ch) und `text-wrap:pretty` gegen einzelne Schlusswörter.
  Mobile Satzbreiten bleiben durch das vorhandene Raster begrenzt.
- Website Design: Phasen-Einordnung vor den Projektbeispielen; Leistungsaspekte
  mit fett gesetzten Begriffen und Pfeil-Bullets. FAQ ebenfalls mit Pfeilen
  statt Quadraten, im vorhandenen Listenstil.
- Fließtext und FAQ-Listen auf allen 30 Leistungsdetailseiten verwenden wie
  die Leistungsübersicht `var(--ink)`; sekundäre Teaser-Metadaten bleiben grau.
- `website-design` zeigt nach der Phasen-Einordnung die neue Section
  „Website-Projekte“ mit sechs Referenzen: Teaser im
  bestehenden Listenstil, dreispaltiges Masonry mit unterschiedlichen Medienhöhen,
  Reveal und dezentes Parallax. Mobil einspaltig; reduzierte Bewegung berücksichtigt.
  Gelieferte Scroll-Videos als 1280-px-H.264-Fassung mit Faststart, WebP-Postern
  und Lazy-Autoplay, stumm im Loop ohne Steuerung.
- goSchneider-Webperformance: responsive WebP-Varianten (480/960/1600 px)
  per `srcset`/`sizes` in Case und allen Root-Teasern; Originalgrößen bleiben
  für große Ansichten erhalten. Drei Gallery-Videos laden erst in Sichtnähe
  über die bestehende Lazy-Autoplay-Logik; Regenbogen-Poster jetzt als WebP.
- FinaPlus-Motiv in der Startseiten-Hero-Bildserie durch Dennis Schneider
  am Arbeitstisch (`GoSchneider18.jpg`) ersetzt; Timing und Schriftfolge bleiben.
- Consent-Beschriftungen vereinheitlicht: „Alle akzeptieren“, „Nur notwendige“
  und „Einstellungen“ auf der ersten Ebene; „Auswahl speichern“ nur im
  Einstellungsdialog. „Nur notwendige“ ersetzt dort ebenfalls „Alle ablehnen“.
  Kategorien, gespeicherte Auswahl, Darstellung und Tracker-Freigaben unverändert.
- Alle zwölf Leistungseinträge im goSchneider-Projektüberblick sind mit den
  passenden Leistungsseiten verlinkt, im bestehenden Case-Linkstil.
- Hero–Headline-Abstand auf allen 41 Projektseiten global verdoppelt:
  Desktop `clamp(56px,8vw,112px)`, mobil `clamp(64px,18vw,112px)`.
  Aktuelle Case-Cache-Version: `v=177`.
- Responsive Browserprüfung mit NextBed, NOEY und goSchneider bestanden;
  technischer Preflight und SEO-Gauntlet: 133 Seiten, jeweils 0 Befunde.
- Alte Good-Humor-Adresse `/brandbuilding-good-humor` dauerhaft auf
  `/case-good-humor` weiterleiten (Vercel 308). Die vorhandene Weiterleitung
  von `/good-humor` bleibt erhalten. Die neue Case-URL bleibt kanonisch und
  in der Sitemap; keine pauschale `/brandbuilding-*`-Regel.
- Redirect in `vercel.json` und `tools/redirects.json` synchron hinterlegt;
  README und Changelog dokumentieren die Nachpflege der historischen GSC-URL.

- Remote-Stand zur Consent-/GTM-Vorbereitung integriert; die beiden neuen
  Seiten verwenden ebenfalls `consent-v10.js`. Case-Cache jetzt `v=177`, übrige Seiten
  `v=174`; gemeinsame Abschlussprüfungen ohne Befund.
- Großes Gallery-Intro bei goSchneider auf `GoSchneider80.jpg` (Einlage in den
  Händen) ausgetauscht; Projekt-Hero und zugehörige Teaser bleiben unverändert.

- Shootingmotiv `GoSchneider91.jpg` als optimiertes Hochformat zur Passform
  der Einlage im Schuh in der goSchneider-Gallery ergänzt.
- Technischer Preflight und SEO-Gauntlet nach den letzten Gallery-Änderungen:
  jeweils 133 Seiten, keine Befunde.

- goSchneider als 41. Projektseite ergänzt: vollständige Case-Copy vor dem
  großen Introbild, gemischte Case-Gallery mit Branding, Packaging, Einlagen,
  Werkstattfotos, Markenfigur-Videos und vier Regenbogen-Loops ohne weißen Fade.
- Website-Präsentation mit der gelieferten `goschneider-scroll.mp4` (29,63 s),
  stumm im Loop ohne Controls, weit oben in der Gallery. Christian-Perspektive
  unten; Dennis-Kundenquote bleibt bis zur Lieferung ausgeblendet.
- Alle 178 goSchneider-Bildteaser verwenden das Projekt-Hero. Elf persönliche
  Stimmen nutzen die gemeinsame NextBed-Formatierung; goSchneider-Relevanz mit
  Originalpfeil und NOEY-/NextBed-Raster angeglichen.
- Gemeinsames Case-Mosaic gegen bildgetriebene Höhen und Rasterlücken stabilisiert;
  Herausforderung-Headlines verbreitert. Case-Asset-Version: `v=176`.
- Leistungsseite `interne-kommunikation-change-kommunikation.html` vorbereitet;
  LINK- und Haftpflichtkasse-Cases stehen weiterhin aus. Der vollständige
  Arbeitsstand wird auf ausdrücklichen Wunsch zu Git übertragen.
- Verbindliches Regelwerk für neue Cases:
  [CASE-FORMATIERUNGSREGELN](docs/CASE-FORMATIERUNGSREGELN.md), im Root über
  `AGENTS.md` verpflichtend verankert. Bestehende Formatierungen 1:1 übernehmen,
  keine eigenständige Neuinterpretation beim Duplizieren.
- Ältere Einträge unten dokumentieren historische Stände und Cache-Versionen.

## Aktueller Produktionsstand · 16.09.2026

- Consent-Vorbereitung für ADSUITS: zentriertes CONCRETE-Modal mit dunkelgrauem
  Hintergrund und gleichwertigen Buttons „Alle akzeptieren“ / „Alle ablehnen“.
  Auf der Startseite erscheint es 200 ms nach der kurzen Hero-Reel-Sequenz,
  unabhängig vom folgenden Video-Loop; Sicherheitsfallback nach 8 Sekunden.
  Direkte Unterseiten zeigen es ohne Hero-Wartezeit. Eine gespeicherte Auswahl
  wird wiederverwendet; Cookie-Einstellungen bleiben im Footer zugänglich.
- Cache-sicherer Loader `consent-v10.js`, globales CSS/JS `v=174`, unveränderte
  Consent-Speicherversion 4. Statistik und Marketing bleiben getrennt;
  keine optionalen Google-/Radar-Dienste vor entsprechender Zustimmung.
  SalesViewer bleibt wie bisher separat aktiv. Kampagnen und Budgets unverändert.
- 15 isolierte Browser-Testgruppen bestanden; SEO-Gauntlet und technischer
  Preflight: jeweils 131 Sitemap-Seiten ohne Befund. Abnahmeplan und Grenzen:
  `docs/CONSENT-ABNAHME-2026-09-16.md`. Marcel prüft anschließend live im GTM;
  eine echte Erstgespräch-Testbuchung bleibt separat erforderlich.

## Aktueller Produktionsstand · 15.09.2026

- Das Netzwerk auf der Über-uns-Seite umfasst jetzt auch Eugen Regehr als
  Full-Stack Developer, mit Porträt und direktem Kontakt `mail@eugen.work`.
  Seine Karte steht unterhalb der ersten Reihe im bestehenden Masonry-Raster.

- Intro-Copy und Abschnitts-Copy aller 40 Cases teilen dieselbe rechte
  Rasterkante. Die Logos nutzen links die breitere Spalte vollständig;
  Intro und Abschnittsraster wechseln gemeinsam bis 820 px auf eine Spalte.
  Aktuelle Asset-Version aller Seiten: `v=174`.

- In der Projektübersicht steht Nextbed jetzt auf Position 1 und NOEY auf
  Position 3. Wackelzahn bleibt auf Position 2; Bilder, Videos, Case-Links und
  Branchenfilter bleiben jeweils dem richtigen Projekt zugeordnet.

- Alle 40 Projektseiten nutzen eine gemeinsame, breitere Headline-Spalte:
  mindestens 300 px bzw. 25 % des Desktop-Rasters mit kompakterem Spaltenabstand.
  Abschnittsüberschriften brechen nur zwischen ganzen Wörtern um; einzelne
  abgetrennte Endbuchstaben entfallen. Bis 820 px bleibt das Layout einspaltig.
  Die gemeinsame Regel liegt in `site.css`; die Case-Seiten laden sie mit der
  cache-sicheren Version `v=174`.

- Die zweite lokale Entscheidungsseite
  `/branding-designagentur-frankfurt/` übernimmt Dramaturgie, Komponenten und
  Motion-Konzept der Hamburger Vorlage. Frankfurt-spezifische Meta-Daten,
  Headline, FAQ und Standort-Copy, ein eigenes dokumentarisches Team-Herobild mit
  Fokus auf die Gesprächspartner sowie das
  Standortfoto und die Adresse Westerbachstraße 47 verankern die Seite in der
  Rhein-Main-Region. BGF+, FinaPlus, be.care, Boneß & Euteneuer, we:celebrate
  Streetfood, MDB Finance und CA'N SORT bilden das lokale Case-Raster. Das
  Kundenstimmen-Karussell ist auf Boneß & Euteneuer, BGF+, be.care, CA'N SORT
  und MDB Finance zugeschnitten.
- Beide Standortseiten sind ausschließlich im Footer unter „Agentur“ verlinkt.
  Die Frankfurter Seite ist als 131. URL in der Sitemap enthalten; die
  Hauptnavigation bleibt unverändert.
- Die neue lokale Entscheidungsseite
  `/branding-designagentur-hamburg/` verbindet Markenstrategie, Corporate
  Design und digitale Anwendungen im bestehenden CONCRETE-Look. Sie ist nur
  über den Footer unter „Agentur“ erreichbar und als 130. URL in der Sitemap
  hinterlegt; die Hauptnavigation und laufende Ads-Ziele bleiben unverändert.
- Die Seite nutzt den SEO-Titel „Branding- & Designagentur Hamburg | CONCRETE“
  und die H1 „Branding- & Designagentur in Hamburg“. Reale Arbeiten für
  Conlivo, Little Big Pasta, medium Architekten, NOEY, Baked, Immofolia und
  Poodlewohl stehen unter „Ausgewählte Hamburger Projekte“ in einem verdichteten
  Masonry-Raster ohne künstliche Leerräume. Die große Projektüberschrift bleibt
  auf Desktop maximal zweizeilig.
- Der lokale Vertrauensaufbau umfasst zehn eindeutige Kundenstimmen, den Standort
  im Schrammsweg sowie zwei kompakte Ansprechpartner-Karten für Wolfram Stratmann
  und Christian Rosenberger. Beide Karten stehen bündig nebeneinander unter dem
  Hausfoto und nehmen gemeinsam exakt dessen Breite ein. Sie zeigen ausschließlich
  Porträt, Rolle, direkte E-Mail und LinkedIn; ausführliche Persona-Texte werden
  bewusst nicht wiederholt. Auf Desktop begleitet die rechte Standort-Copy die
  linke Bildspalte sticky innerhalb der Sektion; bei Reduced Motion und auf
  kleineren Viewports bleibt sie statisch.
- Das aktuelle Querformat von Alexander Stade am Telefon wird cache-sicher in
  der Immofolia-Kundenstimme dieser Seite und im Zitatmodul des Immofolia-Cases
  verwendet.
- SEO-Gauntlet und technischer Preflight prüfen jetzt 131 Sitemap-Seiten und
  laufen ohne Befund.

- Auf der Leistungsübersicht ergänzen jetzt vier redaktionelle Mux-Videos die
  Phasen Verstehen, Definieren, Umsetzen und Begleiten. Die Teaser stehen im
  bestehenden CONCRETE-Look jeweils zwischen Phasen-Link und Praxisbeispiel;
  das übergreifende Prozessvideo bleibt als fünftes Modul erhalten. Alle fünf
  Player wurden auf Desktop und Mobile geöffnet und auf eindeutige
  Poster-Ersetzung geprüft.
- Im mobilen Coral-Leistungsstapel der Startseite überdeckt Karte 03 „Websites“
  Karte 02 „Branding“ jetzt ebenso bündig wie zuvor 02 die Karte 01. Alle drei
  Karten teilen wieder Höhe und Sticky-Oberkante; ihre Z-Ebenen folgen sicher
  der Reihenfolge 01–03. Der frühere künstliche Nachlauf unter Karte 03 bleibt
  entfernt. Mobile Messung bei 390 × 844 px; globale Asset-Version: `v=171`.
- Der Übergang von der BGF-Praxis-Sektion in das korallfarbene Statement ist
  gegen Reloads und Wechsel zwischen Mobile und Desktop stabilisiert. Die
  Statement-Fläche bleibt jetzt per CSS-Sticky in ihrer natürlichen Position;
  GSAP steuert ausschließlich den Wortaufbau. Dadurch bleibt die bestehende
  Bildüberlagerung erhalten, ohne dass davor eine große Papier-Leerfläche
  entstehen kann.
- Die redaktionellen Mux-Videoteaser zeigen nach dem Öffnen ausschließlich den
  Mux-Player. Vorschaubild und Play-Badge werden während der Wiedergabe aus dem
  Container genommen und beim Schließen vollständig wiederhergestellt. Die
  gemeinsame Logik deckt alle 18 Einbauorte der zehn Mux-Videos auf elf Seiten
  ab.
- Im ersten Inhaltsmodul der Startseite unterhalb des Hero-Videos beginnen die
  linke Headline und der rechte Fließtext auf derselben Oberkante. Der zuvor aus
  der allgemeinen Split-Regel übernommene 24-px-Headline-Abstand ist nur in
  diesem Modul aufgehoben; mobile Stapelung und alle anderen Splits bleiben
  unverändert.

## Letzte Iteration · 11.09.2026, Abend

- Mobile Home verdichtet: Der künstliche Nachlauf unter Punkt 05 der schwarzen
  Situationsliste und unter Punkt 03 der korallfarbenen Leistungsblöcke ist auf
  72 bis 112 px reduziert; der letzte Leistungsblock bleibt auf natürlicher Höhe.
- Der komplette Hero-Preloader mit 13 Bild-/Schriftframes und anschließendem
  stummen Loop-Video läuft wieder auf Mobile. Reduced Motion und Datensparmodus
  zeigen weiterhin direkt das statische Poster. Globaler Cache-Buster: `v=162`.
- Netzwerk-Reihenfolge verfeinert: Joana Haars und Thomas Meuter getauscht.
  Mobil erscheinen zuerst gemischt die Einzelpersonen, danach Partner mit
  Unternehmen, Studio Golden und abschließend die Performance-Marketing-Agenturen.
  Desktop behält abgesehen vom gewünschten Joana/Thomas-Tausch sein Masonry-Raster.
  Laufzeitprüfung bei 390 px und 1440 px: 21 Einträge vollständig, mobile Reihenfolge
  korrekt, Desktop mit drei Spalten, keine Konsolenfehler.
- Netzwerk auf 21 Partner mit lokalen Bildern erweitert: Daniel Fatemi, Leo Glomann,
  Eric Schlottke, Jan Illmer und Joana Haars inklusive der gelieferten Kontaktlinks.
- Mobile Porträt-Fokuspunkte angepasst; Fabio und Stefan im Container um 30 % vergrößert.
- Gründer-Namen auf der Über-uns-Seite in der bestehenden 20–28-px-Headline-Stufe.
- Vier Wertekarten und sechs Prozessschritte auf Leistungen als mobile Scroll-Stapel
  bis 700 px. Größenberechnung in `values-stack-v1.js`, statischer Reduced-Motion-Fallback.
- Prozessbereich auf Leistungen bis 860 px einspaltig; Quote-Bilder auf allen
  40 Projektseiten bis 820 px über volle Rasterbreite.

Abschlussprüfungen: `git diff --check`, JavaScript-Syntaxprüfung sowie SEO-Gauntlet
und Technical Preflight (129 Seiten, jeweils 0 Befunde). Kein vollständiger neuer
visueller Browserdurchlauf und keine Produktionsfreigabe.
Kevin muss weiterhin das Formular unten auf der Startseite anbinden.
Die folgenden bereits dokumentierten Motion-Befunde bleiben offen.

## Motion-Prüfstand vom 11.09.2026

Die Motion-Einbindung aller 129 Seiten und die gemeinsamen CSS-/JS-Regeln
wurden statisch geprüft. Dies ist kein erneuter vollständiger Browserdurchlauf
und keine Motion-Livefreigabe. Netzwerk-Motion ist implementiert; visuelle
Abnahme und responsive Laufzeitprüfung stehen noch aus.

Offen bleiben:
- Startseite: BGF-Überlagerung und lange Statement-Scrollstrecke.
- Mobile mit reduzierter Bewegung: 230svh-Statement-Fläche bleibt trotz deaktiviertem Pin.
- Mobile-Parallax ist außerhalb des Netzwerks nicht einheitlich deaktiviert.
- Stapelmodule bei reduzierter Bewegung: verbleibenden Nachlauf insbesondere
  beim Erstgespräch zurücksetzen; Situationen und Kompetenzen sind bereits gekürzt.
- Projektliste: spätere CSS-Regeln überschreiben teilweise Reduced-Motion-Regeln.
- Netzwerk: Parallax-Aktivierung wird nur beim Laden ermittelt, nicht bei
  nachträglichem Wechsel von Mobile auf Desktop.

Diese Befunde sind dokumentiert, nicht behoben. Vor Launch im Browser prüfen.

Browser-Favicon: originales C auf Schwarz der bisherigen Website, lokal unter
`assets/favicon-concrete-v1.jpg`; Apple-Touch-Icon unter
`assets/apple-touch-icon-concrete-v1.jpg`. In allen HTML-Seiten eingebunden.

Die neue Website von CONCRETE Brandbuilding im Magazin-Look. Entstanden in
Claude Design, fortgeführt in Claude Code. Statisches HTML/CSS/JS, kein Build.

- `index.html` – Startseite, alle weiteren Seiten liegen daneben (Dateiname = Slug)
- `site.css` / `site.js` – geteilte Design- und Verhaltensschicht
- `assets/` – Bilder (webverkleinert), `fonts/` – lizenzierte WOFF2, `vendor/` – GSAP
- `docs/` – Konzeption, Übergaben und Entscheidungshistorie
- `_entwuerfe/` – unverlinkte Arbeitsstände aus der Designphase
- `assets/clients/` – Logos für das Logoband der Startseite (SVG bevorzugt, PNG mit 240 px Höhe)

## Logoband

Das Band auf der Startseite läuft in vier gegenläufigen Zeilen, jede Zeile
viermal kopiert, damit es bei jeder Breite ohne Lücke endlos läuft. Die
Logogrößen werden über `--lw` so gesetzt, dass alle Marken optisch gleich
schwer wirken (gleiche Fläche, Höhe 22 bis 44 px). Einfarbige Logos werden
per `brightness(0)` auf Ink gebracht; gefüllte Marken (Kästen, Badges) sind
in der SVG selbst auf Ink/Papier umgefärbt und in `site.css` vom Filter
ausgenommen. Neue Logos: Datei nach `assets/clients/`, Zeile im Band
ergänzen, `--lw` nach derselben Formel setzen. EPS-Originale lassen sich per
Illustrator-Skript zu SVG exportieren (siehe `docs/CHANGELOG.md`, 07.09.2026).

## Header

Der Header ist im Hero transparent, beim Hochscrollen erscheint er als
transluzenter Papier-Träger mit Blur. Das Mega-Menü nutzt dieselbe Fläche.
Bei offenem Menü trägt ein `::before` den Blur des Headers, damit auch das
Menü selbst die Seite dahinter weichzeichnen kann.

Die 26 Case-Videos liegen direkt unter `assets/cases/`. Die zehn redaktionellen
CONCRETE-Teaser werden als adaptive Streams über Mux ausgeliefert und laden den
Mux-Player erst nach einem bewussten Klick. Beim Öffnen ersetzt der Player den
kompletten Poster-Inhalt, sodass Vorschaubild und Stream nie doppelt untereinander
erscheinen. Hero-, Nextbed- und Poster-Assets
bleiben vorerst auf `concrete-video-cdn.vercel.app` (siehe
`docs/VIDEO-VERANKERUNG.md` und `docs/MUX-VIDEO-MIGRATION.md`). YouTube wird
nicht eingebettet. Zwei ungenutzte Reserveassets wurden zugunsten der
priorisierten Themen KI-gestützter Markenaufbau und B2B-Brandbuilding aus dem
Mux-Kontingent entfernt. Beide Ersatzvideos sind eingebunden; damit werden alle
zehn verfügbaren Mux-Plätze produktiv genutzt.
Die 13 dekorativen Schriften des Hero-Intros liegen ebenfalls lokal unter
`fonts/intro/`; `fonts/intro-fonts-v1.css` wird für Desktop und Mobile geladen.
Die zugehörigen OFL-Lizenztexte liegen unter `fonts/intro/licenses/`.
Originalbilder und der alte WordPress-Export liegen im Repository
`wolfram-concrete/concrete-website`; hier gibt es bewusst keine Kopie davon.

## Case-Seiten

Alle 40 Projekte haben eine `case-<slug>.html` nach dem Nextbed-Muster
(Hero, Meta, Herausforderung, Ausgangslage/Strategie, Vorher/Nachher-Kasten,
Galerie, optional Zitat und Stimme, weitere Cases). Bilder liegen unter
`assets/cases/<slug>/`, JPG bis 2400 px. Regeln: keine weißen
Bildhintergründe (Freisteller auf Markenfarben), Karussell nur mit
Shootingfotos, Zitat nur bei echtem Kundenzitat, keine Gedankenstriche im
Fließtext. Freisteller aus PNG/WebP mit Alphakanal nur mit ffmpeg
`premultiply` abflachen und mit 7 % Rand setzen, sonst werden weiche
Schatten zu grauen Flächen. Details und Datum je Änderung in
`docs/CHANGELOG.md`.

Die vier im Footer geführten Awards gehören zum ergobag-Projekt. Auf
`case-ergobag.html` weist deshalb eine kompakte Banderole direkt zwischen
Projektüberblick und Herausforderung auf diese Auszeichnungen hin.
Ihr dunkler Hintergrund ist auf die äußere Containerbreite von maximal
1440 px begrenzt; die vier Logos stehen auf Desktop nebeneinander.

Im Modul „Weitere Projekte“ stehen auf allen 40 Case-Seiten Firmenname
links und die korallfarbene Kategorie rechts an den Bildkanten, ohne
Mittelpunkt. Lange Angaben können innerhalb der Karten umbrechen. Diese
Regeln liegen im Inline-CSS der Case-Seiten und gelten auch für die
wiederholten Karten des Projektbands. Stand 11.09.2026: globaler
Cache-Buster `v=161`. Die beiden Footer-Partner bleiben auf Mobile auch
unter 460 px zweispaltig; Logo, Schrift und Abstand werden dafür verkleinert.

## Netzwerk auf der Über-uns-Seite

Die Sektion `#netzwerk` zwischen Christian und Projekt-Fit ist für die
geplanten 12–13 Personen- und Firmenpartner erweiterbar. Aktuell sind Marleen
Zepp, Julia Rosenberger (Fotografin) und Kevin Eulenberg (Principal & Agentic
Engineer), Stefan Trocha (Photographer & Creative) sowie Thomas Meuter
(Videoeditor & Motion Designer) sowie Concadia (Fabian Lampert & Christopher
Bähr; „Marketing und Sales als ein System“) sowie Digital Naturals
(Social Media, Content-Produktion und Kampagnen) eingetragen. Alle
Netzwerkeinträge sind mit Bildern hinterlegt. Agenturpartner verwenden
eigene Social-/Website-Bildmotive oder Teamfotos statt reiner Logos.
Ergänzt sind Justaddsugar, AdSuits, Searchperts, planinja
und moodmacher sowie Diemo Barz (Senior Art Director Motion & 3D Artist):
insgesamt 21 Partner mit lokalen Bildern. Joana Haars ist mit ihren Schwerpunkten
in Art/Creative Direction, AI/KI-Design, Konzeption und Lookfindung sowie Porträt,
Instagram und LinkedIn ergänzt. Jan Illmer ist als Creative
Director Copy & Concept / Creative Consultant mit Porträt und LinkedIn ergänzt.
Eric Schlottke ist als CEO von
muun.studio (E-Commerce, Shopify und Mobile Apps aus Hamburg) mit Website und
LinkedIn und bereitgestelltem Porträt ergänzt. Leo Glomann ist als Founder & Managing
Director bei LINC Interaction Architects mit Porträt, Website und LinkedIn ergänzt.
Daniel Fatemi ist als Art Director
& Illustrator mit bereitgestelltem Porträt und LinkedIn ergänzt. Fabio Nobile ist als Brand Identity
& Web Designer mit Porträt, Website und LinkedIn ergänzt. planinja verwendet
das ausgewählte Beratungsfoto statt des bisherigen Meeting-Motivs.
Studio Golden ergänzt das Netzwerk
als Tageslicht-Mietstudio in Frankfurt-Rödelheim (studiogolden.de).
Carolina Santos ersetzt SOLIT im
Netzwerk mit Porträt, Website carolinasantos.de und bestätigtem LinkedIn-Profil.
Ihr Schwerpunkt ist Social
Media, Content Creation und Influencer Marketing. Diemo ist mit Website und LinkedIn
verlinkt. Leistungsprofile
basieren auf den jeweiligen Websites (11.09.2026). Für planinja führt der CTA
zur Agentur-Startseite; Werbeparameter werden nicht übernommen.
Personen erhalten einen großen 3:4-Bildcontainer mit Name, kurzer
Leistungsbeschreibung und Kontaktlinks darunter. Das Raster nutzt drei
Spalten auf Desktop, zwei auf Tablet und eine auf Mobile. Agenturmotive
füllen die Kartenbreite in ihrem natürlichen Seitenverhältnis, ohne Balken;
Porträts sind oben fokussiert. Das Netzwerk nutzt ein CSS-Masonry-Spaltenlayout:
Karten folgen spaltenweise in natürlicher Höhe mit 40 px Abstand, ohne
gestreckte Textbereiche. Mobil bleibt die ursprüngliche Listenreihenfolge erhalten.
Bis 540 px sind alle Netzwerkbilder quadratisch (1:1), mit `object-fit:cover`
und porträtgerechtem Fokus: oben ausgerichtet, mit individuellen mobilen
Fokuspunkten für Thomas, Leo und Jan. Agenturmotive bleiben zentriert.
So bleiben die Container gleich hoch, ohne hochformatige Porträts mittig
auf Kosten der Köpfe zu beschneiden. Desktop-Ausschnitte bleiben unverändert.
`network-motion-v1.js` übernimmt Bild-Reveal und Textaufbau der Projektliste.
Desktop-Parallax nutzt den bestehenden Scroll-Handler; auf Touch/Mobile bleibt
das Bild ruhig. Bei reduzierter Bewegung bleibt das Netzwerk ohne Animation.
Die redaktionelle Reihenfolge mischt abwechselnd hohe Porträts und flache
Agenturmotive für einen ausgeglichenen Bildrhythmus.
Vorhandene, bestätigte Websites, E-Mail-Adressen oder Telefonnummern werden
unter der Rolle als `.network__contact` verlinkt (HTTPS, `mailto:` bzw. `tel:`).
Verlinkt sind `https://stefantrocha.com/` und Julias Website
`https://lieblingsbilder.net/` sowie die bestätigten LinkedIn-Profile von
Marleen, Julia, Kevin, Stefan und Thomas. Wolfram und Christian haben auf
ihren Profilkarten ebenfalls LinkedIn-Buttons. Alle sieben Profilbuttons
zeigen nur das LinkedIn-Icon aus dem Burger-Menü in einem 36-px-Button.
Im Netzwerk stehen LinkedIn-Buttons rechtsbündig unter dem Bild, mit der
Oberkante auf Höhe des Namens links. Rolle und Website bleiben darunter links.
Auf den Gründerkarten stehen LinkedIn-Buttons auf Desktop bei der E-Mail
(44 px hoch), mobil korallfarben unten links im Porträt. Je Bildschirmgröße
ist nur der passende Link sichtbar und per Tastatur erreichbar.
Für Concadia stehen
Kontaktdaten noch aus. Weitere bestätigte Namen, Fachgebiete und Profil-Links
werden als Einträge in `.network__list` ergänzt; Bilder liegen in
`assets/partners/`. Für Firmenlogos zusätzlich `network__portrait--logo`
verwenden. Keine unbestätigten Rollen oder Platzhalterpartner veröffentlichen.

## Phasen und Leistungen

`leistungen.html` zeigt je Phase ein Case-Bild mit Shortlink und einen
kleinen Video-Teaser (`data-vteaser`). Die vier `phase-*.html` verlinken
jeden Leistungspunkt auf seine Detailseite (Dateiname = Slug, Muster
`social-listening.html`) und tragen Christians Video als
Teaser direkt unter der Liste. Bei jeder Änderung an `site.css` oder
`site.js` den Cache-Buster `?v=N` in allen HTML-Dateien erhöhen.

## Website-Videos der Kundenmarken

Die Screencasts der Kundenwebsites nehmen wir selbst im Browser auf: Seite
laden, Cookie-Dialog wegklicken, dann per echten Mausrad-Ereignissen in
kleinen Schritten mit Zwischenstopps scrollen (`page.mouse.wheel`, nicht
`window.scrollTo`, weil manche Seiten nur auf Wheel-Events reagieren).
Aufnahme mit Playwright (`recordVideo`), danach mit ffmpeg beschleunigen und
auf 1280 px, `crf 30`, ohne Ton, plus Poster-JPG. Ein Clip bleibt unter
2,5 MB und dauert 10 bis 22 Sekunden. Videodateien hängen nicht am
Cache-Buster: Eine neue Fassung braucht einen neuen Dateinamen, sonst liefert
der Browser die alte aus.

## Galerie-Bausteine

Ein Motiv wird groesser, indem es an eine Position mit breitem Slot rueckt
und eng auf den Inhalt beschnitten wird (breiteres `--ar`), nicht ueber eine
Sonderregel: Der Justify-Packer verteilt sonst die restliche Zeile schlecht.
`data-full` am `figure.case-gallery__lead` zeigt das Lead-Bild ohne Beschnitt,
der Container waechst mit.

## Mobile Regeln

Unter 900 px gelten eigene Regeln, der Desktop bleibt davon unberührt:
Praxis-Module stapeln (Headline, Bild, Copy, Links) und laufen ohne Parallax
in der Galerie, das Coral-Statement fuellt den Schirm und wird nicht
ueberlappt, Situationsfelder tragen einen sichtbaren Pfeil-Link, weil es
keinen Hover gibt. Das mobile Menue hat Burger und X, eine Kopfleiste auf
Papier und den Coral-CTA. Auf- und Zuklappen animiert die Hoehe per JS
(`site.js`, `[data-mnav-toggle]`), das Mega-Menue blendet weich ein.
Auf der Startseite läuft der vollständige Hero-Preloader auch mobil: Nach den
13 Bild-/Schriftframes übernimmt das stumme Loop-Video. Nur Reduced Motion und
Datensparmodus wechseln ohne Intro direkt auf das Posterbild. Die mobilen
Scroll-Stapel der Situationen und Kompetenzen behalten einen kurzen Nachlauf
von 72 bis 112 px; der letzte Kompetenzblock bleibt auf natürlicher Höhe.
Der Coral-CTA „Projekt anfragen" verwendet auf jeder Sitemap-Seite dieselbe
Komponente. Auf drei Situationsseiten variiert das Bild mit aktuellen
Christian-Motiven; die übrigen Seiten behalten das bisherige Teamfoto. Der
technische Preflight prüft die Strukturkonsistenz der Komponente weiterhin mit.

Das Coral-Anfragemodul am Ende der Startseite ist bewusst kein Formular: Es
zeigt den Erstgespräch-Videoteaser und führt über „Projekt anfragen“ zur
eigenen Erstgespräch-Seite. Nicht absendbare Vorqualifizierungsfelder wurden
entfernt; Termin, Telefon und E-Mail werden auf der Zielseite angeboten.

Projektseiten haben mobil einen Hero ueber den ganzen Schirm (`100svh`,
`object-fit: cover`); der Inhalt beginnt darunter. Der Bildausschnitt wird je
Case ueber `style="--hero-pos:78% 50%"` auf der `.case-hero` gesteuert. Wo ein
Querformat-Keyvisual im Hochformat nicht funktioniert, liegt im Hero ein
`<picture>` mit `<source media="(max-width:820px)">` und einem eigenen
Mobilmotiv. Die Galerie zeigt mobil hoechstens zwei Bilder pro Zeile
(`site.js`, `maxPer`).

In der Section „Weitere Projekte" steht der CTA mobil linksbuendig unter der
Headline; die Regel haengt an `.section-heading:has(+ .case-marquee)`. Die
Beschriftung im Karussell ist zweifarbig: Markenname auf Ink, Branche im
`<i>` in Coral.

Auf der Ueber-uns-Seite laufen „Wofuer wir stehen" und „Unsere Methode"
mobil als vier vollbreite Bloecke untereinander. Die Personenmodule zeigen
zuerst das Portrait und darunter eine gleich breite Coral-Textflaeche; die
E-Mail-Adresse ist als mindestens 44 px hohes Touchziel gestaltet.

Headlines duerfen nie aus dem Schirm laufen: `h1,h2` haben global
`overflow-wrap:break-word`, lange Komposita bekommen weiche Trennstellen
(`&shy;`) an der sinnvollen Fuge, damit der Umbruch nicht mitten im Wort
passiert.

## Branchenseiten

Zehn Detailseiten (`b2b-brands.html`, `recruiting-brands.html`,
`startups.html`, `architektur-und-immobilien-brands.html`,
`consulting-it-und-finance-brands.html`, `food-und-beverage-brands.html`,
`event-und-entertainment-brands.html`, `family-und-kids-brands.html`,
`marketing-und-media-brands.html`, `b2b-marken-mallorca.html`) nach dem
Muster der WordPress-Fassung. `branchen.html` verlinkt jede Branche, der
Footer zeigt direkt auf die Detailseiten.

## Grounding Page

`fakten-zu-concrete-brandbuilding-gmbh.html` ist die faktische Referenz fuer
KI-Systeme (Grounding Page Standard v1.4) mit Organization- und
WebPage-Schema. Sie ist nicht in der Hauptnavigation verlinkt und seit dem
Livegang wie die übrigen Sitemap-Seiten indexierbar. Kontextuelle interne
Links und die fachliche Überarbeitung bleiben Teil des SEO-Folgepasses.

## Freisteller

Umgefaerbte Mockups nur aus echten Alphaquellen mit `premultiply` rechnen.
Flood-Fill aus dem Bildrand hinterlaesst ausgefranste Schattenkanten; alle so
erzeugten Bilder wurden auf ihre Originale zurueckgesetzt. Im Zweifel bleibt
das Original mit weissem Grund.

## SEO und GEO

`tools/seo-gauntlet.py` prueft die Grundlagen und endet mit Exit 1, sobald
etwas fehlt: meta description (eindeutig, 60 bis 170 Zeichen), `rel=canonical`
passend zu `cleanUrls` ohne `.html`, Title-Laenge (70 Zeichen, 110 bei Frage-
und Situationsseiten), `sitemap.xml`, `robots.txt`, die Weiterleitungen in
`vercel.json` und die Footer-Ankertexte der Branchenseiten.

    python3 tools/seo-gauntlet.py

Die Branchenseiten tragen die Suchbegriffe der alten Seite: Title und
Ankertext lauten „Strategie und Branding fuer …". Jede Branchenseite hat
ausserdem einen zitierbaren Definitionssatz (`.geo-def`) fuer Antwort-
maschinen. Die alten WordPress-Adressen liegen als Weiterleitung in
`vercel.json`; die Zuordnung steht in `tools/redirects.json`.

## Technischer Preflight

Der technische Gauntlet prüft alle Sitemap-Seiten auf interne Links,
Fragmentziele, lokale Ressourcen, Bilddimensionen, doppelte IDs,
Medien-Querystrings, Cache-Version, die einheitliche Award-Auszeichnung im
Footer und seit dem Livegang auf versehentliches Production-`noindex`. Zusätzlich
prüft er auf jeder Sitemap-Seite genau eine `consent-v10.js` und genau eine
nachgelagerte `attribution-v3.js` im Dokument-Head sowie die zentralen
Datenschutz- und Übergabesicherungen beider Skripte:

    python3 tools/technical-preflight.py

Der Footer wird zentral in `_footer.partial.html` gepflegt und anschließend
auf alle Sitemap-Seiten synchronisiert:

    python3 tools/sync-footer.py

So bleiben Navigationsspalten, Awards, Supporter/Partner und rechtliche Links
auf allen Seiten identisch. Design made in Germany wird mit einem lokal
gespeicherten SVG auf den CONCRETE-Eintrag im Agenturverzeichnis verlinkt.
Die langen Leistungs- und Branchenlisten sind initial auf die optische Höhe
der Wissen-Spalte verdichtet; „Weitere Leistungen“ beziehungsweise „Weitere
Branchen“ legen die übrigen, weiterhin im HTML vorhandenen Links ohne
verschachtelten Scrollbereich frei.
Das dynamische Sortlist Trusted Partner Badge liegt in derselben Vertrauensspalte,
wird aber erst nach Einwilligung in „Marketing & externe Inhalte“ geladen.
Änderungen an `site.css` oder `site.js` erfordern weiterhin den globalen
Cache-Buster in allen HTML-Dateien.

Messwerte, Entscheidungen und verbleibende Grenzen des Optimierungspasses vom
10.09.2026 stehen in `docs/TECHNISCHE-OPTIMIERUNG-2026-09-10.md`.

### Produktions-Preflight vom 13.09.2026

Der GitHub-Stand von `main` ist die maßgebliche Produktionsquelle. Alle 129
Sitemap-Seiten bestehen den SEO-Gauntlet und den technischen Preflight ohne
Befund. Canonicals und `og:url` verwenden die produktiven Clean-URLs; Robots-
Meta-Tags und Vercel-Header enthalten kein `noindex`. Die Website ist auf
`www.concrete-designs.de` öffentlich erreichbar und die Sitemap ist in der
Search Console verarbeitet.

Die beiden alten WordPress-Videoquellen auf `projekte.html` sind seit dem
11.09.2026 geschlossen: Nextbed lädt vom Video-CDN, das Agentur-Reel aus einer
auf 720p und 9,0 MB optimierten Repository-Datei.

Eine eigene `404.html`, zwei H1-zu-H3-Sprünge auf Kontakt und Erstgespräch,
zwei unsichtbare Steuerzeichen in `kontakt.html`, strukturierte
Organization-/Standortdaten sowie zusätzliche CSP-/Clickjacking-Header sind
keine harten Launchblocker, bleiben aber dokumentierte Qualitätsaufgaben. Der
Desktop-LCP der Startseite und der Coral-/Paper-Kontrast sind weiterhin die
bekannten, gestalterisch abhängigen Abweichungen aus dem Technikbericht.

Die ältere Arbeitskopie unter `/Users/wolfram/web-projekte/concrete-relaunch`
ist nicht die maßgebliche Quelle. Vor weiterer lokaler Arbeit immer den
aktuellen Stand von `origin/main` auschecken.

## Magazin (E-Paper, PDF, Pop-up)

Das CONCRETE Brandbuilding Magazin liegt vollständig in diesem Repo unter
`magazin/` und ist unter **https://www.concrete-designs.de/magazin** erreichbar:

- `magazin/index.html` – E-Paper (Blätter-Viewer, `<base href="/magazin/">`),
  PDF-Download bzw. Post-Bestellung nur über das Formular.
- `magazin/pages/{th,md,lg}/pNN.webp` – Seitenbilder, `CONCRETE_Brandbuilding_Magazin.pdf`
  – Download-PDF (per `vercel.json` als Download ausgeliefert).
- `magazin/embed/magazin-popup.js` – Website-Pop-up inkl. Heft-Animation und
  Magazin-Button am rechten Rand; gekapselt im Shadow DOM.
- `tools/magazin/build.py` – erzeugt Seitenbilder und PDF neu aus den
  Druckdaten (liegen im Projekt „CONCRETE MAGAZIN“, `RZ/pdf Druck/`).
- `docs/magazin/apps-script.gs` – Apps Script für das Google Sheet
  „CONCRETE Magazin – Leads“.

Jede Seite lädt das Pop-up direkt nach Consent und Attribution:

    <script src="consent-v10.js"></script>
    <script src="attribution-v3.js"></script>
    <script src="/magazin/embed/magazin-popup.js" defer></script>

Das Script wird fünf Minuten gecacht, initialisiert Pop-up und Magazin-Tab aber
nur auf `/` beziehungsweise `/index.html`. Auf Unterseiten bleibt der
Magazin-Eintrag im mobilen Menü ein normaler Link zum E-Paper. Änderungen am
Script sind nach Ablauf des Caches überall aktiv.
Optionen am Script-Tag: `data-section` (Standard 3), `data-cooldown`
(`session` oder Tage), `data-tab="false"`, `data-autostart="false"`.
Auf der Startseite öffnet `CBMPopup.open()` es manuell; Links mit
`data-cbm-open` ebenso. Events im `dataLayer`: `cbm_open`, `cbm_close`, `cbm_click`,
`cbm_lead`, `cbm_tab_close`.
Clarity erhält zusätzlich datenschutzsparsame Custom Events ohne Formulardaten:
neben den Summenereignissen unter anderem `cbm_open_auto_section`,
`cbm_open_menu`, `cbm_open_tab`, `cbm_click_epaper`, `cbm_click_pdf`,
`cbm_click_post_expand`, `cbm_close_button`, `cbm_close_escape` und
`cbm_close_no_action`. Dadurch lassen sich Einblendungen, CTA-Interesse und
Abbrüche in Clarity getrennt filtern; die jeweiligen Gesamtzahlen bleiben über
`cbm_open`, `cbm_click` und `cbm_close` verfügbar.

**Leads:** PDF-Download und Post-Bestellung schreiben über das Apps Script
„CONCRETE Magazin Leads“ (Web-App, ausgeführt als wolfram@concrete-designs.de)
in das Google Sheet „CONCRETE Magazin – Leads“. Browserformulare senden
gleichförmige Daten an die eigene Vercel Function `/api/magazin-lead`; erst ein
bestätigtes `ok` des Apps Scripts löst die Erfolgsmeldung aus. Fehler lassen das
Formular offen und werden als `cbm_lead_error` in `dataLayer` und Clarity
erfasst. Die Apps-Script-`/exec`-URL liegt serverseitig in
`api/magazin-lead.js` und kann bei Bedarf über `MAGAZIN_LEAD_UPSTREAM`
überschrieben werden. Printbestellungen benötigen Name und vollständige
Anschrift und werden sowohl aus dem Pop-up als auch aus dem E-Paper als
`Anfrage = Post` gespeichert.
Code-Änderungen am Script erfordern im Apps-Script-Editor „Bereitstellungen
verwalten → Bearbeiten → Neue Version“, damit die URL gleich bleibt.
Bei jedem Eintrag geht eine Benachrichtigung an wolfram@concrete-designs.de
(Betreff „📄 PDF heruntergeladen“ bzw. „📬 Druckausgabe angefordert“ mit allen
Angaben; Antworten gehen direkt an den Lead). Das Sheet läuft in der Zeitzone
Europe/Berlin. Nach Scope-Änderungen einmal `freigabe()` im Editor ausführen.
Ein freiwilliges, nicht vorausgewähltes Häkchen („Ich bin einverstanden, dass
CONCRETE mich per E-Mail zu Themen rund um Marke und Brandbuilding kontaktiert …“)
wird als Spalte „Kontakt erlaubt“ samt Einwilligungstext gespeichert. Nur Leads mit „ja“ per Mail nachfassen.
Entwurf für die Datenschutzerklärung: `docs/magazin/DATENSCHUTZ-ABSCHNITT-ENTWURF.md`.

## Datenschutz und Consent

`consent-v10.js` ist der eigene Consent-Manager der statischen Website. Er
setzt Google Consent Mode standardmäßig auf `denied` und lädt den Container
`GTM-N8223FX` erst, wenn mindestens eine optionale Kategorie freigegeben ist.
Die Auswahl gilt 180 Tage und kann über „Cookie-Einstellungen“ im Footer
jederzeit geändert werden. Ohne gespeicherte Auswahl erscheint ein zentriertes
Modal mit dunkelgrauem Overlay: auf der Startseite 200 ms nach dem kurzen
Hero-Reel, spätestens 8 Sekunden nach DOM-Aufbau; auf Unterseiten sofort.
Der folgende Hero-Video-Loop verzögert die Auswahl nicht mehr. Reduced Motion
und Datensparmodus erhalten weiterhin den verkürzten Hero. „Alle akzeptieren“
und „Nur notwendige“ sind gleichwertige Buttons; „Einstellungen“ ist direkt
erreichbar. Beide Entscheidungen geben die Seite frei. Fokus bleibt im Modal,
Escape lehnt auf der ersten Ebene ab, und bereits vorhandene `inert`-Zustände
werden beim Schließen erhalten. Widerruf stoppt neue Freigaben und lädt bei
bereits geladenen optionalen Diensten die Seite mit der neuen Auswahl neu.
Im Einstellungsdialog bestätigt „Auswahl speichern“ die individuell gewählten
Kategorien; „Nur notwendige“ schaltet beide optionalen Kategorien aus.
„Alle akzeptieren“ ist auf beiden Ebenen direkt erreichbar und gibt beide
optionalen Kategorien frei. Der Zeitstempel `savedAt` wird bei der Entscheidung
gesetzt, im Kompatibilitätscookie gespiegelt und beim Wiederbesuch erhalten.

- Statistik: Google Analytics 4 und Microsoft Clarity
- Marketing & externe Inhalte: Google Ads, LinkedIn Insight, Microsoft Advertising,
  Sortlist Radar und das dynamische Sortlist Trusted Partner Badge
- Bannerunabhängig: SalesViewer-Unternehmenstracking auf Grundlage des
  dokumentierten berechtigten Interesses; ohne Cookies, Local Storage oder
  Fingerprinting nach Anbieterangaben und mit verlinktem Opt-out
- Nicht eingesetzt: YouTube-Einbettungen

Die Kompatibilitäts-Cookie-Struktur hält die vorhandenen Borlabs-Sperrvariablen
im GTM funktionsfähig. Die nicht mehr verwendeten Alt-Tags `fb_main_tag`,
`fb_contact_tag` und `hs_main_tag` sind seit GTM-Live-Version 39 vom
11.09.2026 pausiert. Search Console ist keine Browser-Einbindung und gehört
nicht in den Banner. Calendly ist nur extern verlinkt, nicht eingebettet.

Die Konto- und Live-Prüfung vom 13.09.2026 bestätigt GA4, Clarity, Sortlist und
den veröffentlichten GTM-Container. SalesViewer wird seit `consent-v7.js`
bannerunabhängig auf allen Sitemap-Seiten geladen, jedoch weiterhin ausschließlich
auf dem kanonischen Produktionshost `www.concrete-designs.de`. GTM bleibt an eine
aktive Statistik- oder Marketingauswahl gebunden. Lokale Entwicklungsserver und
Vercel-Previews erzeugen deshalb keine Clarity-, Analytics-, Ads- oder
SalesViewer- oder Radar-Sitzungen. Das schützt die operative Auswertung vor Testtraffic.

`attribution-v3.js` startet erst, wenn Statistik oder Marketing freigegeben
ist. Das Script hält die letzte belastbare Nicht-Direct-Herkunft höchstens 90
Tage in First-Party-Storage und erhält sie über Seitenwechsel sowie neue Tabs.
Direkte Wiederbesuche überschreiben einen bekannten Kampagnenkontakt nicht;
eine neue Kampagne oder ein neuer externer Referrer startet eine neue Journey.
Beim Calendly-Übergang werden `utm_source`, `utm_medium`, `utm_campaign` und
eine zufällige `ctj_…`-Kennung übergeben. Rohe Google-Click-IDs werden weder im
Attributionszustand gespeichert noch an Calendly weitergereicht. Der Webhook
speichert statt der Rohkennung ausschließlich einen HMAC. Die Ereignisse
`concrete_attribution_ready` und `concrete_calendly_handoff` enthalten nur
technische Herkunftsfelder, keine Namen, E-Mail-Adressen oder Formulardaten.

Seit dem 02.10.2026 nutzt der zentrale Loader den aktuellen Script-Endpunkt
`slsnlytcs.com/stm.js`. Der zuvor vom SalesViewer-Dashboard ausgegebene
Legacy-XHR-Endpunkt leitete auf eine HTML-Seite um und wurde dadurch im Browser
per CORS blockiert. `tools/salesviewer-live-gauntlet.cjs` prüft deshalb nicht nur,
dass ein Request entsteht, sondern auch HTTP-Status, JavaScript-Content-Type und
den SalesViewer-Fehlercode der produktiven Antwort.
Sortlist Radar ist seit `consent-v8.js` mit dem Profil `roNBkiXpHEc` auf allen
131 Sitemap-Seiten vorbereitet. Das Radar-Script startet ausschließlich auf dem
kanonischen Produktionshost und erst nach Einwilligung in „Marketing & externe
Inhalte“. Die vier vom bereitgestellten Snippet vorgesehenen Module für Sitzungen,
Formulare, Klicks und Downloads sind aktiv. Sortlist-seitige Profilbesucher und
Radar-Websitebesucher bleiben im Audit zwei getrennte Signale; beides sind
Unternehmenssignale und nicht automatisch personenbezogene Leads.
Die SalesViewer-API bleibt davon getrennt: Ihr geheimer Schlüssel liegt nicht
im Repository und wird nur vom Audit-Workflow zum Abruf der Unternehmens-
und Sitzungsdaten verwendet. Im Google-Ads-Konto sind die Conversion-Tags vorhanden, mehrere
alte Zielvorhaben werden dort jedoch als inaktiv oder falsch konfiguriert
geführt und müssen kontoseitig bereinigt werden. In der Search Console ist die
neue Sitemap mit 129 erkannten Seiten erfolgreich verarbeitet; die zwei alten
WordPress-Sitemap-Einträge können zur besseren Übersicht entfernt werden.

Änderungen am Consent-Manager erfordern eine neue, cache-sichere Dateiversion
und eine Aktualisierung in allen Sitemap-Seiten. Die
Implementierung, Prüffälle und noch nötigen Konto-/Vertragsprüfungen stehen in
`docs/DATENSCHUTZ-CONSENT-2026-09-10.md`.

## Lokal ansehen

    python3 -m http.server 4174

Dann `http://localhost:4174/`.

Hinweis: Der einfache Python-Server löst Vercels extensionless `cleanUrls`
nicht allgemein auf. Der abschließende Homepage-CTA zur Projektanfrage nutzt
deshalb die vollständige kanonische Produktions-URL.

## Livebetrieb: Indexierbarkeit schützen

`www.concrete-designs.de` liefert seit dem 12.09.2026 diese Vercel-Fassung als
Produktionsseite aus. Das frühere Vorlaunch-`noindex` wurde deshalb sowohl aus
den HTML-Seiten als auch aus dem globalen Vercel-Header entfernt.

Die `robots.txt` bleibt auf `Allow: /`. `tools/technical-preflight.py` behandelt
seit dem Livegang jedes Robots-Meta-`noindex` auf einer Sitemap-Seite und jeden
`X-Robots-Tag` mit `noindex` in `vercel.json` als Produktionsfehler.

Vor und nach jedem Production-Deployment prüfen:

    python3 tools/seo-gauntlet.py
    python3 tools/technical-preflight.py
    curl -sI https://www.concrete-designs.de/ | grep -i x-robots-tag   # darf kein noindex liefern

Zusätzlich Startseite und zentrale Seitentypen mit Status 200, eine unbekannte
URL mit Status 404 sowie `robots.txt`, `sitemap.xml`, ausgewählte alte
Weiterleitungen, Canonicals, Calendly, Consent-Zustände und Browserkonsole
kontrollieren. Individuelle Preview-Deployment-URLs bleiben über Vercel-SSO
geschützt und sind von dieser Production-Regel getrennt. Die öffentliche
Standard-Alias-Domain `concrete-relaunch.vercel.app` leitet zusätzlich jeden
Pfad dauerhaft und pfadgleich auf `www.concrete-designs.de` weiter. So kann sie
keine zweite crawlbare Version der Produktionsseiten mehr bilden; der
hostgebundene `X-Robots-Tag: noindex, nofollow` bleibt als zusätzliche
Absicherung bestehen.

### URL-Migration nach dem Livegang

Die Redirect-Konfiguration wird parallel in `tools/redirects.json` und
`vercel.json` gepflegt. `tools/seo-gauntlet.py` prüft, dass beide Quellen
dieselben eindeutigen Sources und Ziele enthalten und dass jedes lokale Ziel
existiert. Interne Links, Canonicals, `og:url`, JSON-LD und Sitemap verwenden
direkt die extensionless Produktions-URLs; `.html` bleibt ausschließlich eine
von Vercel normalisierte externe Altvariante.

Die acht gemessenen alten Projektpfade (`/baked`, `/becare`,
`/cologne-comedy-festival`, `/conlivo`, `/finaplus`, `/me-my-life-my-job`,
`/nextbed` und `/we-celebrate-streetfood`) besitzen zusätzlich vorgelagerte
Vercel Project Routing Rules. Deren Regex erfasst Slash- und Nicht-Slash-
Schreibweise vor Vercels globaler `trailingSlash`-Normalisierung und leitet
beide Varianten in einem 308-Schritt auf die bestehende Canonical weiter. Die
sichtbare Benennung bleibt „Projekte“; `/case-*` bezeichnet nur die bereits
etablierten technischen Canonical-URLs und wird nicht erneut migriert.

Der anfangs versehentlich veröffentlichte Pfad
`/icons-und-llustration-sets` wird dauerhaft auf den korrigierten Canonical
`/icons-und-illustration-sets` weitergeleitet.

Der erste Postlaunch-Batch vom 12.09.2026 ergänzt verlorene Case-Aliasse,
ordnet Kategoriearchive passenden Hubs zu und entfernt unpassende
Homepage-Redirects. Bewusst entfernte oder nicht gleichwertig ersetzte Inhalte
bleiben echte 404 statt auf einen thematisch zu breiten Hub zu zeigen. Die
Einzelfallentscheidungen und noch benötigten GSC-/Analytics-/Logdaten stehen in
`docs/seo-analyse.md`.

## Status

Live auf `https://www.concrete-designs.de/`. Der vollständige technische
Preflight ist eingerichtet; verbliebene SEO-, Migrations- und
Performance-Aufgaben werden nach Priorität abgearbeitet. Weitere Entscheidungen stehen in
`docs/TECHNISCHE-OPTIMIERUNG-2026-09-10.md` und
`docs/UEBERGABE-CLAUDE-CODE.md`.

### Leistungen-Seite

Die Leistungsübersicht bündelt den Einstieg über einen begrenzten Coral-Grid,
ausgerichtete Leistungskarten und eine am oberen Viewportrand sticky
Sprungnavigation. Der Prozessbereich nutzt einen Sidezeiler mit getrennten
Text- und Schrittspalten; der persönliche Projekt-Einstieg verbindet Coral,
Betontextur und Wolfram-Porträt. Die Anpassungen liegen in leistungen.html und
bleiben ohne zusätzliche Abhängigkeiten. Der kompakte CTA nutzt eine an der
Ziffernspalte beginnende Coral-Fläche ohne Abschnittstrenner; die Copy steht
vollständig auf Coral, die Headline läuft am Desktop zweizeilig und das Foto
reicht rechts bis zum Viewportrand.

### Video-Performance

Autoplay-Videos unterhalb des ersten Bildschirms werden erst in Sichtnähe
geladen, außerhalb des Viewports pausiert und bei aktiviertem Datensparmodus
oder „Bewegung reduzieren“ nicht automatisch geladen. Die mobile und desktop
Hero-Animation der Startseite bleibt aktiv; das große Schlussvideo wird erst
mit Beginn der Intro-Frame-Sequenz angefordert. Die aktuell eingebundenen
Vercel-CDN-Dateien werden erst nach Lieferung eines geprüften, eindeutigen
Cloudflare-URL-Mappings ersetzt.

### Strukturierte Unternehmensdaten

Die Startseite veröffentlicht einen verbundenen Schema.org-Graphen aus
`Organization` und `WebSite`; die Faktenseite ergänzt einen zugehörigen
`WebPage`-Knoten. Alle Knoten verwenden stabile `@id`-Werte. Bis der exakte
Registerwortlaut bestätigt ist, wird bewusst kein `legalName` ausgezeichnet.
Als technisch gültige Zwischenlösung verweist `logo` auf das vorhandene
quadratische 150×150-Markenasset.
