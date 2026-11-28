#!/usr/bin/env python3
"""Prove --strict blocks governance-blocked gates but only warns on OPEN.

The fixture simulates the post-vote state: ADR-0004/0005 Accepted, P1/P2 closed,
P3/P4 still OPEN because their evidence artifacts are absent.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GOV = ROOT / "docs" / "adr" / "_governance"


def build_tree(tmp: Path) -> Path:
    (tmp / "docs" / "adr" / "_governance").mkdir(parents=True)
    (tmp / "reports" / "f1_cube").mkdir(parents=True)
    shutil.copy2(GOV / "check_phase_gates.py", tmp / "docs" / "adr" / "_governance")
    shutil.copy2(GOV / "phase_gates.json", tmp / "docs" / "adr" / "_governance")

    for source in (ROOT / "docs" / "adr").glob("ADR-*.md"):
        text = source.read_text()
        if source.name.startswith(("ADR-0004-", "ADR-0005-")):
            text = re.sub(r"^status: Proposed$", "status: Accepted", text, flags=re.M)
        (tmp / "docs" / "adr" / source.name).write_text(text)

    config = json.loads((GOV / "phase_gates.json").read_text())
    for gate in config["gates"]:
        if gate["id"] not in {"P0", "P1", "P2"}:
            continue
        for requirement in gate["mathematical"] + gate["evidence"]:
            path = tmp / requirement["path"]
            path.parent.mkdir(parents=True, exist_ok=True)
            path.touch()
    return tmp / "docs" / "adr" / "_governance" / "check_phase_gates.py"


def run(checker: Path, strict: bool) -> subprocess.CompletedProcess[str]:
    command = [sys.executable, str(checker)]
    if strict:
        command.append("--strict")
    return subprocess.run(command, capture_output=True, text=True)


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="f1-strict-gates-") as folder:
        tmp = Path(folder)
        checker = build_tree(tmp)

        result = run(checker, strict=True)
        assert result.returncode == 0, result.stdout
        assert "WARN: P3 is OPEN" in result.stdout, result.stdout
        assert "WARN: P4 is OPEN" in result.stdout, result.stdout
        assert "--strict: PASS" in result.stdout, result.stdout

        report = json.loads(
            (tmp / "reports" / "f1_cube" / "PHASE_GATES_LATEST.json").read_text()
        )
        states = {gate["id"]: gate["state"] for gate in report["gates"]}
        assert states == {"P0": "CLOSED", "P1": "CLOSED", "P2": "CLOSED", "P3": "OPEN", "P4": "OPEN"}, states
        assert set(report["strict_blocking_states"]) == {
            "BLOCKED_BY_ADR",
            "BLOCKED_BY_OTHER",
        }, report["strict_blocking_states"]

        adr0004 = tmp / "docs" / "adr" / "ADR-0004-adopt-dual-arithmetic-toric-formulation.md"
        text = adr0004.read_text().replace("status: Accepted", "status: Proposed", 1)
        adr0004.write_text(text)

        result = run(checker, strict=True)
        assert result.returncode == 1, result.stdout
        assert "--strict blocked by P1" in result.stdout, result.stdout

    print("strict-gate-semantics: PASS (OPEN warns; BLOCKED_BY_ADR fails)")


if __name__ == "__main__":
    main()
