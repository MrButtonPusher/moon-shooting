#!/usr/bin/env python3
"""Conformance checker for the F1-Cube ADR decision log.

Validates:
- ADR numbers are contiguous from 0001 and each ADR cites an existing source plan
- every ADR has the mandatory sections
- provenance summaries match inline basis tags
- theorem-shaped ADRs are Proposed until an attestation exists
- non-theorem ADRs are Accepted
- accepted ADR bodies are hash-locked, with no stale manifest entries
- the claim register has the exact ID set, valid statuses/bases, linked tests,
  attested PROVED claims, and an RH bridge fixed at NOT_EVALUATED
- any non-NOT_EVALUATED claim has a registered reviewer, a SHA-256-bound record,
  and a detached signature successfully verified by that reviewer's GPG key;
  GPG absence is a failure, never a skip
- ADR index and root README Markdown links resolve

Usage: python3 docs/adr/_governance/check_adr_log.py
Exit 0 = conformant, 1 = violations found.
"""

from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[3]
ADR_DIR = Path(__file__).resolve().parents[1]
MANIFEST = ADR_DIR / "_governance" / "accepted_hashes.json"

REQUIRED_SECTIONS = [
    "## Status",
    "## Provenance",
    "## Context and Problem Statement",
    "## Decision Drivers",
    "## Considered Alternatives",
    "## Decision",
    "## Consequences",
    "### Positive",
    "### Negative",
    "### Neutral",
    "## Verification",
    "## Promotion Criteria",
    "## Links",
    "## Supersedes / Superseded by",
]

