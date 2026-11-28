#!/usr/bin/env python3
r"""Generate the F1Cube Phase 2 integration axiom attestation.

Runs scripts/audit_f1cube_integration.lean through the pinned Lean kernel and
writes reports/f1_cube/0005-Faces-verify.json plus a Markdown companion.

The report certifies axiom hygiene of asserted theorems only. It explicitly does
not assert boundary decomposition, face-lattice refinement, an equivalence
witness, or any Riemann Hypothesis implication.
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
AUDIT = ROOT / "scripts" / "audit_f1cube_integration.lean"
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

EXPECTED_THEOREMS = [
    "UOR.Bridge.F1Cube.smoke_identity",
    "UOR.Bridge.F1Cube.Arithmetic.f1c_arithmetic_axis_count",
    "UOR.Bridge.F1Cube.Toric.f1c_toric_ray_count",
    "UOR.Bridge.F1Cube.Equivalence.f1c_equivalence_bijective",
    "UOR.Bridge.F1Cube.Integration.f1c_boundary_face_count",
    "UOR.Bridge.F1Cube.Integration.f1c_face_projection_preserves_coordinates",
    "UOR.Bridge.F1Cube.Integration.f1c_vertex_on_face_example",
    "UOR.Bridge.F1Cube.Integration.f1c_square_crux_stays_none",
    "UOR.Bridge.F1Cube.Cycles.f1c_cycleAppend_assoc",
    "UOR.Bridge.F1Cube.Cycles.f1c_cycleEmpty_left",
    "UOR.Bridge.F1Cube.Cycles.f1c_cycleEmpty_right",
]

SOURCE_MODULES = [
    "F1Cube/Integration/Faces.lean",
    "F1Cube/Cycles/Fundamentals.lean",
]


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
    names = [theorem["name"] for theorem in theorems]
    missing = [name for name in EXPECTED_THEOREMS if name not in names]
    unexpected = [name for name in names if name not in EXPECTED_THEOREMS]
    duplicate = sorted({name for name in names if names.count(name) > 1})
    forbidden_output = [
        line for line in output.splitlines() if any(marker in line for marker in FORBIDDEN_MARKERS)
    ]
    nonminimal = [
        theorem
        for theorem in theorems
        if any(axiom not in ALLOWED_AXIOMS for axiom in theorem["axioms"])
    ]
    ok = (
        proc.returncode == 0
        and len(theorems) == len(EXPECTED_THEOREMS)
        and not missing
        and not unexpected
        and not duplicate
        and not forbidden_output
        and not nonminimal
    )
    checked_at = report_timestamp()

    payload = {
        "schema": "uor/f1-cube-attestation/v1",
        "adr": "ADR-0005",
        "phase": "P2",
        "checked_at": checked_at,
        "audit_script": str(AUDIT.relative_to(ROOT)),
        "audit_script_sha256": sha256(AUDIT),
        "command": "lake env lean --tstack=16000000 scripts/audit_f1cube_integration.lean",
        "exit_code": proc.returncode,
        "toolchain_digest": sha256(ROOT / "lean-toolchain"),
        "source_modules": {
            module: sha256(ROOT / module) for module in SOURCE_MODULES
        },
        "expected_theorems": EXPECTED_THEOREMS,
        "theorems": theorems,
        "missing_theorems": missing,
        "unexpected_theorems": unexpected,
        "duplicate_theorems": duplicate,
        "allowed_axioms": sorted(ALLOWED_AXIOMS),
        "forbidden_output": forbidden_output,
        "nonminimal_theorems": nonminimal,
        "status": "AXIOM_CLEAN" if ok else "FAIL",
        "boundary_decomposition_proved": False,
        "lattice_refinement_proved": False,
        "equivalence_witness_asserted": False,
        "cycle_to_rh_implication": "NOT_EVALUATED",
        "rh_status": "NOT_EVALUATED",
        "note": (
            "Covers all public F1Cube theorems through Phase 2. The integration "
            "modules provide data-level scaffolding and conditional theorems; "
            "no geometric equivalence, boundary decomposition, or RH claim is asserted."
        ),
        "raw_output": output,
    }
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    (REPORT_DIR / "0005-Faces-verify.json").write_text(json.dumps(payload, indent=2) + "\n")

    lines = [
        "# F1Cube Phase 2 Attestation — ADR-0005",
        "",
        f"**Checked:** {checked_at}  ",
        f"**Status:** `{payload['status']}`  ",
        "**Scope:** all public F1Cube theorems through Phase 2; asserted theorems only.",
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
            f"- Missing expected theorems: `{len(missing)}`",
            f"- Unexpected theorems: `{len(unexpected)}`",
            f"- Boundary decomposition proved: `{str(payload['boundary_decomposition_proved']).lower()}`",
            f"- Lattice refinement proved: `{str(payload['lattice_refinement_proved']).lower()}`",
            f"- Equivalence witness asserted: `{str(payload['equivalence_witness_asserted']).lower()}`",
            f"- Cycle-to-RH implication: `{payload['cycle_to_rh_implication']}`",
            f"- RH status: `{payload['rh_status']}`",
            "",
            "This report is generated; do not hand-edit it.",
            "",
        ]
    )
    (REPORT_DIR / "0005-Faces-verify.md").write_text("\n".join(lines))

    print(f"attestation: {payload['status']} ({len(theorems)} theorems)")
    print(f"Report: {REPORT_DIR / '0005-Faces-verify.json'}")
    if not ok:
        for name in missing:
            print(f"FAIL: missing theorem {name}")
        for name in unexpected:
            print(f"FAIL: unexpected theorem {name}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
