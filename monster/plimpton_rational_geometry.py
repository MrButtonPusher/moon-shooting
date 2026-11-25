"""
plimpton_rational_geometry.py - Babylonian Plimpton 322 Diophantine Geometry for Leech Lattice & E8
Eliminates floating-point non-determinism in the Monster Moonshine / Conway Hologram architecture.
Governed by: MOONSHOT Module Enhancement Plan (Phase 1), ADR-0008, and Babylonian Core.
"""

from fractions import Fraction
from typing import List, Tuple

# The 15 verified Diophantine Pythagorean Triples from Plimpton 322 cuneiform tablet
# Each tuple is (short_s, long_l, diagonal_d) satisfying s^2 + l^2 = d^2
PLIMPTON_322_TRIPLES: List[Tuple[int, int, int]] = [
    (119, 120, 169),
    (3367, 3456, 4825),
    (4601, 4800, 6649),
    (12709, 13500, 18541),
    (65, 72, 97),
    (319, 360, 481),
    (2291, 2700, 3541),
    (799, 960, 1249),
    (481, 600, 769),
    (4961, 6480, 8161),
    (45, 60, 75),
    (1679, 2400, 2929),
    (161, 240, 289),
    (1771, 2700, 3229),
    (56, 90, 106),
]


class PlimptonRationalGeometry:
    """Exact rational Diophantine geometry engine for Leech lattice Lambda_24 and E8."""

    @staticmethod
    def get_triple(row: int) -> Tuple[int, int, int]:
        """Retrieve triple (s, l, d) for row in [1, 15]."""
        if not (1 <= row <= 15):
            raise ValueError(f"Plimpton row must be in [1, 15], got {row}")
        return PLIMPTON_322_TRIPLES[row - 1]

    @staticmethod
    def rational_direction_cosines(row: int) -> Tuple[Fraction, Fraction]:
        """
        Returns exact rational projections (cos, sin) = (l/d, s/d).
        Guaranteed: (l/d)^2 + (s/d)^2 == 1 strictly in Fraction arithmetic.
        """
        s, l, d = PlimptonRationalGeometry.get_triple(row)
        cos_theta = Fraction(l, d)
        sin_theta = Fraction(s, d)
        assert cos_theta**2 + sin_theta**2 == Fraction(1, 1), "Rational circle identity failed"
        return (cos_theta, sin_theta)

    @staticmethod
    def rational_leech_inner_product(v1: List[Fraction], v2: List[Fraction]) -> Fraction:
        """Computes exact inner product in Q^24."""
        if len(v1) != 24 or len(v2) != 24:
            raise ValueError("Vectors must be 24-dimensional")
        return sum(x * y for x, y in zip(v1, v2))

    @staticmethod
    def project_leech_frame(row_indices: List[int]) -> List[Fraction]:
        """
        Constructs a deterministic rational 24-frame vector using Plimpton direction cosines.
        Pads or cycles through the specified row indices in [1, 15].
        """
        coords: List[Fraction] = []
        for i in range(24):
            row = row_indices[i % len(row_indices)]
            cos_t, sin_t = PlimptonRationalGeometry.rational_direction_cosines(row)
            coords.append(cos_t if i % 2 == 0 else sin_t)
        return coords

    @staticmethod
    def verify_all_triples() -> bool:
        """Verifies that all 15 triples satisfy s^2 + l^2 = d^2 without floating point."""
        for s, l, d in PLIMPTON_322_TRIPLES:
            if s * s + l * l != d * d:
                return False
        return True
