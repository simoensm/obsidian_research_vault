---
type: guide
---

# Agent commands

Type these in Claude Code, started inside the vault. Arguments in `<>` are required, in `[]` optional.
You can always ask the same thing in plain language instead.

| Command | What it does | Example |
|---------|--------------|---------|
| `/setup-vault` | First-run interview: who you are, field, note language, projects. Fills `Agent/Memory.md`, creates folders, removes examples if you want. | `/setup-vault` |
| `/import [citekey ...]` | Finds references that are in `library.bib` but have no note, creates the notes and summarizes them. | `/import` |
| `/summarize <citekey>` | Reads the PDF, writes the Synthesis, links concepts, related papers and projects. | `/summarize He2016_Deep` |
| `/link [note]` | Fixes broken links, adds missing links, proposes and creates recurring concepts. | `/link Papers/He2016_Deep.md` |
| `/ask <question>` | Answers from your notes, every claim cited; offers to save the answer in `Questions/`. | `/ask what limits transformers on long texts?` |
| `/lit-review <topic>` | Writes a thematic literature review from your summarized papers, ready for Pandoc export. | `/lit-review attention in vision` |
| `/find-papers <topic>` | Searches the web for papers you do not have, and prepares a list of DOIs to paste into Zotero. | `/find-papers survey graph neural networks` |
| `/check-versions [paper]` | Newer arXiv versions, published versions of preprints, corrections and retractions. | `/check-versions Vaswani2017_Attention` |
| `/sync-bib` | Compares the bibliography with the paper notes and explains each mismatch. | `/sync-bib` |
| `/weekly-review` | Inbox triage, reading queue, graph health, missed connections, memory update, commit. | `/weekly-review` |
| `/commit [message]` | Commits and pushes everything with a clear message. | `/commit summaries for chapter 2` |

## What each command touches

| Command | Reads | Writes |
|---------|-------|--------|
| `/import`, `/summarize` | `library.bib`, PDFs, paper notes, concepts | paper notes (frontmatter + Synthesis), new concept notes |
| `/link` | all notes | links inside notes, new concept notes |
| `/ask` | all notes, PDFs | optionally one note in `Questions/` |
| `/lit-review` | paper notes | one review note in a project folder |
| `/find-papers` | memory, bibliography, web | `Inbox/to_import.txt` |
| `/check-versions` | `library.bib`, arXiv, Semantic Scholar, Crossref | `Agent/Reports/version_report.md`, version fields in paper notes |
| `/sync-bib` | `library.bib`, paper notes | `Agent/Reports/bib_report.md` |
| `/weekly-review` | everything | Inbox moves, links, `Agent/Memory.md`, `Agent/Session_Log.md` |

The agent never edits `References/library.bib`: new references always enter through Zotero.

## The scripts behind the commands

You can run these yourself in a terminal, from the vault folder:

```bash
python3 scripts/doctor.py                          # is everything installed and connected?
python3 scripts/bib_sync.py                        # bibliography vs notes
python3 scripts/bib_sync.py --create               # create notes for new references
python3 scripts/suggest_links.py                   # graph health
python3 scripts/check_versions.py                  # new versions of all papers
python3 scripts/check_versions.py --title "deep residual learning"
scripts/autocommit.sh --push "my message"          # save to GitHub
python3 -m unittest discover scripts/tests         # self-test of the scripts (offline)
```

## Writing your own commands

A command is a Markdown file in `.claude/commands/`. The file name is the command name, the text is the
procedure, `$ARGUMENTS` is replaced by what you type after the command. For example, create
`.claude/commands/flashcards.md`:

```markdown
---
description: Make exam flashcards from a lecture or concept note
argument-hint: "<note>"
---

Read $ARGUMENTS and the concept notes it links to. Write 10 question/answer flashcards
in a new section "## Flashcards" at the end of the note, one "Q:" and "A:" line each.
Cite the source note of every answer.
```

Then `/flashcards Courses/Econometrics/L03 - Panel data.md` works. Ideas for your own commands: exam
practice questions, a weekly email to your supervisor, a methods-section draft, a glossary for a project.
