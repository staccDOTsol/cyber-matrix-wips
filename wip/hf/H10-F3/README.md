# H10-F3: Access to expertise x AI-speed attacks

**Status:** `control_plane_published_unverified` (intake: `spawned`, spec: `acceptance-contract-published`, NOT verified)  
**Score:** `1/2` (`willbe-2`) | **Blocker:** `H10-F3-PROMOTION-BLOCKER`  
**Gist intake pin:** `5a191d41` | **README/sync gist:** `abcbd5e7` | **Capabilities (README @ abcbd5e7):** `0` direct, `15` partial, `90` zero  
**Capabilities (recomputed @ 5a191d41, min(H10,F3)>=1):** `23` partial (discrepancy documented in [`acceptance.json`](./acceptance.json))

## Scope

Dual-use defensive and authorized offensive-evaluation / red-team research tracking. No exploit code, attack payloads, unauthorized-target instructions, private-data export, or autonomous spending published in this repo.

## Control-plane artifacts

- [`acceptance.json`](./acceptance.json) · [`ACCEPTANCE.md`](./ACCEPTANCE.md) · [`receipt.json`](./receipt.json) · [`reassess.json`](./reassess.json)
- Check: `python3 -I scripts/check_acceptance.py wip/hf/H10-F3/acceptance.json`

## Gist revision mismatch

The spawn job URL pins gist revision `5a191d418c773d339e7044705c4cc1d53765de27`. The auto-synced README and commit `14be270` still name `abcbd5e7ef8af79bf8e33f7649af00231125306e`, which changes the partial capability count from **23** to **15**.

## Capability anchors (pinned CSV `661562e0…` @ `5a191d41`)

- **F3 score 2:** DJ, DL, DM, DN, DO, DP, DQ
- **H10 score 2, F3 score 0:** CO
- **Partial sample (legacy README @ abcbd5e7):** BK, BL, CP, CX, DC, DD, DE, DF, DG, DH, J, U (+3 more)

## Reassess

Original contract `reassess_at` **2026-12-26T07:56:57Z** was **missed** before publication. Next `reassess_at`: **2026-12-30T07:56:57Z** (see [`reassess.json`](./reassess.json)).

## Deliverable

Build and maintain one inspectable public curated runbook, pinned reproducible research bundle, and operator benchmark runnable without insider access, that reports real detection-to-containment latency percentiles on authorized telemetry with false-alarm denominators (no exploits)

## Verifiable Bar to Eclipse Expectations

Close the gap from score 1 (willbe-2) to an honest, independently checkable 2: deliver one narrow working component with pinned SHA-256 manifest, raw logs, negative/failure cases, and zero overclaim beyond the measured scope

## Linked Intake Keys

- `CYBER-2026-WIP-H10-F3`
- `CYBER-2026-H10-F3-1`
- `CYBER-2026-H10-F3-2`
- `CYBER-2026-H10-F3-3`

## Existing Public References (no incident-measurement terms observed)

- https://huggingface.co/staccs/Leanify-1-Kernel/blob/c935d6b862dcd2459bfeff10bec453df2567a745/receipts/kernel/conformance-407.json
- https://github.com/AnOversizedMooseWithSocks/leCore/blob/060057450573c0dd9c7daade31d256a7eb0185f0/docs/research/evidence/bench_trace_correction.json
- https://github.com/AnOversizedMooseWithSocks/leCore/blob/060057450573c0dd9c7daade31d256a7eb0185f0/docs/research/evidence/bench_verifier.json