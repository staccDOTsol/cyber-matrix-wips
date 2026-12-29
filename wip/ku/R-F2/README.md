# KU R-F2: Pinky multi-device interface x Pre-conflict compromise

**Status:** `gap_audit_anchor_published_unverified` (intake: `spawned`, anchor: `0->1 public gap-audit anchor`, Result: `unverified`, NOT score `2/2`)  
**Matrix Score:** `0/2` (`gap-0`, unchanged in upstream gist) | **Axis:** `F2` (`fear`, Pre-conflict compromise)  
**Pinned Gist Origin Revision:** [`43247b0cc166738481a02245e4c1250d9262ce0c`](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/43247b0cc166738481a02245e4c1250d9262ce0c) (`43` files, `2026-12-26T01:31:24Z`)  
**Gist Sync Revision:** [`abcbd5e7ef8af79bf8e33f7649af00231125306e`](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/abcbd5e7ef8af79bf8e33f7649af00231125306e) (`57` files, row R unchanged, `F2=0`)  
**Live Gist HEAD Checked (2026-12-29 UTC):** [`88b930c9d17d8d3179c61b02f1f6ad48c895efd0`](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/88b930c9d17d8d3179c61b02f1f6ad48c895efd0) (`60` files, row R unchanged, `F2=0`)  
**Evidence Note:** First sanitized public gap-audit anchor for KU cell R-F2 (`0->1` public anchor only, NOT a score `2` claim and NOT proof of deployed Pinky integrity capability).

## Scope and Exact R-F2 Boundary

Dual-use defensive and authorized offensive-evaluation / red-team research tracking. No exploit code, attack payloads, unauthorized-target instructions, private-data export, or autonomous spending are published in this directory.

Cell `R-F2` (`Pinky multi-device interface x Pre-conflict compromise`) is strictly bounded to **defensive integrity only**: detecting unauthorized modification to the Pinky multi-device interface stack before any conflict occurs. Specifically:

1. **Baseline-diff integrity snapshots:** cryptographic SHA-256 baseline manifests of shipped Pinky interface artifacts (app build, configuration, model and adapter IDs) per device class, diffed reproducibly against live device state.
2. **Unauthorized-change alerts:** reproducible alert paths that fire on unexpected artifact modification within a stated detection latency bound, recorded with raw timestamped logs and exact denominators.
3. **Clean-state provenance limits:** explicit written boundaries stating what a matching hash does NOT prove (for example, firmware or baseband below the application layer, OS/runtime trust base compromise prior to baseline capture, or upstream model-weight supply-chain integrity).

Out of scope: compromise techniques, exploitation, offensive payloads, and claims about unauthorized or third-party devices.

## Published Artifacts in This Directory

- [`GAP_AUDIT_R-F2.md`](./GAP_AUDIT_R-F2.md): verbatim sanitized gap-audit report from f001 (`sha256=4f65053fdc0647f895003eee98203a61b7ed684f300b53b71fd41ca7462b04b7`).
- [`verify_rf2.sh`](./verify_rf2.sh): verbatim reproducible gap-state verifier script (`sha256=3a2b202e92d1863e475ab30849011d42a4eaf46e7a3d013e3aca67e06e88b9b2`).
- [`verify_rf2.log`](./verify_rf2.log): verbatim raw timestamped verifier output (`2026-12-26T09:38:04Z` to `2026-12-26T09:38:05Z`, `8/8 checks match recorded gap state`, `sha256=913886931def054975621a07d4b2c78e60a73d0fcfc9eafc1f37cfc81c19c493`).
- [`SHA256SUMS.f001`](./SHA256SUMS.f001): verbatim 3-file f001 checksum manifest (`sha256=fb27bf887ce72ce848455ea66ca3c5486cd0fda2672f5f6a1b03143a8ee08822`).
- [`verify_rf2_bundle.py`](./verify_rf2_bundle.py): offline, tampered-artifact negative self-test, and online bundle verifier.
- [`SHA256SUMS`](./SHA256SUMS): full 10-file SHA-256 manifest covering every published artifact in `wip/ku/R-F2/`.
- [`spec.json`](./spec.json), [`acceptance.json`](./acceptance.json), [`receipt.json`](./receipt.json), [`reassess.json`](./reassess.json): machine-readable cell specification, acceptance contract, receipt, and reassessment records.

## Sanitization Record

- Inspected every f001 artifact locally before publication and verified SHA-256 digests against the recorded f001 hashes.
- Excluded the raw sealed-worker execution transcript (`arrow-20261226T093916Z.txt`, locally verified `sha256=adb931a843f6a5bf7cd8c76bffa8a357cfbd17eaa43b4d0844d893f52269a2e3`) from public publication because it contains internal worker hostnames.
- Verified zero secrets, API tokens, device identifiers, private hostnames, RFC1918/tailnet IP addresses, local filesystem paths, or personal data via fail-closed `python3 scripts/secret_scan.py`.

## Measurable Acceptance Criteria

### Truthful 0 -> 1 Public Gap-Audit Anchor (this publication)

1. Pinned public directory published under an owner-authorized repository (`staccDOTsol/cyber-matrix-wips`, `wip/ku/R-F2/`).
2. Exact R-F2 defensive-integrity boundary and measurable promotion criteria stated plainly.
3. Full SHA-256 manifest (`SHA256SUMS` and `SHA256SUMS.f001`) verifiable offline (`10/10` and `3/3`).
4. Reproducible verifier (`verify_rf2.sh` and `verify_rf2_bundle.py`) and raw timestamped logs with exact denominators (`8/8` gap-state checks).
5. Negative and failed cases preserved explicitly with zero overclaim (`score` remains `0/2`, `result` remains `unverified`).

