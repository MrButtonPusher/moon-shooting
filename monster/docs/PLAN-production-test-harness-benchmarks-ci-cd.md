# Plan: Production Test Harness, Benchmarks, and CI/CD for Monster Moonshine (MM-CONWAY)

This document establishes the production test harness architecture, numerical stress benchmarks, and continuous integration pipeline for the **Monster Moonshine (MM-CONWAY)** subsystem.

---

## 1. Scope & Standards

The empirical test plane verifies mathematical consistency, dimension preservation, representation stability, and algebraic invariants across the Moonshine bulk, Conway boundary, and $\mathbb{F}_1$ Witt dynamics.

### Primary Metrics
- **Test Coverage**: 16 deterministic mathematical assertions across 4 core suites.
- **Verification Gates**: 100% pass rate required for all commits.
- **Execution Time**: Entire empirical test suite executes in sub-second time (<100ms) for high-frequency CI feedback.
- **Reporting**: Automated emission of machine-readable `reports/latest_results.json` and human-readable `reports/latest_report.md`.

---

## 2. Test Suite Specifications

### Suite 1: Conway-Monster 2B Centralizer Bridge (ADR-0004)
- `test_centralizer_order`: Computes $|C_{\mathbb{M}}(2B)| = 2^{25} \cdot |\mathrm{Co}_1| = 139,511,839,126,336,328,171,520,000$.
- `test_conway_classical_dimension`: Asserts $\dim(W_{\text{class}}) = \dim(V_{24}) \times \dim(\Sigma_{4096}) = 24 \times 4096 = 98,304$.
- `test_degree2_monster_dimension`: Asserts $\dim(B) = 1 + 196,883 = 196,884$ (McKay-Thompson $q^1$ coefficient).
- `test_intertwiner_uniqueness`: Verifies $\dim \operatorname{Hom}_C(B, W_{\text{class}}) = 1$ via Schur's lemma and Frobenius reciprocity.

### Suite 2: Multiplicity-One Restriction & Idempotents (ADR-0005)
- `test_multiplicity_one_sum`: Asserts $196,883 = 98,304 + 98,280 + 299$.
- `test_degree2_complete_sum`: Asserts $196,884 = 1 + 98,304 + 98,280 + 299$.
- `test_idempotent_algebra`: Validates mutual orthogonality $\Pi_i \Pi_j = \delta_{ij}\Pi_i$ and completeness $\sum \Pi_i = I_{196884}$.
- `test_explosion_closure_property`: Validates that non-central Clifford multiplication expands $24 \otimes 512$ to full $98,304$ in 3 steps.

### Suite 3: UOR Atlas E8 Resonance Graph (ADR-0006)
- `test_atlas_graph_order`: Validates 96-vertex graph order composed of 4 Leech-compatible 24-orbits.
- `test_weyl_e8_order`: Computes $|W(E_8)| = 2^{14} \cdot 3^5 \cdot 5^2 \cdot 7 = 696,729,600$.
- `test_leech_lattice_kissing_number`: Asserts $196,560 + 24 + 299 = 196,883$ (Leech minimal vectors to Monster minimal irrep).
- `test_lie_subalgebra_hierarchy`: Asserts Lie subalgebra embedding sequence $G_2(14) \subset F_4(52) \subset E_6(78) \subset E_7(133) \subset E_8(248)$.

### Suite 4: Arithmetic F1 Surface & Witt Kinematics (ADR-0007)
- `test_arakelov_moebius_inversion`: Verifies signed Arakelov pairing recovering exact Möbius inversion $\sum_{d|k} \mu(d) = \delta_{k,1}$.
- `test_ghost_component_diagonalization`: Validates $\Phi_n(D) = \sum a_i (\ln p_i)^n$ smooth real evaluation.
- `test_rule30_boolean_decomposition`: Asserts algebraic normal form $a \oplus (b \lor c) \equiv a \oplus b \oplus c \oplus bc \pmod 2$.
- `test_deep_hole_theorem`: Confirms $\min_u \operatorname{dist}_{30}(u) = 2 \ge 2$, establishing strict non-affinity.

---

## 3. Stress Benchmarks (BENCH-01 to BENCH-04)

- **BENCH-01**: Conway Tensor Contraction throughput across $98,304$ dimensions.
- **BENCH-02**: Griess Space Idempotent Filtering across $196,884$ dimensions.
- **BENCH-03**: $E_8$ Weyl Root Reflection search across 240 root vectors.
- **BENCH-04**: Rule 30 Witt spatial carry evolution across 2,000 iterative steps.

---

## 4. Multi-Plane CI/CD Pipeline

The shell script [`run-tests.sh`](run-tests.sh) executes the 5-plane production pipeline:
1. Plane 1: ADR Governance & Cryptographic Hash Audit (`check_adr_log.py`).
2. Plane 2: LexLean Linked IR & Specification Verification (`lexlean check`).
3. Plane 3: Empirical Test Harness (16 assertions via `run_tests.py`).
4. Plane 4: Stress Benchmarks (`benchmark_monster_scaling.py`).
5. Plane 5: Report Generation and Integrity Verifications.
