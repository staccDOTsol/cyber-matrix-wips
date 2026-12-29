# H9-F4 acceptance contract (Accountable delegation x Slow delivery/bureaucracy)

**Result: UNVERIFIED.** This is a written acceptance contract only. Result remains `unverified` until real production evidence exists; score is reconciled to `1/2` (`willbe-2`).

- Machine-readable contract: [`acceptance.json`](./acceptance.json)
- Receipt: [`receipt.json`](./receipt.json)
- Reassess record: [`reassess.json`](./reassess.json)
- Structural check: `python3 -I scripts/check_acceptance.py wip/hf/H9-F4/acceptance.json`

## Measurable Criteria (AC1-AC5)

- **AC1 (scoped authorization policy):** Public scoped authorization policy file exists in `wip/hf/H9-F4` naming allowed task classes, the human approver, and the generation identity (agent/model id + commit) that produced each artifact, present at a public HTTPS URL with SHA-256 recorded.
- **AC2 (expiring approval receipt):** `receipt.json` carries `spawn_order_id`, approver, `issued_at`, and `expires_at` in UTC; an expired receipt is rejected (checker run log showing accept-before-expiry and reject-after-expiry).
- **AC3 (revocation drill):** Setting `result=revoked` is honoured, and later actions under the revoked receipt are refused (raw log of the drill with UTC timestamps).
- **AC4 (fail-closed rejection log):** Malformed or unauthorised contracts (missing keys, `agents_may_set_verified!=false`, simulated evidence) exit non-zero and are logged (negative-test log with exit codes).
- **AC5 (honest UTC milestone clock):** Honest UTC commit-to-verified-milestone clock, with prior-stack warm-start labelled separately, re-runnable by a third party offline or in CI.

## Integrity Rules

- No simulated, demo, or testnet result counts as acceptance.
- Every evidence item needs an HTTPS URL, a SHA-256, and `simulated=false`.
- Agents may draft but must not set `result=verified`.
- No exploit code, attack payloads, unauthorized-target instructions, private-data export, autonomous spending, unapproved deployment, or third-party contact.

## Authorization and Revocation

- **Authorization:** Only the human repo owner may set `result` to `verified` via a signed git commit or tag on `staccDOTsol/cyber-matrix-wips` that lists the evidence SHA-256 values (`agents_may_set_verified: false`).
- **Revocation:** The human repo owner may commit setting `result=revoked` with a reason; receipts under this contract become invalid. Any broken evidence URL, expired receipt, manifest mismatch, or overclaim reverts `result` to `revoked` (or `unverified`) and keeps score at `1` (`willbe-2`).

## Failure Handling

- Check failure -> keep `result=unverified`, emit scoped blocker.
- Missing evidence -> emit scoped blocker; result stays `unverified`; score stays `1`.
- Secret/PII scan hit -> fail closed; do not publish.
- Missed `reassess_at` -> flag `reassess_at_missed`, record honestly in `reassess.json`, and re-enroll with a future `reassess_at`.
