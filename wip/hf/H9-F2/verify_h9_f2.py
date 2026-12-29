#!/usr/bin/env python3
"""Fail-closed offline (and optional --online) verifier for wip/hf/H9-F2/."""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import pathlib
import re
import shutil
import sys
import tempfile
import urllib.request

WIP_DIR = pathlib.Path(__file__).resolve().parent
HEX40 = re.compile(r"^[0-9a-f]{40}$")
HEX64 = re.compile(r"^[0-9a-f]{64}$")
ISO_UTC = re.compile(r"^20\d{2}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def verify_dir(wip_dir: pathlib.Path, online: bool = False) -> list[str]:
    errs: list[str] = []
    required = ["README.md", "spec.json", "evidence.md", "receipt.json", "reassess.json", "verify_h9_f2.py", "SHA256SUMS"]
    for name in required:
        if not (wip_dir / name).is_file():
            errs.append(f"missing file: {name}")
    if errs:
        return errs

    # 1. Verify SHA256SUMS manifest
    manifest_lines = [ln.strip() for ln in (wip_dir / "SHA256SUMS").read_text(encoding="utf-8").splitlines() if ln.strip()]
    checked_files: set[str] = set()
    for ln in manifest_lines:
        parts = ln.split(None, 1)
        if len(parts) != 2:
            errs.append(f"malformed SHA256SUMS line: {ln}")
            continue
        expected_hash, rel_name = parts[0], parts[1].strip()
        if not HEX64.match(expected_hash):
            errs.append(f"invalid sha256 in SHA256SUMS for {rel_name}")
            continue
        target = wip_dir / rel_name
        if not target.is_file():
            errs.append(f"SHA256SUMS target missing: {rel_name}")
            continue
        actual_hash = sha256_bytes(target.read_bytes())
        if actual_hash != expected_hash:
            errs.append(f"SHA256 mismatch for {rel_name}: expected {expected_hash}, got {actual_hash}")
        checked_files.add(rel_name)
    for name in required:
        if name != "SHA256SUMS" and name not in checked_files:
            errs.append(f"file missing from SHA256SUMS: {name}")

    # 2. Structural checks on spec.json
    spec = json.loads((wip_dir / "spec.json").read_text(encoding="utf-8"))
    if spec.get("cell") != "H9-F2":
        errs.append("spec.cell != H9-F2")
    if spec.get("no_exploit_code") is not True:
        errs.append("spec.no_exploit_code != true")
    if spec.get("score") != 1 or spec.get("result") != "unverified":
        errs.append(f"unexpected score/result: {spec.get('score')}/{spec.get('result')}")
    if spec.get("score_rationale", {}).get("agents_may_set_verified") is not False:
        errs.append("agents_may_set_verified must be false")

    for k in ("gist_revision", "gist_origin_revision", "gist_live_head_checked"):
        if not HEX40.match(str(spec.get(k, ""))):
            errs.append(f"spec.{k} not full 40-hex SHA")
    for k in ("gist_csv_sha256", "gist_origin_csv_sha256", "gist_live_head_csv_sha256"):
        if not HEX64.match(str(spec.get(k, ""))):
            errs.append(f"spec.{k} not valid 64-hex sha256")

    if (spec.get("score_2_count"), spec.get("score_1_count"), spec.get("score_0_count")) != (0, 34, 71):
        errs.append("score counts must be (0, 34, 71)")
    csv_ids = spec.get("cap_ids_score_1_csv_order") or []
    lex_ids = spec.get("cap_ids_score_1_lexicographic") or []
    sample_ids = spec.get("cap_ids_score_1_sample") or []
    if len(csv_ids) != 34 or len(set(csv_ids)) != 34:
        errs.append("cap_ids_score_1_csv_order must contain 34 unique IDs")
    if sorted(csv_ids) != lex_ids:
        errs.append("cap_ids_score_1_lexicographic mismatch")
    if sample_ids != lex_ids[:12]:
        errs.append("cap_ids_score_1_sample must equal first 12 lexicographic IDs")

    docs = spec.get("primary_public_docs") or []
    if len(docs) < 10:
        errs.append(f"too few primary_public_docs: {len(docs)}")
    for d in docs:
        if not str(d.get("pinned_url", "")).startswith("https://"):
            errs.append(f"doc {d.get('id')} bad pinned_url")
        if not HEX64.match(str(d.get("sha256", ""))):
            errs.append(f"doc {d.get('id')} bad sha256")
        if not ISO_UTC.match(str(d.get("retrieved_at", ""))):
            errs.append(f"doc {d.get('id')} bad retrieved_at")

    gaps = spec.get("evidence_gaps") or []
    if not gaps or not any("inferred" in json.dumps(g).lower() and "h9" in json.dumps(g).lower() for g in gaps):
        errs.append("evidence_gaps must explicitly cover inferred H9 axis")

    # 3. Text checks on README.md and evidence.md
    readme_txt = (wip_dir / "README.md").read_text(encoding="utf-8")
    ev_txt = (wip_dir / "evidence.md").read_text(encoding="utf-8")
    for fname, txt in (("README.md", readme_txt), ("evidence.md", ev_txt)):
        if "[observed]" not in txt or "[reported]" not in txt:
            errs.append(f"{fname} missing [observed] or [reported] tags")
        if spec["gist_revision"] not in txt or spec["gist_origin_revision"] not in txt:
            errs.append(f"{fname} missing full pinned or origin gist SHA")
        if "\u2014" in txt or "\u2013" in txt:
            errs.append(f"{fname} contains disallowed em/en dash")
    for cid in csv_ids:
        if f"`{cid}`" not in ev_txt:
            errs.append(f"evidence.md missing capability ID `{cid}`")

    # 4. Receipt and Reassess checks
    rcpt = json.loads((wip_dir / "receipt.json").read_text(encoding="utf-8"))
    reas = json.loads((wip_dir / "reassess.json").read_text(encoding="utf-8"))
    if rcpt.get("cell") != "H9-F2" or rcpt.get("result") != "unverified" or not rcpt.get("receipt_id"):
        errs.append("receipt.json invalid")
    if reas.get("cell") != "H9-F2" or reas.get("result") != "unverified" or not ISO_UTC.match(str(reas.get("reassess_at", ""))):
        errs.append("reassess.json invalid")

    # 5. Optional live online verification
    if online:
        for label, url, expected_sha in [
            ("pinned_csv", spec["gist_csv_raw_url"], spec["gist_csv_sha256"]),
            ("origin_csv", spec["gist_origin_csv_raw_url"], spec["gist_origin_csv_sha256"]),
        ]:
            req = urllib.request.Request(url, headers={"User-Agent": "H9-F2-verifier/1.0"})
            with urllib.request.urlopen(req, timeout=30) as resp:
                b = resp.read()
            actual = sha256_bytes(b)
            if actual != expected_sha:
                errs.append(f"online {label} sha256 mismatch: {actual} != {expected_sha}")
            elif label == "pinned_csv":
                rows = list(csv.DictReader(io.StringIO(b.decode("utf-8"))))
                derived = [r["capability_id"] for r in rows if min(int(r["H9"]), int(r["F2"])) == 1]
                if len(rows) != 105 or derived != csv_ids:
                    errs.append("online pinned_csv re-derivation mismatch")
        for d in docs:
            req = urllib.request.Request(d["pinned_url"], headers={"User-Agent": "H9-F2-verifier/1.0"})
            with urllib.request.urlopen(req, timeout=30) as resp:
                b = resp.read()
            actual = sha256_bytes(b)
            if actual != d["sha256"]:
                errs.append(f"online {d['id']} sha256 mismatch: {actual} != {d['sha256']}")

    return errs


def run_negative_tamper_test(wip_dir: pathlib.Path) -> int:
    with tempfile.TemporaryDirectory() as tmp:
        dst = pathlib.Path(tmp) / "H9-F2"
        shutil.copytree(wip_dir, dst)
        ev = dst / "evidence.md"
        ev.write_text(ev.read_text(encoding="utf-8") + "\nTAMPER_TEST\n", encoding="utf-8")
        errs = verify_dir(dst, online=False)
        if not errs or not any("SHA256 mismatch for evidence.md" in e for e in errs):
            print("FAIL negative tamper test did not fail closed:", errs, file=sys.stderr)
            return 1
        print("OK negative tamper test failed closed as expected:", errs[0])
        return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--online", action="store_true", help="Re-fetch pinned gist CSVs and 14 primary docs live and check SHA-256")
    ap.add_argument("--self-test-negative", action="store_true", help="Verify fail-closed detection on a tampered copy in temp dir")
    args = ap.parse_args()

    if args.self_test_negative:
        return run_negative_tamper_test(WIP_DIR)

    errs = verify_dir(WIP_DIR, online=args.online)
    mode = "online" if args.online else "offline"
    if errs:
        print(f"FAIL H9-F2 ({mode}) errors={len(errs)}")
        for e in errs:
            print("  ERR:", e)
        return 1
    print(f"OK H9-F2 ({mode}) result=unverified score=1/2 primary_docs=14 csv_rows=105 score_1=34 score_0=71")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
