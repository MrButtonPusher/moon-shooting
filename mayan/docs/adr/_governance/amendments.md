# Governance Amendments — MAYA-MVG

| ID | Date | Target | Change | Authority | Hash impact |
|---|---|---|---|---|---|
| AMEND-0001-001 | 2026-11-25 | ADR-0001 §Decision item 1 (toolchain language pin) | LexLean language changed from `1.0` to `1.2` for all scaffolded configs, glossaries, and specs | Project-owner instruction: “use language 1.2” | ADR-0001 bytes intentionally unchanged; locked SHA-256 remains authoritative |
| AMEND-0006-001 | 2026-11-25 | ADR-0006 implementation clarification (canonical fingerprint) | Canonical fingerprint excludes measured durations and digests of captured output, in addition to timestamps | Project-owner instruction to commence ADR-0006 implementation | ADR-0006 bytes intentionally unchanged; locked SHA-256 remains authoritative |
| AMEND-0001-002 | 2026-11-25 | ADR-0001 §Decision item 5 (containment path) | Mount label changed from `MOONSHINE` to `MOONSHOT`; all mutable path references updated | Observed filesystem rename of the production mount | ADR-0001 bytes intentionally unchanged; locked SHA-256 remains authoritative |

## Scope

AMEND-0001-001 changes only the language version used by the implementation scaffold. The architecture decision in ADR-0001 remains Accepted: LexLean formal plane, Python empirical plane, PrismPM release plane, fail-closed gates, and the FRONTIER quarantine all remain in force.

## Rationale

- The owner instruction is later than ADR-0001 and governs current toolchain configuration [MEASURED].
- The pinned LexLean `0.4.4` compiler accepts `lexlean/project/2` with `language = "1.2"` when project glossaries also declare `1.2` and builtin imports use `1.2.0` [MEASURED].
- ADR-0001 is hash-locked; editing its bytes would invalidate the acceptance manifest. The amendment is therefore recorded here rather than by rewriting accepted text [MODEL].

## Affected files

- `lexlean.toml`: `language = "1.2"`.
- `glossary/*/lexicon.toml`: `language = "1.2"`, builtin imports at `@1.2.0`.
- `spec/adr/0002/VigesimalCore.lex.tex` and `spec/adr/0003/LongCountCalendar.lex.tex`: `lexlean.std.nat@1.2.0`.
- `tools.lock`: `lexlean_language = "1.2"`; language-1.2 semantics `blake3:5248555c…8fd8`, with the CLI default `1.0` semantics retained as `lexlean_cli_default_semantics` for traceability.
- `lexlean.prism.toml` and `lexlean.prism.lock`: already language `1.2` for the PrismPM-facing plane.

## Non-effects

- ADR-0001 is not edited and `docs/adr/_governance/accepted_hashes.json` is not changed.
- No formal verification claim is introduced by this amendment.
- No FRONTIER premise is promoted.

---

## AMEND-0006-001 — Replay-stable canonical fingerprint

ADR-0006 requires a canonical fingerprint that is stable for identical logical results. Measured wall-clock durations and digests of captured stdout/stderr change between otherwise identical runs, even when every verdict is unchanged. The implementation therefore excludes these fields at every depth of the report, alongside `timestamp` and `iso_time` [MEASURED].

Affected behavior:

- `harness_common.CANONICAL_EXCLUDE` governs fingerprint synthesis.
- `stdout_digest`, `stderr_digest`, `duration_seconds`, `duration`, and TS-11 replay fingerprint copies are excluded from the canonical digest.
- Audit reports still retain all excluded fields for human inspection; only the fingerprint ignores them.
- Benchmark B5 verifies stability across two synthesis passes with different timestamps and durations.

Non-effects:

- ADR-0006 is not edited; its locked SHA-256 remains authoritative.
- No formal verification is asserted by this amendment.
- No FRONTIER premise is promoted.

---

## AMEND-0001-002 — Production mount label `MOONSHINE` → `MOONSHOT`

The external production mount was observed under `/run/media/multiplic/AGI/prismagi/mount/MOONSHOT/` rather than the `MOONSHINE/` label recorded in ADR-0001 [MEASURED]. All mutable path references in the production tree were updated to `MOONSHOT` so that the single-source-of-production rule remains executable:

- `README.md` production root.
- `docs/PLAN-formal-verification-lexlean-prismpm.md`.
- `docs/PLAN-benchmark-test-harness-ci-reporting.md`.
- `scaffold_mayan_lexlean.py` sibling-project path.

The harness itself is path-relative (`ROOT = Path(__file__).resolve().parent`), so TS-01/02/03/06/09/10/11 continue to run from the relocated folder without code changes. The Kuramoto reference remains at `SUBSYSTEMS/kuramoto-protocol-r3` and was not modified.

Non-effects:

- ADR-0001 is not edited; its locked SHA-256 remains authoritative and its historical `MOONSHINE` wording is preserved as accepted text.
- No formal verification is asserted by this amendment.
- No FRONTIER premise is promoted.
