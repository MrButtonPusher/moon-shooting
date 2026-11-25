# Plan: Industry-Grade Benchmark Test Harness and Automated Human-Readable CI/CD Reporting for MAYA-MVG

**Project:** MAYA-MVG — Mayan Vigesimal Mathematics, Multiplicity Theory, and Phase Mirror Governance
**Target folder (single source of production):** `/run/media/multiplic/AGI/prismagi/mount/MOONSHOT/mayan/`
**Governing architecture:** [`adr/ADR-0001-adopt-lexlean-prismpm-dual-plane-verification.md`](adr/ADR-0001-adopt-lexlean-prismpm-dual-plane-verification.md)
**Implementation decision:** [`adr/ADR-0006-adopt-benchmark-test-harness-ci-reporting.md`](adr/ADR-0006-adopt-benchmark-test-harness-ci-reporting.md)
**Source research (immutable):** [`../Mayan Math Multiplicity Governance Report.md`](<../Mayan Math Multiplicity Governance Report.md>)
**Reference subsystem:** `/run/media/multiplic/AGI/prismagi/mount/SUBSYSTEMS/kuramoto-protocol-r3/`
**Date:** 2026-11-25
**Status:** Implemented — ADR-0006 accepted by project-owner instruction; independent role sign-off not asserted. Local fast gate and benchmark reports are green; full/CI verification remains fail-closed until attestations exist.

---

## 0. Scope Boundary and Non-Spoliation Contract

1. **Containment:** Every produced file, report, log, cache, and generated artifact lives under the Mayan target folder. No sibling project is modified.
2. **Reference-only use:** The Kuramoto subsystem is read as a pattern source only. No file in `/run/media/multiplic/AGI/prismagi/mount/SUBSYSTEMS/kuramoto-protocol-r3/` is edited, staged, or committed.
3. **Report immutability:** `Mayan Math Multiplicity Governance Report.md` remains unchanged and content-addressed by its recorded baseline hash.
4. **Fail-closed defaults:** Missing thresholds, missing attestations, stale locks, and unresolved FRONTIER premises evaluate to `false`.
5. **Documentation-from-execution:** Human-readable reports are generated from executed commands and parsed evidence, never hand-authored from memory.
6. **Append-only governance:** This plan is governed by ADR-0006. Changes to accepted ADRs require a superseding record, not silent edits.

---

## 1. Executive Summary

The Kuramoto reference subsystem demonstrates a mature pattern: a single Python runner orchestrates the formal toolchain, executes deterministic empirical suites, captures machine-readable ledgers, and synthesizes human-readable Markdown reports that are uploaded to CI and injected into the GitHub job summary.

MAYA-MVG currently has a scaffolded runner (`run_tests.py`), benchmark script (`benchmark_mayan_scaling.py`), empirical suites, ADR conformance checker, and pinned LexLean/PrismPM configuration. What is missing is the production-grade layer: tiered execution modes, invariant-to-suite mapping, canonical report replay, timestamped evidence retention, CI publication, and fail-closed artifact audit.

This plan establishes that layer without executing or asserting new formal verification. Its deliverable is governance and design: a plan and ADR that authorize the later implementation.

---

## 2. Reference Pattern Adopted from Kuramoto

The following Kuramoto artifacts were inspected and used as the design reference:

| Reference artifact | Pattern adopted |
|---|---|
| `run_tests.py` | Single-command orchestration, suite registry, command duration capture, JSON + Markdown generation, `latest` plus timestamped copies. |
| `benchmark_kuramoto_scaling.py` | Named benchmark suites, explicit thresholds, deterministic seeds, measured durations, structured verdicts. |
| `.github/workflows/verify-test.yml` | Path-filtered triggers, concurrency cancellation, toolchain setup, `if: always()` artifact upload, Markdown injection into `$GITHUB_STEP_SUMMARY`. |
| `reports/TEST_REPORT_LATEST.md` | Status badge, executive summary, suite matrix, module/property matrix, attestation and artifact audit. |
| `reports/STRESS_BENCHMARK_LATEST.md` | Dedicated human-readable benchmark report with invariant validations and throughput tables. |
| ADR-0024 / ADR-0025 / ADR-0026 | Production test harness, automated documentation engine, and CI/CD stress-benchmark governance. |

