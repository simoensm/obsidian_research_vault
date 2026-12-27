# Research Vault

**A research workspace for students, researchers and professionals: Zotero for sources, Obsidian for thinking, Claude as a research assistant, GitHub so nothing is ever lost.**

Save a paper in Zotero, and in two minutes it becomes a structured note in Obsidian, summarized from the full PDF, linked to the concepts and projects it relates to, checked for newer versions, and committed to GitHub. Over weeks, the links grow into a knowledge graph you (and the AI) can query.

```mermaid
flowchart LR
    Z[Zotero<br/>sources, PDFs, highlights] -- Better BibTeX --> B[library.bib]
    Z -- Zotero Integration plugin --> O[Obsidian<br/>notes + knowledge graph]
    B -- bib_sync.py --> O
    A[Claude agent<br/>summaries, links, Q&A,<br/>version checks] <--> O
    A --> B
    O -- git --> G[GitHub<br/>history, backup,<br/>weekly checks]
```

## What you get

- **A ready-made Obsidian vault**: folders for papers, concepts, projects, courses and questions; a HOME dashboard with your reading queue; templates for every note type; graph colours pre-set.
- **Zotero integration**: one command imports a paper with metadata, abstract and all your PDF highlights. Your bibliography (`References/library.bib`) updates itself whenever Zotero changes.
- **An AI research agent** (Claude Code) with eighteen commands: `/summarize` a paper from its PDF, `/link` notes into a graph, `/ask` questions answered from your own notes with citations, `/lit-review`, `/find-papers`, `/check-versions`, `/weekly-review`, `/commit`, plus research and writing commands (`/plan-project`, `/research-question`, `/choose-method`, `/brainstorm`, `/concept-matrix`, `/draft`, `/review-draft`). It never invents sources and never overwrites your own writing.
- **Version tracking for papers**: new arXiv versions, preprints that got published, corrections and retractions, checked through arXiv, Semantic Scholar and Crossref, every Monday on GitHub.
- **Automatic saving**: commit and push at the end of every agent session, plus health checks on GitHub.
- **A complete guide** in `Guide/`, written for people who have never used these tools.

## Quick start

0. If the folder contains `_setup/`, run `bash _setup/finish_setup.sh` once (it installs `.claude/` and `.github/`).
1. Get your own copy: **Use this template** on GitHub (private repository), or download the ZIP.
2. Install **Zotero** + **Better BibTeX**, and export your library to `References/library.bib` with "Keep updated". [Guide](Guide/02_Setup_Zotero.md)
3. Open the folder in **Obsidian** and enable the plugins. [Guide](Guide/03_Setup_Obsidian.md)
4. Push it to **GitHub**. [Guide](Guide/04_Setup_GitHub.md)
5. Install **Claude Code**, run `claude` in the folder, then `/setup-vault`. [Guide](Guide/05_Setup_The_AI_Agent.md)

Then read [the daily workflow](Guide/06_Daily_Workflow.md). Start with [Guide/00_Start_Here.md](Guide/00_Start_Here.md) for the full documentation, and [How it all fits together](Guide/01_How_It_All_Fits_Together.md) for the architecture.

## Repository layout

| Path | Purpose |
|------|---------|
| `HOME.md` | Dashboard (open it in Obsidian) |
| `Guide/` | Documentation, 13 short pages, including a research and thesis method guide |
| `Papers/`, `Concepts/`, `Projects/`, `Courses/`, `Questions/`, `Inbox/`, `Daily Notes/` | Your notes |
| `Brainstorm/`, `Drafts/` | Idea bank, brainstorm sessions and writing drafts |
| `References/library.bib` | Bibliography, auto-exported by Better BibTeX |
| `Templates/` | Note templates: Zotero import, concept, project home and planner, research question, methodology, brainstorm, idea, draft, thesis outline, concept matrix, review protocol, supervisor meeting... |
| `CLAUDE.md` | The agent's instructions and rules |
| `.claude/commands/` | The agent's slash commands |
| `.claude/agents/` | Helper agent for batch summaries |
| `.claude/settings.json` | Agent permissions and the auto-commit hook |
| `Agent/` | Agent memory, session log, generated reports |
| `scripts/` | Python tools (standard library only): bibliography sync, link analysis, version check, setup doctor, auto-commit |
| `.github/workflows/` | Weekly version check and health check on GitHub Actions |
| `.obsidian/` | Obsidian settings and plugins (Zotero Integration, Templater, Dataview, Commander) |

## Requirements

Zotero 7 or newer with Better BibTeX, Obsidian 1.4 or newer, git, Python 3.9 or newer, and for the agent a Claude plan that includes Claude Code (or an Anthropic Console account). Works on macOS, Windows and Linux.

## Credits

Built on [Zotero](https://www.zotero.org), [Better BibTeX](https://retorque.re/zotero-better-bibtex/), [Obsidian](https://obsidian.md) and its community plugins [Zotero Integration](https://github.com/mgmeyers/obsidian-zotero-integration), [Templater](https://github.com/SilentVoid13/Templater), [Dataview](https://github.com/blacksmithgu/obsidian-dataview) and [Commander](https://github.com/phibr0/obsidian-commander), and [Claude Code](https://code.claude.com). Paper metadata from the [arXiv](https://arxiv.org/help/api), [Semantic Scholar](https://www.semanticscholar.org/product/api) and [Crossref](https://www.crossref.org/documentation/retrieve-metadata/rest-api/) APIs.

Originally developed by Mathias Simoens for a machine-learning research project, then generalised for any field. The bundled Obsidian plugins keep their own licences (see each plugin's repository).
