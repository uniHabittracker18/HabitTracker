"""Tests für die Textausgabe (TC-28 bis TC-30, TC-57 bis TC-59)."""

import unittest
from datetime import date

from habit_tracker.model import Habit, OverviewRow, StreakInfo
from habit_tracker.render import (LEERHINWEIS, render_list, render_overview,
                                  waehle_zeichen)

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
            "Lesen  ■■■■····■■····   aktuell 0, längste 4\n"
            "\n"
            "■ erledigt, · offen. Heute erledigt: 1 von 2."
        )
        self.assertEqual(render_overview(zeilen, HEUTE), erwartet)

    def test_tc57_liste_mit_tagesstand(self):
        habits = [Habit("Sport", HEUTE, {HEUTE}), Habit("Lesen", HEUTE)]
        self.assertEqual(render_list(habits, HEUTE),
                         "- [x] Sport\n- [ ] Lesen")

    def test_tc58_ersatzzeichen_ohne_unicode(self):
        self.assertEqual(waehle_zeichen("utf-8"), ("■", "·"))
        self.assertEqual(waehle_zeichen(None), ("■", "·"))
        self.assertEqual(waehle_zeichen("cp1252"), ("#", "."))
        self.assertEqual(waehle_zeichen("gibt-es-nicht"), ("#", "."))

    def test_tc59_uebersicht_mit_ersatzzeichen(self):
        zeilen = [OverviewRow("Sport", [False, True], StreakInfo(1, 1))]
        text = render_overview(zeilen, HEUTE, zeichen=("#", "."))
        self.assertIn("Sport  .#   aktuell 1, längste 1", text)
        self.assertIn("# erledigt, . offen. Heute erledigt: 1 von 1.", text)


if __name__ == "__main__":
    unittest.main()
