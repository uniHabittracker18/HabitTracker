"""Tests für die Kommandozeile (TC-31 bis TC-48, TC-53 bis TC-56, TC-64 bis TC-68)."""

import contextlib
import io
import os
import re
import subprocess
import sys
import tempfile
import time
import unittest
from datetime import date, timedelta
from pathlib import Path
from unittest import mock

from habit_tracker.cli import main, run
from habit_tracker.model import Habit
from habit_tracker.storage import JsonStorage

HEUTE = date(2026, 12, 18)


class CliTest(unittest.TestCase):
    def setUp(self):
        ordner = tempfile.TemporaryDirectory()
        self.addCleanup(ordner.cleanup)
        self.pfad = Path(ordner.name) / "habits.json"
        patcher = mock.patch.dict(os.environ, {"HABIT_FILE": str(self.pfad)})
        patcher.start()
        self.addCleanup(patcher.stop)

    def aufruf(self, *argv, antwort="j", eingabe=None):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = main(list(argv), heute=HEUTE,
                        eingabe=eingabe or (lambda _: antwort))
        return code, out.getvalue(), err.getvalue()

    def test_tc31_anlegen_und_auflisten(self):
        code, out, _ = self.aufruf("add", "Sport")
        self.assertEqual(code, 0)
        self.assertIn('"Sport" angelegt', out)
        code, out, _ = self.aufruf("list")
        self.assertEqual(out.strip(), "- [ ] Sport")

    def test_tc46_leerer_name_ueber_cli(self):
        code, _, err = self.aufruf("add", "")
        self.assertEqual(code, 1)
        self.assertIn("nicht leer", err)
        self.assertEqual(JsonStorage(self.pfad).load(), [])

    def test_tc32_doppelter_name(self):
        self.aufruf("add", "Sport")
        code, _, err = self.aufruf("add", "sport")
        self.assertEqual(code, 1)
        self.assertIn("existiert bereits", err)

    def test_tc33_abhaken_heute_und_doppelt(self):
        self.aufruf("add", "Sport")
        code, out, _ = self.aufruf("check", "Sport")
        self.assertIn("2026-12-18 abgehakt", out)
        self.assertIn("Aktuelle Serie: 1 Tag.", out)
        code, out, _ = self.aufruf("check", "Sport")
        self.assertEqual(code, 0)
        self.assertIn("bereits abgehakt", out)

    def test_tc34_abhaken_mit_datum(self):
        self.aufruf("add", "Sport")
        code, out, _ = self.aufruf("check", "Sport", "--date", "2026-12-10")
        self.assertEqual(code, 0)
        self.assertIn("2026-12-10", out)

    def test_tc35_ungueltiges_datum(self):
        self.aufruf("add", "Sport")
        for text in ("morgen", "2026-13-45"):
            with self.subTest(text=text):
                code, _, err = self.aufruf("check", "Sport", "--date", text)
                self.assertEqual(code, 2)
                self.assertIn("JJJJ-MM-TT", err)

    def test_tc36_datum_in_der_zukunft(self):
        self.aufruf("add", "Sport")
        code, _, err = self.aufruf("check", "Sport", "--date", "2026-12-19")
        self.assertEqual(code, 1)
        self.assertIn("Zukunft", err)

    def test_tc37_zuruecknehmen(self):
        self.aufruf("add", "Sport")
        self.aufruf("check", "Sport")
        code, out, _ = self.aufruf("uncheck", "Sport")
        self.assertEqual(code, 0)
        self.assertIn("zurückgenommen", out)
        code, _, err = self.aufruf("uncheck", "Sport")
        self.assertEqual(code, 1)
        self.assertIn("nicht abgehakt", err)

    def test_tc38_streak_ausgabe(self):
        self.aufruf("add", "Sport")
        self.aufruf("check", "Sport", "--date", "2026-12-17")
        _, out, _ = self.aufruf("streak", "Sport")
        self.assertIn("aktuelle Serie 1 Tag,", out)
        self.assertIn("längste Serie 1 Tag.", out)
        self.aufruf("check", "Sport", "--date", "2026-12-16")
        _, out, _ = self.aufruf("streak", "Sport")
        self.assertIn("aktuelle Serie 2 Tage", out)

    def test_tc39_show(self):
        self.aufruf("add", "Sport")
        self.aufruf("check", "Sport")
        _, out, _ = self.aufruf("show")
        self.assertIn("Letzte 14 Tage (05.12. bis 18.12.)", out)
        self.assertIn("·············■", out)
        self.assertIn("aktuell 1, längste 1", out)

    def test_tc53_show_mit_days(self):
        self.aufruf("add", "Lesen")
        self.aufruf("check", "Lesen")
        _, out, _ = self.aufruf("show", "--days", "7")
        self.assertIn("Letzte 7 Tage (12.12. bis 18.12.)", out)
        self.assertIn("Lesen  ······■   aktuell 1", out)

    def test_tc54_show_standard_bleibt_14(self):
        self.aufruf("add", "Lesen")
        _, out, _ = self.aufruf("show")
        self.assertIn("Letzte 14 Tage", out)

    def test_tc55_show_ungueltige_tage(self):
        self.aufruf("add", "Lesen")
        for wert in ("0", "91", "abc", "-3"):
            with self.subTest(wert=wert):
                code, out, err = self.aufruf("show", "--days", wert)
                self.assertEqual(code, 2)
                self.assertIn("1 bis 90", err)
                self.assertEqual(out, "")

    def test_tc56_show_grenzen(self):
        self.aufruf("add", "Lesen")
        for wert, laenge in (("1", 1), ("90", 90)):
            with self.subTest(wert=wert):
                code, out, _ = self.aufruf("show", "--days", wert)
                self.assertEqual(code, 0)
                zeile = out.splitlines()[1]
                self.assertEqual(zeile.split("  ")[1].strip()[:laenge],
                                 "·" * laenge)

    def test_tc64_loeschen_bei_eingabeende(self):
        self.aufruf("add", "Sport")

        def ende(_):
            raise EOFError

        code, out, _ = self.aufruf("delete", "Sport", eingabe=ende)
        self.assertEqual(code, 0)
        self.assertIn("Nichts wurde gelöscht", out)
        self.assertEqual(len(JsonStorage(self.pfad).load()), 1)

    def test_tc65_abbruch_mit_strg_c(self):
        self.aufruf("add", "Sport")

        def abbruch(_):
            raise KeyboardInterrupt

        code, _, err = self.aufruf("delete", "Sport", eingabe=abbruch)
        self.assertEqual(code, 130)
        self.assertIn("Abgebrochen", err)
        self.assertEqual(len(JsonStorage(self.pfad).load()), 1)

    def test_tc66_liste_zeigt_heutigen_stand(self):
        self.aufruf("add", "Sport")
        self.aufruf("add", "Lesen")
        self.aufruf("check", "Sport")
        _, out, _ = self.aufruf("list")
        self.assertEqual(out.strip(), "- [x] Sport\n- [ ] Lesen")

    def test_tc67_show_mit_konsole_ohne_unicode(self):
        wurzel = Path(__file__).resolve().parent.parent
        env = dict(os.environ, HABIT_FILE=str(self.pfad),
                   PYTHONPATH=str(wurzel / "src"),
                   PYTHONIOENCODING="cp1252")

        def start(*argv):
            return subprocess.run(
                [sys.executable, "-m", "habit_tracker", *argv],
                env=env, capture_output=True, text=True, encoding="cp1252",
            )

        start("add", "Sport")
        start("check", "Sport")
        ergebnis = start("show")
        self.assertEqual(ergebnis.returncode, 0, ergebnis.stderr)
        self.assertIn("#", ergebnis.stdout)
        self.assertNotIn("■", ergebnis.stdout)

    def test_tc68_einstieg_run_beendet_mit_code(self):
        self.aufruf("add", "Sport")
        with mock.patch.object(sys, "argv", ["habit", "list"]):
            with contextlib.redirect_stdout(io.StringIO()) as out:
                with self.assertRaises(SystemExit) as ende:
                    run()
        self.assertEqual(ende.exception.code, 0)
        self.assertIn("Sport", out.getvalue())

    def test_tc40_loeschen_mit_bestaetigung(self):
        self.aufruf("add", "Sport")
        code, out, _ = self.aufruf("delete", "Sport", antwort="j")
        self.assertEqual(code, 0)
        self.assertIn("gelöscht", out)
        self.assertEqual(JsonStorage(self.pfad).load(), [])

    def test_tc41_loeschen_abgebrochen(self):
        self.aufruf("add", "Sport")
        _, out, _ = self.aufruf("delete", "Sport", antwort="n")
        self.assertIn("Nichts wurde gelöscht", out)
        self.assertEqual(len(JsonStorage(self.pfad).load()), 1)

    def test_tc42_unbekannte_gewohnheit(self):
        for befehl in ("check", "uncheck", "streak", "delete"):
            with self.subTest(befehl=befehl):
                code, _, err = self.aufruf(befehl, "Nix")
                self.assertEqual(code, 1)
                self.assertIn("nicht gefunden", err)

    def test_tc43_kaputte_datei(self):
        self.pfad.write_text("{kaputt", encoding="utf-8")
        code, _, err = self.aufruf("add", "Sport")
        self.assertEqual(code, 3)
        self.assertIn("Dateifehler", err)
        self.assertEqual(self.pfad.read_text(encoding="utf-8"), "{kaputt")

    def test_tc44_ohne_befehl_und_hilfe(self):
        code, _, err = self.aufruf()
        self.assertEqual(code, 2)
        code, out, _ = self.aufruf("--help")
        self.assertEqual(code, 0)
        for befehl in ("add", "list", "check", "uncheck", "streak", "show",
                       "delete"):
            self.assertIn(befehl, out)

    def test_tc45_datei_ueberlebt_neustart(self):
        self.aufruf("add", "Sport")
        self.aufruf("check", "Sport")
        _, out, _ = self.aufruf("streak", "Sport")
        self.assertIn("aktuelle Serie 1 Tag", out)


