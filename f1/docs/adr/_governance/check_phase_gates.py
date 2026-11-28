#!/usr/bin/env python3
"""Evaluate F1-Cube phase gates and emit paired Markdown/JSON reports.

The report is advisory by default. --strict blocks only governance-blocked
gates (BLOCKED_BY_ADR or BLOCKED_BY_OTHER). OPEN is an explicit
not-yet-started state: it passes with a warning, so accepting ADR-0004/0005
does not make P3/P4 OPEN gates look non-compliant by the project's own rule.

Usage:
    python3 docs/adr/_governance/check_phase_gates.py
    python3 docs/adr/_governance/check_phase_gates.py --strict
"""

from __future__ import annotations

import argparse
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
GOV = Path(__file__).resolve().parent
CONFIG = GOV / "phase_gates.json"
ADR_DIR = GOV.parent
REPORT_DIR = ROOT / "reports" / "f1_cube"
STRICT_RULE = (
    "--strict fails only on BLOCKED_BY_ADR/BLOCKED_BY_OTHER; "
    "OPEN passes with an explicit warning"
)
BLOCKING_STATES = {"BLOCKED_BY_ADR", "BLOCKED_BY_OTHER"}


def report_timestamp() -> str:
    """Reproducible timestamp: SOURCE_DATE_EPOCH, else committed tools.lock date.

    Fresh checkouts contain tools.lock, so the fallback is stable. A true
    bootstrap with no tools.lock uses the fixed epoch 1970-01-01T00:00:00+00:00.
    """
    epoch = os.environ.get("SOURCE_DATE_EPOCH")
    if epoch:
        return datetime.fromtimestamp(int(epoch), timezone.utc).isoformat(timespec="seconds")
    lock = ROOT / "tools.lock"
    if lock.exists():
        date = json.loads(lock.read_text()).get("generated", "1970-01-01")
        return f"{date}T00:00:00+00:00"
    return "1970-01-01T00:00:00+00:00"


def adr_statuses() -> dict[str, str]:
    statuses: dict[str, str] = {}
    for path in ADR_DIR.glob("ADR-*.md"):
        match = re.match(r"ADR-(\d{4})-", path.stem)
        status_match = re.search(r"^status: (.+)$", path.read_text(), re.M)
        if match and status_match:
            statuses[f"ADR-{match.group(1)}"] = status_match.group(1).strip().strip("\"'")
    return statuses


def evaluate(config: dict, statuses: dict[str, str]) -> list[dict]:
    results: list[dict] = []
    for gate in config["gates"]:
        missing_math = [
            req for req in gate["mathematical"] if not (ROOT / req["path"]).exists()
        ]
        missing_evidence = [
            req for req in gate["evidence"] if not (ROOT / req["path"]).exists()
        ]
        adr_status = statuses.get(gate["adr"], "MISSING")
        if adr_status != "Accepted":
            state = "BLOCKED_BY_ADR"
        elif missing_math or missing_evidence:
            state = "OPEN"
        else:
            state = "CLOSED"
        results.append(
            {
                "id": gate["id"],
                "focus": gate["focus"],
                "adr": gate["adr"],
                "adr_status": adr_status,
                "state": state,
                "mathematical_total": len(gate["mathematical"]),
                "mathematical_present": len(gate["mathematical"]) - len(missing_math),
                "evidence_total": len(gate["evidence"]),
                "evidence_present": len(gate["evidence"]) - len(missing_evidence),
                "missing_mathematical": missing_math,
                "missing_evidence": missing_evidence,
            }
        )
    return results


def render_markdown(config: dict, results: list[dict], checked_at: str) -> str:
    lines = [
        "# F1-Cube Phase Gates — Latest",
        "",
        f"**Checked:** {checked_at}  ",
        f"**Schema:** `{config['schema']}`  ",
        f"**Rule:** {config['close_rule']}  ",
        f"**Strict rule:** {STRICT_RULE}",
        "",
        "| Gate | Focus | ADR | ADR status | Math | Evidence | State |",
        "| :--- | :--- | :--- | :--- | ---: | ---: | :--- |",
    ]
    for gate in results:
        lines.append(
            f"| {gate['id']} | {gate['focus']} | {gate['adr']} | "
            f"{gate['adr_status']} | "
            f"{gate['mathematical_present']}/{gate['mathematical_total']} | "
            f"{gate['evidence_present']}/{gate['evidence_total']} | "
            f"`{gate['state']}` |"
        )
    lines.extend(["", "## Missing requirements", ""])
    if all(
        not gate["missing_mathematical"] and not gate["missing_evidence"]
        for gate in results
    ):
        lines.append("None.")
    for gate in results:
        if gate["missing_mathematical"] or gate["missing_evidence"]:
            lines.append(f"### {gate['id']} — {gate['focus']}")
            for req in gate["missing_mathematical"]:
                lines.append(f"- `[MATH]` `{req['id']}` {req['description']} — `{req['path']}`")
            for req in gate["missing_evidence"]:
                lines.append(f"- `[EVIDENCE]` `{req['id']}` {req['description']} — `{req['path']}`")
            lines.append("")
    lines.extend(
        [
            "## Interpretation",
            "",
            "- `BLOCKED_BY_ADR`: governing ADR is not `Accepted`; no amount of file evidence closes the gate.",
            "- `OPEN`: ADR is accepted but required mathematical or evidence artifacts are absent.",
            "- `CLOSED`: governing ADR is accepted and every listed requirement exists.",
            "- `--strict` blocks only `BLOCKED_BY_ADR` and `BLOCKED_BY_OTHER`; `OPEN` is a warning, not a failure.",
            "- This report is generated; do not hand-edit it. RH remains `NOT_EVALUATED`.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--strict",
        action="store_true",
        help="fail on BLOCKED_BY_ADR/BLOCKED_BY_OTHER; warn on OPEN",
    )
    args = parser.parse_args()

    config = json.loads(CONFIG.read_text())
    checked_at = report_timestamp()
    results = evaluate(config, adr_statuses())

    payload = {
        "schema": "uor/f1-cube-phase-gate-report/v1",
        "source_config": str(CONFIG.relative_to(ROOT)),
        "checked_at": checked_at,
        "close_rule": config["close_rule"],
        "strict_rule": STRICT_RULE,
        "strict_blocking_states": sorted(BLOCKING_STATES),
        "rh_status": "NOT_EVALUATED",
        "gates": results,
    }
    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    (REPORT_DIR / "PHASE_GATES_LATEST.json").write_text(
        json.dumps(payload, indent=2) + "\n"
    )
    (REPORT_DIR / "PHASE_GATES_LATEST.md").write_text(
        render_markdown(config, results, checked_at)
    )

    for gate in results:
        print(
            f"{gate['id']}: {gate['state']} "
            f"(ADR {gate['adr_status']}, math "
            f"{gate['mathematical_present']}/{gate['mathematical_total']}, evidence "
            f"{gate['evidence_present']}/{gate['evidence_total']})"
        )
    print(f"Reports: {REPORT_DIR / 'PHASE_GATES_LATEST.md'}")
    if args.strict:
        for gate in results:
            if gate["state"] == "OPEN":
                print(
                    f"WARN: {gate['id']} is OPEN (accepted ADR, requirements not yet present)"
                )
        blocking = [gate["id"] for gate in results if gate["state"] in BLOCKING_STATES]
        if blocking:
            print(f"FAIL: --strict blocked by {', '.join(blocking)}")
            raise SystemExit(1)
        print("--strict: PASS (OPEN gates warned, not blocked)")


if __name__ == "__main__":
    main()
