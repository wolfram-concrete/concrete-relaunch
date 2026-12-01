// Bildergalerie im Hero: laeuft von selbst, Breadcrumbs springen gezielt.
(function(){
  function init(){
    var g = document.querySelector("[data-gal]");
    if (!g) return;
    var track = g.querySelector(".gal__track");
    var dots  = [].slice.call(g.querySelectorAll(".gal__nav button"));
    var n = track.children.length, i = 0, timer = null;
    var wait = +(g.dataset.interval || 3000);
    var still = matchMedia("(prefers-reduced-motion:reduce)").matches;
    function show(k){
      i = (k + n) % n;
      track.style.transform = "translateX(" + (-i * 100) + "%)";
      dots.forEach(function(d, j){ d.setAttribute("aria-selected", j === i ? "true" : "false"); });
      if (i === n - 1) stop();            // am letzten Bild stehenbleiben, kein Ruecksprung
    }
    function start(){ if (still || timer || i === n - 1) return; timer = setInterval(function(){ show(i + 1); }, wait); g.dataset.galRunning = "1"; }
    function stop(){ clearInterval(timer); timer = null; g.dataset.galRunning = "0"; }
    dots.forEach(function(d, j){ d.addEventListener("click", function(){ stop(); show(j); start(); }); });
    g.addEventListener("mouseenter", stop);
    g.addEventListener("mouseleave", start);
    document.addEventListener("visibilitychange", function(){ document.hidden ? stop() : start(); });
    show(0);
    start();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
