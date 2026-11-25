# Architecture Decision Records (ADRs) for MM-CONWAY

This directory contains the immutable, append-only Architecture Decision Records (ADRs) governing the **Monster Moonshine & Conway Hologram Architecture (MM-CONWAY)** subsystem.

All decisions follow the governance standards established in [ADR-0001](ADR-0001-adopt-append-only-adr-practice.md) and the dual-plane architecture established in [ADR-0002](ADR-0002-dual-plane-architecture.md).

---

## Decision Log Register

| ADR | Title | Status | Date | Gate | LexLean Module / Specification |
|---|---|---|---|---|---|
| [ADR-0001](ADR-0001-adopt-append-only-adr-practice.md) | Adopt append-only, verification-bound ADR practice for MM-CONWAY | `Accepted` | 2026-11-25 | PDR | `none` (Governance) |
| [ADR-0002](ADR-0002-dual-plane-architecture.md) | Adopt dual-plane architecture: formal specification and empirical test harness | `Accepted` | 2026-11-25 | PDR | `none` (Architecture) |
| [ADR-0003](ADR-0003-provenance-basis-taxonomy.md) | Adopt provenance basis taxonomy: MEASURED, MODEL, and FRONTIER | `Accepted` | 2026-11-25 | PDR | `none` (Taxonomy) |
| [ADR-0004](ADR-0004-conway-monster-2b-centralizer-bridge.md) | Formalize the Conway-Monster 2B-centralizer bridge and classical hologram | `Accepted` | 2026-11-25 | CDR | `spec/adr/0004/ConwayMonsterBridge.lex.tex` |
| [ADR-0005](ADR-0005-multiplicity-one-restriction-decomposition.md) | Formalize multiplicity-one restriction and equivariant idempotent decomposition | `Accepted` | 2026-11-25 | CDR | `spec/adr/0005/MultiplicityOneSplit.lex.tex` |
| [ADR-0006](ADR-0006-uor-atlas-e8-resonance-projection.md) | Formalize the UOR Atlas 96-vertex E8 resonance graph and Weyl closure | `Accepted` | 2026-11-25 | CDR | `spec/adr/0006/E8ResonanceGraph.lex.tex` |
| [ADR-0007](ADR-0007-f1-surface-witt-vector-dynamics.md) | Formalize the arithmetic F1 surface and Witt-vector dynamical kinematics | `Accepted` | 2026-11-25 | CDR | `spec/adr/0007/F1WittKinematics.lex.tex` |
| [ADR-0008](ADR-0008-production-test-harness-benchmarks-ci-cd.md) | Adopt production test harness, numerical benchmarks, and CI/CD integration | `Accepted` | 2026-11-25 | TRR | `none` (Infrastructure) |
| [ADR-0009](ADR-0009-trr-milestones-production-implementation.md) | Test Readiness Review (TRR) milestones, verification gates, and production deliverables | `Accepted` | 2026-11-25 | TRR | `none` (Quality) |
| [ADR-0010](ADR-0010-rust-kani-model-checker-harness.md) | Adopt Rust/Kani bounded model checking for concrete algebraic operators and tensor kernels | `Accepted` | 2026-11-25 | TRR | `none` (Bounded Formal) |
| [ADR-9999](ADR-9999-foundry-surface-monster.md) | Foundry surface, PrismPM compilation, and sealed crate packaging | `Accepted` | 2026-11-25 | Production | `none` (Deployment) |

---

## Governance & Verification Commands

```bash
# Validate ADR structural conformance and cryptographic hashes:
python3 docs/adr/_governance/check_adr_log.py

# Execute the complete 5-plane production test suite:
./run-tests.sh
```

---

## Templates and Standards
- Template: [`TEMPLATE.md`](TEMPLATE.md)
- Conformance Checker: [`_governance/check_adr_log.py`](_governance/check_adr_log.py)
- Accepted Hash Manifest: [`_governance/accepted_hashes.json`](_governance/accepted_hashes.json)
