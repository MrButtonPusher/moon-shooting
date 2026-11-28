#!/usr/bin/env python3
r"""Generate the F1Cube P3 GAP-1 lattice-refinement axiom attestation.

Runs scripts/audit_gap1_refinement.lean through the pinned Lean kernel and writes
reports/f1_cube/GAP-1-refinement-verify.json plus a Markdown companion. The
report certifies axiom hygiene of the proved refinement theorem and its lemmas;
it does not close GAP-1 by itself, prove boundary decomposition, or promote a claim.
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
AUDIT = ROOT / "scripts" / "audit_gap1_refinement.lean"
REPORT_DIR = ROOT / "reports" / "f1_cube"
ALLOWED_AXIOMS = {"propext", "Quot.sound"}
FORBIDDEN_MARKERS = ("sorryAx", "ofReduceBool", "trustCompiler")

EXPECTED_THEOREMS = [
    "UOR.Bridge.F1Cube.Refinement.optLe_refl",
    "UOR.Bridge.F1Cube.Refinement.optLe_trans",
    "UOR.Bridge.F1Cube.Refinement.optLe_antisymm",
    "UOR.Bridge.F1Cube.Refinement.cubeLe_refl",
    "UOR.Bridge.F1Cube.Refinement.cubeLe_trans",
    "UOR.Bridge.F1Cube.Refinement.cubeLe_antisymm",
    "UOR.Bridge.F1Cube.Refinement.squareLe_refl",
    "UOR.Bridge.F1Cube.Refinement.squareLe_trans",
    "UOR.Bridge.F1Cube.Refinement.squareLe_antisymm",
    "UOR.Bridge.F1Cube.Refinement.projection_surjective",
    "UOR.Bridge.F1Cube.Refinement.projection_preserves_order",
    "UOR.Bridge.F1Cube.Refinement.projection_rank_monotone",
    "UOR.Bridge.F1Cube.Refinement.faceToSquare_agrees_with_refinement",
    "UOR.Bridge.F1Cube.Refinement.vertex_projection_agrees",
    "UOR.Bridge.F1Cube.Refinement.f1c_face_lattice_refines_square",
]


def report_timestamp() -> str:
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
    payload = {
        "schema": "uor/f1-cube-attestation/v1",
        "gap": "GAP-1",
        "checked_at": report_timestamp(),
        "audit_script": str(AUDIT.relative_to(ROOT)),
        "audit_script_sha256": sha256(AUDIT),
        "command": "lake env lean --tstack=16000000 scripts/audit_gap1_refinement.lean",
        "exit_code": proc.returncode,
        "toolchain_digest": sha256(ROOT / "lean-toolchain"),
        "expected_theorems": EXPECTED_THEOREMS,
        "theorems": theorems,
        "missing_theorems": missing,
        "unexpected_theorems": unexpected,
        "duplicate_theorems": duplicate,
        "allowed_axioms": sorted(ALLOWED_AXIOMS),
        "forbidden_output": forbidden_output,
        "nonminimal_theorems": nonminimal,
        "status": "AXIOM_CLEAN" if ok else "FAIL",
        "gap_closed": False,
        "boundary_decomposition_proved": False,
        "fan_cone_universal_property_stated": False,
        "motive_semantics_formalized": False,
        "rh_status": "NOT_EVALUATED",
        "note": (
            "Kernel-attested axiom hygiene for the GAP-1 refinement theorem only. "
            "Gap closure requires a separate named, dated, signed review record."
        ),
        "raw_output": output,
    }
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    (REPORT_DIR / "GAP-1-refinement-verify.json").write_text(json.dumps(payload, indent=2) + "\n")
    lines = [
        "# F1Cube P3 GAP-1 Attestation",
        "",
        f"**Checked:** {payload['checked_at']}  ",
        f"**Status:** `{payload['status']}`  ",
        "**Scope:** the proved cube-face-lattice / square refinement theorem and its lemmas only.",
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
            f"- Gap closed by this report: `{str(payload['gap_closed']).lower()}`",
            f"- Boundary decomposition proved: `{str(payload['boundary_decomposition_proved']).lower()}`",
            f"- RH status: `{payload['rh_status']}`",
            "",
            "This report is generated; do not hand-edit it.",
            "",
        ]
    )
    (REPORT_DIR / "GAP-1-refinement-verify.md").write_text("\n".join(lines))
    print(f"attestation: {payload['status']} ({len(theorems)} theorems)")
    print(f"Report: {REPORT_DIR / 'GAP-1-refinement-verify.json'}")
    if not ok:
        for name in missing:
            print(f"FAIL: missing theorem {name}")
        for name in unexpected:
            print(f"FAIL: unexpected theorem {name}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
