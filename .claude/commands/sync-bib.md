---
description: Check that the bibliography and the paper notes match, and fix what can be fixed
---

1. Run `python3 scripts/bib_sync.py --json`.
2. Explain each finding and act:
   - **Entries without a note**: offer `/import` for them.
   - **Notes without a bib entry**: the paper is missing from Zotero or the citekey changed.
     Compare titles with the bib to detect renamed citekeys; if found, offer to rename the note and
     update links (ask first). Otherwise tell the user to add the paper to Zotero.
   - **Duplicate DOIs**: tell the user to merge the duplicates in Zotero (Duplicate Items pane).
   - **Missing metadata**: tell the user which fields to fill in Zotero.
3. Never edit `References/library.bib`.
4. Commit if you changed notes: `sync: bibliography and notes`.
