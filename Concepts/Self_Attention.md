---
type: concept
aliases: [self-attention, scaled dot-product attention]
tags: [concept, example]
field: "machine learning"
created: 2026-01-01
---

# Self-Attention

## Definition

A layer in which every element of a sequence computes a weighted average of all elements,
with weights given by the softmax of query-key dot products:
$\text{Attention}(Q,K,V) = \text{softmax}(QK^\top/\sqrt{d_k})\,V$.

## Intuition

Each word "asks" every other word how relevant it is, then blends their information
according to the answers.

## Key details

- Cost is quadratic in sequence length.
- Multi-head attention runs several attention functions in parallel.

## Related concepts

- Residual connections, introduced in [[He2016_Deep]], wrap every attention block.

## Papers that use this concept

```dataview
LIST
FROM "Papers"
WHERE contains(concepts, this.file.link) OR contains(file.outlinks, this.file.link)
SORT year ASC
```

## Open questions

- How do linear-attention variants trade accuracy for speed?
