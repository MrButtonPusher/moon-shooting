# MAYA-MVG Benchmark & Scaling Report

**Status**: ✅ PASSED

**Execution Timestamp**: `2026-11-25T14:59:33.377256+00:00`
**Mode**: `benchmark`
**Project**: `MAYA-MVG`
**Schema**: `mayan-harness-report/1`

## 1. Executive Summary

| Metric | Value | Status |
|---|---:|---|
| Benchmarks passed | 5 / 5 | ✅ |
| Canonical fingerprint | `sha256:788430f706dfd888aaf62016d5b0e8d3e59783ca6d7b0b9078c5885db250da69` | ✅ |

## 2. Benchmark Matrix

| ID | Name | Invariant | Threshold | Status | Duration (s) | Measurements |
|---|---|---|---|---|---:|---|
| B1 | Pure vigesimal rank weights | 20^i = [1,20,400,8000,160000] | exact equality | PASSED | 0.000006 | `{"actual":[1,20,400,8000,160000],"expected":[1,20,400,8000,160000],"index_range":[0,4]}` |
| B2 | Long Count correction identity | 20^i - w_i = 2*20^(i-1), i=2..4 | exact equality | PASSED | 0.000007 | `{"deltas":[40,800,16000],"expected_deltas":[40,800,16000],"index_range":[2,4],"long_count":[360,7200,144000],"pure":[400,8000,160000]}` |
| B3 | Calendar round equality | lcm(260,365) = 260*73 = 365*52 | exact equality | PASSED | 0.000005 | `{"260_times_73":18980,"365_times_52":18980,"expected":18980,"lcm":18980}` |
| B4 | Quinary digit roundtrip | 5*floor(d/5) + d mod 5 = d | exact equality over [0,9999] | PASSED | 0.001611 | `{"domain":[0,9999],"failures":0}` |
| B5 | Report determinism replay | canonical fingerprint stable with volatile fields excluded | exact equality | PASSED | 0.000265 | `{"fingerprint_a":"sha256:8344a0c6d4c18e2cbe757161c330d2f3973165c144372f778807174fabdb3118","fingerprint_b":"sha256:8344a0c6d4c18e2cbe757161c330d2f3973165c144372f778807174fabdb3118","volatile_fields_excluded":["timestamp","iso_time","duration_seconds","stdout_digest","stderr_digest"]}` |

## 3. Determinism Statement

B5 compares two report synthesis passes using identical logical results with different timestamps and measured durations. The canonical fingerprint excludes those volatile fields, so a stable digest proves replay determinism without freezing wall-clock data.

## 4. Provenance Statement

- Benchmarks are executed from source; no result is hand-authored.
- All measurements are deterministic within tolerance and bounded by exact thresholds.
- No FRONTIER premise is promoted by this benchmark report.
