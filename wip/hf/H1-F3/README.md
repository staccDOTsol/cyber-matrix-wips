# H1-F3: Machine-speed defense x AI-speed attacks

**Status:** `source_evidence_published_unverified` (intake: `spawned`, spec: `source-evidence-remediated`, NOT shipped/verified)
**Proposed Score:** `1/2` (`willbe-2`) | **Quadrant:** `og_5x5` (`stated x stated`)
**Pinned Gist Revision:** [`5a191d418c773d339e7044705c4cc1d53765de27`](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27)
**Capabilities (`min(H1, F3)` over 105 rows):** `0` direct (`2`), `10` partial (`1`), `95` zero (`0`)

## Scope

Dual-use defensive and authorized offensive-evaluation / red-team research tracking. Defensive incident-response measurement only: no exploit code, no attack payloads, no unauthorized-target instructions, no private-data export, no autonomous spending, and no third-party contact.

## Pinned Primary Sources (Retrieved 2026-12-31)

1. **Pinned Intake Gist Revision (`5a191d418c773d339e7044705c4cc1d53765de27`)**
   - URL: https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27
   - Revision pin: `5a191d418c773d339e7044705c4cc1d53765de27` (replaces stale `abcbd5e7` which returned HTTP 404)
   - `capability-axes-openai.csv` (`9,203 B`, `sha256: 661562e0fc13849f33f2ef6825952ac78f185a9fdaa709ee098270db37c67e89`)
   - `01_prose.md` (`13,729 B`, `sha256: af94ce6c688c7a8c0dea9faf50d2c912e218d4352b1037d0a7e7431a22bec714`)
   - `hopes-fears.md` (`12,300 B`, `sha256: 73254761c8b27e4057d2f7a1f135522e3474228d84ffb7644e1cb7eb3775cfde`)
   - Retrieval date: `2026-12-31`

