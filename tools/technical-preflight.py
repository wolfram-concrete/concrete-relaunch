#!/usr/bin/env python3
"""Static technical preflight for the CONCRETE relaunch.

The script only reads the repository. It validates the URLs declared in the
sitemap and the local dependencies referenced by those pages. The repository
is the production source, so accidental ``noindex`` directives are a hard
failure. Vercel routing and further SEO-specific rules remain covered by
seo-gauntlet.py.
"""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse
from xml.etree import ElementTree


ROOT = Path(__file__).resolve().parents[1]
EXPECTED_CACHE_VERSION = "265"
EXPECTED_CASE_CACHE_VERSION = "265"
CONSENT_SCRIPT = "consent-v10.js"
ATTRIBUTION_SCRIPT = "attribution-v3.js"
# Von Vercel zur Laufzeit ausgeliefert, liegt nicht im Repo.
RUNTIME_RESOURCES = ("/_vercel/",)
LOCAL_HOSTS = {"concrete-designs.de", "www.concrete-designs.de"}
URL_RE = re.compile(r"url\(\s*(['\"]?)([^)'\"]+)\1\s*\)", re.I)
JSON_LD_RE = re.compile(
    r'<script\b[^>]*\btype=["\']application/ld\+json["\'][^>]*>(.*?)</script>',
    re.I | re.S,
)


def nested_json_values(value: object):
    """Yield all nested JSON values for small schema regression checks."""
    yield value
    if isinstance(value, dict):
        for child in value.values():
            yield from nested_json_values(child)
    elif isinstance(value, list):
        for child in value:
            yield from nested_json_values(child)


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: list[str] = []
        self.links: list[tuple[str, str]] = []
        self.resources: list[tuple[str, str]] = []
        self.images_without_dimensions: list[str] = []
        self.asset_queries: list[str] = []
        self.project_reference_count = 0
        self._in_project_references = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = {key: value or "" for key, value in attrs}
        if tag == "section" and data.get("id") == "projekt-referenzen":
            self._in_project_references = True
        elif (
            self._in_project_references
            and tag == "li"
            and "website-project" in data.get("class", "").split()
        ):
            self.project_reference_count += 1
        if data.get("id"):
            self.ids.append(data["id"])

        if tag == "a" and data.get("href"):
            self.links.append((tag, data["href"]))

        candidates: list[tuple[str, str]] = []
        if tag == "img":
            for attr in ("src", "data-src"):
                if data.get(attr):
                    candidates.append((f"img[{attr}]", data[attr]))
            if (data.get("src") or data.get("data-src")) and not (
                data.get("width") and data.get("height")
            ):
                self.images_without_dimensions.append(data.get("src") or data.get("data-src") or "")
        elif tag == "video":
            for attr in ("src", "data-src", "poster", "data-fallback"):
                if data.get(attr):
                    candidates.append((f"video[{attr}]", data[attr]))
        elif tag == "source":
            for attr in ("src", "data-src"):
                if data.get(attr):
                    candidates.append((f"source[{attr}]", data[attr]))
            if data.get("srcset"):
                for part in data["srcset"].split(","):
                    candidates.append(("source[srcset]", part.strip().split()[0]))
        elif tag == "image" and data.get("href"):
            candidates.append(("image[href]", data["href"]))
        elif tag == "script" and data.get("src"):
            candidates.append(("script[src]", data["src"]))
        elif tag == "link" and data.get("href"):
            rel = set(data.get("rel", "").lower().split())
            if rel.intersection({"stylesheet", "icon", "preload"}):
                candidates.append(("link[href]", data["href"]))

        for label, value in candidates:
            self.resources.append((label, value))
            parsed = urlparse(value)
            if (
                not parsed.scheme
                and not value.startswith("//")
                and parsed.query
                and parsed.path
                and not parsed.path.endswith((
                    "site.css",
                    "site.js",
                    "service-references.css",
                    "website-modernisieren.css",
                    "knowledge-article.css",
                    "brand2030.css",
                    "brand2030.js",
                ))
            ):
                self.asset_queries.append(value)

    def handle_endtag(self, tag: str) -> None:
        if self._in_project_references and tag == "section":
            self._in_project_references = False


def sitemap_pages() -> list[Path]:
    tree = ElementTree.parse(ROOT / "sitemap.xml")
    locations = [el.text or "" for el in tree.findall("{*}url/{*}loc")]
    pages: list[Path] = []
    for location in locations:
        path = unquote(urlparse(location).path).strip("/")
        pages.append(ROOT / ("index.html" if not path else f"{path}.html"))
    return pages


