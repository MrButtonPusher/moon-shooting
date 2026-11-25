"""Empirical checks for Long Count rank weights and calendar cycles."""
import math
import unittest


class LongCountCalendarTests(unittest.TestCase):
    WEIGHTS = [1, 20, 360, 7200, 144000]
    PURE = [1, 20, 400, 8000, 160000]

    def test_rank_anomaly(self):
        self.assertEqual(self.WEIGHTS[2], 360)
        self.assertNotEqual(self.WEIGHTS[2], self.PURE[2])

    def test_correction_identity(self):
        for i in range(2, 5):
            self.assertEqual(self.PURE[i] - self.WEIGHTS[i], 2 * 20 ** (i - 1))
        self.assertEqual([40, 800, 16000], [2 * 20 ** (i - 1) for i in range(2, 5)])

    def test_rank_progression(self):
        self.assertEqual(self.WEIGHTS[3], 20 * self.WEIGHTS[2])
        self.assertEqual(self.WEIGHTS[4], 20 * self.WEIGHTS[3])

    def test_calendar_round(self):
        self.assertEqual(13 * 20, 260)
        self.assertEqual(18 * 20 + 5, 365)
        self.assertEqual(math.lcm(260, 365), 18980)
        self.assertEqual(260 * 73, 365 * 52)

    def test_place_value(self):
        self.assertEqual(3 * self.WEIGHTS[2], 1080)


if __name__ == "__main__":
    unittest.main()
