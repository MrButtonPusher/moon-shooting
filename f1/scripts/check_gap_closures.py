#!/usr/bin/env python3
r"""Verify signed gap-closure records for the ADR-0005 P3 entry conditions.

Gap closures use the vote-record machinery: a Markdown record, a SHA-256 sidecar
over its exact bytes, and detached signatures from every active reviewer key.
This checker adds the gap-specific rules from
`docs/adr/_governance/gap-closure.md`: verdict/gap compatibility, theorem and
attestation linkage, and the GAP-1 prerequisite for GAP-2.

A closure record never promotes a claim. Claim promotion remains the separate,
signed evaluation enforced by `docs/adr/_governance/check_adr_log.py`. Squash
merges do not preserve branch-tip commits in ancestry, so this checker also runs
`check_tree_binding.py`: the governance preservation mechanism is tree equality
plus record-byte binding, not ancestry.

Usage:
    python3 scripts/check_gap_closures.py
"""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

from check_tree_binding import main as verify_tree_binding
from check_vote_records import SIDECAR, reviewer_registry, verify_signature

ROOT = Path(__file__).resolve().parents[1]
REVIEWS = ROOT / "reviews"
REGISTRY = ROOT / "REVIEWERS.md"
GAPS = ("GAP-1", "GAP-2", "GAP-3", "GAP-4")
VERDICTS = {
    "GAP-1": "CLOSED",
    "GAP-2": "CLOSED",
    "GAP-3": "STATEMENT_ONLY",
    "GAP-4": "NON_GOAL",
}
FIELD = re.compile(r"^(Gap|Verdict|Date|Reviewer|Theorem|Attestation|Statement): (.+)$", re.M)


def active_identities() -> set[str]:
    """Identity strings of active reviewers, as written in REVIEWERS.md."""
    pattern = (
        r"^\|\s*([^|]+?)\s*\|\s*`([0-9A-Fa-f]+)`\s*\|\s*`([0-9A-Fa-f]+)`\s*"
        r"\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|"
    )
    return {
        identity.strip()
        for identity, _key, _fingerprint, _scope, status in re.findall(
            pattern, REGISTRY.read_text(), re.M
        )
        if status.strip().lower() == "active"
    }


def field(text: str, name: str) -> str:
    match = re.search(rf"^{name}: (.+)$", text, re.M)
    return match.group(1).strip() if match else ""


