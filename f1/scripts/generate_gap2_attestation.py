#!/usr/bin/env python3
r"""Generate the F1Cube P3 GAP-2 geometric-boundary axiom attestation.

Runs scripts/audit_gap2_boundary.lean through the pinned Lean kernel and writes
reports/f1_cube/GAP-2-boundary-verify.json plus a Markdown companion. The report
certifies axiom hygiene of the proved boundary-decomposition theorem and its
lemmas; it does not close GAP-2 by itself, prove a fan/cone universal property,
or promote a claim.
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
AUDIT = ROOT / "scripts" / "audit_gap2_boundary.lean"
REPORT_DIR = ROOT / "reports" / "f1_cube"
ALLOWED_AXIOMS = {"propext", "Quot.sound"}
FORBIDDEN_MARKERS = ("sorryAx", "ofReduceBool", "trustCompiler")

EXPECTED_THEOREMS = [
    "UOR.Bridge.F1Cube.Boundary.optLe_fixed_eq",
    "UOR.Bridge.F1Cube.Boundary.cubeRank_lt_two_of_xy_fixed",
    "UOR.Bridge.F1Cube.Boundary.cubeRank_lt_two_of_xz_fixed",
    "UOR.Bridge.F1Cube.Boundary.cubeRank_lt_two_of_yz_fixed",
    "UOR.Bridge.F1Cube.Boundary.boundary_stratum_lies_on_facet",
    "UOR.Bridge.F1Cube.Boundary.facet_inclusion_lands_on_facet",
    "UOR.Bridge.F1Cube.Boundary.facet_inclusion_preserves_order",
    "UOR.Bridge.F1Cube.Boundary.facet_inclusion_reflects_order",
    "UOR.Bridge.F1Cube.Boundary.facet_inclusion_surjective_on_facet",
    "UOR.Bridge.F1Cube.Boundary.facet_interiors_disjoint",
    "UOR.Bridge.F1Cube.Boundary.f1c_boundary_decomposes_into_squares",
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
        "gap": "GAP-2",
        "checked_at": report_timestamp(),
        "audit_script": str(AUDIT.relative_to(ROOT)),
        "audit_script_sha256": sha256(AUDIT),
        "command": "lake env lean --tstack=16000000 scripts/audit_gap2_boundary.lean",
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
        "boundary_decomposition_proved": True,
        "fan_cone_universal_property_stated": False,
        "motive_semantics_formalized": False,
        "rh_status": "NOT_EVALUATED",
        "note": (
            "Kernel-attested axiom hygiene for the GAP-2 boundary-decomposition theorem "
            "and its supporting lemmas. Gap closure requires a separate named, dated, "
            "signed review record naming the GAP-1 closure."
        ),
        "raw_output": output,
    }
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    (REPORT_DIR / "GAP-2-boundary-verify.json").write_text(json.dumps(payload, indent=2) + "\n")
    lines = [
        "# F1Cube P3 GAP-2 Attestation",
        "",
        f"**Checked:** {payload['checked_at']}  ",
        f"**Status:** `{payload['status']}`  ",
        "**Scope:** the proved geometric boundary decomposition theorem and its lemmas only.",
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
    (REPORT_DIR / "GAP-2-boundary-verify.md").write_text("\n".join(lines))
    print(f"attestation: {payload['status']} ({len(theorems)} theorems)")
    print(f"Report: {REPORT_DIR / 'GAP-2-boundary-verify.json'}")
    if not ok:
        for name in missing:
            print(f"FAIL: missing theorem {name}")
        for name in unexpected:
            print(f"FAIL: unexpected theorem {name}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
