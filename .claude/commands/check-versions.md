---
description: Look for newer arXiv versions, published versions and retractions of your papers
argument-hint: "[citekey | arXiv id | DOI | \"title\"] (empty = whole bibliography)"
---

Check versions for: $ARGUMENTS (if empty: every paper in the bibliography)

1. Pick the right call:
   - nothing: `python3 scripts/check_versions.py --update-notes --json`
   - a citekey: `python3 scripts/check_versions.py --citekey <K> --update-notes --json`
   - an arXiv id or DOI: `--arxiv <id>` or `--doi <doi>`
   - a quoted title: `--title "<title>"` (finds the paper and its versions; works for papers
     not in the vault yet)
   For a whole bibliography of 50+ papers, warn the user it takes a few minutes (APIs are rate-limited).
2. If a source returned errors (offline, rate limit), use web search as a fallback for those papers:
   look for the arXiv abstract page (version history), the publisher page, and Retraction Watch.
3. Explain the results in plain words, most important first:
   - retractions and corrections (the user must know before citing),
   - preprints that are now published (cite the published version),
   - newer arXiv versions (check what changed in the comments / version history).
4. For each change, tell the user exactly what to do in Zotero (edit the DOI/URL or add the
   new version as an item, then let Better BibTeX refresh the .bib). Offer to note the change in
   the paper's "My notes" with the date.
5. The report is saved to `Agent/Reports/version_report.md`. Commit `versions: check <date>`.
