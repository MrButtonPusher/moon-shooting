---
adr: "0007"
title: "Adopt versioned releases, documentation-as-code, and long-term maintenance controls"
status: Accepted
date: 2026-11-28
deciders: [Release Engineering, Formal Verification, Mathematical Board]
consulted: [Empirical Testing, Lean Toolchain Group]
workstream: F1-Cube
gate: P4
lexlean_module: none
attestation: none
supersedes: []
superseded_by: []
source_plan: "docs/PLAN-F1-CUBE-PRODUCTION-GRADE.md"
tags: [f1-cube, phase-4, release, documentation, conventions]
---

# ADR-0007: Adopt versioned releases, documentation-as-code, and long-term maintenance controls

## Status

`Accepted` (2026-11-28). Phase 4 release and maintenance decision. Non-theorem ADR. Basis summary: `MEASURED: 8`, `MODEL: 10`, `FRONTIER: 3`.

## Provenance

- LexLean module: `none` (release and documentation policy).
- Attestation: `none`.
- Test suite: `scripts/honesty_audit.sh`, `run_tests.py`, generated release evidence bundle.
- Basis summary: `MEASURED: 8`, `MODEL: 10`, `FRONTIER: 3`.

## Context and Problem Statement

Phase 4 of the source formulation requires a semantic-versioned release, generated documentation, and formal `CONVENTIONS.md` and `DECISIONS.md` records. [MEASURED]

The repository already maintains `CHANGELOG.md`, `ROADMAP.md`, `CITATION.cff`, and a CI badge, which provide a release foundation. [MEASURED]

Generated documentation must derive from the same source as the Lean declarations to prevent prose/code divergence. [MODEL]

A release artifact must be reproducible from a clean checkout, including pinned tools and generated reports. [MODEL]

Long-term maintenance must keep RH explicitly open; a version tag never certifies an unproved bridge. [FRONTIER]

## Decision Drivers

1. **Reproducible artifact**: a tag must correspond to a verified commit and build [MEASURED].
2. **Documentation parity**: generated docs must match declarations [MODEL].
3. **Governance visibility**: conventions and decisions must be discoverable [MEASURED].
4. **Dependency viability**: updates must be compatibility-checked before adoption [MODEL].
5. **Claim honesty**: release notes must preserve `NOT_EVALUATED` where evidence is absent [FRONTIER].

## Considered Alternatives

### Option 1: Semantic version plus generated evidence bundle
- Pros: reproducible, auditable, and aligned with documentation-as-code.
- Cons: release process requires additional generated artifacts.
- Rejected: no — this is the chosen option.
- Basis: [MODEL]

### Option 2: Tag every commit that builds
- Pros: continuous availability.
- Cons: no stable compatibility contract or evidence bundle.
- Rejected because: it does not provide a production release boundary.
- Basis: [MODEL]

### Option 3: Write release notes by hand from recent commits
- Pros: minimal effort.
- Cons: drifts from actual declarations and from claim status.
- Rejected because: it invites overclaiming and documentation drift.
- Basis: [MEASURED]

## Decision

We adopt a fail-closed release and maintenance process. [MODEL]

1. Use semantic versioning for tagged releases of the F₁-cube formalization. [MEASURED]
2. Generate documentation from blueprint and Lean sources and deploy it automatically. [MODEL]
3. Maintain `CONVENTIONS.md` for exact arithmetic, axiom usage, testing, and claim basis. [MEASURED]
4. Treat `docs/adr/` as the authoritative `DECISIONS.md` record; a thin `DECISIONS.md` may link to the index. [MEASURED]
5. Produce a release evidence bundle with toolchain pins, digests, test reports, axiom audit, claim register, and clean-checkout replay result. [MODEL]
6. Run a dependency-update compatibility check before adopting new Lean or auxiliary tool versions. [MODEL]
7. State RH and all unproved bridges as open in release documentation. [FRONTIER]

## Consequences

### Positive

- Releases are reproducible and traceable to verified declarations.
- Users can discover conventions, decisions, and open claims from one index.
- Dependency changes are evaluated rather than silently absorbed.

### Negative

- Release preparation requires an evidence bundle and replay run.
- Documentation tooling becomes a production dependency.

### Neutral

- Existing repository files are not deleted or rewritten by this decision.
- No new mathematical result is accepted.
- The strict axiom gate remains in force.

## Verification

- Tag points to a commit where full CI and honesty audit are green.
- Generated docs match blueprint `\\lean{}` declarations.
- Release evidence bundle contains pinned versions, digests, and paired reports.
- `CONVENTIONS.md` and `DECISIONS.md` resolve from the root README.
- ADR conformance checker exits 0.

## Promotion Criteria

1. P0–P3 gates are closed or explicitly waived by a superseding ADR.
2. A clean checkout reproduces the release artifact and reports.
3. Dependency compatibility check passes.
4. Release notes preserve all `NOT_EVALUATED` claims.

## Links

- Source plan: [`docs/PLAN-F1-CUBE-PRODUCTION-GRADE.md`](../PLAN-F1-CUBE-PRODUCTION-GRADE.md)
- Source formulation: [`docs/F1 Cube Formulation.txt`](<../F1%20Cube%20Formulation.txt>)
- ADR index: [`README.md`](README.md)
- Phase gates: [`_governance/gates.md`](_governance/gates.md)
- RAID register: [`_governance/RAID.md`](_governance/RAID.md)

## Supersedes / Superseded by

- Supersedes: none
- Superseded by: none
