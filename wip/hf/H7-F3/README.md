# H7-F3: Diversified supply x AI-speed attacks

**Status:** `queued` (intake: `spawned`, spec: `wip-spec-remediated-blocked`, NOT shipped/verified)  
**Proposed Score:** `1/2` (`willbe-2`, `blocked_pending_tool_review`) | **Quadrant:** `inferred_h_stated_f` (`inferred x stated`)  
**Pinned Gist Revision:** [`5a191d41`](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27) (`capability-cube-openai.csv`) | **Capabilities (`min(H7, F3)` over 105 rows):** `0` direct (`2`), `22` partial (`1`), `83` zero (`0`)

## Scope

Dual-use defensive and authorized offensive-evaluation / red-team research tracking. No exploit code, attack payloads, unauthorized-target instructions, private-data export, autonomous spending, third-party contact, or unapproved deployment published in this repo.

## Pinned Primary Sources

- Job origin baseline gist (`5a191d41`, `baseline_rev` in `data/hf_10x10.json`): [5a191d418c773d339e7044705c4cc1d53765de27](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27)
  - `capability-cube-openai.csv` (`325,096 B`, `sha256: f0fdbd85d2e0aa44760cb7c9ac0dfe333e2fca309b5428f642ce5bd186d17eb3`)
  - `capability-axes-openai.csv` (`9,203 B`, `sha256: 661562e0fc13849f33f2ef6825952ac78f185a9fdaa709ee098270db37c67e89`)
- Later gist revision compared for delta disclosure (`abcbd5e7`): [abcbd5e7ef8af79bf8e33f7649af00231125306e](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/abcbd5e7ef8af79bf8e33f7649af00231125306e)
  - `z-capability-cube-openai.csv` (`325,096 B`, `sha256: cc6d40aa2cf62383ebb5eaf03accc71060222f12f45faafafebe934bd7d8cd55`)
