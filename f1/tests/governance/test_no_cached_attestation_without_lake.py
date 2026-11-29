#!/usr/bin/env python3
"""Prove attestation generators fail closed when `lake` is unavailable.

CONTRIBUTING.md makes the Lean dependency cache a replay prerequisite and forbids
cached output without `lake`. This negative test enforces that rule in code:
with an empty PATH (no `lake`), each generator must exit non-zero, name the
missing kernel, and leave any pre-existing report byte-identical.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GENERATORS = [
    ("generate_f1cube_attestation.py", "reports/f1_cube/0004-Cube-verify.json"),
    ("generate_f1cube_integration_attestation.py", "reports/f1_cube/0005-Faces-verify.json"),
    ("generate_gap1_attestation.py", "reports/f1_cube/GAP-1-refinement-verify.json"),
    ("generate_gap2_attestation.py", "reports/f1_cube/GAP-2-boundary-verify.json"),
]


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="f1-no-lake-") as folder:
        tmp = Path(folder)
        (tmp / "scripts").mkdir()
        empty_path = tmp / "empty-path"
        empty_path.mkdir()
        for name, _ in GENERATORS:
            shutil.copy2(ROOT / "scripts" / name, tmp / "scripts" / name)

        for name, report_rel in GENERATORS:
            report = tmp / report_rel
            report.parent.mkdir(parents=True, exist_ok=True)
            sentinel = b"cached attestation must not be reused\n"
            report.write_bytes(sentinel)

            env = dict(os.environ)
            env["PATH"] = str(empty_path)
            result = subprocess.run(
                [sys.executable, str(tmp / "scripts" / name)],
                cwd=tmp,
                env=env,
                capture_output=True,
                text=True,
            )
            combined = f"{result.stdout}\n{result.stderr}"
            assert result.returncode != 0, f"{name} succeeded without lake: {combined}"
            assert "lake is unavailable" in combined, combined
            assert report.read_bytes() == sentinel, f"{name} emitted or changed cached output"

    print(f"no-cached-attestation: PASS ({len(GENERATORS)} generators fail closed without lake)")


if __name__ == "__main__":
    main()
