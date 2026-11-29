/-
F1Cube P3 GAP-2 axiom audit. Run via:
  lake env lean --tstack=16000000 scripts/audit_gap2_boundary.lean

`#print axioms` is authoritative. This audit covers the geometric boundary
decomposition theorem and its supporting lemmas. It proves a combinatorial
decomposition of the cube boundary into six square facet lattices on the GAP-1
refined face lattice. It does NOT prove a fan/cone universal property, motive
semantics, scheme-theoretic face scope, or any RH implication.
-/

import F1Cube.P3.Boundary

#print axioms UOR.Bridge.F1Cube.Boundary.optLe_fixed_eq
#print axioms UOR.Bridge.F1Cube.Boundary.cubeRank_lt_two_of_xy_fixed
#print axioms UOR.Bridge.F1Cube.Boundary.cubeRank_lt_two_of_xz_fixed
#print axioms UOR.Bridge.F1Cube.Boundary.cubeRank_lt_two_of_yz_fixed
#print axioms UOR.Bridge.F1Cube.Boundary.boundary_stratum_lies_on_facet
#print axioms UOR.Bridge.F1Cube.Boundary.facet_inclusion_lands_on_facet
#print axioms UOR.Bridge.F1Cube.Boundary.facet_inclusion_preserves_order
#print axioms UOR.Bridge.F1Cube.Boundary.facet_inclusion_reflects_order
#print axioms UOR.Bridge.F1Cube.Boundary.facet_inclusion_surjective_on_facet
#print axioms UOR.Bridge.F1Cube.Boundary.facet_interiors_disjoint
#print axioms UOR.Bridge.F1Cube.Boundary.f1c_boundary_decomposes_into_squares
