#!/usr/bin/env python3
"""Deterministic generator for cyber-matrix-wips.

Reads the public capability gist (live API or local cache) and merges ONLY
sanitized public fields from local intake.jsonl (or preserves existing
sanitized intake metadata in data/*.json when running in GitHub Actions).
"""

from __future__ import annotations

import argparse
import collections
import csv
import datetime as dt
import hashlib
import io
import json
import os
import pathlib
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

GIST_ID = "6bc859e24401e5973961f4e51ff5cbc6"
REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
DEFAULT_CACHE_DIR = pathlib.Path(
    os.environ.get("GIST_FILES_DIR", str(REPO_ROOT / ".cache" / "gist_files"))
)
DEFAULT_INTAKE_PATH = pathlib.Path.home() / ".unreal-agent" / "intake" / "intake.jsonl"
BASELINE_REV = "5a191d41"
DATA_DIR = REPO_ROOT / "data"
WIP_DIR = REPO_ROOT / "wip"

HOPE_LABELS = {
    "H1": ("Machine-speed defense", "stated"),
    "H2": ("Outage resilience", "stated"),
    "H3": ("Frontier-model fluency", "stated"),
    "H4": ("Buy outcomes", "stated"),
    "H5": ("Information sharing", "stated"),
    "H6": ("Lower unit cost", "inferred"),
    "H7": ("Diversified supply", "inferred"),
    "H8": ("Independent auditability", "inferred"),
    "H9": ("Accountable delegation", "inferred"),
    "H10": ("Access to expertise", "inferred"),
}

FEAR_LABELS = {
    "F1": ("Model theft/tampering", "stated"),
    "F2": ("Pre-conflict compromise", "stated"),
    "F3": ("AI-speed attacks", "stated"),
    "F4": ("Slow delivery/bureaucracy", "stated"),
    "F5": ("Vulnerable external deps", "stated"),
    "F6": ("Asymmetric diffusion", "inferred"),
    "F7": ("Expertise outside procurement", "inferred"),
    "F8": ("Opacity and false confidence", "inferred"),
    "F9": ("Unaccountable delegation", "inferred"),
    "F10": ("Resource waste/fragility", "inferred"),
}

ALLOWED_REF_HOSTS = {
    "github.com",
    "gist.github.com",
    "huggingface.co",
    "raw.githubusercontent.com",
    "gist.githubusercontent.com",
}

FORBIDDEN_TEXT_PATTERNS = [
    re.compile(r"/Users/"),
    re.compile(r"/home/"),
    re.compile(r"\.unreal-agent"),
    re.compile(r"cairn\.db"),
    re.compile(r"\b100\.(6[4-9]|[7-9]\d|1[01]\d|12[0-7])\.\d{1,3}\.\d{1,3}\b"),
    re.compile(r"\b192\.168\.\d{1,3}\.\d{1,3}\b"),
    re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
    re.compile(r"\b(sk-|ghp_|gho_|github_pat_|hs_|hf_|hk_)[A-Za-z0-9_-]{8,}"),
]

ALLOWED_ERROR_FIELDS = ("hint_error", "triage_intent_error")


def sanitize_url(url: Any) -> str | None:
    if not isinstance(url, str):
        return None
    u = url.strip()
    if not u.startswith("https://"):
        return None
    parsed = urllib.parse.urlparse(u)
    if parsed.hostname not in ALLOWED_REF_HOSTS:
        return None
    # Strip query/fragment to avoid ever copying tokens
    clean = urllib.parse.urlunparse(("https", parsed.netloc, parsed.path, "", "", ""))
    if any(p.search(clean) for p in FORBIDDEN_TEXT_PATTERNS):
        return None
    return clean


def sanitize_text(val: Any, max_len: int = 420) -> str:
    if not isinstance(val, str):
        return ""
    s = " ".join(val.split())
    # Never copy em/en dashes or double hyphens in prose output
    s = s.replace("\u2014", ", ").replace("\u2013", "-").replace("--", " ")
    # Scrub forbidden patterns if encountered unexpectedly
    if any(p.search(s) for p in FORBIDDEN_TEXT_PATTERNS):
        return ""
    if len(s) > max_len:
        s = s[: max_len - 3].rstrip() + "..."
    return s


def sanitize_error_code(val: Any) -> str:
    if not isinstance(val, str):
        return ""
    s = val.strip()
    # Keep only crisp public diagnostic messages without paths or IPs
    if len(s) > 80:
        s = s[:77] + "..."
    if any(p.search(s) for p in FORBIDDEN_TEXT_PATTERNS):
        return "delivery-error"
    return s.replace("--", " ")


def extract_section(text: str, start_marker: str, end_markers: list[str]) -> str:
    if not isinstance(text, str):
        return ""
    idx = text.find(start_marker)
    if idx < 0:
        return ""
    rest = text[idx + len(start_marker) :].lstrip()
    end = len(rest)
    for m in end_markers:
        pos = rest.find(m)
        if pos >= 0 and pos < end:
            end = pos
    res = sanitize_text(rest[:end].rstrip(". "), 380)
    if res and res[0].islower():
        res = res[0].upper() + res[1:]
    return res


