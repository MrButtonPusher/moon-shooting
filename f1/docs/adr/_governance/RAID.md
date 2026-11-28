# RAID Log — F1-Cube Programme

| ID | Type | Description | Basis | Status | Mitigation / resolution | Gate |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **RAID-F1C-001** | Risk | Arithmetic/toric equivalence is stated but not yet proved. | `FRONTIER` | Open | Keep ADR-0004 Proposed; require attestation before acceptance. | P1 |
| **RAID-F1C-002** | Risk | Cube boundary decomposition may not reduce cleanly to F₁-square faces. | `FRONTIER` | Open | State falsifiers first; test all faces, edges, vertices; keep ADR-0005 Proposed. | P2 |
| **RAID-F1C-003** | Risk | New theorems may reintroduce `Classical.choice` or other axioms. | `MEASURED` | Open | Extend `scripts/honesty_audit.sh` to `F1Cube/`; fail on non-minimal axioms. | P3 |
| **RAID-F1C-004** | Issue | Source formulation allows `{propext, Classical.choice, Quot.sound}` but repository enforces stricter `{propext, Quot.sound}`. | `MEASURED` | Closed by policy | Preserve stricter repository gate; no choice reintroduction. | P3 |
| **RAID-F1C-005** | Risk | Blueprint and generated documentation may drift from Lean declarations. | `MODEL` | Open | Enforce `\lean{}` target existence and theorem-list diff in CI. | P4 |
| **RAID-F1C-006** | Risk | F1-cube results may be misread as RH progress or proof. | `FRONTIER` | Open | Claim register; ADR-0002; RH bridge stays `NOT_EVALUATED`. | All |

## Conventions

- `Basis` uses the taxonomy in [`provenance.md`](provenance.md).
- A closed risk needs a dated transition row with evidence.

## Transitions

| Date | ID | From | To | Evidence |
| :--- | :--- | :--- | :--- | :--- |
| 2026-11-28 | RAID-F1C-004 | Open | Closed by policy | ADR-0006 adopts the repository's stricter axiom subset. |
