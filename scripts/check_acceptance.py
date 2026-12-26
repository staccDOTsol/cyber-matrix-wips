#!/usr/bin/env python3
"""Fail-closed structural check of an acceptance.json contract (and optional receipt/reassess)."""

from __future__ import annotations

import json
import pathlib
import re
import sys


def check_contract(path: pathlib.Path) -> tuple[list[str], dict]:
    d = json.loads(path.read_text(encoding="utf-8"))
    errs: list[str] = []
    for k in ("criteria", "integrity_rules", "authorization", "revocation", "failure_handling", "evidence", "result"):
        if k not in d:
            errs.append("missing " + k)
    if d.get("result") not in ("unverified", "verified", "revoked"):
        errs.append("bad result")
    if d.get("authorization", {}).get("agents_may_set_verified") is not False:
        errs.append("agents must not set verified")
    ids = [c.get("id") for c in d.get("criteria", [])]
    if ids != ["AC1", "AC2", "AC3", "AC4", "AC5"]:
        errs.append("criteria ids " + str(ids))
    if d.get("result") == "verified":
        ev = d.get("evidence", [])
        if not ev:
            errs.append("verified with no evidence")
        for e in ev:
            if not re.fullmatch(r"[0-9a-f]{64}", str(e.get("sha256", ""))):
                errs.append("evidence sha256 bad")
            if not str(e.get("url", "")).startswith("https://"):
                errs.append("evidence url bad")
            if e.get("simulated", True):
                errs.append("simulated/unspecified evidence")
    return errs, d


def check_receipt_and_reassess(wip_dir: pathlib.Path) -> list[str]:
    errs: list[str] = []
    receipt_p = wip_dir / "receipt.json"
    reassess_p = wip_dir / "reassess.json"
    if receipt_p.exists():
        r = json.loads(receipt_p.read_text(encoding="utf-8"))
        if r.get("result") not in ("unverified", "verified", "revoked"):
            errs.append("receipt bad result")
        if not r.get("spawn_order_id"):
            errs.append("receipt missing spawn_order_id")
    if reassess_p.exists():
        ra = json.loads(reassess_p.read_text(encoding="utf-8"))
        if not ra.get("reassess_at"):
            errs.append("reassess missing reassess_at")
        if ra.get("result") not in ("unverified", "verified", "revoked"):
            errs.append("reassess bad result")
    return errs


def main() -> int:
    if len(sys.argv) < 2:
        print("usage: check_acceptance.py <path/to/acceptance.json>", file=sys.stderr)
        return 2
    p = pathlib.Path(sys.argv[1])
    errs, d = check_contract(p)
    errs.extend(check_receipt_and_reassess(p.parent))
    print("FAIL" if errs else "OK", d.get("cell"), "result=" + str(d.get("result")), errs)
    return 1 if errs else 0


if __name__ == "__main__":
    raise SystemExit(main())
