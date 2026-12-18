# Akzeptanztests

Die Akzeptanztests (AT) leiten sich aus den Akzeptanzkriterien (AK) in `docs/requirements/03-funktionale-anforderungen.md` ab. Jeder AT nennt Eingabe und erwartetes Ergebnis. Alle sind automatisiert (Spalte „Testfall“) und zusätzlich als Systemtest mit dem echten Programm von Hand ausgeführt (Abschnitt 2).

## 1. Tabelle

Datum im Beispiel: heute = 2026-12-18. `habit` steht für `python -m habit_tracker`.

| AT | AK | Eingabe | Erwartetes Ergebnis | Testfall |
|---|---|---|---|---|
| AT-01 | AK-01.1 | `habit add "Lesen"`, danach `habit list` | Meldung „angelegt“, Liste enthält Lesen | TC-31 |
| AT-02 | AK-01.2 | „Lesen“ existiert, `habit add "lesen"` | Fehlermeldung „gibt es schon“, Code 1, kein zweiter Eintrag | TC-16, TC-32 |
| AT-03 | AK-01.3 | `habit add ""` | Fehlermeldung „nicht leer“, Code 1, kein Eintrag | TC-14, TC-46 |
| AT-04 | AK-02.1 | „Lesen“ und „Sport“ angelegt, `habit list` | beide Namen erscheinen | TC-28, TC-31 |
| AT-05 | AK-02.2 | keine Gewohnheiten, `habit list` | Hinweistext statt leerer Ausgabe | TC-29 |
| AT-06 | AK-03.1 | `habit check "Lesen"` | „abgehakt“ und „Aktuelle Serie: 1 Tag.“ | TC-33 |
| AT-07 | AK-03.2 | `habit check "Lesen"` zum zweiten Mal | Hinweis „schon abgehakt“, Code 0, ein Eintrag | TC-17, TC-33 |
| AT-08 | AK-03.3 | `habit check "Lesen" --date 2026-12-19` | Fehlermeldung „Zukunft“, Code 1 | TC-18, TC-36 |
| AT-09 | AK-03.4 | `habit check "Unbekannt"` | Fehlermeldung „gibt es nicht“, Code 1 | TC-19, TC-42 |
| AT-10 | AK-03.5 | `habit check "Lesen" --date 2026-13-45` | Fehlermeldung mit Format `JJJJ-MM-TT`, Code 2 | TC-35 |
| AT-11 | AK-04.1 | „Lesen“ heute abgehakt, `habit uncheck "Lesen"` | Eintrag weg, Streak sinkt | TC-21, TC-24, TC-37 |
| AT-12 | AK-04.2 | kein Check-in heute, `habit uncheck "Lesen"` | Fehlermeldung „nicht abgehakt“, Code 1, keine Änderung | TC-22, TC-37 |
| AT-13 | AK-05.1 | Check-ins 16., 17., 18.12., `habit streak "Lesen"` | aktuelle Serie 3 | TC-02 |
| AT-14 | AK-05.2 | Check-ins 16. und 17.12. | aktuelle Serie 2 (Gnadenfrist) | TC-03, TC-23 |
| AT-15 | AK-05.3 | letzter Check-in 15.12. | aktuelle Serie 0 | TC-04, TC-49 |
| AT-16 | AK-05.4 | Check-ins 5. bis 9.12. und 16., 17.12. | längste Serie 5, aktuelle 2 | TC-50 |
| AT-17 | AK-05.5 | keine Check-ins | beide Werte 0 | TC-01 |
| AT-18 | AK-06.1 | Check-in heute, `habit show` | 14 Zeichen, letztes `■`, Rest `·`, Zahlen für beide Serien | TC-30, TC-39 |
| AT-19 | AK-06.2 | keine Gewohnheiten, `habit show` | Hinweistext | TC-29 |
| AT-20 | AK-07.1 | `habit delete "Sport"`, Antwort `j` | Gewohnheit samt Check-ins gelöscht | TC-26, TC-40 |
| AT-21 | AK-07.2 | `habit delete "Sport"`, Antwort `n` | „Nichts wurde gelöscht“, Daten unverändert | TC-41 |
| AT-22 | AK-08.1 | „Lesen“ anlegen und abhaken, Programm neu starten, `habit streak "Lesen"` | Gewohnheit und Check-in vorhanden | TC-09, TC-45 |
| AT-23 | AK-08.2 | Datei enthält `{kaputt`, `habit list` | Fehlermeldung, Code 3, Datei unverändert | TC-10, TC-43 |
| AT-24 | AK-09.1 | Check-in heute, `habit show --days 7` | 7 Zeichen, Kopfzeile „Letzte 7 Tage“ | TC-53 |
| AT-25 | AK-09.2 | `habit show` ohne Option | 14 Tage | TC-54 |
| AT-26 | AK-09.3 | `habit show --days 0` (auch 91, abc) | Fehlermeldung „1 bis 90“, Code 2, keine Übersicht | TC-55 |

