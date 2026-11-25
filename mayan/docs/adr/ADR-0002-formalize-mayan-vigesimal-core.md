---
adr: "0002"
title: "Formalize Mayan vigesimal digits and pure positional valuation in VigesimalCore"
status: Proposed
date: 2026-11-25
deciders: [Formal Verification, Ethnomathematics Review, Empirical Testing, Governance/Compliance]
consulted: [Ethnomathematics Review, Multiplicity Theory Group, Phase Mirror Governance Board]
workstream: B
gate: CDR
lexlean_module: "spec/adr/0002/VigesimalCore.lex.tex"
attestation: none
supersedes: []
superseded_by: []
source_plan: "docs/PLAN-formal-verification-lexlean-prismpm.md"
tags: [mayan, vigesimal, lexlean, language-1.2]
---

# ADR-0002: Formalize Mayan vigesimal digits and pure positional valuation in VigesimalCore

## Status

`Proposed` (2026-11-25). The module and glossary are scaffolded under LexLean language `1.2`; no kernel attestation is asserted and formal verification is deferred to the CDR gate [MEASURED]. Basis summary: `MEASURED: 16`, `MODEL: 24`, `FRONTIER: 4`.

## Provenance

- LexLean module: `spec/adr/0002/VigesimalCore.lex.tex` [MEASURED].
- Glossary package: `glossary/mayan.vigesimal@1.0.0`, declared with project language `1.2` [MEASURED].
- Empirical suite: `tests/test_vigesimal_core.py` [MEASURED].
- Attestation: `none`; this record becomes eligible for acceptance only after `artifacts/adr/0002/verify.json` exists [MODEL].
- Language pin: `1.2`, recorded in `tools.lock` and the amendment register [MEASURED].
- Basis summary: `MEASURED: 16`, `MODEL: 24`, `FRONTIER: 4`.

## Context and Problem Statement

The Report describes a base-20 positional system whose digit glyphs combine a shell (zero), dots (one each), and bars (five each), giving a quinary sub-structure inside each 19-valued digit [MODEL]. Pure arithmetic vigesimal valuation uses weights `1, 20, 400, 8,000, 160,000` at ranks 0 through 4 [MODEL]. This must be separated cleanly from the Long Count chronological weights formalized in ADR-0003; conflating them is the structural drift recorded as RAID-002 [MODEL].

The owner has directed that the project use LexLean language `1.2` rather than the earlier `1.0` pin [MEASURED]. ADR-0001 remains Accepted and hash-locked; the language change is recorded without editing its bytes in `_governance/amendments.md` [MODEL].

Language `1.2` accepts the `lexlean/project/2` configuration and `lexlean.std.nat@1.2.0`, while the project-local glossary keeps its own `1.0.0` package version [MEASURED]. Raw `%` is forbidden by the LexLean lexer, so the unit term uses subtraction from the quotient form [MEASURED].

## Decision Drivers

1. The digit range and quinary decomposition must be encoded as reducible terms, not only as Python assertions [MODEL].
2. Pure rank weights 0–4 must be individually named so a wrong constant cannot hide inside a loop [MODEL].
3. The formal plane must use language `1.2` as directed by the owner [MEASURED].
4. No `axiom`, `sorry`, `unsafe`, or `admit` may be admitted in any later attestation [MODEL].
5. The module must remain within the grammar accepted by the pinned compiler [MEASURED].

## Considered Alternatives

### Option 1: Language-1.2 LexLean `VigesimalCore` with Nat-encoded digit laws (chosen)

- Pros: project language pin honored; glossary-enclosed terms; attestation-ready layout.
- Cons: digits are modeled as `Nat`; generic list-valued valuation is deferred.
- Rejected: no — this is the chosen option.
- Basis: [MODEL]

### Option 2: Retain language `1.0` as written in ADR-0001

- Pros: matches the historical text of ADR-0001.
- Cons: contradicts the owner's later instruction and leaves the release plane on a different language version [MEASURED].
- Rejected because: the later instruction governs toolchain configuration.
- Basis: [MEASURED]

### Option 3: Python suite only

