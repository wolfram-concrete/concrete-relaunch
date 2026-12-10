/* CONCRETE BRAND 2030, das Brett des Registers.
   Alle Eintraege liegen gleichzeitig auf einer Flaeche. Dieses Skript misst Kopf- und
   Fusszeile aus, zoomt und schiebt das Brett, zieht die Draehte zwischen den Knoten,
   laesst die Knoten mit der Maus verschieben und oeffnet einen Eintrag in der Lupe,
   in der es vor und zurueck weitergeht. Ohne Skript bleibt das Brett eine Flaeche,
   die man scrollt, und jeder Knoten ein Verweis auf seine Eintragsseite.
   Speichert nichts, kein Personenbezug. */
(function () {
  "use strict";

  var fenster = document.querySelector("[data-fenster]");
  if (!fenster) return;

  var raum = fenster.querySelector("[data-raum]");
  var flaeche = fenster.querySelector("[data-flaeche]");
  var svg = fenster.querySelector("[data-draehte]");
  var knoten = Array.prototype.slice.call(flaeche.querySelectorAll(".w-knoten"));
  var steuer = document.querySelector("[data-steuer]");
  var zahl = steuer ? steuer.querySelector("[data-zoomzahl]") : null;
  var NS = "http://www.w3.org/2000/svg";
  var KLEIN = 0.3, GROSS = 1.6, START = 0.8;
  var z = 1;
  var eigen = false;

  function brettAn() {
    return window.matchMedia("(min-width:900px)").matches;
  }
  function maus() {
    return window.matchMedia("(pointer:fine)").matches;
  }
  function klemm(wert, klein, gross) {
    return Math.max(klein, Math.min(gross, wert));
  }
  function wert(text) {
    var n = parseFloat(text);
    return isNaN(n) ? 0 : n;
  }
  function traegt(el, pruefe) {
    while (el && el !== fenster) {
      if (el.nodeType === 1 && pruefe(el)) return el;
      el = el.parentNode;
    }
    return null;
  }

  /* Kopf und Fuss stehen fest, das Brett bekommt den Platz dazwischen. */

  function kanten() {
    var kopf = document.querySelector(".w-kopf");
    var fuss = document.querySelector(".w-fuss");
    var wurzel = document.documentElement;
    if (kopf) wurzel.style.setProperty("--w-kopf-h", kopf.offsetHeight + "px");
    if (fuss) wurzel.style.setProperty("--w-fuss-h", fuss.offsetHeight + "px");
  }

  /* Zoom und Schub */

  function masse() {
    return {
      breite: wert(getComputedStyle(flaeche).getPropertyValue("--brettbreite")),
      hoehe: wert(getComputedStyle(flaeche).getPropertyValue("--bretthoehe"))
    };
  }

  function anwenden() {
    flaeche.style.setProperty("--z", z);
    var m = masse();
    var b = Math.round(m.breite * z);
    var h = Math.round(m.hoehe * z);
    raum.style.width = b + "px";
    raum.style.height = h + "px";
    /* Passt das Brett ins Fenster, steht es in der Mitte. Ist es groesser, liegt es
       an der Kante und wird geschoben. */
    raum.style.marginLeft = Math.max(0, (fenster.clientWidth - b) / 2) + "px";
    raum.style.marginTop = Math.max(0, (fenster.clientHeight - h) / 2) + "px";
    if (zahl) zahl.textContent = Math.round(z * 100) + " %";
  }

  function zoomeAuf(neu, px, py) {
    neu = klemm(neu, KLEIN, GROSS);
    if (Math.abs(neu - z) < 0.001) return;
    var x = (fenster.scrollLeft + px) / z;
    var y = (fenster.scrollTop + py) / z;
    z = neu;
    eigen = true;
    anwenden();
    fenster.scrollLeft = x * z - px;
    fenster.scrollTop = y * z - py;
  }

  function zoomeMitte(neu) {
    zoomeAuf(neu, fenster.clientWidth / 2, fenster.clientHeight / 2);
  }

  function inhalt() {
    /* Das Rechteck um alle Felder und Knoten. Die Wortmarke bleibt aussen vor:
       sie ist der Grund und darf ueber den Rand hinauslaufen. */
    var l = Infinity, o = Infinity, r = -Infinity, u = -Infinity;
    var teile = Array.prototype.filter.call(
      flaeche.querySelectorAll(".w-feld, .w-knoten"),
      function (el) { return el.offsetParent === flaeche; });
    for (var i = 0; i < teile.length; i++) {
      var e = teile[i];
      l = Math.min(l, e.offsetLeft);
      o = Math.min(o, e.offsetTop);
      r = Math.max(r, e.offsetLeft + e.offsetWidth);
      u = Math.max(u, e.offsetTop + e.offsetHeight);
    }
    if (!teile.length || !isFinite(l)) { var m = masse(); return { x: 0, y: 0, breite: m.breite, hoehe: m.hoehe }; }
    return { x: l, y: o, breite: r - l, hoehe: u - o };
  }

  function einpassen(m, luft) {
    return Math.min((fenster.clientWidth - luft) / m.breite, (fenster.clientHeight - luft) / m.hoehe);
  }

  function zeigeAuf(b, neu) {
    z = neu;
    anwenden();
    var m = masse();
    fenster.scrollLeft = klemm(b.x * z - (fenster.clientWidth - b.breite * z) / 2, 0, Math.max(0, m.breite * z - fenster.clientWidth));
    fenster.scrollTop = klemm(b.y * z - (fenster.clientHeight - b.hoehe * z) / 2, 0, Math.max(0, m.hoehe * z - fenster.clientHeight));
  }

  function passe() {
    /* "Alles zeigen" meint alle Eintraege, nicht die ganze Wortmarke. */
    if (!brettAn()) return;
    var b = inhalt();
    if (!b.breite || !b.hoehe) return;
    zeigeAuf(b, klemm(einpassen(b, 48), KLEIN, 1));
  }

  function beginne() {
    /* Die erste Ansicht bleibt gross genug zum Lesen und setzt oben links
       am ersten Feld an. Passt alles ohnehin ins Fenster, steht es in der Mitte. */
    if (!brettAn()) return;
    var b = inhalt();
    if (!b.breite || !b.hoehe) return;
    var ganz = klemm(einpassen(b, 48), KLEIN, 1);
    if (ganz >= START) { zeigeAuf(b, ganz); return; }
    z = START;
    anwenden();
    var m = masse();
    fenster.scrollLeft = klemm(b.x * z - 24, 0, Math.max(0, m.breite * z - fenster.clientWidth));
    fenster.scrollTop = klemm(b.y * z - 24, 0, Math.max(0, m.hoehe * z - fenster.clientHeight));
  }

  /* Draehte */

  var EINLAUF = 22;

  function lage(el) {
    /* Addiert die Versaetze bis zur Flaeche, damit auch ein Knoten in einem
       Feld seine Stelle auf dem Brett kennt. */
    var x = 0, y = 0, e = el;
    while (e && e !== flaeche) { x += e.offsetLeft; y += e.offsetTop; e = e.offsetParent; }
    return { x: x, y: y };
  }

  function anschluss(k) {
    /* Der Draht dockt auf halber Hoehe des Bildbandes an und laeuft ein Stueck
       in das Bild hinein. Hat ein Knoten kein Bild, nimmt er seine Mitte. */
    var o = lage(k);
    var blick = k.querySelector(".w-blick");
    var y, tief = 0;
    if (blick) {
      y = o.y + blick.offsetTop + blick.offsetHeight / 2;
      tief = EINLAUF;
    } else {
      y = o.y + k.offsetHeight / 2;
    }
    return {
      links: o.x + tief,
      rechts: o.x + k.offsetWidth - tief,
      y: Math.round(y),
      imBild: !!blick
    };
  }

  function bahn(a, b, offen) {
    var dy = b.y - a.y;
    var d;
    if (Math.abs(dy) < 1) {
      d = "M" + a.x + " " + a.y + "H" + b.x;
    } else {
      var mx = Math.round((a.x + b.x) / 2);
      var r = Math.min(14, Math.abs(dy) / 2, Math.abs(mx - a.x), Math.abs(b.x - mx));
      var s = dy > 0 ? 1 : -1;
      d = "M" + a.x + " " + a.y +
        "H" + (mx - r) +
        "Q" + mx + " " + a.y + " " + mx + " " + (a.y + s * r) +
        "V" + (b.y - s * r) +
        "Q" + mx + " " + b.y + " " + (mx + r) + " " + b.y +
        "H" + b.x;
    }
    var pfad = document.createElementNS(NS, "path");
    pfad.setAttribute("d", d);
    if (offen) pfad.setAttribute("data-offen", "");
    return pfad;
  }

  function stummel(xa, y, xb) {
    var l = document.createElementNS(NS, "line");
    l.setAttribute("x1", xa); l.setAttribute("y1", y);
    l.setAttribute("x2", xb); l.setAttribute("y2", y);
    l.setAttribute("data-stummel", "");
    return l;
  }

  function punkt(x, y, offen) {
    var kreis = document.createElementNS(NS, "circle");
    kreis.setAttribute("cx", x);
    kreis.setAttribute("cy", y);
    kreis.setAttribute("r", 4);
    if (offen) kreis.setAttribute("data-offen", "");
    return kreis;
  }

  function zeichne() {
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    if (!brettAn() || knoten.length < 2) return;
    var m = masse();
    svg.setAttribute("viewBox", "0 0 " + Math.round(m.breite) + " " + Math.round(m.hoehe));
    var stellen = knoten.map(anschluss);
    for (var i = 0; i < stellen.length - 1; i++) {
      var a = { x: stellen[i].rechts, y: stellen[i].y };
      var b = { x: stellen[i + 1].links, y: stellen[i + 1].y };
      var offen = knoten[i + 1].classList.contains("w-knoten--offen");
      svg.appendChild(bahn(a, b, offen));
      /* Wo der Draht im Bild ankommt, bekommt das letzte Stueck Koralle und einen
         Punkt. Auf einem dunklen Foto waere die graue Haarlinie sonst weg. */
      if (stellen[i].imBild) {
        svg.appendChild(stummel(a.x + EINLAUF, a.y, a.x));
        svg.appendChild(punkt(a.x, a.y, false));
      } else if (i === 0) {
        svg.appendChild(punkt(a.x, a.y, false));
      }
      if (stellen[i + 1].imBild) {
        svg.appendChild(stummel(b.x - EINLAUF, b.y, b.x));
        svg.appendChild(punkt(b.x, b.y, false));
      } else if (i === stellen.length - 2) {
        svg.appendChild(punkt(b.x, b.y, offen));
      }
    }
    abzweige();
  }

  /* Ein Feld mit data-abzweig haengt ueber einem Eintrag und bekommt einen
     eigenen Draht: von seiner Unterkante hinunter zur Oberkante des Knotens,
     mit einem Punkt dort, wo er die Karte verlaesst. */
  function abzweige() {
    Array.prototype.forEach.call(flaeche.querySelectorAll("[data-abzweig]"), function (el) {
      var ziel = flaeche.querySelector('[data-nr="' + el.getAttribute("data-abzweig") + '"]');
      if (!ziel) return;
      var k = ziel.closest(".w-knoten") || ziel;
      var o = lage(el), z = lage(k);
      var x1 = Math.round(o.x + el.offsetWidth / 2);
      var y1 = Math.round(o.y + el.offsetHeight);
      var x2 = Math.round(z.x + k.offsetWidth / 2);
      var y2 = Math.round(z.y);
      if (y2 - y1 < 12) return;
      var d;
      if (Math.abs(x2 - x1) < 2) {
        d = "M" + x1 + " " + y1 + "V" + y2;
      } else {
        var s = x2 > x1 ? 1 : -1;
        var r = Math.min(14, (y2 - y1) / 2, Math.abs(x2 - x1));
        d = "M" + x1 + " " + y1 +
          "V" + (y2 - r) +
          "Q" + x1 + " " + y2 + " " + (x1 + s * r) + " " + y2 +
          "H" + x2;
      }
      var pfad = document.createElementNS(NS, "path");
      pfad.setAttribute("d", d);
      svg.appendChild(pfad);
      svg.appendChild(punkt(x1, y1, false));
    });
  }

  function richte() {
    kanten();
    if (!eigen) beginne();
    zeichne();
  }

  var wartet = null;
  function spaeter() {
    if (wartet) window.clearTimeout(wartet);
    wartet = window.setTimeout(richte, 90);
  }

  richte();
  window.addEventListener("resize", spaeter);
  window.addEventListener("load", richte);
  if (document.fonts && document.fonts.ready && document.fonts.ready.then) {
    document.fonts.ready.then(richte);
  }
  Array.prototype.forEach.call(flaeche.querySelectorAll("img"), function (bild) {
    bild.setAttribute("draggable", "false");
    bild.addEventListener("load", spaeter);
  });

  /* Das Brett schieben und zoomen */

  fenster.addEventListener("wheel", function (ereignis) {
    if (!brettAn() || !(ereignis.ctrlKey || ereignis.metaKey)) return;
    ereignis.preventDefault();
    var r = fenster.getBoundingClientRect();
    zoomeAuf(z * Math.pow(0.99, ereignis.deltaY), ereignis.clientX - r.left, ereignis.clientY - r.top);
  }, { passive: false });

  fenster.addEventListener("pointerdown", function (ereignis) {
    if (!brettAn() || ereignis.button !== 0) return;
    var fest = traegt(ereignis.target, function (el) {
      return el.classList.contains("w-knoten") || el.tagName === "A" || el.tagName === "BUTTON";
    });
    if (fest) return;
    var sx = fenster.scrollLeft, sy = fenster.scrollTop;
    var px = ereignis.clientX, py = ereignis.clientY;
    fenster.setAttribute("data-schiebt", "");
    function bei(ev) {
      fenster.scrollLeft = sx - (ev.clientX - px);
      fenster.scrollTop = sy - (ev.clientY - py);
    }
    function aus() {
      fenster.removeAttribute("data-schiebt");
      document.removeEventListener("pointermove", bei);
      document.removeEventListener("pointerup", aus);
      document.removeEventListener("pointercancel", aus);
    }
    document.addEventListener("pointermove", bei);
    document.addEventListener("pointerup", aus);
    document.addEventListener("pointercancel", aus);
    ereignis.preventDefault();
  });

  if (steuer) {
    steuer.addEventListener("click", function (ereignis) {
      var knopf = ereignis.target.closest ? ereignis.target.closest("[data-zoom]") : null;
      if (!knopf) return;
      var art = knopf.getAttribute("data-zoom");
      if (art === "alles") { eigen = false; passe(); return; }
      zoomeMitte(art === "groesser" ? z * 1.25 : z / 1.25);
    });
  }

  /* Knoten verschieben */

  var zuletztGezogen = 0;

  knoten.forEach(function (k) {
    k.addEventListener("pointerdown", function (ereignis) {
      if (ereignis.button !== 0 || !brettAn() || !maus()) return;
      if (k.offsetParent !== flaeche) return;
      var startX = ereignis.clientX;
      var startY = ereignis.clientY;
      var kx = wert(k.style.getPropertyValue("--x"));
      var ky = wert(k.style.getPropertyValue("--y"));
      var bewegt = false;

      function bei(ev) {
        var dx = (ev.clientX - startX) / z;
        var dy = (ev.clientY - startY) / z;
        if (!bewegt) {
          if (Math.abs(dx) + Math.abs(dy) < 5) return;
          /* Erst beim Verschieben faengt der Knoten den Zeiger. Vorher bleibt ein
             gewoehnlicher Klick ein gewoehnlicher Klick auf den Verweis. */
          bewegt = true;
          k.setAttribute("data-greift", "");
          try { k.setPointerCapture(ereignis.pointerId); } catch (e) {}
        }
        var m = masse();
        k.style.setProperty("--x", Math.round(klemm(kx + dx, 0, Math.max(0, m.breite - k.offsetWidth))) + "px");
        k.style.setProperty("--y", Math.round(klemm(ky + dy, 0, Math.max(0, m.hoehe - k.offsetHeight))) + "px");
        zeichne();
      }
      function aus() {
        k.removeAttribute("data-greift");
        document.removeEventListener("pointermove", bei);
        document.removeEventListener("pointerup", aus);
        document.removeEventListener("pointercancel", aus);
        if (bewegt) zuletztGezogen = Date.now();
      }
      document.addEventListener("pointermove", bei);
      document.addEventListener("pointerup", aus);
      document.addEventListener("pointercancel", aus);
    });
  });

  /* Ein Klick auf einen Eintrag fuehrt auf seine Seite. Nur direkt nach einem
     Verschieben nicht, sonst oeffnet jedes Ziehen den Eintrag. */

  flaeche.addEventListener("click", function (ereignis) {
    if (Date.now() - zuletztGezogen >= 300) return;
    var ziel = ereignis.target;
    while (ziel && ziel !== flaeche && ziel.tagName !== "A") ziel = ziel.parentNode;
    if (ziel && ziel.tagName === "A") ereignis.preventDefault();
  });

})();
