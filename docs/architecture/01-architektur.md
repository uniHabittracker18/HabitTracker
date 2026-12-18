# Architektur

## 1. Architekturstil

Das Programm ist **geschichtet** (Schichtenarchitektur) mit vier Bausteinen. Jede Schicht kennt nur die Schicht darunter.

| Schicht | Modul | Aufgabe |
|---|---|---|
| Bedienung | `cli.py` | Kommandozeile lesen, Befehle aufrufen, Fehler als Text ausgeben |
| Fachlogik | `service.py`, `model.py` | Gewohnheiten, Check-ins, Streak-Berechnung, Regeln |
| Darstellung | `render.py` | Text-Ausgabe der Liste und der 14-Tage-Übersicht |
| Datenhaltung | `storage.py` | JSON-Datei lesen und atomar schreiben |

### Begründung

- Das Projekt ist klein und läuft lokal in einem Prozess. Mehr als eine Schichtung ist nicht nötig.
- Die Streak-Regeln sind der Kern. Sie liegen in `service.py` ohne Ein- und Ausgabe und lassen sich deshalb direkt testen (NFR-05).
- Die Datei-Zugriffe sind in `storage.py` gekapselt. Ein späterer Wechsel des Speichers betrifft nur dieses Modul.

### Betrachtete Alternativen

| Alternative | Warum nicht |
|---|---|
| Ein einziges Skript | Streak-Logik, Ausgabe und Datei wären vermischt, Tests bräuchten Dateien und Terminal |
| Client-Server mit Web-Oberfläche | Verstößt gegen die Abgrenzung (keine GUI) und gegen NFR-03 (kein Netzwerk) |
| Ereignisbasiert (Event Sourcing) | Für eine Liste von Daten pro Gewohnheit zu aufwendig |

## 2. Komponentendiagramm

```mermaid
flowchart TB
    Nutzer([Nutzer]) --> CLI
    subgraph Programm
        CLI["cli.py<br/>Kommandozeile"]
        SVC["service.py<br/>HabitService"]
        MOD["model.py<br/>Habit, StreakInfo"]
        REN["render.py<br/>Textausgabe"]
        STO["storage.py<br/>JsonStorage"]
    end
    CLI -->|"I-1 Fachoperationen"| SVC
    CLI -->|"I-3 Darstellung"| REN
    SVC -->|"I-2 laden / speichern"| STO
    SVC --> MOD
    REN --> MOD
    STO --> MOD
    STO --> Datei[("habits.json")]
```

## 3. Schnittstellen

**I-1 HabitService** (genutzt von `cli.py`)

| Operation | Zweck | Anforderung |
|---|---|---|
| `add(name)` | Gewohnheit anlegen, Name eindeutig und nicht leer | REQ-01, REQ-02 |
| `list()` | alle Gewohnheiten | REQ-02 |
| `check(name, datum)` | Check-in setzen, doppelt ist wirkungslos, Zukunft abgelehnt | REQ-03 |
| `uncheck(name, datum)` | Check-in zurücknehmen | REQ-04 |
| `streak(name, heute)` | liefert `StreakInfo(aktuell, laengste)` | REQ-05 |
| `overview(heute, tage=14)` | Daten für die Übersicht | REQ-06 |
| `delete(name)` | Gewohnheit samt Check-ins entfernen | REQ-07 |

Fehler werden als `HabitError` (fachlich, z. B. „Name existiert schon") gemeldet. `cli.py` fängt sie ab und gibt Text aus (NFR-02).

**I-2 Storage** (genutzt von `service.py`)

| Operation | Zweck |
|---|---|
| `load() -> list[Habit]` | Datei lesen, bei fehlender Datei leere Liste |
| `save(habits)` | atomar schreiben (temporäre Datei, dann ersetzen) |

Fehler: `StorageError`, wenn die Datei kaputt ist. Die Datei wird dann nicht überschrieben (NFR-04). Das Heute-Datum wird dem Service übergeben, damit Tests ein festes Datum nutzen können.

**I-3 Render** (genutzt von `cli.py`)

`render_list(habits, heute)` und `render_overview(daten, heute)` liefern Text. Dabei steht `■` für erledigt und `·` für offen, links der älteste Tag, rechts heute.

## 4. Datenformat (`habits.json`)

```json
{
  "version": 1,
  "habits": [
    {"name": "Sport", "created": "2026-12-01",
     "checkins": ["2026-12-16", "2026-12-17"]}
  ]
}
```

Check-ins sind sortierte ISO-Daten. Die Streak wird bei jeder Abfrage aus diesen Daten berechnet und nicht gespeichert (siehe ADR-05).

## 5. Qualitätsziele → Entwurfsentscheidung

| NFR | Umsetzung in der Architektur | ADR |
|---|---|---|
| NFR-01 Antwortzeit | Datei wird einmal pro Aufruf geladen, Streak in einem Durchlauf | ADR-02, ADR-05 |
| NFR-02 Bedienbarkeit | Fehlerbehandlung zentral in `cli.py`, `argparse` liefert `--help` | ADR-01 |
| NFR-03 Nur lokal | Keine Netzwerkmodule, Daten in lokaler Datei | ADR-01, ADR-02 |
| NFR-04 Datensicherheit | Atomares Schreiben, kaputte Datei nie überschreiben | ADR-04 |
| NFR-05 Wartbarkeit/Tests | Fachlogik ohne Ein-/Ausgabe, Storage austauschbar | ADR-03 |
| NFR-06 Portabilität | Nur Standardbibliothek, Python 3.10+ | ADR-01 |
