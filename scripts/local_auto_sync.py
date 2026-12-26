#!/usr/bin/env python3
"""Idempotent local auto-sync runner for cyber-matrix-wips.

Checks live gist HEAD SHA and sanitized CYBER-2026 intake signature.
Exits in <1s with zero git/Cloudflare writes when unchanged.
Runs fail-closed secret_scan.py before any commit, push, or Pages deploy.
"""

from __future__ import annotations

import argparse
import fcntl
import hashlib
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
from typing import Any

GIST_ID = "6bc859e24401e5973961f4e51ff5cbc6"
REPO_ROOT = pathlib.Path(os.environ.get("SYNC_REPO_DIR", str(pathlib.Path(__file__).resolve().parent.parent)))
CF_PROJECT = os.environ.get("CF_PAGES_PROJECT", "cyber-matrix-wips")
STATE_PATH = pathlib.Path(
    os.environ.get("SYNC_STATE_PATH", str(pathlib.Path(tempfile.gettempdir()) / "cyber-matrix-wips-sync.state.json"))
)
LOCK_PATH = pathlib.Path(
    os.environ.get("SYNC_LOCK_PATH", str(pathlib.Path(tempfile.gettempdir()) / "cyber-matrix-wips-sync.lock"))
)
INTAKE_PATH = pathlib.Path(os.environ.get("SYNC_INTAKE_PATH", "")) if os.environ.get("SYNC_INTAKE_PATH") else None


def log(msg: str) -> None:
    print(f"[auto-sync] {msg}", flush=True)


def get_gh_token() -> str:
    for var in ("GITHUB_TOKEN", "GH_TOKEN"):
        val = os.environ.get(var, "").strip()
        if val:
            return val
    gh_bin = shutil.which("gh")
    if not gh_bin:
        return ""
    try:
        out = subprocess.check_output([gh_bin, "auth", "token"], stderr=subprocess.DEVNULL, timeout=10)
        return out.decode("utf-8").strip()
    except Exception:
        return ""


