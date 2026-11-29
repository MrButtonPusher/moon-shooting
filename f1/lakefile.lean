import Lake
open Lake DSL

/-!
The 𝔽₁ Square with an Intersection Theory — a research program toward
`Spec ℤ ×_{𝔽₁} Spec ℤ` and the Hodge-index positivity that is the Riemann Hypothesis.

This package extends the UOR-Foundation Lean library (the `uor` package). The exact v0.5.2
sources (resolved revision `392c7f91e202cf7d119997ac14497444416ed2ce`) are vendored under
`vendor/uor/` with per-file digests in `vendor/uor/PROVENANCE.md`; see ADR-0010.
-/

package f1square where
  leanOptions := #[
    ⟨`autoImplicit, false⟩
  ]
  -- Raise the kernel evaluator's thread stack so the tightened n=5 constant-precision brackets
  -- (large-N `decide` certificates: γ₂/γ₃ uppers, etc.) reduce without a C-stack overflow.
  -- This is a stack-size flag only — the proofs stay fully kernel-checked (NOT `native_decide`).
  moreLeanArgs := #["--tstack=16000000"]

require uor from "vendor/uor"

@[default_target]
lean_lib F1Square where
  -- Root module: `F1Square.lean` at the repository root (default srcDir ".").
  -- Keeps the seed's `UOR.Bridge.F1Square` namespace, extending the `UOR` library.

@[default_target]
lean_lib F1Cube where
  -- Root module: `F1Cube.lean` at the repository root (default srcDir ".").
  -- Phase 0 smoke witness only; planned modules are mapped in docs/blueprint/blueprint.tex.
