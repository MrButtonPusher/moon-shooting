/-
F1Cube P3 GAP-1: the cube face lattice refines the square lattice.

Statement fixed in docs/adr/_governance/gap-1-design.md before Lean work.
A stratum is a nonempty face encoded as a partial sign assignment; the order is
containment of faces. Refinement means a surjective, order-preserving,
rank-non-increasing map cube -> square. It is deliberately not an embedding:
vertices differing only in z are collapsed. No RH, motive, or fan claim is made.
-/

import F1Cube.Toric
import F1Cube.Integration

namespace UOR.Bridge.F1Cube.Refinement

open UOR.Bridge.F1Cube.Toric
open UOR.Bridge.F1Cube.Integration

/-- A nonempty face of the standard 3-cube: `some true` = +1, `some false` = -1,
    `none` = free coordinate. -/
structure CubeStratum where
  x : Option Bool
  y : Option Bool
  z : Option Bool
  deriving Repr, DecidableEq

/-- A nonempty face of the standard square, in the two in-face coordinates. -/
structure SquareStratum where
  x : Option Bool
  y : Option Bool
  deriving Repr, DecidableEq

/-- One coordinate of the face-containment order: `t` is free or equals `s`. -/
def optLe (s t : Option Bool) : Prop := t = none ∨ t = s

/-- Containment of cube faces: `s ≤ t` iff `t` frees coordinates of `s`. -/
def cubeLe (s t : CubeStratum) : Prop :=
  optLe s.x t.x ∧ optLe s.y t.y ∧ optLe s.z t.z

/-- Containment of square faces. -/
def squareLe (s t : SquareStratum) : Prop :=
  optLe s.x t.x ∧ optLe s.y t.y

instance : LE CubeStratum := ⟨cubeLe⟩
instance : LE SquareStratum := ⟨squareLe⟩

theorem optLe_refl (s : Option Bool) : optLe s s := Or.inr rfl

theorem optLe_trans {s t u : Option Bool} (hst : optLe s t) (htu : optLe t u) : optLe s u := by
  rcases htu with htu | htu
  · subst u
    exact Or.inl rfl
  · rcases hst with hst | hst
    · subst t
      subst u
      exact Or.inl rfl
    · subst u
      exact Or.inr hst

theorem optLe_antisymm {s t : Option Bool} (hst : optLe s t) (hts : optLe t s) : s = t := by
  rcases hst with hst | hst
  · rcases hts with hts | hts
    · exact hts.trans hst.symm
    · exact hts
  · rcases hts with hts | hts
    · exact hst.symm
    · exact hts

theorem cubeLe_refl (s : CubeStratum) : s ≤ s := ⟨optLe_refl s.x, optLe_refl s.y, optLe_refl s.z⟩

theorem cubeLe_trans {s t u : CubeStratum} (hst : s ≤ t) (htu : t ≤ u) : s ≤ u :=
  ⟨optLe_trans hst.1 htu.1, optLe_trans hst.2.1 htu.2.1, optLe_trans hst.2.2 htu.2.2⟩

theorem cubeLe_antisymm {s t : CubeStratum} (hst : s ≤ t) (hts : t ≤ s) : s = t := by
  change cubeLe s t at hst
  change cubeLe t s at hts
  have hx : s.x = t.x := optLe_antisymm hst.1 hts.1
  have hy : s.y = t.y := optLe_antisymm hst.2.1 hts.2.1
  have hz : s.z = t.z := optLe_antisymm hst.2.2 hts.2.2
  cases s
  cases t
  simp_all

theorem squareLe_refl (s : SquareStratum) : s ≤ s := ⟨optLe_refl s.x, optLe_refl s.y⟩

theorem squareLe_trans {s t u : SquareStratum} (hst : s ≤ t) (htu : t ≤ u) : s ≤ u :=
  ⟨optLe_trans hst.1 htu.1, optLe_trans hst.2 htu.2⟩

theorem squareLe_antisymm {s t : SquareStratum} (hst : s ≤ t) (hts : t ≤ s) : s = t := by
  change squareLe s t at hst
  change squareLe t s at hts
  have hx : s.x = t.x := optLe_antisymm hst.1 hts.1
  have hy : s.y = t.y := optLe_antisymm hst.2 hts.2
  cases s
  cases t
  simp_all

/-- The refinement map: forget the z coordinate. -/
def project (s : CubeStratum) : SquareStratum := ⟨s.x, s.y⟩

/-- Number of free coordinates of a cube face (its dimension). -/
def cubeRank (s : CubeStratum) : Nat :=
  (if s.x = none then 1 else 0) + (if s.y = none then 1 else 0) + (if s.z = none then 1 else 0)

/-- Number of free coordinates of a square face. -/
def squareRank (s : SquareStratum) : Nat :=
  (if s.x = none then 1 else 0) + (if s.y = none then 1 else 0)

/-- Sign encoding shared with the existing toric ray data. -/
def signOfInt : Int → Option Bool
  | 1 => some true
  | -1 => some false
  | _ => none

/-- Read a toric ray datum as a cube stratum. -/
def cubeStratumOfRay (v : CubeRay) : CubeStratum :=
  ⟨signOfInt v.coords.1, signOfInt v.coords.2.1, signOfInt v.coords.2.2⟩

/-- Read a P2 square face point as a square stratum. -/
def squareStratumOfFacePoint (p : SquareFacePoint) : SquareStratum :=
  ⟨signOfInt p.first, signOfInt p.second⟩

theorem projection_surjective (t : SquareStratum) : ∃ s : CubeStratum, project s = t :=
  ⟨⟨t.x, t.y, none⟩, rfl⟩

theorem projection_preserves_order {s t : CubeStratum} (h : s ≤ t) : project s ≤ project t :=
  ⟨h.1, h.2.1⟩

theorem projection_rank_monotone (s : CubeStratum) : squareRank (project s) ≤ cubeRank s := by
  simp [squareRank, cubeRank, project]

/-- The P2 in-face coordinates are exactly the coordinates of the refined image. -/
theorem faceToSquare_agrees_with_refinement (f : CubeFace) (a b : Int) :
    squareStratumOfFacePoint (f1c_faceToSquare f a b) = ⟨signOfInt a, signOfInt b⟩ := rfl

/-- Projecting a vertex ray agrees with reading its in-face coordinates. -/
theorem vertex_projection_agrees (a b c : Int) :
    project (cubeStratumOfRay (f1c_vertexRay a b c)) = ⟨signOfInt a, signOfInt b⟩ := rfl

/-- GAP-1: the cube face lattice refines the square lattice. -/
theorem f1c_face_lattice_refines_square :
    (∀ t : SquareStratum, ∃ s : CubeStratum, project s = t) ∧
    (∀ {s t : CubeStratum}, s ≤ t → project s ≤ project t) ∧
    (∀ s : CubeStratum, squareRank (project s) ≤ cubeRank s) :=
  ⟨projection_surjective, @projection_preserves_order, projection_rank_monotone⟩

end UOR.Bridge.F1Cube.Refinement
