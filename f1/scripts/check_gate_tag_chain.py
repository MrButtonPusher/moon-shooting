#!/usr/bin/env python3
r"""Verify signed gate-closure tags and their ancestry.

This is the compensating control for unavailable server-side branch protection.
A tag is trusted only when:

1. it exists in the repository's refs and is an annotated tag object;
2. its tagged commit is an ancestor of the checked-out HEAD;
3. its detached GPG signature verifies against the gate-closure key registered
   in REVIEWERS.md.

Ancestry is checked before signature verification so a rewritten-history tag
fails for the intended reason. Missing GPG, missing public keys, or an
unregistered signing key are failures, never skips.

Usage:
    python3 scripts/check_gate_tag_chain.py \
      --require p2-scaffold-closure --optional p1-p2-closure
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
from pathlib import Path

DEFAULT_ROOT = Path(__file__).resolve().parents[1]
REGISTRY = DEFAULT_ROOT / "REVIEWERS.md"
DEFAULT_REQUIRED = ["p2-scaffold-closure"]
DEFAULT_OPTIONAL = ["p1-p2-closure"]


def reviewer_registry() -> dict[str, tuple[str, str]]:
    if not REGISTRY.exists():
        return {}
    pattern = (
        r"^\|\s*([^|]+?)\s*\|\s*`([0-9A-Fa-f]+)`\s*\|\s*`([0-9A-Fa-f]+)`\s*"
        r"\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|"
    )
    return {
        identity.strip(): (key_id.upper(), fingerprint.upper())
        for identity, key_id, fingerprint, _scope, status in re.findall(
            pattern, REGISTRY.read_text(), re.M
        )
        if status.strip().lower() == "active"
    }


def gate_tag_fingerprint(registry: dict[str, tuple[str, str]]) -> str | None:
    text = REGISTRY.read_text() if REGISTRY.exists() else ""
    match = re.search(r"gate-closure tag[^`]*`[^`]+`[^`]*signed with `([0-9A-Fa-f]+)`", text)
    if not match:
        return None
    key_id = match.group(1).upper()
    for _, (registered_id, fingerprint) in registry.items():
        if registered_id == key_id:
            return fingerprint
    return None


def git(repo: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", "-C", str(repo), *args], capture_output=True, text=True
    )


def verify_tag_signature(
    repo: Path, tag: str, expected_fingerprint: str
) -> tuple[bool, str]:
    if not shutil.which("gpg"):
        return False, "GPG unavailable; gate tag signature cannot fail open"
    # `git tag -v` strips the armored block and verifies it over the canonical
    # tag payload, which `gpg --verify <raw-tag-object>` cannot do directly.
    proc = git(repo, "tag", "-v", tag)
    combined = f"{proc.stdout}\n{proc.stderr}"
    fingerprints = {
        value.upper()
        for value in re.findall(
            r"\busing\s+\S+\s+key\s+([0-9A-Fa-f]{16,40})", combined
        )
    }
    if proc.returncode != 0:
        return False, "detached tag signature verification failed"
    if expected_fingerprint not in fingerprints:
        return False, "tag was not signed by the registered gate-closure key"
    return True, ""


def check_tag(
    repo: Path, tag: str, head_commit: str, expected_fingerprint: str
) -> list[str]:
    errors: list[str] = []
    if git(repo, "show-ref", "--verify", "--quiet", f"refs/tags/{tag}").returncode != 0:
        errors.append(f"missing required gate tag {tag}")
        return errors

    kind = git(repo, "cat-file", "-t", f"refs/tags/{tag}")
    if kind.returncode != 0 or kind.stdout.strip() != "tag":
        errors.append(f"gate tag {tag} is not an annotated tag object")
        return errors

    tagged = git(repo, "rev-parse", "--verify", f"refs/tags/{tag}^{{commit}}")
    if tagged.returncode != 0:
        errors.append(f"gate tag {tag} does not resolve to a commit")
        return errors
    tagged_commit = tagged.stdout.strip()

    ancestor = git(repo, "merge-base", "--is-ancestor", tagged_commit, head_commit)
    if ancestor.returncode != 0:
        errors.append(
            f"gate tag {tag} points to {tagged_commit}, which is not an ancestor of {head_commit}"
        )
        return errors

    ok, reason = verify_tag_signature(repo, tag, expected_fingerprint)
    if not ok:
        errors.append(f"gate tag {tag}: {reason}")
        return errors

    print(f"gate-tag {tag}: OK (ancestor {tagged_commit[:12]}, signature verified)")
    return errors


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--require", action="append", default=[])
    parser.add_argument("--optional", action="append", default=[])
    parser.add_argument("--head", default="HEAD")
    parser.add_argument("--repo", type=Path, default=DEFAULT_ROOT)
    args = parser.parse_args()

    repo = args.repo.resolve()
    required = args.require or DEFAULT_REQUIRED
    optional = args.optional or DEFAULT_OPTIONAL

    head = git(repo, "rev-parse", "--verify", f"{args.head}^{{commit}}")
    if head.returncode != 0:
        raise SystemExit(f"FAIL: cannot resolve --head {args.head}")
    head_commit = head.stdout.strip()

    registry = reviewer_registry()
    expected_fingerprint = gate_tag_fingerprint(registry)
    errors: list[str] = []
    if not expected_fingerprint:
        errors.append("REVIEWERS.md does not register a gate-closure signing fingerprint")

    for tag in required:
        errors.extend(check_tag(repo, tag, head_commit, expected_fingerprint or ""))
    for tag in optional:
        if git(repo, "show-ref", "--verify", "--quiet", f"refs/tags/{tag}").returncode == 0:
            errors.extend(check_tag(repo, tag, head_commit, expected_fingerprint or ""))
        else:
            print(f"gate-tag {tag}: ABSENT (optional until phase closure)")

    for error in errors:
        print(f"FAIL: {error}")
    if errors:
        raise SystemExit(1)
    print("gate-tag chain: PASS")


if __name__ == "__main__":
    main()
