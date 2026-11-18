---
type: daily
date: <% tp.date.now("YYYY-MM-DD") %>
tags: [daily]
---

# <% tp.date.now("dddd D MMMM YYYY") %>

## Focus today

- [ ] 

## Read / imported

- 

## Ideas

- 

## Notes touched today

```dataview
LIST
FROM ""
WHERE file.mday = date("<% tp.date.now("YYYY-MM-DD") %>") AND file.name != this.file.name
```
