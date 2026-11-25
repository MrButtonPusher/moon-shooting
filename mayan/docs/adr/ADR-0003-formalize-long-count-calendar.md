---
adr: "0003"
title: "Formalize Long Count rank anomaly and calendar round cycles in LongCountCalendar"
status: Proposed
date: 2026-11-25
deciders: [Formal Verification, Ethnomathematics Review, Empirical Testing, Governance/Compliance]
consulted: [Ethnomathematics Review, Multiplicity Theory Group, Phase Mirror Governance Board]
workstream: B
gate: CDR
lexlean_module: "spec/adr/0003/LongCountCalendar.lex.tex"
attestation: none
supersedes: []
superseded_by: []
source_plan: "docs/PLAN-formal-verification-lexlean-prismpm.md"
tags: [mayan, calendar, long-count, lexlean, language-1.2]
---

# ADR-0003: Formalize Long Count rank anomaly and calendar round cycles in LongCountCalendar

## Status

`Proposed` (2026-11-25). The module and glossary are scaffolded under LexLean language `1.2`; no kernel attestation is asserted and formal verification is deferred to the CDR gate [MEASURED]. Basis summary: `MEASURED: 14`, `MODEL: 22`, `FRONTIER: 5`.

## Provenance

- LexLean module: `spec/adr/0003/LongCountCalendar.lex.tex` [MEASURED].
- Glossary package: `glossary/mayan.calendar@1.0.0`, declared with project language `1.2` [MEASURED].
- Empirical suite: `tests/test_long_count_calendar.py` [MEASURED].
- Attestation: `none`; acceptance requires `artifacts/adr/0003/verify.json` [MODEL].
- Language pin: `1.2`, recorded in `tools.lock` and the amendment register [MEASURED].
- Basis summary: `MEASURED: 14`, `MODEL: 22`, `FRONTIER: 5`.

## Context and Problem Statement

The Report identifies the defining Long Count anomaly: the third rank is `18 × 20 = 360` days (a Tun) instead of pure vigesimal `20 × 20 = 400`, after which ranks resume factor-20 scaling to `7,200` and `144,000` [MODEL]. The Tzolk'in is `13 × 20 = 260` days and the Haab' is `18 × 20 + 5 = 365` days; their round repeats after `lcm(260,365) = 18,980` days, equivalently `260 × 73 = 365 × 52` [MEASURED].

Encoding the anomaly as a prose footnote invites the failure mode recorded in RAID-002: a runtime that multiplies by 20 at every rank silently truncates the calendar [MODEL]. This ADR therefore makes each chronological rank weight and each pure-minus-chronological correction a separate theorem skeleton, paired with an empirical lcm check [MODEL].

The owner has directed language `1.2`; that instruction is recorded in `_governance/amendments.md` without changing the Accepted bytes of ADR-0001 [MEASURED].

## Decision Drivers

1. The 360-vs-400 divergence must be explicit, not implicit in a multiplication loop [MODEL].
2. Corrections `40, 800, 16000` must be individually represented at ranks 2, 3, and 4 [MODEL].
3. Calendar cycle identities must be checked by exact integer arithmetic in both planes [MEASURED].
4. The formal plane must use language `1.2` as directed [MEASURED].
5. No unverified astronomical precision claim may enter the formal record [FRONTIER].

## Considered Alternatives

### Option 1: Language-1.2 LexLean `LongCountCalendar` with per-rank constants (chosen)

- Pros: each load-bearing constant is named; no conditional branches; clean separation from `VigesimalCore`.
- Cons: no generic rank recurrence; ranks beyond 4 are absent.
- Rejected: no — this is the chosen option.
- Basis: [MODEL]

### Option 2: Single piecewise function `chronweight(r)` with `if` branches

- Pros: compact recurrence-like representation.
- Cons: conditional expressions are outside the scaffolded term grammar and would not produce a kernel attestation [MEASURED].
- Rejected because: driver 3 and fail-closed evidence requirements are unmet.
- Basis: [MEASURED]

### Option 3: Retain language `1.0`

