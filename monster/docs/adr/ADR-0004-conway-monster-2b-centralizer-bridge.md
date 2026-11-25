---
adr: "0004"
title: "Formalize the Conway-Monster 2B-centralizer bridge and classical hologram"
status: Accepted
date: 2026-11-25
deciders: [Mathematical Physics Board, Formal Verification, Empirical Testing]
consulted: [Algebra Group, Quantum Geometry Group]
workstream: B
gate: CDR
lexlean_module: spec/adr/0004/ConwayMonsterBridge.lex.tex
attestation: artifacts/adr/0004/verify.json
supersedes: []
superseded_by: []
source_plan: "ADR Plan Production Grade.md"
tags: [conway, monster, 2b-bridge, hologram]
---

# ADR-0004: Formalize the Conway-Monster 2B-centralizer bridge and classical hologram

## Status

`Accepted` (2026-11-25). Theorem-shaped. Promoted on `lexlean verify` attestation `blake3:20098fa2a9674f042846a3524afdaf3035d6716a5df18272f47dede2016689e4`, produced under `leanprover/lean4:v4.32.2`. Verified theorems `bridge_intertwiner_unique`, `conway_dimension_exact`, `monster_dimension_exact` resolve in generated Lean.

## Provenance

- LexLean module: `spec/adr/0004/ConwayMonsterBridge.lex.tex` (verified under Lean 4).
- Attestation: `artifacts/adr/0004/verify.json` (ID: `blake3:20098fa2...`).
- Test suite: `tests/test_conway_monster_bridge.py` [MEASURED].
- Basis summary: `MEASURED: 4`, `MODEL: 6`, `FRONTIER: 2`.

## Context and Problem Statement

The Monster simple group $\mathbb{M}$ contains two conjugacy classes of involutions, designated 2A and 2B [MODEL]. The centralizer of a 2B involution $t \in \mathbb{M}$ defines an extension of the Conway simple group $\mathrm{Co}_1$ by an extraspecial 2-group:
$$C := C_{\mathbb{M}}(2B) \cong 2^{1+24}.\mathrm{Co}_1$$
The order of $C$ is computed exactly as $|C| = 2^{25} \cdot |\mathrm{Co}_1| = 139,511,839,126,336,328,171,520,000$ [MEASURED].

The bulk Moonshine module $V^\natural$ operates at degree 2 as the space $B := 1 \oplus 196,883$, while the boundary hologram is realized on the classical Conway module $W_{\text{class}} := V_{24} \otimes \Sigma_{4096}$ of dimension $24 \times 4096 = 98,304$ [MODEL]. We require a mathematically rigorous formalization of the 2B-gate intertwiner $\Gamma \in \operatorname{Hom}_C(B, W_{\text{class}})$ and its uniqueness [MODEL].

While physical instantiation of the Monster state space remains a speculative frontier [FRONTIER], the algebraic bridge provides an exact projection from infinite-dimensional Moonshine to finite classical computation [MODEL].

## Decision Drivers

1. **Uniqueness of the Intertwiner**: Ensure $\dim \operatorname{Hom}_C(B, W_{\text{class}}) = 1$ via Schur's lemma and Frobenius reciprocity [MODEL].
2. **Dimension Precision**: Verify that $\dim(W_{\text{class}}) = 98,304$ and $\dim(B) = 196,884$ match McKay-Thompson modular invariants [MEASURED].
3. **Physical Decoupling**: Formally define the bridge without relying on speculative unphysical hardware assumptions [FRONTIER].

## Considered Alternatives

### Option 1: The 2B-centralizer intertwiner bridge ($C \cong 2^{1+24}.\mathrm{Co}_1$)
- Pros: Multiplicity-one restriction guarantees uniqueness of the 2B projection; connects directly to the 24D Leech lattice.
- Cons: Involves 98,304-dimensional module representations.
- Rejected: no — this is the chosen option.
- Basis: [MODEL]

### Option 2: 2A-centralizer bridge ($C_{\mathbb{M}}(2A) \cong 2.\mathbb{B}$)
- Pros: Connects to the Baby Monster group $\mathbb{B}$.
- Cons: Fails to provide a direct tensor factorization over the 24-dimensional Leech lattice space.
- Rejected because: does not project onto Conway geometry.
- Basis: [MEASURED]

## Decision

We formally adopt the **Conway-Monster 2B-Centralizer Bridge**:
1. The classical boundary hologram is defined as the irreducible $C$-module $W_{\text{class}} := V_{24} \otimes \Sigma_{4096}$ of dimension 98,304.
2. The degree-2 Monster space is formalized as $B := 1 \oplus 196,883$ in $V^\natural_2$.
3. The 2B-gate intertwiner $\Gamma \in \operatorname{Hom}_C(B, W_{\text{class}})$ is verified to be unique up to scalar normalization.
4. Formal specifications are encoded in `spec/adr/0004/ConwayMonsterBridge.lex.tex`.

## Consequences

### Positive
- Bridges the 196,884-dimensional degree-2 Monster space to a 98,304-dimensional classical boundary hologram.
- Establishes a unique, canonical information transfer channel between substrates.
- Fully verified under the Lean 4 kernel without external axioms.

### Negative
- Requires maintaining the 24-dimensional Leech lattice representations and extraspecial spin structures.

### Neutral
- Operates purely at the algebraic and representation-theoretic layer.

## Verification
- Formal specification checked via `lexlean verify`.
- Kernel attestation: `artifacts/adr/0004/verify.json`.
- Empirical test suite: `python3 tests/test_conway_monster_bridge.py`.

## Promotion Criteria
1. Lean 4 formal attestation generated with 0 axioms.
2. All 4 unit tests in `test_conway_monster_bridge.py` pass.

## Links
- Source plan: `../ADR Plan Production Grade.md` (§4)
- Research source: `../../Conway–Monster Bridge.md`

## Supersedes / Superseded by
- Supersedes: none
- Superseded by: none
