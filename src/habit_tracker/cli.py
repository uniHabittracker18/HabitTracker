"""Kommandozeile: liest Befehle, ruft die Fachlogik auf, gibt Text aus."""

import argparse
import sys
from datetime import date

from .render import render_list, render_overview, waehle_zeichen
from .service import HabitError, HabitService
from .storage import JsonStorage, StorageError, default_path

EXIT_OK = 0
EXIT_FACHFEHLER = 1
EXIT_DATEIFEHLER = 3
EXIT_ABBRUCH = 130


def parse_datum(text):
    """Wandelt JJJJ-MM-TT in ein Datum um."""
    try:
        return date.fromisoformat(text)
    except ValueError:
        raise argparse.ArgumentTypeError(
            f'"{text}" ist kein gültiges Datum. Format: JJJJ-MM-TT'
        ) from None


MAX_TAGE = 90


def parse_tage(text):
    """Anzahl der angezeigten Tage, erlaubt sind 1 bis 90."""
    try:
        anzahl = int(text)
    except ValueError:
        anzahl = 0
    if not 1 <= anzahl <= MAX_TAGE:
        raise argparse.ArgumentTypeError(
            f'"{text}" ist nicht erlaubt. Erlaubt sind 1 bis {MAX_TAGE} Tage.'
        )
    return anzahl


def _tage(anzahl):
    return f"{anzahl} Tag" if anzahl == 1 else f"{anzahl} Tage"


def build_parser():
    """Baut den Parser mit allen Unterbefehlen."""
    parser = argparse.ArgumentParser(
        prog="habit",
        description="Habit-Tracker: Gewohnheiten abhaken und Serien anzeigen.",
        epilog="Die Daten liegen in ~/habits.json "
               "(änderbar mit der Umgebungsvariable HABIT_FILE).",
    )
    befehle = parser.add_subparsers(dest="befehl", required=True,
                                    metavar="BEFEHL")

    add = befehle.add_parser("add", help="Gewohnheit anlegen")
    add.add_argument("name", help="Name der Gewohnheit, z. B. Sport")

    befehle.add_parser("list", help="Alle Gewohnheiten auflisten")

    for kommando, hilfe in (("check", "Tag abhaken (Standard: heute)"),
                            ("uncheck", "Abhaken zurücknehmen")):
        p = befehle.add_parser(kommando, help=hilfe)
        p.add_argument("name", help="Name der Gewohnheit")
        p.add_argument("--date", type=parse_datum, dest="datum",
                       metavar="JJJJ-MM-TT",
                       help="Tag (Standard: heute)")

    streak = befehle.add_parser("streak", help="Serie einer Gewohnheit")
    streak.add_argument("name", help="Name der Gewohnheit")

    show = befehle.add_parser("show", help="Übersicht der letzten Tage")
    show.add_argument("--days", type=parse_tage, default=14, metavar="N",
                      help=f"Anzahl Tage, 1 bis {MAX_TAGE} (Standard: 14)")

    delete = befehle.add_parser("delete", help="Gewohnheit löschen")
    delete.add_argument("name", help="Name der Gewohnheit")
    return parser


def _ausfuehren(args, service, heute, eingabe):
    if args.befehl == "add":
        habit = service.add(args.name, heute)
        print(f'Gewohnheit "{habit.name}" angelegt.')
    elif args.befehl == "list":
        print(render_list(service.list(), heute))
    elif args.befehl == "check":
        datum = args.datum or heute
        if service.check(args.name, datum, heute):
            print(f"{args.name} am {datum.isoformat()} abgehakt.")
        else:
            print(f"{args.name} ist am {datum.isoformat()} bereits abgehakt.")
        info = service.streak(args.name, heute)
        print(f"Aktuelle Serie: {_tage(info.current)}.")
    elif args.befehl == "uncheck":
        datum = args.datum or heute
        service.uncheck(args.name, datum)
        print(f"Abhaken von {args.name} am {datum.isoformat()} "
              "zurückgenommen.")
    elif args.befehl == "streak":
        info = service.streak(args.name, heute)
        print(f"{args.name}: aktuelle Serie {_tage(info.current)}, "
              f"längste Serie {_tage(info.longest)}.")
    elif args.befehl == "show":
        zeichen = waehle_zeichen(getattr(sys.stdout, "encoding", None))
        print(render_overview(service.overview(heute, args.days), heute,
                              zeichen))
    elif args.befehl == "delete":
        service.streak(args.name, heute)  # prüft, ob es die Gewohnheit gibt
        try:
            antwort = eingabe(f'"{args.name}" mit allen Check-ins wirklich '
                              "löschen? (j/n): ")
        except EOFError:
            antwort = "n"
        if antwort.strip().casefold() in ("j", "ja"):
            service.delete(args.name)
            print(f'Gewohnheit "{args.name}" gelöscht.')
        else:
            print("Abgebrochen. Nichts wurde gelöscht.")


def main(argv=None, heute=None, eingabe=input):
    """Startet das Programm und gibt den Rückgabecode zurück."""
    parser = build_parser()
    try:
        args = parser.parse_args(argv)
    except SystemExit as ende:
        return ende.code if isinstance(ende.code, int) else EXIT_OK
    heute = heute or date.today()
    service = HabitService(JsonStorage(default_path()))
    try:
        _ausfuehren(args, service, heute, eingabe)
    except HabitError as fehler:
        print(f"Fehler: {fehler}", file=sys.stderr)
        return EXIT_FACHFEHLER
    except StorageError as fehler:
        print(f"Dateifehler: {fehler}", file=sys.stderr)
        return EXIT_DATEIFEHLER
    except KeyboardInterrupt:
        print("\nAbgebrochen.", file=sys.stderr)
        return EXIT_ABBRUCH
    return EXIT_OK


def run():
    """Einstieg für den Befehl `habit`."""
    for strom in (sys.stdout, sys.stderr):
        try:
            strom.reconfigure(errors="replace")
        except (AttributeError, ValueError):
            pass
    sys.exit(main())
