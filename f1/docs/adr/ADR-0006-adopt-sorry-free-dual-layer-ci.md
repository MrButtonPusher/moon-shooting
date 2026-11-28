---
adr: "0006"
title: "Adopt sorry-free dual-layer CI and comprehensive testing for production hardening"
status: Accepted
date: 2026-11-28
deciders: [Formal Verification, Empirical Testing, Release Engineering]
consulted: [Mathematical Board, Lean Toolchain Group]
workstream: F1-Cube
gate: P3
lexlean_module: none
attestation: none
supersedes: []
superseded_by: []
source_plan: "docs/PLAN-F1-CUBE-PRODUCTION-GRADE.md"
tags: [f1-cube, phase-3, ci-cd, sorry-free, testing]
---

# ADR-0006: Adopt sorry-free dual-layer CI and comprehensive testing for production hardening

## Status

`Accepted` (2026-11-28). Phase 3 engineering decision. Non-theorem ADR. Basis summary: `MEASURED: 12`, `MODEL: 9`, `FRONTIER: 1`.

## Provenance

- LexLean module: `none` (delivery gates and test policy).
- Attestation: `none`.
- Test suite: `.github/workflows/ci.yml`, `scripts/honesty_audit.sh`, `run_tests.py`, `tests/f1_cube/`.
- Basis summary: `MEASURED: 12`, `MODEL: 9`, `FRONTIER: 1`.

## Context and Problem Statement

Phase 3 of the source formulation calls for a fast local layer and a comprehensive cloud layer. [MEASURED]

The repository already has `scripts/honesty_audit.sh`, which builds the library, checks theorem coverage, and rejects `sorryAx`, `Lean.ofReduceBool`, and `trustCompiler` through `#print axioms`. [MEASURED]

The existing CI workflow runs the build and honesty audit on push and pull requests. [MEASURED]

The source formulation permits a sorry-first drafting workflow but requires zero `sorry` before merge; the gate must enforce that boundary rather than trust intent. [MODEL]

A test suite based only on compilation cannot detect malformed face lattices, false equivalences, or axiom regressions. [MODEL]

This ADR governs process; it proves no mathematical theorem. [MODEL]

## Decision Drivers

1. **Fast feedback**: trivial errors must be caught before commit [MEASURED].
2. **Comprehensive verification**: every push and pull request must run the full pipeline [MEASURED].
3. **Sorry-free production**: unproved assertions cannot enter the main branch [MODEL].
4. **Coverage**: all core modules need explicit test obligations [MODEL].
5. **No axiom weakening**: the stricter repository subset is authoritative [MEASURED].

## Considered Alternatives

### Option 1: Dual-layer CI with an authoritative honesty gate
- Pros: fast local loop plus fail-closed cloud verification.
- Cons: more workflow and hook maintenance.
- Rejected: no — this is the chosen option.
- Basis: [MEASURED]

### Option 2: Full pipeline only in cloud CI
- Pros: simpler local setup.
- Cons: slow feedback and more rejected commits.
- Rejected because: it discards the source formulation's fast-feedback requirement.
- Basis: [MODEL]

### Option 3: Textual grep for `sorry` instead of `#print axioms`
- Pros: trivial to implement.
- Cons: false positives on docstrings and cannot detect stray axioms.
- Rejected because: `#print axioms` is the authoritative check.
- Basis: [MEASURED]

## Decision

We adopt production hardening with two verification layers. [MODEL]

1. Keep pre-commit checks under 30 seconds: formatting, lint, ADR conformance, claim-register schema, and fast unit tests. [MEASURED]
2. Require cloud CI on every push and pull request: full `lake build`, honesty audit, blueprint link check, all tests, theorem-list diff, and docs build. [MEASURED]
3. Enforce zero `sorry`, `native_decide`, `trustCompiler`, and stray axioms in `F1Square/` and `F1Cube/`. [MEASURED]
4. Add unit, property, integration, and metamorphic tests for all core modules. [MODEL]
5. Pin Python and action versions and record environment facts in generated reports. [MEASURED]
6. Block merge when governance, build, axiom, or coverage gates fail. [MODEL]
7. Keep frontier numerical checks advisory until a threshold is accepted; finite agreement never proves RH. [FRONTIER]

## Consequences

### Positive

- Authors get fast local feedback while main stays fully verified.
- Axiom regressions and un-audited theorems fail CI deterministically.
- Test obligations are explicit for arithmetic, toric, and integration modules.

### Negative

- More CI jobs and a maintained hook increase operational cost.
- Early Phase 1–2 work cannot merge until the full gate is green.

### Neutral

- The existing axiom subset `{propext, Quot.sound}` remains unchanged.
- No existing proof is rewritten.
- No mathematical result is accepted by this ADR.

## Verification

- `.github/workflows/ci.yml` runs the complete required job set.
- `bash scripts/honesty_audit.sh` exits 0 with coverage of all public theorems.
- Pre-commit runtime is measured and stays under 30 seconds.
- Generated test reports are paired Markdown/JSON with timestamped copies.
- ADR conformance checker exits 0.

## Promotion Criteria

1. Required checks are enabled and green on a clean checkout.
2. Honesty audit covers `F1Cube/` public declarations.
3. Fast hook runtime target is documented and met.
4. Coverage threshold is defined in the claim register or test report.

## Links

- Source plan: [`docs/PLAN-F1-CUBE-PRODUCTION-GRADE.md`](../PLAN-F1-CUBE-PRODUCTION-GRADE.md)
- Source formulation: [`docs/F1 Cube Formulation.txt`](<../F1%20Cube%20Formulation.txt>)
- Phase gates: [`_governance/gates.md`](_governance/gates.md)
- RAID register: [`_governance/RAID.md`](_governance/RAID.md)
- Honesty audit: [`scripts/honesty_audit.sh`](../../scripts/honesty_audit.sh)

## Supersedes / Superseded by

- Supersedes: none
- Superseded by: none
