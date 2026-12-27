---
description: Put the full text of one paper (or all papers) into the vault and embed it in the paper note
argument-hint: "[citekey ...] (empty = all papers without full text)"
---

Extract full text for: $ARGUMENTS (if empty: every paper that does not have it yet)

1. Run `python3 scripts/extract_fulltext.py --citekey K` for each citekey given, or `python3 scripts/extract_fulltext.py --all` if none was given. Add `--force` only if the user asks to redo existing ones.
2. Report per paper: written (with the source used and word count), already present, no PDF found, or no text extracted.
3. For "no PDF found": the PDF is not in Zotero, or `References/library.bib` was exported without the `file` field. Ask the user for the PDF path and rerun with `--citekey K --pdf "<path>"`.
4. For "no text extracted": the PDF is probably a scan. Tell the user to let Zotero index it (right-click the item > Reindex Item), or install Poppler (`brew install poppler`) or pypdf (`pip install pypdf`) and retry.
5. Open one written file and check that the text is readable (paragraphs, not one word per line). If it is garbled (two-column layout), retry with `--method zotero-cache` or `--method pypdf` and keep the best result.
6. Do not commit the full-text files if `Papers/fulltext/` is in `.gitignore` (the default); commit the updated paper notes.
