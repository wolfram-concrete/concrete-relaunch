/* Filter und Link kopieren im redaktionellen Bereich.
   Progressive Erweiterung: ohne JavaScript stehen alle Beitraege in der Liste,
   die Filterzustaende sind ueber die Adresse teilbar. */
(function () {
  "use strict";

  function filterInit() {
    var root = document.querySelector("[data-filter-root]");
    var liste = document.querySelector(".b30-liste");
    if (!root || !liste) return;

    var knoepfe = [].slice.call(root.querySelectorAll(".b30-filter__btn"));
    var reset = root.querySelector(".b30-filter__reset");
    var leer = document.querySelector(".b30-empty");
    var leerReset = leer ? leer.querySelector(".b30-empty__reset") : null;
    var karten = [].slice.call(liste.querySelectorAll(".b30-eintrag"));
    var zustand = { format: "", thema: "" };

    function ausAdresse() {
      var params = new URLSearchParams(window.location.search);
      zustand.format = params.get("format") || "";
      zustand.thema = params.get("thema") || "";
    }

    function inAdresse() {
      var params = new URLSearchParams();
      if (zustand.format) params.set("format", zustand.format);
      if (zustand.thema) params.set("thema", zustand.thema);
      var query = params.toString();
      var ziel = window.location.pathname + (query ? "?" + query : "");
      window.history.replaceState(null, "", ziel);
    }

    function passt(karte) {
      if (zustand.format && karte.getAttribute("data-format") !== zustand.format) return false;
      if (zustand.thema) {
        var themen = (karte.getAttribute("data-themen") || "").split(/\s+/);
        if (themen.indexOf(zustand.thema) === -1) return false;
      }
      return true;
    }

    function zeichnen() {
      var sichtbar = 0;
      karten.forEach(function (karte) {
        var zeigen = passt(karte);
        karte.hidden = !zeigen;
        if (zeigen) sichtbar += 1;
      });
      knoepfe.forEach(function (knopf) {
        var art = knopf.getAttribute("data-filter");
        var wert = knopf.getAttribute("data-wert");
        knopf.setAttribute("aria-pressed", zustand[art] === wert ? "true" : "false");
      });
      var aktiv = Boolean(zustand.format || zustand.thema);
      if (reset) reset.hidden = !aktiv;
      if (leer) leer.hidden = sichtbar !== 0;
    }

    knoepfe.forEach(function (knopf) {
      knopf.setAttribute("aria-pressed", "false");
      knopf.addEventListener("click", function () {
        var art = knopf.getAttribute("data-filter");
        var wert = knopf.getAttribute("data-wert");
        zustand[art] = zustand[art] === wert ? "" : wert;
        inAdresse();
        zeichnen();
      });
    });

    function alleAus() {
      zustand.format = "";
      zustand.thema = "";
      inAdresse();
      zeichnen();
    }
    if (reset) reset.addEventListener("click", alleAus);
    if (leerReset) leerReset.addEventListener("click", alleAus);

    ausAdresse();
    zeichnen();
    window.addEventListener("popstate", function () {
      ausAdresse();
      zeichnen();
    });
  }

  function kopierenInit() {
    var knopf = document.querySelector("[data-kopieren]");
    if (!knopf) return;
    var urtext = knopf.textContent;
    knopf.addEventListener("click", function () {
      var adresse = knopf.getAttribute("data-kopieren");
      function erfolg() {
        knopf.textContent = "Link kopiert";
        knopf.setAttribute("data-kopiert", "");
        window.setTimeout(function () {
          knopf.textContent = urtext;
          knopf.removeAttribute("data-kopiert");
        }, 2400);
      }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(adresse).then(erfolg, function () {});
        return;
      }
      var feld = document.createElement("input");
      feld.value = adresse;
      document.body.appendChild(feld);
      feld.select();
      try { document.execCommand("copy"); erfolg(); } catch (e) {}
      document.body.removeChild(feld);
    });
  }

  function start() {
    filterInit();
    kopierenInit();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", start);
  } else {
    start();
  }
})();
