---
description: Search the web for papers on a topic and prepare them for import into Zotero
argument-hint: "<topic>"
---

Find papers about: $ARGUMENTS

1. Read `Agent/Memory.md` (field, level) and list what the vault already has on the topic.
2. Search the web (Google Scholar-like sources, Semantic Scholar, arXiv, publisher pages). You can
   also run `python3 scripts/check_versions.py --title "<title>"` to get DOIs and open PDFs.
3. Propose 5-10 papers in a table: title, authors, year, venue, why it matters, DOI or arXiv id,
   open-access PDF if any. Mark surveys and highly cited foundational work. Do not list papers
   already in `References/library.bib`.
4. You cannot add items to Zotero yourself. For the papers the user picks, write
   `Inbox/to_import.txt` with one DOI or arXiv id per line and explain: in Zotero click
   the "Add Item by Identifier" (magic wand) button and paste the list; Better BibTeX then updates
   `References/library.bib`, and `/import` brings them in.
5. Do not create paper notes for these papers before they are in Zotero.