def fetch_gist_head_sha(token: str) -> str:
    headers = {
        "User-Agent": "cyber-matrix-wips-local-sync/1.0",
        "Accept": "application/vnd.github+json",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(f"https://api.github.com/gists/{GIST_ID}", headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    hist = data.get("history") or []
    return str(hist[0]["version"]) if hist else ""


def compute_intake_sig(intake_path: pathlib.Path | None) -> str:
    if not intake_path or not intake_path.exists():
        return "none"
    h = hashlib.sha256()
    with intake_path.open(encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            try:
                o = json.loads(line)
            except json.JSONDecodeError:
                continue
            ik = str(o.get("idempotency_key") or "")
            if not ik.startswith("CYBER-2026-"):
                continue
            item = (
                ik,
                str(o.get("status") or ""),
                str(o.get("hint_error") or ""),
                str(o.get("triage_intent_error") or ""),
                str(o.get("revision") or ""),
            )
            h.update(json.dumps(item, separators=(",", ":")).encode("utf-8"))
            h.update(b"\n")
    return h.hexdigest()[:16]


def load_state() -> dict[str, Any]:
    if not STATE_PATH.exists():
        return {}
    try:
        return json.loads(STATE_PATH.read_text(encoding="utf-8"))
    except Exception:
        return {}


def save_state(state: dict[str, Any]) -> None:
    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    tmp = STATE_PATH.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
    tmp.replace(STATE_PATH)


def stage_and_deploy_cf() -> None:
    wrangler_bin = shutil.which("wrangler")
    if not wrangler_bin:
        raise RuntimeError("wrangler binary not found in PATH")
    with tempfile.TemporaryDirectory(prefix="cmw-cf-") as td:
        tpath = pathlib.Path(td)
        for name in ("index.html", "README.md"):
            shutil.copy2(REPO_ROOT / name, tpath / name)
        for dname in ("apps", "assets", "data", "wip"):
            shutil.copytree(REPO_ROOT / dname, tpath / dname)
        subprocess.check_call(
            [
                wrangler_bin,
                "pages",
                "deploy",
                str(tpath),
                "--project-name",
                CF_PROJECT,
                "--branch",
                "main",
                "--commit-dirty=true",
            ],
            cwd=str(REPO_ROOT),
        )


def main() -> int:
    parser = argparse.ArgumentParser(description="Idempotent local sync for cyber-matrix-wips.")
    parser.add_argument("--force", action="store_true", help="Run full sync even if state matches")
    parser.add_argument("--seed-only", action="store_true", help="Record current gist+intake state without syncing")
    args = parser.parse_args()

    LOCK_PATH.parent.mkdir(parents=True, exist_ok=True)
    with LOCK_PATH.open("w", encoding="utf-8") as lockf:
        try:
            fcntl.flock(lockf.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            log("lock busy, skipping overlapping run")
            return 0

        token = get_gh_token()
        try:
            remote_sha = fetch_gist_head_sha(token)
        except urllib.error.HTTPError as e:
            if e.code in (403, 429):
                log(f"github api rate-limited (HTTP {e.code}), skipping")
                return 0
            raise
        if not remote_sha:
            log("empty remote gist sha, aborting")
            return 1

        intake_sig = compute_intake_sig(INTAKE_PATH)
        state = load_state()
        if (
            not args.force
            and not args.seed_only
            and state.get("gist_sha") == remote_sha
            and state.get("intake_sig") == intake_sig
        ):
            log(f"unchanged gist={remote_sha[:8]} intake_sig={intake_sig}")
            return 0

        if args.seed_only:
            meta_sha = json.loads((REPO_ROOT / "data" / "meta.json").read_text(encoding="utf-8")).get("gist_sha", "")
            if meta_sha != remote_sha:
                log(f"refusing seed-only: meta={meta_sha[:8]} != remote={remote_sha[:8]}")
                return 1
            save_state({"gist_sha": remote_sha, "intake_sig": intake_sig})
            log(f"seeded state gist={remote_sha[:8]} intake_sig={intake_sig}")
            return 0

        log(f"change detected gist={remote_sha[:8]} intake_sig={intake_sig} (prev={str(state.get('gist_sha',''))[:8]}/{state.get('intake_sig','')})")
        env = os.environ.copy()
        if token:
            env["GITHUB_TOKEN"] = token

        sync_cmd = [sys.executable, str(REPO_ROOT / "scripts" / "sync_from_gist.py"), "--source", "live"]
        if INTAKE_PATH and INTAKE_PATH.exists():
            sync_cmd.extend(["--intake", str(INTAKE_PATH)])
        else:
            sync_cmd.append("--skip-intake")
        subprocess.check_call(sync_cmd, cwd=str(REPO_ROOT), env=env)

        # Fail-closed secret scan BEFORE commit, push, or deploy
        subprocess.check_call([sys.executable, str(REPO_ROOT / "scripts" / "secret_scan.py")], cwd=str(REPO_ROOT))

        diff_rc = subprocess.call(["git", "diff", "--quiet", "--", "data/", "wip/"], cwd=str(REPO_ROOT))
        if diff_rc == 0:
            log(f"no data/wip diff after sync (gist={remote_sha[:8]})")
            save_state({"gist_sha": remote_sha, "intake_sig": intake_sig})
            return 0

        short_sha = remote_sha[:8]
        subprocess.check_call(["git", "add", "data/", "wip/"], cwd=str(REPO_ROOT))
        subprocess.check_call(["git", "commit", "-m", f"sync: gist HEAD {short_sha}"], cwd=str(REPO_ROOT))
        subprocess.check_call(["git", "push", "origin", "main"], cwd=str(REPO_ROOT))
        stage_and_deploy_cf()
        save_state({"gist_sha": remote_sha, "intake_sig": intake_sig})
        log(f"synced, pushed, and deployed gist={short_sha}")
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
