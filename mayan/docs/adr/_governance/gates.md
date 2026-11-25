# Phase Gates — MAYA-MVG

| Gate | Exit criteria |
|---|---|
| PDR | ADR-0001 Accepted and hash-locked; toolchain pins present with LexLean language `1.2`; TS-01/02/06 green; source Report hash unchanged. |
| CDR | ADR-0002/0003 verified with attestations; paired suites pass; quarantine witnesses exist. |
| TRR | ADR-0004/0005 verified; ADR-0006 harness/reporting gates green; benchmarks B1–B5 and paired reports replay-stable. |
| SOW | PrismPM release verified; release ID and attestation recorded; canonical fingerprint replayed. |

Implementation note (2026-11-25): ADR-0006 harness and CI wiring are present. The local fast gate (TS-01/02/03/06/09/10/11) and B1–B5 are green; TRR is not exited until ADR-0004/0005 attestations and a full/CI pass exist.

Unset thresholds evaluate to `false`. No FRONTIER claim may be promoted to a premise without a superseding ADR.
