# ADR acceptance voting procedure

**Schema:** `uor/f1-cube-adr-vote/v1`  
**Applies to:** ADR status transitions from `Proposed` to `Accepted`, including ADR-0004 and ADR-0005.  
**Enforced by:** this procedure plus `scripts/check_gate_tag_chain.py`, `docs/adr/_governance/check_adr_log.py`, and the signed tag chain.

An ADR acceptance is not valid because a report says it happened. It is valid only as a signed, tagged, replayable commit.

## Voters and quorum

- The eligible voters are the two GPG identities registered in [`REVIEWERS.md`](../../REVIEWERS.md).
- Quorum is **2 of 2** for acceptance of theorem-shaped ADRs. Partial or self-asserted consent is not acceptance.
- A vote is a dated Markdown record in `reviews/` with a detached `.asc` signature made by that voter's registered key. A JSON name field is not a vote.
- The two reviewer signatures are carried as signed vote records in the same acceptance commit. A Git commit carries a single commit signature, so the acceptance commit itself is signed by the designated release key `0DF0F0CBBCA15DF6`; the second voter's consent is its committed detached signature, not a second commit signature.

## Pre-vote preconditions

All of the following must hold on the parent commit before voting opens:

1. `python3 docs/adr/_governance/check_adr_log.py` exits 0.
2. `python3 docs/adr/_governance/check_tools_lock.py` exits 0.
3. `python3 docs/adr/_governance/check_phase_gates.py --strict` exits 0 under the documented rule: `BLOCKED_BY_ADR`/`BLOCKED_BY_OTHER` fail; `OPEN` warns.
4. `python3 scripts/check_gate_tag_chain.py --require p2-scaffold-closure --optional p1-p2-closure` exits 0.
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
  --require p2-scaffold-closure --require p1-p2-closure
```

The tag must point to the acceptance commit, which must be a descendant of `p2-scaffold-closure`. A force-push that drops or rewrites either tag breaks the chain and fails the gate.

## Post-vote re-evaluation

From the signed tag, not the working tree:

1. `check_adr_log.py` — accepted bodies hash-match; claims still `NOT_EVALUATED`.
2. `check_tools_lock.py` — all governance digests match.
3. `check_phase_gates.py --strict` — exits 0 with P0–P2 `CLOSED`, P3/P4 `OPEN`.
4. `check_gate_tag_chain.py` — both tags verified and ancestral.
5. Regeneration drift check — generated reports byte-identical.

If any check fails, the vote has not produced durable evidence and no closure may be claimed.
