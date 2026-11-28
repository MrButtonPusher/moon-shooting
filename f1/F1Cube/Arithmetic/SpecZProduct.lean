/-
F1Cube Phase 1 arithmetic scaffolding (ADR-0004).

This module defines a coordinate-level model of the three named Spec(Z) factors.
It is scaffolding, NOT a claim that this coordinate type is scheme-theoretically
equivalent to Spec(Z) over F1. Adequacy remains NOT_EVALUATED until reviews/P1-adequacy.md
records a positive verdict.
-/

namespace UOR.Bridge.F1Cube.Arithmetic

/-- Scaffolding coordinate for one characteristic-zero factor. -/
structure SpecZFactorPoint where
  coordinate : Int

/-- Scaffolding coordinate model for the triple product
`Spec Z ×_{F_1} Spec Z ×_{F_1} Spec Z`. -/
structure SpecZProductPoint where
  first : SpecZFactorPoint
  second : SpecZFactorPoint
  third : SpecZFactorPoint

/-- The three named axes of the arithmetic scaffolding model. -/
def f1c_arithmetic_axes (p : SpecZProductPoint) : Int × Int × Int :=
  (p.first.coordinate, p.second.coordinate, p.third.coordinate)

/-- The first axis projection is definitional; this is a wiring check, not geometry. -/
theorem f1c_arithmetic_axis_count (p : SpecZProductPoint) :
    (f1c_arithmetic_axes p).1 = p.first.coordinate := rfl

end UOR.Bridge.F1Cube.Arithmetic
