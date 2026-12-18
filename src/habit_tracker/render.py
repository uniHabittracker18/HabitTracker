"""Textausgabe für Liste und 14-Tage-Übersicht."""

from datetime import timedelta

ERLEDIGT = "■"
OFFEN = "·"
ERSATZ_ERLEDIGT = "#"
ERSATZ_OFFEN = "."
LEERHINWEIS = 'Noch keine Gewohnheiten. Lege eine an mit: habit add "Name"'


def waehle_zeichen(kodierung):
    """Liefert (erledigt, offen). Kann die Ausgabe ■ nicht darstellen, # und ."""
    try:
        (ERLEDIGT + OFFEN).encode(kodierung or "utf-8")
    except (UnicodeEncodeError, LookupError):
        return ERSATZ_ERLEDIGT, ERSATZ_OFFEN
    return ERLEDIGT, OFFEN


def render_list(habits, heute=None):
    """Eine Gewohnheit pro Zeile. Mit `heute` zeigt [x], was heute erledigt ist."""
    if not habits:
        return LEERHINWEIS
    if heute is None:
        return "\n".join(f"- {habit.name}" for habit in habits)
    return "\n".join(
        f"- [{'x' if heute in habit.checkins else ' '}] {habit.name}"
        for habit in habits
    )


def render_overview(zeilen, heute, zeichen=None):
    """Älteste Tage links, heute rechts, darunter Legende und Tagesstand."""
    if not zeilen:
        return LEERHINWEIS
    erledigt, offen = zeichen or (ERLEDIGT, OFFEN)
    tage = len(zeilen[0].days)
    von = heute - timedelta(days=tage - 1)
    kopf = (f"Letzte {tage} Tage ({von.strftime('%d.%m.')} bis "
            f"{heute.strftime('%d.%m.')}), heute rechts")
    breite = max(len(zeile.name) for zeile in zeilen)
    ausgabe = [kopf]
    for zeile in zeilen:
        zellen = "".join(erledigt if tag else offen for tag in zeile.days)
        ausgabe.append(
            f"{zeile.name:<{breite}}  {zellen}   "
            f"aktuell {zeile.streak.current}, "
            f"längste {zeile.streak.longest}"
        )
    heute_fertig = sum(1 for zeile in zeilen if zeile.days[-1])
    ausgabe.append("")
    ausgabe.append(
        f"{erledigt} erledigt, {offen} offen. "
        f"Heute erledigt: {heute_fertig} von {len(zeilen)}."
    )
    return "\n".join(ausgabe)
