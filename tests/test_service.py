"""Tests für HabitService (TC-13 bis TC-27, TC-49, TC-50) mit Speicher im Arbeitsspeicher."""

import copy
import unittest
from datetime import date

from habit_tracker.service import HabitError, HabitService

HEUTE = date(2026, 12, 18)


class SpeicherImRam:
    def __init__(self):
        self.habits = []
        self.speicherungen = 0

    def load(self):
        return copy.deepcopy(self.habits)

    def save(self, habits):
        self.habits = copy.deepcopy(habits)
        self.speicherungen += 1


class ServiceTest(unittest.TestCase):
    def setUp(self):
        self.speicher = SpeicherImRam()
        self.service = HabitService(self.speicher)

    def test_tc13_anlegen(self):
        habit = self.service.add("  Sport  ", HEUTE)
        self.assertEqual(habit.name, "Sport")
        self.assertEqual(habit.created, HEUTE)
        self.assertEqual([h.name for h in self.service.list()], ["Sport"])

    def test_tc14_leerer_name(self):
        for name in ("", "   "):
            with self.assertRaises(HabitError):
                self.service.add(name, HEUTE)

    def test_tc15_zu_langer_name(self):
        with self.assertRaises(HabitError):
            self.service.add("x" * 51, HEUTE)
        self.service.add("x" * 50, HEUTE)

    def test_tc16_doppelter_name_ohne_gross_klein(self):
        self.service.add("Sport", HEUTE)
        with self.assertRaises(HabitError):
            self.service.add("sport", HEUTE)

    def test_tc17_abhaken_neu_und_doppelt(self):
        self.service.add("Sport", HEUTE)
        self.assertTrue(self.service.check("Sport", HEUTE, HEUTE))
        self.assertFalse(self.service.check("sport", HEUTE, HEUTE))
        self.assertEqual(len(self.service.list()[0].checkins), 1)

    def test_tc18_abhaken_in_der_zukunft(self):
        self.service.add("Sport", HEUTE)
        with self.assertRaises(HabitError):
            self.service.check("Sport", date(2026, 12, 19), HEUTE)

    def test_tc19_unbekannte_gewohnheit(self):
        with self.assertRaises(HabitError):
            self.service.check("Nix", HEUTE, HEUTE)
        with self.assertRaises(HabitError):
            self.service.uncheck("Nix", HEUTE)
        with self.assertRaises(HabitError):
            self.service.streak("Nix", HEUTE)
        with self.assertRaises(HabitError):
            self.service.delete("Nix")

    def test_tc20_nachtragen(self):
        self.service.add("Lesen", HEUTE)
        self.service.check("Lesen", date(2026, 12, 10), HEUTE)
        self.assertIn(date(2026, 12, 10), self.service.list()[0].checkins)

    def test_tc21_zuruecknehmen(self):
        self.service.add("Sport", HEUTE)
        self.service.check("Sport", HEUTE, HEUTE)
        self.service.uncheck("Sport", HEUTE)
        self.assertEqual(self.service.list()[0].checkins, set())

    def test_tc22_zuruecknehmen_ohne_checkin(self):
        self.service.add("Sport", HEUTE)
        with self.assertRaises(HabitError):
            self.service.uncheck("Sport", HEUTE)

    def test_tc23_streak(self):
        self.service.add("Sport", HEUTE)
        for tag in (16, 17):
            self.service.check("Sport", date(2026, 12, tag), HEUTE)
        info = self.service.streak("Sport", HEUTE)
        self.assertEqual((info.current, info.longest), (2, 2))

    def test_tc24_streak_nach_ruecknahme(self):
        self.service.add("Sport", HEUTE)
        for tag in (15, 16, 17):
            self.service.check("Sport", date(2026, 12, tag), HEUTE)
        self.service.uncheck("Sport", date(2026, 12, 16))
        info = self.service.streak("Sport", HEUTE)
        self.assertEqual((info.current, info.longest), (1, 1))

    def test_tc49_serie_vor_drei_tagen_ist_beendet(self):
        self.service.add("Sport", HEUTE)
        self.service.check("Sport", date(2026, 12, 15), HEUTE)
        self.assertEqual(self.service.streak("Sport", HEUTE).current, 0)

    def test_tc50_laengste_serie_aus_alter_serie(self):
        self.service.add("Sport", HEUTE)
        for tag in (5, 6, 7, 8, 9, 16, 17):
            self.service.check("Sport", date(2026, 12, tag), HEUTE)
        info = self.service.streak("Sport", HEUTE)
        self.assertEqual((info.current, info.longest), (2, 5))

    def test_tc25_uebersicht_14_tage(self):
        self.service.add("Sport", HEUTE)
        self.service.check("Sport", HEUTE, HEUTE)
        self.service.check("Sport", date(2026, 12, 5), HEUTE)
        zeile = self.service.overview(HEUTE)[0]
        self.assertEqual(len(zeile.days), 14)
        self.assertTrue(zeile.days[-1])
        self.assertTrue(zeile.days[0])
        self.assertEqual(sum(zeile.days), 2)
        self.assertEqual(zeile.streak.current, 1)

    def test_tc26_loeschen(self):
        self.service.add("Sport", HEUTE)
        self.service.add("Lesen", HEUTE)
        self.service.delete("sport")
        self.assertEqual([h.name for h in self.service.list()], ["Lesen"])

    def test_tc27_fehler_speichert_nicht(self):
        self.service.add("Sport", HEUTE)
        vorher = self.speicher.speicherungen
        with self.assertRaises(HabitError):
            self.service.check("Sport", date(2027, 1, 1), HEUTE)
        self.assertEqual(self.speicher.speicherungen, vorher)


if __name__ == "__main__":
    unittest.main()
