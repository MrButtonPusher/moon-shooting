---
adr: "0010"
title: "Adopt Rust/Kani bounded model checking for concrete algebraic operators and tensor kernels"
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
tags: [rust, kani, model-checking, bounded-verification, formal-harness]
---

# ADR-0010: Adopt Rust/Kani bounded model checking for concrete algebraic operators and tensor kernels

## Status

`Accepted` (2026-11-25). Concrete implementation and bounded formal verification decision. Non-theorem ADR.

## Provenance

- LexLean module: `none` (concrete model checker harness).
- Attestation: `none`.
- Test suite: `crates/monster-kernel` and `cargo kani` [MEASURED].
- Basis summary: `MEASURED: 5`, `MODEL: 4`, `FRONTIER: 1`.

## Context and Problem Statement

The dual-plane architecture established in [ADR-0002](ADR-0002-dual-plane-architecture.md) couples infinite-dimensional formal theorems in Lean 4 with empirical mathematical test suites in Python [MODEL]. However, production systems executing the 2B-gate intertwiner ($\dim = 98,304 \to 196,884$), GF(2) Rule 30 Boolean ANF polynomial evaluation, and signed Arakelov Möbius inversions over Witt rings require concrete machine-level realization [MEASURED].

Pure theorem provers do not evaluate compiled machine representations, and Python empirical assertions only test sampled inputs without exhaustive state space exploration [MODEL]. We require an intermediate formal verification plane capable of exhaustively proving absence of panics, absence of arithmetic overflow, slice memory safety, and bounded algebraic contracts across all possible machine inputs [FRONTIER].

## Decision Drivers

1. **Exhaustive Input Exploration**: Formally prove properties across all bounded inputs rather than heuristic sampling points [MEASURED].
2. **Machine-Level Safety**: Guarantee zero undefined behavior, zero slice out-of-bounds panics, and zero integer overflow in high-dimensional tensor indexing [MEASURED].
3. **Tri-Plane Synthesis**: Establish a unified verification chain connecting Lean 4 abstract proofs, Kani SAT/SMT bounded proofs, and Python stress benchmarks [MODEL].

## Considered Alternatives

### Option 1: Rust implementation with Kani Bounded Model Checking (CBMC SAT/SMT)
- Pros: Compiles to native bare-metal code; verified by AWS Kani model checker; guarantees safety and bounded contract compliance across 100% of bounded input states.
- Cons: Requires maintaining a Rust workspace crate and writing bounded proof harnesses.
- Rejected: no — this is the chosen option.
- Basis: [MODEL]

### Option 2: Python test suite with property-based testing (Hypothesis)
- Pros: Fast to prototype inside existing test directory.
- Cons: Heuristic fuzzing only; cannot mathematically prove absence of panics or contract violations; high execution overhead for large state dimensions.
- Rejected because: does not satisfy formal mathematical verification rigor for compiled kernels.
- Basis: [MEASURED]

## Decision

We adopt **Rust and the Kani Bounded Model Checker** to form the Tri-Plane Verification Architecture:
1. Establish the `crates/monster-kernel` workspace crate implementing the discrete algebraic operators: `bridge`, `decomposition`, `resonance`, and `witt`.
2. Implement 5 dedicated Kani proof harnesses (`#[kani::proof]`):
   - `proof_conway_intertwiner_bounds`: Proof of dimension validity and projection slice bounds.
   - `proof_idempotent_projector_completeness`: Proof of overflow-free coordinate summation and completeness.
   - `proof_rule30_anf_deep_hole_non_affinity`: Exhaustive proof that Rule 30 ANF satisfies $\operatorname{dist}_{30}(f, \operatorname{Aff}) \ge 2$ across all affine functions over $\mathbb{F}_2$.
   - `proof_arakelov_mobius_inversion`: Proof of exact ghost component recovery under signed Arakelov Möbius inversion.
   - `proof_e8_resonance_adjacency_symmetry`: Proof of undirected adjacency symmetry and loop-free structure.
3. Integrate Rust testing and Kani bounded checking as Suite TS-10 in the automated verification runner `run_tests.py` and CI/CD workflow.

## Consequences

### Positive
- Formal, mathematical proof of bit-exact safety and bounded invariant correctness at machine compile time.
- Elimination of integer overflow and panic vulnerabilities in large tensor index arithmetic.
- Seamless bridge between Lean 4 abstract specifications and high-speed execution engines.

### Negative
- Adds Rust toolchain (`cargo`, `rustc`, `cargo-kani`, `cbmc`) to verification prerequisites.
- SAT/SMT model unrolling requires careful loop bounding (`#[kani::unwind]`) to prevent solver timeout.

### Neutral
- Python test harness remains the orchestrator for high-level stress benchmarks and CI report generation.

## Verification

Verification is performed via standard Cargo test and Kani bounded model checking:
```bash
# Execute unit and property tests:
cargo test --manifest-path crates/monster-kernel/Cargo.toml

# Execute formal bounded model checking proofs:
cargo kani --manifest-path crates/monster-kernel/Cargo.toml

# Execute integrated 10-suite runner:
python3 run_tests.py
```

## Promotion Criteria

1. 100% of Kani proof harnesses pass with SAT solver verification status `VERIFICATION:- SUCCESSFUL`.
2. Zero memory safety violations or CBMC assertion failures under bounded unwinding.
3. Automated integration into `run_tests.py` as Suite TS-10 with report generation.

## Links

- Source plan: [`../ADR Plan Production Grade.md`](<../ADR Plan Production Grade.md>)
- Detailed engineering plan: [`../PLAN-rust-kani-model-checker-harness.md`](<../PLAN-rust-kani-model-checker-harness.md>)
- Foundational architecture: [ADR-0002](ADR-0002-dual-plane-architecture.md)
- Test harness architecture: [ADR-0008](ADR-0008-production-test-harness-benchmarks-ci-cd.md)

## Supersedes / Superseded by

- Supersedes: none
- Superseded by: none
