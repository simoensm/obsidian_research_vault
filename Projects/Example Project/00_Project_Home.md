---
type: project
status: active
start: 2026-01-01
deadline:
course: ""
team: []
repo: ""
tags: [project, example]
---

# Example Project

> [!example] Example project
> Each project gets its own folder under `Projects/` with a `00_Project_Home.md` note.
> Copy this folder, rename it, and use `Templates/project-home.md` for new projects.

## Goal

Compare attention-based and convolutional models on a small classification task.

## Key papers

```dataview
TABLE year, status, relevance
FROM "Papers"
WHERE contains(projects, this.file.link) OR contains(file.inlinks, this.file.link)
SORT relevance ASC, year DESC
```

## Concepts involved

- [[Self_Attention]]

## Decisions log

| Date | Decision | Why |
|------|----------|-----|
| 2026-01-01 | Use [[Vaswani2017_Attention]] as the baseline | Most cited architecture in the field |

## Next steps

- [ ] Read and summarize [[He2016_Deep]]
