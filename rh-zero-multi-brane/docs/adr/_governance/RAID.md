# RAID Log — RH-ZMB Programme

| ID | Type | Description | Basis | Status | Mitigation / Resolution | Gate |
|---|---|---|---|---|---|---|
| **RAID-001** | Risk | T5 Hodge negative-definiteness on $H^\perp$ may fail at large prime cutoffs due to spectral leakage | `FRONTIER` | Open | Numerical signature check in test harness up to $p_N$; track eigenvalue margins. | TRR |
| **RAID-002** | Risk | Combinatorial bound $4^n$ allows too much sieve leakage, underpowering the combinatorial channel | `MEASURED` | Closed | ADR-0005 replaces $4^n$ with Stirling $\frac{4^n}{\sqrt{\pi n}}$ and prime-gated P2C distributions. | CDR |
| **RAID-003** | Assumption | The spectral and combinatorial channels share a common multiplicity structure | `MODEL` | Open | Coupled dual-channel loss $R_{\text{err}} + R_{\text{bin}}$ in $Z\text{-MOD}$. | CDR |
| **RAID-004** | Issue | Original notes `Riemann-zero-as-multi-brane.txt` contain unformatted discussion blocks | `MEASURED` | Closed | Formalized into structured ADRs and executable mathematical tests. | PDR |
| **RAID-005** | Dependency | Requires Python 3 standard library with reproducible numerical routines | `MEASURED` | Closed | Test harness implemented using pure Python with exact fractions and float fallback. | PDR |
| **RAID-006** | Issue | The three-class matrix Q is singular (rank 2, null vector `(1,1,-1)`), contradicting the claimed signature `(1,2)` | `MEASURED` | Open | Resolve `Δ ∼ F_h + F_v`; define the independent basis; recompute the form; supersede ADR-0004; do not cite Hodge verification until settled. | CDR / TRR |
| **RAID-007** | Issue | `spec/adr/0004/F1Square.lex.tex` proves reflexive definitions and does not encode the intersection form, Hodge hypotheses, or RH implication | `MEASURED` | Open | Encode the real matrix/bilinear form and full hypotheses; require an adequacy review for each theorem. | TRR |
| **RAID-008** | Risk | README and test messages state constructive equivalence to RH or Hodge verification beyond current evidence | `MEASURED` | Open | Add claim register; mark RH bridge `NOT_EVALUATED`; narrow Hodge test messages; update README current-state table. | PDR / TRR |
| **RAID-009** | Dependency | CI workflow paths and receipt comparison assume a layout that is not guaranteed by a clean checkout | `MEASURED` | Open | Use repository-relative paths, pinned action SHAs, and artifact drift checks in required PR workflows. | PDR / SOW |

## Conventions
- `Basis` uses the taxonomy in [`provenance.md`](provenance.md).
- Any retired risk must record a dated transition entry below with verifiable evidence.

## Transitions

| Date | ID | From | To | Evidence |
|---|---|---|---|---|
| 2026-11-23 | RAID-004 | Open | Closed | Foundational ADR set (ADR-0001 to ADR-0005) and test suite authored. |
| 2026-11-23 | RAID-005 | Open | Closed | Production test runner `run_tests.py` operational with zero third-party dependencies required. |
| 2026-11-23 | RAID-002 | Open | Closed | ADR-0005 adopted; Stirling & prime-gated bounds implemented and tested in `test_combinatorial_bounds.py`. |
