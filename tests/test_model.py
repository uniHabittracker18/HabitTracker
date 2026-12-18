"""Tests für die Streak-Berechnung (Testfälle TC-01 bis TC-07, TC-60)."""

import unittest
from datetime import date, timedelta

from habit_tracker.model import current_streak, longest_streak

HEUTE = date(2026, 12, 18)


def tage(*zahlen):
    return {date(2026, 12, z) for z in zahlen}


class StreakTest(unittest.TestCase):
    def test_tc01_keine_checkins(self):
        self.assertEqual(current_streak(set(), HEUTE), 0)
        self.assertEqual(longest_streak(set()), 0)

    def test_tc02_heute_abgehakt(self):
        c = tage(16, 17, 18)
        self.assertEqual(current_streak(c, HEUTE), 3)
        self.assertEqual(longest_streak(c), 3)

    def test_tc03_heute_offen_serie_bis_gestern(self):
        c = tage(16, 17)
        self.assertEqual(current_streak(c, HEUTE), 2)
        self.assertEqual(longest_streak(c), 2)

    def test_tc04_gestern_fehlt_serie_gebrochen(self):
        c = tage(15, 16)
        self.assertEqual(current_streak(c, HEUTE), 0)
        self.assertEqual(longest_streak(c), 2)

    def test_tc05_aeltere_serie_ist_laenger(self):
        c = tage(10, 11, 12, 16, 17)
        self.assertEqual(current_streak(c, HEUTE), 2)
        self.assertEqual(longest_streak(c), 3)

    def test_tc06_nur_heute(self):
        c = tage(18)
        self.assertEqual(current_streak(c, HEUTE), 1)
        self.assertEqual(longest_streak(c), 1)

    def test_tc60_kleinstes_datum_ohne_ueberlauf(self):
        c = {date.min, date.min + timedelta(days=1)}
        heute = date.min + timedelta(days=2)
        self.assertEqual(current_streak(c, heute), 2)

    def test_tc07_monatsgrenze(self):
        c = {date(2026, 11, 30), date(2026, 12, 1)}
        self.assertEqual(longest_streak(c), 2)


if __name__ == "__main__":
    unittest.main()
