# Testplan

## 1. Ziel und Strategie

Geprüft wird, ob die Akzeptanzkriterien (AK) und nichtfunktionalen Anforderungen (NFR) aus `docs/requirements/` erfüllt sind.

| Ebene | Was wird geprüft | Datei |
|---|---|---|
| Unit | Streak-Berechnung, Speicherung, Fachlogik, Textausgabe | `tests/test_model.py`, `test_storage.py`, `test_service.py`, `test_render.py` |
| Integration | Befehle über die Kommandozeile mit echter Datei im temporären Ordner | `tests/test_cli.py` |
| Nichtfunktional | Antwortzeit (NFR-01), keine Netzwerkmodule (NFR-03) | `tests/test_cli.py` (Klasse `NfrTest`) |
| Akzeptanz | Akzeptanzkriterien mit Eingabe und erwartetem Ergebnis | `docs/testing/03-akzeptanztests.md` |
| Statisch | PEP 8 mit flake8 (NFR-05) | `.flake8` |
| Manuell | Bedienbarkeit (NFR-02), Betriebssysteme (NFR-06) | siehe Testbericht |

Werkzeuge: `pytest` (führt die `unittest`-Klassen aus), `coverage`, `flake8`. Alle Tests nutzen ein festes Datum (2026-12-18) und temporäre Dateien. Sie ändern nie die echte `habits.json`.

## 2. Testfälle

| TC | Prüft | Anforderung / AK | Datei |
|---|---|---|---|
| TC-01 bis TC-07 | Streak: leer, heute abgehakt, Gnadenfrist, gebrochen, ältere Serie länger, nur heute, Monatsgrenze | REQ-05, AK-05.1 bis AK-05.5 | test_model |
| TC-08 | fehlende Datei ergibt leere Liste | REQ-08 | test_storage |
| TC-09 | Speichern und Laden ergibt gleiche Daten, Check-ins sortiert | REQ-08, AK-08.1 | test_storage |
| TC-10 | kaputte Datei: Fehler, Inhalt bleibt | NFR-04, AK-08.2 | test_storage |
| TC-11 | ungültiges Format, falsche Version | NFR-04 | test_storage |
| TC-12 | keine temporäre Datei übrig | NFR-04 | test_storage |
| TC-51, TC-52 | Schreibfehler, Standardpfad und `HABIT_FILE` | NFR-04 | test_storage |
| TC-13 bis TC-16 | Anlegen: Name getrimmt, leer, zu lang, doppelt | REQ-01, AK-01.1 bis AK-01.3 | test_service |
| TC-17, TC-18 | Abhaken: neu, doppelt, Zukunft | REQ-03, AK-03.2, AK-03.3 | test_service |
| TC-19 | unbekannte Gewohnheit bei allen Befehlen | AK-03.4 | test_service |
| TC-20 | Nachtragen | REQ-03 | test_service |
| TC-21, TC-22 | Zurücknehmen, ohne Check-in | REQ-04, AK-04.1, AK-04.2 | test_service |
| TC-23, TC-24, TC-49, TC-50 | Streak über den Service, nach Rücknahme, vor drei Tagen, längste aus alter Serie | REQ-05, AK-05.1 bis AK-05.4 | test_service |
| TC-25 | Übersicht mit 14 Tagen | REQ-06 | test_service |
| TC-26 | Löschen | REQ-07 | test_service |
| TC-27 | Fehler speichern nichts | NFR-04 | test_service |
| TC-28, TC-29 | Liste und Hinweistext bei leerer Liste | REQ-02, AK-02.1, AK-02.2, AK-06.2 | test_render |
| TC-30 | 14-Tage-Ansicht als Text | REQ-06, AK-06.1 | test_render |
| TC-31, TC-32, TC-46 | CLI: anlegen, auflisten, doppelt, leerer Name | REQ-01, REQ-02, AK-01.1 bis AK-01.3 | test_cli |
| TC-33 bis TC-36 | CLI: abhaken heute, doppelt, mit Datum, ungültiges Datum, Zukunft; Streak-Ausgabe | REQ-03, AK-03.1 bis AK-03.5 | test_cli |
| TC-37 | CLI: zurücknehmen | REQ-04, AK-04.1, AK-04.2 | test_cli |
| TC-38 | CLI: Streak-Text, Einzahl und Mehrzahl | REQ-05 | test_cli |
| TC-39 | CLI: Übersicht | REQ-06, AK-06.1 | test_cli |
| TC-40, TC-41 | CLI: Löschen mit j und n | REQ-07, AK-07.1, AK-07.2 | test_cli |
| TC-42 | CLI: unbekannte Gewohnheit, Fehlertext | NFR-02 | test_cli |
| TC-43 | CLI: kaputte Datei, Code 3, Datei unverändert | NFR-04, AK-08.2 | test_cli |
| TC-44 | CLI: ohne Befehl Code 2, `--help` nennt alle Befehle | NFR-02 | test_cli |
| TC-45 | Daten bleiben nach Neustart erhalten | REQ-08, AK-08.1 | test_cli |
| TC-53 bis TC-56 | CLI: `show --days`, Standard 14, ungültige Werte, Grenzen 1 und 90 | REQ-10, AK-09.1 bis AK-09.3 | test_cli |
| TC-57 bis TC-59 | Liste mit heutigem Stand `[x]`, Ersatzzeichen `#` und `.`, Übersicht mit Ersatzzeichen | REQ-02, REQ-06, NFR-06 | test_render |
| TC-60 | Streak am kleinsten möglichen Datum ohne Überlauf | REQ-05 | test_model |
| TC-61 bis TC-63 | Datei mit falschem Typ für Name oder Check-ins, temporäre Datei nach Fehler entfernt, `~` im Pfad | NFR-04 | test_storage |
| TC-64, TC-65 | Löschen bei Eingabeende und bei Strg+C | REQ-07, NFR-02 | test_cli |
| TC-66 | `habit list` zeigt den heutigen Stand | REQ-02 | test_cli |
| TC-67 | `habit show` in einer Konsole ohne Unicode (echter Prozess, cp1252) | REQ-06, NFR-06 | test_cli |
| TC-68 | Einstiegspunkt `run` beendet mit Rückgabecode | NFR-02 | test_cli |
| TC-47 | 50 Gewohnheiten mit je 1.100 Check-ins, `show` unter 0,5 s | NFR-01 | test_cli |
| TC-48 | keine Netzwerk-Importe im Quelltext | NFR-03 | test_cli |

Die Rückverfolgung von Anforderung zu Testfall steht gesammelt in `docs/traceability.md`.

## 3. Abbruch- und Erfolgskriterien

- Alle automatischen Tests grün.
- Anweisungsabdeckung der Kernlogik (`model`, `service`, `storage`) mindestens 80 % (NFR-05).
- flake8 ohne Meldungen.
- Alle Must-Anforderungen haben mindestens einen Testfall.
