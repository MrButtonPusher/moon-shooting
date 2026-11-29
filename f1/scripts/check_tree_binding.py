#!/usr/bin/env python3
r"""Verify the signed P3 gap-closure tree-binding record.

Squash merges do not retain the reviewer-signed branch-tip commits in main
ancestry. The honest governance claim is tree equality: each merged commit must
have exactly the same tree hash as the signed commit it supersedes. This checker
verifies that equality from Git objects, verifies the record's SHA-256 sidecar
and detached signatures from every active reviewer, and checks that the signed
gate tag points to the canonical commit named in the record.

Missing GPG, missing commit objects, missing tags, or a tree mismatch are
failures, never skips. A successful check proves provenance only; it promotes no
claim and does not enter P3.

Usage:
    python3 scripts/check_tree_binding.py
"""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
from pathlib import Path

from check_vote_records import SIDECAR, reviewer_registry, verify_signature

ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "reviews" / "P3-tree-binding.md"
FIELD = re.compile(r"^(Repository|Canonical commit|Canonical tree|Tag): (.+)$", re.M)
BINDING = re.compile(
    r"^Binding: PR (\d+): signed commit ([0-9a-fA-F]{40}) -> "
    r"merged commit ([0-9a-fA-F]{40}), tree ([0-9a-fA-F]{40})$",
    re.M,
)
EVIDENCE = re.compile(
    r"^Evidence: (GAP-[1-4]) -> (\S+); theorem (\S+); "
    r"attestation (\S+); merged commit ([0-9a-fA-F]{40})$",
    re.M,
)
GAP_TO_PR = {"GAP-1": "1", "GAP-2": "2", "GAP-3": "3", "GAP-4": "3"}
CLAIM_REGISTER = "reports/f1_cube_claim_register.json"


def field(text: str, name: str) -> str:
    match = re.search(rf"^{re.escape(name)}: (.+)$", text, re.M)
    return match.group(1).strip() if match else ""


def git(*args: str) -> tuple[int, str]:
    proc = subprocess.run(
        ["git", "-C", str(ROOT), *args], capture_output=True, text=True
    )
    return proc.returncode, proc.stdout.strip()


def tree_of(commit: str) -> str | None:
    code, out = git("rev-parse", "--verify", f"{commit}^{{tree}}")
    return out if code == 0 and out else None


def committed_bytes(commit: str, repo_path: str) -> bytes | None:
    proc = subprocess.run(
        ["git", "-C", str(ROOT), "show", f"{commit}:f1/{repo_path}"],
        capture_output=True,
    )
    return proc.stdout if proc.returncode == 0 else None


