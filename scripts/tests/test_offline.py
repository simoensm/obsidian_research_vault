"""Offline tests for the vault scripts (no network needed).

    python3 -m unittest discover scripts/tests
"""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import vaultlib as vl  # noqa: E402
import check_versions as cv  # noqa: E402
import extract_fulltext as ef  # noqa: E402

BIB = r"""
@article{Smith2020_Deep,
  title = {Deep {Learning} for {\'E}conomics},
  author = {Smith, Jane and M{\"u}ller, Hans},
  date = {2020-05-01},
  journaltitle = {Journal of Testing},
  doi = {https://doi.org/10.1000/xyz123},
  file = {/Users/me/Zotero/storage/ABC/smith.pdf}
}
@misc{Doe2023_Large,
  title = "A Large Model",
  author = {Doe, John},
  year = 2023,
  archiveprefix = {arXiv},
  eprint = {2301.01234v2},
}
@comment{ignore me}
"""

ATOM = """<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns="http://www.w3.org/2005/Atom" xmlns:arxiv="http://arxiv.org/schemas/atom">
  <entry>
    <id>http://arxiv.org/abs/1706.03762v7</id>
    <updated>2023-08-02T00:41:18Z</updated>
    <published>2017-06-12T17:57:34Z</published>
    <title>Attention Is All
      You Need</title>
    <arxiv:journal_ref>NeurIPS 2017</arxiv:journal_ref>
  </entry>
</feed>"""


class BibTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp()) / "t.bib"
        self.tmp.write_text(BIB)
        self.entries = {e["key"]: e for e in vl.parse_bib(self.tmp)}

    def test_keys(self):
        self.assertEqual(set(self.entries), {"Smith2020_Deep", "Doe2023_Large"})

    def test_clean(self):
        f = self.entries["Smith2020_Deep"]["fields"]
        self.assertEqual(f["title"], "Deep Learning for Economics")
        self.assertEqual(vl.bib_authors(f), ["Smith, Jane", "Muller, Hans"])
        self.assertEqual(vl.bib_year(f), "2020")
        self.assertEqual(vl.find_doi(f), "10.1000/xyz123")

    def test_arxiv(self):
        f = self.entries["Doe2023_Large"]["fields"]
        self.assertEqual(vl.find_arxiv_id(f), ("2301.01234", 2))
        self.assertEqual(vl.bib_year(f), "2023")
        self.assertEqual(f["title"], "A Large Model")


class FrontmatterTests(unittest.TestCase):
    def test_roundtrip(self):
        p = Path(tempfile.mkdtemp()) / "n.md"
        p.write_text('---\ntype: paper\ntags: [paper, "x y"]\nconcepts:\n  - "[[A]]"\nnewer_version:\n---\n\n# Title\n')
        fm = vl.read_frontmatter(p)
        self.assertEqual(fm["tags"], ["paper", "x y"])
        self.assertEqual(fm["concepts"], ["[[A]]"])
        self.assertIsNone(fm["newer_version"])
        self.assertTrue(vl.set_frontmatter(p, {"newer_version": True, "concepts": ["[[B]]"], "latest_version": "arXiv:1v2"}))
        fm = vl.read_frontmatter(p)
        self.assertIs(fm["newer_version"], True)
        self.assertEqual(fm["concepts"], ["[[B]]"])
        self.assertEqual(fm["latest_version"], "arXiv:1v2")
        self.assertIn("# Title", p.read_text())
        self.assertFalse(vl.set_frontmatter(p, {"newer_version": True}))


class VersionTests(unittest.TestCase):
    def test_atom(self):
        r = cv.parse_arxiv_atom(ATOM)
        self.assertEqual(r["id"], "1706.03762")
        self.assertEqual(r["latest_version"], 7)
        self.assertEqual(r["title"], "Attention Is All You Need")
        self.assertEqual(r["journal_ref"], "NeurIPS 2017")

    def test_check_paper_newer(self):
        cv.arxiv_lookup = lambda i: cv.parse_arxiv_atom(ATOM)
        cv.s2_lookup = lambda i: {"externalIds": {"ArXiv": "1706.03762"}, "venue": "Neural Information Processing Systems", "year": 2017}
        r = cv.check_paper("V", {"eprint": "1706.03762v1", "eprinttype": "arxiv"})
        self.assertTrue(r["newer_version"])
        self.assertIn("v7", r["actions"][0])

    def test_crossref_flags(self):
        msg = {"updated-by": [{"type": "retraction", "DOI": "10.1/r"}],
               "relation": {"has-preprint": [{"id": "10.1101/abc"}]}}
        flags = cv.crossref_flags(msg)
        self.assertIn("retraction notice (10.1/r)", flags)
        self.assertIn("preprint: 10.1101/abc", flags)


class FulltextTests(unittest.TestCase):
    def test_clean(self):
        raw = "Title\n\nAbstract\nWe pre-\nsent a #new method [[x]].\n12\n\f1 Introduction\nText here."
        text, pages = ef.clean_text(raw)
        self.assertEqual(pages, 2)
        self.assertIn("## Abstract", text)
        self.assertIn("We present a \\#new method [ [x] ].", text)
        self.assertIn("## 1 Introduction", text)
        self.assertIn("###### p. 2", text)
        self.assertNotIn("\n12\n", text)


if __name__ == "__main__":
    unittest.main()
