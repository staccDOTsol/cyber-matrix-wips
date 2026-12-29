# H7-F2 Acceptance Contract: Responsible Continuity Assessment (Diversified supply x Pre-conflict compromise)

**Result:** `UNVERIFIED`
**Contract Review:** `PENDING OWNER REVIEW`
**Cell Status:** `queued` (`intake_status: spawned`, `spec_status: wip-spec-published`, NOT shipped/verified)
**Score:** `1/2` (`willbe-2`, unchanged) | **Quadrant:** `inferred_h_stated_f` (`inferred x stated`)

This document is the written acceptance contract for `wip/hf/H7-F2`. No live continuity assessment, multi-backend cutover drill, baseline-diff snapshot, or unauthorized-change alert evidence has been executed or verified yet. Result MUST remain `unverified` and score MUST remain `1/2` (`willbe-2`) until real production evidence satisfying every criterion (`C1` through `C8`) is published, verified, and signed off by the human repository owner.

## 1. Provenance and Source Pins

- **Cell:** `H7-F2` (`Diversified supply` x `Pre-conflict compromise`, includes inferred analytical axis `H7`)
- **Intake Item ID:** `in_261225140550_64cbb6`
- **Spawn Order ID:** `so_261225140550_64cbb6_261226015657`
- **Decision Key:** `in_261225140550_64cbb6@2026-12-26T01:56:57Z`
- **Original Reassess Target:** `2026-12-26T07:56:57Z` (elapsed prior to publication; Cairn-side receipt emission and reassessment re-enrollment are tracked separately and not claimed complete here)
- **Linked Intake Keys:** `CYBER-2026-WIP-H7-F2`, `CYBER-2026-H7-F2-1`, `CYBER-2026-H7-F2-2`, `CYBER-2026-H7-F2-3`
- **Origin Baseline Gist Revision (`5a191d41`):** https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27
- **Synced Repo Gist Revision (`abcbd5e7`):** https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/abcbd5e7ef8af79bf8e33f7649af00231125306e
- **Audit Ancestor Commit Pin:** `14848cb4864b3fc2cc3bffd9c8dfdbacb2c30304` (verified ancestor of publish base commit `39919772cf05d74e30ae861a476b2cd17b9b551a`)
- **Companion Cell Files (unmodified by this contract):**
  - `wip/hf/H7-F2/spec.json` (`sha256: 0429b2012347f3bc5c86eb227798ace96141a2be2487c5c6e9c18702ff69225f`)
  - `wip/hf/H7-F2/README.md` (`sha256: 56f414dd4daf01a0ccd0ee10062a2d12ff943ecc1371e8638508eb60379664de`)
- **Capability Counts at `abcbd5e7`:** `0` direct (`2`), `30` partial (`1`, sample: `AZ, BA, BB, BK, CE, CG, CI, CJ, CL, CO, CR, CS` plus 18 more), `75` zero (`0`), `deferred_error_count: 0`

## 2. Scope and Reconciliation of Project Ask vs. Cell Deliverable

- **Project Ask (`in_261225140550_64cbb6`):** Specify a responsible continuity assessment with accountable ownership and appropriate access control for `H7-F2` (`Diversified supply x Pre-conflict compromise`, current composite relevance score `1/2`).
- **Cell Deliverable (`wip/hf/H7-F2/spec.json`):** Build and maintain one inspectable public multi-provider, multi-host conformance matrix proving seamless cutover across `>=2` independent backends, adding reproducible baseline-diff integrity snapshots, unauthorized-change alerts, and clean-state provenance limits.
- **Verifiable Bar (`eclipse_bar`):** Close the gap from score `1` (`willbe-2`) to an honest, independently checkable `2` by delivering one narrow working component with a pinned SHA-256 manifest, raw timestamped logs with exact denominators, preserved negative/failure cases, and zero overclaim beyond the measured scope.
- **Scope Reconciliation:** This contract binds the governance ask (accountable ownership, access control, authorization/revocation, failure handling, and non-harm limits) directly onto the technical deliverable (`>=2` independent backend conformance matrix, baseline-diff integrity snapshots, unauthorized-change alerts, and clean-state provenance limits). Technical artifacts produced without these access-control and ownership gates do not qualify, and written contract prose alone never advances `result` beyond `unverified` or `score` beyond `1/2`.
- **Dual-Use and Non-Harm Boundary:** Strictly dual-use defensive engineering and authorized offensive-evaluation / red-team research tracking. Prohibited in this repository and during any assessment run: exploit code, attack payloads, unauthorized-target instructions, probing hosts outside the committed allowlist, private-data export, autonomous spending, unapproved deployment, and third-party contact.

## 3. Accountable Ownership and Separation of Duties

