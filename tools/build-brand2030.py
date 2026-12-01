#!/usr/bin/env python3
"""Baut den redaktionellen Bereich aus den Inhaltsdateien in _inhalte/.

Quelle sind Markdown-Dateien mit Kopfdaten. Ziel sind flache HTML-Seiten im
Wurzelverzeichnis, erzeugt aus einer bereits geprueften Seite: Kopf, Navigation,
Consent, Footer und Cache-Version kommen unveraendert von dort, ersetzt wird nur
der Inhaltsbereich zwischen <main id="main"> und </main>.

  python3 tools/build-brand2030.py                  nur veroeffentlichte Beitraege
  python3 tools/build-brand2030.py --mit-entwuerfen  Entwuerfe in die Uebersicht
  python3 tools/build-brand2030.py --liste           nur anzeigen, nichts schreiben

Entwuerfe tragen noindex, stehen nicht in der Uebersicht, nicht im Feed und
nicht in der Sitemap. Die Sitemap wird von diesem Skript nicht angefasst.
"""

from __future__ import annotations

import html
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INHALTE = ROOT / "_inhalte"
BASIS = ROOT / "was-kostet-ein-logo-design.html"
CSS = "brand2030.css?v=5"
JS = "brand2030.js?v=2"
HOST = "https://www.concrete-designs.de"

# Wer im Dialog spricht. Wird in main() aus bereich.json gefuellt: Rufname ->
# Angaben. Wer hier steht, spricht als Mensch und bekommt ein Portraet. Alle
# anderen Stimmen gelten als Maschine und stehen auf einer eigenen Flaeche.
STIMMEN: dict[str, dict] = {}


# ---------------------------------------------------------------- Kopfdaten

def kopfdaten(roh: str) -> tuple[dict[str, str], str]:
    """Trennt die Kopfdaten zwischen --- Zeilen vom Textkoerper."""
    if not roh.startswith("---"):
        return {}, roh
    _, kopf, koerper = roh.split("---", 2)
    felder: dict[str, str] = {}
    for zeile in kopf.splitlines():
        if not zeile.strip() or ":" not in zeile:
            continue
        schluessel, wert = zeile.split(":", 1)
        felder[schluessel.strip()] = wert.strip()
    return felder, koerper.lstrip("\n")


def liste(wert: str) -> list[str]:
    return [t.strip() for t in wert.split(",") if t.strip()]


def slugify(wert: str) -> str:
    wert = re.sub(r"<[^>]+>", "", wert).lower()
    wert = wert.translate(str.maketrans({"ä": "ae", "ö": "oe", "ü": "ue", "ß": "ss"}))
    wert = re.sub(r"[^a-z0-9]+", "-", wert).strip("-")
    return wert[:64]


