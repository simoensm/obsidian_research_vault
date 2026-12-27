---
type: guide
---

# Daily workflow

## From a paper to a linked note (2 to 5 minutes)

```mermaid
sequenceDiagram
    actor You
    participant Z as Zotero
    participant O as Obsidian
    participant A as Claude agent
    participant G as GitHub
    You->>Z: Save paper (browser button or DOI)
    Z-->>Z: Better BibTeX updates References/library.bib
    You->>Z: Read and highlight the PDF
    You->>O: Zotero Integration: Paper note
    O-->>O: Papers/citekey.md with highlights
    You->>A: /summarize citekey
    A->>A: Read PDF, write Synthesis, link concepts and papers
    A->>G: Commit and push
```

1. **Save** the paper to Zotero: browser button on the article page, or in Zotero click the magic wand ("Add Item by Identifier") and paste a DOI, ISBN or arXiv id.
2. **Read and highlight** in Zotero's PDF reader. Use the colour convention from [[02_Setup_Zotero]] and write your thoughts as highlight comments.
3. **Import** into Obsidian: **Ctrl/Cmd + P > Zotero Integration: Paper note** (or the ribbon button). No time? Skip this and ask the agent `/import`: it creates the note from the bibliography.
4. **Summarize**: in Claude Code, `/summarize <citekey>`. The agent first adds the paper's full text to the note (collapsed **Full text** box), then writes the Synthesis, links the concepts and related papers, and sets `status: summarized`.
5. **Add your own view** under "My notes": what you agree with, what you doubt, how you will use it. This is the part that makes the vault yours.

The agent commits when the session ends. Nothing else to do.

## Lectures and courses

1. Create the course folder once: `Courses/<Course name>/`.
2. For each lecture, create a note from `Templates/course-lecture.md`.
3. Every time a new term appears, link it: `[[Bayes_Theorem]]`. If the concept note does not exist yet, either create it in `Concepts/` (it gets the concept template automatically), or ask the agent "create the concept notes for the new terms in today's lecture". Clicking an unresolved link also works, but the note lands in `Inbox/`; move it to `Concepts/` afterwards.
4. Before the exam: "/ask explain the difference between X and Y using my lecture notes and papers", and save the good answers in `Questions/`.

## Projects (assignments, thesis, reports)

1. Create `Projects/<Project name>/00_Project_Home.md` from `Templates/project-home.md` (or tell the agent about the project during `/setup-vault`).
2. Put every working note of the project in that folder: data notes, method notes, decisions.
3. Link papers to the project by adding it to their `projects:` field (the agent does this when the link is obvious). The project home lists them automatically.
4. When it is time to write: `/lit-review <topic>` drafts a literature review from your summarized papers, with citations you can export to Word or LaTeX.

## Writing with citations

Notes link papers with `[[citekey]]`. For a deliverable:

- **LaTeX:** use `\cite{citekey}` and `References/library.bib` as your bibliography file.
- **Word / PDF via Pandoc:** write `[@citekey]`, then `pandoc draft.md --citeproc --bibliography References/library.bib --csl apa.csl -o draft.docx` (CSL style files for APA, IEEE, Harvard... are at <https://www.zotero.org/styles>).
- **Word with the Zotero plugin:** citekeys help you find the right item in Zotero's citation dialog.

## Weekly (10 minutes)

Run `/weekly-review`. The agent sorts your Inbox, proposes what to read next, repairs links, suggests connections you missed, updates its memory and commits. Once a month it also checks for new versions of your papers (the GitHub Action does that every Monday anyway).

## Habits that make the vault powerful

- **One idea per concept note.** Small notes link better than long ones.
- **Write in your own words.** Copying the abstract teaches nothing; the one-sentence takeaway does.
- **Link with a reason.** "[[He2016_Deep]] - same residual trick" is worth ten bare links.
- **Empty the Inbox weekly.** Unsorted notes are invisible notes.
- **Ask the vault before searching the web.** You have probably read about it already.
