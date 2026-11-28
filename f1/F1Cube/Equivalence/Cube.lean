/-
F1Cube Phase 1 equivalence interface (ADR-0004).

This module states the shape of the arithmetic <-> toric equivalence without
asserting that such an equivalence exists. There is no axiom, no `sorry`, and no
`Classical.choice`. Claim F1C-003 remains NOT_EVALUATED until a real witness is
kernel-attested and an adequacy review is recorded.
-/

import F1Cube.Arithmetic
import F1Cube.Toric

namespace UOR.Bridge.F1Cube.Equivalence

open UOR.Bridge.F1Cube.Arithmetic
open UOR.Bridge.F1Cube.Toric

/-- Left inverse law for the two scaffolding maps. -/
def f1c_LeftInverse (g : ToricCube → SpecZProductPoint)
    (f : SpecZProductPoint → ToricCube) : Prop :=
  ∀ x, g (f x) = x

/-- Right inverse law for the two scaffolding maps. -/
def f1c_RightInverse (g : ToricCube → SpecZProductPoint)
    (f : SpecZProductPoint → ToricCube) : Prop :=
  ∀ y, f (g y) = y

/-- Bijectivity of the forward scaffolding map. -/
def f1c_Bijective (f : SpecZProductPoint → ToricCube) : Prop :=
  (∀ {a b}, f a = f b → a = b) ∧ (∀ b, ∃ a, f a = b)

/-- Explicit structure-preserving maps and their inverse laws. -/
structure CubeEquivalence where
  toFun : SpecZProductPoint → ToricCube
  invFun : ToricCube → SpecZProductPoint
  left_inv : f1c_LeftInverse invFun toFun
  right_inv : f1c_RightInverse invFun toFun

/-- The open Phase 1 proposition. Nothing in this file claims it is inhabited. -/
def CubeEquivalenceStatement : Prop := Nonempty CubeEquivalence

/-- From any supplied witness, the forward map is bijective. -/
theorem f1c_equivalence_bijective (e : CubeEquivalence) : f1c_Bijective e.toFun := by
  constructor
  · intro a b h
    have h' := congrArg e.invFun h
    simpa [e.left_inv a, e.left_inv b] using h'
  · intro t
    exact ⟨e.invFun t, e.right_inv t⟩

end UOR.Bridge.F1Cube.Equivalence