Hinweis zu AT-02: Das Kriterium sagt „existiert bereits“, das Programm meldet „gibt es schon“. Gemeint ist dasselbe, der Wortlaut weicht ab.

## 2. Systemtest von Hand

Durchgeführt am 18.12.2026 mit dem echten Programm (`python -m habit_tracker`) und einer leeren Datendatei. Die Ausgaben sind unverändert übernommen.

```
$ habit add Lesen
Gewohnheit "Lesen" angelegt.                                   [Code 0]
$ habit add lesen
Fehler: Die Gewohnheit "lesen" gibt es schon.                  [Code 1]
$ habit add ""
Fehler: Der Name darf nicht leer sein.                         [Code 1]
$ habit check Lesen
Lesen am 2026-12-18 abgehakt.
Aktuelle Serie: 1 Tag.                                         [Code 0]
$ habit check Lesen
Lesen ist am 2026-12-18 schon abgehakt.
Aktuelle Serie: 1 Tag.                                         [Code 0]
$ habit check Lesen --date 2099-01-01
Fehler: Ein Datum in der Zukunft ist nicht erlaubt.            [Code 1]
$ habit check Lesen --date 2026-13-45
habit check: error: argument --date: "2026-13-45" ist kein gültiges Datum. Format: JJJJ-MM-TT   [Code 2]
$ habit check Unbekannt
Fehler: Gewohnheit "Unbekannt" gibt es nicht.                  [Code 1]
$ habit streak Lesen
Lesen: aktuelle Serie 1 Tag, längste Serie 1 Tag.              [Code 0]
$ habit uncheck Lesen
Abhaken von Lesen am 2026-12-18 zurückgenommen.                [Code 0]
$ habit uncheck Lesen
Fehler: Am 2026-12-18 ist "Lesen" nicht abgehakt.              [Code 1]
$ habit list
- Lesen                                                        [Code 0]
$ habit show --days 7
Letzte 7 Tage (12.12. bis 18.12.), heute rechts
Lesen  ·······   aktuell 0, längste 0                          [Code 0]
$ habit show --days 0
habit show: error: argument --days: "0" ist nicht erlaubt. Erlaubt sind 1 bis 90 Tage.   [Code 2]
$ habit list        (Datei enthält "{kaputt")
Dateifehler: Datei ... ist nicht lesbar: Expecting property name ...   [Code 3]
```

Die Datei enthielt danach weiterhin `{kaputt` (AT-23 bestanden). Alle Ausgaben entsprechen den erwarteten Ergebnissen aus Abschnitt 1. Es sind keine Abweichungen aufgetreten.

Nicht von Hand geprüft wurden: AT-20 und AT-21 mit echter Tastatureingabe, die 14-Tage-Ansicht mit Daten über mehrere Tage und der Neustart nach Programmende unter Windows und macOS.
