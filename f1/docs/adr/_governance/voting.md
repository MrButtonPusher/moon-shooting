# ADR acceptance voting procedure

**Schema:** `uor/f1-cube-adr-vote/v1`  
**Applies to:** ADR status transitions from `Proposed` to `Accepted`, including ADR-0004 and ADR-0005.  
**Enforced by:** this procedure plus `scripts/check_vote_records.py`, `scripts/check_gate_tag_chain.py`, `docs/adr/_governance/check_adr_log.py`, and the signed tag chain.

An ADR acceptance is not valid because a report says it happened. It is valid only as a signed, tagged, replayable commit.

## Bootstrap ordering

`voting.md` was committed in the same commit as ADR-0008. It was used as a **v0 draft procedure** to accept ADR-0008, and ADR-0008 ratifies it as **v1**. This is a one-step bootstrap, not a claim that ADR-0008 was accepted under a procedure it had already ratified. The joint signed addendum at [`reviews/VOTE-ADR-0008-bootstrap-addendum.md`](../../reviews/VOTE-ADR-0008-bootstrap-addendum.md) records that fact.

"Hash-locked" in this procedure means both: an accepted ADR body digest is in `docs/adr/_governance/accepted_hashes.json`, and its evidence artifacts are pinned in `tools.lock`.

## Voters and quorum

- The eligible voters are the two GPG identities registered in [`REVIEWERS.md`](../../REVIEWERS.md).
- Quorum is **2 of 2** for acceptance of theorem-shaped ADRs. Partial or self-asserted consent is not acceptance.
- A vote is a dated Markdown record in `reviews/` with a detached `.asc` signature made by that voter's registered key. A JSON name field is not a vote.
- The two reviewer signatures are carried as signed vote records in the same acceptance commit. A Git commit carries a single commit signature, so the acceptance commit itself is signed by the designated release key `0DF0F0CBBCA15DF6`; the second voter's consent is its committed detached signature, not a second commit signature.
- **Trust model:** GPG trust status (`U`, `T`, `F`, …) is **not** part of the acceptance criterion. The criterion is a valid signature from a fingerprint pinned in [`REVIEWERS.md`](../../REVIEWERS.md). A locally trusted but unpinned key never counts; an untrusted-but-valid pinned key always counts. This is why a fresh public-only keyring reports `U` and still passes.

## Pre-vote preconditions

All of the following must hold on the parent commit before voting opens:

1. `python3 docs/adr/_governance/check_adr_log.py` exits 0.
2. `python3 docs/adr/_governance/check_tools_lock.py` exits 0.
3. `python3 docs/adr/_governance/check_phase_gates.py --strict` behaves under the documented rule: `BLOCKED_BY_ADR`/`BLOCKED_BY_OTHER` fail, `OPEN` warns. Before this vote it is expected to exit 1 because ADR-0004/0005 are still `Proposed`; the post-vote fixture proves exit 0 once they are Accepted with P3/P4 `OPEN`.
4. `python3 scripts/check_gate_tag_chain.py --require p2-scaffold-closure --require adr-0008-scope-acceptance --optional p1-p2-closure` exits 0.
5. `ADR-0008` is Accepted and hash-locked, so the governance wiring is citable in letter.
6. For ADR-0004, the vote is explicitly on the **re-scoped P1** with incidence geometry deferred beyond P1.
7. For ADR-0005, the four P2 non-claims and the P3 entry conditions are explicitly part of the vote.
8. No F1Cube claim, RH bridge status, attestation scope, or source formulation text is promoted or edited by the vote.

## Vote record

The reviewers write one joint record `reviews/VOTE-<ADR-IDS>.md` containing:

```text
Vote: ACCEPT
ADRs: ADR-0004, ADR-0005
Date: YYYY-MM-DD
Reviewers:
- <identity exactly as in REVIEWERS.md> (<registered key ID>)
- <other identity exactly as in REVIEWERS.md> (<registered key ID>)
Subject: re-scoped P1; P2 scaffold with four gaps as P3 entry conditions
Non-claims: no geometric adequacy, no cube-face-lattice refinement, no RH promotion
```

Each reviewer signs the same record with their registered key:

```sh
gpg --batch --yes --pinentry-mode loopback --local-user <KEY_ID> \
  --detach-sign --armor --output reviews/VOTE-<ADR-IDS>.md.<KEY_ID>.asc \
  reviews/VOTE-<ADR-IDS>.md
```

### Hash binding

The signatures are over the record bytes, so the exact signed bytes are pinned by a sidecar:

```text
reviews/VOTE-<ADR-IDS>.md.sha256
<sha256-of-record>  VOTE-<ADR-IDS>.md
```

`scripts/check_vote_records.py` verifies the sidecar digest against the record, verifies each detached `.asc` against that same record, requires a signature from every `active` key in `REVIEWERS.md`, and fails closed when GPG is absent. The sidecar and both signatures are committed in the acceptance commit and pinned in `tools.lock`.

