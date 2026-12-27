"""Shared helpers for the vault scripts.

Standard library only, so the scripts run on any machine with Python 3.9+
and inside GitHub Actions without installing anything.
"""

from __future__ import annotations

import os
import re
from pathlib import Path

# --------------------------------------------------------------------------- #
# Vault paths
# --------------------------------------------------------------------------- #

def vault_root() -> Path:
    """The vault is the parent folder of scripts/ (override with VAULT_ROOT)."""
    env = os.environ.get("VAULT_ROOT")
    if env:
        return Path(env).expanduser().resolve()
    return Path(__file__).resolve().parent.parent


ROOT = vault_root()
PAPERS = ROOT / "Papers"
REPORTS = ROOT / "Agent" / "Reports"
DEFAULT_BIB = ROOT / "References" / "library.bib"

# Folders the link tools ignore.
IGNORED_DIRS = {".git", ".obsidian", ".github", ".claude", "Templates", "scripts",
                "attachments", "fulltext", "node_modules", ".trash"}


def iter_notes(root: Path = ROOT):
    """Yield every markdown note in the vault, skipping tooling folders."""
    for path in sorted(root.rglob("*.md")):
        rel = path.relative_to(root)
        if any(part in IGNORED_DIRS for part in rel.parts[:-1]):
            continue
        yield path


# --------------------------------------------------------------------------- #
# BibTeX parsing (enough for Better BibTeX exports)
# --------------------------------------------------------------------------- #

_ENTRY_START = re.compile(r"@(\w+)\s*\{", re.MULTILINE)


def _read_balanced(text: str, i: int) -> tuple[str, int]:
    """text[i] is '{' or '"'; return (inner, index after the closing char)."""
    opener = text[i]
    if opener == '"':
        j = i + 1
        depth = 0
        while j < len(text):
            c = text[j]
            if c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
            elif c == '"' and depth == 0 and text[j - 1] != "\\":
                return text[i + 1:j], j + 1
            j += 1
        raise ValueError("unterminated quoted value")
    depth = 0
    j = i
    while j < len(text):
        c = text[j]
        if c == "{" and text[j - 1] != "\\":
            depth += 1
        elif c == "}" and text[j - 1] != "\\":
            depth -= 1
            if depth == 0:
                return text[i + 1:j], j + 1
        j += 1
    raise ValueError("unbalanced braces")


def clean_bib_value(value: str) -> str:
    """Strip LaTeX braces and collapse whitespace."""
    value = re.sub(r"\\[`'^\"~=.uvHtcdbk]\{?(\w)\}?", r"\1", value)  # accents -> letter
    value = value.replace("{", "").replace("}", "")
    value = value.replace("\\&", "&").replace("\\%", "%").replace("\\_", "_")
    value = value.replace("--", "-")
    return re.sub(r"\s+", " ", value).strip()


def parse_bib(path: Path) -> list[dict]:
    """Return a list of {'key', 'type', 'fields': {lowercase name: cleaned value}, 'raw': {...}}."""
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    entries = []
    for m in _ENTRY_START.finditer(text):
        etype = m.group(1).lower()
        if etype in {"comment", "preamble", "string"}:
            continue
        try:
            body, _ = _read_balanced(text, m.end() - 1)
        except ValueError:
            continue
        key, _, rest = body.partition(",")
        fields_raw: dict[str, str] = {}
        i = 0
        while i < len(rest):
            fm = re.compile(r"\s*([\w\-:]+)\s*=\s*").match(rest, i)
            if not fm:
                i += 1
                continue
            name = fm.group(1).lower()
            j = fm.end()
            if j < len(rest) and rest[j] in "{\"":
                value, j = _read_balanced(rest, j)
            else:
                vm = re.compile(r"[^,]+").match(rest, j)
                value = vm.group(0).strip() if vm else ""
                j = vm.end() if vm else j
            fields_raw[name] = value
            comma = rest.find(",", j)
            i = len(rest) if comma == -1 else comma + 1
        entries.append({
            "key": key.strip(),
            "type": etype,
            "raw": fields_raw,
            "fields": {k: clean_bib_value(v) for k, v in fields_raw.items()},
        })
    return entries


def bib_authors(fields: dict) -> list[str]:
    raw = fields.get("author") or fields.get("editor") or ""
    return [a.strip() for a in re.split(r"\s+and\s+", raw) if a.strip()]


def bib_year(fields: dict) -> str:
    if fields.get("year"):
        return fields["year"][:4]
    m = re.match(r"(\d{4})", fields.get("date", ""))
    return m.group(1) if m else ""


ARXIV_RE = re.compile(r"(\d{4}\.\d{4,5})(v\d+)?|([a-z\-]+(?:\.[A-Z]{2})?/\d{7})(v\d+)?", re.I)


