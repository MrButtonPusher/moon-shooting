---
adr: "0006"
title: "Adopt a tiered benchmark test harness with automated human-readable CI/CD reporting"
status: Accepted
date: 2026-11-25
deciders: [Formal Verification, Ethnomathematics Review, Empirical Testing, Governance/Compliance]
consulted: [Ethnomathematics Review, Multiplicity Theory Group, Phase Mirror Governance Board]
workstream: C
gate: TRR
lexlean_module: none
attestation: none
supersedes: []
superseded_by: []
source_plan: "docs/PLAN-benchmark-test-harness-ci-reporting.md"
tags: [mayan, benchmark, test-harness, ci-cd, reporting, lexlean, prismpm]
---

# ADR-0006: Adopt a tiered benchmark test harness with automated human-readable CI/CD reporting

## Status

`Accepted` (2026-11-25). Acceptance was recorded by explicit project-owner instruction to replicate the Kuramoto harness/reporting pattern for MAYA-MVG [MEASURED]. Independent per-role sign-off was not available in this environment and is not asserted [MEASURED]. This is a non-theorem governance record; SHA-256 is locked in `docs/adr/_governance/accepted_hashes.json` [MEASURED]. Basis summary: `MEASURED: 27`, `MODEL: 27`, `FRONTIER: 4`.

## Provenance

- Source plan: [`../PLAN-benchmark-test-harness-ci-reporting.md`](<../PLAN-benchmark-test-harness-ci-reporting.md>) [MEASURED].
- Reference implementation: `/run/media/multiplic/AGI/prismagi/mount/SUBSYSTEMS/kuramoto-protocol-r3/run_tests.py`, `benchmark_kuramoto_scaling.py`, `.github/workflows/verify-test.yml`, and `reports/` [MEASURED].
- Reference governance: Kuramoto ADR-0024, ADR-0025, and ADR-0026 at `/home/multiplic/adr/03_accepted/` [MEASURED].
- Attestation: `none`; this decision governs process and does not assert a Lean proof [MEASURED].
- Hash lock: `docs/adr/_governance/accepted_hashes.json` [MEASURED].
- Basis summary: `MEASURED: 27`, `MODEL: 27`, `FRONTIER: 4`.

## Context and Problem Statement

MAYA-MVG now has pinned toolchains, an ADR conformance checker, empirical suites, a benchmark scaffold, and a CI-ready repository layout, but lacks the production reporting layer demonstrated in the Kuramoto reference subsystem [MEASURED]. Without a single-command harness, a stale lockfile, missing attestation, or benchmark regression can be invisible to reviewers until after a release decision [MODEL].

Kuramoto solves this with a unified runner that executes a suite registry, generates timestamped JSON and Markdown evidence, uploads reports on every CI outcome, and injects human-readable summaries into the GitHub job summary [MEASURED]. ADR-0025 established zero-drift living documentation; ADR-0026 established tiered local/CI stress testing with fail-closed gates [MEASURED].

MAYA-MVG needs the same discipline, adapted to Mayan invariants and strengthened with ADR hash checks and FRONTIER quarantine assertions [MODEL]. The current round is a governance decision only; no new harness execution or formal verification is asserted [MEASURED].

## Decision Drivers

1. Human-readable reports must be generated from executed commands, not manually rewritten [MODEL].
2. Missing evidence, stale locks, unknown statuses, and unresolved thresholds must fail closed [MEASURED].
3. Local feedback must be fast; full verification and benchmark stress belong in CI or on-demand runs [MODEL].
4. Reports must be dual-format: machine-readable JSON for automation and Markdown for humans [MEASURED].
5. Timestamped reports and `latest` aliases must coexist, with a replay-stable canonical fingerprint [MODEL].
6. CI must publish reports even when a job fails and surface them in the job summary [MEASURED].
7. No FRONTIER claim may be promoted through a reporting shortcut [MODEL].
8. All writes and hooks remain confined to the Mayan target folder [MEASURED].
9. Accepted ADR bytes must be hash-verified on every harness run [MEASURED].
10. The design must avoid secrets, deployment credentials, and external network dependencies in the verification job [MODEL].

## Considered Alternatives

### Option 1: Manual Markdown reports and ad-hoc script invocation (rejected)

- Pros: Minimal setup; no new orchestration code.
- Cons: Documentation drifts from source; no deterministic replay; no fail-closed artifact audit [MODEL].
- Rejected because: drivers 1, 2, and 5 are unmet.
- Basis: [MODEL]

### Option 2: Rely only on raw CI logs (rejected)

- Pros: Zero report-generation code.
- Cons: Logs are ephemeral, hard for non-specialists to interpret, and not content-addressed [MODEL].
- Rejected because: drivers 3 and 4 are unmet.
- Basis: [MODEL]

### Option 3: Use generic Lean documentation generation (rejected)

- Pros: Produces API documentation for Lean libraries.
- Cons: Ignores LexLean glossaries, PrismPM checks, Mayan benchmarks, ADR hashes, and FRONTIER witnesses [MEASURED].
- Rejected because: the Kuramoto reference demonstrates that a domain-specific runner is required.
- Basis: [MEASURED]

### Option 4: Tiered unified harness with dual reports and CI publication (chosen)

- Pros: Single source of truth; fail-closed gates; deterministic evidence; accessible reports; reusable pattern from ADR-0025/0026.
- Cons: Additional Python orchestration and report schema to maintain; full mode incurs kernel verification time.
- Rejected: no — this is the chosen option.
- Basis: [MODEL]

