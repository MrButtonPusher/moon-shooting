# MAYA-MVG LexLean & PrismPM Verification Report

**Status**: ✅ PASSED

**Execution Timestamp**: `2026-11-25T14:59:31.371878+00:00`
**Mode**: `fast`
**Project**: `MAYA-MVG`
**Project Root**: `.`
**Schema**: `mayan-harness-report/1`

## 1. Executive Summary

| Metric | Value | Status |
|---|---:|---|
| Total checks | 12 | ✅ |
| Suites passed | 7 / 7 | ✅ |
| Benchmarks passed | 5 / 5 | ✅ |
| Canonical fingerprint | `sha256:a5ff7c00000797222bf17a77944181de10537a2e0618bd4e03453c1c7771916a` | ✅ |

## 2. Toolchain Metadata

| Pin | Value |
|---|---|
| `lean` | `leanprover/lean4:v4.32.2` |
| `lexlean` | `0.4.4` |
| `lexlean_language` | `1.2` |
| `lexlean_language_cli_default` | `1.0` |
| `prismpm` | `0.5.0` |
| `python` | `3.15.2` |

## 3. Suite Matrix

| ID | Name | Gate | Mode | Command | Status | Duration (s) |
|---|---|---|---|---|---|---:|
| TS-01 | Toolchain pin parity | PDR | fast/full/ci | `lexlean --version && prismpm --version && lean --version && tools.lock` | PASSED | 0.174437 |
| TS-02 | ADR conformance and hash lock | PDR | fast/full/ci | `python3 docs/adr/_governance/check_adr_log.py && accepted_hashes.json && witnesses/*` | PASSED | 0.045871 |
| TS-03 | LexLean lock parity | PDR | fast/full/ci | `lexlean lock --check` | PASSED | 0.720353 |
| TS-06 | Lean host build | PDR | fast/full/ci | `lake build` | PASSED | 0.176174 |
| TS-09 | Empirical unit suites | CDR | fast/full/ci | `python3 -m unittest discover -s tests -v` | PASSED | 0.838231 |
| TS-10 | Benchmark suites B1-B5 | CDR | fast/full/ci | `python3 benchmark_mayan_scaling.py` | PASSED | 0.052840 |
| TS-11 | Report replay and canonical fingerprint | SOW | fast/full/ci | `harness_common.build_report_payload (two passes; volatile fields excluded)` | PASSED | 0.000000 |

## 4. Benchmark Matrix

| ID | Name | Invariant | Threshold | Status | Duration (s) | Measurements |
|---|---|---|---|---|---:|---|
| B1 | Pure vigesimal rank weights | 20^i = [1,20,400,8000,160000] | exact equality | PASSED | 0.000006 | `{"actual":[1,20,400,8000,160000],"expected":[1,20,400,8000,160000],"index_range":[0,4]}` |
| B2 | Long Count correction identity | 20^i - w_i = 2*20^(i-1), i=2..4 | exact equality | PASSED | 0.000007 | `{"deltas":[40,800,16000],"expected_deltas":[40,800,16000],"index_range":[2,4],"long_count":[360,7200,144000],"pure":[400,8000,160000]}` |
| B3 | Calendar round equality | lcm(260,365) = 260*73 = 365*52 | exact equality | PASSED | 0.000005 | `{"260_times_73":18980,"365_times_52":18980,"expected":18980,"lcm":18980}` |
| B4 | Quinary digit roundtrip | 5*floor(d/5) + d mod 5 = d | exact equality over [0,9999] | PASSED | 0.001611 | `{"domain":[0,9999],"failures":0}` |
| B5 | Report determinism replay | canonical fingerprint stable with volatile fields excluded | exact equality | PASSED | 0.000265 | `{"fingerprint_a":"sha256:8344a0c6d4c18e2cbe757161c330d2f3973165c144372f778807174fabdb3118","fingerprint_b":"sha256:8344a0c6d4c18e2cbe757161c330d2f3973165c144372f778807174fabdb3118","volatile_fields_excluded":["timestamp","iso_time","duration_seconds","stdout_digest","stderr_digest"]}` |

## 5. Formal Evidence Audit

### Toolchain and semantics

| Key | Value |
|---|---|
| `lexlean_cli_default_semantics` | `blake3:fe8a55baee71f49857d4ff8e41462241778c38c6a55ad291c3aa6e9f900c7ae7` |
| `lexlean_compiler_semantics` | `blake3:5248555c24cb0990b4ed7b20b0780d94e5a83812fc9bad8b1de307649d998fd8` |
| `lexlean_language` | `1.2` |
| `lexlean_pin_semantics` | `blake3:5248555c24cb0990b4ed7b20b0780d94e5a83812fc9bad8b1de307649d998fd8` |
| `prismpm_compiler_semantics` | `4b3ed2378d6c43bb32a41d466cf140337e8b1cedc5e1f345aaf3395f488f63a9` |
| `prismpm_language` | `1.2` |

### Lockfile digests

| Lockfile | SHA-256 |
|---|---|
| `lexlean.lock` | `sha256:361692f421ffa620fd09047a420fdcdf5c6bdead18e6151381e9174fce42ac95` |
| `lexlean.prism.lock` | `sha256:45ab4e1f08f82ce9146d0ec7e4f7dd416adcb581727e8e41a2878f0ab714ee03` |
| `tools.lock` | `sha256:1085d65d5fdbfa43ba661a4577af90e1b88855564b33da1d817dea17c9da68d4` |

### Accepted ADR hashes

| ADR | Expected | Verified |
|---|---|---|
| `ADR-0001-adopt-lexlean-prismpm-dual-plane-verification.md` | `eb6d1998dc15b45670d30ce6196f13a7bd53a82b203880411db45c3503179564` | True |
| `ADR-0006-adopt-benchmark-test-harness-ci-reporting.md` | `ad8b788ef68c4e3e9ebb4f51889f9eb20c6705f9140a4c062c06423eaf6a88c5` | True |

### Attestations

- `none` — no formal verification attestation is asserted by this report.

### Source digests

| Source | SHA-256 |
|---|---|
| `MayanHost.lean` | `sha256:9606707d4fd8c4c7a69918060e39756ab4aeb0b3483404cb200283841c038198` |
| `src/Mayan.lex.tex` | `sha256:9dacfa7ac61030545a6a9efb2126cb6ff8c299791a7b7c98036da30525774f15` |

## 6. Provenance and Quarantine Statement

- Generated from executed commands and parsed evidence only.
- No FRONTIER premise is promoted by this report.
- Accepted ADR bytes are hash-verified by TS-02.
- Canonical fingerprint excludes volatile timestamps, measured durations, and captured-output digests (AMEND-0006-001).
- FRONTIER quarantine witnesses checked: 5; no FRONTIER premise promoted.
- TS-07 kernel verification was not executed in this mode; no new formal verification claim is made.

## 7. Failure Appendix

No failing suites.
