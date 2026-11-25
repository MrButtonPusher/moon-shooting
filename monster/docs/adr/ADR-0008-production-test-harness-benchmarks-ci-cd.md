---
adr: "0008"
title: "Adopt production test harness, numerical benchmarks, and CI/CD integration"
status: Accepted
date: 2026-11-25
deciders: [Mathematical Physics Board, Formal Verification, Empirical Testing]
consulted: [Algebra Group, Quantum Geometry Group]
workstream: C
gate: TRR
lexlean_module: none
attestation: none
supersedes: []
superseded_by: []
source_plan: "ADR Plan Production Grade.md"
tags: [test-harness, benchmarks, ci-cd]
---

# ADR-0008: Adopt production test harness, numerical benchmarks, and CI/CD integration

## Status

`Accepted` (2026-11-25). Infrastructure and test framework decision. Non-theorem ADR.

## Provenance

- LexLean module: `none` (test harness infrastructure).
- Attestation: `none`.
- Test suite: `run_tests.py` and `benchmark_monster_scaling.py` [MEASURED].
- Basis summary: `MEASURED: 4`, `MODEL: 4`, `FRONTIER: 1`.

## Context and Problem Statement

Production-grade mathematical physics requires automated verification that protects against numerical instability, floating-point drift, and regression across algebraic invariants [MODEL]. A continuous integration pipeline must execute all empirical unit tests, benchmark stress loads, and cryptographic ADR governance checks in a unified, deterministic environment [MEASURED].

We must formalize the production test runner, benchmark suites (`BENCH-01` to `BENCH-04`), and multi-plane shell execution [MODEL].

## Decision Drivers

1. **Deterministic Test Execution**: Ensure 100% of mathematical test assertions execute cleanly in sub-second time [MEASURED].
2. **Stress Profiling**: Profile high-dimensional tensor contractions and idempotent projections under load [MODEL].
3. **Continuous Deployment Integrity**: Prevent commits from merging unless all formal and empirical planes pass [FRONTIER].

## Considered Alternatives

### Option 1: Multi-plane runner with paired machine and human reports
- Pros: Complete coverage; emits `latest_results.json` and `latest_report.md`; automated exit code enforcement.
- Cons: Requires maintaining test scripts in Python alongside formal LexLean specifications.
- Rejected: no — this is the chosen option.
- Basis: [MODEL]

### Option 2: Ad-hoc manual verification
- Pros: Zero infrastructure setup.
- Cons: High risk of undetected regressions and undocumented breaking changes.
- Rejected because: violates production reproducibility requirements.
- Basis: [MEASURED]

## Decision

We adopt the **Production Test Harness, Benchmark Suite, and CI/CD Runner**:
1. `run_tests.py` executes 16 unit tests across 4 test suites covering ADR-0004 through ADR-0007.
2. `benchmark_monster_scaling.py` executes 4 numerical stress suites (`BENCH-01` to `BENCH-04`).
3. `run-tests.sh` unifies all 5 planes (Governance, LexLean, Unit Tests, Benchmarks, Reports).
4. Automated reports are emitted to `reports/latest_results.json` and `reports/latest_report.md`.

## Consequences

### Positive
- Instant feedback on mathematical consistency and performance bottlenecks.
- Zero silent regressions across algebraic invariants.
- Automated generation of auditable test and benchmark reports.

### Negative
- CI runs require both Python 3.10+ and the LexLean toolchain.

### Neutral
- Reports are stored in `reports/` and versioned locally.

## Verification
- Unified execution via `./run-tests.sh`.
- Test verification via `python3 run_tests.py`.
- Benchmark verification via `python3 benchmark_monster_scaling.py`.

## Promotion Criteria
1. `run_tests.py` passes 16/16 assertions with exit code 0.
2. `benchmark_monster_scaling.py` passes all 4 benchmarks.

## Links
- Source plan: `../PLAN-production-test-harness-benchmarks-ci-cd.md`
- Research source: `../../Conway–Monster Bridge.md`

## Supersedes / Superseded by
- Supersedes: none
- Superseded by: none
