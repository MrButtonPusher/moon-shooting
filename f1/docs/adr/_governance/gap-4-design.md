# GAP-4 statement design note — motive semantics named non-goal

**Schema:** `uor/f1-cube-gap-4-design/v1`  
**Date:** 2026-11-28  
**Status:** scope record fixed; no theorem or proof is claimed  
**Governed by:** ADR-0005 P3 entry condition GAP-4, [`gap-closure.md`](gap-closure.md)  
**Prerequisites:** [`GAP-1`](../../../reviews/GAP-1-closure.md), [`GAP-2`](../../../reviews/GAP-2-closure.md), and the fixed [`GAP-3`](gap-3-design.md) statement

This note records the exact boundary of GAP-4. ADR-0005 requires motive
semantics to be **explicitly out of scope**, with `F1Cycle` retained as integer
support only and metamorphic tests explicitly not counted as geometric
invariance. The deliverable is a named non-goal, not a theorem, an attestation,
or an implicit promise that the semantics are already formalized.

## What is in scope

- [`F1Cube/Cycles/Fundamentals.lean`](../../../F1Cube/Cycles/Fundamentals.lean)
  defines `F1Cycle` as `support : List (ℤ × ℤ × ℤ)` with `f1c_cycleEmpty` and
  `f1c_cycleAppend`. The proved lemmas (`f1c_cycleAppend_assoc`,
  `f1c_cycleEmpty_left`, `f1c_cycleEmpty_right`) describe list append only. This
  is integer-indexed support data, not a cycle class, cycle equivalence,
  correspondence, Chow group, or motive.
- The P2 metamorphic tests
  (`tests/f1_cube/test_metamorphic_axes.py`) check data-level axis relabeling
  and parity. They are falsifiers for the encoding; they are not geometric
  invariance results and are not counted as such.
- [`F1Cube/Integration/Faces.lean`](../../../F1Cube/Integration/Faces.lean) and
  the GAP-2 boundary decomposition concern the cube boundary as combinatorial
  geometry. Neither introduces motive semantics.

## Named non-goals

- No category of motives, mixed or pure, and no realization functor.
- No Chow-ring or cycle-class map, no correspondences acting on cycles, and no
  equivalence relation on `F1Cycle` beyond list equality/append structure.
- No claim that the metamorphic tests establish geometric, motivic, or RH
  invariance.
- No cycle-to-RH implication: `F1C-007` is `NOT_EVALUATED` and is not a target
  of this gap or any closure record.
- No promotion of `F1C-004` or `F1C-005`: all four signed gap closures plus a
  separate named, dated, signed evaluation are required for those claims.

## Change control

The scope may be changed only by a new sequentially numbered ADR. An accepted
ADR body is not edited to pretend the non-goal was reversed. A later motive
formalization would need its own theorem names, axiom audit, attestation, and
signed review; it could not be inferred from this record.

## Closure fields

`Verdict: NON_GOAL`, `Theorem: none`, `Attestation: none`. This closes only the
ADR-0005 GAP-4 scope condition. It does not open P3 entry, does not close the P3
phase gate, and does not promote any claim.