BASES = ("MEASURED", "MODEL", "FRONTIER")
CLAIM_BASES = set(BASES)
CLAIM_STATUSES = {"NOT_EVALUATED", "PROVED", "TESTED", "OPEN", "RETRACTED"}
EVIDENCE_KINDS = {"test", "attestation", "review", "formal_module"}
GAP_LOCKED_CLAIMS = {"F1C-004", "F1C-005"}
GAP_IDS = ("GAP-1", "GAP-2", "GAP-3", "GAP-4")
REGISTRY = ROOT / "REVIEWERS.md"
CLAIM_FIELDS = (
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


def field(text: str, name: str) -> str:
    match = re.search(rf"^{re.escape(name)}: (.+)$", text, re.M)
    if not match:
        return ""
    value = match.group(1).strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def basis_counts(text: str) -> tuple[str, str, str]:
    body = "\n".join(
        line for line in text.splitlines() if "Basis summary:" not in line
    )
    return tuple(
        str(len(re.findall(rf"\[{basis}\]", body))) for basis in BASES
    )


def check_link(doc: Path, raw: str) -> str | None:
    target = unquote(raw.split("#", 1)[0])
    if not target or target.startswith(("http://", "https://", "#", "mailto:")):
        return None
    if target.startswith("file://"):
        path = Path(target[7:])
    else:
        path = (doc.parent / target).resolve()
    if not path.exists():
        return f"{doc.relative_to(ROOT)}: broken link {raw}"
    return None


def reviewer_registry() -> dict[str, tuple[str, str]]:
    """Map reviewer identity -> (key ID, fingerprint) from REVIEWERS.md."""
    if not REGISTRY.exists():
        return {}
    registry: dict[str, tuple[str, str]] = {}
    pattern = (
        r"^\|\s*([^|]+?)\s*\|\s*`([0-9A-Fa-f]+)`\s*\|\s*`([0-9A-Fa-f]+)`\s*"
        r"\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|"
    )
    for identity, key_id, fingerprint, _scope, status in re.findall(
        pattern, REGISTRY.read_text(), re.M
    ):
        if status.strip().lower() == "active":
            registry[identity.strip()] = (key_id.upper(), fingerprint.upper())
    return registry


def verify_detached_signature(
    signature: Path, record: Path, expected_fingerprint: str
) -> tuple[bool, str]:
    """Fail-closed signature verification bound to the registered reviewer key."""
    gpg = shutil.which("gpg")
    if not gpg:
        return False, "GPG unavailable; non-NOT_EVALUATED claims require successful verification"
    if not expected_fingerprint:
        return False, "reviewer has no registered fingerprint"
    try:
        proc = subprocess.run(
            [
                gpg,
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
    except OSError as exc:
        return False, f"GPG verification could not run: {exc}"
    fingerprints = {
        value.upper()
        for value in re.findall(
            r"^\[GNUPG:\] VALIDSIG ([0-9A-Fa-f]+)", proc.stdout, re.M
        )
    }
    if proc.returncode != 0:
        return False, "detached signature verification failed"
    if expected_fingerprint not in fingerprints:
        return False, "detached signature was not made by the registered reviewer key"
    return True, ""


def check() -> list[str]:
    errors: list[str] = []
    files = sorted(ADR_DIR.glob("ADR-*.md"))
    if not files:
        return ["no ADR files found in docs/adr/"]

    numbers: list[int] = []
    for path in files:
        number_match = re.match(r"ADR-(\d{4})-", path.stem)
        if number_match:
            numbers.append(int(number_match.group(1)))
        else:
            errors.append(f"{path.name}: malformed ADR filename")
    if numbers and sorted(numbers) != list(range(1, len(numbers) + 1)):
        errors.append(f"ADR numbering is not contiguous from 0001: {sorted(numbers)}")

    accepted_hashes: dict[str, str] = {}
    if MANIFEST.exists():
        try:
            accepted_hashes = json.loads(MANIFEST.read_text())
        except Exception as exc:
            errors.append(f"malformed accepted_hashes.json: {exc}")

    for path in files:
        text = path.read_text()
        name = path.name

        for section in REQUIRED_SECTIONS:
            if section not in text:
                errors.append(f"{name}: missing section {section}")

        plan = field(text, "source_plan")
        if not plan:
            errors.append(f"{name}: missing source_plan")
        elif not (ROOT / plan).exists():
            errors.append(f"{name}: missing source_plan file {plan}")

        actual = basis_counts(text)
        summary_match = re.search(
            r"Basis summary: `MEASURED: (\d+)`, `MODEL: (\d+)`, `FRONTIER: (\d+)`",
            text,
        )
        if not summary_match:
            errors.append(f"{name}: missing or malformed basis summary")
        elif summary_match.groups() != actual:
            errors.append(
                f"{name}: basis summary {summary_match.groups()} != inline {actual}"
            )

        status = field(text, "status")
        module = field(text, "lexlean_module")
        attestation = field(text, "attestation")
        theorem_shaped = module not in ("none", "")

        if theorem_shaped:
            number_match = re.match(r"ADR-(\d{4})-", path.stem)
            number = number_match.group(1) if number_match else ""
            expected_attestation = f"reports/f1_cube/{number}-{module.split('/')[-1].removesuffix('.lean')}-verify.json"
            if status == "Accepted" and attestation == "none":
                errors.append(
                    f"{name}: theorem-shaped ADR accepted without {expected_attestation}"
                )
            if status == "Accepted" and not (ROOT / expected_attestation).exists():
                errors.append(
                    f"{name}: missing attestation file {expected_attestation}"
                )
        elif status != "Accepted":
            errors.append(f"{name}: non-theorem ADR should be Accepted, got {status}")

        if status in ("Accepted", "Deprecated", "Superseded") and name in accepted_hashes:
            digest = hashlib.sha256(text.encode()).hexdigest()
            if accepted_hashes[name] != digest:
                errors.append(f"{name}: accepted ADR body changed since manifest lock")

    accepted_names = {
        path.name for path in files if field(path.read_text(), "status") == "Accepted"
    }
    for name in sorted(accepted_names - set(accepted_hashes)):
        errors.append(f"{name}: accepted ADR missing from accepted_hashes.json")
    for name in sorted(set(accepted_hashes) - accepted_names):
        errors.append(f"{name}: stale accepted_hashes.json entry for non-accepted ADR")

    register = ROOT / "reports" / "f1_cube_claim_register.json"
    if not register.exists():
        errors.append("missing reports/f1_cube_claim_register.json")
    else:
        try:
            data = json.loads(register.read_text())
            if data.get("schema") != "uor/f1-cube-claim-register/v2":
                errors.append(f"unexpected claim register schema {data.get('schema')!r}")
            if data.get("rh_status") != "NOT_EVALUATED":
                errors.append(f"claim register rh_status={data.get('rh_status')!r}, expected NOT_EVALUATED")
            claims = data.get("claims", [])
            needs_gpg = any(
                claim.get("evaluation_status") not in (None, "NOT_EVALUATED")
                or claim.get("status") not in (None, "NOT_EVALUATED")
                for claim in claims
            )
            if needs_gpg and not shutil.which("gpg"):
                errors.append(
                    "GPG unavailable: non-NOT_EVALUATED claim evaluations cannot fail open"
                )
            ids = [claim.get("id") for claim in claims]
            expected_ids = [f"F1C-{number:03d}" for number in range(1, 8)]
            if ids != expected_ids:
                errors.append(f"claim register IDs {ids} != expected {expected_ids}")
            for claim in claims:
                claim_id = claim.get("id", "unknown")
                for key in CLAIM_FIELDS:
                    if key not in claim:
                        errors.append(f"claim {claim_id}: missing field {key}")
                if claim.get("basis") not in CLAIM_BASES:
                    errors.append(f"claim {claim_id}: invalid basis {claim.get('basis')!r}")
                if claim.get("status") not in CLAIM_STATUSES:
                    errors.append(f"claim {claim_id}: invalid status {claim.get('status')!r}")
                if not claim.get("adr"):
                    errors.append(f"claim {claim_id}: missing ADR link")
                for test in claim.get("tests", []):
                    if not (ROOT / test).exists():
                        errors.append(f"claim {claim_id}: missing test file {test}")
                attestation = claim.get("attestation")
                if attestation and not (ROOT / attestation).exists():
                    errors.append(f"claim {claim_id}: missing attestation {attestation}")
                if claim.get("status") == "PROVED" and not attestation:
                    errors.append(f"claim {claim_id}: PROVED without attestation")
                if claim.get("status") == "TESTED" and not claim.get("tests"):
                    errors.append(f"claim {claim_id}: TESTED without test links")
                if claim_id == "F1C-007" and claim.get("status") != "NOT_EVALUATED":
                    errors.append("claim F1C-007 (RH bridge) must stay NOT_EVALUATED")
                if claim_id == "F1C-007" and attestation:
                    errors.append("claim F1C-007 (RH bridge) must not have an attestation")

                evaluation_status = claim.get("evaluation_status")
                if evaluation_status not in CLAIM_STATUSES:
                    errors.append(
                        f"claim {claim_id}: invalid evaluation_status {evaluation_status!r}"
                    )
                elif evaluation_status != claim.get("status"):
                    errors.append(
                        f"claim {claim_id}: evaluation_status {evaluation_status!r} != status {claim.get('status')!r}"
                    )

                links = claim.get("evidence_links")
                if not isinstance(links, list):
                    errors.append(f"claim {claim_id}: evidence_links must be a list")
                else:
                    for index, link in enumerate(links):
                        if not isinstance(link, dict):
                            errors.append(f"claim {claim_id}: evidence_links[{index}] must be an object")
                            continue
                        if link.get("kind") not in EVIDENCE_KINDS:
                            errors.append(
                                f"claim {claim_id}: invalid evidence kind {link.get('kind')!r}"
                            )
                        path = link.get("path")
                        if not path or not (ROOT / path).exists():
                            errors.append(f"claim {claim_id}: missing evidence path {path!r}")
                        if link.get("promotes_claim") is not False:
                            errors.append(
                                f"claim {claim_id}: evidence_links[{index}] must set promotes_claim=false"
                            )

                reviewer = claim.get("evaluation_reviewer")
                reviewer_key = claim.get("reviewer_key_id")
                record = claim.get("evaluation_record")
                record_sha = claim.get("evaluation_record_sha256")
                signature = claim.get("evaluation_record_signature")
                gap_closure = claim.get("gap_closure")
                registry = reviewer_registry()

                if evaluation_status not in (None, "NOT_EVALUATED"):
                    if not isinstance(reviewer, str) or not reviewer.strip():
                        errors.append(
                            f"claim {claim_id}: non-NOT_EVALUATED requires a named evaluation_reviewer"
                        )
                    elif reviewer not in registry:
                        errors.append(
                            f"claim {claim_id}: reviewer {reviewer!r} is not in REVIEWERS.md"
                        )
                    elif not reviewer_key or reviewer_key.upper() != registry[reviewer][0]:
                        errors.append(
                            f"claim {claim_id}: reviewer_key_id does not match REVIEWERS.md for {reviewer!r}"
                        )

                    if not record or not (ROOT / record).exists():
                        errors.append(
                            f"claim {claim_id}: non-NOT_EVALUATED requires an existing evaluation_record"
                        )
                    else:
                        record_path = ROOT / record
                        record_text = record_path.read_text()
                        if "Reviewer:" not in record_text:
                            errors.append(
                                f"claim {claim_id}: evaluation_record lacks a Reviewer line"
                            )
                        if not re.search(r"\d{4}-\d{2}-\d{2}", record_text):
                            errors.append(
                                f"claim {claim_id}: evaluation_record lacks a YYYY-MM-DD date"
                            )
                        actual_sha = hashlib.sha256(record_path.read_bytes()).hexdigest()
                        if not record_sha or record_sha.lower() != actual_sha:
                            errors.append(
                                f"claim {claim_id}: evaluation_record_sha256 does not match record"
                            )

                    if not signature or not str(signature).endswith(".asc"):
                        errors.append(
                            f"claim {claim_id}: non-NOT_EVALUATED requires a detached .asc evaluation_record_signature"
                        )
                    elif not (ROOT / signature).exists():
                        errors.append(
                            f"claim {claim_id}: missing evaluation_record_signature {signature!r}"
                        )
                    elif record and (ROOT / record).exists():
                        expected_fingerprint = registry.get(reviewer, ("", ""))[1]
                        verified, reason = verify_detached_signature(
                            ROOT / signature, ROOT / record, expected_fingerprint
                        )
                        if not verified:
                            errors.append(f"claim {claim_id}: {reason}")

                    if claim_id in GAP_LOCKED_CLAIMS:
                        if not gap_closure or not (ROOT / gap_closure).exists():
                            errors.append(
                                f"claim {claim_id}: P2 gap-locked claims require a named gap_closure record"
                            )
                        else:
                            gap_text = (ROOT / gap_closure).read_text()
                            missing_gaps = [gap for gap in GAP_IDS if gap not in gap_text]
                            if missing_gaps:
                                errors.append(
                                    f"claim {claim_id}: gap_closure lacks {', '.join(missing_gaps)}"
                                )
                            if "Reviewer:" not in gap_text or not re.search(
                                r"\d{4}-\d{2}-\d{2}", gap_text
                            ):
                                errors.append(
                                    f"claim {claim_id}: gap_closure must name a reviewer and a date"
                                )
                elif any(
                    value is not None
                    for value in (
                        reviewer,
                        reviewer_key,
                        record,
                        record_sha,
                        signature,
                        gap_closure,
                    )
                ):
                    errors.append(
                        f"claim {claim_id}: NOT_EVALUATED must not carry evaluation, signature, or gap-closure fields"
                    )

                if claim_id == "F1C-007" and evaluation_status != "NOT_EVALUATED":
                    errors.append("claim F1C-007 (RH bridge): evaluation_status must stay NOT_EVALUATED")
                if claim_id == "F1C-007" and links:
                    errors.append("claim F1C-007 (RH bridge) must not carry evidence links")
        except Exception as exc:
            errors.append(f"malformed claim register: {exc}")

    for doc in (ROOT / "README.md", ADR_DIR / "README.md"):
        if not doc.exists():
            continue
        for angle, plain in re.findall(
            r"\]\((?:<([^>]+)>|([^)]+\.md))\)", doc.read_text()
        ):
            violation = check_link(doc, angle or plain)
            if violation:
                errors.append(violation)

    return errors


if __name__ == "__main__":
    violations = check()
    for violation in violations:
        print(f"FAIL: {violation}")
    if violations:
        raise SystemExit(1)
    print(f"OK: {len(list(ADR_DIR.glob('ADR-*.md')))} ADRs conformant")
