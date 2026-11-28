#!/usr/bin/env python3
r"""Enforce the enumerated propext-only theorem allowlist.

`Quot.sound` and `propext` are baseline-allowed as the pair {propext, Quot.sound}.
The narrower case `[propext]` without `Quot.sound` is permitted only for fully
qualified theorem names enumerated in FORBIDDEN_AXIOMS.md §6. Permission is
therefore attached to a theorem name, never to a directory or namespace.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POLICY = ROOT / "FORBIDDEN_AXIOMS.md"
REPORT_DIR = ROOT / "reports" / "f1_cube"

SECTION = re.compile(
    r"^## 6\. Enumerated `propext`-only theorem allowlist\s*$(.*?)(?=^## |\Z)",
    re.M | re.S,
)
PROPEXT_ONLY = re.compile(r"^'([^']+)' depends on axioms: \[propext\]$", re.M)


def report_timestamp() -> str:
    epoch = os.environ.get("SOURCE_DATE_EPOCH")
    if epoch:
        return datetime.fromtimestamp(int(epoch), timezone.utc).isoformat(timespec="seconds")
    lock = ROOT / "tools.lock"
    if lock.exists():
        date = json.loads(lock.read_text()).get("generated", "1970-01-01")
        return f"{date}T00:00:00+00:00"
    return "1970-01-01T00:00:00+00:00"


def allowed_names() -> set[str]:
    text = POLICY.read_text()
    match = SECTION.search(text)
    if not match:
        raise SystemExit("FAIL: FORBIDDEN_AXIOMS.md has no §6 propext allowlist")
    block = re.search(r"```text\n(.*?)\n```", match.group(1), re.S)
    if not block:
        raise SystemExit("FAIL: §6 propext allowlist is not a ```text block")
    return {line.strip() for line in block.group(1).splitlines() if line.strip()}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--audit-file", help="file containing #print axioms output; default stdin")
    args = parser.parse_args()

    audit = Path(args.audit_file).read_text() if args.audit_file else sys.stdin.read()
    observed = set(PROPEXT_ONLY.findall(audit))
    allowed = allowed_names()

    unapproved = sorted(observed - allowed)
    stale = sorted(allowed - observed)
    ok = not unapproved and not stale

    checked_at = report_timestamp()
    payload = {
        "schema": "uor/f1-cube-propext-scope/v1",
        "checked_at": checked_at,
        "policy": str(POLICY.relative_to(ROOT)),
        "policy_sha256": hashlib.sha256(POLICY.read_bytes()).hexdigest(),
        "scope_rule": "fully-qualified theorem name; path and namespace are irrelevant",
        "quot_sound_policy": "baseline-allowed in {propext, Quot.sound}",
        "allowed_count": len(allowed),
        "observed_count": len(observed),
        "unapproved": unapproved,
        "stale_allowlist_entries": stale,
        "status": "OK" if ok else "FAIL",
        "rh_status": "NOT_EVALUATED",
    }
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    (REPORT_DIR / "PROPEXT_SCOPE.json").write_text(json.dumps(payload, indent=2) + "\n")

    lines = [
        "# Propext Scope Check — Latest",
        "",
        f"**Checked:** {checked_at}  ",
        f"**Rule:** {payload['scope_rule']}  ",
        f"**Quot.sound:** {payload['quot_sound_policy']}  ",
        f"**Status:** `{payload['status']}`",
        "",
        f"Allowed names: {len(allowed)}. Observed `[propext]`-only names: {len(observed)}.",
        "",
        "## Unapproved propext-only theorems",
        "",
    ]
    lines.extend([f"- `{name}`" for name in unapproved] or ["None."])
    lines.extend(["", "## Stale allowlist entries", ""])
    lines.extend([f"- `{name}`" for name in stale] or ["None."])
    lines.extend(["", "This report is generated; do not hand-edit it.", ""])
    (REPORT_DIR / "PROPEXT_SCOPE.md").write_text("\n".join(lines))

    print(f"propext-scope: {payload['status']} ({len(observed)} observed, {len(allowed)} allowed)")
    for name in unapproved:
        print(f"FAIL: unapproved propext-only theorem {name}")
    for name in stale:
        print(f"FAIL: stale propext allowlist entry {name}")
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
