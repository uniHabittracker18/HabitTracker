# Changelog

Alle wichtigen Änderungen stehen hier. Das Format folgt „Keep a Changelog“, die Versionen den Tags im Repository.

## [1.0] - 2026-12-18

### Behoben
- `habit show` stürzte ab, wenn die Konsole `■` nicht darstellen kann. Es werden jetzt `#` und `.` verwendet.
- Streak-Berechnung lief am kleinsten Datum in einen Überlauf.
- Eine Datei mit einem Namen, der kein Text ist, führte zu einem Absturz. Sie wird jetzt als ungültig gemeldet.
- Eingabeende und Strg+C beim Löschen zeigen keinen Traceback mehr (Rückgabecode 130 bei Strg+C).
- Beim Speichern wird die temporäre Datei bei einem Fehler entfernt und vor dem Ersetzen auf den Datenträger gesichert.
- Fehlertexte entsprechen dem Wortlaut der Akzeptanzkriterien („existiert bereits“, „bereits abgehakt“, „nicht gefunden“).

### Geändert
- `habit list` zeigt mit `[x]`, was heute erledigt ist.
- `habit show` hat eine Legende und die Zeile „Heute erledigt: n von m“.
- Die Testsuite umfasst jetzt 68 Tests (Abdeckung 99 %), geprüft mit Python 3.11 bis 3.13.

### Hinzugefügt
- `habit show --days N` zeigt 1 bis 90 Tage statt fest 14 (CR-01, REQ-10, US-09).
- `docs/change-request.md` mit Auswirkungsanalyse.
- `docs/traceability.md`, `docs/reflexion.md`, `ki-nutzung.md`.

## [0.9] - 2026-12-18

### Hinzugefügt
- Implementierung: Modell, Speicherung, Fachlogik, Textausgabe, Kommandozeile.
- 52 Tests (Unit, Integration, Antwortzeit, Netzwerkfreiheit), Abdeckung 99 %, flake8 ohne Meldungen.
- README, Testplan und Testbericht.

### Behoben
- `habit check` gibt jetzt die Streak aus (AK-03.1).

## [0.3] - 2026-12-18

### Hinzugefügt
- Feinentwurf: Klassendiagramm, Sequenzdiagramme, Streak-Algorithmus, Fehlerbehandlung.

## [0.2] - 2026-12-18

### Hinzugefügt
- Architektur mit Komponentendiagramm und ADR-01 bis ADR-05.

## [0.1] - 2026-12-18

### Hinzugefügt
- Anforderungen: Vision, Stakeholder, Use Cases, User Stories, NFR, Priorisierung.