- Pros: simplest implementation.
- Cons: cannot certify the decomposition law at proof level [MODEL].
- Rejected because: driver 1 is unmet.
- Basis: [MODEL]

### Option 4: Full list fold `V_pure(ds) = Σᵢ dᵢ·20ⁱ` in this round

- Pros: matches the plan's mathematical statement exactly.
- Cons: the current scaffold intentionally stops before proof work; adding an unproved fold would create an unfalsifiable claim [FRONTIER].
- Rejected for this round; deferred to a later CDR artifact.
- Basis: [FRONTIER]

## Decision

We establish `VigesimalCore` as the first formal module of MAYA-MVG, scaffolded but not yet verified:

1. Two type nouns, `mayandigit` and `digitstring`, are documented as natural numbers in glossary package `mayan.vigesimal@1.0.0` under project language `1.2` [MODEL].
2. `quinarybar(d) = d / 5` and `quinaryunit(d) = d - 5·(d / 5)` encode bar count and residual dot count [MODEL]. The subtraction form avoids the forbidden raw `%` token [MEASURED].
3. `digitcanonical(d) = 5·(d / 5) + (d - 5·(d / 5))` encodes recomposition [MODEL].
4. Pure rank weights 0–4 are separate constants `pureweightzero` through `pureweightfour`, with values `1, 20, 400, 8000, 160000`; `pureplacetwo(7) = 2800` is the sample place value [MODEL].
5. Ten theorem skeletons are authored with `Close the goal by reflexivity.` and are awaiting kernel evidence [MODEL].
6. Deliberately out of scope for this round: generic fold valuation, injectivity on normalized strings, and glyph-shell normalization [FRONTIER].

## Consequences

### Positive

- The language pin is explicit and reproducible in `lexlean.toml`, `tools.lock`, and the amendment register [MEASURED].
- Pure and chronological weights are separated into different modules, reducing drift risk [MODEL].
- The ADR → glossary → spec → test chain is traceable even before attestation [MODEL].

### Negative

- No kernel evidence exists yet, so none of the theorem skeletons may be cited as established facts [MODEL].
- Glyph structure is numeric; the module proves nothing about actual dot/bar/shell imagery [MODEL].
- Only ranks 0–4 are represented [FRONTIER].

### Neutral

- The immutable source Report is unchanged [MEASURED].
- ADR-0001 remains Accepted and hash-locked [MEASURED].

## Verification

- `lexlean fmt --check --all`, `lexlean lock --check`, and `lexlean check --all` are the static gates for this scaffold [MODEL].
- `lexlean verify --all` and `artifacts/adr/0002/verify.json` are required before acceptance and are not asserted in this record [MODEL].
- `python3 -m unittest discover -s tests -p 'test_vigesimal_core.py'` is the paired empirical check [MODEL].
- `python3 docs/adr/_governance/check_adr_log.py` checks ADR structure and basis counts [MODEL].
- Absent evidence must be treated as failure, not as an implicit pass [MEASURED].

## Promotion Criteria

1. Advisory roles record acceptance, changing status from `Proposed` to `Accepted`.
2. A kernel attestation exists at `artifacts/adr/0002/verify.json` with zero observed axioms.
3. Final bytes are hashed into `docs/adr/_governance/accepted_hashes.json`.
4. The paired empirical suite and canonical fingerprint replay are green.

## Links

- Source plan: [`../PLAN-formal-verification-lexlean-prismpm.md`](<../PLAN-formal-verification-lexlean-prismpm.md>) §5.2.
- Foundational decision: [`ADR-0001-adopt-lexlean-prismpm-dual-plane-verification.md`](ADR-0001-adopt-lexlean-prismpm-dual-plane-verification.md).
- Complementary record: [`ADR-0003-formalize-long-count-calendar.md`](ADR-0003-formalize-long-count-calendar.md).
- Language amendment: [`_governance/amendments.md`](_governance/amendments.md).
- Source research: [`../../Mayan Math Multiplicity Governance Report.md`](<../../Mayan Math Multiplicity Governance Report.md>).
- Formal module: `spec/adr/0002/VigesimalCore.lex.tex`; attestation: `none`.

## Supersedes / Superseded by

- Supersedes: none
- Superseded by: none
