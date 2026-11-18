---
type: guide
---

# Step 4: Set up the AI agent

Time: about 10 minutes. You need a Claude account (a Pro, Max, Team or Enterprise plan, or an
Anthropic Console account with API credits).

## 4.1 What "the agent" is

The agent is **Claude Code** started inside the vault folder. Claude Code can read and edit files,
run the small scripts in `scripts/`, search the web and use git. Three things in the vault turn it
into a research assistant instead of a general-purpose tool:

| File | Role |
|------|------|
| `CLAUDE.md` | The agent's instructions: how the vault is organised, its rules (never invent sources, never edit the bibliography, write only in the Synthesis section...), how to link notes. Claude Code reads it automatically at every start. |
| `.claude/commands/*.md` | The slash commands (`/summarize`, `/link`, `/ask`...). Each file is a step-by-step procedure. |
| `.claude/agents/paper-summarizer.md` | A helper agent that summarizes one paper in its own context, so batches of 20 PDFs do not overload the main conversation. |
| `.claude/settings.json` | Permissions (which commands it may run without asking) and the hook that commits your work when a session ends. |
| `Agent/Memory.md` | What the agent knows about you and your work. Read at every start, updated at the end. |

Because all of this is in plain text files, you can read and change every rule. If you want shorter
summaries, edit `.claude/commands/summarize.md`. If you want the agent to write in French, say so in
`Agent/Memory.md`.

## 4.2 Install Claude Code

Pick one:

**Desktop app (no terminal).** Install the Claude desktop app, open the Code tab and choose the vault folder.

**Terminal.** On macOS, Linux or WSL:

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

On Windows PowerShell:

```powershell
irm https://claude.ai/install.ps1 | iex
```

Then open a new terminal, check with `claude --version`, and follow the official guide if anything
differs on your system: <https://code.claude.com/docs/en/quickstart>.

Python 3.9 or newer is also needed for the scripts (macOS and Linux usually have it; on Windows install
it from <https://www.python.org/downloads/> and tick "Add to PATH").

## 4.3 Start it in the vault

```bash
cd path/to/your-vault
claude
```

The first time, Claude Code asks you to log in and to trust the folder. Then type:

```
/setup-vault
```

The agent checks your installation (`scripts/doctor.py`), asks a few questions about you, your field,
your note language and your projects, fills `Agent/Memory.md`, creates your project and course folders,
and offers to remove the example notes.

## 4.4 Talk to it

You can use the commands, or just ask in plain language. These two are equivalent:

```
/summarize He2016_Deep
Summarize the ResNet paper and link it to my concepts.
```

Useful first requests:

- "Import the papers I added to Zotero today."
- "What do my papers say about overfitting? Save the answer."
- "Which of my papers are preprints that have since been published?"
- "Write a literature review on attention mechanisms for my thesis project."
- "Find five recent survey papers on federated learning."

The full list is in [[08_Agent_Commands]].

## 4.5 Where the agent reads PDFs from

The agent reads the PDF of a paper at the path stored in the note's `pdf:` field, which comes from
Better BibTeX (`file` field in `library.bib`). This works when Claude Code runs on the same computer
as Zotero. If there is no PDF path (or you run the agent elsewhere), it summarizes from the abstract
and your highlights and says so clearly; you can also drag a PDF into the conversation.

## 4.6 What the agent is allowed to do on its own

Set in `.claude/settings.json`:

- **Allowed without asking:** running the vault scripts, `git status/diff/log/add/commit/pull/push`,
  web search.
- **Always blocked:** editing `References/library.bib` (Zotero owns it), force-pushing, `git reset --hard`.
- **Everything else** (other shell commands, deleting files) asks you first.

To review every push yourself, remove `"Bash(git push)"` from the allow list and remove `--push` from the
`SessionEnd` hook. The agent will then only commit locally and you push when you are ready.

## 4.7 Optional: give the agent direct access to Zotero

The standard setup reaches Zotero through `library.bib` and the PDF paths, which is enough for everything
in this guide. If you want the agent to search your Zotero library, collections and full-text index
directly, community-built Zotero MCP servers exist (search "zotero mcp" on GitHub). They are third-party
software: read their instructions and permissions before installing, and enable Zotero's local API
(Settings > Advanced > "Allow other applications on this computer to communicate with Zotero").

## 4.8 Using another AI tool

The rules in `CLAUDE.md` and the procedures in `.claude/commands/` are plain Markdown. Most AI coding
agents can follow them: point your tool at `CLAUDE.md` (many read an `AGENTS.md` file; you can copy
`CLAUDE.md` to that name). The scripts in `scripts/` are ordinary Python and work with any tool, or by hand.

## Check

- [ ] `claude` starts in the vault and `/setup-vault` runs.
- [ ] `python3 scripts/doctor.py` shows no `FAIL` lines.
- [ ] `/summarize He2016_Deep` fills the example note.

Next: [[06_Daily_Workflow]]
