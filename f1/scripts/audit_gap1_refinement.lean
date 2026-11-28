/-
F1Cube P3 GAP-1 axiom audit. Run via:
  lake env lean --tstack=16000000 scripts/audit_gap1_refinement.lean

`#print axioms` is authoritative. This audit covers the GAP-1 refinement
theorem and its supporting lemmas. It proves a lattice-refinement statement; it
does NOT prove boundary decomposition, a fan/cone universal property, motive
semantics, or any RH implication.
-/

import F1Cube.P3.Refinement

#print axioms UOR.Bridge.F1Cube.Refinement.optLe_refl
#print axioms UOR.Bridge.F1Cube.Refinement.optLe_trans
#print axioms UOR.Bridge.F1Cube.Refinement.optLe_antisymm
#print axioms UOR.Bridge.F1Cube.Refinement.cubeLe_refl
#print axioms UOR.Bridge.F1Cube.Refinement.cubeLe_trans
#print axioms UOR.Bridge.F1Cube.Refinement.cubeLe_antisymm
#print axioms UOR.Bridge.F1Cube.Refinement.squareLe_refl
#print axioms UOR.Bridge.F1Cube.Refinement.squareLe_trans
#print axioms UOR.Bridge.F1Cube.Refinement.squareLe_antisymm
#print axioms UOR.Bridge.F1Cube.Refinement.projection_surjective
#print axioms UOR.Bridge.F1Cube.Refinement.projection_preserves_order
#print axioms UOR.Bridge.F1Cube.Refinement.projection_rank_monotone
#print axioms UOR.Bridge.F1Cube.Refinement.faceToSquare_agrees_with_refinement
#print axioms UOR.Bridge.F1Cube.Refinement.vertex_projection_agrees
#print axioms UOR.Bridge.F1Cube.Refinement.f1c_face_lattice_refines_square