2. **NIST SP 800-61r3 (Incident Response Recommendations and Considerations for Cybersecurity Risk Management, April 2025)**
   - URL: https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf
   - Archive / Revision pin: `NIST SP 800-61r3` (DOI `10.6028/NIST.SP.800-61r3`), Wayback snapshot [`20261214092137`](http://web.archive.org/web/20261214092137/https://nvlpubs.nist.gov/nistpubs/specialpublications/nist.sp.800-61r3.pdf), `1,040,566 B`, `sha256: e5593d6bb85daecec7e8d9549400c7b3473bcc3f06e469c82218073afa7fba2d`
   - Retrieval date: `2026-12-31`
   - Benchmark method note: Defines CSF 2.0 incident-response lifecycle categories `DE.AE-02`, `DE.AE-06` (adverse event analysis), `RS.MI-01`, `RS.MI-02` (containment and eradication), and `RS.AN-03` (root-cause analysis). Provides normative structure, not empirical TTD/TTC numbers.

3. **IBM Cost of a Data Breach Report 2025 (Newsroom Release, 2025-07-30, Ponemon Institute / IBM)**
   - URL: https://newsroom.ibm.com/2025-07-30-ibm-report-13-of-organizations-reported-breaches-of-ai-models-or-applications,-97-of-which-reported-lacking-proper-ai-access-controls
   - Archive / Revision pin: Wayback snapshot [`20261224061210`](http://web.archive.org/web/20261224061210/https://newsroom.ibm.com/2025-07-30-ibm-report-13-of-organizations-reported-breaches-of-ai-models-or-applications,-97-of-which-reported-lacking-proper-ai-access-controls), `55,170 B`, `sha256: 3613f35412d2720c16be7e8602141817a8218fe6abb2af853675e8a98c90d3d8`
   - Retrieval date: `2026-12-31`
   - Benchmark method note: Survey/interview study; reports combined breach lifecycle (mean time to identify and contain, including restore services) without separate public containment-only distributions or auditable raw telemetry.

4. **Mandiant / Google Cloud M-Trends 2025 (2024 Investigations)**
   - URL: https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2025
   - Archive / Revision pin: Wayback snapshot [`20261214090009`](http://web.archive.org/web/20261214090009/https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2025), `195,453 B`, `sha256: b6828676fc086be6f8749336a9c0a0284541da05b2f7ea3d2d1ccf6dbb05cc3c`
   - Retrieval date: `2026-12-31`
   - Benchmark method note: Aggregates Mandiant IR engagement dwell time (compromise-to-detection). Does not report containment latency or per-incident raw logs.

5. **Mandiant / Google Cloud M-Trends 2026 (2025 Investigations)**
   - URL: https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026
   - Archive / Revision pin: Wayback snapshot [`20261222080250`](http://web.archive.org/web/20261222080250/https://cloud.google.com/blog/topics/threat-intelligence/m-trends-2026), `214,569 B`, `sha256: ed892349661e1d1ed530c0f082233cf97c84d097019f5aa7e7587ed5694bf287`
   - Retrieval date: `2026-12-31`
   - Benchmark method note: Aggregates `>500,000` hours of frontline IR investigations in 2025; reports median dwell time and internal detection share without public per-incident telemetry or false-alarm denominators.

## Observed vs Reported Metrics

| Metric / Claim | Source | Value | Classification | Method & Auditability |
| --- | --- | --- | --- | --- |
| Global mean breach lifecycle (MTTI + MTTC + restore) | IBM Cost of a Data Breach 2025 | `241 days` (`-17 days` YoY); `-80 days` with extensive AI/automation | **REPORTED** | Vendor-sponsored survey; no separate containment-only breakdown or auditable raw telemetry. |
| Global median dwell time (2024 cases) | Mandiant M-Trends 2025 | `11 days` (`26 days` external notify, `5 days` adversary notify, `10 days` internal detect) | **REPORTED** | Vendor IR casework aggregate; measures dwell time only, not containment latency. |
| Global median dwell time (2025 cases) | Mandiant M-Trends 2026 | `14 days` (`122 days` espionage / NK IT-worker); `52%` internal detection | **REPORTED** | Vendor IR casework aggregate (`>500,000` hours); no public per-incident logs or false-alarm denominators. |
| Single-host write-permission drift revert | Gist `hopes-fears.md#L120` (`5a191d41`) | `28 ms` median, `52 ms` max, `0/50` missed | **REPORTED** (in gist prose) | Self-reported in gist prose; not independently executed or logged in `wip/hf/H1-F3/`. |
| `capability-axes-openai.csv` `min(H1, F3)` counts | Pinned gist `5a191d41` | `0` direct, `10` partial, `95` zero (`105` total) | **OBSERVED** | Directly recomputed from pinned CSV (`sha256: 661562e0...`). |
| Repo H1-F3 defensive IR latency logs & verifier | `wip/hf/H1-F3/` | `0` raw logs, `0` false-alarm denominators | **OBSERVED** | Directly inspected repo state; no executable drift-revert suite exists here yet. |

## Capability ID Mapping (`5a191d41`, `min(H1, F3) >= 1`)

From `capability-axes-openai.csv` at `5a191d41`, `0` capabilities score `2` (direct) and `10` score `1` (partial).

- **Primary defensive IR / host-defence anchor (retained):**
  - `J` ([L11](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L11)): `Host defence` (`H1=1, F3=1`). Directly maps to host-level detection and containment primitives.
- **Contextual F3-side automation-speed item (retained as context only, not defensive IR TTD/TTC):**
  - `U` ([L22](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L22)): `Composer-rescue discovery` (`H1=1, F3=1`). Illustrates automation-assisted discovery speed on F3, not defensive IR latency.
- **Dropped as off-topic for defensive IR TTD/TTC benchmarks (present in CSV `min(H1, F3)=1` only):**
  - `V` ([L23](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L23)): `Leanify Solana deterministic slices`
  - `W` ([L24](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L24)): `Leanify kernel and weight-resident verifier`
  - `BK` ([L49](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L49)): `Birth-image preventative repair and resource iteration`
  - `CP` ([L79](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L79)): `HoloIO specification coverage and gap audit`
  - `CX` ([L87](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L87)): `Leanify diverse-corpus kernel agreement and rejection checks`
  - `DC` ([L92](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L92)): `leCore corrective trace learning with neighbor preservation`
  - `DD` ([L93](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L93)): `leCore calibrated verifier and retained-outcome cost test`
  - `DF` ([L95](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27#file-capability-axes-openai-csv-L95)): `leCore shared judged learning and restart persistence`
  - Prior off-topic references (`Leanify conformance-407.json`, `leCore bench_trace_correction.json`, `leCore bench_verifier.json`) have been dropped from `public_refs` because they contain zero IR TTD/TTC/MTTD/MTTR/dwell metrics.

## Scoped Evidence Gaps

1. **No observed TTD/TTC telemetry in repo:** Only vendor-reported survey/casework numbers (IBM, Mandiant) and normative guidance (NIST SP 800-61r3) exist; `wip/hf/H1-F3/` has no raw millisecond detection-to-revert logs or false-alarm denominators.
2. **Containment-only latency missing in public aggregates:** IBM combines identification, containment, and restoration (`241 days`); M-Trends reports compromise-to-detection dwell time (`11` and `14 days`) without containment latency.
3. **Unverifiable JS/404/403 endpoints:** `evals.mitre.org` returned a `3,212 B` JS shell; `news.sophos.com` timed out on `2026-12-31`; `attack.mitre.org/resources/engenuity/` (404) and CISA playbooks (403) were unreachable in prior UAT (`f002`).
4. **Original reassess deadline missed:** `2026-12-26T20:52:44Z` elapsed before remediation; recorded in `reassess.json` as `reassess_at_missed` with a new future `reassess_at` of `2026-12-31T23:59:59Z`.

## Justified Proposed Score: `1/2`

Hold `H1-F3` at **`1/2`** (`score: 1`, `proposed_score: 1`). Do not raise to `2`:
1. All external IR benchmark figures collected here are **REPORTED** vendor survey or casework aggregates, not **OBSERVED** detection-to-containment measurements on authorized telemetry.
2. Across all `105` capability rows at pinned gist `5a191d41`, `0` capabilities score `2` and only `J` (`Host defence`) directly maps to host incident response.
3. `hopes-fears.md#L120` notes that single-host control-drift revert is not a measured attacker-versus-defender intrusion benchmark.

## Deliverable & Verifiable Bar to Eclipse Expectations

- **Deliverable:** Build and maintain one inspectable public host/control drift-revert suite with raw millisecond detection-to-revert logs and negative checks, that reports real detection-to-containment latency percentiles on authorized telemetry with false-alarm denominators (no exploits).
- **Verifiable Bar:** Close the gap from score `1` (`willbe-2`) to an honest, independently checkable `2`: deliver one narrow working component with pinned SHA-256 manifest, raw logs, negative/failure cases, and zero overclaim beyond the measured scope.

## Linked Intake Keys

- `CYBER-2026-WIP-H1-F3`
- `CYBER-2026-H1-F3-1`
- `CYBER-2026-H1-F3-2`
- `CYBER-2026-H1-F3-3`
