---
type: index
tags: [index]
---

# Projects index

One folder per project (assignment, thesis, report, client study). Each folder has a
`00_Project_Home.md` made from `Templates/project-home.md`.

```dataview
TABLE status, deadline, course
FROM "Projects"
WHERE type = "project"
SORT status ASC, deadline ASC
```
