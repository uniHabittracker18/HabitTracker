"""Speicherung der Gewohnheiten in einer lokalen JSON-Datei."""

import json
import os
from datetime import date
from pathlib import Path

from .model import Habit

FORMAT_VERSION = 1


class StorageError(Exception):
    """Datei kann nicht gelesen oder geschrieben werden oder ist kaputt."""


def default_path():
    """Pfad der Datendatei: Umgebungsvariable HABIT_FILE, sonst ~/habits.json."""
    gesetzt = os.environ.get("HABIT_FILE")
    if gesetzt:
        return Path(gesetzt).expanduser()
    return Path.home() / "habits.json"


def _habit_aus_eintrag(eintrag):
    """Baut ein Habit aus einem JSON-Eintrag und prüft die Typen."""
    name = eintrag["name"]
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Name fehlt oder ist kein Text")
    tage = eintrag["checkins"]
    if not isinstance(tage, list):
        raise ValueError("checkins ist keine Liste")
    return Habit(
        name=name,
        created=date.fromisoformat(eintrag["created"]),
        checkins={date.fromisoformat(tag) for tag in tage},
    )


class JsonStorage:
    """Lädt und speichert die Gewohnheiten. Schreiben ist atomar."""

    def __init__(self, path):
        self.path = Path(path)

    def load(self):
        """Liest die Datei. Fehlt sie, ist die Liste leer."""
        if not self.path.exists():
            return []
        try:
            daten = json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as fehler:
            raise StorageError(
                f"Datei {self.path} ist nicht lesbar: {fehler}"
            ) from fehler
        try:
            if daten["version"] != FORMAT_VERSION:
                raise ValueError(f"unbekannte Version {daten['version']}")
            return [_habit_aus_eintrag(e) for e in daten["habits"]]
        except (KeyError, TypeError, ValueError) as fehler:
            raise StorageError(
                f"Datei {self.path} hat ein ungültiges Format: {fehler}"
            ) from fehler

    def save(self, habits):
        """Schreibt in eine temporäre Datei und ersetzt dann das Original."""
        daten = {
            "version": FORMAT_VERSION,
            "habits": [
                {
                    "name": h.name,
                    "created": h.created.isoformat(),
                    "checkins": sorted(t.isoformat() for t in h.checkins),
                }
                for h in habits
            ],
        }
        temp = self.path.with_name(f".{self.path.name}.tmp")
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            with open(temp, "w", encoding="utf-8") as datei:
                json.dump(daten, datei, ensure_ascii=False, indent=2)
                datei.flush()
                os.fsync(datei.fileno())
            os.replace(temp, self.path)
        except OSError as fehler:
            temp.unlink(missing_ok=True)
            raise StorageError(
                f"Datei {self.path} kann nicht geschrieben werden: {fehler}"
            ) from fehler
