#!/usr/bin/env python3
"""Fail-closed offline (and optional --online / --self-test-negative) verifier for wip/ku/R-F2/."""

from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

WIP_DIR = pathlib.Path(__file__).resolve().parent
HEX40 = re.compile(r"^[0-9a-f]{40}$")
HEX64 = re.compile(r"^[0-9a-f]{64}$")
ISO_UTC = re.compile(r"^20\d{2}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")

REQUIRED_FILES = [
    "GAP_AUDIT_R-F2.md",
    "README.md",
    "SHA256SUMS",
    "SHA256SUMS.f001",
    "acceptance.json",
    "reassess.json",
    "receipt.json",
    "spec.json",
    "verify_rf2.log",
    "verify_rf2.sh",
    "verify_rf2_bundle.py",
]

EXPECTED_F001 = {
    "GAP_AUDIT_R-F2.md": "4f65053fdc0647f895003eee98203a61b7ed684f300b53b71fd41ca7462b04b7",
    "verify_rf2.sh": "3a2b202e92d1863e475ab30849011d42a4eaf46e7a3d013e3aca67e06e88b9b2",
    "verify_rf2.log": "913886931def054975621a07d4b2c78e60a73d0fcfc9eafc1f37cfc81c19c493",
}


def sha256_file(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_manifest(wip_dir: pathlib.Path, manifest_name: str, expected_names: set[str]) -> tuple[list[str], int]:
    errs: list[str] = []
    manifest_path = wip_dir / manifest_name
    lines = [ln.strip() for ln in manifest_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    seen: set[str] = set()
    matched = 0
    for ln in lines:
        parts = ln.split(None, 1)
        if len(parts) != 2:
            errs.append(f"{manifest_name}: malformed line: {ln}")
            continue
        expected_hash, rel_name = parts[0], parts[1].strip()
        if not HEX64.match(expected_hash):
            errs.append(f"{manifest_name}: invalid sha256 for {rel_name}")
            continue
        target = wip_dir / rel_name
        if not target.is_file():
            errs.append(f"{manifest_name}: missing target {rel_name}")
            continue
        actual_hash = sha256_file(target)
        if actual_hash != expected_hash:
            errs.append(f"{manifest_name}: SHA256 mismatch for {rel_name}: expected {expected_hash}, got {actual_hash}")
        else:
            matched += 1
        seen.add(rel_name)
    for name in sorted(expected_names):
        if name not in seen:
            errs.append(f"{manifest_name}: missing entry for {name}")
    return errs, matched


def verify_dir(wip_dir: pathlib.Path, online: bool = False) -> tuple[list[str], dict[str, int]]:
    errs: list[str] = []
    counts = {"manifest_ok": 0, "manifest_total": 10, "f001_ok": 0, "f001_total": 3}

    for name in REQUIRED_FILES:
        if not (wip_dir / name).is_file():
            errs.append(f"missing required file: {name}")
    if errs:
        return errs, counts

    bundle_targets = {name for name in REQUIRED_FILES if name != "SHA256SUMS"}
    m_errs, m_ok = check_manifest(wip_dir, "SHA256SUMS", bundle_targets)
    errs.extend(m_errs)
    counts["manifest_ok"] = m_ok
    counts["manifest_total"] = len(bundle_targets)

    f_errs, f_ok = check_manifest(wip_dir, "SHA256SUMS.f001", set(EXPECTED_F001.keys()))
    errs.extend(f_errs)
    counts["f001_ok"] = f_ok
    counts["f001_total"] = len(EXPECTED_F001)

    for rel_name, pinned_hash in EXPECTED_F001.items():
        actual = sha256_file(wip_dir / rel_name)
        if actual != pinned_hash:
            errs.append(f"verbatim f001 mismatch for {rel_name}: expected {pinned_hash}, got {actual}")

    spec = json.loads((wip_dir / "spec.json").read_text(encoding="utf-8"))
    if spec.get("cell") != "R-F2":
        errs.append("spec.cell != R-F2")
    if spec.get("score") != 0 or spec.get("result") != "unverified":
        errs.append(f"unexpected spec score/result: {spec.get('score')}/{spec.get('result')}")
    if spec.get("no_exploit_code") is not True:
        errs.append("spec.no_exploit_code must be true")
    if spec.get("authorization", {}).get("agents_may_set_verified") is not False:
        errs.append("spec.authorization.agents_may_set_verified must be false")
    for key in ("gist_origin_revision", "gist_sync_revision", "gist_live_head_checked"):
        if not HEX40.match(str(spec.get(key, ""))):
            errs.append(f"spec.{key} must be full 40-hex SHA")

    acc = json.loads((wip_dir / "acceptance.json").read_text(encoding="utf-8"))
    if acc.get("cell") != "R-F2" or acc.get("result") != "unverified":
        errs.append("acceptance.json cell/result invalid")
    if acc.get("authorization", {}).get("agents_may_set_verified") is not False:
        errs.append("acceptance.json agents_may_set_verified must be false")
    if [c.get("id") for c in acc.get("criteria", [])] != ["AC1", "AC2", "AC3", "AC4", "AC5"]:
        errs.append("acceptance.json criteria IDs must be AC1..AC5")
    if acc.get("evidence") != []:
        errs.append("acceptance.json evidence must stay empty while result=unverified")

    rcpt = json.loads((wip_dir / "receipt.json").read_text(encoding="utf-8"))
    if rcpt.get("cell") != "R-F2" or rcpt.get("result") != "unverified":
        errs.append("receipt.json cell/result invalid")
    if rcpt.get("spawn_order_id") != "so_261225204223_1b63fc_261226015133":
        errs.append("receipt.json spawn_order_id mismatch")

    reas = json.loads((wip_dir / "reassess.json").read_text(encoding="utf-8"))
    if reas.get("cell") != "R-F2" or reas.get("result") != "unverified":
        errs.append("reassess.json cell/result invalid")
    if reas.get("original_reassess_at_missed") is not True:
        errs.append("reassess.json must record original_reassess_at_missed=true")
    if not ISO_UTC.match(str(reas.get("reassess_at", ""))):
        errs.append("reassess.json reassess_at invalid UTC timestamp")

    readme = (wip_dir / "README.md").read_text(encoding="utf-8")
    for token in (
        "baseline-diff",
        "unauthorized-change",
        "clean-state provenance",
        "handset mic/speaker",
        "0",
        "8/8",
        "43247b0cc166738481a02245e4c1250d9262ce0c",
        "0->1",
    ):
        if token.lower() not in readme.lower():
            errs.append(f"README.md missing required token: {token}")
    if "\u2014" in readme or "\u2013" in readme:
        errs.append("README.md contains disallowed em/en dash")

    log_text = (wip_dir / "verify_rf2.log").read_text(encoding="utf-8")
    if "SUMMARY 8/8 checks match recorded gap state" not in log_text:
        errs.append("verify_rf2.log missing 8/8 summary")

    if online:
        proc = subprocess.run(
            ["bash", str(wip_dir / "verify_rf2.sh")],
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode != 0:
            errs.append(f"online verify_rf2.sh exited {proc.returncode}: {proc.stdout.strip()} {proc.stderr.strip()}")
        elif "SUMMARY 8/8 checks match recorded gap state" not in proc.stdout:
            errs.append(f"online verify_rf2.sh did not report 8/8 summary: {proc.stdout.strip()}")

    return errs, counts


def run_negative_tamper_test(wip_dir: pathlib.Path) -> int:
    with tempfile.TemporaryDirectory() as tmp:
        dst = pathlib.Path(tmp) / "R-F2"
        shutil.copytree(wip_dir, dst)
        target = dst / "GAP_AUDIT_R-F2.md"
        target.write_text(target.read_text(encoding="utf-8") + "\nTAMPER_NEGATIVE_TEST\n", encoding="utf-8")
        errs, _ = verify_dir(dst, online=False)
        if not errs or not any("SHA256 mismatch for GAP_AUDIT_R-F2.md" in e for e in errs):
            print("FAIL negative tamper test did not fail closed:", errs, file=sys.stderr)
            return 1
        print("OK negative tamper test failed closed as expected:", errs[0])
        return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify wip/ku/R-F2/ public gap-audit anchor bundle.")
    ap.add_argument("--online", action="store_true", help="Also run live verify_rf2.sh (8/8 gap-state check)")
    ap.add_argument("--self-test-negative", action="store_true", help="Verify fail-closed detection on a tampered copy")
    args = ap.parse_args()

    if args.self_test_negative:
        return run_negative_tamper_test(WIP_DIR)

    errs, counts = verify_dir(WIP_DIR, online=args.online)
    mode = "online" if args.online else "offline"
    if errs:
        print(f"FAIL R-F2 ({mode}) errors={len(errs)}")
        for e in errs:
            print("  ERR:", e)
        return 1
    print(
        f"OK R-F2 ({mode}) manifest={counts['manifest_ok']}/{counts['manifest_total']} "
        f"f001={counts['f001_ok']}/{counts['f001_total']} score=0/2 anchor=0->1_gap_audit_only result=unverified"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
