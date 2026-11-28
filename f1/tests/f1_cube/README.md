# F1-Cube data-level tests

These scripts are executable falsifier checks over the **scaffolding data** in
`F1Cube/Toric/NormalFan.lean`, `F1Cube/Integration/Faces.lean`, and
`F1Cube/Cycles/Fundamentals.lean`.

- `test_boundary_decomposition.py` — face/edge/vertex counts, face-plane incidence,
  and theorem-name coverage.
- `test_metamorphic_axes.py` — axis relabeling and sign-flip invariance of ray data,
  plus cross-plane count parity.

They are **not** proofs of geometry, equivalence, boundary decomposition, lattice
refinement, or RH. All generated reports carry `claim_status: NOT_EVALUATED` and
`rh_status: NOT_EVALUATED`. Audit truth comes from `#print axioms` in the Lean kernel,
not from these finite Python checks.
