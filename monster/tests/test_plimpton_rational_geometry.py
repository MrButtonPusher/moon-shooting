"""Unit tests for Plimpton 322 rational Diophantine geometry integration in Monster Moonshine."""
import unittest
from fractions import Fraction
from plimpton_rational_geometry import PlimptonRationalGeometry, PLIMPTON_322_TRIPLES


class TestPlimptonRationalGeometry(unittest.TestCase):
    def test_all_15_triples_pythagorean(self):
        self.assertTrue(PlimptonRationalGeometry.verify_all_triples())

    def test_direction_cosines_unit_circle(self):
        for row in range(1, 16):
            cos_t, sin_t = PlimptonRationalGeometry.rational_direction_cosines(row)
            self.assertEqual(cos_t**2 + sin_t**2, Fraction(1, 1))

    def test_rational_leech_24_frame_norm(self):
        v = PlimptonRationalGeometry.project_leech_frame([1, 2, 3, 4, 5])
        self.assertEqual(len(v), 24)
        norm_sq = PlimptonRationalGeometry.rational_leech_inner_product(v, v)
        self.assertIsInstance(norm_sq, Fraction)
        self.assertGreater(norm_sq, Fraction(0, 1))

    def test_exact_row2_values(self):
        s, l, d = PlimptonRationalGeometry.get_triple(2)
        self.assertEqual((s, l, d), (3367, 3456, 4825))
        self.assertEqual(s * s + l * l, d * d)


if __name__ == "__main__":
    unittest.main()
