#!/usr/bin/env python3
"""Tiered MAYA-MVG verification harness (TS-01..TS-11) per ADR-0006.

Modes:
  --fast   local/pre-commit gate; no kernel verification, no release build
  --full   full gate including TS-07 kernel verification and attestations
  --ci     full gate with CI report paths and strict artifact assertions
  --hook   alias for --fast

No arguments defaults to --fast so that an accidental invocation never asserts
new formal verification.
"""
from __future__ import annotations

import json
import platform
import re
import shlex
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

from harness_common import (
    REPORTS,
    ROOT,
    build_report_payload,
    render_test_markdown,
    sha256_file,
    sha256_text,
    stamp,
    utc_now,
    write_report_set,
)

ADR_DIR = ROOT / "docs" / "adr"
GOV_DIR = ADR_DIR / "_governance"
WITNESS_DIR = GOV_DIR / "witnesses"
PY = "python3"

SUITES: list[dict[str, Any]] = [
    {
        "id": "TS-01",
        "name": "Toolchain pin parity",
        "gate": "PDR",
        "command": "lexlean --version && prismpm --version && lean --version && tools.lock",
        "commands": [["lexlean", "--version"], ["prismpm", "--version"], ["lean", "--version"]],
        "modes": ["fast", "full", "ci"],
        "display_mode": "fast/full/ci",
    },
    {
        "id": "TS-02",
        "name": "ADR conformance and hash lock",
        "gate": "PDR",
        "command": f"{PY} docs/adr/_governance/check_adr_log.py && accepted_hashes.json && witnesses/*",
        "commands": [[sys.executable, "docs/adr/_governance/check_adr_log.py"]],
        "modes": ["fast", "full", "ci"],
        "display_mode": "fast/full/ci",
    },
    {
        "id": "TS-03",
        "name": "LexLean lock parity",
        "gate": "PDR",
        "command": "lexlean lock --check",
        "commands": [["lexlean", "lock", "--check"]],
        "modes": ["fast", "full", "ci"],
        "display_mode": "fast/full/ci",
    },
    {
        "id": "TS-04",
        "name": "LexLean canonical format",
        "gate": "CDR",
        "command": "lexlean fmt --check --all",
        "commands": [["lexlean", "fmt", "--check", "--all"]],
        "modes": ["full", "ci"],
        "display_mode": "full/ci",
    },
    {
        "id": "TS-05",
        "name": "LexLean semantic check",
        "gate": "CDR",
        "command": "lexlean check --all",
        "commands": [["lexlean", "check", "--all"]],
        "modes": ["full", "ci"],
        "display_mode": "full/ci",
    },
    {
        "id": "TS-06",
        "name": "Lean host build",
        "gate": "PDR",
        "command": "lake build",
        "commands": [["lake", "build"]],
        "modes": ["fast", "full", "ci"],
        "display_mode": "fast/full/ci",
    },
    {
        "id": "TS-07",
        "name": "Kernel verification and attestation",
        "gate": "CDR",
        "command": "lexlean verify --all && artifacts/adr/*/verify.json",
        "commands": [["lexlean", "verify", "--all"]],
        "modes": ["full", "ci"],
        "display_mode": "full/ci",
    },
    {
        "id": "TS-08",
        "name": "PrismPM model check",
        "gate": "SOW",
        "command": "prismpm check",
        "commands": [["prismpm", "check"]],
        "modes": ["full", "ci"],
        "display_mode": "full/ci",
    },
    {
        "id": "TS-09",
        "name": "Empirical unit suites",
        "gate": "CDR",
        "command": f"{PY} -m unittest discover -s tests -v",
        "commands": [[sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"]],
        "modes": ["fast", "full", "ci"],
        "display_mode": "fast/full/ci",
    },
    {
        "id": "TS-10",
        "name": "Benchmark suites B1-B5",
        "gate": "CDR",
        "command": f"{PY} benchmark_mayan_scaling.py",
        "commands": [[sys.executable, "benchmark_mayan_scaling.py"]],
        "modes": ["fast", "full", "ci"],
        "display_mode": "fast/full/ci",
    },
    {
        "id": "TS-11",
        "name": "Report replay and canonical fingerprint",
        "gate": "SOW",
        "command": "harness_common.build_report_payload (two passes; volatile fields excluded)",
        "commands": [],
        "modes": ["fast", "full", "ci"],
        "display_mode": "fast/full/ci",
    },
]


def toml_values(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    return dict(re.findall(r'^([A-Za-z0-9_.-]+)\s*=\s*"([^"]*)"', text, re.M))


def bare_digest(path: Path) -> str:
    return sha256_file(path).split(":", 1)[1]


def collect_evidence() -> tuple[dict[str, Any], dict[str, str]]:
    tools = toml_values(ROOT / "tools.lock")
    lex_lock = toml_values(ROOT / "lexlean.lock")
    prism_lock = toml_values(ROOT / "lexlean.prism.lock")

    lockfiles = {
        name: {"sha256": sha256_file(ROOT / name)}
        for name in ("tools.lock", "lexlean.lock", "lexlean.prism.lock")
    }

    adr_hashes: dict[str, Any] = {}
    manifest_path = GOV_DIR / "accepted_hashes.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}
    for name, expected in sorted(manifest.items()):
        path = ADR_DIR / name
        actual = bare_digest(path) if path.exists() else ""
        adr_hashes[name] = {
            "expected": expected,
            "actual": actual,
            "verified": bool(actual) and actual == expected,
        }

    witnesses = []
    if WITNESS_DIR.exists():
        for path in sorted(WITNESS_DIR.glob("W-*.md")):
            text = path.read_text(encoding="utf-8")
            quarantined = "[FRONTIER]" in text and "not admitted as a premise" in text
            witnesses.append(
                {
                    "id": path.stem,
                    "file": str(path.relative_to(ROOT)),
                    "status": "quarantined" if quarantined else "invalid",
                }
            )

    source_files = (ROOT / "MayanHost.lean", ROOT / "src" / "Mayan.lex.tex")
    evidence: dict[str, Any] = {
        "lockfiles": lockfiles,
        "semantics": {
            "lexlean_language": tools.get("lexlean_language", "unknown"),
            "lexlean_compiler_semantics": lex_lock.get("compiler_semantics", "unknown"),
            "lexlean_pin_semantics": tools.get("lexlean_semantics", "unknown"),
            "lexlean_cli_default_semantics": tools.get("lexlean_cli_default_semantics", "unknown"),
            "prismpm_compiler_semantics": prism_lock.get("compiler_semantics", "unknown"),
            "prismpm_language": prism_lock.get("language", "unknown"),
        },
        "source_digests": {
            str(path.relative_to(ROOT)): sha256_file(path)
            for path in source_files
            if path.exists()
        },
        "adr_hashes": adr_hashes,
        "attestations": [],
        "frontier_witnesses": witnesses,
        "cli_versions": {},
    }
    toolchain = {
        "lexlean": tools.get("lexlean", "unknown"),
        "lexlean_language": tools.get("lexlean_language", "unknown"),
        "prismpm": tools.get("prismpm", "unknown"),
        "lean": tools.get("lean", "unknown"),
        "python": platform.python_version(),
    }
    return evidence, toolchain


def run_command(cmd: list[str]) -> tuple[int, str, str]:
    try:
        proc = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=900)
        return proc.returncode, proc.stdout, proc.stderr
    except FileNotFoundError as exc:
        return 127, "", f"missing executable: {cmd[0]} ({exc})"
    except subprocess.TimeoutExpired as exc:
        out = exc.stdout.decode() if isinstance(exc.stdout, bytes) else (exc.stdout or "")
        err = exc.stderr.decode() if isinstance(exc.stderr, bytes) else (exc.stderr or "")
        return 124, out, err + f"\ncommand timed out: {shlex.join(cmd)}"


def execute_suite(suite: dict[str, Any], mode: str, log_dir: Path) -> tuple[dict[str, Any], dict[str, str]]:
    start = time.perf_counter()
    stdout_chunks: list[str] = []
    stderr_chunks: list[str] = []
    returncode = 0
    for cmd in suite["commands"]:
        code, out, err = run_command(cmd)
        returncode = max(returncode, code)
        stdout_chunks.append(f"$ {shlex.join(cmd)}\nexit={code}\n{out}".rstrip())
        stderr_chunks.append(f"$ {shlex.join(cmd)}\nexit={code}\n{err}".rstrip())
    duration = time.perf_counter() - start
    stdout = "\n".join(stdout_chunks)
    stderr = "\n".join(stderr_chunks)
    log_dir.mkdir(parents=True, exist_ok=True)
    log_text = (
        f"SUITE: {suite['id']}\nCOMMAND: {suite['command']}\nEXIT: {returncode}\n"
        f"--- stdout ---\n{stdout}\n--- stderr ---\n{stderr}\n"
    )
    (log_dir / f"{suite['id']}.log").write_text(log_text, encoding="utf-8")
    record = {
        "id": suite["id"],
        "name": suite["name"],
        "gate": suite["gate"],
        "mode": suite["display_mode"],
        "command": suite["command"],
        "status": "PASSED" if returncode == 0 else "FAILED",
        "returncode": returncode,
        "duration_seconds": round(duration, 9),
        "stdout_digest": sha256_text(stdout),
        "stderr_digest": sha256_text(stderr),
        "selected_mode": mode,
    }
    return record, {"stdout": stdout, "stderr": stderr}


def assert_suite(
    suite_id: str,
    record: dict[str, Any],
    outputs: dict[str, str],
    errors: list[str],
    evidence: dict[str, Any],
    toolchain: dict[str, str],
    benchmarks: list[dict[str, Any]],
) -> None:
    stdout = outputs.get("stdout", "")
    stderr = outputs.get("stderr", "")

    if suite_id == "TS-01":
        lex_ok = "0.4.4" in stdout
        prism_ok = "0.5.0" in stdout
        lean_ok = "4.32.2" in stdout
        sem = evidence["semantics"]
        lock_ok = (
            toolchain["lexlean_language"] == "1.2"
            and sem["lexlean_language"] == "1.2"
            and sem["prismpm_language"] == "1.2"
        )
        if not lex_ok:
            errors.append("lexlean version pin 0.4.4 not observed")
        if not prism_ok:
            errors.append("prismpm version pin 0.5.0 not observed")
        if not lean_ok:
            errors.append("Lean version pin 4.32.2 not observed")
        if not lock_ok:
            errors.append("tools.lock / lexlean.lock / lexlean.prism.lock language parity failed")
        cli_language = re.search(r"(?im)^language\s+(\S+)", stdout)
        evidence["cli_versions"] = {
            "lexlean_language_cli_default": cli_language.group(1) if cli_language else "unknown",
            "note": "CLI default language is traceability only; active pin is lexlean.lock language 1.2.",
        }
        toolchain["lexlean_language_cli_default"] = (
            cli_language.group(1) if cli_language else "unknown"
        )

    elif suite_id == "TS-02":
        if not evidence["adr_hashes"]:
            errors.append("accepted ADR hash manifest is empty")
        unverified = [name for name, item in evidence["adr_hashes"].items() if not item["verified"]]
        if unverified:
            errors.append("accepted ADR hash mismatch: " + ", ".join(sorted(unverified)))
        for required in (
            "ADR-0001-adopt-lexlean-prismpm-dual-plane-verification.md",
            "ADR-0006-adopt-benchmark-test-harness-ci-reporting.md",
        ):
            if required not in evidence["adr_hashes"]:
                errors.append(f"missing hash manifest entry: {required}")
        witnesses = evidence["frontier_witnesses"]
        invalid = [w["id"] for w in witnesses if w["status"] != "quarantined"]
        if len(witnesses) != 5 or invalid:
            errors.append(
                f"FRONTIER quarantine invalid (count={len(witnesses)}, invalid={','.join(invalid)})"
            )

    elif suite_id == "TS-03":
        sem = evidence["semantics"]
        if sem["lexlean_compiler_semantics"] != sem["lexlean_pin_semantics"]:
            errors.append(
                "lexlean compiler semantics digest differs from tools.lock active language pin"
            )
        if sem["lexlean_language"] != "1.2" or sem["prismpm_language"] != "1.2":
            errors.append("lockfiles do not pin language 1.2")

    elif suite_id == "TS-07":
        expected = [ROOT / "artifacts" / "adr" / n / "verify.json" for n in ("0002", "0003")]
        for path in expected:
            if not path.exists():
                errors.append(f"missing attestation artifact: {path.relative_to(ROOT)}")
                continue
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
            except json.JSONDecodeError as exc:
                errors.append(f"invalid attestation JSON: {path.relative_to(ROOT)} ({exc})")
                continue
            if not isinstance(data, dict):
                errors.append(f"attestation is not a JSON object: {path.relative_to(ROOT)}")
                continue
            status = str(data.get("status", "PASSED")).upper()
            if status not in {"PASSED", "VERIFIED", "OK", "SUCCESS"}:
                errors.append(f"attestation status not accepted: {path.relative_to(ROOT)} ({status})")
        evidence["attestations"] = [
            {
                "adr": f"ADR-{n}",
                "path": str((ROOT / "artifacts" / "adr" / n / "verify.json").relative_to(ROOT)),
                "sha256": sha256_file(ROOT / "artifacts" / "adr" / n / "verify.json"),
            }
            for n in ("0002", "0003")
            if (ROOT / "artifacts" / "adr" / n / "verify.json").exists()
        ]

    elif suite_id == "TS-08":
        match = re.search(r"(?i)semantic\s+id\s*[:=]\s*([0-9a-f]+)", stdout)
        if match:
            evidence["prismpm_semantic_id"] = match.group(1)

    elif suite_id == "TS-10":
        path = REPORTS / "benchmark_latest.json"
        if not path.exists():
            errors.append("missing benchmark artifact: reports/benchmark_latest.json")
            return
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"invalid benchmark JSON: {exc}")
            return
        if payload.get("schema") != "mayan-harness-report/1":
            errors.append("benchmark artifact has unexpected schema")
        if payload.get("summary", {}).get("status") != "PASSED":
            errors.append("benchmark artifact verdict is not PASSED")
        found = {b.get("id") for b in payload.get("benchmarks", [])}
        expected = {"B1", "B2", "B3", "B4", "B5"}
        if found != expected:
            errors.append(f"benchmark ids mismatch: expected {sorted(expected)}, got {sorted(found)}")
        benchmarks.extend(payload.get("benchmarks", []))

    if stderr and record["returncode"] != 0 and not errors:
        errors.append("suite failed with non-zero exit; see failure appendix")


def replay_check(
    mode: str,
    records: dict[str, dict[str, Any]],
    benchmarks: list[dict[str, Any]],
    evidence: dict[str, Any],
    toolchain: dict[str, str],
    log_dir: Path,
) -> tuple[dict[str, Any], str, str]:
    def variant(duration: float) -> list[dict[str, Any]]:
        copied: list[dict[str, Any]] = []
        for record in records.values():
            item = dict(record)
            item["duration_seconds"] = duration
            copied.append(item)
        return copied

    first = build_report_payload(
        mode=mode,
        timestamp="20000101T000000Z",
        iso_time="2000-01-01T00:00:00+00:00",
        toolchain=toolchain,
        suites=variant(0.125),
        benchmarks=benchmarks,
        evidence=evidence,
    )
    second = build_report_payload(
        mode=mode,
        timestamp="20010101T000000Z",
        iso_time="2001-01-01T00:00:00+00:00",
        toolchain=toolchain,
        suites=variant(9.875),
        benchmarks=benchmarks,
        evidence=evidence,
    )
    first_fp = first["canonical_fingerprint"]
    second_fp = second["canonical_fingerprint"]
    ok = first_fp == second_fp
    detail = f"pass_a={first_fp}\npass_b={second_fp}\nstable={ok}\n"
    log_dir.mkdir(parents=True, exist_ok=True)
    (log_dir / "TS-11.log").write_text(detail, encoding="utf-8")
    record = {
        "id": "TS-11",
        "name": "Report replay and canonical fingerprint",
        "gate": "SOW",
        "mode": "fast/full/ci",
        "command": "harness_common.build_report_payload (two passes; volatile fields excluded)",
        "status": "PASSED" if ok else "FAILED",
        "returncode": 0 if ok else 1,
        "duration_seconds": 0.0,
        "stdout_digest": sha256_text(detail),
        "stderr_digest": sha256_text("" if ok else "canonical fingerprint drift"),
        "selected_mode": mode,
        "canonical_fingerprint_a": first_fp,
        "canonical_fingerprint_b": second_fp,
    }
    return record, first_fp, second_fp


def parse_mode(argv: list[str]) -> tuple[str, int | None]:
    flags = set(argv)
    valid = {"--fast", "--full", "--ci", "--hook"}
    if not flags:
        return "fast", None
    if not flags <= valid or len(flags) > 1:
        print("ERROR: expected one of --fast, --full, --ci, --hook", file=sys.stderr)
        return "", 2
    if "--hook" in flags:
        return "fast", None
    return next(iter(flags)).removeprefix("--"), None


def main(argv: list[str] | None = None) -> int:
    mode, early_exit = parse_mode(list(argv if argv is not None else sys.argv[1:]))
    if early_exit is not None:
        return early_exit

    iso = utc_now().isoformat()
    stamp_value = stamp()
    log_dir = REPORTS / "logs" / stamp_value
    evidence, toolchain = collect_evidence()
    benchmarks: list[dict[str, Any]] = []
    records: dict[str, dict[str, Any]] = {}

    for suite in SUITES:
        if suite["id"] == "TS-11" or mode not in suite["modes"]:
            continue
        record, outputs = execute_suite(suite, mode, log_dir)
        errors: list[str] = []
        assert_suite(suite["id"], record, outputs, errors, evidence, toolchain, benchmarks)
        if record["returncode"] != 0:
            errors.append(f"command exit {record['returncode']}")
        if errors:
            record["status"] = "FAILED"
            record["errors"] = errors
        records[suite["id"]] = record
        icon = "PASS" if record["status"] == "PASSED" else "FAIL"
        print(f"{suite['id']}: {icon} — {suite['name']}")
        for error in errors:
            print(f"  - {error}", file=sys.stderr)

    replay_record, _fp_a, _fp_b = replay_check(mode, records, benchmarks, evidence, toolchain, log_dir)
    records["TS-11"] = replay_record
    print(f"TS-11: {'PASS' if replay_record['status'] == 'PASSED' else 'FAIL'} — Report replay")

    ordered_suites = [records[s["id"]] for s in SUITES if s["id"] in records]
    payload = build_report_payload(
        mode=mode,
        timestamp=stamp_value,
        iso_time=iso,
        toolchain=toolchain,
        suites=ordered_suites,
        benchmarks=benchmarks,
        evidence=evidence,
        provenance=[
            "Generated from executed commands and parsed evidence only.",
            "No FRONTIER premise is promoted by this report.",
            "Accepted ADR bytes are hash-verified by TS-02.",
            "Canonical fingerprint excludes volatile timestamps, measured durations, and captured-output digests (AMEND-0006-001).",
        ],
    )
    write_report_set(
        payload,
        stamp_value,
        json_latest="test_report_latest.json",
        json_stamped="test_report_{stamp}.json",
        md_latest="TEST_REPORT_LATEST.md",
        md_stamped="TEST_REPORT_{stamp}.md",
        markdown=render_test_markdown(payload),
    )
    (REPORTS / "latest_results.json").write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    (REPORTS / "latest_report.md").write_text(
        render_test_markdown(payload), encoding="utf-8"
    )

    verdict = payload["summary"]["status"]
    print(f"verdict: {verdict}")
    print(f"canonical fingerprint: {payload['canonical_fingerprint']}")
    print(f"reports: reports/TEST_REPORT_LATEST.md, reports/test_report_latest.json")
    return 0 if verdict == "PASSED" else 1


if __name__ == "__main__":
    raise SystemExit(main())
