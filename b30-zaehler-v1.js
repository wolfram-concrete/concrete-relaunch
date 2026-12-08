/* CONCRETE BRAND 2030, Zaehler fuer den Redaktionsbereich.
   Nutzt Vercel Web Analytics. Cookiefrei, speichert nichts im Browser,
   kein Personenbezug. Laeuft nur auf Seiten mit data-bereich.
   Zwei eigene Ereignisse:
     "beitrag gelesen"  das Ende eines Eintrags war im Bild
     "weiter im bereich" Klick auf einen anderen Eintrag des Bereichs
*/
(function () {
  "use strict";

  if (!document.body || !document.body.hasAttribute("data-bereich")) return;

  window.va = window.va || function () {
    (window.vaq = window.vaq || []).push(arguments);
  };

  var pfad = location.pathname.replace(/\/+$/, "") || "/";

  function melde(name, daten) {
    try {
      window.va("event", { name: name, data: daten });
    } catch (e) {}
  }

  var ende = document.querySelector(".w-echo");
  if (ende && typeof IntersectionObserver === "function") {
    var beobachter = new IntersectionObserver(function (eintraege) {
      for (var i = 0; i < eintraege.length; i++) {
        if (!eintraege[i].isIntersecting) continue;
        beobachter.disconnect();
        melde("beitrag gelesen", { seite: pfad });
        return;
      }
    }, { threshold: 0.6 });
    beobachter.observe(ende);
  }

  document.addEventListener("click", function (ereignis) {
    var knoten = ereignis.target;
    while (knoten && knoten !== document) {
      if (knoten.tagName === "A") break;
      knoten = knoten.parentNode;
    }
    if (!knoten || knoten.tagName !== "A") return;
    var ziel = knoten.getAttribute("href") || "";
    if (ziel.indexOf("/markenkommunikation-der-zukunft") !== 0) return;
    if (ziel === pfad) return;
    melde("weiter im bereich", { von: pfad, nach: ziel });
  }, true);
})();