class NfrTest(unittest.TestCase):
    def test_tc47_nfr01_antwortzeit_bei_grosser_datenmenge(self):
        with tempfile.TemporaryDirectory() as ordner:
            pfad = Path(ordner) / "habits.json"
            start = HEUTE - timedelta(days=1100)
            habits = [
                Habit(f"Gewohnheit {i}", start,
                      {start + timedelta(days=t) for t in range(1100)})
                for i in range(50)
            ]
            JsonStorage(pfad).save(habits)
            with mock.patch.dict(os.environ, {"HABIT_FILE": str(pfad)}):
                beginn = time.perf_counter()
                with contextlib.redirect_stdout(io.StringIO()):
                    code = main(["show"], heute=HEUTE)
                dauer = time.perf_counter() - beginn
        self.assertEqual(code, 0)
        self.assertLess(dauer, 0.5)

    def test_tc48_nfr03_keine_netzwerkmodule(self):
        quellen = Path(__file__).resolve().parent.parent / "src"
        muster = re.compile(
            r"^\s*(import|from)\s+(socket|http|urllib|requests|ftplib|smtplib)",
            re.M)
        for datei in quellen.rglob("*.py"):
            with self.subTest(datei=datei.name):
                self.assertIsNone(
                    muster.search(datei.read_text(encoding="utf-8")))


if __name__ == "__main__":
    unittest.main()
