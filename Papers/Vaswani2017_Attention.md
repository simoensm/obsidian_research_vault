---
type: paper
citekey: "Vaswani2017_Attention"
title: "Attention Is All You Need"
authors: "Vaswani, Ashish; Shazeer, Noam; Parmar, Niki; Uszkoreit, Jakob; Jones, Llion; Gomez, Aidan N.; Kaiser, Lukasz; Polosukhin, Illia"
year: 2017
venue: "Advances in Neural Information Processing Systems"
item_type: conferencePaper
doi: ""
url: "https://arxiv.org/abs/1706.03762v1"
arxiv: "1706.03762v1"
tags: [paper, example]
status: summarized
relevance: core
concepts: ["[[Self_Attention]]"]
projects: ["[[Example Project/00_Project_Home|Example Project]]"]
ai_summary: true
version_checked:
newer_version:
imported: 2026-01-01
---

# Attention Is All You Need

> [!example] Example note
> This note shows what a finished paper note looks like after `/summarize`. Delete it
> (and `He2016_Deep`, `Self_Attention`, `Example Project`) once you have read the guide.

> [!info] Reference
> **Authors:** Vaswani et al.
> **Year:** 2017 | **Venue:** NeurIPS
> **Cite as:** `[@Vaswani2017_Attention]`

## Abstract

The dominant sequence transduction models are based on complex recurrent or convolutional
neural networks. We propose a new simple network architecture, the Transformer, based solely
on attention mechanisms.

## Highlights and annotations (from Zotero)

> [!quote] Yellow highlight, p. 2
> (Your Zotero highlights appear here after import.)

%% begin notes %%
## Synthesis

**One-sentence takeaway:** Sequence models do not need recurrence: stacked
[[Self_Attention|self-attention]] layers alone reach better translation quality and train much faster.

**Research question / problem:** Recurrent networks process tokens one after another, which
blocks parallel training and makes long-range dependencies hard to learn.

**Method:** An encoder-decoder built only from multi-head scaled dot-product attention,
position-wise feed-forward layers and positional encodings.

**Key findings:**
- New state of the art on WMT 2014 English-German and English-French translation.
- Training cost is a fraction of earlier recurrent and convolutional models.

**Limitations:**
- Attention cost grows quadratically with sequence length.
- Needs large datasets to outperform recurrent baselines.

**How it connects to my work:** Baseline architecture for the [[Example Project/00_Project_Home|Example Project]].

## Connections

- Concepts: [[Self_Attention]]
- Related papers: [[He2016_Deep]] (residual connections reused inside every Transformer block)
- Used in projects: [[Example Project/00_Project_Home|Example Project]]

## My notes

%% end notes %%
