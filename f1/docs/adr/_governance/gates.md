# Phase-Gate Criteria — F1-Cube Programme

The F1-cube programme proceeds through five gates. A gate closes only when its ADR status, mathematical criteria, and software evidence all agree.

| Gate | Focus | Mathematical criteria | Software / evidence criteria |
| :--- | :--- | :--- | :--- |
| **P0** | Blueprint & Scoping | Blueprint defines affine `AF₁³` and toric-polytope perspectives; every item has `\lean{}` and `\uses{}`. | Project skeleton pinned; `F1Cube/Smoke.lean` builds; ADR checker green. |
| **P1** | Core Formulation | Arithmetic triple product and toric normal-fan model defined; equivalence theorem stated. | Definitions compile; claim register updated; equivalence ADR remains Proposed until attested. |
| **P2** | Integration & Theorems | Face/edge/vertex decomposition and foundational cycle/motive operations formalized. | Integration and metamorphic tests pass; axiom audit covers all new public theorems. |
| **P3** | Production Hardening | No new axioms; no `sorry`; theorem list matches audit list. | Fast pre-commit under 30s; full CI green; coverage threshold met. |
| **P4** | Release & Maintenance | Generated docs match proved declarations; limitations and open crux stated. | Tag, release evidence, docs deployment, dependency compatibility check. |

## Non-negotiable promotion rules

1. No accepted ADR body is edited in place; corrections are new superseding ADRs.
2. No theorem-shaped ADR is accepted without an existing attestation report.
3. No claim is promoted from `[FRONTIER]` to `[MEASURED]` without kernel-attested evidence.
4. No RH implication is asserted by this programme without its own audited proof.
5. The repository axiom gate is never weakened to admit a new theorem.
