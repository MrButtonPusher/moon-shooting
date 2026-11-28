# Adequacy review — P2 / F1C-004, F1C-005

**Review ID:** `P2-adequacy`  
**Date:** 2026-11-28  
**Reviewer:** Formal Verification (scoping pass)  
**Claims:** `F1C-004`, `F1C-005`  
**Gate:** `P2`  
**Verdict:** `NOT_EVALUATED`

## Scope

- Lean declarations inspected:
  - `F1Cube/Integration/Faces.lean` — `CubeFaceAxis`, `CubeFace`, `SquareFacePoint`, `f1c_cubeFaces`, `f1c_faceToSquare`, `f1c_onFace`, and four asserted theorems.
  - `F1Cube/Cycles/Fundamentals.lean` — `F1Cycle`, `f1c_cycleEmpty`, `f1c_cycleAppend`, and three asserted monoid-law theorems.
- Blueprint items covered: `def:face-lattice`, `def:cycle-foundations`.
- Attestation: [`reports/f1_cube/0005-Faces-verify.json`](../reports/f1_cube/0005-Faces-verify.json).
- Tests: `tests/f1_cube/test_boundary_decomposition.py`, `tests/f1_cube/test_metamorphic_axes.py`.

## Intended object

The source formulation asks for the cube boundary to decompose into F₁-squares with a
face/edge/vertex lattice refining the square structure, and for foundational higher-cycle
and motive operations to be introduced without smuggling in any conclusion.

## Definition mapping

| Intended notion | Lean definition | Match? | Note |
| :--- | :--- | :--- | :--- |
| Six boundary faces of the cube | `f1c_cubeFaces` | `PARTIAL` | Exact finite face list and count, but no scheme-level boundary or gluing is formalized. |
| Face/edge/vertex lattice | `f1c_onFace`, `f1c_standardCube` | `NO` | Incidence is a Boolean predicate on ray data; no lattice/refinement relation is proved. |
| Square-layer bridge | `f1c_faceToSquare` | `PARTIAL` | Explicit coordinate projection into a square-record type; no existing square theorem is transported. |
| Higher-cycle/motive operations | `F1Cycle`, `f1c_cycleAppend` | `PARTIAL` | Associativity and identities for support append are proved; motive semantics are absent. |
| RH/Hodge consequence | none | `NO` | Explicitly out of scope; `f1c_square_crux_stays_none` records only that the square crux remains unset. |

## Hypotheses and conclusions

- `f1c_boundary_face_count` proves a finite count over a hard-coded six-face list.
- `f1c_face_projection_preserves_coordinates` proves coordinate preservation of a record constructor.
- `f1c_vertex_on_face_example` proves one incidence datum by reduction.
- `f1c_square_crux_stays_none` proves the existing square layer's RH-bearing field is still `none`.
- The three cycle theorems prove associativity and identity laws for list append on support data.

None of these conclusions establishes boundary decomposition as a geometric theorem,
lattice refinement, or a cycle-to-RH implication.

## Known gaps

- No cone/fan incidence, normal-fan universal property, or scheme-theoretic face is formalized.
- No refinement relation between the cube face lattice and the square structure is stated or proved.
- `F1Cycle` records integer support only; it is not a cycle class or motive object.
- The metamorphic tests validate data-level relabeling and parity, not geometric invariance.
- The attestation is axiom-clean but covers asserted theorems only.

## Decision

- [x] Kernel proof exists for the listed scaffolding theorems.
- [x] Axiom audit passes with `{propext, Quot.sound}` only.
- [ ] Definitions encode the intended geometric objects.
- [ ] Boundary decomposition and lattice refinement match the claim statements.
- [ ] Verdict recorded in the claim register as `PROVED`.

**Verdict: `NOT_EVALUATED`.** `F1C-004` and `F1C-005` remain `NOT_EVALUATED` in
`reports/f1_cube_claim_register.json`. ADR-0005 remains `Proposed`. No RH implication is asserted.
