# RAID Register — MAYA-MVG

| ID | Type | Description | Basis | Status | Mitigation | Gate |
|---|---|---|---|---|---|---|
| RAID-001 | Risk | Historical claims presented as formal facts | FRONTIER | Open | Provenance tags plus witnesses | PDR |
| RAID-002 | Risk | Rank-weight drift (360 vs 400) | MODEL | Open | INV-003/004 in both planes | CDR |
| RAID-006 | Issue | `epsilon_curvature` unresolved | FRONTIER | Open | Typed parameter; unset means fail closed | TRR |
| RAID-009 | Risk | Artifacts written outside target folder | MEASURED | Closed | All roots relative to project; scaffold confined | PDR |

## Transitions

| Date | ID | From | To | Evidence |
|---|---|---|---|---|
| 2026-11-25 | RAID-009 | Open | Closed | `scaffold_mayan_lexlean.py` writes only beneath its own directory. |
