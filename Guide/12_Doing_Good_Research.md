---
type: guide
---

# Doing good research and writing a good thesis

This page condenses well-known advice on research and academic writing into practices you can follow, and shows where each one lives in the vault. The sources are listed at the end with DOIs: add them to Zotero (magic wand button, paste the DOI) and they become paper notes like any other.

## The research cycle in this vault

```mermaid
flowchart LR
    A[Idea<br/>Brainstorm/] --> B[Research question<br/>research-question.md]
    B --> C[Literature<br/>Papers/ + concept-matrix.md]
    C --> B
    C --> D[Method<br/>methodology-design.md]
    D --> E[Data and analysis<br/>Projects/]
    E --> F[Drafts<br/>Drafts/ + draft-section.md]
    F --> G[Revision and feedback<br/>supervisor-meeting.md]
    G --> F
    P[project-planner.md] -.-> B & C & D & E & F & G
```

Research is not linear: reading changes the question, analysis changes the method, writing shows the holes in the argument. The planner keeps the whole loop on a timeline.

## 1. Start with a question, not a topic

A topic ("AI in retail") cannot be answered; a question can. Narrow the topic with a relationship word (effect of, role of, conflict between), then turn it into a question.

**The three-step formula** from *The Craft of Research* (Booth, Colomb, Williams and others) forces you to state the topic, the question and its significance in one sentence: *I am studying X because I want to find out Y in order to help my reader understand Z.* If you cannot fill in Z, the question has no significance yet.

**The FINER check** (Hulley and colleagues, *Designing Clinical Research*) tests a question against five criteria: Feasible (data, skills, time, scope), Interesting, Novel (confirms, refutes or extends earlier findings), Ethical, Relevant. Students most often overlook feasibility when they are excited about a question.

In the vault: `Templates/research-question.md`, or `/research-question` for an agent critique.

## 2. Review the literature by concept, not by author

**Organise around concepts.** Webster and Watson (2002) argue that a good review is concept-centric: build a *concept matrix* with papers as rows and concepts as columns, so the structure of the field (and its gaps) becomes visible. A review that walks through papers one by one is a list, not a review. They also recommend searching backward (references of key papers) and forward (papers that cite them).

**Ten practical rules** (Pautasso, 2013): define the topic and audience; search and re-search the literature, starting with existing reviews and setting exclusion criteria early; take notes while reading; choose the type of review (mini or full, narrative or systematic); stay focused but relevant to neighbouring fields; be critical and consistent; find a logical structure; use feedback; include your own relevant work without bias; be up to date without forgetting older studies.

**When the review must be systematic** (a review thesis, or a field that expects it): write a protocol before searching. Kitchenham and Charters (2007) split the process into planning, conducting and reporting; PRISMA 2020 (Page et al., 2021) is the standard for reporting what was searched, screened, excluded and included.

In the vault: paper notes and concept notes do the reading part; `Templates/concept-matrix.md` (and `/concept-matrix`), `Templates/slr-protocol.md`, `Templates/literature-review.md` and `/lit-review` do the synthesis.

## 3. Choosing a method

**Work from the outside in.** Saunders, Lewis and Thornhill's *research onion* (*Research Methods for Business Students*) lays out the decisions behind a methodology as layers: philosophy, approach to theory development, methodological choice, strategy, time horizon, and techniques. Each outer choice narrows the inner ones, and the design must be internally consistent. The question decides the method, not the other way round.

**Quantitative, qualitative or mixed.** Creswell and Creswell (*Research Design*) describe the three approaches and the main mixed designs: convergent (collect both, then compare), explanatory sequential (numbers first, then interviews to explain them) and exploratory sequential (interviews first, then a survey or test to generalise).

**Some strategies worth knowing:**

| Strategy | In one line | Read |
|----------|-------------|------|
| Case study | Building theory from one or several cases; within-case analysis, cross-case patterns, replication | Eisenhardt (1989); Yin |
| Design science | Creating and evaluating an artefact (a model, tool, method) to solve a real problem | Hevner et al. (2004); Peffers et al. (2007) |
| Thematic analysis | Finding patterns of meaning in qualitative data, in recursive phases | Braun and Clarke (2006) |
| Systematic review | Answering a question from all existing studies, with a protocol | Kitchenham and Charters (2007); PRISMA 2020 |

Peffers et al. (2007) give design science six steps: identify the problem and motivate it, define the objectives of a solution, design and develop, demonstrate, evaluate, communicate. Most engineering, analytics and machine-learning theses that build something fit this process well.

In the vault: `Templates/methodology-design.md` and `/choose-method`.

## 4. Plan backwards and keep moving

