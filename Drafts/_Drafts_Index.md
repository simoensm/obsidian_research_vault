---
type: index
tags: [index]
---

# Drafts

Where writing happens before it is good. Use it for free writing, section drafts and anything you want to try before it goes into a project.

- **Free writing:** open a new note and write for 20 minutes without stopping or editing. It is how you find out what you think.
- **Section drafts:** `Templates/draft-section.md` (automatic in this folder). Start from the focal question of the section and a one-line-per-paragraph outline.
- **Project drafts:** when a draft belongs to a project, move it to that project's folder.

Ask the agent `/draft <section>` to build an outline and a first draft from your notes, with every claim cited, or `/review-draft <note>` for feedback on structure and clarity.

```dataview
TABLE project, chapter, status, version, updated
FROM "Drafts" OR "Projects"
WHERE type = "draft"
SORT updated DESC
```
