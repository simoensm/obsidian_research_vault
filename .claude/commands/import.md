---
description: Bring new Zotero references into the vault as paper notes, then summarize them
argument-hint: "[citekey ...] (empty = everything new)"
---

Import new references. Arguments: $ARGUMENTS

1. Run `python3 scripts/bib_sync.py --json` and read `missing_notes`.
   - If `References/library.bib` is missing or empty, explain how to set up the Better BibTeX auto-export (Guide/02_Setup_Zotero.md) and stop.
2. If citekeys were given, keep only those. Otherwise show the user the list of new references (citekey + title) and ask which to import, defaulting to all.
3. Recommend the best path to the user in one line:
   - With Zotero open, the richest import is in Obsidian: *Zotero Integration: Import notes* (brings highlights and annotation images). If they prefer that, stop here and tell them to run `/summarize <citekey>` afterwards.
   - Otherwise continue: run `python3 scripts/bib_sync.py --create --citekey K` for each chosen key.
4. Run `python3 scripts/extract_fulltext.py --citekey K` for each new note so the full text is in the vault. Then, for each new note, run the `/summarize` procedure. For more than three papers, delegate each one to the `paper-summarizer` subagent and collect their results.
5. Run `python3 scripts/suggest_links.py --json` and fix broken links your notes introduced.
6. Report: notes created, concepts created, anything you could not read (no PDF path, etc.).
7. Commit with `scripts/autocommit.sh "import: <n> papers"`.
