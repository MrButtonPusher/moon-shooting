# GAP-3 statement design note — fan/cone and normal-fan interface

**Schema:** `uor/f1-cube-gap-3-design/v1`  
**Date:** 2026-11-28  
**Status:** statement fixed; proof is deferred P3 work, not delivered here  
**Governed by:** ADR-0005 P3 entry condition GAP-3, [`gap-closure.md`](gap-closure.md)  
**Prerequisites:** [`GAP-1`](../../../reviews/GAP-1-closure.md) and [`GAP-2`](../../../reviews/GAP-2-closure.md)

This note fixes the GAP-3 statement before any proof is claimed. Under ADR-0005,
GAP-3 is **statement-only**: the deliverable is a fixed, dated, signed statement
of the fan/cone incidence and normal-fan universal property, including the
scheme-theoretic face scope. `Theorem: none` and `Attestation: none` are the only
honest closure fields. No part of this statement is imported as a proved result.

## Objects

Let `N = ℤ³`, `N_ℝ = N ⊗ ℝ`, and `M = Hom(N, ℤ)`. Let
`P = conv{(±1, ±1, ±1)} ⊂ N_ℝ` be the standard 3-cube. The accepted
combinatorial skeleton is [`F1Cube/Toric/NormalFan.lean`](../../../F1Cube/Toric/NormalFan.lean):
26 primitive rays from the centre through the six faces, twelve edges, and eight
vertices, with `f1c_toric_ray_count = 26`. That module stores ray data and an
exact count; it does **not** prove fan axioms, polytope duality, or a universal
property.

The refined face lattice and the proved boundary decomposition come from GAP-1
and GAP-2. GAP-3 states how that lattice is realized by cones; it does not
reprove those gaps.

## Statement fixed for P3

1. **Normal cones.** For each nonempty face `F` of `P`, define
   `σ_F = { u ∈ N_ℝ | ⟨u,x⟩ ≤ ⟨u,y⟩ for all x ∈ P and y ∈ F }`.
   The collection `Σ_P = { σ_F }` is a complete fan in `N_ℝ`, and its
   one-dimensional cones are exactly the 26 primitive rays recorded in
   `f1c_standardCube`.

2. **Face–cone incidence.** For faces `F, G` of `P`, `F ⊆ G` iff `σ_G` is a face
   of `σ_F`. Under the GAP-1 refined lattice this is the same containment order
   used by GAP-2, so the six facets decompose the boundary in the fan as they do
   combinatorially.

3. **Scheme-theoretic face scope.** In the toric variety `X_{Σ_P}`, the orbit
   closure `V(σ_F)` is the reduced torus-invariant stratum associated with `F`;
   `F ⊆ G` iff `V(σ_F) ⊇ V(σ_G)`. Only this reduced incidence is in scope: no
   nonreduced scheme structure or additional motivic decoration is asserted.

4. **Universal property.** `Σ_P` is the normal fan of `P`: the support function
   of `P` gives an ample torus-invariant Cartier divisor `D_P` on `X_{Σ_P}`, and
   `H⁰(X_{Σ_P}, 𝒪(D_P))` has the lattice-point basis indexed by `M ∩ P`.
   Any full-dimensional lattice polytope with the same normal fan gives the same
   fan and hence the same toric variety up to torus-equivariant isomorphism.
   This is the statement to be proved in P3, not a claim that it is proved now.

## Falsifiers

- A face of `P` whose normal cone is absent from `Σ_P`, or a ray outside the
  recorded 26, falsifies the skeleton-to-fan statement.
- A pair `F ⊆ G` for which `σ_G` is not a face of `σ_F` falsifies the incidence
  reversal.
- A distinct reduced orbit-closure incidence falsifies the scheme-theoretic face
  scope.
- A fan that is not the normal fan of any full-dimensional lattice polytope with
  the stated support-function divisor falsifies the universal-property
  statement.

## Closure boundary and non-goals

GAP-3 closes when this fixed statement is dated, hash-bound, and signed by every
active reviewer. It requires no theorem and no attestation. It does not assert
that the fan axioms, `D_P` ampleness, the lattice-point basis, or the scheme
strata are formalized in the current library. It proves no equivalence between
the cube and the square beyond GAP-1/GAP-2, formalizes no motive semantics, and
makes no RH implication. `F1C-004`, `F1C-005`, and `F1C-007` remain
`NOT_EVALUATED`; a later proof of GAP-3 would still require its own signed
evidence and could not promote a claim by itself.
