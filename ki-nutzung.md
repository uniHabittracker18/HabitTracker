# Nutzung von KI

> **Vorlage mit Tatsachen, die du prüfst und ergänzt.** Die Angaben zur KI stimmen mit dem Ablauf überein. Die Spalten „Von mir geprüft / geändert“ kannst nur du ausfüllen. Trag dort ein, was du wirklich getan hast. Lösche diesen Hinweis danach.

## 1. Eingesetztes Werkzeug

Claude (Anthropic) in der Claude-App mit Zugriff auf das GitHub-Repository. Die Commits tragen den Zusatz `Co-Authored-By: Claude`. Alle Pull Requests nennen die KI in der Beschreibung.

## 2. Zweck

Die KI wurde für das ganze Projekt als Assistent eingesetzt, nicht nur für einzelne Teile: Entwürfe der Dokumente, Quelltext, Tests, Git-Arbeitsablauf (Branches, Issues, Pull Requests, Changelog).

## 3. Eingaben (Prompts)

Die wichtigsten Eingaben im Verlauf:

1. Ein Arbeitsauftrag mit dem Thema (Habit-Tracker), den sieben Artefakten der Aufgabe und der Vorgabe, Schritt für Schritt vorzugehen und einheitliche IDs zu verwenden.
2. Festlegung von Python, Kommandozeile und JSON-Datei.
3. Bitte, Texte so zu schreiben, dass sie KI-Prüfprogramme bestehen. Die KI hat das abgelehnt, weil die Aufgabe die offene Angabe der KI-Nutzung verlangt, und stattdessen einfache, konkrete Texte geschrieben.
4. Mehrere Rückfragen zur Bedienung von GitHub (Issue, Pull Request, Tag).
5. Die Bitte, alles zu erledigen, was die KI selbst erledigen kann.

➜ Prüfe, ob diese Liste vollständig ist, und ergänze Eingaben, die fehlen.

## 4. Was die KI erzeugt hat

| Artefakt | Erzeugt von der KI | Von mir geprüft / geändert |
|---|---|---|
| Anforderungen (`docs/requirements/`) | Entwurf aller fünf Dateien | ➜ ausfüllen |
| Architektur (`docs/architecture/`) | Stil, Diagramm, ADR-01 bis ADR-05 | ➜ ausfüllen |
| Feinentwurf (`docs/design/`) | Klassen, Abläufe, Algorithmus | ➜ ausfüllen |
| Quelltext (`src/`) | alle Module | ➜ ausfüllen |
| Tests (`tests/`, `docs/testing/`) | alle Testfälle, Testplan, Testbericht | ➜ ausfüllen |
| Änderungsanforderung, Changelog, Traceability | alle Texte | ➜ ausfüllen |
| README | Text | ➜ ausfüllen |
| `reflexion.md`, `ki-nutzung.md` | nur Gliederung und Tatsachen, Inhalt von mir | ➜ ausfüllen |

## 5. Entscheidungen, die ich selbst getroffen habe

- Python, Kommandozeile und JSON-Datei als Technik.
- Die 14-Tage-Ansicht von `habit show`.
- Die Streak-Regel (Gnadenfrist bis gestern).

➜ Ergänze weitere eigene Entscheidungen.

## 6. Kontrolle der Ergebnisse

Die KI hat Tests, Coverage und flake8 ausgeführt. Der Abgleich der Tests mit den Akzeptanzkriterien deckte einen Fehler auf (Issue #13), der behoben wurde. Nicht geprüft wurden Windows, macOS, Python 3.10 und die Bedienung durch eine fremde Person.

➜ Beschreibe, was du selbst kontrolliert hast: Hast du den Code gelesen, die Tests ausgeführt, die Dokumente gegen die Aufgabe geprüft? Was hast du geändert oder abgelehnt?

## 7. Grenzen und Risiken

- Die KI kann Fehler machen. Fehler in den Dokumenten oder im Code können unbemerkt bleiben, wenn sie nicht geprüft werden.
- Die Änderungsanforderung CR-01 ist von der KI vorgeschlagen und nicht von der Lehrveranstaltung vorgegeben.
- Ich kann alle Artefakte erklären: ➜ bestätige das nur, wenn es stimmt, und nenne Teile, die du noch nacharbeitest.
