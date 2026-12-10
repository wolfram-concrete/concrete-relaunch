/* BRAND 2030 — Abo. Schickt die Adresse an /api/abo. Von dort geht sie an das
   Google-Skript, das die Bestaetigungsmail verschickt und die Tabelle fuehrt.
   Erst der Klick in dieser Mail setzt den Eintrag auf bestaetigt. */
(function () {
  "use strict";

  Array.prototype.forEach.call(document.querySelectorAll("form[data-abo]"), function (form) {
    var feld = form.querySelector('input[name="email"]');
    var topf = form.querySelector('input[name="website"]');
    var knopf = form.querySelector('button[type="submit"]');
    var stand = form.querySelector(".w-abo__stand");

    function sag(text) { if (stand) stand.textContent = text; }

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var adresse = (feld && feld.value || "").trim();
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(adresse)) {
        sag("Die Adresse sieht noch nicht vollständig aus.");
        if (feld) feld.focus();
        return;
      }
      knopf.disabled = true;
      sag("Einen Moment.");

      fetch("/api/abo", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          email: adresse,
          seite: location.pathname,
          website: (topf && topf.value) || ""
        })
      }).then(function (a) {
        return a.json().catch(function () { return { ok: a.ok }; });
      }).then(function (d) {
        if (d && d.ok) {
          form.innerHTML = '<p class="w-abo__stand">Fast. Wir haben dir eine Mail ' +
            'geschickt, ein Klick darin bestätigt das Abo.</p>';
        } else {
          knopf.disabled = false;
          sag("Das hat nicht geklappt. Schreib uns gern an hallo@concrete-designs.de.");
        }
      }).catch(function () {
        knopf.disabled = false;
        sag("Das hat nicht geklappt. Schreib uns gern an hallo@concrete-designs.de.");
      });
    });
  });
})();
