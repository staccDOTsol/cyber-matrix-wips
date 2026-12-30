# Withheld owner-local artifacts (fail-closed)

The following production files were **not** published:

| Artifact | Reason |
|---|---|
| `cairn.db` (~2.97 GiB) | Full canonical SQLite snapshot; exceeds practical public bundle size and embeds entire production graph including operator-local rows not re-scanned here for every text field. |
| `cairn.db.gz` | Same content compressed. |
| `evidence.tar.gz` | Contains full `proj_*/i*_evidence/result.txt` blobs from live projects; not re-scanned byte-for-byte for tokens, `@gmail.com`, paths, or paid-RPC payloads in this publish pass. |
| `artifacts.json` | Indexes those evidence paths; withheld with the tarball. |

Published instead: signed checkpoint metadata, per-table logical SHA-256 manifests (`logical-*.json`), signed canonical event deltas (`delta-*.ndjson.gz`), and dual-witness parity attestations (`WITNESS-PARITY-*.json`). Independent verifiers can recompute **27/27** table hashes from the manifests and verify **12/12** witness Ed25519 receipts without the withheld files.

Clean-state limit: the published checkpoint proves integrity from capture time forward against these manifests; it does not prove the fleet was uncompromised before `CHECKPOINT.json` `created_utc`.
