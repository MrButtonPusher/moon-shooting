#!/usr/bin/env python3
r"""Verify the audited tool/policy lock against the current tree.

Every `sha256:<path>` entry in tools.lock must match the file on disk. A set of
governance-critical files is mandatory: removing their entries is also a failure.
Changing any pinned file requires a new ADR and a synchronized tools.lock update
in the same change; CI fails on drift, so the lock cannot be edited silently.
The vendored `uor` source tree is enumerated from Git and every tracked file must
be pinned, so a silent edit to vendored source cannot pass this check.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
LOCK = ROOT / "tools.lock"
REPORT_DIR = ROOT / "reports" / "f1_cube"

REQUIRED_KEYS = [
    "sha256:lean-toolchain",
    "sha256:lake-manifest.json",
    "sha256:lakefile.lean",
    "sha256:../.github/workflows/ci.yml",
    "sha256:.github/workflows/ci.yml",
    "sha256:.githooks/pre-commit",
    "sha256:README.md",
    "sha256:MAINTAINERS.md",
    "sha256:CONTRIBUTING.md",
    "sha256:FORBIDDEN_AXIOMS.md",
    "sha256:REVIEWERS.md",
    "sha256:governance/reviewer-keys.asc",
    "sha256:NON_GOALS.md",
    "sha256:reports/f1_cube_claim_register.json",
    "sha256:scripts/honesty_audit.sh",
    "sha256:scripts/audit_axioms.lean",
    "sha256:scripts/check_forbidden_markers.py",
    "sha256:scripts/check_propext_scope.py",
    "sha256:scripts/check_gate_tag_chain.py",
    "sha256:scripts/check_vote_records.py",
    "sha256:scripts/check_gap_closures.py",
    "sha256:scripts/check_tree_binding.py",
    "sha256:scripts/check_rh_obstruction.py",
    "sha256:scripts/check_blueprint.py",
    "sha256:scripts/generate_f1cube_attestation.py",
    "sha256:scripts/audit_f1cube.lean",
    "sha256:scripts/generate_f1cube_integration_attestation.py",
    "sha256:scripts/audit_f1cube_integration.lean",
    "sha256:scripts/generate_gap1_attestation.py",
    "sha256:scripts/audit_gap1_refinement.lean",
    "sha256:scripts/generate_gap2_attestation.py",
    "sha256:scripts/audit_gap2_boundary.lean",
    "sha256:docs/adr/ADR-0008-amend-adr-0006-governance-wiring-scope.md",
    "sha256:docs/adr/ADR-0009-enumerate-gap1-propext-scope.md",
    "sha256:docs/adr/ADR-0010-vendor-pinned-uor-dependency.md",
    "sha256:docs/adr/README.md",
    "sha256:docs/adr/_governance/check_adr_log.py",
    "sha256:docs/adr/_governance/check_phase_gates.py",
    "sha256:docs/adr/_governance/check_tools_lock.py",
    "sha256:docs/adr/_governance/claim-register-schema.md",
    "sha256:docs/adr/_governance/branch-protection.md",
    "sha256:docs/adr/_governance/voting.md",
    "sha256:docs/adr/_governance/gap-closure.md",
    "sha256:docs/adr/_governance/gap-1-design.md",
    "sha256:docs/adr/_governance/gap-2-design.md",
    "sha256:docs/adr/_governance/gap-3-design.md",
    "sha256:docs/adr/_governance/gap-4-design.md",
    "sha256:docs/adr/_governance/repository-provenance.md",
    "sha256:reviews/README.md",
    "sha256:reviews/VOTE-ADR-0008.md",
    "sha256:reviews/VOTE-ADR-0008.md.0DF0F0CBBCA15DF6.asc",
    "sha256:reviews/VOTE-ADR-0008.md.72F87038689194E2.asc",
    "sha256:reviews/VOTE-ADR-0008.md.sha256",
    "sha256:reviews/VOTE-ADR-0008-bootstrap-addendum.md",
    "sha256:reviews/VOTE-ADR-0008-bootstrap-addendum.md.0DF0F0CBBCA15DF6.asc",
    "sha256:reviews/VOTE-ADR-0008-bootstrap-addendum.md.72F87038689194E2.asc",
    "sha256:reviews/VOTE-ADR-0008-bootstrap-addendum.md.sha256",
    "sha256:reviews/VOTE-ADR-0004-0005.md",
    "sha256:reviews/VOTE-ADR-0004-0005.md.0DF0F0CBBCA15DF6.asc",
    "sha256:reviews/VOTE-ADR-0004-0005.md.72F87038689194E2.asc",
    "sha256:reviews/VOTE-ADR-0004-0005.md.sha256",
    "sha256:reviews/PUSH-ADR-0004-0005.md",
    "sha256:reviews/VOTE-ADR-0009.md",
    "sha256:reviews/VOTE-ADR-0009.md.0DF0F0CBBCA15DF6.asc",
    "sha256:reviews/VOTE-ADR-0009.md.72F87038689194E2.asc",
    "sha256:reviews/VOTE-ADR-0009.md.sha256",
    "sha256:reviews/VOTE-ADR-0010.md",
    "sha256:reviews/VOTE-ADR-0010.md.0DF0F0CBBCA15DF6.asc",
    "sha256:reviews/VOTE-ADR-0010.md.72F87038689194E2.asc",
    "sha256:reviews/VOTE-ADR-0010.md.sha256",
    "sha256:reviews/GAP-1-closure.md",
    "sha256:reviews/GAP-1-closure.md.0DF0F0CBBCA15DF6.asc",
    "sha256:reviews/GAP-1-closure.md.72F87038689194E2.asc",
    "sha256:reviews/GAP-1-closure.md.sha256",
    "sha256:reviews/GAP-2-closure.md",
    "sha256:reviews/GAP-2-closure.md.0DF0F0CBBCA15DF6.asc",
    "sha256:reviews/GAP-2-closure.md.72F87038689194E2.asc",
    "sha256:reviews/GAP-2-closure.md.sha256",
    "sha256:reviews/GAP-3-closure.md",
    "sha256:reviews/GAP-3-closure.md.0DF0F0CBBCA15DF6.asc",
    "sha256:reviews/GAP-3-closure.md.72F87038689194E2.asc",
    "sha256:reviews/GAP-3-closure.md.sha256",
    "sha256:reviews/GAP-4-closure.md",
    "sha256:reviews/GAP-4-closure.md.0DF0F0CBBCA15DF6.asc",
    "sha256:reviews/GAP-4-closure.md.72F87038689194E2.asc",
    "sha256:reviews/GAP-4-closure.md.sha256",
    "sha256:reviews/P3-tree-binding.md",
    "sha256:reviews/P3-tree-binding.md.0DF0F0CBBCA15DF6.asc",
    "sha256:reviews/P3-tree-binding.md.72F87038689194E2.asc",
    "sha256:reviews/P3-tree-binding.md.sha256",
    "sha256:reviews/RH-ZMB-obstruction.md",
    "sha256:reviews/RH-ZMB-obstruction.md.0DF0F0CBBCA15DF6.asc",
    "sha256:reviews/RH-ZMB-obstruction.md.72F87038689194E2.asc",
    "sha256:reviews/RH-ZMB-obstruction.md.sha256",
    # Vendored pinned uor sources; every file is also listed in vendor/uor/PROVENANCE.md.
    "sha256:vendor/uor/PROVENANCE.md",
    "sha256:vendor/uor/lake-manifest.json",
    "sha256:vendor/uor/lakefile.lean",
    "sha256:vendor/uor/lean-toolchain",
    "sha256:vendor/uor/lean4/.uor-unproven.json",
    "sha256:vendor/uor/lean4/LICENSE",
    "sha256:vendor/uor/lean4/README.md",
    "sha256:vendor/uor/lean4/UOR.lean",
    "sha256:vendor/uor/lean4/UOR/Enforcement.lean",
    "sha256:vendor/uor/lean4/UOR/Enums.lean",
    "sha256:vendor/uor/lean4/UOR/Examples.lean",
    "sha256:vendor/uor/lean4/UOR/Individuals.lean",
    "sha256:vendor/uor/lean4/UOR/Individuals/Cohomology.lean",
    "sha256:vendor/uor/lean4/UOR/Individuals/Conformance_.lean",
    "sha256:vendor/uor/lean4/UOR/Individuals/Convergence.lean",
    "sha256:vendor/uor/lean4/UOR/Individuals/Division.lean",
    "sha256:vendor/uor/lean4/UOR/Individuals/Foundation.lean",
    "sha256:vendor/uor/lean4/UOR/Individuals/Homology.lean",
    "sha256:vendor/uor/lean4/UOR/Individuals/Morphism.lean",
    "sha256:vendor/uor/lean4/UOR/Individuals/Observable.lean",
    "sha256:vendor/uor/lean4/UOR/Individuals/Op.lean",
    "sha256:vendor/uor/lean4/UOR/Individuals/Predicate.lean",
    "sha256:vendor/uor/lean4/UOR/Individuals/Proof.lean",
    "sha256:vendor/uor/lean4/UOR/Individuals/Reduction.lean",
    "sha256:vendor/uor/lean4/UOR/Individuals/Resolver.lean",
    "sha256:vendor/uor/lean4/UOR/Individuals/Schema.lean",
    "sha256:vendor/uor/lean4/UOR/Individuals/State.lean",
    "sha256:vendor/uor/lean4/UOR/Individuals/Trace.lean",
    "sha256:vendor/uor/lean4/UOR/Individuals/Type_.lean",
    "sha256:vendor/uor/lean4/UOR/Pipeline.lean",
    "sha256:vendor/uor/lean4/UOR/Prelude.lean",
    "sha256:vendor/uor/lean4/UOR/Primitives.lean",
    "sha256:vendor/uor/lean4/UOR/Structures.lean",
    "sha256:vendor/uor/lean4/UOR/Test.lean",
    "sha256:F1Cube.lean",
    "sha256:F1Cube/Smoke.lean",
    "sha256:F1Cube/Arithmetic/SpecZProduct.lean",
    "sha256:F1Cube/Toric/NormalFan.lean",
    "sha256:F1Cube/Equivalence/Cube.lean",
    "sha256:F1Cube/Integration/Faces.lean",
    "sha256:F1Cube/Cycles/Fundamentals.lean",
    "sha256:F1Cube/P3/Refinement.lean",
    "sha256:F1Cube/P3/Boundary.lean",
    "sha256:tests/f1_cube/test_boundary_decomposition.py",
    "sha256:tests/f1_cube/test_metamorphic_axes.py",
    "sha256:tests/governance/test_gpg_fail_closed.py",
    "sha256:tests/governance/test_strict_gate_semantics.py",
    "sha256:tests/governance/test_tag_chain_ancestry.py",
    "sha256:tests/governance/test_bootstrap_timestamp.py",
    "sha256:tests/governance/test_no_cached_attestation_without_lake.py",
]


def report_timestamp() -> str:
    """Reproducible timestamp: SOURCE_DATE_EPOCH, else the tools.lock date."""
    epoch = os.environ.get("SOURCE_DATE_EPOCH")
    if epoch:
        return datetime.fromtimestamp(int(epoch), timezone.utc).isoformat(timespec="seconds")
    if LOCK.exists():
        date = json.loads(LOCK.read_text()).get("generated", "1970-01-01")
        return f"{date}T00:00:00+00:00"
    return "1970-01-01T00:00:00+00:00"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    errors: list[str] = []
    entries: list[dict] = []
    if not LOCK.exists():
        raise SystemExit("FAIL: missing tools.lock")
    lock = json.loads(LOCK.read_text())
    if lock.get("schema") != "uor/f1-cube-tools/v1":
        errors.append(f"unexpected schema {lock.get('schema')!r}")
    digests = lock.get("digests", {})
    if not isinstance(digests, dict):
        errors.append("tools.lock digests is not an object")
        digests = {}

    for key in REQUIRED_KEYS:
        if key not in digests:
            errors.append(f"missing required lock entry {key}")

    for key, expected in sorted(digests.items()):
        if not isinstance(key, str) or not key.startswith("sha256:"):
            errors.append(f"malformed lock entry {key!r}")
            continue
        rel = key.split(":", 1)[1]
        path = ROOT / rel
        if not path.exists():
            errors.append(f"locked file is missing: {rel}")
            continue
        actual = sha256(path)
        matches = actual == expected
        if not matches:
            errors.append(f"digest drift: {rel} (expected {expected}, got {actual})")
        entries.append(
            {
                "key": key,
                "path": rel,
                "expected": expected,
                "actual": actual,
                "status": "MATCH" if matches else "DRIFT",
            }
        )

    # ADR-0010 makes the vendored uor tree the authoritative source because the
    # upstream tag is unavailable. Pinning only the manifest would allow a silent
    # source edit, so enumerate every tracked vendor file and require its digest.
    try:
        proc = subprocess.run(
            ["git", "-C", str(ROOT), "ls-files", "--", "vendor/uor"],
            capture_output=True,
            text=True,
            check=True,
        )
        vendor_files = [line.strip() for line in proc.stdout.splitlines() if line.strip()]
    except (OSError, subprocess.CalledProcessError) as exc:
        errors.append(f"cannot enumerate tracked vendor/uor files: {exc}")
        vendor_files = []
    for rel in vendor_files:
        key = f"sha256:{rel}"
        if key not in digests:
            errors.append(f"unpinned vendored uor source: {rel}")

    policy = ROOT / "FORBIDDEN_AXIOMS.md"
    if policy.exists() and not re.search(r"^\*\*Policy version:\*\*\s+\S", policy.read_text(), re.M):
        errors.append("FORBIDDEN_AXIOMS.md has no version line")

    ok = not errors
    checked_at = report_timestamp()
    payload = {
        "schema": "uor/f1-cube-tools-lock-report/v1",
        "checked_at": checked_at,
        "lock_schema": lock.get("schema"),
        "change_rule": "Pinned-file changes require a new ADR and a same-change tools.lock digest update.",
        "entries": entries,
        "errors": errors,
        "status": "OK" if ok else "FAIL",
        "rh_status": "NOT_EVALUATED",
    }
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    (REPORT_DIR / "TOOLS_LOCK_LATEST.json").write_text(json.dumps(payload, indent=2) + "\n")

    lines = [
        "# Tools Lock Report — Latest",
        "",
        f"**Checked:** {checked_at}  ",
        f"**Status:** `{payload['status']}`  ",
        f"**Rule:** {payload['change_rule']}",
        "",
        "| Pinned file | Status |",
        "| :--- | :--- |",
    ]
    for entry in entries:
        lines.append(f"| `{entry['path']}` | `{entry['status']}` |")
    lines.extend(["", "## Errors", ""])
    lines.extend([f"- {error}" for error in errors] if errors else ["None."])
    lines.extend(["", "This report is generated; do not hand-edit it.", ""])
    (REPORT_DIR / "TOOLS_LOCK_LATEST.md").write_text("\n".join(lines))

    print(f"tools-lock: {payload['status']} ({len(entries)} pinned files)")
    for error in errors:
        print(f"FAIL: {error}")
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
