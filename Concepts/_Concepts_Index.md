---
type: index
tags: [index]
---

# Concepts index

Concepts are the hubs of your knowledge graph: papers, lectures and projects all point to them.
One idea per note. Name the file after the idea (`Self_Attention.md`, `Opportunity_Cost.md`,
`Grounded_Theory.md`) and put other spellings in `aliases`.

```dataview
TABLE field, length(file.inlinks) AS "linked from"
FROM "Concepts"
WHERE type = "concept"
SORT length(file.inlinks) DESC
```

## Concepts nothing links to yet

```dataview
LIST
FROM "Concepts"
WHERE type = "concept" AND length(file.inlinks) = 0
```
