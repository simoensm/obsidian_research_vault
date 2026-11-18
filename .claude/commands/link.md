---
description: Strengthen the knowledge graph - add missing links and create recurring concepts
argument-hint: "[note path] (empty = whole vault)"
---

Improve the links in: $ARGUMENTS (if empty: the whole vault)

1. Run `python3 scripts/suggest_links.py --json` (add `--note "<path>"` if a note was given).
2. Fix every **broken link**: correct the spelling if the target exists under another name,
   otherwise ask whether to create the note.
3. For each **suggestion**, add the wiki-link at the first mention if the mention really means that
   note (check the context; skip false matches). Use `[[Target|original words]]` to keep the sentence.
4. For **papers without concepts**, read the Synthesis and link the matching concepts.
5. Look for ideas mentioned in 2+ notes without their own concept note (scan Synthesis sections and
   lecture notes). Propose a list to the user; create the ones they approve with
   `Templates/concept-note.md`, write a precise definition from the sources, and link back.
6. For **orphans**, suggest where each belongs (a project, a concept, a course) and link it.
7. Never touch `Guide/`, `Templates/` or text outside the persist block of paper notes.
8. Report numbers (links added, concepts created) and commit `link: strengthen graph`.
