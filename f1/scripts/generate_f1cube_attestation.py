#!/usr/bin/env python3
"""Generate the F1Cube Phase 1 axiom attestation report.

Runs scripts/audit_f1cube.lean through the pinned Lean kernel and writes
reports/f1_cube/0004-Cube-verify.json plus a Markdown companion. The report
covers asserted scaffolding theorems only; it explicitly does not claim that
CubeEquivalenceStatement is inhabited or that RH is proved.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "scripts" / "audit_f1cube.lean"
REPORT_DIR = ROOT / "reports" / "f1_cube"
ALLOWED_AXIOMS = {"propext", "Quot.sound"}
FORBIDDEN_MARKERS = ("sorryAx", "ofReduceBool", "trustCompiler")


def report_timestamp() -> str:
    """Reproducible timestamp: SOURCE_DATE_EPOCH, else the tools.lock date."""
    epoch = os.environ.get("SOURCE_DATE_EPOCH")
    if epoch:
        return datetime.fromtimestamp(int(epoch), timezone.utc).isoformat(timespec="seconds")
    lock = ROOT / "tools.lock"
    if lock.exists():
        date = json.loads(lock.read_text()).get("generated", "1970-01-01")
        return f"{date}T00:00:00+00:00"
    return "1970-01-01T00:00:00+00:00"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def parse(output: str) -> list[dict]:
    theorems: list[dict] = []
    none_match = re.compile(r"'([^']+)' does not depend on any axioms")
    with_axioms = re.compile(r"'?([A-Za-z0-9_.]+)'? depends on axioms: \[([^]]*)\]")
    for line in output.splitlines():
        if match := none_match.search(line):
            theorems.append({"name": match.group(1), "axioms": []})
        elif match := with_axioms.search(line):
            axioms = [part.strip() for part in match.group(2).split(",") if part.strip()]
            theorems.append({"name": match.group(1), "axioms": axioms})
    return theorems


def require_lake() -> None:
    """Fail closed: an attestation must come from the kernel, never cached output."""
    if shutil.which("lake") is None:
        raise SystemExit("FAIL: lake is unavailable; attestation cannot fall back to cached output")


def main() -> None:
    require_lake()
    proc = subprocess.run(
        ["lake", "env", "lean", "--tstack=16000000", str(AUDIT.relative_to(ROOT))],
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    output = proc.stdout
    theorems = parse(output)
    forbidden_output = [
        line for line in output.splitlines() if any(marker in line for marker in FORBIDDEN_MARKERS)
    ]
    nonminimal = [
        theorem
        for theorem in theorems
        if any(axiom not in ALLOWED_AXIOMS for axiom in theorem["axioms"])
    ]
    ok = proc.returncode == 0 and bool(theorems) and not forbidden_output and not nonminimal
    checked_at = report_timestamp()

    payload = {
        "schema": "uor/f1-cube-attestation/v1",
        "adr": "ADR-0004",
        "checked_at": checked_at,
        "audit_script": str(AUDIT.relative_to(ROOT)),
        "audit_script_sha256": sha256(AUDIT),
        "command": "lake env lean --tstack=16000000 scripts/audit_f1cube.lean",
        "exit_code": proc.returncode,
        "toolchain_digest": sha256(ROOT / "lean-toolchain"),
        "theorems": theorems,
        "allowed_axioms": sorted(ALLOWED_AXIOMS),
        "forbidden_output": forbidden_output,
        "nonminimal_theorems": nonminimal,
        "status": "AXIOM_CLEAN" if ok else "FAIL",
        "equivalence_witness_asserted": False,
        "rh_status": "NOT_EVALUATED",
        "note": "Covers asserted Phase 1 scaffolding theorems only. CubeEquivalenceStatement remains unproved.",
        "raw_output": output,
    }
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    (REPORT_DIR / "0004-Cube-verify.json").write_text(json.dumps(payload, indent=2) + "\n")

    lines = [
        "# F1Cube Phase 1 Attestation — ADR-0004",
        "",
        f"**Checked:** {checked_at}  ",
        f"**Status:** `{payload['status']}`  ",
        "**Scope:** asserted scaffolding theorems only; the equivalence proposition is not inhabited by this report.",
        "",
        "| Theorem | Axioms |",
        "| :--- | :--- |",
    ]
    for theorem in theorems:
        axioms = ", ".join(theorem["axioms"]) or "none"
        lines.append(f"| `{theorem['name']}` | `{axioms}` |")
    lines.extend(
        [
            "",
            f"- Equivalence witness asserted: `{str(payload['equivalence_witness_asserted']).lower()}`",
            f"- RH status: `{payload['rh_status']}`",
            "",
            "This report is generated; do not hand-edit it.",
            "",
        ]
    )
    (REPORT_DIR / "0004-Cube-verify.md").write_text("\n".join(lines))

    print(f"attestation: {payload['status']} ({len(theorems)} theorems)")
    print(f"Report: {REPORT_DIR / '0004-Cube-verify.json'}")
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
