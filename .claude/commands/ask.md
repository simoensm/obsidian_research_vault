---
description: Answer a question from the vault, with citations to your own notes
argument-hint: "<question>"
---

Question: $ARGUMENTS

1. Search the vault (Papers, Concepts, Projects, Courses, Questions) for relevant notes: by keyword, by concept name and aliases, and by following links from the best hits.
2. Read the relevant notes. Search the full texts too (`grep -ril "<term>" Papers/fulltext`) to find papers that discuss the question even if their summary does not mention it. For details, read the full-text files (cite page markers) or the PDFs at their `pdf:` paths.
3. Answer clearly, at the user's level (from `Agent/Memory.md`). Every claim cites its source as `[[citekey]]` or `[[Concept]]`. Separate what the sources say from your own reasoning.
4. If the vault does not cover the question well, say so plainly, answer what you can, and offer `/find-papers` for the gap. Do not fill the gap with uncited claims.
5. Ask whether to save the answer. If yes, create `Questions/<Short title>.md` from `Templates/question-note.md` with `sources:` filled, and link it from the relevant project or concept.
