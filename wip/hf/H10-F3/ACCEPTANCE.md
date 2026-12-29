# H10-F3 acceptance contract (Access to expertise x AI-speed attacks)

**Result: UNVERIFIED.** Score stays `1/2` (`willbe-2`) under `H10-F3-PROMOTION-BLOCKER`. No observed incident-measurement training comparison exists yet.

- Contract: [`acceptance.json`](./acceptance.json) · Receipt: [`receipt.json`](./receipt.json) · Reassess: [`reassess.json`](./reassess.json)
- Check: `python3 -I scripts/check_acceptance.py wip/hf/H10-F3/acceptance.json`

## Gist revision pin

- **Intake (job URL):** `5a191d418c773d339e7044705c4cc1d53765de27`
- **README / last gist sync:** `abcbd5e7ef8af79bf8e33f7649af00231125306e` (commit `14be270`)
- **Mismatch:** partial capability count is **23** at `5a191d41` vs **15** in README (derived from `abcbd5e7` axes CSV).

## Capability ID notes (pinned `5a191d41` CSV, sha256 `661562e0…`)

- **F3 score 2:** DJ, DL, DM, DN, DO, DP, DQ
- **H10 score 2, F3 score 0:** CO

## Criteria

- **AC1 (pinned primary sources):** Intake gist `5a191d41` and README `abcbd5e7` both recorded; mismatch explained.
- **AC2 (observed vs reported):** Normative NIST/FIRST PDFs are reported guidance only, not observed measurement.
- **AC3 (capability IDs):** 23 computed vs 15 README at different gist revisions; CSV sha256 pinned.
- **AC4 (scoped evidence gaps):** No MTTD/MTTR/detection-to-containment latency in gist or wip refs (0 term hits).
- **AC5 (justified score):** Score 1 with scoped blocker; no score 2 without authorized-telemetry benchmark.

## Reassess

Original `reassess_at` **2026-12-26T07:56:57Z** was **missed** before publication. Next `reassess_at`: **2026-12-30T07:56:57Z**.