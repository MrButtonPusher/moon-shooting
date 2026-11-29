# F₁-Cube Decision Log (ADR Index)

This directory is the authoritative, append-only decision record for the production-grade F₁-cube programme. Accepted bodies are hash-locked in [`_governance/accepted_hashes.json`](_governance/accepted_hashes.json). Corrections require a new sequentially numbered ADR with `supersedes`.

**Master plan:** [`docs/PLAN-F1-CUBE-PRODUCTION-GRADE.md`](../PLAN-F1-CUBE-PRODUCTION-GRADE.md) · **Source formulation:** [`docs/F1 Cube Formulation.txt`](<../F1%20Cube%20Formulation.txt>) · **Template:** [`TEMPLATE.md`](TEMPLATE.md)

## Status summary

| Status | Count |
| :--- | ---: |
| Accepted | 10 |
| Proposed | 0 |
| Superseded | 0 |

## Decision log

| ADR | Title | Workstream | Gate | Status | LexLean module | Attestation | Test suite |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| [0001](ADR-0001-adopt-append-only-verification-bound-adr-practice.md) | Adopt an append-only, verification-bound ADR practice for the F1-cube | F1-Cube | PDR | Accepted | `none` | `none` | `check_adr_log.py` |
| [0002](ADR-0002-adopt-claim-discipline-and-phase-gates.md) | Adopt claim discipline and phase gates for the F1-cube | F1-Cube | PDR | Accepted | `none` | `none` | `check_adr_log.py`, claim register |
| [0003](ADR-0003-adopt-blueprint-driven-f1-cube-scaffolding.md) | Adopt blueprint-driven F1-cube scaffolding with pinned dependencies | F1-Cube | P0 | Accepted | `none` | `none` | `check_adr_log.py`, smoke build |
| [0004](ADR-0004-adopt-dual-arithmetic-toric-formulation.md) | Adopt a dual arithmetic-toric formulation with an attested F1-cube equivalence gate | F1-Cube | P1 | Accepted | `F1Cube/Equivalence/Cube.lean` | `reports/f1_cube/0004-Cube-verify.json` | `test_equivalence.py`, `test_face_lattice.py` |
| [0005](ADR-0005-adopt-staged-integration-from-f1-cube-to-f1-square.md) | Adopt staged integration from the F1-cube to the F1-square with axiom-hygienic cycle foundations | F1-Cube | P2 | Accepted | `F1Cube/Integration/Faces.lean` | `reports/f1_cube/0005-Faces-verify.json` | `test_boundary_decomposition.py`, `test_metamorphic_axes.py` |
| [0006](ADR-0006-adopt-sorry-free-dual-layer-ci.md) | Adopt sorry-free dual-layer CI and comprehensive testing for production hardening | F1-Cube | P3 | Accepted | `none` | `none` | `honesty_audit.sh`, `run_tests.py` |
| [0007](ADR-0007-adopt-versioned-release-and-maintenance.md) | Adopt versioned releases, documentation-as-code, and long-term maintenance controls | F1-Cube | P4 | Accepted | `none` | `none` | Release evidence bundle |
| [0008](ADR-0008-amend-adr-0006-governance-wiring-scope.md) | Amend ADR-0006 to name governance and trust wiring in scope | F1-Cube | P3 | Accepted | `none` | `none` | `tests/governance/` |
| [0009](ADR-0009-enumerate-gap1-propext-scope.md) | Enumerate the GAP-1 propext-only theorems in the axiom policy | F1-Cube | P3 | Accepted | `none` | `none` | `check_propext_scope.py` |
| [0010](ADR-0010-vendor-pinned-uor-dependency.md) | Vendor the pinned UOR Lean dependency for reproducible offline builds | F1-Cube | P3 | Accepted | `none` | `none` | `lake build`, `honesty_audit.sh` |

## Governance

