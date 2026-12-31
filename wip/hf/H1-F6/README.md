# H1-F6: Machine-speed defense x Asymmetric diffusion

**Status:** `suite_and_receipt_published_unverified` (intake: `spawned`, spec: `wip-suite-published`, NOT human-verified)  
**Score:** `1/2` (`willbe-2`) | **Quadrant:** `stated_h_inferred_f` (`stated x inferred`)  
**Pinned Gist Revision:** [`5a191d418c773d339e7044705c4cc1d53765de27`](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6/5a191d418c773d339e7044705c4cc1d53765de27)  
**Capabilities (`min(H1, F6)` over 105 rows):** `0` direct (`2`), `15` partial (`1`), `90` zero (`0`)  
*(Note: between prior pin `abcbd5e7` and `5a191d41`, row `BI` `fear_score` drifted `0 -> 1` while `min(H1, F6)` remained `0/15/90`.)*

## Scope

Dual-use defensive and authorized offensive-evaluation / red-team research tracking. Benign verification-only scope: operates strictly inside an isolated temporary control directory with default-deny `PolicyGate` checks. No exploit code, attack payloads, unauthorized-target instructions, private-data export, or autonomous spending.

## Deliverable & Verifier

- Suite: [`drift_revert_suite.py`](drift_revert_suite.py) (stdlib-only Python 3)
- Offline/CI verifier: [`verify.py`](verify.py)
- Reproducible command:
  ```bash
  python3 wip/hf/H1-F6/verify.py --run-fresh
  ```

## Measured Results (Isolated Local Control-Directory Workload)

Raw log: [`logs/drift_revert_run.jsonl`](logs/drift_revert_run.jsonl) (`56` trials) | Summary: [`logs/drift_revert_summary.json`](logs/drift_revert_summary.json)

| Metric | Value | Denominator / Unit | Scope / Classification |
| --- | --- | --- | --- |
| Detection-to-revert latency (`p50` / `p95` / `p99` / `max`) | `0.6258` / `0.8454` / `0.8709` / `0.878` | `ms` wall-clock (`n=25` positive drift trials) | **OBSERVED** (isolated local dir only; no universal efficacy inferred) |
| True positives / False negatives | `25` TP / `0` FN | `25` positive drift trials | **OBSERVED** |
| False positives / True negatives | `0` FP / `25` TN (`0.0` FP rate) | `25` benign trials (`25` total alerts) | **OBSERVED** |
| Fail-closed gate rejections | `5 / 5` rejected | revoked, expired, hash mismatch, denied action, outside scope | **OBSERVED** |
| Revert failure preservation | `1 / 1` logged (`REVERT_FAILED_LOGGED`) | `0o555` read-only dir blocking unlink | **OBSERVED** |
| Compute cost | `0.031154` CPU-s (`$0.00` USD) | `Darwin 25.4.0 arm64`, `Python 3.14.5` | **OBSERVED** |

## Proxy Public References (Non-Defensive Workloads)

These pinned HF refs predate `proj_1814` and measure kernel/custody conformance, not defensive drift-revert:

- [`bip340-vectors.json`](https://huggingface.co/staccs/Leanify-1-Kernel/blob/c935d6b862dcd2459bfeff10bec453df2567a745/receipts/custody/bip340-vectors.json) (`sha256: a623e6f15847501cfb12946273b12298403ad9fea7e674dc6b99842fbd75b345`): **proxy, non-defensive**. `secs=402.25` (unlabelled wall-clock seconds, derived mean `910.1 ms/vector` over `442` vectors, `wrong=0`, hardware unknown); no FP rate or compute cost.
- [`conformance-407.json`](https://huggingface.co/staccs/Leanify-1-Kernel/blob/c935d6b862dcd2459bfeff10bec453df2567a745/receipts/kernel/conformance-407.json) (`sha256: 6c81dd630ba91118b206545e7782f22ff147dba30bd85dc2237771ba622ace05`): **proxy, non-defensive**. `407/407` agree, `0` disagreements; no timing, FP rate, or compute cost.

## Capability Anchors (`5a191d41`)

- Direct (`2`): none (`0`)
- Partial (`1`, all `15`): `J`, `L`, `U`, `V`, `W`, `BK`, `CE`, `CF`, `CG`, `CP`, `CX`, `CY`, `DC`, `DD`, `DF`

## Linked Intake Keys

- `CYBER-2026-WIP-H1-F6`
- `CYBER-2026-H1-F6-1`
- `CYBER-2026-H1-F6-2`
- `CYBER-2026-H1-F6-3`
