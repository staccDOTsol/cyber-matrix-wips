# H9-F2 acceptance contract (Accountable delegation × Pre-conflict compromise)

**Result: UNVERIFIED.** This file is a written acceptance contract only. The H9-F2 cell stays `result=unverified` and score `1/2` (`willbe-2`) until every criterion below has **real production evidence** attached and independently re-run. Simulated, demo, mock, devnet, testnet, fork-only, or fixture runs **never** count toward acceptance.

## Intake and reassess traceability (proj_1104)

| Field | Value |
| --- | --- |
| Intake item | `in_261225140552_38b1c2` |
| Spawn order | `so_261225140552_38b1c2_261226015657` |
| Cairn project | `proj_1104` |
| Original `reassess_at` | `2026-12-26T07:56:57Z` |

### Disclosed failure: `reassess_at_missed`

The original contract `reassess_at` (`2026-12-26T07:56:57Z`) **passed before** exploration intent `i001` concluded. Evidence timestamp: **`2026-12-26T08:09:24Z`** (approximately 703 s after the deadline). This is a disclosed failure condition (`reassess_at_missed`). It must **not** be silently dropped. Keep `result=unverified` until production artifacts exist. This directory does not yet contain a `proj_1104` receipt or reassess enrollment file.

### Sibling source-evidence records (not this intake)

[`receipt.json`](./receipt.json) and [`reassess.json`](./reassess.json) record the sibling H9-F2 source-evidence intake, not this acceptance-contract intake:

| Field | Sibling value |
| --- | --- |
| Cairn project | `proj_1105` |
| Intake item | `in_261225140552_51ff6a` |
| Spawn order | `so_261225140552_51ff6a_261226015657` |

Live Cairn titles confirm the split: `proj_1104` is the H9-F2 acceptance-contract spawn from `in_261225140552_38b1c2`; `proj_1105` is the H9-F2 source-evidence spawn from `in_261225140552_51ff6a`. Those two files stay attributed to `proj_1105`. This contract does not re-label them as `proj_1104` records.

Machine-readable spec pointer: [`spec.json`](./spec.json). Sibling tracking files: [`receipt.json`](./receipt.json) · [`reassess.json`](./reassess.json).

## Scope exclusions

No exploit code, attack payloads, unauthorized-target instructions, private-data export, autonomous spending, unapproved deployment, or third-party contact. Dual-use defensive and authorized evaluation tracking only.

## Evidence link format (all criteria)

Each satisfied criterion must publish **all four** link types:

1. **Pinned commit URL:** `https://github.com/staccDOTsol/cyber-matrix-wips/commit/<40-char-sha>` (or tree URL with full SHA) for the artifact revision under test.
2. **SHA-256 manifest entry:** A line in `wip/hf/H9-F2/SHA256SUMS` (or criterion-specific manifest) listing `<sha256>  <relative-path>`.
3. **Verifier command:** `python3 -I wip/hf/H9-F2/verify_h9_f2.py` (offline) and, when network proofs are required, `python3 -I wip/hf/H9-F2/verify_h9_f2.py --online`. Exit code **0** only when checks pass; non-zero is fail-closed.
4. **Raw log path:** Repo-relative path such as `wip/hf/H9-F2/logs/<criterion>-<UTC>.log` with UTC timestamps, exact denominators (`checked` / `accepted` / `rejected` / `errored`), and failed/negative cases preserved verbatim.

## Independent source-change verification (all criteria)

Before any criterion may move from `unverified` toward `verified`:

- Pin the measured tree to a **full 40-character** commit SHA (no short refs).
- A **second party** (separate host or CI job, not the artifact author) performs a clean clone from the public URL, re-computes SHA-256 for every manifest-listed file, and publishes a matching log.
- Any diff against the pinned baseline (including post-pin edits, force-push, or unreachable ref) triggers an **unauthorized-change alert**, blocks acceptance, and is logged fail-closed.

## Deliverable criteria (from `spec.json` `deliverable`)

### D1 — Actor-bound scoped authorization policy