### Option 5: Auto-stage every generated report on every commit (rejected as default)

- Pros: Maximum documentation freshness.
- Cons: Surprising working-tree mutations and noisy commits.
- Rejected as default; allowed only behind an explicit `MAYA_AUTO_STAGE_REPORTS=1` switch [FRONTIER].
- Basis: [FRONTIER]

## Decision

We adopt a tiered benchmark test harness and automated reporting pipeline for MAYA-MVG:

1. `run-tests.sh` is the confined shell entry point and `run_tests.py` is the single orchestrator with `--fast`, `--full`, `--ci`, and benchmark-only modes [MODEL].
2. A fixed suite registry TS-01 through TS-11 covers toolchain pins, ADR conformance/hash lock, LexLean lock parity, canonical format, semantic check, host build, kernel verification, PrismPM check, unit suites, benchmarks, and report replay [MODEL].
3. Benchmark suites B1–B5 assert exact Mayan invariants: pure weights, Long Count correction, calendar round, quinary digit roundtrip, and deterministic report replay [MODEL].
4. Every run emits `mayan-harness-report/1` JSON and human-readable Markdown, each in `latest` and timestamped form under `reports/` [MODEL].
5. Canonical fingerprints exclude volatile timestamps and sort keys, so an identical result set replays to the same digest [MODEL].
6. A GitHub Actions workflow uses pinned actions, path filters, concurrency cancellation, `if: always()` artifact upload, and `$GITHUB_STEP_SUMMARY` publication [MEASURED].
7. The pre-commit hook runs only the fast tier; report staging is opt-in and confined to `reports/` [MODEL].
8. Unknown command status, missing attestation, stale lock, missing witness, or failed hash check is a hard failure [MEASURED].
9. The harness never promotes a `[FRONTIER]` claim to a premise and never writes outside the target folder [MEASURED].
10. This ADR is a process decision only; implementation and execution are deferred to the phases in the source plan [MEASURED].

## Consequences

### Positive

- Reviewers receive a stable, human-readable evidence report on every CI run [MODEL].
- Auditors receive machine-readable ledgers with command digests, durations, and artifact identities [MODEL].
- Documentation drift is structurally prevented because reports are synthesized from execution results [MEASURED].
- Fail-closed gates prevent stale locks or missing attestations from being hidden by green summaries [MEASURED].
- The Kuramoto pattern is reused rather than reinvented, reducing governance divergence [MODEL].

### Negative

- Full mode inherits Lean kernel verification latency from the formal plane [MEASURED].
- The report schema and replay logic add maintenance surface [MODEL].
- Timestamped report retention requires an explicit pruning policy to bound disk growth [FRONTIER].

### Neutral

- ADR-0004 and ADR-0005 remain unaffected and still require their own attestations [MODEL].
- No release publication, signing, or deployment action is authorized by this ADR [MEASURED].
- The Kuramoto reference subsystem is read-only in this decision [MEASURED].

## Verification

- After implementation, `python3 run_tests.py --fast` must pass TS-01, TS-02, TS-03, TS-06, TS-09, TS-10, and TS-11 [MODEL].
- After implementation, `python3 run_tests.py --ci` must pass all suites and publish both Markdown reports to the job summary [MODEL].
- `reports/TEST_REPORT_LATEST.md` and `reports/BENCHMARK_REPORT_LATEST.md` must contain status, suite matrix, benchmark matrix, and evidence audit sections [MODEL].
- Two identical runs must produce the same canonical fingerprint after volatile fields are excluded [MODEL].
- A deliberately stale lock or missing ADR hash entry must produce a non-zero exit and a `FAILED` Markdown report [MEASURED].
- No formal verification result is claimed by this ADR; attestation evidence remains governed by ADR-0002 and ADR-0003 [MEASURED].

## Promotion Criteria

1. The harness implementation is completed under the Mayan target folder.
2. Fast, full, and CI modes each pass with complete report output.
3. Timestamped and `latest` reports are generated and uploaded by CI.
4. Canonical fingerprint replay is demonstrated on an idempotent rerun.
5. TRR exit evidence is filed under `reports/` without modifying accepted ADRs.

## Links

- Source plan: [`../PLAN-benchmark-test-harness-ci-reporting.md`](<../PLAN-benchmark-test-harness-ci-reporting.md>).
- Foundational decision: [`ADR-0001-adopt-lexlean-prismpm-dual-plane-verification.md`](ADR-0001-adopt-lexlean-prismpm-dual-plane-verification.md).
- Formal core decisions: [`ADR-0002-formalize-mayan-vigesimal-core.md`](ADR-0002-formalize-mayan-vigesimal-core.md), [`ADR-0003-formalize-long-count-calendar.md`](ADR-0003-formalize-long-count-calendar.md).
- Governance gates: [`_governance/gates.md`](_governance/gates.md).
- Language amendment: [`_governance/amendments.md`](_governance/amendments.md).
- Reference implementation: `/run/media/multiplic/AGI/prismagi/mount/SUBSYSTEMS/kuramoto-protocol-r3/`.
- Reference governance: `/home/multiplic/adr/03_accepted/ADR-0024-kuramoto-delayed-sync-test-harness.md`, `ADR-0025-lexlean-prismpm-automated-doc-harness.md`, `ADR-0026-kuramoto-high-oscillator-multi-delay-stress-benchmark-ci.md`.

## Supersedes / Superseded by

- Supersedes: none
- Superseded by: none
