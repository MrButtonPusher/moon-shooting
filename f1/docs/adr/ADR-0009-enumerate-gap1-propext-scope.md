---
adr: "0009"
title: "Enumerate the GAP-1 propext-only theorems in the axiom policy"
status: Accepted
date: 2026-11-28
deciders: [Formal Verification, Mathematical Board, Independent Auditor]
consulted: [Lean Toolchain Group, Empirical Testing]
workstream: F1-Cube
gate: P3
lexlean_module: none
attestation: none
supersedes: []
superseded_by: []
source_plan: "docs/PLAN-F1-CUBE-PRODUCTION-GRADE.md"
tags: [f1-cube, phase-3, axiom-policy, gap-1]
---

# ADR-0009: Enumerate the GAP-1 propext-only theorems in the axiom policy

## Status

`Accepted` (2026-11-28). Non-theorem axiom-policy amendment. It changes no accepted mathematical body, promotes no claim, and does not enter P3. Basis summary: `MEASURED: 3`, `MODEL: 4`, `FRONTIER: 0`.

## Provenance

- LexLean module: `none` (policy change only; the GAP-1 theorem is audited separately).
- Attestation: `none`. The GAP-1 attestation is `reports/f1_cube/GAP-1-refinement-verify.json`.
- Test suite: `scripts/check_propext_scope.py`, `scripts/honesty_audit.sh`.
- Basis summary: `MEASURED: 3`, `MODEL: 4`, `FRONTIER: 0`.

## Context and Problem Statement

The kernel audit of the GAP-1 refinement module reports four theorems whose only axiom is `[propext]`: `cubeLe_antisymm`, `squareLe_antisymm`, `projection_rank_monotone`, and `f1c_face_lattice_refines_square`. [MEASURED]

`FORBIDDEN_AXIOMS.md §6` permits `[propext]`-only declarations only by exact fully-qualified theorem name. Adding names is a reviewed policy change under §5, not a convenience edit to silence a checker. [MEASURED]

The global subset `{propext, Quot.sound}` is unchanged: `propext` was already baseline-allowed, and no `Classical.choice`, `sorryAx`, `Lean.ofReduceBool`, or custom axiom is introduced. [MODEL]

Without a new ADR, the four names cannot be added without breaking the append-only and change-control rules that bind the accepted ADR set. [MODEL]

## Decision Drivers

1. Keep the theorem-name allowlist authoritative and complete after GAP-1.
2. Preserve the append-only rule by using a new sequentially numbered ADR.
3. Make the policy version and `tools.lock` digest change in the same commit.
4. Avoid weakening the axiom subset or promoting any F1Cube claim.

## Considered Alternatives

### Option 1: Add the four names directly to §6

- Pros: smallest diff.
- Cons: bypasses the §5 change-control rule and the ADR acceptance quorum.
- Rejected because: the allowlist is a pinned governance artifact, not an editable local config.
- Basis: [MEASURED]

### Option 2: Weaken the check to permit the whole refinement namespace

- Pros: no name enumeration needed.
- Cons: makes permission depend on path, which §6 explicitly forbids.
- Rejected because: it would silently widen the trust surface for future P3 work.
- Basis: [MODEL]

### Option 3: Accept a new sequentially numbered ADR enumerating the names

- Pros: append-only, signed, hash-locked, and synchronized with the lock digest.
- Cons: adds one more ADR to the decision log.
- Rejected: no — this is the chosen option.
- Basis: [MODEL]

## Decision

1. Bump `FORBIDDEN_AXIOMS.md` to policy version `1.2.0`.
2. Add exactly these fully-qualified names to §6: `UOR.Bridge.F1Cube.Refinement.cubeLe_antisymm`, `UOR.Bridge.F1Cube.Refinement.squareLe_antisymm`, `UOR.Bridge.F1Cube.Refinement.projection_rank_monotone`, and `UOR.Bridge.F1Cube.Refinement.f1c_face_lattice_refines_square`.
3. Update the §6 count and the `tools.lock` digest for the policy file in this same commit.
4. Record the acceptance in `accepted_hashes.json` and verify it from the signed tag chain.

This ADR authorizes axiom-scope bookkeeping only. It does not close GAP-1, enter P3, prove boundary decomposition, state the fan/cone universal property, define motive semantics, or evaluate any claim or the RH bridge.

## Consequences

### Positive

- The propext-scope check is authoritative again over the full audited theorem set.
- Permission stays attached to exact theorem names, as §6 requires.

### Negative

- The allowlist grows by four names and must be reviewed again if the refinement proofs change shape.

### Neutral

- No accepted ADR body is edited in place.
- No theorem, test, or attestation is accepted by this ADR.
- The RH bridge remains `NOT_EVALUATED`.

## Verification

- `bash scripts/honesty_audit.sh` passes with the enlarged allowlist.
- `python3 docs/adr/_governance/check_tools_lock.py` passes with the same-change policy digest.
- `python3 docs/adr/_governance/check_adr_log.py` exits 0 with this ADR Accepted and hash-locked.
- `python3 scripts/check_gap_closures.py` still reports all four gaps open until signed closure records exist.

## Promotion Criteria

1. This non-theorem ADR is Accepted and entered in `accepted_hashes.json` in the same commit as the policy change.
2. The policy file, audit scripts, checker, and lock digest are pinned together.
3. Both registered reviewers sign the acceptance record and the signed tag chain verifies.

## Links

- Policy: [`FORBIDDEN_AXIOMS.md`](../../FORBIDDEN_AXIOMS.md)
- Design note: [`_governance/gap-1-design.md`](_governance/gap-1-design.md)
- Source plan: [`docs/PLAN-F1-CUBE-PRODUCTION-GRADE.md`](../PLAN-F1-CUBE-PRODUCTION-GRADE.md)
- Voting procedure: [`_governance/voting.md`](_governance/voting.md)
- Reviewer registry: [`REVIEWERS.md`](../../REVIEWERS.md)

## Supersedes / Superseded by

- Supersedes: none
- Superseded by: none
