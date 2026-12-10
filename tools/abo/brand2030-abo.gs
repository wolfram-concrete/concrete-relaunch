/* BRAND 2030 Abo, Google Apps Script.
 *
 * Nimmt Anmeldungen entgegen, schreibt sie in eine Tabelle, schickt die
 * Bestaetigungsmail und verbucht Bestaetigung und Abmeldung. Aufgerufen wird
 * das Skript ausschliesslich von /api/abo auf der Website, nie direkt aus dem
 * Browser der Besucherinnen und Besucher.
 *
 * Einrichtung: siehe tools/abo/EINRICHTUNG.md im Repo.
 *
 * Tabellenblatt "Adressen", Spalten A bis I:
 *   A Zeitpunkt Anmeldung
 *   B E-Mail
 *   C Status            offen | bestaetigt | abgemeldet
 *   D Zeitpunkt Bestaetigung
 *   E Zeitpunkt Abmeldung
 *   F Schluessel        zufaellig, steckt in den Links der Mail
 *   G Zustimmungstext   Wortlaut, dem zugestimmt wurde
 *   H Seite             wo die Anmeldung stattfand
 *   I IP                fuer den Nachweis der Einwilligung
 */

var TABELLE_ID = "HIER_DIE_TABELLEN_ID_EINTRAGEN";
var BLATT = "Adressen";
var ABSENDER = "hallo@concrete-designs.de";
var ABSENDERNAME = "CONCRETE";
var BASIS = "https://www.concrete-designs.de";
var GEHEIMNIS = "HIER_EIN_LANGES_ZUFALLSWORT_EINTRAGEN";
var MELDUNG_AN = "wolfram@concrete-designs.de";

var SPALTEN = ["Zeitpunkt Anmeldung", "E-Mail", "Status", "Zeitpunkt Bestaetigung",
  "Zeitpunkt Abmeldung", "Schluessel", "Zustimmungstext", "Seite", "IP"];

/* ---- Tabelle ----------------------------------------------------------- */

function blatt() {
  var datei = SpreadsheetApp.openById(TABELLE_ID);
  var b = datei.getSheetByName(BLATT);
  if (!b) {
    b = datei.insertSheet(BLATT);
    b.appendRow(SPALTEN);
    b.setFrozenRows(1);
  }
  return b;
}

function zeilen(b) {
  var letzte = b.getLastRow();
  if (letzte < 2) return [];
  return b.getRange(2, 1, letzte - 1, SPALTEN.length).getValues();
}

function sucheAdresse(b, adresse) {
  var daten = zeilen(b);
  for (var i = 0; i < daten.length; i++) {
    if (String(daten[i][1]).trim().toLowerCase() === adresse) return { nr: i + 2, werte: daten[i] };
  }
  return null;
}

function sucheSchluessel(b, schluessel) {
  var daten = zeilen(b);
  for (var i = 0; i < daten.length; i++) {
    if (String(daten[i][5]) === schluessel) return { nr: i + 2, werte: daten[i] };
  }
  return null;
}

/* ---- Mail -------------------------------------------------------------- */

function mailText(schluessel) {
  var ja = BASIS + "/abo/bestaetigen?t=" + encodeURIComponent(schluessel);
  var nein = BASIS + "/abo/abmelden?t=" + encodeURIComponent(schluessel);
  return [
    "Du hast deine Adresse für BRAND 2030 eingetragen, unseren Arbeitsbereich zu der Frage,",
    "wie Marken kommunizieren, wenn KI zwischen ihnen und den Menschen steht.",
    "",
    "Ein Klick bestätigt das Abo:",
    ja,
    "",
    "Danach schreiben wir dir kurz, sobald ein neuer Eintrag steht. Warst du das nicht,",
    "dann ignorier diese Mail, es passiert nichts.",
    "",
    "Abmelden kannst du dich jederzeit, auch sofort:",
    nein,
    "",
    "Was wir mit deiner Adresse machen, steht in der Datenschutzerklärung:",
    BASIS + "/datenschutz",
    "",
    "CONCRETE – Brandbuilding GmbH",
    "Christian Rosenberger und Wolfram Stratmann"
  ].join("\n");
}

/* Verschickt wird ueber MailApp. Das Skript darf damit nur senden, es kann
   kein Postfach lesen und nichts loeschen. Die Mail traegt den Absendernamen
   CONCRETE und die Kontoadresse des Skripts, Antworten gehen an ABSENDER.
   Soll ABSENDER selbst als Absender erscheinen, braucht es den Gmail-Dienst mit dem
   vollen Gmail-Recht und einen bestaetigten Eintrag unter "Senden als". */
function sendeOptionen() {
  return { name: ABSENDERNAME, replyTo: ABSENDER };
}

function schickeBestaetigung(adresse, schluessel) {
  MailApp.sendEmail(adresse, "Bitte bestätige dein Abo für BRAND 2030",
    mailText(schluessel), sendeOptionen());
}

/* Jede Anmeldung und jede Bestaetigung geht als kurze Mail an MELDUNG_AN,
   mit dem Stand der Liste. Schlaegt dieser Versand fehl, laeuft der Vorgang
   trotzdem weiter: die Anmeldung auf der Website geht vor. */

