#!/usr/bin/env bash
# Reproducible baseline-diff integrity check for T-F2 sources.
# Usage: verify_tf2_baseline.sh <workdir> [baseline_manifest]
# Exit 0 = matches baseline (or baseline created), 1 = drift detected.
set -euo pipefail
W="${1:?workdir}"; BASE="${2:-}"
GIST=6bc859e24401e5973961f4e51ff5cbc6; GREV=43247b0cc166738481a02245e4c1250d9262ce0c
REPO=https://github.com/staccDOTsol/Cairn; RREV=becbecbc7f6faf48f479a1cec7be44d90729f295
mkdir -p "$W/gist" "$W/repo"
ts=$(date -u +%FT%TZ)
curl -sf "https://api.github.com/gists/$GIST/$GREV" -o "$W/gist.json"
python3 -I - "$W/gist.json" "$W/gist" <<'PY'
import json,sys,os
m=json.load(open(sys.argv[1]))
for k,v in m["files"].items():
    open(os.path.join(sys.argv[2],os.path.basename(k)),"w").write(v["content"] or "")
PY
if [ ! -d "$W/repo/.git" ]; then
  git -C "$W/repo" init -q; git -C "$W/repo" remote add o "$REPO"
fi
git -C "$W/repo" fetch -q --depth 1 o "$RREV"
git -C "$W/repo" checkout -q --detach FETCH_HEAD
test "$(git -C "$W/repo" rev-parse HEAD)" = "$RREV"
M="$W/manifest.sha256"
{ (cd "$W" && find gist -type f -print0 | sort -z | xargs -0 sha256sum)
  (cd "$W/repo" && git ls-files -z | sort -z | xargs -0 sha256sum | sed 's#  #  repo/#'); } > "$M"
echo "$ts files=$(wc -l < "$M") manifest_sha256=$(sha256sum "$M" | cut -c1-64)"
if [ -n "$BASE" ]; then
  if diff <(sort -k2 "$BASE") <(sort -k2 "$M") > "$W/drift.diff"; then
    echo "$ts RESULT=MATCH baseline=$(wc -l < "$BASE")"; exit 0
  else
    echo "$ts RESULT=DRIFT changed_lines=$(grep -c '^[<>]' "$W/drift.diff")"; head -6 "$W/drift.diff"; exit 1
  fi
fi
