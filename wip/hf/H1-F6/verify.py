#!/usr/bin/env python3
"""Reproducible offline/CI verifier for H1-F6."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
import tempfile

from drift_revert_suite import percentile, run_suite


WIP_DIR = Path(__file__).resolve().parent


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_sha256sums(wip_dir: Path) -> list[str]:
    errs: list[str] = []
    manifest = wip_dir / "SHA256SUMS"
    if not manifest.exists():
        return ["missing SHA256SUMS"]
    lines = [ln.strip() for ln in manifest.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if not lines:
        return ["empty SHA256SUMS"]
    for ln in lines:
        parts = ln.split(None, 1)
        if len(parts) != 2:
            errs.append(f"malformed SHA256SUMS line: {ln}")
            continue
        expected_hash, rel_path = parts[0], parts[1].lstrip("*")
        target = wip_dir / rel_path
        if not target.exists():
            errs.append(f"missing file in SHA256SUMS: {rel_path}")
            continue
        actual_hash = sha256_file(target)
        if actual_hash != expected_hash:
            errs.append(f"sha256 mismatch for {rel_path}: expected {expected_hash}, got {actual_hash}")
    return errs


def verify_logs(wip_dir: Path) -> list[str]:
    errs: list[str] = []
    raw_p = wip_dir / "logs" / "drift_revert_run.jsonl"
    sum_p = wip_dir / "logs" / "drift_revert_summary.json"
    if not raw_p.exists() or not sum_p.exists():
        return ["missing logs/drift_revert_run.jsonl or logs/drift_revert_summary.json"]

    summary = json.loads(sum_p.read_text(encoding="utf-8"))
    if summary.get("raw_log_sha256") != sha256_file(raw_p):
        errs.append("summary raw_log_sha256 does not match raw JSONL")

    trials = [
        json.loads(ln)
        for ln in raw_p.read_text(encoding="utf-8").splitlines()
        if ln.strip()
    ]
    counts = summary.get("counts", {})
    if len(trials) != counts.get("total_trials"):
        errs.append(f"total_trials mismatch: {len(trials)} != {counts.get('total_trials')}")

    tp = sum(1 for t in trials if t.get("outcome") == "TP")
    fn = sum(1 for t in trials if t.get("outcome") == "FN")
    fp = sum(1 for t in trials if t.get("outcome") == "FP")
    tn = sum(1 for t in trials if t.get("outcome") == "TN")
    gate_rej = sum(1 for t in trials if t.get("outcome") == "REJECTED_FAIL_CLOSED")
    rev_fail = sum(1 for t in trials if t.get("outcome") == "REVERT_FAILED_LOGGED")

    if tp != counts.get("tp") or fn != counts.get("fn") or fp != counts.get("fp") or tn != counts.get("tn"):
        errs.append("TP/FN/FP/TN counts mismatch summary")
    if gate_rej != counts.get("gate_rejected_fail_closed") or gate_rej < 5:
        errs.append("negative fail-closed gate count mismatch or < 5")
    if rev_fail != counts.get("revert_failed_logged") or rev_fail < 1:
        errs.append("negative revert-failure count mismatch or < 1")

    pos_lat = sorted(
        t["detection_to_revert_ms"] for t in trials if t.get("category") == "positive_drift"
    )
    if round(percentile(pos_lat, 50.0), 4) != summary.get("timing_ms", {}).get("p50"):
        errs.append("p50 latency mismatch")
    if round(percentile(pos_lat, 95.0), 4) != summary.get("timing_ms", {}).get("p95"):
        errs.append("p95 latency mismatch")
    if summary.get("compute_cost", {}).get("cpu_seconds") is None:
        errs.append("missing compute_cost.cpu_seconds")
    return errs


def verify_metadata(wip_dir: Path) -> list[str]:
    errs: list[str] = []
    acc_p = wip_dir / "acceptance.json"
    rcpt_p = wip_dir / "receipt.json"
    reas_p = wip_dir / "reassess.json"
    for p in (acc_p, rcpt_p, reas_p):
        if not p.exists():
            errs.append(f"missing {p.name}")
    if errs:
        return errs

    acc = json.loads(acc_p.read_text(encoding="utf-8"))
    if acc.get("authorization", {}).get("agents_may_set_verified") is not False:
        errs.append("agents_may_set_verified must be false")
    if acc.get("result") not in ("unverified", "verified", "revoked"):
        errs.append("bad acceptance result")
    if [c.get("id") for c in acc.get("criteria", [])] != ["AC1", "AC2", "AC3", "AC4", "AC5"]:
        errs.append("criteria ids must be AC1..AC5")

    rcpt = json.loads(rcpt_p.read_text(encoding="utf-8"))
    if not rcpt.get("spawn_order_id"):
        errs.append("receipt missing spawn_order_id")
    if rcpt.get("result") not in ("unverified", "verified", "revoked"):
        errs.append("receipt bad result")

    reas = json.loads(reas_p.read_text(encoding="utf-8"))
    if not reas.get("reassess_at"):
        errs.append("reassess missing reassess_at")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", str(reas.get("reassess_at"))):
        errs.append("reassess_at format invalid")
    return errs


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify H1-F6 deliverable offline.")
    parser.add_argument("--run-fresh", action="store_true", help="Also execute a fresh suite run in temp dir.")
    args = parser.parse_args()

    errs: list[str] = []
    errs.extend(verify_sha256sums(WIP_DIR))
    errs.extend(verify_logs(WIP_DIR))
    errs.extend(verify_metadata(WIP_DIR))

    if args.run_fresh:
        with tempfile.TemporaryDirectory(prefix="h1f6_verify_") as td:
            s = run_suite(Path(td), positive_n=10, benign_n=10)
            if s["counts"]["tp"] != 10 or s["counts"]["fp"] != 0 or s["counts"]["gate_rejected_fail_closed"] != 5:
                errs.append("fresh run failed expected assertions")

    if errs:
        print("FAIL:", errs, file=sys.stderr)
        return 1
    print("PASS: H1-F6 SHA256SUMS, raw logs, denominators, and acceptance metadata verified")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
