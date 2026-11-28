Vote: ACCEPT ADDENDUM
ADRs: ADR-0008
Date: 2026-11-28
Reviewers:
- Independent Auditor <compliance@phasemirror.com> (0DF0F0CBBCA15DF6)
- Independent Auditor <auditor@phasemirror.org> (72F87038689194E2)
Subject: bootstrap ordering for the procedure that accepted ADR-0008

`docs/adr/_governance/voting.md` was committed in the same commit as ADR-0008. It was used as a v0 draft procedure to accept ADR-0008, and ADR-0008 ratifies that procedure as v1. This is a one-step bootstrap, not a claim that ADR-0008 was accepted under a procedure it had already ratified.

For this governance record, "hash-locked" means both: the accepted ADR body digest is in `docs/adr/_governance/accepted_hashes.json`, and the vote record, its SHA-256 sidecar, and both detached signatures are in `tools.lock`. The `.asc` signatures sign the exact record bytes named by the sidecar.

Tag convention: phase-scoped closure tags are canonical (`p2-scaffold-closure`, `p1-p2-closure`). `adr-0008-scope-acceptance` is the signed ADR-scoped bootstrap alias recorded as an exception, not the pattern for later phases.
