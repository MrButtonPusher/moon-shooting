#!/usr/bin/env python3
"""Shared report primitives for the MAYA-MVG harness (ADR-0006).

This module is intentionally dependency-free so the same report synthesis can be
used by the runner, the benchmark suite, and CI replay checks.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
REPORTS = ROOT / "reports"
SCHEMA = "mayan-harness-report/1"
PROJECT = "MAYA-MVG"

# Values that vary between otherwise identical executions.  Excluding them (at
# every depth) makes the canonical fingerprint replay-stable (AMEND-0006-001).
CANONICAL_EXCLUDE = {
    "timestamp",
    "iso_time",
    "duration_seconds",
    "duration",
    "stdout_digest",
    "stderr_digest",
    "canonical_fingerprint",
    "canonical_fingerprint_a",
    "canonical_fingerprint_b",
}


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def stamp(value: datetime | None = None) -> str:
    return (value or utc_now()).strftime("%Y%m%dT%H%M%SZ")


def sha256_text(text: str) -> str:
    return "sha256:" + hashlib.sha256(text.encode("utf-8")).hexdigest()


def sha256_file(path: Path | str) -> str:
    return sha256_text(Path(path).read_text(encoding="utf-8"))


def digest_obj(obj: Any) -> str:
    canonical = json.dumps(obj, sort_keys=True, separators=(",", ":"))
    return sha256_text(canonical)


def scrub(text: str) -> str:
    """Remove home paths and credential-shaped material from captured output."""
    home = os.path.expanduser("~")
    if home:
        text = text.replace(home, "~")
    text = re.sub(
        r"(?i)(github_pat_[A-Za-z0-9_]+|gh[oprs]_[A-Za-z0-9]+)",
        "[REDACTED_TOKEN]",
        text,
    )
    text = re.sub(
        r"(?i)((?:token|password|secret|api[_-]?key)\s*[=:]\s*)\S+",
        r"\1[REDACTED]",
        text,
    )
    return text


def _strip_volatile(value: Any) -> Any:
    """Recursively remove volatile fields at any depth of the report."""
    if isinstance(value, dict):
        return {
            k: _strip_volatile(v)
            for k, v in value.items()
            if k not in CANONICAL_EXCLUDE and not k.endswith("_digest")
        }
    if isinstance(value, list):
        return [_strip_volatile(item) for item in value]
    return value


def canonical_payload(payload: dict[str, Any]) -> dict[str, Any]:
    stripped = _strip_volatile(payload)
    return stripped if isinstance(stripped, dict) else {}


def fingerprint(payload: dict[str, Any]) -> str:
    canonical = json.dumps(canonical_payload(payload), sort_keys=True, separators=(",", ":"))
    return sha256_text(canonical)


def build_report_payload(
    *,
    mode: str,
    iso_time: str,
    timestamp: str,
    toolchain: dict[str, Any],
    suites: list[dict[str, Any]],
    benchmarks: list[dict[str, Any]],
    evidence: dict[str, Any],
    provenance: list[str] | None = None,
) -> dict[str, Any]:
    """Build a report with a replay-stable canonical fingerprint."""
    suite_total = len(suites)
    suite_passed = sum(1 for s in suites if s.get("status") == "PASSED")
    benchmark_total = len(benchmarks)
    benchmark_passed = sum(1 for b in benchmarks if b.get("status") == "PASSED")
    total = suite_total + benchmark_total
    passed = suite_passed + benchmark_passed
    failed = total - passed
    status = "PASSED" if total > 0 and failed == 0 else "FAILED"

    payload: dict[str, Any] = {
        "schema": SCHEMA,
        "project": PROJECT,
        "project_root": ".",
        "mode": mode,
        "timestamp": timestamp,
        "iso_time": iso_time,
        "toolchain": toolchain,
        "suites": suites,
        "benchmarks": benchmarks,
        "evidence": evidence,
        "summary": {
            "total": total,
            "passed": passed,
            "failed": failed,
            "status": status,
            "suite_total": suite_total,
            "suite_passed": suite_passed,
            "benchmark_total": benchmark_total,
            "benchmark_passed": benchmark_passed,
        },
        "provenance": provenance
        or [
            "Generated from executed commands and parsed evidence only.",
            "No FRONTIER premise is promoted by this report.",
            "Accepted ADR bytes are hash-verified by TS-02.",
        ],
    }
    payload["canonical_fingerprint"] = fingerprint(payload)
    return payload


def _cell(value: Any) -> str:
    return str(value).replace("|", "\\|").replace("\n", " ")


def _banner(status: str) -> str:
    return {"PASSED": "✅ PASSED", "FAILED": "❌ FAILED"}.get(status, f"⚠️ {status}")


def _compact(obj: Any) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"))


def render_test_markdown(payload: dict[str, Any]) -> str:
    summary = payload["summary"]
    toolchain = payload["toolchain"]
    evidence = payload.get("evidence", {})
    lines = [
        "# MAYA-MVG LexLean & PrismPM Verification Report",
        "",
        f"**Status**: {_banner(summary['status'])}",
        "",
        f"**Execution Timestamp**: `{payload['iso_time']}`",
        f"**Mode**: `{payload['mode']}`",
        f"**Project**: `{payload['project']}`",
        f"**Project Root**: `{payload['project_root']}`",
        f"**Schema**: `{payload['schema']}`",
        "",
        "## 1. Executive Summary",
        "",
        "| Metric | Value | Status |",
        "|---|---:|---|",
        f"| Total checks | {summary['total']} | {'✅' if summary['failed'] == 0 else '❌'} |",
        f"| Suites passed | {summary['suite_passed']} / {summary['suite_total']} | {'✅' if summary['suite_passed'] == summary['suite_total'] else '❌'} |",
        f"| Benchmarks passed | {summary['benchmark_passed']} / {summary['benchmark_total']} | {'✅' if summary['benchmark_passed'] == summary['benchmark_total'] else '❌'} |",
        f"| Canonical fingerprint | `{payload['canonical_fingerprint']}` | ✅ |",
        "",
        "## 2. Toolchain Metadata",
        "",
        "| Pin | Value |",
        "|---|---|",
    ]
    for key, value in sorted(toolchain.items()):
        lines.append(f"| `{key}` | `{_cell(value)}` |")
    lines += ["", "## 3. Suite Matrix", "", "| ID | Name | Gate | Mode | Command | Status | Duration (s) |", "|---|---|---|---|---|---|---:|"]
    for suite in payload["suites"]:
        lines.append(
            "| {id} | {name} | {gate} | {mode} | `{command}` | {status} | {duration:.6f} |".format(
                id=_cell(suite.get("id", "")),
                name=_cell(suite.get("name", "")),
                gate=_cell(suite.get("gate", "")),
                mode=_cell(suite.get("mode", "")),
                command=_cell(suite.get("command", "")),
                status=_cell(suite.get("status", "")),
                duration=float(suite.get("duration_seconds", 0.0)),
            )
        )
    lines += ["", "## 4. Benchmark Matrix", "", "| ID | Name | Invariant | Threshold | Status | Duration (s) | Measurements |", "|---|---|---|---|---|---:|---|"]
    for bench in payload["benchmarks"]:
        lines.append(
            "| {id} | {name} | {inv} | {thr} | {status} | {duration:.6f} | `{measurements}` |".format(
                id=_cell(bench.get("id", "")),
                name=_cell(bench.get("name", "")),
                inv=_cell(bench.get("invariant", "")),
                thr=_cell(bench.get("threshold", "")),
                status=_cell(bench.get("status", "")),
                duration=float(bench.get("duration", 0.0)),
                measurements=_compact(bench.get("measurements", {})),
            )
        )
    lines += ["", "## 5. Formal Evidence Audit", "", "### Toolchain and semantics", "", "| Key | Value |", "|---|---|"]
    semantics = evidence.get("semantics", {})
    for key, value in sorted(semantics.items()):
        lines.append(f"| `{key}` | `{_cell(value)}` |")
    lines += ["", "### Lockfile digests", "", "| Lockfile | SHA-256 |", "|---|---|"]
    for key, value in sorted(evidence.get("lockfiles", {}).items()):
        lines.append(f"| `{key}` | `{_cell(value.get('sha256', ''))}` |")
    lines += ["", "### Accepted ADR hashes", "", "| ADR | Expected | Verified |", "|---|---|---|"]
    for key, value in sorted(evidence.get("adr_hashes", {}).items()):
        lines.append(f"| `{key}` | `{_cell(value.get('expected', ''))}` | {_cell(value.get('verified', False))} |")
    attestations = evidence.get("attestations", [])
    lines += ["", "### Attestations", ""]
    if attestations:
        for att in attestations:
            lines.append(f"- `{_cell(att)}`")
    else:
        lines.append("- `none` — no formal verification attestation is asserted by this report.")
    lines += ["", "### Source digests", "", "| Source | SHA-256 |", "|---|---|"]
    for key, value in sorted(evidence.get("source_digests", {}).items()):
        lines.append(f"| `{key}` | `{_cell(value)}` |")
    lines += [
        "",
        "## 6. Provenance and Quarantine Statement",
        "",
    ]
    for item in payload.get("provenance", []):
        lines.append(f"- {item}")
    witnesses = evidence.get("frontier_witnesses", [])
    lines.append(f"- FRONTIER quarantine witnesses checked: {len(witnesses)}; no FRONTIER premise promoted.")
    if all(s.get("id") != "TS-07" for s in payload["suites"]):
        lines.append("- TS-07 kernel verification was not executed in this mode; no new formal verification claim is made.")
    lines += ["", "## 7. Failure Appendix", ""]
    failures = [s for s in payload["suites"] if s.get("status") != "PASSED"]
    if failures:
        lines += ["| Suite | Status | stderr digest | Log |", "|---|---|---|---|"]
        for suite in failures:
            log_rel = f"logs/{payload['timestamp']}/{suite.get('id', 'unknown')}.log"
            lines.append(
                f"| `{_cell(suite.get('id'))}` | {_cell(suite.get('status'))} | `{_cell(suite.get('stderr_digest', ''))}` | [`{log_rel}`]({log_rel}) |"
            )
    else:
        lines.append("No failing suites.")
    lines.append("")
    return "\n".join(lines)


def render_benchmark_markdown(payload: dict[str, Any]) -> str:
    summary = payload["summary"]
    lines = [
        "# MAYA-MVG Benchmark & Scaling Report",
        "",
        f"**Status**: {_banner(summary['status'])}",
        "",
        f"**Execution Timestamp**: `{payload['iso_time']}`",
        f"**Mode**: `{payload['mode']}`",
        f"**Project**: `{payload['project']}`",
        f"**Schema**: `{payload['schema']}`",
        "",
        "## 1. Executive Summary",
        "",
        "| Metric | Value | Status |",
        "|---|---:|---|",
        f"| Benchmarks passed | {summary['benchmark_passed']} / {summary['benchmark_total']} | {'✅' if summary['benchmark_passed'] == summary['benchmark_total'] else '❌'} |",
        f"| Canonical fingerprint | `{payload['canonical_fingerprint']}` | ✅ |",
        "",
        "## 2. Benchmark Matrix",
        "",
        "| ID | Name | Invariant | Threshold | Status | Duration (s) | Measurements |",
        "|---|---|---|---|---|---:|---|",
    ]
    for bench in payload["benchmarks"]:
        lines.append(
            "| {id} | {name} | {inv} | {thr} | {status} | {duration:.6f} | `{measurements}` |".format(
                id=_cell(bench.get("id", "")),
                name=_cell(bench.get("name", "")),
                inv=_cell(bench.get("invariant", "")),
                thr=_cell(bench.get("threshold", "")),
                status=_cell(bench.get("status", "")),
                duration=float(bench.get("duration", 0.0)),
                measurements=_compact(bench.get("measurements", {})),
            )
        )
    lines += [
        "",
        "## 3. Determinism Statement",
        "",
        "B5 compares two report synthesis passes using identical logical results with different "
        "timestamps and measured durations. The canonical fingerprint excludes those volatile "
        "fields, so a stable digest proves replay determinism without freezing wall-clock data.",
        "",
        "## 4. Provenance Statement",
        "",
        "- Benchmarks are executed from source; no result is hand-authored.",
        "- All measurements are deterministic within tolerance and bounded by exact thresholds.",
        "- No FRONTIER premise is promoted by this benchmark report.",
        "",
    ]
    return "\n".join(lines)


def write_report_set(
    payload: dict[str, Any],
    stamp_value: str,
    *,
    json_latest: str,
    json_stamped: str,
    md_latest: str,
    md_stamped: str,
    markdown: str,
) -> None:
    REPORTS.mkdir(parents=True, exist_ok=True)
    serialized = json.dumps(payload, indent=2, sort_keys=True) + "\n"
    (REPORTS / json_latest).write_text(serialized, encoding="utf-8")
    (REPORTS / json_stamped.format(stamp=stamp_value)).write_text(serialized, encoding="utf-8")
    (REPORTS / md_latest).write_text(markdown, encoding="utf-8")
    (REPORTS / md_stamped.format(stamp=stamp_value)).write_text(markdown, encoding="utf-8")
