# GAP-1 statement design note — cube face lattice refines the square

**Schema:** `uor/f1-cube-gap-1-design/v1`  
**Date:** 2026-11-28  
**Status:** statement fixed before Lean work; not an ADR and not a proof  
**Governed by:** ADR-0005 P3 entry condition GAP-1, [`gap-closure.md`](gap-closure.md)

This note fixes the statement before any Lean is written, so the proof cannot be
made to fit an accidental statement. It records exactly what “refinement” means
here and, equally, what it does not mean.

## Objects

A **cube stratum** is a nonempty face of the standard 3-cube encoded as a partial
sign assignment `CubeStratum := (Option Bool) × (Option Bool) × (Option Bool)`:
`some true` is `+1`, `some false` is `−1`, and `none` is a free coordinate. A
**square stratum** is the 2-coordinate analogue `SquareStratum := Option Bool × Option Bool`.

The lattice order is containment of faces: `s ≤ t` iff every constraint present
in `t` is also present in `s` (equivalently, `t` is obtained by freeing
coordinates of `s`). Thus a vertex is below its incident edges, which are below
their incident faces. Reflexivity, transitivity, and antisymmetry are proved as
named theorems, so each relation is a partial order in fact rather than a raw
relation. This Lean environment has no `PartialOrder` class, so the proof of that
fact is carried by the three theorems instead of a typeclass instance.

## Map direction and meaning of “refines”

The map goes **cube → square**: `project` forgets the `z` coordinate. This is the
direction requested by the source formulation (“the lattice of faces, edges,
and vertices is a refinement of the square’s structure”).

“Refines” is the conjunction of three checkable properties:

1. **surjective** — every square stratum has at least one cube preimage;
2. **order-preserving (incidence forward)** — `s ≤ t` implies `project s ≤ project t`;
3. **rank-monotone** — the number of free coordinates never increases:
   `squareRank (project s) ≤ cubeRank s`.

It is deliberately **not** an order-embedding. The vertices `(1,1,1)` and
`(1,1,−1)` are incomparable in the cube but have the same image, so reflection
`project s ≤ project t → s ≤ t` is false. The refinement is a quotient/projection
map, and the design note says so before the proof is attempted.

## Commuting square with the P2 face map

The P2 map `f1c_faceToSquare` carries in-face coordinates `(a,b)` unchanged. The
refinement must agree with it: converting its output to a square stratum gives
`⟨signOfInt a, signOfInt b⟩`, which is also the projection of the cube vertex ray
`(a,b,c)` for any level `c`. This pins the bridge to the already-accepted P2
scaffold instead of introducing a second, unrelated square model.

## Target theorem and evidence

- Fully qualified name: `UOR.Bridge.F1Cube.Refinement.f1c_face_lattice_refines_square`.
- Kernel attestation: `reports/f1_cube/GAP-1-refinement-verify.json`, generated from
  `scripts/audit_gap1_refinement.lean` and checked by `scripts/check_gap_closures.py`.
- Falsifiers: an edge with free `z` projects to a square vertex (rank drops, so
  rank is monotone but not preserved); antipodal-in-`z` vertices collapse (so the
  map cannot be injective); conflicting sign constraints are not admitted as
  strata (so the order stays a partial order).

## Dependencies and non-goals

GAP-2 (geometric boundary decomposition) is stated on this refined lattice and
therefore **requires GAP-1 first**; its closure record must name
`reviews/GAP-1-closure.md`. GAP-3 remains statement-only and GAP-4 remains a
named non-goal. Nothing here formalizes scheme-theoretic faces, motive semantics,
a fan/cone universal property proof, or any RH implication. `F1C-004`, `F1C-005`,
and `F1C-007` stay `NOT_EVALUATED` until the full signed gap-closure set exists.