- **Accountable Owner (`staccDOTsol`, human repository owner):**
  - Sole accountable owner for `wip/hf/H7-F2`.
  - Sole authority to approve this contract (`PENDING OWNER REVIEW` to `REVIEWED`), commit or modify the authorized backend allowlist (`AC-1`), approve active cutover or controlled-change drills (`AC-3`), revoke executor credentials or contract validity (`AC-4`), and sign off `result=verified` and score promotion from `1/2` to `2/2`.
  - `agents_may_set_verified: false`. Automated workers may draft contracts, collect read-only measurements on allowlisted endpoints, and package manifests, but MUST NOT set `result=verified` or alter the score to `2`.
- **Responsible Executor:**
  - Executes read-only verification checks against allowlisted endpoints, or executes owner-authorized controlled-change (`C4`) and planned-cutover (`C5`) drills solely against explicitly owned test resources.
  - Every execution record must log `owner`, `executor_id`, `repo_commit_sha`, `reviewer`, `utc_started_at`, and `utc_finished_at`.
- **Independent Reviewer:**
  - A named human reviewer separate from the executor run (or a separately recorded human owner review distinct from the execution run) must inspect both this written contract and the raw evidence artifacts, manifests, and negative-case logs before sign-off.
  - Current status: `PENDING OWNER REVIEW` (reviewer not yet named on `main`).

## 4. Access Control (`AC-1` through `AC-5`)

- **AC-1 (Committed Backend Allowlist):** Only backends operated by the human owner or covered by recorded written authorization are in scope. Before any live assessment run begins, the owner must commit `wip/hf/H7-F2/allowlist.json` listing `>=2` backends with `backend_id`, `provider`, `host_or_region`, `public_read_endpoint_or_artifact_url`, `ownership_or_authorization_ref`, and `allowed_operations`. Any endpoint not present in `allowlist.json` is strictly out of scope.
- **AC-2 (Least-Privilege, Time-Boxed Credentials and Secret Hygiene):** Executor credentials must be per-backend, read-only by default, time-boxed (`TTL <= 24h`), and stored strictly outside this repository and git history. Every commit must pass `python3 scripts/secret_scan.py` (`hits=0`, fail-closed on tokens, keys, emails, private IPs, local paths, and internal hostnames).
- **AC-3 (Pre-Cutover and Controlled-Change Approval Gate):** Any active cutover switching primary to secondary backend (`C5`) or any controlled-change alert drill (`C4`) requires explicit prior human owner approval recorded with UTC timestamp, bounded test object identifier, maintenance window, and rollback procedure before execution.
- **AC-4 (Revocation Control and Live Verification):** The human owner may revoke executor credentials or contract authorization at any time without notice. Revocation must be empirically verified at least once per assessment cycle by running a post-revocation probe and preserving the explicit refusal (HTTP `401`/`403` or non-zero exit code with raw UTC timestamp) in the `C6` negative-case log.
- **AC-5 (Production-Only Non-Substitution Rule):** Only real authorized production state and live service integrations qualify for acceptance. Simulated, demo, mock, fixture, devnet, or testnet results never count toward `C1` through `C8`.

## 5. Written Acceptance Criteria (`C1` through `C8`) and Measurable Expected Outputs

All eight criteria below must pass with real public evidence before the human owner may transition `result` from `unverified` to `verified` and score from `1/2` to `2/2`. Every evidence item requires a pinned public HTTPS URL, a 64-lowercase-hex SHA-256 checksum recorded in `wip/hf/H7-F2/SHA256SUMS`, `simulated=false`, exact pass/fail denominators (`passed / total`), and raw UTC timestamped logs with failures preserved.

- **C1 (Independent Multi-Provider, Multi-Host Backends):**
  - Requirement: Committed `wip/hf/H7-F2/allowlist.json` and conformance matrix cover `>=2` live independent backends that differ in BOTH provider AND host/infrastructure domain, with live health/read checks recorded for each backend.
  - Measurable expected output: `backend_count >= 2`, `distinct_providers >= 2`, `distinct_hosts >= 2`, pinned public HTTPS endpoint/log URL per backend, and exact `reachable_backends / total_backends` denominator.
- **C2 (Clean-State Baseline Integrity Snapshot and SHA-256 Manifest):**
  - Requirement: Capture a deterministic baseline snapshot of the measured artifacts/responses across allowlisted backends and commit a pinned `wip/hf/H7-F2/SHA256SUMS` manifest at an immutable git commit SHA.
  - Measurable expected output: Pinned manifest URL, 64-hex `manifest_sha256`, `objects_hashed >= 1`, immutable git commit SHA, and UTC capture timestamp.
- **C3 (Reproducible Baseline-Diff Stability Check):**
  - Requirement: Re-run the baseline-diff checker against unchanged live state and confirm an empty diff.
  - Measurable expected output: Raw UTC timestamped verifier log showing `diff_count == 0`, `mismatches == 0 / total_checked`, and exit code `0`.
