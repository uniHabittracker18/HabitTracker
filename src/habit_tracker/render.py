"""Textausgabe für Liste und 14-Tage-Übersicht."""

from datetime import timedelta

ERLEDIGT = "■"
OFFEN = "·"
LEERHINWEIS = 'Noch keine Gewohnheiten. Lege eine an mit: habit add "Name"'


def render_list(habits):
    """Eine Gewohnheit pro Zeile."""
    if not habits:
        return LEERHINWEIS
    return "\n".join(f"- {habit.name}" for habit in habits)


def render_overview(zeilen, heute):
    """Älteste Tage links, heute rechts. ■ erledigt, · offen."""
    if not zeilen:
        return LEERHINWEIS
    tage = len(zeilen[0].days)
    von = heute - timedelta(days=tage - 1)
    kopf = (f"Letzte {tage} Tage ({von.strftime('%d.%m.')} bis "
            f"{heute.strftime('%d.%m.')}), heute rechts")
    breite = max(len(zeile.name) for zeile in zeilen)
    ausgabe = [kopf]
    for zeile in zeilen:
        zellen = "".join(ERLEDIGT if tag else OFFEN for tag in zeile.days)
        ausgabe.append(
            f"{zeile.name:<{breite}}  {zellen}   "
            f"aktuell {zeile.streak.current}, "
            f"längste {zeile.streak.longest}"
        )
    return "\n".join(ausgabe)
