"""Fachlogik: Gewohnheiten verwalten, abhaken und Serien berechnen."""

from datetime import timedelta

from .model import (Habit, OverviewRow, StreakInfo, current_streak,
                    longest_streak)

MAX_NAME_LAENGE = 50


class HabitError(Exception):
    """Fachlicher Fehler, z. B. unbekannter Name oder ungültiges Datum."""


class HabitService:
    """Arbeitet auf einer Speicher-Schnittstelle mit load() und save()."""

    def __init__(self, storage):
        self.storage = storage

    @staticmethod
    def _suchen(habits, name):
        gesucht = name.strip().casefold()
        for habit in habits:
            if habit.name.casefold() == gesucht:
                return habit
        raise HabitError(
            f'Gewohnheit "{name.strip()}" nicht gefunden. '
            "Vorhandene anzeigen mit: habit list"
        )

    def add(self, name, heute):
        """Legt eine Gewohnheit an. Name 1 bis 50 Zeichen, nicht doppelt."""
        name = name.strip()
        if not name:
            raise HabitError("Der Name darf nicht leer sein.")
        if len(name) > MAX_NAME_LAENGE:
            raise HabitError(
                f"Der Name darf höchstens {MAX_NAME_LAENGE} Zeichen haben."
            )
        habits = self.storage.load()
        if any(h.name.casefold() == name.casefold() for h in habits):
            raise HabitError(f'Die Gewohnheit "{name}" existiert bereits.')
        habit = Habit(name=name, created=heute)
        habits.append(habit)
        self.storage.save(habits)
        return habit

    def list(self):
        """Alle Gewohnheiten in der Reihenfolge des Anlegens."""
        return self.storage.load()

    def check(self, name, datum, heute):
        """Setzt einen Check-in. True, wenn neu, False, wenn schon vorhanden."""
        if datum > heute:
            raise HabitError(
                "Ein Datum in der Zukunft ist nicht erlaubt. "
                "Nutze heute oder einen früheren Tag."
            )
        habits = self.storage.load()
        habit = self._suchen(habits, name)
        if datum in habit.checkins:
            return False
        habit.checkins.add(datum)
        self.storage.save(habits)
        return True

    def uncheck(self, name, datum):
        """Nimmt einen Check-in zurück. Fehler, wenn keiner vorhanden ist."""
        habits = self.storage.load()
        habit = self._suchen(habits, name)
        if datum not in habit.checkins:
            raise HabitError(
                f'Am {datum.isoformat()} ist "{habit.name}" nicht abgehakt.'
            )
        habit.checkins.remove(datum)
        self.storage.save(habits)

    def streak(self, name, heute):
        """Aktuelle und längste Serie einer Gewohnheit."""
        habit = self._suchen(self.storage.load(), name)
        return StreakInfo(
            current=current_streak(habit.checkins, heute),
            longest=longest_streak(habit.checkins),
        )

    def overview(self, heute, tage=14):
        """Pro Gewohnheit die letzten Tage (ältester zuerst) und die Serie."""
        zeilen = []
        for habit in self.storage.load():
            tagesliste = [
                (heute - timedelta(days=abstand)) in habit.checkins
                for abstand in range(tage - 1, -1, -1)
            ]
            zeilen.append(OverviewRow(
                name=habit.name,
                days=tagesliste,
                streak=StreakInfo(
                    current=current_streak(habit.checkins, heute),
                    longest=longest_streak(habit.checkins),
                ),
            ))
        return zeilen

    def delete(self, name):
        """Entfernt eine Gewohnheit samt aller Check-ins."""
        habits = self.storage.load()
        habit = self._suchen(habits, name)
        habits.remove(habit)
        self.storage.save(habits)