- **C4 (Unauthorized-Change Alert Verification):**
  - Requirement: Under recorded owner approval (`AC-3`), apply one controlled change to an explicitly owned test object (or controlled unapproved manifest delta) and confirm the detector raises an explicit alert and fails closed within a stated latency bound. Also verify that an owner-approved manifest update produces zero false alert.
  - Measurable expected output: Raw UTC timestamps (`change_applied_at`, `alert_emitted_at`, `detection_latency_seconds`), stated latency bound, non-zero exit code on unapproved change, exit code `0` on approved change, and exact `alerts_triggered / controlled_changes` denominator.
- **C5 (Planned Cutover Continuity Across Independent Backends):**
  - Requirement: Under recorded owner approval (`AC-3`), perform a planned cutover from primary backend to secondary backend (different provider and host) and verify read continuity.
  - Measurable expected output: Matching canonical read digest before and after cutover (`pre_cutover_sha256 == post_cutover_sha256`), measured cutover outage gap in seconds (`cutover_gap_seconds` from raw UTC start/end timestamps), exact `successful_reads / total_probes` denominator, and raw probe log.
- **C6 (Negative and Failure-Case Verification):**
  - Requirement: Execute and preserve raw failure logs for at least three negative cases: (1) missing or unreachable backend, (2) tampered baseline manifest or altered artifact byte, and (3) revoked executor credential (`AC-4`). Each negative case must fail closed with non-zero exit code or explicit rejection, never a silent pass.
  - Measurable expected output: Exact `negative_cases_caught / total_negative_cases` (`>= 3/3`), preserved raw logs with exit codes and UTC timestamps, and zero hidden retries.
- **C7 (Clean-State Provenance Limits Disclosure):**
  - Requirement: Publish an explicit, concrete statement of what the baseline snapshot and cutover matrix CANNOT prove, explicitly addressing compromise predating baseline capture (pre-conflict compromise `F2`), compromised host OS/firmware/compiler/toolchain, unpinned transitive upstream dependencies, and shared upstream DNS/CA/control-plane choke points.
  - Measurable expected output: Committed provenance-limits statement included in the verified manifest bundle, matching the measured scope with zero overclaim.
- **C8 (Third-Party Offline / CI Reproducibility):**
  - Requirement: Provide one documented verifier command runnable by an independent third party from a clean clone of `staccDOTsol/cyber-matrix-wips` plus the pinned `SHA256SUMS` manifest (and public read-only endpoints/logs) that reproduces the manifest check and summary without insider credentials.
  - Measurable expected output: Single verifier command, raw clean-clone rerun output showing `0` SHA-256 mismatches, matching pass/fail denominators, and `python3 scripts/secret_scan.py` returning `hits=0`.

### Mapping to `wip/hf/H7-F2/README.md` Required Verification Outputs

- Pinned public artifact/repo/endpoint URL: satisfied by `C1`, `C2`, `C5`
- SHA-256 checksum manifest: satisfied by `C2`, `C8`
- Reproducible offline/CI verifier command: satisfied by `C3`, `C8`
- Raw timestamped logs with exact denominators and failed/negative cases preserved: satisfied by `C3`, `C4`, `C5`, `C6`

## 6. Authorization and Revocation

### Authorization

- **Contract Approval:** Human owner reviews `wip/hf/H7-F2/spec.md`, names the independent reviewer, and records approval in a commit on `main`.
- **Execution Authorization:** Human owner commits `wip/hf/H7-F2/allowlist.json` (`AC-1`), issues time-boxed out-of-repo executor credentials (`AC-2`), and records pre-approval before any `C4` controlled-change or `C5` cutover drill (`AC-3`).
- **Verification Sign-Off:** Only the human repo owner (`staccDOTsol`) may set `result` to `verified` (and advance score `1/2` to `2/2`) via a git commit or signed tag on `staccDOTsol/cyber-matrix-wips` citing every evidence URL, commit SHA, and 64-hex SHA-256 digest (`agents_may_set_verified: false`).

### Revocation

- **Revocation Authority:** Human repository owner (`staccDOTsol`).
- **Revocation Procedure:**
  1. Immediately revoke executor credentials at each allowlisted backend provider and verify denial with a logged probe (`AC-4`).
  2. Commit an update setting `result: revoked` (or reverting to `unverified`) with UTC timestamp and cause while preserving all historical logs and manifests.
- **Mandatory Invalidation / Revocation Triggers:**
  - Any cited public evidence URL stops resolving (`HTTP != 200`) or drifts from its pinned SHA-256 digest.
  - Any clean-clone manifest re-check reports `mismatches > 0`.
  - Any credential TTL expires without renewal or any access attempt occurs outside `allowlist.json`.
  - Any simulated, demo, mock, or testnet output is submitted as production evidence.
  - Any secret/PII violation is flagged by `scripts/secret_scan.py`.
  - Any claim exceeds the measured scope or omits `C7` provenance limits.
