// Bildergalerie im Bildmodul: startet, sobald sie im Bild ist, und laeuft einmal durch.
(function(){
  function init(){
    var galerien = [].slice.call(document.querySelectorAll("[data-gal]"));
    if (!galerien.length) return;
    galerien.forEach(aufbauen);
  }

  function aufbauen(g){
    var track = g.querySelector(".gal__track");
    if (!track) return;
    var dots  = [].slice.call(g.querySelectorAll(".gal__nav button"));
    var n = track.children.length, i = 0, timer = null, imBild = false;
    var wait = +(g.dataset.interval || 3000);
    var still = matchMedia("(prefers-reduced-motion:reduce)").matches;

    // Alle Bilder holen, bevor sie dran sind. Sonst wartet jeder Wechsel auf einen Download.
    function vorladen(){
      [].slice.call(track.querySelectorAll("img")).forEach(function(im){
        if (im.getAttribute("loading") === "lazy") im.setAttribute("loading", "eager");
        if (!im.complete) { var v = new Image(); if (im.srcset) v.srcset = im.srcset; v.src = im.src; }
      });
    }
    function show(k){
      i = (k + n) % n;
      track.style.transform = "translateX(" + (-i * 100) + "%)";
      dots.forEach(function(d, j){ d.setAttribute("aria-selected", j === i ? "true" : "false"); });
      if (i === n - 1) stop();            // am letzten Bild stehenbleiben, kein Ruecksprung
    }
    function start(){
      if (still || timer || !imBild || document.hidden || i === n - 1) return;
      timer = setInterval(function(){ show(i + 1); }, wait);
      g.dataset.galRunning = "1";
    }
    function stop(){ clearInterval(timer); timer = null; g.dataset.galRunning = "0"; }

    dots.forEach(function(d, j){ d.addEventListener("click", function(){ stop(); show(j); imBild = true; start(); }); });
    g.addEventListener("mouseenter", stop);
    g.addEventListener("mouseleave", start);
    document.addEventListener("visibilitychange", function(){ document.hidden ? stop() : start(); });
    show(0);

    if (document.readyState === "complete") setTimeout(vorladen, 1200);
    else window.addEventListener("load", function(){ setTimeout(vorladen, 1200); });

    if (!("IntersectionObserver" in window)) { imBild = true; vorladen(); start(); return; }
    new IntersectionObserver(function(eintraege){
      eintraege.forEach(function(e){
        if (e.isIntersecting && e.intersectionRatio >= 0.25) { imBild = true; vorladen(); start(); }
        else { imBild = false; stop(); }
      });
    }, { threshold: [0, 0.25] }).observe(g);
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
