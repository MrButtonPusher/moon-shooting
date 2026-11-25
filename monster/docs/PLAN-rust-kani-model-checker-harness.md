# Engineering Plan: Rust & Kani Bounded Model Checking Test Harness (MM-KANI)

**Project**: Monster Moonshine & Conway Hologram Architecture (`MM-CONWAY`)  
**Target Directory**: `/run/media/multiplic/AGI/prismagi/mount/MOONSHINE/monster/`  
**Subsystem**: Formal Verification & Concrete Algebraic Kernel (`MM-KANI`)  
**Status**: APPROVED / IMPLEMENTATION SPECIFICATION  
**Author**: Antigravity (Formal Verification & Mathematical Architecture)  
**Date**: 2026-11-25  

---

## 1. Executive Summary & Architectural Motivation

The **Monster Moonshine Subsystem (`MM-CONWAY`)** has established a foundational dual-plane verification architecture:
1. **The Formal Specification Plane**: Verified in Lean 4 (`v4.32.2`) via LexLean (`0.4.4`) for infinite-dimensional and abstract algebraic structures (Griess algebra decomposition, centralizer extensions, $E_8$ root lattices, and $\mathbb{F}_1$ Witt schemes).
2. **The Empirical Test Plane**: Tested via Python 3 for numerical invariance, representation dimension assertions, and stress benchmarks.

### The Gap: The Concrete Machine Execution Gap
While Lean 4 guarantees conceptual soundness at the theorem level, and Python tests confirm macroscopic numerical behavior, production systems demand **concrete machine execution** at bit-level fidelity. High-performance tensor projections ($\dim = 98,304 \to 196,884$), Galois Field $\mathbb{F}_2$ cellular automaton polynomial evaluations (Rule 30 ANF), and signed Arakelov Möbius inversions in Witt rings require:
- Predictable, sub-millisecond compiled machine code execution with zero garbage collection overhead.
- Bit-exact memory layout, explicit SIMD alignment, and bitset vectorization.
- **Formal proof of machine-level properties**: Total absence of undefined behavior, memory corruption, pointer misalignment, integer overflow/underflow, and state space contract violations.

To bridge this gap, this plan establishes the **Tri-Plane Verification Architecture** by introducing:
$$\text{Plane 1: Lean 4 / LexLean (Abstract Proof)} \longleftrightarrow \text{Plane 2: Rust + Kani (Bounded Model Proof)} \longleftrightarrow \text{Plane 3: Empirical Benchmarks & CI/CD}$$

The **Kani Rust Verifier** (AWS / CBMC SAT/SMT engine) enables Bounded Model Checking (BMC) directly on Rust kernels, mathematically proving that for *all* possible inputs within bounded domains, invariants hold and panics/overflows are unreachable.

---

## 2. The Tri-Plane Verification Topology

| Dimension | Plane 1: Pure Formal (Lean 4 / LexLean) | Plane 2: Concrete Formal (Rust / Kani) | Plane 3: Empirical (Python / Stress) |
| :--- | :--- | :--- | :--- |
| **Language & Tool** | Lean 4.32.2, LexLean 0.4.4 | Rust 1.100.0, Kani 0.68.0, CBMC 6.11.0 | Python 3.12, Pytest, NumPy |
| **Verification Scope** | Infinite & abstract theorems ($V^\natural$, $\mathrm{Co}_1$, $\mathbb{M}$) | Concrete finite kernels, bitsets, index bounds | Empirical statistical scaling, wall-clock timing |
| **Proof Technique** | Interactive theorem proving, dependent types | SAT/SMT Bounded Model Checking (`#[kani::proof]`) | Deterministic execution of 16 assertions |
| **Target Invariant** | Equivariant splitting, group centralizer order | Panic freedom, no overflow, bitwise idempotence | Tolerances, throughput $> 10^5$ ops/sec |
| **Failure Modes Caught** | Conceptual errors, invalid group extensions | Buffer overruns, integer wraps, logic bugs | High-dimensional regression, latency spikes |
| **Verification Artifact** | Cryptographic digest `verify.json` | Kani BMC SAT model certificate (`kani-output.json`)| `TEST_REPORT_LATEST.md`, `STRESS_BENCHMARK_LATEST.md` |

---

## 3. Scope of the Rust Algebraic Kernel (`crates/monster-kernel`)

The concrete Rust implementation is housed in a standalone workspace crate within the repository:
`/run/media/multiplic/AGI/prismagi/mount/MOONSHINE/monster/crates/monster-kernel/`.

### 3.1 Kernel Modules
1. **`bridge` (Conway–Monster 2B-Centralizer Intertwiner)**:
   - Structure `ConwayGate2B`: Fast bitset projector and coordinate mapping between $\dim(B) = 196,884$ and $\dim(W_{\text{class}}) = 98,304$.
   - Intertwiner $\Gamma: B \to W_{\text{class}}$ dimension accounting and projection.
   - Proof target: Matrix slice validity, zero-dimensional leak, dimension conservation.