| Item | Requirement |
| --- | --- |
| **Expected output** | One inspectable policy artifact at `wip/hf/H9-F2/policy.json` (or `policy.md` plus signed JSON) naming: issuer, allowed actor identities (key fingerprint or SPIFFE/OIDC subject), exact task scope, maximum delegation depth, and explicit deny rules. Verifier output lists `N` scopes checked, `M` accepted, `K` rejected with reasons. |
| **Evidence links** | Pinned commit URL for `policy.*`; manifest line for `policy.*`; `verify_h9_f2.py` run including policy schema checks; raw log under `logs/d1-policy-*.log`. |
| **Independent verification** | Second party clones pinned SHA, validates policy JSON schema and signature (if present), confirms actor list matches published receipt issuers, and reproduces hash. |
| **Failure handling** | Missing policy, unsigned policy when signature required, scope wider than intake, or unknown actor → **reject**, log reason, `result` stays `unverified`, emit scoped blocker `D1-unmet`. |

### D2 — Expiring approval receipt

| Item | Requirement |
| --- | --- |
| **Expected output** | At least one production approval receipt at `wip/hf/H9-F2/approval-receipts/<id>.json` binding: `actor_id`, `scope`, `issued_at`, `expires_at` (ISO-8601 UTC), `task_id`, and cryptographic binding to D1 policy version. Verifier rejects receipts past `expires_at`, with wrong actor, or with scope mismatch; log shows before/after expiry tests. |
| **Evidence links** | Pinned commit URL; manifest entries for each receipt file; `verify_h9_f2.py` (including negative expiry case); `logs/d2-receipt-*.log`. |
| **Independent verification** | Second party re-validates signatures/expiry without issuer private keys; attempts replay after `expires_at` must fail in their log. |
| **Failure handling** | Missing `expires_at`, clock skew without documented bound, or acceptance after expiry → **reject** fail-closed; never default-accept; blocker `D2-unmet`. |

### D3 — Revocation drill

| Item | Requirement |
| --- | --- |
| **Expected output** | Signed append-only `wip/hf/H9-F2/revocations.json` plus drill log `wip/hf/H9-F2/logs/revocation-drill-<UTC>.log` demonstrating: (a) task authorized with valid receipt **before** revocation entry; (b) same receipt or actor **rejected after** revocation; timestamps for each decision. |
| **Evidence links** | Pinned commit URL; manifest lines for `revocations.json` and drill log; `verify_h9_f2.py` or drill-specific verifier invocation documented in log; raw drill log path. |
| **Independent verification** | Second party replays drill from public artifacts only; must observe identical reject/accept transitions at documented times. |
| **Failure handling** | Use of revoked receipt, ignored revocation entry, or unsigned revocation → **reject**, preserve history, blocker `D3-unmet`; score remains `1/2`. |

### D4 — Fail-closed rejection log

| Item | Requirement |
| --- | --- |
| **Expected output** | Append-only `wip/hf/H9-F2/rejection-log.jsonl` (or equivalent) where every verifier error, missing evidence, policy violation, or network failure produces a rejection record with `reason_code`, UTC timestamp, and denominators. **No code path** may accept when any check errors. |
| **Evidence links** | Pinned commit URL; manifest entry; verifier command with injected negative cases (documented in log); `logs/d4-rejection-*.log`. |
| **Independent verification** | Second party runs the same negative suite; all must exit non-zero with matching rejection counts. |
| **Failure handling** | Verifier crash, swallowed exception, or accept-on-error → **fail closed**, revert any `verified` claim, blocker `D4-unmet`. |

## Authorization and revocation (contract level)

- **Who may set `verified`:** Human repo owner only, via signed git commit or tag on `staccDOTsol/cyber-matrix-wips` that lists evidence SHA-256 values (`agents_may_set_verified: false`).
- **Revocation triggers:** Evidence URL stops resolving, manifest mismatch on re-check, policy/receipt tampering, failed drill replay, or overclaim beyond measured scope → set `result` to `unverified` or `revoked`, preserve history with UTC reason.

## Production-only invariant

No criterion is satisfied by simulated, demo, mock, or testnet execution. Isolated adversarial unit tests may falsify claims but **cannot** substitute for live production acceptance. Until real production artifacts and independent re-runs exist, **`result` remains `unverified`**.