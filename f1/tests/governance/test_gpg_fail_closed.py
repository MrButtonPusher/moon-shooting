#!/usr/bin/env python3
"""Prove that claim promotion fails closed when GPG is unavailable.

The check is run against a minimal temporary ADR/claim tree, so it does not
mutate the repository's claim register. A non-NOT_EVALUATED claim with a
self-asserted reviewer must be rejected before any signature can be skipped.
"""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CHECKER = ROOT / "docs" / "adr" / "_governance" / "check_adr_log.py"
REVIEWERS = ROOT / "REVIEWERS.md"

ADR = """---
adr: "0001"
title: Minimal fixture
status: Proposed
date: 2026-11-28
deciders: [Fixture]
consulted: [Fixture]
workstream: F1-Cube
gate: PDR
lexlean_module: F1Cube/Fixture.lean
attestation: none
supersedes: []
superseded_by: []
source_plan: "plan.md"
tags: [fixture]
---

# ADR-0001: Minimal fixture

## Status

`Proposed` (2026-11-28). Basis summary: `MEASURED: 0`, `MODEL: 0`, `FRONTIER: 0`.

## Provenance

- LexLean module: `F1Cube/Fixture.lean`.
- Attestation: `none`.
- Basis summary: `MEASURED: 0`, `MODEL: 0`, `FRONTIER: 0`.

## Context and Problem Statement

Fixture only.

## Decision Drivers

1. Fixture.

## Considered Alternatives

### Option 1: Fixture

- Rejected: no.

## Decision

Fixture.

## Consequences

### Positive

Fixture.

### Negative

Fixture.

### Neutral

Fixture.

## Verification

Fixture.

## Promotion Criteria

Fixture.

## Links

- Source plan: [`plan.md`](plan.md)

## Supersedes / Superseded by

- Supersedes: none
- Superseded by: none
"""

FIELDS = (
    "id",
    "statement",
    "basis",
    "status",
    "adr",
    "formal_module",
    "tests",
    "attestation",
    "falsifiers",
    "evaluation_status",
    "evidence_links",
    "evaluation_reviewer",
    "reviewer_key_id",
    "evaluation_record",
    "evaluation_record_sha256",
    "evaluation_record_signature",
    "gap_closure",
)


def make_claim(number: int, promoted: bool) -> dict:
    claim = {
        "id": f"F1C-{number:03d}",
        "statement": "fixture",
        "basis": "MODEL",
        "status": "OPEN" if promoted else "NOT_EVALUATED",
        "adr": "ADR-0001",
        "formal_module": "F1Cube/Fixture.lean",
        "tests": [],
        "attestation": None,
        "falsifiers": [],
        "evaluation_status": "OPEN" if promoted else "NOT_EVALUATED",
        "evidence_links": [],
        "evaluation_reviewer": None,
        "reviewer_key_id": None,
        "evaluation_record": None,
        "evaluation_record_sha256": None,
        "evaluation_record_signature": None,
        "gap_closure": None,
    }
    assert tuple(claim) == FIELDS
    return claim


def build_tree(tmp: Path) -> Path:
    (tmp / "docs" / "adr" / "_governance").mkdir(parents=True)
    (tmp / "reports").mkdir()
    (tmp / "reviews").mkdir()
    (tmp / "plan.md").write_text("fixture\n")
    (tmp / "docs" / "adr" / "ADR-0001-fixture.md").write_text(ADR)
    shutil.copy2(CHECKER, tmp / "docs" / "adr" / "_governance" / "check_adr_log.py")
    shutil.copy2(REVIEWERS, tmp / "REVIEWERS.md")

    record = tmp / "reviews" / "fixture-eval.md"
    record.write_text(
        "Reviewer: Independent Auditor <compliance@phasemirror.com>\nDate: 2026-11-28\n"
    )
    (tmp / "reviews" / "fixture-eval.asc").write_text("not a real signature\n")
    register = {
        "schema": "uor/f1-cube-claim-register/v2",
        "rh_status": "NOT_EVALUATED",
        "claims": [
            make_claim(number, promoted=number == 1) for number in range(1, 8)
        ],
    }
    promoted = register["claims"][0]
    promoted.update(
        evaluation_reviewer="Independent Auditor <compliance@phasemirror.com>",
        reviewer_key_id="0DF0F0CBBCA15DF6",
        evaluation_record="reviews/fixture-eval.md",
        evaluation_record_sha256=hashlib.sha256(record.read_bytes()).hexdigest(),
        evaluation_record_signature="reviews/fixture-eval.asc",
    )
    (tmp / "reports" / "f1_cube_claim_register.json").write_text(
        json.dumps(register, indent=2) + "\n"
    )
    return tmp / "docs" / "adr" / "_governance" / "check_adr_log.py"


def run(checker: Path, env: dict[str, str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(checker)],
        capture_output=True,
        text=True,
        env=env,
    )


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="f1-gpg-fail-closed-") as folder:
        tmp = Path(folder)
        checker = build_tree(tmp)
        empty_bin = tmp / "empty-bin"
        empty_bin.mkdir()
        env = dict(os.environ)
        env["PATH"] = str(empty_bin)
        result = run(checker, env)
        assert result.returncode == 1, result.stdout
        assert "GPG unavailable" in result.stdout, result.stdout

        if shutil.which("gpg"):
            result = run(checker, dict(os.environ))
            assert result.returncode == 1, result.stdout
            assert "signature verification failed" in result.stdout, result.stdout

    print("gpg-fail-closed: PASS (missing GPG rejected; bad signature rejected)")


if __name__ == "__main__":
    main()
