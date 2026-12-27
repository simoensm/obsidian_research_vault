---
description: Build a Webster and Watson concept matrix (papers x concepts) for a topic from the vault
argument-hint: "<topic or project>"
---

Build a concept matrix for: $ARGUMENTS

1. Collect the relevant paper notes (search text, `concepts:` fields, tags, and links from matching concept notes). Show the list and let the user add or remove papers.
2. Propose 4-8 concepts as columns: the recurring concept notes linked from these papers, plus important ideas without a note yet (offer to create those concept notes).
3. For each paper, read its Synthesis (and PDF if needed) and mark each concept: `++` central, `x` addressed, `?` mentioned, empty = absent. Add the method used.
4. Create `Projects/<project>/Concept_Matrix - <topic>.md` from `Templates/concept-matrix.md` and fill it.
5. Interpret the matrix in "What the matrix shows": well-covered areas, contested areas, and gaps (empty columns, or combinations of concepts no paper studies together). Mark interpretation as yours.
6. Suggest backward and forward searches from the 2-3 most central papers, and offer `/find-papers` for the gaps.
