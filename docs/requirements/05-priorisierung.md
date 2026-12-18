# Priorisierung (MoSCoW) und Begründung

Kriterien: Nutzen für das Projektziel (Streaks abhaken und visualisieren), Risiko bei Weglassen, Aufwand.

| ID | Anforderung (kurz) | MoSCoW | Begründung (Rationale) |
|----|--------------------|--------|------------------------|
| REQ-01 | Gewohnheit anlegen | Must | Ohne Gewohnheiten gibt es nichts zu verfolgen. |
| REQ-02 | Gewohnheiten auflisten | Must | Basis, um Namen für die anderen Befehle zu kennen. |
| REQ-03 | Check-in erfassen | Must | Kernfunktion „abhaken“ aus der Themenstellung. |
| REQ-05 | Streak berechnen | Must | Kernfunktion „Serien“, zugleich die fachlich anspruchsvollste Logik. |
| REQ-06 | Streaks visualisieren | Must | Steht ausdrücklich in der Themenstellung. |
| REQ-08 | Lokal in JSON speichern | Must | Ohne Persistenz ist das Programm nicht nutzbar. |
| REQ-04 | Check-in zurücknehmen | Should | Korrigiert Tippfehler, das Produkt funktioniert aber auch ohne. |
| REQ-07 | Gewohnheit löschen | Should | Wichtig für Ordnung, kein Kernnutzen. Die JSON-Datei lässt sich notfalls von Hand ändern. |
| REQ-09 | Erfolgsquote 30 Tage | Could | Schön, aber geringer Zusatznutzen. Nur bei Zeit. |
| REQ-10 | Anzeigezeitraum einstellbar (CR-01) | Should | Kleiner Aufwand, nutzt die vorhandene Übersicht. Kernfunktion bleibt auch ohne sie nutzbar. |
| – | Erinnerungen/Benachrichtigungen | Won't | Braucht Hintergrunddienst, sprengt den Umfang. |
| – | Mehrbenutzer, Cloud-Sync | Won't | Widerspricht dem lokalen, einfachen Ansatz (NFR-03). |
| – | Grafische Oberfläche | Won't | Aufwand zu hoch, CLI genügt für die Lernziele. |

| NFR | MoSCoW | Begründung |
|-----|--------|------------|
| NFR-01 | Should | Bei dieser Datenmenge unkritisch, wird aber einmal gemessen. |
| NFR-02 | Must | Bedienung per CLI steht und fällt mit klaren Hilfen und Fehlermeldungen. |
| NFR-03 | Must | Kernversprechen der Vision: Daten bleiben lokal. |
| NFR-04 | Must | Datenverlust wäre für ein Tracking-Tool der schlimmste Fehler. |
| NFR-05 | Should | Sichert Qualität und Prüfbarkeit der Projektabgabe. |
| NFR-06 | Should | Erleichtert Test und Nutzung, ist aber kein Kernrisiko. |

## Rückverfolgung Anforderung → Use Case → User Story

| REQ | Use Case | User Story |
|-----|----------|------------|
| REQ-01 | UC-01 | US-01 |
| REQ-02 | UC-01 | US-02 |
| REQ-03 | UC-02 | US-03 |
| REQ-04 | UC-06 | US-04 |
| REQ-05 | UC-03 | US-05 |
| REQ-06 | UC-04 | US-06 |
| REQ-07 | UC-05 | US-07 |
| REQ-08 | UC-07 | US-08 |
| REQ-09 | – | – (Could, bleibt offen) |
| REQ-10 | UC-04 | US-09 |
