---
type: guide
---

# Start here

This vault is a complete research workspace. It connects four tools so that every source you read becomes a note, every note is connected to the others, and nothing is ever lost.

| Tool | Its job in one sentence |
|------|-------------------------|
| **Zotero** | Collects your sources (papers, books, reports, web pages) and their PDFs, highlights and references. |
| **Obsidian** | Where you read, write and see how your knowledge connects (the graph). |
| **Claude** (the AI agent) | Summarizes papers, builds links, answers questions from your notes, checks for new paper versions and saves your work. |
| **GitHub** | Stores the whole vault online with its full history, so you can go back to any version and work from several computers. |

## Who this is for

- **Students**: course notes, assignments, exam preparation, a thesis.
- **Researchers**: literature reviews, reading groups, a paper or a PhD.
- **Professionals**: client research, market studies, technical reports, keeping up with a field.

## Read the guide in this order

1. [[01_How_It_All_Fits_Together]] - the big picture (5 minutes, read this first)
2. [[02_Setup_Zotero]] - install Zotero and Better BibTeX, set up the automatic bibliography
3. [[03_Setup_Obsidian]] - open the vault, enable the plugins, connect Zotero
4. [[04_Setup_GitHub]] - put the vault online and back it up automatically
5. [[05_Setup_The_AI_Agent]] - install Claude Code and personalise the agent
6. [[06_Daily_Workflow]] - what a normal day looks like: from a PDF to a linked note
7. [[07_Knowledge_Graph_Rules]] - how notes are named, tagged and linked
8. [[08_Agent_Commands]] - every command the agent understands
9. [[09_Automation]] - automatic commits, weekly version checks, health checks
10. [[10_Adapt_To_Your_Field]] - examples for law, medicine, business, humanities, engineering
11. [[11_Troubleshooting]] - when something does not work
12. [[12_Doing_Good_Research]] - research and thesis method: questions, literature, methods, planning, writing

Setup takes about 45 minutes the first time. After that, adding a paper takes two minutes.

## The 30-second version

```
Find a paper -> save it to Zotero (one click in your browser)
             -> highlight the PDF in Zotero
             -> Better BibTeX updates References/library.bib automatically
             -> in Obsidian: "Zotero Integration: Import notes"  (or ask the agent: /import)
             -> ask the agent: /summarize <citekey>
             -> the agent links it to your concepts and projects, then commits to GitHub
```

## Folder map

```
your-vault/
  HOME.md              your dashboard: reading queue, recent notes, projects
  CLAUDE.md            instructions the AI agent reads every time it starts
  Guide/               this documentation
  Papers/              one note per source, named by citekey
  Concepts/            one note per idea: the hubs of your knowledge graph
  Projects/            one folder per assignment, thesis or report
  Courses/             lecture notes, one folder per course
  Questions/           answers worth keeping, with sources
  Inbox/               quick thoughts to sort later
  Brainstorm/          idea bank, idea notes, brainstorm sessions
  Drafts/              writing drafts before they go into a project
  Daily Notes/         optional daily log
  References/          library.bib, exported automatically from Zotero
  Templates/           note templates used by Obsidian and the agent
  Agent/               the agent's memory, session log and reports
  scripts/             small Python tools the agent (and you) can run
  .claude/             the agent's commands, subagent and permissions
  .github/workflows/   automatic checks that run on GitHub
  .obsidian/           Obsidian settings and plugins
```

The example notes (`Vaswani2017_Attention`, `He2016_Deep`, `Self_Attention`, `Example Project`) show what finished notes look like. Delete them when you are ready, or let the agent do it during `/setup-vault`.
