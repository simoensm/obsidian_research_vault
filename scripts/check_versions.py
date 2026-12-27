#!/usr/bin/env python3
"""Look for newer versions of the papers in your vault.

For every paper it checks, in order:
  1. arXiv        - is there a newer version (v2, v3...) than the one you cite?
                    has the preprint been published in a journal (DOI / journal ref)?
  2. Semantic Scholar - venue, publication date and DOI of the published version.
  3. Crossref     - for DOIs: corrections, retractions, preprint <-> published links.

It writes Agent/Reports/version_report.md and, with --update-notes, sets
`version_checked`, `newer_version` and `latest_version` in each paper note.

Examples
  python3 scripts/check_versions.py                         # whole bibliography
  python3 scripts/check_versions.py --citekey Vaswani2017_Attention
  python3 scripts/check_versions.py --arxiv 1706.03762v1
  python3 scripts/check_versions.py --doi 10.1109/CVPR.2016.90
  python3 scripts/check_versions.py --title "attention is all you need"
  python3 scripts/check_versions.py --update-notes --json

Set VAULT_CONTACT_EMAIL to your e-mail so Crossref and arXiv can contact you
instead of throttling you (polite API use). Set SEMANTIC_SCHOLAR_API_KEY if you
have one; without it requests are spaced out to respect the public rate limit.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vaultlib as vl  # noqa: E402

CONTACT = os.environ.get("VAULT_CONTACT_EMAIL", "")
S2_KEY = os.environ.get("SEMANTIC_SCHOLAR_API_KEY", "")
UA = "research-vault-version-check/1.0" + (f" (mailto:{CONTACT})" if CONTACT else "")
ATOM = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom",
        "os": "http://a9.com/-/spec/opensearch/1.1/"}

_last_call: dict[str, float] = {}


def http_get(url: str, host_delay: float = 1.0, headers: dict | None = None, retries: int = 2):
    """GET with a per-host delay and simple retry. Returns (status, body text) or (None, error)."""
    host = urllib.parse.urlparse(url).netloc
    wait = host_delay - (time.time() - _last_call.get(host, 0))
    if wait > 0:
        time.sleep(wait)
    h = {"User-Agent": UA}
    h.update(headers or {})
    for attempt in range(retries + 1):
        _last_call[host] = time.time()
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=30) as r:
                return r.status, r.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return 404, ""
            if e.code in (429, 500, 502, 503) and attempt < retries:
                time.sleep(3 * (attempt + 1))
                continue
            return e.code, str(e)
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            if attempt < retries:
                time.sleep(2)
                continue
            return None, str(e)
    return None, "unreachable"


# --------------------------------------------------------------------------- #
# Sources
# --------------------------------------------------------------------------- #

def parse_arxiv_atom(xml_text: str) -> dict | None:
    root = ET.fromstring(xml_text)
    entry = root.find("a:entry", ATOM)
    if entry is None:
        return None
    id_url = (entry.findtext("a:id", default="", namespaces=ATOM) or "").strip()
    if not id_url or "api/errors" in id_url:
        return None
    ident = id_url.rsplit("/abs/", 1)[-1]
    base, _, ver = ident.rpartition("v")
    version = int(ver) if ver.isdigit() else None
    if version is None:
        base = ident
    return {
        "id": base,
        "latest_version": version,
        "title": " ".join((entry.findtext("a:title", default="", namespaces=ATOM) or "").split()),
        "updated": (entry.findtext("a:updated", default="", namespaces=ATOM) or "")[:10],
        "published": (entry.findtext("a:published", default="", namespaces=ATOM) or "")[:10],
        "doi": (entry.findtext("arxiv:doi", default="", namespaces=ATOM) or "").strip(),
        "journal_ref": " ".join((entry.findtext("arxiv:journal_ref", default="", namespaces=ATOM) or "").split()),
    }


def arxiv_lookup(arxiv_id: str) -> dict | None:
    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode({"id_list": arxiv_id, "max_results": 1})
    status, body = http_get(url, host_delay=3.0)  # arXiv asks for one request every 3 s
    if status != 200 or not body:
        return {"error": f"arXiv: {status} {body[:80] if body else ''}".strip()}
    try:
        return parse_arxiv_atom(body)
    except ET.ParseError:
        return {"error": "arXiv: unreadable response"}


S2_FIELDS = "title,year,venue,publicationDate,externalIds,journal,publicationTypes,isOpenAccess,openAccessPdf,citationCount"


def s2_lookup(paper_id: str) -> dict | None:
    url = f"https://api.semanticscholar.org/graph/v1/paper/{urllib.parse.quote(paper_id, safe=':')}?fields={S2_FIELDS}"
    headers = {"x-api-key": S2_KEY} if S2_KEY else {}
    status, body = http_get(url, host_delay=1.1 if S2_KEY else 3.5, headers=headers)
    if status == 404:
        return None
    if status != 200:
        return {"error": f"Semantic Scholar: {status}"}
    return json.loads(body)


def s2_search(title: str, limit: int = 5) -> list[dict]:
    q = urllib.parse.urlencode({"query": title, "limit": limit, "fields": S2_FIELDS})
    headers = {"x-api-key": S2_KEY} if S2_KEY else {}
    status, body = http_get(f"https://api.semanticscholar.org/graph/v1/paper/search?{q}",
                            host_delay=1.1 if S2_KEY else 3.5, headers=headers)
    if status != 200:
        return []
    return json.loads(body).get("data", []) or []


def crossref_lookup(doi: str) -> dict | None:
    url = f"https://api.crossref.org/works/{urllib.parse.quote(doi)}"
    if CONTACT:
        url += "?" + urllib.parse.urlencode({"mailto": CONTACT})
    status, body = http_get(url, host_delay=0.5)
    if status == 404:
        return None
    if status != 200:
        return {"error": f"Crossref: {status}"}
    return json.loads(body).get("message", {})


def crossref_flags(msg: dict) -> list[str]:
    """Human-readable notes about corrections, retractions and related versions."""
    notes = []
    for upd in (msg.get("updated-by") or []) + (msg.get("update-to") or []):
        kind = upd.get("type", "update")
        target = upd.get("DOI", "")
        notes.append(f"{kind} notice{f' ({target})' if target else ''}")
    rel = msg.get("relation") or {}
    for key, label in (("is-preprint-of", "published version"), ("has-preprint", "preprint"),
                       ("is-version-of", "other version"), ("has-version", "other version"),
                       ("is-replaced-by", "replaced by"), ("is-same-as", "same work")):
        for r in rel.get(key, []) or []:
            notes.append(f"{label}: {r.get('id', '')}")
    if any(str(t).lower() == "retracted" for t in msg.get("subtype", []) if isinstance(t, str)):
        notes.append("RETRACTED")
    return notes


# --------------------------------------------------------------------------- #
# Checking one paper
# --------------------------------------------------------------------------- #

def check_paper(key: str, fields: dict) -> dict:
    arxiv_id, cited_v = vl.find_arxiv_id(fields)
    doi = vl.find_doi(fields)
    res = {"citekey": key, "title": fields.get("title", ""), "cited": "", "latest": "",
           "newer_version": False, "actions": [], "notes": [], "errors": []}
    res["cited"] = (f"arXiv:{arxiv_id}" + (f"v{cited_v}" if cited_v else "")) if arxiv_id else (f"doi:{doi}" if doi else "")

    if arxiv_id:
        ax = arxiv_lookup(arxiv_id)
        if ax and "error" in ax:
            res["errors"].append(ax["error"])
        elif ax:
            latest = ax["latest_version"]
            res["latest"] = f"arXiv:{arxiv_id}v{latest} ({ax['updated']})" if latest else f"arXiv:{arxiv_id}"
            if latest and (cited_v is None or latest > cited_v):
                res["newer_version"] = cited_v is not None
                if cited_v is None:
                    res["notes"].append(f"cited without a version; latest is v{latest} ({ax['updated']})")
                else:
                    res["actions"].append(f"newer arXiv version v{latest} (you cite v{cited_v}), updated {ax['updated']}")
            if ax["doi"] and not doi:
                res["newer_version"] = True
                res["actions"].append(f"published version: doi:{ax['doi']}" + (f" ({ax['journal_ref']})" if ax["journal_ref"] else ""))
            elif ax["journal_ref"] and not doi:
                res["notes"].append(f"journal ref on arXiv: {ax['journal_ref']}")

        if not doi:
            s2 = s2_lookup(f"ARXIV:{arxiv_id}")
            if s2 and "error" in s2:
                res["errors"].append(s2["error"])
            elif s2:
                ext = s2.get("externalIds") or {}
                s2_doi = ext.get("DOI", "")
                venue = (s2.get("journal") or {}).get("name") or s2.get("venue") or ""
                if s2_doi and not s2_doi.lower().startswith("10.48550") and not any(s2_doi in a for a in res["actions"]):
                    res["newer_version"] = True
                    res["actions"].append(f"published version (Semantic Scholar): doi:{s2_doi}" + (f" in {venue}" if venue else ""))
                elif venue and "arxiv" not in venue.lower():
                    res["notes"].append(f"venue on Semantic Scholar: {venue} ({s2.get('year')})")

    if doi:
        cr = crossref_lookup(doi)
        if cr and "error" in cr:
            res["errors"].append(cr["error"])
        elif cr is None:
            res["errors"].append("Crossref: DOI not found (check it in Zotero)")
        else:
            flags = crossref_flags(cr)
            for f in flags:
                if f.startswith(("published version", "replaced by")) or "retract" in f.lower() or "correction" in f.lower() or "erratum" in f.lower():
                    res["actions"].append(f)
                    res["newer_version"] = res["newer_version"] or f.startswith(("published version", "replaced by"))
                else:
                    res["notes"].append(f)
            if not res["latest"]:
                res["latest"] = f"doi:{doi}"

    if not arxiv_id and not doi:
        title = fields.get("title", "")
        if title:
            hits = s2_search(title, limit=3)
            for h in hits:
                if h.get("title", "").lower().strip(". ") == title.lower().strip(". "):
                    ext = h.get("externalIds") or {}
                    if ext.get("DOI"):
                        res["actions"].append(f"no DOI in your library; Semantic Scholar has doi:{ext['DOI']}")
                    if ext.get("ArXiv"):
                        res["notes"].append(f"arXiv version exists: arXiv:{ext['ArXiv']}")
                    break
            else:
                res["notes"].append("no DOI or arXiv id; could not match the title")
    return res


def title_search(title: str) -> list[dict]:
    rows = []
    for h in s2_search(title, limit=5):
        ext = h.get("externalIds") or {}
        rows.append({"title": h.get("title"), "year": h.get("year"),
                     "venue": (h.get("journal") or {}).get("name") or h.get("venue"),
                     "doi": ext.get("DOI"), "arxiv": ext.get("ArXiv"),
                     "open_pdf": (h.get("openAccessPdf") or {}).get("url"),
                     "citations": h.get("citationCount")})
    return rows


# --------------------------------------------------------------------------- #
# Output
# --------------------------------------------------------------------------- #

def to_markdown(results: list[dict]) -> str:
    today = dt.date.today().isoformat()
    action = [r for r in results if r["actions"]]
    md = [f"# Version report ({today})", "",
          f"Checked {len(results)} paper(s). {len(action)} need attention.", ""]
    if action:
        md += ["## Needs attention", "", "| Paper | You cite | What changed |", "|---|---|---|"]
        for r in action:
            md.append(f"| [[{r['citekey']}]] | {r['cited'] or '-'} | {'; '.join(r['actions'])} |")
        md += ["", "To update: open the item in Zotero, add the new version (or edit the DOI / URL),",
               "let Better BibTeX refresh `References/library.bib`, then re-import the note.", ""]
    info = [r for r in results if r["notes"] and not r["actions"]]
    if info:
        md += ["## For information", ""]
        md += [f"- [[{r['citekey']}]]: {'; '.join(r['notes'])}" for r in info] + [""]
    errs = [r for r in results if r["errors"]]
    if errs:
        md += ["## Could not check", ""]
        md += [f"- [[{r['citekey']}]]: {'; '.join(r['errors'])}" for r in errs] + [""]
    ok = [r for r in results if not (r["actions"] or r["notes"] or r["errors"])]
    if ok:
        md += ["## Up to date", "", ", ".join(f"[[{r['citekey']}]]" for r in ok), ""]
    return "\n".join(md)


def update_notes(results: list[dict]) -> int:
    today = dt.date.today().isoformat()
    n = 0
    notes = {}
    for p in vl.PAPERS.rglob("*.md") if vl.PAPERS.exists() else []:
        if "fulltext" in p.parts:
            continue
        fm = vl.read_frontmatter(p)
        notes[str(fm.get("citekey") or p.stem)] = p
    for r in results:
        p = notes.get(r["citekey"])
        if not p or r["errors"] and not r["latest"]:
            continue
        upd = {"version_checked": today, "newer_version": bool(r["newer_version"])}
        if r["latest"]:
            upd["latest_version"] = r["latest"]
        if vl.set_frontmatter(p, upd):
            n += 1
    return n


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bib", type=Path, default=vl.DEFAULT_BIB)
    ap.add_argument("--citekey", action="append", help="only these citekeys (repeatable)")
    ap.add_argument("--arxiv", help="check one arXiv id, e.g. 1706.03762v1")
    ap.add_argument("--doi", help="check one DOI")
    ap.add_argument("--title", help="search a paper by title and list its versions")
    ap.add_argument("--update-notes", action="store_true", help="write results into paper frontmatter")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--no-report", action="store_true")
    ap.add_argument("--limit", type=int, default=0, help="check at most N papers (0 = all)")
    args = ap.parse_args()

    if args.title:
        rows = title_search(args.title)
        if args.json:
            print(json.dumps(rows, indent=2))
        else:
            if not rows:
                print("No match (or Semantic Scholar unreachable).")
            for r in rows:
                print(f"- {r['title']} ({r['year']}, {r['venue'] or 'no venue'})"
                      f"{' doi:' + r['doi'] if r['doi'] else ''}{' arXiv:' + r['arxiv'] if r['arxiv'] else ''}"
                      f"{' pdf: ' + r['open_pdf'] if r['open_pdf'] else ''}")
        return 0

    if args.arxiv or args.doi:
        fields = {"eprint": args.arxiv or "", "eprinttype": "arxiv" if args.arxiv else "", "doi": args.doi or ""}
        results = [check_paper(args.arxiv or args.doi, fields)]
    else:
        if not args.bib.exists():
            print(f"Bibliography not found: {args.bib}", file=sys.stderr)
            return 2
        entries = vl.parse_bib(args.bib)
        if args.citekey:
            wanted = set(args.citekey)
            entries = [e for e in entries if e["key"] in wanted]
            missing = wanted - {e["key"] for e in entries}
            if missing:
                print(f"Not in the bibliography: {', '.join(sorted(missing))}", file=sys.stderr)
        if args.limit:
            entries = entries[:args.limit]
        results = []
        for i, e in enumerate(entries, 1):
            print(f"[{i}/{len(entries)}] {e['key']}", file=sys.stderr)
            results.append(check_paper(e["key"], e["fields"]))

    if args.update_notes:
        print(f"Updated {update_notes(results)} note(s).", file=sys.stderr)
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        text = to_markdown(results)
        print(text)
        if not args.no_report and not (args.arxiv or args.doi):
            vl.write_report("version_report.md", text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
