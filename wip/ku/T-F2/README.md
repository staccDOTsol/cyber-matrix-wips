# KU T-F2: Cairn coordination/replay x Pre-conflict compromise

**Status:** `queued` (intake: `spawned`, spec: `wip-spec-published`, NOT shipped/verified)  
**Score:** `1/2` (`willbe-2`) | **Axis:** `F2` (`fear`) | **Gist Revision:** `abcbd5e7`  
**Evidence Note:** Owner-local evidence only (not externally reproducible yet).

## Scope

Dual-use defensive and authorized offensive-evaluation / red-team research tracking. No exploit code, attack payloads, unauthorized-target instructions, private-data export, or autonomous spending published in this repo.

## Row Baseline

Cairn coordination and replay (owner-local only, 3 twos incl. post-Grok T H2); publish sanitized replay bundle, failure breaks, and external HA/failover proof

## Axis Target

Adds reproducible baseline-diff integrity snapshots, unauthorized-change alerts, and clean-state provenance limits

## Verifiable Bar to Eclipse Expectations

Gap-audit and eclipse-WIP promotion from 1 to an honest, independently checkable 2: inventory pinned primary source revision, measure the missing side directly with real read-only evidence, define acceptance criteria, and publish a reproducible public artifact

## Linked Intake Keys

- `CYBER-2026-KU-T-F2`

## Existing Public References

- https://github.com/staccDOTsol/Cairn

## Public bundle (2026-12-30)

Pinned path: `wip/ku/T-F2/public-bundle/`. One-command verifier:

```bash
git clone --depth 1 https://github.com/staccDOTsol/cyber-matrix-wips.git
cd cyber-matrix-wips/wip/ku/T-F2/public-bundle
./verify_tf2_bundle.sh .
```

Production replay denominators: **7800/7800** canonical events, **27/27** logical table hashes, **12/12** witness Ed25519 attestations, **21/21** owner-signed artifacts. F2 matrix score stays **1/2** until Tier-3 HA/pre-compromise bar is met.

## Required Verification Outputs

- Pinned public artifact/repo/endpoint URL
- SHA-256 checksum manifest
- Reproducible offline/CI verifier command
- Raw timestamped logs with exact denominators and failed/negative cases preserved
