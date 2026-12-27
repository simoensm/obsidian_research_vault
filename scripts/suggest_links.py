#!/usr/bin/env python3
"""Health check for the knowledge graph.

Reports
  - broken links      [[Something]] that points to no note
  - orphan notes      notes with no incoming and no outgoing links
  - link suggestions  plain-text mentions of another note's title or alias
                      that are not linked yet (for example "self-attention"
                      in a paper note while Concepts/Self_Attention.md exists)
  - weak papers       paper notes that link to no concept

Examples
  python3 scripts/suggest_links.py
  python3 scripts/suggest_links.py --note Papers/He2016_Deep.md
  python3 scripts/suggest_links.py --json
  python3 scripts/suggest_links.py --broken-only
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vaultlib as vl  # noqa: E402

SKIP_SUGGEST_TYPES = {"index", "agent", "daily"}
MIN_TERM = 4
SKIP_FILES = {"README.md", "CLAUDE.md", "AGENTS.md"}
STOP_TERMS = {"home", "readme", "index", "notes", "paper", "papers", "concept", "project", "example"}


def human(name: str) -> str:
    return re.sub(r"[_\-]+", " ", name).strip()


def build_index(notes: list[Path]):
    """Map link targets and searchable terms to notes."""
    by_stem = defaultdict(list)   # lowercase stem -> paths
    by_rel = {}                   # lowercase relative path without .md -> path
    terms = {}                    # lowercase term -> path (titles and aliases)
    meta = {}
    for p in notes:
        rel = p.relative_to(vl.ROOT).with_suffix("").as_posix()
        by_stem[p.stem.lower()].append(p)
        by_rel[rel.lower()] = p
        fm = vl.read_frontmatter(p)
        meta[p] = fm
        if p.stem.startswith("_") or p.stem.startswith("00_") or fm.get("type") in SKIP_SUGGEST_TYPES:
            continue
        if "Guide" in p.relative_to(vl.ROOT).parts or p.name in SKIP_FILES:
            continue
        names = [human(p.stem)]
        aliases = fm.get("aliases") or []
        if isinstance(aliases, str):
            aliases = [aliases]
        names += [str(a) for a in aliases if a]
        if fm.get("type") == "paper":
            names = [n for n in names[1:]]  # papers: only explicit aliases, citekeys are not prose
        for n in names:
            t = n.lower().strip()
            if len(t) >= MIN_TERM and t not in STOP_TERMS:
                terms.setdefault(t, p)
    return by_stem, by_rel, terms, meta


def resolve(target: str, src: Path, by_stem, by_rel) -> Path | None:
    t = target.strip().removesuffix(".md")
    low = t.lower()
    if low in by_rel:
        return by_rel[low]
    # relative to the source folder
    rel_try = (src.parent.relative_to(vl.ROOT) / t).as_posix().lower()
    if rel_try in by_rel:
        return by_rel[rel_try]
    stem = low.rsplit("/", 1)[-1]
    hits = by_stem.get(stem)
    if hits:
        return hits[0]
    # non-markdown attachments (images, pdf, canvas) count as resolved if they exist
    for cand in (vl.ROOT / t, src.parent / t):
        if cand.exists():
            return cand
    name = Path(t).name
    if "." in name and next(vl.ROOT.rglob(name), None) is not None:
        return vl.ROOT
    return None


def strip_non_prose(body: str) -> str:
    body = re.sub(r"```.*?```", " ", body, flags=re.S)           # code / dataview blocks
    body = re.sub(r"`[^`]*`", " ", body)                          # inline code
    body = re.sub(r"\$\$.*?\$\$", " ", body, flags=re.S)          # display math
    body = re.sub(r"\$[^$\n]*\$", " ", body)                      # inline math
    body = vl.WIKILINK_RE.sub(" ", body)                          # existing links
    body = re.sub(r"\[[^\]]*\]\([^)]*\)", " ", body)              # markdown links
    body = re.sub(r"https?://\S+", " ", body)
    return body


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--note", action="append", type=Path, help="only suggest links for these notes")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--broken-only", action="store_true")
    ap.add_argument("--no-report", action="store_true")
    args = ap.parse_args()

    notes = list(vl.iter_notes())
    by_stem, by_rel, terms, meta = build_index(notes)

    outgoing = defaultdict(set)
    incoming = defaultdict(set)
    broken = defaultdict(list)
    for p in notes:
        text = p.read_text(encoding="utf-8", errors="replace")
        fm_text, body = vl.split_frontmatter(text)
        for t in vl.wikilink_targets(fm_text + "\n" + strip_code(body)):
            if t.startswith("Templates/") or "{{" in t or t.endswith("_fulltext"):
                continue
            dest = resolve(t, p, by_stem, by_rel)
            if dest is None:
                broken[p].append(t)
            elif dest != vl.ROOT and dest != p and dest.suffix == ".md":
                outgoing[p].add(dest)
                incoming[dest].add(p)

    focus = [n.resolve() if n.is_absolute() else (vl.ROOT / n).resolve() for n in (args.note or [])]
    targets = focus or notes

    suggestions = defaultdict(list)
    if not args.broken_only:
        compiled = [(t, p, re.compile(rf"(?<![\w/])({re.escape(t)})(?![\w])", re.I))
                    for t, p in sorted(terms.items(), key=lambda kv: -len(kv[0]))]
        for p in targets:
            if p not in meta or p.name in SKIP_FILES or meta[p].get("type") in SKIP_SUGGEST_TYPES or "Guide" in p.relative_to(vl.ROOT).parts:
                continue
            _, body = vl.split_frontmatter(p.read_text(encoding="utf-8", errors="replace"))
            prose = strip_non_prose(body)
            seen = set()
            for term, dest, rx in compiled:
                if dest == p or dest in outgoing[p] or dest in seen:
                    continue
                m = rx.search(prose)
                if m:
                    seen.add(dest)
                    start = max(0, m.start() - 40)
                    snippet = " ".join(prose[start:m.end() + 40].split())
                    suggestions[p].append({"term": m.group(1), "link": dest.stem, "context": snippet})

    orphans = [p for p in notes
               if not outgoing[p] and not incoming[p]
               and meta.get(p, {}).get("type") not in SKIP_SUGGEST_TYPES
               and not p.stem.startswith("_") and p.name not in SKIP_FILES
               and "Guide" not in p.relative_to(vl.ROOT).parts]
    concept_paths = {p for p in notes if meta.get(p, {}).get("type") == "concept"}
    weak_papers = [p for p in notes if meta.get(p, {}).get("type") == "paper"
                   and not (outgoing[p] & concept_paths)]

    rel = lambda p: p.relative_to(vl.ROOT).as_posix()  # noqa: E731
    result = {
        "broken_links": {rel(p): sorted(set(ts)) for p, ts in broken.items()},
        "orphans": [rel(p) for p in orphans],
        "papers_without_concepts": [rel(p) for p in weak_papers],
        "suggestions": {rel(p): s for p, s in suggestions.items()},
        "stats": {"notes": len(notes), "links": sum(len(v) for v in outgoing.values())},
    }

    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0

    md = [f"# Link report ({dt.date.today().isoformat()})", "",
          f"{result['stats']['notes']} notes, {result['stats']['links']} links between notes.", ""]
    if result["broken_links"]:
        md += ["## Broken links", "", "Create the missing note or fix the spelling.", ""]
        for p, ts in result["broken_links"].items():
            md.append(f"- `{p}` -> " + ", ".join(f"`[[{t}]]`" for t in ts))
        md.append("")
    if not args.broken_only:
        if result["suggestions"]:
            md += ["## Mentions that could become links", ""]
            for p, items in result["suggestions"].items():
                md.append(f"- `{p}`")
                for s in items:
                    md.append(f"  - \"{s['term']}\" -> `[[{s['link']}]]` ... {s['context']} ...")
            md.append("")
        if result["papers_without_concepts"]:
            md += ["## Papers that link to no concept", ""]
            md += [f"- `{p}`" for p in result["papers_without_concepts"]] + [""]
        if result["orphans"]:
            md += ["## Orphan notes (no links in or out)", ""]
            md += [f"- `{p}`" for p in result["orphans"]] + [""]
    text = "\n".join(md)
    print(text)
    if not args.no_report:
        vl.write_report("link_report.md", text)
    return 0


def strip_code(body: str) -> str:
    return re.sub(r"`[^`\n]*`", " ", re.sub(r"```.*?```", " ", body, flags=re.S))


if __name__ == "__main__":
    sys.exit(main())
