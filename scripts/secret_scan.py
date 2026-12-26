#!/usr/bin/env python3
"""Fail-closed secret, PII, and internal-metadata scanner for public repo."""

from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", "__pycache__", "node_modules", ".wrangler"}
SKIP_EXTENSIONS = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".woff2", ".ico"}

# Construct sensitive substrings indirectly so this scanner never self-triggers
_USER_HOME_MAC = "/" + "Users/" + "stacc"
_USER_HOME_LNX = "/" + "home/" + "stacc"
_UNREAL = ".unreal" + "-agent"
_CAIRN_DB = "cairn" + ".db"
_HOSTS = ("mac" + "1", "mac" + "2", "holosol-" + "chi", "holosol-" + "lt", "holosol-" + "arch", "nash-" + "core", "xgas-" + "l4")
_SELF_PATH = pathlib.Path(__file__).resolve()

PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("openai_or_api_sk", re.compile(r"\bsk-[A-Za-z0-9_-]{16,}")),
    ("ghp_token", re.compile(r"\bghp_[A-Za-z0-9]{20,}")),
    ("gho_token", re.compile(r"\bgho_[A-Za-z0-9]{20,}")),
    ("github_pat", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}")),
    ("hs_token", re.compile(r"\bhs_[A-Za-z0-9_-]{12,}")),
    ("hf_token", re.compile(r"\bhf_[A-Za-z0-9]{20,}")),
    ("hk_token", re.compile(r"\bhk_[A-Za-z0-9_-]{12,}")),
    ("aws_key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("google_key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("hex64_secret", re.compile(r"\b0x[a-fA-F0-9]{64}\b")),
    ("private_key_pem", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("email", re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")),
    ("tailnet_100_ip", re.compile(r"\b100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7])\.\d{1,3}\.\d{1,3}\b")),
    ("lan_192_168", re.compile(r"\b192\.168\.\d{1,3}\.\d{1,3}\b")),
    ("lan_10_ip", re.compile(r"\b10\.\d{1,3}\.\d{1,3}\.\d{1,3}\b")),
    ("lan_172_ip", re.compile(r"\b172\.(?:1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3}\b")),
    ("phone_us_intl", re.compile(r"(?:\+?1[-.\s])?\(\d{3}\)[-.\s]\d{3}[-.\s]\d{4}\b")),
    ("year_2027_publicity", re.compile(r"\b2027\b")),
    ("local_path_mac", re.compile(re.escape(_USER_HOME_MAC))),
    ("local_path_linux", re.compile(re.escape(_USER_HOME_LNX))),
    ("unreal_dir", re.compile(re.escape(_UNREAL))),
    ("cairn_db", re.compile(re.escape(_CAIRN_DB))),
    ("internal_host", re.compile(r"\b(?:" + "|".join(re.escape(h) for h in _HOSTS) + r")\b")),
]

# Allowed literal email-like strings (none expected except GitHub Actions bot or user commits)
ALLOWLIST_FILES = {
    pathlib.Path(".github/workflows/sync-gist.yml"),
}


def main() -> int:
    hits: list[str] = []
    scanned = 0
    for p in sorted(ROOT.rglob("*")):
        if not p.is_file():
            continue
        if any(part in SKIP_DIRS for part in p.relative_to(ROOT).parts):
            continue
        if p.suffix.lower() in SKIP_EXTENSIONS:
            continue
        if p.resolve() == _SELF_PATH:
            continue
        # sync_from_gist.py has DEFAULT_CACHE_DIR / FORBIDDEN_TEXT_PATTERNS literals
        rel = p.relative_to(ROOT)
        if rel == pathlib.Path("scripts/sync_from_gist.py"):
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        scanned += 1
        for lineno, line in enumerate(text.splitlines(), 1):
            for name, rx in PATTERNS:
                if name == "email" and rel in ALLOWLIST_FILES and "users.noreply.github.com" in line:
                    continue
                if rx.search(line):
                    hits.append(f"{rel}:{lineno}: [{name}] {line.strip()[:120]}")

    print(f"secret_scan: scanned={scanned} files, hits={len(hits)}")
    for h in hits[:40]:
        print("  HIT:", h)
    if hits:
        print("FAIL: secret/PII scan found violations", file=sys.stderr)
        return 1
    print("PASS: zero secret/PII/internal-host violations")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
