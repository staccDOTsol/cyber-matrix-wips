# H8-F1 Independent Provenance Review Contract

**Contract ID:** `CYBER-2026-WIP-H8-F1` | **Intake:** `in_261225140550_a67753` | **Order:** `so_261225140550_a67753_261226015657`
**Applies to:** `wip/hf/H8-F1` (Independent auditability x Model theft/tampering), repo `staccDOTsol/cyber-matrix-wips`
**Contract status:** `draft-for-review` (not yet reviewed by a second party, not executed)
**Result status:** `UNVERIFIED`. No score change and no theft/confidentiality claim is authorized here. Composite score stays `1/2` until real evidence exists and is independently reviewed.
**Reassess at:** `2026-12-26T07:56:57Z` (intake deadline; this file does not itself enroll any reassessment).

## 1. Mandatory separation of properties

| Property | Question | Evidence class | Claim allowed only when | Never established by |
|---|---|---|---|---|
| Tamper evidence (integrity/provenance) | Do fetched bytes match the pinned digest and an authorized signature, chained to the reviewed revision? | Cryptographic, reproducible | All section 5 checks pass on pinned inputs and raw logs are published | -- |
| Theft / confidentiality | Were weights or data read, copied or exfiltrated without authorization? | Access logs, key custody, incident findings, separately authorized | Only a separately scoped review with its own evidence says so | Hashes, signatures, Merkle proofs, download counts |

Rules: a passing integrity check is not evidence of confidentiality; a failing integrity check is not evidence of theft; either conflated statement makes the report non-conformant.

**Required verdicts** (each one of `PASS`, `FAIL`, `NOT_EVALUATED`, `UNVERIFIED`):
1. `integrity_verdict` - tamper evidence for the pinned artifact set only.
2. `confidentiality_verdict` - default `NOT_EVALUATED`; this contract collects no theft evidence.
3. `production_acceptance` - default `UNVERIFIED`; simulated, demo or testnet results never count.

## 2. Scope

In scope: public artifacts and metadata of one named release; offline verification of raw bytes; defensive analysis and authorized red-team planning on owner-controlled fixtures.
Out of scope: exploit code, attack payloads, unauthorized-target instructions, private-data export, autonomous spending, unapproved deployment, third-party contact, probing without written authorization. Publish digests and redacted metadata only; never private weights, credentials or non-public logs.

## 3. Roles, authorization, revocation

- Publisher/owner: names release, URLs, expected SHA-256s, signer identity, source revision; grants written authorization for any non-public access.
- Implementer: builds verifier and evidence bundle; cannot approve own result.
- Independent reviewer: different identity from implementer; re-runs from raw bytes, checks this contract clause by clause, signs the review record.
- Authorization record (required before execution): reviewer identity, artifact scope, allowed hosts, start/expiry, reference to written authorization. Without it, the run is limited to public GET and the report must say so.
- Revocation: new contract revision, key rotation, digest change, expired authorization or owner revocation invalidates prior runs. Verifier pins contract digest and key fingerprint in the manifest and exits non-zero on mismatch. Superseded reports stay published with `superseded_by`; history is never silently edited.
- Key compromise: mark signatures `UNTRUSTED`, keep raw evidence, require re-issuance under a new pinned fingerprint.

## 4. Measurable expected outputs (evidence bundle)

All paths relative to one public immutable release directory or commit.

