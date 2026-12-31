#!/usr/bin/env python3
"""Scoped, benign host/control drift-revert suite for H1-F6.

Measures millisecond detection-to-revert latency, true/false positive rates
with exact denominators, and local CPU compute cost on an isolated control
directory. Enforces default-deny access-control gates (TTL, revocation,
scope, policy hash) and preserves negative/failed cases in raw logs.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import stat
import sys
import tempfile
import time
from typing import Any


SCHEMA_LOG = "h1-f6.drift-revert.trial/v1"
SCHEMA_SUMMARY = "h1-f6.drift-revert.summary/v1"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")


@dataclass(frozen=True)
class PolicyGate:
    receipt_id: str
    scope_dir: Path
    allowed_actions: tuple[str, ...]
    issued_at_epoch: float
    expires_at_epoch: float
    revoked: bool
    policy_sha256: str


def validate_policy_gate(
    gate: PolicyGate,
    action: str,
    target: Path,
    expected_policy_sha256: str,
    now_epoch: float | None = None,
) -> tuple[bool, str]:
    """Fail-closed access-control gate check."""
    now = time.time() if now_epoch is None else now_epoch
    if gate.revoked:
        return False, "policy_revoked"
    if now >= gate.expires_at_epoch:
        return False, "policy_expired"
    if gate.policy_sha256 != expected_policy_sha256:
        return False, "policy_hash_mismatch"
    if action not in gate.allowed_actions:
        return False, "action_not_allowed"
    try:
        resolved_target = target.resolve()
        resolved_scope = gate.scope_dir.resolve()
        resolved_target.relative_to(resolved_scope)
    except ValueError:
        return False, "target_outside_scope"
    return True, "ok"


def detect_and_revert_once(
    control_dir: Path,
    baseline: dict[str, tuple[str, int]],
    quarantine_dir: Path,
    gate: PolicyGate,
    expected_policy_sha256: str,
) -> dict[str, Any]:
    """Scan control_dir against pinned baseline and revert any drift."""
    t_detect_start = time.perf_counter_ns()
    drifts: list[dict[str, str]] = []

    current_files = {
        p.name: p
        for p in sorted(control_dir.iterdir())
        if p.is_file()
    }

    for fname, (expected_hash, expected_mode) in baseline.items():
        fpath = control_dir / fname
        if fname not in current_files:
            drifts.append({"file": fname, "kind": "missing_file"})
            continue
        actual_mode = stat.S_IMODE(fpath.stat().st_mode)
        if actual_mode != expected_mode:
            drifts.append({"file": fname, "kind": "mode_drift"})
        actual_hash = sha256_file(fpath)
        if actual_hash != expected_hash:
            drifts.append({"file": fname, "kind": "content_drift"})

    for fname, fpath in current_files.items():
        if fname not in baseline:
            drifts.append({"file": fname, "kind": "unexpected_file"})

    t_detect_end = time.perf_counter_ns()
    detected = len(drifts) > 0
    reverted = False
    revert_error: str | None = None
    t_revert_end = t_detect_end

    if detected:
        allowed, reason = validate_policy_gate(
            gate, "revert_drift", control_dir, expected_policy_sha256
        )
        if not allowed:
            return {
                "detected": True,
                "reverted": False,
                "gate_rejected": reason,
                "drifts": drifts,
                "detection_ms": (t_detect_end - t_detect_start) / 1e6,
                "revert_ms": 0.0,
                "detection_to_revert_ms": (t_detect_end - t_detect_start) / 1e6,
            }
        try:
            for d in drifts:
                fname = d["file"]
                fpath = control_dir / fname
                kind = d["kind"]
                if kind == "unexpected_file" and fpath.exists():
                    quarantine_dir.mkdir(parents=True, exist_ok=True)
                    shutil.move(str(fpath), str(quarantine_dir / f"{fname}.{time.time_ns()}"))
                elif kind in ("mode_drift", "content_drift", "missing_file"):
                    expected_hash, expected_mode = baseline[fname]
                    if kind in ("content_drift", "missing_file"):
                        baseline_blob = (quarantine_dir.parent / "baseline_store" / fname).read_bytes()
                        fpath.write_bytes(baseline_blob)
                    os.chmod(fpath, expected_mode)
            reverted = True
        except OSError as exc:
            reverted = False
            revert_error = f"os_error:{exc.errno}"
        t_revert_end = time.perf_counter_ns()

    return {
        "detected": detected,
        "reverted": reverted,
        "revert_error": revert_error,
        "drifts": drifts,
        "detection_ms": (t_detect_end - t_detect_start) / 1e6,
        "revert_ms": (t_revert_end - t_detect_end) / 1e6,
        "detection_to_revert_ms": (t_revert_end - t_detect_start) / 1e6,
    }


def percentile(sorted_vals: list[float], pct: float) -> float:
    if not sorted_vals:
        return 0.0
    if len(sorted_vals) == 1:
        return sorted_vals[0]
    idx = (len(sorted_vals) - 1) * (pct / 100.0)
    lo = int(idx)
    hi = min(lo + 1, len(sorted_vals) - 1)
    frac = idx - lo
    return sorted_vals[lo] * (1.0 - frac) + sorted_vals[hi] * frac


def run_suite(
    out_dir: Path,
    positive_n: int = 25,
    benign_n: int = 25,
) -> dict[str, Any]:
    """Execute positive drift, benign non-drift, and negative gate/revert trials."""
    out_dir.mkdir(parents=True, exist_ok=True)
    raw_log_path = out_dir / "drift_revert_run.jsonl"
    summary_path = out_dir / "drift_revert_summary.json"

    trials: list[dict[str, Any]] = []
    cpu_total_start = time.process_time()

    with tempfile.TemporaryDirectory(prefix="h1f6_sandbox_") as tmp_root_str:
        tmp_root = Path(tmp_root_str)
        control_dir = tmp_root / "control"
        baseline_store = tmp_root / "baseline_store"
        quarantine_dir = tmp_root / "quarantine"
        telemetry_dir = tmp_root / "telemetry"
        control_dir.mkdir()
        baseline_store.mkdir()
        quarantine_dir.mkdir()
        telemetry_dir.mkdir()

        # Seed two benign control files
        seed_files = {
            "policy.conf": (b"mode=enforcing\nmax_ttl=3600\n", 0o600),
            "allowlist.txt": (b"scope=isolated_sandbox\n", 0o644),
        }
        baseline: dict[str, tuple[str, int]] = {}
        for fname, (blob, mode) in seed_files.items():
            p = control_dir / fname
            p.write_bytes(blob)
            os.chmod(p, mode)
            (baseline_store / fname).write_bytes(blob)
            baseline[fname] = (sha256_bytes(blob), mode)

        policy_sha = sha256_bytes(json.dumps(sorted(baseline.items())).encode("utf-8"))
        now = time.time()
        valid_gate = PolicyGate(
            receipt_id="rcpt-local-h1f6",
            scope_dir=control_dir,
            allowed_actions=("revert_drift",),
            issued_at_epoch=now,
            expires_at_epoch=now + 600.0,
            revoked=False,
            policy_sha256=policy_sha,
        )

        # 1. Positive drift trials (TP/FN)
        for i in range(positive_n):
            cpu_s = time.process_time()
            kind = i % 3
            if kind == 0:
                os.chmod(control_dir / "policy.conf", 0o666)
                mutation = "chmod_0666_policy_conf"
            elif kind == 1:
                (control_dir / "allowlist.txt").write_bytes(b"scope=tampered\n")
                mutation = "content_tamper_allowlist"
            else:
                (control_dir / f"rogue_{i}.tmp").write_bytes(b"unexpected")
                mutation = "unexpected_file_drop"

            res = detect_and_revert_once(
                control_dir, baseline, quarantine_dir, valid_gate, policy_sha
            )
            cpu_e = time.process_time()
            outcome = "TP" if (res["detected"] and res["reverted"]) else "FN"
            trials.append({
                "schema": SCHEMA_LOG,
                "trial_id": f"pos_{i:03d}",
                "category": "positive_drift",
                "mutation": mutation,
                "timestamp_utc": utc_now_iso(),
                "detected": res["detected"],
                "reverted": res["reverted"],
                "outcome": outcome,
                "detection_ms": round(res["detection_ms"], 4),
                "revert_ms": round(res["revert_ms"], 4),
                "detection_to_revert_ms": round(res["detection_to_revert_ms"], 4),
                "cpu_ms": round((cpu_e - cpu_s) * 1000.0, 4),
            })

        # 2. Benign non-drift trials (TN/FP)
        for i in range(benign_n):
            cpu_s = time.process_time()
            op = i % 3
            if op == 0:
                _ = (control_dir / "policy.conf").read_bytes()
                action_label = "authorized_read_policy"
            elif op == 1:
                with (telemetry_dir / "audit.log").open("a", encoding="utf-8") as af:
                    af.write(f"benign_event={i}\n")
                action_label = "append_outside_control_dir"
            else:
                os.utime(control_dir / "allowlist.txt", None)
                action_label = "benign_mtime_touch"

            res = detect_and_revert_once(
                control_dir, baseline, quarantine_dir, valid_gate, policy_sha
            )
            cpu_e = time.process_time()
            outcome = "FP" if res["detected"] else "TN"
            trials.append({
                "schema": SCHEMA_LOG,
                "trial_id": f"ben_{i:03d}",
                "category": "benign_control",
                "mutation": action_label,
                "timestamp_utc": utc_now_iso(),
                "detected": res["detected"],
                "reverted": res["reverted"],
                "outcome": outcome,
                "detection_ms": round(res["detection_ms"], 4),
                "revert_ms": round(res["revert_ms"], 4),
                "detection_to_revert_ms": round(res["detection_to_revert_ms"], 4),
                "cpu_ms": round((cpu_e - cpu_s) * 1000.0, 4),
            })

        # 3. Negative fail-closed gate checks
        negative_cases = [
            (
                "neg_revoked",
                PolicyGate("rcpt-rev", control_dir, ("revert_drift",), now, now + 600, True, policy_sha),
                "revert_drift",
                control_dir,
                policy_sha,
                "policy_revoked",
            ),
            (
                "neg_expired",
                PolicyGate("rcpt-exp", control_dir, ("revert_drift",), now - 700, now - 10, False, policy_sha),
                "revert_drift",
                control_dir,
                policy_sha,
                "policy_expired",
            ),
            (
                "neg_hash_mismatch",
                valid_gate,
                "revert_drift",
                control_dir,
                "0" * 64,
                "policy_hash_mismatch",
            ),
            (
                "neg_action_denied",
                valid_gate,
                "delete_host",
                control_dir,
                policy_sha,
                "action_not_allowed",
            ),
            (
                "neg_outside_scope",
                valid_gate,
                "revert_drift",
                tmp_root / "outside_target",
                policy_sha,
                "target_outside_scope",
            ),
        ]
        for tid, g, act, tgt, exp_sha, expected_reason in negative_cases:
            cpu_s = time.process_time()
            allowed, reason = validate_policy_gate(g, act, tgt, exp_sha)
            cpu_e = time.process_time()
            trials.append({
                "schema": SCHEMA_LOG,
                "trial_id": tid,
                "category": "negative_gate",
                "mutation": expected_reason,
                "timestamp_utc": utc_now_iso(),
                "detected": False,
                "reverted": False,
                "gate_allowed": allowed,
                "gate_reason": reason,
                "outcome": "REJECTED_FAIL_CLOSED" if (not allowed and reason == expected_reason) else "GATE_FAILURE",
                "detection_ms": 0.0,
                "revert_ms": 0.0,
                "detection_to_revert_ms": 0.0,
                "cpu_ms": round((cpu_e - cpu_s) * 1000.0, 4),
            })

        # 4. Intentional revert-failure case (preserved in logs, not hidden)
        cpu_s = time.process_time()
        rogue_locked = control_dir / "rogue_locked.tmp"
        rogue_locked.write_bytes(b"locked_unexpected")
        os.chmod(control_dir, 0o555)
        try:
            res = detect_and_revert_once(
                control_dir, baseline, quarantine_dir, valid_gate, policy_sha
            )
        finally:
            os.chmod(control_dir, 0o755)
            if rogue_locked.exists():
                rogue_locked.unlink()
        cpu_e = time.process_time()
        trials.append({
            "schema": SCHEMA_LOG,
            "trial_id": "neg_revert_readonly_dir",
            "category": "negative_revert_fail",
            "mutation": "readonly_control_dir_blocks_write",
            "timestamp_utc": utc_now_iso(),
            "detected": res["detected"],
            "reverted": res["reverted"],
            "revert_error": res.get("revert_error"),
            "outcome": "REVERT_FAILED_LOGGED" if (res["detected"] and not res["reverted"]) else "UNEXPECTED_REVERT",
            "detection_ms": round(res["detection_ms"], 4),
            "revert_ms": round(res["revert_ms"], 4),
            "detection_to_revert_ms": round(res["detection_to_revert_ms"], 4),
            "cpu_ms": round((cpu_e - cpu_s) * 1000.0, 4),
        })

    cpu_total_s = time.process_time() - cpu_total_start

    raw_log_path.write_text(
        "\n".join(json.dumps(t, sort_keys=True) for t in trials) + "\n",
        encoding="utf-8",
    )

    tp = sum(1 for t in trials if t["outcome"] == "TP")
    fn = sum(1 for t in trials if t["outcome"] == "FN")
    fp = sum(1 for t in trials if t["outcome"] == "FP")
    tn = sum(1 for t in trials if t["outcome"] == "TN")
    gate_rejected = sum(1 for t in trials if t["outcome"] == "REJECTED_FAIL_CLOSED")
    revert_failed_logged = sum(1 for t in trials if t["outcome"] == "REVERT_FAILED_LOGGED")

    pos_latencies = sorted(
        t["detection_to_revert_ms"] for t in trials if t["category"] == "positive_drift"
    )
    total_alerts = tp + fp

    summary = {
        "schema": SCHEMA_SUMMARY,
        "cell": "H1-F6",
        "generated_at_utc": utc_now_iso(),
        "scope_disclaimer": "Isolated local temporary control-directory workload only; no universal defensive efficacy inferred.",
        "environment": {
            "os": platform.system(),
            "release": platform.release(),
            "machine": platform.machine(),
            "python_version": platform.python_version(),
        },
        "counts": {
            "total_trials": len(trials),
            "positive_drift_n": positive_n,
            "benign_control_n": benign_n,
            "negative_gate_n": 5,
            "negative_revert_fail_n": 1,
            "tp": tp,
            "fn": fn,
            "fp": fp,
            "tn": tn,
            "gate_rejected_fail_closed": gate_rejected,
            "revert_failed_logged": revert_failed_logged,
        },
        "timing_ms": {
            "unit": "milliseconds_wall_clock",
            "n": len(pos_latencies),
            "min": round(min(pos_latencies), 4) if pos_latencies else None,
            "p50": round(percentile(pos_latencies, 50.0), 4),
            "p95": round(percentile(pos_latencies, 95.0), 4),
            "p99": round(percentile(pos_latencies, 99.0), 4),
            "max": round(max(pos_latencies), 4) if pos_latencies else None,
        },
        "false_positive_rate": {
            "fp": fp,
            "tn": tn,
            "benign_denominator": fp + tn,
            "benign_fp_rate": round(fp / (fp + tn), 6) if (fp + tn) else None,
            "total_alerts": total_alerts,
            "alert_fp_rate": round(fp / total_alerts, 6) if total_alerts else None,
        },
        "compute_cost": {
            "cpu_seconds": round(cpu_total_s, 6),
            "usd_billed": 0.0,
            "billing_note": "Local workstation CPU execution; zero cloud USD spend.",
        },
        "raw_log_file": "logs/drift_revert_run.jsonl",
        "raw_log_sha256": sha256_file(raw_log_path),
    }

    summary_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    return summary


def main() -> int:
    parser = argparse.ArgumentParser(description="Run H1-F6 benign drift-revert suite.")
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=Path(__file__).resolve().parent / "logs",
        help="Output directory for raw JSONL log and summary JSON.",
    )
    parser.add_argument("--positive-n", type=int, default=25)
    parser.add_argument("--benign-n", type=int, default=25)
    args = parser.parse_args()

    summary = run_suite(args.out_dir, positive_n=args.positive_n, benign_n=args.benign_n)
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
