#!/usr/bin/env python3
"""Prove deterministic timestamps in a fresh checkout with no tools.lock.

The committed fallback is the `generated` field in tools.lock. A true bootstrap
without that committed file uses the fixed epoch 1970-01-01T00:00:00+00:00.
SOURCE_DATE_EPOCH overrides both paths.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GOV = ROOT / "docs" / "adr" / "_governance"
REPORT = Path("reports") / "f1_cube" / "PHASE_GATES_LATEST.json"


def build_tree(tmp: Path) -> Path:
    (tmp / "docs" / "adr" / "_governance").mkdir(parents=True)
    shutil.copy2(GOV / "check_phase_gates.py", tmp / "docs" / "adr" / "_governance")
    shutil.copy2(GOV / "phase_gates.json", tmp / "docs" / "adr" / "_governance")
    (tmp / "docs" / "adr" / "ADR-0001-fixture.md").write_text(
        "---\nadr: \"0001\"\nstatus: Accepted\n---\n"
    )
    return tmp / "docs" / "adr" / "_governance" / "check_phase_gates.py"


def run(checker: Path, tmp: Path, epoch: str | None) -> subprocess.CompletedProcess[str]:
    env = dict(os.environ)
    env.pop("SOURCE_DATE_EPOCH", None)
    if epoch is not None:
        env["SOURCE_DATE_EPOCH"] = epoch
    return subprocess.run(
        [sys.executable, str(checker)], cwd=tmp, capture_output=True, text=True, env=env
    )


def checked_at(tmp: Path) -> str:
    return json.loads((tmp / REPORT).read_text())["checked_at"]


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="f1-bootstrap-epoch-") as folder:
        tmp = Path(folder)
        checker = build_tree(tmp)

        assert run(checker, tmp, None).returncode == 0
        first = (tmp / REPORT).read_bytes()
        assert checked_at(tmp) == "1970-01-01T00:00:00+00:00", checked_at(tmp)
        assert run(checker, tmp, None).returncode == 0
        assert (tmp / REPORT).read_bytes() == first

        (tmp / "tools.lock").write_text(
            json.dumps({"schema": "uor/f1-cube-tools/v1", "generated": "2026-01-02"}) + "\n"
        )
        assert run(checker, tmp, None).returncode == 0
        assert checked_at(tmp) == "2026-01-02T00:00:00+00:00", checked_at(tmp)

        assert run(checker, tmp, "1700000000").returncode == 0
        assert checked_at(tmp) == "2023-11-14T22:13:20+00:00", checked_at(tmp)

    print("bootstrap-timestamp: PASS (no-lock epoch, committed lock date, override)")


if __name__ == "__main__":
    main()
