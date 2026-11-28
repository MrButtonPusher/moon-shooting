#!/usr/bin/env python3
"""Prove the gate-tag checker rejects a tag outside HEAD's ancestry.

The tag is deliberately unsigned so the test cannot accidentally depend on
a local secret key. Ancestry is checked before signature verification, so the
expected failure is specifically the rewritten-history condition.
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CHECKER = ROOT / "scripts" / "check_gate_tag_chain.py"
REVIEWERS = ROOT / "REVIEWERS.md"


def git(repo: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", "-C", str(repo), *args], capture_output=True, text=True
    )


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="f1-tag-ancestry-") as folder:
        tmp = Path(folder)
        (tmp / "scripts").mkdir()
        shutil.copy2(CHECKER, tmp / "scripts" / "check_gate_tag_chain.py")
        shutil.copy2(REVIEWERS, tmp / "REVIEWERS.md")

        assert git(tmp, "init", "-q").returncode == 0
        assert git(tmp, "config", "user.name", "Fixture").returncode == 0
        assert git(tmp, "config", "user.email", "fixture@example.test").returncode == 0
        assert git(tmp, "config", "tag.gpgsign", "false").returncode == 0

        (tmp / "one.txt").write_text("one\n")
        assert git(tmp, "add", "one.txt").returncode == 0
        assert git(tmp, "commit", "-qm", "base").returncode == 0
        base = git(tmp, "rev-parse", "HEAD").stdout.strip()

        assert git(tmp, "checkout", "-qb", "divergent").returncode == 0
        (tmp / "divergent.txt").write_text("divergent\n")
        assert git(tmp, "add", "divergent.txt").returncode == 0
        assert git(tmp, "commit", "-qm", "divergent").returncode == 0
        divergent = git(tmp, "rev-parse", "HEAD").stdout.strip()

        assert git(tmp, "checkout", "-q", base).returncode == 0
        (tmp / "two.txt").write_text("two\n")
        assert git(tmp, "add", "two.txt").returncode == 0
        assert git(tmp, "commit", "-qm", "mainline").returncode == 0
        head = git(tmp, "rev-parse", "HEAD").stdout.strip()
        assert divergent != head

        assert git(tmp, "tag", "-a", "-m", "non-ancestor", "bad-tag", divergent).returncode == 0

        result = subprocess.run(
            [
                sys.executable,
                str(tmp / "scripts" / "check_gate_tag_chain.py"),
                "--repo",
                str(tmp),
                "--head",
                "HEAD",
                "--require",
                "bad-tag",
            ],
            capture_output=True,
            text=True,
        )
        assert result.returncode == 1, result.stdout
        assert "not an ancestor" in result.stdout, result.stdout

    print("tag-chain-ancestry: PASS (non-ancestor tag rejected)")


if __name__ == "__main__":
    main()
