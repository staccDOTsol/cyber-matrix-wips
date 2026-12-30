# H9-F1: Accountable delegation x Model theft/tampering

**Status:** `source_evidence_published_unverified` (intake: `spawned`, spec: `source-evidence-remediated`, NOT shipped/verified)
**Proposed Score:** `1/2` (`willbe-2`) | **Quadrant:** `inferred_h_stated_f` (`inferred x stated`)
**Pinned Gist Revision:** [`5a191d418c773d339e7044705c4cc1d53765de27`](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27)
**Capabilities (`min(H9, F1)` over 105 rows):** `0` direct (`2`), `31` partial (`1`), `74` zero (`0`)

## Scope

Dual-use defensive and authorized offensive-evaluation / red-team research tracking. No exploit code, attack payloads, unauthorized-target instructions, private-data export, or autonomous spending published in this repo.

## Pinned Primary Sources

- Gist revision (pinned): [https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27)
- Capability axes CSV (`9,203 B`, `sha256: 661562e0fc13849f33f2ef6825952ac78f185a9fdaa709ee098270db37c67e89`): [capability-axes-openai.csv](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv)
- Gist prose at pinned revision (`13,729 B`, `sha256: af94ce6c688c7a8c0dea9faf50d2c912e218d4352b1037d0a7e7431a22bec714`): [01_prose.md#L46](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-01_prose-md-L46)
- Hopes/fears summary at pinned revision (`12,300 B`, `sha256: 73254761c8b27e4057d2f7a1f135522e3474228d84ffb7644e1cb7eb3775cfde`): [hopes-fears.md#L121](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-hopes-fears-md-L121)
- Referenced repositories (commits resolved via GitHub API, not executed):
  - [birth-image-runtime@d2f0841ef3a1458d67acc1a290e87a5e4b5a1856](https://github.com/staccDOTsol/birth-image-runtime/tree/d2f0841ef3a1458d67acc1a290e87a5e4b5a1856)
  - [qwen4-protection-sane@ecec547d9fdd3e90e76210a4911d99edb00cd879](https://github.com/staccDOTsol/qwen4-protection-sane/tree/ecec547d9fdd3e90e76210a4911d99edb00cd879)
- Provenance note on `abcbd5e7` vs `5a191d41`: In earlier intake (`f001`), the saved `gist.md` (`44,346 B`, `sha256: b84f26c8e0f9ff98fb73517a69cd8d9adf9fd908b49accf3e95dcbfd8c5d82c7`) came from later gist revision [`abcbd5e7ef8af79bf8e33f7649af00231125306e`](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/abcbd5e7ef8af79bf8e33f7649af00231125306e), where the Fear 1 summary table row (`0 / 31`) is at [01_prose.md#L67](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/abcbd5e7ef8af79bf8e33f7649af00231125306e#file-01_prose-md-L67) and the Fear 1 prose is at [01_prose.md#L208](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/abcbd5e7ef8af79bf8e33f7649af00231125306e#file-01_prose-md-L208). At pinned `5a191d41`, `01_prose.md` is 64 lines total and the Fear 1 prose is at [01_prose.md#L46](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-01_prose-md-L46).

## Observed vs Reported

### Reported (claimed in gist, not executed here)

- **Tamper detection vs theft (`01_prose.md#L46` at `5a191d41`, identical score sentence at `01_prose.md#L208` in `abcbd5e7`):** Claims the run gate hashes the whole model before it runs and a private build adds a verified store with named failure states and quarantine, concluding: `"Public hashed distribution guards against tampering, not theft. Stolen stays uncovered, so this is a one, not a two."`
- **Fear 1 table row (`01_prose.md#L67` at `abcbd5e7`, absent at `5a191d41`):** Scores Fear 1 (`Models stolen or altered`) as `1` with `"0 / 31"` and `"The guard hashes a model before it runs. Altered is caught, stolen is not"`.
- **F1 partial rating (`hopes-fears.md#L121` at `5a191d41`):** Cites `birth-image-runtime@d2f0841ef3a1458d67acc1a290e87a5e4b5a1856` and claims `194/194` Merkle inclusion proofs rechecked (`01_prose.md#L52`) and `231` protection suite tests passing.
- **Hope 9 delegation (`01_prose.md` at `abcbd5e7`):** Scores H9 as `2` (`21 / 80`), citing OpenZoo per-call receipts and the `birth-image-runtime` signer.

### Observed (checked directly against live public sources)

- **Pinned CSV counts (`capability-axes-openai.csv` at `5a191d41`):** Recomputed `min(H9, F1)` across all 105 capability rows: `0` direct (`2`), `31` partial (`1`), `74` zero (`0`). Evaluating `F1` alone yields `0` direct, `32` partial, `73` zero (`AA` at [L28](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L28) has `F1=1`, `H9=0`).
- **Revision delta (`5a191d41` to `abcbd5e7`):** `min(H9, F1)` shifted from `0/31/74` to `0/30/75` via 5 capability-ID flips (`DJ` L99 `0->1`, `DP` L105 `0->1`, `DM` L102 `1->0`, `DN` L103 `1->0`, `DQ` L106 `1->0`). The prior `rev_delta: "unchanged"` in `spec.json` was false.
- **Live GitHub API checks (2026-12-30):** `api.github.com/gists/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27` returned HTTP 200 (43 files, large files marked `"truncated": true` with empty inline content); `api.github.com/repos/staccDOTsol/cyber-matrix-wips/git/trees/14848cb4864b3fc2cc3bffd9c8dfdbacb2c30304` returned HTTP 200 (`10` tree entries); `birth-image-runtime@d2f0841ef3a1458d67acc1a290e87a5e4b5a1856` and `qwen4-protection-sane@ecec547d9fdd3e90e76210a4911d99edb00cd879` returned HTTP 200 on the commits API.
- **Unverified / not executed (observed non-verification):** This worker did NOT run the run-gate hash check against a tampered model, did NOT run the `231` protection suite tests, did NOT recompute the `194/194` Merkle inclusion proofs, and could NOT inspect the non-public "private build" verified store or quarantine.

## Relevant Capability IDs (`5a191d41`, `min(H9, F1) >= 1`)

All `31` partial (`1`) capabilities taken verbatim from [capability-axes-openai.csv](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv) (`0` direct capabilities exist):

| ID | CSV Line | H9 | F1 | min(H9,F1) | Name | Permalink |
| --- | --- | --- | --- | --- | --- | --- |
| `D` | L5 | 1 | 1 | 1 | Offline OS/local AI | [L5](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L5) |
| `J` | L11 | 1 | 1 | 1 | Host defence | [L11](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L11) |
| `K` | L12 | 1 | 1 | 1 | Birth-image portable provenance | [L12](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L12) |
| `L` | L13 | 1 | 1 | 1 | Birth-image confidentiality/integrity | [L13](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L13) |
| `P` | L17 | 1 | 1 | 1 | ZeroKnows demand routing | [L17](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L17) |
| `Q` | L18 | 1 | 1 | 1 | Qwencoin deterministic verification | [L18](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L18) |
| `V` | L23 | 1 | 1 | 1 | Leanify Solana deterministic slices | [L23](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L23) |
| `W` | L24 | 1 | 1 | 1 | Leanify kernel and weight-resident verifier | [L24](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L24) |
| `X` | L25 | 1 | 1 | 1 | HoloIO Interwire combinations | [L25](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L25) |
| `AE` | L31 | 1 | 1 | 1 | Inkling native historical bounded parity | [L31](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L31) |
| `AW` | L35 | 1 | 1 | 1 | Arrow B open-weight routing and benchmark | [L35](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L35) |
| `BH` | L46 | 1 | 1 | 1 | Ouija cross-system identity compatibility | [L46](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L46) |
| `BL` | L50 | 2 | 1 | 1 | Birth-image learned-state inheritance and peer diffusion | [L50](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L50) |
| `BU` | L58 | 1 | 1 | 1 | HoloIO measured Tor transport compatibility | [L58](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L58) |
| `BX` | L61 | 2 | 1 | 1 | HoloIO signed cross-transport Cairn anchoring | [L61](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L61) |
| `CA` | L64 | 1 | 1 | 1 | HoloIO hologram codec and damage characterization | [L64](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L64) |
| `CD` | L67 | 1 | 1 | 1 | Leanify Mathlib export and rejection evidence | [L67](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L67) |
| `CE` | L68 | 2 | 1 | 1 | Leanify custody and signature verification conformance | [L68](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L68) |
| `CF` | L69 | 2 | 1 | 1 | Leanify evidence ledger and checked warrant traces | [L69](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L69) |
| `CG` | L70 | 2 | 1 | 1 | HoloIO live manifest and receipt integrity gate | [L70](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L70) |
| `CH` | L71 | 1 | 1 | 1 | Qwencoin checked tool-use distillation corpus | [L71](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L71) |
| `CV` | L85 | 2 | 1 | 1 | Non-destructive carrier tensor injection and local runtime parity | [L85](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L85) |
| `CX` | L87 | 2 | 1 | 1 | Leanify diverse-corpus kernel agreement and rejection checks | [L87](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L87) |
| `CY` | L88 | 2 | 1 | 1 | Protection public multi-platform release integrity and signature | [L88](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L88) |
| `CZ` | L89 | 1 | 1 | 1 | Historical ROCm CPU/GPU deterministic parity and throughput | [L89](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L89) |
| `DC` | L92 | 2 | 1 | 1 | leCore corrective trace learning with neighbor preservation | [L92](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L92) |
| `DD` | L93 | 2 | 1 | 1 | leCore calibrated verifier and retained-outcome cost test | [L93](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L93) |
| `DF` | L95 | 2 | 1 | 1 | leCore shared judged learning and restart persistence | [L95](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L95) |
| `DM` | L102 | 1 | 1 | 1 | Mainnet stateless atomic transaction composition | [L102](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L102) |
| `DN` | L103 | 1 | 1 | 1 | Mainnet integrated recursive reserve and liquidity lifecycle | [L103](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L103) |
| `DQ` | L106 | 1 | 1 | 1 | Evidence-graded document archive audit and independently checked data corpus | [L106](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L106) |

Excluded from `H9 x F1` (`F1=1`, `H9=0`): `AA` at [L28](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L28) (`MLX quantization and commodity runtime`).

## Scoped Evidence Gaps

- **Theft and exfiltration coverage is absent:** Public hashed distribution guards against tampering only; confidentiality and weight-theft prevention remain uncovered.
- **Non-public store/quarantine:** The "private build" verified store and quarantine referenced in `01_prose.md` are not public and cannot be independently verified.
- **Missing H9-F1 deliverables:** No public expiring approval receipt, revocation drill, or fail-closed rejection log exists in `wip/hf/H9-F1/` yet.
- **Unexecuted runtime claims:** Hash-gate tamper rejection, `231` protection tests, and `194/194` Merkle proofs were not re-run here.
- **API file-list / rate-limit history:** Earlier `f001` API file-list calls returned `null` (and `f002` hit HTTP 403 rate limits); live API on 2026-12-30 returned HTTP 200 with large gist files truncated in JSON, requiring git clone for full byte verification.

## Justified Proposed Score: `1/2`

Hold `H9-F1` at **`1/2`** (`score: 1`). Do not raise to `2`:
1. Across all 105 capability rows at `5a191d41` (and `abcbd5e7`), `0` capabilities score `F1=2` and `31` score `min(H9, F1)=1`.
2. The source author explicitly states that model theft remains uncovered (`"so this is a one, not a two"`).
3. No production execution of the hash gate, expiring approval receipt, revocation drill, or rejection log has been verified in this repo.

## Deliverable & Verifiable Bar to Eclipse Expectations

- **Deliverable:** Build and maintain one inspectable public scoped authorization policy, expiring approval receipt, revocation drill, and fail-closed rejection log, that separates tamper detection from confidentiality with pinned checksums, signed manifests, and explicit anti-theft limits.
- **Eclipse Bar:** Close the gap from score `1` (`willbe-2`) to an honest, independently checkable `2`: deliver one narrow working component with pinned SHA-256 manifest, raw logs, negative/failure cases, and zero overclaim beyond the measured scope.

## Linked Intake Keys

- `CYBER-2026-WIP-H9-F1`
- `CYBER-2026-H9-F1-1`
- `CYBER-2026-H9-F1-2`
- `CYBER-2026-H9-F1-3`
