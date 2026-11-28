#!/usr/bin/env python3
r"""Metamorphic axis checks for F1Cube Phase 2 (ADR-0005).

Applies all coordinate permutations and single-axis sign flips to the standard
cube ray data and checks that kind counts, face-plane incidence, and cross-plane
parity are preserved. These are data-level falsifier checks, not geometric proofs.
"""

from __future__ import annotations

import hashlib
import itertools
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TORIC = ROOT / "F1Cube" / "Toric" / "NormalFan.lean"
REPORT_DIR = ROOT / "reports" / "f1_cube"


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

PERMUTATIONS = list(itertools.permutations(range(3)))
SIGN_FLIPS = [0, 1, 2]


def between(text: str, start: str, stop: str) -> str:
    begin = text.find(start)
    if begin < 0:
        return ""
    begin += len(start)
    end = text.find(stop, begin)
    return text[begin : end if end >= 0 else len(text)]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def permute(vector: tuple[int, int, int], perm: tuple[int, int, int]) -> tuple[int, int, int]:
    return tuple(vector[perm[index]] for index in range(3))  # type: ignore[return-value]


def flip(vector: tuple[int, int, int], axis: int) -> tuple[int, int, int]:
    return tuple(-value if index == axis else value for index, value in enumerate(vector))  # type: ignore[return-value]


def plane_counts(vectors: list[tuple[int, int, int]]) -> dict[tuple[int, int], int]:
    return {
        (axis, sign): sum(1 for vector in vectors if vector[axis] == sign)
        for axis in range(3)
        for sign in (1, -1)
    }


def parity_ok(counts: dict[tuple[int, int], int]) -> bool:
    return all(counts[(axis, 1)] == counts[(axis, -1)] for axis in range(3))


def main() -> None:
    checks: list[dict] = []

    def add(name: str, passed: bool, detail: str) -> None:
        checks.append({"name": name, "passed": bool(passed), "detail": detail})

    text = TORIC.read_text()
    block = between(text, "def f1c_standardCube : ToricCube where", "def f1c_toric_rays")
    rays: list[tuple[int, int, int]] = []
    kinds: dict[str, int] = {"face": 0, "edge": 0, "vertex": 0}
    for kind, a, b, c in RAY_RE.findall(block):
        kinds[kind] += 1
        rays.append((int(a), int(b), int(c)))

    add("ray_data_parsed", len(rays) == 26, f"{len(rays)} rays parsed")
    add(
        "kind_distribution_baseline",
        kinds == {"face": 6, "edge": 12, "vertex": 8},
        str(kinds),
    )

    baseline = plane_counts(rays)
    add("baseline_plane_counts", all(value == 9 for value in baseline.values()), str(baseline))

    for perm in PERMUTATIONS:
        transformed = [permute(ray, perm) for ray in rays]
        tag = "".join(str(index) for index in perm)
        add(
            f"permutation_{tag}_plane_counts",
            plane_counts(transformed) == baseline and parity_ok(plane_counts(transformed)),
            f"perm={perm}, counts={plane_counts(transformed)}",
        )
        original_xy_positive = {ray for ray in rays if ray[2] == 1}
        mapped_xy_positive = {permute(ray, perm) for ray in original_xy_positive}
        new_fixed_axis = perm.index(2)
        observed_xy_positive = {ray for ray in transformed if ray[new_fixed_axis] == 1}
        add(
            f"permutation_{tag}_incidence_mapping",
            mapped_xy_positive == observed_xy_positive,
            f"xy=1 maps to axis {new_fixed_axis}=1",
        )

    for axis in SIGN_FLIPS:
        transformed = [flip(ray, axis) for ray in rays]
        counts = plane_counts(transformed)
        add(
            f"sign_flip_axis_{axis}_plane_counts",
            counts == baseline and parity_ok(counts),
            f"axis={axis}, counts={counts}",
        )
        original_positive = {ray for ray in rays if ray[axis] == 1}
        mapped_positive = {flip(ray, axis) for ray in original_positive}
        observed_negative = {ray for ray in transformed if ray[axis] == -1}
        add(
            f"sign_flip_axis_{axis}_incidence_mapping",
            mapped_positive == observed_negative,
            f"axis {axis}=1 maps to axis {axis}=-1",
        )

    ok = all(check["passed"] for check in checks)
    checked_at = report_timestamp()
    payload = {
        "schema": "uor/f1-cube-metamorphic-tests/v1",
        "checked_at": checked_at,
        "status": "PASS" if ok else "FAIL",
        "source": {"sha256:F1Cube/Toric/NormalFan.lean": sha256(TORIC)},
        "checks": checks,
        "baseline_plane_counts": {f"{axis}:{sign}": value for (axis, sign), value in baseline.items()},
        "permutations_tested": [list(perm) for perm in PERMUTATIONS],
        "sign_flips_tested": SIGN_FLIPS,
        "claim_status": "NOT_EVALUATED",
        "rh_status": "NOT_EVALUATED",
        "note": "Finite data-level metamorphic checks only; not a proof of geometric invariance.",
    }
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    (REPORT_DIR / "P2-metamorphic-tests.json").write_text(json.dumps(payload, indent=2) + "\n")

    lines = [
        "# F1-Cube Metamorphic Tests — Latest",
        "",
        f"**Checked:** {checked_at}  ",
        f"**Status:** `{payload['status']}`  ",
        "**Scope:** axis relabeling and sign flips over ray data; not a geometric proof.",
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
    (REPORT_DIR / "P2-metamorphic-tests.md").write_text("\n".join(lines))

    print(f"metamorphic: {payload['status']} ({sum(c['passed'] for c in checks)}/{len(checks)} checks)")
    print(f"Report: {REPORT_DIR / 'P2-metamorphic-tests.md'}")
    if not ok:
        for check in checks:
            if not check["passed"]:
                print(f"FAIL: {check['name']} — {check['detail']}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
