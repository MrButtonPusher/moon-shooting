# Architectural Decision Record (ADR-002)

## Benchmark Test Harness with Automated Human-Readable Reporting Built into CI/CD Pipeline

- **Status:** Accepted
- **Deciders:** PRISM-AGI Technical Directorate, Formal Methods Group, Continuous Verification Engineering
- **Date:** 2026-11-25
- **Document Scope:** `/run/media/multiplic/AGI/prismagi/mount/MOONSHINE/babylonian/`
- **Reference Architecture:** `/run/media/multiplic/AGI/prismagi/mount/SUBSYSTEMS/kuramoto-protocol-r3`
- **Technical Category:** CI/CD Automation, Test Harness Architecture, Empirical Benchmarking, Automated Telemetry

---

## 1. Context and Problem Statement

`ADR-001` established the formal type theory, machine-checked Lean 4 verification suite, and PrismPM OCI packaging for the Babylonian Mathematics and Multiplicity Framework. However, formal proofs alone verify static correctness of abstract invariants; they do not benchmark:
1. **Algorithmic Convergence Under Scale:** Empirical rates of quadratic convergence in Babylonian square-root extraction across extreme numerical magnitudes ($S \in [2, 10^{12}]$).
2. **Combinatorial Factorization Scaling:** Performance and memory bounds of the 5-smooth regular number sieve when partitioning large sexagesimal state spaces ($N \le 10^6$).
3. **Multi-Tradition Operator Contraction:** Empirical trajectories of meta-ensemble category-theoretic colimits ($\Lambda$-RMAM-ZXi 7.3) across variable gain parameters ($\alpha, \beta$).
4. **Automated Visibility in CI/CD:** Developers and continuous integration systems require instant, human-readable visibility into mathematical test results without parsing raw terminal logs or theorem ASTs.

In the Kuramoto Protocol R3 project (`mount/SUBSYSTEMS/kuramoto-protocol-r3`), this problem was solved by implementing a unified, multi-tier test harness (`run_tests.py` and `benchmark_kuramoto_scaling.py`) that executes in CI/CD and produces publication-grade Markdown and JSON reports in `reports/`.

We must establish the identical industry-standard architecture for the Babylonian Mathematics and Multiplicity subsystem.

---

## 2. Decision Drivers

1. **Dual Verification Assurance:** Seamlessly couple deductive proof checking (Lean 4, LexLean, PrismPM) with empirical numerical stress-testing (Python, NumPy, arbitrary precision).
2. **Automated Self-Documenting Reporting:** Every test execution must automatically generate a human-readable Markdown report with GitHub-flavored alerts, alongside structured JSON metrics.
3. **Strict Non-Regression Gates:** Mathematical thresholds must fail closed in CI/CD (e.g., quadratic error convergence, contraction coefficient $c < 1.0$, sovereignty opt-out invariance $\Delta X = 0$).
4. **Zero-Friction Developer Experience:** Single-command execution (`./run-tests.sh` or `python3 run_tests.py`) and automated git pre-commit hooks (`.githooks/pre-commit`).
5. **Architectural Parity:** Strict consistency with established Kuramoto Protocol R3 patterns and PRISM-AGI standards.

---

## 3. Considered Options

### Option 1: Standard Pytest / Unittest Harness
* **Description:** Standard Python test framework without custom reporting or formal proof integration.
* **Pros:** Familiar to general Python developers.
* **Cons:** Does not orchestrate Lean 4, LexLean, or PrismPM build phases; produces transient console outputs rather than persistent, publication-grade reports; lacks mathematical invariant auditing.

### Option 2: Pure In-Kernel Lean 4 Benchmarks (`#eval` / `lake exe`)
* **Description:** Run all benchmarks directly inside Lean 4.
* **Pros:** Keeps all logic within a single language.
* **Cons:** Lean 4's interpreter is not optimized for high-throughput empirical statistical simulations; lacks native Markdown report generation and integration with standard Python data science visualization pipelines.

### Option 3: Unified Multi-Tier Harness with Automated Markdown/JSON Reporting (Selected)
* **Description:** Adopt the Kuramoto Protocol R3 harness model:
  - `run_tests.py`: Orchestrates 8 sequential suites spanning toolchain verification, Lean 4 kernel proofs, LexLean lock parity, PrismPM compilation, and automated report synthesis.
  - `benchmark_babylonian_scaling.py`: Dedicated 6-suite numerical stress and scaling benchmark engine.
  - `reports/`: Automatically versioned directory containing timestamped and `_LATEST` Markdown and JSON reports.
  - `.github/workflows/verify-test.yml` & `.githooks/pre-commit`: CI/CD workflow and local git pre-commit enforcement.
* **Pros:** Proven architecture in Kuramoto R3; complete transparency; dual mathematical assurance; instant visual feedback in GitHub PRs and developer terminals.
* **Cons:** Requires maintaining both Lean 4 and Python runner environments (already satisfied on the host system).

---

## 4. Decision Outcome

**Selected Option:** **Option 3: Unified Multi-Tier Harness with Automated Markdown/JSON Reporting and CI/CD Integration.**

---

## 5. Architectural Specification

