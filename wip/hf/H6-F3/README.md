# H6-F3: Lower unit cost x AI-speed attacks

**Status:** `source_evidence_remediated_unverified` (intake: `spawned`, spec: `source-evidence-remediated`, result: `unverified`, NOT shipped/verified)  
**Proposed Score:** `1/2` (`willbe-2`, retained; promotion to `2/2` blocked by `H6-F3-PROMOTION-BLOCKER`) | **Quadrant:** `inferred_h_stated_f` (`inferred x stated`)  
**Pinned Gist Revision:** [`5a191d418c773d339e7044705c4cc1d53765de27`](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27) (`2026-12-25T11:57:40Z`)  
**Combination Rule:** `conjunction_relevance = min(H6, F3)` (verified `10,500/10,500` exact against pinned `capability-cube-openai.csv`, `0` mismatches)  
**Capabilities (105 total at `5a191d41`):** `0` direct (`score 2`), `17` partial (`score 1`), `88` zero (`score 0`)  
**Intake Item / Order:** `in_261225140549_745f72` / `so_261225140549_745f72_261226015304`  
**Reassess Status:** `reassess_at_missed` (original `2026-12-26T07:53:04Z` passed; proposed new `reassess_at`: `2026-12-30T07:53:04Z`)

## Artifacts in This Directory

- Machine-readable specification, pinned source manifest, and 105-row accounting: [`spec.json`](./spec.json)
- WIP receipt record: [`receipt.json`](./receipt.json)
- Reassess status record (missed original timestamp preserved + proposed next timestamp): [`reassess.json`](./reassess.json)

## Scope

Dual-use defensive and authorized offensive-evaluation / red-team research tracking. No exploit code, attack payloads, unauthorized-target instructions, private-data export, or autonomous spending published in this repo. No simulated, demo, mocked, or testnet evidence counts as production acceptance.

## Pinned Primary Sources (Gist `6bc859e24401e5973961f4e51ff5cbc6` @ `5a191d418c773d339e7044705c4cc1d53765de27`)

Every authoritative gist citation below is pinned to the job-assigned revision [`5a191d418c773d339e7044705c4cc1d53765de27`](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27) (`2026-12-25T11:57:40Z`), verified HTTP 200 and SHA-256 hashed on `2026-12-29T10:08:32Z`:

