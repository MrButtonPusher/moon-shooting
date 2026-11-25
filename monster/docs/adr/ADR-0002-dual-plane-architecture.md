---
adr: "0002"
title: "Adopt dual-plane architecture: formal specification and empirical test harness"
status: Accepted
date: 2026-11-25
deciders: [Mathematical Physics Board, Formal Verification, Empirical Testing]
consulted: [Algebra Group, Quantum Geometry Group]
workstream: A
gate: PDR
lexlean_module: none
attestation: none
supersedes: []
superseded_by: []
source_plan: "ADR Plan Production Grade.md"
tags: [architecture, verification, test-harness]
---

# ADR-0002: Adopt dual-plane architecture: formal specification and empirical test harness

## Status

`Accepted` (2026-11-25). Foundational architectural decision. Non-theorem ADR.

## Provenance

- LexLean module: `none` (architecture specification).
- Attestation: `none`.
- Test suite: `run_tests.py` [MEASURED].
- Basis summary: `MEASURED: 4`, `MODEL: 4`, `FRONTIER: 1`.

## Context and Problem Statement

The mathematical structures of Monstrous Moonshine and the Conway group involve both infinite-dimensional abstract vertex operator algebras ($V^\natural$) and massive finite representation spaces ($W_{\text{class}}$ with dimension 98,304) [MODEL]. Neither pure interactive theorem proving nor numerical simulation alone is sufficient: theorem provers struggle with large-scale linear algebra operations, while numerical code cannot guarantee the absence of logical gaps or unstated assumptions [MEASURED].

A unified system requires a formal separation of concerns between logical formal specification and empirical numerical testing [MODEL].

## Decision Drivers

1. **Separation of Concerns**: Formalize structural theorems in Lean 4 while validating concrete dimensions and matrix invariants in Python [MODEL].
2. **Execution Efficiency**: Provide rapid empirical feedback during algorithm design without waiting for formal theorem elaboration [MEASURED].
3. **Rigorous Attestation**: Ensure formal mathematical specifications are kernel-checked and emit content-addressed cryptographic attestations [FRONTIER].

## Considered Alternatives

### Option 1: Dual-plane architecture (LexLean formal specification + Python test harness)
- Pros: Combines machine-checked deductive proof with fast numerical stress testing; clean decoupling of specification and computation.
- Cons: Requires maintaining two parallel representations of key definitions.
- Rejected: no — this is the chosen option.
- Basis: [MODEL]

### Option 2: Pure formal verification (Lean 4 only)
- Pros: Complete theoretical purity.
- Cons: Impractical to execute numerical stress benchmarks or high-dimensional matrix evaluations inside the Lean kernel.
- Rejected because: blocks empirical performance profiling.
- Basis: [MEASURED]

## Decision

We adopt the **Dual-Plane Architecture** for the MM-CONWAY subsystem:
1. **The Formal Specification Plane (`spec/adr/`)**:
   - Authored in LexLean (`.lex.tex`) and verified by the official Lean 4 kernel (`v4.32.2`).
   - Encodes mathematical types, operations, and theorems without axioms (`\noaxioms`).
   - Emits content-addressed kernel attestation documents (`verify.json`).
2. **The Empirical Test Plane (`tests/`, `run_tests.py`, `benchmark_monster_scaling.py`)**:
   - Implemented in Python 3.10+ and compiled native crates via PrismPM.
   - Executes numerical test suites verifying group orders, module dimensions, idempotent algebra, and cellular automata evolution.
   - Generates machine-readable results (`reports/latest_results.json`) and Markdown summaries (`reports/latest_report.md`).

## Consequences

### Positive
- Formal mathematical definitions are strictly verified and immutable.
- Empirical test runners provide instant feedback on numerical parameters and matrix dimensions.
- High confidence across both theoretical and computational layers.

### Negative
- Requires maintaining glossary entries and test functions in parallel.
- Two distinct toolchains (`lexlean` and `python3`) must be kept green.

### Neutral
- Project directories mirror the dual-plane division: `spec/` for formal specifications, `tests/` for empirical tests.

## Verification
- Formal Plane: `lexlean lock && lexlean check && lexlean verify`.
- Empirical Plane: `python3 run_tests.py` and `python3 benchmark_monster_scaling.py`.
- Unified Runner: `./run-tests.sh`.

## Promotion Criteria
1. `lexlean check` succeeds across all active modules.
2. `run_tests.py` passes 100% of test assertions.

## Links
- Source plan: `../ADR Plan Production Grade.md` (§2)
- Research source: `../../Conway–Monster Bridge.md`

## Supersedes / Superseded by
- Supersedes: none
- Superseded by: none