Adaptations for MAYA-MVG:
- Mayan uses language `1.2`, LexLean `0.4.4`, Lean `v4.32.2`, and PrismPM `0.5.0`.
- Mayan benchmarks focus on vigesimal weights, Long Count correction, calendar-round identity, and digit roundtrip rather than Kuramoto DDE dynamics.
- Mayan adds ADR hash-lock verification and FRONTIER quarantine checks as first-class gates.
- Mayan defaults pre-commit report staging to off; an explicit operator switch may enable it.

---

## 3. Objectives and Design Principles

| ID | Objective | Best-practice basis |
|---|---|---|
| O-01 | One command runs all deterministic gates and emits both report formats. | Single source of truth; reproducible developer ergonomics. |
| O-02 | Reports are generated from captured command results, not hand-written claims. | Zero-drift living documentation. |
| O-03 | Every suite has an ID, command, expected artifact, threshold, duration, and verdict. | Test registries and auditability. |
| O-04 | Missing evidence fails closed. | Fail-closed safety; SA-11 / SI-7 style integrity controls. |
| O-05 | `latest` and timestamped reports are retained; canonical fingerprint excludes volatile timestamps. | Non-repudiation plus idempotent replay. |
| O-06 | CI uploads reports even on failure and publishes Markdown to the job summary. | Continuous visibility; no hidden red builds. |
| O-07 | Local pre-commit is fast; full verification and stress benchmarks run in CI or on demand. | Tiered feedback; bounded developer latency. |
| O-08 | No tool, hook, or report writes outside the Mayan folder. | Containment contract from ADR-0001. |
| O-09 | FRONTIER claims never become premises through reporting shortcuts. | Provenance discipline. |
| O-10 | Accepted ADR bytes are hash-locked and checked by the harness. | Append-only decision log integrity. |

---

## 4. Harness Architecture

### 4.1 Entry points

| Entry point | Purpose |
|---|---|
| `run-tests.sh` | Shell wrapper that confines `cwd` to the project root and invokes `python3 run_tests.py`. |
| `run_tests.py` | Suite registry, executor, parser, report generator, fail-closed verdict engine. |
| `benchmark_mayan_scaling.py` | Deterministic benchmark suites B1–B5 with structured JSON verdicts. |
| `.githooks/pre-commit` | Fast gate; optional report staging via `MAYA_AUTO_STAGE_REPORTS=1`. |
| `.github/workflows/verify-test.yml` | CI gate; full verification, artifact upload, job summary publication. |

### 4.2 Runner modes

| Mode | Command | Scope |
|---|---|---|
| Fast | `python3 run_tests.py --fast` | TS-01, TS-02, TS-03, TS-06, TS-09, TS-10, TS-11. No kernel verification, no release build. |
| Full | `python3 run_tests.py --full` | TS-01 through TS-11, including attestation and PrismPM checks. |
| CI | `python3 run_tests.py --ci` | Full mode plus CI-specific report paths and strict artifact assertions. |
| Benchmark-only | `python3 benchmark_mayan_scaling.py` | B1–B5 only; emits `reports/benchmark_latest.*`. |

Unknown flags must fail closed with exit code `2`.

### 4.3 Suite registry

| Suite | Name | Command / source | Gate | Mode |
|---|---|---|---|---|
| TS-01 | Toolchain pin parity | `lexlean --version`, `prismpm --version`, `lean --version`, `tools.lock` | PDR | fast/full |
| TS-02 | ADR conformance and hash lock | `python3 docs/adr/_governance/check_adr_log.py` + manifest check | PDR | fast/full |
| TS-03 | LexLean lock parity | `lexlean lock --check` | PDR | fast/full |
| TS-04 | LexLean canonical format | `lexlean fmt --check --all` | CDR | full |
| TS-05 | LexLean semantic check | `lexlean check --all` | CDR | full |
| TS-06 | Lean host build | `lake build` | PDR | fast/full |
| TS-07 | Kernel verification and attestation | `lexlean verify --all` + `artifacts/adr/*/verify.json` | CDR | full |
| TS-08 | PrismPM model check | `prismpm check` | SOW | full |
| TS-09 | Empirical unit suites | `python3 -m unittest discover -s tests -v` | CDR | fast/full |
| TS-10 | Benchmark suites | `python3 benchmark_mayan_scaling.py` | CDR | fast/full |
| TS-11 | Report replay and canonical fingerprint | Re-run report synthesis excluding volatile fields | SOW | fast/full |

