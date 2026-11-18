#!/usr/bin/env bash
# Commit (and optionally push) every change in the vault.
#
#   scripts/autocommit.sh                      commit with an automatic message
#   scripts/autocommit.sh "summarize He2016"   commit with your message
#   scripts/autocommit.sh --push "message"     commit, pull --rebase, push
#
# Used by the AI agent (/commit), by the Claude Code SessionEnd hook and by you.
# Does nothing if there is nothing to commit.
set -euo pipefail

PUSH=0
if [[ "${1:-}" == "--push" ]]; then PUSH=1; shift; fi
MSG="${1:-}"

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

if ! git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "Not a git repository: $ROOT (run 'git init' first, see Guide/04_Setup_GitHub.md)" >&2
  exit 1
fi

git add -A
if git diff --cached --quiet; then
  echo "Nothing to commit."
else
  COUNT=$(git diff --cached --name-only | wc -l | tr -d ' ')
  ADDED=$(git diff --cached --name-only --diff-filter=A -- 'Papers/*.md' | wc -l | tr -d ' ')
  if [[ -z "$MSG" ]]; then
    MSG="vault: update $(date +%Y-%m-%d) ($COUNT files"
    [[ "$ADDED" != "0" ]] && MSG="$MSG, $ADDED new papers"
    MSG="$MSG)"
  fi
  BODY=$(git diff --cached --name-status | head -40)
  git commit -q -m "$MSG" -m "$BODY"
  echo "Committed: $MSG"
fi

if [[ "$PUSH" == "1" ]]; then
  if git remote get-url origin >/dev/null 2>&1; then
    BRANCH=$(git rev-parse --abbrev-ref HEAD)
    git pull --rebase --autostash -q origin "$BRANCH" 2>/dev/null || echo "Pull skipped (new branch or offline)."
    git push -q -u origin "$BRANCH" && echo "Pushed to origin/$BRANCH."
  else
    echo "No 'origin' remote yet, skipping push (see Guide/04_Setup_GitHub.md)." >&2
  fi
fi
