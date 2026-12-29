# Gap-audit: cell R-F2 (Pinky multi-device interface x F2 Pre-conflict compromise)

Source: gist 6bc859e24401e5973961f4e51ff5cbc6 @ 43247b0cc166738481a02245e4c1250d9262ce0c (43 files).
Checked 2026-12-26 UTC. Re-run: `bash verify_rf2.sh` (exit 0 means the gap is unchanged).

## Current state: score 0/2, and that score holds
- The gist's row R is "Owner-local evidence, not publicly reproducible". It has 0 direct and 5 adjacent entries, and the F2 column is blank.
- Public anchor: none. GitHub repo search for "pinky user:staccDOTsol" returns 0 results. The trees of holoio, holoio-userland, Cairn and holosol-iaas (main branch) contain 0 Pinky paths.
- Owner-local claims, all unverified here: an AR creative-director path running on a local Arrow backend, and retained 2D AR. A handset was detected and unlocked, but the end-to-end handset mic/speaker acceptance matrix had NOT passed.

## Boundary of what this cell can claim
F2 here means defensive integrity only: detecting unauthorized change to the Pinky interface stack before any conflict happens. That covers baseline-diff snapshots, change alerts, and stated limits on what a clean-state check can prove. It does not cover compromise techniques, exploitation, or claims about other people's devices.

## Acceptance criteria
Score 1 (truthful): all of these must hold.
1. A public, commit-pinned repo or directory for Pinky exists and contains a sanitized baseline manifest: SHA-256 of every shipped interface artifact (app build, config, model and adapter ids) for each device class.
2. A verifier command anyone can run reproduces that manifest from the published artifacts, giving N/N matches with N stated.
3. At least one preserved negative case: a deliberately modified artifact that the verifier flags, with the raw log published.

Score 2 (narrow): all of the score-1 criteria, plus these.
4. A timestamped raw log of a baseline-diff run on real devices, with the denominators of devices and artifacts checked.
5. An alert path, shown by a log entry, that fires on an unauthorized change within a stated time.
6. A written clean-state provenance limit: what a matching hash does NOT prove (for example firmware below the app layer, or the supply chain of the model weights).

Separate dependency, not part of the F2 score: the row baseline still needs the end-to-end handset mic/speaker acceptance matrix to pass and be published.

## Gap compared with Tier-3 scale
Tier 3 would mean continuous, multi-device, third-party-verifiable integrity monitoring. The current state is zero public artifacts, so every criterion above is still open.

## Preserved negatives
- No public Pinky evidence exists. The 8/8 checks in verify_rf2.log record its absence, not any capability.
- The handset mic/speaker matrix had not passed, according to the gist.
