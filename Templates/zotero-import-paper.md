---
type: paper
citekey: "{{citekey}}"
title: "{{title | replace('"', "'")}}"
authors: "{{authors | replace('"', "'")}}"
year: {{date | format("YYYY")}}
venue: "{{publicationTitle | replace('"', "'")}}"
item_type: {{itemType}}
doi: "{{DOI}}"
url: "{{url}}"
zotero: "{{desktopURI}}"
zotero_tags: [{% for t in tags %}"{{t.tag}}"{% if not loop.last %}, {% endif %}{% endfor %}]
tags: [paper]
status: unread
relevance:
concepts: []
projects: []
ai_summary: false
version_checked:
newer_version:
imported: {{importDate | format("YYYY-MM-DD")}}
---

# {{title}}

> [!info] Reference
> **Authors:** {{authors}}
> **Year:** {{date | format("YYYY")}} | **Venue:** {{publicationTitle}}
> **DOI:** {% if DOI %}[{{DOI}}](https://doi.org/{{DOI}}){% else %}none{% endif %}
> **Open:** [Zotero item]({{desktopURI}}){% if pdfZoteroLink %} | {{pdfZoteroLink}}{% endif %}
> **Cite as:** `[@{{citekey}}]` (Pandoc) or `\cite{ {{citekey}} }` (LaTeX)

## Abstract

{{abstractNote}}

## Highlights and annotations (from Zotero)

{% for annotation in annotations %}
{% if annotation.annotatedText %}
> [!quote] {{annotation.colorCategory}} highlight, p. {{annotation.page}}
> {{annotation.annotatedText}}
{% endif %}
{% if annotation.imageRelativePath %}
![[{{annotation.imageRelativePath}}]]
{% endif %}
{% if annotation.comment %}
**My comment:** {{annotation.comment}}
{% endif %}

{% endfor %}

## Full text

<!-- fulltext -->
> [!abstract] Full text
> [[{{citekey}}_fulltext|Open the full text]] (Cmd/Ctrl-click to open it beside this note)

{% persist "notes" %}{% if isFirstImport %}
## Synthesis

> Everything between the hidden "persist" markers is kept when you re-import this paper from Zotero. Fill it in yourself, or ask the agent: `/summarize {{citekey}}`

**One-sentence takeaway:**

**Research question / problem:**

**Method:**

**Key findings:**
-

**Limitations:**
-

**How it connects to my work:**

## Connections

- Concepts:
- Related papers:
- Used in projects:

## My notes

{% endif %}{% endpersist %}
