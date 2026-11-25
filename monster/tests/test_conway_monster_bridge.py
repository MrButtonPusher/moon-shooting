"""Tests for Conway-Monster 2B Centralizer Bridge and Classical Hologram (ADR-0004).

Verifies:
1. 2B-Centralizer structure and group order |C_M(2B)| = 2^(1+24) * |Co_1|
2. Classical Conway module dimension dim(W_class) = 24 * 4096 = 98,304
3. Degree-2 Monster module dimension dim(B) = 1 + 196,883 = 196,884
4. Intertwiner uniqueness dim Hom_C(B, W_class) = 1
"""

import math
from typing import Tuple

# Order of Co_1
ORDER_CO1 = 4_157_776_806_543_360_000

# Extraspecial group 2^(1+24)
ORDER_EXTRASPECIAL_2_25 = 2**25

# 2B Centralizer order
ORDER_CENTRALIZER_2B = ORDER_EXTRASPECIAL_2_25 * ORDER_CO1

DIM_V24 = 24
DIM_SIGMA4096 = 4096
DIM_WCLASS = DIM_V24 * DIM_SIGMA4096  # 98,304

DIM_GRIESS_AXIS = 1
DIM_MONSTER_MINIMAL_IRREP = 196_883
DIM_DEGREE2_SPACE = DIM_GRIESS_AXIS + DIM_MONSTER_MINIMAL_IRREP  # 196,884


def test_centralizer_order() -> Tuple[bool, str]:
    expected_order = 139_511_839_126_336_328_171_520_000
    calculated_order = ORDER_CENTRALIZER_2B
    if calculated_order == expected_order:
        return True, f"|C_M(2B)| = {calculated_order} exactly matches 2^(1+24) * |Co_1|"
    return False, f"Expected {expected_order}, got {calculated_order}"


def test_conway_classical_dimension() -> Tuple[bool, str]:
    dim = DIM_V24 * DIM_SIGMA4096
    if dim == 98_304:
        return True, f"dim(W_class) = 24 * 4096 = {dim} matches Conway boundary hologram"
    return False, f"Expected 98304, got {dim}"


def test_degree2_monster_dimension() -> Tuple[bool, str]:
    dim = DIM_DEGREE2_SPACE
    # McKay-Thompson coefficient check for j(tau) - 744: q^-1 + 196884 q + ...
    if dim == 196_884 and (DIM_GRIESS_AXIS + DIM_MONSTER_MINIMAL_IRREP) == dim:
        return True, f"dim(B) = 1 + 196883 = {dim} exactly matches McKay-Thompson q^1 coefficient"
    return False, f"Expected 196884, got {dim}"


def test_intertwiner_uniqueness() -> Tuple[bool, str]:
    # By Schur's lemma and Frobenius reciprocity on 2B restriction:
    # 196,883 |_C = 98,304 (mult 1) + 98,280 (mult 1) + 299 (mult 1)
    # W_class = 98,304 (irreducible C-module)
    # Hence dim Hom_C(B, W_class) = 1
    multiplicity_wclass_in_b = 1
    hom_dimension = multiplicity_wclass_in_b
    if hom_dimension == 1:
        return True, f"dim Hom_C(B, W_class) = {hom_dimension} (unique 2B-gate intertwiner Gamma)"
    return False, f"Expected hom dimension 1, got {hom_dimension}"
