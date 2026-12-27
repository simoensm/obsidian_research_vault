---
type: guide
---

# Knowledge graph rules

These conventions are what let Obsidian's graph, Dataview and the agent understand your notes. The agent follows them (they are repeated in `CLAUDE.md`); follow them too when you write by hand.

## The shape of the graph

```mermaid
flowchart TB
    HOME((HOME)) --> PI[Papers index] & CI[Concepts index] & PRI[Projects index]
    C1[Concept: Self_Attention] --- C2[Concept: Residual_Connection]
    P1[Paper: Vaswani2017_Attention] --> C1
    P1 --> C2
    P2[Paper: He2016_Deep] --> C2
    P1 -. related, with reason .- P2
    L1[Lecture 3] --> C1
    PR[Project home] --> P1 & C1
    Q[Question note] --> P1 & C2
```

- **Concepts are the hubs.** Papers, lectures, projects and questions all point to concepts. Two papers that never cite each other still meet through a shared concept, and that is where new ideas appear.
- **Papers link sideways** to related papers, always with a one-line reason.
- **Projects and questions are consumers**: they link to the papers and concepts they use.
- **Index notes** (`_Papers_Index`, `_Concepts_Index`...) are generated tables, not hand-written lists.

## File names

| Note type | Name | Example |
|-----------|------|---------|
| Paper | its citekey | `Papers/Vaswani2017_Attention.md` |
| Paper full text | citekey + `_fulltext`, generated, never edited | `Papers/fulltext/Vaswani2017_Attention_fulltext.md` |
| Concept | the idea, words joined by underscores | `Concepts/Self_Attention.md`, `Concepts/Price_Elasticity.md` |
| Project home | `00_Project_Home.md` in the project folder | `Projects/Thesis/00_Project_Home.md` |
| Project notes | numbered if they follow an order | `Projects/Thesis/02_Data.md` |
| Lecture | `L<number> - <topic>` | `Courses/Econometrics/L03 - Panel data.md` |
| Question | the question, short | `Questions/Why does dropout reduce overfitting.md` |
| Project planner | `Planner.md` in the project folder | `Projects/Thesis/Planner.md` |
| Idea | the idea, short | `Brainstorm/Use transfer learning for small datasets.md` |
| Brainstorm session | date + topic | `Brainstorm/2026-11-18 thesis topics.md` |
| Draft | section name | `Drafts/Literature review - attention.md` |

Other spellings of a concept go in `aliases`, so links and the agent find them: `aliases: [self-attention, scaled dot-product attention]`.

## Frontmatter fields

Frontmatter is the block between `---` lines at the top of a note. Dataview and the agent read it.

### Paper (`type: paper`)

| Field | Values | Set by |
|-------|--------|--------|
| `citekey` | the Better BibTeX key | import |
| `title`, `authors`, `year`, `venue`, `doi`, `url`, `item_type` | metadata | import |
| `arxiv` | arXiv id with version, if any | `bib_sync.py` |
| `pdf` | path to the PDF in Zotero storage | `bib_sync.py` |
| `status` | `unread`, `reading`, `read`, `summarized` | you and the agent |
| `relevance` | `core`, `supporting`, `background` | you or the agent |
| `concepts` | list of links: `["[[Self_Attention]]"]` | the agent (`/summarize`, `/link`) |
| `projects` | list of links to project homes | the agent or you |
| `ai_summary` | `true` once the agent wrote the Synthesis | the agent |
| `version_checked`, `newer_version`, `latest_version` | date, true/false, text | `check_versions.py` |
| `tags` | `[paper, ...]` | import, you |

### Concept (`type: concept`)

`aliases`, `tags`, `field` (for example `statistics`, `contract law`), `created`.

### Project (`type: project`)

`status` (`active`, `paused`, `done`), `start`, `deadline`, `course`, `team`, `repo`.

### Others

Lecture: `type: lecture`, `course`, `lecture`, `date`. Question: `type: question`, `status`, `sources`. Fleeting: `type: fleeting`. Daily: `type: daily`. Index: `type: index`. Planner: `type: plan`, `deadline`, `supervisor`. Idea: `type: idea`, `status` (`seed`, `growing`, `used`, `dropped`). Brainstorm: `type: brainstorm`, `topic`. Draft: `type: draft`, `chapter`, `status` (`rough`, `reviewed`, `final`), `version`. Research question: `type: research-question`. Method: `type: method`. Meeting: `type: meeting`, `decisions`.

## The protected Synthesis block

Paper notes contain two hidden markers:

```
%% begin notes %%
... Synthesis, Connections, My notes ...
%% end notes %%
```

Everything between them survives a re-import from Zotero. Everything outside (metadata, abstract, highlights) is regenerated. Write your notes inside, never delete the markers.

## Linking etiquette

1. Link the **first mention** of a concept in each section, not every mention.
2. Use display text to keep sentences natural: `[[Self_Attention|self-attention]]`.
3. Create a concept note when an idea appears in **two notes**. Before that, plain text is fine.
4. Never link to `Guide/`, `Templates/` or `Agent/` from content notes.
5. Tags are for **status and type** (`#paper`, `#to-discuss`), links are for **meaning**. If you are about to add a topic tag, make a concept note instead.

## Checking the graph

- `python3 scripts/suggest_links.py` (or `/link`) lists broken links, orphan notes, papers without concepts, and plain-text mentions that could become links. The report is saved in `Agent/Reports/link_report.md`.
- In Obsidian, the Concepts index shows concepts sorted by how many notes link to them: the top ones are the core of your field; the ones at zero need connecting or deleting.
