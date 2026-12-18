"""Tests für die Textausgabe (TC-28 bis TC-30)."""

import unittest
from datetime import date

from habit_tracker.model import Habit, OverviewRow, StreakInfo
from habit_tracker.render import LEERHINWEIS, render_list, render_overview

HEUTE = date(2026, 12, 18)


class RenderTest(unittest.TestCase):
    def test_tc28_liste(self):
        habits = [Habit("Sport", HEUTE), Habit("Lesen", HEUTE)]
        self.assertEqual(render_list(habits), "- Sport\n- Lesen")

    def test_tc29_leer(self):
        self.assertEqual(render_list([]), LEERHINWEIS)
        self.assertEqual(render_overview([], HEUTE), LEERHINWEIS)

    def test_tc30_uebersicht(self):
        sport = [False, False, True, True, True, False, True, True, True,
                 True, True, True, True, True]
        lesen = [True, True, True, True, False, False, False, False, True,
                 True, False, False, False, False]
        zeilen = [
            OverviewRow("Sport", sport, StreakInfo(8, 8)),
            OverviewRow("Lesen", lesen, StreakInfo(0, 4)),
        ]
        erwartet = (
            "Letzte 14 Tage (05.12. bis 18.12.), heute rechts\n"
            "Sport  ··■■■·■■■■■■■■   aktuell 8, längste 8\n"
            "Lesen  ■■■■····■■····   aktuell 0, längste 4"
        )
        self.assertEqual(render_overview(zeilen, HEUTE), erwartet)


if __name__ == "__main__":
    unittest.main()
