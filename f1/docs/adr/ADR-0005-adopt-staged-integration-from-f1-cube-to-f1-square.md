---
adr: "0005"
title: "Adopt staged integration from the F1-cube to the F1-square with axiom-hygienic cycle foundations"
status: Accepted
date: 2026-11-28
deciders: [Mathematical Board, Formal Verification, Geometry Group]
consulted: [Empirical Testing, Lean Toolchain Group]
workstream: F1-Cube
gate: P2
lexlean_module: "F1Cube/Integration/Faces.lean"
attestation: reports/f1_cube/0005-Faces-verify.json
supersedes: []
superseded_by: []
source_plan: "docs/PLAN-F1-CUBE-PRODUCTION-GRADE.md"
tags: [f1-cube, phase-2, integration, cycles, axiom-hygiene]
---

# ADR-0005: Adopt staged integration from the F1-cube to the F1-square with axiom-hygienic cycle foundations

## Status

`Accepted` (2026-11-28). Phase 2 theorem-shaped decision, accepted for the integration/cycle scaffold only; geometric adequacy and P3 entry remain outside this acceptance. Basis summary: `MEASURED: 9`, `MODEL: 9`, `FRONTIER: 4`.

## Provenance

- LexLean module: `F1Cube/Integration/Faces.lean`.
- Attestation: `reports/f1_cube/0005-Faces-verify.json` (`AXIOM_CLEAN`, 11 scoped theorems).
- Test suite: `tests/f1_cube/test_boundary_decomposition.py`, `tests/f1_cube/test_metamorphic_axes.py`.
- Basis summary: `MEASURED: 9`, `MODEL: 9`, `FRONTIER: 4`.

## Context and Problem Statement

The source formulation requires theorems relating cube faces, edges, and vertices to the existing F₁-square. [MEASURED]

It requires the face/edge/vertex lattice to be a refinement of the square structure, which is a precise but currently unproved structural claim. [MODEL]

It also asks for foundational higher-cycle and motive operations, whose full construction is a significant research undertaking. [FRONTIER]

The source document allows `{propext, Classical.choice, Quot.sound}`, while the repository already enforces the stricter `{propext, Quot.sound}` subset; integration must not weaken that gate. [MEASURED]

Boundary decomposition and cycle foundations must be stated with named falsifiers so that a failed incidence check is observable. [MODEL]

No result in this ADR establishes RH or the Hodge condition; those remain separate and open. [FRONTIER]

## Decision Drivers

1. **Dimensional bridge**: the square work must be reused through explicit face maps [MODEL].
2. **Falsifiability**: face counts and incidence relations must be testable [MEASURED].
3. **Axiom hygiene**: integration must preserve the existing strict axiom subset [MEASURED].
4. **Scope control**: cycle/motive work starts with foundational definitions and basic operations [MODEL].
5. **Research honesty**: unproved structural theorems stay Proposed [FRONTIER].

## Considered Alternatives

### Option 1: Staged integration modules with explicit face maps and audits
- Pros: reuses the square layer, detects incidence failures, and keeps axioms clean.
- Cons: more modules and tests before any integration theorem is accepted.
- Rejected: no — this is the chosen option.
- Basis: [MODEL]

### Option 2: Embed the square results by copying them into the cube layer
- Pros: shortens import paths.
- Cons: duplicates proofs, risks divergence, and evades the axiom audit.
- Rejected because: it breaks traceability to the audited source.
- Basis: [MEASURED]

### Option 3: Declare boundary decomposition as an axiom
- Pros: immediately enables downstream theorems.
- Cons: injects an unproved assumption into a sorry-free proof layer.
- Rejected because: the honesty gate forbids stray axioms.
- Basis: [MEASURED]

## Decision

We adopt staged, auditable integration. [MODEL]

1. Add `F1Cube/Integration/Faces.lean` with explicit face, edge, and vertex maps into the existing square layer. [MODEL]
2. Add `F1Cube/Cycles/Fundamentals.lean` containing only foundational definitions and basic operations. [MODEL]
3. State boundary decomposition and lattice-refinement theorems with named falsifiers in the claim register. [MODEL]
4. Keep this ADR `Proposed` until `reports/f1_cube/0005-Faces-verify.json` exists and an adequacy review is recorded. [MEASURED]
5. Add tests for all faces, edges, vertices, metamorphic axis relabeling, and cross-plane count parity. [MEASURED]
6. Extend `scripts/honesty_audit.sh` coverage to every public theorem in the new modules. [MEASURED]
7. Keep any cycle-to-RH implication `NOT_EVALUATED`. [FRONTIER]

