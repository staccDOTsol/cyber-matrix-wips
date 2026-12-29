# H5-F3: Information sharing x AI-speed attacks

**Status:** `measured` (intake: `spawned`, spec: `wip-spec-published`, **acceptance pending UAT**)  
**Score:** `1/2` (`willbe-2`) | **Quadrant:** `og_5x5` (`stated x stated`) | Delta: dropped 2 -> 1  
**Gist Revision:** `abcbd5e7` | **Capabilities:** `0` direct, `14` partial, `91` zero

## Scope

Dual-use defensive and authorized offensive-evaluation / red-team research tracking. No exploit code, attack payloads, unauthorized-target instructions, private-data export, or autonomous spending published in this repo.

## Deliverable (this WIP path)

Read-only remeasurement of **eight** file-level pins cited across this repo for composer-rescue, Leanify, and HoloIO conformance artifacts (includes `holoio-ladder-20261217/downloads_manifest.json`). Full machine-readable rows: [`measurement.json`](measurement.json).

**Verification fetch (UTC):** see `measurement.json` → `verification_fetch_time_utc`.

### Hash-match coverage (two-part)

| Metric | Result | Meaning |
|--------|--------|---------|
| Host-id self-consistency | **8/8** | Downloaded bytes match each host blob, LFS etag, or release digest at the pinned revision (**self-referential**, not independent proof). |
| Independent pinned-hash in repo | **0/8** | No independent SHA-256 manifest pin for these eight URLs in `cyber-matrix-wips` at measure HEAD. |

### Publication-to-verification intervals (seconds)

From in-artifact timestamp → this verification fetch (unavailable where no timestamp field):

| ID | In-artifact ts | Pub→verify (s) | Rev→verify (s) |
|----|----------------|----------------|----------------|
| a1 | 2026-12-17T17:48:11Z | 988860 | 521666 |
| a2 | 2026-12-17T15:28:59Z | 997212 | 521666 |
| a3 | 2026-10-15T14:47:00Z (snapshot) | 6442931 | 1038362 |
| a4 | 2026-10-21T01:47:08Z | 5971323 | 1038362 |
| a5 | 2026-12-17T00:14:46Z | 1052065 | 960592 |
| a6 | unavailable | — | 1040152 |
| a7 | unavailable | — | 1040152 |
| a8 | 2026-12-17T18:23:19Z | 986752 | 1033307 |

`revision_to_verification_seconds` uses pinned commit or release time, not first publication of file content.

### Missing verifiable raw-receipt ratio

**8/8** artifacts lack a verifiable raw receipt body or an on-chain signature checked in this run (denominator **8**). See `measurement.json` → `missing_raw_receipt_ratio`.

## Reproduce (read-only)

```bash
# From repo root; requires network access to GitHub and Hugging Face.
python3 - <<'PY'
# Re-fetch logic is embedded in measurement.json artifact URLs; compare sha256 and host ids to published rows.
import json, hashlib, urllib.request
m = json.load(open("wip/hf/H5-F3/measurement.json"))
for a in m["artifacts"]:
    data = urllib.request.urlopen(a["fetch_url"], timeout=120).read()
    print(a["id"], a["http_status"], hashlib.sha256(data).hexdigest() == a["sha256"])
PY
```

## Capability Anchors

- Direct (`2`): none
- Partial (`1`, sample): BK, BL, CP, CX, DC, DD, DE, DF, DG, DH, U, V (+2 more)

## Linked Intake Keys

- `CYBER-2026-WIP-H5-F3`
- `CYBER-2026-H5-F3-1`
- `CYBER-2026-H5-F3-2`
- `CYBER-2026-H5-F3-3`

## Existing Public References (spec)

- https://huggingface.co/staccs/Leanify-1-Kernel/blob/c935d6b862dcd2459bfeff10bec453df2567a745/receipts/kernel/conformance-407.json
- https://github.com/AnOversizedMooseWithSocks/leCore/blob/060057450573c0dd9c7daade31d256a7eb0185f0/docs/research/evidence/bench_trace_correction.json
- https://github.com/AnOversizedMooseWithSocks/leCore/blob/060057450573c0dd9c7daade31d256a7eb0185f0/docs/research/evidence/bench_verifier.json