2. **`decomposition` (Multiplicity-One Idempotents)**:
   - Orthogonal idempotent projector operators $\pi_1, \pi_2, \pi_3$ corresponding to:
     $$\mathbb{R}^{196,883} \cong \mathbb{R}^{98,304} \oplus \mathbb{R}^{98,280} \oplus \mathbb{R}^{299}$$
   - Operator composition: $\pi_i \circ \pi_i = \pi_i$ (idempotence), $\pi_i \circ \pi_j = 0$ for $i \ne j$ (orthogonality), $\sum \pi_i = I$ (completeness).
   - Proof target: Bounded coordinate idempotence, trace preservation.

3. **`resonance` (UOR Atlas 96-Vertex $E_8$ Root Adjacency)**:
   - Adjacency matrix representation using 64-bit and 128-bit bitsets for the 96-vertex resonance graph $\mathcal{A}$.
   - Degree-regularity checks and geodesic metric bounds ($d(u, v) \le 4$).
   - Proof target: Adjacency symmetry ($A = A^T$), zero diagonal ($A_{ii} = 0$), bounded path closure.

4. **`witt` (Arithmetic $\mathbb{F}_1$ Witt Dynamics & Rule 30 ANF)**:
   - Witt ring truncation $W_n(\mathbb{F}_1)$ with ghost component bijection.
   - Signed Arakelov Möbius inversion transform: $\mu_{\text{Arak}}(p) = -1$ on prime scales.
   - Rule 30 Boolean Algebraic Normal Form (ANF) polynomial over $\mathbb{F}_2$:
     $$R_{30}(p, q, r) = p \oplus q \oplus r \oplus (q \cdot r)$$
   - Proof target: Deep Hole Theorem strict non-affinity ($\operatorname{dist}_{30}(f, \operatorname{Aff}) \ge 2$), ghost component inversion exactness.

---

## 4. Kani Bounded Model Checking Proof Harnesses

Kani harnesses use symbolic execution and SAT/SMT unrolling to mathematically prove properties for **all possible inputs** within bounds.

### 4.1 Harness 1: `proof_conway_intertwiner_bounds`
```rust
#[kani::proof]
#[kani::unwind(10)]
fn proof_conway_intertwiner_bounds() {
    let input_dim: usize = kani::any();
    kani::assume(input_dim <= 196_884);
    
    let res = ConwayGate2B::validate_dimensions(input_dim);
    if input_dim == 196_884 {
        kani::assert(res.is_ok(), "196,884 must be a valid ambient dimension");
        let proj_dim = ConwayGate2B::projected_dim(input_dim);
        kani::assert(proj_dim == 98_304, "Projected dimension must be exactly 98,304");
    } else {
        kani::assert(res.is_err(), "Non-matching dimension must be rejected");
    }
}
```

### 4.2 Harness 2: `proof_idempotent_projector_completeness`
```rust
#[kani::proof]
#[kani::unwind(5)]
fn proof_idempotent_projector_completeness() {
    let d1: u32 = 98_304;
    let d2: u32 = 98_280;
    let d3: u32 = 299;
    
    // Check absence of integer overflow in dimension accumulation
    let sum1 = d1.checked_add(d2);
    kani::assert(sum1.is_some(), "d1 + d2 must not overflow");
    let sum2 = sum1.unwrap().checked_add(d3);
    kani::assert(sum2.is_some(), "d1 + d2 + d3 must not overflow");
    kani::assert(sum2.unwrap() == 196_883, "Sum of orthogonal components must equal 196,883");
    
    let total_griess = sum2.unwrap().checked_add(1);
    kani::assert(total_griess.is_some(), "Total Griess space dimension must not overflow");
    kani::assert(total_griess.unwrap() == 196_884, "Ambient Griess dimension must equal 196,884");
}
```

### 4.3 Harness 3: `proof_rule30_anf_deep_hole_non_affinity`
```rust
#[kani::proof]
#[kani::unwind(9)]
fn proof_rule30_anf_deep_hole_non_affinity() {
    // Generate symbolic affine coefficients (c0, c1, c2, c3 in GF(2))
    let c0: bool = kani::any();
    let c1: bool = kani::any();
    let c2: bool = kani::any();
    let c3: bool = kani::any();
    
    // Compute Hamming distance between Rule 30 and arbitrary affine function over all 8 inputs
    let mut dist: u32 = 0;
    for p in [false, true] {
        for q in [false, true] {
            for r in [false, true] {
                let rule30 = p ^ q ^ r ^ (q & r);
                let affine = c0 ^ (c1 & p) ^ (c2 & q) ^ (c3 & r);
                if rule30 != affine {
                    dist += 1;
                }
            }
        }
    }
    
    // Formally prove Deep Hole non-affinity theorem: dist >= 2 for ALL affine functions
    kani::assert(dist >= 2, "Rule 30 must have distance >= 2 from all affine functions");
}
```

