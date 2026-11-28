/-
F1Cube Phase 2 axiom audit (ADR-0005). Run via:
  lake env lean --tstack=16000000 scripts/audit_f1cube_integration.lean

`#print axioms` is authoritative. This audit covers every public F1Cube theorem
through Phase 2: smoke, arithmetic, toric, equivalence interface, integration,
and cycle foundations. It does NOT assert boundary decomposition, lattice
refinement, an equivalence witness, or any RH implication.
-/

import F1Cube

-- Phase 0 / Phase 1 continuity.
#print axioms UOR.Bridge.F1Cube.smoke_identity
#print axioms UOR.Bridge.F1Cube.Arithmetic.f1c_arithmetic_axis_count
#print axioms UOR.Bridge.F1Cube.Toric.f1c_toric_ray_count
#print axioms UOR.Bridge.F1Cube.Equivalence.f1c_equivalence_bijective

-- Phase 2 integration (ADR-0005).
#print axioms UOR.Bridge.F1Cube.Integration.f1c_boundary_face_count
#print axioms UOR.Bridge.F1Cube.Integration.f1c_face_projection_preserves_coordinates
#print axioms UOR.Bridge.F1Cube.Integration.f1c_vertex_on_face_example
#print axioms UOR.Bridge.F1Cube.Integration.f1c_square_crux_stays_none

-- Phase 2 cycle foundations (ADR-0005).
#print axioms UOR.Bridge.F1Cube.Cycles.f1c_cycleAppend_assoc
#print axioms UOR.Bridge.F1Cube.Cycles.f1c_cycleEmpty_left
#print axioms UOR.Bridge.F1Cube.Cycles.f1c_cycleEmpty_right
