# Forbidden axioms and smuggling markers

**Policy version:** `1.2.0`  
**Date:** 2026-11-28  
**Scope:** all Lean sources in `F1Square.lean`, `F1Square/`, `F1Cube.lean`, `F1Cube/`, and the F1Cube audit files.  
**Enforcement:** `scripts/check_forbidden_markers.py`, called by `scripts/honesty_audit.sh`, and the `#print axioms` gate in that same script.

This document is the reviewed, versioned list of markers. It is pinned by SHA-256 in `tools.lock`. Changing the list requires a new sequentially numbered ADR and a synchronized `tools.lock` update in the same change; CI fails on any digest drift.

## 1. Authoritative axiom rule

`#print axioms` output is authoritative. Every audited theorem must either depend on no axioms or depend only on the global subset:

```text
{ propext, Quot.sound }
```

`Quot.sound` is **baseline-allowed**, not forbidden. This is a deliberate design constraint: quotient-backed `Finset`/`Multiset`/`List` internals pull it in, and forbidding it would collapse the usable fragment. `propext` is also baseline-allowed as part of that pair. There are no namespace or path exceptions. In particular, `Classical.choice` is forbidden everywhere, including cycle and motive scaffolding.

The narrower case of a theorem depending on `[propext]` **without** `Quot.sound` is governed by an explicitly enumerated theorem-name allowlist in §6, not by its file path or namespace. Moving a theorem between files does not change its permission.

Any axiom not in the subset is forbidden, including but not limited to:

- `sorryAx` (from `sorry` or an admitted proof)
- `Lean.ofReduceBool` (from `native_decide`)
- `trustCompiler`
- `Classical.choice`
- any custom `axiom` or `constant` introduced without a proof

## 2. Textual source markers

These markers are forbidden in Lean code after comments are stripped. They are checked separately because `#print axioms` cannot always observe `unsafe` or `@[implemented_by]`:

```text
axiom
unsafe
@[implemented_by]
native_decide
Classical.choice
Lean.ofReduceBool
sorryAx
trustCompiler
```

Mentioning these words in comments or documentation is allowed. The checker strips `/- ... -/` block comments and `--` line comments before matching, so the many existing docstrings that say “no `sorry`/`native_decide`” do not fail the gate.

## 3. Gate-A smuggling marker

Separately, the Gate-A pairing definitions `gramOf` and `atlasPair` must not reference the spectral diagonal markers:

```text
genuineLamSeq
cSq
StieltjesEta
.lam
lam
```

This prevents proving Gate A by baking the target into the pairing and relocating the crux into Gate B. This check remains in `scripts/honesty_audit.sh`.

## 4. Evidence is not evaluation

A passing test, attestation, or finite computation never promotes a claim. Claim evaluation requires a named reviewer whose key appears in `REVIEWERS.md`, a dated evaluation record, a detached signature over that record, and a pinned SHA-256 of the signed record. A self-asserted JSON reviewer string is not sufficient. The register schema in `docs/adr/_governance/claim-register-schema.md` enforces this. All F1Cube claims remain `NOT_EVALUATED` unless that separate evaluation is recorded.

## 5. Change control

1. Propose a marker or axiom-set change in a new ADR; do not edit an accepted ADR body.
2. Update this file with a new policy version.
3. Regenerate `tools.lock` digests in the same change.
4. CI fails if the checked-out policy, checker, audit script, propext allowlist checker, or lock digest disagree.
5. Moving a theorem to a different directory does not change its axiom permission; only the §6 name enumeration does.

## 6. Enumerated `propext`-only theorem allowlist

The following fully-qualified theorem names are the **only** declarations permitted to depend on `[propext]` without `Quot.sound`. Any other `[propext]`-only result fails `scripts/check_propext_scope.py`, which reads this section verbatim. Stale entries also fail, so the enumeration cannot drift.

**Expected P3 growth:** GAP-1 and GAP-2 introduce new constructions (face strata, order maps, boundary decompositions). Quotient-backed datatypes remain baseline-allowed, but a new theorem may land in the narrower `[propext]`-only class. Every such addition is a **reviewed policy change under §5**: a new sequentially numbered ADR, an explicit fully-qualified name here, and a synchronized `tools.lock` update in the same change. It is never a convenience edit made to make an audit pass. A gap-closure record does not authorize an allowlist entry by itself.

