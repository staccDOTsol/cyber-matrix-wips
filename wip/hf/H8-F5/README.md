# H8-F5: Independent auditability x Vulnerable external deps

**Status:** `queued` (intake: `deferred`, spec: `wip-spec-published`, NOT shipped/verified)  
**Score:** `2/2` (`current-2`) | **Quadrant:** `inferred_h_stated_f` (`inferred x stated`)  
**Gist Revision:** `6dc263f5` | **Capabilities:** `19` direct, `67` partial, `19` zero

## Scope

Dual-use defensive and authorized offensive-evaluation / red-team research tracking. No exploit code, attack payloads, unauthorized-target instructions, private-data export, or autonomous spending published in this repo.

## Deliverable

Build and maintain one inspectable public reproducible verifier script (zero-sorry proof, Merkle/hash check, or RPC re-read) with raw input bytes, that proves offline/self-hosted verification with zero live vendor dependency and logs every remaining external/cloud coupling

## Verifiable Bar to Eclipse Expectations

Advance from solo/first-party receipt (Tier 1) to independently re-runnable public verification (Tier 2/3): external rerun reproducible offline/CI, live read-only status endpoint or signed release bundle, and measured baseline-vs-new delta with raw logs and negative tests

## Capability Anchors

- Direct (`2`): AB, AE, BJ, BL, BR, BW, BY, CB, CV, CZ, DP, H, K, O, Q, T, V, W (+1 more)
- Partial (`1`, sample): AA, AD, AF, AV, AW, AX, AY, AZ, BA, BB, BC, BD (+55 more)

## Linked Intake Keys

- `CYBER-2026-WIP-H8-F5`

## Existing Public References

- https://huggingface.co/staccs/HoloIO-1/blob/534f0bd2ad4281125a3976a76cf8ec13f515f95a/evidence/cluster_main.json
- https://huggingface.co/staccs/Loyal-6GB-Qwencoin-GGUF/blob/861c07310a2544a424d9c4cf8a6ced382d1163eb/qwencoin/UAT-RESULT-mac.json
- https://huggingface.co/staccs/Loyal-6GB-Qwencoin-GGUF/blob/861c07310a2544a424d9c4cf8a6ced382d1163eb/qwencoin/UAT-RESULT.json

## Required Verification Outputs

- Pinned public artifact/repo/endpoint URL
- SHA-256 checksum manifest
- Reproducible offline/CI verifier command
- Raw timestamped logs with exact denominators and failed/negative cases preserved