| File | SHA-256 | Bytes | Pinned Raw URL | Role and Observed Check |
|---|---|---:|---|---|
| `capability-axes-openai.csv` | `661562e0fc13849f33f2ef6825952ac78f185a9fdaa709ee098270db37c67e89` | 9203 | [raw @ `5a191d41`](https://gist.githubusercontent.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/raw/5a191d418c773d339e7044705c4cc1d53765de27/capability-axes-openai.csv) | Primary 105-row capability-by-axis score table (A through DQ across H1-H10 and F1-F10). |
| `capability-cube-openai.csv` | `f0fdbd85d2e0aa44760cb7c9ac0dfe333e2fca309b5428f642ce5bd186d17eb3` | 325096 | [raw @ `5a191d41`](https://gist.githubusercontent.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/raw/5a191d418c773d339e7044705c4cc1d53765de27/capability-cube-openai.csv) | Primary 10,500-row conjunction cube confirming min(hope_score, fear_score) with 0 mismatches. |
| `capability-cube-openai.md` | `ca35623237886de31181fc232deb39e1f7343b6cafcbbd55c1f91e821ec6dd06` | 16944 | [raw @ `5a191d41`](https://gist.githubusercontent.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/raw/5a191d418c773d339e7044705c4cc1d53765de27/capability-cube-openai.md) | Documents H6 as an inferred hypothesis, F3 as document-derived, and Conjunction score = min(hope score, fear score). |
| `composition-evidence-openai.md` | `1e4afbb157c42e26f6818a17e4e03ce5449fffe040e115fc0d549feb85936d0d` | 10458 | [raw @ `5a191d41`](https://gist.githubusercontent.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/raw/5a191d418c773d339e7044705c4cc1d53765de27/composition-evidence-openai.md) | Checked for H6-F3 cost/latency records: contains no H6-F3 section, no cost-per-verified-outcome ledger, and no detection-to-containment latency percentiles; retrieval p50 121.8094 ms vs 1.0654 ms (planted-needle R@1 0.05) and mocked zero-cost Carl fleet assertions only. |
| `portable-integrity-receipts-openai.md` | `35d33736add128a35bbce55341b20dde6ea79e75492d0ba80984b91851670a73` | 6644 | [raw @ `5a191d41`](https://gist.githubusercontent.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/raw/5a191d418c773d339e7044705c4cc1d53765de27/portable-integrity-receipts-openai.md) | Checked for defensive-monitoring audit records: CU/CV/CW/CX/CY/CZ portable execution and release-integrity receipt table, not defensive monitoring or cost-per-outcome / containment latency telemetry. |
| `hopes-fears.md` | `73254761c8b27e4057d2f7a1f135522e3474228d84ffb7644e1cb7eb3775cfde` | 12300 | [raw @ `5a191d41`](https://gist.githubusercontent.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/raw/5a191d418c773d339e7044705c4cc1d53765de27/hopes-fears.md) | Explicitly bounds F3 as partial (automated checks, not attacker-vs-defender response-rate comparison; Composer-rescue discovery speed, not exploitation; host write-bit revert 28 ms median / 52 ms max on one host, not network intrusion containment). |
| `lecore-measured-evidence-openai.md` | `5e1e182b6eb9856c712044d2228f9c6e3f39f8ba571cdc85f2dc8c1851f0acbb` | 7716 | [raw @ `5a191d41`](https://gist.githubusercontent.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/raw/5a191d418c773d339e7044705c4cc1d53765de27/lecore-measured-evidence-openai.md) | Scoped self-reported ML benchmark receipts for DC through DH (scripted judge-call and model-call counts, not production USD billing or defensive telemetry). |
| `qwencoin-historical-evidence-openai.md` | `577a275c0a1792a3a74deb2caa4c42360078873ff4d692c5efa3a65d00079028` | 4914 | [raw @ `5a191d41`](https://gist.githubusercontent.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/raw/5a191d418c773d339e7044705c4cc1d53765de27/qwencoin-historical-evidence-openai.md) | Historical author-published graph index capture for DJ (Dec 6 snapshot; Cloudflare 1033 unavailable on 2026-12-25; no defensive cost/containment telemetry). |
| `deepseek-runtime-evidence-openai.md` | `193b4088e2680b2807754ef123bdee5fb131cb07a31af6f7aaf014436462cbf1` | 4417 | [raw @ `5a191d41`](https://gist.githubusercontent.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/raw/5a191d418c773d339e7044705c4cc1d53765de27/deepseek-runtime-evidence-openai.md) | Historical Windows/HIP VQ quantization runtime benchmarks for DP (perplexity degradation 1.8383 to 3.6151 retained; no defensive monitoring or containment telemetry). |
| `production-portfolio-evidence-openai.md` | `c9ac8fa89f215d631d52e0605c166821d8132b90d7252c9afdf5175eafc57223` | 8451 | [raw @ `5a191d41`](https://gist.githubusercontent.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/raw/5a191d418c773d339e7044705c4cc1d53765de27/production-portfolio-evidence-openai.md) | Dated portfolio receipts including DL (ttfx-zoo 5-provider code-port billing ledgers across 396 asks; H6=0, F3=2 at 5a191d41 so min=0; code-port API bills only, not defensive monitoring). |

**Downstream Revision Note (non-authoritative, not cited as source):** Live gist HEAD `88b930c9d17d8d3179c61b02f1f6ad48c895efd0` (`2026-12-28T21:53:50Z`, `capability-axes-openai.csv` SHA-256 `e3ee01429fd2917af60987e0c53aa03aab18c1891b19fddf2e9600bc3760dc17`) zeroed `F3` on `DJ, DK, DL, DM, DN, DO, DP, DQ` and shifted `BI` to `H6=1`, lowering H6-F3 partial anchors from `17` (`0/17/88`) to `15` (`0/15/90`). That explains the stale auto-synced counts previously shown here and reinforces keeping score `1/2` rather than upgrading on pinned `F3=2` rows.

## Observed vs Reported Table

| Item / Claim | Class | Pinned Source | Observed Measurement vs Reported Boundary |
|---|---|---|---|
| Job-pinned gist revision and raw file integrity | `observed` | gist 6bc859e24401e5973961f4e51ff5cbc6 @ 5a191d418c773d339e7044705c4cc1d53765de27 | Fetched HTTP 200 and hashed locally: capability-axes-openai.csv (sha256 661562e0fc13849f33f2ef6825952ac78f185a9fdaa709ee098270db37c67e89), capability-cube-openai.csv (f0fdbd85d2e0aa44760cb7c9ac0dfe333e2fca309b5428f642ce5bd186d17eb3), composition-evidence-openai.md (1e4afbb157c42e26f6818a17e4e03ce5449fffe040e115fc0d549feb85936d0d), portable-integrity-receipts-openai.md (35d33736add128a35bbce55341b20dde6ea79e75492d0ba80984b91851670a73). |
| H6-F3 capability counts and combination rule | `observed` | capability-axes-openai.csv + capability-cube-openai.csv + capability-cube-openai.md @ 5a191d41 | Exact recomputation over all 105 capability rows under documented min(H6, F3) rule (0 mismatches across 10,500 cube rows; alternative min(2, H6*F3) fails on 2,583 rows): 0 direct (score 2), 17 partial (score 1: 15 rows at H6=1,F3=1 plus DJ and DP at H6=1,F3=2), and 88 zero (score 0). Axis marginals: H6 is 0:8 / 1:91 / 2:6; F3 is 0:82 / 1:16 / 2:7. |
| Existing three public_refs content audit | `observed` | conformance-407.json (c935d6b8), bench_trace_correction.json and bench_verifier.json (06005745) | All three return HTTP 200 at pinned 40-char SHAs. Observed JSON values: 407/407 agree with 0 disagreements; 4 trace-correction arms with 40 background pairs and replay 1.0; 2,691 verifier rows, 425 pass, AUROC 0.9508, utility reduction 2,691 to 1,469 judge calls, run seconds=375.6. Keyword count is 0 across all three files for cost, USD, dollar, latency, percentile, false_alarm, contain, detect, and amortize. |
| Scope of composition-evidence-openai.md and portable-integrity-receipts-openai.md | `observed` | composition-evidence-openai.md (1e4afbb1) and portable-integrity-receipts-openai.md (35d33736) @ 5a191d41 | Neither file contains an H6-F3 section, a cost-per-verified-outcome USD ledger, or detection-to-containment latency percentiles. composition-evidence-openai.md explicitly labels Carl fleet jobs as mocked zero-cost local assertions and Stacc Brain timing (p50 121.8094 ms vs 1.0654 ms, R@1 0.05) as retrieval latency. portable-integrity-receipts-openai.md covers CU through CZ portable execution and release signatures, not defensive monitoring. |
| Downstream gist HEAD drift (non-authoritative reconciliation) | `observed` | gist 6bc859e24401e5973961f4e51ff5cbc6 live HEAD 88b930c9d17d8d3179c61b02f1f6ad48c895efd0 (2026-12-28T21:53:50Z) | Live gist HEAD capability-axes-openai.csv (sha256 e3ee01429fd2917af60987e0c53aa03aab18c1891b19fddf2e9600bc3760dc17) removes all F3=2 scores (changing DJ, DK, DL, DM, DN, DO, DP, DQ on F3 and BI on H6), dropping H6-F3 partial anchors from 17 to 15 (0/15/90). This explains prior auto-synced counts and argues against upgrading H6-F3 based on pinned F3=2 rows alone. |
| Host defence revert timing (J) and discovery scale (U) | `reported` | hopes-fears.md (73254761) @ 5a191d41 | Author-reported host write-bit revert median 28 ms, max 52 ms, 0/50 missed on one host (5-minute default periodic scan), and Composer-rescue discovery (77,715 program IDs, 250/250 sampled mainnet txs parsed, 357 instruction samples). Document explicitly notes these are single-host control drift and discovery speed, not attacker-vs-defender intrusion containment with false-alarm denominators. |
| Birth-image compute spend, x402 quotes, and leCore/DL benchmarks | `reported` | composition-evidence-openai.md (1e4afbb1), lecore-measured-evidence-openai.md (5e1e182b), production-portfolio-evidence-openai.md (c9ac8fa8) @ 5a191d41 | Author-reported historical snapshots: birth-image $0.49 USDC burst GPU job, confidential-VM leases, Nov 8 mark 4.21 SOL vs realizable 1.57 SOL; Arrow HTTP 402 quotes at 100/80/80 micro-USD without execution; leCore DD/DF/DG scripted judge-call and model-call reductions; ttfx-zoo DL five-provider code-port billing ($4.489849 to $54.976900 across 396 asks; H6=0,F3=2 at 5a191d41). None is a defensive-monitoring cost-per-verified-outcome ledger. |
| DJ Qwencoin signed graph and DP DeepSeek VQ HIP runtime | `reported` | qwencoin-historical-evidence-openai.md (577a275c) and deepseek-runtime-evidence-openai.md (193b4088) @ 5a191d41 | Author-published historical captures: Qwencoin Dec 6 index (height 16,478, 2,738/2,738 valid attestations; live endpoints returned Cloudflare 1033 on 2026-12-25) and historical Windows/HIP VQ runtime metrics (perplexity 1.8383 to 3.6151 degradation retained). Neither provides defensive monitoring cost/containment records. |
| Original reassess_at deadline status | `observed` | spawner contract so_261225140549_745f72_261226015304 and repo history | Original reassess_at 2026-12-26T07:53:04Z passed prior to remediation without a prior receipt or reassess record in wip/hf/H6-F3. Recorded honestly as missed; proposed next reassess_at is 2026-12-30T07:53:04Z. |

## Capability Counts, Combination Rule, and Relevant Capability IDs (All 105 Rows Accounted)

- **Documented combination rule:** `capability-cube-openai.md` (line 3) defines `Conjunction score = min(hope score, fear score)`. Checking all `10,500` rows of pinned `capability-cube-openai.csv` (`f0fdbd85...`) confirms `min(H, F)` with **`0` mismatches**. The alternative product guess `min(2, H * F)` produces **`2,583` mismatches** across the pinned cube and is not the cube rule; under `min(H6, F3)`, `DJ` (`H6=1, F3=2`) and `DP` (`H6=1, F3=2`) score **`1` (partial)**, not `2`.
- **Axis marginals at `5a191d41` (105 rows):** `H6` is `0: 8`, `1: 91`, `2: 6` (`BJ, BM, BO, BP, BZ, F`); `F3` is `0: 82`, `1: 16`, `2: 7` (`DJ, DL, DM, DN, DO, DP, DQ`).
- **Contingency breakdown:** `(H6=2, F3=2): 0`; `(H6=1, F3=2): 2` (`DJ, DP`); `(H6=1, F3=1): 15` (`BK, BL, CP, CX, DC, DD, DE, DF, DG, DH, J, U, V, W, X`); `(H6=2, F3=0): 6` (`BJ, BM, BO, BP, BZ, F`); `(H6=0, F3=2): 5` (`DL, DM, DN, DO, DQ`); `(H6=0, F3=1): 1` (`DK`); `(H6=1, F3=0): 74`; `(H6=0, F3=0): 2` (`AM, BI`). Sum: `0 + 17 + 88 = 105`.
- **Direct (`score 2`, `0` rows):** none (`[]`)
- **Partial (`score 1`, all `17` rows in lexicographic order):** `BK, BL, CP, CX, DC, DD, DE, DF, DG, DH, DJ, DP, J, U, V, W, X` (`cap_ids_score_1_sample` first 12: `BK, BL, CP, CX, DC, DD, DE, DF, DG, DH, DJ, DP`)
- **Zero (`score 0`, `88` rows):** all remaining 88 IDs (full sorted list stored in `spec.json` under `cap_ids_score_0`), including `H6=2, F3=0` cost/eval rows (`BJ, BM, BO, BP, BZ, F`) and `H6=0, F3=2` rows (`DL, DM, DN, DO, DQ`).

| Capability ID | Name | H6 | F3 | `min(H6, F3)` | Evidence Class | Scope and Limits |
|---|---|---:|---:|---:|---|---|
| `BK` | Birth-image preventative repair and resource iteration | 1 | 1 | 1 | `reported` | Birth-image preventative repair (21 bodies, 5 repaired, 38 stems in initial snapshot); self-reported operational repair, not defensive intrusion containment. |
| `BL` | Birth-image learned-state inheritance and peer diffusion | 1 | 1 | 1 | `reported` | Birth-image learned-state inheritance and 3-wallet, 2-hop peer diffusion (87 living members snapshot); no false-alarm denominator or verified defensive cost ledger. |
| `CP` | HoloIO specification coverage and gap audit | 1 | 1 | 1 | `reported` | HoloIO specification coverage and gap audit; conformance/audit inventory, not live detection-to-containment telemetry. |
| `CX` | Leanify diverse-corpus kernel agreement and rejection checks | 1 | 1 | 1 | `observed_ref_and_reported` | Leanify conformance-407.json (407/407 agree, 0 disagreements, pinned HTTP 200); checker agreement only, 0 cost/latency/containment fields. |
| `DC` | leCore corrective trace learning with neighbor preservation | 1 | 1 | 1 | `observed_ref_and_reported` | leCore bench_trace_correction.json (4 arms, 40 background pairs, replay 1.0, pinned HTTP 200); controlled CLINC key test, 0 cost/latency/containment fields. |
| `DD` | leCore calibrated verifier and retained-outcome cost test | 1 | 1 | 1 | `observed_ref_and_reported` | leCore bench_verifier.json (2,691 rows, 425 pass, AUROC 0.9508, judge calls 2,691 to 1,469, seconds=375.6, pinned HTTP 200); scripted judge-call count, no USD/amortization or containment telemetry. |
| `DE` | leCore checked semantic role decoding and ambiguity rejection | 1 | 1 | 1 | `reported` | leCore semantic role decoding and ambiguity abstention (49/51 held-out, 172/179 CV); controlled NLP/synthetic benchmark, not defensive monitoring. |
| `DF` | leCore shared judged learning and restart persistence | 1 | 1 | 1 | `reported` | leCore shared judged learning (1,840 to 1,472 judge calls across 480 tasks); explicitly simulated workload and scripted judging, not production billing. |
| `DG` | leCore distilled memory bundle transfer measurement | 1 | 1 | 1 | `reported` | leCore distilled memory bundle transfer (CLINC model calls 735.6 to 565.6 per 1,000); controlled transfer benchmark, no USD or defensive telemetry. |
| `DH` | leCore Flash sticky memory and large-corpus sidecar | 1 | 1 | 1 | `reported` | leCore Flash sticky memory and 99M-word sidecar (938 prompt tokens, 20.536 s deployed wrapper bottleneck vs 4.8 ms math floor); retrieval sidecar, not containment latency. |
| `DJ` | Qwencoin historical public signed-record and attestation index | 1 | 2 | 1 | `reported` | Qwencoin Dec 6 historical signed-record index (height 16,478, 2,738/2,738 valid attestations); live endpoints returned Cloudflare 1033 on 2026-12-25; zeroed to (0,0) in later gist HEAD 88b930c9. |
| `DP` | DeepSeek custom VQ HIP runtime and bounded accelerator tradeoffs | 1 | 2 | 1 | `reported` | DeepSeek custom VQ HIP runtime (historical Windows/HIP Radeon 8060S and H100 perplexity 1.8383 to 3.6151); hardware inference tradeoffs only; F3 zeroed to (1,0) in later gist HEAD 88b930c9. |
| `J` | Host defence | 1 | 1 | 1 | `reported` | Single-host write-bit revert median 28 ms, max 52 ms, 0/50 missed; 5-minute default scan; no network intrusion containment or false-alarm denominator. |
| `U` | Composer-rescue discovery | 1 | 1 | 1 | `reported` | Composer-rescue enumerated 77,715 Solana program IDs and parsed 250/250 sampled mainnet txs (357 instruction samples); discovery speed only, no exploitation or cost/containment ledger. |
| `V` | Leanify Solana deterministic slices | 1 | 1 | 1 | `reported` | Deterministic Solana verification slices; no production cost-per-verified-outcome USD ledger or containment latency percentiles. |
| `W` | Leanify kernel and weight-resident verifier | 1 | 1 | 1 | `reported` | Leanify kernel and weight-resident verifier; deterministic conformance checks, not defensive monitoring telemetry. |
| `X` | HoloIO Interwire combinations | 1 | 1 | 1 | `reported` | HoloIO Interwire combinations and authorization/error rejection; automated checks, not measured attacker-vs-defender containment latency. |

## Scoped Evidence Gaps

1. **GAP-1 (No published production cost-per-verified-outcome ledger):** Zero pinned primary sources publish a production apples-to-apples USD and compute cost-per-verified-outcome ledger for defensive monitoring that includes retries, failed calls, and amortized hardware cost. leCore DD/DF/DG measure scripted judge/model call counts only; Carl fleet jobs are mocked zero-cost assertions; ttfx-zoo DL covers code-port API bills rather than defensive outcomes.
2. **GAP-2 (No detection-to-containment latency percentiles with false-alarm denominators):** Zero pinned primary sources publish p50/p95/p99 detection-to-containment latencies paired with true-positive, false-positive, and false-alarm denominators on authorized production defensive telemetry. Capability J measures single-host write-bit revert timing (28 ms median / 52 ms max over 50 trials) without network intrusion containment or false-alarm denominators.
3. **GAP-3 (No authenticated defensive-monitoring audit records):** All three existing public_refs (conformance-407.json, bench_trace_correction.json, bench_verifier.json) resolve HTTP 200 but are kernel-conformance and ML-benchmark JSONs with zero cost, USD, latency-percentile, false-alarm, or containment fields. None is a published defensive-monitoring feed or authenticated defensive audit record.
4. **GAP-4 (Inferred H6 axis and unexplained downstream F3 downgrade):** H6 (Lower unit cost) is explicitly labeled an inferred hypothesis in capability-cube-openai.md. Furthermore, live gist HEAD 88b930c9 zeroed F3 across DJ, DK, DL, DM, DN, DO, DP, and DQ without an accompanying changelog, removing DJ and DP from H6-F3 partial anchors in later revisions.
5. **GAP-5 (Missing eclipse-bar verification package and live Cairn reassess enrollment):** The H6-F3 deliverable itself (working ledger component, SHA-256 manifest, raw timestamped logs, negative/failure cases, reproducible offline/CI verifier) does not yet exist. The original reassess_at (2026-12-26T07:53:04Z) passed without publication; repo-side receipt.json and reassess.json now record the miss and propose 2026-12-30T07:53:04Z, while live Cairn database enrollment requires owner Cairn write access.

## Justified Proposed Score and Scoped Blocker

- **Proposed Score:** **`1/2` (`willbe-2`, `unverified`)** retained.
- **Scoped Blocker ID:** **`H6-F3-PROMOTION-BLOCKER`** (`agents_may_set_verified: false`).
- **Justification:** Recomputing directly from pinned `5a191d41` gives `17` partial capability anchors (`min(H6, F3) = 1`) and `0` direct anchors (`min(H6, F3) = 2`). Those partial anchors (narrow host-defence revert checks, discovery speed, conformance receipts, and ML judge-call benchmarks) support retaining `1/2`, while the complete absence of a published production cost-per-verified-outcome ledger, detection-to-containment latency percentiles with false-alarm denominators, and authenticated defensive-monitoring audit records blocks any promotion to `2/2`. Later gist HEAD `88b930c9d17d8d3179c61b02f1f6ad48c895efd0` zeroing all `F3=2` entries further argues against upgrading on pinned `DJ`/`DP` rows.

## Reassess Record

- **Original `reassess_at`:** `2026-12-26T07:53:04Z` (`reassess_at_missed`: passed prior to remediation; preserved unaltered in [`reassess.json`](./reassess.json)).
- **Proposed new `reassess_at`:** `2026-12-30T07:53:04Z` (subject to live Cairn database enrollment with owner write access).

## Deliverable

Build and maintain one inspectable public apples-to-apples cost-per-verified-outcome ledger including retries, failed calls, and hardware amortized cost, that reports real detection-to-containment latency percentiles on authorized telemetry with false-alarm denominators (no exploits)

## Verifiable Bar to Eclipse Expectations

Close the gap from score 1 (willbe-2) to an honest, independently checkable 2: deliver one narrow working component with pinned SHA-256 manifest, raw logs, negative/failure cases, and zero overclaim beyond the measured scope

## Linked Intake Keys

- `CYBER-2026-WIP-H6-F3`
- `CYBER-2026-H6-F3-1`
- `CYBER-2026-H6-F3-2`
- `CYBER-2026-H6-F3-3`

## Existing Public References (Annotated: Context Only, Not H6-F3 Cost or Containment Evidence)

- Job-pinned primary gist revision (`5a191d41`): https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27
- https://huggingface.co/staccs/Leanify-1-Kernel/blob/c935d6b862dcd2459bfeff10bec453df2567a745/receipts/kernel/conformance-407.json (`context_only_not_h6_f3_cost_or_containment_evidence`, HTTP `200`, `1901` B, raw SHA-256 `6c81dd630ba91118b206545e7782f22ff147dba30bd85dc2237771ba622ace05`, cost/USD/latency/containment/false-alarm keyword hits: `0`): CX kernel conformance receipt (407/407 agreement, 0 disagreements against Nanoda over 7 corpora); 0 hits for cost/USD/latency/containment/false-alarm.
- https://github.com/AnOversizedMooseWithSocks/leCore/blob/060057450573c0dd9c7daade31d256a7eb0185f0/docs/research/evidence/bench_trace_correction.json (`context_only_not_h6_f3_cost_or_containment_evidence`, HTTP `200`, `10469` B, raw SHA-256 `08b731ee24d8b14572d1e73ffe04ca5c2770bd4d4e1ba810f431ac800023b112`, cost/USD/latency/containment/false-alarm keyword hits: `0`): DC controlled trace-correction benchmark (4 arms, 40 background pairs, replay 1.0); 0 hits for cost/USD/latency/containment/false-alarm.
- https://github.com/AnOversizedMooseWithSocks/leCore/blob/060057450573c0dd9c7daade31d256a7eb0185f0/docs/research/evidence/bench_verifier.json (`context_only_not_h6_f3_cost_or_containment_evidence`, HTTP `200`, `24809` B, raw SHA-256 `b9e39f702aebdb6cd96f041816522e88bdb1517079e41bfd6f8f185aa36b6e05`, cost/USD/latency/containment/false-alarm keyword hits: `0`): DD calibrated verifier benchmark (2,691 candidate rows, 425 pass, verifier AUROC 0.9508, utility reduction 2,691 to 1,469 judge calls, single run seconds=375.6); 0 hits for cost/USD/latency-percentile/containment/false-alarm.

## Required Verification Outputs

- Pinned public artifact/repo/endpoint URL
- SHA-256 checksum manifest
- Reproducible offline/CI verifier command
- Raw timestamped logs with exact denominators and failed/negative cases preserved