def find_arxiv_id(fields: dict) -> tuple[str, int | None]:
    """Return (arxiv id without version, version number or None) or ('', None)."""
    trusted = []  # values known to be arXiv identifiers
    if fields.get("eprinttype", "").lower() == "arxiv" or fields.get("archiveprefix", "").lower() == "arxiv":
        trusted.append(fields.get("eprint", ""))
    others = [fields.get("url", ""), fields.get("doi", ""), fields.get("journal", ""),
              fields.get("journaltitle", ""), fields.get("note", ""), fields.get("howpublished", "")]
    for c in trusted + [o for o in others if "arxiv" in o.lower()]:
        if not c:
            continue
        m = ARXIV_RE.search(c)
        if m:
            ident = m.group(1) or m.group(3)
            ver = m.group(2) or m.group(4)
            return ident, int(ver[1:]) if ver else None
    return "", None


def find_doi(fields: dict) -> str:
    doi = fields.get("doi", "").strip()
    doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", doi, flags=re.I)
    if doi.lower().startswith("10.48550/arxiv"):
        return ""  # arXiv DOIs are handled through the arXiv API
    return doi


# --------------------------------------------------------------------------- #
# Frontmatter (a small, forgiving subset of YAML)
# --------------------------------------------------------------------------- #

FM_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*(\n|\Z)", re.S)


def split_frontmatter(text: str) -> tuple[str, str]:
    m = FM_RE.match(text)
    if not m:
        return "", text
    return m.group(1), text[m.end():]


def _parse_scalar(v: str):
    v = v.strip()
    if v == "":
        return None
    if v.startswith("[") and v.endswith("]"):
        inner = v[1:-1].strip()
        if not inner:
            return []
        parts, buf, depth, quote = [], "", 0, ""
        for ch in inner:
            if quote:
                buf += ch
                if ch == quote:
                    quote = ""
                continue
            if ch in "\"'":
                quote = ch
                buf += ch
            elif ch == "[":
                depth += 1
                buf += ch
            elif ch == "]":
                depth -= 1
                buf += ch
            elif ch == "," and depth == 0:
                parts.append(buf)
                buf = ""
            else:
                buf += ch
        parts.append(buf)
        return [_parse_scalar(p) for p in parts if p.strip()]
    if (v[0] == v[-1]) and v[0] in "\"'" and len(v) >= 2:
        return v[1:-1]
    low = v.lower()
    if low in ("true", "yes"):
        return True
    if low in ("false", "no"):
        return False
    return v


def read_frontmatter(path: Path) -> dict:
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    fm, _ = split_frontmatter(text)
    data: dict = {}
    current_list_key = None
    for line in fm.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith((" ", "\t")) and line.strip().startswith("- ") and current_list_key:
            if data.get(current_list_key) is None:
                data[current_list_key] = []
            if isinstance(data[current_list_key], list):
                data[current_list_key].append(_parse_scalar(line.strip()[2:]))
            continue
        if ":" in line and not line.startswith((" ", "\t")):
            k, _, v = line.partition(":")
            k = k.strip()
            parsed = _parse_scalar(v)
            data[k] = parsed
            current_list_key = k if parsed is None else None
            if parsed is None:
                data[k] = None
    # empty "key:" followed by "- item" lines became lists above
    return data


def _yaml_value(value) -> str:
    if value is None:
        return ""
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (int, float)):
        return str(value)
    if isinstance(value, list):
        return "[" + ", ".join(_yaml_value(v) if not isinstance(v, str) else f'"{v}"' for v in value) + "]"
    s = str(value)
    if s == "" or re.fullmatch(r"[-+]?\d[\d._eE+-]*", s) or s.lower() in ("true", "false", "yes", "no", "null", "~") or re.search(r"[:#\[\]{},&*!|>'\"%@`]", s) or s.strip() != s:
        return '"' + s.replace('"', "'") + '"'
    return s


def set_frontmatter(path: Path, updates: dict) -> bool:
    """Set or add top-level frontmatter keys in place. Returns True if the file changed."""
    text = Path(path).read_text(encoding="utf-8")
    fm, body = split_frontmatter(text)
    lines = fm.splitlines() if fm else []
    changed = False
    for key, value in updates.items():
        new_line = f"{key}: {_yaml_value(value)}".rstrip()
        for idx, line in enumerate(lines):
            if re.match(rf"^{re.escape(key)}\s*:", line):
                # drop any indented list items that belonged to the old value
                end = idx + 1
                while end < len(lines) and lines[end].startswith((" ", "\t")):
                    end += 1
                if lines[idx:end] != [new_line]:
                    lines[idx:end] = [new_line]
                    changed = True
                break
        else:
            lines.append(new_line)
            changed = True
    if changed:
        Path(path).write_text("---\n" + "\n".join(lines) + "\n---\n" + body.lstrip("\n") if body else
                              "---\n" + "\n".join(lines) + "\n---\n", encoding="utf-8")
    return changed


# --------------------------------------------------------------------------- #
# Wikilinks
# --------------------------------------------------------------------------- #

WIKILINK_RE = re.compile(r"!?\[\[([^\]|#^]+)(?:[#^][^\]|]*)?(?:\|[^\]]*)?\]\]")


def wikilink_targets(text: str) -> list[str]:
    return [m.group(1).strip() for m in WIKILINK_RE.finditer(text)]


def write_report(name: str, content: str) -> Path:
    REPORTS.mkdir(parents=True, exist_ok=True)
    path = REPORTS / name
    path.write_text(content, encoding="utf-8")
    return path
