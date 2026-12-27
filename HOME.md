---
type: index
tags: [index]
cssclasses: []
---

# Home

Welcome to your research vault. Start with [[Guide/00_Start_Here|the guide]] if this is your first time here.

## Where things live

| Area | What goes there | Index |
|------|-----------------|-------|
| Papers | One note per source, named by citekey, imported from Zotero | [[Papers/_Papers_Index]] |
| Concepts | One note per idea, method or definition | [[Concepts/_Concepts_Index]] |
| Projects | One folder per assignment, thesis, report or study | [[Projects/_Projects_Index]] |
| Courses | Lecture notes, one folder per course | [[Courses/_Courses_Index]] |
| Questions | Answers you (or the agent) wrote, with sources | [[Questions/_Questions_Index]] |
| Inbox | Quick thoughts to sort later | folder `Inbox/` |
| Brainstorm | Ideas and brainstorm sessions | [[Brainstorm/_Brainstorm_Index]] |
| Drafts | Writing before it is good | [[Drafts/_Drafts_Index]] |
| Daily Notes | Optional daily log | folder `Daily Notes/` |
| Agent | The AI agent's memory and reports | [[Agent/Memory]] |

## Reading queue

```dataview
TABLE year, relevance, file.ctime AS added
FROM "Papers"
WHERE type = "paper" AND status = "unread"
SORT relevance ASC, file.ctime DESC
LIMIT 10
```

## Project planners

```dataview
TABLE project, deadline, status
FROM "Projects"
WHERE type = "plan"
SORT deadline ASC
```

## Open tasks (all projects)

```dataview
TASK
FROM "Projects"
WHERE !completed
GROUP BY file.link
LIMIT 20
```

## Recently changed

```dataview
TABLE file.folder AS folder, file.mtime AS changed
FROM "Papers" OR "Concepts" OR "Projects" OR "Courses" OR "Questions"
SORT file.mtime DESC
LIMIT 10
```

## Active projects

```dataview
TABLE deadline, course
FROM "Projects"
WHERE type = "project" AND status = "active"
SORT deadline ASC
```

## Newer versions available

```dataview
TABLE year, version_checked
FROM "Papers"
WHERE newer_version = true
```
