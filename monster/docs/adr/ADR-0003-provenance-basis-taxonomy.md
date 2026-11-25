---
adr: "0003"
title: "Adopt provenance basis taxonomy: MEASURED, MODEL, and FRONTIER"
status: Accepted
date: 2026-11-25
deciders: [Mathematical Physics Board, Formal Verification, Empirical Testing]
consulted: [Algebra Group, Quantum Geometry Group]
workstream: A
gate: PDR
lexlean_module: none
attestation: none
supersedes: []
superseded_by: []
source_plan: "ADR Plan Production Grade.md"
tags: [provenance, taxonomy, epistemic-discipline]
---

# ADR-0003: Adopt provenance basis taxonomy: MEASURED, MODEL, and FRONTIER

## Status

`Accepted` (2026-11-25). Epistemic taxonomy decision. Non-theorem ADR.

## Provenance

- LexLean module: `none` (epistemic policy).
- Attestation: `none`.
- Test suite: `docs/adr/_governance/check_adr_log.py` [MEASURED].
- Basis summary: `MEASURED: 5`, `MODEL: 5`, `FRONTIER: 2`.

## Context and Problem Statement

Scientific research in mathematical physics and sporadic group theory frequently conflates three fundamentally different kinds of claims: (1) empirically verified numerical computations, (2) formal mathematical models within established axiomatic systems, and (3) speculative hypotheses or open mathematical frontiers [MODEL]. In historical Moonshine literature, conjectures are sometimes cited as if they were established computational facts, obscuring the true state of verification [MEASURED].

A production-grade engineering system requires unambiguous epistemic labeling for every assertion [MODEL].

## Decision Drivers

1. **Epistemic Clarity**: Clearly distinguish between computed facts, axiomatic models, and open conjectures [MODEL].
2. **Automated Auditability**: Enable static analysis scripts to verify that claim tags match the provenance summary in every ADR [MEASURED].
3. **Honest Frontier Tracking**: Ensure open mathematical frontiers (e.g., physical instantiation of Monster state spaces) are never falsely claimed as solved [FRONTIER].

## Considered Alternatives

### Option 1: Tripartite basis taxonomy (`MEASURED`, `MODEL`, `FRONTIER`)
- Pros: Clear, auditable semantics; enforced by `check_adr_log.py`; maintains strict claim discipline.
- Cons: Requires authors to tag every load-bearing claim.
- Rejected: no — this is the chosen option.
- Basis: [MODEL]

### Option 2: Untagged natural language documentation
- Pros: Lower authoring friction.
- Cons: Introduces ambiguity; allows speculative claims to pass as verified results.
- Rejected because: violates epistemic integrity standards.
- Basis: [MEASURED]

## Decision

We adopt a mandatory tripartite provenance basis taxonomy for all documentation and ADRs in MM-CONWAY:
1. **`[MEASURED]`**: Empirical, reproducible, and computationally verified data (e.g., exact group orders, unit test results, numerical benchmark outputs).
2. **`[MODEL]`**: Formal mathematical definitions, theorems, and proofs derived deductively within established group theory and LexLean specifications.
3. **`[FRONTIER]`**: Unproven conjectures, open mathematical problems, or uninstantiated physical hypotheses (e.g., physical instantiation of Monster computational devices).

Every ADR must include an exact `Basis summary` in its `Provenance` section matching the count of inline tags in the body text.

## Consequences

### Positive
- Zero ambiguity regarding the verification status of any mathematical claim.
- Automated CI scripts enforce conformance between inline tags and summary blocks.
- External reviewers and verification agents can immediately audit epistemic boundaries.

### Negative
- Authors must carefully balance and tag every claim during ADR authoring.
- Mismatched basis counts fail CI builds.

### Neutral
- Basis tagging is purely meta-informational and does not alter executable code or mathematical proofs.

## Verification
- Automated tag counting and verification via `python3 docs/adr/_governance/check_adr_log.py`.

## Promotion Criteria
1. All ADRs contain balanced inline basis tags matching their declared summary.
2. `check_adr_log.py` passes with zero errors.

## Links
- Source plan: `../ADR Plan Production Grade.md` (§3)
- Research source: `../../Conway–Monster Bridge.md`

## Supersedes / Superseded by
- Supersedes: none
- Superseded by: none