- Pros: matches the historical ADR-0001 text.
- Cons: contradicts the owner's later language instruction [MEASURED].
- Rejected because: later instruction governs configuration.
- Basis: [MEASURED]

### Option 4: Full recurrence and induction in this round

- Pros: matches the plan's general statement.
- Cons: proof work is explicitly deferred; an unproved induction would be a frontier claim [FRONTIER].
- Rejected for this round; deferred to a later CDR artifact.
- Basis: [FRONTIER]

## Decision

We establish `LongCountCalendar` as the second formal module of MAYA-MVG, scaffolded but not yet verified:

1. Two type nouns, `calendarrank` and `calendardigit`, are documented as natural numbers in glossary package `mayan.calendar@1.0.0` under project language `1.2` [MODEL].
2. Chronological rank constants `chronweightzero` through `chronweightfour` are `1, 20, 360, 7200, 144000`; the anomaly at rank 2 is explicit [MODEL].
3. Pure-minus-chronological corrections `correctiontwo`, `correctionthree`, `correctionfour` are `40, 800, 16000`, matching `2·20^{i−1}` at ranks 2–4 [MODEL].
4. `chronplacetwo(3) = 1080` is the sample Tun place value [MODEL].
5. `tzolkinspan(d) = 260`, `haabspan(d) = 365`, `calendarroundtz(d) = 260·73`, `calendarroundhaab(d) = 365·52`, and the equality theorem are authored as reflexivity goals awaiting evidence [MODEL].
6. Out of scope for this round: rank recurrence, ranks above 4, and the quoted historical precision values `365.242` and `29.5308` days [FRONTIER].

## Consequences

### Positive

- The 360-vs-400 anomaly is a named constant rather than a comment [MODEL].
- Corrections are independently checkable in both planes once their suites run [MODEL].
- Calendar-round equality is framed as exact Nat computation, avoiding floating-point drift [MODEL].

### Negative

- No kernel evidence exists yet; none of the twelve theorem skeletons may be cited as established facts [MODEL].
- Ranks above 4 are absent and require a superseding ADR [FRONTIER].
- Numeric modeling does not capture calendrical glyph semantics [MODEL].

### Neutral

- ADR-0002 remains authoritative for pure vigesimal weights [MODEL].
- The immutable Report is unchanged [MEASURED].

## Verification

- `lexlean fmt --check --all`, `lexlean lock --check`, and `lexlean check --all` are the static gates for this scaffold [MODEL].
- `lexlean verify --all` and `artifacts/adr/0003/verify.json` are required before acceptance and are not asserted here [MODEL].
- `python3 -m unittest discover -s tests -p 'test_long_count_calendar.py'` is the paired empirical check [MODEL].
- `python3 docs/adr/_governance/check_adr_log.py` checks ADR structure and basis counts [MODEL].
- Absent evidence must be treated as failure, not as an implicit pass [MEASURED].

## Promotion Criteria

1. Advisory roles record acceptance, changing status from `Proposed` to `Accepted`.
2. A kernel attestation exists at `artifacts/adr/0003/verify.json` with zero observed axioms.
3. Final bytes are hashed into `docs/adr/_governance/accepted_hashes.json`.
4. The paired empirical suite and canonical fingerprint replay are green.

## Links

- Source plan: [`../PLAN-formal-verification-lexlean-prismpm.md`](<../PLAN-formal-verification-lexlean-prismpm.md>) §5.2.
- Foundational decision: [`ADR-0001-adopt-lexlean-prismpm-dual-plane-verification.md`](ADR-0001-adopt-lexlean-prismpm-dual-plane-verification.md).
- Complementary record: [`ADR-0002-formalize-mayan-vigesimal-core.md`](ADR-0002-formalize-mayan-vigesimal-core.md).
- Language amendment: [`_governance/amendments.md`](_governance/amendments.md).
- Source research: [`../../Mayan Math Multiplicity Governance Report.md`](<../../Mayan Math Multiplicity Governance Report.md>).
- Formal module: `spec/adr/0003/LongCountCalendar.lex.tex`; attestation: `none`.

## Supersedes / Superseded by

- Supersedes: none
- Superseded by: none