function melde(was, adresse, seite, b) {
  if (!MELDUNG_AN) return;
  try {
    var daten = zeilen(b);
    var bestaetigt = 0, offen = 0;
    for (var i = 0; i < daten.length; i++) {
      if (daten[i][2] === "bestaetigt") bestaetigt++;
      else if (daten[i][2] === "offen") offen++;
    }
    var text = [
      was + ": " + adresse,
      "Seite: " + (seite || "unbekannt"),
      "Zeitpunkt: " + Utilities.formatDate(new Date(), "Europe/Berlin", "dd.MM.yyyy HH:mm"),
      "",
      "Auf der Liste: " + bestaetigt + " bestätigt, " + offen + " noch offen.",
      "Tabelle: https://docs.google.com/spreadsheets/d/" + TABELLE_ID
    ].join("\n");
    MailApp.sendEmail(MELDUNG_AN, "BRAND 2030 Abo: " + was, text, { name: ABSENDERNAME });
  } catch (fehler) {}
}

/* ---- Anmeldung --------------------------------------------------------- */

function doPost(e) {
  var lock = LockService.getScriptLock();
  try {
    lock.waitLock(20000);
    var ein = JSON.parse(e.postData.contents || "{}");
    if (ein.geheimnis !== GEHEIMNIS) return antwort("abgelehnt");

    var adresse = String(ein.email || "").trim().toLowerCase();
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(adresse)) return antwort("ungueltig");

    var b = blatt();
    var jetzt = new Date();
    var treffer = sucheAdresse(b, adresse);

    if (treffer && treffer.werte[2] === "bestaetigt") {
      /* Steht schon auf der Liste. Keine zweite Mail, keine Auskunft darueber. */
      return antwort("ok");
    }

    if (treffer) {
      /* Offen oder abgemeldet: neuer Schluessel, Zaehler zurueck auf offen. */
      var neu = Utilities.getUuid();
      b.getRange(treffer.nr, 1).setValue(jetzt);
      b.getRange(treffer.nr, 3).setValue("offen");
      b.getRange(treffer.nr, 4, 1, 2).setValues([["", ""]]);
      b.getRange(treffer.nr, 6).setValue(neu);
      b.getRange(treffer.nr, 7).setValue(String(ein.zustimmung || ""));
      b.getRange(treffer.nr, 8).setValue(String(ein.seite || ""));
      b.getRange(treffer.nr, 9).setValue(String(ein.ip || ""));
      schickeBestaetigung(adresse, neu);
      melde("Neue Anmeldung", adresse, String(ein.seite || ""), b);
      return antwort("ok");
    }

    var schluessel = Utilities.getUuid();
    b.appendRow([jetzt, adresse, "offen", "", "", schluessel,
      String(ein.zustimmung || ""), String(ein.seite || ""), String(ein.ip || "")]);
    schickeBestaetigung(adresse, schluessel);
    melde("Neue Anmeldung", adresse, String(ein.seite || ""), b);
    return antwort("ok");
  } catch (fehler) {
    return antwort("fehler");
  } finally {
    try { lock.releaseLock(); } catch (x) {}
  }
}

/* ---- Bestaetigung und Abmeldung ---------------------------------------- */

function doGet(e) {
  var lock = LockService.getScriptLock();
  try {
    lock.waitLock(20000);
    var p = (e && e.parameter) || {};
    if (p.geheimnis !== GEHEIMNIS) return antwort("abgelehnt");

    var schluessel = String(p.t || "");
    var aktion = String(p.a || "");
    if (!schluessel) return antwort("unbekannt");

    var b = blatt();
    var treffer = sucheSchluessel(b, schluessel);
    if (!treffer) return antwort("unbekannt");

    var jetzt = new Date();
    if (aktion === "bestaetigen") {
      if (treffer.werte[2] !== "bestaetigt") {
        b.getRange(treffer.nr, 3).setValue("bestaetigt");
        b.getRange(treffer.nr, 4).setValue(jetzt);
        melde("Abo bestätigt", String(treffer.werte[1]), String(treffer.werte[7]), b);
      }
      return antwort("ok");
    }
    if (aktion === "abmelden") {
      b.getRange(treffer.nr, 3).setValue("abgemeldet");
      b.getRange(treffer.nr, 5).setValue(jetzt);
      return antwort("ok");
    }
    return antwort("unbekannt");
  } catch (fehler) {
    return antwort("fehler");
  } finally {
    try { lock.releaseLock(); } catch (x) {}
  }
}

function antwort(wort) {
  return ContentService.createTextOutput(wort).setMimeType(ContentService.MimeType.TEXT);
}

/* ---- Versand an die Liste ----------------------------------------------- */
/* Von Hand aufzurufen, wenn ein neuer Eintrag steht: Titel, ein Satz und die
   Adresse der Seite eintragen, dann im Skripteditor starten. Jede Mail traegt
   ihren eigenen Abmeldelink. */

function schickeEintrag() {
  var TITEL = "Hier der Titel des Eintrags";
  var SATZ = "Hier der Satz, der im Brett unter der Zeile steht.";
  var ADRESSE = BASIS + "/markenkommunikation-der-zukunft/HIER-DER-PFAD";

  var b = blatt();
  var daten = zeilen(b);
  var gezaehlt = 0;
  for (var i = 0; i < daten.length; i++) {
    if (daten[i][2] !== "bestaetigt") continue;
    var nein = BASIS + "/abo/abmelden?t=" + encodeURIComponent(daten[i][5]);
    var text = [
      TITEL,
      "",
      SATZ,
      "",
      ADRESSE,
      "",
      "Abmelden: " + nein,
      "Datenschutz: " + BASIS + "/datenschutz",
      "",
      "CONCRETE – Brandbuilding GmbH"
    ].join("\n");
    MailApp.sendEmail(daten[i][1], "BRAND 2030: " + TITEL, text, sendeOptionen());
    gezaehlt++;
  }
  Logger.log("Verschickt: " + gezaehlt);
}
