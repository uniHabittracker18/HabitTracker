# Nutzung von KI

## 1. Eingesetztes Werkzeug

Claude (Anthropic) in der Claude-App mit Zugriff auf das GitHub-Repository. Die Commits tragen den Zusatz `Co-Authored-By: Claude`. Die Pull Requests, die Claude angelegt hat, nennen die KI in der Beschreibung.

## 2. Zweck

Ich habe die KI für das ganze Projekt als Assistent eingesetzt und nicht nur für einzelne Teile: Entwürfe der Dokumente, Quelltext, Tests, Arbeit mit Branches, Issues und Pull Requests sowie den Changelog. Außerdem hat sie mir erklärt, wie GitHub bedient wird.

## 3. Eingaben (Prompts, sinngemäß)

1. Ein Arbeitsauftrag mit dem Thema (Habit-Tracker), den sieben Artefakten der Aufgabe und der Vorgabe, Schritt für Schritt vorzugehen und einheitliche IDs zu verwenden.
2. Festlegung von Python, Kommandozeile und JSON-Datei.
3. Ich habe darum gebeten, die Texte so zu schreiben, dass sie von KI-Prüfprogrammen nicht erkannt werden. Die KI hat das abgelehnt, weil die Aufgabe die offene Angabe der KI-Nutzung verlangt. Stattdessen sind die Texte einfach und konkret geschrieben.
4. Mehrere Fragen zur Bedienung von GitHub (Issue, Pull Request, Tag).
5. Die Bitte, alles zu erledigen, was die KI selbst erledigen kann.
6. Für diese beiden Dateien habe ich vier Fragen zu meiner eigenen Prüfung und meinen Erfahrungen beantwortet. Claude hat daraus den Text formuliert, ich habe ihn gelesen.

## 4. Was die KI erzeugt hat

| Artefakt | Von der KI erzeugt |
|---|---|
| Anforderungen (`docs/requirements/`) | Entwurf aller fünf Dateien |
| Architektur (`docs/architecture/`) | Stil, Diagramm, ADR-01 bis ADR-05 |
| Feinentwurf (`docs/design/`) | Klassen, Abläufe, Algorithmus, Datenmodell, Prinzipien |
| Quelltext (`src/`) | alle Module |
| Tests (`tests/`, `docs/testing/`) | alle Testfälle, Testplan, Testbericht, Akzeptanztests |
| Änderungsanforderung, Changelog, Traceability, README | alle Texte |
| `reflexion.md`, `ki-nutzung.md` | Formulierung auf Basis meiner Antworten |

## 5. Entscheidungen, die ich selbst getroffen habe

- Python, Kommandozeile und eine JSON-Datei als Technik.
- Die Ansicht von `habit show` über 14 Tage.
- Dass die Änderungsanforderung vom 13.11. durch eine selbst gewählte ersetzt wird, weil mir keine vorlag.

Die Streak-Regel (Gnadenfrist für heute) wurde von der KI vorgeschlagen. Sie wurde mir erklärt und ich habe sie übernommen.

## 6. Kontrolle der Ergebnisse

Ich habe die Dokumente gelesen und den Code angesehen. Ich habe das Programm selbst gestartet und die Befehle ausprobiert. Die Tests habe ich selbst ausgeführt. Außerdem hat die KI Tests, Coverage und flake8 laufen lassen. Dabei fiel beim Abgleich mit den Akzeptanzkriterien ein Fehler auf (Issue #13), der behoben wurde.

Am Quelltext und an den Dokumenten habe ich selbst nichts verändert, außer an diesen beiden Dateien. Die Tags habe ich selbst gesetzt.

Nicht geprüft wurden Windows, macOS, Python 3.10 und die Bedienung durch eine fremde Person.

## 7. Grenzen und Risiken

- Die KI kann Fehler machen. Fehler in den Dokumenten oder im Code können unbemerkt bleiben, wenn man sie nicht selbst prüft.
- Die Änderungsanforderung CR-01 ist von der KI vorgeschlagen und nicht von der Lehrveranstaltung vorgegeben.
- Ich kann die meisten Artefakte erklären. Bei einigen Teilen, zum Beispiel der Streak-Regel, muss ich noch nacharbeiten.
