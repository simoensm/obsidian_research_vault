---
type: guide
---

# Step 1: Set up Zotero

Time: about 15 minutes. You need: a computer (Windows, macOS or Linux) and an internet connection.

## 1.1 Install Zotero and the browser connector

1. Download Zotero from <https://www.zotero.org/download/> and install it.
2. On the same page, install the **Zotero Connector** for your browser (Chrome, Firefox, Edge, Safari).
3. Open Zotero. Optional but recommended: create a free account (Zotero > Settings > Sync) so your
   library and PDFs are backed up. The free plan stores 300 MB of PDFs; for more, buy storage or use
   your university's WebDAV if it offers one.

Test it: open any article page (arXiv, Google Scholar, a journal) and click the Zotero button in your
browser. The item and its PDF should appear in Zotero.

## 1.2 Install Better BibTeX

Better BibTeX (BBT) gives every item a citekey and keeps a `.bib` file updated automatically. The
Obsidian plugin also needs it to talk to Zotero.

1. Go to <https://retorque.re/zotero-better-bibtex/installation/> and download the latest `.xpi` file
   for your Zotero version. (In Firefox, right-click the link and choose "Save link as", otherwise
   Firefox tries to install it into itself.)
2. In Zotero: **Tools > Plugins** (called **Add-ons** in older versions) > gear icon >
   **Install Plugin From File...** > select the `.xpi`.
3. Restart Zotero. A "Citation Key" line now appears in the info pane of each item.

## 1.3 Choose your citekey format

Open **Zotero > Settings > Better BibTeX** (on Windows and Linux: **Edit > Settings > Better BibTeX**)
and set the **Citation key formula**. This vault uses keys like `Vaswani2017_Attention`
(first author, year, first meaningful title word):

```
auth + year + "_" + shorttitle(1,1)
```

Other common choices:

| Formula | Example | Good for |
|---------|---------|----------|
| `auth + year + "_" + shorttitle(1,1)` | `Vaswani2017_Attention` | This vault's default, readable in the graph |
| `auth.lower + year` | `vaswani2017` | Short keys, LaTeX users |
| `auth.lower + shorttitle(3,3) + year` | `vaswaniAttentionAllYou2017` | Better BibTeX's own default |

Pick one and keep it. Changing it later renames future keys and breaks links to old notes.
After setting it, select all items (Ctrl/Cmd + A), right-click > **Better BibTeX > Refresh BibTeX key**.

Tip: in the Better BibTeX settings, turn on automatic **pinning** of citation keys. A pinned key never
changes, even if you correct the title or year later.

## 1.4 Export your library into the vault and keep it updated

This is the step that keeps `References/library.bib` always current.

1. In Zotero, right-click **My Library** (or a collection, if you only want one project's references)
   > **Export Library...** (or **Export Collection...**).
2. Format: **Better BibLaTeX** (or **Better BibTeX** if you write in classic LaTeX).
3. Tick **Keep updated**. Leave "Export Notes" and "Export Files" unticked.
4. Save as `library.bib` inside the vault's `References/` folder, replacing the example file.

From now on, every time you add or edit an item in Zotero, BBT rewrites the file within seconds.
You can see and manage this under **Settings > Better BibTeX > Automatic export**.

Note: BBT writes a `file = {...}` field with the path of each PDF on your computer. The agent uses it
to read PDFs. It is harmless on GitHub (it is only a path), but if you prefer not to publish it,
add `file` under **Settings > Better BibTeX > Export > Fields to omit**, and give the agent PDFs another way.

## 1.5 Recommended Zotero settings

| Setting | Where | Why |
|---------|-------|-----|
| Rename attachment files automatically | Settings > General > File Renaming | PDFs named "Author - Year - Title.pdf" instead of random names |
| Allow other applications to communicate with Zotero | Settings > Advanced | Optional: lets tools (and `scripts/doctor.py`) query your library through Zotero's local API |
| Sync attachments | Settings > Sync | Backup of PDFs and highlights |

## 1.6 A highlighting convention (optional)

Zotero's PDF reader has several highlight colours. The import template labels each highlight with its
colour, so a convention makes notes easier to scan and helps the agent understand what you meant:

| Colour | Meaning |
|--------|---------|
| Yellow | Key claim or result |
| Green | Method, data, definition |
| Red | Limitation, disagreement, doubt |
| Blue | Idea for my own work |
| Purple | Quote I may cite |

Write your thoughts in highlight comments: they are imported too, and they are the most valuable
part of the note.

## Check

- [ ] Clicking the browser button saves items with PDFs.
- [ ] Items show a citation key like `Smith2020_Deep`.
- [ ] `References/library.bib` contains your items and changes when you add one.

Next: [[03_Setup_Obsidian]]
