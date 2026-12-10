/* BRAND 2030 Abo.
 *
 * POST /api/abo            nimmt eine Anmeldung entgegen und reicht sie an das
 *                          Google-Skript weiter, das die Bestaetigungsmail schickt.
 * GET  /abo/bestaetigen    Klick aus der Bestaetigungsmail.
 * GET  /abo/abmelden       Klick auf den Abmeldelink.
 *
 * Die beiden GET-Adressen kommen ueber Rewrites in vercel.json hier an und
 * bekommen eine kleine Seite zurueck. Das Google-Skript selbst sieht niemand,
 * seine Adresse steht in ABO_UPSTREAM, das gemeinsame Wort in ABO_GEHEIMNIS.
 */

const UPSTREAM = process.env.ABO_UPSTREAM || "";
const GEHEIMNIS = process.env.ABO_GEHEIMNIS || "";

const ZUSTIMMUNG =
  "Mitteilung bei neuen Eintraegen in BRAND 2030, jederzeit abbestellbar.";

function seite(titel, zeile, satz, knopf) {
  return `<!DOCTYPE html>
<html lang="de"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>${titel} · BRAND 2030 · CONCRETE</title>
<style>
@font-face{font-family:"Arame";src:url("/fonts/arame-bold.woff2") format("woff2");font-weight:700;font-display:swap}
@font-face{font-family:"Grotesk";src:url("/fonts/rocgrotesk-regular.woff2") format("woff2");font-weight:400;font-display:swap}
html{-webkit-text-size-adjust:100%}
body{margin:0;min-height:100vh;display:flex;align-items:center;justify-content:center;
  background:#f6f6f3;color:#0d0d0d;font-family:"Grotesk",system-ui,sans-serif;
  background-image:radial-gradient(circle at 1px 1px,rgba(13,13,13,.1) 1px,transparent 1px);
  background-size:20px 20px;padding:24px}
main{max-width:30rem;background:#fff;padding:clamp(24px,4vw,40px)}
p.marke{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:11px;
  letter-spacing:.14em;text-transform:uppercase;color:rgba(13,13,13,.55);margin:0}
h1{font-family:"Arame",sans-serif;font-weight:700;font-size:clamp(26px,4vw,38px);
  line-height:1.05;letter-spacing:-.02em;margin:14px 0 0}
p.satz{font-size:15px;line-height:1.5;margin:14px 0 0}
a.zurueck{display:inline-block;margin-top:22px;background:#0d0d0d;color:#fe7e5e;
  text-decoration:none;padding:11px 15px;font-family:"Arame",sans-serif;font-weight:700;font-size:15px}
a.zurueck:hover{background:#fe7e5e;color:#0d0d0d}
</style>
</head><body>
<main>
<p class="marke">BRAND 2030</p>
<h1>${zeile}</h1>
<p class="satz">${satz}</p>
<a class="zurueck" href="/markenkommunikation-der-zukunft">${knopf}</a>
</main>
</body></html>`;
}

const SEITEN = {
  bestaetigt: seite("Abo bestätigt", "Dein Abo steht.",
    "Wir schreiben dir kurz, sobald ein neuer Eintrag da ist. Abmelden kannst du dich über den Link in jeder Mail.",
    "Zum Brett"),
  abgemeldet: seite("Abgemeldet", "Abgemeldet.",
    "Wir schreiben dir nicht mehr. Deine Adresse bleibt als abgemeldet vermerkt, damit sie nicht versehentlich wieder auf der Liste landet.",
    "Zum Brett"),
  fehler: seite("Link hat nicht funktioniert", "Der Link hat nicht funktioniert.",
    "Vielleicht ist er beim Kopieren zerschnitten worden. Schreib uns kurz an hallo@concrete-designs.de, dann klären wir das von Hand.",
    "Zum Brett")
};

async function readBody(req) {
  if (req.body && typeof req.body === "object") return req.body;
  if (typeof req.body === "string") return JSON.parse(req.body || "{}");
  let roh = "";
  for await (const stueck of req) roh += stueck;
  return JSON.parse(roh || "{}");
}

