# MAYA-MVG ADR Index — Decision Log & Status Dashboard

This directory is the authoritative, append-only decision log for **MAYA-MVG** (Mayan Vigesimal Mathematics, Multiplicity Theory, and Phase Mirror Governance).

All decisions are grounded in [`../PLAN-formal-verification-lexlean-prismpm.md`](<../PLAN-formal-verification-lexlean-prismpm.md>) and the immutable source [`../../Mayan Math Multiplicity Governance Report.md`](<../../Mayan Math Multiplicity Governance Report.md>).

## Status summary

| Status | Count |
|---|---|
| Accepted | 2 |
| Proposed | 2 |
| Deprecated / Superseded | 0 |

## Decision log

| ADR | Title | Workstream | Gate | Status | LexLean Module | Attestation | Test Suite |
|---|---|---|---|---|---|---|---|
| [0001](ADR-0001-adopt-lexlean-prismpm-dual-plane-verification.md) | Adopt LexLean and PrismPM dual-plane verification architecture for MAYA-MVG | A | PDR | Accepted | `none` | `none` | `check_adr_log.py` |
| [0002](ADR-0002-formalize-mayan-vigesimal-core.md) | Formalize Mayan vigesimal digits and pure positional valuation in VigesimalCore | B | CDR | Proposed | `spec/adr/0002/VigesimalCore.lex.tex` | `none` | `test_vigesimal_core.py` |
| [0003](ADR-0003-formalize-long-count-calendar.md) | Formalize Long Count rank anomaly and calendar round cycles in LongCountCalendar | B | CDR | Proposed | `spec/adr/0003/LongCountCalendar.lex.tex` | `none` | `test_long_count_calendar.py` |
| [0006](ADR-0006-adopt-benchmark-test-harness-ci-reporting.md) | Adopt a tiered benchmark test harness with automated human-readable CI/CD reporting | C | TRR | Accepted | `none` | `none` | `run_tests.py` (implemented), `harness_common.py`, `benchmark_mayan_scaling.py` |

## Workstream critical path

```text
Workstream A (Governance & Architecture: 0001) —► PDR (Open)
       │
       ▼
Workstream B (Vigesimal & Calendar Core: 0002-0003) —► CDR (Open)
       │
       ▼
Workstream C (Multiplicity, Governance & Harness: 0004-0006) —► TRR (Harness Accepted; proofs pending)
       │
       ▼
Workstream D (PrismPM Release & Evidence: 9999) —► SOW (Open)
```

## Governance notes

- ADR-0001 acceptance was recorded by project-owner instruction on 2026-11-25; independent per-role sign-off was not available and is explicitly not asserted. See §Acceptance Record in ADR-0001.
- ADR-0006 acceptance was recorded by project-owner instruction on 2026-11-25 to adopt the Kuramoto-style harness/reporting pattern; independent per-role sign-off is not asserted.
- ADR-0006 implementation is complete for the harness/reporting layer; local fast gate and B1–B5 are green. Full/CI formal verification remains fail-closed pending authorization and attestations.
- Numbers 0004 and 0005 are reserved for `MultiplicityAlgebra` and `PhaseMirrorGovernance`; 0006 governs the harness/CI layer and does not imply acceptance of those theorem-shaped records.
- Language `1.2` is now the active LexLean pin by owner instruction; see [`_governance/amendments.md`](_governance/amendments.md). ADR-0001 bytes and hash are unchanged.
- Status lifecycle: `Proposed → Accepted → Deprecated | Superseded`.
- `Accepted` records are immutable and SHA-256 locked in `_governance/accepted_hashes.json`.
- Provenance tags are mandatory: `[MEASURED]`, `[MODEL]`, `[FRONTIER]`, `[RETRACTED]`.
- No FRONTIER claim may be used as a premise without a superseding decision.
- Governance artifacts present: `TEMPLATE.md`, `_governance/amendments.md`, `_governance/provenance.md`, `_governance/gates.md`, `_governance/RAID.md`, `_governance/witnesses/`, `_governance/check_adr_log.py`.