- **Split the work into small, concrete tasks** and log what you finish, even unplanned tasks, so you can see progress (Hjorth's thesis guide).
- **Change your environment rather than relying on willpower** when procrastinating (same source).
- **Set an internal deadline** two to three weeks before the official one, and keep a buffer.
- **Meet your supervisor regularly** with an agenda and leave with decisions written down.

In the vault: `Templates/project-planner.md` (phases, timeline, weekly goal, done log, risks, decisions) and `Templates/supervisor-meeting.md`; `/plan-project` builds the planner with you.

## 5. Structure the thesis around one message

**Give every section a job.** Hjorth suggests starting from a standard structure (introduction, literature review, theory, methods and data, analysis, conclusion, discussion) and treating each section as the answer to one focal question; a section is finished when it answers its question, and every element must be essential.

**Ten rules for structure** (Mensh and Kording, 2017): focus on one central contribution and put it in the title; write for readers who do not know your work; use context-content-conclusion at every scale; keep the logical flow smooth; tell the complete story in the abstract (gap, approach, results, conclusion); make the introduction explain why the gap matters; present results as a chain of claims that support the central message; in the discussion, say how the gap was filled, the limitations and the relevance; spend most time on title, abstract and figures, and outline before writing; get feedback and be willing to rewrite whole sections.

In the vault: `Templates/thesis-outline.md`.

## 6. Write badly first, then revise

- **Draft fast, edit later.** Saramäki's advice for master's theses: productive writers produce a rough first draft quickly and only then edit it. Hjorth puts it as: the reading is in the writing, the writing is in the editing.
- **One point per paragraph.** Hjorth's paragraph pattern: a topic sentence that previews the point, body sentences with the reasoning, an example only when needed, and a wrap sentence that links forward.
- **Write for the reader's expectations.** Gopen and Swan (1990) show that readers interpret prose more easily when information sits where they expect it: keep the grammatical subject close to its verb, put familiar information at the start of a sentence and the new, important information at the end (the "stress position").

In the vault: `Drafts/` and `Templates/draft-section.md` (with a revision checklist built from these rules); `/draft` and `/review-draft`.

## 7. Notes that turn into text

Ahrens (*How to Take Smart Notes*) describes three kinds of notes: *fleeting notes* (quick reminders, processed within days), *literature notes* (what you read, briefly and in your own words, with the reference) and *permanent notes* (self-contained ideas linked to the rest of your notes). Writing then starts from clusters of connected permanent notes instead of a blank page.

The vault maps onto this directly: `Inbox/` and `Brainstorm/Idea_Bank` are fleeting notes; `Papers/` are literature notes; `Concepts/` and idea notes are permanent notes; `Projects/` and `Drafts/` are where clusters become text.

## Checklist before you submit

- [ ] The title and the abstract carry the one central message.
- [ ] The research question appears in the introduction, word for word as in the conclusion's answer.
- [ ] The literature review is organised by concepts and ends with the gap you fill.
- [ ] Every method choice is justified, and the limitations are stated.
- [ ] Every claim is cited or comes from your own results.
- [ ] Preprints you cite have been checked for published versions (`/check-versions`).
- [ ] A test reader who does not know your project has read it.

## Sources

Add these to Zotero by DOI or ISBN. Books are listed for reference; check your library for access.

**Articles (open access or widely available):**

- Mensh, B., and Kording, K. (2017). Ten simple rules for structuring papers. *PLOS Computational Biology* 13(9): e1005619. doi:10.1371/journal.pcbi.1005619
- Pautasso, M. (2013). Ten simple rules for writing a literature review. *PLOS Computational Biology* 9(7): e1003149. doi:10.1371/journal.pcbi.1003149
- Saccenti, E., and Furlan, C. (2025). Ten simple rules to complete successfully a computational MSc thesis project. *PLOS Computational Biology* 21(1): e1012756. doi:10.1371/journal.pcbi.1012756
- Webster, J., and Watson, R. T. (2002). Analyzing the past to prepare for the future: writing a literature review. *MIS Quarterly* 26(2): xiii-xxiii.
- Page, M. J., et al. (2021). The PRISMA 2020 statement: an updated guideline for reporting systematic reviews. *BMJ* 372: n71. doi:10.1136/bmj.n71
- Kitchenham, B., and Charters, S. (2007). *Guidelines for performing systematic literature reviews in software engineering*. EBSE Technical Report EBSE-2007-01, Keele University and Durham University.
- Hevner, A. R., March, S. T., Park, J., and Ram, S. (2004). Design science in information systems research. *MIS Quarterly* 28(1): 75-105. doi:10.2307/25148625
- Peffers, K., Tuunanen, T., Rothenberger, M. A., and Chatterjee, S. (2007). A design science research methodology for information systems research. *Journal of Management Information Systems* 24(3): 45-77. doi:10.2753/MIS0742-1222240302
- Eisenhardt, K. M. (1989). Building theories from case study research. *Academy of Management Review* 14(4): 532-550.
- Braun, V., and Clarke, V. (2006). Using thematic analysis in psychology. *Qualitative Research in Psychology* 3(2): 77-101. doi:10.1191/1478088706qp063oa
- Gopen, G. D., and Swan, J. A. (1990). The science of scientific writing. *American Scientist* 78(6): 550-558.

**Books:**

- Booth, W. C., Colomb, G. G., Williams, J. M., Bizup, J., and FitzGerald, W. T. *The Craft of Research*. University of Chicago Press (latest edition).
- Saunders, M., Lewis, P., and Thornhill, A. *Research Methods for Business Students*. Pearson (latest edition).
- Creswell, J. W., and Creswell, J. D. *Research Design: Qualitative, Quantitative, and Mixed Methods Approaches*. SAGE (latest edition).
- Hulley, S. B., et al. *Designing Clinical Research*. Lippincott Williams and Wilkins.
- Ahrens, S. *How to Take Smart Notes*. 2nd edition, 2022.

**Practical guides by supervisors:**

- Hjorth, F. *Writing a Master's Thesis in Four Not-So-Easy Steps*. University of Copenhagen. <https://fghjorth.github.io/teaching/thesiswritingguide.pdf>
- Saramäki, J. *How to Write an Excellent Master's Thesis* (slides). Aalto University. <https://users.aalto.fi/~jsaramak/HowToWriteMastersThesis.pdf>
