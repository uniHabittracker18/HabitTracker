# Funktionale Anforderungen

## 1. Begriffe

- **Gewohnheit:** Eine Tätigkeit, die täglich erledigt werden soll (eindeutiger Name).
- **Check-in:** Eintrag, dass eine Gewohnheit an einem bestimmten Kalendertag erledigt wurde. Pro Gewohnheit und Tag höchstens ein Check-in.
- **Streak (aktuelle Serie):** Anzahl direkt aufeinanderfolgender Kalendertage mit Check-in, endend heute. Ist heute noch nicht abgehakt, zählt die Serie bis gestern weiter (Gnadenfrist bis Tagesende). Fehlt auch gestern, ist die Streak 0.
- **Längste Streak:** Längste Serie aufeinanderfolgender Tage in der gesamten Historie.

## 2. Use-Case-Diagramm

```mermaid
flowchart LR
    N([Nutzer])
    D([Dateisystem])

    subgraph System[Habit-Tracker]
        UC01((UC-01\nGewohnheit anlegen))
        UC02((UC-02\nCheck-in erfassen))
        UC03((UC-03\nStreak anzeigen))
        UC04((UC-04\nÜbersicht visualisieren))
        UC05((UC-05\nGewohnheit löschen))
        UC06((UC-06\nCheck-in zurücknehmen))
        UC07((UC-07\nDaten laden/speichern))
    end

    N --- UC01
    N --- UC02
    N --- UC03
    N --- UC04
    N --- UC05
    N --- UC06
    UC07 --- D

    UC01 -. include .-> UC07
    UC02 -. include .-> UC07
    UC05 -. include .-> UC07
    UC06 -. include .-> UC07
    UC04 -. include .-> UC03
```

Lesehilfe: Durchgezogene Linie = Assoziation Akteur–Use Case. Gestrichelt = `include` (die Pfeilspitze zeigt auf den eingebundenen Use Case). UC-04 nutzt UC-03 (Streak-Berechnung), UC-01, 02, 05 und 06 nutzen UC-07 zum Speichern.

## 3. Use-Case-Templates

### UC-01 Gewohnheit anlegen

| Attribut | Wert |
|----------|------|
| ID / Name | UC-01 Gewohnheit anlegen |
| Priorität | Hoch |
| Akteure | Nutzer, Dateisystem |
| Beschreibung | Der Nutzer legt eine neue tägliche Gewohnheit an. |
| Trigger | Nutzer ruft `habit add "<Name>"` auf. |
| Vorbedingungen | Programm ist installiert. Die Datendatei existiert oder wird beim ersten Start angelegt. |
| Nachbedingungen | Die Gewohnheit ist gespeichert und erscheint in der Liste. |
| Ablauf | 1. Nutzer gibt den Namen ein. 2. System prüft, dass der Name nicht leer und noch nicht vergeben ist. 3. System legt die Gewohnheit mit Startdatum heute an. 4. System speichert (UC-07). 5. System bestätigt die Anlage. |
| Alternative Abläufe | 2a. Name leer: Fehlermeldung, nichts wird gespeichert. 2b. Name existiert schon (Groß-/Kleinschreibung egal): Fehlermeldung, nichts wird gespeichert. |
| Verknüpfte Anforderung | REQ-01, REQ-02 |

### UC-02 Check-in erfassen

| Attribut | Wert |
|----------|------|
| ID / Name | UC-02 Check-in erfassen |
| Priorität | Hoch |
| Akteure | Nutzer, Dateisystem |
| Beschreibung | Der Nutzer hakt eine Gewohnheit für einen Tag ab. |
| Trigger | Nutzer ruft `habit check "<Name>"` auf, optional mit `--date JJJJ-MM-TT`. |
| Vorbedingungen | Die Gewohnheit existiert. |
| Nachbedingungen | Für diesen Tag ist ein Check-in gespeichert. Die Streak ist neu berechnet. |
| Ablauf | 1. Nutzer nennt die Gewohnheit (Datum standardmäßig heute). 2. System prüft, dass die Gewohnheit existiert und das Datum gültig und nicht in der Zukunft liegt. 3. System prüft, dass für diesen Tag noch kein Check-in existiert. 4. System speichert den Check-in (UC-07). 5. System zeigt die aktuelle Streak an. |
| Alternative Abläufe | 2a. Gewohnheit unbekannt: Fehlermeldung. 2b. Datum ungültig oder in der Zukunft: Fehlermeldung. 3a. Check-in existiert bereits: Hinweis „bereits abgehakt“, keine Änderung. |
| Verknüpfte Anforderung | REQ-03, REQ-05 |