A suite passes only when its command exits `0` **and** its declared artifact assertions pass. A timeout, parse error, missing artifact, or unknown status is `FAIL`.

### 4.4 Benchmark suites

| ID | Name | Invariant / property | Threshold |
|---|---|---|---|
| B1 | Pure vigesimal rank weights | `20^i = [1,20,400,8000,160000]` for `i=0..4` | exact equality |
| B2 | Long Count correction identity | `20^i − w_i = 2·20^(i−1)` for `i=2..4`, `w=[1,20,360,7200,144000]` | exact equality |
| B3 | Calendar round equality | `lcm(260,365) = 18980 = 260·73 = 365·52` | exact equality |
| B4 | Quinary digit roundtrip | `5·⌊d/5⌋ + (d − 5·⌊d/5⌋) = d` for `d ∈ [0,9999]` | exact equality |
| B5 | Report determinism | Canonical fingerprint stable across two synthesis passes on identical results | exact equality |

Benchmarks use fixed seeds/counts, record wall-clock duration, and never mutate source files.

---

## 5. Reporting Contract

### 5.1 Machine-readable JSON

Schema: `mayan-harness-report/1`

Top-level fields:
- `schema`, `project`, `mode`, `timestamp`, `iso_time`, `toolchain`
- `suites`: array of `{id, name, command, status, duration, stdout_digest, stderr_digest}`
- `benchmarks`: array of `{id, name, invariant, status, duration, measurements}`
- `evidence`: attestation IDs, lock digests, source/semantic digests, ADR hash manifest entries
- `summary`: `{total, passed, failed, status}`
- `canonical_fingerprint`: SHA-256 over the report with `timestamp`/`iso_time`, measured durations, and captured-output digests removed at every depth, with keys sorted (see `AMEND-0006-001`)

Outputs:
- `reports/test_report_latest.json`
- `reports/test_report_<YYYYMMDDTHHMMSS>.json`
- `reports/benchmark_latest.json`
- `reports/benchmark_<YYYYMMDDTHHMMSS>.json`

### 5.2 Human-readable Markdown

Outputs:
- `reports/TEST_REPORT_LATEST.md`
- `reports/TEST_REPORT_<YYYYMMDDTHHMMSS>.md`
- `reports/BENCHMARK_REPORT_LATEST.md`
- `reports/BENCHMARK_REPORT_<YYYYMMDDTHHMMSS>.md`
- `reports/logs/<timestamp>/<suite-id>.log`

Required sections:
1. Status banner: `✅ PASSED` / `❌ FAILED` / `⚠️ INCONCLUSIVE`
2. Metadata: timestamp, mode, project root, toolchain pins, language `1.2`
3. Executive summary table
4. Suite matrix with exact commands, verdicts, and durations
5. Benchmark matrix with invariants, measurements, and thresholds
6. Formal evidence audit: attestation, lockfiles, ADR hashes, report fingerprint
7. Provenance and quarantine statement
8. Failure appendix with captured stderr digests and log links

Markdown must be deterministic apart from the timestamp header and must never embed secrets, absolute home paths, or network tokens.

---

## 6. CI/CD Integration

### 6.1 Workflow

Create `.github/workflows/verify-test.yml` with:
- Triggers on `push` and `pull_request` to `main`/`master`, path filters matching Mayan source/config/harness/docs, and `workflow_dispatch`.
- `concurrency.group` keyed by workflow and ref; `cancel-in-progress: true`.
- Pinned setup actions: `actions/checkout@v4`, `actions/setup-python@v5`, `leanprover/lean4-action@v1`, `actions/upload-artifact@v4`.
- Python `3.11`; install only declared dependencies from `tools.lock`.
- Run `python3 run_tests.py --ci`.
- Upload `reports/` with `if: always()`.
- Append `reports/TEST_REPORT_LATEST.md` and `reports/BENCHMARK_REPORT_LATEST.md` to `$GITHUB_STEP_SUMMARY`.
- No registry credentials, signing keys, or deployment secrets in the verification job.

