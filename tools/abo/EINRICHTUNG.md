# Abo für BRAND 2030 einrichten

Das Abo läuft ohne gekauftes Werkzeug. Die Website nimmt die Adresse an, ein
Google-Skript schickt die Bestätigungsmail und führt die Liste in einer Tabelle.

**Diese Schritte muss Wolfram selbst machen**, weil sie im Google-Konto und in
der Vercel-Oberfläche stattfinden. Ohne sie antwortet `/api/abo` mit
`abo_nicht_eingerichtet`, und die Karte auf dem Brett meldet einen Fehler.

## 1. Tabelle anlegen

Neue Google-Tabelle im Drive, Name zum Beispiel `BRAND 2030 Abo`. Das
Tabellenblatt `Adressen` legt das Skript beim ersten Lauf selbst an, mit diesen
Spalten:

| A | B | C | D | E | F | G | H | I |
|---|---|---|---|---|---|---|---|---|
| Zeitpunkt Anmeldung | E-Mail | Status | Zeitpunkt Bestätigung | Zeitpunkt Abmeldung | Schlüssel | Zustimmungstext | Seite | IP |

Status ist `offen`, `bestaetigt` oder `abgemeldet`. Angeschrieben wird nur, was
auf `bestaetigt` steht.

Die Tabellen-ID steht in der Adresse zwischen `/d/` und `/edit`.

## 2. Skript anlegen

In der Tabelle: Erweiterungen, Apps Script. Den Inhalt von
`tools/abo/brand2030-abo.gs` hineinkopieren und oben drei Werte eintragen:

- `TABELLE_ID`: die ID aus Schritt 1
- `GEHEIMNIS`: ein langes Zufallswort, zum Beispiel aus
  `openssl rand -base64 32`. Es verhindert, dass jemand anderes das Skript
  aufruft. Dasselbe Wort kommt in Schritt 4 nach Vercel.
- `ABSENDER`: steht auf `hallo@concrete-designs.de`.

Damit die Mail von dieser Adresse kommt, muss sie im Gmail-Konto, dem das
Skript gehört, unter Einstellungen, Konten, "Senden als" eingetragen und
bestätigt sein. Fehlt der Eintrag, schickt Google die Mail von der eigenen
Adresse des Kontos.

## 3. Skript veröffentlichen

Im Skripteditor: Bereitstellen, neue Bereitstellung, Typ Web-App.

- Ausführen als: **ich selbst**
- Zugriff: **jeder**

Beim ersten Mal fragt Google nach Rechten für Tabelle und Gmail. Die Adresse,
die am Ende angezeigt wird, endet auf `/exec`. Die wird in Schritt 4 gebraucht.

Wichtig: Nach jeder Änderung am Skript eine **neue Version** bereitstellen,
sonst läuft weiter die alte.

## 4. Vercel

Im Projekt `concrete-relaunch` unter Settings, Environment Variables zwei
Werte anlegen, für Production und Preview:

- `ABO_UPSTREAM`: die `/exec`-Adresse aus Schritt 3
- `ABO_GEHEIMNIS`: dasselbe Zufallswort wie im Skript

Danach einmal neu bereitstellen, damit die Werte greifen.

## 5. Durchgang testen

1. Auf dem Brett die eigene Adresse eintragen. Die Karte meldet, dass eine Mail
   unterwegs ist.
2. In der Tabelle steht eine Zeile mit Status `offen`.
3. Die Mail kommt von `hallo@concrete-designs.de`. Der Bestätigungslink führt
   auf `concrete-designs.de/abo/bestaetigen`, die Seite bestätigt den Eingang.
4. In der Tabelle steht jetzt `bestaetigt` mit Zeitpunkt.
5. Den Abmeldelink aus derselben Mail anklicken. Status wird `abgemeldet`.

Landet die Mail im Spam, fehlt meist der SPF- oder DKIM-Eintrag der Domain.
Beides gehört zu Google Workspace und wird in der DNS-Verwaltung der Domain
hinterlegt.

## 6. Einen Eintrag verschicken

Es gibt keinen Automatismus, der auf neue Beiträge reagiert. Der Versand wird
von Hand ausgelöst:

Im Skripteditor die Funktion `schickeEintrag` öffnen, oben Titel, Satz und
Adresse des neuen Eintrags eintragen, dann ausführen. Sie schreibt nur an
Zeilen mit Status `bestaetigt` und hängt an jede Mail den eigenen Abmeldelink.

Gmail begrenzt den Versand. Ein Workspace-Konto darf am Tag etwa 1500 Mails
verschicken, ein privates Konto deutlich weniger. Für die ersten Monate reicht
das. Wird die Liste größer, lohnt sich der Wechsel auf ein Versandwerkzeug.

## Was noch offen ist

- Der Versand neuer Einträge läuft von Hand, siehe Schritt 6.
- Die Texte der Bestätigungsmail stehen im Skript und lassen sich dort ändern.
- Die Datenschutzerklärung beschreibt das Verfahren in Abschnitt 10. Sie wurde
  nicht anwaltlich geprüft.