### UC-03 Streak anzeigen

| Attribut | Wert |
|----------|------|
| ID / Name | UC-03 Streak anzeigen |
| Priorität | Hoch |
| Akteure | Nutzer |
| Beschreibung | Der Nutzer sieht für eine Gewohnheit die aktuelle und die längste Streak. |
| Trigger | Nutzer ruft `habit streak "<Name>"` auf. |
| Vorbedingungen | Die Gewohnheit existiert. |
| Nachbedingungen | Keine Datenänderung. |
| Ablauf | 1. Nutzer nennt die Gewohnheit. 2. System lädt die Check-ins. 3. System berechnet aktuelle und längste Streak nach den Regeln aus Abschnitt 1. 4. System gibt beide Werte aus. |
| Alternative Abläufe | 1a. Gewohnheit unbekannt: Fehlermeldung. 2a. Keine Check-ins: beide Werte sind 0. |
| Verknüpfte Anforderung | REQ-05 |

### UC-04 Übersicht visualisieren

| Attribut | Wert |
|----------|------|
| ID / Name | UC-04 Übersicht visualisieren |
| Priorität | Hoch |
| Akteure | Nutzer |
| Beschreibung | Der Nutzer sieht alle Gewohnheiten mit Streak und einer Text-Grafik der letzten 14 Tage. |
| Trigger | Nutzer ruft `habit show` auf. |
| Vorbedingungen | Mindestens eine Gewohnheit existiert (sonst Hinweistext). |
| Nachbedingungen | Keine Datenänderung. |
| Ablauf | 1. System lädt alle Gewohnheiten. 2. System berechnet pro Gewohnheit die Streaks (UC-03). 3. System zeichnet pro Gewohnheit eine Zeile: `■` = erledigt, `·` = nicht erledigt, älteste Tage links, heute rechts. 4. System gibt die Zeilen mit aktueller und längster Streak aus. |
| Alternative Abläufe | 1a. Keine Gewohnheiten: Hinweis, wie man eine anlegt. 1a. Nutzer gibt `--days N` an (1 bis 90): Das System zeigt N statt 14 Tage (CR-01, REQ-10). |
| Verknüpfte Anforderung | REQ-06 |

### UC-05 Gewohnheit löschen

| Attribut | Wert |
|----------|------|
| ID / Name | UC-05 Gewohnheit löschen |
| Priorität | Mittel |
| Akteure | Nutzer, Dateisystem |
| Beschreibung | Der Nutzer entfernt eine Gewohnheit samt Historie. |
| Trigger | Nutzer ruft `habit delete "<Name>"` auf. |
| Vorbedingungen | Die Gewohnheit existiert. |
| Nachbedingungen | Gewohnheit und alle Check-ins sind gelöscht. |
| Ablauf | 1. Nutzer nennt die Gewohnheit. 2. System fragt zur Bestätigung (`j/n`). 3. Bei `j` löscht das System und speichert (UC-07). 4. System bestätigt. |
| Alternative Abläufe | 1a. Gewohnheit unbekannt: Fehlermeldung. 3a. Antwort `n`: Abbruch ohne Änderung. |
| Verknüpfte Anforderung | REQ-07 |

### UC-06 Check-in zurücknehmen

| Attribut | Wert |
|----------|------|
| ID / Name | UC-06 Check-in zurücknehmen |
| Priorität | Mittel |
| Akteure | Nutzer, Dateisystem |
| Beschreibung | Der Nutzer macht einen versehentlichen Check-in rückgängig. |
| Trigger | Nutzer ruft `habit uncheck "<Name>"` auf, optional mit `--date`. |
| Vorbedingungen | Die Gewohnheit existiert. |
| Nachbedingungen | Der Check-in dieses Tages ist entfernt. |
| Ablauf | 1. Nutzer nennt Gewohnheit (Datum standardmäßig heute). 2. System prüft, dass ein Check-in existiert. 3. System entfernt ihn und speichert (UC-07). 4. System zeigt die neue Streak an. |
| Alternative Abläufe | 2a. Kein Check-in an diesem Tag: Hinweis, keine Änderung. |
| Verknüpfte Anforderung | REQ-04 |