### 6.2 Pre-commit

The hook runs `--fast`, aborts on any failure, and by default does not stage reports. If `MAYA_AUTO_STAGE_REPORTS=1`, it stages only files under `reports/` after a green run. Full verification remains a CI gate.

### 6.3 Retention

- Keep all timestamped reports for the current audit window.
- Prune only by an explicit retention command; never delete the latest reports or accepted evidence.
- Artifacts are content-addressed by their report fingerprint where applicable.

---

## 7. Implementation Phases

| Phase | Deliverable | Exit criterion |
|---|---|---|
| P0 — Guardrails | Confirm containment, toolchain pins, source hash, ADR acceptance | TS-01/02/03 green |
| P1 — Runner | Implement `--fast/--full/--ci`, suite registry, fail-closed parser | Suite matrix complete; unknown status impossible |
| P2 — Benchmarks | Implement B1–B5 structured results | All thresholds exact and deterministic |
| P3 — Reports | Implement JSON + Markdown synthesis and replay | Fingerprint stable on rerun |
| P4 — CI/Hooks | Add workflow, pre-commit fast gate, artifact upload | CI summary contains both Markdown reports |
| P5 — Acceptance | Record evidence, hash-lock accepting ADR if needed, update index | TRR exit review filed under `reports/` |

No phase executes or asserts new formal verification until its corresponding spec modules and attestations are accepted by their own ADRs.

---

## 8. Traceability Matrix

| Evidence | Source | ADR | Harness suite |
|---|---|---|---|
| Pure rank weights 1/20/400/8000/160000 | Report §Vigesimal arithmetic | ADR-0002 | B1, TS-09 |
| Long Count anomaly 360 vs 400 | Report §Long Count | ADR-0003 | B2, TS-09 |
| Calendar round 18,980 | Report §Calendar cycles | ADR-0003 | B3, TS-09 |
| Quinary digit decomposition | Report §Vigesimal glyphs | ADR-0002 | B4, TS-09 |
| ADR log integrity | `docs/adr/_governance/` | ADR-0001 / ADR-0006 | TS-02 |
| Toolchain pin parity | `tools.lock`, `lexlean.lock`, `lexlean.prism.lock` | ADR-0001 + AMEND-0001-001 | TS-01/03 |
| FRONTIER quarantine | `docs/adr/_governance/witnesses/` | ADR-0001 | TS-02 assertion |

---

## 9. Risks and Mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| Report drift | False claims in docs | Generate Markdown from executed results only. |
| Stale lockfile | Invalid verification stack | TS-03 fails before any proof claim is emitted. |
| Non-deterministic report hash | Auditors cannot replay | Exclude volatile fields; sort keys; TS-11 replay. |
| CI secret exposure | Compliance breach | No secrets in verification job; reports scrub absolute/home paths. |
| Pre-commit latency | Developer friction | Fast mode excludes kernel verification and release build. |
| Auto-staging surprises | Unwanted commits | Default off; explicit env switch required. |
| FRONTIER smuggling | Unfalsifiable premise | TS-02 checks witness presence and tag discipline; harness never promotes tags. |
| Toolchain drift | Semantic divergence | Pinned versions and digests in `tools.lock`; TS-01 fails on mismatch. |

---

## 10. Non-Goals

- No new formal proofs, Lean modules, or kernel attestations are produced by this plan.
- No new FRONTIER premise is admitted.
- No PrismPM release publication or deployment is performed.
- No sibling project, including the Kuramoto reference, is modified.
- No acceptance of ADR-0004 or ADR-0005 is implied; those theorem-shaped records remain pending their own evidence.

---

## 11. Decision and Next Steps

1. Accept and hash-lock ADR-0006. **Done.**
2. Implement the runner and benchmark contract. **Done.**
3. Add the CI workflow and pre-commit hook after local reports are stable. **Done.**
4. Run the local fast gate and benchmark suite; retain evidence under `reports/`. **Done.**
5. Run a full/CI harness pass only after formal verification is authorized; retain attestations and file the TRR exit review. **Pending authorization.**
6. Only then update theorem-shaped ADR statuses if their own attestations exist.