- [`_governance/provenance.md`](_governance/provenance.md) — basis taxonomy and evidence standards.
- [`_governance/gates.md`](_governance/gates.md) — P0–P4 mathematical and software exit criteria.
- [`_governance/RAID.md`](_governance/RAID.md) — risks, issues, assumptions, and dependencies.
- [`_governance/accepted_hashes.json`](_governance/accepted_hashes.json) — accepted-body digests.
- [`_governance/check_adr_log.py`](_governance/check_adr_log.py) — required ADR and claim conformance checker.
- [`_governance/phase_gates.json`](_governance/phase_gates.json) — machine-readable P0–P4 exit requirements.
- [`_governance/check_phase_gates.py`](_governance/check_phase_gates.py) — phase-gate evaluator and report generator.
- [`_governance/check_tools_lock.py`](_governance/check_tools_lock.py) — mandatory digest verifier for audited tools and policies.
- [`_governance/claim-register-schema.md`](_governance/claim-register-schema.md) — typed claim schema; evidence links never promote claims.
- [`_governance/branch-protection.md`](_governance/branch-protection.md) — external merge-gate requirement, CLOSED and verified by GitHub API; signed-tag chain retained as a rewrite detector.
- [`_governance/voting.md`](_governance/voting.md) — signed, tagged ADR acceptance procedure and quorum.
- [`../../governance/reviewer-keys.asc`](../../governance/reviewer-keys.asc) — pinned public keys for the reviewer trust registry.
- [`../../scripts/check_gate_tag_chain.py`](../../scripts/check_gate_tag_chain.py) — signed gate-tag existence, signature, and ancestry verifier.
- [`../../scripts/check_vote_records.py`](../../scripts/check_vote_records.py) — vote-record SHA-256 sidecar and detached-signature verifier.
- [`../../scripts/check_gap_closures.py`](../../scripts/check_gap_closures.py) — signed gap-closure verifier with theorem, attestation, and dependency checks.
- [`_governance/gap-closure.md`](_governance/gap-closure.md) — gap-closure record format.
- [`_governance/gap-1-design.md`](_governance/gap-1-design.md) — GAP-1 statement fixed before Lean work.
- [`_governance/gap-2-design.md`](_governance/gap-2-design.md) — GAP-2 boundary-decomposition statement and non-goals.
- [`_governance/gap-3-design.md`](_governance/gap-3-design.md) — GAP-3 fan/cone and normal-fan statement, proof deferred.
- [`_governance/gap-4-design.md`](_governance/gap-4-design.md) — GAP-4 motive-semantics non-goal record.
- [`_governance/repository-provenance.md`](_governance/repository-provenance.md) — canonical repository identity and carry-forward record.

**Authorization for design notes:** the GAP-1 through GAP-4 design notes are evidential records, not ADR bodies. ADR-0005's accepted entry conditions require GAP-3 to be **stated** and GAP-4 to be recorded as a **non-goal**, and ADR-0008 clause 4 covers governance documents under the same `tools.lock` discipline. The design notes are therefore governance-wiring evidence pinned in `tools.lock`; no accepted ADR body was edited.
- [`../../vendor/uor/PROVENANCE.md`](../../vendor/uor/PROVENANCE.md) — per-file digests for the vendored pinned `uor` sources.
- [`../../tests/governance/`](../../tests/governance/) — negative tests for fail-closed GPG, strict gate semantics, tag ancestry, deterministic bootstrap, and no cached attestation without lake.
- [`FORBIDDEN_AXIOMS.md`](../../FORBIDDEN_AXIOMS.md) — versioned forbidden-axiom policy and enumerated `propext`-only theorem allowlist.
- [`REVIEWERS.md`](../../REVIEWERS.md) — reviewer key registry for signed evaluation records and gate-closure tags.
- [`NON_GOALS.md`](../../NON_GOALS.md) — binding boundaries that gates cannot expand.
- [`reports/f1_cube/PHASE_GATES_LATEST.md`](../../reports/f1_cube/PHASE_GATES_LATEST.md) — generated current gate state.
- [`docs/blueprint/blueprint.tex`](../blueprint/blueprint.tex) — Phase 0 mathematical blueprint.
- [`scripts/check_blueprint.py`](../../scripts/check_blueprint.py) — blueprint `lean`/`uses` gate.
- [`../../reviews/VOTE-ADR-0004-0005.md`](../../reviews/VOTE-ADR-0004-0005.md) — joint registered-reviewer vote record for the P1/P2 acceptance.
- [`../../reviews/VOTE-ADR-0009.md`](../../reviews/VOTE-ADR-0009.md) — joint registered-reviewer vote record for the GAP-1 axiom-scope amendment.
- [`../../reviews/VOTE-ADR-0010.md`](../../reviews/VOTE-ADR-0010.md) — joint registered-reviewer vote record for vendoring the pinned UOR dependency.
- [`reviews/P1-adequacy.md`](../../reviews/P1-adequacy.md) — Phase 1 adequacy review (`NOT_EVALUATED`).
- [`reviews/P2-adequacy.md`](../../reviews/P2-adequacy.md) — Phase 2 adequacy review (`NOT_EVALUATED`).
- [`reports/f1_cube/0005-Faces-verify.md`](../../reports/f1_cube/0005-Faces-verify.md) — generated Phase 2 attestation.

## Phase-to-ADR map

| Phase | Primary ADR | State |
| :--- | :--- | :--- |
| Governance | 0001, 0002, 0008, 0009, 0010 | Accepted |
| Phase 0 — Blueprint & Scoping | 0003 | Accepted policy; implementation evidence pending |
| Phase 1 — Core Formulation | 0004 | Accepted re-scoped scaffold; equivalence `NOT_EVALUATED` |
| Phase 2 — Integration & Theorems | 0005 | Accepted scaffold; structural theorems `NOT_EVALUATED` |
| Phase 3 — Production Hardening | 0006 | Accepted policy; gates pending implementation |
| Phase 4 — Release & Maintenance | 0007 | Accepted policy; release pending P0–P3 |

## Non-negotiable

- No theorem-shaped ADR is accepted without an existing attestation report.
- No accepted ADR body is edited in place.
- The RH bridge remains `NOT_EVALUATED`; finite tests never prove RH.
- The repository axiom subset `{propext, Quot.sound}` is never weakened.
