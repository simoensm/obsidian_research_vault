#!/usr/bin/env python3
"""Check that everything the vault needs is in place.

    python3 scripts/doctor.py

Checks Python, git, the GitHub remote, the bibliography, the Obsidian plugins,
the agent files and (if Zotero is running) Zotero's local connection.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vaultlib as vl  # noqa: E402

OK, WARN, FAIL = "ok  ", "warn", "FAIL"
results = []


def check(status, label, hint=""):
    results.append((status, label, hint))


def run(cmd):
    try:
        return subprocess.run(cmd, cwd=vl.ROOT, capture_output=True, text=True, timeout=10)
    except Exception:  # noqa: BLE001
        return None


check(OK if sys.version_info >= (3, 9) else FAIL, f"Python {sys.version.split()[0]}",
      "Python 3.9 or newer is needed for the scripts.")

if shutil.which("git"):
    r = run(["git", "rev-parse", "--is-inside-work-tree"])
    if r and r.returncode == 0:
        check(OK, "Git repository")
        r = run(["git", "remote", "get-url", "origin"])
        check(OK if r and r.returncode == 0 else WARN,
              f"GitHub remote: {r.stdout.strip()}" if r and r.returncode == 0 else "No 'origin' remote",
              "See Guide/04_Setup_GitHub.md to connect the vault to GitHub.")
    else:
        check(WARN, "Not a git repository yet", "Run: git init  (Guide/04_Setup_GitHub.md)")
else:
    check(FAIL, "git is not installed", "Install git: https://git-scm.com/downloads")

bib = vl.DEFAULT_BIB
if bib.exists():
    n = len(vl.parse_bib(bib))
    check(OK if n else WARN, f"Bibliography {bib.relative_to(vl.ROOT)} ({n} entries)",
          "Empty: set up the Better BibTeX auto-export (Guide/02_Setup_Zotero.md).")
else:
    check(FAIL, "References/library.bib missing", "Set up the Better BibTeX auto-export (Guide/02_Setup_Zotero.md).")

plugins = vl.ROOT / ".obsidian" / "plugins"
for pid, name in [("obsidian-zotero-desktop-connector", "Zotero Integration"), ("templater-obsidian", "Templater"),
                  ("dataview", "Dataview"), ("cmdr", "Commander"), ("obsidian-git", "Obsidian Git (optional)")]:
    present = (plugins / pid / "main.js").exists()
    status = OK if present else (WARN if "optional" in name else FAIL)
    check(status, f"Obsidian plugin: {name}", "" if present else "Install it from Settings > Community plugins (Guide/03_Setup_Obsidian.md).")

if (vl.ROOT / "_setup").exists():
    check(FAIL, "Agent and GitHub files not installed yet", "Run once: bash _setup/finish_setup.sh")

for f in ["CLAUDE.md", "Agent/Memory.md", ".claude/settings.json"]:
    check(OK if (vl.ROOT / f).exists() else FAIL, f"Agent file {f}")

mem = (vl.ROOT / "Agent" / "Memory.md")
if mem.exists() and "- Name:\n" in mem.read_text(encoding="utf-8"):
    check(WARN, "Agent memory is still empty", "Open Claude Code in the vault and run /setup-vault.")

try:
    with urllib.request.urlopen("http://127.0.0.1:23119/connector/ping", timeout=2) as r:
        check(OK, "Zotero is running (connector reachable)")
    try:
        with urllib.request.urlopen("http://127.0.0.1:23119/better-bibtex/cayw?probe=true", timeout=2) as r:
            check(OK, "Better BibTeX is installed")
    except Exception:  # noqa: BLE001
        check(WARN, "Better BibTeX did not answer", "Install Better BibTeX in Zotero (Guide/02_Setup_Zotero.md).")
    try:
        with urllib.request.urlopen("http://127.0.0.1:23119/api/users/0/items?limit=1", timeout=2) as r:
            json.loads(r.read() or b"[]")
            check(OK, "Zotero local API enabled (optional)")
    except Exception:  # noqa: BLE001
        check(WARN, "Zotero local API is off (optional)",
              "Zotero > Settings > Advanced > 'Allow other applications on this computer to communicate with Zotero'.")
except Exception:  # noqa: BLE001
    check(WARN, "Zotero is not running (or not on this computer)", "Start Zotero before importing papers.")

width = max(len(l) for _, l, _ in results)
for status, label, hint in results:
    print(f"[{status}] {label.ljust(width)}  {hint if status != OK else ''}".rstrip())
sys.exit(1 if any(s == FAIL for s, _, _ in results) else 0)
