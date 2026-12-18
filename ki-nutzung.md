# Nutzung von KI

## 1. Eingesetztes Werkzeug

Claude (Anthropic) in der Claude-App mit Zugriff auf das GitHub-Repository. Die Commits tragen den Zusatz `Co-Authored-By: Claude`. Die Pull Requests, die Claude angelegt hat, nennen die KI in der Beschreibung.

### Weitere Werkzeuge

Außer Claude habe ich ChatGPT und ChatGPT Codex benutzt, und zwar zur Ideenfindung und für ein Code-Grundgerüst. Der Quelltext in diesem Repository (`src/`, `tests/`) stammt aus der Arbeit mit Claude.

## 2. Zweck

Ich habe die KI für das ganze Projekt als Assistent eingesetzt und nicht nur für einzelne Teile: Entwürfe der Dokumente, Quelltext, Tests, Arbeit mit Branches, Issues und Pull Requests sowie den Changelog. Außerdem hat sie mir erklärt, wie GitHub bedient wird.

## 3. Eingaben (Prompts, sinngemäß)

1. Ein Arbeitsauftrag mit dem Thema (Habit-Tracker), den sieben Artefakten der Aufgabe und der Vorgabe, Schritt für Schritt vorzugehen und einheitliche IDs zu verwenden.
2. Festlegung von Python, Kommandozeile und JSON-Datei.
3. Ich habe darum gebeten, die Texte einfach und konkret zu schreiben. Ich habe außerdem gefragt, ob sie so geschrieben werden können, dass KI-Prüfprogramme sie nicht erkennen. Die KI hat das abgelehnt, weil die Aufgabe die offene Angabe der KI-Nutzung verlangt.
4. Mehrere Fragen zur Bedienung von GitHub (Issue, Pull Request, Tag). Bei Problemen mit der Bedienung, zum Beispiel beim Ziel eines Tags, habe ich nachgefragt, und die Anleitung wurde angepasst.
5. Die Bitte, mich als Assistenz zu begleiten und ab einem gewissen Punkt nachdem ich es verstanden hab die einfachen Sachen durchzuführen die die KI selbst erledigen kann.
6. Für diese beiden Dateien habe ich Fragen zu meiner eigenen Prüfung und meinen Erfahrungen beantwortet. Claude hat daraus eine Textvorlage formuliert, ich habe ihn gelesen verbessert und übernommen.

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

Die Anforderungen sowie die Test- und Änderungsdokumente haben wir zusammen erarbeitet. Ich habe Texte umformuliert und den Umfang angepasst.

## 5. Entscheidungen, die ich selbst getroffen habe

- Python, Kommandozeile und eine JSON-Datei als Technik.
- Umfang und Priorität: Was gebaut wird und was nicht (zum Beispiel keine Erinnerungen und keine grafische Oberfläche).
- Die Ansicht von `habit show` über 14 Tage.
- Dass die Änderungsanforderung vom 13.11. durch eine selbst gewählte ersetzt wird, weil mir keine vorlag.

Die Streak-Regel (Gnadenfrist für heute) wurde von der KI vorgeschlagen. Sie wurde mir erklärt und ich habe sie übernommen.

## 6. Kontrolle der Ergebnisse

Ich habe die Dokumente gelesen und den Code angesehen. Ich habe das Programm selbst gestartet und die Befehle ausprobiert. Die Tests, den Linter (flake8) und die Coverage habe ich selbst ausgeführt. Außerdem hat die KI Tests, Coverage und flake8 laufen lassen. Dabei fiel beim Abgleich mit den Akzeptanzkriterien ein Fehler auf (Issue #13), der behoben wurde.

Eigene Änderungen am Quelltext sind im Repository nicht enthalten. Die beiden Dateien `reflexion.md` und `ki-nutzung.md` habe ich auf GitHub selbst bearbeitet. Issues, Merges und Tags habe ich zum Teil selbst auf GitHub gemacht.

Nicht geprüft wurden Windows, macOS, Python 3.10 und die Bedienung durch eine fremde Person.

## 7. Grenzen und Risiken

- Die KI kann Fehler machen. Fehler in den Dokumenten oder im Code können unbemerkt bleiben, wenn man sie nicht selbst prüft.
- Die Änderungsanforderung CR-01 ist von der KI vorgeschlagen und nicht von der Lehrveranstaltung vorgegeben.
- Ich kann die meisten Artefakte erklären. Bei einigen Teilen, zum Beispiel der Streak-Regel, muss ich noch nacharbeiten.
