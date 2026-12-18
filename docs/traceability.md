# Rückverfolgbarkeit (Traceability)

Die Tabellen zeigen, wo jede Anforderung im Entwurf, im Code und in den Tests wiederkommt. Die IDs sind in allen Artefakten gleich.

Ablauf: REQ → User Story (US) mit Akzeptanzkriterien (AK) → Entwurf → Code → Testfälle (TC).

## 1. Funktionale Anforderungen

| REQ | Priorität | UC / US / AK | Entwurf und Architektur | Code (`src/habit_tracker/`) | Testfälle |
|---|---|---|---|---|---|
| REQ-01 Anlegen | Must | UC-01 / US-01 / AK-01.1 bis 01.3 | I-1 `add`, Regeln im Service | `service.py` `add`, `cli.py` | TC-13 bis TC-16, TC-31, TC-32, TC-46 |
| REQ-02 Auflisten | Must | UC-01 / US-02 / AK-02.1, 02.2 | I-1 `list`, I-3 `render_list` | `service.py` `list`, `render.py` `render_list` | TC-28, TC-29, TC-31, TC-57, TC-66 |
| REQ-03 Abhaken | Must | UC-02 / US-03 / AK-03.1 bis 03.5 | I-1 `check`, Ablauf `habit check` | `service.py` `check`, `cli.py` | TC-17 bis TC-20, TC-33 bis TC-36 |
| REQ-04 Zurücknehmen | Should | UC-06 / US-04 / AK-04.1, 04.2 | I-1 `uncheck` | `service.py` `uncheck` | TC-21, TC-22, TC-24, TC-37 |
| REQ-05 Streak | Must | UC-03 / US-05 / AK-05.1 bis 05.5 | ADR-05, Algorithmus Streak | `model.py` `current_streak`, `longest_streak`, `service.py` `streak` | TC-01 bis TC-07, TC-23, TC-24, TC-38, TC-49, TC-50, TC-60 |
| REQ-06 Visualisieren | Must | UC-04 / US-06 / AK-06.1, 06.2 | I-1 `overview`, I-3 `render_overview`, Ablauf `habit show` | `service.py` `overview`, `render.py` `render_overview` | TC-25, TC-29, TC-30, TC-39, TC-58, TC-59, TC-67 |
| REQ-07 Löschen | Should | UC-05 / US-07 / AK-07.1, 07.2 | I-1 `delete` | `service.py` `delete`, `cli.py` (Rückfrage) | TC-26, TC-40, TC-41, TC-64, TC-65 |
| REQ-08 Speichern | Must | UC-07 / US-08 / AK-08.1, 08.2 | ADR-02, ADR-04, I-2 | `storage.py` | TC-08 bis TC-12, TC-43, TC-45, TC-51, TC-52, TC-61 bis TC-63 |
| REQ-09 Erfolgsquote 30 Tage | Could | – | – | **nicht umgesetzt** | – |
| REQ-10 Anzeigezeitraum | Should | UC-04 / US-09 / AK-09.1 bis 09.3 | CR-01, Ablauf `habit show` | `cli.py` `parse_tage`, Option `--days` | TC-53 bis TC-56 |

REQ-09 war als „Could“ eingestuft und wurde aus Zeitgründen nicht gebaut. Das ist beabsichtigt.

## 2. Nichtfunktionale Anforderungen

| NFR | Entscheidung | Umsetzung | Prüfung |
|---|---|---|---|
| NFR-01 Antwortzeit | ADR-02, ADR-05 | Datei einmal laden, Streak in einem Durchlauf | TC-47 |
| NFR-02 Bedienbarkeit | ADR-01 | `argparse` mit `--help`, zentrale Fehlertexte in `cli.py` | TC-42, TC-44, TC-64, TC-65, TC-68. Test mit fremder Person offen |
| NFR-03 Nur lokal | ADR-01, ADR-02 | keine Netzwerkmodule | TC-48 |
| NFR-04 Datenintegrität | ADR-04 | `storage.py` `save` über temporäre Datei, `load` prüft Format | TC-10 bis TC-12, TC-27, TC-43, TC-61 bis TC-63 |
| NFR-05 Wartbarkeit | ADR-03 | Schichten, Speicher hinter Schnittstelle | flake8 und coverage, siehe `docs/testing/02-testbericht.md` |
| NFR-06 Portabilität | ADR-01 | nur Standardbibliothek | Linux mit Python 3.11 bis 3.13, Konsole ohne Unicode in TC-67, siehe Testbericht |

## 3. Änderung und Evolution

| Änderung | Betroffene Artefakte | Nachweis |
|---|---|---|
| CR-01 Anzeigezeitraum | REQ-10, US-09, UC-04, Feinentwurf, `cli.py`, TC-53 bis TC-56, README | `docs/change-request.md`, Issue #17 |
| Fehler: Streak nach `check` fehlte | AK-03.1, `cli.py`, TC-33 | Issue #13, PR #14 |
| Gesamtprüfung: Absturz bei Konsolen ohne Unicode und weitere Randfälle | `cli.py`, `model.py`, `render.py`, `storage.py`, `service.py`, TC-57 bis TC-68 | Issue #25, `docs/testing/02-testbericht.md` |

## 4. Abdeckung

Alle Must- und Should-Anforderungen (REQ-01 bis REQ-08, REQ-10) haben mindestens einen Testfall. Die Zuordnung der Testfälle zu Dateien steht im Testplan (`docs/testing/01-testplan.md`).