### UC-07 Daten laden/speichern

| Attribut | Wert |
|----------|------|
| ID / Name | UC-07 Daten laden/speichern |
| Priorität | Hoch |
| Akteure | Dateisystem |
| Beschreibung | Interner Use Case. Liest und schreibt `habits.json`, wird von den anderen Use Cases eingebunden. |
| Trigger | Wird von UC-01 bis UC-06 aufgerufen. |
| Vorbedingungen | Schreib- und Leserechte im Datenordner. |
| Nachbedingungen | Der Datenstand ist dauerhaft gespeichert. |
| Ablauf | 1. System liest die Datei (existiert sie nicht, startet es mit leerem Bestand). 2. Nach einer Änderung schreibt das System in eine temporäre Datei und ersetzt dann die Datendatei. |
| Alternative Abläufe | 1a. Datei beschädigt: Fehlermeldung, die Datei wird nicht überschrieben. |
| Verknüpfte Anforderung | REQ-08, NFR-04 |

## 4. Anforderungsliste (detailliert)

| ID | Anforderung |
|----|-------------|
| REQ-01 | Das System muss eine neue Gewohnheit mit eindeutigem, nicht leerem Namen anlegen können. |
| REQ-02 | Das System muss alle Gewohnheiten auflisten können. |
| REQ-03 | Das System muss einen Check-in für eine Gewohnheit an einem Tag (heute oder ein vergangenes Datum) erfassen können, höchstens einen pro Gewohnheit und Tag. |
| REQ-04 | Das System sollte einen erfassten Check-in zurücknehmen können. |
| REQ-05 | Das System muss die aktuelle und die längste Streak je Gewohnheit nach den Regeln aus Abschnitt 1 berechnen. |
| REQ-06 | Das System muss die Streaks in einer Text-Übersicht (letzte 14 Tage) visualisieren. |
| REQ-07 | Das System sollte eine Gewohnheit samt Historie nach Bestätigung löschen können. |
| REQ-08 | Das System muss alle Daten dauerhaft in einer lokalen JSON-Datei speichern. |
| REQ-09 | Das System könnte die Erfolgsquote der letzten 30 Tage je Gewohnheit anzeigen. |
| REQ-10 | Das System sollte in `habit show` die Anzahl der angezeigten Tage einstellbar machen (1 bis 90, Standard 14). Hinzugekommen durch CR-01. |

## 5. User Stories mit Akzeptanzkriterien

Format: Als *Rolle* möchte ich *Funktion*, um *Nutzen*. Akzeptanzkriterien als Gegeben/Wenn/Dann mit konkreten Werten, aus denen später die Akzeptanztests entstehen.

**US-01 (REQ-01, UC-01)**
Als Nutzer möchte ich eine Gewohnheit anlegen, um sie täglich verfolgen zu können.
- AK-01.1: Gegeben keine Gewohnheit „Lesen“, wenn `habit add "Lesen"`, dann erscheint „Lesen“ in `habit list`.
- AK-01.2: Gegeben „Lesen“ existiert, wenn `habit add "lesen"`, dann Fehlermeldung „existiert bereits“ und kein zweiter Eintrag.
- AK-01.3: Wenn `habit add ""`, dann Fehlermeldung und kein Eintrag.

**US-02 (REQ-02)**
Als Nutzer möchte ich alle meine Gewohnheiten sehen, um zu wissen, was ich verfolge.
- AK-02.1: Gegeben „Lesen“ und „Sport“, wenn `habit list`, dann erscheinen beide Namen.
- AK-02.2: Gegeben keine Gewohnheiten, wenn `habit list`, dann Hinweistext statt leerer Ausgabe.

