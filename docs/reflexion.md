# Reflexion

## 1. Verlauf des Projekts

Ich habe die Aufgabe am 17.12.2026 begonnen. Abgabe ist am 18.12.2026 um 23:59. Das ganze Projekt ist also an zwei Tagen entstanden und nicht über das Semester verteilt. Alle Commits im Repository tragen das Datum 18.12.2026. Die Tags `v0.1` bis `v0.9` habe ich deshalb nachträglich an den Stand des jeweiligen Meilensteins gesetzt.

Ich bin in dieser Reihenfolge vorgegangen: Anforderungen, Architektur, Feinentwurf, Implementierung mit Tests, Änderungsanforderung, Traceability. Jeden Schritt habe ich zusammen mit Claude erarbeitet und erst danach den nächsten begonnen um möglichst fehlerfrei und geschmeidig ans Ziel zu kommen. Die ersten Issues und Pull Requests habe ich selbst auf GitHub angelegt und gemergt. Spätere hat Claude für mich angelegt, weil es Zugriff auf das Repository hatte. Die Tags habe ich selbst gesetzt.

Beim Abgleich der Tests mit den Akzeptanzkriterien fiel ein Fehler auf: `habit check` gab die Streak nicht aus (Issue #13). Er ist behoben.

## 2. Was gut funktioniert hat

- **Durchgehende Nummern.** REQ, UC, US, ADR und TC haben immer dieselbe Nummer. Dadurch konnte ich bei einem Test nachsehen, zu welcher Anforderung er gehört. Das hat bei der Traceability-Tabelle viel Arbeit gespart.
- **Kleiner Umfang.** Ich habe nur ein Kommandozeilenprogramm mit einer JSON-Datei gebaut. Dadurch konnte ich den ganzen Code überblicken und alle Teile durchsehen.
- **Aufteilung in Module.** Die Streak-Berechnung steht in einer eigenen Datei ohne Ein- und Ausgabe. Deshalb ließ sie sich leicht testen.

## 3. Was schwierig war

- **GitHub.** Issues, Pull Requests, Merge und Tags habe ich in diesem Projekt zum ersten Mal benutzt. Am Anfang wusste ich nicht, wo die Beschreibung eines Pull Requests steht und dass `Closes #1` das Issue schließt. Ich musste auch erst herausfinden, dass man als Ziel eines Tags einen Branch auswählt und keine Commit-ID eintippt.
- **Die Streak-Regel.** Ich habe eine Weile gebraucht zu verstehen, warum die Serie weiterläuft, wenn heute noch nicht abgehakt ist, und wann sie auf 0 fällt.
- **Die Änderungsanforderung vom 13.11. lag mir nicht vor.** Deshalb ist CR-01 (`habit show --days N`) eine selbst gewählte Änderung. Das steht auch in `docs/change-request.md`.

## 3a. Welche Artefakte mir am meisten geholfen haben

Am meisten geholfen haben mir die Architekturentscheidungen (ADR). Dort steht zu jeder Entscheidung, warum sie getroffen wurde und welche Alternative es gab, zum Beispiel warum die Daten in einer JSON-Datei liegen und die Streak nicht gespeichert, sondern berechnet wird. Mit dieser Begründung kann ich Fragen zum Entwurf beantworten, ohne den Code auswendig zu kennen.

## 4. Was ich über Software Engineering gelernt habe

1. **Streak-Regel als Anforderung.** Ohne die Gnadenfrist für heute würde die Serie jeden Morgen auf 0 fallen, bevor man abgehakt hat. Das ist eine Entscheidung darüber, was das Programm tun soll. Sie gehört deshalb in die Anforderungen und nicht nur in den Code.
2. **Auswirkungsanalyse bei CR-01.** Sie hat gezeigt, dass nur `cli.py` geändert werden musste, weil der Service den Parameter für die Anzahl der Tage schon hatte. Die Architektur blieb unverändert. Dazu kamen neue Tests und Anpassungen in der Dokumentation.
3. **Rückverfolgbarkeit.** Durch die Nummern konnte der Fehler aus Issue #13 an einem Akzeptanzkriterium (AK-03.1) festgemacht werden. Aus der Tabelle sieht man auch, welche Tests betroffen sind, wenn sich eine Anforderung ändert.

## 5. Grenzen der Arbeit

- Der Test der Bedienbarkeit mit einer fremden Person (NFR-02) wurde nicht durchgeführt.
- Das Programm wurde nur unter Linux mit Python 3.13 getestet, nicht unter Windows, macOS oder Python 3.10 (NFR-06).
- REQ-09 (Erfolgsquote der letzten 30 Tage) ist nicht umgesetzt. Sie war als „Could“ eingeplant.
- Zwei Programme, die gleichzeitig dieselbe Datei beschreiben, sind nicht abgesichert (ADR-02).

Bei einem zweiten Anlauf würde ich früher anfangen und den Stoff über das Semester verteilen. Dann hätte ich die Meilensteine zu den Terminen setzen und die Bedienbarkeit mit einer fremden Person testen können.

## 6. Umgang mit KI

Siehe `ki-nutzung.md`. Claude hat mir bei den meisten Artefakten geholfen. Ich habe die Ergebnisse gelesen, das Programm gestartet und die Tests ausgeführt. Die meisten Teile kann ich erklären. Bei einigen, zum Beispiel der Streak-Regel, muss ich noch nacharbeiten.
