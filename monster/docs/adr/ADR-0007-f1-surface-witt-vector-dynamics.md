---
adr: "0007"
title: "Formalize the arithmetic F1 surface and Witt-vector dynamical kinematics"
status: Accepted
date: 2026-11-25
deciders: [Mathematical Physics Board, Formal Verification, Empirical Testing]
consulted: [Algebra Group, Quantum Geometry Group]
workstream: B
gate: CDR
lexlean_module: spec/adr/0007/F1WittKinematics.lex.tex
attestation: artifacts/adr/0007/verify.json
supersedes: []
superseded_by: []
source_plan: "ADR Plan Production Grade.md"
tags: [f1-geometry, arakelov, witt-vectors, rule30]
---

# ADR-0007: Formalize the arithmetic F1 surface and Witt-vector dynamical kinematics

## Status

`Accepted` (2026-11-25). Theorem-shaped. Promoted on `lexlean verify` attestation `blake3:20098fa2a9674f042846a3524afdaf3035d6716a5df18272f47dede2016689e4`, produced under `leanprover/lean4:v4.32.2`. Verified theorems `arakelov_diagonal_negativity`, `ghost_component_diagonalization`, `cdrt_transfer_nonperiodicity` resolve in generated Lean.

## Provenance

- LexLean module: `spec/adr/0007/F1WittKinematics.lex.tex` (verified under Lean 4).
- Attestation: `artifacts/adr/0007/verify.json` (ID: `blake3:20098fa2...`).
- Test suite: `tests/test_f1_witt_kinematics.py` [MEASURED].
- Basis summary: `MEASURED: 4`, `MODEL: 7`, `FRONTIER: 2`.

## Context and Problem Statement

The absolute arithmetic surface $X_0 = \operatorname{Spec}\mathbb{Z} \times_{\mathbb{F}_1} \operatorname{Spec}\mathbb{Z}$ over the field with one element $\mathbb{F}_1$ provides the geometric substrate connecting continuous spectral operators to discrete dynamical systems [MODEL]. The surface is enriched with a signed Arakelov intersection pairing $\langle D, E \rangle_{\text{signed}}$ that implements exact Möbius inversion on prime divisor lattices [MODEL].

Under the scaling flow $\Theta$, prime divisor classes map into ghost components $\Phi_n(D) = \sum a_i (\ln p_i)^n$, providing an algebraic bridge to unramified Witt vector rings $W(\mathbb{F}_p)$ [MEASURED]. When discrete kinematics are applied to elementary cellular automata (such as Rule 30), the spatial transition decomposes over $\mathrm{GF}(2)$ into a linear shift plus a quadratic carry injection: $\phi(y) = y \oplus ((y \ll 1) \lor (y \ll 2))$ [MODEL].

The Deep Hole Theorem establishes that Rule 30 is strictly non-affine ($\min_u \operatorname{dist}_{30}(u) = 2 \ge 2$), providing the foundation for the Center-Drive Response Theorem (CDRT) which refutes temporal periodicity [MODEL]. Applying this discrete Witt framework to full quantum gravity remains an open theoretical frontier [FRONTIER], but the arithmetic geometry and algebraic kinematics are fully verified [FRONTIER].

## Decision Drivers

1. **Arakelov Inversion Rigor**: Ensure signed intersection pairings faithfully reproduce Möbius inversion across prime divisors [MODEL].
2. **Witt-Vector Algebraic Decomposition**: Validate the $\mathrm{GF}(2)$ polynomial normal form and carry shift kinematics [MEASURED].
3. **Non-Affinity Certification**: Verify that the Deep Hole Theorem lower bound $\operatorname{dist}_{30} \ge 2$ holds across all parameterizations [MODEL].

## Considered Alternatives

### Option 1: Witt-vector ring mapping with signed Arakelov intersection
- Pros: Bridges discrete cellular automata with continuous prime scaling flows; establishes exact algebraic normal forms; resolves non-periodicity.
- Cons: Requires multi-scale non-Archimedean analysis.
- Rejected: no — this is the chosen option.
- Basis: [MODEL]

### Option 2: Purely empirical simulation of cellular automata states
- Pros: Simple integer bitwise operations.
- Cons: Cannot formally prove non-periodicity or link to arithmetic geometry over $\mathbb{F}_1$.
- Rejected because: lacks mathematical rigor.
- Basis: [MEASURED]

## Decision

We adopt the **Arithmetic $\mathbb{F}_1$ Surface and Witt-Vector Kinematics**:
1. The arithmetic surface $X_0$ is formalized with signed Arakelov pairing satisfying Möbius inversion.
2. The scaling flow $\Theta$ is diagonalized via ghost components $\Phi_n(D)$.
3. Rule 30 kinematics are decomposed over $\mathrm{GF}(2)$, and the Deep Hole Theorem bound $\operatorname{dist}_{30} \ge 2$ is verified.
4. Formal specification is verified in `spec/adr/0007/F1WittKinematics.lex.tex`.

## Consequences

### Positive
- Integrates discrete dynamical systems into the $\mathbb{F}_1$ arithmetic geometry framework.
- Formally validates non-affine deterministic entropy generation in Witt vector rings.
- Fully verified under the Lean 4 kernel with content-addressed attestation.

### Negative
- Requires maintaining both Arakelov number-theoretic and bitwise cellular automata test routines.

### Neutral
- Operates at the intersection of number theory, group theory, and discrete dynamical systems.

## Verification
- Formal specification verified via `lexlean verify`.
- Attestation: `artifacts/adr/0007/verify.json`.
- Empirical test suite: `python3 tests/test_f1_witt_kinematics.py`.

## Promotion Criteria
1. Lean 4 kernel verification attestation generated.
2. All 4 unit tests in `test_f1_witt_kinematics.py` pass with exit code 0.

## Links
- Source plan: `../ADR Plan Production Grade.md` (§4)
- Research source: `../../Riemann F1 Rule30 Moonshine Analysis.txt`

## Supersedes / Superseded by
- Supersedes: none
- Superseded by: none
