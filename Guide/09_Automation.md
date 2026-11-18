---
type: guide
---

# Automation

Everything that can run without you, and how to switch each piece on or off.

| Automation | Runs where | When | Switch |
|------------|-----------|------|--------|
| Bibliography refresh | Zotero (Better BibTeX) | every change in Zotero | Zotero > Settings > Better BibTeX > Automatic export |
| Commit + push after each agent session | your computer | when a Claude Code session ends | `hooks.SessionEnd` in `.claude/settings.json` |
| Commit + push while you write | your computer (Obsidian Git) | every N minutes | Obsidian Git settings |
| Vault health check | GitHub Actions | every push | `.github/workflows/vault-health.yml` |
| Paper version check | GitHub Actions | every Monday, or by hand | `.github/workflows/check-paper-versions.yml` |
| Weekly review | you, with the agent | when you run `/weekly-review` | - |

## Automatic commits

`scripts/autocommit.sh` stages every change, writes a message like
`vault: update 2026-03-02 (7 files, 2 new papers)` with the list of changed files in the body, commits,
and with `--push` pulls the latest version first (so two computers do not conflict) and pushes.
It does nothing when nothing changed, so it is safe to run as often as you like.

The agent calls it at the end of every session through this hook in `.claude/settings.json`:

```json
"hooks": {
  "SessionEnd": [
    { "hooks": [ { "type": "command",
      "command": "bash \"$CLAUDE_PROJECT_DIR/scripts/autocommit.sh\" --push \"vault: auto-save at end of Claude session\"" } ] }
  ]
}
```

Remove `--push` to commit locally only; delete the block to turn it off.

## Checking for new versions of papers

Papers change after you save them: a preprint gets published in a journal (with corrections), the
authors post a v3 on arXiv, or a paper is corrected or retracted. `scripts/check_versions.py` checks
each reference against three free sources:

| Source | What it tells you |
|--------|-------------------|
| arXiv API | the latest version number and date; the DOI and journal reference once published |
| Semantic Scholar API | the venue and DOI of the published version of a preprint |
| Crossref API | for DOIs: corrections, retractions, links between preprint and published versions |

Results go to `Agent/Reports/version_report.md`, sorted into "Needs attention", "For information",
"Could not check" and "Up to date". With `--update-notes` each paper note gets `version_checked`,
`newer_version` and `latest_version`, and HOME lists the papers with a newer version.

Tip: cite arXiv papers **with their version** (Zotero URL `https://arxiv.org/abs/1706.03762v1`, or
`eprint = {1706.03762v1}`) so the check can tell you when a newer one exists.

**On GitHub, every Monday.** The workflow runs the check and commits the report. To make it work:

1. GitHub repository > **Settings > Actions > General > Workflow permissions** > **Read and write**.
2. Optional, recommended: **Settings > Secrets and variables > Actions > Variables** > add
   `VAULT_CONTACT_EMAIL` with your e-mail (APIs treat identified users better).
3. Optional: add a `SEMANTIC_SCHOLAR_API_KEY` **secret** if you have a free key from Semantic Scholar;
   checks of large libraries become faster.
4. Run it once by hand: **Actions > Check paper versions > Run workflow**.

**On your computer, any time.** `/check-versions` in the agent, or:

```bash
python3 scripts/check_versions.py --citekey Vaswani2017_Attention
python3 scripts/check_versions.py --title "attention is all you need"     # before you even save it
```

The free APIs are rate-limited, so the script waits between calls: expect about 5 to 10 seconds per paper.

## Health check on every push

`vault-health.yml` runs `bib_sync.py` and `suggest_links.py --broken-only` on GitHub after each push and
writes the results in the run summary (**Actions** tab > the latest run). It never fails the build, it
only informs.

## Adding your own automation

Ideas, all doable with a small script plus a workflow or a command:

- a daily note created every morning with today's deadlines from your project homes;
- an alert (GitHub issue) when a retraction appears in the version report;
- a monthly export of your literature review to PDF with Pandoc;
- a scheduled Claude task that runs `/weekly-review` every Friday.
