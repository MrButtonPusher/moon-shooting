#!/usr/bin/env python3
r"""Verify ADR vote-record hash binding and registered-key signatures.

A detached signature is meaningful only when it signs the exact bytes whose
digest is recorded. Every `reviews/VOTE-*.md` record therefore has:

- a sidecar `VOTE-*.md.sha256` containing `<sha256>  <record filename>`;
- one detached `.asc` signature per active reviewer key, named
  `VOTE-*.md.<KEY_ID>.asc`.

This checker fails closed when GPG is absent, the hash sidecar disagrees, a
signature is invalid, a signer is not registered, or any active reviewer key
is missing from a vote record.

Usage:
    python3 scripts/check_vote_records.py
"""

from __future__ import annotations

import hashlib
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REVIEWS = ROOT / "reviews"
REGISTRY = ROOT / "REVIEWERS.md"
SIDECAR = re.compile(r"^([0-9a-fA-F]{64})\s+(\S+)$")


def reviewer_registry() -> tuple[dict[str, str], dict[str, str]]:
    """Return (active key_id -> fingerprint, all key_id -> fingerprint)."""
    if not REGISTRY.exists():
        return {}, {}
    pattern = (
        r"^\|\s*([^|]+?)\s*\|\s*`([0-9A-Fa-f]+)`\s*\|\s*`([0-9A-Fa-f]+)`\s*"
        r"\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|"
    )
    active: dict[str, str] = {}
    all_keys: dict[str, str] = {}
    for _, key_id, fingerprint, _scope, status in re.findall(
        pattern, REGISTRY.read_text(), re.M
    ):
        key = key_id.upper()
        all_keys[key] = fingerprint.upper()
        if status.strip().lower() == "active":
            active[key] = fingerprint.upper()
    return active, all_keys


def verify_signature(signature: Path, record: Path, expected_fingerprint: str) -> str | None:
    if not shutil.which("gpg"):
        return "GPG unavailable; vote signature cannot fail open"
    proc = subprocess.run(
        [
            "gpg",
            "--status-fd",
            "1",
            "--batch",
            "--no-tty",
            "--verify",
            str(signature),
            str(record),
        ],
        capture_output=True,
        text=True,
    )
    fingerprints = {
        value.upper()
        for value in re.findall(
            r"^\[GNUPG:\] VALIDSIG ([0-9A-Fa-f]+)", proc.stdout, re.M
        )
    }
    if proc.returncode != 0:
        return "signature verification failed"
    if expected_fingerprint not in fingerprints:
        return "signature was not made by the registered key for this signer"
    return None


def check_record(record: Path, active: dict[str, str], all_keys: dict[str, str]) -> list[str]:
    errors: list[str] = []
    sidecar = Path(str(record) + ".sha256")
    if not sidecar.exists():
        return [f"{record.name}: missing SHA-256 sidecar {sidecar.name}"]

    match = SIDECAR.match(sidecar.read_text().strip())
    if not match:
        return [f"{sidecar.name}: malformed `<sha256>  <filename>` line"]
    digest, named_file = match.group(1).lower(), match.group(2)
    if named_file != record.name:
        errors.append(f"{sidecar.name}: names {named_file!r}, expected {record.name!r}")
    actual = hashlib.sha256(record.read_bytes()).hexdigest()
    if digest != actual:
        errors.append(f"{record.name}: SHA-256 mismatch (sidecar {digest}, file {actual})")

    signature_paths = sorted(REVIEWS.glob(f"{record.name}.*.asc"))
    signed_keys: set[str] = set()
    for signature in signature_paths:
        key_id = signature.name[len(record.name) + 1 : -4].upper()
        if key_id not in all_keys:
            errors.append(f"{signature.name}: signer key {key_id} is not registered")
            continue
        signed_keys.add(key_id)
        reason = verify_signature(signature, record, all_keys[key_id])
        if reason:
            errors.append(f"{signature.name}: {reason}")

    missing = sorted(set(active) - signed_keys)
    if missing:
        errors.append(f"{record.name}: missing active reviewer signatures {', '.join(missing)}")
    if not signature_paths:
        errors.append(f"{record.name}: no detached reviewer signatures")
    if not errors:
        print(f"vote-record {record.name}: OK (sha256 {actual[:12]}, {len(signed_keys)} signatures)")
    return errors


def main() -> None:
    active, all_keys = reviewer_registry()
    if not active:
        raise SystemExit("FAIL: REVIEWERS.md has no active reviewer keys")
    records = sorted(REVIEWS.glob("VOTE-*.md"))
    if not records:
        raise SystemExit("FAIL: no VOTE-*.md records found")

    errors: list[str] = []
    for record in records:
        errors.extend(check_record(record, active, all_keys))

    for error in errors:
        print(f"FAIL: {error}")
    if errors:
        raise SystemExit(1)
    print(f"vote-record chain: PASS ({len(records)} records, quorum {len(active)}/{len(active)})")


if __name__ == "__main__":
    main()
