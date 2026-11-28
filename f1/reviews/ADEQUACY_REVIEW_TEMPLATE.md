# Adequacy review — <claim ID>

**Review ID:** `<GATE>-adequacy`  
**Date:** `YYYY-MM-DD`  
**Reviewer:** `<name or role>`  
**Claim ID:** `<F1C-NNN>`  
**Gate:** `<P0..P4>`  
**Verdict:** `ADEQUATE` / `INADEQUATE` / `NOT_EVALUATED`

## Scope

- Lean declarations inspected: `<module path and declaration names>`
- Blueprint items covered: `<\\lean{} names>`
- Attestation report: `<reports/f1_cube/...-verify.json>`

## Intended object

State the mathematical object the formalization is claimed to represent.

## Definition mapping

| Intended notion | Lean definition | Match? | Note |
| :--- | :--- | :--- | :--- |
| `<notion>` | `<declaration>` | `YES`/`NO` | `<why>` |

## Hypotheses and conclusion

List each hypothesis of the theorem and whether the Lean statement preserves it.

## Known gaps

List mismatches, missing hypotheses, or simplifications. A gap requires `INADEQUATE` or `NOT_EVALUATED`.

## Decision

- [ ] Kernel proof exists.
- [ ] Axiom audit passes with `{propext, Quot.sound}` only.
- [ ] Definitions encode the intended object.
- [ ] Conclusion matches the claim statement.
- [ ] Verdict recorded in the claim register.

Do not promote the claim unless every box is checked and the verdict is `ADEQUATE`.