def check_record(
    gap: str,
    record: Path,
    active: dict[str, str],
    all_keys: dict[str, str],
    identities: set[str],
) -> list[str]:
    errors: list[str] = []
    text = record.read_text()
    fields = {match.group(1): match.group(2).strip() for match in FIELD.finditer(text)}
    for name in ("Gap", "Verdict", "Date", "Reviewer", "Theorem", "Attestation", "Statement"):
        if name not in fields:
            errors.append(f"{record.name}: missing {name}: field")

    if fields.get("Gap") != gap:
        errors.append(f"{record.name}: Gap is {fields.get('Gap')!r}, expected {gap!r}")
    if fields.get("Verdict") != VERDICTS[gap]:
        errors.append(
            f"{record.name}: Verdict is {fields.get('Verdict')!r}, expected {VERDICTS[gap]!r}"
        )
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", fields.get("Date", "")):
        errors.append(f"{record.name}: Date is not YYYY-MM-DD")
    if fields.get("Reviewer") not in identities:
        errors.append(f"{record.name}: Reviewer is not an active registered reviewer")

    theorem = fields.get("Theorem", "")
    attestation = fields.get("Attestation", "")
    if gap in ("GAP-1", "GAP-2"):
        if theorem == "none" or "." not in theorem:
            errors.append(f"{record.name}: CLOSED gap requires a fully qualified Theorem name")
        if attestation in ("", "none"):
            errors.append(f"{record.name}: CLOSED gap requires an Attestation path")
        else:
            path = ROOT / attestation
            if not path.is_file():
                errors.append(f"{record.name}: attestation {attestation} does not exist")
            else:
                try:
                    payload = json.loads(path.read_text())
                except json.JSONDecodeError:
                    errors.append(f"{record.name}: attestation {attestation} is not JSON")
                else:
                    names = [item.get("name") for item in payload.get("theorems", [])]
                    if payload.get("status") != "AXIOM_CLEAN":
                        errors.append(f"{record.name}: attestation status is not AXIOM_CLEAN")
                    if theorem not in names:
                        errors.append(f"{record.name}: attestation does not list theorem {theorem}")
    else:
        if theorem != "none" or attestation != "none":
            errors.append(
                f"{record.name}: {VERDICTS[gap]} gap must use Theorem: none and Attestation: none"
            )

    if gap == "GAP-2":
        if not (REVIEWS / "GAP-1-closure.md").exists():
            errors.append(f"{record.name}: GAP-1 must be closed before GAP-2")
        if "reviews/GAP-1-closure.md" not in fields.get("Statement", ""):
            errors.append(f"{record.name}: Statement must name reviews/GAP-1-closure.md")

    sidecar = Path(str(record) + ".sha256")
    if not sidecar.exists():
        errors.append(f"{record.name}: missing SHA-256 sidecar")
    else:
        match = SIDECAR.match(sidecar.read_text().strip())
        if not match:
            errors.append(f"{sidecar.name}: malformed `<sha256>  <filename>` line")
        else:
            if match.group(2) != record.name:
                errors.append(f"{sidecar.name}: names {match.group(2)!r}, expected {record.name!r}")
            actual = hashlib.sha256(record.read_bytes()).hexdigest()
            if match.group(1).lower() != actual:
                errors.append(f"{record.name}: SHA-256 mismatch")

    signature_paths = sorted(REVIEWS.glob(f"{record.name}.*.asc"))
    signed_keys: set[str] = set()
    for signature in signature_paths:
        key_id = signature.name[len(record.name) + 1 : -4].upper()
        if key_id not in all_keys:
            errors.append(f"{signature.name}: signer key is not registered")
            continue
        signed_keys.add(key_id)
        reason = verify_signature(signature, record, all_keys[key_id])
        if reason:
            errors.append(f"{signature.name}: {reason}")
    for missing in sorted(set(active) - signed_keys):
        errors.append(f"{record.name}: missing active reviewer signature {missing}")
    if not signature_paths:
        errors.append(f"{record.name}: no detached reviewer signatures")

    if not errors:
        print(f"gap-closure {gap}: OK ({VERDICTS[gap]}, {len(signed_keys)} signatures)")
    return errors


def main() -> None:
    active, all_keys = reviewer_registry()
    if not active:
        raise SystemExit("FAIL: REVIEWERS.md has no active reviewer keys")

    present = [gap for gap in GAPS if (REVIEWS / f"{gap}-closure.md").exists()]
    if not present:
        print("gap-closure chain: ABSENT (P3 not entered; all four gaps open)")
        return

    errors: list[str] = []
    identities = active_identities()
    for gap in present:
        errors.extend(check_record(gap, REVIEWS / f"{gap}-closure.md", active, all_keys, identities))

    for error in errors:
        print(f"FAIL: {error}")
    if errors:
        raise SystemExit(1)
    if len(present) == len(GAPS):
        print(f"gap-closure chain: PASS ({len(GAPS)} records, quorum {len(active)}/{len(active)})")
    else:
        print(f"gap-closure chain: PARTIAL ({len(present)}/{len(GAPS)} closed; P3 not entered)")

    # Squash merges drop reviewer-signed branch tips from main ancestry. The
    # signed tree-binding record is therefore part of gap-closure verification:
    # it proves signed-tree/merged-tree equality and that each closure record's
    # pinned bytes are present in the merged tree. No claim is promoted here.
    verify_tree_binding()


if __name__ == "__main__":
    main()
