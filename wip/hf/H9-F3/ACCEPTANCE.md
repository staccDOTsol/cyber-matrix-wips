# H9-F3 acceptance contract (Accountable delegation x AI-speed attacks)

**Status: `proposed-unreviewed`. Result: `unverified`.** This is a written acceptance contract only. Result remains `unverified` until real production evidence exists; score remains `1/2` (`willbe-2`).

- Machine-readable contract: [`acceptance.json`](./acceptance.json)
- Receipt: [`receipt.json`](./receipt.json)
- Reassess record: [`reassess.json`](./reassess.json)
- Structural check: `python3 -I scripts/check_acceptance.py wip/hf/H9-F3/acceptance.json`

## Measurable Criteria (AC1-AC5)

- **AC1 (scoped authorization policy and expiring approval receipts):** Public authorization policy at a pinned commit enforcing default-deny and requiring expiring human-signed approval receipts (`max_ttl_seconds <= 3600`) with `receipt_id`, `approver`, `scope`, `allowed_actions`, `issued_at`, `expires_at`, `max_ttl_seconds`, `revocation_url_or_id`, and `sha256`.
- **AC2 (explicit escalation paths and stop conditions):** All 4 escalation triggers halt agent execution (`agent_may_continue=false`) until human action, and all 6 stop conditions (revocation, expired/missing receipt, policy hash mismatch, unwritable rejection log, unauthorized network egress, human stop command) are enforced and logged.
- **AC3 (revocation drill):** Raw revocation drill log at a pinned commit recording time from revoke to last agent action per trial for `n >= 20` trials, with all failures and timeouts preserved in raw logs and denominators.
- **AC4 (fail-closed rejection log and negative tests):** Raw timestamped rejection log where count of rejected out-of-scope actions equals count attempted in negative tests, plus SHA-256 manifest (`SHA256SUMS`) verified with zero mismatches on a clean clone.
- **AC5 (detection-to-containment latency and false-alarm denominators):** Published p50, p95, p99 detection-to-containment latency (ms) with `n` on authorized telemetry only, `false_alarm_rate` with both `false_alarms` and `total_alerts` counts published, and an offline verifier command reproducing the reported numbers.

## Integrity Rules

- Any action not explicitly listed in `allowed_actions` of an unexpired, unrevoked approval receipt must be denied and logged.
- Simulated, demo, mock, or testnet runs are excluded from production acceptance.
- No exploit code, attack payloads, unauthorized-target instructions, private-data export, autonomous spending, unapproved deployment, or third-party contact.

## Authorization and Revocation

- **Authorization:** Only the human repo owner may set `result` to `verified` via a signed git commit or tag on `staccDOTsol/cyber-matrix-wips` that lists the evidence SHA-256 values (`agents_may_set_verified: false`).
- **Revocation:** Receipt revocation/expiry, policy hash mismatch, unwritable rejection log, broken evidence URL, manifest mismatch, or overclaim beyond measured scope halts the agent immediately and reverts `result` to `unverified` (or `revoked`) and score to `1` (`willbe-2`), preserving history with reason and UTC timestamp.

## Failure Handling

- Missing evidence -> emit scoped blocker; result stays `unverified`; score stays `1`.
- Failed trials, timeouts, and false alarms -> stay in raw logs and denominators.
- Unwritable rejection log -> fail closed immediately; halt agent execution.
- Missed `reassess_at` -> record honestly in `reassess.json` and re-enroll.

## Candidate References (Context Only, Not Evidence)

The three `public_refs` in `spec.json` (`Leanify conformance-407.json`, `leCore bench_trace_correction.json`, `leCore bench_verifier.json`) are unrelated to H9-F3 authorization, revocation, or containment latency. They are not accepted as evidence for AC1-AC5.
