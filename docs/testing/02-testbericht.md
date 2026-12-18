# Testbericht

Lauf vom 18.12.2026 mit Python 3.13 unter Linux.

## 1. Automatische Tests

```
68 passed, 27 subtests passed
```

Alle 68 Tests bestehen (TC-01 bis TC-68). Die gleiche Testsuite wurde zusätzlich mit Python 3.11 und 3.12 ausgeführt und besteht ebenfalls.

Die Akzeptanztests AT-01 bis AT-26 stehen in `docs/testing/03-akzeptanztests.md`, samt Systemtest von Hand.

## 2. Abdeckung (coverage)

| Modul | Anweisungen | nicht abgedeckt | Abdeckung |
|---|---|---|---|
| `model.py` | 37 | 0 | 100 % |
| `service.py` | 60 | 0 | 100 % |
| `storage.py` | 49 | 0 | 100 % |
| `render.py` | 34 | 0 | 100 % |
| `cli.py` | 103 | 0 | 100 % |
| `__main__.py` | 2 | 2 | 0 % |
| **Gesamt** | 286 | 2 | **99 %** |

NFR-05 verlangt mindestens 80 % für die Kernlogik. Erfüllt. Nicht abgedeckt ist nur `__main__.py` (zwei Zeilen Start über `python -m`). Dieser Start wird in TC-67 mit einem echten Prozess geprüft, den `coverage` aber nicht mitzählt.

## 3. Linter

`flake8 src tests` mit `max-line-length = 100` liefert keine Meldungen. NFR-05 erfüllt.

## 4. Nichtfunktionale Anforderungen

| NFR | Ergebnis | Nachweis |
|---|---|---|
| NFR-01 Antwortzeit | erfüllt | TC-47 bleibt mit 50 Gewohnheiten und je 1.100 Check-ins unter 0,5 s |
| NFR-02 Bedienbarkeit | teilweise | `--help` und Fehlertexte automatisch geprüft (TC-42, TC-44). Der Test mit einer Person, die das Programm nicht kennt, ist **noch nicht durchgeführt** |
| NFR-03 Nur lokal | erfüllt | TC-48 sucht Netzwerkmodule im Quelltext, keine gefunden |
| NFR-04 Datenintegrität | erfüllt | TC-10, TC-12, TC-27, TC-43 |
| NFR-06 Portabilität | teilweise | Linux mit Python 3.11, 3.12 und 3.13 getestet. Eine Prüfung der Quelltexte mit `vermin` ergibt als Mindestversion 3.7. Eine Konsole ohne Unicode wird in TC-67 nachgestellt. Windows, macOS und Python 3.10 sind **nicht direkt geprüft** |

## 5. Gefundene Fehler

| Nr. | Befund | Behebung |
|---|---|---|
| 1 | `habit check` gab die Streak nicht aus (AK-03.1). Gefunden beim Abgleich der Tests mit den Akzeptanzkriterien | Issue #13, PR #14, behoben |
| 2 | `habit show` brach mit `UnicodeEncodeError` ab, wenn die Ausgabe `■` nicht darstellen kann (z. B. cp1252). Gefunden bei der Gesamtprüfung | Issue #25, behoben, Test TC-67 |
| 3 | Streak-Schleife lief am kleinsten Datum in einen Überlauf (TC-60) | Issue #25, behoben |
| 4 | Eine Datei mit einem Namen, der kein Text ist, führte erst später zum Absturz (TC-61) | Issue #25, behoben |
| 5 | Eingabeende oder Strg+C beim Löschen zeigten einen Traceback (TC-64, TC-65) | Issue #25, behoben |
| 6 | Temporäre Datei blieb bei Schreibfehler liegen, kein `fsync` (TC-62) | Issue #25, behoben |
| 7 | Fehlertexte wichen vom Wortlaut der Akzeptanzkriterien ab | Issue #25, angeglichen |

Hinweis: Die Tests TC-53 bis TC-56 kamen mit der Änderung CR-01 hinzu (siehe `docs/change-request.md`), TC-57 bis TC-68 mit der Gesamtprüfung (Issue #25). Der Lauf oben schließt sie ein.

## 6. Offene Punkte

- NFR-02 mit einer weiteren Person durchführen und das Ergebnis hier eintragen.
- NFR-06: Start unter Windows oder macOS und mit Python 3.10 prüfen.
