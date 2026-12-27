#!/usr/bin/env python3
"""Put the full text of each paper into the vault.

For every paper it writes `Papers/fulltext/<citekey>_fulltext.md` and adds a "Full text" box to the
paper note: a link by default (fast), or with `--display embed` the whole text inside the note
(convenient, but slow to render for long papers). The agent reads these files instead of the PDFs, which is faster and lets
`/ask` search across all your papers at once.

Where the text comes from, best first:
  1. `pdftotext` (Poppler: `brew install poppler`, `apt install poppler-utils`), with page markers.
  2. the `pypdf` Python package (`pip install pypdf`), with page markers.
  3. Zotero's own full-text index: the `.zotero-ft-cache` file Zotero writes next to each PDF it
     has indexed. Needs no extra software, but has no page numbers.

The PDF is found, in this order: `--pdf` for a single paper; the `file` field Better BibTeX writes in
`References/library.bib`; the `pdf:` field of the paper note; or the Zotero attachment link the
import template puts in the note (`zotero://select/library/items/KEY`), looked up in Zotero's storage
folder (`~/Zotero/storage/KEY/`; change it with `--zotero-dir` or the ZOTERO_DATA_DIR variable).

Examples
  python3 scripts/extract_fulltext.py --all                      # every paper with a PDF
  python3 scripts/extract_fulltext.py --citekey He2016_Deep
  python3 scripts/extract_fulltext.py --citekey X --pdf ~/Downloads/x.pdf
  python3 scripts/extract_fulltext.py --all --force              # re-extract everything
  python3 scripts/extract_fulltext.py --all --method pdftotext   # skip the Zotero cache

The text is machine-extracted: tables, formulas and two-column layouts can come out garbled.
Always check quotes and numbers against the PDF before citing them.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vaultlib as vl  # noqa: E402

FULLTEXT_DIR = vl.PAPERS / "fulltext"
EMBED_MARK = "<!-- fulltext -->"

KNOWN_HEADINGS = {
    "abstract", "introduction", "background", "related work", "literature review", "methods",
    "methodology", "materials and methods", "data", "experiments", "experiment", "results",
    "results and discussion", "discussion", "conclusion", "conclusions", "limitations", "future work",
    "acknowledgments", "acknowledgements", "acknowledgment", "references", "bibliography", "appendix",
    "preliminaries", "evaluation", "analysis", "summary",
}
SECTION_NUM_RE = re.compile(r"^(?:\d{1,2}(?:\.\d{1,2}){0,2}\.?|[IVX]{1,5}\.|[A-H](?:\.\d{1,2})?\.?)$")
NUMBERED_RE = re.compile(r"^(\d{1,2}(?:\.\d{1,2}){0,2}\.?|[IVX]{1,5}\.)\s+([A-Z][A-Za-z ,:'()/-]{2,70})$")


def fix_small_caps(line: str) -> str:
    """'I NTRODUCTION' / 'S ELF -D ISTILLATION' (small capitals split by pdftotext) -> 'INTRODUCTION'."""
    letters = [c for c in line if c.isalpha()]
    if len(letters) >= 4 and sum(c.isupper() for c in letters) / len(letters) > 0.9:
        line = re.sub(r"\b([A-Z]) (?=[A-Z]{2,}\b)", r"\1", line)
        line = re.sub(r"\s*-\s*", "-", line) if re.search(r"[A-Z] ?- ?[A-Z]", line) else line
    return line


def heading_text(s: str, numbering: "Numbering") -> str | None:
    """Return a cleaned heading if the line looks like a section title, else None."""
    t = s.strip().rstrip(":")
    if not t or len(t) > 80:
        return None
    if t.lower() in KNOWN_HEADINGS or re.fullmatch(r"(?i)appendix(?: [A-Z])?(?:[.:]? .{0,60})?", t):
        return t.title() if t.isupper() else t
    m = NUMBERED_RE.match(t)
    if m and len(m.group(2).split()) <= 10 and not re.search(r"[0-9@+=%]", m.group(2)) \
            and numbering.accept(m.group(1)):
        title = m.group(2).title() if m.group(2).isupper() else m.group(2)
        return f"{m.group(1)} {title}"
    return None


class Numbering:
    """Accept a section number only if it continues the sequence (1, 2, 2.1, 2.2, 3, ..., A, A.1, B)."""

    def __init__(self):
        self.last: tuple[int, ...] | None = None
        self.letter: str | None = None
        self.letter_sub = 0

    def accept(self, num: str) -> bool:
        n = num.rstrip(".")
        m = re.fullmatch(r"([A-H])(?:\.(\d{1,2}))?", n)
        if m:
            letter, sub = m.group(1), int(m.group(2) or 0)
            nxt = "A" if self.letter is None else chr(ord(self.letter) + 1)
            if (letter == nxt and sub in (0, 1)) or (letter == self.letter and sub == self.letter_sub + 1):
                self.letter, self.letter_sub = letter, sub
                return True
            return False
        if re.fullmatch(r"[IVX]{1,5}", n):
            return True
        if self.letter is not None:
            return False  # inside the appendix (A, B, C...), plain numbers are figure or table values
        try:
            parts = tuple(int(x) for x in n.split("."))
        except ValueError:
            return False
        if self.last is None:
            ok = parts in ((1,), (1, 1))
        else:
            ok = parts == self.last + (1,) or any(
                parts == self.last[:k] + (self.last[k] + 1,) for k in range(len(self.last)))
        if ok:
            self.last = parts
        return ok


def caps_title(s: str) -> bool:
    letters = [c for c in s if c.isalpha()]
    return (s[:1].isalpha() and 3 <= len(letters) <= 70 and all(c.isupper() for c in letters)
            and not re.search(r"[@+=%]", s))


# --------------------------------------------------------------------------- #
# Finding the PDF
# --------------------------------------------------------------------------- #

def pdf_from_bib_fields(fields: dict) -> list[Path]:
    out = []
    for part in fields.get("file", "").split(";"):
        part = part.strip()
        if part.count(":") >= 2 and not part.startswith("/") and not re.match(r"^[A-Za-z]:\\", part):
            part = part.split(":")[1]  # Zotero style "description:path:mimetype"
        if part.lower().endswith(".pdf"):
            out.append(Path(part).expanduser())
    return out


ZOTERO_LINK_RE = re.compile(r"zotero://(?:select|open-pdf)/library/items/([A-Z0-9]{8})")


def zotero_storage(arg: Path | None) -> Path:
    if arg:
        base = arg.expanduser()
    elif os.environ.get("ZOTERO_DATA_DIR"):
        base = Path(os.environ["ZOTERO_DATA_DIR"]).expanduser()
    else:
        base = Path.home() / "Zotero"
    return base if base.name == "storage" else base / "storage"


def pdfs_from_note_links(note: Path, storage: Path) -> list[Path]:
    """PDFs (or Zotero text caches) in the storage folders of the attachments linked from the note."""
    out = []
    for key in dict.fromkeys(ZOTERO_LINK_RE.findall(note.read_text(encoding="utf-8", errors="replace"))):
        folder = storage / key
        if not folder.is_dir():
            continue
        pdfs = sorted(folder.glob("*.pdf"))
        if pdfs:
            out.extend(pdfs)
        elif (folder / ".zotero-ft-cache").exists():
            out.append(folder / "attachment.pdf")  # placeholder: only the text cache exists
    return out


_DB_CACHE: dict = {}


def zotero_db_attachments(parent_keys: list[str], storage: Path) -> tuple[list[Path], bool]:
    """Ask Zotero's own database for the PDF attachments of these items.

    Works for stored and linked files, and for notes that have no attachment link.
    Returns (pdf paths, item_found). The database is copied first so a running Zotero is never locked.
    """
    import sqlite3
    import tempfile
    db = storage.parent / "zotero.sqlite"
    if not db.exists() or not parent_keys:
        return [], False
    if "conn" not in _DB_CACHE:
        tmp = Path(tempfile.mkdtemp()) / "zotero.sqlite"
        try:
            shutil.copy2(db, tmp)
            for ext in ("-wal", "-shm"):
                if Path(str(db) + ext).exists():
                    shutil.copy2(str(db) + ext, str(tmp) + ext)
            _DB_CACHE["conn"] = sqlite3.connect(str(tmp))
        except (OSError, sqlite3.Error):
            _DB_CACHE["conn"] = None
    conn = _DB_CACHE["conn"]
    if conn is None:
        return [], False
    out, found = [], False
    for key in parent_keys:
        try:
            if conn.execute("SELECT 1 FROM items WHERE key = ?", (key,)).fetchone():
                found = True
            rows = conn.execute(
                "SELECT a.key, ia.path, ia.contentType FROM items p "
                "JOIN itemAttachments ia ON ia.parentItemID = p.itemID "
                "JOIN items a ON a.itemID = ia.itemID WHERE p.key = ?", (key,)).fetchall()
        except sqlite3.Error:
            continue
        for akey, apath, ctype in rows:
            if not apath or (ctype != "application/pdf" and not str(apath).lower().endswith(".pdf")):
                continue
            if apath.startswith("storage:"):
                out.append(storage / akey / apath[len("storage:"):])
            elif apath.startswith("attachments:"):
                continue  # relative to a base directory set in Zotero; not resolvable here
            else:
                out.append(Path(apath))  # linked file with an absolute path
    return out, found


def paper_notes() -> dict[str, Path]:
    notes = {}
    for p in vl.PAPERS.glob("*.md"):
        if p.name.startswith("_"):
            continue
        fm = vl.read_frontmatter(p)
        notes[str(fm.get("citekey") or p.stem)] = p
    return notes


# --------------------------------------------------------------------------- #
# Getting the text
# --------------------------------------------------------------------------- #

def from_zotero_cache(pdf: Path) -> str | None:
    cache = pdf.parent / ".zotero-ft-cache"
    if cache.exists() and cache.stat().st_size > 200:
        return cache.read_text(encoding="utf-8", errors="replace")
    return None


def from_pdftotext(pdf: Path) -> str | None:
    exe = shutil.which("pdftotext")
    if not exe or not pdf.exists():
        return None
    try:
        r = subprocess.run([exe, "-enc", "UTF-8", str(pdf), "-"], capture_output=True, timeout=180)
    except (subprocess.TimeoutExpired, OSError):
        return None
    if r.returncode != 0:
        return None
    return r.stdout.decode("utf-8", errors="replace")  # pages separated by \f


def from_pypdf(pdf: Path) -> str | None:
    try:
        from pypdf import PdfReader  # type: ignore
    except ImportError:
        return None
    try:
        reader = PdfReader(str(pdf))
        return "\f".join((page.extract_text() or "") for page in reader.pages)
    except Exception:  # noqa: BLE001
        return None


# pdftotext and pypdf keep page numbers (useful for citing), so they go first when installed;
# Zotero's cache needs no extra software and is the fallback.
METHODS = {"pdftotext": from_pdftotext, "pypdf": from_pypdf, "zotero-cache": from_zotero_cache}


def get_text(pdf: Path, method: str) -> tuple[str | None, str]:
    order = list(METHODS) if method == "auto" else [method]
    for name in order:
        text = METHODS[name](pdf)
        if text and len(text.strip()) > 200:
            return text, name
    return None, ""


# --------------------------------------------------------------------------- #
# Cleaning: paragraphs, hyphenation, headings, page markers
# --------------------------------------------------------------------------- #

def clean_text(raw: str) -> tuple[str, int]:
    raw = raw.replace("\r\n", "\n").replace("\r", "\n").replace("­", "")
    raw = re.sub(r"[ \t]+\n", "\n", raw)
    pages = raw.split("\f")
    has_pages = len(pages) > 1
    out: list[str] = []
    n_pages = 0
    numbering = Numbering()
    for i, page in enumerate(pages, 1):
        if not page.strip():
            continue
        n_pages += 1
        if has_pages:
            out.append(f"\n###### p. {i}\n")
        para: list[str] = []
        pending_num: str | None = None

        def flush():
            if para:
                text = " ".join(para)
                text = re.sub(r"(\w)- (\w)", r"\1\2", text)  # re-join words hyphenated at line ends
                text = re.sub(r"\s{2,}", " ", text).strip()
                if text:
                    out.append(text)
                para.clear()

        for line in page.split("\n"):
            s = fix_small_caps(line.strip())
            if not s:
                if pending_num is None:
                    flush()
                continue
            if pending_num is not None:
                num, pending_num = pending_num, None
                looks_like_title = caps_title(s) or (
                    s[:1].isupper() and len(s) <= 70 and not s.endswith(".")
                    and sum(c.isalpha() for c in s) >= 3
                    and len(s.split()) <= 10 and not re.search(r"[0-9@+=%]", s))
                if looks_like_title and numbering.accept(num):
                    flush()
                    out.append(f"## {num} {s.title() if s.isupper() else s}")
                    continue
                # a lone number not followed by a title: page number, figure tick or table value
            if SECTION_NUM_RE.match(s) and not re.fullmatch(r"\d{3,4}", s):
                pending_num = s
                continue
            if re.fullmatch(r"\d{1,4}", s):  # bare page numbers and figure ticks
                continue
            h = heading_text(s, numbering)
            if h:
                flush()
                out.append(f"## {h}")
                continue
            para.append(s)
        flush()
    text = "\n\n".join(out)
    text = re.sub(r"\n{3,}", "\n\n", text)
    # Neutralise Obsidian syntax that would turn extracted text into links, tags or embeds.
    text = text.replace("[[", "[ [").replace("]]", "] ]").replace("%%", "% %")
    text = re.sub(r"(^|\s)#(\w)", r"\1\\#\2", text)
    return text.strip() + "\n", n_pages


# --------------------------------------------------------------------------- #
# Writing
# --------------------------------------------------------------------------- #

def write_fulltext(key: str, title: str, pdf: Path, text: str, source: str, pages: int) -> Path:
    FULLTEXT_DIR.mkdir(parents=True, exist_ok=True)
    target = FULLTEXT_DIR / f"{key}_fulltext.md"
    words = len(text.split())
    header = (
        "---\n"
        "type: fulltext\n"
        f'citekey: "{key}"\n'
        f'paper: "[[{key}]]"\n'
        f"source: {source}\n"
        f'pdf: "{pdf}"\n'
        f"pages: {pages if source != 'zotero-cache' else ''}\n"
        f"words: {words}\n"
        f"extracted: {dt.date.today().isoformat()}\n"
        "---\n\n"
        f"# Full text: {title or key}\n\n"
        f"> [!warning] Machine-extracted from the PDF ({source}). Tables, formulas and columns may be garbled. Check quotes and numbers against the PDF before citing them.\n\n"
    )
    target.write_text(header + text, encoding="utf-8")
    return target


BLOCKS = {
    # A link keeps the paper note light; a 10,000-word embed makes Obsidian slow to render the note.
    "link": (
        f"{EMBED_MARK}\n"
        "> [!abstract] Full text\n"
        "> [[{key}_fulltext|Open the full text]] (Cmd/Ctrl-click to open it beside this note)\n"
    ),
    "embed": (
        f"{EMBED_MARK}\n"
        "> [!abstract]- Full text (click to expand)\n"
        "> ![[{key}_fulltext]]\n"
    ),
}
BLOCK_RE = re.compile(re.escape(EMBED_MARK) + r"\n(?:>.*\n?)+")


def ensure_embed(note: Path, key: str, display: str = "link") -> bool:
    """Add (or switch) the full-text box in the paper note, outside the persist block."""
    text = note.read_text(encoding="utf-8")
    block = BLOCKS[display].replace("{key}", key)
    if BLOCK_RE.search(text):
        new = BLOCK_RE.sub(lambda m: block, text, count=1)
    elif f"[[{key}_fulltext" in text:
        return False  # the user placed a link or embed themselves
    else:
        section = f"## Full text\n\n{block}\n"
        marker = "%% begin notes %%"
        new = text.replace(marker, section + marker, 1) if marker in text else text.rstrip("\n") + "\n\n" + section
    if new == text:
        return False
    note.write_text(new, encoding="utf-8")
    return True


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bib", type=Path, default=vl.DEFAULT_BIB)
    ap.add_argument("--citekey", action="append", help="only these citekeys (repeatable)")
    ap.add_argument("--all", action="store_true", help="every paper that has a PDF")
    ap.add_argument("--pdf", type=Path, help="PDF to use (with a single --citekey)")
    ap.add_argument("--force", action="store_true", help="re-extract even if the file exists")
    ap.add_argument("--method", choices=["auto", *METHODS], default="auto")
    ap.add_argument("--no-embed", action="store_true", help="do not touch the paper notes")
    ap.add_argument("--display", choices=["link", "embed"], default="link",
                    help="link to the full text from the note (fast, default) or embed it (slow for long papers)")
    ap.add_argument("--zotero-dir", type=Path, help="Zotero data folder (default ~/Zotero)")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    storage = zotero_storage(args.zotero_dir)

    if not (args.all or args.citekey):
        ap.error("give --all or at least one --citekey")
    if args.pdf and (not args.citekey or len(args.citekey) != 1):
        ap.error("--pdf needs exactly one --citekey")

    entries = {e["key"]: e for e in vl.parse_bib(args.bib)} if args.bib.exists() else {}
    notes = paper_notes()
    keys = args.citekey or sorted(set(entries) | set(notes))

    report = {"written": [], "skipped_existing": [], "no_pdf": [], "no_pdf_in_zotero": [],
              "no_text": [], "embedded": []}
    for key in keys:
        in_zotero = False
        target = FULLTEXT_DIR / f"{key}_fulltext.md"
        if target.exists() and not args.force:
            report["skipped_existing"].append(key)
            if not args.no_embed and key in notes and ensure_embed(notes[key], key, args.display):
                report["embedded"].append(key)
            continue
        candidates = [args.pdf.expanduser()] if args.pdf else []
        if key in entries:
            candidates += pdf_from_bib_fields(entries[key]["fields"])
        if key in notes:
            p = vl.read_frontmatter(notes[key]).get("pdf")
            if p:
                candidates.append(Path(str(p)).expanduser())
            candidates += pdfs_from_note_links(notes[key], storage)
            note_keys = list(dict.fromkeys(ZOTERO_LINK_RE.findall(
                notes[key].read_text(encoding="utf-8", errors="replace"))))
            db_pdfs, in_zotero = zotero_db_attachments(note_keys, storage)
            candidates += db_pdfs
        candidates = [c for c in candidates if c.exists() or (c.parent / ".zotero-ft-cache").exists()]
        if not candidates:
            if in_zotero:
                report["no_pdf_in_zotero"].append(key)
            else:
                report["no_pdf"].append(key)
            continue
        text, source, used = None, "", None
        for pdf in candidates:
            text, source = get_text(pdf, args.method)
            if text:
                used = pdf
                break
        if not text:
            report["no_text"].append(key)
            continue
        cleaned, pages = clean_text(text)
        title = entries.get(key, {}).get("fields", {}).get("title", "")
        if not title and key in notes:
            title = str(vl.read_frontmatter(notes[key]).get("title") or "")
        write_fulltext(key, title, used, cleaned, source, pages)
        report["written"].append({"citekey": key, "source": source, "words": len(cleaned.split())})
        if not args.no_embed and key in notes and ensure_embed(notes[key], key, args.display):
            report["embedded"].append(key)

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        for w in report["written"]:
            print(f"written   {w['citekey']}  ({w['source']}, {w['words']} words)")
        for k in report["embedded"]:
            print(f"note      {k}  (full-text box added or updated in the paper note)")
        if report["skipped_existing"]:
            print(f"exists    {len(report['skipped_existing'])} paper(s) already extracted (use --force to redo)")
        for k in report["no_pdf"]:
            print(f"no PDF    {k}  (no PDF in library.bib, the note, or {storage}; try --pdf or --zotero-dir)")
        for k in report["no_pdf_in_zotero"]:
            print(f"no PDF    {k}  (this item has no PDF in Zotero: right-click it in Zotero > Find Full Text, or drag the PDF onto it)")
        for k in report["no_text"]:
            print(f"no text   {k}  (scanned PDF? Let Zotero index it, or install poppler / pypdf)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
