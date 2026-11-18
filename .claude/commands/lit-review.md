---
description: Synthesize the papers on a topic into a literature review note
argument-hint: "<topic or research question>"
---

Write a literature review on: $ARGUMENTS

1. Find all paper notes relevant to the topic (search text, `concepts:`, tags, and links from the
   matching concept notes). Show the list to the user and ask what to add or remove.
2. Make sure each paper has a Synthesis; summarize the missing ones first (`/summarize`).
3. Create `Projects/<current project>/Literature_Review - <topic>.md` (or ask where) from
   `Templates/literature-review.md`.
4. Organise by **themes**, not paper by paper. For each theme: what is agreed, where papers
   disagree, which methods dominate. Every claim cited `[[citekey]]`.
5. Fill the comparison table, then list gaps and open problems; mark your own interpretation as such.
6. Fill `papers:` in the frontmatter. Tell the user how to export it with citations:
   `pandoc "file.md" --citeproc --bibliography References/library.bib -o review.docx`
   (wiki-links `[[citekey]]` must be converted to `[@citekey]` for Pandoc; offer to make that copy).
7. Commit `review: <topic>`.
