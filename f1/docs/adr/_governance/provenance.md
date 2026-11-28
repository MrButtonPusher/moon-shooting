# Provenance Basis Taxonomy — F1-Cube

Every substantive claim in an ADR, blueprint, Lean module, test, or report carries one explicit basis tag.

| Basis | Definition | Evidentiary standard | Retirement |
| :--- | :--- | :--- | :--- |
| `[MEASURED]` | Kernel-checked proof, machine-generated test result, or exact algebraic evaluation. | `lake build`, `#print axioms`, generated test/attestation report. | Fails reproducible re-run or axiom audit. |
| `[MODEL]` | Derived from stated definitions, formal constructions, or explicit logical dependencies. | Blueprint dependency graph plus Lean declaration implementing the statement. | Counterexample, inconsistent definition, or failed adequacy review. |
| `[FRONTIER]` | Open conjecture, unproved equivalence, or planned construction. | Precise statement with named falsifiers; no acceptance without attestation. | Proof, refutation, or recorded retraction. |
| `[RETRACTED]` | Disproven or superseded claim. | New ADR or claim-register transition with evidence. | Permanent; link the replacement record. |

## Application rules

- A theorem-shaped ADR with `lexlean_module != none` remains `Proposed` until `attestation` names an existing report and the ADR is accepted.
- A non-theorem ADR may be `Accepted` when its process decision is ratified and hash-locked.
- Finite numerical agreement is `[MEASURED]` about the finite run, never a proof of a universal claim.
- RH remains open; any F1-cube-to-RH implication is `[FRONTIER]` and `NOT_EVALUATED` until separately proved and audited.
