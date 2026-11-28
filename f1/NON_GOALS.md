# Non-goals for the F₁-cube programme

These boundaries are as important as the phase gates. Passing a gate never expands them.

1. **No universal computation claim.** The Lean layer proves kernel-checked theorems about explicitly defined scaffolding types. It does not claim a universal computation, decision procedure, or all-purpose arithmetic engine.
2. **No all-mathematics formalization.** The source formulation is scoped to the affine and toric cube perspectives and their staged bridge to the existing F₁-square. Unrelated mathematics is out of scope.
3. **No RH implication.** `F1C-007` is fixed at `NOT_EVALUATED`. No test, attestation, or phase completion may assert a Riemann Hypothesis consequence.
4. **No motive semantics in P2.** `F1Cube/Cycles/Fundamentals.lean` provides support-append algebra only. Higher-cycle and motive semantics require a later, separately reviewed phase.
5. **No scaffold-to-geometry inference.** Boundary counts, ray enumerations, incidence predicates, and metamorphic tests are data-level falsifier checks. They are not geometric theorems, not equivalence proofs, and not lattice-refinement proofs.

See [`ADR-0005`](docs/adr/ADR-0005-adopt-staged-integration-from-f1-cube-to-f1-square.md) for the binding P2-exit non-claims and [`docs/adr/_governance/claim-register-schema.md`](docs/adr/_governance/claim-register-schema.md) for why evidence pointers never promote a claim.
