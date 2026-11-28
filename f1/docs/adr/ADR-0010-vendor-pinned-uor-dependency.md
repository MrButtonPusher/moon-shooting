---
adr: "0010"
title: "Vendor the pinned UOR Lean dependency for reproducible offline builds"
status: Accepted
date: 2026-11-28
deciders: [Formal Verification, Release Engineering, Independent Auditor]
consulted: [Lean Toolchain Group, Mathematical Board, Empirical Testing]
workstream: F1-Cube
gate: P3
lexlean_module: none
attestation: none
supersedes: []
superseded_by: []
source_plan: "docs/PLAN-F1-CUBE-PRODUCTION-GRADE.md"
tags: [f1-cube, phase-3, dependencies, reproducibility]
---

# ADR-0010: Vendor the pinned UOR Lean dependency for reproducible offline builds

## Status

`Accepted` (2026-11-28). Non-theorem dependency and CI reproducibility decision. It changes no accepted mathematical body, promotes no claim, and does not enter P3. Basis summary: `MEASURED: 4`, `MODEL: 3`, `FRONTIER: 0`.

## Provenance

- LexLean module: `none` (build reproducibility; no mathematical result).
- Attestation: `none`. All theorem attestations remain generated from kernel output.
- Test suite: `lake build`, `scripts/honesty_audit.sh`, report regeneration drift check.
- Basis summary: `MEASURED: 4`, `MODEL: 3`, `FRONTIER: 0`.

## Context and Problem Statement

The Lean package pins `uor` to release tag `v0.5.2`, resolved revision `392c7f91e202cf7d119997ac14497444416ed2ce`, in `lake-manifest.json`. [MEASURED]

The upstream repository `https://github.com/UOR-Foundation/UOR-Framework` currently answers `404` to an unauthenticated public clone, so a clean checkout cannot materialize the pinned dependency from the network. [MEASURED]

Branch protection requires the `CI` context on every pull request, and GitHub only discovers workflow files at the repository root. A root shim is required to report that context while all F₁ production stays under `f1/`. [MEASURED]

Without a committed dependency source, CI cannot build the library, regenerate attestations from kernel output, or satisfy the required status check; any shortcut that skips those checks would make the merge gate dishonest. [MODEL]

## Decision Drivers

1. Keep the exact pinned dependency revision, not a newer or approximated one.
2. Make a clean public checkout build with no unavailable private network resource.
3. Preserve `#print axioms` attestations as kernel-generated evidence.
4. Keep every governance artifact hash-locked and append-only.

## Considered Alternatives

### Option 1: Relax branch protection to skip `CI`

- Pros: the PR can merge immediately.
- Cons: removes the required evidence gate and contradicts the accepted branch-protection closure.
- Rejected because: a merge without kernel-attested checks is not production-grade evidence.
- Basis: [MODEL]

### Option 2: Trust a cached `.lake/packages/uor` directory in CI

- Pros: no source changes inside `f1/`.
- Cons: the cache is an environment artifact with no hash-locked provenance and may silently differ from the pinned revision.
- Rejected because: replay must be reproducible from committed evidence, not from an untracked local cache.
- Basis: [MODEL]

### Option 3: Commit the exact pinned `uor` Lean sources and use a path dependency

- Pros: deterministic, offline-capable, hash-lockable, and preserves the pinned revision.
- Cons: adds vendored source files to the repository.
- Rejected: no — this is the chosen option.
- Basis: [MEASURED]

## Decision

1. Copy the `lean4/` subtree, `lakefile.lean`, `lean-toolchain`, and the empty `lake-manifest.json` from the pinned `uor` revision into `f1/vendor/uor/`.
2. Record the exact origin revision, tag, and per-file SHA-256 digests in `f1/vendor/uor/PROVENANCE.md`.
3. Change `f1/lakefile.lean` from the Git requirement to `require uor from "vendor/uor"` and regenerate `f1/lake-manifest.json` from the vendored path dependency.
4. Add a root `.github/workflows/ci.yml` shim that mirrors the authoritative `f1/.github/workflows/ci.yml` with `working-directory: f1` and `lake-package-directory: f1`, so the required `CI` context is reported.
5. Pin the root shim, the Lake configuration/manifest, and every vendored file in `tools.lock` in the same change.
6. Update `CONTRIBUTING.md` so the replay prerequisite is the committed vendor tree, not an untracked `.lake` cache.

This decision authorizes dependency reproducibility and CI wiring only. It does not close GAP-1 or any other gap, enter P3, add a theorem, change the axiom subset, promote a claim, or evaluate the RH bridge.

## Consequences

### Positive

- A clean public checkout builds the exact pinned `uor` sources without network access.
- CI can regenerate every attestation from the kernel and report the required `CI` context.
- The vendored tree is append-only evidence with a recorded origin and digests.

### Negative

- The vendored `uor` Lean sources are mirrored in this repository and must be updated only by a new ADR.
- Any change to the vendor tree requires the same-change `tools.lock` update and a fresh review.

### Neutral

- No accepted ADR body is edited in place.
- No `Classical.choice`, custom axiom, or forbidden marker is introduced.
- All seven F1Cube claims and the RH bridge remain `NOT_EVALUATED`.

## Verification

- `lake build F1Square F1Cube` succeeds from a fresh copy without `.lake/`.
- `bash scripts/honesty_audit.sh` passes with the vendored dependency.
- All three attestation generators produce `AXIOM_CLEAN` reports.
- `python3 docs/adr/_governance/check_tools_lock.py` verifies the vendored digests and root shim digest.
- The root `CI` context passes on the pull request before merge.

## Promotion Criteria

1. This non-theorem ADR is Accepted and hash-locked in the same change as the vendor tree and lock update.
2. Both registered reviewers sign the acceptance record.
3. A fresh checkout builds and the generated reports are byte-identical.

## Links

- Vendor provenance: [`vendor/uor/PROVENANCE.md`](../../vendor/uor/PROVENANCE.md)
- Root CI shim: [`../../../.github/workflows/ci.yml`](../../../.github/workflows/ci.yml)
- Lake configuration: [`lakefile.lean`](../../lakefile.lean)
- Branch protection record: [`_governance/branch-protection.md`](_governance/branch-protection.md)
- Voting procedure: [`_governance/voting.md`](_governance/voting.md)

## Supersedes / Superseded by

- Supersedes: none
- Superseded by: none
