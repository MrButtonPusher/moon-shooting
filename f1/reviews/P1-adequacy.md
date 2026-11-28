# Adequacy review — P1 / F1C-001, F1C-002, F1C-003

**Review ID:** `P1-adequacy`  
**Date:** 2026-11-28  
**Reviewer:** Formal Verification (scoping pass)  
**Claims:** `F1C-001`, `F1C-002`, `F1C-003`  
**Gate:** `P1`  
**Verdict:** `NOT_EVALUATED`

## Scope

- Lean declarations inspected:
  - `F1Cube/Arithmetic/SpecZProduct.lean` — `SpecZFactorPoint`, `SpecZProductPoint`, `f1c_arithmetic_axes`, `f1c_arithmetic_axis_count`.
  - `F1Cube/Toric/NormalFan.lean` — `CubeRayKind`, `CubeRay`, `ToricCube`, `f1c_standardCube`, `f1c_toric_rays`, `f1c_toric_ray_count`.
  - `F1Cube/Equivalence/Cube.lean` — `CubeEquivalence`, `CubeEquivalenceStatement`, `f1c_equivalence_bijective`.
- Blueprint items covered: `def:affine-cube`, `def:toric-cube`, `thm:cube-equivalence`.
- Attestation: [`reports/f1_cube/0004-Cube-verify.json`](../reports/f1_cube/0004-Cube-verify.json).

## Intended object

The source formulation asks for a three-fold `Spec Z ×_{F_1} Spec Z ×_{F_1} Spec Z`, a
toric/polytope model from the normal fan of the standard 3-cube, and an isomorphism
between them in the F1 framework.

## Definition mapping

| Intended notion | Lean definition | Match? | Note |
| :--- | :--- | :--- | :--- |
| Triple product of Spec(Z) factors | `SpecZProductPoint` | `NO` | Coordinate scaffolding only; no scheme or monoid universal property is encoded. |
| Normal fan rays from `(0,0,0)` | `f1c_standardCube` | `PARTIAL` | Ray directions are enumerated exactly, but fan axioms and cones are not formalized. |
| Equivalence in F1 framework | `CubeEquivalence` | `NO` | Interface only; no witness is supplied and the proposition is uninhabited here. |

## Hypotheses and conclusion

`f1c_equivalence_bijective` is conditional on an arbitrary `CubeEquivalence` witness.
It proves that the forward map would be bijective if such a witness existed. It does not
prove that a witness exists.

## Known gaps

- No scheme-theoretic or monoid-theoretic model of `Spec Z` is present.
- No fan/cone incidence or normal-fan universal property is formalized.
- No structure-preserving equivalence witness has been constructed.
- The attestation is axiom-clean but covers only asserted scaffolding theorems.

## Decision

- [x] Kernel proof exists for the listed scaffolding theorems.
- [x] Axiom audit passes with `{propext, Quot.sound}` only.
- [ ] Definitions encode the intended object.
- [ ] Conclusion matches the claim statement.
- [ ] Verdict recorded in the claim register.

**Verdict: `NOT_EVALUATED`.** `F1C-001`, `F1C-002`, and `F1C-003` remain `NOT_EVALUATED`
in `reports/f1_cube_claim_register.json`. ADR-0004 remains `Proposed`.
