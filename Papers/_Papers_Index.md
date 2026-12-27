---
type: index
tags: [index]
---

# Papers index

Every source you read lives here as `Papers/<citekey>.md`. The citekey comes from Zotero (Better BibTeX), so the same key works in Obsidian links (`[[citekey]]`), in LaTeX (`\cite{citekey}`) and in Pandoc (`[@citekey]`).

## All papers

```dataview
TABLE year, venue, status, relevance
FROM "Papers"
WHERE type = "paper"
SORT year DESC
```

## Not summarized yet

```dataview
LIST
FROM "Papers"
WHERE type = "paper" AND ai_summary != true AND status != "summarized"
```

## Papers without any concept link (weak spots in your graph)

```dataview
LIST
FROM "Papers"
WHERE type = "paper" AND length(concepts) = 0
```

## Status values

`unread` -> `reading` -> `read` -> `summarized`. Set `relevance` to `core`, `supporting` or `background`.
