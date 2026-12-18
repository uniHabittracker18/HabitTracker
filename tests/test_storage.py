"""Tests für die JSON-Speicherung (TC-08 bis TC-12, TC-51, TC-52, TC-61 bis TC-63)."""

import json
import os
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest import mock

from habit_tracker.model import Habit
from habit_tracker.storage import JsonStorage, StorageError, default_path


class StorageTest(unittest.TestCase):
    def setUp(self):
        self.ordner = tempfile.TemporaryDirectory()
        self.addCleanup(self.ordner.cleanup)
        self.pfad = Path(self.ordner.name) / "habits.json"
        self.speicher = JsonStorage(self.pfad)

    def test_tc08_fehlende_datei_ist_leer(self):
        self.assertEqual(self.speicher.load(), [])

    def test_tc09_speichern_und_laden(self):
        habit = Habit("Sport", date(2026, 12, 1),
                      {date(2026, 12, 17), date(2026, 12, 16)})
        self.speicher.save([habit])
        geladen = self.speicher.load()
        self.assertEqual(geladen, [habit])
        text = json.loads(self.pfad.read_text(encoding="utf-8"))
        self.assertEqual(text["habits"][0]["checkins"],
                         ["2026-12-16", "2026-12-17"])

    def test_tc10_kaputte_datei_wird_nicht_ueberschrieben(self):
        self.pfad.write_text("{kaputt", encoding="utf-8")
        with self.assertRaises(StorageError):
            self.speicher.load()
        self.assertEqual(self.pfad.read_text(encoding="utf-8"), "{kaputt")

    def test_tc11_ungueltiges_format(self):
        faelle = [
            {"version": 1},
            {"version": 2, "habits": []},
            {"version": 1, "habits": [{"name": "A", "created": "x",
                                       "checkins": []}]},
            {"version": 1, "habits": [{"name": "A"}]},
        ]
        for inhalt in faelle:
            with self.subTest(inhalt=inhalt):
                self.pfad.write_text(json.dumps(inhalt), encoding="utf-8")
                with self.assertRaises(StorageError):
                    self.speicher.load()

    def test_tc61_name_oder_checkins_falscher_typ(self):
        eintrag = {"name": "A", "created": "2026-12-01", "checkins": []}
        faelle = [
            dict(eintrag, name=5),
            dict(eintrag, name="   "),
            dict(eintrag, checkins="2026-12-01"),
            dict(eintrag, checkins=[5]),
        ]
        for fall in faelle:
            with self.subTest(fall=fall):
                self.pfad.write_text(
                    json.dumps({"version": 1, "habits": [fall]}),
                    encoding="utf-8")
                with self.assertRaises(StorageError):
                    self.speicher.load()

    def test_tc62_temporaere_datei_wird_bei_fehler_entfernt(self):
        with mock.patch("habit_tracker.storage.os.replace",
                        side_effect=OSError("voll")):
            with self.assertRaises(StorageError):
                self.speicher.save([Habit("Lesen", date(2026, 12, 1))])
        self.assertEqual(os.listdir(self.ordner.name), [])

    def test_tc63_tilde_im_pfad_wird_aufgeloest(self):
        with mock.patch.dict(os.environ, {"HABIT_FILE": "~/x.json"}):
            self.assertNotIn("~", str(default_path()))

    def test_tc12_keine_temporaere_datei_uebrig(self):
        self.speicher.save([Habit("Lesen", date(2026, 12, 1))])
        self.assertEqual(os.listdir(self.ordner.name), ["habits.json"])

    def test_tc51_schreibfehler_wird_zu_storage_error(self):
        with mock.patch("habit_tracker.storage.os.replace",
                        side_effect=OSError("voll")):
            with self.assertRaises(StorageError):
                self.speicher.save([])

    def test_tc52_default_path(self):
        with mock.patch.dict(os.environ, {"HABIT_FILE": "/tmp/x.json"}):
            self.assertEqual(default_path(), Path("/tmp/x.json"))
        with mock.patch.dict(os.environ, {}, clear=True):
            self.assertEqual(default_path().name, "habits.json")


if __name__ == "__main__":
    unittest.main()
