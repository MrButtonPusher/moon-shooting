# Branch protection requirement

**Applies to:** default branch `main` of `MrButtonPusher/moon-shooting`  
**Status:** `OPEN — mitigated by signed gate-closure tags`  
**CI check name:** `CI`  
**Mitigation:** signed tag `p2-scaffold-closure`, key `0DF0F0CBBCA15DF6` ([`REVIEWERS.md`](../../REVIEWERS.md))  
**Verification attempted:** 2026-11-28 with authenticated `gh api repos/MrButtonPusher/moon-shooting/branches/main/protection`; response `403` — “Upgrade to GitHub Pro or make this repository public to enable this feature.”

The pre-commit hook is a courtesy fast loop. The merge gate is the hosting platform's branch protection, which must require:

- a pull request before merging;
- the `CI` status check to pass, including ADR conformance, tools-lock verification, governance rule tests, signed-tag chain verification, blueprint links, both Lean builds, the honesty audit, both attestations, the P2 tests, forbidden-marker check, and the byte-identical generated-artifact diff;
- branches to be up to date before merging;
- dismissal of stale approvals after new commits;
- no direct pushes to `main`;
- force pushes and branch deletion blocked, including for administrators.

Local tooling can publish and check the required workflow, but it cannot attest to hosting settings. The read-only API check above was attempted and is blocked by the hosting plan, so the settings cannot be attested from this environment. Re-run the following with an account/plan that can read protection settings:

```sh
gh api repos/MrButtonPusher/moon-shooting/branches/main/protection
```

Until that external check succeeds and shows the required rules, branch protection remains an open operational control. Do not describe pre-commit or CI as the merge guarantee in the meantime.

## Compensating control: signed gate-closure tags

The generated-artifact diff check catches **forward drift** in the current tree. It does not detect a force-push that rewrites attestation history. The compensating control is a signed tag at each gate closure:

- `p2-scaffold-closure` is signed on the commit that contains this governance wiring and all generated reports.
- The signing key is `0DF0F0CBBCA15DF6`, registered in [`REVIEWERS.md`](../../REVIEWERS.md); CI imports the pinned public bundle from [`governance/reviewer-keys.asc`](../../governance/reviewer-keys.asc).
- CI fetches all tags and runs `scripts/check_gate_tag_chain.py` on every run. The tag must exist, be an annotated tag object, carry a verified signature from the registered gate-closure key, and point to a commit that is an ancestor of HEAD.
- A force-push that drops or rewrites the tag fails the chain; a non-ancestor tag is rejected before signature checking. `tests/governance/test_tag_chain_ancestry.py` proves the negative case.
- The post-vote tag `p1-p2-closure` is optional until acceptance and becomes checked by the same rule once present.

This is **not** equivalent to server-side branch protection. It is a detection mechanism for history rewrite, and the residual risk stays explicitly `OPEN`.
