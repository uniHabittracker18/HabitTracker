# Änderungsanforderung CR-01

| Feld | Inhalt |
|---|---|
| ID | CR-01 |
| Titel | Anzeigezeitraum in `habit show` einstellbar |
| Datum der Bearbeitung | 18.12.2026 |
| Issue / Pull Request | #17 / siehe Pull Request zum Branch `feature/cr-01-anzeigezeitraum` |
| Status | umgesetzt |

## 1. Herkunft

Eine vorgegebene Änderungsanforderung vom 13.11.2026 liegt in diesem Projekt nicht vor. CR-01 ist deshalb eine **selbst gewählte Annahme**: Eine Nutzerin wünscht sich, die Übersicht nicht nur über 14, sondern über einen selbst gewählten Zeitraum zu sehen. Die Anforderung ist erfunden, um den Änderungsprozess (Auswirkungsanalyse, Anpassung der Artefakte, Umsetzung, Test) zu zeigen. Sie wurde erst nach dem Stand `v0.9` bearbeitet.

## 2. Beschreibung

`habit show` zeigt bisher immer 14 Tage. Künftig gilt `habit show --days N` mit N von 1 bis 90. Ohne Option bleibt es bei 14 Tagen. Ungültige Werte führen zu einer Fehlermeldung (Rückgabecode 2) und es erscheint keine Übersicht.

Neue Anforderung: REQ-10 (Should). Neue User Story: US-09 mit AK-09.1 bis AK-09.3.

## 3. Auswirkungsanalyse

| Artefakt | Betroffen? | Änderung |
|---|---|---|
| Anforderungen | ja | REQ-10, US-09, UC-04 (alternativer Ablauf 1a), Priorisierung Should, Rückverfolgungstabelle |
| Architektur | nein | Schnittstelle I-1 `overview(heute, tage=14)` hatte den Parameter schon. Keine ADR berührt |
| Feinentwurf | ja, klein | Hinweis zu `--days` im Ablauf `habit show` |
| Implementierung | ja | `cli.py`: Option `--days`, Funktion `parse_tage`. `service.py`, `model.py`, `storage.py` und `render.py` bleiben unverändert |
| Tests | ja | TC-53 bis TC-56 neu. Bestehende Tests bleiben gültig, da der Standard 14 bleibt |
| Dokumentation | ja | README (Befehlstabelle), Testplan, Testbericht, CHANGELOG, Traceability |
| Datenformat | nein | `habits.json` bleibt gleich, alte Dateien laufen weiter |
| Nichtfunktionale Anforderungen | geprüft | NFR-01: 90 Tage statt 14 ändert die Rechenzeit nicht merklich, da die Datei einmal geladen wird. Der Test TC-47 bleibt gültig. Die Ausgabe wird bei 90 Tagen breiter als ein 80-Zeichen-Terminal, das ist akzeptiert |

## 4. Aufwand, Risiko, Alternativen

- **Aufwand:** etwa eine Stunde einschließlich Tests und Dokumentation.
- **Risiko:** gering. Der Service nutzt den Parameter schon. Das Risiko liegt nur in der Eingabeprüfung.
- **Alternative 1:** feste Zusatzansichten (`--week`, `--month`). Verworfen, weil weniger flexibel und mehr Optionen.
- **Alternative 2:** Zeitraum in der Datei konfigurieren. Verworfen, weil es Zustand und ein neues Datenformat bräuchte.

## 5. Entscheidung und Umsetzung

Angenommen und umgesetzt, Priorität Should. Die Änderungen stehen in einem Branch mit eigenem Issue. Der Stand nach der Änderung ist `v1.0`.