def fetch_json(url: str, timeout: int = 30) -> dict[str, Any]:
    headers = {
        "User-Agent": "cyber-matrix-wips-sync/1.0",
        "Accept": "application/vnd.github+json",
    }
    tok = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if tok:
        headers["Authorization"] = f"Bearer {tok}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_text(url: str, timeout: int = 30) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "cyber-matrix-wips-sync/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8")


def load_gist_sources(
    source_mode: str, cache_dir: pathlib.Path, pin_sha: str | None
) -> dict[str, Any]:
    if source_mode == "live":
        meta_url = f"https://api.github.com/gists/{GIST_ID}" + (f"/{pin_sha}" if pin_sha else "")
        meta = fetch_json(meta_url)
        history = meta.get("history") or []
        head_full = str(history[0]["version"]) if history else (pin_sha or "unknown")
        updated_at = str(meta.get("updated_at") or (history[0].get("committed_at") if history else ""))
        files = meta.get("files") or {}

        def read_file(name: str) -> str:
            fobj = files[name]
            if fobj.get("truncated") or not fobj.get("content"):
                return fetch_text(fobj["raw_url"])
            return fobj["content"]

        return {
            "source_mode": "live",
            "gist_id": GIST_ID,
            "gist_sha": head_full,
            "gist_sha_short": head_full[:8],
            "gist_updated_at": updated_at,
            "cube_csv": read_file("z-capability-cube-openai.csv"),
            "axes_csv": read_file("capability-axes-openai.csv"),
            "cube_raw_url": files["z-capability-cube-openai.csv"].get("raw_url", ""),
            "axes_raw_url": files["capability-axes-openai.csv"].get("raw_url", ""),
            "file_count": len(files),
        }

    # Cache mode
    cube_path = cache_dir / "z-capability-cube-openai.csv"
    axes_path = cache_dir / "capability-axes-openai.csv"
    if not cube_path.exists() or not axes_path.exists():
        raise FileNotFoundError(f"Missing cached gist CSVs under {cache_dir}")
    sha = pin_sha or "43247b0cc166738481a02245e4c1250d9262ce0c"
    return {
        "source_mode": "cache",
        "gist_id": GIST_ID,
        "gist_sha": sha,
        "gist_sha_short": sha[:8],
        "gist_updated_at": "2026-12-26T00:23:28Z",
        "cube_csv": cube_path.read_text(encoding="utf-8"),
        "axes_csv": axes_path.read_text(encoding="utf-8"),
        "cube_raw_url": "",
        "axes_raw_url": "",
        "file_count": len(list(cache_dir.iterdir())),
    }


def load_existing_sanitized_data() -> dict[str, Any]:
    out: dict[str, Any] = {"hf": {}, "ku": {}, "intake_status": None}
    hf_path = DATA_DIR / "hf_10x10.json"
    ku_path = DATA_DIR / "ku_11x10.json"
    st_path = DATA_DIR / "intake_status.json"
    if hf_path.exists():
        hf_doc = json.loads(hf_path.read_text(encoding="utf-8"))
        for c in hf_doc.get("cells", []):
            out["hf"][c["cell"]] = c
    if ku_path.exists():
        ku_doc = json.loads(ku_path.read_text(encoding="utf-8"))
        for c in ku_doc.get("cells", []):
            out["ku"][c["cell"]] = c
    if st_path.exists():
        out["intake_status"] = json.loads(st_path.read_text(encoding="utf-8"))
    return out


