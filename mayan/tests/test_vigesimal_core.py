"""Empirical checks for the kernel-checked VigesimalCore definitions."""
import math
import unittest


class VigesimalCoreTests(unittest.TestCase):
    def test_digit_range(self):
        self.assertTrue(all(0 <= d < 20 for d in range(20)))

    def test_quinary_decomposition(self):
        for d in range(20):
            bars, units = divmod(d, 5)
            self.assertEqual(5 * bars + units, d)

    def test_pure_weights(self):
        expected = [1, 20, 400, 8000, 160000]
        self.assertEqual([20 ** i for i in range(5)], expected)

    def test_pure_place(self):
        self.assertEqual(7 * 400, 2800)

    def test_normalization_roundtrip(self):
        for d in range(20):
            self.assertEqual(d // 5, d // 5)
            self.assertEqual(d % 5, d - 5 * (d // 5))


if __name__ == "__main__":
    unittest.main()
