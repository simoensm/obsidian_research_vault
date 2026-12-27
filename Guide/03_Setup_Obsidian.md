---
type: guide
---

# Step 2: Set up Obsidian

Time: about 10 minutes.

## 2.1 Install Obsidian and open the vault

1. Download Obsidian from <https://obsidian.md> and install it (free for personal and student use).
2. Get the vault onto your computer: either clone your copy from GitHub (see [[04_Setup_GitHub]]) or download it as a ZIP and unzip it somewhere permanent, for example `Documents/Research Vault`.
3. In Obsidian: **Open folder as vault** > select the vault folder.

## 2.2 Turn on the plugins

The vault ships with four community plugins already installed in `.obsidian/plugins/`. Obsidian blocks them until you allow them:

1. Obsidian shows a "Restricted mode" or "Trust this vault" prompt: choose **Trust author and enable plugins**. If you missed it: **Settings > Community plugins > Turn on community plugins**.
2. Check that these five are enabled in **Settings > Community plugins**:

| Plugin | What it does here |
|--------|-------------------|
| **Zotero Integration** | Imports papers, highlights and annotation images from Zotero |
| **Templater** | Fills templates (dates, titles) when you create notes |
| **Dataview** | Live tables: reading queue, papers per concept, papers per project |
| **Commander** | Lets you put "Import from Zotero" as a button in the sidebar |
| **Research Vault Tools** | This vault's own plugin: import a paper with its full text (see 2.4b) |

If a plugin is missing (for example you copied the vault without the `.obsidian` folder), install it from **Settings > Community plugins > Browse** by searching its name.

## 2.3 Check the Zotero Integration settings

Open **Settings > Zotero Integration**. The vault already contains these settings; just verify them.

| Setting | Value | Meaning |
|---------|-------|---------|
| Database | Zotero | Your local Zotero library |
| Note import location | `Papers` | Where new paper notes go |
| Import format "Paper note": output path | `Papers/{{citekey}}.md` | One note per paper, named by citekey |
| Import format: image output path | `Papers/attachments/{{citekey}}/` | Images of area highlights from PDFs |
| Import format: template | `Templates/zotero-import-paper.md` | The layout of every paper note |
| Open the created note after import | on | Jumps straight into the new note |

Optional: set **PDF utility** if Obsidian asks for it to extract annotation images (the plugin offers to download it the first time).

## 2.4 Import your first paper

1. Make sure **Zotero is running**.
2. In Obsidian press **Ctrl/Cmd + P** (command palette) and run **Zotero Integration: Paper note**.
3. A Zotero search window opens: type part of the title or author, press Enter.
4. The note `Papers/<citekey>.md` is created and opened, with metadata, abstract and highlights.

Re-run the same command on the same paper whenever you add highlights: the highlights are refreshed, and everything you (or the agent) wrote in the Synthesis section is kept.

## 2.4b Import a paper with its full text

The Zotero plugin imports metadata, abstract and highlights, but not the body of the paper. The vault's own plugin, **Research Vault Tools** (already installed, in `.obsidian/plugins/research-vault-tools/`), adds these commands:

| Command (Cmd/Ctrl + P) | What it does |
|------------------------|--------------|
| **Research Vault Tools: Paper note with full text** | Runs *Zotero Integration: Paper note*, waits for the note, then adds the paper's full text. Also on the left ribbon (page icon). |
| **Research Vault Tools: Add full text to current paper note** | For a paper you already imported. |
| **Research Vault Tools: Open full text of current paper beside it** | Opens the text in a split pane next to your note. |
| **Research Vault Tools: Add full text to all papers** | Catches up on every paper that has a PDF. |

The text is saved in `Papers/fulltext/<citekey>_fulltext.md`, with the paper's section headings and a `p. N` marker per page. The paper note gets a **Full text** box with a link to it: Cmd/Ctrl-click opens it beside the note. A link keeps the note fast; showing 10,000 words inside the note makes Obsidian lag. If you prefer the text inside the note anyway, set **Settings > Research Vault Tools > Full text in the paper note** to *Embed*.

Where the text comes from: `pdftotext` if installed (`brew install poppler`, best quality, page numbers), otherwise the `pypdf` Python package, otherwise the text Zotero already extracted for its own search (always available, no page numbers). It is machine-extracted, so check tables, formulas and quotes against the PDF.

The same thing from a terminal: `python3 scripts/extract_fulltext.py --citekey <citekey>` (or `--all`), and the agent does it automatically in `/import` and `/summarize` (or `/fulltext <citekey>`).

By default `Papers/fulltext/` is not pushed to GitHub (copyright); delete that line in `.gitignore` if your repository is private and you want it backed up.

If a command reports that Python was not found, set the path in **Settings > Research Vault Tools > Python** (in Terminal, `which python3` shows it).

## 2.5 Add a one-click import button (optional)

**Settings > Commander > Left Ribbon > Add command** > choose **Zotero Integration: Paper note** > pick an icon (for example "book-open"). The button appears in the left sidebar.

## 2.6 Templater and folder templates

Templater is pre-configured:

- template folder: `Templates`
- new notes in `Concepts/` automatically use `concept-note.md`, in `Questions/` use `question-note.md`, in `Inbox/` use `thinking-note.md`.

To create any other note from a template: **Ctrl/Cmd + P > Templater: Create new note from template**.

## 2.7 Daily notes (optional)

The core Daily Notes plugin is set to create `Daily Notes/YYYY-MM-DD.md` from `Templates/daily-note.md`. Click the calendar icon in the left sidebar to open today's note.

## 2.8 Look at the graph

Click the graph icon in the left sidebar (or **Ctrl/Cmd + G**). Colours are pre-set: blue = papers, orange = concepts, green = projects, purple = courses, yellow = questions. Guide, templates and agent files are filtered out. Big orange nodes are your central ideas; small isolated dots are notes that still need links (the agent's `/link` command helps).

## 2.9 Automatic GitHub backup from Obsidian (optional)

If you want Obsidian itself to commit and push every few minutes (useful if you write a lot without the agent), install **Obsidian Git** from **Settings > Community plugins > Browse**, then in its settings set the automatic commit-and-sync interval (for example 15 minutes). Do this after [[04_Setup_GitHub]].

## Check

- [ ] The four plugins are enabled.
- [ ] "Zotero Integration: Paper note" creates a note in `Papers/`.
- [ ] HOME shows a reading queue table (if you see code instead, Dataview is not enabled).

Next: [[04_Setup_GitHub]]
