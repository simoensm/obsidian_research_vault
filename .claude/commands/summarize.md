---
description: Write the Synthesis of a paper note and connect it to the knowledge graph
argument-hint: "<citekey>"
---

Summarize the paper `$ARGUMENTS`.

1. Open `Papers/$ARGUMENTS.md`. If it does not exist, check `References/library.bib`; if the citekey is there, create the note with `python3 scripts/bib_sync.py --create --citekey $ARGUMENTS`; if not, tell the user to add the paper to Zotero first and stop.
2. Read `Agent/Memory.md` for the summary depth, the note language and the current projects.
3. Run `python3 scripts/extract_fulltext.py --citekey $ARGUMENTS` (it does nothing if the full text already exists). Then gather the content, best source first:
   - the full text in `Papers/fulltext/$ARGUMENTS_fulltext.md` (read all of it; use its page markers when you cite);
   - the PDF at the note's `pdf:` path (read the whole paper, not only the abstract);
   - the user's Zotero highlights and comments already in the note (they show what the user found important: give them weight);
   - the abstract. If you only had the abstract, add the line `> Summary based on the abstract only.` at the top of the Synthesis.
4. Fill the Synthesis **inside** the `%% begin notes %%` / `%% end notes %%` block: one-sentence takeaway, research question, method, key findings (with numbers where the paper gives them), limitations (including ones the authors do not state, clearly marked as your assessment), and how it connects to the user's current work.
5. Connect it:
   - List existing concept notes in `Concepts/` (titles and aliases). Link the ones the paper uses.
   - For a central idea with no concept note, create one with `Templates/concept-note.md` if it appears in at least one other note or is clearly foundational; otherwise mention it in plain text and list it in your report as a candidate.
   - Link 1-5 related papers already in the vault, each with a one-line reason.
   - Fill `concepts:`, `projects:` (if it obviously belongs to a current project), `relevance:` (`core` / `supporting` / `background`), `status: summarized`, `ai_summary: true`.
6. Do not change anything outside the persist block except the frontmatter.
7. Show the user the one-sentence takeaway and the links you added. Do not commit yet if more papers are coming in the same session; otherwise commit `summarize: $ARGUMENTS`.
