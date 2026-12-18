# Feinentwurf: Datenmodell und Entwurfsprinzipien

## 1. Datenmodell

```mermaid
erDiagram
    HABIT ||--o{ CHECKIN : "hat"
    HABIT {
        string name "eindeutig ohne Groß-/Kleinschreibung, 1 bis 50 Zeichen"
        date created "Anlegedatum, JJJJ-MM-TT"
    }
    CHECKIN {
        date tag "ein Tag, je Gewohnheit höchstens einmal"
    }
```

Es gibt keine Datenbank. Die Daten liegen in einer JSON-Datei (ADR-02). Ein Check-in ist kein eigenes Objekt, sondern ein Datum in der Liste der Gewohnheit.

Schema der Datei `habits.json`:

| Feld | Typ | Bedeutung |
|---|---|---|
| `version` | Zahl | Formatversion, aktuell 1. Eine andere Zahl führt zu `StorageError` |
| `habits` | Liste | alle Gewohnheiten in der Reihenfolge des Anlegens |
| `habits[].name` | Text | Name der Gewohnheit |
| `habits[].created` | Text | Anlegedatum als `JJJJ-MM-TT` |
| `habits[].checkins` | Liste von Text | erledigte Tage als `JJJJ-MM-TT`, aufsteigend sortiert |

Im Programm entspricht das der Klasse `Habit` mit `name`, `created` und `checkins` als Menge von Daten (siehe Klassendiagramm). Die Streak steht nicht im Schema, sie wird berechnet (ADR-05).

## 2. Angewandte Entwurfsprinzipien

| Prinzip | Wo im Entwurf | Wirkung |
|---|---|---|
| Hohe Kohäsion | Jedes Modul hat genau eine Aufgabe: `model.py` Regeln der Streak, `service.py` Fachoperationen, `storage.py` Datei, `render.py` Text, `cli.py` Bedienung | Änderungen bleiben örtlich begrenzt. CR-01 betraf nur `cli.py` |
| Lose Kopplung | `HabitService` kennt den Speicher nur über `load()` und `save()`, nicht über Dateipfade oder JSON | Tests nutzen einen Speicher im Arbeitsspeicher (siehe `tests/test_service.py`) |
| Information Hiding | Das JSON-Format und das atomare Schreiben sind nur in `storage.py` bekannt | Das Format lässt sich ändern, ohne Service und CLI anzufassen |
| Trennung von Fachlogik und Ein-/Ausgabe | `model.py` und `service.py` lesen und schreiben weder Konsole noch Datei | Fachliche Regeln sind ohne Terminal testbar |
| Abhängigkeiten von außen übergeben | Das Datum „heute“, der Speicher und die Eingabefunktion werden an Service und `main` übergeben | Tests laufen mit festem Datum und ohne echte Benutzereingabe |
| Reine Funktionen für die Kernregel | `current_streak` und `longest_streak` haben keinen Zustand | Einfach zu prüfen, siehe TC-01 bis TC-07 |

## 3. Entwurfsmuster

- **Repository** (vereinfacht): `JsonStorage` verbirgt die Datenhaltung hinter `load` und `save`.
- **Dependency Injection** (per Konstruktor): `HabitService(storage)`. Ein Framework ist dafür nicht nötig.

Weitere Muster wurden bewusst nicht eingesetzt. Bei dieser Größe würden sie den Entwurf nur aufblähen.
