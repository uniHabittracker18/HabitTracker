# Feinentwurf: Abläufe und Algorithmen

## 1. Sequenzdiagramm `habit check "Sport"`

```mermaid
sequenceDiagram
    actor N as Nutzer
    participant C as cli.py
    participant S as HabitService
    participant D as JsonStorage
    N->>C: habit check "Sport"
    C->>S: check("Sport", heute, heute)
    S->>D: load()
    D-->>S: Liste der Habits
    alt Gewohnheit unbekannt oder Datum in der Zukunft
        S-->>C: HabitError
        C-->>N: Fehlermeldung, Code 1
    else Check-in schon vorhanden
        S-->>C: False
        C-->>N: "Bereits abgehakt", dazu die Streak
    else neuer Check-in
        S->>D: save(habits)
        S-->>C: True
        C-->>N: "Abgehakt", dazu die Streak
    end
```

## 2. Sequenzdiagramm `habit show`

```mermaid
sequenceDiagram
    actor N as Nutzer
    participant C as cli.py
    participant S as HabitService
    participant D as JsonStorage
    participant R as render.py
    N->>C: habit show
    C->>S: overview(heute, 14)
    S->>D: load()
    D-->>S: Liste der Habits
    S-->>C: Liste von OverviewRow
    C->>R: render_overview(zeilen, heute)
    R-->>C: Text
    C-->>N: 14-Tage-Ansicht
```

Beispielausgabe (heute ist der 18.12.):

```
Letzte 14 Tage (05.12. bis 18.12.), heute rechts
Sport  ··■■■·■■■■■■■■   aktuell 8, längste 8
Lesen  ■■■■····■■····   aktuell 0, längste 4

■ erledigt, · offen. Heute erledigt: 1 von 2.
```

Kann die Ausgabe `■` nicht darstellen (z. B. Kodierung cp1252), wählt `render.py` über `waehle_zeichen` die Zeichen `#` und `.`. `habit list` zeigt mit dem heutigen Datum `[x]` für heute erledigt und `[ ]` für offen.

Der älteste der 14 Tage steht links, heute rechts. Mit `habit show --days N` (1 bis 90) zeigt `cli.py` N Tage. Dazu gibt `cli.py` N als zweiten Parameter an `overview(heute, tage)` weiter (CR-01). Die Kopfzeile in `render.py` nennt die Zahl der Tage aus der Länge der Tagesliste. `■` heißt erledigt, `·` heißt offen.

## 3. Algorithmus Streak

Eingabe: Menge `checkins` (Daten) und `heute`.

**Aktuelle Streak**

```
funktion current_streak(checkins, heute):
    start = heute  wenn heute in checkins  sonst  heute - 1 Tag
    wenn start nicht in checkins:
        gib 0 zurück
    n = 0
    solange start in checkins:
        n = n + 1
        start = start - 1 Tag
    gib n zurück
```

**Längste Streak**

```
funktion longest_streak(checkins):
    wenn checkins leer: gib 0 zurück
    tage = sortiere(checkins)
    lauf = 1
    beste = 1
    für jeden Tag ab dem zweiten:
        wenn Tag == voriger Tag + 1:  lauf = lauf + 1
        sonst:                        lauf = 1
        beste = max(beste, lauf)
    gib beste zurück
```

Laufzeit: Die aktuelle Streak läuft einmal über die Serie. Die längste sortiert einmal. Beides ist bei den geplanten 1.100 Check-ins je Gewohnheit weit unter der Grenze von NFR-01.

**Testfälle (Beispiele, heute = 2026-12-18)**

| Check-ins | aktuell | längste | Begründung |
|---|---|---|---|
| keine | 0 | 0 | leer |
| 16., 17., 18. | 3 | 3 | heute abgehakt |
| 16., 17. | 2 | 2 | heute offen, Serie zählt bis gestern |
| 15., 16. | 0 | 2 | gestern fehlt, Serie gebrochen |
| 10., 11., 12., 16., 17. | 2 | 3 | ältere Serie ist länger |
| 18. | 1 | 1 | nur heute |

## 4. Schreiben der Datei

```
funktion save(habits):
    daten = in JSON umwandeln (Check-ins sortiert, Daten als JJJJ-MM-TT)
    temp = Datei im selben Ordner, Name ".habits.json.tmp"
    temp schreiben, leeren (flush) und auf den Datenträger sichern (fsync)
    os.replace(temp, Zieldatei)
```

Beim Laden gilt: Fehlt die Datei, ist die Liste leer. Ist der Inhalt kein gültiges JSON oder fehlt ein Pflichtfeld, wirft `load` einen `StorageError`. Die CLI bricht dann mit Code 3 ab und speichert nichts. Dasselbe gilt, wenn ein Name kein Text ist oder `checkins` keine Liste ist. Schlägt das Schreiben fehl, wird die temporäre Datei wieder gelöscht.

## 5. Fehlerbehandlung (Zusammenfassung)

| Fehler | Wo erkannt | Reaktion |
|---|---|---|
| Name leer, zu lang, doppelt | `HabitService.add` | `HabitError`, Code 1 |
| Gewohnheit unbekannt | `HabitService` | `HabitError`, Code 1 |
| Datum ungültig | `cli.py` | Fehlermeldung mit Format `JJJJ-MM-TT`, Code 1 |
| Datum in der Zukunft | `HabitService.check` | `HabitError`, Code 1 |
| Datei kaputt | `JsonStorage.load` | `StorageError`, Code 3, Datei bleibt unverändert |
| Datei nicht beschreibbar | `JsonStorage.save` | `StorageError`, Code 3 |
