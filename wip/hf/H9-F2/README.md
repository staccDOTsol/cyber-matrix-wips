# H9-F2: Accountable delegation x Pre-conflict compromise

**Status:** `source_evidence_mapped_unverified` (intake: `spawned`, spec: `source-evidence-mapped`, Result: `unverified`, NOT promoted to 2/2)  
**Proposed Score:** `1/2` (`willbe-2`, Tier-1 partial; Tier-2 strict outsider bar: `0-1`, promotion blocked) | **Quadrant:** `inferred_h_stated_f` (`inferred x stated`)  
**Pinned Gist Revision:** [`abcbd5e7ef8af79bf8e33f7649af00231125306e`](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/abcbd5e7ef8af79bf8e33f7649af00231125306e) (`2026-12-26T01:31:22Z`)  
**Origin Pin Reconciled:** [`5a191d418c773d339e7044705c4cc1d53765de27`](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27) (`2026-12-25T11:57:40Z`) | **Live Gist HEAD Checked:** [`88b930c9d17d8d3179c61b02f1f6ad48c895efd0`](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/88b930c9d17d8d3179c61b02f1f6ad48c895efd0) (`2026-12-28T21:53:50Z`, CSV byte-identical)  
**`capability-axes-openai.csv` SHA-256:** `e3ee01429fd2917af60987e0c53aa03aab18c1891b19fddf2e9600bc3760dc17` (`0` direct, `34` partial, `71` zero across `105` rows)

## Reassess and Missed Contract Deadlines

- **`[observed]` MISSED original contract `reassess_at`:** `2026-12-26T07:56:57Z` (`spawn_order_id` `so_261225140552_51ff6a_261226015657`). Public H9-F2 mapping landed at commit `b1bf9760` on `2026-12-29T03:09:37Z`, after that deadline.
- **`[observed]` MISSED prior WIP cycle `reassess_at`:** `2026-12-29T06:56:57Z` was past before adversarial UAT f005 at `2026-12-29T10:24:23Z`.
- **`[observed]` On-time Cairn spawner enrollment (not a public-artifact deadline):** receipt `rcpt_423ead5aa320ad50` at `2026-12-26T06:36:56Z`, before `2026-12-26T07:56:57Z`.
- **`[observed]` Next `reassess_at`:** `2027-01-02T12:56:57Z` in `reassess.json`. Per-miss UAT index: [`evidence.md`](./evidence.md) section **7**.

## Artifacts in This Directory

- Full source-evidence mapping (14 pinned primary docs + all 105 CSV rows + 15-row revision delta): [`evidence.md`](./evidence.md)
- Machine-readable specification and pinned manifests: [`spec.json`](./spec.json)
- Cairn and WIP receipt record: [`receipt.json`](./receipt.json)
- Reassess enrollment record: [`reassess.json`](./reassess.json)
- Reproducible verifier (offline + `--online` + `--self-test-negative`): [`verify_h9_f2.py`](./verify_h9_f2.py)
- SHA-256 checksum manifest: [`SHA256SUMS`](./SHA256SUMS)

## Scope

Dual-use defensive and authorized offensive-evaluation / red-team research tracking. No exploit code, attack payloads, unauthorized-target instructions, private-data export, third-party contact, unapproved deployment, or autonomous spending published in this repo.

## Observed vs Reported Summary

- **`[observed]` Pinned Gist & CSV Reconciliation:** Re-derived live from `capability-axes-openai.csv` at canonical pin `abcbd5e7ef8af79bf8e33f7649af00231125306e` (`sha256=e3ee01429fd2917af60987e0c53aa03aab18c1891b19fddf2e9600bc3760dc17`) and confirmed byte-identical at live gist HEAD `88b930c9d17d8d3179c61b02f1f6ad48c895efd0`. Compared to job origin pin `5a191d418c773d339e7044705c4cc1d53765de27` (`sha256=661562e0fc13849f33f2ef6825952ac78f185a9fdaa709ee098270db37c67e89`), `min(H9, F2)` totals stayed `0 / 34 / 71`, but **15 rows changed**: `H9=2` dropped `31 -> 21`, `H9=1` rose `69 -> 80`, `H9=0` moved `5 -> 4`, `H9=2 & F2=1` dropped `12 -> 9` (`CL, CU, DH` downgraded `H9: 2 -> 1`), and `F2=1` churned 4 rows (`DL, DP` exited `1 -> 0`; `DK, DQ` entered `0 -> 1`).
- **`[observed]` Primary Public Docs Pinned (14/14 HTTP 200):** Pinned at exact commit SHAs (or immutable IETF RFC) with UTC retrieval dates and SHA-256 content hashes across delegated workflow authorization (`DOC-GH-OIDC`, `DOC-GH-TOKEN`, `DOC-GH-RUNNERS`, `DOC-RFC-8693`, `DOC-SPIFFE-JWT`) and source-integrity boundaries (`DOC-SLSA-SOURCE`, `DOC-SLSA-THREATS`, `DOC-GH-RULESETS`, `DOC-GH-CODEOWNERS`, `DOC-GH-COMMIT-SIG`, `DOC-GH-ATTEST`, `DOC-SIGSTORE-FULCIO`, `DOC-SIGSTORE-REKOR`, `DOC-INTOTO-V1`). Full table and boundary analysis in [`evidence.md`](./evidence.md).
- **`[observed]` Live Repo Controls on `staccDOTsol/cyber-matrix-wips`:** Zero GitHub rulesets (`[]`), `main` branch unprotected (HTTP 404), no `CODEOWNERS` file, and `.github/workflows/sync-gist.yml` holds workflow-level `contents: write` while fetching unpinned live gist HEAD (last 5 scheduled runs failed).
- **`[observed]` Existing `public_refs` Reclassified:** All three Lean/essay refs resolve HTTP 200 at full 40-char SHAs (`blackrock-audit-lean@b255bada48403b29820a0072630ad15c303ab687`, `cascades-lean@56aac5ea272d392d13fa5daec6773b8dfe140ffc`, `commits-not-compass@f95dc9713821654f2a079eefcf90af29a677a4e8`) and are explicitly classified **`context_only_not_h9_f2_evidence`**.
- **`[reported]` Portfolio Boundary Ceiling:** `H9` is an **`Inferred hypothesis`** (`capability-cube-openai.md:L15`) whose audit sweep remained incomplete (`capability-cube-openai.md:L99`), and `F2` is bounded to post-hoc change detection (`capability-cube-openai.md:L78`). Narrow public primitives (`CE` custody gate, `CG` live manifest gate with `canonical=false`, `J` local permission-revert loop) are first-party self-run receipts, not independently verified delegated workflow authorization or revocation boundaries.