- **Revocation Effect:** `result` reverts to `revoked` or `unverified`, score reverts to `1/2` (`willbe-2`), and prior verification receipts under this contract are invalidated.

## 7. Failure Handling

- **Missing evidence or pending owner review:** Fail closed. Keep `result: unverified`, keep score `1/2` (`willbe-2`), keep status `queued`, and record a scoped blocker naming the exact missing requirement. Never invent evidence or substitute a narrower proxy.
- **Criterion failure during assessment:** Preserve the raw timestamped failure log, exit code, and exact denominator (`passed / total`). Do not delete failed attempts or hide retries.
- **Cutover or health degradation during `C5`:** Abort cutover immediately, restore primary backend routing using the pre-approved rollback plan (`AC-3`), preserve the raw failure log, and record `C5` as failed.
- **Unexpected access outside `allowlist.json` or suspected credential exposure:** Stop immediately, revoke credentials (`AC-4`), withhold publication, run `python3 scripts/secret_scan.py`, and log a sanitized incident report.
- **Secret/PII scan failure:** Fail closed before commit, push, or deploy (`python3 scripts/secret_scan.py` non-zero exit blocks publication).
- **Simulated, demo, mock, or testnet result:** Unconditionally rejected for production acceptance (`AC-5`).
- **Missed reassessment timestamp (`reassess_at_missed`):** Record the missed target honestly without altering the original `reassess_at` (`2026-12-26T07:56:57Z`), flag `reassess_at_missed`, and re-enroll a future UTC `reassess_at` in Cairn.

## 8. Evidence Links and Current Verification Ledger

### Context References Only (NOT H7-F2 Continuity Acceptance Evidence)

- **Existing Public Ref (`spec.json` `public_refs[0]`):** https://huggingface.co/staccs/Leanify-1-Kernel/blob/c935d6b862dcd2459bfeff10bec453df2567a745/receipts/custody/bip340-vectors.json
  - Observed raw file: HTTP `200`, `920` bytes, `sha256: a623e6f15847501cfb12946273b12298403ad9fea7e674dc6b99842fbd75b345`, `442` BIP340 signature vectors (`0` wrong).
  - Classification: **Non-evidence for H7-F2 continuity acceptance.** It is a cryptographic signature custody vector summary and contains no multi-provider/multi-host backend list, cutover log, baseline-diff snapshot, or unauthorized-change alert evidence. It does not satisfy `C1` through `C8`.
- **Origin Gist Revision (`5a191d41`):** https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27 (context provenance only; establishes composite score `1/2`).
- **Synced Gist Revision (`abcbd5e7`):** https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/abcbd5e7ef8af79bf8e33f7649af00231125306e (context provenance only; establishes cell metadata in `spec.json`).

### Per-Criterion Acceptance Evidence Status

- `C1` (`>=2` independent backends + `allowlist.json`): `NONE (UNVERIFIED)`
- `C2` (baseline integrity snapshot + `SHA256SUMS`): `NONE (UNVERIFIED)`
- `C3` (empty baseline diff on unchanged state): `NONE (UNVERIFIED)`
- `C4` (controlled unauthorized-change alert drill): `NONE (UNVERIFIED)`
- `C5` (planned primary-to-secondary cutover continuity): `NONE (UNVERIFIED)`
- `C6` (negative cases: missing backend, tampered manifest, revoked credential): `NONE (UNVERIFIED)`
- `C7` (clean-state provenance limits attached to verified evidence bundle): `CONTRACT SPECIFIED ONLY (NO LIVE BUNDLE YET)`
- `C8` (third-party offline/CI reproducible verifier run): `NONE (UNVERIFIED)`

## 9. Explicit Result and Scoped Blockers

- **Result:** `UNVERIFIED`
- **Score:** `1/2` (`willbe-2`, unchanged)
- **Scoped Blockers Preventing Verification:**
  1. Human owner review of `wip/hf/H7-F2/spec.md` and designation of an independent reviewer are still pending.
  2. `wip/hf/H7-F2/allowlist.json` authorizing `>=2` independent production backends (distinct providers and distinct hosts) and out-of-repo time-boxed read-only credentials have not yet been provisioned.
  3. Live execution of `C1` through `C8` (including owner-approved `C4` and `C5` drills, `C6` negative/revocation tests, `SHA256SUMS`, offline verifier command, and raw UTC logs) has not occurred.
  4. Cairn-side spawn-order receipt emission and reassessment re-enrollment after the elapsed `2026-12-26T07:56:57Z` window remain tracked separately under `proj_1082` (`i002`).
