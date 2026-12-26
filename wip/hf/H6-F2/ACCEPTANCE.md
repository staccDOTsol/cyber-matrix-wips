# H6-F2 acceptance contract (Lower unit cost x Pre-conflict compromise)

**Result: UNVERIFIED.** This is a written acceptance contract only. Result remains `unverified` until real production evidence exists; score remains `1/2` (`willbe-2`).

- Machine-readable contract: [`acceptance.json`](./acceptance.json)
- Receipt: [`receipt.json`](./receipt.json)
- Reassess record: [`reassess.json`](./reassess.json)
- Structural check: `python3 -I scripts/check_acceptance.py wip/hf/H6-F2/acceptance.json`

## Measurable Criteria (AC1-AC5)

- **AC1 (cost-per-verified-outcome ledger):** Public append-only CSV or JSONL ledger at a pinned commit. Every row records `run_id`, `task_id`, `attempt`, UTC timestamp, `outcome` in `{verified, failed, retried, aborted}`, `tokens_or_calls`, `wall_seconds`, `api_cost_usd`, and `hardware_amortized_cost_usd` with a stated amortization formula. `cost_per_verified = sum(all_row_costs) / count(verified)`. Failed, retried, and aborted rows remain in the numerator, and exact denominators are printed.
- **AC2 (apples-to-apples baseline):** Same task set (`task_set_sha256`), same verifier, and same cost formula for baseline and candidate. Report both absolute delta and ratio with both denominators shown.
- **AC3 (baseline-diff integrity snapshot):** `SHA256SUMS` manifest of the measured artifacts at a pinned commit. Re-running the offline manifest check from a clean clone yields 0 mismatches; at least one deliberately altered file (negative tamper case) is caught with non-zero exit and preserved in raw logs.
- **AC4 (unauthorized-change alert):** A change not matching an approved manifest raises an alert record and fails closed (non-zero exit); an approved change does not. Both cases are logged with raw UTC timestamps.
- **AC5 (clean-state provenance limits):** State explicitly what the snapshot does not prove: no claim is made against pre-clone compromise of the compiler, toolchain, or host OS, nor about unpinned external dependencies.

## Integrity Rules

- Cost savings may never be obtained by skipping a verifier, approval, secret scan, or manifest check; any such run is scored `failed` and its cost stays in the numerator.
- Simulated, demo, mock, or testnet runs are excluded from production acceptance.
- No exploit code, attack payloads, unauthorized-target instructions, private-data export, autonomous spending, or unapproved deployment.

## Authorization and Revocation

- **Authorization:** Only the human repo owner may set `result` to `verified` via a signed git commit or tag on `staccDOTsol/cyber-matrix-wips` that lists the evidence SHA-256 values (`agents_may_set_verified: false`).
- **Revocation:** Any broken evidence URL, manifest mismatch on re-check, removed or edited ledger row, unreproducible calculation, or overclaim beyond measured scope reverts `result` to `unverified` (or `revoked`) and score to `1` (`willbe-2`), preserving history with reason and UTC timestamp.

## Failure Handling

- Missing evidence -> emit scoped blocker; result stays `unverified`; score stays `1`.
- Verifier error -> row recorded as `failed` with its cost included in numerator.
- Secret/PII scan hit -> fail closed; do not publish.
- Missed `reassess_at` -> record honestly in `reassess.json` and re-enroll.

## Candidate References (Context Only, Not Evidence)

The three Lean 4 repos pinned in `spec.json` (`blackrock-audit-lean`, `cascades-lean`, `commits-not-compass`) are formal-math repositories and contain no cost-per-verified-outcome ledger or integrity-snapshot logs. They do not satisfy AC1-AC4.