def nur_text(wert: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", wert)).strip()


def kuerzen(wert: str, laenge: int = 155) -> str:
    wert = nur_text(wert)
    if len(wert) <= laenge:
        return wert
    return wert[: laenge - 1].rsplit(" ", 1)[0] + "…"


# ------------------------------------------------------------------ Datum

MONATE = {
    "januar": 1, "februar": 2, "maerz": 3, "märz": 3, "april": 4, "mai": 5,
    "juni": 6, "juli": 7, "august": 8, "september": 9, "oktober": 10,
    "november": 11, "dezember": 12,
}


def datum_iso(wert: str) -> str:
    """Nimmt 2026-11-27, 27.11.2026 oder 27. November 2026 und gibt ISO zurueck."""
    wert = wert.strip()
    if not wert:
        return ""
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", wert):
        return wert
    treffer = re.fullmatch(r"(\d{1,2})\.(\d{1,2})\.(\d{4})", wert)
    if treffer:
        tag, monat, jahr = treffer.groups()
        return f"{jahr}-{int(monat):02d}-{int(tag):02d}"
    treffer = re.fullmatch(r"(\d{1,2})\.\s*([A-Za-zÄÖÜäöü]+)\s+(\d{4})", wert)
    if treffer:
        tag, monat, jahr = treffer.groups()
        nummer = MONATE.get(monat.lower())
        if nummer:
            return f"{jahr}-{nummer:02d}-{int(tag):02d}"
    return ""


def datum_lesbar(iso: str) -> str:
    if not iso:
        return ""
    jahr, monat, tag = iso.split("-")
    namen = ["", "Januar", "Februar", "März", "April", "Mai", "Juni", "Juli",
             "August", "September", "Oktober", "November", "Dezember"]
    return f"{int(tag)}. {namen[int(monat)]} {jahr}"


# --------------------------------------------------------------- Markdown

def inline(wert: str) -> str:
    """Fett, kursiv und Links im bereits maskierten Text."""
    wert = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', wert)
    wert = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", wert)
    wert = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", wert)
    return wert


def markdown(koerper: str) -> tuple[str, list[tuple[str, str]]]:
    """Wandelt die im Projekt benutzte Markdown-Teilmenge in HTML."""
    zeilen = koerper.replace("\r\n", "\n").split("\n")
    aus: list[str] = []
    inhalt: list[tuple[str, str]] = []
    benutzte: set[str] = set()
    absatz: list[str] = []
    punkte: list[str] = []
    tabelle: list[list[str]] = []

    def absatz_schliessen() -> None:
        if not absatz:
            return
        text = inline(html.escape(" ".join(absatz), quote=False))
        sprecher = re.match(r"<strong>([^<:]{2,40}):</strong>\s*(.*)", text)
        if sprecher:
            name, rest = sprecher.groups()
            kennung = slugify(name)
            angaben = STIMMEN.get(kennung)
            if angaben:
                portraet = (
                    f'<img class="b30-say__bild" src="{angaben["bild"]}" alt="" '
                    f'width="{angaben["bild_w"]}" height="{angaben["bild_h"]}" '
                    'loading="lazy" decoding="async">'
                    if angaben.get("bild") else ""
                )
                aus.append(
                    f'<div class="b30-say b30-say--wir rv" data-stimme="{kennung}">'
                    f'<p class="b30-say__wer">{portraet}'
                    f'<span class="b30-say__name">{name}</span></p>'
                    f'<p class="b30-say__text">{rest}</p></div>'
                )
            else:
                aus.append(
                    f'<div class="b30-say b30-say--maschine rv" data-stimme="{kennung}">'
                    f'<p class="b30-say__wer"><span class="b30-say__punkt" aria-hidden="true">'
                    f'</span><span class="b30-say__name">{name}</span></p>'
                    f'<p class="b30-say__text">{rest}</p></div>'
                )
        elif re.fullmatch(r"<em>.*</em>", text):
            aus.append(f'<p class="b30-aside">{text[4:-5]}</p>')
        else:
            aus.append(f"<p>{text}</p>")
        absatz.clear()

    def punkte_schliessen() -> None:
        if not punkte:
            return
        aus.append("<ul>" + "".join(f"<li>{p}</li>" for p in punkte) + "</ul>")
        punkte.clear()

    def tabelle_schliessen() -> None:
        if not tabelle:
            return
        kopf, *rest = tabelle
        zellen = "".join(f"<th scope=\"col\">{z}</th>" for z in kopf)
        koerper_html = "".join(
            "<tr>" + "".join(f"<td>{z}</td>" for z in reihe) + "</tr>" for reihe in rest
        )
        aus.append(
            '<div class="b30-table"><table><thead><tr>'
            + zellen
            + "</tr></thead><tbody>"
            + koerper_html
            + "</tbody></table></div>"
        )
        tabelle.clear()

    def alles_schliessen() -> None:
        absatz_schliessen()
        punkte_schliessen()
        tabelle_schliessen()

    def anker(text: str) -> str:
        grund = slugify(text) or "abschnitt"
        wert = grund
        zaehler = 2
        while wert in benutzte:
            wert = f"{grund}-{zaehler}"
            zaehler += 1
        benutzte.add(wert)
        return wert

    for zeile in zeilen:
        blank = zeile.strip()
        if not blank:
            alles_schliessen()
            continue
        if blank.startswith("|"):
            absatz_schliessen()
            punkte_schliessen()
            spalten = [z.strip() for z in blank.strip("|").split("|")]
            if spalten and all(set(z) <= {"-", ":"} for z in spalten if z):
                continue
            tabelle.append([inline(html.escape(z, quote=False)) for z in spalten])
            continue
        tabelle_schliessen()
        if re.fullmatch(r"-{3,}", blank):
            alles_schliessen()
            aus.append('<hr class="b30-rule">')
            continue
        if blank.startswith("### "):
            alles_schliessen()
            text = inline(html.escape(blank[4:].strip(), quote=False))
            kennung = anker(nur_text(text))
            aus.append(f'<h3 id="{kennung}">{text}</h3>')
            continue
        if blank.startswith("## "):
            alles_schliessen()
            text = inline(html.escape(blank[3:].strip(), quote=False))
            kennung = anker(nur_text(text))
            inhalt.append((kennung, nur_text(text)))
            aus.append(f'<h2 id="{kennung}">{text}</h2>')
            continue
        if blank.startswith("# "):
            alles_schliessen()
            continue
        if blank.startswith(("- ", "* ")):
            absatz_schliessen()
            punkte.append(inline(html.escape(blank[2:].strip(), quote=False)))
            continue
        punkte_schliessen()
        absatz.append(blank)

    alles_schliessen()
    return "\n".join(aus), inhalt



# ---------------------------------------------------- Strukturierte Daten

def schema_block(knoten: list[dict]) -> str:
    """Ein eigener Block. tools/build-schema.py laesst Seiten dieses Bereichs
    stehen, deshalb liegt die Zustaendigkeit hier."""
    graph = [{k: v for k, v in n.items() if v} for n in knoten]
    return (
        '\n<script type="application/ld+json" data-b30-schema>'
        + json.dumps(
            {"@context": "https://schema.org", "@graph": graph},
            ensure_ascii=False, separators=(",", ":"),
        )
        + "</script>"
    )


def webpage_knoten(slug: str, titel: str, geaendert: str) -> dict:
    adresse = f"{HOST}/{slug}"
    return {
        "@type": "WebPage", "@id": adresse + "#webpage", "url": adresse,
        "name": titel,
        "isPartOf": {"@id": f"{HOST}/#website"},
        "publisher": {"@id": f"{HOST}/#organization"},
        "dateModified": geaendert,
    }


def breadcrumb_knoten(slug: str, name: str, bereich: dict) -> dict:
    adresse = f"{HOST}/{slug}"
    eintraege = [
        {"@type": "ListItem", "position": 1, "name": "Startseite", "item": f"{HOST}/"}
    ]
    if slug != bereich["slug"]:
        eintraege.append({
            "@type": "ListItem", "position": 2, "name": bereich["titel"],
            "item": f"{HOST}/{bereich['slug']}",
        })
    eintraege.append(
        {"@type": "ListItem", "position": len(eintraege) + 1, "name": name, "item": adresse}
    )
    return {
        "@type": "BreadcrumbList", "@id": adresse + "#breadcrumb",
        "itemListElement": eintraege,
    }


def beitrag_schema(beitrag: Beitrag, bereich: dict, reihe: Reihe | None) -> str:
    adresse = f"{HOST}/{beitrag.slug}"
    titel = nur_text(beitrag.titel)
    autoren = [{"@type": "Person", "name": name} for name in beitrag.autoren]
    posting = {
        "@type": "BlogPosting", "@id": adresse + "#beitrag",
        "headline": titel,
        "description": beitrag.felder.get("seo-description") or kuerzen(beitrag.einstieg),
        "url": adresse, "inLanguage": "de",
        "author": autoren or {"@id": f"{HOST}/#organization"},
        "publisher": {"@id": f"{HOST}/#organization"},
        "datePublished": beitrag.veroeffentlicht,
        "dateModified": beitrag.aktualisiert or beitrag.veroeffentlicht,
        "mainEntityOfPage": {"@id": adresse + "#webpage"},
    }
    if reihe is not None:
        posting["isPartOf"] = {
            "@type": "CreativeWorkSeries", "name": reihe.titel,
            "url": f"{HOST}/{reihe.slug}",
        }
    return schema_block([
        webpage_knoten(beitrag.slug, titel, beitrag.aktualisiert or beitrag.veroeffentlicht),
        posting,
        breadcrumb_knoten(beitrag.slug, titel, bereich),
    ])


def sammlung_schema(slug: str, titel: str, beschreibung: str, bereich: dict,
                    beitraege: list[Beitrag]) -> str:
    adresse = f"{HOST}/{slug}"
    eintraege = [
        {"@type": "ListItem", "position": i, "url": f"{HOST}/{b.slug}"}
        for i, b in enumerate(beitraege, start=1)
    ]
    sammlung = {
        "@type": "CollectionPage", "@id": adresse + "#sammlung",
        "name": titel, "description": beschreibung, "url": adresse, "inLanguage": "de",
        "isPartOf": {"@id": f"{HOST}/#website"},
        "publisher": {"@id": f"{HOST}/#organization"},
    }
    if eintraege:
        sammlung["mainEntity"] = {
            "@type": "ItemList", "numberOfItems": len(eintraege),
            "itemListElement": eintraege,
        }
    return schema_block([
        webpage_knoten(slug, titel, ""),
        sammlung,
        breadcrumb_knoten(slug, titel, bereich),
    ])


# ------------------------------------------------------------- Datenklassen

@dataclass
class Beitrag:
    datei: Path
    felder: dict[str, str]
    koerper: str
    rumpf: str = ""
    inhalt: list[tuple[str, str]] = field(default_factory=list)

    @property
    def slug(self) -> str:
        return self.felder.get("slug") or slugify(self.titel)

    @property
    def titel(self) -> str:
        return self.felder.get("titel", "Ohne Titel")

    @property
    def untertitel(self) -> str:
        return self.felder.get("untertitel", "")

    @property
    def einstieg(self) -> str:
        return self.felder.get("einstieg", "")

    @property
    def themen(self) -> list[str]:
        return liste(self.felder.get("themen", ""))

    @property
    def autoren(self) -> list[str]:
        return liste(self.felder.get("autoren", ""))

    @property
    def format(self) -> str:
        return self.felder.get("format", "artikel")

    @property
    def reihe(self) -> str:
        return self.felder.get("reihe", "")

    @property
    def reihenfolge(self) -> int:
        try:
            return int(self.felder.get("reihenfolge") or 0)
        except ValueError:
            return 0

    @property
    def veroeffentlicht(self) -> str:
        return datum_iso(self.felder.get("veroeffentlicht", ""))

    @property
    def aktualisiert(self) -> str:
        return datum_iso(self.felder.get("aktualisiert", ""))

    @property
    def entwurf(self) -> bool:
        return self.felder.get("status", "entwurf").strip().lower() != "veroeffentlicht"

    @property
    def lesezeit(self) -> int:
        woerter = len(nur_text(self.koerper).split())
        return max(1, round(woerter / 200))


@dataclass
class Reihe:
    felder: dict[str, str]
    koerper: str

    @property
    def slug(self) -> str:
        return self.felder.get("slug") or slugify(self.titel)

    @property
    def titel(self) -> str:
        return self.felder.get("titel", "Reihe")


# ------------------------------------------------------------------ Laden

def lade_bereich() -> dict:
    return json.loads((INHALTE / "bereich.json").read_text(encoding="utf-8"))


def lade_beitraege() -> list[Beitrag]:
    beitraege: list[Beitrag] = []
    for datei in sorted((INHALTE / "beitraege").glob("*.md")):
        felder, koerper = kopfdaten(datei.read_text(encoding="utf-8"))
        beitrag = Beitrag(datei=datei, felder=felder, koerper=koerper)
        beitrag.rumpf, beitrag.inhalt = markdown(koerper)
        beitraege.append(beitrag)
    return beitraege


def lade_reihen() -> dict[str, Reihe]:
    reihen: dict[str, Reihe] = {}
    ordner = INHALTE / "reihen"
    if not ordner.is_dir():
        return reihen
    for datei in sorted(ordner.glob("*.md")):
        felder, koerper = kopfdaten(datei.read_text(encoding="utf-8"))
        reihe = Reihe(felder=felder, koerper=koerper)
        reihen[reihe.slug] = reihe
    return reihen


# ------------------------------------------------------------ Seitenrahmen

def rahmen() -> tuple[str, str]:
    basis = BASIS.read_text(encoding="utf-8")
    kopf, rest = basis.split('<main id="main">', 1)
    _, fuss = rest.split("</main>", 1)
    return kopf, fuss


def kopf_setzen(
    kopf: str,
    *,
    titel: str,
    beschreibung: str,
    slug: str,
    bereich_slug: str,
    bereich_titel: str,
    noindex: bool,
    feed_slug: str = "",
    schema: str = "",
) -> str:
    adresse = f"{HOST}/{slug}"
    # Der Gauntlet rechnet die Grenze am fertigen Titel: 110 Zeichen, wenn er
    # mit einem Fragezeichen endet, sonst 70. Der Markenzusatz nimmt dem Titel
    # das Fragezeichen, deshalb entfaellt er, sobald er nicht mehr hineinpasst.
    def grenze_fuer(wert: str) -> int:
        return 110 if wert.rstrip().endswith("?") else 70

    seitentitel = f"{titel} · CONCRETE Brandbuilding"
    if len(seitentitel) > grenze_fuer(seitentitel):
        seitentitel = titel
        if len(seitentitel) > grenze_fuer(seitentitel):
            print(f"  Hinweis: Titel von /{slug} ist {len(seitentitel)} Zeichen lang")
    ersetzungen = [
        (r'<meta name="description" content="[^"]*">',
         f'<meta name="description" content="{html.escape(beschreibung, quote=True)}">'),
        (r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{adresse}">'),
        (r"<title>.*?</title>", f"<title>{html.escape(seitentitel)}</title>"),
        (r'<meta property="og:title" content="[^"]*">',
         f'<meta property="og:title" content="{html.escape(seitentitel, quote=True)}">'),
        (r'<meta property="og:description" content="[^"]*">',
         f'<meta property="og:description" content="{html.escape(beschreibung, quote=True)}">'),
        (r'<meta property="og:url" content="[^"]*">',
         f'<meta property="og:url" content="{adresse}">'),
    ]
    for muster, ersatz in ersetzungen:
        kopf = re.sub(muster, ersatz, kopf, count=1)
    # Der Wissensartikel-Bogen traegt eigene Gestaltung, der Bereich seine eigene.
    kopf = kopf.replace(
        '<link rel="stylesheet" href="knowledge-article.css?v=9">',
        f'<link rel="stylesheet" href="{CSS}">',
    )
    # Strukturierte Daten setzt tools/build-schema.py, der Block hier muss weg.
    kopf = re.sub(
        r'\n<script type="application/ld\+json" data-auto-schema>.*?</script>',
        "", kopf, flags=re.S,
    )
    if schema:
        kopf = kopf.replace("</head>", schema + "\n</head>", 1)
    if feed_slug:
        kopf = kopf.replace(
            "</head>",
            f'<link rel="alternate" type="application/rss+xml" '
            f'title="{html.escape(bereich_titel, quote=True)}" '
            f'href="{feed_slug}-feed.xml">\n</head>', 1,
        )
    if noindex:
        kopf = kopf.replace(
            "</head>",
            '<meta name="robots" content="noindex,nofollow">\n</head>', 1,
        )
    kopf = re.sub(
        r"<body([^>]*)>",
        lambda m: (
            f'<body{m.group(1)} data-bereich="{bereich_slug}" '
            f'data-bereich-titel="{html.escape(bereich_titel, quote=True)}">'
        ),
        kopf, count=1,
    )
    return kopf


def fuss_setzen(fuss: str) -> str:
    """Haengt das Bereichsskript hinter das Seitenskript."""
    muster = re.compile(r'(<script src="site\.js\?v=\d+"></script>)')
    if muster.search(fuss):
        return muster.sub(r'\1\n<script src="' + JS + '" defer></script>', fuss, count=1)
    return fuss


# ------------------------------------------------------------- Bausteine

# --------------------------------------------------------------- Bausteine
#
# Die Boards arbeiten mit ineinander liegenden Modulen: eine Ablage traegt eine
# Karte, die Karte traegt kleine Einsaetze. Dazu gehoeren Marken an den
# Sektionskoepfen und eine Segmentleiste fuer den Fortschritt. Die folgenden
# Helfer erzeugen genau diese Bausteine.

SYMBOLE = {
    "reihen": '<path d="M12 3 3 7.5 12 12l9-4.5L12 3Z"/><path d="m3 12.5 9 4.5 9-4.5"/>'
              '<path d="m3 17 9 4.5 9-4.5"/>',
    "beitraege": '<path d="M5 3.5h9.5L19 8v12.5H5z"/><path d="M14 3.5V8h5"/>'
                 '<path d="M8.5 12.5h7"/><path d="M8.5 16h7"/>',
    "verlauf": '<path d="M5 6h14"/><path d="M5 12h14"/><path d="M5 18h14"/>'
               '<circle cx="9" cy="6" r="1.8"/><circle cx="15" cy="12" r="1.8"/>'
               '<circle cx="11" cy="18" r="1.8"/>',
    "wichtig": '<path d="m12 3.5 2.6 5.4 5.9.8-4.3 4.2 1 5.9-5.2-2.8-5.2 2.8 1-5.9L3.5 9.7l5.9-.8z"/>',
    "themen": '<path d="M3.5 11.4V4.5h6.9l10.1 10.1-6.9 6.9z"/><circle cx="7.6" cy="8.1" r="1.4"/>',
    "blick": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
}


def marke(name: str) -> str:
    """Die Marke am Sektionskopf: Bogen mit Coral-Symbol, wie auf den Boards."""
    pfad = SYMBOLE.get(name, SYMBOLE["beitraege"])
    return (
        '<span class="b30-marke" aria-hidden="true">'
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" '
        f'stroke-linecap="round" stroke-linejoin="round">{pfad}</svg></span>'
    )


def sektionskopf(symbol: str, titel: str, unterzeile: str = "") -> str:
    """Marke links, Titel und optional ein Satz daneben."""
    zusatz = f'<p class="b30-sh__text">{html.escape(unterzeile)}</p>' if unterzeile else ""
    return (
        f'<div class="b30-sh">{marke(symbol)}'
        f'<div><h2>{html.escape(titel)}</h2>{zusatz}</div></div>'
    )


def fakten(paare: list[tuple[str, str]]) -> str:
    """Kleine Einsaetze in einer Karte: links die Bezeichnung, rechts der Wert."""
    zeilen = "".join(
        f"<div><span>{html.escape(name)}</span><b>{wert}</b></div>"
        for name, wert in paare if wert
    )
    return f'<div class="b30-facts">{zeilen}</div>' if zeilen else ""


def verlaufsleiste(geschwister: list[Beitrag], aktuell: str = "") -> str:
    """Segmentleiste: was steht, woran wir gerade sind, was noch offen ist."""
    if len(geschwister) < 2:
        return ""
    teile = []
    for b in geschwister:
        if b.slug == aktuell:
            art = "jetzt"
        elif b.entwurf:
            art = "offen"
        else:
            art = "fertig"
        teile.append(f'<i class="b30-mini__{art}"></i>')
    return f'<div class="b30-mini" aria-hidden="true">{"".join(teile)}</div>'


def blick(titel: str, paare: list[tuple[str, str]], leiste: str = "") -> str:
    """Die Karte Auf einen Blick, wie auf der Boarduebersicht."""
    inhalt = fakten(paare)
    if not inhalt and not leiste:
        return ""
    return (
        '<aside class="b30-blick b30-sheet rv rv-d2">'
        f'<h2 class="b30-blick__titel">{html.escape(titel)}</h2>'
        f"{inhalt}{leiste}</aside>"
    )



def themen_zeile(beitrag: Beitrag, bereich: dict) -> str:
    if not beitrag.themen:
        return ""
    ziel = bereich["slug"]
    knoepfe = "".join(
        f'<a class="b30-tag b30-chip" href="{ziel}?thema={slugify(t)}">{html.escape(t)}</a>'
        for t in beitrag.themen
    )
    return f'<p class="b30-tags"><span class="b30-tags__label">Themen</span>{knoepfe}</p>'


def autoren_zeile(beitrag: Beitrag, bereich: dict) -> str:
    """Namen mit Portraets, damit sichtbar ist, wer hier spricht."""
    if not beitrag.autoren:
        return ""
    bilder = []
    teile = []
    for name in beitrag.autoren:
        angaben = bereich["autoren"].get(name, {})
        if angaben.get("bild"):
            bilder.append(
                f'<img src="{angaben["bild"]}" alt="" width="{angaben["bild_w"]}" '
                f'height="{angaben["bild_h"]}" decoding="async">'
            )
        if angaben.get("profil"):
            teile.append(f'<a href="{angaben["profil"]}">{html.escape(name)}</a>')
        else:
            teile.append(html.escape(name))
    beteiligte = liste(beitrag.felder.get("beteiligte", ""))

    # Ist jemand von aussen beteiligt, wird daraus eine Besetzung: wer hat hier
    # gesprochen. Sonst reicht die Zeile mit den Namen.
    if beteiligte:
        koepfe = []
        for name in beitrag.autoren:
            angaben = bereich["autoren"].get(name, {})
            bild = (
                f'<img src="{angaben["bild"]}" alt="" width="{angaben["bild_w"]}" '
                f'height="{angaben["bild_h"]}" decoding="async">'
                if angaben.get("bild") else '<span class="b30-cast__disc"></span>'
            )
            koepfe.append(
                '<li class="b30-cast__one">'
                f'<span class="b30-cast__face" aria-hidden="true">{bild}</span>'
                f'<span class="b30-cast__name">{html.escape(name)}</span>'
                f'<span class="b30-cast__rolle">{html.escape(angaben.get("rolle", ""))}</span>'
                "</li>"
            )
        for name in beteiligte:
            koepfe.append(
                '<li class="b30-cast__one b30-cast__one--maschine">'
                '<span class="b30-cast__face" aria-hidden="true">'
                '<span class="b30-cast__disc"></span></span>'
                f'<span class="b30-cast__name">{html.escape(name)}</span>'
                '<span class="b30-cast__rolle">Sprachmodell</span>'
                "</li>"
            )
        return (
            '<div class="b30-cast"><ul class="b30-cast__list">'
            + "".join(koepfe) + "</ul></div>"
        )

    vignette = (
        f'<span class="b30-faces" aria-hidden="true">{"".join(bilder)}</span>'
        if bilder else ""
    )
    return (
        f'<p class="b30-autoren">{vignette}'
        f'<span>Von {" und ".join(teile)}.</span></p>'
    )


def rueckmeldung(beitrag: Beitrag, bereich: dict) -> str:
    empfaenger = bereich["rueckmeldung_an"]
    betreff = bereich["rueckmeldung_betreff"] + nur_text(beitrag.titel)
    adresse = (
        "mailto:" + empfaenger
        + "?subject=" + betreff.replace(" ", "%20").replace("&", "%26").replace("?", "%3F")
    )
    return (
        '<div class="b30-react">'
        f'<a class="link-arrow" href="{adresse}">Antworten</a>'
        f'<button class="b30-react__copy b30-chip" type="button" data-kopieren="{HOST}/{beitrag.slug}">'
        "Link kopieren</button>"
        "</div>"
    )


def inhaltsverzeichnis(beitrag: Beitrag) -> str:
    if len(beitrag.inhalt) < 3:
        return ""
    punkte = "".join(
        f'<li><a href="#{kennung}">{html.escape(text)}</a></li>'
        for kennung, text in beitrag.inhalt
    )
    return (
        '<aside class="b30-toc" aria-label="Inhalt">'
        '<span class="b30-toc__label">In diesem Beitrag</span>'
        f"<ol>{punkte}</ol></aside>"
    )


def nachbarn(beitrag: Beitrag, geschwister: list[Beitrag], reihe: Reihe | None) -> str:
    if reihe is None or not geschwister:
        return ""
    stelle = [b.slug for b in geschwister].index(beitrag.slug)
    vorher = geschwister[stelle - 1] if stelle > 0 else None
    nachher = geschwister[stelle + 1] if stelle + 1 < len(geschwister) else None
    if not vorher and not nachher:
        return ""
    teile = []
    if vorher:
        teile.append(
            f'<a class="b30-nav__prev b30-sheet b30-sheet--lift" href="{vorher.slug}">'
            '<span class="b30-nav__label">Vorheriger Beitrag</span>'
            f"<span class=\"b30-nav__titel\">{html.escape(nur_text(vorher.titel))}</span></a>"
        )
    if nachher:
        teile.append(
            f'<a class="b30-nav__next b30-sheet b30-sheet--lift" href="{nachher.slug}">'
            '<span class="b30-nav__label">Nächster Beitrag</span>'
            f"<span class=\"b30-nav__titel\">{html.escape(nur_text(nachher.titel))}</span></a>"
        )
    return '<nav class="b30-nav" aria-label="Reihe">' + "".join(teile) + "</nav>"


# --------------------------------------------------------------- Seiten

def beitragsseite(
    beitrag: Beitrag,
    bereich: dict,
    reihe: Reihe | None,
    geschwister: list[Beitrag],
    kopf: str,
    fuss: str,
) -> str:
    beschreibung = beitrag.felder.get("seo-description") or kuerzen(beitrag.einstieg)
    seiten_titel = beitrag.felder.get("seo-titel") or nur_text(beitrag.titel)
    seiten_titel = seiten_titel.replace(" – ", " · ").replace(" — ", " · ")
    reihen_zeile = ""
    if reihe is not None:
        schritt = beitrag.felder.get("schritt", "")
        zusatz = f" · {html.escape(schritt)}" if schritt else ""
        reihen_zeile = (
            f'<p class="b30-reihe"><a href="{reihe.slug}">{html.escape(reihe.titel)}</a>'
            f"{zusatz}</p>"
        )
    untertitel = (
        f'<p class="b30-deck">{inline(html.escape(beitrag.untertitel, quote=False))}</p>'
        if beitrag.untertitel else ""
    )
    toc = inhaltsverzeichnis(beitrag)
    layout_klasse = "b30-layout" + (" b30-layout--toc" if toc else "")

    # Auf einen Blick: dieselben Angaben wie vorher in der Metazeile, jetzt als
    # Einsaetze in einer eigenen Karte neben dem Titel.
    iso = beitrag.veroeffentlicht
    datum_wert = (
        f'<time datetime="{iso}">{datum_lesbar(iso)}</time>' if iso
        else '<span class="b30-meta__entwurf">Entwurf</span>'
    )
    angaben: list[tuple[str, str]] = [
        ("Format", html.escape(bereich["formate"].get(beitrag.format, beitrag.format.title()))),
        ("Datum", datum_wert),
        ("Lesezeit", f"{beitrag.lesezeit} Min."),
    ]
    if beitrag.aktualisiert and beitrag.aktualisiert != iso:
        angaben.append(
            ("Aktualisiert",
             f'<time datetime="{beitrag.aktualisiert}">{datum_lesbar(beitrag.aktualisiert)}</time>')
        )
    if reihe is not None:
        schritt = beitrag.felder.get("schritt", "")
        angaben.append(
            ("Reihe",
             f'<a href="{reihe.slug}">{html.escape(reihe.titel)}</a>'
             + (f" · {html.escape(schritt)}" if schritt else ""))
        )
    blick_block = blick(
        "Beitrag auf einen Blick",
        angaben,
        verlaufsleiste(geschwister, beitrag.slug) if reihe is not None else "",
    )

    main = f"""<main id="main">
<article class="b30-article" data-format="{html.escape(beitrag.format, quote=True)}" data-autoren="{html.escape("|".join(beitrag.autoren), quote=True)}" data-datum="{beitrag.veroeffentlicht}" data-geaendert="{beitrag.aktualisiert}" data-reihe="{html.escape(reihe.titel if reihe else "", quote=True)}">
<header class="b30-head b30-tray" data-screen-label="{html.escape(bereich['titel'], quote=True)}"><div class="container b30-head__grid">
<div class="b30-head__card b30-sheet rv">
<p class="b30-eyebrow"><a href="{bereich['slug']}">{html.escape(bereich['titel'])}</a></p>
{reihen_zeile}
<h1>{inline(html.escape(nur_text(beitrag.titel), quote=False))}</h1>
{untertitel}
{autoren_zeile(beitrag, bereich)}
</div>
{blick_block}
</div></header>
<div class="container {layout_klasse}">
{toc}
<div class="b30-copy rv">
{beitrag.rumpf}
</div>
</div>
<footer class="b30-foot b30-tray"><div class="container">
<div class="b30-foot__card b30-sheet rv">
{themen_zeile(beitrag, bereich)}
{rueckmeldung(beitrag, bereich)}
</div>
{nachbarn(beitrag, geschwister, reihe)}
<p class="b30-back"><a class="link-arrow" href="{bereich['slug']}">Alle Beiträge</a></p>
</div></footer>
</article>
</main>"""
    seiten_kopf = kopf_setzen(
        kopf,
        titel=seiten_titel,
        beschreibung=beschreibung,
        slug=beitrag.slug,
        bereich_slug=bereich["slug"],
        bereich_titel=bereich["titel"],
        noindex=beitrag.entwurf,
        schema=beitrag_schema(beitrag, bereich, reihe),
    )
    return seiten_kopf + main + fuss_setzen(fuss)


def eintrag_meta(beitrag: Beitrag, bereich: dict) -> str:
    label = bereich["formate"].get(beitrag.format, beitrag.format.title())
    iso = beitrag.veroeffentlicht
    datum = (
        f'<time datetime="{iso}">{datum_lesbar(iso)}</time>' if iso
        else '<span class="b30-meta__entwurf">Entwurf</span>'
    )
    return (
        f'<span class="b30-eintrag__format">{html.escape(label)}</span>{datum}'
    )


def karte(beitrag: Beitrag, bereich: dict, hervorgehoben: bool = False) -> str:
    """Ein Eintrag im Verzeichnis. Der erste bekommt die Groesse, der Rest die
    Ruhe. Keine Kacheln: der Bereich ist ein Verlauf, keine Galerie."""
    themen = " ".join(slugify(t) for t in beitrag.themen)
    gemeinsam = (
        f'data-format="{html.escape(beitrag.format, quote=True)}" '
        f'data-themen="{html.escape(themen, quote=True)}"'
    )
    if hervorgehoben:
        return f"""<li class="b30-eintrag b30-eintrag--leit b30-sheet b30-sheet--lift rv" {gemeinsam}>
<a href="{beitrag.slug}">
<p class="b30-eintrag__meta">{eintrag_meta(beitrag, bereich)}</p>
<h3 class="b30-eintrag__titel">{html.escape(nur_text(beitrag.titel))}</h3>
<p class="b30-eintrag__text">{html.escape(kuerzen(beitrag.einstieg, 220))}</p>
<span class="link-arrow">Lesen</span>
</a></li>"""
    return f"""<li class="b30-eintrag b30-sheet b30-sheet--lift rv" {gemeinsam}>
<a href="{beitrag.slug}">
<p class="b30-eintrag__meta">{eintrag_meta(beitrag, bereich)}</p>
<span class="b30-eintrag__haupt">
<span class="b30-eintrag__titel">{html.escape(nur_text(beitrag.titel))}</span>
<span class="b30-eintrag__text">{html.escape(kuerzen(beitrag.einstieg, 150))}</span>
</span>
</a></li>"""


def reihenseite(
    reihe: Reihe,
    bereich: dict,
    beitraege: list[Beitrag],
    kopf: str,
    fuss: str,
) -> str:
    """Eigenstaendig teilbarer Einstieg in einen zusammenhaengenden Verlauf."""
    verlauf = sorted(beitraege, key=lambda b: b.reihenfolge)
    rumpf, _ = markdown(reihe.koerper)
    stand = reihe.felder.get("stand", "")
    stand_block = (
        f'<div class="b30-state"><span class="b30-state__label">Aktueller Stand</span>'
        f"<p>{inline(html.escape(stand, quote=False))}</p></div>"
        if stand else ""
    )
    zugaenge = ""
    if verlauf:
        zugaenge = (
            '<div class="b30-entry">'
            f'<a class="button button--solid" href="{verlauf[0].slug}">Von vorne lesen</a>'
            f'<a class="button" href="{verlauf[-1].slug}">Neuester Beitrag</a>'
            "</div>"
        )
    veroeffentlicht = [b for b in verlauf if not b.entwurf]
    letzte = max((b.veroeffentlicht for b in veroeffentlicht if b.veroeffentlicht), default="")
    blick_block = ""
    if verlauf:
        blick_block = (
            '<aside class="b30-blick b30-sheet rv rv-d2">'
            '<h2 class="b30-blick__titel">Die Reihe auf einen Blick</h2>'
            + fakten([
                ("Beiträge", str(len(verlauf))),
                ("Veröffentlicht", str(len(veroeffentlicht))),
                ("Zuletzt", datum_lesbar(letzte) if letzte else "noch nichts"),
            ])
            + verlaufsleiste(verlauf)
            + stand_block
            + "</aside>"
        )

    meilensteine = [s.strip() for s in reihe.felder.get("meilensteine", "").split(",") if s.strip()]
    bekannt = {b.slug: b for b in verlauf}
    gewaehlt = [bekannt[s] for s in meilensteine if s in bekannt]
    meilenstein_block = ""
    if gewaehlt:
        eintraege = "\n".join(karte(b, bereich) for b in gewaehlt)
        meilenstein_block = f"""<section class="b30-list b30-tray" data-screen-label="Wichtige Beiträge"><div class="container">
{sektionskopf("wichtig", "Wichtige Beiträge", "Die Stellen, an denen sich etwas entschieden hat.")}
<ul class="b30-liste">
{eintraege}
</ul>
</div></section>"""
    verlauf_block = ""
    if verlauf:
        schritte = "".join(
            f'<li class="b30-step b30-sheet b30-sheet--lift"><a href="{b.slug}">'
            f'<span class="b30-step__nr">{b.felder.get("schritt") or b.reihenfolge:02}</span>'
            f'<span class="b30-step__titel">{html.escape(nur_text(b.titel))}</span>'
            + (
                f'<time class="b30-step__datum" datetime="{b.veroeffentlicht}">'
                f"{datum_lesbar(b.veroeffentlicht)}</time>"
                if b.veroeffentlicht
                else '<span class="b30-meta__entwurf">Entwurf</span>'
            )
            + "</a></li>"
            for b in verlauf
        )
        verlauf_block = f"""<section class="b30-course b30-tray" data-screen-label="Verlauf"><div class="container">
{sektionskopf("verlauf", "Der Verlauf", "Alle Beiträge der Reihe in der Reihenfolge, in der sie entstanden sind.")}
<ol class="b30-steps">{schritte}</ol>
</div></section>"""
    main = f"""<main id="main">
<section class="b30-hero b30-tray" data-screen-label="{html.escape(reihe.titel, quote=True)}"><div class="container b30-head__grid">
<div class="b30-head__card b30-sheet rv">
<p class="b30-eyebrow"><a href="{bereich['slug']}">{html.escape(bereich['titel'])}</a></p>
<h1>{html.escape(reihe.titel)}</h1>
<p class="b30-hero__deck">{html.escape(reihe.felder.get('untertitel', ''))}</p>
<div class="b30-copy b30-hero__lead">{rumpf}</div>
{zugaenge}
</div>
{blick_block}
</div></section>
{meilenstein_block}
{verlauf_block}
<section class="b30-foot b30-tray"><div class="container">
<div class="b30-cta rv"><p class="b30-cta__titel">Dranbleiben</p>
<p class="b30-cta__text">Jeder neue Beitrag dieser Reihe läuft über den Feed.</p>
<a class="b30-cta__link" href="{reihe.slug}-feed.xml">Diese Reihe abonnieren</a></div>
<p class="b30-back"><a class="link-arrow" href="{bereich['slug']}">Alle Beiträge</a></p>
</div></section>
</main>"""
    offen = not any(not b.entwurf for b in verlauf)
    seiten_kopf = kopf_setzen(
        kopf,
        titel=reihe.felder.get("seo-titel") or reihe.titel,
        beschreibung=reihe.felder.get("seo-description") or kuerzen(nur_text(rumpf)),
        slug=reihe.slug,
        bereich_slug=bereich["slug"],
        bereich_titel=reihe.titel,
        noindex=offen or reihe.felder.get("status", "entwurf").strip().lower() != "veroeffentlicht",
        feed_slug=reihe.slug,
        schema=sammlung_schema(
            reihe.slug, reihe.titel,
            reihe.felder.get("seo-description", ""), bereich, verlauf,
        ),
    )
    return seiten_kopf + main + fuss_setzen(fuss)


def pager(bereich: dict, seite: int, gesamt: int) -> str:
    """Seitennavigation aus echten Links, damit jede Seite erreichbar bleibt."""
    if gesamt < 2:
        return ""
    def adresse(nummer: int) -> str:
        return bereich["slug"] if nummer == 1 else f'{bereich["slug"]}-{nummer}'
    teile = []
    if seite > 1:
        teile.append(
            f'<a class="link-arrow b30-pager__prev" href="{adresse(seite - 1)}">Neuere Beiträge</a>'
        )
    teile.append(f'<span class="b30-pager__stand">Seite {seite} von {gesamt}</span>')
    if seite < gesamt:
        teile.append(
            f'<a class="link-arrow" href="{adresse(seite + 1)}">Ältere Beiträge</a>'
        )
    return (
        '<nav class="b30-pager" aria-label="Seiten der Übersicht">'
        + "".join(teile) + "</nav>"
    )


def uebersichtsseite(
    bereich: dict,
    beitraege: list[Beitrag],
    reihen: dict[str, Reihe],
    kopf: str,
    fuss: str,
    seite: int = 1,
    gesamt: int = 1,
    alle_formate: list[str] | None = None,
    alle_themen: list[str] | None = None,
) -> str:
    sichtbar = beitraege
    formate = alle_formate if alle_formate is not None else sorted({b.format for b in sichtbar})
    themen = alle_themen if alle_themen is not None else sorted({t for b in sichtbar for t in b.themen})
    format_knoepfe = "".join(
        f'<button class="b30-filter__btn b30-chip" type="button" data-filter="format" '
        f'data-wert="{html.escape(f, quote=True)}">'
        f'{html.escape(bereich["formate"].get(f, f.title()))}</button>'
        for f in formate
    )
    thema_knoepfe = "".join(
        f'<button class="b30-filter__btn b30-chip" type="button" data-filter="thema" '
        f'data-wert="{slugify(t)}">{html.escape(t)}</button>'
        for t in themen
    )
    karten = "\n".join(
        karte(b, bereich, hervorgehoben=(i == 0 and seite == 1))
        for i, b in enumerate(sichtbar)
    )
    reihen_block = ""
    aktive_reihen = (
        [r for slug, r in reihen.items() if any(b.reihe == slug for b in sichtbar)]
        if seite == 1 else []
    )
    if aktive_reihen:
        eintraege = "".join(
            f'<li class="b30-serie b30-sheet b30-sheet--lift rv"><a href="{r.slug}">'
            f'<span class="b30-serie__titel">{html.escape(r.titel)}</span>'
            f'<span class="b30-serie__text">'
            f'{html.escape(kuerzen(r.felder.get("stand") or r.felder.get("untertitel", ""), 170))}'
            "</span>"
            '<span class="b30-serie__mehr">Zur Reihe</span>'
            "</a></li>"
            for r in aktive_reihen
        )
        reihen_block = f"""<section class="b30-series b30-tray" data-screen-label="Reihen"><div class="container">
{sektionskopf("reihen", "Woran wir arbeiten", "Zusammenhängende Verläufe, die weitergeschrieben werden.")}
<ul class="b30-series__list">{eintraege}</ul>
</div></section>"""
    leer = (
        '<p class="b30-empty" hidden>Zu dieser Auswahl gibt es noch keinen Beitrag. '
        '<button class="b30-empty__reset b30-chip" type="button">Auswahl zurücksetzen</button></p>'
    )
    filter_block = ""
    if format_knoepfe or thema_knoepfe:
        filter_block = f"""<div class="b30-filter" data-filter-root>
<div class="b30-filter__group"><span class="b30-filter__label">Format</span>{format_knoepfe}</div>
<div class="b30-filter__group"><span class="b30-filter__label">Thema</span>{thema_knoepfe}</div>
<button class="b30-filter__reset b30-chip" type="button" hidden>Zurücksetzen</button>
</div>"""
    offen = [b for b in sichtbar if not b.entwurf]
    letzte = max((b.veroeffentlicht for b in offen if b.veroeffentlicht), default="")
    blick_block = blick(
        "Der Bereich auf einen Blick",
        [
            ("Beiträge", str(len(sichtbar))),
            ("Reihen", str(len(aktive_reihen)) if aktive_reihen else ""),
            ("Formate", str(len(formate)) if formate else ""),
            ("Zuletzt", datum_lesbar(letzte) if letzte else "noch nichts"),
        ],
    ) if seite == 1 else ""
    abo_block = (
        '<div class="b30-cta rv">'
        '<p class="b30-cta__titel">Nichts verpassen</p>'
        '<p class="b30-cta__text">Neue Beiträge kommen als RSS-Feed. '
        'E-Mail-Updates folgen später.</p>'
        f'<a class="b30-cta__link" href="{bereich["slug"]}-feed.xml">Diesen Bereich abonnieren</a>'
        "</div>"
    )

    main = f"""<main id="main">
<section class="b30-hero b30-tray" data-screen-label="{html.escape(bereich['titel'], quote=True)}"><div class="container b30-head__grid">
<div class="b30-head__card b30-sheet rv">
<p class="b30-eyebrow">{html.escape(bereich['eyebrow'])}</p>
<h1>{html.escape(bereich['titel'])}</h1>
<p class="b30-hero__deck">{html.escape(bereich['untertitel'])}</p>
<p class="b30-hero__lead">{html.escape(bereich['einleitung'])}</p>
</div>
{blick_block}
</div></section>
{reihen_block}
<section class="b30-list b30-tray" data-screen-label="Beiträge"><div class="container">
{sektionskopf("beitraege", "Beiträge", "Notizen, Recherchen und Gespräche, in der Reihenfolge ihres Entstehens.")}
{filter_block}
{leer}
<ul class="b30-liste">
{karten}
</ul>
{pager(bereich, seite, gesamt)}
{abo_block}
</div></section>
</main>"""
    seiten_kopf = kopf_setzen(
        kopf,
        titel=bereich["titel"],
        beschreibung=kuerzen(bereich["einleitung"]),
        slug=bereich["slug"] if seite == 1 else f'{bereich["slug"]}-{seite}',
        bereich_slug=bereich["slug"],
        bereich_titel=bereich["titel"],
        noindex=not any(not b.entwurf for b in sichtbar),
        feed_slug=bereich["slug"],
        schema=sammlung_schema(
            bereich["slug"], bereich["titel"],
            kuerzen(bereich["einleitung"]), bereich, sichtbar,
        ),
    )
    return seiten_kopf + main + fuss_setzen(fuss)


# ------------------------------------------------------------------ Feed

WOCHENTAGE = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
MONATSKUERZEL = ["", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug",
                 "Sep", "Oct", "Nov", "Dec"]


def rfc822(iso: str) -> str:
    import datetime
    jahr, monat, tag = (int(t) for t in iso.split("-"))
    stunde = datetime.date(jahr, monat, tag)
    return (
        f"{WOCHENTAGE[stunde.weekday()]}, {tag:02d} {MONATSKUERZEL[monat]} {jahr} "
        "09:00:00 +0100"
    )


def feed(titel: str, beschreibung: str, slug: str, beitraege: list[Beitrag]) -> str:
    eintraege = []
    for beitrag in beitraege:
        adresse = f"{HOST}/{beitrag.slug}"
        datum = (
            f"<pubDate>{rfc822(beitrag.veroeffentlicht)}</pubDate>"
            if beitrag.veroeffentlicht else ""
        )
        eintraege.append(
            "<item>"
            f"<title>{html.escape(nur_text(beitrag.titel))}</title>"
            f"<link>{adresse}</link>"
            f'<guid isPermaLink="true">{adresse}</guid>'
            f"<description>{html.escape(kuerzen(beitrag.einstieg, 300))}</description>"
            f"{datum}"
            "</item>"
        )
    return (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>'
        f"<title>{html.escape(titel)}</title>"
        f"<link>{HOST}/{slug}</link>"
        f"<description>{html.escape(beschreibung)}</description>"
        "<language>de-DE</language>"
        f'<atom:link href="{HOST}/{slug}-feed.xml" rel="self" type="application/rss+xml"/>'
        + "".join(eintraege)
        + "</channel></rss>\n"
    )



# ------------------------------------------------- Modul auf der Startseite

def startseiten_modul(bereich: dict, beitraege: list[Beitrag], reihen: dict) -> str:
    """Baut das steuerbare Modul in index.html ein oder entfernt es wieder.

    Ohne freigegebenen Inhalt oder mit unveroeffentlichtem Ziel bleibt es aus.
    Ist es aus und steht auch nichts in der Datei, wird index.html nicht
    angefasst."""
    angaben = bereich.get("startseiten_modul", {})
    datei = ROOT / "index.html"
    text = datei.read_text(encoding="utf-8")
    anfang, ende = "<!-- b30-modul -->", "<!-- /b30-modul -->"
    vorhanden = anfang in text and ende in text

    ziel = (angaben.get("ziel") or "").strip()
    gueltig = {b.slug for b in beitraege if not b.entwurf} | {
        s for s, r in reihen.items()
        if r.felder.get("status", "").strip().lower() == "veroeffentlicht"
        and any(b.reihe == s and not b.entwurf for b in beitraege)
    }
    an = bool(
        angaben.get("aktiv")
        and angaben.get("titel")
        and ziel in gueltig
    )

    if not an:
        if not vorhanden:
            return ""
        start = text.index(anfang)
        schluss = text.index(ende) + len(ende)
        # Genau die Zeilenschaltung zuruecknehmen, die beim Einsetzen dazukam.
        rest = text[schluss:]
        if rest.startswith("\n"):
            rest = rest[1:]
        datei.write_text(text[:start] + rest, encoding="utf-8")
        return "index.html (Modul entfernt)"

    bild = ""
    if angaben.get("bild"):
        bild = (
            f'<figure class="rv-media"><img src="{angaben["bild"]}" '
            f'alt="{html.escape(angaben.get("bild_alt", ""), quote=True)}" '
            f'width="{angaben.get("bild_w") or 1400}" '
            f'height="{angaben.get("bild_h") or 933}" loading="lazy" decoding="async"></figure>'
        )
    dachzeile = (
        f'<p class="eyebrow rv">{html.escape(angaben["dachzeile"])}</p>'
        if angaben.get("dachzeile") else ""
    )
    block = f"""{anfang}
<section class="section b30-promo" data-screen-label="{html.escape(bereich['titel'], quote=True)}">
<style>.b30-promo .split{{align-items:center}}.b30-promo h2{{max-width:18ch}}.b30-promo p{{margin-top:var(--s3);max-width:52ch}}.b30-promo .link-arrow{{margin-top:var(--s4)}}.b30-promo figure{{margin:0}}.b30-promo img{{width:100%;height:auto;display:block;aspect-ratio:3/2;object-fit:cover}}</style>
<div class="container split">
<div class="rv">
{dachzeile}
<h2>{html.escape(angaben['titel'])}</h2>
<p class="big-copy">{html.escape(angaben.get('text', ''))}</p>
<a class="link-arrow" href="{ziel}">{html.escape(angaben.get('linktext') or 'Mehr lesen')}</a>
</div>
{bild}
</div></section>
{ende}"""

    marke = angaben.get("vor_sektion", "")
    if vorhanden:
        start = text.index(anfang)
        schluss = text.index(ende) + len(ende)
        neu = text[:start] + block + text[schluss:]
    else:
        suche = f'<section class="sec'
        stelle = -1
        if marke:
            treffer = re.search(
                r'<section\b[^>]*data-screen-label="' + re.escape(marke) + r'"', text
            )
            if treffer:
                stelle = treffer.start()
        if stelle < 0:
            print(f"  Startseiten-Modul: Abschnitt '{marke}' nicht gefunden, nichts geaendert")
            return ""
        neu = text[:stelle] + block + "\n" + text[stelle:]
    datei.write_text(neu, encoding="utf-8")
    return "index.html (Modul gesetzt)"


# ------------------------------------------------------------------ Lauf

def main() -> int:
    mit_entwuerfen = "--mit-entwuerfen" in sys.argv
    nur_liste = "--liste" in sys.argv

    bereich = lade_bereich()
    for name, angaben in bereich.get("autoren", {}).items():
        ruf = angaben.get("ruf") or name.split()[0]
        STIMMEN[slugify(ruf)] = angaben
    alle = lade_beitraege()
    reihen = lade_reihen()

    doppelte = [s for s in {b.slug for b in alle} if [x.slug for x in alle].count(s) > 1]
    if doppelte:
        print("Doppelte Adressen: " + ", ".join(sorted(doppelte)))
        return 1
    for beitrag in alle:
        if beitrag.reihe and beitrag.reihe not in reihen:
            print(f"{beitrag.datei.name}: Reihe '{beitrag.reihe}' fehlt in _inhalte/reihen")
            return 1

    uebersicht = [b for b in alle if not b.entwurf or mit_entwuerfen]
    uebersicht.sort(key=lambda b: (b.veroeffentlicht or "9999", b.reihenfolge), reverse=True)

    if nur_liste:
        print(f"Bereich: {bereich['titel']} unter /{bereich['slug']}")
        for beitrag in alle:
            zustand = "Entwurf" if beitrag.entwurf else beitrag.veroeffentlicht or "ohne Datum"
            print(f"  {beitrag.slug:36} {zustand:12} {beitrag.format:14} {beitrag.lesezeit} Min.")
        return 0

    kopf, fuss = rahmen()
    geschrieben: list[str] = []

    for beitrag in alle:
        reihe = reihen.get(beitrag.reihe)
        geschwister = sorted(
            [b for b in alle if b.reihe == beitrag.reihe and (not b.entwurf or mit_entwuerfen)],
            key=lambda b: b.reihenfolge,
        )
        seite = beitragsseite(beitrag, bereich, reihe, geschwister, kopf, fuss)
        ziel = ROOT / f"{bereich['beitrag_prefix']}{beitrag.slug}.html"
        ziel.write_text(seite, encoding="utf-8")
        geschrieben.append(ziel.name)

    for slug, reihe in reihen.items():
        zugehoerig = [b for b in alle if b.reihe == slug and (not b.entwurf or mit_entwuerfen)]
        if not zugehoerig:
            continue
        ziel = ROOT / f"{slug}.html"
        ziel.write_text(
            reihenseite(reihe, bereich, zugehoerig, kopf, fuss), encoding="utf-8"
        )
        geschrieben.append(ziel.name)

    groesse = max(1, int(bereich.get("seiten_groesse", 12)))
    bloecke = [uebersicht[i:i + groesse] for i in range(0, len(uebersicht), groesse)] or [[]]
    formate = sorted({b.format for b in uebersicht})
    themen = sorted({t for b in uebersicht for t in b.themen})
    for nummer, teil in enumerate(bloecke, start=1):
        name = bereich["slug"] if nummer == 1 else f'{bereich["slug"]}-{nummer}'
        ziel = ROOT / f"{name}.html"
        ziel.write_text(
            uebersichtsseite(
                bereich, teil, reihen, kopf, fuss,
                seite=nummer, gesamt=len(bloecke),
                alle_formate=formate, alle_themen=themen,
            ),
            encoding="utf-8",
        )
        geschrieben.append(ziel.name)

    startseite = startseiten_modul(bereich, uebersicht, reihen)
    if startseite:
        geschrieben.append(startseite)

    # Feeds enthalten nur veroeffentlichte Beitraege, unabhaengig von --mit-entwuerfen.
    offen = [b for b in alle if not b.entwurf]
    offen.sort(key=lambda b: b.veroeffentlicht or "", reverse=True)
    (ROOT / f"{bereich['slug']}-feed.xml").write_text(
        feed(bereich["titel"], bereich["untertitel"], bereich["slug"], offen),
        encoding="utf-8",
    )
    geschrieben.append(f"{bereich['slug']}-feed.xml")
    for slug, reihe in reihen.items():
        zugehoerig = [b for b in offen if b.reihe == slug]
        (ROOT / f"{slug}-feed.xml").write_text(
            feed(reihe.titel, reihe.felder.get("untertitel", ""), slug, zugehoerig),
            encoding="utf-8",
        )
        geschrieben.append(f"{slug}-feed.xml")

    print(f"{len(geschrieben)} Dateien geschrieben:")
    for name in geschrieben:
        print(f"  {name}")
    entwuerfe = [b.slug for b in alle if b.entwurf]
    if entwuerfe:
        print(
            f"Entwuerfe mit noindex, nicht in der Uebersicht ohne --mit-entwuerfen: "
            + ", ".join(entwuerfe)
        )
    print("Sitemap und Navigation bleiben unangetastet.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
