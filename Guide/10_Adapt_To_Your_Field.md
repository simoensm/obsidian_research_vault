---
type: guide
---

# Adapt the vault to your field

The structure (sources, concepts, projects, courses, questions) works for any discipline. What changes
is what counts as a "source", what a good summary contains, and which concepts matter. Tell the agent
in `Agent/Memory.md`, and adjust the Synthesis headings in `Templates/zotero-import-paper.md` and
`.claude/commands/summarize.md` if your field needs other ones.

## Examples by profile

### Bachelor or master student

- **Courses** are your main folder; one lecture note per session, every term linked to a concept.
- **Questions** become your exam bank: `/ask` with past exam questions, save the good answers.
- Ask the agent for flashcards or practice questions (see "Writing your own commands" in [[08_Agent_Commands]]).
- Assignments go in **Projects**; link the readings to the project and use `/lit-review` for the related-work part.

### Thesis or PhD

- One project for the thesis, one note per chapter inside it.
- `relevance: core` for the 20-40 papers your argument rests on; HOME shows the unread ones first.
- Run `/check-versions` before submitting: cite the published version of every preprint and catch retractions.
- Keep a decisions log in the project home: your supervisor will ask why you chose a method.

### Researcher or lab

- Use a Zotero **group library** for the lab and a shared GitHub repository; each person works in their
  own `Projects/` folder, concepts are shared.
- Reading group: one `Questions/` note per session with the questions discussed and links to the papers.

### Professional (consulting, industry, policy)

- Sources are not only papers: reports, standards, market studies, web pages, internal documents.
  Zotero stores them all (item types "Report", "Web Page", "Document").
- Add a Synthesis heading "Implications for the client" or "So what for us".
- Projects are engagements; a project home with a deadline and a decisions log works well.
- Keep confidential client material out of a public repository; keep the repository private, and add a
  folder to `.gitignore` if some material must never leave your computer.

## Examples by discipline

| Field | Typical sources | Concepts look like | Useful Synthesis headings |
|-------|-----------------|--------------------|---------------------------|
| Computer science / ML | conference papers, arXiv preprints | algorithms, architectures, metrics | method, datasets, results, code available? |
| Medicine / life sciences | RCTs, cohort studies, reviews, guidelines | conditions, interventions, outcomes | population, intervention, comparison, outcome (PICO), evidence level, bias |
| Economics / business | working papers, journal articles, reports | theories, models, indicators | data, identification strategy, effect size, external validity |
| Law | cases, statutes, doctrine articles | legal principles, doctrines | facts, question, holding, reasoning, dissent |
| Humanities | books, chapters, archives | authors, movements, theories | argument, evidence, position in the debate |
| Engineering | standards, papers, datasheets | methods, components, constraints | specification, test setup, performance, limits |
| Social sciences | qualitative and quantitative studies | constructs, theories, methods | sample, method, findings, generalisability |

To change the headings for, say, medicine: edit the Synthesis block in
`Templates/zotero-import-paper.md` (and `scripts/bib_sync.py`'s `stub_note` if you want stubs to match),
then tell the agent: "From now on, summarize papers with the PICO headings in the template."

## Language

Notes can be in any language. Set "Language for notes" in `Agent/Memory.md`. Keep file names, citekeys and
frontmatter keys in English (or at least ASCII) so links and scripts work on every computer.

## Starting from an existing collection

- **Hundreds of papers already in Zotero:** set up the auto-export, then `/import` creates all the notes
  from the bibliography in one go. Summarize only the `core` ones at first: `/summarize` per paper, or
  "summarize all papers in my collection on X" for a batch (the agent uses its summarizer helper).
- **Existing Obsidian notes:** copy them into the right folders, run `/link` to connect them, and
  `/sync-bib` to see which of their references are missing from Zotero.
- **Notes in Word or Notion:** export to Markdown first (Notion: Export > Markdown; Word: Pandoc
  `pandoc file.docx -o file.md`).
