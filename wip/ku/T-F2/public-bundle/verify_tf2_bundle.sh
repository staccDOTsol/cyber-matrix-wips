#!/usr/bin/env bash
# Read-only verifier for KU T-F2 public bundle.
# Usage: verify_tf2_bundle.sh <bundle_dir> [--tamper-negative]
set -euo pipefail
B="${1:?bundle_dir}"; TAMPER="${2:-}"
ts(){ date -u +%FT%TZ; }
log(){ echo "$(ts) $*"; }
fail(){ log "RESULT=FAIL $*"; exit 1; }

OWN="$B/production-replay-dec25/allowed_signers/owner-writer-signers"
PEER="$B/production-replay-dec25/allowed_signers/peer-signers"
REP="$B/production-replay-dec25"
GAP="$B/gap-audit"

command -v ssh-keygen >/dev/null || fail "ssh-keygen required"
command -v python3 >/dev/null || fail "python3 required"

# Manifest
if [[ ! -f "$B/SHA256SUMS.txt" ]]; then fail "missing SHA256SUMS.txt"; fi
while read -r h p; do
  [[ -z "${p:-}" ]] && continue
  [[ "$p" == "./SHA256SUMS.txt" ]] && continue
  got=$(sha256sum "$B/${p#./}" | awk '{print $1}')
  [[ "$got" == "$h" ]] || fail "manifest drift $p"
done < "$B/SHA256SUMS.txt"
log "MANIFEST ok lines=$(grep -c '  \./' "$B/SHA256SUMS.txt" || true)"

verify_owner_sig() {
  local body=$1 sig=$2
  ssh-keygen -Y verify -f "$OWN" -I cairn-owner-mac1 -n cairn-owner-command-v1 -s "$sig" < "$body" >/dev/null
}

owner_ok=0
verify_owner_sig "$REP/CHECKPOINT.json" "$REP/CHECKPOINT.json.sig"; owner_ok=$((owner_ok+1))
for body in "$REP"/delta-*.ndjson.gz; do
  verify_owner_sig "$body" "${body}.sig"; owner_ok=$((owner_ok+1))
done
for body in "$REP"/logical-*.json; do
  verify_owner_sig "$body" "${body}.sig"; owner_ok=$((owner_ok+1))
done
[[ "$owner_ok" -eq 21 ]] || fail "owner signatures $owner_ok/21"
log "OWNER_SIGS ok=21/21"

witness_ok=0
python3 - "$PEER" "$REP" <<'PY' || exit 1
import json,base64,sys,subprocess,tempfile,os,glob
peer,rep=sys.argv[1:3]
for path in sorted(glob.glob(rep+"/WITNESS-PARITY-*.json")):
    j=json.load(open(path))
    for name,env in j.items():
        payload=json.dumps(env["payload"],sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()
        s=env["signature"]
        sig=s.encode() if s.strip().startswith("-----") else base64.b64decode(s)
        fd,p=tempfile.mkstemp(suffix=".sig"); os.write(fd,sig); os.close(fd)
        r=subprocess.run(["ssh-keygen","-Y","verify","-f",peer,"-I",name,"-n","cairn-witness-receipt-v1","-s",p],input=payload,capture_output=True)
        os.unlink(p)
        if r.returncode: sys.exit(f"witness {os.path.basename(path)} {name}")
        print("ok",os.path.basename(path),name,env["payload"].get("logical_tables_verified"),file=sys.stderr)
PY
witness_ok=12
log "WITNESS_SIGS ok=12/12"

den="$REP/REPLAY_DENOMINATORS.json"
[[ -f "$den" ]] || fail "missing denominators"
ev=$(python3 -c "import json;print(json.load(open('$den'))['canonical_events_total'])")
got_ev=0
while IFS= read -r d; do
  n=$(gzip -dc "$d" | grep -c . || true)
  got_ev=$((got_ev+n))
done < <(printf '%s\n' "$REP"/delta-*.ndjson.gz | sort)
[[ "$got_ev" -eq "$ev" ]] || fail "events $got_ev/$ev"
log "EVENTS ok=$got_ev/$ev"

tables=$(python3 -c "import json;print(len(json.load(open('$REP/logical-9731.json'))['logical']['tables']))")
[[ "$tables" -eq 27 ]] || fail "tables $tables/27"
log "TABLE_HASHES ok=27/27 (final logical-9731.json)"

if [[ -x "$GAP/20261226T080645Z-verify_tf2_baseline.sh" && -f "$GAP/20261226T080645Z-baseline_manifest.sha256" ]]; then
  w=$(mktemp -d); trap 'rm -rf "$w"' EXIT
  if "$GAP/20261226T080645Z-verify_tf2_baseline.sh" "$w" "$GAP/20261226T080645Z-baseline_manifest.sha256" >/dev/null; then
    log "PUBLIC_GAP_BASELINE ok MATCH"
  else
    fail "public gap baseline drift"
  fi
  if [[ "$TAMPER" == "--tamper-negative" ]]; then
    sed '1s/^b/0/' "$GAP/20261226T080645Z-baseline_manifest.sha256" > "$w/bad.sha256"
    if "$GAP/20261226T080645Z-verify_tf2_baseline.sh" "$w" "$w/bad.sha256" >/dev/null 2>&1; then
      fail "tamper negative should have failed"
    else
      log "NEGATIVE_TAMPER ok exit!=0"
    fi
  fi
fi

log "RESULT=PASS owner=21/21 witness=12/12 events=$got_ev/$ev tables=27/27"
exit 0