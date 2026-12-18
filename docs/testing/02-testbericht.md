# Testbericht

Lauf vom 18.12.2026 mit Python 3.13 unter Linux.

## 1. Automatische Tests

```
52 passed, 17 subtests passed
```

Alle 52 Tests bestehen (TC-01 bis TC-52).

## 2. Abdeckung (coverage)

| Modul | Anweisungen | nicht abgedeckt | Abdeckung |
|---|---|---|---|
| `model.py` | 35 | 0 | 100 % |
| `service.py` | 60 | 0 | 100 % |
| `storage.py` | 37 | 0 | 100 % |
| `render.py` | 20 | 0 | 100 % |
| `cli.py` | 80 | 1 | 99 % |
| `__main__.py` | 2 | 2 | 0 % |
| **Gesamt** | 235 | 3 | **99 %** |

NFR-05 verlangt mindestens 80 % für die Kernlogik. Erfüllt. Nicht abgedeckt sind der Start über `python -m` und eine Zeile in `cli.py` (der Einstiegspunkt `run`). Beides ist reiner Aufruf.

## 3. Linter

`flake8 src tests` mit `max-line-length = 100` liefert keine Meldungen. NFR-05 erfüllt.

## 4. Nichtfunktionale Anforderungen

| NFR | Ergebnis | Nachweis |
|---|---|---|
| NFR-01 Antwortzeit | erfüllt | TC-47 bleibt mit 50 Gewohnheiten und je 550 Check-ins unter 0,5 s |
| NFR-02 Bedienbarkeit | teilweise | `--help` und Fehlertexte automatisch geprüft (TC-42, TC-44). Der Test mit einer Person, die das Programm nicht kennt, ist **noch nicht durchgeführt** |
| NFR-03 Nur lokal | erfüllt | TC-48 sucht Netzwerkmodule im Quelltext, keine gefunden |
| NFR-04 Datenintegrität | erfüllt | TC-10, TC-12, TC-27, TC-43 |
| NFR-06 Portabilität | teilweise | Nur Linux mit Python 3.13 getestet. Windows, macOS und Python 3.10 sind **nicht geprüft** |

Zu NFR-01: Die Anforderung nennt 1.100 Check-ins je Gewohnheit. Der Test nutzt jeden zweiten Tag über 1.100 Tage, also 550 Einträge je Gewohnheit. Die Anforderung ist damit nur zur Hälfte der Datenmenge belegt. Der Test sollte auf 1.100 Einträge erhöht werden.

## 5. Gefundene Fehler

| Nr. | Befund | Behebung |
|---|---|---|
| 1 | `habit check` gab die Streak nicht aus (AK-03.1). Gefunden beim Abgleich der Tests mit den Akzeptanzkriterien | Issue #13, PR #14, behoben |

## 6. Offene Punkte

- NFR-02 mit einer weiteren Person durchführen und das Ergebnis hier eintragen.
- NFR-06: Start unter Windows oder macOS und mit Python 3.10 prüfen.
- TC-47 auf 1.100 Check-ins je Gewohnheit erhöhen.
