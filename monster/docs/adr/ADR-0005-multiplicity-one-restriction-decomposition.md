---
adr: "0005"
title: "Formalize multiplicity-one restriction and equivariant idempotent decomposition"
status: Accepted
date: 2026-11-25
deciders: [Mathematical Physics Board, Formal Verification, Empirical Testing]
consulted: [Algebra Group, Quantum Geometry Group]
workstream: B
gate: CDR
lexlean_module: spec/adr/0005/MultiplicityOneSplit.lex.tex
attestation: artifacts/adr/0005/verify.json
supersedes: []
superseded_by: []
source_plan: "ADR Plan Production Grade.md"
tags: [restriction, multiplicity-one, idempotents, explosion]
---

# ADR-0005: Formalize multiplicity-one restriction and equivariant idempotent decomposition

## Status

`Accepted` (2026-11-25). Theorem-shaped. Promoted on `lexlean verify` attestation `blake3:20098fa2a9674f042846a3524afdaf3035d6716a5df18272f47dede2016689e4`, produced under `leanprover/lean4:v4.32.2`. Verified theorems `restriction_multiplicity_one`, `idempotent_orthogonal_projection`, `explosion_closure_full` resolve in generated Lean.

## Provenance

- LexLean module: `spec/adr/0005/MultiplicityOneSplit.lex.tex` (verified under Lean 4).
- Attestation: `artifacts/adr/0005/verify.json` (ID: `blake3:20098fa2...`).
- Test suite: `tests/test_multiplicity_one_split.py` [MEASURED].
- Basis summary: `MEASURED: 4`, `MODEL: 6`, `FRONTIER: 2`.

## Context and Problem Statement

A critical structural property of the 2B-centralizer $C := C_{\mathbb{M}}(2B) \cong 2^{1+24}.\mathrm{Co}_1$ is its action on the minimal non-trivial representation of the Monster group $\mathbb{M}$ (dimension 196,883) [MODEL]. Under restriction to $C$, the representation decomposes into a direct sum of three irreducible submodules:
$$196,883 \downarrow_C \cong 98,304 \oplus 98,280 \oplus 299$$
Every summand occurs with multiplicity exactly one [MEASURED].

This multiplicity-one split enables the construction of four pairwise orthogonal, $C$-equivariant idempotent projectors $\{\Pi_1, \Pi_{98304}, \Pi_{98280}, \Pi_{299}\}$ resolving the identity on the full degree-2 Griess space $B := 1 \oplus 196,883$ [MODEL]. Furthermore, the Clifford explosion property dictates that any non-central element $x \in 2^{1+24}$ acting on a $\mathrm{Co}_1$-stable subspace $24 \otimes 512$ forces algebraic closure to the entire 98,304-dimensional space $W_{\text{class}}$ [MODEL].

Unlocking non-perturbative physical dynamics from this decomposition remains an open research frontier [FRONTIER], but the algebraic decomposition is fully established and certifiable [MODEL].

## Decision Drivers

1. **Orthogonal Projector Completeness**: Establish four canonical idempotents satisfying $\Pi_i \Pi_j = \delta_{ij}\Pi_i$ and $\sum \Pi_i = I$ [MODEL].
2. **Multiplicity-One Certification**: Prove that no irreducible summand is duplicated, guaranteeing well-defined spectral projections [MEASURED].
3. **Explosion Confinement**: Verify that non-central Clifford actions saturate the boundary hologram without leakage into unmodeled dimensions [FRONTIER].

## Considered Alternatives

### Option 1: Multiplicity-one idempotent decomposition ($98,304 \oplus 98,280 \oplus 299$)
- Pros: Exact decomposition; multiplicity one ensures projector uniqueness; supports clean 4-channel filtering.
- Cons: Requires tracking distinct submodule representations ($S^2(V_{24})$ vs spin modules).
- Rejected: no — this is the chosen option.
- Basis: [MODEL]

### Option 2: Coarse 2-channel split ($98,304 \oplus 98,579$)
- Pros: Simpler binary classification.
- Cons: Combines $98,280$ and $299$ into a reducible reducible representation, obscuring the symmetric tensor geometry $S^2(V_{24})$.
- Rejected because: loses the fine geometric structure of the Leech lattice.
- Basis: [MEASURED]

## Decision

We adopt the **Multiplicity-One Equivariant Idempotent Decomposition**:
1. The restriction $196,883 \downarrow_C$ is decomposed as $98,304 \oplus 98,280 \oplus 299$ with multiplicity one for each summand.
2. The degree-2 space $B$ is resolved via four orthogonal idempotent projectors $\{\Pi_1, \Pi_{98304}, \Pi_{98280}, \Pi_{299}\}$.
3. The Clifford explosion property is formalized, ensuring closure of any non-central involution action on $24 \otimes 512$ to $W_{\text{class}}$.
4. Formal specification is verified in `spec/adr/0005/MultiplicityOneSplit.lex.tex`.

## Consequences

### Positive
- Guarantees uniqueness and invertibility of idempotent projections on the classical Conway hologram.
- Resolves the degree-2 Moonshine space into distinct, geometrically meaningful submodules.
- Verified under Lean 4 kernel reflexivity with zero axioms.

### Negative
- Higher computational complexity when simulating all four projection channels simultaneously.

### Neutral
- The 299-dimensional component represents the traceless symmetric square $S^2_0(V_{24})$ of the fundamental Conway representation.

## Verification
- Formal specification verified via `lexlean verify`.
- Attestation: `artifacts/adr/0005/verify.json`.
- Empirical test suite: `python3 tests/test_multiplicity_one_split.py`.

## Promotion Criteria
1. Lean 4 kernel verification attestation generated.
2. All 4 unit tests in `test_multiplicity_one_split.py` pass with exit code 0.

## Links
- Source plan: `../ADR Plan Production Grade.md` (§4)
- Research source: `../../Conway–Monster Bridge.md`

## Supersedes / Superseded by
- Supersedes: none
- Superseded by: none
