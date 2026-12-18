# Architekturentscheidungen (ADR)

Status jeweils: akzeptiert, Stand 18.12.2026.

## ADR-01 Python 3 mit Kommandozeile und nur Standardbibliothek

- **Kontext:** Das Programm soll lokal auf Windows, macOS und Linux laufen (NFR-06), ohne Installation von Zusatzpaketen und ohne Netzwerk (NFR-03).
- **Entscheidung:** Python 3.10+, Bedienung über `argparse`, keine externen Pakete zur Laufzeit.
- **Alternativen:** Java (Build-Aufwand), Web-App (Netzwerk, GUI ausgeschlossen), Click/Typer (zusätzliche Abhängigkeit).
- **Folgen:** `argparse` liefert `--help` und Fehlermeldungen. Die Ausgabe bleibt einfacher Text.
- **Bezug:** NFR-02, NFR-03, NFR-06.

## ADR-02 Speicherung in einer lokalen JSON-Datei

- **Kontext:** Es gibt wenige Daten (z. B. 50 Gewohnheiten, ca. 1.100 Check-ins je Gewohnheit, NFR-01) und einen Nutzer.
- **Entscheidung:** Eine Datei `habits.json` im Heimatverzeichnis des Nutzers, per Umgebungsvariable `HABIT_FILE` überschreibbar (für Tests).
- **Alternativen:** SQLite (mehr Aufwand für Schema und Zugriff ohne Nutzen bei dieser Datenmenge), CSV (verschachtelte Check-ins unhandlich).
- **Folgen:** Datei ist lesbar und lässt sich von Hand sichern. Bei jedem Aufruf wird sie komplett geladen. Bei der Datenmenge ist das schnell genug. Ein Zugriff mehrerer Programme gleichzeitig ist nicht abgesichert, das ist bei einem Nutzer vertretbar.
- **Bezug:** NFR-01, NFR-03.

## ADR-03 Schichtenarchitektur mit Storage hinter einer Schnittstelle

- **Kontext:** Die Streak-Regeln sind der wichtigste Teil und müssen gut testbar sein (NFR-05).
- **Entscheidung:** `service.py` kennt nur die Schnittstelle I-2 (`load`/`save`). Das Heute-Datum wird als Parameter übergeben. Die Fachlogik gibt nichts aus und liest keine Datei direkt.
- **Alternativen:** Alles in einem Modul, dann sind Tests nur über Terminal und echte Dateien möglich.
- **Folgen:** Tests nutzen einen Speicher im Arbeitsspeicher und feste Daten. Ein paar zusätzliche Dateien und Aufrufe sind der Preis.
- **Bezug:** NFR-05.

## ADR-04 Atomares Schreiben und Schutz vor kaputter Datei

- **Kontext:** Ein Absturz beim Schreiben darf keine Daten zerstören (NFR-04).
- **Entscheidung:** `save` schreibt in eine temporäre Datei im selben Ordner und ersetzt dann die Originaldatei mit `os.replace`. `load` bricht bei ungültigem JSON mit `StorageError` ab. Das Programm überschreibt die Datei in diesem Fall nicht.
- **Alternativen:** Direkt in die Datei schreiben (bei Absturz halbe Datei), Backup-Kopie bei jedem Speichern (mehr Dateien, kaum Zusatznutzen).
- **Folgen:** Der Nutzer bekommt eine Fehlermeldung mit dem Dateipfad und kann die Datei selbst reparieren.
- **Bezug:** NFR-04.

## ADR-05 Streak wird berechnet, nicht gespeichert

- **Kontext:** Das Rücknehmen oder Nachtragen von Check-ins (`--date`) kann jede Serie verändern.
- **Entscheidung:** Gespeichert werden nur die Check-in-Daten. Aktuelle und längste Streak werden bei jeder Abfrage daraus berechnet. Regel: Serie endet heute. Ist heute noch offen, zählt sie bis gestern. Fehlt auch gestern, ist sie 0.
- **Alternativen:** Streak-Zähler mitspeichern (muss bei Rücknahme und Nachtrag korrigiert werden, Fehlerquelle).
- **Folgen:** Es gibt keine inkonsistenten Zähler. Der Aufwand je Abfrage wächst mit der Zahl der Check-ins, bleibt bei der geplanten Größe weit unter 0,5 s.
- **Bezug:** NFR-01, REQ-05.

## Rückverfolgung ADR → Anforderung

| ADR | NFR | REQ |
|---|---|---|
| ADR-01 | NFR-02, NFR-03, NFR-06 | alle |
| ADR-02 | NFR-01, NFR-03 | REQ-08 |
| ADR-03 | NFR-05 | REQ-05 |
| ADR-04 | NFR-04 | REQ-08 |
| ADR-05 | NFR-01 | REQ-04, REQ-05 |