```text
UOR.Bridge.F1Cube.Cycles.f1c_cycleAppend_assoc
UOR.Bridge.F1Cube.Cycles.f1c_cycleEmpty_left
UOR.Bridge.F1Cube.Cycles.f1c_cycleEmpty_right
UOR.Bridge.F1Cube.Refinement.cubeLe_antisymm
UOR.Bridge.F1Cube.Refinement.f1c_face_lattice_refines_square
UOR.Bridge.F1Cube.Refinement.projection_rank_monotone
UOR.Bridge.F1Cube.Refinement.squareLe_antisymm
UOR.Bridge.F1Square.Analysis.Fsum_num_nonneg
UOR.Bridge.F1Square.Analysis.LipS_num_nonneg
UOR.Bridge.F1Square.Analysis.LxQ_num_nonneg
UOR.Bridge.F1Square.Analysis.Pcoef_num_nonneg
UOR.Bridge.F1Square.Analysis.Q_den_mono
UOR.Bridge.F1Square.Analysis.Q_le_num_toNat
UOR.Bridge.F1Square.Analysis.Qabs_Qeq
UOR.Bridge.F1Square.Analysis.Qabs_mul
UOR.Bridge.F1Square.Analysis.Qabs_neg
UOR.Bridge.F1Square.Analysis.Qabs_of_nonneg
UOR.Bridge.F1Square.Analysis.Qadd_num_nonneg_loc
UOR.Bridge.F1Square.Analysis.Qdiv_num_pos
UOR.Bridge.F1Square.Analysis.Qinv_anti
UOR.Bridge.F1Square.Analysis.Qinv_num_pos
UOR.Bridge.F1Square.Analysis.Qle_toNat
UOR.Bridge.F1Square.Analysis.Qmul_num_nonneg
UOR.Bridge.F1Square.Analysis.Qrecip_anti
UOR.Bridge.F1Square.Analysis.RingNF.minsert_sound
UOR.Bridge.F1Square.Analysis.RingNF.mmul_sound
UOR.Bridge.F1Square.Analysis.RingNF.mul4
UOR.Bridge.F1Square.Analysis.RingNF.pscaleMono_sound
UOR.Bridge.F1Square.Analysis.Vconst_num_nonneg
UOR.Bridge.F1Square.Analysis.add_sample
UOR.Bridge.F1Square.Analysis.add_zero
UOR.Bridge.F1Square.Analysis.altTerm_cos_zero_num
UOR.Bridge.F1Square.Analysis.arctanSum_num_eq_zero
UOR.Bridge.F1Square.Analysis.arctanSum_zero
UOR.Bridge.F1Square.Analysis.arctanSum_zero_num
UOR.Bridge.F1Square.Analysis.arctanTerm_num_eq_zero
UOR.Bridge.F1Square.Analysis.arctanTerm_zero
UOR.Bridge.F1Square.Analysis.arctanTerm_zero_num
UOR.Bridge.F1Square.Analysis.eightFone_eq_fsmul
UOR.Bridge.F1Square.Analysis.eightT_eq_fsmono
UOR.Bridge.F1Square.Analysis.expM_U_num_nonneg
UOR.Bridge.F1Square.Analysis.expSumM_num_nonneg
UOR.Bridge.F1Square.Analysis.expTerm_num_nonneg
UOR.Bridge.F1Square.Analysis.expTerm_zero_succ_num
UOR.Bridge.F1Square.Analysis.fcomp_const
UOR.Bridge.F1Square.Analysis.fpow_num_nonneg
UOR.Bridge.F1Square.Analysis.gPow_num_nonneg
UOR.Bridge.F1Square.Analysis.geoEvenSum_num_nonneg
UOR.Bridge.F1Square.Analysis.geoSum_num_nonneg
UOR.Bridge.F1Square.Analysis.mul_left_zero
UOR.Bridge.F1Square.Analysis.mul_one
UOR.Bridge.F1Square.Analysis.mul_right_zero
UOR.Bridge.F1Square.Analysis.mul_sample
UOR.Bridge.F1Square.Analysis.npow_add
UOR.Bridge.F1Square.Analysis.peval_num_nonneg
UOR.Bridge.F1Square.Analysis.qmul_den_anti
UOR.Bridge.F1Square.Analysis.qpow_neg_one_abs
UOR.Bridge.F1Square.Analysis.qpow_nonneg
UOR.Bridge.F1Square.Analysis.qpow_num_zero
UOR.Bridge.F1Square.Analysis.qpow_succ_num_eq_zero
UOR.Bridge.F1Square.Analysis.qpow_zero_succ_num
UOR.Bridge.F1Square.Analysis.reduce_6_8
UOR.Bridge.F1Square.Analysis.reduce_idem
UOR.Bridge.F1Square.Analysis.reduce_idem_neg
UOR.Bridge.F1Square.Analysis.reduce_preserves_value
UOR.Bridge.F1Square.Analysis.same_address_iff_eq
UOR.Bridge.F1Square.Analysis.threeFone_eq_fsmono
UOR.Bridge.F1Square.Analysis.tmap_nat_den
UOR.Bridge.F1Square.Analysis.two_le_of_isPrimePow
UOR.Bridge.F1Square.Analysis.wval_num_nonneg
UOR.Bridge.F1Square.CycleCounts.N1
UOR.Bridge.F1Square.CycleCounts.N2
UOR.Bridge.F1Square.CycleCounts.N3
UOR.Bridge.F1Square.CycleCounts.N4
UOR.Bridge.F1Square.CycleCounts.N5
UOR.Bridge.F1Square.CycleCounts.N6
UOR.Bridge.F1Square.CycleCounts.N7
UOR.Bridge.F1Square.CycleCounts.N8
UOR.Bridge.F1Square.Square.H1_phi_not_surjective
UOR.Bridge.F1Square.Square.Qinv_congr
UOR.Bridge.F1Square.Square.Qinv_congr_pr
UOR.Bridge.F1Square.Square.Qmul_num_pos
UOR.Bridge.F1Square.Square.QsumN_num_nonneg
UOR.Bridge.F1Square.Square.anchor_exists
UOR.Bridge.F1Square.Square.anchor_exists_arch
UOR.Bridge.F1Square.Square.atlas_coherent
UOR.Bridge.F1Square.Square.atlas_forced_web
UOR.Bridge.F1Square.Square.atlas_scale_consistent
UOR.Bridge.F1Square.Square.ball_or_exists_not
UOR.Bridge.F1Square.Square.cls_generated
UOR.Bridge.F1Square.Square.compactPowL_num
UOR.Bridge.F1Square.Square.dyadJ_bracket
UOR.Bridge.F1Square.Square.dyadJ_lt
UOR.Bridge.F1Square.Square.dyadW_num
UOR.Bridge.F1Square.Square.e8_exponent_count
UOR.Bridge.F1Square.Square.e8_exponent_sum
UOR.Bridge.F1Square.Square.e8_exponents
UOR.Bridge.F1Square.Square.halfQ_num
UOR.Bridge.F1Square.Square.hilbertEqns_length
UOR.Bridge.F1Square.Square.invX_num
UOR.Bridge.F1Square.Square.inv_n_mul_le
UOR.Bridge.F1Square.Square.isPow_spec
UOR.Bridge.F1Square.Square.mul_n_Qinv_mul_n
UOR.Bridge.F1Square.Square.n_mul_inv_n
UOR.Bridge.F1Square.Square.num_nonneg_of_Qeq
UOR.Bridge.F1Square.Square.primality_of_bounded
UOR.Bridge.F1Square.Square.primePowerAddr_two_le
UOR.Bridge.F1Square.Square.q_den_mono
UOR.Bridge.F1Square.Square.rate_two_pow_to_lin
UOR.Bridge.F1Square.Square.term_assoc
UOR.Bridge.F1Square.Square.term_unit_right
UOR.Bridge.F1Square.Square.two_le_two_pow
UOR.Bridge.F1Square.Template.int_sq_eq_zero
```

Count: 113 theorem names. This list is pinned by SHA-256 in `tools.lock` through this policy file. The four GAP-1 names were added by ADR-0009.
