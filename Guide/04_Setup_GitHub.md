---
type: guide
---

# Step 3: Put the vault on GitHub

Time: about 10 minutes. GitHub stores your vault online with its full history. Free accounts can
have unlimited **private** repositories, which is what you want for your notes.

## 3.1 Create the repository

**Option A: from this template (easiest).** If you found this vault on GitHub, click
**Use this template > Create a new repository**, give it a name (for example `my-research-vault`),
choose **Private**, and create it. Then clone it:

```bash
git clone https://github.com/<your-username>/my-research-vault.git
```

**Option B: from a folder on your computer.**

1. Create an empty private repository on <https://github.com/new> (no README, no .gitignore).
2. In a terminal, inside the vault folder:

```bash
git init
git add -A
git commit -m "start: research vault"
git branch -M main
git remote add origin https://github.com/<your-username>/my-research-vault.git
git push -u origin main
```

**No terminal?** Install GitHub Desktop (<https://desktop.github.com>), choose
**File > Add local repository**, select the vault folder and click **Publish repository** (tick "Keep this code private").

## 3.2 Sign in once

The first push asks you to sign in. The simplest ways:

- GitHub Desktop handles it for you, or
- install the GitHub CLI (<https://cli.github.com>) and run `gh auth login` once.

After that, `git push` (and the agent's `/commit`) works without asking again.

## 3.3 What is saved, and what is not

The `.gitignore` file decides this. By default:

| Saved on GitHub | Not saved |
|-----------------|-----------|
| All notes (`.md`), templates, guide | PDFs (they stay in Zotero) |
| `References/library.bib` | Obsidian's window layout (`workspace.json`) |
| Obsidian settings and plugins | Obsidian's cache |
| Agent memory and reports | Python caches, `.env` files with keys |
| Scripts and GitHub Actions | System files (`.DS_Store`, `Thumbs.db`) |

If some notes are private even from your own GitHub (for example a personal journal), add their folder
to `.gitignore`.

## 3.4 How saving works day to day

You never have to think about git if you do not want to:

- **The agent commits for you.** Every Claude session ends with an automatic commit and push (a hook in
  `.claude/settings.json`), and `/commit` does it on demand with a clear message.
- **Obsidian Git** (optional, see [[03_Setup_Obsidian]]) commits every few minutes while you write.
- **By hand:** `scripts/autocommit.sh --push "my message"`.

To see history: on GitHub, open any note and click **History**. To restore an old version, copy its
content back, or ask the agent ("restore Concepts/X.md as it was last Friday").

## 3.5 Working from two computers or with teammates

- Always **pull before you start** (`git pull`, or Obsidian Git does it on open) and push when you stop.
- Each person needs their own Zotero. For a shared bibliography, use a Zotero **group library** and
  point the Better BibTeX auto-export of that group to `References/library.bib`.
- Conflicts are rare with Markdown, because people usually edit different notes. If one happens, git
  marks it in the file; keep the right lines and commit.

## 3.6 The automatic checks on GitHub

Two workflows in `.github/workflows/` run on GitHub's servers (free for private repositories within the
monthly minutes, which these small jobs barely use):

- **Vault health**, on every push: bibliography vs notes, broken links. Results appear under
  **Actions** in the run summary.
- **Check paper versions**, every Monday: looks for new versions of your papers and commits
  `Agent/Reports/version_report.md`.

They need write permission to commit the report: **Settings > Actions > General > Workflow permissions >
Read and write permissions**. Details in [[09_Automation]].

## Check

- [ ] Your repository on GitHub shows the vault folders.
- [ ] `git push` works without a password prompt.
- [ ] The **Actions** tab shows "Vault health" after a push.

Next: [[05_Setup_The_AI_Agent]]
