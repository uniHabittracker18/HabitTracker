"""Datenmodell und Streak-Berechnung (reine Funktionen, keine Ein-/Ausgabe)."""

from dataclasses import dataclass, field
from datetime import date, timedelta


@dataclass
class Habit:
    """Eine Gewohnheit mit den Tagen, an denen sie erledigt wurde."""

    name: str
    created: date
    checkins: set = field(default_factory=set)


@dataclass(frozen=True)
class StreakInfo:
    """Aktuelle und längste Serie in Tagen."""

    current: int
    longest: int


@dataclass(frozen=True)
class OverviewRow:
    """Eine Zeile der Übersicht: je Tag erledigt (True) oder offen (False)."""

    name: str
    days: list
    streak: StreakInfo


def current_streak(checkins, heute):
    """Zählt die Tage rückwärts ab heute.

    Ist heute noch offen, zählt die Serie bis gestern. Fehlt auch gestern,
    ist das Ergebnis 0.
    """
    tag = heute if heute in checkins else heute - timedelta(days=1)
    anzahl = 0
    while tag in checkins:
        anzahl += 1
        if tag == date.min:
            break
        tag -= timedelta(days=1)
    return anzahl


def longest_streak(checkins):
    """Länge der längsten Folge aufeinanderfolgender Tage."""
    if not checkins:
        return 0
    tage = sorted(checkins)
    lauf = 1
    beste = 1
    for vorher, nachher in zip(tage, tage[1:]):
        if nachher - vorher == timedelta(days=1):
            lauf += 1
        else:
            lauf = 1
        beste = max(beste, lauf)
    return beste