def local_path(raw_url: str, page: Path, *, link: bool) -> tuple[Path | None, str]:
    parsed = urlparse(raw_url)
    if parsed.scheme in {"mailto", "tel", "javascript", "data"}:
        return None, ""
    if parsed.scheme in {"http", "https"}:
        if not link or parsed.hostname not in LOCAL_HOSTS:
            return None, ""
    if raw_url.startswith("//"):
        return None, ""

    raw_path = unquote(parsed.path)
    if not raw_path:
        return page if link else None, parsed.fragment
    # Verweis auf ein Element im Dokument, etwa filter="url(#n)" in einem
    # eingebetteten SVG. Das ist keine Datei und wird nicht geprueft.
    if raw_path.startswith("#"):
        return None, raw_path[1:]
    candidate = ROOT / raw_path.lstrip("/") if raw_path.startswith("/") else page.parent / raw_path
    if link:
        if raw_path.endswith("/"):
            candidate /= "index.html"
        elif not candidate.suffix:
            candidate = candidate.with_suffix(".html")
    return candidate.resolve(), parsed.fragment


def scan() -> list[str]:
    findings: list[str] = []
    required_vercel_ignores = {
        "_eingang/",
        "_entwuerfe/",
        "docs/",
        "tools/",
        "README.md",
        "*.partial.html",
        "concrete-tokens.css",
        "motion.css",
        "motion.js",
    }
    vercel_ignore = ROOT / ".vercelignore"
    ignored = {
        line.strip()
        for line in vercel_ignore.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    } if vercel_ignore.is_file() else set()
    for missing in sorted(required_vercel_ignores - ignored):
        findings.append(f".vercelignore: missing deployment exclusion: {missing}")

    pages = sitemap_pages()
    if len(pages) != 156:
        findings.append(f"sitemap.xml: expected 156 URLs, found {len(pages)}")

    parsed_pages: dict[Path, PageParser] = {}
    for page in pages:
        if not page.is_file():
            findings.append(f"sitemap target missing: {page.relative_to(ROOT)}")
            continue
        parser = PageParser()
        text = page.read_text(encoding="utf-8")
        if re.search(
            r"<p\b[^>]*>\s*(?:<strong>)?\s*(?:Bild)?Quellen?:?\s*"
            r"(?:</strong>)?\s*</p>",
            text,
            re.IGNORECASE,
        ):
            findings.append(f"{page.name}: empty source label")
        if re.search(r"klickt?\s+auf\s+(?:den\s+)?folgenden\s+Link", text, re.IGNORECASE):
            findings.append(f"{page.name}: announced link without anchor")
        document_end = re.search(r"</html\s*>", text, re.IGNORECASE)
        if document_end and text[document_end.end():].strip():
            findings.append(f"{page.name}: content after closing HTML tag")
        parser.feed(text)
        parsed_pages[page.resolve()] = parser
        if parser.project_reference_count > 9:
            findings.append(
                f"{page.name}: project reference module contains "
                f"{parser.project_reference_count} cases (maximum: 9)"
            )

        schema_values: list[object] = []
        for block_number, block in enumerate(JSON_LD_RE.findall(text), start=1):
            try:
                schema_values.append(json.loads(block))
            except json.JSONDecodeError as error:
                findings.append(
                    f"{page.name}: invalid JSON-LD block {block_number}: {error.msg}"
                )
        nested_schema = [
            value
            for schema in schema_values
            for value in nested_json_values(schema)
        ]
        if page.name == "index.html":
            schema_ids = {
                value.get("@id")
                for value in nested_schema
                if isinstance(value, dict) and value.get("@id")
            }
            for required_id in (
                "https://www.concrete-designs.de/#organization",
                "https://www.concrete-designs.de/#website",
            ):
                if required_id not in schema_ids:
                    findings.append(f"index.html: missing schema entity: {required_id}")
        for value in nested_schema:
            if not isinstance(value, str) or not value.startswith(
                ("https://concrete-designs.de/assets/", "https://www.concrete-designs.de/assets/")
            ):
                continue
            target = ROOT / unquote(urlparse(value).path).lstrip("/")
            if not target.is_file():
                findings.append(f"{page.name}: missing local JSON-LD resource: {value}")

        duplicates = sorted(key for key, count in Counter(parser.ids).items() if count > 1)
        if duplicates:
            findings.append(f"{page.name}: duplicate IDs: {', '.join(duplicates)}")
        for source in parser.images_without_dimensions:
            findings.append(f"{page.name}: image without width/height: {source}")
        for source in parser.asset_queries:
            findings.append(f"{page.name}: media has cache query: {source}")

        css_versions = set(re.findall(r"site\.css\?v=(\d+)", text))
        js_versions = set(re.findall(r"site\.js\?v=(\d+)", text))
        expected_cache_version = (
            EXPECTED_CASE_CACHE_VERSION if page.name.startswith("case-") else EXPECTED_CACHE_VERSION
        )
        if re.search(r'<body[^>]*\bdata-bereich=', text):
            js_versions = js_versions or {expected_cache_version}
        if css_versions != {expected_cache_version} or js_versions != {expected_cache_version}:
            findings.append(
                f"{page.name}: cache version mismatch css={sorted(css_versions)} js={sorted(js_versions)}"
            )
        if re.search(
            r'<meta\b(?=[^>]*\bname=["\']robots["\'])'
            r'(?=[^>]*\bcontent=["\'][^"\']*\bnoindex\b[^"\']*["\'])[^>]*>',
            text,
            flags=re.I,
        ):
            findings.append(f"{page.name}: production page contains robots noindex")
        # Confirmed partner names in the network are not quote attributions.
        attribution_text = re.sub(
            r'<section\b[^>]*\bid="netzwerk"[^>]*>.*?</section>',
            '', text, flags=re.S,
        )
        if "Fabian Lampert" in attribution_text:
            findings.append(f"{page.name}: incorrect CA’N SORT quote attribution")
        # Redaktionsbereiche (data-bereich) tragen eigenes Layout: kein site.js,
        # kein Agentur-Fuss, keine Hauptnavigation. Pfade dort absolut.
        is_area = re.search(r'<body[^>]*\bdata-bereich=', text) is not None
        prefix = "/" if is_area else ""
        consent_tag = f'<script src="{prefix}{CONSENT_SCRIPT}"></script>'
        attribution_tag = f'<script src="{prefix}{ATTRIBUTION_SCRIPT}"></script>'
        if text.count(consent_tag) != 1:
            findings.append(f"{page.name}: consent manager missing or duplicated")
        else:
            consent_position = text.index(consent_tag)
            site_script_position = text.find(f'<script src="site.js?v={expected_cache_version}"></script>')
            if site_script_position >= 0 and consent_position > site_script_position:
                findings.append(f"{page.name}: consent manager must load before site.js")
            if consent_position > text.index("</head>"):
                findings.append(f"{page.name}: consent manager must load in document head")
        if text.count(attribution_tag) != 1:
            findings.append(f"{page.name}: attribution v3 missing or duplicated")
        else:
            attribution_position = text.index(attribution_tag)
            if text.count(consent_tag) == 1 and attribution_position < text.index(consent_tag):
                findings.append(f"{page.name}: attribution must load after consent manager")
            if attribution_position > text.index("</head>"):
                findings.append(f"{page.name}: attribution must load in document head")
        if any(domain in text for domain in (
            "googletagmanager.com", "google-analytics.com", "clarity.ms",
            "connect.facebook.net", "youtube.com/embed", "fonts.googleapis.com",
            "fonts.gstatic.com",
        )):
            findings.append(f"{page.name}: direct third-party tracker or embed bypasses consent")
        if text.count('data-consent-manage') < 1:
            findings.append(f"{page.name}: cookie settings control missing")
        # Das Sortlist-Badge liegt seit 27.11.2026 lokal, es laedt nichts von Sortlist nach.
        if not is_area and text.count('src="assets/partners/sortlist-trusted-partner.svg"') != 1:
            findings.append(f"{page.name}: Sortlist badge missing or duplicated")
        if 'sortlist.de/api/badge-embed' in text or '<script src="https://www.sortlist.de/' in text:
            findings.append(f"{page.name}: Sortlist badge loads from third party")

        mobile_cta = re.search(
            r'<a class="mobile-nav__cta"[^>]*>.*?</a>', text, flags=re.S
        )
        if mobile_cta is None:
            if not is_area:
                findings.append(f"{page.name}: mobile navigation CTA missing or inconsistent")
        else:
            cta_markup = mobile_cta.group(0)
            required_cta_parts = {
                'class="cta-avas"',
                'assets/team/wolfram.jpg',
                'assets/team/christian.jpg',
                'Projekt besprechen',
            }
            if any(part not in cta_markup for part in required_cta_parts):
                findings.append(f"{page.name}: mobile navigation CTA content inconsistent")

        if text.count('class="footer-awards"') != 1:
            if not is_area:
                findings.append(f"{page.name}: footer awards missing or duplicated")
        else:
            required_awards = {
                'assets/awards/concrete-awards-2026.png',
                'alt="German Brand Award"',
                'alt="Deutscher Gründerpreis"',
                'alt="Marken Award"',
                'alt="German Design Award"',
                'https://www.german-brand-award.com/',
                'https://www.deutscher-gruenderpreis.de/',
                'https://marken-award.de/',
                'https://www.german-design-award.com/',
            }
            if any(part not in text for part in required_awards):
                findings.append(f"{page.name}: footer awards content inconsistent")
        required_partners = {
            'class="footer-partners"',
            'assets/partners/designmade-in-germany.svg',
            'https://www.designmadeingermany.de/verzeichnis/agenturen/#37172',
            'https://www.sortlist.de/agency/concrete-brandbuilding',
        }
        if not is_area and any(part not in text for part in required_partners):
            findings.append(f"{page.name}: footer partner content inconsistent")

    for page, parser in parsed_pages.items():
        for _tag, href in parser.links:
            target, fragment = local_path(href, page, link=True)
            if target is None:
                continue
            if not target.is_file():
                findings.append(f"{page.name}: broken internal link: {href}")
                continue
            if fragment and target.suffix == ".html":
                target_parser = parsed_pages.get(target)
                if target_parser is None:
                    target_parser = PageParser()
                    target_parser.feed(target.read_text(encoding="utf-8"))
                if fragment not in target_parser.ids:
                    findings.append(f"{page.name}: missing fragment target: {href}")

        for label, source in parser.resources:
            if source.startswith(RUNTIME_RESOURCES):
                continue
            target, _fragment = local_path(source, page, link=False)
            if target is not None and not target.is_file():
                findings.append(f"{page.name}: missing local resource {label}: {source}")

        text = page.read_text(encoding="utf-8")
        for _quote, source in URL_RE.findall(text):
            target, _fragment = local_path(source, page, link=False)
            if target is not None and not target.is_file():
                findings.append(f"{page.name}: missing inline CSS resource: {source}")

    for css_path in (ROOT / "site.css", ROOT / "fonts/intro-fonts-v1.css"):
        css = css_path.read_text(encoding="utf-8")
        for _quote, source in URL_RE.findall(css):
            target, _fragment = local_path(source, css_path, link=False)
            if target is not None and not target.is_file():
                findings.append(f"{css_path.name}: missing resource: {source}")
            if source.startswith(("http://", "https://", "//")):
                findings.append(f"{css_path.name}: external CSS resource bypasses consent: {source}")

    consent = (ROOT / CONSENT_SCRIPT).read_text(encoding="utf-8")
    for required in (
        'var STORAGE_KEY = "concrete-consent-v4"',
        "var CONSENT_VERSION = 4",
        'var GTM_ID = "GTM-N8223FX"',
        'analytics_storage: "denied"',
        'ad_storage: "denied"',
        '"google-analytics", "microsoft-clarity"',
        '"google-ads", "linkedininsighttag", "microsoft-advertising", "sortlist-radar", "sortlist-badge"',
        'var SALESVIEWER_ACCOUNT_ID = "o9H9o8a1U5l3"',
        'var SALESVIEWER_SCRIPT_ORIGIN = "https://slsnlytcs.com"',
        'profileId: "roNBkiXpHEc"',
        'cdn: "collector.sortlist.com"',
        'apiEndpoint: "radar.sortlist.com"',
        'var PRODUCTION_TRACKING_HOST = "www.concrete-designs.de"',
        "if (!isProductionTrackingHost() || gtmLoaded",
        "if (!isProductionTrackingHost() || salesViewerLoaded",
        "function loadSalesViewer()",
        'script.src = SALESVIEWER_SCRIPT_ORIGIN + "/stm.js?id=" + encodeURIComponent(SALESVIEWER_ACCOUNT_ID)',
        'script.referrerPolicy = "no-referrer-when-downgrade"',
        "function loadSortlistRadar(consent)",
        "if (!isProductionTrackingHost() || sortlistRadarLoaded || !consent.marketing) return;",
        "loadSortlistRadar(consent)",
        "loadSalesViewer();\n  installBorlabsBridge(activeConsent);\n  var storedConsent = readConsent();",
        'aria-modal="true"',
        'concrete:hero-reel-complete',
        'window.setTimeout(revealBanner, 8000)',
        'window.clearTimeout(clarityTimer)',
        "loadConsentEmbeds(consent)",
        "window.BorlabsCookie.checkCookieConsent = hasConsent",
        "window.BorlabsCookie.Consents.hasConsent = hasConsent",
    ):
        if required not in consent:
            findings.append(f"{CONSENT_SCRIPT}: missing consent safeguard: {required}")
    for forbidden in (
        '"facebook-pixel"',
        '"hubspot-pixel"',
        '"microsoft-advertising", "salesviewer", "sortlist-badge"',
        "loadSalesViewer(consent)",
    ):
        if forbidden in consent:
            findings.append(f"{CONSENT_SCRIPT}: obsolete or consent-gated service found: {forbidden}")

    attribution = (ROOT / ATTRIBUTION_SCRIPT).read_text(encoding="utf-8")
    for required in (
        "CONCRETE_CALENDLY_ATTRIBUTION_V3",
        "concrete:consent-update",
        "concrete_attribution_ready",
        "concrete_calendly_handoff",
        "calendly_handoff",
        "CLICK_IDS",
        "state.attribution",
    ):
        if required not in attribution:
            findings.append(f"{ATTRIBUTION_SCRIPT}: missing attribution safeguard: {required}")

    privacy = (ROOT / "datenschutz.html").read_text(encoding="utf-8")
    for required in ("Vercel Inc.", "Microsoft Clarity", "Google Analytics 4", "SalesViewer", "Sortlist Radar", "Sortlist Trusted Partner Badge"):
        if required not in privacy:
            findings.append(f"datenschutz.html: current implementation missing: {required}")
    for required in ("unabhängig von der Auswahl im Consent-Banner", "SalesViewer Opt-out"):
        if required not in privacy:
            findings.append(f"datenschutz.html: SalesViewer disclosure missing: {required}")
    for obsolete in (
        "1&1 Internet",
        "concreten-designs.de",
        "EU-US Privacy Shield",
        "Google ReCaptcha",
        "Facebook-/Meta-Pixel",
        "HubSpot",
    ):
        if obsolete in privacy:
            findings.append(f"datenschutz.html: obsolete implementation claim remains: {obsolete}")

    vercel = json.loads((ROOT / "vercel.json").read_text(encoding="utf-8"))
    global_headers = {
        header["key"]: header["value"]
        for rule in vercel.get("headers", [])
        if rule.get("source") == "/(.*)"
        for header in rule.get("headers", [])
    }
    def scoped_to_non_production(rule: dict) -> bool:
        """True, wenn die Regel per host-Bedingung nur auf einer Nicht-Produktions-
        Domain greift. Ein noindex fuer die Vorschaudomain ist erwuenscht, ein
        ungeschuetztes noindex auf der Produktionsdomain bleibt ein Fehler."""
        conditions = rule.get("has", [])
        if not conditions:
            return False
        for condition in conditions:
            if condition.get("type") != "host":
                return False
            if "concrete-designs.de" in condition.get("value", ""):
                return False
        return True

    for rule in vercel.get("headers", []):
        for header in rule.get("headers", []):
            if (
                header.get("key", "").lower() == "x-robots-tag"
                and "noindex" in header.get("value", "").lower()
                and not scoped_to_non_production(rule)
            ):
                findings.append(
                    f"vercel.json: production X-Robots-Tag contains noindex for {rule.get('source')}"
                )
    for key, value in {
        "Referrer-Policy": "strict-origin-when-cross-origin",
        "X-Content-Type-Options": "nosniff",
        "Permissions-Policy": "camera=(), microphone=(), geolocation=()",
    }.items():
        if global_headers.get(key) != value:
            findings.append(f"vercel.json: missing or incorrect global header: {key}")

    return sorted(set(findings))


def main() -> int:
    findings = scan()
    if findings:
        print(f"Technical preflight: {len(findings)} finding(s)")
        for finding in findings:
            print(f"- {finding}")
        return 1
    print(f"Technical preflight: {len(sitemap_pages())} pages, 0 findings")
    return 0


if __name__ == "__main__":
    sys.exit(main())
