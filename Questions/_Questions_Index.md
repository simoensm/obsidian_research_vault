---
type: index
tags: [index]
---

# Questions index

Answers worth keeping: exam questions, research questions, things you asked the agent. Each answer cites its sources, so you can always go back to the paper.

```dataview
TABLE status, asked
FROM "Questions"
WHERE type = "question"
SORT asked DESC
```
