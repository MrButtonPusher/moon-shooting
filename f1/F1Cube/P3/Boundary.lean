/-
F1Cube P3 GAP-2: geometric boundary decomposition on the GAP-1 refined lattice.

Statement fixed in docs/adr/_governance/gap-2-design.md before the GAP-2 closure
review. A facet is a rank-two stratum with one fixed coordinate. The proved
result records that every boundary stratum lies on a facet, that each facet is
order-isomorphic to the square stratum lattice, and that two distinct facets
meet only in lower-rank strata. This is a combinatorial-geometric decomposition
of the standard cube boundary into six squares. It states no scheme-theoretic
face, fan/cone universal property, motive semantics, or RH implication.
-/

import F1Cube.P3.Refinement

namespace UOR.Bridge.F1Cube.Boundary

open UOR.Bridge.F1Cube.Refinement

/-- The six facets of the standard cube, by fixed coordinate and sign. -/
inductive CubeFacet where
  | x (b : Bool)
  | y (b : Bool)
  | z (b : Bool)
  deriving Repr, DecidableEq

/-- The rank-two stratum carried by a facet. -/
def facetStratum : CubeFacet → CubeStratum
  | .x b => ⟨some b, none, none⟩
  | .y b => ⟨none, some b, none⟩
  | .z b => ⟨none, none, some b⟩

/-- A boundary stratum is a proper face: at least one coordinate is fixed. -/
def isBoundary (s : CubeStratum) : Prop := s ≠ ⟨none, none, none⟩

/-- Include a square stratum into the facet that fixes the omitted coordinate. -/
def facetInclusion (f : CubeFacet) (t : SquareStratum) : CubeStratum :=
  match f with
  | .x b => ⟨some b, t.x, t.y⟩
  | .y b => ⟨t.x, some b, t.y⟩
  | .z b => ⟨t.x, t.y, some b⟩

/-- An order premise fixing a coordinate forces that coordinate to be that sign. -/
theorem optLe_fixed_eq {s : Option Bool} {b : Bool} (h : optLe s (some b)) : s = some b := by
  rcases h with h | h
  · cases h
  · exact h.symm

/-- Two fixed coordinates leave rank at most one. -/
theorem cubeRank_lt_two_of_xy_fixed (sx sy sz : Option Bool) {a b : Bool}
    (hsx : sx = some a) (hsy : sy = some b) : cubeRank ⟨sx, sy, sz⟩ < 2 := by
  subst sx
  subst sy
  cases sz with
  | none =>
      change 1 < 2
      decide
  | some c =>
      change 0 < 2
      decide

/-- Two fixed coordinates leave rank at most one. -/
theorem cubeRank_lt_two_of_xz_fixed (sx sy sz : Option Bool) {a b : Bool}
    (hsx : sx = some a) (hsz : sz = some b) : cubeRank ⟨sx, sy, sz⟩ < 2 := by
  subst sx
  subst sz
  cases sy with
  | none =>
      change 1 < 2
      decide
  | some c =>
      change 0 < 2
      decide

/-- Two fixed coordinates leave rank at most one. -/
theorem cubeRank_lt_two_of_yz_fixed (sx sy sz : Option Bool) {a b : Bool}
    (hsy : sy = some a) (hsz : sz = some b) : cubeRank ⟨sx, sy, sz⟩ < 2 := by
  subst sy
  subst sz
  cases sx with
  | none =>
      change 1 < 2
      decide
  | some c =>
      change 0 < 2
      decide

/-- Every boundary stratum is contained in at least one of the six facets. -/
theorem boundary_stratum_lies_on_facet (s : CubeStratum) (hs : isBoundary s) :
    ∃ f : CubeFacet, s ≤ facetStratum f := by
  rcases s with ⟨sx, sy, sz⟩
  cases sx with
  | none =>
      cases sy with
      | none =>
          cases sz with
          | none => exact (hs rfl).elim
          | some b =>
              refine ⟨CubeFacet.z b, ?_⟩
              change optLe none none ∧ optLe none none ∧ optLe (some b) (some b)
              exact ⟨Or.inl rfl, Or.inl rfl, Or.inr rfl⟩
      | some b =>
          refine ⟨CubeFacet.y b, ?_⟩
          change optLe none none ∧ optLe (some b) (some b) ∧ optLe sz none
          exact ⟨Or.inl rfl, Or.inr rfl, Or.inl rfl⟩
  | some b =>
      refine ⟨CubeFacet.x b, ?_⟩
      change optLe (some b) (some b) ∧ optLe sy none ∧ optLe sz none
      exact ⟨Or.inr rfl, Or.inl rfl, Or.inl rfl⟩

