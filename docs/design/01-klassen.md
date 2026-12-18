# Feinentwurf: Klassen und Module

Dieser Entwurf setzt die Architektur aus `docs/architecture/` um. Modul- und Klassennamen sind identisch mit dem Komponentendiagramm.

## 1. Klassendiagramm

```mermaid
classDiagram
    class Habit {
        +str name
        +date created
        +set~date~ checkins
    }
    class StreakInfo {
        +int current
        +int longest
    }
    class OverviewRow {
        +str name
        +list~bool~ days
        +StreakInfo streak
    }
    class HabitService {
        -JsonStorage storage
        +add(name, heute) Habit
        +list() list~Habit~
        +check(name, datum, heute) bool
        +uncheck(name, datum) None
        +streak(name, heute) StreakInfo
        +overview(heute, tage=14) list~OverviewRow~
        +delete(name) None
    }
    class JsonStorage {
        -Path path
        +load() list~Habit~
        +save(habits) None
    }
    class HabitError
    class StorageError

    HabitService --> JsonStorage : nutzt
    HabitService ..> Habit : verwaltet
    HabitService ..> StreakInfo : liefert
    HabitService ..> OverviewRow : liefert
    OverviewRow --> StreakInfo
    JsonStorage ..> Habit : lädt/speichert
    HabitService ..> HabitError : wirft
    JsonStorage ..> StorageError : wirft
```

## 2. Module und Funktionen

| Modul | Inhalt |
|---|---|
| `model.py` | `Habit`, `StreakInfo`, `OverviewRow` als Dataclasses. Funktionen `current_streak(checkins, heute)` und `longest_streak(checkins)` (reine Funktionen ohne Zustand) |
| `service.py` | `HabitService`, `HabitError`. Prüft Eingaben und ruft Storage auf |
| `storage.py` | `JsonStorage`, `StorageError`, `default_path()` (Umgebungsvariable `HABIT_FILE`, sonst `~/habits.json`) |
| `render.py` | `render_list(habits, heute=None)`, `render_overview(zeilen, heute, zeichen=None)`, `waehle_zeichen(kodierung)` |
| `cli.py` | `build_parser()`, `main(argv=None, heute=None) -> int`. Fragt beim Löschen nach j/n |

`heute` wird überall als Parameter übergeben. `main` setzt `date.today()` nur ein, wenn nichts übergeben wurde. Dadurch laufen Tests mit festem Datum.

## 3. Regeln im Service

| Regel | Umsetzung | Anforderung |
|---|---|---|
| Name wird getrimmt, 1 bis 50 Zeichen | `add` wirft `HabitError` sonst | REQ-01 |
| Name ist eindeutig, Groß-/Kleinschreibung egal | Vergleich mit `casefold()` | REQ-01 |
| Datum nicht in der Zukunft | `check` prüft `datum <= heute`, sonst `HabitError` | REQ-03 |
| Doppelter Check-in ändert nichts | `check` liefert `False` (neu: `True`), CLI meldet „bereits abgehakt“ | REQ-03 |
| Rücknahme nur bei vorhandenem Check-in | sonst `HabitError` | REQ-04 |
| Unbekannte Gewohnheit | jede Operation mit Namen wirft `HabitError` | REQ-02 bis REQ-07 |
| Löschen entfernt Gewohnheit samt Check-ins | `delete` speichert danach die Datei | REQ-07 |

Datumsformat auf der Kommandozeile: `JJJJ-MM-TT`. Ein ungültiges Datum wird in `cli.py` zu einer Fehlermeldung.

## 4. Rückgabewerte der CLI

| Code | Bedeutung |
|---|---|
| 0 | Erfolg |
| 1 | `HabitError` (fachlicher Fehler, Text auf stderr) |
| 2 | falsche Bedienung (macht `argparse`) |
| 3 | `StorageError` (Datei nicht lesbar oder kaputt, Datei bleibt unverändert) |
| 130 | Abbruch mit Strg+C (beim Löschen bleibt alles unverändert) |

## 5. Rückverfolgung

| Entwurfselement | REQ / NFR |
|---|---|
| `HabitService.add`, `list` | REQ-01, REQ-02 |
| `HabitService.check` | REQ-03 |
| `HabitService.uncheck` | REQ-04 |
| `current_streak`, `longest_streak`, `HabitService.streak` | REQ-05 |
| `HabitService.overview`, `render_overview` | REQ-06 |
| `HabitService.delete` | REQ-07 |
| `JsonStorage` | REQ-08, NFR-03, NFR-04 |
| `cli.py` Fehlerbehandlung, `--help` | NFR-02 |
