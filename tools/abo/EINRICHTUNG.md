# Abo für BRAND 2030

Das Abo läuft ohne gekauftes Werkzeug. Die Website nimmt die Adresse an, eine
Vercel-Funktion reicht sie an ein Google-Skript weiter, das die
Bestätigungsmail schickt und die Liste in einer Tabelle führt.

Eingerichtet am 10. Dezember 2026.

## Die vier Teile

**Tabelle** `BRAND 2030 Abo` im Drive von wolfram@concrete-designs.de. Das Blatt
`Adressen` legt das Skript beim ersten Eintrag selbst an, mit diesen Spalten:

| A | B | C | D | E | F | G | H | I |
|---|---|---|---|---|---|---|---|---|
| Zeitpunkt Anmeldung | E-Mail | Status | Zeitpunkt Bestätigung | Zeitpunkt Abmeldung | Schlüssel | Zustimmungstext | Seite | IP |

Status ist `offen`, `bestaetigt` oder `abgemeldet`. Angeschrieben wird nur, was
auf `bestaetigt` steht.

**Skript** `BRAND 2030 Abo` unter script.google.com, derselbe Google-Zugang. Der
Code ist die Fassung aus `tools/abo/brand2030-abo.gs`, oben ergänzt um die
Tabellen-ID und ein zufälliges Geheimwort. Das Skript hat zwei Rechte bekommen:
Tabellen lesen und schreiben, und Mail versenden. Es darf kein Postfach lesen
und nichts löschen.

**Bereitstellung** als Web-App, ausgeführt als wolfram@concrete-designs.de,
Zugriff für jeden. Jeder könnte die Adresse aufrufen, aber ohne das Geheimwort
antwortet das Skript nur `abgelehnt`.

**Vercel** kennt die beiden Werte `ABO_UPSTREAM` (die Adresse der Web-App) und
`ABO_GEHEIMNIS` (dasselbe Wort wie im Skript), jeweils für Production und
Preview. Beide sind verschlüsselt hinterlegt und stehen nicht im Repo.

## Wer als Absender steht

Die Mail kommt von wolfram@concrete-designs.de, Antworten gehen an
hallo@concrete-designs.de. Der Grund: `hallo@` ist im Gmail-Konto nicht unter
Einstellungen, Konten, "Senden als" eingetragen, und ohne diesen Eintrag darf
kein Skript von dieser Adresse schicken.

Soll `hallo@` auch als Absender erscheinen, sind zwei Schritte nötig. Erstens
die Adresse in Gmail unter "Senden als" eintragen und den Code aus der
Bestätigungsmail eingeben. Zweitens im Skript `MailApp` gegen `GmailApp`
tauschen und die Option `from: ABSENDER` setzen. Der zweite Schritt kostet
etwas: `GmailApp` verlangt das volle Gmail-Recht, also Lesen, Schreiben und
Löschen des ganzen Postfachs. Für eine Bestätigungsmail ist das viel, deshalb
steht es so nicht drin.

## Einen neuen Eintrag verschicken

Es gibt keinen Automatismus, der auf neue Beiträge reagiert. Der Versand wird
von Hand ausgelöst:

Im Skripteditor die Funktion `schickeEintrag` öffnen, oben Titel, Satz und
Adresse des neuen Eintrags eintragen, dann ausführen. Sie schreibt nur an
Zeilen mit Status `bestaetigt` und hängt an jede Mail ihren eigenen
Abmeldelink.

Gmail begrenzt den Versand. Ein Workspace-Konto darf am Tag etwa 1500 Mails
verschicken. Für die ersten Monate reicht das. Wird die Liste größer, lohnt
sich der Wechsel auf ein Versandwerkzeug.

## Wenn etwas am Skript geändert wird

Nach jeder Änderung am Code eine **neue Bereitstellung** anlegen, sonst läuft
weiter die alte Version. Die Adresse der Web-App bleibt dabei gleich, solange
die bestehende Bereitstellung bearbeitet wird; eine ganz neue Bereitstellung
bekommt eine neue Adresse, die dann auch bei Vercel nachgetragen werden muss.

## Was offen ist

- Der Versand neuer Einträge läuft von Hand, siehe oben.
- Die Texte der Bestätigungsmail stehen im Skript und lassen sich dort ändern.
- Die Datenschutzerklärung beschreibt das Verfahren in Abschnitt 10. Sie wurde
  nicht anwaltlich geprüft.
- Landet die Mail im Spam, fehlt meist der SPF- oder DKIM-Eintrag der Domain.
  Beides gehört zu Google Workspace und wird in der DNS-Verwaltung hinterlegt.
