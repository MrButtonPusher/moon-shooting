#!/usr/bin/env python3
r"""Check the versioned forbidden-marker policy in FORBIDDEN_AXIOMS.md.

Unlike a raw grep, this strips Lean comments before matching, so documentation
that discusses forbidden markers does not fail the gate. The policy document is
pinned in tools.lock; a policy change requires a new ADR and a lock update.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POLICY = ROOT / "FORBIDDEN_AXIOMS.md"
REPORT_DIR = ROOT / "reports" / "f1_cube"

MARKER = re.compile(
    r"\b(?:axiom|unsafe|native_decide|Classical\.choice|Lean\.ofReduceBool|sorryAx|trustCompiler)\b"
    r"|@\[implemented_by\]"
)
BLOCK_COMMENT = re.compile(r"/-.*?-/", re.S)
LINE_COMMENT = re.compile(r"--[^\n]*")


def report_timestamp() -> str:
    """Reproducible timestamp: SOURCE_DATE_EPOCH, else the tools.lock date."""
    epoch = os.environ.get("SOURCE_DATE_EPOCH")
    if epoch:
        return datetime.fromtimestamp(int(epoch), timezone.utc).isoformat(timespec="seconds")
    lock = ROOT / "tools.lock"
    if lock.exists():
        date = json.loads(lock.read_text()).get("generated", "1970-01-01")
        return f"{date}T00:00:00+00:00"
    return "1970-01-01T00:00:00+00:00"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def strip_comments(text: str) -> str:
    def keep_newlines(match: re.Match[str]) -> str:
        return "\n" * match.group(0).count("\n")

    return LINE_COMMENT.sub("", BLOCK_COMMENT.sub(keep_newlines, text))


def source_files() -> list[Path]:
    files = [ROOT / "F1Square.lean", ROOT / "F1Cube.lean"]
    for directory in ("F1Square", "F1Cube"):
        files.extend(sorted((ROOT / directory).rglob("*.lean")))
    files.extend(
        [
            ROOT / "scripts" / "audit_axioms.lean",
            ROOT / "scripts" / "audit_f1cube.lean",
            ROOT / "scripts" / "audit_f1cube_integration.lean",
        ]
    )
    return [path for path in files if path.exists()]


def main() -> None:
    if not POLICY.exists():
        raise SystemExit(f"FAIL: missing policy file {POLICY}")
    findings: list[dict] = []
    sources = source_files()
    for path in sources:
        code = strip_comments(path.read_text())
        for number, line in enumerate(code.splitlines(), 1):
            if MARKER.search(line):
                findings.append(
                    {
                        "path": str(path.relative_to(ROOT)),
                        "line": number,
                        "text": line.strip(),
                    }
                )

    ok = not findings
    checked_at = report_timestamp()
    payload = {
        "schema": "uor/f1-cube-forbidden-markers/v1",
        "checked_at": checked_at,
        "policy": str(POLICY.relative_to(ROOT)),
        "policy_sha256": sha256(POLICY),
        "sources": [str(path.relative_to(ROOT)) for path in sources],
        "findings": findings,
        "status": "CLEAN" if ok else "FAIL",
        "rh_status": "NOT_EVALUATED",
        "note": "Comment-stripped source markers only; kernel axiom truth comes from #print axioms.",
    }
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    (REPORT_DIR / "FORBIDDEN_MARKERS.json").write_text(json.dumps(payload, indent=2) + "\n")

    lines = [
        "# Forbidden Marker Check — Latest",
        "",
        f"**Checked:** {checked_at}  ",
        f"**Policy:** `{payload['policy']}` (`{payload['policy_sha256'][:12]}`)  ",
        f"**Status:** `{payload['status']}`",
        "",
    ]
    if findings:
        lines.extend(
            [
                "| File | Line | Code |",
                "| :--- | ---: | :--- |",
            ]
        )
        for finding in findings:
            lines.append(
                f"| `{finding['path']}` | {finding['line']} | `{finding['text']}` |"
            )
    else:
        lines.append("No forbidden source-level markers found.")
    lines.extend(["", "This report is generated; do not hand-edit it.", ""])
    (REPORT_DIR / "FORBIDDEN_MARKERS.md").write_text("\n".join(lines))

    print(f"forbidden-markers: {payload['status']} ({len(sources)} sources, {len(findings)} findings)")
    for finding in findings:
        print(f"FAIL: {finding['path']}:{finding['line']}: {finding['text']}")
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
