---
type: index
tags: [index]
---

# Brainstorm

Your thinking space. Nothing here has to be correct, finished or well written. Three kinds of notes live here:

| Note | Use it for | Template |
|------|-----------|----------|
| [[Idea_Bank]] | One-line ideas, captured in seconds. Never lose a thought because it seemed too small. | - |
| Idea notes | An idea worth a page: what it is, why it matters, how to test it. | `Templates/idea.md` (automatic in this folder) |
| Brainstorm sessions | A timed session on one question: dump, then cluster, then pick. | `Templates/brainstorm-session.md` |

Ask the agent `/brainstorm <topic>` to run a session with you: you write first, it adds ideas in a separate section, then helps you cluster and link them to your papers and concepts.

Once a week (`/weekly-review`) promote the good ideas: into a concept note, a project decision, a research question or a draft. Mark the rest `dropped`, but keep them.

## Ideas by status

```dataview
TABLE status, project, created
FROM "Brainstorm"
WHERE type = "idea"
SORT status ASC, created DESC
```

## Sessions

```dataview
TABLE topic, project, date, status
FROM "Brainstorm"
WHERE type = "brainstorm"
SORT date DESC
```
