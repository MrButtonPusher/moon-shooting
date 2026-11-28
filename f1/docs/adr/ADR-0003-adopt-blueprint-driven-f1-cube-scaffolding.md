---
adr: "0003"
title: "Adopt blueprint-driven F1-cube scaffolding with pinned dependencies"
status: Accepted
date: 2026-11-28
deciders: [Mathematical Board, Formal Verification, Lean Toolchain Group]
consulted: [Geometry Group, Release Engineering]
workstream: F1-Cube
gate: P0
lexlean_module: none
attestation: none
supersedes: []
superseded_by: []
source_plan: "docs/PLAN-F1-CUBE-PRODUCTION-GRADE.md"
tags: [f1-cube, blueprint, phase-0, reproducibility]
---

# ADR-0003: Adopt blueprint-driven F1-cube scaffolding with pinned dependencies

## Status

`Accepted` (2026-11-28). Phase 0 engineering decision. Non-theorem ADR. Basis summary: `MEASURED: 8`, `MODEL: 8`, `FRONTIER: 2`.

## Provenance

- LexLean module: `none` (project scaffolding).
- Attestation: `none`.
- Test suite: `tests/f1_cube/` smoke tests, `docs/adr/_governance/check_adr_log.py`.
- Basis summary: `MEASURED: 8`, `MODEL: 8`, `FRONTIER: 2`.

## Context and Problem Statement

The source formulation identifies Phase 0 as blueprint and scoping, with a formal `blueprint.tex`, template initialization, and pinned dependencies. [MEASURED]

The repository already pins `leanprover/lean4:v4.16.0` and UOR-Framework `v0.5.2`; preserving those pins avoids toolchain drift. [MEASURED]

A blueprint separating mathematical prose from Lean code is the stated industry practice for reliable formalization. [MODEL]

The arithmetic and toric descriptions are still future formal targets, so this ADR governs structure only. [FRONTIER]

## Decision Drivers

1. **Mathematical traceability**: each prose item must name a Lean declaration [MODEL].
2. **Reproducible build**: toolchain and dependency pins must be authoritative [MEASURED].
3. **Incremental green state**: a smoke module must build before mathematical modules are added [MEASURED].
4. **Modularity**: arithmetic, toric, equivalence, and integration concerns must be separated [MODEL].

## Considered Alternatives

### Option 1: Lean blueprint plus pinned modular skeleton
- Pros: traceable dependency graph and stable baseline.
- Cons: setup cost before mathematics begins.
- Rejected: no — this is the chosen option.
- Basis: [MODEL]

### Option 2: Write Lean modules directly and document afterward
- Pros: immediate proof work.
- Cons: prose and code drift; dependency graph becomes implicit.
- Rejected because: it violates the source formulation's blueprint discipline.
- Basis: [MEASURED]

### Option 3: Keep a single monolithic cube file
- Pros: fewer files.
- Cons: weak boundaries and expensive audits.
- Rejected because: it does not scale to equivalence and integration work.
- Basis: [MODEL]

## Decision

We create Phase 0 scaffolding entirely inside this repository. [MODEL]

1. Add `docs/blueprint/` with `blueprint.tex` and generated site output. [MODEL]
2. Require every definition and theorem in the blueprint to carry `\lean{}`; every theorem to carry `\uses{}`. [MEASURED]
3. Preserve `lean-toolchain` and `lake-manifest.json` pins and add `tools.lock` for auxiliary tools. [MEASURED]
4. Add the modular `F1Cube/` skeleton and an `F1Cube/Smoke.lean` green-build witness. [MODEL]
5. Add cloud CI checks for blueprint link existence and smoke build. [MEASURED]
6. Leave arithmetic/toric equivalence content to ADR-0004. [FRONTIER]

## Consequences

### Positive

- The dependency graph is reviewable before proofs are written.
- Clean-checkout builds are reproducible.
- Later ADRs can point to stable module paths.

### Negative

- A blueprint build step and link checker must be maintained.
- No mathematical result is delivered in Phase 0.

### Neutral

- Existing `F1Square/` sources and proof-layer policy remain unchanged.
- The source formulation file remains immutable.

## Verification

- `lake build` succeeds with `F1Cube/Smoke.lean`.
- Blueprint link checker reports zero unresolved `\lean{}` targets.
- Auxiliary tool versions match `tools.lock`.
- ADR checker passes.

## Promotion Criteria

1. Blueprint is reviewed and all entries have `\lean{}` and `\uses{}` mappings.
2. Project skeleton and smoke file build green.
3. Dependency pins are current and verified.

## Links

- Source plan: [`docs/PLAN-F1-CUBE-PRODUCTION-GRADE.md`](../PLAN-F1-CUBE-PRODUCTION-GRADE.md)
- Source formulation: [`docs/F1 Cube Formulation.txt`](<../F1%20Cube%20Formulation.txt>)
- Phase gates: [`_governance/gates.md`](_governance/gates.md)

## Supersedes / Superseded by

- Supersedes: none
- Superseded by: none
