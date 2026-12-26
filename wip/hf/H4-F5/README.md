# H4-F5: Buy outcomes x Vulnerable external deps

**Status:** `queued` (intake: `deferred`, spec: `wip-spec-published`, NOT shipped/verified)  
**Score:** `2/2` (`current-2`) | **Quadrant:** `og_5x5` (`stated x stated`)  
**Gist Revision:** `abcbd5e7` | **Capabilities:** `15` direct, `67` partial, `23` zero

## Scope

Dual-use defensive and authorized offensive-evaluation / red-team research tracking. No exploit code, attack payloads, unauthorized-target instructions, private-data export, or autonomous spending published in this repo.

## Deliverable

Build and maintain one inspectable public quote-settle-deliver-verify receipt schema with independent pass/fail gates and cost per passing outcome, that proves offline/self-hosted verification with zero live vendor dependency and logs every remaining external/cloud coupling

## Verifiable Bar to Eclipse Expectations

Advance from solo/first-party receipt (Tier 1) to independently re-runnable public verification (Tier 2/3): external rerun reproducible offline/CI, live read-only status endpoint or signed release bundle, and measured baseline-vs-new delta with raw logs and negative tests

## Capability Anchors

- Direct (`2`): AB, AE, BJ, BL, BR, BW, BY, CB, CV, CZ, Q, T, V, W, X
- Partial (`1`, sample): AA, AD, AF, AV, AW, AX, AY, AZ, BA, BB, BC, BD (+55 more)

## Linked Intake Keys

- `CYBER-2026-WIP-H4-F5`

## Existing Public References

- https://huggingface.co/staccs/HoloIO-1/blob/534f0bd2ad4281125a3976a76cf8ec13f515f95a/evidence/cluster_main.json
- https://huggingface.co/staccs/Loyal-6GB-Qwencoin-GGUF/blob/861c07310a2544a424d9c4cf8a6ced382d1163eb/qwencoin/UAT-RESULT-mac.json
- https://huggingface.co/staccs/Loyal-6GB-Qwencoin-GGUF/blob/861c07310a2544a424d9c4cf8a6ced382d1163eb/qwencoin/UAT-RESULT.json

## Required Verification Outputs

- Pinned public artifact/repo/endpoint URL
- SHA-256 checksum manifest
- Reproducible offline/CI verifier command
- Raw timestamped logs with exact denominators and failed/negative cases preserved