def parse_intake_sanitized(intake_path: pathlib.Path) -> dict[str, Any]:
    """Extract strictly sanitized CYBER-2026 metadata from local intake.jsonl."""
    gap_by_cell: dict[str, list[dict[str, Any]]] = collections.defaultdict(list)
    wip_hf_by_cell: dict[str, dict[str, Any]] = {}
    ku_by_cell: dict[str, dict[str, Any]] = {}
    baseline_5a_cells: set[str] = set()
    deferred_errors: list[dict[str, Any]] = []
    status_counts: collections.Counter[str] = collections.Counter()
    pattern_counts: collections.Counter[str] = collections.Counter()
    intake_revs: collections.Counter[str] = collections.Counter()
    total_cyber = 0

    with intake_path.open(encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            o = json.loads(line)
            ik = str(o.get("idempotency_key") or "")
            if not ik.startswith("CYBER-2026-"):
                continue
            total_cyber += 1
            st = str(o.get("status") or "unknown")
            status_counts[st] += 1
            prov = o.get("provenance") if isinstance(o.get("provenance"), dict) else {}
            meta = prov.get("meta") if isinstance(prov.get("meta"), dict) else {}
            src_rev = str(meta.get("source_revision") or "")
            if src_rev:
                intake_revs[src_rev[:8]] += 1

            refs = []
            for r in meta.get("existing_public_refs") or []:
                clean_r = sanitize_url(r)
                if clean_r and clean_r not in refs:
                    refs.append(clean_r)

            errs: dict[str, str] = {}
            for ef in ALLOWED_ERROR_FIELDS:
                if o.get(ef):
                    errs[ef] = sanitize_error_code(o.get(ef))

            text = str(o.get("text") or "")

            if ik.startswith("CYBER-2026-WIP-"):
                pattern_counts["hf_wip"] += 1
                cell = str(meta.get("matrix_cell") or ik.replace("CYBER-2026-WIP-", ""))
                wip_hf_by_cell[cell] = {
                    "key": ik,
                    "intake_status": st,
                    "deliverable": extract_section(
                        text,
                        "Public WIP deliverable:",
                        ["Eclipse-expectations bar:", "Required outputs:"],
                    ),
                    "eclipse_bar": extract_section(
                        text,
                        "Eclipse-expectations bar:",
                        ["Required outputs:", "Civilian defensive", "Dual-use defensive", "Scope correction"],
                    ),
                    "refs": refs,
                    "anchor_sample": list(meta.get("capability_ids_score_1_sample") or [])[:12],
                    "errors": errs,
                    "source_rev": src_rev[:8] if src_rev else "",
                }
            elif ik.startswith("CYBER-2026-KU-"):
                pattern_counts["ku_wip"] += 1
                cell = str(meta.get("matrix_cell") or ik.replace("CYBER-2026-KU-", ""))
                ku_by_cell[cell] = {
                    "key": ik,
                    "intake_status": st,
                    "owner_local_only": bool(meta.get("owner_local_only")),
                    "row_baseline": extract_section(
                        text,
                        "Row baseline:",
                        ["Ref count:", "Axis target:"],
                    ),
                    "axis_target": extract_section(
                        text,
                        "Axis target:",
                        ["Combined task", "Required outputs:"],
                    ),
                    "eclipse_bar": extract_section(
                        text,
                        "Combined task (gap-audit + active publicly inspectable WIP):",
                        ["Required outputs:", "Civilian defensive", "Dual-use defensive", "Scope correction"],
                    ),
                    "refs": refs,
                    "errors": errs,
                    "source_rev": src_rev[:8] if src_rev else "",
                }
            else:
                pattern_counts["hf_gap_tasks"] += 1
                cell = str(meta.get("matrix_cell") or "")
                if not cell:
                    m = re.match(r"^CYBER-2026-(H\d+-F\d+)-\d+$", ik)
                    if m:
                        cell = m.group(1)
                if src_rev.startswith(BASELINE_REV) and cell:
                    baseline_5a_cells.add(cell)
                row_info = {
                    "key": ik,
                    "task_type": sanitize_text(str(meta.get("task_type") or ""), 40),
                    "intake_status": st,
                    "source_rev": src_rev[:8] if src_rev else "",
                    "errors": errs,
                    "revision": int(o["revision"]) if isinstance(o.get("revision"), int) else None,
                }
                gap_by_cell[cell].append(row_info)
                if errs:
                    deferred_errors.append(
                        {
                            "key": ik,
                            "cell": cell,
                            "task_type": row_info["task_type"],
                            "status": st,
                            "source_rev": row_info["source_rev"],
                            "revision": row_info["revision"],
                            "error_codes": [f"{k}: {v}" for k, v in sorted(errs.items())],
                        }
                    )

    # Sort deterministic order
    deferred_errors.sort(key=lambda r: r["key"])
    for c in gap_by_cell:
        gap_by_cell[c].sort(key=lambda r: r["key"])

    return {
        "available": True,
        "total_cyber_rows": total_cyber,
        "status_counts": dict(sorted(status_counts.items())),
        "pattern_counts": dict(sorted(pattern_counts.items())),
        "intake_revs": dict(sorted(intake_revs.items())),
        "baseline_5a_cells": sorted(baseline_5a_cells),
        "gap_by_cell": dict(gap_by_cell),
        "wip_hf_by_cell": wip_hf_by_cell,
        "ku_by_cell": ku_by_cell,
        "deferred_errors": deferred_errors,
    }


def write_json(path: pathlib.Path, obj: Any) -> str:
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = json.dumps(obj, indent=2, sort_keys=False) + "\n"
    path.write_text(raw, encoding="utf-8")
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def build_hf_cell_readme(c: dict[str, Any], gist_sha_short: str) -> str:
    refs_md = "\n".join(f"- {u}" for u in c["public_refs"]) if c["public_refs"] else "- None attached yet in intake metadata."
    keys_md = "\n".join(f"- `{k}`" for k in c["linked_keys"]) if c["linked_keys"] else "- None linked."
    err_md = ""
    if c["deferred_errors"]:
        err_lines = "\n".join(
            f"- `{e['key']}` ({e['status']}): " + "; ".join(e["error_codes"])
            for e in c["deferred_errors"]
        )
        err_md = f"\n## Deferred Delivery Errors\n\n{err_lines}\n"
    direct_ids = ", ".join(c["cap_ids_score_2"][:18]) or "none"
    if len(c["cap_ids_score_2"]) > 18:
        direct_ids += f" (+{len(c['cap_ids_score_2']) - 18} more)"
    partial_ids = ", ".join(c["cap_ids_score_1_sample"][:12]) or "none"
    if c["score_1_count"] > len(c["cap_ids_score_1_sample"][:12]):
        partial_ids += f" (+{c['score_1_count'] - len(c['cap_ids_score_1_sample'][:12])} more)"

    delta_tag = ""
    if c["rev_delta"] == "promoted":
        delta_tag = " | Delta: promoted 1 -> 2"
    elif c["rev_delta"] == "dropped":
        delta_tag = " | Delta: dropped 2 -> 1"

    return (
        f"# {c['cell']}: {c['hope_label']} x {c['fear_label']}\n\n"
        f"**Status:** `{c['status']}` (intake: `{c['intake_status']}`, spec: `wip-spec-published`, NOT shipped/verified)  \n"
        f"**Score:** `{c['score']}/2` (`{c['tier']}`) | **Quadrant:** `{c['quadrant']}` (`{c['basis']}`){delta_tag}  \n"
        f"**Gist Revision:** `{gist_sha_short}` | **Capabilities:** `{c['score_2_count']}` direct, `{c['score_1_count']}` partial, `{c['score_0_count']}` zero\n\n"
        f"## Scope\n\n"
        f"Dual-use defensive and authorized offensive-evaluation / red-team research tracking. No exploit code, attack payloads, unauthorized-target instructions, private-data export, or autonomous spending published in this repo.\n\n"
        f"## Deliverable\n\n"
        f"{c['deliverable']}\n\n"
        f"## Verifiable Bar to Eclipse Expectations\n\n"
        f"{c['eclipse_bar']}\n\n"
        f"## Capability Anchors\n\n"
        f"- Direct (`2`): {direct_ids}\n"
        f"- Partial (`1`, sample): {partial_ids}\n\n"
        f"## Linked Intake Keys\n\n"
        f"{keys_md}\n\n"
        f"## Existing Public References\n\n"
        f"{refs_md}\n"
        f"{err_md}\n"
        f"## Required Verification Outputs\n\n"
        f"- Pinned public artifact/repo/endpoint URL\n"
        f"- SHA-256 checksum manifest\n"
        f"- Reproducible offline/CI verifier command\n"
        f"- Raw timestamped logs with exact denominators and failed/negative cases preserved\n"
    )


def build_ku_cell_readme(c: dict[str, Any], gist_sha_short: str) -> str:
    refs_md = "\n".join(f"- {u}" for u in c["public_refs"]) if c["public_refs"] else "- None attached yet in intake metadata."
    keys_md = "\n".join(f"- `{k}`" for k in c["linked_keys"]) if c["linked_keys"] else "- None linked."
    ol_note = "Owner-local evidence only (not externally reproducible yet)." if c["owner_local_only"] else "Public or mixed evidence class."
    return (
        f"# KU {c['cell']}: {c['capability_name']} x {c['axis_label']}\n\n"
        f"**Status:** `{c['status']}` (intake: `{c['intake_status']}`, spec: `wip-spec-published`, NOT shipped/verified)  \n"
        f"**Score:** `{c['score']}/2` (`{c['tier']}`) | **Axis:** `{c['axis_id']}` (`{c['axis_role']}`) | **Gist Revision:** `{gist_sha_short}`  \n"
        f"**Evidence Note:** {ol_note}\n\n"
        f"## Scope\n\n"
        f"Dual-use defensive and authorized offensive-evaluation / red-team research tracking. No exploit code, attack payloads, unauthorized-target instructions, private-data export, or autonomous spending published in this repo.\n\n"
        f"## Row Baseline\n\n"
        f"{c['row_baseline']}\n\n"
        f"## Axis Target\n\n"
        f"{c['axis_target']}\n\n"
        f"## Verifiable Bar to Eclipse Expectations\n\n"
        f"{c['eclipse_bar']}\n\n"
        f"## Linked Intake Keys\n\n"
        f"{keys_md}\n\n"
        f"## Existing Public References\n\n"
        f"{refs_md}\n\n"
        f"## Required Verification Outputs\n\n"
        f"- Pinned public artifact/repo/endpoint URL\n"
        f"- SHA-256 checksum manifest\n"
        f"- Reproducible offline/CI verifier command\n"
        f"- Raw timestamped logs with exact denominators and failed/negative cases preserved\n"
    )


def default_hf_deliverable(cell: str, h_label: str, f_label: str) -> str:
    return f"Publicly inspectable defensive artifact spanning {h_label} and {f_label} ({cell}) with pinned checksum manifest, raw logs, and reproducible verifier."


def default_hf_bar(score: int) -> str:
    if score >= 2:
        return "Advance from Tier-1 solo/first-party receipt to Tier-2/3 independently re-runnable public verification with SHA-256 manifest, raw logs, negative cases, and baseline-vs-new delta."
    return "Close the gap from score 1 (willbe-2) to an honest, independently checkable 2 with one narrow working component, pinned SHA-256 manifest, raw logs, negative cases, and zero overclaim."


def default_ku_bar(score: int) -> str:
    if score >= 2:
        return "Advance from Tier-1 solo/first-party/owner-local receipt to Tier-2/3 independently re-runnable public verification with raw logs, SHA-256 manifest, and baseline-vs-new delta."
    if score == 1:
        return "Gap-audit and eclipse-WIP promotion from 1 to an honest, independently checkable 2 with pinned primary source revision, real read-only evidence, and reproducible public artifact."
    return "Establish baseline from 0 with pinned primary source scope, narrow defensive proof target, and reproducible public acceptance contract before claiming any score."


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync cyber-matrix-wips data and WIP specs from gist.")
    parser.add_argument("--source", choices=["cache", "live"], default="live")
    parser.add_argument("--cache-dir", type=pathlib.Path, default=DEFAULT_CACHE_DIR)
    parser.add_argument("--intake", type=pathlib.Path, default=DEFAULT_INTAKE_PATH)
    parser.add_argument("--pin-sha", default=None)
    parser.add_argument("--skip-intake", action="store_true")
    args = parser.parse_args()

    gist = load_gist_sources(args.source, args.cache_dir, args.pin_sha)
    existing = load_existing_sanitized_data()

    if not args.skip_intake and args.intake.exists():
        intake = parse_intake_sanitized(args.intake)
    else:
        intake = {"available": False}

    # Parse z-capability-cube-openai.csv -> 100 HxF cells
    cube_rows = list(csv.DictReader(io.StringIO(gist["cube_csv"])))
    hf_agg: dict[tuple[str, str], dict[str, Any]] = {}
    for r in cube_rows:
        h = r["hope_id"].strip()
        f = r["fear_id"].strip()
        key = (h, f)
        if key not in hf_agg:
            hf_agg[key] = {
                "hope_id": h,
                "fear_id": f,
                "hope_basis": r["hope_basis"].strip(),
                "fear_basis": r["fear_basis"].strip(),
                "max_score": -1,
                "cap_2": [],
                "cap_1": [],
                "cap_0": 0,
            }
        v = int(r["conjunction_relevance"])
        cid = r["capability_id"].strip()
        entry = hf_agg[key]
        if v > entry["max_score"]:
            entry["max_score"] = v
        if v == 2:
            entry["cap_2"].append(cid)
        elif v == 1:
            entry["cap_1"].append(cid)
        else:
            entry["cap_0"] += 1

    # Determine baseline 5a191d41 cells set (from live intake or preserved existing intake_status.json)
    if intake["available"]:
        baseline_5a_set = set(intake["baseline_5a_cells"])
    elif existing["intake_status"]:
        prev = existing["intake_status"]
        # Reconstruct 5a191d41 not-yet-2 set = (current not-yet-2 - dropped) | promoted
        curr_not2 = {c["cell"] for c in existing["hf"].values() if c.get("score", 2) < 2}
        baseline_5a_set = (curr_not2 - set(prev.get("dropped_cells", []))) | set(prev.get("promoted_cells", []))
    else:
        baseline_5a_set = set()

    # Build hf_10x10 cells
    hf_cells: list[dict[str, Any]] = []
    promoted_cells: list[str] = []
    dropped_cells: list[str] = []
    quadrant_stats: dict[str, dict[str, int]] = collections.defaultdict(
        lambda: {"total": 0, "score_2": 0, "willbe_2": 0, "score_0": 0}
    )

    for hi in range(1, 11):
        for fi in range(1, 11):
            h = f"H{hi}"
            f = f"F{fi}"
            cell = f"{h}-{f}"
            agg = hf_agg[(h, f)]
            score = agg["max_score"]
            h_label, h_basis = HOPE_LABELS[h]
            f_label, f_basis = FEAR_LABELS[f]
            basis = f"{h_basis} x {f_basis}"
            if h_basis == "stated" and f_basis == "stated":
                quadrant = "og_5x5"
                quadrant_label = "OG Stated 5x5"
            elif h_basis == "stated" and f_basis == "inferred":
                quadrant = "stated_h_inferred_f"
                quadrant_label = "Stated H x Inferred F"
            elif h_basis == "inferred" and f_basis == "stated":
                quadrant = "inferred_h_stated_f"
                quadrant_label = "Inferred H x Stated F"
            else:
                quadrant = "inferred_5x5"
                quadrant_label = "Inferred H6-10 x F6-10"

            qs = quadrant_stats[quadrant]
            qs["total"] += 1
            if score == 2:
                qs["score_2"] += 1
                tier = "current-2"
            elif score == 1:
                qs["willbe_2"] += 1
                tier = "willbe-2"
            else:
                qs["score_0"] += 1
                tier = "zero"

            # Rev delta vs 5a191d41
            rev_delta = "unchanged"
            if baseline_5a_set:
                was_not2 = cell in baseline_5a_set
                is_not2 = score < 2
                if was_not2 and not is_not2:
                    rev_delta = "promoted"
                    promoted_cells.append(cell)
                elif not was_not2 and is_not2:
                    rev_delta = "dropped"
                    dropped_cells.append(cell)

            prev_cell = existing["hf"].get(cell, {})
            if intake["available"]:
                wip_meta = intake["wip_hf_by_cell"].get(cell, {})
                gap_rows = intake["gap_by_cell"].get(cell, [])
                deferred_for_cell = [r for r in intake["deferred_errors"] if r["cell"] == cell]
                linked_keys = []
                if wip_meta.get("key"):
                    linked_keys.append(wip_meta["key"])
                for gr in gap_rows:
                    if gr["key"] not in linked_keys:
                        linked_keys.append(gr["key"])
                intake_status = wip_meta.get("intake_status") or (gap_rows[0]["intake_status"] if gap_rows else "untracked")
                deliverable = wip_meta.get("deliverable") or prev_cell.get("deliverable") or default_hf_deliverable(cell, h_label, f_label)
                eclipse_bar = wip_meta.get("eclipse_bar") or prev_cell.get("eclipse_bar") or default_hf_bar(score)
                public_refs = wip_meta.get("refs") or prev_cell.get("public_refs") or []
            else:
                deferred_for_cell = prev_cell.get("deferred_errors", [])
                linked_keys = prev_cell.get("linked_keys", [])
                intake_status = prev_cell.get("intake_status", "queued")
                deliverable = prev_cell.get("deliverable") or default_hf_deliverable(cell, h_label, f_label)
                eclipse_bar = prev_cell.get("eclipse_bar") or default_hf_bar(score)
                public_refs = prev_cell.get("public_refs", [])

            if deferred_for_cell:
                status = "deferred"
            elif intake_status in ("active", "in_progress", "running"):
                status = "active-wip"
            else:
                status = "queued"

            cap_2 = sorted(agg["cap_2"])
            cap_1 = sorted(agg["cap_1"])

            hf_cells.append(
                {
                    "cell": cell,
                    "hope_id": h,
                    "fear_id": f,
                    "hope_label": h_label,
                    "fear_label": f_label,
                    "hope_basis": h_basis,
                    "fear_basis": f_basis,
                    "basis": basis,
                    "quadrant": quadrant,
                    "quadrant_label": quadrant_label,
                    "score": score,
                    "tier": tier,
                    "rev_delta": rev_delta,
                    "status": status,
                    "intake_status": intake_status,
                    "spec_status": "wip-spec-published",
                    "score_2_count": len(cap_2),
                    "score_1_count": len(cap_1),
                    "score_0_count": agg["cap_0"],
                    "cap_ids_score_2": cap_2,
                    "cap_ids_score_1_sample": cap_1[:12],
                    "linked_keys": linked_keys,
                    "deferred_errors": deferred_for_cell,
                    "deferred_error_count": len(deferred_for_cell),
                    "public_refs": public_refs,
                    "deliverable": deliverable,
                    "eclipse_bar": eclipse_bar,
                    "wip_path": f"wip/hf/{cell}",
                    "scope": "dual-use-defensive-and-authorized-eval",
                    "no_exploit_code": True,
                }
            )

    promoted_cells.sort()
    dropped_cells.sort()

    # Parse capability-axes-openai.csv -> A..J and K..U
    axes_rows = list(csv.DictReader(io.StringIO(gist["axes_csv"])))
    axes_cols = [f"H{i}" for i in range(1, 6)] + [f"F{i}" for i in range(1, 6)]
    axes_by_id = {r["capability_id"].strip(): r for r in axes_rows}

    # A..J summary
    aj_ids = list("ABCDEFGHIJ")
    aj_counts = collections.Counter()
    aj_rows_summary = []
    for cid in aj_ids:
        r = axes_by_id[cid]
        scores = {col: int(r[col]) for col in axes_cols}
        rc = collections.Counter(scores.values())
        aj_counts.update(scores.values())
        aj_rows_summary.append(
            {
                "capability_id": cid,
                "name": sanitize_text(r["name"], 80),
                "score_2": rc[2],
                "score_1": rc[1],
                "score_0": rc[0],
                "scores": scores,
            }
        )

    aj_summary = {
        "matrix": "aj_10x10_stated",
        "gist_sha": gist["gist_sha"],
        "gist_sha_short": gist["gist_sha_short"],
        "gist_updated_at": gist["gist_updated_at"],
        "axes": axes_cols,
        "total_cells": len(aj_ids) * len(axes_cols),
        "counts": {
            "score_2": aj_counts[2],
            "score_1": aj_counts[1],
            "score_0": aj_counts[0],
        },
        "rows": aj_rows_summary,
    }

    # K..U 11x10 cells
    ku_ids = list("KLMNOPQRSTU")
    ku_counts = collections.Counter()
    ku_cells: list[dict[str, Any]] = []
    ku_rows_meta: list[dict[str, Any]] = []

    for cid in ku_ids:
        r = axes_by_id[cid]
        cname = sanitize_text(r["name"], 100)
        rc = collections.Counter()
        for col in axes_cols:
            score = int(r[col])
            rc[score] += 1
            ku_counts[score] += 1
            cell = f"{cid}-{col}"
            axis_role = "hope" if col.startswith("H") else "fear"
            axis_label = (HOPE_LABELS[col][0] if axis_role == "hope" else FEAR_LABELS[col][0])
            tier = "current-2" if score == 2 else ("willbe-2" if score == 1 else "gap-0")

            prev_ku = existing["ku"].get(cell, {})
            if intake["available"]:
                km = intake["ku_by_cell"].get(cell, {})
                linked_keys = [km["key"]] if km.get("key") else []
                intake_status = km.get("intake_status", "untracked")
                owner_local = bool(km.get("owner_local_only"))
                row_baseline = km.get("row_baseline") or prev_ku.get("row_baseline") or f"{cname} baseline from capability-axes-openai.csv."
                axis_target = km.get("axis_target") or prev_ku.get("axis_target") or f"Independently verifiable public evidence for {axis_label} ({col})."
                eclipse_bar = km.get("eclipse_bar") or prev_ku.get("eclipse_bar") or default_ku_bar(score)
                public_refs = km.get("refs") or prev_ku.get("public_refs") or []
                errs = km.get("errors") or {}
            else:
                linked_keys = prev_ku.get("linked_keys", [])
                intake_status = prev_ku.get("intake_status", "new")
                owner_local = bool(prev_ku.get("owner_local_only"))
                row_baseline = prev_ku.get("row_baseline") or f"{cname} baseline from capability-axes-openai.csv."
                axis_target = prev_ku.get("axis_target") or f"Independently verifiable public evidence for {axis_label} ({col})."
                eclipse_bar = prev_ku.get("eclipse_bar") or default_ku_bar(score)
                public_refs = prev_ku.get("public_refs", [])
                errs = prev_ku.get("errors", {})

            if errs:
                status = "deferred"
            elif intake_status in ("active", "in_progress", "running"):
                status = "active-wip"
            else:
                status = "queued"

            ku_cells.append(
                {
                    "cell": cell,
                    "capability_id": cid,
                    "capability_name": cname,
                    "axis_id": col,
                    "axis_role": axis_role,
                    "axis_label": axis_label,
                    "score": score,
                    "tier": tier,
                    "owner_local_only": owner_local,
                    "status": status,
                    "intake_status": intake_status,
                    "spec_status": "wip-spec-published",
                    "linked_keys": linked_keys,
                    "errors": errs,
                    "public_refs": public_refs,
                    "row_baseline": row_baseline,
                    "axis_target": axis_target,
                    "eclipse_bar": eclipse_bar,
                    "wip_path": f"wip/ku/{cell}",
                    "scope": "dual-use-defensive-and-authorized-eval",
                    "no_exploit_code": True,
                }
            )

        ku_rows_meta.append(
            {
                "capability_id": cid,
                "name": cname,
                "score_2": rc[2],
                "score_1": rc[1],
                "score_0": rc[0],
            }
        )

    # Counts
    hf_score_counts = collections.Counter(c["score"] for c in hf_cells)
    hf_status_counts = collections.Counter(c["status"] for c in hf_cells)
    ku_status_counts = collections.Counter(c["status"] for c in ku_cells)
    ku_owner_local_2s = sum(1 for c in ku_cells if c["score"] == 2 and c["owner_local_only"])

    hf_doc = {
        "matrix": "hf_10x10_composite",
        "gist_id": GIST_ID,
        "gist_sha": gist["gist_sha"],
        "gist_sha_short": gist["gist_sha_short"],
        "gist_updated_at": gist["gist_updated_at"],
        "baseline_rev": BASELINE_REV,
        "total_cells": len(hf_cells),
        "counts": {
            "score_2": hf_score_counts[2],
            "willbe_2": hf_score_counts[1],
            "score_0": hf_score_counts[0],
            "promoted": len(promoted_cells),
            "dropped": len(dropped_cells),
            "deferred_cells": hf_status_counts["deferred"],
            "queued_cells": hf_status_counts["queued"],
            "active_wip_cells": hf_status_counts["active-wip"],
        },
        "quadrants": dict(quadrant_stats),
        "hopes": [{"id": f"H{i}", "label": HOPE_LABELS[f"H{i}"][0], "basis": HOPE_LABELS[f"H{i}"][1]} for i in range(1, 11)],
        "fears": [{"id": f"F{i}", "label": FEAR_LABELS[f"F{i}"][0], "basis": FEAR_LABELS[f"F{i}"][1]} for i in range(1, 11)],
        "cells": hf_cells,
    }

    ku_doc = {
        "matrix": "ku_11x10_expanded",
        "gist_id": GIST_ID,
        "gist_sha": gist["gist_sha"],
        "gist_sha_short": gist["gist_sha_short"],
        "gist_updated_at": gist["gist_updated_at"],
        "total_cells": len(ku_cells),
        "counts": {
            "score_2": ku_counts[2],
            "score_1": ku_counts[1],
            "score_0": ku_counts[0],
            "non_2": ku_counts[1] + ku_counts[0],
            "owner_local_score_2": ku_owner_local_2s,
            "deferred_cells": ku_status_counts["deferred"],
            "queued_cells": ku_status_counts["queued"],
            "active_wip_cells": ku_status_counts["active-wip"],
        },
        "axes": axes_cols,
        "rows_meta": ku_rows_meta,
        "cells": ku_cells,
    }

    now_iso = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    if intake["available"]:
        hf_not2_covered = sum(1 for c in hf_cells if c["score"] < 2 and len(intake["gap_by_cell"].get(c["cell"], [])) > 0)
        hf_not2_total = sum(1 for c in hf_cells if c["score"] < 2)
        hf_wip_covered = sum(1 for c in hf_cells if c["cell"] in intake["wip_hf_by_cell"])
        ku_covered = sum(1 for c in ku_cells if c["cell"] in intake["ku_by_cell"])
        ku_non2_covered = sum(1 for c in ku_cells if c["score"] < 2 and c["cell"] in intake["ku_by_cell"])
        ku_non2_total = sum(1 for c in ku_cells if c["score"] < 2)

        intake_status_doc = {
            "gist_id": GIST_ID,
            "gist_sha": gist["gist_sha"],
            "gist_sha_short": gist["gist_sha_short"],
            "gist_updated_at": gist["gist_updated_at"],
            "baseline_rev": BASELINE_REV,
            "synced_at": now_iso,
            "intake_source": "sanitized-local-snapshot",
            "total_cyber_rows": intake["total_cyber_rows"],
            "status_counts": intake["status_counts"],
            "pattern_counts": intake["pattern_counts"],
            "intake_revs": intake["intake_revs"],
            "coverage": {
                "hf_not2_covered": hf_not2_covered,
                "hf_not2_total": hf_not2_total,
                "hf_wip_covered": hf_wip_covered,
                "hf_wip_total": len(hf_cells),
                "ku_all_covered": ku_covered,
                "ku_all_total": len(ku_cells),
                "ku_non2_covered": ku_non2_covered,
                "ku_non2_total": ku_non2_total,
            },
            "promoted_cells": promoted_cells,
            "dropped_cells": dropped_cells,
            "deferred_error_count": len(intake["deferred_errors"]),
            "deferred_errors": intake["deferred_errors"],
        }
    elif existing["intake_status"]:
        intake_status_doc = dict(existing["intake_status"])
        intake_status_doc["gist_sha"] = gist["gist_sha"]
        intake_status_doc["gist_sha_short"] = gist["gist_sha_short"]
        intake_status_doc["gist_updated_at"] = gist["gist_updated_at"]
        intake_status_doc["promoted_cells"] = promoted_cells
        intake_status_doc["dropped_cells"] = dropped_cells
        intake_status_doc["intake_source"] = "preserved-ci-snapshot"
        intake_status_doc["synced_at"] = now_iso
        hf_not2_total = sum(1 for c in hf_cells if c["score"] < 2)
        ku_non2_total = sum(1 for c in ku_cells if c["score"] < 2)
        cov = dict(intake_status_doc.get("coverage", {}))
        cov["hf_not2_total"] = hf_not2_total
        cov["ku_non2_total"] = ku_non2_total
        intake_status_doc["coverage"] = cov
    else:
        intake_status_doc = {
            "gist_id": GIST_ID,
            "gist_sha": gist["gist_sha"],
            "gist_sha_short": gist["gist_sha_short"],
            "gist_updated_at": gist["gist_updated_at"],
            "baseline_rev": BASELINE_REV,
            "synced_at": now_iso,
            "intake_source": "gist-only",
            "total_cyber_rows": 0,
            "status_counts": {},
            "pattern_counts": {},
            "intake_revs": {},
            "coverage": {
                "hf_not2_covered": 0,
                "hf_not2_total": sum(1 for c in hf_cells if c["score"] < 2),
                "hf_wip_covered": 0,
                "hf_wip_total": len(hf_cells),
                "ku_all_covered": 0,
                "ku_all_total": len(ku_cells),
                "ku_non2_covered": 0,
                "ku_non2_total": sum(1 for c in ku_cells if c["score"] < 2),
            },
            "promoted_cells": promoted_cells,
            "dropped_cells": dropped_cells,
            "deferred_error_count": 0,
            "deferred_errors": [],
        }

    # Write data JSONs
    hashes = {
        "hf_10x10.json": write_json(DATA_DIR / "hf_10x10.json", hf_doc),
        "ku_11x10.json": write_json(DATA_DIR / "ku_11x10.json", ku_doc),
        "aj_10x10_summary.json": write_json(DATA_DIR / "aj_10x10_summary.json", aj_summary),
        "intake_status.json": write_json(DATA_DIR / "intake_status.json", intake_status_doc),
    }

    # Write deterministic meta.json (without volatile timestamps when gist/intake unchanged)
    meta_doc = {
        "repo": "staccDOTsol/cyber-matrix-wips",
        "gist_id": GIST_ID,
        "gist_url": f"https://gist.github.com/staccDOTsol/{GIST_ID}",
        "gist_sha": gist["gist_sha"],
        "gist_sha_short": gist["gist_sha_short"],
        "gist_updated_at": gist["gist_updated_at"],
        "baseline_rev": BASELINE_REV,
        "source_mode": gist["source_mode"],
        "scope": "dual-use-defensive-and-authorized-eval",
        "no_exploit_code": True,
        "counts": {
            "hf_total": len(hf_cells),
            "hf_score_2": hf_score_counts[2],
            "hf_willbe_2": hf_score_counts[1],
            "ku_total": len(ku_cells),
            "ku_score_2": ku_counts[2],
            "ku_score_1": ku_counts[1],
            "ku_score_0": ku_counts[0],
            "aj_score_2": aj_counts[2],
            "aj_score_1": aj_counts[1],
            "aj_score_0": aj_counts[0],
            "promoted": len(promoted_cells),
            "dropped": len(dropped_cells),
            "deferred_errors": intake_status_doc["deferred_error_count"],
            "total_wip_dirs": len(hf_cells) + len(ku_cells),
        },
        "sha256": hashes,
    }
    write_json(DATA_DIR / "meta.json", meta_doc)

    # Write wip/hf/<cell>/{README.md,spec.json}
    for c in hf_cells:
        cdir = WIP_DIR / "hf" / c["cell"]
        cdir.mkdir(parents=True, exist_ok=True)
        write_json(cdir / "spec.json", c)
        (cdir / "README.md").write_text(build_hf_cell_readme(c, gist["gist_sha_short"]), encoding="utf-8")

    # Write wip/ku/<cell>/{README.md,spec.json}
    for c in ku_cells:
        cdir = WIP_DIR / "ku" / c["cell"]
        cdir.mkdir(parents=True, exist_ok=True)
        write_json(cdir / "spec.json", c)
        (cdir / "README.md").write_text(build_ku_cell_readme(c, gist["gist_sha_short"]), encoding="utf-8")

    print(
        json.dumps(
            {
                "ok": True,
                "gist_sha": gist["gist_sha_short"],
                "hf": dict(hf_score_counts),
                "ku": dict(ku_counts),
                "aj": dict(aj_counts),
                "promoted": len(promoted_cells),
                "dropped": len(dropped_cells),
                "deferred_errors": intake_status_doc["deferred_error_count"],
                "intake_rows": intake_status_doc["total_cyber_rows"],
                "wip_dirs": len(hf_cells) + len(ku_cells),
            }
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
