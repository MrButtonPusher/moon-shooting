---
adr: "0008"
title: "Amend ADR-0006 to name governance and trust wiring in scope"
status: Accepted
date: 2026-11-28
deciders: [Formal Verification, Empirical Testing, Release Engineering]
consulted: [Mathematical Board, Lean Toolchain Group, Independent Auditor]
workstream: F1-Cube
gate: P3
lexlean_module: none
attestation: none
supersedes: []
superseded_by: []
source_plan: "docs/PLAN-F1-CUBE-PRODUCTION-GRADE.md"
tags: [f1-cube, phase-3, governance, amendment]
---

# ADR-0008: Amend ADR-0006 to name governance and trust wiring in scope

## Status

`Accepted` (2026-11-28). Non-theorem governance amendment to ADR-0006. ADR-0006 remains Accepted and is not superseded. Basis summary: `MEASURED: 1`, `MODEL: 2`, `FRONTIER: 0`.

## Provenance

- LexLean module: `none` (governance scope, not a mathematical result).
- Attestation: `none`.
- Test suite: `tests/governance/`, `docs/adr/_governance/check_adr_log.py`.
- Basis summary: `MEASURED: 1`, `MODEL: 2`, `FRONTIER: 0`.

## Context and Problem Statement

ADR-0006 was accepted before the later governance artifacts existed. It authorizes a class of dual-layer CI, axiom hygiene, and testing wiring, but its text does not enumerate policy documents, audit scripts, reviewer registries, or claim-register schemas. Claiming that those artifacts are "implementation under ADR-0006" is correct in spirit but not citable in letter.

The amendment must not edit ADR-0006's accepted body. Accepted bodies are hash-locked, and corrections require a new sequentially numbered ADR.

The scope question is governance-only. It does not accept ADR-0004 or ADR-0005, does not promote any F1Cube claim, and does not touch the Riemann Hypothesis bridge.

## Decision Drivers

1. Cite the authorization for governance wiring before the ADR-0004/0005 acceptance vote.
2. Preserve the append-only rule for accepted ADR bodies.
3. Keep trust-set and policy changes inside the same pinning and review discipline as proof tooling.
4. Make strict-gate semantics explicit so acceptance of P1/P2 does not leave P3/P4 looking non-compliant.

## Considered Alternatives

### Option 1: Edit ADR-0006 in place

- Pros: one document contains the whole scope.
- Cons: breaks the accepted-body hash and the append-only rule.
- Rejected because: accepted ADR bodies are immutable by ADR-0001.
- Basis: [MEASURED]

### Option 2: Add a sequentially numbered scope amendment

- Pros: preserves ADR-0006, creates a citable scope clause, and keeps the audit trail append-only.
- Cons: adds one more ADR to the index.
- Rejected: no — this is the chosen option.
- Basis: [MODEL]

### Option 3: Leave the scope asserted in contributor documentation only

- Pros: no new ADR.
- Cons: the vote would rest on an uncited governance claim.
- Rejected because: the acceptance vote must not depend on an unchecked authorization assertion.
- Basis: [MODEL]

## Decision

ADR-0006's accepted decision is amended, without superseding it, to explicitly include the following governance and trust wiring within its scope:

1. the versioned axiom and smuggling-marker policy `FORBIDDEN_AXIOMS.md`, including its enumerated `propext`-only theorem allowlist and explicit `Quot.sound` baseline;
2. the audit and policy scripts `scripts/honesty_audit.sh`, `scripts/check_forbidden_markers.py`, and `scripts/check_propext_scope.py`;
3. the reviewer trust registry `REVIEWERS.md`, its public-key bundle `governance/reviewer-keys.asc`, and the signed gate-closure tag chain checker `scripts/check_gate_tag_chain.py`;
4. the governance documents `docs/adr/_governance/branch-protection.md`, `docs/adr/_governance/claim-register-schema.md`, `docs/adr/_governance/voting.md`, and the fail-closed GPG semantics of `docs/adr/_governance/check_adr_log.py`;
5. deterministic artifact regeneration, the generated-path-scoped drift check, and the rule that `--strict` blocks only governance-blocked gates while treating `OPEN` as an explicit warning;
6. the acceptance-language additions in ADR-0004 and ADR-0005, solely as governance text stating non-claims, entry conditions, and the re-scope subject for a separate vote.

This amendment authorizes wiring only. It does not accept ADR-0004 or ADR-0005, does not close P1/P2, does not promote `F1C-004` or `F1C-005`, and does not evaluate the RH bridge.

## Consequences

### Positive

- The pre-vote governance state has a citable ADR rather than a contributor-facing assertion.
- Trust-set and policy artifacts are covered by the same `tools.lock` discipline as audit tooling.
- `--strict` remains meaningful after P1/P2 acceptance because P3/P4 `OPEN` states warn instead of blocking.

### Negative

- The decision log gains an amendment that is procedural rather than mathematical.
- Every new governance artifact now requires the same pinning and review work as proof tooling.

### Neutral

- No theorem is accepted by this amendment.
- The axiom subset `{propext, Quot.sound}` is unchanged.
- The RH bridge remains `NOT_EVALUATED`.

## Verification

- `python3 docs/adr/_governance/check_adr_log.py` exits 0 with this ADR Accepted and hash-locked.
- `python3 docs/adr/_governance/check_tools_lock.py` verifies the policy, scripts, registry, key bundle, and voting procedure digests.
- `python3 docs/adr/_governance/check_phase_gates.py --strict` exits 0 when P1/P2 are accepted and P3/P4 are `OPEN`.
- `tests/governance/` proves fail-closed GPG, strict `OPEN` semantics, signed-tag ancestry, and deterministic bootstrap behavior.

## Promotion Criteria

1. This non-theorem ADR is Accepted and entered in `accepted_hashes.json` in the same commit as the wiring it authorizes.
2. All newly scoped governance artifacts are pinned in `tools.lock`.
3. The signed gate-tag chain verifies against `REVIEWERS.md`.

## Links

- Amended decision: [`ADR-0006`](ADR-0006-adopt-sorry-free-dual-layer-ci.md)
- Source plan: [`docs/PLAN-F1-CUBE-PRODUCTION-GRADE.md`](../PLAN-F1-CUBE-PRODUCTION-GRADE.md)
- Source formulation: [`docs/F1 Cube Formulation.txt`](<../F1%20Cube%20Formulation.txt>)
- Voting procedure: [`_governance/voting.md`](_governance/voting.md)
- Reviewer registry: [`REVIEWERS.md`](../../REVIEWERS.md)

## Supersedes / Superseded by

- Supersedes: none (amends ADR-0006 without superseding it)
- Superseded by: none
