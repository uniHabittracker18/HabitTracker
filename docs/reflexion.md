# Reflexion

> **Vorlage, die du selbst ausfüllst.** Die Abschnitte mit „➜“ sind Fragen an dich. Beantworte sie mit eigenen Worten und lösche die Fragen und diesen Hinweis danach. Die Reflexion bewertet deine Erfahrung. Schreib nur auf, was du so erlebt hast. Die Tatsachen unter „Verlauf“ stimmen mit dem Repository überein.

## 1. Verlauf des Projekts

- Die Aufgabe wurde am 17.12.2026 begonnen, die Abgabe ist am 18.12.2026 um 23:59.
- Das gesamte Repository ist an einem Tag entstanden (alle Commits tragen das Datum 18.12.2026). Die Tags `v0.1` bis `v0.9` wurden deshalb nachträglich an den Stand des jeweiligen Meilensteins gesetzt und nicht über Wochen verteilt.
- Die Reihenfolge war: Anforderungen, Architektur, Feinentwurf, Implementierung mit Tests, Änderungsanforderung CR-01, Traceability.
- Ein Fehler wurde beim Abgleich von Tests und Akzeptanzkriterien gefunden (Issue #13): `habit check` gab die Streak nicht aus.

➜ Ergänze, wie du den Tag tatsächlich erlebt hast: Wie lief die Arbeit, was hast du in welcher Reihenfolge getan?

## 2. Was gut funktioniert hat

➜ Nenne zwei oder drei Punkte, zum Beispiel: Die durchgehende Nummerierung (REQ, UC, ADR, TC) machte die Rückverfolgung einfach. Die Trennung von Fachlogik und Ein-/Ausgabe machte die Streak-Regeln leicht testbar. Belege jeden Punkt mit einem konkreten Beispiel aus dem Projekt.

## 3. Was schwierig war oder schiefging

➜ Nenne ehrlich, was nicht gut lief. Mögliche Anhaltspunkte, falls sie auf dich zutreffen:
- Die gesamte Arbeit an einem Tag statt über das Semester, und was das für die Git-Historie und die Meilenstein-Tags bedeutet.
- Die Änderungsanforderung vom 13.11. lag dir nicht vor, CR-01 ist selbst gewählt (siehe `docs/change-request.md`).
- Was du anfangs falsch eingeschätzt hast, zum Beispiel Umfang, Streak-Regel oder Werkzeuge.

## 3a. Welche Artefakte haben mir am meisten geholfen

➜ Nenne die Artefakte, die dir am meisten geholfen haben, und begründe es (zum Beispiel Akzeptanzkriterien als Vorlage für Tests, ADR als Begründung bei Rückfragen, Traceability bei der Änderung CR-01).

## 4. Was ich über Software Engineering gelernt habe

➜ Beantworte mit eigenen Worten:
1. Warum ist die Streak-Regel „Gnadenfrist für heute“ eine Anforderung und keine Implementierungsdetail? Was wäre ohne sie passiert?
2. Was hat die Auswirkungsanalyse bei CR-01 gezeigt? Warum blieb die Architektur unverändert?
3. Was hat dir die Rückverfolgbarkeit konkret gebracht (etwa beim Fehler aus Issue #13)?

## 5. Grenzen der Arbeit

Bekannte offene Punkte (aus dem Testbericht):
- Der Test der Bedienbarkeit mit einer fremden Person (NFR-02) wurde nicht durchgeführt.
- Das Programm wurde nur unter Linux mit Python 3.13 getestet, nicht unter Windows, macOS oder Python 3.10 (NFR-06).
- REQ-09 (Erfolgsquote 30 Tage) ist nicht umgesetzt. Das war eingeplant (Could).
- Zwei Programme, die gleichzeitig dieselbe Datei beschreiben, sind nicht abgesichert (ADR-02).

➜ Ergänze, was du bei einem zweiten Anlauf anders machen würdest.

## 6. Umgang mit KI

Siehe `ki-nutzung.md`.

➜ Ergänze zwei oder drei Sätze: Wo hat dir die KI geholfen, wo musstest du sie korrigieren oder ihr nicht folgen, und wie sicher bist du, die Artefakte selbst erklären zu können?
