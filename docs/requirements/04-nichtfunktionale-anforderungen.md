# Nichtfunktionale Anforderungen

Alle Anforderungen sind so formuliert, dass sie sich prüfen lassen.

| ID | Qualitätsmerkmal (ISO/IEC 25010) | Anforderung (messbar) | Prüfung |
|----|----------------------------------|-----------------------|---------|
| NFR-01 | Effizienz (Zeitverhalten) | Jeder Befehl antwortet in weniger als 0,5 Sekunden, bei bis zu 50 Gewohnheiten mit je 1.100 Check-ins (ca. 3 Jahre). | Messung im Test mit erzeugten Testdaten |
| NFR-02 | Benutzbarkeit | Jeder Befehl hat eine `--help`-Ausgabe. Fehlermeldungen nennen Ursache und mögliche Korrektur. Eine Person, die das Programm nicht kennt, legt allein mit `--help` in unter 2 Minuten eine Gewohnheit an und hakt sie ab. | Manueller Test, Prüfung der Fehlertexte |
| NFR-03 | Sicherheit (Vertraulichkeit/Datenschutz) | Alle Daten liegen ausschließlich lokal. Das Programm führt keine Netzwerkzugriffe aus (0 Netzwerk-Importe im Code). | Code-Durchsicht, Suche nach Netzwerkmodulen |
| NFR-04 | Zuverlässigkeit (Datenintegrität) | Beim Speichern geht nie ein bestehender Datenstand verloren: Schreiben über temporäre Datei und Ersetzen. Eine beschädigte Datei wird nie überschrieben. | Integrationstest mit beschädigter Datei |
| NFR-05 | Wartbarkeit | Der Code besteht den Linter (PEP 8) ohne Fehler. Die Anweisungsabdeckung der Kernlogik (Streak-Berechnung, Check-ins) beträgt mindestens 80 %. | Linter-Lauf und Coverage-Bericht |
| NFR-06 | Portabilität | Läuft mit Python 3.10 oder neuer unter Windows, macOS und Linux und braucht nur die Standardbibliothek. | Prüfung der Importe, Start auf zwei Systemen |
