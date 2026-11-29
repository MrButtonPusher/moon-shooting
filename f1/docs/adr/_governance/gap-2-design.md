# GAP-2 design: geometric boundary decomposition

**Schema:** `uor/f1-cube-gap-2-design/v1`  
**Applies to:** ADR-0005 condition 2, the geometric boundary decomposition of the F₁-cube.  
**Prerequisite:** the signed GAP-1 closure at [`reviews/GAP-1-closure.md`](../../reviews/GAP-1-closure.md).

## Statement fixed for GAP-2

Work on the refined lattice of GAP-1: a cube stratum is a partial sign assignment
in `(x, y, z)`, ordered by face containment, and a square stratum is its
two-coordinate analogue. A cube facet is the rank-two stratum obtained by fixing
exactly one coordinate to `+1` or `-1`, leaving the other two free. There are six
facets. The boundary is the set of proper cube strata, i.e. strata with at least
one fixed coordinate.

The proved statement is:

1. every boundary stratum is contained in at least one of the six facets;
2. each facet is order-isomorphic to the square stratum lattice: inclusion from
   the square preserves and reflects containment, lands in the facet, and is
   surjective onto the strata contained in that facet;
3. two distinct facets have no shared rank-two interior: any stratum contained in
   both has rank strictly less than two, so intersections are edges or vertices.

Together these say that the cube boundary decomposes into six square facets with
lower-dimensional overlaps. This is a geometric decomposition theorem for the
combinatorial standard cube on the GAP-1 refined lattice, not a finite-data
check.

## Artifact binding

- Fully qualified theorem: `UOR.Bridge.F1Cube.Boundary.f1c_boundary_decomposes_into_squares`.
- Lean module: [`F1Cube/P3/Boundary.lean`](../../F1Cube/P3/Boundary.lean).
- Kernel attestation: `reports/f1_cube/GAP-2-boundary-verify.json`, generated from
  [`scripts/audit_gap2_boundary.lean`](../../scripts/audit_gap2_boundary.lean) and
  checked by `scripts/check_gap_closures.py`.
- The theorem and all supporting lemmas are axiom-free under `#print axioms`;
  no `[propext]` allowlist addition is requested for GAP-2.

## Falsifiers

- A boundary stratum with no containing facet (for example a properly fixed
  coordinate absent from all six facet definitions) falsifies coverage.
- A square order relation that is not preserved or reflected by facet inclusion
  falsifies the order isomorphism.
- Two distinct facets sharing a rank-two stratum falsifies the disjoint-interior
  condition; that would double-count a facet interior rather than intersect in an
  edge or vertex.

## Dependencies and non-goals

This statement requires GAP-1: it uses the refined cube/square strata, the
containment order, and the rank function fixed in
[`gap-1-design.md`](gap-1-design.md). Its closure record must name
`reviews/GAP-1-closure.md`. It does not formalize scheme-theoretic faces, a
fan/cone incidence theorem, a normal-fan universal property, motive semantics,
cycle motives, or any implication toward the Riemann Hypothesis. `F1C-004`,
`F1C-005`, and `F1C-007` remain `NOT_EVALUATED` until the full signed gap-closure
set exists.