**US-03 (REQ-03, UC-02)**
Als Nutzer möchte ich eine Gewohnheit für heute abhaken, um meinen Fortschritt festzuhalten.
- AK-03.1: Gegeben „Lesen“ ohne Check-in heute, wenn `habit check "Lesen"`, dann ist heute abgehakt und die Streak wird ausgegeben.
- AK-03.2: Gegeben „Lesen“ ist heute schon abgehakt, wenn erneut `habit check "Lesen"`, dann Hinweis „bereits abgehakt“ und kein zweiter Eintrag.
- AK-03.3: Wenn `habit check "Lesen" --date <morgen>`, dann Fehlermeldung (Zukunft).
- AK-03.4: Wenn `habit check "Unbekannt"`, dann Fehlermeldung „nicht gefunden“.
- AK-03.5: Wenn `habit check "Lesen" --date 2026-13-45`, dann Fehlermeldung (ungültiges Datum).

**US-04 (REQ-04, UC-06)**
Als Nutzer möchte ich einen Check-in zurücknehmen, um einen Irrtum zu korrigieren.
- AK-04.1: Gegeben „Lesen“ ist heute abgehakt, wenn `habit uncheck "Lesen"`, dann ist der Eintrag weg und die Streak sinkt entsprechend.
- AK-04.2: Gegeben kein Check-in heute, wenn `habit uncheck "Lesen"`, dann Hinweis, keine Änderung.

**US-05 (REQ-05, UC-03)**
Als Nutzer möchte ich meine aktuelle und längste Streak sehen, um motiviert dranzubleiben.
- AK-05.1: Gegeben Check-ins an heute, gestern und vorgestern, wenn `habit streak "Lesen"`, dann aktuelle Streak 3.
- AK-05.2: Gegeben Check-ins gestern und vorgestern, heute noch nicht, dann aktuelle Streak 2 (Gnadenfrist).
- AK-05.3: Gegeben letzter Check-in vor drei Tagen, dann aktuelle Streak 0.
- AK-05.4: Gegeben Serien von 5 Tagen (alt) und 2 Tagen (aktuell), dann längste Streak 5.
- AK-05.5: Gegeben keine Check-ins, dann beide Werte 0.

**US-06 (REQ-06, UC-04)**
Als Nutzer möchte ich meine Serien als Grafik sehen, um Muster auf einen Blick zu erkennen.
- AK-06.1: Gegeben „Lesen“ mit Check-ins an den letzten 3 Tagen, wenn `habit show`, dann zeigt die Zeile 14 Zeichen, davon die letzten drei `■`, der Rest `·`, plus Zahlen für aktuelle und längste Streak.
- AK-06.2: Gegeben keine Gewohnheiten, wenn `habit show`, dann Hinweistext.

**US-07 (REQ-07, UC-05)**
Als Nutzer möchte ich eine Gewohnheit löschen, um die Liste aufgeräumt zu halten.
- AK-07.1: Gegeben „Sport“ existiert, wenn `habit delete "Sport"` und Bestätigung `j`, dann ist „Sport“ samt Check-ins weg.
- AK-07.2: Bei Antwort `n` bleibt alles unverändert.

**US-08 (REQ-08, UC-07)**
Als Nutzer möchte ich, dass meine Daten nach dem Beenden erhalten bleiben, um nicht jedes Mal neu anzufangen.
- AK-08.1: Gegeben „Lesen“ wurde angelegt und abgehakt, wenn das Programm neu gestartet wird, dann sind Gewohnheit und Check-in noch vorhanden.
- AK-08.2: Gegeben die Datendatei ist kein gültiges JSON, wenn ein Befehl läuft, dann Fehlermeldung und die Datei bleibt unverändert.

**US-09 (REQ-10, UC-04, CR-01)**
Als Nutzer möchte ich in der Übersicht mehr oder weniger als 14 Tage sehen, um kurze und lange Zeiträume vergleichen zu können.
- AK-09.1: Gegeben „Lesen“ mit Check-in heute, wenn `habit show --days 7`, dann zeigt die Zeile 7 Zeichen, das letzte ist `■`, und die Kopfzeile nennt 7 Tage.
- AK-09.2: Wenn `habit show` ohne Option, dann bleibt es bei 14 Tagen.
- AK-09.3: Wenn `habit show --days 0`, `--days 91` oder `--days abc`, dann Fehlermeldung mit dem erlaubten Bereich und keine Ausgabe der Übersicht.
