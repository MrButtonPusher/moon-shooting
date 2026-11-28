/-
F1Cube axiom audit (ADR-0004). Run via:
  lake env lean --tstack=16000000 scripts/audit_f1cube.lean

`#print axioms` is authoritative. This audit covers only theorems actually
asserted in the Phase 1 scaffolding; it does NOT assert that an equivalence
witness exists.
-/

import F1Cube

#print axioms UOR.Bridge.F1Cube.smoke_identity
#print axioms UOR.Bridge.F1Cube.Arithmetic.f1c_arithmetic_axis_count
#print axioms UOR.Bridge.F1Cube.Toric.f1c_toric_ray_count
#print axioms UOR.Bridge.F1Cube.Equivalence.f1c_equivalence_bijective