### 5.1 Project Layout (All kept inside target folder)
```
/run/media/multiplic/AGI/prismagi/mount/MOONSHINE/babylonian/
├── run_tests.py                            # Unified 8-suite test runner & report synthesizer
├── run-tests.sh                            # Executable shell wrapper
├── benchmark_babylonian_scaling.py          # High-precision 6-suite numerical stress engine
├── install-hooks.sh                        # Automated git pre-commit hook installer
├── .githooks/
│   └── pre-commit                          # Local git pre-commit hook enforcing clean test run
├── .github/
│   └── workflows/
│       └── verify-test.yml                 # GitHub Actions CI/CD automated pipeline
├── reports/                                # Generated reports directory
│   ├── TEST_REPORT_LATEST.md               # Human-readable Markdown test report
│   ├── test_report_latest.json             # Canonical JSON test telemetry
│   ├── STRESS_BENCHMARK_LATEST.md          # Human-readable Markdown benchmark report
│   └── stress_benchmark_latest.json        # Canonical JSON benchmark telemetry
├── BabylonianMultiplicity.lean             # Lean 4 machine-checked verification suite
├── Babylonian_Mathematics_and_Multiplicity_Report.tex
├── FORMAL_VERIFICATION_PLAN.md             # Verification plan (PRISM-VERIF-BABYLON-001)
├── BENCHMARK_AND_VERIFICATION_HARNESS_PLAN.md # Benchmark plan (PRISM-PLAN-BABYLON-BENCH-002)
├── ADR-001-...md                           # ADR-001 (Formal Verification Architecture)
└── ADR-002-...md                           # ADR-002 (This document)
```

### 5.2 Test Suites Structure (`run_tests.py`)
1. **TS-01: Toolchain Pin & Runtime Environment:** Audits availability and versions of `lean`, `lake`, `lexlean`, `prismpm`, and `python3`.
2. **TS-02: Lean 4 Machine-Checked Mathematical Proofs:** Compiles `BabylonianMultiplicity.lean` and confirms zero `sorry` proofs.
3. **TS-03: LexLean Lock Parity & Canonical Configuration:** Validates `lexlean.prism.lock` integrity and toolchain alignment.
4. **TS-04: Semantic IR AST & Module Type Check:** Executes `prismpm check` to verify the semantic snapshot.
5. **TS-05: PrismPM Release Build & Package Publication:** Executes `prismpm build` to publish the verified `.prism` release.
6. **TS-06: Formal Mathematical Invariants Audit:** Verifies the 5 formal pillars (Sexagesimal divisors, regular numbers, YBC 7289 ratio, Plimpton identity, Sovereignty opt-out).
7. **TS-07: High-Precision Scaling Benchmark Suite:** Invokes `benchmark_babylonian_scaling.py` and captures performance telemetry.
8. **TS-08: Automated Report Synthesis & Ledger Sync:** Generates `TEST_REPORT_*.md` and `test_report_*.json`, writing `_LATEST` pointers.

### 5.3 Benchmark Suites Structure (`benchmark_babylonian_scaling.py`)
1. **SUITE-B1:** Babylonian Quadratic Convergence Rate vs. Decimal Precision ($x_{n+1} = \frac{1}{2}(x_n + S/x_n)$ up to $1,000$ digits).
2. **SUITE-B2:** 5-Smooth (Regular) Number Sieve & Reciprocal Expansion (up to $N = 10^6$).
3. **SUITE-B3:** Plimpton 322 Rational Trigonometry Monotonicity & Error Bounds.
4. **SUITE-B4:** Multi-Tradition Meta-Ensemble Contraction Simulation Trajectory (Babylonian, African, Chinese packs).
5. **SUITE-B5:** Inverse-Entropy Gate ($\Delta_{k-1}$) Dynamic Damping & Stability Bounds.
6. **SUITE-B6:** Sovereignty Opt-Out Invariance & Execution Throughput.

---

## 6. Report Format Specification

Each generated Markdown report strictly follows GitHub Flavored Markdown (GFM) standards:
- **Header:** Timestamp (ISO 8601 UTC), Overall Verdict (PASS/FAIL), Duration, Governing ADRs.
- **Executive Summary Table:** Metrics, target values, and pass/fail status.
- **Suite Results Matrix:** Table of Suite ID, Target, Result, and Wall-Clock Duration.
- **Scientific Findings & Precision Tables:** Formatted tables displaying exact decimal accuracy, relative error percentages, and contraction constants.
- **Alert Blocks:** Strategically placed `> [!NOTE]`, `> [!IMPORTANT]`, and `> [!TIP]` blocks.

---

## 7. CI/CD Integration Policies

1. **Pre-Commit Gate:** The git pre-commit hook runs `run_tests.py`. Any failure immediately rejects the commit.
2. **CI Pipeline Gate:** The GitHub Actions workflow runs on Ubuntu runners with cached toolchains. A non-zero exit code blocks pull request merging.
3. **Artifact Archiving:** Every CI run automatically uploads `reports/` as an immutable workflow artifact.

---

## 8. Compliance and Auditability

- **IEEE 1012:** Full traceability from specification to formal proof and empirical benchmark.
- **DO-333:** Formal methods complement for autonomous operator systems.
- **ISO/IEC 25010:** Performance efficiency, numerical accuracy, and reliability benchmarks.
