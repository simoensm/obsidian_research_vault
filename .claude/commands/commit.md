---
description: Commit all changes in the vault and push them to GitHub
argument-hint: "[commit message]"
---

1. Run `git status --short`. If nothing changed, say so and stop.
2. Write a message if none was given ($ARGUMENTS): a short prefix (`import:`, `summarize:`, `link:`,
   `review:`, `notes:`) plus what changed, for example `summarize: He2016_Deep, Devlin2019_BERT`.
3. Append a line to `Agent/Session_Log.md` if this commit ends a session.
4. Run `scripts/autocommit.sh --push "<message>"`, or without `--push` if `Agent/Memory.md` says the
   user wants local commits only.
5. If the push fails (no remote, authentication, conflict), explain the cause in one or two
   sentences and point to `Guide/04_Setup_GitHub.md`. Never force-push.