def main() -> None:
    active, all_keys = reviewer_registry()
    if not active:
        raise SystemExit("FAIL: REVIEWERS.md has no active reviewer keys")
    if not RECORD.is_file():
        raise SystemExit(f"FAIL: missing tree-binding record {RECORD}")

    text = RECORD.read_text()
    errors: list[str] = []

    canonical_commit = field(text, "Canonical commit")
    canonical_tree = field(text, "Canonical tree")
    if field(text, "Repository") != "PrimeMateriaCommons/moon-shooting":
        errors.append("Repository field is not the canonical repository")
    if not re.fullmatch(r"[0-9a-f]{40}", canonical_commit):
        errors.append("Canonical commit is not a 40-hex commit SHA")
    if not re.fullmatch(r"[0-9a-f]{40}", canonical_tree):
        errors.append("Canonical tree is not a 40-hex tree SHA")

    actual_canonical_tree = tree_of(canonical_commit) if canonical_commit else None
    if actual_canonical_tree is None:
        errors.append(f"canonical commit {canonical_commit} is unavailable locally")
    elif actual_canonical_tree != canonical_tree:
        errors.append(
            f"canonical commit tree {actual_canonical_tree} != recorded {canonical_tree}"
        )

    bindings = BINDING.findall(text)
    if len(bindings) != 3:
        errors.append(f"expected 3 signed-commit/merged-commit bindings, found {len(bindings)}")

    for pr, signed, merged, recorded_tree in bindings:
        signed_tree = tree_of(signed)
        merged_tree = tree_of(merged)
        if signed_tree is None:
            errors.append(f"PR {pr}: signed commit {signed} is unavailable locally")
        elif signed_tree != recorded_tree:
            errors.append(f"PR {pr}: signed tree {signed_tree} != recorded {recorded_tree}")
        if merged_tree is None:
            errors.append(f"PR {pr}: merged commit {merged} is unavailable locally")
        elif merged_tree != recorded_tree:
            errors.append(f"PR {pr}: merged tree {merged_tree} != recorded {recorded_tree}")
        if signed == merged:
            errors.append(f"PR {pr}: signed and merged commits are identical")

    merged_by_pr = {pr: merged for pr, _signed, merged, _tree in bindings}
    evidence = EVIDENCE.findall(text)
    if len(evidence) != len(GAP_TO_PR):
        errors.append(f"expected {len(GAP_TO_PR)} gap evidence citations, found {len(evidence)}")
    seen_gaps: set[str] = set()
    for gap, closure_rel, theorem, attestation, merged in evidence:
        if gap in seen_gaps:
            errors.append(f"duplicate evidence citation for {gap}")
        seen_gaps.add(gap)
        expected_pr = GAP_TO_PR.get(gap)
        if expected_pr is None:
            errors.append(f"unknown gap {gap} in evidence citation")
            continue
        if merged != merged_by_pr.get(expected_pr):
            errors.append(
                f"{gap}: evidence merge {merged} != PR {expected_pr} merge "
                f"{merged_by_pr.get(expected_pr)}"
            )
        if closure_rel != f"reviews/{gap}-closure.md":
            errors.append(f"{gap}: evidence names {closure_rel!r} instead of its closure record")

        closure = ROOT / closure_rel
        if not closure.is_file():
            errors.append(f"{gap}: closure record {closure_rel} does not exist")
            continue
        closure_text = closure.read_text()
        if field(closure_text, "Theorem") != theorem:
            errors.append(
                f"{gap}: evidence theorem {theorem!r} != closure theorem "
                f"{field(closure_text, 'Theorem')!r}"
            )
        if field(closure_text, "Attestation") != attestation:
            errors.append(
                f"{gap}: evidence attestation {attestation!r} != closure attestation "
                f"{field(closure_text, 'Attestation')!r}"
            )

        closure_digest = hashlib.sha256(closure.read_bytes()).hexdigest()
        closure_sidecar = closure.with_name(closure.name + ".sha256")
        if not closure_sidecar.is_file():
            errors.append(f"{gap}: closure SHA-256 sidecar is missing")
        else:
            match = SIDECAR.match(closure_sidecar.read_text().strip())
            if not match or match.group(2) != closure.name:
                errors.append(f"{gap}: malformed closure SHA-256 sidecar")
            elif match.group(1).lower() != closure_digest:
                errors.append(f"{gap}: closure SHA-256 sidecar does not match current bytes")

        at_commit = committed_bytes(merged, closure_rel)
        if at_commit is None:
            errors.append(f"{gap}: closure record absent from merged commit {merged}")
        elif hashlib.sha256(at_commit).hexdigest() != closure_digest:
            errors.append(f"{gap}: merged tree bytes differ from pinned closure record")

        if gap in ("GAP-1", "GAP-2"):
            attestation_path = ROOT / attestation
            if not attestation_path.is_file():
                errors.append(f"{gap}: attestation {attestation} does not exist")
            else:
                try:
                    payload = json.loads(attestation_path.read_text())
                except json.JSONDecodeError:
                    errors.append(f"{gap}: attestation {attestation} is not JSON")
                else:
                    names = [item.get("name") for item in payload.get("theorems", [])]
                    if payload.get("status") != "AXIOM_CLEAN":
                        errors.append(f"{gap}: attestation status is not AXIOM_CLEAN")
                    if theorem not in names:
                        errors.append(f"{gap}: attestation does not list theorem {theorem}")
        elif theorem != "none" or attestation != "none":
            errors.append(f"{gap}: statement/non-goal closure must cite no theorem or attestation")

    for gap in sorted(set(GAP_TO_PR) - seen_gaps):
        errors.append(f"missing evidence citation for {gap}")

    claim_line = field(text, "Claim status")
    claim_tokens = set(claim_line.split())
    for index in range(1, 8):
        token = f"F1C-{index:03d}=NOT_EVALUATED"
        if token not in claim_tokens:
            errors.append(f"claim status line is missing {token}")
    if "RH_BRIDGE=NOT_EVALUATED" not in claim_tokens:
        errors.append("claim status line is missing RH_BRIDGE=NOT_EVALUATED")
    if CLAIM_REGISTER not in claim_line:
        errors.append(f"claim status line must cite authority {CLAIM_REGISTER}")
    register = ROOT / CLAIM_REGISTER
    if not register.is_file():
        errors.append(f"claim register {CLAIM_REGISTER} does not exist")
    else:
        try:
            payload = json.loads(register.read_text())
        except json.JSONDecodeError:
            errors.append(f"claim register {CLAIM_REGISTER} is not JSON")
        else:
            if payload.get("rh_status") != "NOT_EVALUATED":
                errors.append("claim register RH status is not NOT_EVALUATED")
            claims = payload.get("claims", [])
            if len(claims) != 7:
                errors.append(f"claim register has {len(claims)} claims, expected 7")
            for item in claims:
                if item.get("status") != "NOT_EVALUATED":
                    errors.append(f"claim {item.get('id')} is not NOT_EVALUATED")

    tag = field(text, "Tag")
    if tag:
        code, tagged = git("rev-parse", "--verify", f"refs/tags/{tag}^{{commit}}")
        if code != 0:
            errors.append(f"gate tag {tag} is missing")
        elif tagged != canonical_commit:
            errors.append(f"gate tag {tag} points to {tagged}, not {canonical_commit}")

    sidecar = RECORD.with_name(RECORD.name + ".sha256")
    if not sidecar.is_file():
        errors.append("missing SHA-256 sidecar")
    else:
        match = SIDECAR.match(sidecar.read_text().strip())
        if not match:
            errors.append("malformed `<sha256>  <filename>` sidecar line")
        else:
            if match.group(2) != RECORD.name:
                errors.append(f"sidecar names {match.group(2)!r}, expected {RECORD.name!r}")
            actual = hashlib.sha256(RECORD.read_bytes()).hexdigest()
            if match.group(1).lower() != actual:
                errors.append("SHA-256 mismatch")

    signed_keys: set[str] = set()
    for signature in sorted(RECORD.parent.glob(f"{RECORD.name}.*.asc")):
        key_id = signature.name[len(RECORD.name) + 1 : -4].upper()
        if key_id not in all_keys:
            errors.append(f"{signature.name}: signer key is not registered")
            continue
        signed_keys.add(key_id)
        reason = verify_signature(signature, RECORD, all_keys[key_id])
        if reason:
            errors.append(f"{signature.name}: {reason}")
    for missing in sorted(set(active) - signed_keys):
        errors.append(f"missing active reviewer signature {missing}")

    for error in errors:
        print(f"FAIL: {error}")
    if errors:
        raise SystemExit(1)
    print(
        f"tree-binding: OK ({len(bindings)} squash merges, {len(evidence)} evidence citations, "
        f"{len(signed_keys)} signatures, tag {tag})"
    )
    print(f"canonical tree: {canonical_tree}")


if __name__ == "__main__":
    main()
