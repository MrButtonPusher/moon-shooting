---
adr: "0004"
title: "Adopt a dual arithmetic-toric formulation with an attested F1-cube equivalence gate"
status: Accepted
date: 2026-11-28
deciders: [Mathematical Board, Formal Verification, Geometry Group]
consulted: [Lean Toolchain Group, Empirical Testing]
workstream: F1-Cube
gate: P1
lexlean_module: "F1Cube/Equivalence/Cube.lean"
attestation: reports/f1_cube/0004-Cube-verify.json
supersedes: []
superseded_by: []
source_plan: "docs/PLAN-F1-CUBE-PRODUCTION-GRADE.md"
tags: [f1-cube, phase-1, arithmetic-model, toric-model, equivalence]
---

# ADR-0004: Adopt a dual arithmetic-toric formulation with an attested F1-cube equivalence gate

## Status

`Accepted` (2026-11-28). Phase 1 theorem-shaped decision, accepted at re-scoped P1 with incidence geometry deferred beyond P1. Basis summary: `MEASURED: 9`, `MODEL: 9`, `FRONTIER: 5`.

## Provenance

- LexLean module: `F1Cube/Equivalence/Cube.lean`.
- Attestation: `reports/f1_cube/0004-Cube-verify.json` (`AXIOM_CLEAN`, 4 scoped theorems).
- Test suite: `tests/f1_cube/test_equivalence.py`, `tests/f1_cube/test_face_lattice.py`.
- Basis summary: `MEASURED: 9`, `MODEL: 9`, `FRONTIER: 5`.

## Context and Problem Statement

The source formulation defines Phase 1 as the formalization of `Spec ℤ ×_{𝔽₁} Spec ℤ ×_{𝔽₁} Spec ℤ` as a three-dimensional extension of the existing square. [MEASURED]

It also defines a toric/polytope model whose fan is the normal fan of the standard 3-cube, with rays from the central lattice point `(0,0,0)` in `ℤ³` through faces, edges, and vertices. [MEASURED]

The repository already supplies a genuine two-dimensional proof layer that can be imported but not silently generalized. [MEASURED]

An isomorphism statement is only meaningful after both objects and a common ambient structure are fixed; writing the statement before the definitions is a blueprint intention, not a theorem. [MODEL]

The arithmetic/toric equivalence remains an open research target and is therefore `[FRONTIER]` until kernel-attested. [FRONTIER]

Any RH implication is outside this ADR and remains `NOT_EVALUATED`. [FRONTIER]

## Decision Drivers

1. **Dual-model fidelity**: both perspectives must be represented by explicit Lean definitions [MODEL].
2. **Typed equivalence**: the isomorphism must name its category and structure maps [MODEL].
3. **Compile green**: definitions must build under the pinned toolchain [MEASURED].
4. **Adequacy review**: an accepted equivalence requires review that both sides model the intended objects [MODEL].
5. **Open-status honesty**: the equivalence ADR cannot be accepted on intention alone [FRONTIER].

## Considered Alternatives

### Option 1: Two modules plus an attested equivalence theorem
- Pros: preserves both perspectives and gives a single auditable equivalence target.
- Cons: requires defining a common structure before the theorem can be stated.
- Rejected: no — this is the chosen option.
- Basis: [MODEL]

### Option 2: Define only the arithmetic model
- Pros: smaller initial surface.
- Cons: drops the combinatorial skeleton required by the source formulation and blocks later face theorems.
- Rejected because: it abandons a Phase 1 deliverable.
- Basis: [MEASURED]

### Option 3: Accept the equivalence as an axiom for downstream work
- Pros: unblocks integration immediately.
- Cons: introduces an unproved assumption into a proof layer whose gate forbids stray axioms.
- Rejected because: it violates the repository's axiom discipline.
- Basis: [MEASURED]

## Decision

We adopt the dual-model formulation and a fail-closed equivalence gate. [MODEL]

1. Add `F1Cube/Arithmetic/SpecZProduct.lean` defining the arithmetic triple product. [MODEL]
2. Add `F1Cube/Toric/NormalFan.lean` defining the standard 3-cube lattice fan in `ℤ³`. [MODEL]
3. State the equivalence in `F1Cube/Equivalence/Cube.lean` with explicit structure-preserving maps. [MODEL]
4. Keep this ADR `Proposed` and claim `F1C-003` at `NOT_EVALUATED` until `reports/f1_cube/0004-Cube-verify.json` exists. [MEASURED]
5. Add golden fixtures for face counts and central-origin rays so a definition collapse is detected. [MEASURED]
6. Require every public declaration in these modules to pass `#print axioms` under the existing gate. [MEASURED]
7. Do not connect the equivalence to RH; that bridge is a separate, unproved claim. [FRONTIER]

## Consequences

### Positive

- Both source-formulation perspectives become reviewable objects.
- The equivalence has a precise statement, a named module, and a concrete acceptance artifact.
- Definition collapse or missing rays is caught by fixtures before equivalence work begins.

### Negative

- No equivalence is accepted at the start of Phase 1.
- A common structure must be designed before the theorem can be written.

### Neutral

- Existing `F1Square` definitions remain unchanged.
- The claim register continues to mark the equivalence open.
- No axiom gate is relaxed.

## Verification

- `lake build F1Cube` succeeds for all three Phase 1 modules.
- `reports/f1_cube/0004-Cube-verify.json` records `#print axioms` output for public declarations.
- `tests/f1_cube/test_equivalence.py` and `tests/f1_cube/test_face_lattice.py` pass.
- `python3 docs/adr/_governance/check_adr_log.py` exits 0.

## Promotion Criteria

1. Kernel-attested equivalence report exists at `reports/f1_cube/0004-Cube-verify.json`.
2. Written adequacy review confirms the arithmetic and toric definitions match the source formulation.
3. All public declarations satisfy the axiom subset `{propext, Quot.sound}`.
4. A superseding ADR is opened if the accepted statement later needs correction.

### Acceptance clarification (effective only upon promotion)

The single proved incidence datum in the Phase 2 scaffold (`f1c_vertex_on_face_example`) is a falsifier-visible smoke datum, **not** a satisfaction of ADR-0004's incidence requirement. It proves one Boolean incidence fact over hard-coded ray data; it does not establish fan/cone incidence, a normal-fan universal property, or scheme-theoretic faces. Full incidence geometry is explicitly deferred beyond P1: P2 supplies data-level checks only, and geometric adequacy remains `NOT_EVALUATED`. Acceptance of ADR-0004 does not assert that an equivalence witness exists; `CubeEquivalenceStatement` remains uninhabited until separately attested and reviewed.

This paragraph is a **re-scope of P1**, not a side clarification. An acceptance vote is explicitly a vote on the re-scoped P1, with “incidence geometry deferred beyond P1” as a stated acceptance condition. A vote for the original unreduced obligation is not a vote for this ADR.

## Links

- Source plan: [`docs/PLAN-F1-CUBE-PRODUCTION-GRADE.md`](../PLAN-F1-CUBE-PRODUCTION-GRADE.md)
- Source formulation: [`docs/F1 Cube Formulation.txt`](<../F1%20Cube%20Formulation.txt>)
- Governance: [`ADR-0001`](ADR-0001-adopt-append-only-verification-bound-adr-practice.md), [`ADR-0002`](ADR-0002-adopt-claim-discipline-and-phase-gates.md)
- Phase gates: [`_governance/gates.md`](_governance/gates.md)
- Claim register: [`reports/f1_cube_claim_register.json`](../../reports/f1_cube_claim_register.json)

## Supersedes / Superseded by

- Supersedes: none
- Superseded by: none