## Key management and rollback

- **Rotation:** a new key is added to `REVIEWERS.md` with status `active` by a new ADR. Existing keys sign that ADR's vote record, the public bundle is regenerated, and `tools.lock` is updated in the same change. Old keys remain registered as `revoked` for historical verification, not as active quorum members.
- **Revocation:** mark the key `revoked` in `REVIEWERS.md` by new ADR. Historical signatures still verify cryptographically, but the key cannot cast new votes or promote claims.
- **Adding a reviewer:** requires a new ADR, a `REVIEWERS.md` version bump, a refreshed public-key bundle, and a `tools.lock` update. Quorum changes only by ADR; the default remains all active keys.
- **Unavailable reviewer:** quorum is not reduced automatically. Options are to wait, to add an alternate reviewer by ADR, or to change quorum by ADR with an explicit rationale. Single-key emergency acceptance is not permitted.
- **Contested vote rollback:** open a superseding ADR, revert the status change in a signed revert commit, update `accepted_hashes.json` in that same commit, record a new signed vote, and create a new signed tag. Never delete or rewrite an existing closure tag; the contested tag remains evidence of what was claimed.

## Acceptance commit

The acceptance commit must be GPG-signed and must contain, atomically:

1. the ADR frontmatter status changes from `Proposed` to `Accepted`;
2. the corresponding `docs/adr/_governance/accepted_hashes.json` entries computed from the final accepted bodies;
3. the vote record and both detached signatures;
4. the updated ADR index and phase-gate report regenerated from the new statuses;
5. any `tools.lock` digest updates required by those changes.

The status change and hash manifest are never split across commits. A partial acceptance is not acceptance.

## Closure tag

After the acceptance commit passes a clean-copy replay, create a signed annotated tag:

```sh
git tag -s -m 'P1/P2 acceptance: re-scoped P1 and P2 scaffold' p1-p2-closure
git tag -v p1-p2-closure
python3 scripts/check_gate_tag_chain.py \
  --require p2-scaffold-closure --require adr-0008-scope-acceptance \
  --require p1-p2-closure
```

The tag must point to the acceptance commit, which must be a descendant of `p2-scaffold-closure` and of the bootstrap alias `adr-0008-scope-acceptance`. A force-push that drops or rewrites any tag in the chain breaks the chain and fails the gate.

**Tag convention:** gate closures use phase-scoped names (`<phase>-closure`), so `p2-scaffold-closure` and `p1-p2-closure` are canonical. The existing `adr-0008-scope-acceptance` is the documented ADR-scoped bootstrap alias for the scope amendment, not the pattern for later phases. **Grandfather clause:** those three tags are accepted as-is; no existing tag may be renamed, moved, or re-signed. Every new gate-closure tag must use `<phase>-closure`.

**Documented deviation:** `p3-gaps-closure` is deliberately *not* `p3-closure`. It marks the gap-closure state only, because ADR-0005 entry conditions are satisfied while P3 itself is still unopened. Naming it `p3-closure` would falsely signal P3 entry. This tag is therefore a phase-scoped, scope-qualified closure tag (`<phase>-<scope>-closure`); a future P3 entry tag must be created only after the signed P3 entry record exists and must use a name that explicitly says `entry`, not `closure`. No existing tag may be renamed or moved.

## Post-vote re-evaluation

From the signed tag, not the working tree:

1. `check_adr_log.py` — accepted bodies hash-match; claims still `NOT_EVALUATED`.
2. `check_tools_lock.py` — all governance digests match.
3. `check_vote_records.py` — vote-record SHA-256 sidecars and all active-key signatures verify.
4. `check_phase_gates.py --strict` — exits 0 with P0–P2 `CLOSED`, P3/P4 `OPEN`.
5. `check_gate_tag_chain.py --require p2-scaffold-closure --require adr-0008-scope-acceptance --require p1-p2-closure --require p3-gaps-closure` — all four tags verified and ancestral.
6. `check_tree_binding.py` — every squash-merged signed branch tip has the same tree as its merged commit, and every gap-closure record's pinned bytes are present in the merged tree.
7. Regeneration drift check — generated reports byte-identical.

If any check fails, the vote has not produced durable evidence and no closure may be claimed.

## P3 entry is distinct from gap closure

The four signed gap-closure reviews (`reviews/GAP-1-closure.md` through `reviews/GAP-4-closure.md`), their SHA-256 sidecars, the active-reviewer signatures, the signed `p3-gaps-closure` tag, and `reviews/P3-tree-binding.md` close the ADR-0005 gaps and establish **P3 entry-ready** status. They are **not** a P3 entry record and do not enter P3.

P3 entry requires a separate signed, hash-bound entry record that cites all four gap-closure records and the signed gap-closure tag, plus its own phase-scoped signed tag. Until that record and tag exist, P3 stays `OPEN` and no P3 work is considered entered. The phase-gate checker enforces this distinction independently of the gap-closure count.