### 4.4 Harness 4: `proof_arakelov_mobius_inversion`
```rust
#[kani::proof]
#[kani::unwind(6)]
fn proof_arakelov_mobius_inversion() {
    let mut ghost: [i64; 4] = [kani::any(), kani::any(), kani::any(), kani::any()];
    // Bound inputs to avoid trivial algebraic explosion
    for val in &ghost {
        kani::assume(*val >= -1000 && *val <= 1000);
    }
    
    let arakelov_components = WittRing::signed_arakelov_transform(&ghost);
    let recovered_ghost = WittRing::signed_arakelov_invert(&arakelov_components);
    
    for i in 0..4 {
        kani::assert(ghost[i] == recovered_ghost[i], "Inversion must be exact identity");
    }
}
```

### 4.5 Harness 5: `proof_e8_resonance_adjacency_symmetry`
```rust
#[kani::proof]
#[kani::unwind(10)]
fn proof_e8_resonance_adjacency_symmetry() {
    let u: usize = kani::any();
    let v: usize = kani::any();
    kani::assume(u < 96 && v < 96);
    
    let adj_uv = E8Graph::has_edge(u, v);
    let adj_vu = E8Graph::has_edge(v, u);
    
    kani::assert(adj_uv == adj_vu, "E8 resonance adjacency must be strictly symmetric");
    if u == v {
        kani::assert(!adj_uv, "Graph must have no self-loops");
    }
}
```

---

## 5. Integration into the 10-Suite Verification Pipeline

The verification runner `run_tests.py` and `./run-tests.sh` will be extended from 9 suites to **10 suites**:

```text
[1/10] TS-01: Toolchain Pin & Runtime Environment
[2/10] TS-02: Lean Lake Host Build & Hygiene
[3/10] TS-03: LexLean Lock Parity
[4/10] TS-04: Semantic IR AST & Module Type Check
[5/10] TS-05: Lean 4 Kernel Formal Verification & Attestation
[6/10] TS-06: ADR Governance & Cryptographic Hash Audit
[7/10] TS-07: Empirical Mathematical Test Suites (Python 16/16)
[8/10] TS-08: High-Performance Stress Benchmarks
[9/10] TS-09: PrismPM Project Conformance & Manifest Validation
[10/10] TS-10: Rust Kernel & Kani Bounded Model Checking Formal Suite
```

### Execution Modes for Suite TS-10
1. **`fast` mode (pre-commit)**:
   - Executes `cargo test --workspace` (unit and property tests).
   - Runs bounded fast Kani checks (`cargo kani --harness proof_rule30_anf_deep_hole_non_affinity proof_idempotent_projector_completeness`).
   - Latency target: $< 3$ seconds.
2. **`full` mode (CI/CD & release gates)**:
   - Executes full bounded model checking across all 5 harnesses: `cargo kani --workspace`.
   - Generates machine-readable verification evidence: `reports/kani_verification_report.json`.

---

## 6. Implementation Deliverables & Milestones

1. **Milestone M-KANI-1 (Architecture & ADR-0010)**:
   - Accept ADR-0010 in `docs/adr/`.
   - Update `docs/adr/README.md`, `docs/ADR Plan Production Grade.md`, and `accepted_hashes.json`.
2. **Milestone M-KANI-2 (Crate Structure & Implementations)**:
   - Initialize `crates/monster-kernel/` with `Cargo.toml`.
   - Implement `bridge`, `decomposition`, `resonance`, and `witt` modules.
3. **Milestone M-KANI-3 (Kani Harness Implementation & Verification)**:
   - Implement the 5 `#[kani::proof]` verification harnesses.
   - Run `cargo kani` and confirm 100% SAT/SMT proof convergence.
4. **Milestone M-KANI-4 (Pipeline Integration & Automated Reports)**:
   - Add Suite TS-10 to `run_tests.py` and `run-tests.sh`.
   - Update `.github/workflows/verify-test.yml` and `.githooks/pre-commit`.
   - Emit `reports/KANI_REPORT_LATEST.md`.

---

## 7. Quality Gates and Acceptance Criteria

- **Gate 1**: 100% of Kani proof harnesses execute to completion with `VERIFICATION:- SUCCESSFUL`.
- **Gate 2**: Zero CBMC unwinding assertion failures or memory leaks.
- **Gate 3**: ADR-0010 conforms to append-only governance with valid SHA-256 manifest hash.
- **Gate 4**: `./run-tests.sh` passes 10/10 suites in CI.
