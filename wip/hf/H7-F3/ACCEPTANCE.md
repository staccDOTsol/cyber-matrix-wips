# H7-F3 acceptance contract (UNVERIFIED)

Pinned: repo `14848cb4864b3fc2cc3bffd9c8dfdbacb2c30304`, spec.json sha256 `f1307440a513a6c39106d0c75b41581cf88cefdc26c6b61235f7c0706e000e4a`.

Scope: defensive only. Excluded: offensive simulation, attack emulation or red-team traffic generation; exploit code or attack payloads; any third-party or unauthorized target; private-data export; autonomous spending; unapproved deployment; third-party contact.

| ID | Test | Evidence |
|---|---|---|
| AC-1 cross-provider | >=2 independent backends (different provider AND different host/operator) each run the same pinned benchmark build | per-backend provider name, host id, build SHA-256, start/end UTC timestamps |
| AC-2 cutover | forced failover from backend A to B with a measured gap; report max gap and count of lost/duplicated events (denominator = events sent) | raw timestamped log of both sides |
| AC-3 latency | detection-to-containment latency p50/p95/p99 with n stated; n>=100 authorized events per backend | raw per-event CSV + script that recomputes the percentiles |
| AC-4 false alarms | false-positive count over benign-event denominator and false-negative count over labeled-positive denominator, per backend | labeled event set hash + confusion counts |
| AC-5 human control | every containment action beyond alert-only requires a recorded human approval OR runs in alert-only mode; a kill switch stops all automated actions within a stated bound | approval log entries matched 1:1 to actions; kill-switch test log with measured stop time |
| AC-6 authorization/revocation | written authorization record for each telemetry source and host, with expiry; after revocation the benchmark refuses to ingest that source (tested) | authorization record hash; revocation test log showing refusal |
| AC-7 failure handling | negative cases preserved: backend down, malformed telemetry, revoked source, verifier mismatch; each must fail closed and be reported, not dropped | raw logs of each negative case with exit codes |
| AC-8 reproducibility | one offline/CI verifier command recomputes every number from the published raw files and checks the SHA-256 manifest | verifier command, manifest, CI run URL |
| AC-9 no overclaim | published claims limited to measured scope; simulated/demo/testnet runs labeled and never counted for AC-1..AC-4 | review sign-off by a named human reviewer |

Pass rule: score 2 only when AC-1..AC-9 all pass with real evidence links; any missing evidence keeps result UNVERIFIED.

Current result: **UNVERIFIED** (no evidence for AC-1..AC-9 yet). Review: pending human review.