/-- A square stratum included into a facet is contained in that facet. -/
theorem facet_inclusion_lands_on_facet (f : CubeFacet) (t : SquareStratum) :
    facetInclusion f t ≤ facetStratum f := by
  rcases t with ⟨tx, ty⟩
  cases f with
  | x b =>
      change optLe (some b) (some b) ∧ optLe tx none ∧ optLe ty none
      exact ⟨Or.inr rfl, Or.inl rfl, Or.inl rfl⟩
  | y b =>
      change optLe tx none ∧ optLe (some b) (some b) ∧ optLe ty none
      exact ⟨Or.inl rfl, Or.inr rfl, Or.inl rfl⟩
  | z b =>
      change optLe tx none ∧ optLe ty none ∧ optLe (some b) (some b)
      exact ⟨Or.inl rfl, Or.inl rfl, Or.inr rfl⟩

/-- Facet inclusion preserves the face-containment order. -/
theorem facet_inclusion_preserves_order (f : CubeFacet) {s t : SquareStratum} (h : s ≤ t) :
    facetInclusion f s ≤ facetInclusion f t := by
  rcases s with ⟨sx, sy⟩
  rcases t with ⟨tx, ty⟩
  change squareLe ⟨sx, sy⟩ ⟨tx, ty⟩ at h
  cases f with
  | x b =>
      change optLe (some b) (some b) ∧ optLe sx tx ∧ optLe sy ty
      exact ⟨Or.inr rfl, h.1, h.2⟩
  | y b =>
      change optLe sx tx ∧ optLe (some b) (some b) ∧ optLe sy ty
      exact ⟨h.1, Or.inr rfl, h.2⟩
  | z b =>
      change optLe sx tx ∧ optLe sy ty ∧ optLe (some b) (some b)
      exact ⟨h.1, h.2, Or.inr rfl⟩

/-- Facet inclusion reflects the face-containment order. -/
theorem facet_inclusion_reflects_order (f : CubeFacet) {s t : SquareStratum}
    (h : facetInclusion f s ≤ facetInclusion f t) : s ≤ t := by
  rcases s with ⟨sx, sy⟩
  rcases t with ⟨tx, ty⟩
  change squareLe ⟨sx, sy⟩ ⟨tx, ty⟩
  cases f with
  | x b =>
      change optLe (some b) (some b) ∧ optLe sx tx ∧ optLe sy ty at h
      exact ⟨h.2.1, h.2.2⟩
  | y b =>
      change optLe sx tx ∧ optLe (some b) (some b) ∧ optLe sy ty at h
      exact ⟨h.1, h.2.2⟩
  | z b =>
      change optLe sx tx ∧ optLe sy ty ∧ optLe (some b) (some b) at h
      exact ⟨h.1, h.2.1⟩

/-- Every cube stratum contained in a facet is the inclusion of a square stratum. -/
theorem facet_inclusion_surjective_on_facet (f : CubeFacet) {s : CubeStratum}
    (h : s ≤ facetStratum f) : ∃ t : SquareStratum, facetInclusion f t = s := by
  rcases s with ⟨sx, sy, sz⟩
  cases f with
  | x b =>
      change optLe sx (some b) ∧ optLe sy none ∧ optLe sz none at h
      have hsx : sx = some b := optLe_fixed_eq h.1
      refine ⟨⟨sy, sz⟩, ?_⟩
      cases hsx
      rfl
  | y b =>
      change optLe sx none ∧ optLe sy (some b) ∧ optLe sz none at h
      have hsy : sy = some b := optLe_fixed_eq h.2.1
      refine ⟨⟨sx, sz⟩, ?_⟩
      cases hsy
      rfl
  | z b =>
      change optLe sx none ∧ optLe sy none ∧ optLe sz (some b) at h
      have hsz : sz = some b := optLe_fixed_eq h.2.2
      refine ⟨⟨sx, sy⟩, ?_⟩
      cases hsz
      rfl

