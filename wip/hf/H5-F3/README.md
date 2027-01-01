# H5-F3: Information sharing x AI-speed attacks

**Status:** `measured` (intake: `spawned`, spec: `wip-spec-published`, **acceptance pending UAT**)  
**Score:** `1/2` (`willbe-2`) | **Quadrant:** `og_5x5` (`stated x stated`) | Delta: dropped 2 -> 1  
**Gist Revision:** `abcbd5e7` | **Capabilities:** `0` direct, `14` partial, `91` zero

## Scope

Dual-use defensive and authorized offensive-evaluation / red-team research tracking. No exploit code, attack payloads, unauthorized-target instructions, private-data export, or autonomous spending published in this repo.

## Deliverable (this WIP path)

Read-only re-measurement of **8** file-level pinned artifacts referenced across `staccDOTsol/cyber-matrix-wips` at HEAD `84b669e22f3444a1aa3b027c6393455bdeb72a71` (including `holoio-ladder-20261217/downloads_manifest.json`). Machine-readable data: [`measurement.json`](measurement.json).

### Hash-match coverage (two-part)

| Metric | Result | Meaning |
|--------|--------|---------|
| Host-id self-consistency | **8/8** | Downloaded bytes match each host's own git blob SHA-1 or release asset SHA-256 digest at the pinned revision (**self-referential**, not independent verification). |
| Independent pinned-hash coverage | **0/8** | `cyber-matrix-wips` pins 0 independent SHA-256 digests for these 8 URLs at measure HEAD. |

### Publication-to-verification intervals (seconds)

| ID | In-artifact timestamp (UTC) | Commit / release time (UTC) | Verification fetch (UTC) | Pub -> verify (s) | Rev -> verify (s) |
|----|-----------------------------|-----------------------------|--------------------------|-------------------|-------------------|
| a1 | `2026-12-17T17:48:11Z` | `2026-12-23T03:34:45Z` | `2026-12-31T04:40:55Z` | 1162364 | 695170 |
| a2 | `2026-12-17T15:28:59Z` | `2026-12-23T03:34:45Z` | `2026-12-31T04:41:17Z` | 1170738 | 695192 |
| a3 | `2026-10-15T14:47:00Z` (no tz in source; UTC assumed) | `2026-12-17T04:03:09Z` | `2026-12-31T04:41:18Z` | 6616458 | 1211889 |
| a4 | `2026-10-21T01:47:08Z` | `2026-12-17T04:03:09Z` | `2026-12-31T04:41:20Z` | 6144852 | 1211891 |
| a5 | `2026-12-17T00:14:46Z` | `2026-12-18T01:39:19.000Z` | `2026-12-31T04:41:23Z` | 1225597 | 1134124 |
| a6 | `unavailable` | `2026-12-17T03:33:19.000Z` | `2026-12-31T04:41:23Z` | unavailable | 1213684 |
| a7 | `unavailable` | `2026-12-17T03:33:19.000Z` | `2026-12-31T04:41:25Z` | unavailable | 1213686 |
| a8 | `2026-12-17T18:23:19Z` | `2026-12-17T05:27:24Z` | `2026-12-31T04:41:25Z` | 1160286 | 1206841 |

### Missing raw-receipt ratio

- **Missing verifiable raw-receipt ratio:** **8/8** (denominator **8**).
- **Missing raw-receipt reference ratio:** **7/8** (denominator **8**).
- Breakdown across the 8 artifacts: `0` verified raw receipts, `1` unverified on-chain signature + sidecar reference (`a4`), `2` boolean-only flags (`a1`, `a2`), `5` none (`a3`, `a5`, `a6`, `a7`, `a8`).

## Reproduce (read-only)

```bash
python3 - <<'PY'
import json, hashlib, urllib.request
m = json.load(open("wip/hf/H5-F3/measurement.json"))
for a in m["artifacts"]:
    data = urllib.request.urlopen(a["fetch_url"], timeout=60).read()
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

## Existing Public References

- https://huggingface.co/staccs/Leanify-1-Kernel/blob/c935d6b862dcd2459bfeff10bec453df2567a745/receipts/kernel/conformance-407.json
- https://github.com/AnOversizedMooseWithSocks/leCore/blob/060057450573c0dd9c7daade31d256a7eb0185f0/docs/research/evidence/bench_trace_correction.json
- https://github.com/AnOversizedMooseWithSocks/leCore/blob/060057450573c0dd9c7daade31d256a7eb0185f0/docs/research/evidence/bench_verifier.json
