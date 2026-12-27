---
description: First-run interview that personalises the vault and the agent
---

Set up this vault for its new owner.

1. Read `Agent/Memory.md`, `HOME.md` and `Guide/00_Start_Here.md`.
2. Run `python3 scripts/doctor.py` and tell the user, in plain words, what is missing (if anything), pointing to the right guide page for each item.
3. Ask these questions, a few at a time, not all at once:
   - Your name, and are you a student, researcher or professional?
   - Field and level (for example "2nd year master, marketing" or "PhD, molecular biology").
   - Which language should notes be written in?
   - Which citation style do you need for your deliverables?
   - What are you working on right now (course, thesis, project, client report), with deadlines?
   - How detailed should paper summaries be: short (5 lines), standard, or detailed?
   - Should I push to GitHub automatically after each session, or only commit locally?
4. Write the answers into `Agent/Memory.md` (keep its headings).
5. For each current project, create `Projects/<Name>/00_Project_Home.md` from `Templates/project-home.md`. For each course, create `Courses/<Course>/`.
6. Ask whether to delete the example notes (`Papers/Vaswani2017_Attention.md`, `Papers/He2016_Deep.md`, `Concepts/Self_Attention.md`, `Projects/Example Project/`). Delete only on a clear yes. Remove the matching example entries from `References/library.bib` only if the user confirms they are not in their Zotero library (the next Better BibTeX export overwrites the file anyway).
7. If the user chose local-only commits, edit `.claude/settings.json` so the `SessionEnd` hook runs `scripts/autocommit.sh` without `--push`.
8. For a thesis or any project with a deadline, offer `/plan-project <name>` to build its planner.
9. Run `/commit` with the message `setup: personalise vault`.
