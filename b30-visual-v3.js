/* BRAND 2030 — Visuals im Bildfenster.
   Ersetzt das Foto eines Eintrags durch ein bewegtes Motiv. Zwei Arten:

   data-visual="modul"  ein kurzer Clip, der als Schleife laeuft. Das <img> im
                        Fenster bleibt als Standbild stehen, bis das Video laeuft.
   data-visual="koerper" farbige Massen finden zusammen und trennen sich wieder.
                        Echte Metaballs ueber einen SVG-Filter, deshalb harte,
                        glatte Kanten in jeder Zoomstufe.
   data-visual="korn"   das Foto im Fenster wird als Zweiton-Raster gezeichnet.
                        Eine Front laeuft von links durch und baut das Bild auf,
                        danach zerfaellt es wieder. Die Front selbst ist nicht zu
                        sehen, nur was sie mit dem Raster macht.

   Beide halten an, sobald das Fenster aus dem Blick geraet. Wer Bewegung
   abgestellt hat, bekommt ein Standbild. Ohne Skript bleibt das Foto stehen. */
(function () {
  "use strict";

  var ruhig = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var fenster = [].slice.call(document.querySelectorAll(
    ".w-blick[data-visual], .w-fenster[data-visual]"));
  if (!fenster.length) return;

  /* ---- Clip ------------------------------------------------------------- */
  function bauClip(el) {
    var bild = el.querySelector("img");
    var v = document.createElement("video");
    v.className = "w-blick__clip";
    v.src = el.getAttribute("data-clip");
    v.muted = true;
    v.loop = true;
    v.playsInline = true;
    v.setAttribute("playsinline", "");
    v.setAttribute("aria-hidden", "true");
    v.preload = "metadata";
    if (bild) v.poster = bild.getAttribute("src");
    el.appendChild(v);
    if (bild) bild.style.display = "none";
    return {
      an: function () { if (!ruhig) { var p = v.play(); if (p && p.catch) p.catch(function () {}); } },
      aus: function () { v.pause(); }
    };
  }

  /* ---- Korn ------------------------------------------------------------- */
  var BAYER = [
    [0, 32, 8, 40, 2, 34, 10, 42], [48, 16, 56, 24, 50, 18, 58, 26],
    [12, 44, 4, 36, 14, 46, 6, 38], [60, 28, 52, 20, 62, 30, 54, 22],
    [3, 35, 11, 43, 1, 33, 9, 41], [51, 19, 59, 27, 49, 17, 57, 25],
    [15, 47, 7, 39, 13, 45, 5, 37], [63, 31, 55, 23, 61, 29, 53, 21]
  ];
  var PAPIER = [246, 246, 243];
  var TINTE = [13, 13, 13];

  function misch(a, b, t) {
    t = t < 0 ? 0 : (t > 1 ? 1 : t);
    return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
  }

  function ton(wert) {
    var h = (wert || "#fe7e5e").replace("#", "");
    return [parseInt(h.substr(0, 2), 16), parseInt(h.substr(2, 2), 16), parseInt(h.substr(4, 2), 16)];
  }

  function bauKorn(el) {
    var bild = el.querySelector("img");
    if (!bild) return null;
    var farbe = ton(el.getAttribute("data-ton"));
    var leinwand = document.createElement("canvas");
    leinwand.className = "w-blick__korn";
    leinwand.setAttribute("aria-hidden", "true");
    el.appendChild(leinwand);
    bild.style.visibility = "hidden";

    var c = leinwand.getContext("2d");
    var puffer = document.createElement("canvas").getContext("2d", { willReadFrequently: true });
    var breit = 168, hoch = 74;        /* Zellen im Raster, aus der Groesse */
    var laeuft = false, start = 0;

    function raster() {
      /* Rund 1,9 CSS-Pixel je Zelle, damit das Korn in jedem Fenster gleich
         fein wirkt. Im Brett sind das 168 Zellen, im Satzfenster rund 54. */
      var w = el.clientWidth || 320, h = el.clientHeight || 140;
      breit = Math.max(40, Math.min(210, Math.round(w / 1.9)));
      hoch = Math.max(18, Math.round(breit * h / w));
    }

    function quelle() {
      /* Das Foto formatfuellend in das Zellenraster legen. */
      var iw = bild.naturalWidth, ih = bild.naturalHeight;
      if (!iw || !ih) return false;
      var zar = breit / hoch, ar = iw / ih, sw, sh, sx, sy;
      if (ar > zar) { sh = ih; sw = sh * zar; sx = (iw - sw) / 2; sy = 0; }
      else { sw = iw; sh = sw / zar; sx = 0; sy = (ih - sh) * 0.3; }
      puffer.canvas.width = breit;
      puffer.canvas.height = hoch;
      puffer.drawImage(bild, sx, sy, sw, sh, 0, 0, breit, hoch);
      return true;
    }

    function zeichne(t) {
      raster();
      if (!quelle()) return;
      var bild2 = puffer.getImageData(0, 0, breit, hoch), d = bild2.data;
      var ph = (t * 0.13) % 2;
      var front = (ph < 1 ? ph : 2 - ph) * 1.5 - 0.25;
      /* Wenige Zellen tragen weniger Bild. Im Satzfenster deshalb haerter
         belichten, damit ein Block entsteht und kein Streuselmuster. */
      var eng = breit < 100;
      var kontrast = eng ? 2.45 : 1.95;
      var boden = eng ? -0.04 : -0.34;
      var hub = eng ? 0.22 : 0.40;
      for (var y = 0; y < hoch; y++) {
        for (var x = 0; x < breit; x++) {
          var p = (y * breit + x) * 4;
          var l = (d[p] * 0.299 + d[p + 1] * 0.587 + d[p + 2] * 0.114) / 255;
          l = (l - 0.46) * kontrast + 0.5;
          l = l < 0 ? 0 : (l > 1 ? 1 : l);
          var dk = 1 - l;
          var xr = x / breit;
          var auf = (front - xr) * 5 + 0.5;
          auf = auf < 0 ? 0 : (auf > 1 ? 1 : auf);
          var vor = boden + hub * auf;
          var sw2 = (BAYER[y & 7][x & 7] + 0.5) / 64;
          var col = (dk * 1.55 - 0.45 + vor) > sw2 ? TINTE : ((dk + vor) > sw2 ? farbe : PAPIER);
          d[p] = col[0]; d[p + 1] = col[1]; d[p + 2] = col[2]; d[p + 3] = 255;
        }
      }
      puffer.putImageData(bild2, 0, 0);
      if (leinwand.width !== breit || leinwand.height !== hoch) {
        leinwand.width = breit; leinwand.height = hoch;
      }
      c.imageSmoothingEnabled = false;
      c.drawImage(puffer.canvas, 0, 0);
    }

    function takt(ms) {
      if (!laeuft) return;
      requestAnimationFrame(takt);
      if (ms - start < 40) return;
      start = ms;
      zeichne(ms / 1000);
    }

    function einmal() {
      if (bild.complete && bild.naturalWidth) zeichne(3.6);
      else bild.addEventListener("load", function () { zeichne(3.6); }, { once: true });
    }
    einmal();

    return {
      an: function () {
        if (ruhig || laeuft) return;
        laeuft = true;
        requestAnimationFrame(takt);
      },
      aus: function () { laeuft = false; }
    };
  }

  /* ---- Koerper ---------------------------------------------------------- */
  /* Drei Kugeln in Hoeheneinheiten: zwei grosse treiben auseinander und wieder
     zusammen, eine kleine zieht ihre Bahn darum. Der Filter blaeht die Alpha-
     Kante auf und schneidet sie hart ab, dadurch fliessen die Kugeln ineinander. */
  /* Die Unschaerfe muss mit dem Fenster wachsen, sonst zerfliesst das Motiv im
     kleinen Satzfenster. Deshalb bekommt jedes Fenster seinen eigenen Filter. */
  var guss = 0;

  function filterAnlegen() {
    var ns = "http://www.w3.org/2000/svg";
    var id = "w-blick-guss-" + (++guss);
    var svg = document.createElementNS(ns, "svg");
    svg.setAttribute("class", "w-blick__guss");
    svg.setAttribute("aria-hidden", "true");
    var f = document.createElementNS(ns, "filter");
    f.setAttribute("id", id);
    f.setAttribute("x", "-25%"); f.setAttribute("y", "-25%");
    f.setAttribute("width", "150%"); f.setAttribute("height", "150%");
    var b = document.createElementNS(ns, "feGaussianBlur");
    b.setAttribute("in", "SourceGraphic");
    b.setAttribute("stdDeviation", "6");
    b.setAttribute("result", "weich");
    var m = document.createElementNS(ns, "feColorMatrix");
    m.setAttribute("in", "weich");
    m.setAttribute("type", "matrix");
    m.setAttribute("values", "1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 26 -13");
    f.appendChild(b); f.appendChild(m); svg.appendChild(f);
    document.body.appendChild(svg);
    return { id: id, blur: b, wert: 6 };
  }

  function bauKoerper(el) {
    var filter = filterAnlegen();
    var bild = el.querySelector("img");
    if (bild) bild.style.display = "none";
    var farbe = el.getAttribute("data-ton") || "#fe7e5e";
    var topf = document.createElement("span");
    topf.className = "w-blick__koerper";
    topf.style.filter = "url(#" + filter.id + ")";
    topf.setAttribute("aria-hidden", "true");
    var kugeln = [];
    for (var n = 0; n < 2; n++) {
      var k = document.createElement("i");
      k.style.background = farbe;
      topf.appendChild(k);
      kugeln.push(k);
    }
    el.appendChild(topf);
    /* Die kleine Kugel laeuft ungefiltert obendrueber. Sonst mischt die Unschaerfe
       Schwarz und Farbe an der Nahtstelle zu einem schmutzigen Verlauf. */
    var punkt = document.createElement("span");
    punkt.className = "w-blick__punkt";
    punkt.setAttribute("aria-hidden", "true");
    el.appendChild(punkt);
    kugeln.push(punkt);

    var laeuft = false;

    function setz(k, ox, oy, r, w, h, u) {
      var d = r * u * 2;
      k.style.width = d + "px";
      k.style.height = d + "px";
      k.style.left = (w / 2 + ox * u - d / 2) + "px";
      k.style.top = (h / 2 + oy * u - d / 2) + "px";
    }

    function zeichne(t) {
      var w = el.clientWidth, h = el.clientHeight;
      if (!w || !h) return;
      var weich = Math.max(1.4, Math.min(h, w / 2.29) * 0.043);
      if (Math.abs(weich - filter.wert) > 0.25) {
        filter.wert = weich;
        filter.blur.setAttribute("stdDeviation", weich.toFixed(2));
      }
      /* Bezugsmass: im breiten Brettfenster die Hoehe, im schmalen Satzfenster
         die Breite. Sonst wandern die Kugeln seitlich aus dem Bild. */
      var u = Math.min(h, w / 2.29);
      /* Im kleinen Fenster reicht die weite Bahn nicht: die Kugeln staenden
         die meiste Zeit als zwei Punkte da. Dort laufen sie enger und groesser. */
      var eng = u < 70;
      var ab = eng ? 0.20 : 0.30, weite = eng ? 0.26 : 0.40;
      var gr = eng ? 1.18 : 1;
      var d = 0.5 + 0.5 * Math.sin(t * 0.42);
      setz(kugeln[0], -(ab + weite * d), 0.02, 0.30 * gr, w, h, u);
      setz(kugeln[1], (ab + weite * d), -0.02, 0.26 * gr, w, h, u);
      setz(kugeln[2], 0.78 * Math.cos(t * 0.30 + 1.2), 0.52 * Math.sin(t * 0.30 + 1.2), 0.12, w, h, u);
    }

    function takt(ms) {
      if (!laeuft) return;
      requestAnimationFrame(takt);
      zeichne(ms / 1000);
    }
    zeichne(3.6);

    return {
      an: function () { if (ruhig || laeuft) return; laeuft = true; requestAnimationFrame(takt); },
      aus: function () { laeuft = false; }
    };
  }

  /* ---- Feld ------------------------------------------------------------- */
  /* Das Punktraster des Bretts, aber verformt: unter ihm bewegen sich Koerper,
     und wo einer liegt, wachsen die Punkte und laufen von Papier ueber den
     Eintragston nach Schwarz. Gezeichnet werden echte Kreise, nicht Pixel. */
  function bauFeld(el) {
    var bild = el.querySelector("img");
    if (bild) bild.style.display = "none";
    var F = ton(el.getAttribute("data-ton"));
    var leinwand = document.createElement("canvas");
    leinwand.className = "w-blick__feld";
    leinwand.setAttribute("aria-hidden", "true");
    el.appendChild(leinwand);
    var c = leinwand.getContext("2d");
    var laeuft = false, letzte = 0;

    function kugeln(t) {
      /* Eine Masse in der Mitte, drei laufen nach aussen und werden kleiner. */
      var B = [{ x: 0, y: 0, r: 0.22 }];
      for (var n = 0; n < 3; n++) {
        var p = ((t * 0.15 + n / 3) % 1), a = [0.35, 2.75, 4.3][n];
        B.push({
          x: p * 1.5 * Math.cos(a), y: p * 0.95 * Math.sin(a),
          r: 0.16 * (1 - p) * (1 - p * 0.3)
        });
      }
      return B;
    }

    function zeichne(t) {
      var w = el.clientWidth, h = el.clientHeight;
      if (!w || !h) return;
      var sk = w > 500 ? 2 : 3;
      if (leinwand.width !== w * sk) { leinwand.width = w * sk; leinwand.height = h * sk; }
      c.clearRect(0, 0, leinwand.width, leinwand.height);
      /* Rund 12 CSS-Pixel je Punkt, im Brett sind das 26 Spalten. */
      var spalten = Math.max(6, Math.round(w / 12.3));
      var B = kugeln(t), schritt = w / spalten;
      for (var gy = schritt / 2; gy < h; gy += schritt) {
        for (var gx = schritt / 2; gx < w; gx += schritt) {
          var ox = (gx - w / 2) / h, oy = (gy - h / 2) / h, su = 0;
          for (var n = 0; n < B.length; n++) {
            var dx = ox - B[n].x, dy = oy - B[n].y;
            su += B[n].r * B[n].r / (dx * dx + dy * dy + 1e-5);
          }
          var f = Math.min(1.8, su);
          var col = f < 1 ? misch(misch(PAPIER, F, 0.55), F, f) : misch(F, TINTE, Math.min(1, (f - 1) * 1.6));
          c.fillStyle = "rgb(" + (col[0] | 0) + "," + (col[1] | 0) + "," + (col[2] | 0) + ")";
          c.beginPath();
          c.arc(gx * sk, gy * sk, (1.0 + f * 2.6) * sk, 0, 6.2832);
          c.fill();
        }
      }
    }

    function takt(ms) {
      if (!laeuft) return;
      requestAnimationFrame(takt);
      if (ms - letzte < 40) return;
      letzte = ms;
      zeichne(ms / 1000);
    }
    zeichne(2.2);

    return {
      an: function () { if (ruhig || laeuft) return; laeuft = true; requestAnimationFrame(takt); },
      aus: function () { laeuft = false; }
    };
  }

  /* ---- Anschalten, solange das Fenster zu sehen ist --------------------- */
  var teile = [];
  fenster.forEach(function (el) {
    var art = el.getAttribute("data-visual");
    var t = art === "modul" ? bauClip(el)
      : (art === "korn" ? bauKorn(el)
      : (art === "koerper" ? bauKoerper(el)
      : (art === "feld" ? bauFeld(el) : null)));
    if (t) { t.el = el; teile.push(t); }
  });

  if (!("IntersectionObserver" in window)) {
    teile.forEach(function (t) { t.an(); });
    return;
  }
  var wache = new IntersectionObserver(function (eintraege) {
    eintraege.forEach(function (e) {
      var t = teile.filter(function (x) { return x.el === e.target; })[0];
      if (!t) return;
      if (e.isIntersecting) t.an(); else t.aus();
    });
  }, { rootMargin: "200px" });
  teile.forEach(function (t) { wache.observe(t.el); });
})();