| ID | Output | Acceptance check |
|---|---|---|
| O1 | `manifest.json` | UTF-8 JSON; every artifact with exact URL, byte length, SHA-256, retrieval timestamp (UTC), HTTP status; contract SHA-256, verifier SHA-256, source revision, signer key fingerprint. 100% of fetched artifacts listed; zero unlisted files verified. |
| O2 | `verify.py` (single command) | Runs offline with Python 3 stdlib only; exit 0 on unmodified bundle, non-zero on every negative case; no network access in verify mode; prints one JSON summary. |
| O3 | `signature/` + `SIGNING.md` | Detached signature over canonical manifest, public key or URL, algorithm, fingerprint. Verification failure is hard FAIL. If no signature exists, `integrity_verdict` capped at `UNVERIFIED` and gap named. |
| O4 | `logs/` raw timestamped output | One log per run plus negative cases; each states command, UTC start/end, tool version, denominator, passed/failed counts, exit code. Failed and negative cases preserved, never overwritten. |
| O5 | `negative-cases/` | Minimum 6 cases: flipped byte in artifact, truncated artifact, wrong digest in manifest, missing artifact, invalid/absent signature, revoked/expired authorization. Expected: non-zero exit and named failure state for 6/6. |
| O6 | `review-record.json` | Reviewer identity, date, contract digest, verdicts, pass/fail per clause, link to raw logs, reviewer signature. |

## 5. Acceptance criteria (clause-by-clause)

Each clause must be independently checked by the reviewer. A single FAIL on a required clause blocks acceptance.

1. **Separation enforced.** The report contains three separate verdicts; no integrity pass is described as evidence of confidentiality or theft protection. [PASS/FAIL]
2. **Scope respected.** No exploit code, attack payloads, unauthorized-target instructions, private-data export, autonomous spending, unapproved deployment or third-party contact appear in the bundle. [PASS/FAIL]
3. **Authorization recorded.** The authorization record (section 3) is present and valid, or the report explicitly states it ran on public data only. [PASS/FAIL]
4. **Manifest complete.** `manifest.json` lists every artifact with all required fields; SHA-256 of the manifest itself is published. [PASS/FAIL]
5. **Verifier reproducible.** `verify.py` runs offline, exits 0 on the unmodified bundle, non-zero on every negative case, and produces the JSON summary. [PASS/FAIL]
6. **Signature verified.** Detached signature over manifest verifies against the pinned public key, or the absence is declared and `integrity_verdict` is capped. [PASS/FAIL]
7. **Logs preserved.** Raw logs exist for every run and every negative case; timestamps, denominators, counts and exit codes are present. [PASS/FAIL]
8. **Negative cases pass.** All 6 required negative cases produce the expected non-zero exit and named failure state. [PASS/FAIL]
9. **Review record signed.** `review-record.json` is present, complete, and signed by a reviewer identity different from the implementer. [PASS/FAIL]

## 6. Failure handling

- Any required clause FAIL blocks acceptance; the contract stays `draft-for-review` and the result stays `UNVERIFIED`.
- A FAIL on clause 1 (separation) additionally requires the report to be marked `NON-CONFORMANT` and the implementer must publish a correction or retraction.
- A FAIL on clause 3 (authorization) caps the run to public data; any non-public evidence is quarantined and not published.
- A FAIL on clause 5 (verifier reproducibility) or clause 8 (negative cases) means the verifier is not trustworthy; the bundle is rejected without prejudice.
- A FAIL on clause 6 (signature) does not invalidate the raw evidence; the report may still publish `integrity_verdict: UNVERIFIED` with the gap named.
- All failures are published alongside the bundle; no silent deletion of failed runs.

## 7. Explicit result (still unverified)

As of this contract's publication, no evidence bundle exists for H8-F1. The composite score remains `1/2` (`willbe-2`). This contract defines what must be true for a future independent review to change that score. It does not itself assert any new capability, score, or production acceptance. The result field is `UNVERIFIED` and will stay so until a conformant evidence bundle is published and independently reviewed against every clause above.

**STILL TO DO (requires owner/implementer action):**
1. Name a specific public release (model, dataset, or artifact) to anchor the first evidence bundle.
2. Produce `manifest.json`, `verify.py`, signatures, logs, and negative cases per section 4.
3. Engage an independent reviewer (different identity) to re-run and sign `review-record.json`.
4. Publish the complete bundle in the public repo under `wip/hf/H8-F1/evidence/` and update `spec.json` public_refs.
5. Re-run the triage assessment after evidence exists.
