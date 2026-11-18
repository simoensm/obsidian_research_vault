---
type: guide
---

# How it all fits together

## The idea

Most people keep sources in one place (a downloads folder, a reference manager), notes in another
(Word, paper, a notes app) and never connect the two. When they write the thesis or the report, they
re-read everything. This vault fixes that by giving each tool one clear job and connecting them with
a single shared identifier: the **citekey**.

A citekey is a short, stable name for a source, like `Vaswani2017_Attention`. Zotero creates it,
and the same key is used:

- as the **file name** of the paper note in Obsidian: `Papers/Vaswani2017_Attention.md`
- as the **link** to that paper from any other note: `[[Vaswani2017_Attention]]`
- as the **citation** in LaTeX (`\cite{Vaswani2017_Attention}`) or Word via Pandoc (`[@Vaswani2017_Attention]`)
- as the **identifier** the AI agent uses to find, summarize and check the paper.

## The four layers

```mermaid
flowchart LR
    subgraph Collect["1. Collect - Zotero"]
        W[Browser / PDF / DOI] --> Z[(Zotero library<br/>PDFs + highlights)]
        Z -- Better BibTeX<br/>auto-export --> B[References/library.bib]
    end
    subgraph Think["2. Think - Obsidian"]
        Z -- Zotero Integration plugin<br/>import notes --> P[Papers/citekey.md]
        P --- C[Concepts/]
        P --- PR[Projects/]
        C --- CO[Courses/]
        G((Graph view))
    end
    subgraph Assist["3. Assist - Claude agent"]
        A[Claude Code<br/>CLAUDE.md + commands]
        A -- reads PDFs, writes summaries --> P
        A -- creates and links --> C
        A -- compares --> B
        A -- arXiv / Semantic Scholar / Crossref --> V[Version report]
    end
    subgraph Keep["4. Keep - GitHub"]
        R[(GitHub repository<br/>full history)]
        GA[GitHub Actions<br/>weekly checks]
    end
    P & C & PR & B --> |git commit + push| R
    R --> GA --> V
```

### 1. Collect: Zotero

Zotero is where every source enters. You save a paper with one click from your browser, Zotero
downloads the PDF and fills in authors, year, journal and DOI. You read and highlight the PDF inside
Zotero. Better BibTeX, a Zotero add-on, gives each item its citekey and keeps a file called
`References/library.bib` up to date automatically. That file is your complete bibliography, always
current, inside the vault.

### 2. Think: Obsidian

Obsidian is a note-taking app that works on plain text files (Markdown). Every note is a `.md` file
in a folder, so nothing is locked in. Its power is **links**: writing `[[Self_Attention]]` in a note
creates a connection, and Obsidian's graph view shows all these connections as a map of your knowledge.

The **Zotero Integration** plugin pulls a paper from Zotero into Obsidian: metadata, abstract, and all
your highlights and comments with page numbers. It uses the template `Templates/zotero-import-paper.md`
so every paper note has the same structure. The **Dataview** plugin turns the vault into a database:
HOME shows your reading queue, each concept lists the papers that use it, each project lists its papers.

### 3. Assist: the Claude agent

The agent is Claude running in the vault folder (through Claude Code). When it starts it reads
`CLAUDE.md`, which explains the vault's structure and rules, and `Agent/Memory.md`, which tells it who
you are and what you are working on. You talk to it in plain language, or use short commands like
`/summarize Vaswani2017_Attention`. It can:

- read the PDF of a paper and write a structured summary into the note;
- link the paper to your concepts, projects and related papers, creating concept notes when an idea recurs;
- answer questions from your notes, with every claim linked to its source;
- write literature reviews across many papers;
- check that the bibliography and the notes match;
- look for newer versions of your papers (new arXiv versions, published versions of preprints,
  corrections and retractions);
- commit and push your work to GitHub.

The agent is only as good as your sources. It is instructed never to invent references and to say
when it only had the abstract. You stay the author: it fills a clearly delimited Synthesis section
and leaves your own notes alone.

### 4. Keep: GitHub

The whole vault is a git repository. Every change is saved as a commit, so you can see what changed
and go back to any earlier version. Pushing to GitHub gives you an online backup and lets you work
from several computers (or with teammates). GitHub Actions run small checks on GitHub's servers:
every Monday they look for new versions of your papers and commit a report, even when your computer is off.

## How the pieces talk to each other

| From | To | How | When |
|------|----|-----|------|
| Browser | Zotero | Zotero Connector extension | You click the button |
| Zotero | `library.bib` | Better BibTeX "Keep updated" export | Automatically, on every change |
| Zotero | Obsidian note | Zotero Integration plugin | You run "Import notes" |
| `library.bib` | Obsidian note | `scripts/bib_sync.py --create` | The agent runs it (`/import`), or you do |
| Note + PDF | Synthesis | The agent | `/summarize` |
| Notes | Graph | Wiki-links written by you and the agent | `/summarize`, `/link` |
| Vault | GitHub | git, `scripts/autocommit.sh` | `/commit`, end of each agent session, or Obsidian Git |
| GitHub | Reports | GitHub Actions | Every push, and every Monday |

## Two ways to import a paper, and why both exist

1. **Zotero Integration plugin (recommended).** Needs Zotero open on the same computer. Brings your
   highlights, comments and annotation images into the note.
2. **From the bibliography (`bib_sync.py`).** Works anywhere, even without Zotero running, even on
   GitHub. Creates the note from `library.bib` (metadata, abstract, PDF path). Useful for importing
   many papers at once, or as a fallback if the plugin breaks after a Zotero update.

Both produce the same note layout, and both keep the Synthesis between the markers
`%% begin notes %%` and `%% end notes %%`. You can create a note with method 2 and later run method 1
on the same paper: your highlights are added and the summary is kept.

## What is stored where

| Data | Lives in | Backed up by |
|------|----------|--------------|
| PDFs and highlights | Zotero storage on your computer | Zotero sync (free 300 MB, or WebDAV) |
| Reference metadata | Zotero, mirrored in `References/library.bib` | Zotero sync and GitHub |
| Notes, summaries, links | `.md` files in the vault | GitHub |
| Agent memory | `Agent/Memory.md` | GitHub |

PDFs are deliberately **not** stored on GitHub: they are large and often copyrighted. Zotero keeps them.
