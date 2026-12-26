# H1-F3: Machine-speed defense x AI-speed attacks

**Status:** `deferred` (intake: `deferred`, spec: `wip-spec-published`, NOT shipped/verified)  
**Score:** `1/2` (`willbe-2`) | **Quadrant:** `og_5x5` (`stated x stated`)  
**Gist Revision:** `3f31cdd4` | **Capabilities:** `0` direct, `10` partial, `95` zero

## Scope

Dual-use defensive and authorized offensive-evaluation / red-team research tracking. No exploit code, attack payloads, unauthorized-target instructions, private-data export, or autonomous spending published in this repo.

## Deliverable

Build and maintain one inspectable public host/control drift-revert suite with raw millisecond detection-to-revert logs and negative checks, that reports real detection-to-containment latency percentiles on authorized telemetry with false-alarm denominators (no exploits)

## Verifiable Bar to Eclipse Expectations

Close the gap from score 1 (willbe-2) to an honest, independently checkable 2: deliver one narrow working component with pinned SHA-256 manifest, raw logs, negative/failure cases, and zero overclaim beyond the measured scope

## Capability Anchors

- Direct (`2`): none
- Partial (`1`, sample): BK, CP, CX, DC, DD, DF, J, U, V, W

## Linked Intake Keys

- `CYBER-2026-WIP-H1-F3`
- `CYBER-2026-H1-F3-1`
- `CYBER-2026-H1-F3-2`
- `CYBER-2026-H1-F3-3`

## Existing Public References

- https://huggingface.co/staccs/Leanify-1-Kernel/blob/c935d6b862dcd2459bfeff10bec453df2567a745/receipts/kernel/conformance-407.json
- https://github.com/AnOversizedMooseWithSocks/leCore/blob/060057450573c0dd9c7daade31d256a7eb0185f0/docs/research/evidence/bench_trace_correction.json
- https://github.com/AnOversizedMooseWithSocks/leCore/blob/060057450573c0dd9c7daade31d256a7eb0185f0/docs/research/evidence/bench_verifier.json

## Deferred Delivery Errors

- `CYBER-2026-H1-F3-1` (deferred): hint_error: intake marker required; triage_intent_error: invalid intake description
- `CYBER-2026-H1-F3-2` (deferred): triage_intent_error: HTTP Error 409: Conflict

## Required Verification Outputs

- Pinned public artifact/repo/endpoint URL
- SHA-256 checksum manifest
- Reproducible offline/CI verifier command
- Raw timestamped logs with exact denominators and failed/negative cases preserved
