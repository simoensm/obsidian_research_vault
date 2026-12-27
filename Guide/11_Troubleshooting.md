---
type: guide
---

# Troubleshooting and FAQ

First, run `python3 scripts/doctor.py` in the vault folder. It checks Python, git, the GitHub remote, the bibliography, the plugins, the agent files and the Zotero connection, and tells you what to fix.

## Zotero and Obsidian

**"Zotero Integration: Paper note" does nothing, or the progress bar flashes and disappears.** Zotero must be running with Better BibTeX installed. Restart Zotero, then try **Zotero Integration: Data explorer** to see if the connection works. After a major Zotero update, Better BibTeX may migrate citation keys; let it finish, restart Zotero, and update Better BibTeX. The Obsidian plugin is updated rarely; if it stops working after an update, use `/import` (bibliography method) in the meantime: it creates the same notes without the plugin.

**The note is created but highlights are missing.** Highlights must be made in Zotero's own PDF reader (not in another PDF app). Re-run the import after highlighting; your Synthesis is kept.

**Re-importing erased my notes.** Only text between `%% begin notes %%` and `%% end notes %%` is kept. Restore the old version from git (`git log -p Papers/<citekey>.md`, or the History button on GitHub, or ask the agent "restore my notes for <citekey> from the last commit").

**Citekeys look like `vaswaniAttentionAllYou2017` instead of `Vaswani2017_Attention`.** Set the formula in Better BibTeX (see [[02_Setup_Zotero]]) and refresh the keys. Existing notes keep their old names; rename them in Obsidian (links update automatically) or keep both styles.

**`library.bib` does not update.** Check Zotero > Settings > Better BibTeX > Automatic export: the export must point to the vault's `References/library.bib` with "on change". If you moved the vault, recreate the export.

**HOME shows code blocks instead of tables.** Enable the Dataview plugin.

**Templater syntax `<% ... %>` appears in a new note.** The note was created with Obsidian's core "Insert template" instead of Templater. Use **Templater: Create new note from template**.

**"Full text failed" or Python not found when using Research Vault Tools.** Obsidian does not always see the same Python as your Terminal. Run `which python3` in Terminal and paste that path in **Settings > Research Vault Tools > Python**.

**The note is slow to open or scroll.** The full text is embedded in it. Set **Settings > Research Vault Tools > Full text in the paper note** to *Link* and run *Add full text to current paper note* again.

**The Full text box says the file does not exist.** The text has not been extracted yet: run `python3 scripts/extract_fulltext.py --citekey <citekey>` or `/fulltext <citekey>`.

**"this item has no PDF in Zotero".** The Zotero item really has no PDF attached (common when the browser button saved a page without access to the PDF). In Zotero, right-click the item > **Find Full Text** (Zotero looks for a legal open-access copy), or drag the PDF onto the item, then run *Add full text to current paper note* again.

**"no PDF" for a paper.** The PDF is not attached in Zotero, or the bibliography was exported without the `file` field (Better BibTeX > Export > Fields to omit must not contain `file`). Use `--pdf "/path/to/file.pdf"` for a one-off.

**"no text" or garbled full text.** Scanned PDFs have no text layer: in Zotero right-click the item > Reindex Item (Zotero runs OCR-free indexing only), or run OCR first. For two-column papers that come out mixed up, try `--force --method pypdf` or `--force --method zotero-cache`.

## The agent

**The agent says it only read the abstract.** The note has no `pdf:` path. Either the PDF is not in Zotero, or the bibliography was exported without the `file` field, or the agent runs on another computer. Attach the PDF in the conversation or fix the export.

**The agent created a duplicate concept.** Add the other spelling to the `aliases` of the right concept, merge the two notes (Obsidian core plugin "Note composer: Merge current file with another file"), and run `/link`.

**The agent asks permission for every command.** Allowed commands are listed in `.claude/settings.json` under `permissions.allow`. Add the ones you trust there.

**A command does not exist.** Commands must be in `.claude/commands/` of the folder where you started Claude Code. Start `claude` from the vault root.

## Git and GitHub

**"Push rejected" / "non-fast-forward".** Another computer pushed first. `git pull --rebase` then push, or just run `scripts/autocommit.sh --push`, which does both.

**Merge conflict in a note.** Open the note, find the `<<<<<<<`, `=======` and `>>>>>>>` lines, keep the right text, delete the markers, commit. Or ask the agent to resolve it.

**I committed something private.** Delete it, commit, and if it was a password or key, change that password: git history keeps old versions. Ask for help before rewriting history.

**The weekly GitHub Action fails at "Commit report".** Give Actions write permission: Settings > Actions > General > Workflow permissions > Read and write.

## Version check

**Many "Could not check" lines.** The free APIs limit request rates. Wait an hour and re-run, add `VAULT_CONTACT_EMAIL`, or get a free Semantic Scholar API key. The agent's `/check-versions` falls back to web search for papers the APIs could not reach.

**It says "cited without a version".** Your Zotero item points to `arxiv.org/abs/<id>` without `v1`, `v2`. Add the version you read to the URL in Zotero so future checks can compare.

## FAQ

**Is my data private?** The notes are on your computer and in your (private) GitHub repository. When you use the agent, the content it reads is sent to Claude to be processed, as with any use of Claude. PDFs are never uploaded to GitHub.

**Does it work on Windows?** Yes. Use Git for Windows (it includes Git Bash for `autocommit.sh`) and Python from python.org. Claude Code runs natively on Windows or in WSL.

**Can I use it without the AI?** Yes. Zotero, Obsidian, the templates, Dataview and GitHub work on their own, and the scripts run by hand. The agent saves time, it is not required.

**Can I use it on my phone?** Obsidian mobile can open the vault through Obsidian Sync, iCloud, or a git plugin. Zotero import and the agent need a computer.
