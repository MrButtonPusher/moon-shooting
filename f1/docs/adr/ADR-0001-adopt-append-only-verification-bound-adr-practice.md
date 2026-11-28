---
adr: "0001"
title: "Adopt an append-only, verification-bound ADR practice for the F1-cube"
status: Accepted
date: 2026-11-28
deciders: [Mathematical Board, Formal Verification, Release Engineering]
consulted: [Geometry Group, Lean Toolchain Group]
workstream: F1-Cube
gate: PDR
lexlean_module: none
attestation: none
supersedes: []
superseded_by: []
source_plan: "docs/PLAN-F1-CUBE-PRODUCTION-GRADE.md"
tags: [f1-cube, governance, append-only, traceability]
---

# ADR-0001: Adopt an append-only, verification-bound ADR practice for the F1-cube

## Status

`Accepted` (2026-11-28). Governance decision. Non-theorem ADR. Basis summary: `MEASURED: 7`, `MODEL: 9`, `FRONTIER: 2`.

## Provenance

- LexLean module: `none` (decision governance).
- Attestation: `none`.
- Test suite: `docs/adr/_governance/check_adr_log.py`.
- Basis summary: `MEASURED: 7`, `MODEL: 9`, `FRONTIER: 2`.

## Context and Problem Statement

The source formulation defines five phases for the F₁-cube but does not itself provide a decision log. [MEASURED]

The repository already separates proved and open claims through its honesty convention, so a production-grade decision record should preserve that discipline rather than restate it informally. [MODEL]

The equivalence of arithmetic and toric models, the boundary decomposition, and any RH implication are open research targets. [FRONTIER]

Large formalization programs accumulate silent design drift; an append-only log makes every change explicit and reviewable. [MODEL]

## Decision Drivers

1. **Durability**: decisions must survive personnel and toolchain changes [MODEL].
2. **Verifiability**: each claim-bearing decision must name its evidence and status [MEASURED].
3. **Fail-closed governance**: missing sections, basis-tag drift, or changed accepted bodies must fail CI [MEASURED].
4. **Research honesty**: open targets must remain visibly open [FRONTIER].

## Considered Alternatives

### Option 1: Append-only ADR log with hash-locked accepted bodies
- Pros: auditable history, explicit supersession, machine-checkable conformance.
- Cons: corrections require new records rather than edits.
- Rejected: no — this is the chosen option.
- Basis: [MODEL]

### Option 2: Editable design notes in `docs/`
- Pros: low overhead and familiar.
- Cons: prior decisions can be silently rewritten; no status or evidence binding.
- Rejected because: it cannot support a production-grade audit trail.
- Basis: [MEASURED]

### Option 3: Track decisions only in pull-request discussion
- Pros: no new files.
- Cons: decisions are fragmented and unavailable to future contributors and CI.
- Rejected because: it defeats traceability.
- Basis: [MODEL]

## Decision

We establish `docs/adr/` as the authoritative append-only decision log for the F₁-cube programme. [MODEL]

1. Use `TEMPLATE.md` for every new ADR and number records sequentially. [MEASURED]
2. Require `MEASURED`, `MODEL`, and `FRONTIER` basis tags on substantive claims and a matching basis summary. [MODEL]
3. Keep theorem-shaped ADRs `Proposed` until an existing attestation report is named and accepted. [MEASURED]
4. Hash-lock accepted ADR bodies in `_governance/accepted_hashes.json`; edits require a new ADR with `supersedes`. [MODEL]
5. Run `check_adr_log.py` as a required governance gate. [MEASURED]
6. Maintain the ADR index, provenance taxonomy, phase gates, and RAID register inside `docs/adr/`. [MODEL]

## Consequences

### Positive

- Decisions, evidence, and open status remain jointly visible.
- Automated checks prevent silent governance drift.
- Supersession gives a clear path for corrected mathematics.

### Negative

- Every correction costs a new ADR and hash update.
- Authors must count basis tags accurately.

### Neutral

- Existing Lean sources, CI jobs, and release tags are unchanged by this decision.
- This ADR establishes process only; it proves no mathematical result.

## Verification

- `python3 docs/adr/_governance/check_adr_log.py` exits 0.
- Index links resolve from `docs/adr/README.md` and root `README.md`.
- Accepted ADR digests match `_governance/accepted_hashes.json`.

## Promotion Criteria

1. ADR-0001 is Accepted and hash-locked.
2. Template, checker, index, and governance references exist.
3. Conformance checker passes on a clean checkout.

## Links

- Source plan: [`docs/PLAN-F1-CUBE-PRODUCTION-GRADE.md`](../PLAN-F1-CUBE-PRODUCTION-GRADE.md)
- Source formulation: [`docs/F1 Cube Formulation.txt`](<../F1%20Cube%20Formulation.txt>)
- Template: [`TEMPLATE.md`](TEMPLATE.md)
- Checker: [`_governance/check_adr_log.py`](_governance/check_adr_log.py)

## Supersedes / Superseded by

- Supersedes: none
- Superseded by: none
