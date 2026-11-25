#!/usr/bin/env python3
"""Deterministic scaling benchmarks B1..B5 for MAYA-MVG (ADR-0006).

The suite is dependency-free and emits both machine-readable JSON and a
human-readable Markdown report under reports/.
"""
from __future__ import annotations

import math
import platform
import sys
import time
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))

from harness_common import (  # noqa: E402
    REPORTS,
    build_report_payload,
    render_benchmark_markdown,
    stamp,
    utc_now,
    write_report_set,
)

PURE_WEIGHTS = [1, 20, 400, 8000, 160000]
LONG_COUNT_WEIGHTS = [1, 20, 360, 7200, 144000]
DIGIT_DOMAIN = 10000


def _b1() -> tuple[bool, dict[str, Any]]:
    actual = [20 ** i for i in range(5)]
    return actual == PURE_WEIGHTS, {
        "expected": PURE_WEIGHTS,
        "actual": actual,
        "index_range": [0, 4],
    }


def _b2() -> tuple[bool, dict[str, Any]]:
    deltas = [PURE_WEIGHTS[i] - LONG_COUNT_WEIGHTS[i] for i in range(2, 5)]
    expected = [2 * 20 ** (i - 1) for i in range(2, 5)]
    return deltas == expected, {
        "index_range": [2, 4],
        "pure": PURE_WEIGHTS[2:5],
        "long_count": LONG_COUNT_WEIGHTS[2:5],
        "deltas": deltas,
        "expected_deltas": expected,
    }


def _b3() -> tuple[bool, dict[str, Any]]:
    lcm = math.lcm(260, 365)
    return lcm == 18980 == 260 * 73 == 365 * 52, {
        "lcm": lcm,
        "260_times_73": 260 * 73,
        "365_times_52": 365 * 52,
        "expected": 18980,
    }


def _b4() -> tuple[bool, dict[str, Any]]:
    failures = [d for d in range(DIGIT_DOMAIN) if 5 * (d // 5) + d % 5 != d]
    return not failures, {
        "domain": [0, DIGIT_DOMAIN - 1],
        "failures": len(failures),
    }


def _b5() -> tuple[bool, dict[str, Any]]:
    def synthetic(duration: float) -> list[dict[str, Any]]:
        return [
            {
                "id": "B5-REF",
                "name": "Report replay reference",
                "gate": "SOW",
                "mode": "benchmark",
                "command": "synthetic-identical-results",
                "status": "PASSED",
                "duration_seconds": duration,
            }
        ]

    first = build_report_payload(
        mode="replay-check",
        timestamp="20000101T000000Z",
        iso_time="2000-01-01T00:00:00+00:00",
        toolchain={},
        suites=synthetic(0.125),
        benchmarks=[],
        evidence={},
        provenance=["Determinism reference only."],
    )
    second = build_report_payload(
        mode="replay-check",
        timestamp="20010101T000000Z",
        iso_time="2001-01-01T00:00:00+00:00",
        toolchain={},
        suites=synthetic(9.875),
        benchmarks=[],
        evidence={},
        provenance=["Determinism reference only."],
    )
    first_fp = first["canonical_fingerprint"]
    second_fp = second["canonical_fingerprint"]
    return first_fp == second_fp, {
        "fingerprint_a": first_fp,
        "fingerprint_b": second_fp,
        "volatile_fields_excluded": [
            "timestamp",
            "iso_time",
            "duration_seconds",
            "stdout_digest",
            "stderr_digest",
        ],
    }


BENCHMARKS = [
    ("B1", "Pure vigesimal rank weights", "20^i = [1,20,400,8000,160000]", "exact equality", _b1),
    ("B2", "Long Count correction identity", "20^i - w_i = 2*20^(i-1), i=2..4", "exact equality", _b2),
    ("B3", "Calendar round equality", "lcm(260,365) = 260*73 = 365*52", "exact equality", _b3),
    ("B4", "Quinary digit roundtrip", "5*floor(d/5) + d mod 5 = d", "exact equality over [0,9999]", _b4),
    ("B5", "Report determinism replay", "canonical fingerprint stable with volatile fields excluded", "exact equality", _b5),
]


def run_benchmarks() -> list[dict[str, Any]]:
    results: list[dict[str, Any]] = []
    for bench_id, name, invariant, threshold, fn in BENCHMARKS:
        start = time.perf_counter()
        try:
            ok, measurements = fn()
        except Exception as exc:  # fail closed on any benchmark exception
            ok, measurements = False, {"error": type(exc).__name__, "message": str(exc)}
        duration = time.perf_counter() - start
        results.append(
            {
                "id": bench_id,
                "name": name,
                "invariant": invariant,
                "threshold": threshold,
                "status": "PASSED" if ok else "FAILED",
                "duration": round(duration, 9),
                "measurements": measurements,
            }
        )
        print(f"{bench_id}: {results[-1]['status']} ({duration:.6f}s)")
    return results


def main() -> int:
    iso = utc_now().isoformat()
    stamp_value = stamp()
    benchmarks = run_benchmarks()
    payload = build_report_payload(
        mode="benchmark",
        timestamp=stamp_value,
        iso_time=iso,
        toolchain={"python": platform.python_version(), "mode": "benchmark-only"},
        suites=[],
        benchmarks=benchmarks,
        evidence={
            "source_digests": {},
            "attestations": [],
            "frontier_witnesses": [],
            "adr_hashes": {},
            "lockfiles": {},
            "semantics": {},
        },
        provenance=[
            "B1-B5 executed from source with exact thresholds.",
            "No FRONTIER premise is promoted by this benchmark report.",
            "Reports are generated from execution results only.",
        ],
    )
    write_report_set(
        payload,
        stamp_value,
        json_latest="benchmark_latest.json",
        json_stamped="benchmark_{stamp}.json",
        md_latest="BENCHMARK_REPORT_LATEST.md",
        md_stamped="BENCHMARK_REPORT_{stamp}.md",
        markdown=render_benchmark_markdown(payload),
    )
    (REPORTS / "benchmark_results.json").write_text(
        '{"schema": "mayan-benchmark-legacy/1", "status": "' + payload["summary"]["status"] + '"}\n',
        encoding="utf-8",
    )
    print(f"benchmark verdict: {payload['summary']['status']}")
    print(f"canonical fingerprint: {payload['canonical_fingerprint']}")
    return 0 if payload["summary"]["status"] == "PASSED" else 1


if __name__ == "__main__":
    raise SystemExit(main())