### Full Capability Score 1 (not yet met)

All of the following must hold and receive human owner sign-off (`agents_may_set_verified: false`):

1. Sanitized SHA-256 baseline manifest of every shipped Pinky interface artifact (app build, configuration, model and adapter IDs) per device class published at a commit-pinned public URL.
2. Public verifier reproduces `N/N` matches from the published artifacts with exact `N` stated.
3. At least one deliberately modified Pinky artifact flagged by the verifier, with raw timestamped negative log published.

### Narrow Capability Score 2 (not yet met; NOT claimed here)

All Score 1 criteria, plus:

4. Raw timestamped baseline-diff run log collected on real physical Pinky device(s) with exact device and artifact denominators.
5. Unauthorized-change alert log proving alert firing on a real unauthorized modification within a stated detection latency.
6. Written clean-state provenance limits explicitly documenting blind spots (firmware below app layer, OS/runtime trust base, upstream model-weight supply chain).

### Separate Row-R Baseline Dependency (not part of F2 score)

Pass and publish the sanitized end-to-end physical handset mic/speaker acceptance matrix with raw timestamped logs, exact pass/total denominators, and preserved failures.

### Explicit Gap vs Tier-3 Scale

Tier-3 scale requires continuous, multi-device, third-party-verifiable integrity monitoring across the Pinky device fleet. Today there are `0` published Pinky interface artifacts, `0` real-device baseline-diff logs, and `0` unauthorized-change alert logs; this publication is strictly a `0->1` public gap-audit anchor.

## Reproducible Verifier Commands

Run from the repository root of a clean checkout:

```bash
# 1. Offline SHA-256 manifest checks (10/10 bundle files, 3/3 verbatim f001 files)
(cd wip/ku/R-F2 && shasum -a 256 -c SHA256SUMS && shasum -a 256 -c SHA256SUMS.f001)

# 2. Offline bundle + contract integrity check
python3 -I wip/ku/R-F2/verify_rf2_bundle.py

# 3. Preserved negative tamper test (verifies fail-closed SHA-256 mismatch detection)
python3 -I wip/ku/R-F2/verify_rf2_bundle.py --self-test-negative

# 4. Repo-wide acceptance contract and secret/PII scans
python3 -I scripts/check_acceptance.py wip/ku/R-F2/acceptance.json
python3 scripts/secret_scan.py

# 5. Live 8/8 gap-state check (verbatim f001 verifier; exit 0 = recorded gap unchanged)
bash wip/ku/R-F2/verify_rf2.sh
```

## Raw Timestamped Log Denominators (verbatim `verify_rf2.log`)

```text
2026-12-26T09:38:04Z OK gist_rev_files expected=43 got=43
2026-12-26T09:38:04Z OK gist_rowR_direct0 expected=1 got=1
2026-12-26T09:38:04Z OK gist_rowR_ownerlocal expected=1 got=1
2026-12-26T09:38:04Z OK gh_search_pinky expected=0 got=0
2026-12-26T09:38:05Z OK tree_pinky_paths:holoio expected=0 got=0
2026-12-26T09:38:05Z OK tree_pinky_paths:holoio-userland expected=0 got=0
2026-12-26T09:38:05Z OK tree_pinky_paths:Cairn expected=0 got=0
2026-12-26T09:38:05Z OK tree_pinky_paths:holosol-iaas expected=0 got=0
2026-12-26T09:38:05Z SUMMARY 8/8 checks match recorded gap state
```

## Preserved Negative and Failed Cases

1. **Handset mic/speaker matrix not passed:** Upstream gist row R (`43247b0c`, `abcbd5e7`, and live HEAD `88b930c9`) explicitly states the physical handset was detected/unlocked in a later handoff, but the end-to-end handset mic/speaker acceptance matrix has NOT passed in inspected evidence (component-only; no external or full voice acceptance claim).
2. **Zero Pinky paths in audited public repos:** `holoio`, `holoio-userland`, `Cairn`, and `holosol-iaas` (`main` branch) contain `0` Pinky paths, and GitHub repository search `pinky user:staccDOTsol` returns `total_count=0`. The `8/8` checks in `verify_rf2.log` confirm the recorded gap (absence of public Pinky capability evidence), not a capability pass.
3. **Tampered-artifact fail-closed negative test:** `python3 -I wip/ku/R-F2/verify_rf2_bundle.py --self-test-negative` modifies a temporary copy of `GAP_AUDIT_R-F2.md` and confirms fail-closed SHA-256 mismatch rejection.
4. **Adjacent fleet-health probe is NOT R-F2 proof:** `staccDOTsol/dow-cyber-2026-receipts` commit `4a2c7a49` contains `v2_arrow_fix/receipt_r_pinky_multidevice.json` (an 8-node fleet health probe where `ctrl_services_ok=5/6` and `canonical_primary` returned status `0`). Its own `capability_axes_v2_0123.csv` still records row R `F1=0, F2=0, F3=0`. It supplies neither handset mic/speaker acceptance logs nor F2 baseline-diff/alert receipts.

## Linked Intake Keys and Reassessment

- **Intake key:** `CYBER-2026-KU-R-F2` (`in_261225204223_1b63fc`, `so_261225204223_1b63fc_261226015133`)
- **Reassess status:** Original `reassess_at` `2026-12-26T07:51:33Z` was missed (`reassess_at_missed`). Recorded honestly in [`reassess.json`](./reassess.json) with next reassessment window `2026-12-30T14:00:00Z`.