- Leanify conformance receipt (commit `c935d6b862dcd2459bfeff10bec453df2567a745`, HTTP `200`, `sha256: 6c81dd630ba91118b206545e7782f22ff147dba30bd85dc2237771ba622ace05`): [conformance-407.json](https://huggingface.co/staccs/Leanify-1-Kernel/blob/c935d6b862dcd2459bfeff10bec453df2567a745/receipts/kernel/conformance-407.json)
- leCore trace correction benchmark (commit `060057450573c0dd9c7daade31d256a7eb0185f0`, HTTP `200`, `sha256: 08b731ee24d8b14572d1e73ffe04ca5c2770bd4d4e1ba810f431ac800023b112`): [bench_trace_correction.json](https://github.com/AnOversizedMooseWithSocks/leCore/blob/060057450573c0dd9c7daade31d256a7eb0185f0/docs/research/evidence/bench_trace_correction.json)
- leCore verifier benchmark (commit `060057450573c0dd9c7daade31d256a7eb0185f0`, HTTP `200`, `sha256: b9e39f702aebdb6cd96f041816522e88bdb1517079e41bfd6f8f185aa36b6e05`): [bench_verifier.json](https://github.com/AnOversizedMooseWithSocks/leCore/blob/060057450573c0dd9c7daade31d256a7eb0185f0/docs/research/evidence/bench_verifier.json)

## Observed

- **Pinned `5a191d41` H7xF3 counts (`capability-cube-openai.csv`, 105 rows):** `0` direct (`2`), `22` partial (`1`), `83` zero (`0`). All 105 rows have `hope_basis = inferred` and `fear_basis = stated`.
- **All `22` partial (`1`) capability IDs at `5a191d41`:** `J`, `U`, `V`, `W`, `X`, `BK`, `BL`, `CP`, `CX`, `DC`, `DD`, `DE`, `DF`, `DG`, `DH`, `DJ`, `DK`, `DL`, `DM`, `DN`, `DO`, `DQ`.
- **Observed revision delta (`5a191d41` to `abcbd5e7`, `z-capability-cube-openai.csv`):** Counts shift from `0/22/83` to `0/15/90` (`-7` partial, `+7` zero) across 9 capabilities:
  - `DJ`: `(H7=1, F3=2, min=1) -> (H7=1, F3=0, min=0)`
  - `DK`: `(H7=1, F3=1, min=1) -> (H7=0, F3=0, min=0)`
  - `DL`: `(H7=1, F3=2, min=1) -> (H7=2, F3=0, min=0)`
  - `DM`: `(H7=1, F3=2, min=1) -> (H7=1, F3=0, min=0)`
  - `DN`: `(H7=1, F3=2, min=1) -> (H7=1, F3=0, min=0)`
  - `DO`: `(H7=1, F3=2, min=1) -> (H7=1, F3=0, min=0)`
  - `DQ`: `(H7=1, F3=2, min=1) -> (H7=0, F3=0, min=0)`
  - `BI`: `(H7=0, F3=0, min=0) -> (H7=1, F3=0, min=0)` (axis change only; cell score stays `0`)
  - `DP`: `(H7=0, F3=2, min=0) -> (H7=2, F3=0, min=0)` (axis change only; cell score stays `0`)
- **Pinned `public_refs` verification:** All three pinned URLs return HTTP `200` and parse as JSON, but they are a Lean kernel conformance receipt and two leCore retrieval/verifier benchmarks with `0` detection, latency, time-to-detect, false-alarm, or multi-provider containment fields.

## Reported

- **Job origin (`in_261225140550_ead500`):** Reports composite relevance score `1/2` at pinned gist `5a191d41` and requests a review of published defensive tools with distinct provider dependencies and comparable time-to-detect metrics.
- **Prior deliverable (`wip/hf/H7-F3`):** Previously reported `15` partial / `90` zero from `abcbd5e7` while `spec.json` listed `rev_delta: "unchanged"`.
- **Repo matrix (`data/hf_10x10.json`):** Reports `gist_sha: abcbd5e7` alongside `baseline_rev: 5a191d41`.
- **Acceptance contract (`acceptance.json`):** Reports `result: "UNVERIFIED"` across `AC-1..AC-9`.

## Scoped Evidence Gaps & Blocker

1. **No defensive-tool review:** No published defensive tools with distinct provider dependencies and comparable time-to-detect metrics (with false-alarm denominators) have been reviewed or verified.
2. **No latency or multi-provider evidence in `public_refs`:** None of the three pinned references contains detection-to-containment latency percentiles or multi-backend cutover telemetry.
3. **Inferred/stated basis:** All 105 H7xF3 rows are `inferred x stated` with no observed defensive telemetry backing.
4. **Scoped Blocker:** Advancing beyond `1/2` (and completing the core defensive-tool review) is **blocked** until >=2 published defensive tools with distinct provider dependencies and comparable time-to-detect metrics are reviewed and verified against `AC-1..AC-9` in [`acceptance.json`](./acceptance.json).

## Justified Proposed Score: `1/2` (`willbe-2`, Blocked Pending Defensive-Tool Review)

Hold `H7-F3` at **`1/2`** (`proposed_score: 1`, `status: blocked_pending_tool_review`): at pinned `5a191d41`, `22` capabilities score `1` and `0` score `2` (`0/22/83`), and no verified multi-provider defensive-tool time-to-detect evidence exists to justify `2/2`.

## Deliverable & Verifiable Bar

- **Deliverable:** Build and maintain one inspectable public multi-provider, multi-host conformance matrix proving seamless cutover across >=2 independent backends, that reports real detection-to-containment latency percentiles on authorized telemetry with false-alarm denominators (no exploits).
- **Verifiable Bar:** Close the gap from score `1` (`willbe-2`) to an honest, independently checkable `2`: deliver one narrow working component with pinned SHA-256 manifest, raw logs, negative/failure cases, and zero overclaim beyond the measured scope.
- **Linked Intake Keys:** `CYBER-2026-WIP-H7-F3`, `CYBER-2026-H7-F3-1`, `CYBER-2026-H7-F3-2`, `CYBER-2026-H7-F3-3`