## Consequences

### Positive

- The cube-to-square bridge is explicit and testable.
- Fundamental cycle operations are isolated from claimed consequences.
- Metamorphic and parity tests expose basis or labeling errors early.

### Negative

- Phase 2 cannot be accepted before an attested integration report exists.
- Foundational cycle definitions require careful adequacy review.

### Neutral

- Existing square theorems remain valid and unmodified.
- The source formulation remains immutable.
- The strict axiom subset is unchanged.

## Verification

- `lake build F1Cube` succeeds including integration and cycle modules.
- `reports/f1_cube/0005-Faces-verify.json` records audited axioms for all public declarations.
- Boundary and metamorphic tests pass on a clean checkout.
- Theorem-list diff matches `scripts/audit_axioms.lean` after extension.
- ADR conformance checker exits 0.

## Promotion Criteria

1. Kernel-attested integration report exists at `reports/f1_cube/0005-Faces-verify.json`.
2. Adequacy review confirms the face lattice refines the square structure as intended.
3. No new axiom appears in `#print axioms` output.
4. All boundary, metamorphic, and parity tests pass.

### Acceptance clause — scaffold, not geometry (effective only upon promotion)

Acceptance of ADR-0005 accepts the scaffold, not the geometry. A phase-gate reading of "P2 math 3/3" means **three scoped scaffold artifacts** (face data, cycle foundations, and their adequacy review), not that the cube is formalized. The following are P2-exit non-claims:

1. No cone/fan incidence, normal-fan universal property, or scheme-theoretic face is formalized; boundary decomposition is not proved as a geometric theorem.
2. No refinement relation between the cube face lattice and the square structure is stated or proved.
3. `F1Cycle` records integer support only; higher-cycle and motive semantics are not formalized in P2.
4. The metamorphic tests validate data-level relabeling and parity only, not geometric invariance; no cycle-to-RH implication is asserted and `F1C-007` remains `NOT_EVALUATED`.

These non-claims are binding on acceptance: passing tests or an axiom-clean attestation never converts them into claims.

### P3 entry conditions (binding)

P3 begins when the four P2-exit gaps are **closed as completion criteria**, not merely described. A named gap-closure review must record each numbered condition below, name a registered reviewer, carry a date, and be signed:

1. **GAP-1 — lattice refinement:** a refinement theorem between the cube face lattice and the square structure is proven and attested.
2. **GAP-2 — geometric boundary decomposition:** boundary decomposition is proven as a geometric theorem, not only checked over finite scaffolding data.
3. **GAP-3 — fan/cone interface:** the fan/cone incidence and normal-fan universal property, including the scheme-theoretic face scope, are **stated**; their proof may land in P3.
4. **GAP-4 — motive scope:** motive semantics are explicitly recorded as out of scope, with `F1Cycle` retained as integer support only and metamorphic tests explicitly not counted as geometric invariance.

`F1C-004` and `F1C-005` remain `NOT_EVALUATED` until all four conditions are met. The claim-register schema enforces that evidence links, an attestation, or a reviewer alone cannot promote them without a `gap_closure` record naming `GAP-1` through `GAP-4`. Acceptance of ADR-0005 authorizes the P2 scaffold only; it does not authorize P3 entry by itself.

## Links

- Source plan: [`docs/PLAN-F1-CUBE-PRODUCTION-GRADE.md`](../PLAN-F1-CUBE-PRODUCTION-GRADE.md)
- Source formulation: [`docs/F1 Cube Formulation.txt`](<../F1%20Cube%20Formulation.txt>)
- Prerequisite: [`ADR-0004`](ADR-0004-adopt-dual-arithmetic-toric-formulation.md)
- Claim discipline: [`ADR-0002`](ADR-0002-adopt-claim-discipline-and-phase-gates.md)
- Phase gates: [`_governance/gates.md`](_governance/gates.md)

## Supersedes / Superseded by

- Supersedes: none
- Superseded by: none
