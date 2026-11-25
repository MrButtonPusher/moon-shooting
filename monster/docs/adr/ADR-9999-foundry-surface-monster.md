---
adr: "9999"
title: "Foundry surface, PrismPM compilation, and sealed crate packaging"
status: Accepted
date: 2026-11-25
deciders: [Mathematical Physics Board, Formal Verification, Empirical Testing]
consulted: [Algebra Group, Quantum Geometry Group]
workstream: D
gate: Production
lexlean_module: none
attestation: none
supersedes: []
superseded_by: []
source_plan: "ADR Plan Production Grade.md"
tags: [foundry-surface, prismpm, sealed-packaging]
---

# ADR-9999: Foundry surface, PrismPM compilation, and sealed crate packaging

## Status

`Accepted` (2026-11-25). Production packaging and foundry surface decision. Non-theorem ADR.

## Provenance

- LexLean module: `none` (packaging specification).
- Attestation: `none`.
- Test suite: `prismpm check` [MEASURED].
- Basis summary: `MEASURED: 4`, `MODEL: 4`, `FRONTIER: 1`.

## Context and Problem Statement

To deliver the MM-CONWAY formal verification and mathematical models as production-grade software artifacts, the system must interface with the PrismPM compilation framework [MODEL]. Packaging formal mathematical models into verified distribution crates ensures that downstream consumers (such as the Hologram Apex platform and high-performance simulation runtimes) can depend on sealed, reproducible releases [MEASURED].

We must configure the project manifests and establish the packaging contract for the Monster Moonshine foundry surface [MODEL].

## Decision Drivers

1. **Standardized Packaging**: Package formal specifications into locked, content-addressed distribution formats [MEASURED].
2. **Toolchain Integration**: Enable native compilation and verification via `prismpm` and `lexlean` [MODEL].
3. **Downstream Consumability**: Provide clean Rust and Lean 4 interfaces for higher-level applications [FRONTIER].

## Considered Alternatives

### Option 1: PrismPM project manifest with locked build roots
- Pros: Native compatibility with Prism Platform Model framework; supports cryptographic receipts and verified crate generation.
- Cons: Requires maintaining `prismpm.toml`.
- Rejected: no — this is the chosen option.
- Basis: [MODEL]

### Option 2: Raw directory distribution without packaging manifests
- Pros: No extra configuration files.
- Cons: Cannot be versioned, attested, or integrated into automated package registries.
- Rejected because: violates production deployment standards.
- Basis: [MEASURED]

## Decision

We adopt the **PrismPM Foundry Surface and Sealed Packaging Configuration**:
1. The project manifest [`prismpm.toml`](../../prismpm.toml) defines project `Monster` conforming to `prismpm/project/1`.
2. The build root is configured to `.prism` with standard resource limits.
3. LexLean integration is bound to `lexlean.toml` for unified compilation.
4. Sealed distribution outputs conform to the standard Prism crate and receipt formats.

## Consequences

### Positive
- Full compatibility with the PrismPM CLI and automated CI deployment tools.
- Production-ready packaging for downstream integration into Hologram Apex.
- Certified build provenance via content-addressed manifests.

### Negative
- Requires maintaining `prismpm.toml` and `.prism` build roots.

### Neutral
- Project configurations stay strictly confined within the target directory.

## Verification
- Validation via `prismpm check`.
- Manifest inspection via `cat prismpm.toml`.

## Promotion Criteria
1. `prismpm.toml` validated by PrismPM framework.
2. Complete project builds without external leakage.

## Links
- Source plan: `../ADR Plan Production Grade.md` (§4)
- Research source: `../../Monster Moonshine ↔ Hologram Apex — Full Integration Report.pdf`

## Supersedes / Superseded by
- Supersedes: none
- Superseded by: none
