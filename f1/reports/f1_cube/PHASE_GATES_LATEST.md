# F1-Cube Phase Gates — Latest

**Checked:** 2026-11-28T00:00:00+00:00  
**Schema:** `uor/f1-cube-phase-gates/v1`  
**Rule:** A gate closes only when its governing ADR is Accepted and every mathematical and evidence requirement exists.  
**Strict rule:** --strict fails only on BLOCKED_BY_ADR/BLOCKED_BY_OTHER; OPEN passes with an explicit warning

| Gate | Focus | ADR | ADR status | Math | Evidence | State |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| P0 | Blueprint & Scoping | ADR-0003 | Accepted | 1/1 | 3/3 | `CLOSED` |
| P1 | Core Formulation | ADR-0004 | Proposed | 4/4 | 2/2 | `BLOCKED_BY_ADR` |
| P2 | Integration & Theorems | ADR-0005 | Proposed | 3/3 | 2/2 | `BLOCKED_BY_ADR` |
| P3 | Production Hardening | ADR-0006 | Accepted | 1/1 | 2/4 | `OPEN` |
| P4 | Release & Maintenance | ADR-0007 | Accepted | 1/3 | 0/2 | `OPEN` |

## Missing requirements

### P3 — Production Hardening
- `[EVIDENCE]` `P3-E3` Coverage threshold report — `reports/f1_cube/P3-coverage.json`
- `[EVIDENCE]` `P3-E4` Pre-commit timing report — `reports/f1_cube/P3-hook-timing.json`

### P4 — Release & Maintenance
- `[MATH]` `P4-M1` Formal conventions record — `CONVENTIONS.md`
- `[MATH]` `P4-M3` Deployed generated documentation entry point — `docs/blueprint/html/index.html`
- `[EVIDENCE]` `P4-E1` Release evidence bundle — `reports/f1_cube/RELEASE_EVIDENCE.md`
- `[EVIDENCE]` `P4-E2` Dependency compatibility check — `reports/f1_cube/P4-dependency-check.json`

## Interpretation

- `BLOCKED_BY_ADR`: governing ADR is not `Accepted`; no amount of file evidence closes the gate.
- `OPEN`: ADR is accepted but required mathematical or evidence artifacts are absent.
- `CLOSED`: governing ADR is accepted and every listed requirement exists.
- `--strict` blocks only `BLOCKED_BY_ADR` and `BLOCKED_BY_OTHER`; `OPEN` is a warning, not a failure.
- This report is generated; do not hand-edit it. RH remains `NOT_EVALUATED`.
