---
description: Weekly maintenance - inbox, reading queue, graph health, memory, commit
---

Run the weekly review.

1. `git log --since="7 days ago" --stat --oneline` : summarise what was added this week.
2. **Inbox**: for each note in `Inbox/`, propose where it belongs (concept, project, question, merge, delete). Apply what the user approves.
3. **Reading queue**: list papers with `status: unread`, ordered by `relevance` and project deadlines. Suggest the 3 to read next and why.
4. **Bibliography**: run `python3 scripts/bib_sync.py --json` and report new references to import.
5. **Graph**: run `python3 scripts/suggest_links.py --json`; fix broken links, and propose the 5 most valuable missing links and up to 3 new concept notes.
6. **Versions**: if `Agent/Reports/version_report.md` is older than 30 days, run `/check-versions`.
6b. **Brainstorm**: list ideas in `Brainstorm/` with `status: seed` older than two weeks and new lines in `Idea_Bank.md`; propose which to promote (concept, research question, project task, draft) and which to mark `dropped`.
6c. **Planner**: for each `Planner.md` with `status: active`, compare milestones with today's date, report what is late, and propose next week's goal and tasks.
7. **Connections**: suggest three non-obvious connections between notes written in different weeks or projects, each with a sentence of explanation.
8. Update `Agent/Memory.md` (current focus, recurring concepts, open threads) and append to `Agent/Session_Log.md`.
9. `/commit` with `review: week of <date>`.
