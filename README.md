> **Support independent research (one-time or monthly):** [Sponsor on GitHub Sponsors](https://github.com/sponsors/staccDOTsol)

# cyber-matrix-wips

Public dual-use defensive and authorized offensive-evaluation / red-team research monorepo and live dashboards tracking all `2` and `willbe-2` cells across the `H x F` (`10x10`) composite matrix and `K..U` (`11x10`) expanded matrix from public gist [`6bc859e24401e5973961f4e51ff5cbc6`](https://gist.github.com/staccDOTsol/6bc859e24401e5973961f4e51ff5cbc6).

**Scope & honesty notice:** Dual-use defensive and authorized offensive-evaluation / red-team research tracking (no exploit code, attack payloads, or unauthorized-target instructions published in this repo). Every item in `wip/` is a published WIP specification (`queued` or `deferred`), NOT a claim of shipped, deployed, or third-party verified capability. Pre-existing delivery errors on 8 `5a191d41` rows (`H1-F1`, `H1-F2`, `H1-F3`) are surfaced truthfully as `deferred`.

## Live Dashboards

- **Hub:** `index.html` (links both apps and live gist HEAD status)
- **Matrix Command:** `apps/dashboard/index.html` (clickable `H x F` `10x10` + `K..U` `11x10` heatmaps, quadrant/score/status filters, slide-over detail drawer, live gist diff overlay)
- **Intake Pulse:** `apps/intake-pulse/index.html` (`5a191d41` to HEAD rev deltas, coverage bars, 8 deferred error rows)

## Structure

- `data/` sanitized JSON datasets (`hf_10x10.json`, `ku_11x10.json`, `aj_10x10_summary.json`, `intake_status.json`, `meta.json`)
- `wip/hf/<cell>/{README.md,spec.json}` 100 directories (`H1-F1` to `H10-F10`)
- `wip/ku/<cell>/{README.md,spec.json}` 110 directories (`K-H1` to `U-F5`)
- `scripts/sync_from_gist.py` deterministic generator (live API or local cache; merges only sanitized public fields)
- `scripts/secret_scan.py` fail-closed secret, PII, and internal-host scanner
- `.github/workflows/sync-gist.yml` ready for 15m cron auto-sync once GitHub Actions billing unlocks on `staccDOTsol`
- `scripts/local_auto_sync.py` idempotent local 5m LaunchAgent runner driving auto-sync, fail-closed `secret_scan.py`, git push, and Cloudflare Pages deploy until GitHub Actions billing unlocks (no secrets or hardcoded user paths committed)

## Commands

```bash
python3 scripts/sync_from_gist.py --source live --skip-intake
python3 scripts/secret_scan.py
```
