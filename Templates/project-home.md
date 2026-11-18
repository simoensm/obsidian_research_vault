---
type: project
status: active
start: <% tp.date.now("YYYY-MM-DD") %>
deadline:
course: ""
team: []
repo: ""
tags: [project]
---

# <% tp.file.title %>

## Goal

*What question does this project answer, and what is the deliverable?*

## Key papers

```dataview
TABLE year, status, relevance
FROM "Papers"
WHERE contains(projects, this.file.link) OR contains(file.inlinks, this.file.link)
SORT relevance ASC, year DESC
```

## Concepts involved

- [[ ]]

## Notes in this project

```dataview
LIST
FROM ""
WHERE startswith(file.folder, this.file.folder) AND file.name != this.file.name
SORT file.name ASC
```

## Decisions log

| Date | Decision | Why |
|------|----------|-----|
|      |          |     |

## Next steps

- [ ] 
