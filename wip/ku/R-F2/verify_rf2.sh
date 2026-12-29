#!/usr/bin/env bash
# Reproducible verifier for cell R-F2 (Pinky x Pre-conflict compromise) public-evidence gap.
# Usage: bash verify_rf2.sh   -> prints timestamped checks; exit 0 = gap still present as recorded.
set -u
G=6bc859e24401e5973961f4e51ff5cbc6; REV=43247b0cc166738481a02245e4c1250d9262ce0c
ts(){ date -u +%Y-%m-%dT%H:%M:%SZ; }
pass=0; total=0
chk(){ total=$((total+1)); if [ "$2" = "$3" ]; then pass=$((pass+1)); r=OK; else r=DIFF; fi; echo "$(ts) $r $1 expected=$3 got=$2"; }
gj=$(curl -s https://api.github.com/gists/$G/$REV)
chk gist_rev_files "$(echo "$gj"|jq '.files|length')" 43
chk gist_rowR_direct0 "$(echo "$gj"|jq -r '.files["expanded-capabilities.md"].content'|grep -c '^| R Pinky.*| 0 | 5 |$')" 1
chk gist_rowR_ownerlocal "$(echo "$gj"|jq -r '.files["expanded-capabilities.md"].content'|grep -c 'Owner-local evidence, not publicly reproducible')" 1
chk gh_search_pinky "$(curl -s 'https://api.github.com/search/repositories?q=pinky+user:staccDOTsol'|jq .total_count)" 0
for r in holoio holoio-userland Cairn holosol-iaas; do
  chk "tree_pinky_paths:$r" "$(curl -s https://api.github.com/repos/staccDOTsol/$r/git/trees/main?recursive=1|jq -r '.tree[]?.path'|grep -ic pinky)" 0
done
echo "$(ts) SUMMARY $pass/$total checks match recorded gap state"
[ "$pass" = "$total" ]