/-- Distinct facet interiors do not overlap: any common stratum has rank < 2. -/
theorem facet_interiors_disjoint {f g : CubeFacet} (hfg : f ≠ g) {s : CubeStratum}
    (hf : s ≤ facetStratum f) (hg : s ≤ facetStratum g) : cubeRank s < 2 := by
  rcases s with ⟨sx, sy, sz⟩
  cases f with
  | x b₁ =>
      change optLe sx (some b₁) ∧ optLe sy none ∧ optLe sz none at hf
      have hsx : sx = some b₁ := optLe_fixed_eq hf.1
      cases g with
      | x b₂ =>
          change optLe sx (some b₂) ∧ optLe sy none ∧ optLe sz none at hg
          have hsx₂ : sx = some b₂ := optLe_fixed_eq hg.1
          have hb : b₁ = b₂ := Option.some.inj (hsx.symm.trans hsx₂)
          exact (hfg (congrArg CubeFacet.x hb)).elim
      | y b₂ =>
          change optLe sx none ∧ optLe sy (some b₂) ∧ optLe sz none at hg
          have hsy : sy = some b₂ := optLe_fixed_eq hg.2.1
          exact cubeRank_lt_two_of_xy_fixed sx sy sz hsx hsy
      | z b₂ =>
          change optLe sx none ∧ optLe sy none ∧ optLe sz (some b₂) at hg
          have hsz : sz = some b₂ := optLe_fixed_eq hg.2.2
          exact cubeRank_lt_two_of_xz_fixed sx sy sz hsx hsz
  | y b₁ =>
      change optLe sx none ∧ optLe sy (some b₁) ∧ optLe sz none at hf
      have hsy : sy = some b₁ := optLe_fixed_eq hf.2.1
      cases g with
      | x b₂ =>
          change optLe sx (some b₂) ∧ optLe sy none ∧ optLe sz none at hg
          have hsx : sx = some b₂ := optLe_fixed_eq hg.1
          exact cubeRank_lt_two_of_xy_fixed sx sy sz hsx hsy
      | y b₂ =>
          change optLe sx none ∧ optLe sy (some b₂) ∧ optLe sz none at hg
          have hsy₂ : sy = some b₂ := optLe_fixed_eq hg.2.1
          have hb : b₁ = b₂ := Option.some.inj (hsy.symm.trans hsy₂)
          exact (hfg (congrArg CubeFacet.y hb)).elim
      | z b₂ =>
          change optLe sx none ∧ optLe sy none ∧ optLe sz (some b₂) at hg
          have hsz : sz = some b₂ := optLe_fixed_eq hg.2.2
          exact cubeRank_lt_two_of_yz_fixed sx sy sz hsy hsz
  | z b₁ =>
      change optLe sx none ∧ optLe sy none ∧ optLe sz (some b₁) at hf
      have hsz : sz = some b₁ := optLe_fixed_eq hf.2.2
      cases g with
      | x b₂ =>
          change optLe sx (some b₂) ∧ optLe sy none ∧ optLe sz none at hg
          have hsx : sx = some b₂ := optLe_fixed_eq hg.1
          exact cubeRank_lt_two_of_xz_fixed sx sy sz hsx hsz
      | y b₂ =>
          change optLe sx none ∧ optLe sy (some b₂) ∧ optLe sz none at hg
          have hsy : sy = some b₂ := optLe_fixed_eq hg.2.1
          exact cubeRank_lt_two_of_yz_fixed sx sy sz hsy hsz
      | z b₂ =>
          change optLe sx none ∧ optLe sy none ∧ optLe sz (some b₂) at hg
          have hsz₂ : sz = some b₂ := optLe_fixed_eq hg.2.2
          have hb : b₁ = b₂ := Option.some.inj (hsz.symm.trans hsz₂)
          exact (hfg (congrArg CubeFacet.z hb)).elim

/-- GAP-2: the cube boundary decomposes into six square facet lattices. -/
theorem f1c_boundary_decomposes_into_squares :
    (∀ s : CubeStratum, isBoundary s → ∃ f : CubeFacet, s ≤ facetStratum f) ∧
    (∀ (f : CubeFacet) (t : SquareStratum), facetInclusion f t ≤ facetStratum f) ∧
    (∀ (f : CubeFacet) {s t : SquareStratum}, s ≤ t → facetInclusion f s ≤ facetInclusion f t) ∧
    (∀ (f : CubeFacet) {s t : SquareStratum}, facetInclusion f s ≤ facetInclusion f t → s ≤ t) ∧
    (∀ (f : CubeFacet) {s : CubeStratum}, s ≤ facetStratum f → ∃ t, facetInclusion f t = s) ∧
    (∀ {f g : CubeFacet} {s : CubeStratum}, f ≠ g → s ≤ facetStratum f →
      s ≤ facetStratum g → cubeRank s < 2) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · exact boundary_stratum_lies_on_facet
  · exact facet_inclusion_lands_on_facet
  · intro f s t h
    exact facet_inclusion_preserves_order f h
  · intro f s t h
    exact facet_inclusion_reflects_order f h
  · intro f s h
    exact facet_inclusion_surjective_on_facet f h
  · intro f g s hfg hf hg
    exact facet_interiors_disjoint hfg hf hg

end UOR.Bridge.F1Cube.Boundary
