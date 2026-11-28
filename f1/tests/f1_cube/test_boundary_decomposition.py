#!/usr/bin/env python3
r"""Boundary decomposition falsifier checks for F1Cube Phase 2 (ADR-0005).

This is a data-level executable check over the Lean scaffolding sources. It
verifies face/edge/vertex counts, face-plane incidence, and theorem-name coverage.
It does not prove boundary decomposition as a geometric theorem.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TORIC = ROOT / "F1Cube" / "Toric" / "NormalFan.lean"
INTEGRATION = ROOT / "F1Cube" / "Integration" / "Faces.lean"
CYCLES = ROOT / "F1Cube" / "Cycles" / "Fundamentals.lean"
REPORT_DIR = ROOT / "reports" / "f1_cube"
ATTESTATION = REPORT_DIR / "0005-Faces-verify.json"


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

RAY_RE = re.compile(
    r"f1c_(face|edge|vertex)Ray\s+\(?(-?\d+)\)?\s+\(?(-?\d+)\)?\s+\(?(-?\d+)\)?"
)
FACE_RE = re.compile(r"f1c_face(XY|XZ|YZ)\s+\(?(-?\d+)\)?")
FACE_INDEX = {"xy": 2, "xz": 1, "yz": 0}

THEOREM_NAMES = [
    "f1c_boundary_face_count",
    "f1c_face_projection_preserves_coordinates",
    "f1c_vertex_on_face_example",
    "f1c_square_crux_stays_none",
    "f1c_cycleAppend_assoc",
    "f1c_cycleEmpty_left",
    "f1c_cycleEmpty_right",
]


def between(text: str, start: str, stop: str) -> str:
    begin = text.find(start)
    if begin < 0:
        return ""
    begin += len(start)
    end = text.find(stop, begin)
    return text[begin : end if end >= 0 else len(text)]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    checks: list[dict] = []

    def add(name: str, passed: bool, detail: str) -> None:
        checks.append({"name": name, "passed": bool(passed), "detail": detail})

    toric_text = TORIC.read_text()
    integration_text = INTEGRATION.read_text()
    cycles_text = CYCLES.read_text()

    ray_block = between(toric_text, "def f1c_standardCube : ToricCube where", "def f1c_toric_rays")
    face_block = between(integration_text, "def f1c_cubeFaces : List CubeFace := [", "def f1c_faceToSquare")
    add("toric_ray_block_found", bool(ray_block), f"{len(ray_block)} chars")
    add("cube_face_block_found", bool(face_block), f"{len(face_block)} chars")

    ray_counts = {"face": 0, "edge": 0, "vertex": 0}
    rays: list[tuple[int, int, int]] = []
    for kind, a, b, c in RAY_RE.findall(ray_block):
        ray_counts[kind] += 1
        rays.append((int(a), int(b), int(c)))
    add(
        "standard_cube_ray_counts",
        ray_counts == {"face": 6, "edge": 12, "vertex": 8},
        str(ray_counts),
    )
    add("standard_cube_ray_total", len(rays) == 26, f"{len(rays)} rays")

    face_axis_counts = {"XY": 0, "XZ": 0, "YZ": 0}
    for axis, _sign in FACE_RE.findall(face_block):
        face_axis_counts[axis] += 1
    add(
        "cube_face_axis_counts",
        face_axis_counts == {"XY": 2, "XZ": 2, "YZ": 2},
        str(face_axis_counts),
    )
    add("cube_face_total", sum(face_axis_counts.values()) == 6, f"{sum(face_axis_counts.values())} faces")

    face_incidence: dict[str, int] = {}
    for axis, index in FACE_INDEX.items():
        for sign in (1, -1):
            key = f"{axis}={sign}"
            face_incidence[key] = sum(1 for ray in rays if ray[index] == sign)
    add(
        "face_plane_incidence_counts",
        all(count == 9 for count in face_incidence.values()),
        str(face_incidence),
    )
    add(
        "cross_plane_count_parity",
        all(face_incidence[f"{axis}=1"] == face_incidence[f"{axis}=-1"] for axis in FACE_INDEX),
        "all three axes have equal +/- incidence counts",
    )
    add(
        "vertex_incidence_example",
        (1, 1, 1) in rays and (1, 1, 1)[FACE_INDEX["xy"]] == 1,
        "vertex (1,1,1) is incident with xy=1 in the source data",
    )

    sources = toric_text + integration_text + cycles_text
    missing_theorems = [name for name in THEOREM_NAMES if not re.search(rf"\b{re.escape(name)}\b", sources)]
    add("asserted_theorem_names_present", not missing_theorems, f"missing={missing_theorems}")

    attestation_status = "not_generated"
    if ATTESTATION.exists():
        data = json.loads(ATTESTATION.read_text())
        attestation_status = str(data.get("status", "unknown"))
        attested_names = {item.get("name") for item in data.get("theorems", [])}
        qualified = [f"UOR.Bridge.F1Cube.Integration.{name}" for name in THEOREM_NAMES[:4]] + [
            f"UOR.Bridge.F1Cube.Cycles.{name}" for name in THEOREM_NAMES[4:]
        ]
        add(
            "attestation_axiom_clean",
            attestation_status == "AXIOM_CLEAN" and all(name in attested_names for name in qualified),
            f"status={attestation_status}, expected={len(qualified)} theorems",
        )

    ok = all(check["passed"] for check in checks)
    checked_at = report_timestamp()
    payload = {
        "schema": "uor/f1-cube-boundary-tests/v1",
        "checked_at": checked_at,
        "status": "PASS" if ok else "FAIL",
        "sources": {
            "sha256:F1Cube/Toric/NormalFan.lean": sha256(TORIC),
            "sha256:F1Cube/Integration/Faces.lean": sha256(INTEGRATION),
            "sha256:F1Cube/Cycles/Fundamentals.lean": sha256(CYCLES),
        },
        "checks": checks,
        "ray_counts": ray_counts,
        "face_incidence_counts": face_incidence,
        "attestation_status": attestation_status,
        "claim_status": "NOT_EVALUATED",
        "rh_status": "NOT_EVALUATED",
        "note": "Finite data-level falsifier checks only; not a proof of boundary decomposition.",
    }
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    (REPORT_DIR / "P2-boundary-tests.json").write_text(json.dumps(payload, indent=2) + "\n")

    lines = [
        "# F1-Cube Boundary Tests — Latest",
        "",
        f"**Checked:** {checked_at}  ",
        f"**Status:** `{payload['status']}`  ",
        "**Scope:** Lean scaffolding data and theorem names; not a geometric proof.",
        "",
        "| Check | Result | Detail |",
        "| :--- | :--- | :--- |",
    ]
    for check in checks:
        result = "PASS" if check["passed"] else "FAIL"
        lines.append(f"| `{check['name']}` | `{result}` | {check['detail']} |")
    lines.extend(
        [
            "",
            f"- Claim status: `{payload['claim_status']}`",
            f"- RH status: `{payload['rh_status']}`",
            "",
            "This report is generated; do not hand-edit it.",
            "",
        ]
    )
    (REPORT_DIR / "P2-boundary-tests.md").write_text("\n".join(lines))

    print(f"boundary: {payload['status']} ({sum(c['passed'] for c in checks)}/{len(checks)} checks)")
    print(f"Report: {REPORT_DIR / 'P2-boundary-tests.md'}")
    if not ok:
        for check in checks:
            if not check["passed"]:
                print(f"FAIL: {check['name']} — {check['detail']}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
