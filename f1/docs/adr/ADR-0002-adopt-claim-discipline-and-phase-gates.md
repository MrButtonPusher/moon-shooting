---
adr: "0002"
title: "Adopt claim discipline and phase gates for the F1-cube"
status: Accepted
date: 2026-11-28
deciders: [Mathematical Board, Formal Verification, Empirical Testing]
consulted: [Geometry Group, Release Engineering]
workstream: F1-Cube
gate: PDR
lexlean_module: none
attestation: none
supersedes: []
superseded_by: []
source_plan: "docs/PLAN-F1-CUBE-PRODUCTION-GRADE.md"
tags: [f1-cube, claims, phase-gates, rh-open]
---

# ADR-0002: Adopt claim discipline and phase gates for the F1-cube

## Status

`Accepted` (2026-11-28). Governance and epistemic policy decision. Non-theorem ADR. Basis summary: `MEASURED: 5`, `MODEL: 9`, `FRONTIER: 3`.

## Provenance

- LexLean module: `none` (claim governance).
- Attestation: `none`.
- Test suite: `docs/adr/_governance/check_adr_log.py`, `reports/f1_cube_claim_register.json`.
- Basis summary: `MEASURED: 5`, `MODEL: 9`, `FRONTIER: 3`.

## Context and Problem Statement

The F₁-cube programme extends an area where the repository explicitly keeps `hodgeIndexHolds` and `liPositivityHolds` at `none` because they encode RH. [MEASURED]

The source formulation contains completion criteria such as equivalence and boundary decomposition that are aspirations until formally proved. [MODEL]

An extension into three dimensions increases the risk that a planned equivalence or finite test is reported as an established result. [FRONTIER]

The existing repository convention `universallyValid := none` versus `some true` provides a proven pattern for honest status. [MEASURED]

## Decision Drivers

1. **Preserve the RH bright line**: no claim may imply RH is proved [MODEL].
2. **Make status machine-readable**: claim records must expose basis, status, ADR, module, tests, and attestation [MEASURED].
3. **Gate each phase**: mathematical and software criteria must close together [MODEL].
4. **Record falsifiers**: frontier claims need explicit refutation conditions [FRONTIER].

## Considered Alternatives

### Option 1: Claim register plus P0–P4 phase gates
- Pros: explicit status, auditable transitions, direct mapping to ADRs.
- Cons: requires maintaining structured metadata.
- Rejected: no — this is the chosen option.
- Basis: [MODEL]

### Option 2: Prose-only status statements in the README
- Pros: easy to write.
- Cons: ambiguous status and no machine enforcement.
- Rejected because: it permits drift and overclaiming.
- Basis: [MEASURED]

### Option 3: Treat every phase deliverable as accepted when code exists
- Pros: faster apparent progress.
- Cons: conflates compilation with theorem adequacy and proof.
- Rejected because: it breaks the repository's honesty discipline.
- Basis: [MODEL]

## Decision

We adopt the claim taxonomy and phase gates in the source plan. [MODEL]

1. Maintain `reports/f1_cube_claim_register.json` with IDs `F1C-001` through `F1C-007`. [MEASURED]
2. Use status values `NOT_EVALUATED`, `PROVED`, `TESTED`, `OPEN`, and `RETRACTED`; promotion requires linked evidence. [MODEL]
3. Keep every RH implication at `NOT_EVALUATED` until a separate audited proof is supplied. [FRONTIER]
4. Require mathematical and software criteria to close together at P0–P4. [MODEL]
5. Require an adequacy review for any theorem promoted from a blueprint intention. [MODEL]

## Consequences

### Positive

- Researchers and CI can query current claim status.
- Open equivalences remain visible instead of becoming implicit assumptions.
- RH boundaries are preserved when the geometry grows to three dimensions.

### Negative

- Claim metadata must be updated with each proof or test change.
- Some desirable acceptance shortcuts are blocked.

### Neutral

- Existing `F1Square` results and status fields are not changed.
- No new mathematical claim is created by this ADR.

## Verification

- Claim register parses as JSON and every claim has an ADR link.
- Phase-gate table in `_governance/gates.md` matches ADR phases.
- ADR conformance checker passes.

## Promotion Criteria

1. Claim register exists with initial `NOT_EVALUATED` entries.
2. Phase gates are recorded and linked.
3. RH bridge is explicitly `NOT_EVALUATED`.

## Links

- Source plan: [`docs/PLAN-F1-CUBE-PRODUCTION-GRADE.md`](../PLAN-F1-CUBE-PRODUCTION-GRADE.md)
- Provenance taxonomy: [`_governance/provenance.md`](_governance/provenance.md)
- Phase gates: [`_governance/gates.md`](_governance/gates.md)
- RAID register: [`_governance/RAID.md`](_governance/RAID.md)

## Supersedes / Superseded by

- Supersedes: none
- Superseded by: none
