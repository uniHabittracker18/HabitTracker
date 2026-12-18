# HabitTracker

Habit-Tracker als Kommandozeilenprogramm in Python. Man legt tägliche Gewohnheiten an, hakt sie ab und sieht die aktuelle und längste Serie (Streak) als Text-Grafik. Alle Daten liegen in einer lokalen JSON-Datei. Es gibt kein Konto, keine Cloud und keine Netzwerkzugriffe.

Das Projekt ist die individuelle Projektarbeit im Kurs Software Engineering (WS 2026/27, Hochschule Flensburg), Thema 11.

## Voraussetzungen

- Python 3.10 oder neuer
- Zur Laufzeit keine weiteren Pakete

## Starten

Ohne Installation, im Hauptordner des Repos:

```bash
# Linux und macOS
PYTHONPATH=src python3 -m habit_tracker --help

# Windows (PowerShell)
$env:PYTHONPATH="src"; python -m habit_tracker --help
```

Mit Installation (gibt den Befehl `habit`):

```bash
pip install -e .
habit --help
```

## Befehle

| Befehl | Wirkung |
|---|---|
| `habit add "Sport"` | Gewohnheit anlegen |
| `habit list` | alle Gewohnheiten anzeigen, `[x]` heißt heute erledigt |
| `habit check "Sport"` | heute abhaken |
| `habit check "Sport" --date 2026-12-10` | einen anderen Tag nachtragen |
| `habit uncheck "Sport" [--date JJJJ-MM-TT]` | Abhaken zurücknehmen |
| `habit streak "Sport"` | aktuelle und längste Serie |
| `habit show` | Übersicht der letzten 14 Tage |
| `habit show --days 30` | Übersicht über 1 bis 90 Tage |
| `habit delete "Sport"` | löschen, mit Rückfrage (j/n) |

Beispiel:

```
$ habit show
Letzte 14 Tage (05.12. bis 18.12.), heute rechts
Sport  ··■■■·■■■■■■■■   aktuell 8, längste 8
Lesen  ■■■■····■■····   aktuell 0, längste 4

■ erledigt, · offen. Heute erledigt: 1 von 2.
```

`■` heißt erledigt, `·` heißt offen. Der älteste Tag steht links, heute rechts. Kann die Konsole `■` nicht darstellen (z. B. bei umgeleiteter Ausgabe unter Windows), nutzt das Programm `#` und `.`.

**Regel für die Serie:** Sie zählt aufeinanderfolgende Tage bis heute. Ist heute noch nicht abgehakt, zählt sie bis gestern. Fehlt auch gestern, ist sie 0.

Rückgabecodes: 0 Erfolg, 1 fachlicher Fehler (z. B. Name unbekannt), 2 falsche Bedienung, 3 Datei nicht lesbar oder kaputt, 130 Abbruch mit Strg+C.

## Daten

Die Daten liegen in `~/habits.json`. Mit der Umgebungsvariable `HABIT_FILE` lässt sich ein anderer Pfad festlegen. Eine kaputte Datei überschreibt das Programm nie. Es meldet den Fehler und lässt die Datei unverändert.

## Tests und Qualität

```bash
pip install pytest coverage flake8
PYTHONPATH=src python3 -m pytest -q
PYTHONPATH=src python3 -m coverage run --source=src -m pytest -q && python3 -m coverage report
python3 -m flake8 src tests
```

Ergebnisse stehen in `docs/testing/02-testbericht.md`.

## Coding-Standard

- Stil: PEP 8, geprüft mit `flake8` (Konfiguration in `.flake8`, Zeilenlänge höchstens 100).
- Bezeichner und Kommentare auf Deutsch, Modul-, Klassen- und Funktionsdokumentation als Docstring.
- Fachlogik (`model.py`, `service.py`) liest und schreibt weder Datei noch Konsole.
- Jede Änderung läuft über einen Branch mit Issue und Pull Request (`Closes #n`).

## Aufbau des Repos

| Ordner | Inhalt |
|---|---|
| `src/habit_tracker/` | Quelltext (`cli`, `service`, `model`, `render`, `storage`) |
| `tests/` | Unit- und Integrationstests |
| `docs/requirements/` | Anforderungen |
| `docs/architecture/` | Architektur und Entscheidungen (ADR) |
| `docs/design/` | Feinentwurf |
| `docs/testing/` | Testplan und Testbericht |
| `docs/change-request.md` | Änderungsanforderung CR-01 mit Auswirkungsanalyse |
| `docs/traceability.md` | Rückverfolgung von Anforderung bis Test |
| `docs/reflexion.md` | Reflexion zum Projekt |
| `ki-nutzung.md` | Offenlegung der KI-Nutzung |
| `CHANGELOG.md` | Änderungen je Version |