function absender(req) {
  const kette = String(req.headers["x-forwarded-for"] || "");
  return kette.split(",")[0].trim().slice(0, 45);
}

function zeigeSeite(res, art, status) {
  res.setHeader("Content-Type", "text/html; charset=utf-8");
  res.setHeader("Cache-Control", "no-store");
  res.setHeader("X-Robots-Tag", "noindex, nofollow");
  return res.status(status).send(SEITEN[art]);
}

module.exports = async function handler(req, res) {
  if (!UPSTREAM || !GEHEIMNIS) {
    if (req.method === "GET") return zeigeSeite(res, "fehler", 503);
    res.setHeader("Content-Type", "application/json; charset=utf-8");
    return res.status(503).json({ ok: false, error: "abo_nicht_eingerichtet" });
  }

  /* ---- Klick aus der Mail --------------------------------------------- */
  if (req.method === "GET") {
    const aktion = String((req.query && req.query.a) || "");
    const schluessel = String((req.query && req.query.t) || "");
    if ((aktion !== "bestaetigen" && aktion !== "abmelden") || !schluessel) {
      return zeigeSeite(res, "fehler", 400);
    }
    try {
      const ziel = UPSTREAM + (UPSTREAM.includes("?") ? "&" : "?") +
        "a=" + encodeURIComponent(aktion) +
        "&t=" + encodeURIComponent(schluessel) +
        "&geheimnis=" + encodeURIComponent(GEHEIMNIS);
      const antwort = await fetch(ziel, { redirect: "follow" });
      const wort = (await antwort.text()).trim().toLowerCase();
      if (wort !== "ok") return zeigeSeite(res, "fehler", 200);
      return zeigeSeite(res, aktion === "bestaetigen" ? "bestaetigt" : "abgemeldet", 200);
    } catch (fehler) {
      return zeigeSeite(res, "fehler", 200);
    }
  }

  /* ---- Anmeldung ------------------------------------------------------- */
  res.setHeader("Cache-Control", "no-store");
  res.setHeader("Content-Type", "application/json; charset=utf-8");

  if (req.method !== "POST") {
    res.setHeader("Allow", "GET, POST");
    return res.status(405).json({ ok: false, error: "method_not_allowed" });
  }

  try {
    const ein = await readBody(req);

    /* Der Honigtopf ist fuer Menschen unsichtbar. Ist er gefuellt, war es ein
       Skript: stille Zustimmung, damit es nichts dazulernt. */
    if (String(ein.website || "").trim()) return res.status(200).json({ ok: true });

    const adresse = String(ein.email || "").trim().toLowerCase().slice(0, 160);
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(adresse)) {
      return res.status(422).json({ ok: false, error: "adresse_ungueltig" });
    }

    const steuerung = new AbortController();
    const frist = setTimeout(() => steuerung.abort(), 12000);
    let antwort;
    try {
      antwort = await fetch(UPSTREAM, {
        method: "POST",
        headers: { "Content-Type": "text/plain;charset=UTF-8" },
        body: JSON.stringify({
          geheimnis: GEHEIMNIS,
          email: adresse,
          zustimmung: ZUSTIMMUNG,
          seite: String(ein.seite || "").slice(0, 200),
          ip: absender(req)
        }),
        redirect: "follow",
        signal: steuerung.signal
      });
    } finally {
      clearTimeout(frist);
    }

    const wort = (await antwort.text()).trim().toLowerCase();
    if (!antwort.ok || wort !== "ok") {
      console.error("abo_upstream_fehler", { status: antwort.status, wort });
      return res.status(502).json({ ok: false, error: "abo_nicht_gespeichert" });
    }
    return res.status(200).json({ ok: true });
  } catch (fehler) {
    console.error("abo_fehler", { name: (fehler && fehler.name) || "Error" });
    return res.status(502).json({ ok: false, error: "abo_nicht_erreichbar" });
  }
};