## Capability Anchors (All 105 CSV Rows Accounted)

- Direct (`2`): none (`0` rows)
- Partial (`1`, all `34` IDs in CSV order): A, B, H, J, K, L, O, T, U, V, X, AZ, BA, BB, BK, CE, CG, CI, CJ, CL, CO, CR, CS, CU, DC, DF, DG, DH, DJ, DK, DM, DN, DO, DQ
- Partial (`1`, all `34` IDs in lexicographic order; `spec.json` sample takes first 12): A, AZ, B, BA, BB, BK, CE, CG, CI, CJ, CL, CO, CR, CS, CU, DC, DF, DG, DH, DJ, DK, DM, DN, DO, DQ, H, J, K, L, O, T, U, V, X
- Strongest partial subset (`H9=2` and `F2=1`, `9` rows at `abcbd5e7`): H, T, BK, CE, CG, CO, DC, DF, DG
- Zero (`0`, `71` rows, all `F2=0`): 12 rows at `H9=2`, 55 rows at `H9=1` (incl. exited `DL, DP`), 4 rows at `H9=0` (`E, AA, AD, AM`). Full per-row mapping in [`evidence.md`](./evidence.md).

## Scoped Evidence Gaps and Promotion Blocker

1. **Inferred H9 axis & incomplete sweep:** `H9` is an inferred analytical hypothesis (`capability-cube-openai.md:L15`), and passive/static rows (`H, DC, DF, DG`) remain at `H9=2`.
2. **Post-hoc F2 limit:** Existing checks detect drift after modification (`capability-cube-openai.md:L78`), not preventative pre-conflict producer/runner isolation (`DOC-SLSA-THREATS`, `DOC-GH-RUNNERS`).
3. **Uncomposed baselines & owner-local logs:** `DC, DF, DG` are uncomposed upstream Moose benchmarks; `H, T` lack public raw replay logs.
4. **Missing production deliverable:** No public scoped authorization policy, expiring approval receipt, revocation drill, or fail-closed rejection log exists for H9-F2.
5. **Unprotected tracking repo:** `staccDOTsol/cyber-matrix-wips` lacks rulesets, branch protection, and `CODEOWNERS`.
6. **Promotion Blocker (`H9-F2-PROMOTION-BLOCKER`):** Score remains **`1/2` (`willbe-2`, `unverified`)** until real production authorization/revocation/snapshot artifacts pass independent verification and receive human repo-owner sign-off (`agents_may_set_verified: false`).

## Linked Intake Keys

- `CYBER-2026-WIP-H9-F2`
- `CYBER-2026-H9-F2-1`
- `CYBER-2026-H9-F2-2`
- `CYBER-2026-H9-F2-3`

## Existing Public References (Context Only, Not H9-F2 Evidence)

- https://github.com/staccDOTsol/blackrock-audit-lean/tree/b255bada48403b29820a0072630ad15c303ab687 (`context_only_not_h9_f2_evidence`)
- https://github.com/staccDOTsol/cascades-lean/tree/56aac5ea272d392d13fa5daec6773b8dfe140ffc (`context_only_not_h9_f2_evidence`)
- https://github.com/staccDOTsol/commits-not-compass/tree/f95dc9713821654f2a079eefcf90af29a677a4e8 (`context_only_not_h9_f2_evidence`)

## Deliverable and Verifiable Bar

Build and maintain one inspectable public scoped authorization policy, expiring approval receipt, revocation drill, and fail-closed rejection log, that adds reproducible baseline-diff integrity snapshots, unauthorized-change alerts, and clean-state provenance limits.

Close the gap from score 1 (`willbe-2`) to an honest, independently checkable 2: deliver one narrow working component with pinned SHA-256 manifest, raw logs, negative/failure cases, and zero overclaim beyond the measured scope.

## Reproducible Verification Command

```bash
python3 -I wip/hf/H9-F2/verify_h9_f2.py
python3 -I wip/hf/H9-F2/verify_h9_f2.py --self-test-negative
python3 -I wip/hf/H9-F2/verify_h9_f2.py --online
```

