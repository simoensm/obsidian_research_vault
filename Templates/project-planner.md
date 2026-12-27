---
type: plan
project: "[[00_Project_Home]]"
status: active
start: <% tp.date.now("YYYY-MM-DD") %>
deadline:
supervisor: ""
hours_per_week:
tags: [plan]
---

# Project planner: <% tp.file.folder(false) %>

> [!tip] How to use this planner
> Fill it top to bottom on day one (or run `/plan-project` and let the agent interview you), then open it at the start of every work session. Plan backwards from the deadline, keep tasks small enough to finish in one sitting, and log what you finished so you can see progress. Method and sources: [[12_Doing_Good_Research]].

## 1. The point of the project

**Working title:**

**One-sentence message** (what a reader should remember after reading the abstract):

**Research question** (draft it with `Templates/research-question.md` or `/research-question`):

> I am studying ____ because I want to find out ____ in order to help my reader understand ____.

**FINER check:** Feasible [ ] Interesting [ ] Novel [ ] Ethical [ ] Relevant [ ]

**Scope - in:**
**Scope - out:**

## 2. Requirements

| Item | Value |
|------|-------|
| Deliverable | thesis / report / paper / presentation |
| Length limit | |
| Citation style | |
| Official deadline | |
| Internal deadline (2-3 weeks earlier) | |
| Grading criteria (link or paste) | |
| Ethics approval / data agreements needed? | |

## 3. Method at a glance

Fill in from `Templates/methodology-design.md` once the research question is stable.

| Layer | Choice | Why |
|-------|--------|-----|
| Philosophy | | |
| Approach (deductive / inductive / abductive) | | |
| Method choice (quantitative / qualitative / mixed) | | |
| Strategy (experiment, survey, case study, design science, review...) | | |
| Time horizon (cross-sectional / longitudinal) | | |
| Data and analysis techniques | | |

## 4. Phases and milestones

Plan backwards from the internal deadline. Typical shares of the total time are given as a starting point only; adjust them to your project.

| Phase | Typical share | Milestone (what exists at the end) | Target date | Done |
|-------|---------------|-------------------------------------|-------------|------|
| 1. Topic and research question | 10% | Approved research question and scope | | [ ] |
| 2. Literature review | 20% | Concept matrix + review draft | | [ ] |
| 3. Method design | 10% | Methodology note approved by supervisor | | [ ] |
| 4. Data collection / building | 25% | Dataset / interviews / artefact ready | | [ ] |
| 5. Analysis | 15% | Results tables and figures | | [ ] |
| 6. Writing and revision | 15% | Full draft sent for feedback | | [ ] |
| 7. Buffer and polish | 5% | Submitted | | [ ] |

```mermaid
gantt
    dateFormat YYYY-MM-DD
    axisFormat %d %b
    title Timeline (edit durations)
    section Define
    Topic and research question :p1, <% tp.date.now("YYYY-MM-DD") %>, 14d
    Literature review           :p2, after p1, 28d
    Method design               :p3, after p2, 14d
    section Do
    Data collection / building  :p4, after p3, 35d
    Analysis                    :p5, after p4, 21d
    section Write
    Writing and revision        :p6, after p5, 21d
    Buffer and polish           :p7, after p6, 7d
```

Writing is not only phase 6: draft the method while you collect data, and the literature review while you read. Phase 6 is for assembling and revising.

## 5. This week

**Week of:** <% tp.date.now("YYYY-MM-DD") %>

**Goal of the week (one sentence):**

- [ ] 
- [ ] 
- [ ] 

## 6. Open tasks in this project

```dataview
TASK
WHERE startswith(file.folder, this.file.folder) AND !completed
GROUP BY file.link
```

## 7. Done log

*Write down what you finished, even small things and things that were never on the list.*

| Date | Done |
|------|------|
| | |

## 8. Supervisor meetings

```dataview
TABLE date, decisions
FROM ""
WHERE type = "meeting" AND startswith(file.folder, this.file.folder)
SORT date DESC
```

Create one note per meeting from `Templates/supervisor-meeting.md`.

## 9. Risks

| Risk | Likelihood | Impact | What I will do |
|------|------------|--------|----------------|
| Data access delayed | | | |
| Scope too large | | | |
| | | | |

## 10. Decisions log

| Date | Decision | Why | Alternatives rejected |
|------|----------|-----|-----------------------|
| | | | |
