#!/usr/bin/env python3
"""Conformance checker for the MAYA-MVG ADR decision log."""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ADR_DIR = Path(__file__).resolve().parents[1]
ROOT = Path(__file__).resolve().parents[3]
MANIFEST = ADR_DIR / "_governance" / "accepted_hashes.json"
REQUIRED = ["## Status", "## Provenance", "## Context and Problem Statement",
            "## Decision Drivers", "## Considered Alternatives", "## Decision",
            "## Consequences", "### Positive", "### Negative", "### Neutral",
            "## Verification", "## Promotion Criteria", "## Links",
            "## Supersedes / Superseded by"]
BASES = ("MEASURED", "MODEL", "FRONTIER")


def field(text: str, name: str) -> str:
    m = re.search(rf"^{re.escape(name)}: (.+)$", text, re.M)
    return m.group(1).strip() if m else ""


def check() -> list[str]:
    errors: list[str] = []
    files = sorted(ADR_DIR.glob("ADR-*.md"))
    if not files:
        return ["no ADR files found"]
    hashes = json.loads(MANIFEST.read_text()) if MANIFEST.exists() else {}
    for path in files:
        text = path.read_text()
        name = path.name
        for section in REQUIRED:
            if section not in text:
                errors.append(f"{name}: missing {section}")
        body = "\n".join(l for l in text.splitlines() if "Basis summary:" not in l)
        actual = tuple(str(len(re.findall(rf"\[{b}\]", body))) for b in BASES)
        m = re.search(r"Basis summary: `MEASURED: (\d+)`, `MODEL: (\d+)`, `FRONTIER: (\d+)`", text)
        if not m or m.groups() != actual:
            errors.append(f"{name}: basis summary {m.groups() if m else None} != inline {actual}")
        status = field(text, "status")
        module = field(text, "lexlean_module")
        attestation = field(text, "attestation")
        theorem_shaped = module not in ("none", "")
        if theorem_shaped and status == "Accepted":
            number = re.match(r"ADR-(\d{4})-", name).group(1)
            expected = f"artifacts/adr/{number}/verify.json"
            if attestation == "none" or not (ROOT / expected).exists():
                errors.append(f"{name}: accepted theorem-shaped ADR missing {expected}")
        if not theorem_shaped and status != "Accepted":
            errors.append(f"{name}: non-theorem ADR must be Accepted, got {status}")
        if status in ("Accepted", "Deprecated", "Superseded") and name in hashes:
            if hashlib.sha256(text.encode()).hexdigest() != hashes[name]:
                errors.append(f"{name}: accepted ADR changed since hash lock")
    for doc in (ROOT / "README.md", ADR_DIR / "README.md"):
        if not doc.exists():
            continue
        for a, b in re.findall(r"\]\((?:<([^>]+)>|([^)]+\.md))\)", doc.read_text()):
            rel = a or b
            if rel.startswith(("http://", "https://", "#")):
                continue
            if not (doc.parent / rel).resolve().exists():
                errors.append(f"{doc.name}: broken link {rel}")
    return errors


if __name__ == "__main__":
    problems = check()
    for p in problems:
        print(f"FAIL: {p}")
    if problems:
        sys.exit(1)
    print(f"OK: {len(list(ADR_DIR.glob('ADR-*.md')))} ADRs conformant")
